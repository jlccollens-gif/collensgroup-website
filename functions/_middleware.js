// Collens Group: één Cloudflare Pages-project, meerdere sites.
// - collensgroup.com en *.pages.dev: gewone site.
// - collensgroup.com/live-suismuis/...: voorvertoning van de live webshop van Suismuis (noindex).
// - elk ander domein dat aan dit project is gekoppeld (Kims eigen domein): de webshop van Suismuis Home,
//   zonder conceptwatermerk, met canonical, robots.txt en sitemap op dat domein.
const EIGEN = /(^|\.)collensgroup\.com$|\.pages\.dev$|^localhost$|^127\.0\.0\.1$/;
// Tijdelijk offline gezet (omkeerbaar): deze hosts krijgen een "binnenkort weer online"-pagina
// i.p.v. de webshop. De shop, database en bestellingen blijven ongemoeid. Leeg maken = weer online.
const OFFLINE = new Set([]);
const BRON = "/concept/suismuis";
const VOORVERTONING = "/live-suismuis";
const PAGINAS = ["index.html", "shop.html", "over.html", "journal.html", "klantenservice.html", "winkelmand.html", "favorieten.html", "bestelling.html"];
// losse, uitgebreide journal-artikelen (eigen vindbare pagina's) voor de sitemap
const JOURNAL = ["journal-kerstcadeaus-voor-in-huis.html", "journal-warm-minimalisme-woontrends-2027.html", "journal-hygge-knus-huis-winter.html", "journal-kersttafel-dekken.html", "journal-vloerkleed-maat-kiezen.html"];

class Weg { element(e) { e.remove(); } }
class Titel { text(t) { if (t.text.includes(" (concept)")) t.replace(t.text.replace(" (concept)", "")); } }
class Inhoud { constructor(van, naar) { this.van = van; this.naar = naar; } element(e) { const c = e.getAttribute("content"); if (c && c.includes(this.van)) e.setAttribute("content", c.replace(this.van, this.naar)); } }
class Kop { constructor(html) { this.html = html; } element(e) { e.append(this.html, { html: true }); } }
class Zet { constructor(tekst) { this.tekst = tekst; } element(e) { e.setInnerContent(this.tekst); } }
class Attr { constructor(naam, waarde) { this.naam = naam; this.waarde = waarde; } element(e) { e.setAttribute(this.naam, this.waarde); } }
class Binnen { constructor(html) { this.html = html; } element(e) { e.setInnerContent(this.html, { html: true }); } }
const esc = (t) => String(t || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const kort = (t, n) => { t = String(t || "").replace(/\s+/g, " ").trim(); if (t.length <= n) return t; t = t.slice(0, n - 1); return t.slice(0, t.lastIndexOf(" ")) + "…"; };
const eur = (p) => "€ " + Number(p).toFixed(2).replace(".", ",");
// Vaste categorieteksten (SEO + koper-informatie), alleen feiten uit de collectie
const SLOT = "<p>Gratis verzending vanaf € 75 naar Nederland en België. Betalen met iDEAL, Bancontact of creditcard, en je hebt 14 dagen bedenktijd.</p>";
const CAT_TEKST = {
  meubels: ["Rustige meubels in natuurlijke materialen", "<p>De meubels van Suismuis Home zijn tijdloze stukken in bouclé, linnen-look, rotan en massief hout. Je vindt hier eetkamerstoelen, fauteuils, banken, bankjes en tafels in crème, beige en warme houttinten.</p><p>Alles is uitgekozen om met elkaar te combineren. Zo bouw je stap voor stap een samenhangend interieur op, zonder dat het druk wordt.</p>"],
  woonaccessoires: ["Woonaccessoires die rust brengen", "<p>Spiegels, vazen, bloempotten, kandelaars en wanddecoratie in zachte, aardse tinten. Denk aan vazen van travertin, keramiek en ruwe klei, rotan en houten spiegels en handgeschilderde structuurschilderijen.</p><p>Groepeer een paar stukken in oneven aantallen, bijvoorbeeld een vaas, een schaal en een kaars, voor een rustig en natuurlijk geheel.</p>"],
  lampen: ["Lampen voor warm, zacht licht", "<p>Hanglampen van rotan, rijstpapier, hennep, travertin en keramiek, wandlampen van bamboe en een houten vloerlamp met stoffen kap. Natuurlijke materialen filteren het licht en geven een warme gloed in de woonkamer, eetkamer of slaapkamer.</p>"],
  textiel: ["Textiel in zachte, natuurlijke stoffen", "<p>Sierkussens in chenille en linnen-look, plaids van katoenen mousseline, beddengoed van gewassen linnen en vitrage in een linnen-look. Textiel is de snelste manier om een kamer warmer en zachter te maken.</p>"],
  servies: ["Servies en tafelgoed voor een mooie tafel", "<p>Stoneware servies in crème en beige, serveerplanken en schalen van acaciahout, linnen servetten en gevlochten placemats. Stukken die je elke dag gebruikt en die ook op een gedekte tafel mooi staan.</p>"],
  vloerkleden: ["Vloerkleden", "<p>Vloerkleden in rustige, natuurlijke tinten die een ruimte meteen warmer en stiller maken.</p>"],
  kerst: ["Kerst in warme, natuurlijke tinten", "<p>Kerstversiering die past bij een rustig interieur: natuurlijke materialen en zachte tinten in plaats van felle kleuren.</p>"],
};
class Na { constructor(html) { this.html = html; } element(e) { e.after(this.html, { html: true }); } }

let SEO = null, SEO_T = 0;
async function seo(env, url) {
  if (SEO && Date.now() - SEO_T < 300000) return SEO;
  try { const r = await env.ASSETS.fetch(new Request(new URL(BRON + "/assets/seo.json", url))); if (r.ok) { SEO = await r.json(); SEO_T = Date.now(); } } catch (e) {}
  return SEO || { producten: {}, cats: [] };
}

// Live prijzen/namen (Kims aanpassingen) en voorraad, zodat productpagina's exact dezelfde prijs en beschikbaarheid tonen als de Google-feed
let LIVE = null, LIVE_T = 0;
async function liveData() {
  if (LIVE && Date.now() - LIVE_T < 300000) return LIVE;
  const API = "https://eyrfizayagcwaxbxyeuh.supabase.co/functions/v1/suismuis";
  const post = (actie) => fetch(API, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ actie }) }).then((r) => r.json()).catch(() => null);
  const [prod, vr] = await Promise.all([post("producten"), post("voorraad")]);
  if (!prod && !vr) return LIVE || { ov: {}, uit: new Set(), extra: new Set(), ok: false };
  LIVE = { ov: (prod && prod.site && prod.site.producten) || {}, uit: new Set(((vr && vr.uitverkocht) || []).map(Number)), extra: new Set(((prod && prod.producten) || []).map((x) => x && x.id).filter(Boolean)), ok: !!prod };
  LIVE_T = Date.now();
  return LIVE;
}

export async function onRequest(ctx) {
  const { request, env, next } = ctx;
  const url = new URL(request.url);
  if (OFFLINE.has(url.hostname.toLowerCase())) {
    const pagina = `<!doctype html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Suismuis Home — binnenkort weer online</title><style>:root{color-scheme:light}*{margin:0;box-sizing:border-box}body{min-height:100vh;display:grid;place-items:center;padding:2rem;font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:#f4efe9;color:#3a332c}main{max-width:30rem;text-align:center}h1{font-size:1.7rem;font-weight:600;letter-spacing:.01em;margin-bottom:.9rem}p{font-size:1.02rem;line-height:1.6;color:#6b6157}.m{margin-top:1.6rem;font-size:.86rem;color:#9a8f82}</style></head><body><main><h1>Suismuis&nbsp;Home</h1><p>Onze webshop krijgt op dit moment een flinke opfrisbeurt. We zijn binnenkort weer online met een vernieuwde winkel.</p><p class="m">Vragen? Mail naar info@suismuishome.com</p></main></body></html>`;
    return new Response(pagina, {
      status: 503,
      headers: {
        "content-type": "text/html; charset=utf-8",
        "x-robots-tag": "noindex, nofollow",
        "retry-after": "604800",
        "cache-control": "no-store",
      },
    });
  }
  const eigen = EIGEN.test(url.hostname);
  let basis;
  if (eigen) {
    if (url.pathname !== VOORVERTONING && !url.pathname.startsWith(VOORVERTONING + "/")) return next();
    basis = VOORVERTONING;
  } else {
    if (url.hostname.startsWith("www.")) { url.hostname = url.hostname.slice(4); return Response.redirect(url.toString(), 301); }
    basis = "";
  }
  const live = !eigen;
  let rest = url.pathname.slice(basis.length);
  if (rest === "") return Response.redirect(url.origin + basis + "/" + url.search, 301);
  if (rest.startsWith("/api/") || rest.startsWith("/concept/") || rest.startsWith("/functions/")) return new Response("Niet gevonden", { status: 404 });

  // IndexNow: eigenaarsbewijs voor suismuishome.com (snelle herindexering via Bing/IndexNow)
  if (live && rest === "/aceaa1aae33f492c9fc3bb575567f4a2.txt")
    return new Response("aceaa1aae33f492c9fc3bb575567f4a2", { headers: { "content-type": "text/plain; charset=utf-8" } });
  if (live && rest === "/robots.txt")
    return new Response(`User-agent: *\nAllow: /\nDisallow: /beheer\nDisallow: /afrekenen\nDisallow: /winkelmand\nDisallow: /bestelling\nDisallow: /account\nSitemap: ${url.origin}/sitemap.xml\n`, { headers: { "content-type": "text/plain; charset=utf-8" } });
  if (live && rest === "/sitemap.xml") {
    const c = await env.ASSETS.fetch(new Request(new URL(BRON + "/assets/catalogus.json", url)));
    const L = await liveData();
    // Geen door Kim verwijderde producten in de sitemap (die geven 404); wel producten die zij via het beheer toevoegde
    const ids = (c.ok ? Object.keys((await c.json()).producten || {}) : []).filter((id) => !(L.ov[id] || {}).weg);
    for (const id of (L.extra || [])) if (!ids.includes(id) && !(L.ov[id] || {}).weg) ids.push(id);
    const S = await seo(env, url);
    const catl = [];
    (S.cats || []).forEach((c) => { catl.push("/shop?cat=" + c[0]); c[2].forEach((x) => catl.push("/shop?cat=" + c[0] + "&sub=" + x[0])); });
    const locs = ["/", ...PAGINAS.slice(1, 5).map((p) => "/" + p.slice(0, -5)), ...JOURNAL.map((p) => "/" + p.slice(0, -5)), ...catl, ...ids.map((id) => "/product?p=" + encodeURIComponent(id))];
    const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${locs.map((l) => `<url><loc>${url.origin}${l.replace(/&/g, "&amp;")}</loc></url>`).join("\n")}\n</urlset>\n`;
    return new Response(xml, { headers: { "content-type": "application/xml; charset=utf-8", "cache-control": "public, max-age=3600" } });
  }

  // Google Merchant Center-productfeed (gratis Shopping-vermeldingen); prijzen en zichtbaarheid zoals in de winkel, inclusief Kims aanpassingen
  if (live && rest === "/google-feed.xml") {
    const API = "https://eyrfizayagcwaxbxyeuh.supabase.co/functions/v1/suismuis";
    const post = (actie) => fetch(API, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ actie }) }).then((r) => r.json()).catch(() => ({}));
    const [cat, sc, prod, vr] = await Promise.all([
      env.ASSETS.fetch(new Request(new URL(BRON + "/assets/catalogus.json", url))).then((r) => (r.ok ? r.json() : {})).catch(() => ({})),
      env.ASSETS.fetch(new Request(new URL(BRON + "/assets/scouting.js", url))).then((r) => (r.ok ? r.text() : "")).catch(() => ""),
      post("producten"), post("voorraad"),
    ]);
    let lijst = []; try { lijst = JSON.parse(sc.slice(sc.indexOf("["), sc.lastIndexOf("]") + 1)); } catch (e) {}
    const toegestaan = new Set(Object.keys(cat.producten || {}));
    const ov = (prod.site && prod.site.producten) || {}, uit = new Set((vr.uitverkocht || []).map(Number));
    const alle = lijst.filter((p) => toegestaan.has(p.id)).concat(prod.producten || []);
    const x = (v) => String(v == null ? "" : v).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    const abs = (u) => (/^https?:/.test(u) ? u : url.origin + "/" + String(u).replace(/^\//, ""));
    const items = [];
    for (const p of alle) {
      const o = ov[p.id] || {};
      if (o.weg || !p.id) continue;
      const prijs = Number(o.p || p.p), naam = o.n || p.n, fotos = (p.u || []).filter(Boolean);
      if (!(prijs > 0) || !naam || !fotos.length) continue;
      // alleen de kleinste maat is direct te bestellen (andere maten op aanvraag): feed toont precies die maat en prijs
      const maat = (p.maten && p.maten.length) ? String(p.maten[0]).replace(/\s*cm$/i, "") + " cm" : "";
      const titel = (maat ? naam + " – " + maat : naam).slice(0, 150);
      const besch = ([p.t, p.m].filter(Boolean).join(" ") + (maat ? " Afmeting: " + maat + ". Andere maten op aanvraag." : (p.d ? " " + p.d : ""))).trim().slice(0, 4900) || naam;
      const verzend = prijs >= Number(cat.gratis || 75) ? 0 : Number(cat.verzend || 5.95);
      const ship = ["NL", "BE"].map((l) => `<g:shipping><g:country>${l}</g:country><g:service>Standaard</g:service><g:price>${verzend.toFixed(2)} EUR</g:price></g:shipping>`).join("");
      items.push(`<item><g:id>${x(p.id)}</g:id><title>${x(titel)}</title>`+(maat ? `<g:size>${x(maat)}</g:size>` : "")+ship+`<description>${x(besch)}</description><link>${x(url.origin + "/product?p=" + encodeURIComponent(p.id))}</link><g:image_link>${x(abs(fotos[0]))}</g:image_link>${fotos.slice(1, 10).map((u) => `<g:additional_image_link>${x(abs(u))}</g:additional_image_link>`).join("")}<g:price>${prijs.toFixed(2)} EUR</g:price><g:availability>${uit.has(Number(p.nr)) ? "out_of_stock" : "in_stock"}</g:availability><g:condition>new</g:condition><g:brand>Suismuis Home</g:brand><g:identifier_exists>no</g:identifier_exists>${p.s ? `<g:product_type>${x((p.c || "") + " > " + p.s)}</g:product_type>` : ""}</item>`);
    }
    const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0"><channel><title>Suismuis Home</title><link>${url.origin}</link><description>Warme, tijdloze woonaccessoires</description>\n${items.join("\n")}\n</channel></rss>\n`;
    return new Response(xml, { headers: { "content-type": "application/xml; charset=utf-8", "cache-control": "public, max-age=1800" } });
  }

  // Eén url per pagina: de site linkt zonder .html (zoals Cloudflare Pages); .html-varianten sturen we permanent door
  if (live && (request.method === "GET" || request.method === "HEAD") && rest.endsWith(".html")) {
    const schoon = rest === "/index.html" ? "/" : rest.slice(0, -5);
    return new Response(null, { status: 301, headers: { location: basis + schoon + url.search } });
  }
  let doel = BRON + rest;
  if (doel.endsWith("/index.html")) doel = doel.slice(0, -10);
  else if (doel.endsWith(".html")) doel = doel.slice(0, -5);
  const res = await env.ASSETS.fetch(new Request(new URL(doel + url.search, url), { method: request.method === "HEAD" ? "HEAD" : "GET", headers: request.headers }));

  if (res.status >= 300 && res.status < 400) {
    const loc = res.headers.get("location");
    if (loc) {
      const l = new URL(loc, url);
      if (l.pathname.startsWith(BRON)) l.pathname = basis + l.pathname.slice(BRON.length);
      return new Response(null, { status: res.status, headers: { location: l.pathname + l.search } });
    }
    return res;
  }

  const h = new Headers(res.headers);
  if (live) {
    h.delete("x-robots-tag");
    if (/^\/(img|assets)\//.test(rest)) h.set("cache-control", url.search.includes("v=") || rest.startsWith("/img/") ? "public, max-age=604800" : "public, max-age=300");
    if (/^\/(beheer|afrekenen|bestelling|winkelmand|account)(\.html)?$/.test(rest)) h.set("x-robots-tag", "noindex");
  } else h.set("x-robots-tag", "noindex, nofollow");
  const uit = new Response(res.body, { status: res.status, statusText: res.statusText, headers: h });
  if (!(h.get("content-type") || "").includes("text/html")) return uit;

  let pad = rest === "/" ? "/" : rest;
  if (pad === "/index.html" || pad === "/index") pad = "/";
  else if (pad !== "/" && !/\.[a-z0-9]+$/i.test(pad)) pad += ".html";
  const p = url.searchParams.get("p");
  const S = (pad === "/product.html" || pad === "/shop.html" || pad === "/") ? await seo(env, url) : null;
  let prod = pad === "/product.html" && p && S ? S.producten[p] : null;
  let opVoorraad = true;
  if (prod) {
    const L = await liveData();
    const o = L.ov[p] || {};
    prod = Object.assign({}, prod, o.p ? { p: Number(o.p) } : {}, o.n ? { n: o.n } : {});
    const nr = Number((String(p).match(/^s(\d+)/) || [])[1]);
    opVoorraad = !(nr && L.uit.has(nr));
  }
  // Onbekend of door Kim verwijderd product: echte 404 + noindex in plaats van een lege pagina met status 200 (Search Console: soft 404 / dubbele canonical).
  // Producten die Kim via het beheer toevoegde staan niet in seo.json maar wel in de live lijst; die blijven 200. Bij een storing van de live data: niets veranderen.
  let gone = false;
  if (live && pad === "/product.html" && p) {
    const L = await liveData();
    if ((L.ov[p] || {}).weg) gone = true;
    else if (!prod && L.ok && !L.extra.has(p)) gone = true;
  }
  let cat = pad === "/shop.html" && S ? (S.cats || []).find((c) => c[0] === url.searchParams.get("cat")) : null;
  const sub = cat ? cat[2].find((x) => x[0] === url.searchParams.get("sub")) : null;
  let zoek = "";
  if (pad === "/product.html" && p) zoek = "?p=" + encodeURIComponent(p);
  if (cat) zoek = "?cat=" + cat[0] + (sub ? "&sub=" + sub[0] : "");
  const canon = url.origin + basis + (live ? pad.replace(/\.html$/, "") : pad) + zoek;
  let rw = new HTMLRewriter()
    .on(".alleen-concept", new Weg())
    .on('meta[name="generator"]', new Weg())
    .on("title", new Titel())
    .on('meta[property="og:title"]', new Inhoud(" (concept)", ""))
    .on('meta[property="og:image"]', new Inhoud("https://collensgroup.com" + BRON, url.origin + basis))
    .on("head", new Kop(`<link rel="canonical" href="${canon.replace(/"/g, "&quot;")}"><meta property="og:url" content="${canon.replace(/"/g, "&quot;")}">`));
  if (live) rw = rw.on('meta[name="robots"]', new Weg());
  // Pinterest-websiteclaim voor Kims eigen Pinterest-account (suismuishome), alleen op haar eigen domein
  if (live) rw = rw.on("head", new Kop('<meta name="p:domain_verify" content="f9528feb76d8d67aa2c41f147a7c1358">'));
  const abs = (pad2) => url.origin + basis + "/" + pad2;
  if (prod) {
    const titel = prod.n + " – " + eur(prod.p) + " | Suismuis Home";
    const oms = kort(prod.t + " " + prod.m, 155);
    // Verzending en retour volgens de winkelvoorwaarden: € 5,95, gratis vanaf € 75 (NL en BE), levertijd 8–15 werkdagen, 14 dagen bedenktijd, retour per post
    const lt = String(prod.lt || "").match(/(\d+)\D+(\d+)/), ltMin = lt ? Number(lt[1]) : 8, ltMax = lt ? Number(lt[2]) : 15;
    const kosten = prod.p >= Number((S && S.gratis) || 75) ? 0 : Number((S && S.verzend) || 5.95);
    const verzendLd = ["NL", "BE"].map((land) => ({ "@type": "OfferShippingDetails", shippingRate: { "@type": "MonetaryAmount", value: kosten.toFixed(2), currency: "EUR" }, shippingDestination: { "@type": "DefinedRegion", addressCountry: land },
      deliveryTime: { "@type": "ShippingDeliveryTime", businessDays: { "@type": "OpeningHoursSpecification", dayOfWeek: ["https://schema.org/Monday", "https://schema.org/Tuesday", "https://schema.org/Wednesday", "https://schema.org/Thursday", "https://schema.org/Friday"] }, handlingTime: { "@type": "QuantitativeValue", minValue: 0, maxValue: 0, unitCode: "DAY" }, transitTime: { "@type": "QuantitativeValue", minValue: ltMin, maxValue: ltMax, unitCode: "DAY" } } }));
    const retourLd = { "@type": "MerchantReturnPolicy", applicableCountry: ["NL", "BE"], returnPolicyCategory: "https://schema.org/MerchantReturnFiniteReturnWindow", merchantReturnDays: 14, returnMethod: "https://schema.org/ReturnByMail" };
    const ld = [{ "@context": "https://schema.org", "@type": "Product", name: prod.n, image: [abs(prod.img)], description: kort(prod.t + " " + prod.m, 500), brand: { "@type": "Brand", name: "Suismuis Home" }, category: prod.cn + (prod.sn ? " > " + prod.sn : ""),
      offers: { "@type": "Offer", url: canon, priceCurrency: "EUR", price: prod.p.toFixed(2), availability: opVoorraad ? "https://schema.org/InStock" : "https://schema.org/OutOfStock", itemCondition: "https://schema.org/NewCondition", seller: { "@type": "Organization", name: "Suismuis Home" }, shippingDetails: verzendLd, hasMerchantReturnPolicy: retourLd } },
      { "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: [{ "@type": "ListItem", position: 1, name: "Home", item: abs("") }, { "@type": "ListItem", position: 2, name: prod.cn, item: abs("shop?cat=" + prod.c) }].concat(prod.sn ? [{ "@type": "ListItem", position: 3, name: prod.sn, item: abs("shop?cat=" + prod.c + "&sub=" + prod.s) }] : []) }];
    rw = rw.on("title", new Zet(titel)).on('meta[name="description"]', new Attr("content", oms)).on('meta[property="og:title"]', new Attr("content", titel))
      .on('meta[property="og:description"]', new Attr("content", oms)).on('meta[property="og:image"]', new Attr("content", abs(prod.img)))
      .on("head", new Kop('<script type="application/ld+json">' + JSON.stringify(ld).replace(/</g, "\\u003c") + "</script>"))
      .on("#pdp", new Binnen('<div class="galerij"><div class="hoofd"><img src="' + esc(prod.img) + '" alt="' + esc(prod.n) + '" width="1200" height="1500"></div></div><div class="pdp-info"><nav class="kruimel" aria-label="Kruimelpad"><a href="./">Home</a><span>/</span><a href="shop?cat=' + esc(prod.c) + '">' + esc(prod.cn) + "</a></nav><h1>" + esc(prod.n) + '</h1><div class="prijs">' + (prod.ma ? "vanaf " : "") + esc(eur(prod.p)) + "</div><p>" + esc(prod.t) + "</p><p>" + esc(prod.m) + "</p></div>"));
  } else if (cat) {
    const naam = sub ? sub[1] : cat[1];
    const titel = naam + (sub ? " – " + cat[1] : "") + " | Suismuis Home";
    const oms = kort(naam + " in warme, natuurlijke tinten bij Suismuis Home. Rustige, tijdloze stukken voor een sfeervol interieur, met gratis verzending vanaf € 75.", 155);
    rw = rw.on("title", new Zet(titel)).on('meta[name="description"]', new Attr("content", oms)).on('meta[property="og:title"]', new Attr("content", titel)).on('meta[property="og:description"]', new Attr("content", oms))
      .on("#shop-titel", new Zet(naam));
    const ct = CAT_TEKST[cat[0]];
    if (ct) rw = rw.on("#binnenkort", new Na('<div class="tekst" style="padding:48px 0 0;max-width:760px"><h2>' + esc(sub ? sub[1] + " – " + ct[0].toLowerCase() : ct[0]) + "</h2>" + ct[1] + SLOT + "</div>"));
    const kruim = [{ "@type": "ListItem", position: 1, name: "Home", item: abs("") }, { "@type": "ListItem", position: 2, name: cat[1], item: abs("shop?cat=" + cat[0]) }].concat(sub ? [{ "@type": "ListItem", position: 3, name: sub[1], item: canon }] : []);
    const ldc = [{ "@context": "https://schema.org", "@type": "CollectionPage", name: titel.replace(" | Suismuis Home", ""), url: canon, description: oms, isPartOf: { "@type": "WebSite", name: "Suismuis Home", url: abs("") } }, { "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: kruim }];
    rw = rw.on("head", new Kop('<script type="application/ld+json">' + JSON.stringify(ldc).replace(/</g, "\\u003c") + "</script>"));
  } else if (live && { "/shop.html": 1, "/over.html": 1, "/journal.html": 1, "/klantenservice.html": 1 }[pad]) {
    const naam = { "/shop.html": "Shop", "/over.html": "Over ons", "/journal.html": "Journal", "/klantenservice.html": "Klantenservice" }[pad];
    const bc = { "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: [{ "@type": "ListItem", position: 1, name: "Home", item: abs("") }, { "@type": "ListItem", position: 2, name: naam, item: canon }] };
    rw = rw.on("head", new Kop('<script type="application/ld+json">' + JSON.stringify(bc) + "</script>"));
  } else if (pad === "/" && live) {
    const org = { "@context": "https://schema.org", "@type": "Organization", name: "Suismuis Home", url: abs(""), logo: abs("img/logo-mono.png"), identifier: { "@type": "PropertyValue", propertyID: "KvK", value: "81799470" } };
    const site = { "@context": "https://schema.org", "@type": "WebSite", name: "Suismuis Home", url: abs("") };
    rw = rw.on("head", new Kop('<script type="application/ld+json">' + JSON.stringify([org, site]) + "</script>"));
  }
  const klaar = rw.transform(uit);
  if (gone) {
    const h404 = new Headers(klaar.headers);
    h404.set("x-robots-tag", "noindex");
    h404.set("cache-control", "public, max-age=300");
    return new Response(klaar.body, { status: 404, statusText: "Not Found", headers: h404 });
  }
  return klaar;
}
