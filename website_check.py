# Gratis website-check (lead magnet) voor collensgroup.com
# Wordt aangeroepen vanuit paginas_nieuw.bouw(); de meting zelf draait in functions/api/check.js.

FAQ_WC = [
    ("Is de website-check echt gratis?", "Ja. Je ziet de uitslag direct op het scherm, zonder account en zonder dat je iets hoeft te betalen. Wil je een gratis concept dat de verbeterpunten oplost, dan laat je je naam en e-mailadres achter. Ook dat concept is gratis en verplicht tot niets."),
    ("Wat controleert de website-check?", "We halen je homepage op en kijken naar vijf dingen: of de site veilig opent via https, hoe snel de server reageert en hoe zwaar de pagina is, of de site goed werkt op een telefoon, de basis voor Google (titel, omschrijving, hoofdkop, beschrijvingen bij afbeeldingen en gestructureerde gegevens) en hoe makkelijk een bezoeker contact opneemt."),
    ("Hoe betrouwbaar is de score?", "De score is een snelle eerste meting van je homepage, geen volledige audit. Een lage score betekent dat er punten zijn die je bezoekers of vindbaarheid kosten. In het gratis concept laten we zien hoe die punten er opgelost uitzien."),
    ("Wat gebeurt er met mijn gegevens?", "We gebruiken je naam en e-mailadres alleen om je het concept en een vaste prijs te sturen. We verkopen niets door en je krijgt geen nieuwsbrief tenzij je daar zelf om vraagt. Lees meer in onze privacyverklaring."),
]

FORMULIER = """<article class="tekst breed"><h1>Gratis website-check</h1>
<p class="lead2">Vul je webadres in en zie binnen een halve minuut hoe je website scoort op snelheid, mobiel, Google, veiligheid en contact. Gratis en zonder account.</p>
<form id="wc" class="kiezer" novalidate>
<label for="wc-url">Webadres van je website</label>
<div style="display:flex;gap:8px;flex-wrap:wrap"><input id="wc-url" name="url" type="text" inputmode="url" autocomplete="url" placeholder="jouwbedrijf.nl" required style="flex:1;min-width:220px"><button class="knop geel" type="submit">Check mijn website</button></div>
<p id="wc-melding" class="melding" role="status" aria-live="polite"></p></form>
<section id="wc-uitslag" class="kiezer-advies" aria-live="polite" hidden></section>
<form id="wc-lead" class="kiezer" hidden novalidate>
<h2>Gratis concept dat deze punten oplost</h2>
<p>Je krijgt binnen 48 uur een concept van je nieuwe homepage, met de verbeterpunten opgelost. Daarna een vaste prijs: een one-page vanaf €795 excl. btw. Bevalt het niet, dan stop je zonder kosten.</p>
<label for="wc-naam">Naam</label><input id="wc-naam" name="naam" autocomplete="name" required>
<label for="wc-mail">E-mailadres</label><input id="wc-mail" name="email" type="email" autocomplete="email" required>
<label for="wc-bedrijf">Bedrijf (optioneel)</label><input id="wc-bedrijf" name="bedrijf" autocomplete="organization">
<input name="bot-veld" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
<p><button class="knop geel" type="submit">Stuur mij een gratis concept</button></p>
<p class="noot">We gebruiken je gegevens alleen voor dit concept en de prijs. <a href="privacy.html">Privacyverklaring</a>.</p>
<p id="wc-lead-melding" class="melding" role="status" aria-live="polite"></p></form>
<style>.wc-score{font-size:3rem;font-weight:800;line-height:1;margin:.2em 0}.wc-balk{display:grid;grid-template-columns:7.5em 1fr 2.5em;gap:10px;align-items:center;margin:6px 0}.wc-balk span.b{height:10px;border-radius:6px;background:#e6e2da;overflow:hidden}.wc-balk span.b i{display:block;height:100%;background:#1f6f5c}.wc-balk span.b i.laag{background:#b4442f}.wc-balk span.b i.mid{background:#c58b1c}.wc-punten li{margin:.35em 0}#wc-uitslag h3,#wc-uitslag h2{color:inherit}</style>
<script>
const SBK={url:"https://eyrfizayagcwaxbxyeuh.supabase.co",key:"sb_publishable_OXoe3_8uenkdDoeuCq4G9A_MXOTuWjb"};
const wf=document.getElementById("wc"),wm=document.getElementById("wc-melding"),wu=document.getElementById("wc-uitslag"),lf=document.getElementById("wc-lead"),lm=document.getElementById("wc-lead-melding");
let laatste=null;
const esc=t=>String(t).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const balk=(n,v)=>`<div class="wc-balk"><span>${n}</span><span class="b"><i class="${v<50?"laag":v<80?"mid":""}" style="width:${v}%"></i></span><span>${v}</span></div>`;
const vooraf=new URLSearchParams(location.search).get("url");if(vooraf)document.getElementById("wc-url").value=vooraf;
wf.addEventListener("submit",async e=>{e.preventDefault();const url=wf.url.value.trim();if(!url){wm.textContent="Vul eerst je webadres in.";return}
 const knop=wf.querySelector("button");knop.disabled=true;wm.textContent="Bezig met checken…";wu.hidden=true;lf.hidden=true;
 try{const r=await fetch("/api/check?url="+encodeURIComponent(url));const d=await r.json();
  if(d.fout){wm.textContent=d.fout;return}
  laatste=d;wm.textContent="";const o=d.onderdelen;
  wu.innerHTML=`<h2>Uitslag voor ${esc(new URL(d.url).hostname)}</h2><p class="wc-score">${d.score}<small style="font-size:1rem;font-weight:400"> / 100</small></p>`+balk("Snelheid",o.snelheid)+balk("Mobiel",o.mobiel)+balk("Google",o.google)+balk("Contact",o.contact)+balk("Veiligheid",o.veilig)+
  (d.punten.length?`<h3>Wat je bezoekers of vindbaarheid kost</h3><ul class="wc-punten">${d.punten.map(p=>"<li>"+esc(p)+"</li>").join("")}</ul>`:`<p>Netjes: op de basis zien we geen grote problemen. In een concept laten we graag zien wat er nog beter kan.</p>`)+
  `<p class="noot">Eerste reactie server: ${(d.meting.ttfb/1000).toFixed(1)} s, pagina ${d.meting.kb} kB${d.meting.cms?", gebouwd met "+esc(d.meting.cms):""}. Dit is een snelle meting van je homepage, geen volledige audit.</p>`;
  wu.hidden=false;lf.hidden=false;if(window.cgEvent)cgEvent("website_check_gedaan",{score:d.score});
 }catch(_){wm.textContent="De check lukte nu niet. Probeer het zo nog eens."}finally{knop.disabled=false}});
if(vooraf)wf.requestSubmit();
lf.addEventListener("submit",async e=>{e.preventDefault();const d=Object.fromEntries(new FormData(lf));if(d["bot-veld"])return;
 if(!d.naam||!d.email||!lf.email.checkValidity()){lm.textContent="Vul je naam en een geldig e-mailadres in.";return}
 const knop=lf.querySelector("button");knop.disabled=true;lm.textContent="Je aanvraag wordt verstuurd…";
 const idee="Website-check aanvraag. Site: "+(laatste?laatste.url:"")+". Score: "+(laatste?laatste.score:"?")+"/100. Punten: "+(laatste?laatste.punten.join(" | "):"");
 try{const r=await fetch(SBK.url+"/rest/v1/website_aanvragen",{method:"POST",headers:{apikey:SBK.key,Authorization:"Bearer "+SBK.key,"Content-Type":"application/json",Prefer:"return=minimal"},body:JSON.stringify({id:crypto.randomUUID(),naam:d.naam,email:d.email,bedrijf:d.bedrijf||null,pakket:"Website-check",idee:idee.slice(0,4000),fotos:[],taal:"nl",pagina:location.pathname})});
  if(!r.ok)throw 0;if(window.cgEvent){cgEvent("generate_lead",{form:"website-check"})}location.href="bedankt?n="+encodeURIComponent(d.naam.split(" ")[0]);
 }catch(_){knop.disabled=false;lm.innerHTML='Versturen lukte niet. Mail je webadres naar <a href="mailto:info@collensgroup.com?subject=Website-check">info@collensgroup.com</a>, dan sturen we je het concept.'}});
</script>
<h2>Waarom een website-check?</h2>
<p>De meeste bezoekers zien je website eerst op hun telefoon. Laadt de pagina traag, valt tekst buiten beeld of staat je telefoonnummer er niet klikbaar op, dan zijn ze binnen een paar seconden weg. In Google telt de basis ook mee: een duidelijke titel en omschrijving, één hoofdkop en beschrijvingen bij afbeeldingen.</p>
<h2>Wat doen we met de uitslag?</h2>
<p>Niets, tenzij je zelf een gratis concept aanvraagt. Dan bouwen we binnen 48 uur een concept van je homepage waarin de verbeterpunten zijn opgelost, met je eigen diensten en gegevens. Daarna krijg je een vaste prijs. Bekijk ook <a href="website-laten-maken.html">website laten maken</a> en <a href="prijzen.html">alle prijzen</a>.</p>
"""


def pagina(page, faq_html, faq_ld):
    return page("website-check.html", "Gratis website-check: hoe scoort jouw website? | Collens Group",
                "Test gratis je website: snelheid, mobiel, Google-basis, veiligheid en contact. Direct een score met verbeterpunten, zonder account.",
                FORMULIER + faq_html(FAQ_WC) + "</article>",
                crumbs=[("Home", "index.html"), ("Gratis website-check", "website-check.html")], extra_ld=[faq_ld(FAQ_WC)])
