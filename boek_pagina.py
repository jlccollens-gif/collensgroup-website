"""Boekenpagina's (reeks Claude AI Compleet).
- boeken.html: overzicht met omslagen, korte omschrijving (bewust weinig inhoud prijsgegeven) en links naar de webshop.
- boek-claude-voor-beginners.html: deel 1, herziene editie november 2026.
Feiten deel 1 (Gumroad, bijgewerkt 22-11-2026): €4,99, 106 pagina's, PDF + EPUB, 18 hoofdstukken, 17 figuren, 40 vragen, 7-dagenplan.
Deel 2 en 3 zijn gepubliceerd op Gumroad (22-11-2026).
"""
import json as _json
from boek import BOEK_URL

GUMROAD = BOEK_URL
WINKEL = "https://collens3.gumroad.com"
BOEK2_URL = "https://collens3.gumroad.com/l/programmeren-met-claude-ai"
BOEK3_URL = "https://collens3.gumroad.com/l/ondernemen-met-claude-ai"

# --- iDEAL-checkout (Mollie via de server-functie "collensgroup") ---
CG_API = "https://eyrfizayagcwaxbxyeuh.supabase.co/functions/v1/collensgroup"

# product-id -> (weergavenaam, prijs) voor de betaalpop-up
_KOOP_PROD = {
 "deel1": ("Deel 1 — Claude voor beginners", "4,99"),
 "deel2": ("Deel 2 — Programmeren met Claude AI", "4,99"),
 "deel3": ("Deel 3 — Ondernemen met Claude AI", "4,99"),
 "nl-leesboek": ("Claude, stap voor stap (het leesboek)", "4,99"),
 "nl-100-vragen": ("100 slimme AI-vragen", "4,99"),
}


def _koop(pid, label):
    """Knop die de iDEAL-betaalpop-up opent voor een product."""
    return f'<button type="button" class="knop geel" data-koop="{pid}">{label}</button>'


_KOOP_MAP_JS = _json.dumps({k: {"naam": v[0], "prijs": v[1]} for k, v in _KOOP_PROD.items()}, ensure_ascii=False)

_KOOP_CSS = (
 "<style>"
 ".koop-overlay{position:fixed;inset:0;background:rgba(20,22,30,.55);display:flex;align-items:center;justify-content:center;padding:18px;z-index:1000}"
 ".koop-overlay[hidden]{display:none}"
 ".koop-box{background:#fff;max-width:440px;width:100%;border-radius:16px;padding:26px 24px 24px;box-shadow:0 24px 60px rgba(0,0,0,.28);position:relative;max-height:92vh;overflow:auto}"
 ".koop-x{position:absolute;top:8px;right:12px;border:0;background:none;font-size:27px;line-height:1;cursor:pointer;color:#8a8f99}"
 ".koop-eyebrow{margin:0 0 2px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#9a7b2e;font-weight:700}"
 ".koop-box h3{margin:0 0 14px;font-size:21px}"
 ".koop-regel{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:12px 14px;background:#f7f4ec;border-radius:10px;margin-bottom:16px}"
 ".koop-regel strong{font-size:19px;white-space:nowrap}"
 "#koop-form label{display:block;font-size:14px;font-weight:600;margin-bottom:12px}"
 "#koop-form input[type=text],#koop-form input[type=email]{width:100%;margin-top:5px;padding:11px 12px;border:1px solid #d7d2c4;border-radius:9px;font-size:15px;font-weight:400;box-sizing:border-box;font-family:inherit}"
 "#koop-form input:focus{outline:2px solid #1f2430;outline-offset:0;border-color:#1f2430}"
 ".koop-lever{font-size:13px;color:#555;margin:-4px 0 14px}"
 ".koop-check{display:flex;gap:9px;align-items:flex-start;font-size:13px;font-weight:400;line-height:1.45}"
 ".koop-check input{margin-top:3px;flex:none}"
 ".koop-box label,.koop-box .koop-check span{color:#14213D}.koop-box input[type=text],.koop-box input[type=email],.koop-box textarea{background:#fff!important;color:#14213D!important;border:1px solid #C9D3E1!important}.koop-box input::placeholder,.koop-box textarea::placeholder{color:#8a93a6}.koop-cadeau summary::after{content:none!important}.koop-cadeau summary{list-style:none}.koop-cadeau summary::-webkit-details-marker{display:none}"
 ".koop-cadeau{border:1px dashed #E8B931;border-radius:10px;padding:8px 12px;margin:8px 0;font-size:14px}"
 ".koop-cadeau summary{cursor:pointer;font-weight:700}.koop-cadeau label{margin-top:8px}.koop-cadeau textarea{width:100%;min-height:60px;font:inherit;padding:8px;border-radius:8px;border:1px solid #C9D3E1}"

 ".koop-fout{background:#fde8e8;color:#9b1c1c;padding:9px 12px;border-radius:8px;font-size:14px;margin:6px 0 0}"
 ".koop-betaal{width:100%;margin-top:14px;font-size:16px;padding:13px}"
 ".koop-veilig{text-align:center;font-size:12px;color:#8a8f99;margin:10px 0 0}"
 ".koop-bedankt{position:fixed;left:0;right:0;bottom:0;z-index:1001;background:#143a2a;color:#fff;padding:14px 16px}"
 ".koop-bedankt-in{max-width:680px;margin:0 auto;position:relative;padding-right:28px;font-size:14px;line-height:1.5}"
 ".koop-bedankt a{color:#cdeadd}"
 ".koop-bedankt button{position:absolute;top:-4px;right:0;border:0;background:none;color:#fff;font-size:22px;cursor:pointer;line-height:1}"
 ".koop-coderij{display:flex;gap:8px;align-items:flex-end;margin-bottom:12px}"
 ".koop-coderij label{flex:1;margin-bottom:0}"
 ".koop-coderij input{text-transform:uppercase}"
 ".koop-codebtn{flex:none;padding:0 16px;border:1px solid #1f2430;background:#fff;color:#1f2430;border-radius:9px;font-size:14px;font-weight:600;cursor:pointer;height:44px}"
 ".koop-codebtn:disabled{opacity:.5;cursor:default}"
 ".koop-codeok{background:#e7f6ec;color:#1b6b3a;padding:9px 12px;border-radius:8px;font-size:14px;margin:0 0 12px;font-weight:600}"
 ".koop-oud{color:#8a8f99;text-decoration:line-through;font-size:15px;font-weight:400;margin-right:8px}"
 "</style>"
)

_KOOP_HTML = (
 '<div id="koop-modal" class="koop-overlay" hidden>'
 '<div class="koop-box" role="dialog" aria-modal="true" aria-labelledby="koop-titel">'
 '<button type="button" class="koop-x" aria-label="Sluiten" data-koop-sluit>&times;</button>'
 '<p class="koop-eyebrow">Bestellen</p><h3 id="koop-titel">Je bestelling</h3>'
 '<div class="koop-regel"><span id="koop-naam"></span><strong id="koop-prijs"></strong></div>'
 '<form id="koop-form" novalidate>'
 '<label>Je naam<input type="text" name="naam" autocomplete="name" placeholder="Voor- en achternaam"></label>'
 '<label>E-mailadres<input type="email" name="email" autocomplete="email" required placeholder="naam@voorbeeld.nl"></label>'
 '<p class="koop-lever">Je e-book (PDF) wordt naar dit e-mailadres gestuurd.</p>'
 '<div class="koop-coderij"><label>Kortingscode (optioneel)<input type="text" name="code" autocomplete="off" placeholder="Bijv. GRATIS-DEEL1-XXXX"></label><button type="button" class="koop-codebtn" data-code-toepassen>Toepassen</button></div>'
 '<p class="koop-codeok" id="koop-codeok" hidden></p>'
 '<details class="koop-cadeau"><summary>\U0001F381 Dit is een cadeau</summary><label>Naam van de ontvanger<input type="text" name="cnaam" autocomplete="off"></label><label>E-mailadres van de ontvanger<input type="email" name="cemail" autocomplete="off" placeholder="naam@voorbeeld.nl"></label><label>Persoonlijk bericht (optioneel)<textarea name="cbericht" maxlength="400"></textarea></label><p style="font-size:13px;margin:6px 0 0">Wij mailen het e-book naar de ontvanger, met jouw naam en bericht. Jij krijgt ook een kopie van de link.</p></details>'
 '<label class="koop-check"><input type="checkbox" name="akkoord" required><span>Ik ga akkoord met de <a href="actievoorwaarden.html" target="_blank" rel="noopener">voorwaarden</a> en dat mijn e-book digitaal wordt geleverd.</span></label>'
 '<p class="koop-fout" id="koop-fout" role="alert" hidden></p>'
 '<button type="submit" class="knop geel koop-betaal">Betaal met iDEAL</button>'
 '<p class="koop-veilig">Veilig betalen met iDEAL via Mollie. Geen account nodig.</p>'
 '</form></div></div>'
)

_KOOP_SCRIPT = (
 "<script>(function(){"
 "var API=" + _json.dumps(CG_API) + ";var P=" + _KOOP_MAP_JS + ";"
 "try{var rq=new URLSearchParams(location.search).get('ref');if(rq&&/^[a-z0-9-]{2,40}$/i.test(rq))localStorage.setItem('cg_ref',JSON.stringify({r:rq.toLowerCase(),t:Date.now()}));}catch(x){}"
 "function refNu(){try{var o=JSON.parse(localStorage.getItem('cg_ref')||'null');if(o&&Date.now()-o.t<30*864e5)return o.r;}catch(x){}return '';}"
 "var m=document.getElementById('koop-modal');if(!m)return;"
 "var form=document.getElementById('koop-form');var fout=document.getElementById('koop-fout');var codeOk=document.getElementById('koop-codeok');var huidig=null;var toegepast=null;var bedrag=0;"
 "function komma(s){return String(s).replace('.',',');}"
 "function zetPrijs(prijs,oud){bedrag=parseFloat(String(prijs).replace(',','.'))||0;var el=document.getElementById('koop-prijs');el.innerHTML=(oud?'<span class=\"koop-oud\">\\u20ac '+komma(oud)+'</span>':'')+'\\u20ac '+komma(prijs);}"
 "function betaalTekst(){var btn=form.querySelector('.koop-betaal');btn.textContent=(toegepast&&toegepast.gratis)?'Bestel gratis met code':'Betaal met iDEAL';}"
 "function open(id){var p=P[id];if(!p)return;huidig=id;toegepast=null;document.getElementById('koop-naam').textContent=p.naam;zetPrijs(p.prijs);fout.hidden=true;codeOk.hidden=true;form.reset();betaalTekst();m.hidden=false;document.body.style.overflow='hidden';try{if(window.cgEvent)window.cgEvent('begin_checkout',{currency:'EUR',value:bedrag,items:[{item_id:id,item_name:p.naam,price:bedrag,quantity:1}]});}catch(x){}var e=form.querySelector('[name=email]');setTimeout(function(){try{e.focus();}catch(x){}},60);}"
 "function sluit(){m.hidden=true;document.body.style.overflow='';}"
 "document.addEventListener('click',function(ev){"
 "var b=ev.target.closest('[data-koop]');if(b){ev.preventDefault();open(b.getAttribute('data-koop'));return;}"
 "var a=ev.target.closest('a[href^=\"#koop-\"]');if(a){ev.preventDefault();open(a.getAttribute('href').slice(6));return;}"
 "if(ev.target.closest('[data-koop-sluit]')||ev.target===m){sluit();}});"
 "document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&!m.hidden)sluit();});"
 "form.addEventListener('input',function(ev){if(ev.target.name==='code'&&toegepast){toegepast=null;codeOk.hidden=true;zetPrijs(P[huidig].prijs);betaalTekst();}});"
 "var cbtn=document.querySelector('[data-code-toepassen]');"
 "if(cbtn)cbtn.addEventListener('click',function(){var inp=form.querySelector('[name=code]');var code=(inp.value||'').trim().toUpperCase();if(!code){inp.focus();return;}cbtn.disabled=true;var ocb=cbtn.textContent;cbtn.textContent='\\u2026';fout.hidden=true;"
 "fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({actie:'checkcode',code:code,items:[{id:huidig,aantal:1}]})}).then(function(r){return r.json().catch(function(){return{};});}).then(function(j){cbtn.disabled=false;cbtn.textContent=ocb;"
 "if(j&&j.ok){toegepast={code:code,gratis:!!j.gratis};zetPrijs(j.nieuw_totaal,P[huidig].prijs);codeOk.textContent=(j.gratis?'\\u2705 Gratis met deze code! ':'\\u2705 Korting toegepast: \\u20ac '+komma(j.korting)+'. ')+(j.label||'');codeOk.hidden=false;betaalTekst();}"
 "else{toegepast=null;codeOk.hidden=true;zetPrijs(P[huidig].prijs);betaalTekst();fout.textContent=(j&&j.fout)||'Deze code is niet geldig.';fout.hidden=false;}}).catch(function(){cbtn.disabled=false;cbtn.textContent=ocb;fout.textContent='Geen verbinding. Probeer het opnieuw.';fout.hidden=false;});});"
 "form.addEventListener('submit',function(ev){ev.preventDefault();fout.hidden=true;"
 "var email=(form.email.value||'').trim();var naam=(form.naam.value||'').trim();"
 "if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(email)){fout.textContent='Vul een geldig e-mailadres in.';fout.hidden=false;return;}"
 "if(!form.akkoord.checked){fout.textContent='Ga akkoord met de voorwaarden om te bestellen.';fout.hidden=false;return;}"
 "var cad=null;var ce=(form.cemail&&form.cemail.value||'').trim();if(ce){if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(ce)){fout.textContent='Vul een geldig e-mailadres in voor het cadeau.';fout.hidden=false;return;}cad={naam:(form.cnaam.value||'').trim(),email:ce,bericht:(form.cbericht.value||'').trim()};}"
 "var btn=form.querySelector('.koop-betaal');btn.disabled=true;var oud=btn.textContent;btn.textContent='Moment\\u2026';"
 "try{sessionStorage.setItem('cg_boek',JSON.stringify({id:huidig,naam:(P[huidig]||{}).naam||huidig,bedrag:bedrag}));}catch(x){}"
 "fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({actie:'bestel',items:[{id:huidig,aantal:1}],klant:{naam:naam,email:email},akkoord:true,code:(toegepast?toegepast.code:''),cadeau:cad,ref:refNu(),terug:(location.pathname.replace(/^\\/|\\.html$/g,'')||'')})})"
 ".then(function(r){return r.json().catch(function(){return{};});})"
 ".then(function(j){if(j&&j.gratis){window.location.href='boeken?betaald=1&nr='+encodeURIComponent(j.nr||'');}else if(j&&j.checkout){window.location.href=j.checkout;}else{fout.textContent=(j&&j.fout)||'Betalen lukt nu even niet. Probeer het later opnieuw.';fout.hidden=false;btn.disabled=false;btn.textContent=oud;}})"
 ".catch(function(){fout.textContent='Geen verbinding. Probeer het opnieuw.';fout.hidden=false;btn.disabled=false;btn.textContent=oud;});});"
 "var q=new URLSearchParams(location.search);"
 "if(q.get('betaald')==='1'){var nr=(q.get('nr')||'').replace(/[^A-Za-z0-9-]/g,'');var el=document.createElement('div');el.className='koop-bedankt';"
 "el.innerHTML='<div class=\"koop-bedankt-in\"><strong>Bedankt voor je bestelling!</strong> Je betaling is gelukt'+(nr?' (nr. '+nr+')':'')+'. Je e-book(s) worden naar je e-mailadres gestuurd \\u2014 kijk ook even in je spam-map. <button type=\"button\" aria-label=\"Sluiten\" data-bedankt-x>&times;</button></div>';"
 "document.body.appendChild(el);el.addEventListener('click',function(ev){if(ev.target.closest('[data-bedankt-x]'))el.remove();});"
 "var sb=null;try{sb=JSON.parse(sessionStorage.getItem('cg_boek')||'null');}catch(_){}var val=sb?(parseFloat(sb.bedrag)||0):0;"
 "(function pur(n2){try{if(window.cgEvent){window.cgEvent('purchase',{transaction_id:nr||('boek-'+Date.now()),currency:'EUR',value:val,items:sb?[{item_id:sb.id,item_name:sb.naam,price:val,quantity:1}]:[]});try{sessionStorage.removeItem('cg_boek');}catch(_){}}else if(n2>0){setTimeout(function(){pur(n2-1);},200);}}catch(x){}})(25);}"
 "})();</script>"
)

KOOP_BLOK = _KOOP_CSS + _KOOP_HTML + _KOOP_SCRIPT


def _kaart(img, deel, titel, sub, tekst, prijs, knoppen, koop=""):
    kn = "".join(f'<a class="knop {cls}" href="{h}"{" rel=noopener target=_blank" if h.startswith("http") else ""}>{t}</a>' for t, h, cls in knoppen)
    return (f'<div class="boek-kaart"><img src="img/{img}" alt="Omslag van {titel}" width="240" height="360" loading="lazy">'
            f'<div class="boek-info"><p class="boek-deel">{deel}</p><h3>{titel}</h3><p class="boek-sub">{sub}</p><p>{tekst}</p>'
            f'<p class="boek-prijs">{prijs}</p><p class="knoppen">{kn}{koop}</p></div></div>')


BOEKEN_HTML = ('<div class="boeken-lijst">'
 + _kaart("boek-deel1.jpg", "Deel 1", "Claude voor beginners", "Van je eerste vraag tot je eigen AI-assistent",
          "Voor iedereen die AI wil gebruiken zonder technische kennis. In gewoon Nederlands leer je Claude zo inwerken dat het je werk, je bedrijf en je toon kent, en elke dag tijd voor je bespaart.",
          "€4,99 · PDF, EPUB op verzoek", [("Lees meer", "boek-claude-voor-beginners.html", "knop-rand")], _koop("deel1", "Koop deel 1"))
 + _kaart("boek-deel2.jpg", "Deel 2", "Programmeren met Claude AI", "Van je eerste regel code tot meester in masterprompts",
          "Leer zelf websites en apps bouwen met AI als partner, en schrijf de instructies waarmee AI voorspelbaar en controleerbaar voor je werkt. Geen ervaring nodig.",
          "€4,99 · 92 pagina's · PDF", [], _koop("deel2", "Koop deel 2"))
 + _kaart("boek-deel3.jpg", "Deel 3", "Ondernemen met Claude AI", "Bouw je eigen AI-team dat elke dag voor je bedrijf werkt",
          "Het praktijkboek voor ondernemers: hoe je marketing, klanten, vindbaarheid en administratie laat voorbereiden door een klein AI-team, terwijl jij goedkeurt en beslist. Met 30 masterprompts, 20 werkinstructies en 12 sjablonen.",
          "€4,99 · 147 pagina's · editie december 2026", [], _koop("deel3", "Koop deel 3"))
 + '</div>')

_DETAIL = [
 (1, "Claude voor beginners", "Werk slimmer met AI. Vanaf vandaag.",
  "Voor wie net begint. In gewoon Nederlands leer je stap voor stap hoe je Claude inzet in je werk, tot je een assistent hebt die jouw bedrijf kent.",
  ["Goede vragen stellen met één eenvoudige formule", "Een eigen assistent die je bedrijf, prijzen en toon kent", "Mail en agenda veilig koppelen"],
  ["106 pagina's", "17 figuren", "40 vragen om te kopiëren"], "€4,99", GUMROAD),
 (2, "Programmeren met Claude AI", "Bouw je eigen website of app. Ook zonder ervaring.",
  "Voor wie zelf wil bouwen. Je leert de basis van HTML, CSS en JavaScript en laat Claude het zware werk doen, terwijl jij begrijpt wat er gebeurt.",
  ["Je eigen website, stap voor stap gebouwd", "Een eigen app maken met Claude als partner", "Masterprompts waarmee AI voorspelbaar werkt"],
  ["92 pagina's", "12 masterprompts", "14 werkinstructies"], "€4,99", BOEK2_URL or WINKEL),
 (3, "Ondernemen met Claude AI", "Laat AI het werk doen. Jij houdt de regie.",
  "Voor ondernemers die Claude al gebruiken. Bouw een klein AI-team dat marketing, klanten, vindbaarheid en administratie voorbereidt, terwijl jij goedkeurt en beslist.",
  ["Een AI-team met geheugen, grenzen en dagrapporten", "Marketing, verkoop en SEO laten voorbereiden", "Heldere regels: wat AI zelf mag en wat nooit"],
  ["147 pagina's", "Editie december 2026", "30 masterprompts", "20 werkinstructies", "12 sjablonen"], "€4,99", BOEK3_URL or WINKEL),
]


_INHOUD = {
 1: ("Claude voor beginners is de gids die je wilde hebben toen je voor het eerst een AI-chat opende. Je loopt de reis mee met Sanne, eigenaar van een kleine kapsalon, en ziet stap voor stap hoe AI van een handig hulpje uitgroeit tot een assistent die haar bedrijf kent. Geen vakjargon, wel concrete voorbeelden, oefeningen en een afvinklijst per hoofdstuk.",
     [("Deel 1 · De basis", ["Wat Claude is, en wat niet", "Aan de slag in tien minuten", "Goed vragen stellen", "Dagelijks werk: tien vragen die tijd besparen"]),
      ("Deel 2 · Je eigen assistent", ["Projecten en vaste instructies", "Geheugen: Claude onthoudt wat belangrijk is", "Bestanden en kant-en-klare documenten", "Onderzoek en bronnen"]),
      ("Deel 3 · Verder gaan", ["Koppelingen en toestemmingen", "Langere taken, browser en computer", "Automatisering en geplande taken", "MCP en API's in gewone taal", "Skills, plugins en agents", "Claude steeds beter maken", "Zelfstandig laten werken, met grenzen"]),
      ("Deel 4 · Verdienen en veilig", ["Onderzoek, ondernemen en inkomsten", "Veiligheid, privacy en oplichting", "Van gebruiker naar maker"])]),
 2: ("Programmeren met Claude AI laat je zelf bouwen, ook als je nog nooit een regel code schreef. Je leert genoeg van HTML, CSS, JavaScript en Python om te begrijpen wat er gebeurt, en laat Claude het zware werk doen. Je bouwt een echte website en een app, en leert daarna de masterprompts en werkinstructies schrijven waarmee AI voorspelbaar en controleerbaar voor je werkt.",
     [("De basis", ["Wat programmeren is en wat AI eraan verandert", "Je werkplek klaarzetten", "De basis: HTML, CSS en JavaScript", "Python voor beginners", "Claude als programmeerpartner"]),
      ("Bouwen", ["Project 1: je eigen website bouwen en online zetten", "Project 2: een app voor iPhone en Android", "Data, database en API's", "Testen, fouten zoeken en versiebeheer", "Veilig werken en publiceren"]),
      ("Meesterniveau", ["Masterprompts leren bouwen: de anatomie", "Masterprompts testen, meten en verbeteren", "Werkinstructies leren bouwen", "AI zelfstandig laten bouwen, met controle"])]),
 3: ("Ondernemen met Claude AI is het praktijkboek voor ondernemers die meer willen dan losse prompts. Je bouwt een klein AI-team met geheugen, duidelijke grenzen en dagrapporten. Het team bereidt marketing, verkoop, vindbaarheid en administratie voor; jij keurt goed en beslist. Inclusief 30 masterprompts, 20 werkinstructies en 12 sjablonen die je direct kunt gebruiken.",
     [("Deel 1 · Het fundament", ["Waarom een AI-team en geen losse prompts", "Het organigram van je AI-team", "Het bedrijfsgeheugen", "Grenzen, bevoegdheden en goedkeuring"]),
      ("Deel 2 · Marketing en merk", ["Je merk en positionering scherp", "De contentmachine die menselijk klinkt", "Social media met een vaste planning", "Beeld, video en ontwerp", "Eerlijke marketing die toch overtuigt"]),
      ("Deel 3 · Klanten en verkoop", ["Leads die bestaan", "Persoonlijke voorstellen die wél gelezen worden", "Koude mail met fatsoen", "Offertes en opvolging", "Klantenservice die altijd antwoordt"]),
      ("Deel 4 · Vindbaarheid en eigen producten", ["SEO met een AI-team", "Gevonden worden door AI-zoekmachines", "Digitale producten die verkopen", "Je webshop draaiend houden"]),
      ("Deel 5 · Operatie en geld", ["Mail en administratie op orde", "Geplande taken: je team werkt ook als jij slaapt", "Dagrapport en weekrapport", "Wat kost het en wat levert het op"]),
      ("Deel 6 · Groeien", ["Je werkwijzen als dienst voor anderen", "Het 90-dagenplan"]),
      ("Nieuw in editie december 2026", ["Tips, trucs en nieuwe regels voor ondernemers: de AI-verordening, reviews, toegankelijkheid, DAC7, KOR en btw op e-books"])]),
}

def _dialoog(n, titel, prijs, url, stats):
    besch, delen = _INHOUD[n]
    k = 0; blokken = ""
    for d, hs in delen:
        li = ""
        for h in hs:
            if h.startswith("…"):
                li += f"<li class='meer'>{h}</li>"
            else:
                k += 1; li += f"<li><span>{k}</span>{h}</li>"
        blokken += f"<div class='inh-deel'><h4>{d}</h4><ol>{li}</ol></div>"
    st = "".join(f"<li>{x}</li>" for x in stats)
    return (f'<dialog class="boek-dlg boek-p{n}" id="inhoud-{n}" aria-labelledby="dlg-t{n}"><div class="dlg-in">'
            f'<button class="dlg-x" type="button" aria-label="Sluiten" data-sluit>×</button>'
            f'<div class="dlg-kop"><img src="img/omslag-{n}.jpg" alt="Omslag van {titel}" width="400" height="600" loading="lazy">'
            f'<div><p class="boek-deel">Deel {n}</p><h3 id="dlg-t{n}">{titel}</h3><p>{besch}</p><ul class="boek-stats">{st}</ul>'
            f'<div class="boek-koop"><div class="boek-prijs">{prijs}<small>PDF per e-mail · EPUB op verzoek</small></div><p class="knoppen">{_koop(f"deel{n}", f"Koop deel {n} met iDEAL")}</p></div></div></div>'
            f'<h4 class="dlg-sub">Wat er in staat</h4><div class="inh-grid">{blokken}</div>'
            f'<h4 class="dlg-sub">Een kijkje binnen</h4><div class="inkijk"><img src="img/inkijk-{n}a.jpg" alt="Binnenpagina uit {titel}" width="347" height="520" loading="lazy"><img src="img/inkijk-{n}b.jpg" alt="Tweede binnenpagina uit {titel}" width="347" height="520" loading="lazy"></div>'
            f'</div></dialog>')

_DLG_JS = ("<script>document.addEventListener('click',function(e){var o=e.target.closest('[data-open]');if(o){e.preventDefault();var d=document.getElementById(o.getAttribute('data-open'));if(d&&d.showModal){d.showModal();}return;}"
           "var s=e.target.closest('[data-sluit]');if(s){s.closest('dialog').close();return;}if(e.target.tagName==='DIALOG'){e.target.close();}});</script>")

_VINK = '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="currentColor" opacity=".18"/><path d="M6 10.3l2.6 2.6L14.2 7.4" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def _detail(n, titel, kop, pitch, punten, stats, prijs, url):
    li = "".join(f"<li>{_VINK}<span>{p}</span></li>" for p in punten)
    st = "".join(f"<li>{x}</li>" for x in stats)
    meer = f'<a class="knop boek-knop-rand" href="#inhoud-{n}" data-open="inhoud-{n}">Bekijk de inhoud</a>'
    return (f'<article class="boek-paneel boek-p{n}" id="deel-{n}"><div class="boek-tekst">'
            f'<p class="boek-deel">Deel {n} · {titel}</p><h3>{kop}</h3><p class="boek-pitch">{pitch}</p>'
            f'<ul class="boek-punten">{li}</ul><ul class="boek-stats">{st}</ul>'
            f'<div class="boek-koop"><div class="boek-prijs">{prijs}<small>PDF per e-mail · EPUB op verzoek</small></div>'
            f'<p class="knoppen">{_koop(f"deel{n}", f"Koop deel {n} met iDEAL")}{meer}</p></div></div>'
            f'<a class="boek-beeld" href="#inhoud-{n}" data-open="inhoud-{n}" aria-label="Bekijk de inhoud van {titel}"><img src="img/boek-visual-deel{n}.png" alt="Omslag en binnenpagina\'s van {titel}" width="960" height="900" loading="lazy"><span class="beeld-hint">Bekijk de inhoud</span></a></article>' + _dialoog(n, titel, prijs, url, stats))


_BUNDELS = [
 ("claude-compleet", "Claude AI Compleet", "Alle 3 delen: beginnen, bouwen en ondernemen met AI. De beste deal als je het hele pad wilt lopen.", "€84,95", "€114,97", "Bespaar €30", "https://collens3.gumroad.com/l/claude-ai-compleet", True),
 ("ai-starter", "AI Starter", "Claude voor beginners plus 100 slimme AI-vragen voor zzp'ers. Direct aan de slag in je eigen werk.", "€32,95", "€39,94", "Bespaar €6,99", "https://collens3.gumroad.com/l/ai-starter", False),
]

_BUNDEL_PID = {"claude-compleet": "bundel-compleet", "ai-starter": "bundel-starter"}


def _bundel(slug, naam, txt, prijs, oud, bespaar, url, top):
    return (f'<article class="bundel{" bundel-top" if top else ""}"><img src="img/bundel-{slug}.jpg" alt="Bundel {naam}" width="960" height="540" loading="lazy">'
            f'<div class="bundel-tekst">{"<p class=\'bundel-tag\'>Meest gekozen</p>" if False else ""}<h3>{naam}</h3><p>{txt}</p>'
            f'<div class="bundel-prijs"><strong>{prijs}</strong><s>{oud}</s><span>{bespaar}</span></div>'
            f'{_koop(_BUNDEL_PID[slug], "Koop de bundel met iDEAL")}</div></article>')

BUNDEL_HTML = '<div class="bundels">' + "".join(_bundel(*b) for b in _BUNDELS) + '</div>'

DETAIL_HTML = '<div class="boek-details">' + "".join(_detail(*d) for d in _DETAIL) + '</div>' + _DLG_JS + KOOP_BLOK


# 16-12-2026: het leesboek in eenvoudig Nederlands (B1)
LEESBOEK_PANEEL = (
 '<div class="boek-details"><article class="boek-paneel boek-p5" id="leesboek"><div class="boek-tekst">'
 '<p class="boek-deel">Nieuw · Het leesboek in eenvoudig Nederlands</p><h3>Claude, stap voor stap</h3>'
 '<p class="boek-pitch">Alles uit de vier boeken in één leesboek, in eenvoudig Nederlands (taalniveau B1). Korte zinnen, duidelijke stappen, 26 afbeeldingen en na elk hoofdstuk een toets, met de antwoorden op de achterkant van de bladzijde.</p>'
 '<ul class="boek-punten">' + "".join(f"<li>{_VINK}<span>{p}</span></li>" for p in [
   "Van je eerste vraag tot je eigen AI-team",
   "24 hoofdstukken, 24 toetsen, een eindtoets en een woordenlijst",
   "Feiten gecontroleerd op 15 december 2026"]) + '</ul>'
 '<ul class="boek-stats"><li>158 bladzijden</li><li>26 afbeeldingen</li><li>24 toetsen + antwoorden</li></ul>'
 '<div class="boek-koop"><div class="boek-prijs">€4,99<small>Nederlands (B1) · PDF per e-mail</small></div>'
 '<p class="knoppen">' + _koop("nl-leesboek", "Bestel het leesboek") + '</p>'
 '<p style="font-size:14px;margin:8px 0 0">Ook als cadeau te bestellen, met je eigen bericht.</p></div></div>'
 '<div class="boek-beeld"><img src="img/boek-visual-leesboek.png" alt="Omslag en binnenpagina\'s van Claude, stap voor stap" width="960" height="900" loading="lazy"></div></article></div>')

# 16-12-2026: 100 slimme AI-vragen (los te koop)
VRAGEN_PANEEL = (
 '<div class="boek-details"><article class="boek-paneel boek-p4" id="ai-vragen"><div class="boek-tekst">'
 '<p class="boek-deel">Gereedschapskist · Los te koop</p><h3>100 slimme AI-vragen</h3>'
 '<p class="boek-pitch">Honderd vragen om in Claude te plakken, aan te vullen en meteen te gebruiken, voor het werk dat zzp\'ers en kleine ondernemers elke week doen: klanten en mail, offertes en geld, marketing, je website, plannen, onderzoek, verkoop en veilig ondernemen.</p>'
 '<ul class="boek-punten">' + "".join(f"<li>{_VINK}<span>{p}</span></li>" for p in [
   "100 vragen in 10 groepen, klaar om te kopiëren",
   "Met de drie regels die elk antwoord beter maken",
   "Editie december 2026, inclusief de nieuwe regels voor AI in je bedrijf"]) + '</ul>'
 '<ul class="boek-stats"><li>24 pagina\'s</li><li>100 vragen</li><li>10 groepen</li></ul>'
 '<div class="boek-koop"><div class="boek-prijs">€4,99<small>PDF per e-mail</small></div>'
 '<p class="knoppen">' + _koop("nl-100-vragen", "Bestel de 100 vragen") + '</p></div></div>'
 '<div class="boek-beeld"><img src="img/boek-visual-100-vragen.png" alt="Omslag en binnenpagina van 100 slimme AI-vragen" width="960" height="900" loading="lazy"></div></article></div>')

BOEK_PAGINAS = [
 {"slug": "boeken", "lang": "nl", "kort": "Boeken",
  "titel": "Claude AI boek in het Nederlands | Boeken by Collens",
  "desc": "Praktische boeken van Jeffrey Collens in gewoon Nederlands over Claude AI: gebruiken, bouwen en ondernemen. Elk boek €4,99. Direct bestellen, betalen met iDEAL.",
  "h1": "Boeken by Collens: Claude AI-boeken en reisgidsen",
  "lead": "Praktische boeken in gewoon Nederlands, geschreven vanuit de dagelijkse praktijk van Collens Group. Elk boek kost €4,99, je betaalt veilig met iDEAL en ontvangt je e-book per e-mail.",
  "knop": ("Bekijk de boeken", "#deel-1"),
  "secties": [
   ("Nieuw: alles in één leesboek", "<p>Wil je alles leren in eenvoudig Nederlands, met een toets na elk hoofdstuk? Begin hier.</p>" + LEESBOEK_PANEEL),
   ("De boeken: welk deel past bij jou?", "<p>Drie boeken, drie stappen. Begin waar jij nu staat en koop alleen wat je nodig hebt. Elk deel staat vol figuren, praktijkvoorbeelden en opdrachten die je direct kunt toepassen.</p>" + DETAIL_HTML),
   ("Los te koop: 100 slimme AI-vragen", "<p>Geen tijd voor een heel boek? Begin met de gereedschapskist: honderd vragen die je vandaag nog gebruikt.</p>" + VRAGEN_PANEEL),
   ("Waarom deze reeks?",
    "<p>Alles wat in deze boeken staat, gebruiken we zelf: voor onze eigen website, onze apps en het dagelijkse werk van ons bedrijf. Ook wat misging staat erin, met de regels die het voortaan voorkomen. De boeken bouwen op elkaar voort: deel 1 leert je AI gebruiken, deel 2 leert je ermee bouwen en deel 3 leert je er je bedrijf mee runnen.</p>"),
   ("Geef een boek cadeau", "<p>Op zoek naar een kerstcadeau voor iemand die meer met AI wil doen? Klik bij een boek op <strong>Bestel</strong> en open <strong>Dit is een cadeau</strong>. Vul de naam en het e-mailadres van de ontvanger in, en eventueel een persoonlijk bericht. Na je betaling krijgt de ontvanger het e-book binnen enkele minuten per e-mail, met jouw naam en bericht. Jij krijgt een kopie van de link, zodat je het ook zelf kunt printen of doorsturen.</p>"),
   ("Hoe koop je een boek?",
    "<p>Je bestelt direct op deze pagina: klik op <strong>Koop</strong> bij het boek dat je wilt, vul je e-mailadres in en reken veilig af met <strong>iDEAL</strong>. Je hoeft geen account aan te maken. Je ontvangt je e-book als PDF per e-mail, met een betaalbevestiging erbij. Wil je voor je e-reader ook de EPUB, mail ons dan; die krijg je kosteloos.</p>")],
  "faq": [
   ("Moet ik de boeken op volgorde lezen?", "Nee, elk boek is los te lezen en je koopt alleen het deel dat je nodig hebt. Ben je nieuw met AI, begin dan bij deel 1: daar leer je goede vragen stellen en een eigen assistent inrichten. Wil je zelf websites, apps of kleine programma's laten bouwen, dan is deel 2 de volgende stap; je hoeft daarvoor niet te kunnen programmeren. Deel 3 is voor ondernemers die Claude al gebruiken en werk structureel uit handen willen geven, met 30 masterprompts, 20 werkinstructies en 12 sjablonen."),
   ("Hoe betaal ik en hoe krijg ik het boek?", "Je bestelt elk boek direct op deze pagina en betaalt veilig met iDEAL. Je hoeft geen account aan te maken. Na je betaling ontvang je je e-book als PDF per e-mail, samen met een betaalbevestiging, zodat je het later opnieuw kunt opslaan. De EPUB voor je e-reader krijg je kosteloos op verzoek."),
   ("Mag ik de masterprompts en sjablonen gebruiken?", "Ja. Daar zijn ze voor gemaakt. Je mag de masterprompts, werkinstructies en sjablonen kopiëren, aanpassen aan je eigen bedrijf en gebruiken voor je eigen klanten en projecten, ook commercieel. Wat niet mag: het boek of de bestanden zelf doorsturen, delen in een groep of doorverkopen. Elk exemplaar is een persoonlijke licentie. Werk je met een team, dan koopt ieder teamlid een eigen exemplaar."),
   ("In welk formaat krijg ik de boeken?", "Elk deel krijg je als PDF per e-mail; de EPUB krijg je kosteloos op verzoek. De PDF heeft de volledige opmaak met figuren en grafieken en leest prettig op een computer, tablet of telefoon. De EPUB past zich aan je scherm aan en is bedoeld voor e-readers zoals Kobo, of voor apps als Apple Boeken. Na je betaling ontvang je de bestanden per e-mail, zodat je ze altijd kunt bewaren. Er is geen gedrukte versie."),
   ("Heb ik een betaald Claude-abonnement nodig?", "Voor deel 1 kun je beginnen met de gratis versie van Claude. Sommige onderdelen, zoals koppelingen met je mail en agenda of geplande taken, vragen om een betaald abonnement. Voor deel 2 en deel 3 werk je het prettigst met een betaald abonnement, omdat je daar langere opdrachten en projecten laat uitvoeren. In elk boek staat per onderdeel wat je nodig hebt, zodat je niet voor niets betaalt."),
   ("Zijn de boeken van Anthropic?", "Nee. De boeken zijn geschreven door Jeffrey Collens, oprichter van Collens Group, en zijn niet verbonden aan Anthropic, het bedrijf dat Claude maakt. Ze zijn gebaseerd op wat hij dagelijks met Claude doet in zijn eigen bedrijf. Daardoor lees je hoe het in de praktijk werkt, inclusief wat misging, en niet alleen wat de handleiding belooft. Claude verandert snel; schermen en namen van knoppen kunnen dus afwijken van wat je in het boek ziet.")],
  "offers": [("Claude, stap voor stap (leesboek)", 4.99), ("Claude voor beginners", 4.99), ("Programmeren met Claude AI", 4.99), ("Ondernemen met Claude AI", 4.99), ("100 slimme AI-vragen", 4.99)],
  "ld": {"@type": "CollectionPage", "name": "Boeken: de reeks Claude AI Compleet", "inLanguage": "nl", "publisher": {"@id": "#org"}},
  "rel": [("boek-claude-voor-beginners.html", "Claude voor beginners"), ("over-ons.html", "Over ons"), ("ai-automatisering.html", "AI en automatisering")]},

 {"slug": "boek-claude-voor-beginners", "lang": "nl", "kort": "Boek: Claude voor beginners",
  "titel": "Boek: Claude voor beginners (€4,99) | Collens Group",
  "desc": "Claude voor beginners: in gewoon Nederlands van je eerste vraag tot je eigen AI-assistent. 106 pagina's, PDF, €4,99. Geen techniek nodig.",
  "h1": "Claude voor beginners",
  "lead": "Van je eerste vraag tot je eigen AI-assistent. Een praktische gids in gewoon Nederlands, voor iedereen die AI wil gebruiken zonder technische kennis. Herziene editie november 2026: 106 pagina's, als PDF, €4,99.",
  "knop": ("Koop deel 1 met iDEAL", "#koop-deel1"),
  "secties": [
   ("Voor wie is dit boek?",
    "<p><img src='img/boek-deel1.jpg' alt='Omslag van Claude voor beginners' width='200' height='300' loading='lazy' style='float:right;margin:0 0 16px 20px;border-radius:8px;box-shadow:0 10px 30px rgba(0,0,0,.18)'>Voor iedereen die wel eens over AI hoort, maar niet goed weet waar te beginnen. Ondernemers, zzp'ers, mensen in loondienst en iedereen die nieuwsgierig is. Je hebt geen technische kennis nodig: alles wordt stap voor stap uitgelegd, knop voor knop.</p>"
    "<p>Je loopt de Claude-reis van acht stations mee met Sanne, eigenaar van een kleine kapsalon. Zo zie je niet alleen wat Claude kan, maar ook hoe iemand het echt in haar werk gebruikt.</p>"),
   ("Wat leer je?",
    "<ul><li>Je eerste gesprek en goede vragen stellen met één eenvoudige formule</li>"
    "<li>Je eigen assistent die je bedrijf, je prijzen en je toon kent</li>"
    "<li>Documenten laten maken en onderzoek met bronnen die je zelf controleert</li>"
    "<li>Je mail en agenda veilig koppelen en werk laten draaien met geplande taken</li>"
    "<li>Veilig blijven, oplichting herkennen en eerlijk kijken naar verdienen met AI</li></ul>"),
   ("Wat zit erin?",
    "<div class='scroll'><table class='tabel vergelijk'><tr><th>Onderdeel</th><th>Inhoud</th></tr>"
    "<tr><td>Omvang</td><td>18 hoofdstukken, 106 pagina's (herziene editie, november 2026)</td></tr>"
    "<tr><td>Formaat</td><td>PDF per e-mail; EPUB voor e-readers kosteloos op verzoek</td></tr>"
    "<tr><td>Extra's</td><td>17 figuren, een 7-dagenplan, een werkblad en 40 vragen om te kopiëren</td></tr>"
    "<tr><td>Per hoofdstuk</td><td>Een oefening, een samenvatting en een afvinklijst</td></tr>"
    "<tr><td>Prijs</td><td>€4,99, persoonlijk exemplaar</td></tr></table></div>"
    "<p>Dit is een onafhankelijke gids, niet verbonden aan Anthropic, het bedrijf achter Claude.</p>"
    "<p id=\"koop-deel1\" class='knoppen' style='margin-top:18px'>" + _koop("deel1", "Koop deel 1 met iDEAL") + "</p>"
    "<p style='font-size:13px;color:#6b7280;margin-top:8px'>Veilig betalen met iDEAL · je ontvangt het e-book (PDF) per e-mail.</p>" + KOOP_BLOK),
   ("Wie schreef het?",
    "<p>Jeffrey Collens, oprichter van Collens Group. Hij bouwt websites, apps en AI-automatiseringen en gebruikt Claude daar elke dag voor. Wat in het boek staat, past hij zelf toe in zijn bedrijf. Meer over hem lees je op <a href='over-ons.html'>Over ons</a>.</p>"
    "<p>Dit boek is deel 1 van de reeks Claude AI Compleet. <a href='boeken.html'>Bekijk alle boeken</a>. Wil je AI liever laten inrichten dan het zelf te leren? Kijk dan bij <a href='ai-automatisering.html'>AI en automatisering</a>.</p>")],
  "faq": [
   ("Heb ik technische kennis nodig?", "Nee. Het boek is geschreven voor mensen die nog nooit met AI hebben gewerkt. Elke stap staat in gewoon Nederlands uitgelegd, met schermvoorbeelden en figuren. Je leert eerst een goede vraag stellen en bouwt daarna stap voor stap verder, tot je een eigen assistent hebt die je bedrijf kent. Kun je mailen en een website bezoeken, dan kun je dit boek volgen. Vaktermen worden uitgelegd zodra ze voorkomen."),
   ("In welk formaat krijg ik het boek?", "Je krijgt het boek als PDF per e-mail. De PDF lees je op je computer, tablet of telefoon. Wil je ook de EPUB voor je e-reader, mail ons dan; die krijg je kosteloos."),
   ("Hoe betaal ik?", "Je bestelt het boek direct op deze pagina en betaalt veilig met iDEAL. Je hoeft geen account aan te maken. Na je betaling ontvang je het boek per e-mail, samen met een betaalbevestiging. De prijs is €4,99."),
   ("Heb ik een betaald Claude-abonnement nodig?", "Je kunt beginnen met de gratis versie van Claude. Sommige functies die in het boek aan bod komen, zoals bepaalde koppelingen of geplande taken, vragen om een betaald abonnement. Het boek legt uit wat je waarvoor nodig hebt."),
   ("Is het boek van Anthropic?", "Nee. Dit is een onafhankelijke gids van Jeffrey Collens, oprichter van Collens Group. Het boek is niet verbonden aan Anthropic, het bedrijf dat Claude maakt. Alles wat erin staat, gebruikt hij zelf in zijn bedrijf. Claude krijgt regelmatig nieuwe functies; namen van knoppen en schermen kunnen daardoor wat afwijken van de voorbeelden, maar de werkwijze blijft hetzelfde.")],
  "offers": [("Claude voor beginners (PDF)", 4.99)],
  "ld": {"@type": "Book", "name": "Claude voor beginners", "inLanguage": "nl", "bookFormat": "https://schema.org/EBook", "bookEdition": "Herziene editie, november 2026",
         "numberOfPages": 106, "author": {"@type": "Person", "name": "Jeffrey Collens"}, "publisher": {"@id": "#org"},
         "isPartOf": {"@type": "BookSeries", "name": "Claude AI Compleet"},
         "offers": {"@type": "Offer", "price": "4.99", "priceCurrency": "EUR", "url": "https://collensgroup.com/boek-claude-voor-beginners.html", "availability": "https://schema.org/InStock"}},
  "rel": [("boeken.html", "Alle boeken"), ("over-ons.html", "Over ons"), ("ai-automatisering.html", "AI en automatisering")]},
]


# ---- Reisgidsen by LubbyC (16-12-2026): alle PDF-reisgidsen, per land als subcategorie ----
# Bron: data/reisgidsen.json = snapshot van https://lubbyc.collensgroup.com/gids/index.json.
# Kopen en afleveren loopt via LubbyC (bestaande checkout en levering), prijs € 1,95 per gids.
import os as _os, html as _html
_LANDEN = {"TH": ("🇹🇭", "Thailand"), "IN": ("🇮🇳", "India"), "GB": ("🇬🇧", "Verenigd Koninkrijk"), "NL": ("🇳🇱", "Nederland"),
           "IE": ("🇮🇪", "Ierland"), "IT": ("🇮🇹", "Italië"), "ES": ("🇪🇸", "Spanje"), "US": ("🇺🇸", "Verenigde Staten"),
           "PT": ("🇵🇹", "Portugal"), "TR": ("🇹🇷", "Turkije"), "GR": ("🇬🇷", "Griekenland"), "DE": ("🇩🇪", "Duitsland"),
           "FR": ("🇫🇷", "Frankrijk"), "AE": ("🇦🇪", "Verenigde Arabische Emiraten"), "MA": ("🇲🇦", "Marokko"),
           "VN": ("🇻🇳", "Vietnam"), "ID": ("🇮🇩", "Indonesië"), "JP": ("🇯🇵", "Japan"), "AU": ("🇦🇺", "Australië"),
           "KZ": ("🇰🇿", "Kazachstan"), "BE": ("🇧🇪", "België"), "MX": ("🇲🇽", "Mexico")}
GIDS_PRIJS = "€1,95"
try:
    _GIDSEN = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "data", "reisgidsen.json"), encoding="utf-8"))
except Exception:
    _GIDSEN = []

def _gids_kaart(g):
    e = _html.escape
    koop = f"https://lubbyc.collensgroup.com/reisgids?region={e(g['key'])}&utm_source=collensgroup&utm_medium=boeken&utm_campaign=boeken-by-collens"
    lok = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "src", "img", "reisgidsen", g["key"] + ".jpg")
    vlag = _LANDEN.get(g["country"], ("🧭", ""))[0]
    img = (f'<img src="img/reisgidsen/{e(g["key"])}.jpg" alt="Reisgids {e(g["name"])}" loading="lazy" width="480" height="130">' if _os.path.exists(lok)
           else f'<span class="rg-leeg" aria-hidden="true">{vlag}</span>')
    return (f'<a class="rg-kaart" href="{koop}" rel="noopener">{img}<span class="rg-tekst"><strong>{e(g["name"])}</strong>'
            f'<span>{e(g.get("tagline") or "")}</span><span class="rg-prijs">PDF · {GIDS_PRIJS} <b>Bekijk en koop</b></span></span></a>')

def _bronnen():
    e = _html.escape
    li = "".join(f'<li><a href="{e(g["cover_page"])}" rel="noopener nofollow" target="_blank">{e(g["name"])}</a></li>' for g in sorted(_GIDSEN, key=lambda x: x["name"]) if g.get("cover_page"))
    return ('<details style="margin-top:14px;font-size:13px;color:#6b7280"><summary>Fotobronnen</summary><p>De foto\'s komen van Wikimedia Commons. '
            'Klik op een plaats voor de maker en de licentie van die foto.</p><ul style="columns:3;font-size:13px">' + li + '</ul></details>')

def _reisgids_html():
    if not _GIDSEN: return "<p>De reisgidsen vind je op <a href=\"https://lubbyc.collensgroup.com/reisgidsen\">lubbyc.collensgroup.com/reisgidsen</a>.</p>"
    per = {}
    for g in _GIDSEN: per.setdefault(g["country"], []).append(g)
    landen = sorted(per, key=lambda c: (-len(per[c]), _LANDEN.get(c, ("", c))[1]))
    chips = "".join(f'<a class="rg-chip" href="#gidsen-{c.lower()}">{_LANDEN.get(c, ("", c))[0]} {_LANDEN.get(c, ("", c))[1]} <span>{len(per[c])}</span></a>' for c in landen)
    blokken = ""
    for n, c in enumerate(landen):
        vlag, naam = _LANDEN.get(c, ("", c))
        kaarten = "".join(_gids_kaart(g) for g in sorted(per[c], key=lambda x: x["name"]))
        blokken += (f'<details class="rg-land" id="gidsen-{c.lower()}"{" open" if n == 0 else ""}><summary><span>{vlag} {_html.escape(naam)}</span>'
                    f'<span class="rg-aantal">{len(per[c])} gidsen</span></summary><div class="rg-lijst">{kaarten}</div></details>')
    css = ('<style>.rg-chips{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 20px}.rg-chip{background:#fff;border:1px solid #e3e6ee;border-radius:999px;padding:7px 13px;text-decoration:none;color:#14213D;font-size:15px}'
           '.rg-chip span{color:#6b7280;margin-left:3px}.rg-chip:hover{border-color:#E8B931}'
           '.rg-land{background:#fff;border:1px solid #e3e6ee;border-radius:16px;margin:10px 0;overflow:hidden}.rg-land>summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;padding:16px 20px;font-weight:600;font-size:18px;color:#14213D}'
           '.rg-land>summary::-webkit-details-marker{display:none}.rg-land>summary::after{content:"+";font-size:22px;color:#6b7280;margin-left:12px}.rg-land[open]>summary::after{content:"–"}.rg-aantal{margin-left:auto;font-weight:500;font-size:14px;color:#6b7280}'
           '.rg-lijst{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;padding:4px 20px 20px}'
           '.rg-kaart{display:flex;flex-direction:column;border:1px solid #e3e6ee;border-radius:14px;overflow:hidden;text-decoration:none;color:#14213D;background:#fbfcfe}.rg-kaart:hover{border-color:#E8B931}'
           '.rg-kaart img{width:100%;height:130px;object-fit:cover;display:block;background:#e9edf5}.rg-leeg{height:130px;display:flex;align-items:center;justify-content:center;font-size:46px;background:linear-gradient(135deg,#14213D,#0F766E)}.rg-tekst{display:flex;flex-direction:column;gap:5px;padding:12px 14px 14px;font-size:14px;color:#4b5563;flex:1}'
           '.rg-tekst strong{font-size:16px;color:#14213D}.rg-prijs{margin-top:auto;padding-top:6px;color:#14213D;font-weight:600;display:flex;justify-content:space-between;gap:8px;align-items:center}'
           '.rg-prijs b{background:#E8B931;border-radius:999px;padding:5px 11px;font-size:13px}</style>')
    return (css + f'<p>{len(_GIDSEN)} complete reisgidsen in {len(landen)} landen, geschreven en gecontroleerd door het team van onze reisapp LubbyC. '
            f'Elke gids is een PDF van {GIDS_PRIJS}: hoogtepunten, waar je eet en slaapt, praktische tips en de beste reistijd. Je bekijkt eerst gratis een voorproefje en daarna staat de gids offline op je telefoon. Kies een land:</p>'
            f'<div class="rg-chips">{chips}</div>{blokken}{_bronnen()}'
            '<script>document.querySelectorAll(".rg-chip").forEach(function(a){a.addEventListener("click",function(){var d=document.querySelector(a.getAttribute("href"));if(d)d.open=true;});});'
            'if(location.hash.indexOf("#gidsen-")===0){var d=document.querySelector(location.hash);if(d)d.open=true;}</script>')

REISGIDS_HTML = _reisgids_html()
CAT_NAV = ('<div class="rg-chips" style="margin-top:4px"><a class="rg-chip" href="#ai-boeken">📘 Boeken over Claude AI</a>'
           f'<a class="rg-chip" href="#reisgidsen">🧭 Reisgidsen <span>{len(_GIDSEN)}</span></a></div>')

_BP = BOEK_PAGINAS[0]
_BP["desc"] = "Boeken by Collens: praktische boeken over Claude AI (€4,99) en " + str(len(_GIDSEN)) + " PDF-reisgidsen per land (€1,95). Direct bestellen, betalen met iDEAL."
_BP["lead"] = "Alles wat we schrijven, op één plek. Praktische boeken over Claude AI in gewoon Nederlands (€4,99 per boek) en complete reisgidsen per land van onze reisapp LubbyC (€1,95 per gids). Je betaalt veilig met iDEAL en ontvangt alles als PDF."
_S = _BP["secties"]
_S.insert(0, ("Kies een categorie", "<p>Boeken by Collens heeft twee afdelingen. Spring direct naar wat je zoekt:</p>" + CAT_NAV))
_S[1] = (_S[1][0], '<span id="ai-boeken" style="display:block;scroll-margin-top:150px"></span>' + _S[1][1])
_i = next(n for n, (h, _) in enumerate(_S) if h.startswith("Los te koop: 100"))
_S.insert(_i + 1, ("Reisgidsen by LubbyC, per land", '<span id="reisgidsen" style="display:block;scroll-margin-top:150px"></span>' + REISGIDS_HTML))
_BP["faq"].append(("Hoe koop ik een reisgids?", f"Klik bij de gids op Bekijk en koop. Je komt op de pagina van die gids bij onze reisapp LubbyC, waar je eerst gratis een voorproefje ziet. Daarna koop je de complete PDF voor {GIDS_PRIJS} en bewaar je hem offline op je telefoon. Je hebt geen account nodig."))
