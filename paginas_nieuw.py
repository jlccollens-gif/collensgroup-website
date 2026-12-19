"""Nieuwe pagina's (18-11-2026): prijzen, over ons, pakketkiezer, bedankt, vergelijkpagina's en artikelen.
Alleen feiten die al op de site staan (prijzen, doorlooptijden, werkwijze, eigen apps). Marktbedragen met bron."""
import datetime
from boek import boek_alinea, boek_rel

NOINDEX = '<meta name="robots" content="noindex, follow">'


def bouw(page, e, faq_html, faq_ld, DIENSTEN, PAKKETTEN, VANDAAG, CONFIG):
    pages, items = [], []
    art = lambda kop: {"@type": "Article", "headline": kop, "dateModified": "@@BIJGEWERKT_ISO@@", "datePublished": "@@GEPUBLICEERD_ISO@@", "inLanguage": "nl", "author": {"@id": "#org"}, "publisher": {"@id": "#org"}}
    cta = lambda txt="Vraag je gratis concept aan": f'<p style="margin-top:24px"><a class="knop geel" href="index.html#contact">{txt}</a></p>'
    d = {x["slug"]: x for x in DIENSTEN}
    prijs = lambda p: "€" + f"{p:,}".replace(",", ".")

    # ---------- PRIJZEN ----------
    def kaart(n, p, t, it, href, mid=False):
        lis = "".join(f"<li>{e(x)}</li>" for x in it)
        return (f'<article class="pakket{" mid" if mid else ""}"><h3>{e(n)}</h3>'
                f'<div class="prijs">{p}<small>vanaf, excl. 21% btw</small></div>'
                f'<ul>{lis}</ul><p class="duur">Klaar in {e(t)}</p>'
                f'<a class="knop{" geel" if mid else " knop-rand"}" href="{href}">Bekijk wat je krijgt</a></article>')
    def extras(lijst):
        return '<dl class="prijs-extra">' + "".join(f'<div><dt>{e(n)}<span>{e(s)}</span></dt><dd>{e(p)}</dd></div>' for n, p, s in lijst) + '</dl>'
    groepen = []
    titels = {"website-laten-maken": ("websites", "Websites en webshops", "Van een one-page tot een complete webshop met iDEAL."),
              "game-laten-maken": ("games", "Games", "Een game in jouw huisstijl, voor de browser of de app stores."),
              "ai-automatisering": ("ai", "AI en automatisering", "Minder handwerk: koppelingen, chatbots en slimme assistenten.")}
    for slug in ("website-laten-maken", "app", "game-laten-maken", "ai-automatisering"):
        if slug == "app":
            href = "app-laten-maken-kosten.html"
            kaarten = (kaart("Basis / MVP-app", "€4.950", "3–5 weken", ["Tot 5 schermen", "Strak basisontwerp", "Publicatieklaar voor iOS of Android"], href)
                       + kaart("Standaard-app", "€8.950", "6–10 weken", ["5 tot 12 schermen", "Accounts, database en pushmeldingen", "Live in App Store én Google Play"], href, True)
                       + kaart("Maatwerk / Pro-app", "€16.500", "10–16+ weken", ["12+ schermen en beheerdashboard", "Betalingen en abonnementen", "Meerdere gebruikersrollen"], href))
            ex = [("Ontwikkeling per uur", "€67,50 per uur", "Uitbreidingen en losse opdrachten"),
                  ("Onderhoud Basis", "€85,50 per maand", "Monitoring, kritieke bugfixes en updates voor nieuwe iOS- en Android-versies"),
                  ("Onderhoud Groei & Support", "€265,50 per maand", "Alles uit Basis, plus tot 4 uur aanpassingen per maand en voorrang bij storingen")]
            groepen.append(("apps", "Apps voor iPhone en Android", "Van een eerste versie om je idee te testen tot een compleet platform.", kaarten, ex, href))
            continue
        x = d[slug]; anker, kop, sub = titels[slug]
        kaarten = "".join(kaart(n, prijs(p), t, it[:3], f"{slug}.html", i == 1) for i, (n, p, t, it) in enumerate(x["pakketten"]))
        groepen.append((anker, kop, sub, kaarten, x["extra"], f"{slug}.html"))
    groepen.append(("reels", "Reels en korte video's", "Korte video's voor TikTok, Instagram en YouTube Shorts, gemaakt van jouw eigen beelden.",
        kaart("Reels-pakket", "€295", "5 werkdagen", ["4 video's van 15 tot 30 seconden", "Ondertitels, muziek en je logo", "1 correctieronde per video"], "reels-laten-maken.html")
        + kaart("Reels per maand", "€495 per maand", "4 weken, elke maand opnieuw", ["8 video's per maand", "Vaste planning en maandelijkse terugblik", "Maandelijks opzegbaar"], "reels-laten-maken.html", True),
        [("Losse bewerking", "€67,50 per uur", "Inkorten, ondertitelen of omzetten naar staand formaat")], "reels-laten-maken.html"))
    groepen.append(("advertenties", "Advertenties (Meta en Google)", "Advertenties en campagnes voor Facebook, Instagram en Google. Je advertentiebudget betaal je rechtstreeks aan het platform.",
        kaart("Advertenties maken", "€195", "5 werkdagen", ["3 varianten beeld of video, met kop en tekst", "Klaar om te plaatsen", "1 correctieronde"], "advertenties-laten-maken.html")
        + kaart("Campagne opzetten", "€395 eenmalig", "1 week", ["Account en meting klaarzetten", "Doelgroepen of zoekwoorden bepalen", "1 campagne live op jouw account"], "advertenties-laten-maken.html", True)
        + kaart("Advertenties en beheer per maand", "€295 per maand", "doorlopend", ["Campagnes bijhouden en bijsturen", "Nieuwe advertenties per maand", "Maandelijkse terugblik, maandelijks opzegbaar"], "advertenties-laten-maken.html"),
        [("Losse aanpassing", "€67,50 per uur", "Extra variant of kleine wijziging in de campagne")], "advertenties-laten-maken.html"))
    snel = '<nav class="prijs-nav" aria-label="Spring naar">' + "".join(f'<a href="#{g[0]}">{e(g[1])}</a>' for g in groepen) + '<a href="boeken.html">Boeken</a></nav>'
    secties = "".join(f'<div class="prijs-groep" id="{g[0]}"><h2>{e(g[1])}</h2><p class="prijs-sub">{e(g[2])}</p>'
                      f'<div class="pakketten">{g[3]}</div><h3 class="extra-kop">Extra&rsquo;s en onderhoud</h3>{extras(g[4])}</div>' for g in groepen)
    faq_p = [("Staat de btw erbij?", "Ja. De prijzen op onze site zijn exclusief 21% btw; die komt op de offerte erbij. Externe kosten, zoals een domeinnaam of de kosten van een betaalprovider, betaal je rechtstreeks aan die partij. Die staan vooraf in de offerte, zodat je niet voor verrassingen komt te staan."),
             ("Wat betekent 'vanaf'?", "Bij 'vanaf' hoort het pakket zoals het op de pagina beschreven staat, met het aantal pagina's, schermen of producten dat erbij hoort. Past jouw project daarin, dan is dat je prijs. Wijkt het af, bijvoorbeeld omdat je een extra koppeling of meer pagina's wilt, dan krijg je vooraf een vaste prijs op maat. Meerwerk doen we alleen na jouw akkoord, dus je wordt nooit achteraf verrast."),
             ("Welke kosten komen er buiten jullie prijs bij?", "Externe kosten betaal je rechtstreeks aan de partij: een domeinnaam (meestal €10 tot €25 per jaar), Apple Developer Account ($99 per jaar), Google Play ($25 eenmalig) en eventuele hosting. Ze staan vooraf in de offerte."),
             ("Hoe betaal ik?", "Bij apps in drie delen: 40% bij akkoord op de offerte, 40% als je een testversie hebt goedgekeurd en 20% bij oplevering. Zo betaal je nooit alles vooraf en zie je steeds eerst resultaat. Bij kleinere opdrachten, zoals een website of automatisering, staat de betaling vooraf in de offerte. Alle prijzen zijn exclusief 21% btw."),
             ("Wat als ik niet tevreden ben?", "Dan krijg je je geld terug. Je ziet eerst een gratis concept. Ga je verder en ben je na twee correctierondes nog niet blij met het ontwerp, dan stoppen we voordat we gaan bouwen en krijg je alles terug wat je hebt betaald. Werkt na oplevering iets niet zoals afgesproken, dan herstellen we dat binnen 30 dagen gratis. De precieze regels staan in de voorwaarden."),
             ("Is er echt een gratis concept?", "Ja. Binnen 48 uur krijg je een gratis concept dat speciaal voor jouw bedrijf is ontworpen, zonder verplichtingen. Zo zie je eerst hoe het eruit kan zien en of het bij je past. Pas als je het concept goed vindt, maken we een vaste prijs. Vind je het niets, dan heb je niets betaald en zit je nergens aan vast.")]
    pages.append(page("prijzen.html", "Prijzen website, app, game en AI | Collens Group",
        "Alle prijzen op een rij: website vanaf €795, webshop vanaf €2.450, app vanaf €4.950, game vanaf €2.450 en AI vanaf €595. Prijzen exclusief 21% btw.",
        f'''<article class="tekst breed"><h1>Prijzen: website, app, game en AI laten maken</h1>
<p class="lead2">Weet vooraf precies wat je betaalt. Alle prijzen zijn exclusief 21% btw.</p>
<ul class="zeker"><li><strong>Eerst gratis concept</strong>Binnen 48 uur zie je hoe het eruitziet</li><li><strong>Vaste prijs</strong>Meerwerk alleen na jouw akkoord</li><li><strong>Betalen in delen</strong>Bij apps 40 / 40 / 20%, nooit alles vooraf</li><li><strong>Jij bent eigenaar</strong>Site, domein en inhoud op jouw naam</li></ul>
{snel}{secties}
<p class="noot">Bij &ldquo;vanaf&rdquo; hoort het pakket zoals beschreven. Wijkt jouw project daarvan af, dan krijg je vooraf een vaste prijs op maat.</p>
<div class="info-duo">
<div class="info-kaart"><h2>Twijfel je welk pakket past?</h2><p>Beantwoord drie korte vragen en zie direct welk pakket bij jouw plannen en budget hoort. Liever even sparren? Stel je vraag aan de Collens-assistent, onze AI-adviseur. Hij kent alle pakketten en prijzen en is dag en nacht bereikbaar.</p>
<p class="knoppen"><a class="knop geel" href="pakketkiezer.html">Start de pakketkiezer</a><a class="knop knop-rand" href="index.html#contact" data-chat-open>Vraag het de assistent</a></p></div>
<div class="info-kaart donker"><h2>Waarom zijn we goedkoper?</h2><p>We bouwen met moderne tools en veel automatisering. Dat scheelt uren, en dat voordeel geven we aan jou door.</p>
<table class="vgl"><tr><th></th><th>Markt (NL)</th><th>Bij ons</th></tr>
<tr><td>Simpele website (1–5 pagina's)</td><td>freelancer €750 – €1.500<br>bureau €1.500 – €3.500</td><td>vanaf €795</td></tr>
<tr><td>Zakelijke website</td><td>freelancer €800 – €3.000<br>bureau €2.500 – €12.000</td><td>vanaf €1.495</td></tr>
<tr><td>Eenvoudige app</td><td>€5.000 – €25.000</td><td>vanaf €4.950</td></tr></table>
<p class="bron">Bronnen: <a href="https://rudys.ai/nl/website-laten-maken-kosten" rel="nofollow noopener">Rudys.AI kostengids</a>, <a href="https://www.appypie.com/nl/website-bouwer" rel="nofollow noopener">Appy Pie (prijzen gelezen 28-10-2026)</a>, <a href="https://searchlab.nl/kosten/wat-kost-een-app-laten-maken" rel="nofollow noopener">Searchlab (2026)</a>. Geraadpleegd december 2026.</p></div>
</div>
<h2>Veelgestelde vragen over prijzen</h2>{faq_html(faq_p)}{cta("Vraag een vaste prijs aan")}
<p class="bron" style="margin-top:22px">Zie ook: <a href="website-laten-maken.html">Website laten maken</a> · <a href="app-laten-maken-kosten.html">Wat kost een app?</a> · <a href="game-laten-maken.html">Game laten maken</a> · <a href="ai-automatisering.html">AI en automatisering</a></p></article>''',
        crumbs=[("Home", "index.html"), ("Prijzen", "prijzen.html")], extra_ld=[faq_ld(faq_p)]))

    # ---------- OVER ONS ----------
    pages.append(page("over-ons.html", "Over ons: werkwijze en eigen projecten | Collens Group",
        "Collens Group maakt websites, apps, games en AI met een vaste prijs. Bekijk onze werkwijze en eigen projecten: LubbyC, Koffer Vol! en Eiland Express.",
        f'''<article class="tekst breed"><h1>Over Collens Group</h1>
<p class="lead2">We maken websites, apps, games en AI-oplossingen voor ondernemers in Nederland, België en de rest van de wereld, met een vaste prijs vooraf en een gratis concept voordat je iets betaalt.</p>
<h2>Wat we doen</h2><p>Collens Group is een klein, onafhankelijk digitaal bedrijf. We bouwen <a href="website-laten-maken.html">websites en webshops</a>, <a href="app-laten-maken-kosten.html">apps voor iPhone en Android</a>, <a href="game-laten-maken.html">games</a> en <a href="ai-automatisering.html">AI-automatisering en chatbots</a>. We werken volledig online, zodat je niet hoeft te reizen en wij onze prijzen laag kunnen houden.</p>
<h2>Wie zit erachter?</h2><figure class="maker-foto"><picture><source srcset="img/jeffrey-collens.webp" type="image/webp"><img src="img/jeffrey-collens.jpg" width="560" height="700" alt="Jeffrey Collens, oprichter van Collens Group" loading="lazy" decoding="async"></picture><figcaption>Jeffrey Collens, oprichter. Bereikbaar via <a href="mailto:info@collensgroup.com">info@collensgroup.com</a> of WhatsApp <a href="https://wa.me/31616308229" rel="noopener">06 16308229</a>.</figcaption></figure><p>Collens Group is opgericht door Jeffrey Collens. Hij bouwt met moderne AI-tools en controleert elk concept, elke tekst en elke oplevering zelf voordat het naar een klant gaat. Je mailt dus rechtstreeks met de maker, niet met een accountmanager.</p>{boek_alinea()}
<h2>Waar we werken</h2><p>Overal. We werken volledig online, per mail en video, met ondernemers in Nederland en België en daarbuiten, bijvoorbeeld in het Verenigd Koninkrijk, Ierland, de Verenigde Staten, Canada, Australië en Nieuw-Zeeland. Je kunt met ons in het Nederlands of het Engels werken. De prijzen zijn overal dezelfde prijzen in euro, exclusief 21% btw.</p>
<h2>Zo werken we</h2><ul class="kaart-lijst">
<li><strong>Vaste prijs vooraf.</strong> Je weet wat je betaalt voordat we beginnen. Meerwerk doen we alleen na jouw akkoord.</li>
<li><strong>Eerst een gratis concept.</strong> Binnen 48 uur zie je hoe het eruit kan zien, zonder verplichtingen.</li>
<li><strong>Vaste prijs vooraf.</strong> Er komt 21% btw bij.</li>
<li><strong>Jij blijft eigenaar.</strong> De site, het domein en de inhoud staan op jouw naam; apps staan in je eigen Apple- en Google-account en de broncode is na de laatste betaling van jou.</li>
<li><strong>Eerlijk over wat we niet doen.</strong> We bouwen geen grote 3D-games of online multiplayer, en we werken niet op locatie.</li></ul>
<h2>Wat we zelf bouwden</h2><p>Wat we voor onszelf maken, maken we ook voor jou. Zo testen we onze werkwijze eerst op onszelf:</p>
<ul><li><a href="app-lubbyc.html"><strong>LubbyC</strong></a>, een reisgids-app met dagplannen en reistips voor 24 landen, waarin je ook reizigers in de buurt ontmoet.</li>
<li><a href="app-koffer-vol.html"><strong>Koffer Vol!</strong></a>, een inpakpuzzel met 100 levels in 10 landen.</li>
<li><a href="app-eiland-express.html"><strong>Eiland Express</strong></a>, een 3D-rijgame met een songthaew op een tropisch eiland.</li>
<li><a href="app-manu-en-khanun.html"><strong>Manu en Khanun</strong></a>, een animatieserie voor kinderen.</li></ul>
<p>Op de <a href="apps.html">projectenpagina</a> zie je hoe ze eruitzien en in welke fase ze zijn.</p>
<h2>Contact</h2><p>Mail ons op <a href="mailto:{CONFIG["email"]}">{CONFIG["email"]}</a> of gebruik het <a href="index.html#contact">aanvraagformulier</a>. Je krijgt binnen 48 uur een reactie.</p>
{cta()}</article>''',
        crumbs=[("Home", "index.html"), ("Over ons", "over-ons.html")],
        extra_ld=[{"@type": "AboutPage", "name": "Over Collens Group", "about": {"@id": "#org"}}, {"@type": "Person", "name": "Jeffrey Collens", "jobTitle": "Oprichter", "worksFor": {"@id": "#org"}}]))

    # ---------- BEDANKT (niet indexeren) ----------
    pages.append(page("bedankt.html", "Bedankt voor je aanvraag | Collens Group",
        "Je aanvraag bij Collens Group is ontvangen. Dit is wat er nu gebeurt en wanneer je van ons hoort.",
        '''<article class="tekst"><h1 id="bedankt-kop">Bedankt, je aanvraag is ontvangen</h1>
<p class="lead2">Binnen 48 uur krijg je een reactie op het e-mailadres dat je hebt ingevuld.</p>
<h2>Wat gebeurt er nu?</h2><ol><li>We lezen je aanvraag en sturen je een paar korte vragen als er iets onduidelijk is.</li><li>Je krijgt een gratis concept, zonder verplichtingen.</li><li>Bevalt het, dan krijg je een vaste prijs en planning. Pas na jouw akkoord beginnen we.</li></ol>
<p>Zie je niets binnen 48 uur? Kijk dan in je ongewenste e-mail of mail ons rechtstreeks via <a href="mailto:''' + CONFIG["email"] + '''">''' + CONFIG["email"] + '''</a>.</p>
<p style="margin-top:24px"><a class="knop" href="index.html">Terug naar de startpagina</a> <a class="knop" href="apps.html" style="margin-left:8px">Bekijk onze eigen apps</a></p></article>
<script>try{const n=new URLSearchParams(location.search).get("n");if(n)document.getElementById("bedankt-kop").textContent="Bedankt "+n+", je aanvraag is ontvangen"}catch(_){}</script>''',
        extra_head=NOINDEX, crumbs=[("Home", "index.html")]))

    # ---------- BOEK-DOWNLOAD (niet indexeren; link uit de bestelmail, NL + EN) ----------
    pages.append(page("boek-download.html", "Je downloads | Collens Group",
        "Download je e-books van Collens Group: je bestanden staan klaar via de link uit je bestelmail.",
        '''<article class="tekst"><h1 id="dl-kop">Je downloads worden geladen…</h1>
<p id="dl-intro" class="lead2"></p><ul id="dl-lijst" style="font-size:1.05rem;line-height:2"></ul>
<p id="dl-noot" style="color:#6b7280;font-size:14px"></p>
<p>Vragen? / Questions? <a href="mailto:''' + CONFIG["email"] + '''">''' + CONFIG["email"] + '''</a></p></article>
<script>(function(){var q=new URLSearchParams(location.search),nr=q.get("nr")||"",t=q.get("t")||"";
var K=document.getElementById("dl-kop"),I=document.getElementById("dl-intro"),L=document.getElementById("dl-lijst"),N=document.getElementById("dl-noot");
function fout(en,verl){K.textContent=en?(verl?"This download link has expired":"This download link is not valid"):(verl?"Deze downloadlink is verlopen":"Deze downloadlink is ongeldig");I.textContent=en?"Email us and we\'ll send you a new link.":"Mail ons, dan sturen we je een nieuwe link.";}
if(!nr||!t){fout(false,false);return;}
fetch("https://eyrfizayagcwaxbxyeuh.supabase.co/functions/v1/collensgroup",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({actie:"downloads",nr:nr,t:t})})
.then(function(r){return r.json()}).then(function(d){if(!d.ok){fout(!!d.en,d.reden==="verlopen");return;}
var en=!!d.en;document.documentElement.lang=en?"en":"nl";K.textContent=en?"Your e-books \u2014 order "+d.nr:"Je e-books \u2014 bestelling "+d.nr;
I.textContent=en?"Thank you for your purchase. Download your files below:":"Bedankt voor je aankoop. Download hieronder je bestanden:";
(d.links||[]).forEach(function(l){var li=document.createElement("li"),a=document.createElement("a");a.href=l.url;a.textContent=l.naam.replace(/[-_]/g," ").replace(/\.pdf$/i," (PDF)");a.setAttribute("download","");li.appendChild(a);L.appendChild(li);});
if(!(d.links||[]).length){I.textContent=en?"Your files are being prepared. You will receive them by email.":"Je bestanden worden klaargezet. Je ontvangt ze per mail.";}
N.textContent=en?"Links stay valid for 14 days. Save the files on your device.":"Links blijven 14 dagen geldig. Sla de bestanden op je apparaat op.";})
.catch(function(){fout(false,false);});})();</script>''',
        extra_head=NOINDEX, crumbs=[("Home", "index.html")]))

    # ---------- PAKKETKIEZER ----------
    pages.append(page("pakketkiezer.html", "Pakketkiezer: welk pakket past bij mij? | Collens Group",
        "Beantwoord drie korte vragen en zie welk pakket bij je past, met prijs en doorlooptijd. Prijzen vanaf €595, exclusief 21% btw.",
        '''<article class="tekst breed"><h1>Welk pakket past bij mij?</h1>
<p class="lead2">Drie korte vragen. Je ziet direct welk pakket het beste past, met richtprijs en doorlooptijd. Het advies is een richting; je krijgt altijd eerst een gratis concept en een vaste prijs op maat.</p>
<form id="kiezer" class="kiezer" onsubmit="return false">
<fieldset><legend>1. Wat wil je laten maken?</legend>
<label><input type="radio" name="soort" value="website" checked> Een website</label>
<label><input type="radio" name="soort" value="webshop"> Een webshop</label>
<label><input type="radio" name="soort" value="app"> Een app voor iPhone en Android</label>
<label><input type="radio" name="soort" value="game"> Een game</label>
<label><input type="radio" name="soort" value="ai"> AI of automatisering</label></fieldset>
<fieldset id="v2"><legend>2. Hoe groot is het ongeveer?</legend><div id="v2opties"></div></fieldset>
<fieldset><legend>3. Hoe snel wil je live?</legend>
<label><input type="radio" name="tempo" value="snel" checked> Zo snel mogelijk</label>
<label><input type="radio" name="tempo" value="gewoon"> Binnen een paar weken is prima</label>
<label><input type="radio" name="tempo" value="rustig"> Geen haast</label></fieldset></form>
<section id="advies" class="kiezer-advies" aria-live="polite"></section>
<script>
const SOORTEN={
 website:{v:["Alles op één pagina","Een paar pagina's (tot 6)"],r:[{n:"One-page website",p:795,t:"3–5 dagen",u:"website-laten-maken"},{n:"Bedrijfswebsite",p:1495,t:"2–3 weken",u:"website-laten-maken"}]},
 webshop:{v:["Tot ongeveer 50 producten","Meer dan 50 producten of speciale wensen"],r:[{n:"Webshop",p:2450,t:"3–5 weken",u:"webshop-laten-maken"},{n:"Webshop op maat (prijs na intake)",p:2450,t:"in overleg",u:"webshop-laten-maken"}]},
 app:{v:["Een eenvoudig idee testen (tot 5 schermen)","Een complete app met accounts en database","Een groot platform met betalingen en beheer"],r:[{n:"Basis / MVP-app",p:4950,t:"3–5 weken",u:"app-laten-maken-kosten"},{n:"Standaard-app",p:8950,t:"6–10 weken",u:"app-laten-maken-kosten"},{n:"Maatwerk / Pro-app",p:16500,t:"10–16+ weken",u:"app-laten-maken-kosten"}]},
 game:{v:["Een kleine game voor een merk of actie","Een casual game","Een 2D-game met levels"],r:[{n:"Merkgame",p:2450,t:"in overleg",u:"game-laten-maken"},{n:"Casual game",p:5950,t:"in overleg",u:"game-laten-maken"},{n:"2D-game met levels",p:11950,t:"in overleg",u:"game-laten-maken"}]},
 ai:{v:["Een taak automatiseren","Een chatbot op mijn website","Een assistent met meerdere koppelingen"],r:[{n:"Automatisering",p:595,t:"2–5 dagen",u:"ai-automatisering"},{n:"AI-chatbot",p:1495,t:"ongeveer 1 week",u:"chatbot-laten-maken"},{n:"AI-assistent",p:2450,t:"in overleg",u:"ai-automatisering"}]}};
const f=document.getElementById("kiezer"),o=document.getElementById("v2opties"),a=document.getElementById("advies");
let gebruikt=false,advies="",laatsteprijs=0;
const eur=n=>"€"+n.toLocaleString("nl-NL");
function opties(){const s=f.soort.value;o.innerHTML=SOORTEN[s].v.map((t,i)=>`<label><input type="radio" name="groot" value="${i}" ${i===0?"checked":""}> ${t}</label>`).join("")}
function toon(){const s=f.soort.value,i=+(f.groot&&f.groot.value||0),r=SOORTEN[s].r[Math.min(i,SOORTEN[s].r.length-1)];advies=r.n;laatsteprijs=r.p;
 const idee=encodeURIComponent("Ik heb interesse in: "+r.n+" ("+eur(r.p)+"). Mijn wens: "),pk=({website:"Website",webshop:"Webshop",app:"App",game:"Game",ai:"AI of automatisering"})[s];
 const tempo=f.tempo.value==="snel"?" Je wilt snel live; vertel in je aanvraag je gewenste datum.":"";
 a.innerHTML=`<h2>Ons advies: ${r.n}</h2><p class="kiezer-prijs">vanaf ${eur(r.p)} <small>excl. 21% btw</small></p><p>Klaar in ${r.t}.${tempo}</p><p><a class="knop geel" href="index.html?pakket=${encodeURIComponent(pk)}&idee=${idee}#contact">Vraag je gratis concept aan</a> <a class="knop" href="${r.u}.html" style="margin-left:8px">Lees meer over dit pakket</a></p><p class="noot">Dit is een richting. Je krijgt altijd eerst een gratis concept en een vaste prijs op maat.</p>`}
f.addEventListener("change",e=>{if(e.target.name==="soort")opties();toon();if(!gebruikt){gebruikt=true;if(window.cgEvent)cgEvent("pakketkiezer_gebruikt",{})}});opties();toon();
a.addEventListener("click",e=>{if(e.target.closest("a.knop.geel")&&window.cgEvent)cgEvent("pakketkiezer_cta",{advies:advies,value:laatsteprijs,currency:"EUR"})});
</script><h2>Hoe komt dit advies tot stand?</h2>
<p>De pakketkiezer koppelt je antwoorden aan onze vaste pakketten. Een website met alles op één pagina past bij een starter of een zzp'er met één dienst. Heb je meerdere diensten, een team of wil je per dienst gevonden worden in Google, dan past een bedrijfswebsite tot 6 pagina's beter. Verkoop je producten online, dan kom je uit bij een webshop. Voor een app tellen vooral het aantal schermen, of gebruikers moeten inloggen en of er betalingen in zitten.</p>
<p>Het advies is een startpunt, geen offerte. Twijfel je tussen twee pakketten, kies dan het kleinste: uitbreiden kan altijd, en je betaalt dan alleen het verschil. Wil je het precies weten, reken het dan door met de <a href="kostencalculator.html">kostencalculator</a> of bekijk <a href="prijzen.html">alle prijzen</a>.</p>
<h2>Wat gebeurt er na je aanvraag?</h2>
<p>Je krijgt binnen 48 uur een paar korte vragen en daarna een gratis concept. Pas als je tevreden bent, spreken we een vaste prijs af. Je zit nergens aan vast tot je zelf ja zegt.</p></article>''',
        crumbs=[("Home", "index.html"), ("Pakketkiezer", "pakketkiezer.html")]))

    # ---------- KOSTENCALCULATOR ----------
    pages.append(page("kostencalculator.html", "Kostencalculator website en webshop | Collens Group",
        "Reken zelf uit wat je website of webshop kost: kies het type, extra pagina's en onderhoud. Prijzen exclusief 21% btw.",
        '''<article class="tekst breed"><h1>Kostencalculator website en webshop</h1>
<p class="lead2">Stel je website samen en zie direct wat het kost. Alle bedragen zijn exclusief 21% btw. Je krijgt altijd eerst een gratis concept en een vaste prijs op maat.</p>
<form id="calc" class="kiezer" onsubmit="return false">
<fieldset><legend>1. Wat heb je nodig?</legend>
<label><input type="radio" name="type" value="795|3–5 dagen|One-page website" checked> One-page website (alles op één pagina)</label>
<label><input type="radio" name="type" value="1495|2–3 weken|Bedrijfswebsite (tot 6 pagina's)"> Bedrijfswebsite (tot 6 pagina's)</label>
<label><input type="radio" name="type" value="2450|3–5 weken|Webshop (tot 50 producten)"> Webshop (tot 50 producten)</label></fieldset>
<fieldset><legend>2. Extra pagina's</legend>
<label>Aantal extra pagina's: <input type="number" id="extra" min="0" max="30" value="0" style="width:80px"> <small>(€95 per pagina)</small></label></fieldset>
<fieldset><legend>3. Onderhoud</legend>
<label><input type="radio" name="zorg" value="0" checked> Geen onderhoud, ik regel het zelf</label>
<label><input type="radio" name="zorg" value="29"> Wij houden de website bij (€29 per maand)</label></fieldset></form>
<section id="uitkomst" class="kiezer-advies" aria-live="polite"></section>
<script>
const c=document.getElementById("calc"),u=document.getElementById("uitkomst"),x=document.getElementById("extra");
let gebruikt=false,laatsteTot=0;
const eur=n=>"€"+n.toLocaleString("nl-NL");
function reken(){const [p,t,n]=c.type.value.split("|"),ex=Math.max(0,Math.min(30,+x.value||0)),m=+c.zorg.value,tot=+p+ex*95;laatsteTot=tot;
 const idee=encodeURIComponent("Ik heb interesse in: "+n+(ex?" met "+ex+" extra pagina's":"")+(m?" en onderhoud":"")+" (richtprijs "+eur(tot)+"). Mijn wens: ");
 u.innerHTML=`<h2>Jouw richtprijs</h2><p class="kiezer-prijs">${eur(tot)} <small>eenmalig, excl. 21% btw</small></p>${m?`<p>Plus ${eur(m)} per maand voor onderhoud.</p>`:""}<p>${n}${ex?` + ${ex} extra pagina's`:""}. Klaar in ongeveer ${t}.</p><p><a class="knop geel" href="index.html?pakket=Website&idee=${idee}#contact">Vraag je gratis concept aan</a> <a class="knop" href="prijzen.html" style="margin-left:8px">Alle prijzen</a></p><p class="noot">Dit is een richtprijs. Externe kosten zoals een domeinnaam staan altijd apart in je offerte. Niet zeker wat past? Probeer de <a href="pakketkiezer.html">pakketkiezer</a>. Heb je al een site? Doe eerst de <a href="website-check.html">gratis website-check</a>.</p>`}
c.addEventListener("input",()=>{reken();if(!gebruikt){gebruikt=true;if(window.cgEvent)cgEvent("kostencalculator_gebruikt",{})}});reken();
u.addEventListener("click",e=>{if(e.target.closest("a.knop.geel")&&window.cgEvent)cgEvent("kostencalculator_cta",{value:laatsteTot,currency:"EUR"})});
</script><h2>Wat zit er in deze prijs?</h2>
<p>De calculator rekent met onze vaste pakketprijzen. Daarin zitten het ontwerp, de teksten op basis van een korte intake, een mobielvriendelijke en snelle opbouw, een contactformulier en de technische basis voor Google. Bij een webshop zitten ook het inrichten van tot 50 producten, veilig betalen via iDEAL en de verzendinstellingen erbij.</p>
<h2>Wat zit er niet in?</h2>
<ul><li>Je domeinnaam: meestal €10 tot €25 per jaar, op jouw eigen naam.</li><li>Kosten van een betaalprovider per transactie, bij een webshop.</li><li>Fotografie op locatie en het schrijven van blogs, tenzij we dat apart afspreken.</li></ul>
<p>Hosting kan voor de meeste kleine sites gratis. Onderhoud is een keuze, geen verplichting. Wil je weten hoe dit zich verhoudt tot de markt, lees dan <a href="wat-kost-een-website.html">wat een website kost</a>.</p></article>''',
        crumbs=[("Home", "index.html"), ("Kostencalculator", "kostencalculator.html")]))

    import website_check
    pages.append(website_check.pagina(page, faq_html, faq_ld))

    # ---------- VERGELIJK: APP OF WEBSITE ----------
    faq_aw = [("Wat is goedkoper: een app of een website?", "Een website. Bij ons begint een website bij €795 en een app bij €4.950, allemaal exclusief 21% btw. Een website heeft ook lagere vaste kosten: geen store-accounts, en hosting kan voor kleine sites gratis. Een app is pas de investering waard als gebruikers vaak terugkomen, een account nodig hebben of meldingen moeten krijgen. Twijfel je? Dan adviseren we je eerlijk welke van de twee bij je doel past."),
              ("Kan een website ook op een telefoon werken?", "Ja. Elke website die wij bouwen is mobielvriendelijk en ontwerpen we eerst voor de telefoon, omdat de meeste bezoekers daar binnenkomen. Bezoekers hoeven niets te installeren: ze openen gewoon een link. Je kunt een website zelfs als icoon op het beginscherm laten zetten. Alleen voor pushmeldingen, offline gebruik of functies als de camera is een echte app meestal beter."),
              ("Wanneer heb ik toch een app nodig?", "Als gebruikers dagelijks of wekelijks terugkomen, een eigen account nodig hebben, pushmeldingen moeten krijgen of functies van de telefoon gebruiken, zoals de camera of locatie. Denk aan een spaarkaart, vooraf bestellen of een platform waar mensen elkaar ontmoeten, zoals onze eigen reisapp LubbyC. Gaat het vooral om informatie geven en gevonden worden in Google, dan is een website meestal slimmer en goedkoper."),
              ("Kan ik eerst met een website beginnen?", "Ja, en vaak is dat verstandig. Veel ondernemers testen hun idee eerst met een website of een kleine app (MVP) en breiden later uit als blijkt dat er vraag naar is. Teksten, foto's en huisstijl die je voor de website laat maken, gebruiken we later gewoon opnieuw voor de app. Zo betaal je pas voor een grotere stap als je zeker weet dat die zich terugverdient.")]
    pages.append(page("app-of-website.html", "App of website: wat past bij jou? | Collens Group",
        "App of website laten maken? Zo kies je: kosten, doorlooptijd en wanneer een app echt nodig is. Website vanaf €795, app vanaf €4.950, exclusief 21% btw.",
        f'''<article class="tekst breed"><h1>App of website: wat past bij jou?</h1>
<p class="lead2">Kort antwoord: begin met een website, tenzij je gebruikers dagelijks terugkomen, meldingen nodig hebben of functies van de telefoon gebruiken. Dan loont een app.</p>
<p class="bijgewerkt">Bijgewerkt op @@BIJGEWERKT_NL@@</p>
<h2>De verschillen op een rij</h2>
<div class="scroll"><table class="tabel vergelijk"><tr><th></th><th>Website</th><th>App</th></tr>
<tr><td>Kosten bij ons</td><td>vanaf €795</td><td>vanaf €4.950</td></tr>
<tr><td>Doorlooptijd</td><td>3–5 dagen tot 3–5 weken</td><td>3–5 weken tot 16+ weken</td></tr>
<tr><td>Gevonden via Google</td><td>Ja, dat is de kracht</td><td>Beperkt: mensen zoeken in de App Store of Google Play</td></tr>
<tr><td>Installeren</td><td>Niet nodig</td><td>Ja, via de store</td></tr>
<tr><td>Meldingen en telefoonfuncties</td><td>Beperkt</td><td>Ja, zoals pushmeldingen, camera en locatie</td></tr>
<tr><td>Doorlopende kosten</td><td>Domein en eventueel onderhoud vanaf €29 per maand</td><td>Apple $99 per jaar, Google $25 eenmalig, onderhoud vanaf €85,50 per maand</td></tr></table></div>
<h2>Kies een website als…</h2><ul><li>je gevonden wilt worden door mensen die iets zoeken in Google;</li><li>je je bedrijf, aanbod en prijzen wilt tonen en aanvragen wilt ontvangen;</li><li>je snel en goedkoop wilt starten;</li><li>je een <a href="webshop-laten-maken.html">webshop</a> wilt zonder dat klanten iets installeren.</li></ul>
<h2>Kies een app als…</h2><ul><li>gebruikers vaak terugkomen en een eigen account hebben;</li><li>je pushmeldingen, de camera of locatie nodig hebt;</li><li>je je eigen klanten of team een <a href="bedrijfsapp-laten-maken.html">bedrijfsapp</a> wilt geven, bijvoorbeeld voor bestellen, afspraken of werkbonnen;</li><li>de app zelf het product is, zoals onze reisapp <a href="app-lubbyc.html">LubbyC</a>.</li></ul>
<h2>Twijfel je? Begin klein</h2><p>Test je idee eerst met een website of een <a href="mvp-app-laten-maken.html">MVP-app</a>, het kleinste product waarmee echte gebruikers je idee kunnen proberen. Pas als daar vraag naar is, bouw je uit. Wil je weten wat jouw idee kost, doe dan de <a href="pakketkiezer.html">pakketkiezer</a> of lees <a href="app-laten-maken-kosten.html">wat een app kost</a>.</p>
<h2>Veelgestelde vragen</h2>{faq_html(faq_aw)}{cta()}
<p class="bron" style="margin-top:22px">Zie ook: <a href="website-laten-maken.html">Website laten maken</a> · <a href="app-laten-maken-kosten.html">App laten maken</a> · <a href="prijzen.html">Alle prijzen</a></p></article>''',
        crumbs=[("Home", "index.html"), ("App of website", "app-of-website.html")], extra_ld=[art("App of website: wat past bij jou?"), faq_ld(faq_aw)]))
    items.append(("app-of-website.html", "App of website: wat past bij jou?", "Kosten, doorlooptijd en wanneer een app echt nodig is, naast elkaar gezet."))

    # ---------- VERGELIJK: WIX OF LATEN MAKEN ----------
    faq_wx = [("Is een zelfbouw-website goedkoper?", "Aan de start vaak wel, zeker als je je eigen tijd niet meetelt. Maar reken verder dan de eerste maand. Bij een websitebouwer betaal je elke maand een abonnement, zolang je site online staat. Daarnaast ben je zelf uren kwijt aan ontwerp, teksten, foto's en techniek, en aan leren hoe de bouwer werkt. Tel die kosten op over twee of drie jaar en vergelijk dat met een vaste prijs voor een site die van jou is."),
              ("Kan ik mijn site later meenemen naar een andere partij?", "Dat hangt af van de bouwer. Bij sommige websitebouwers en bureaus staat de site of het domein op hun naam en kun je niet zomaar vertrekken. Controleer dat dus vooraf. Bij ons staan site, domein en inhoud op jouw naam, en krijg je bij vertrek alles mee. Je zit niet vast aan ons onderhoud."),
              ("Wat kost een website laten maken bij Collens Group?", "Een one-page website begint bij €795, een bedrijfswebsite met maximaal 6 pagina's bij €1.495 en een webshop bij €2.450, allemaal exclusief 21% btw. Daarna betaal je alleen een domeinnaam (meestal €10 tot €25 per jaar) en eventueel onderhoud vanaf €29 per maand. Je krijgt eerst een gratis concept en pas daarna een vaste prijs."),
              ("Kan ik beginnen met zelf bouwen en later laten maken?", "Ja, dat kan. Bewaar je teksten, foto's en logo goed, dan hoef je ze later niet opnieuw te maken. Let wel op dat je je domeinnaam op je eigen naam registreert, zodat je hem kunt meenemen. Stap je over, dan zetten we je bestaande inhoud over en verbeteren we de teksten voor Google, zodat je niet opnieuw begint.")]
    pages.append(page("zelf-website-bouwen-of-laten-maken.html", "Zelf een website bouwen of laten maken? | Collens Group",
        "Zelf een website bouwen (Wix, WordPress, Squarespace) of laten maken? Kosten, tijd, eigendom en vindbaarheid vergeleken. Website laten maken vanaf €795.",
        f'''<article class="tekst breed"><h1>Zelf een website bouwen of laten maken?</h1>
<p class="lead2">Een websitebouwer als Wix, Squarespace of WordPress is een prima keuze als je tijd hebt en zin om het te leren. Laten maken loont als je snel en professioneel online wilt zonder er zelf uren aan kwijt te zijn.</p>
<p class="bijgewerkt">Bijgewerkt op @@BIJGEWERKT_NL@@</p>
<h2>De afwegingen</h2>
<div class="scroll"><table class="tabel vergelijk"><tr><th></th><th>Zelf bouwen</th><th>Laten maken</th></tr>
<tr><td>Startkosten</td><td>Laag, vaak een abonnement per maand</td><td>Eenmalig, bij ons vanaf €795</td></tr>
<tr><td>Jouw tijd</td><td>Veel: ontwerp, teksten, techniek en zoekmachine-instellingen</td><td>Weinig: jij levert de inhoud, wij bouwen</td></tr>
<tr><td>Resultaat</td><td>Hangt af van je ervaring en de gekozen template</td><td>Afgestemd op jouw bedrijf en op Google</td></tr>
<tr><td>Eigendom en meenemen</td><td>Controleer de voorwaarden van de bouwer</td><td>Site, domein en inhoud staan op jouw naam</td></tr>
<tr><td>Hulp bij problemen</td><td>Zelf uitzoeken of via de helpdesk van de bouwer</td><td>Onderhoud optioneel vanaf €29 per maand</td></tr></table></div>
<p>Marktprijzen: volgens Trustoo kost een eenvoudige website in Nederland gemiddeld €500 tot €2.000 (<a href="https://trustoo.nl/kosten/webdesign-kosten/" rel="nofollow noopener">Trustoo, november 2026</a>). Een website laten maken bij ons begint bij €795.</p>
<h2>Zelf bouwen past als…</h2><ul><li>je plezier hebt in het uitzoeken en de tijd er voor neemt;</li><li>je site eenvoudig blijft en niet de basis is van je omzet;</li><li>je prima leeft met een standaardontwerp.</li></ul>
<h2>Laten maken past als…</h2><ul><li>je snel een professionele site wilt, bijvoorbeeld een one-page website in 3–5 dagen;</li><li>je gevonden wilt worden in Google en de technische basis goed wilt hebben;</li><li>je je tijd liever aan je bedrijf besteedt.</li></ul>
<h2>Waar je op moet letten, wat je kiest</h2><ul><li><strong>Eigendom:</strong> wie is eigenaar van het domein en de site?</li><li><strong>Totale kosten:</strong> abonnement, domein, extra functies en je eigen uren.</li><li><strong>Meenemen:</strong> kun je de site later verhuizen?</li><li><strong>Wat zit er niet in de prijs:</strong> vraag het vooraf.</li></ul>
<p>Meer hierover lees je in <a href="website-laten-maken-afspraken.html">acht dingen die je vooraf afspreekt met je websitebouwer</a>.</p>
<h2>Veelgestelde vragen</h2>{faq_html(faq_wx)}{cta()}</article>''',
        crumbs=[("Home", "index.html"), ("Zelf bouwen of laten maken", "zelf-website-bouwen-of-laten-maken.html")], extra_ld=[art("Zelf een website bouwen of laten maken?"), faq_ld(faq_wx)]))
    items.append(("zelf-website-bouwen-of-laten-maken.html", "Zelf een website bouwen of laten maken?", "Wix, Squarespace of WordPress tegenover laten maken: kosten, tijd, eigendom en vindbaarheid."))

    # ---------- ARTIKEL: 8 AFSPRAKEN ----------
    faq_af = [("Wat moet er in een offerte voor een website staan?", "Minimaal vijf dingen. De prijs, en of daar btw bij komt. Wat wel en niet inbegrepen is, zoals het aantal pagina's, teksten en correctierondes. De levertijd. Wie eigenaar wordt van de site, het domein en de inhoud. En de kosten na oplevering, zoals hosting, domein en onderhoud. Staat een van deze punten er niet in, vraag het dan na voordat je tekent. Zo voorkom je dat je achteraf voor verrassingen komt te staan."),
              ("Moet ik een voorschot betalen?", "Dat is gebruikelijk bij grotere opdrachten, maar spreek vooraf af wanneer je betaalt en wat je op dat moment gezien hebt. Betaal nooit alles vooraf. Bij ons zie je eerst een gratis concept en betaal je pas na akkoord op een vaste prijs. Bij apps betaal je in drie delen: 40% bij akkoord, 40% bij een goedgekeurde testversie en 20% bij oplevering.")]
    pages.append(page("website-laten-maken-afspraken.html", "Website laten maken: 8 afspraken vooraf | Collens Group",
        "Acht dingen die je vooraf afspreekt als je een website laat maken: prijs, btw, eigendom, levertijd, hosting, onderhoud, teksten en vindbaarheid.",
        f'''<article class="tekst breed"><h1>Website laten maken: 8 afspraken die je vooraf vastlegt</h1>
<p class="lead2">De meeste teleurstellingen bij een nieuwe website zijn geen kwestie van ontwerp, maar van afspraken die niemand vooraf maakte. Dit zijn de acht dingen waar je naar vraagt voordat je tekent.</p>
<p class="bijgewerkt">Bijgewerkt op @@BIJGEWERKT_NL@@</p>
<h2>1. Wat kost het, en staat de btw erbij?</h2><p>Vraag altijd of de btw erbij komt, zodat je bedragen eerlijk vergelijkt. Bij Collens Group zijn alle prijzen exclusief 21% btw; die staat ook duidelijk in de offerte.</p>
<h2>2. Wat zit er wel en niet in de prijs?</h2><p>Aantal pagina's, teksten, foto's, formulieren, koppelingen en aanpassingsrondes. Wat niet genoemd wordt, kost meestal extra. Laat het opschrijven.</p>
<h2>3. Wie is eigenaar van de website en het domein?</h2><p>De site, het domein en de inhoud horen op jouw naam te staan. Zo zit je niet vast aan één partij en kun je later verhuizen.</p>
<h2>4. Hoe lang duurt het?</h2><p>Vraag naar een datum, en wat jij moet aanleveren om die te halen. Bij ons is een one-page website meestal in 3–5 dagen klaar, een bedrijfswebsite in 2–3 weken en een webshop in 3–5 weken, afhankelijk van hoe snel teksten en foto's binnenkomen.</p>
<h2>5. Wat kost het na oplevering?</h2><p>Een domeinnaam kost meestal €10 tot €25 per jaar. Hosting kan voor kleine sites gratis zijn. Onderhoud is optioneel, bij ons vanaf €29 per maand. Vraag altijd naar de jaarlijkse kosten.</p>
<h2>6. Wie levert teksten en foto's?</h2><p>Meestal levert de ondernemer de kern en maakt de bouwer er goede websiteteksten van. Spreek af wie wat doet, en dat je alleen foto's gebruikt waarvoor je de rechten hebt.</p>
<h2>7. Wordt de site goed gevonden?</h2><p>Een goede bouwer levert een snelle, mobielvriendelijke site met de technische basis die Google verwacht. Een toppositie kan niemand garanderen. Wees wantrouwig bij beloftes daarover.</p>
<h2>8. Wat gebeurt er als je niet tevreden bent?</h2><p>Vraag naar aanpassingsrondes en naar wat er gebeurt als het resultaat niet bevalt. Bij ons zie je eerst een gratis concept, zodat je geen risico loopt voordat je kiest.</p>
<h2>Veelgestelde vragen</h2>{faq_html(faq_af)}
<p>Meer weten over prijzen? Bekijk <a href="prijzen.html">alle prijzen</a> of lees <a href="zelf-website-bouwen-of-laten-maken.html">zelf bouwen of laten maken</a>.</p>{cta()}</article>''',
        crumbs=[("Home", "index.html"), ("8 afspraken", "website-laten-maken-afspraken.html")], extra_ld=[art("Website laten maken: 8 afspraken die je vooraf vastlegt"), faq_ld(faq_af)]))
    items.append(("website-laten-maken-afspraken.html", "Website laten maken: 8 afspraken vooraf", "Prijs, btw, eigendom, levertijd, hosting, onderhoud, teksten en vindbaarheid: waar je vooraf naar vraagt."))

    # ---------- ARTIKEL: WAT KOST EEN WEBSITE ----------
    faq_k = [("Wat kost een website laten maken gemiddeld?", "Volgens Trustoo kost een eenvoudige website in Nederland gemiddeld €500 tot €2.000, en een uitgebreidere site al snel €2.000 tot €5.000. Het verschil zit vooral in het aantal pagina's, maatwerk in het ontwerp en wie de teksten schrijft. Bij ons begint een one-page website bij €795 en een bedrijfswebsite bij €1.495, exclusief 21% btw erbij, inclusief teksten die op Google zijn afgestemd."),
             ("Wat kost een website per jaar?", "Naast de bouw betaal je een domeinnaam, meestal €10 tot €25 per jaar. Hosting kan voor kleine sites gratis. Onderhoud is optioneel, bij ons vanaf €29 per maand, inclusief updates, back-ups en kleine wijzigingen tot 30 minuten per maand. Zonder onderhoud ben je dus vaak minder dan €25 per jaar kwijt, met onderhoud ongeveer €350 per jaar plus je domeinnaam."),
             ("Wat kost een website in België?", "Volgens Lunidev (2026) kost een professionele bedrijfswebsite in België €2.000 tot €6.000. Bij ons gelden voor Belgische bedrijven dezelfde prijzen als in Nederland: een one-page website vanaf €795 en een bedrijfswebsite vanaf €1.495, exclusief 21% btw. We werken volledig online, dus afstand speelt geen rol. Lees meer op onze pagina over een website laten maken in België.")]
    pages.append(page("wat-kost-een-website.html", "Wat kost een website laten maken in 2026? | Collens Group",
        "Wat kost een website laten maken in 2026? Marktprijzen voor freelancers en bureaus, bijkomende kosten per jaar en onze vaste prijzen vanaf €795.",
        f'''<article class="tekst breed"><h1>Wat kost een website laten maken in 2026?</h1>
<p class="lead2">Kort antwoord: een eenvoudige zakelijke website kost bij Nederlandse freelancers meestal €800 tot €3.000 en bij bureaus €2.500 tot €12.000. Bij Collens Group begint een one-page website bij €795 en een bedrijfswebsite bij €1.495, allemaal exclusief 21% btw.</p>
<p class="bijgewerkt">Bijgewerkt op @@BIJGEWERKT_NL@@</p>
<h2>Wat kost het op de markt?</h2>
<div class="scroll"><table class="tabel vergelijk"><tr><th>Soort</th><th>Marktprijs</th><th>Bron</th></tr>
<tr><td>Eenvoudige website</td><td>€500 tot €2.000</td><td><a href="https://trustoo.nl/kosten/webdesign-kosten/" rel="nofollow noopener">Trustoo (nov. 2026)</a></td></tr>
<tr><td>Geavanceerde website</td><td>€2.000 tot €5.000</td><td><a href="https://trustoo.nl/kosten/webdesign-kosten/" rel="nofollow noopener">Trustoo (nov. 2026)</a></td></tr>
<tr><td>Eenvoudige website, gemiddelde in Nederland</td><td>€500 tot €2.000</td><td><a href="https://trustoo.nl/kosten/webdesign-kosten/" rel="nofollow noopener">Trustoo (nov. 2026)</a></td></tr>
<tr><td>Bedrijfswebsite in België</td><td>€2.000 tot €6.000</td><td><a href="https://lunidev.com/nl/blog/website-kosten-2026-complete-prijsgids-belgie" rel="nofollow noopener">Lunidev (2026)</a></td></tr></table></div>
<h2>Onze prijzen</h2><div class="scroll"><table class="tabel vergelijk"><tr><th>Pakket</th><th>Klaar in</th><th>Vanaf</th></tr>
<tr><td>One-page website</td><td>3–5 dagen</td><td>€795</td></tr><tr><td>Bedrijfswebsite (tot 6 pagina's)</td><td>2–3 weken</td><td>€1.495</td></tr><tr><td>Webshop (tot 50 producten)</td><td>3–5 weken</td><td>€2.450</td></tr></table></div>
<p>Alle prijzen zijn exclusief 21% btw. Bekijk <a href="prijzen.html">alle prijzen</a>.</p>
<h2>Welke kosten komen er na de bouw?</h2><ul><li><strong>Domeinnaam:</strong> meestal €10 tot €25 per jaar.</li><li><strong>Hosting:</strong> voor de meeste kleine sites gratis.</li><li><strong>Onderhoud (optioneel):</strong> bij ons vanaf €29 per maand, inclusief kleine wijzigingen tot 30 minuten.</li><li><strong>Extra pagina:</strong> €95, inclusief SEO-tekst.</li></ul>
<h2>Wat bepaalt de prijs?</h2><ul><li>Het aantal pagina's en de functies, zoals formulieren of een webshop.</li><li>Of je teksten en foto's zelf aanlevert.</li><li>Koppelingen, bijvoorbeeld met een agenda of betaalprovider.</li><li>Meertaligheid.</li></ul>
<p>Lees ook <a href="website-laten-maken-afspraken.html">8 afspraken die je vooraf vastlegt</a> en <a href="zelf-website-bouwen-of-laten-maken.html">zelf bouwen of laten maken</a>.</p>
<h2>Veelgestelde vragen</h2>{faq_html(faq_k)}{cta("Vraag een vaste prijs aan")}</article>''',
        crumbs=[("Home", "index.html"), ("Wat kost een website?", "wat-kost-een-website.html")], extra_ld=[art("Wat kost een website laten maken in 2026?"), faq_ld(faq_k)]))
    items.append(("wat-kost-een-website.html", "Wat kost een website laten maken in 2026?", "Marktprijzen, bijkomende kosten per jaar en onze vaste prijzen vanaf €795."))

    # ---------- ARTIKEL: WAT KOST EEN WEBSHOP ----------
    faq_w = [("Wat kost een webshop laten maken?", "Volgens Searchlab (2026) betaal je bij een freelancer meestal €2.000 tot €8.000 en bij een bureau voor het mkb €5.000 tot €15.000. Bij ons begint een webshop bij €2.450 (excl. 21% btw), met tot 50 producten ingericht."),
             ("Welke kosten komen er bij een webshop bij?", "Denk aan een domeinnaam (meestal €10 tot €25 per jaar), de kosten van je betaalprovider per transactie en eventuele abonnementskosten van het webshopplatform. Die betaal je rechtstreeks aan die partijen en staan vooraf in de offerte. Onderhoud door ons is optioneel, vanaf €29 per maand, voor updates, back-ups en kleine wijzigingen."),
             ("Kan ik zelf producten toevoegen?", "Ja. Je beheert zelf je producten, prijzen, foto's en voorraad in een overzichtelijk beheer, zonder technische kennis. Bij de oplevering laten we zien hoe het werkt. De eerste 50 producten richten we bij het webshoppakket al voor je in, zodat je meteen kunt verkopen. Liever niet zelf? Dan kan het ook via ons onderhoud.")]
    pages.append(page("wat-kost-een-webshop.html", "Wat kost een webshop laten maken? | Collens Group",
        "Wat kost een webshop laten maken? Marktprijzen voor freelancers en bureaus, bijkomende kosten en onze vaste prijs vanaf €2.450. Prijzen exclusief 21% btw.",
        f'''<article class="tekst breed"><h1>Wat kost een webshop laten maken?</h1>
<p class="lead2">Kort antwoord: een webshop kost bij een freelancer meestal €2.000 tot €8.000 en bij een bureau voor het mkb €5.000 tot €15.000. Bij Collens Group begint een webshop bij €2.450, een prijs exclusief 21% btw.</p>
<p class="bijgewerkt">Bijgewerkt op @@BIJGEWERKT_NL@@</p>
<h2>Marktprijzen</h2><div class="scroll"><table class="tabel vergelijk"><tr><th>Wie bouwt</th><th>Prijs</th></tr><tr><td>Freelancer</td><td>€2.000 tot €8.000</td></tr><tr><td>Bureau, voor het mkb</td><td>€5.000 tot €15.000</td></tr><tr><td>Collens Group</td><td>vanaf €2.450</td></tr></table></div>
<p class="bron">Bron marktbedragen: <a href="https://searchlab.nl/kosten/wat-kost-een-webshop-laten-maken" rel="nofollow noopener">Searchlab, Wat kost een webshop laten maken (2026)</a>.</p>
<h2>Wat zit er in onze webshop?</h2><ul><li>Tot 50 producten ingericht</li><li>iDEAL en andere betaalmethoden</li><li>Verzending en btw ingesteld</li><li>Je beheert zelf je producten</li></ul><p>Klaar in 3–5 weken. Bekijk de <a href="webshop-laten-maken.html">webshoppagina</a>, of zie een voorbeeld: <a href="https://suismuishome.com">Suismuis Home</a>, de webshop voor woonaccessoires van Kim Suister (<a href="suismuis-home-webshop.html">lees het verhaal</a>).</p>
<h2>Welke kosten komen erbij?</h2><ul><li><strong>Domeinnaam:</strong> meestal €10 tot €25 per jaar.</li><li><strong>Betaalprovider:</strong> een kleine vergoeding per transactie; die staat vooraf in de offerte.</li><li><strong>Onderhoud (optioneel):</strong> vanaf €29 per maand.</li></ul>
<h2>Waar let je op?</h2><p>Zorg dat je webshop de wettelijke basis heeft: algemene voorwaarden, privacyverklaring, retour- en herroepingsinformatie en duidelijke contactgegevens. Laat bij twijfel je boekhouder of een jurist meekijken; dit is praktische informatie, geen juridisch advies.</p>
<p>Lees ook <a href="prijzen.html">alle prijzen</a> en <a href="website-laten-maken-afspraken.html">8 afspraken die je vooraf vastlegt</a>.</p>
<h2>Veelgestelde vragen</h2>{faq_html(faq_w)}{cta("Vraag een vaste prijs aan")}</article>''',
        crumbs=[("Home", "index.html"), ("Wat kost een webshop?", "wat-kost-een-webshop.html")], extra_ld=[art("Wat kost een webshop laten maken?"), faq_ld(faq_w)]))
    items.append(("wat-kost-een-webshop.html", "Wat kost een webshop laten maken?", "Marktprijzen, bijkomende kosten en onze vaste prijs vanaf €2.450."))

    return pages, items
