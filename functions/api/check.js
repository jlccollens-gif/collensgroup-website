// Gratis website-check van Collens Group (Cloudflare Pages Function: /api/check?url=...)
// Haalt de homepage van een site op en controleert de basis: HTTPS, snelheid, mobiel,
// Google-basis (titel, omschrijving, kop, alt-teksten, gestructureerde gegevens) en contact.
// Geen sleutels nodig. Alleen publieke pagina's, alleen GET, met tijdslimiet.

const TOEGESTAAN = [/^https:\/\/(www\.)?collensgroup\.com$/, /^https:\/\/[a-z0-9-]+\.collensgroup-website\.pages\.dev$/, /^https:\/\/collensgroup-website\.pages\.dev$/];
const MAX_BYTES = 3_000_000;

function cors(origin) {
  const ok = TOEGESTAAN.some(r => r.test(origin || ""));
  return { "Access-Control-Allow-Origin": ok ? origin : "https://collensgroup.com", "Vary": "Origin", "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" };
}

function normaliseer(invoer) {
  let s = String(invoer || "").trim();
  if (!s) return null;
  if (!/^https?:\/\//i.test(s)) s = "https://" + s;
  let u;
  try { u = new URL(s); } catch { return null; }
  if (!/^https?:$/.test(u.protocol)) return null;
  const h = u.hostname.toLowerCase();
  // Geen interne adressen, IP-adressen of hosts zonder punt.
  if (!h.includes(".") || /^(\d+\.){3}\d+$/.test(h) || h.includes(":") || /(^|\.)(localhost|local|internal|test|example)$/.test(h)) return null;
  u.hash = "";
  return u;
}

const tel = (re, s) => (s.match(re) || []).length;
const eerste = (re, s) => { const m = s.match(re); return m ? m[1].replace(/\s+/g, " ").trim() : ""; };

export async function onRequestOptions({ request }) {
  return new Response(null, { headers: { ...cors(request.headers.get("Origin")), "Access-Control-Allow-Methods": "GET", "Access-Control-Max-Age": "86400" } });
}

export async function onRequestGet({ request }) {
  const headers = cors(request.headers.get("Origin"));
  const doel = normaliseer(new URL(request.url).searchParams.get("url"));
  if (!doel) return new Response(JSON.stringify({ fout: "Vul een geldig webadres in, bijvoorbeeld jouwbedrijf.nl." }), { status: 400, headers });

  const start = Date.now();
  let res, html = "", httpsWerkt = false;
  try {
    const https = new URL(doel); https.protocol = "https:";
    res = await fetch(https.toString(), { redirect: "follow", headers: { "User-Agent": "Mozilla/5.0 (compatible; CollensGroupWebsiteCheck/1.0; +https://collensgroup.com/website-check)", "Accept": "text/html" }, signal: AbortSignal.timeout(12000) });
    httpsWerkt = res.url.startsWith("https://");
  } catch {
    try {
      res = await fetch(doel.toString(), { redirect: "follow", headers: { "User-Agent": "Mozilla/5.0 (compatible; CollensGroupWebsiteCheck/1.0)" }, signal: AbortSignal.timeout(12000) });
    } catch {
      return new Response(JSON.stringify({ fout: "We konden deze website niet bereiken. Klopt het adres?" }), { status: 200, headers });
    }
  }
  const ttfb = Date.now() - start;
  const buf = await res.arrayBuffer();
  const bytes = buf.byteLength;
  html = new TextDecoder("utf-8", { fatal: false }).decode(buf.slice(0, MAX_BYTES));
  const totaal = Date.now() - start;
  const kop = html.slice(0, 200000);

  const titel = eerste(/<title[^>]*>([\s\S]*?)<\/title>/i, kop);
  const omschrijving = eerste(/<meta[^>]+name=["']description["'][^>]*content=["']([^"']*)["']/i, kop) || eerste(/<meta[^>]+content=["']([^"']*)["'][^>]*name=["']description["']/i, kop);
  const viewport = /<meta[^>]+name=["']viewport["']/i.test(kop);
  const h1 = tel(/<h1[\s>]/gi, html);
  const imgs = tel(/<img\b/gi, html);
  const zonderAlt = (html.match(/<img\b[^>]*>/gi) || []).filter(t => !/\balt=["'][^"']+["']/i.test(t)).length;
  const ld = /application\/ld\+json/i.test(html);
  const og = /property=["']og:image["']/i.test(kop);
  const noindex = /<meta[^>]+name=["']robots["'][^>]*content=["'][^"']*noindex/i.test(kop);
  const tel_ = /href=["']tel:/i.test(html);
  const mail = /href=["']mailto:/i.test(html);
  const formulier = /<form\b/i.test(html);
  const whatsapp = /wa\.me\/|api\.whatsapp\.com/i.test(html);
  const scripts = tel(/<script\b/gi, html);
  const lang = eerste(/<html[^>]+lang=["']([^"']+)["']/i, kop);
  const zichtbaar = html.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>|<[^>]+>/gi, " ").replace(/\s+/g, " ").trim().length;
  const spa = zichtbaar < 400 && scripts > 0;
  const cms = /wp-content|wp-includes/i.test(html) ? "WordPress" : /cdn\.shopify|Shopify\.theme/i.test(html) ? "Shopify" : /wix\.com|wixstatic/i.test(html) ? "Wix" : /squarespace/i.test(html) ? "Squarespace" : /webflow/i.test(html) ? "Webflow" : /jimdo/i.test(html) ? "Jimdo" : "";

  // Punten per onderdeel (0–100), simpele en uitlegbare regels.
  const pSnel = Math.max(0, Math.min(100, Math.round(100 - Math.max(0, ttfb - 400) / 25 - Math.max(0, bytes / 1024 - 500) / 30)));
  const pMobiel = viewport ? 100 : 20;
  let pGoogle = 0;
  pGoogle += titel && titel.length >= 15 && titel.length <= 65 ? 25 : titel ? 12 : 0;
  pGoogle += omschrijving && omschrijving.length >= 70 && omschrijving.length <= 170 ? 25 : omschrijving ? 12 : 0;
  pGoogle += h1 === 1 ? 20 : h1 > 1 ? 10 : 0;
  pGoogle += imgs === 0 ? 10 : Math.round(10 * (1 - zonderAlt / imgs));
  pGoogle += ld ? 10 : 0;
  pGoogle += og ? 5 : 0;
  pGoogle += lang ? 5 : 0;
  if (noindex) pGoogle = Math.min(pGoogle, 10);
  const pContact = spa ? 50 : Math.min(100, (tel_ ? 35 : 0) + (mail ? 20 : 0) + (formulier ? 30 : 0) + (whatsapp ? 15 : 0));
  const pVeilig = httpsWerkt ? 100 : 0;
  const score = Math.round(pSnel * 0.25 + pMobiel * 0.2 + pGoogle * 0.3 + pContact * 0.15 + pVeilig * 0.1);

  const punten = [];
  if (!httpsWerkt) punten.push("De site opent niet veilig via https. Browsers tonen dan 'Niet veilig' en Google waardeert dat lager.");
  if (ttfb > 1200) punten.push(`De server reageert traag (${(ttfb / 1000).toFixed(1)} s voor de eerste reactie). Bezoekers haken vaak af als een pagina langer dan een paar seconden laadt.`);
  if (bytes > 1500 * 1024) punten.push(`De homepage is zwaar (${(bytes / 1048576).toFixed(1)} MB HTML). Dat maakt de site traag op mobiel.`);
  if (!viewport) punten.push("De site heeft geen mobiele instelling (viewport). Op een telefoon wordt alles klein en moet je inzoomen.");
  if (!titel) punten.push("De pagina heeft geen titel voor Google."); else if (titel.length > 65) punten.push("De paginatitel is te lang; Google kapt hem af in de zoekresultaten.");
  if (!omschrijving) punten.push("Er is geen omschrijving (meta description). Google kiest dan zelf een stukje tekst, vaak niet het beste.");
  if (h1 === 0) punten.push("De pagina heeft geen hoofdkop (H1). Google en bezoekers zien minder goed waar de pagina over gaat."); else if (h1 > 1) punten.push(`Er staan ${h1} hoofdkoppen (H1) op de pagina; één duidelijke hoofdkop werkt beter.`);
  if (imgs && zonderAlt) punten.push(`${zonderAlt} van de ${imgs} afbeeldingen hebben geen beschrijving (alt-tekst). Die mist Google en mensen met een schermlezer.`);
  if (!ld) punten.push("Er staan geen gestructureerde gegevens op de pagina (bijvoorbeeld bedrijfsnaam, adres, openingstijden). Daarmee val je beter op in Google.");
  if (noindex) punten.push("Let op: de pagina staat op 'noindex'. Google neemt hem dan niet op in de zoekresultaten.");
  if (spa) punten.push("De inhoud van de pagina verschijnt pas nadat JavaScript is geladen. Google en trage telefoons zien dan eerst een lege of halve pagina.");
  if (!spa && !tel_ && !whatsapp) punten.push("Er is geen nummer dat je op je telefoon met één tik kunt bellen of appen.");
  if (!spa && !formulier) punten.push("Er is geen contact- of offerteformulier op de homepage.");

  return new Response(JSON.stringify({
    url: res.url, score, onderdelen: { snelheid: pSnel, mobiel: pMobiel, google: pGoogle, contact: pContact, veilig: pVeilig },
    meting: { ttfb, totaal, kb: Math.round(bytes / 1024), titel, omschrijving, h1, afbeeldingen: imgs, zonderAlt, scripts, cms, spa, status: res.status },
    punten
  }), { headers });
}
