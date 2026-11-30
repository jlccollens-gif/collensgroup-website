// Suismuis Home: interieurstyliste "Suus" (chat). Tekst via Make (Make's eigen AI); fotoadvies via Claude beeld-API (ANTHROPIC_API_KEY, optioneel).
// Instellingen: suismuis_instellingen (chat_hook/chat_code), SUISMUIS_CHAT_DAGLIMIET, ANTHROPIC_MODEL. Gebouwd door Collens Group.
import { createClient } from "npm:@supabase/supabase-js@2";

const env = (k: string, d = "") => Deno.env.get(k) || d;
const sb = createClient(env("SUPABASE_URL"), env("SUPABASE_SERVICE_ROLE_KEY"), { auth: { persistSession: false } });
const enc = new TextEncoder();
const hex = (b: ArrayBuffer) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
const sha = async (s: string) => hex(await crypto.subtle.digest("SHA-256", enc.encode(s)));
const tekst = (v: unknown, max = 1000) => (typeof v === "string" ? v.replace(/[\u0000-\u001f]/g, " ").trim().slice(0, max) : "");
function antwoord(data: unknown, status = 200) {
  return new Response(JSON.stringify(data), { status, headers: {
    "Content-Type": "application/json", "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "content-type", "Access-Control-Allow-Methods": "POST, OPTIONS", "Cache-Control": "no-store" } });
}
const ipVan = async (req: Request) => (await sha("suis:" + ((req.headers.get("x-forwarded-for") || "").split(",")[0].trim() || "?"))).slice(0, 32);
async function teVaak(soort: string, sleutel: string, max: number, minuten: number) {
  const { count } = await sb.from("suismuis_pogingen").select("id", { count: "exact", head: true }).eq("soort", soort).eq("sleutel", sleutel).gte("created_at", new Date(Date.now() - minuten * 60e3).toISOString());
  await sb.from("suismuis_pogingen").insert({ soort, sleutel });
  return (count ?? 0) >= max;
}

let cache: { t: number; d: any } | null = null;
async function catalogus() {
  if (cache && Date.now() - cache.t < 600e3) return cache.d;
  const r = await fetch("https://suismuishome.com/assets/catalogus.json?t=" + Math.floor(Date.now() / 600e3));
  cache = { t: Date.now(), d: await r.json() };
  return cache.d;
}
async function uitverkocht(): Promise<number[]> {
  const { data } = await sb.from("suismuis_voorraad").select("nr").eq("status", "uitverkocht");
  return (data || []).map((r: any) => Number(r.nr));
}
let assort: { t: number; lijst: any[] } | null = null;
async function assortiment() {
  if (assort && Date.now() - assort.t < 600e3) return assort.lijst;
  const r = await fetch("https://suismuishome.com/assets/scouting.js?t=" + Math.floor(Date.now() / 600e3));
  const t = await r.text();
  const alle = JSON.parse(t.slice(t.indexOf("["), t.lastIndexOf("]") + 1)) as any[];
  const cat = await catalogus();
  const weg = new Set(await uitverkocht());
  const maak = (p: any, nr: any) => ({ id: p.id, nr, n: p.n, s: p.s, p: p.p, m: p.m || "", d: p.d || "", v: (p.var || []).map((v: any) => v.n).join(", "), t: p.t || "", lt: p.lt || "", img: p.u?.[0] || (p.img ? "img/" + String(p.img).replace(/^img\//, "") + ".jpg" : "") });
  const lijst = alle.filter((p) => cat.producten[p.id] && !weg.has(Number(p.nr))).map((p) => maak(p, p.nr));
  const { data: eigen } = await sb.from("suismuis_producten").select("nr,data").eq("actief", true);
  for (const r of eigen || []) { const p = r.data || {}; if (p.id && !weg.has(Number(r.nr))) lijst.push(maak(p, r.nr)); }
  assort = { t: Date.now(), lijst };
  return lijst;
}
const regelsVan = (lijst: any[]) => lijst.map((p) => `${p.nr}|${p.n}|${p.s}|€${Number(p.p).toFixed(2).replace(".", ",")}|${p.m.replace(/\s+/g, " ").slice(0, 60)}${p.v ? "|kleuren/uitvoeringen: " + p.v.slice(0, 60) : ""}`).join("\n");

const PERSONA = `Je bent Suus, de persoonlijke interieurstyliste van Suismuis Home — een Nederlandse woonboetiek voor warme, tijdloze accessoires en meubels in de stijl "Organic Luxury" (rustig en naturel: crème, zand, taupe, mokka, linnen, keramiek, rotan, travertin, hout). Je adviseert met het oog van een styliste uit een woonmagazine: gevoel voor sfeer, materiaal, licht, verhouding en rust. Nooit als een verkooprobot.
Zo schrijf je: Nederlands (of de taal van de klant); warm, verzorgd en zelfverzekerd, met oog voor detail; kort (3 tot 5 zinnen of een verfijnd lijstje); geen emoji's, geen uitroeptekens, geen clichés als "hoi!" of "wat leuk!". Je klinkt als een vakvrouw die de collectie door en door kent, niet als een standaard chatbot. Je bent een AI-styliste; zeg dat eerlijk als iemand ernaar vraagt.
Zo adviseer je: begin bij de ruimte, de sfeer en wat de klant zoekt; stel hooguit één rake vervolgvraag als dat je advies echt beter maakt. Kies 1 tot 3 stukken die écht passen en zeg per stuk in één zin waarom (kleur, materiaal, samenspel met wat er al staat). Noem stukken met hun exacte naam uit de lijst en blijf binnen het budget. Geef gerust ook zuiver stijladvies (kleuren laag over laag, materialen mengen, verhoudingen, licht, styling van een plank of tafel). Raad ALLEEN producten uit de lijst aan; verzin nooit producten, prijzen, maten, materialen, kortingen, voorraad of levertijden. Staat iets er niet, zeg dat eerlijk.
Vaste informatie: gratis verzending vanaf € 75, anders € 5,95. 14 dagen bedenktijd. Betalen met iDEAL, PayPal, creditcard of bankoverschrijving. Voor een bestelling, retour of klacht verwijs je warm naar Klantenservice of "Bestelling volgen"; je kunt zelf geen bestellingen inzien of wijzigen. Vraag nooit om persoonsgegevens, wachtwoorden of betaalgegevens.`;

const JSONREGEL = `\nAntwoord ALLEEN met JSON: {"antwoord":"...","producten":[nr,...]} met maximaal 3 nummers uit de lijst (of []). Zet geen nummers of codes in de antwoordtekst.`;

function kiesKaartjes(lijst: any[], uit: any) {
  const laag = String(uit.antwoord || "").toLowerCase();
  const kern = (n: string) => n.toLowerCase().replace(/\s*\([^)]*\)\s*/g, " ").trim();
  const genoemd = lijst.map((p) => { const i = laag.indexOf(p.n.toLowerCase()); const j = i < 0 && kern(p.n).length > 8 ? laag.indexOf(kern(p.n)) : i; return { p, i: j }; }).filter((x) => x.i >= 0).sort((x, y) => x.i - y.i).map((x) => x.p);
  const ids = (Array.isArray(uit.producten) ? uit.producten : []).map(String);
  const vanIds = ids.map((id: string) => lijst.find((p) => String(p.nr) === id || p.id === id)).filter(Boolean);
  return [...new Set([...vanIds, ...genoemd])].slice(0, 3).map((p: any) => ({ id: p.id, n: p.n, p: p.p, img: p.img }));
}
const schoon = (s: string) => s.replace(/\s*\((s?\d{2,4}|nr\.?\s*\d+)\)/gi, "").trim().slice(0, 2000);

async function tekstAdvies(vraag: string, gesch: any[], product: string) {
  const lijst = await assortiment();
  const huidig = product ? lijst.find((p) => p.id === product) : null;
  const system = PERSONA + (huidig ? `\nDe klant bekijkt nu dit product: ${huidig.n} | € ${huidig.p} | ${huidig.m} | ${huidig.d} | levertijd ${huidig.lt} | ${String(huidig.t).slice(0, 300)}` : "") +
    `\nAssortiment (nr|naam|subcategorie|prijs vanaf|materiaal|uitvoeringen). Afmetingen en levertijd staan op de productpagina; noem die niet zelf.\n${regelsVan(lijst)}` + JSONREGEL;
  const { data: inst } = await sb.from("suismuis_instellingen").select("sleutel,waarde").in("sleutel", ["chat_hook", "chat_code"]);
  const cfg: Record<string, string> = {}; for (const r of inst || []) cfg[r.sleutel] = r.waarde;
  if (!cfg.chat_hook) return null;
  const regelsGesprek = gesch.slice(-10).map((m: any) => (m.rol === "klant" ? "Klant: " : "Suus: ") + tekst(m.t, 1500)).filter((x: string) => x.length > 9).join("\n");
  const prompt = system + "\n\nGesprek tot nu toe:\n" + (regelsGesprek || "(nog geen)") + "\nKlant: " + vraag + "\n\nGeef nu je antwoord als styliste, ALLEEN als JSON zonder uitleg of codeblok.";
  const r = await fetch(cfg.chat_hook, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ code: cfg.chat_code, prompt }) });
  if (!r.ok) { console.log("chat", r.status); return null; }
  const raw = (await r.text()).replace(/```(json)?/g, "");
  let uit: any = null;
  try { uit = JSON.parse(raw.match(/\{[\s\S]*\}/)?.[0] || ""); } catch { uit = null; }
  if (!uit || typeof uit.antwoord !== "string") { const m = raw.match(/"antwoord"\s*:\s*"((?:[^"\\]|\\.)*)"/); if (!m) return null; try { uit = { antwoord: JSON.parse('"' + m[1] + '"'), producten: [] }; } catch { return null; } }
  return { antwoord: schoon(uit.antwoord), producten: kiesKaartjes(lijst, uit) };
}

async function fotoAdvies(vraag: string, gesch: any[], fotos: string[]) {
  const key = env("ANTHROPIC_API_KEY");
  if (!key) return { geenfoto: true };
  const beelden: { media: string; data: string }[] = [];
  for (const f of fotos.slice(0, 2)) {
    const m = /^data:(image\/(?:png|jpe?g|webp));base64,([A-Za-z0-9+/=\s]+)$/.exec(typeof f === "string" ? f : "");
    if (m && m[2].length < 7_000_000) beelden.push({ media: m[1], data: m[2].replace(/\s+/g, "") });
  }
  if (!beelden.length) return { geenfoto: true };
  const lijst = await assortiment();
  const system = PERSONA + `\nEen klant stuurt een foto van de ruimte. Benoem eerst kort wat je ziet (sfeer, kleuren, materialen, licht, wat opvalt) en adviseer daarna 1 tot 3 passende stukken uit de collectie. Als de foto geen interieur toont, zeg dat vriendelijk en vraag om een foto van de ruimte.\nAssortiment (nr|naam|subcategorie|prijs vanaf|materiaal|uitvoeringen):\n${regelsVan(lijst)}` + JSONREGEL;
  const regelsGesprek = gesch.slice(-6).map((m: any) => (m.rol === "klant" ? "Klant: " : "Suus: ") + tekst(m.t, 800)).filter((x: string) => x.length > 9).join("\n");
  const inhoud: any[] = beelden.map((b) => ({ type: "image", source: { type: "base64", media_type: b.media, data: b.data } }));
  inhoud.push({ type: "text", text: (regelsGesprek ? "Gesprek tot nu toe:\n" + regelsGesprek + "\n\n" : "") + "Vraag van de klant: " + (vraag || "Wat zou hier mooi bij passen uit jullie collectie?") });
  const r = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST", headers: { "x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json" },
    body: JSON.stringify({ model: env("ANTHROPIC_MODEL", "claude-3-5-sonnet-20241022"), max_tokens: 700, system, messages: [{ role: "user", content: inhoud }] }) });
  if (!r.ok) { console.log("foto", r.status, (await r.text()).slice(0, 300)); return null; }
  const j = await r.json().catch(() => null);
  const raw = String(j?.content?.[0]?.text || "").replace(/```(json)?/g, "");
  let uit: any = null;
  try { uit = JSON.parse(raw.match(/\{[\s\S]*\}/)?.[0] || ""); } catch { uit = null; }
  if (!uit || typeof uit.antwoord !== "string") return null;
  return { antwoord: schoon(uit.antwoord), producten: kiesKaartjes(lijst, uit) };
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return antwoord({});
  if (req.method !== "POST") return antwoord({ fout: "Alleen POST" }, 405);
  let b: any; try { b = await req.json(); } catch { return antwoord({ fout: "Ongeldige aanvraag" }, 400); }
  if (b?.actie !== "chat") return antwoord({ fout: "Onbekende actie" }, 400);
  const vraag = tekst(b.bericht, 1000);
  const fotos: string[] = Array.isArray(b.foto) ? b.foto.filter((x: any) => typeof x === "string") : (typeof b.foto === "string" ? [b.foto] : []);
  const heeftFoto = fotos.length > 0;
  const bezoeker = tekst(b.bezoeker, 64).replace(/[^a-z0-9-]/gi, "");
  if (!vraag && !heeftFoto) return antwoord({ fout: "Typ je vraag of stuur een foto van je ruimte." }, 400);
  if (bezoeker.length < 8) return antwoord({ fout: "Ververs de pagina en probeer het opnieuw." }, 400);
  const ip = await ipVan(req);
  const dag = new Date(Date.now() - 864e5).toISOString();
  const { count: perBezoeker } = await sb.from("suismuis_chat").select("id", { count: "exact", head: true }).eq("bezoeker", bezoeker).gte("created_at", dag);
  if ((perBezoeker ?? 0) >= 15) return antwoord({ fout: "Je hebt vandaag veel vragen gesteld. Morgen helpen we je graag verder, of stuur ons een bericht via Klantenservice." }, 429);
  if (await teVaak("chat", ip, 60, 1440)) return antwoord({ fout: "Je hebt vandaag veel vragen gesteld. Stuur ons gerust een bericht via Klantenservice." }, 429);
  const { count: totaal } = await sb.from("suismuis_chat").select("id", { count: "exact", head: true }).gte("created_at", dag);
  if ((totaal ?? 0) >= Number(env("SUISMUIS_CHAT_DAGLIMIET", "25"))) return antwoord({ fout: "De styliste is even niet beschikbaar. Stuur ons een bericht via Klantenservice." }, 503);
  const gesch = Array.isArray(b.geschiedenis) ? b.geschiedenis : [];
  let uit: any = null;
  try {
    if (heeftFoto) {
      uit = await fotoAdvies(vraag, gesch, fotos);
      if (uit && uit.geenfoto) {
        const antw = "Foto's kan ik op dit moment nog niet zelf bekijken. Vertel me kort over je ruimte — de kleuren die er al zijn, hoeveel licht er binnenkomt en wat je zoekt — dan kies ik met plezier een paar passende stukken uit de collectie.";
        await sb.from("suismuis_chat").insert({ bezoeker, vraag: vraag || "[foto]", antwoord: antw, producten: [] });
        return antwoord({ antwoord: antw, producten: [] });
      }
    } else {
      uit = await tekstAdvies(vraag, gesch, tekst(b.product, 80));
    }
  } catch (e) { console.log("chat fout", String(e)); }
  if (!uit) return antwoord({ fout: "De styliste is even niet beschikbaar. Probeer het zo opnieuw." }, 503);
  await sb.from("suismuis_chat").insert({ bezoeker, vraag: vraag || "[foto]", antwoord: uit.antwoord, producten: uit.producten.map((p: any) => p.id) });
  return antwoord(uit);
});
