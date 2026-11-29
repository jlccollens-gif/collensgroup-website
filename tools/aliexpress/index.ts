// Suismuis Home – AliExpress Open Platform koppeling (dropshipping).
// Doel: productdata ophalen (voor import), OAuth-token beheren en de voorraad automatisch controleren.
// Geheimen staan alleen in de Supabase-secrets: ALIEXPRESS_APP_KEY, ALIEXPRESS_APP_SECRET, ALIEXPRESS_REDIRECT (callback-URL).
// Beveiliging: gevoelige acties vereisen de code uit suismuis_beheer.croncode (header x-code), net als de voorraad-cron.
// LET OP: de ondertekende API-aanroepen zijn gebouwd volgens de iop/DS-conventie maar nog niet live getest
// (kan pas als App Secret + OAuth-token aanwezig zijn). 'diagnose' werkt zonder token en toont de status.
import { createClient } from "npm:@supabase/supabase-js@2";

const env = (k: string, d = "") => Deno.env.get(k) || d;
const sb = createClient(env("SUPABASE_URL"), env("SUPABASE_SERVICE_ROLE_KEY"), { auth: { persistSession: false } });
const APP_KEY = env("ALIEXPRESS_APP_KEY");
const APP_SECRET = env("ALIEXPRESS_APP_SECRET");
const REDIRECT = env("ALIEXPRESS_REDIRECT", "https://eyrfizayagcwaxbxyeuh.supabase.co/functions/v1/aliexpress-oauth-callback");
const GW_SYNC = "https://api-sg.aliexpress.com/sync";   // system-APIs (method-param)
const GW_REST = "https://api-sg.aliexpress.com/rest";   // REST-APIs (pad in URL), o.a. token
const AUTH_URL = "https://api-sg.aliexpress.com/oauth/authorize";

const enc = new TextEncoder();
const hex = (b: ArrayBuffer) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
async function hmacSha256(secret: string, msg: string) {
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return hex(await crypto.subtle.sign("HMAC", key, enc.encode(msg))).toUpperCase();
}
function gelijk(a: string, b: string) { if (!a || !b || a.length !== b.length) return false; let r = 0; for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i); return r === 0; }
function antwoord(data: unknown, status = 200) {
  return new Response(JSON.stringify(data), { status, headers: {
    "Content-Type": "application/json", "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "content-type, x-code", "Access-Control-Allow-Methods": "POST, OPTIONS", "Cache-Control": "no-store",
  } });
}

// iop-ondertekening: sorteer params op sleutel, plak key+value aan elkaar (voor REST-APIs met pad: pad ervoor),
// en teken met HMAC-SHA256(app_secret, string) -> hoofdletter-hex.
async function teken(params: Record<string, string>, apiPath = "") {
  const keys = Object.keys(params).sort();
  let basis = apiPath; // leeg voor /sync, "/auth/token/create" voor REST
  for (const k of keys) basis += k + params[k];
  return await hmacSha256(APP_SECRET, basis);
}
// roept een system-API (/sync) aan met method-param
async function callSync(method: string, biz: Record<string, string>, session?: string) {
  const params: Record<string, string> = { app_key: APP_KEY, method, sign_method: "sha256", timestamp: String(Date.now()), ...biz };
  if (session) params.session = session;
  params.sign = await teken(params);
  const r = await fetch(GW_SYNC, { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: new URLSearchParams(params) });
  const j = await r.json().catch(() => ({}));
  return { ok: r.ok, status: r.status, j };
}
// roept een REST-API (/rest/<pad>) aan
async function callRest(path: string, biz: Record<string, string>) {
  const params: Record<string, string> = { app_key: APP_KEY, sign_method: "sha256", timestamp: String(Date.now()), ...biz };
  params.sign = await teken(params, path);
  const r = await fetch(GW_REST + path, { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: new URLSearchParams(params) });
  const j = await r.json().catch(() => ({}));
  return { ok: r.ok, status: r.status, j };
}

// ---------- token ----------
async function leesToken() {
  const { data } = await sb.from("suismuis_ali_auth").select("*").eq("id", 1).maybeSingle();
  return data;
}
async function geldigToken(): Promise<string | null> {
  const t = await leesToken();
  if (!t?.access_token) return null;
  // ververs als hij binnen 1 uur verloopt
  if (t.expires_at && new Date(t.expires_at).getTime() - Date.now() < 3600e3 && t.refresh_token) {
    const r = await callRest("/auth/token/refresh", { refresh_token: t.refresh_token });
    const a = r.j?.access_token || r.j?.data?.access_token;
    if (a) { await bewaarToken(r.j); return a; }
  }
  return t.access_token;
}
async function bewaarToken(j: any) {
  const access = j.access_token || j?.data?.access_token;
  const refresh = j.refresh_token || j?.data?.refresh_token;
  const expiresIn = Number(j.expires_in || j?.data?.expires_in || 0);
  await sb.from("suismuis_ali_auth").update({
    access_token: access || null, refresh_token: refresh || null,
    expires_at: expiresIn ? new Date(Date.now() + expiresIn * 1000).toISOString() : null,
    account: j.account || j?.data?.account || null, updated_at: new Date().toISOString(),
  }).eq("id", 1);
}

// ---------- productdata normaliseren ----------
// Haalt uit de DS-respons: beschikbaarheid (voorraad) en de inkoopprijs in EUR (indien target_currency=EUR gevraagd).
function leesVoorraad(j: any): { gevonden: boolean; opVoorraad: boolean; inkoop: number | null } {
  const res = j?.aliexpress_ds_product_get_response?.result || j?.result || j;
  if (!res) return { gevonden: false, opVoorraad: false, inkoop: null };
  const skus = res?.ae_item_sku_info_dtos?.ae_item_sku_info_d_t_o || res?.ae_item_sku_info_dtos || [];
  const lijst = Array.isArray(skus) ? skus : (skus ? [skus] : []);
  let stock = 0; let inkoop: number | null = null;
  for (const s of lijst) {
    stock += Number(s?.sku_available_stock ?? s?.s_k_u_available_stock ?? 0) || 0;
    const prijs = Number(s?.offer_sale_price ?? s?.sku_price ?? s?.offer_bulk_sale_price ?? 0);
    if (prijs > 0 && (inkoop === null || prijs < inkoop)) inkoop = prijs;
  }
  const status = String(res?.product_status_type || res?.ae_item_base_info_dto?.product_status_type || "").toLowerCase();
  const offline = status.includes("offline") || status.includes("delete") || res?.ae_item_base_info_dto?.product_status_type === "offline";
  return { gevonden: true, opVoorraad: stock > 0 && !offline, inkoop };
}

// ---------- voorraadcontrole voor alle AliExpress-producten ----------
async function controleerVoorraad() {
  const token = await geldigToken();
  if (!token) return { fout: "Geen geldig AliExpress-token. Autoriseer eerst de app." };
  const { data: ali } = await sb.from("suismuis_ali").select("nr,ali_product_id");
  const { data: hand } = await sb.from("suismuis_voorraad").select("nr").eq("bron", "handmatig");
  const zelf = new Set((hand || []).map((r: any) => Number(r.nr)));
  const uit: Record<string, number> = { gecontroleerd: 0, uitverkocht: 0, overgeslagen: 0, fouten: 0 };
  for (const r of ali || []) {
    if (zelf.has(Number(r.nr))) { uit.overgeslagen++; continue; } // handmatige status gaat altijd voor
    try {
      const res = await callSync("aliexpress.ds.product.get", { product_id: String(r.ali_product_id), ship_to_country: "NL", target_currency: "EUR", target_language: "nl" }, token);
      const v = leesVoorraad(res.j);
      if (!v.gevonden) { uit.fouten++; continue; }
      const status = v.opVoorraad ? "op_voorraad" : "uitverkocht";
      uit.gecontroleerd++; if (!v.opVoorraad) uit.uitverkocht++;
      await sb.from("suismuis_voorraad").upsert({ nr: r.nr, status, bron: "auto", gecontroleerd: new Date().toISOString() });
      await sb.from("suismuis_ali").update({ voorraad_api: status, inkoop: v.inkoop ?? undefined, laatst_gecheckt: new Date().toISOString() }).eq("nr", r.nr);
    } catch { uit.fouten++; }
    await new Promise((res) => setTimeout(res, 120)); // rustig aan tegen rate limits
  }
  return uit;
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return antwoord({});
  if (req.method !== "POST") return antwoord({ fout: "Alleen POST" }, 405);
  let b: any; try { b = await req.json(); } catch { return antwoord({ fout: "Ongeldige aanvraag" }, 400); }
  const actie = b?.actie;

  // open: alleen status, geen geheimen
  if (actie === "diagnose") {
    const t = await leesToken();
    return antwoord({
      app_key_ingesteld: !!APP_KEY, app_secret_ingesteld: !!APP_SECRET,
      token_aanwezig: !!t?.access_token, token_verloopt: t?.expires_at || null,
      redirect: REDIRECT,
    });
  }
  // de autorisatie-URL (open: bevat geen geheim, alleen de publieke app_key)
  if (actie === "auth_url") {
    if (!APP_KEY) return antwoord({ fout: "ALIEXPRESS_APP_KEY ontbreekt in de secrets." }, 400);
    const u = `${AUTH_URL}?response_type=code&force_auth=true&redirect_uri=${encodeURIComponent(REDIRECT)}&client_id=${encodeURIComponent(APP_KEY)}&state=suismuis&view=web&sp=ae`;
    return antwoord({ url: u });
  }

  // gevoelige acties: beveiligd met de croncode
  const { data: bh } = await sb.from("suismuis_beheer").select("croncode").eq("id", 1).maybeSingle();
  const code = String(bh?.croncode || "");
  const codeOk = code.length >= 16 && gelijk(code, req.headers.get("x-code") || String(b?.code || ""));
  if (!codeOk) return antwoord({ fout: "Geen toegang" }, 403);
  if (!APP_KEY || !APP_SECRET) return antwoord({ fout: "ALIEXPRESS_APP_KEY/SECRET ontbreken in de secrets." }, 400);

  // wissel de OAuth-code om voor een token (door de callback of handmatig aangeroepen)
  if (actie === "token") {
    const code2 = String(b.code_oauth || b.authcode || "");
    if (!code2) return antwoord({ fout: "Geef de OAuth-code (code_oauth)." }, 400);
    const r = await callRest("/auth/token/create", { code: code2 });
    const access = r.j?.access_token || r.j?.data?.access_token;
    if (!access) return antwoord({ fout: "Token ophalen mislukt", details: r.j }, 502);
    await bewaarToken(r.j);
    return antwoord({ ok: true, account: r.j.account || r.j?.data?.account || null });
  }

  // productdata ophalen (voor import/controle)
  if (actie === "product") {
    const token = await geldigToken();
    if (!token) return antwoord({ fout: "Geen geldig token. Autoriseer eerst de app." }, 400);
    const pid = String(b.product_id || "");
    if (!/^\d{5,20}$/.test(pid)) return antwoord({ fout: "Ongeldig product_id." }, 400);
    const res = await callSync("aliexpress.ds.product.get", { product_id: pid, ship_to_country: String(b.land || "NL"), target_currency: "EUR", target_language: "nl" }, token);
    return antwoord(res.j, res.ok ? 200 : 502);
  }

  // voorraadcontrole van alle AliExpress-producten (door de dagelijkse cron)
  if (actie === "voorraad_check") return antwoord(await controleerVoorraad());

  return antwoord({ fout: "Onbekende actie" }, 400);
});
