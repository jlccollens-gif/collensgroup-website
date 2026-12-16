"""Dienst: reels en korte video's laten maken (besluit Jeffrey 16-12-2026: prijzen volgens advies Claude).
Prijzen: 4 reels vanaf €295, maandelijks 8 reels vanaf €495 per maand (maandelijks opzegbaar), losse bewerking €67,50 per uur.
Geen beloftes over bereik: we beloven geen views of volgers.

16-12-2026 (wens Jeffrey): pagina visueel opnieuw opgebouwd met voorbeelden uit eigen socials.
De cijfers hieronder zijn ECHTE metingen van eigen kanalen (Thailand Unfiltered / LubbyC) via Metricool, peildatum 16-12-2026.
Het zijn GEEN klantresultaten; de pagina zegt dat ook. Bij een nieuwe meting: VOORBEELDEN en STATS bijwerken + PEILDATUM.
Miniaturen: eigen YouTube-shorts, staand bijgesneden in src/img/reels/.
"""

PEILDATUM = "16 december 2026"

# (bestand, titel NL, regel in beeld, YouTube-id, weergaven per platform)
VOORBEELDEN = [
    ("two-friends", "Twee vrienden, één pad", "Talking isn't required.", "TWO8CB4LEfQ", [("YouTube", 6309), ("Instagram", 373)]),
    ("excuse-me", "Pardon, olifant komt eraan", "Elephant coming through.", "EVQipOsWXcY", [("YouTube", 4306), ("Instagram", 260)]),
    ("not-late", "Hij is niet te laat, hij heeft nooit haast", "He's not late.", "6HWjphQxE_s", [("YouTube", 3586), ("Instagram", 467)]),
    ("eye-contact", "Oogcontact met een olifant", "Who blinks first?", "P0wqjl_6yKc", [("YouTube", 1768), ("Instagram", 1662)]),
    ("bath-time", "Badtijd voor de reuzen", "Trunks up, water everywhere.", "Y2LA-3N3XbQ", [("YouTube", 3175), ("Instagram", 410)]),
    ("steaks", "Nachtmarkt-steaks: zou jij in de rij staan?", "Smell it from here?", "LOuT2Zl9UsE", [("Instagram", 2581), ("YouTube", 1304)]),
]


def _n(x):
    return f"{x:,}".replace(",", ".")


CSS = """<style>
.rl{--r:22px}
.rl section{padding:72px 0}
.rl .kicker{display:inline-flex;gap:8px;align-items:center;font-weight:700;font-size:14px;letter-spacing:.06em;text-transform:uppercase;color:var(--signaal);margin-bottom:16px}
.rl .kicker::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--signaal);box-shadow:0 0 0 4px rgba(242,183,5,.25)}
.rl-hero{background:radial-gradient(1200px 500px at 85% 10%,#2b4a8a 0,transparent 60%),var(--nacht);color:#dfe7f3;overflow:hidden}
.rl-hero .wrap{display:grid;grid-template-columns:1.05fr .95fr;gap:40px;align-items:center}
.rl-hero h1{color:#fff;font-size:clamp(38px,5.4vw,66px);margin-bottom:18px}
.rl-hero h1 em{font-style:normal;color:var(--signaal)}
.rl-hero p.lead{font-size:20px;color:#dfe7f3;max-width:34ch}
.rl-knoppen{display:flex;gap:12px;flex-wrap:wrap;margin:26px 0 22px}
.rl .knop.rand{background:transparent;border:2px solid rgba(255,255,255,.35)}
.rl .knop.rand:hover{background:rgba(255,255,255,.1)}
.rl-feiten{display:flex;gap:18px;flex-wrap:wrap;list-style:none;padding:0;margin:0;font-size:15px;color:#b9c6da}
.rl-feiten li::before{content:"✓ ";color:var(--signaal);font-weight:700}
.rl-telefoons{position:relative;height:560px}
.rl-tel{position:absolute;width:230px;aspect-ratio:9/16;border-radius:34px;padding:9px;background:#0b1428;box-shadow:0 30px 60px rgba(0,0,0,.45),inset 0 0 0 2px #2a3a5c;overflow:hidden}
.rl-tel img{width:100%;height:100%;object-fit:cover;border-radius:26px;display:block}
.rl-tel .badge{position:absolute;left:20px;bottom:22px;background:rgba(10,18,36,.78);backdrop-filter:blur(6px);color:#fff;font-weight:700;font-size:14px;padding:7px 12px;border-radius:999px}
.rl-tel .badge b{color:var(--signaal)}
.rl-tel.t1{left:2%;top:70px;transform:rotate(-8deg)}
.rl-tel.t2{left:31%;top:10px;z-index:2;width:250px}
.rl-tel.t3{left:62%;top:80px;transform:rotate(7deg)}
.rl-stats{background:var(--wit);border-bottom:1px solid var(--lijn)}
.rl-stats section,.rl section.rl-stats{padding:34px 0}
.rl-statgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.rl-stat b{display:block;font-family:var(--display);font-size:clamp(30px,3.4vw,44px);color:var(--nacht);line-height:1}
.rl-stat span{font-size:15px;color:var(--zacht)}
.rl-voet{font-size:14px;color:var(--zacht);margin-top:16px;max-width:none}
.rl h2{max-width:22ch}
.rl .intro{font-size:19px;color:var(--zacht);max-width:60ch}
.rl-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:30px}
.rl-kaart{display:block;text-decoration:none;color:inherit;background:var(--wit);border-radius:var(--r);overflow:hidden;box-shadow:0 1px 0 var(--lijn),0 10px 30px rgba(20,33,61,.06);transition:transform .2s,box-shadow .2s}
.rl-kaart:hover{transform:translateY(-4px);box-shadow:0 1px 0 var(--lijn),0 18px 40px rgba(20,33,61,.14)}
.rl-beeld{position:relative;aspect-ratio:9/12;overflow:hidden;background:#0b1428}
.rl-beeld img{width:100%;height:100%;object-fit:cover;display:block}
.rl-beeld .play{position:absolute;inset:0;margin:auto;width:58px;height:58px;border-radius:50%;background:rgba(255,255,255,.92);display:grid;place-items:center;box-shadow:0 8px 24px rgba(0,0,0,.3)}
.rl-beeld .play::after{content:"";border-left:18px solid var(--nacht);border-top:11px solid transparent;border-bottom:11px solid transparent;margin-left:5px}
.rl-beeld .aant{position:absolute;left:12px;top:12px;background:var(--signaal);color:var(--nacht);font-weight:800;font-size:15px;padding:6px 11px;border-radius:999px}
.rl-info{padding:16px 18px 18px}
.rl-info h3{font-size:19px;margin-bottom:8px}
.rl-plat{display:flex;gap:8px;flex-wrap:wrap}
.rl-plat span{font-size:13px;background:var(--lucht);color:var(--baan);padding:4px 10px;border-radius:999px}
.rl-plat span b{color:var(--nacht)}
.rl-lessen{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:30px}
.rl-les{background:var(--wit);border-radius:var(--r);padding:24px;border-top:5px solid var(--signaal)}
.rl-les h3{margin-bottom:10px}
.rl-les p{font-size:16px}
.rl-balk{margin:14px 0 6px}
.rl-balk .r{display:grid;grid-template-columns:110px 1fr auto;gap:10px;align-items:center;font-size:14px;margin-bottom:8px}
.rl-balk .b{height:12px;border-radius:6px;background:var(--lucht);overflow:hidden}
.rl-balk .b i{display:block;height:100%;background:var(--blauw);border-radius:6px}
.rl-balk .r.zwak .b i{background:#9aa8c0}
.rl-pak{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:30px;align-items:stretch}
.rl-p{background:var(--wit);border-radius:var(--r);padding:28px;display:flex;flex-direction:column;border:1px solid var(--lijn)}
.rl-p.uit{background:var(--nacht);color:#dfe7f3;border:0;box-shadow:0 20px 40px rgba(20,33,61,.25)}
.rl-p.uit h3,.rl-p.uit .prijs{color:#fff}
.rl-p .label{align-self:flex-start;font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;background:var(--signaal);color:var(--nacht);padding:4px 10px;border-radius:999px;margin-bottom:12px}
.rl-p .prijs{font-family:var(--display);font-size:44px;font-weight:800;color:var(--nacht);margin:10px 0 2px}
.rl-p .prijs small{font-family:var(--body);font-size:15px;font-weight:400;opacity:.75;margin-left:4px}
.rl-p ul{padding-left:20px;margin:14px 0 20px;font-size:16px;flex:1}
.rl-p .knop{text-align:center}
.rl-stappen{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:30px;counter-reset:s;list-style:none;padding:0}
.rl-stappen li{background:var(--wit);border-radius:var(--r);padding:22px;font-size:16px;position:relative}
.rl-stappen li::before{counter-increment:s;content:counter(s);display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--nacht);color:#fff;font-family:var(--display);font-weight:800;margin-bottom:12px}
.rl-stappen b{display:block;color:var(--nacht);margin-bottom:4px;font-size:17px}
.rl-voorwie{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.rl-voorwie div{background:var(--wit);border:1px solid var(--lijn);border-radius:16px;padding:14px 18px;font-size:16px;flex:1 1 260px}
.rl-voorwie b{color:var(--nacht)}
.rl-twee{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:24px}
.rl-twee > div{background:var(--wit);border-radius:var(--r);padding:24px}
.rl-twee h3{margin-bottom:8px}
.rl-twee p{font-size:16px}
.rl-faq{max-width:820px}
.rl-cta{background:var(--nacht);color:#dfe7f3;text-align:center}
.rl-cta h2{color:#fff;margin:0 auto 12px}
.rl-cta p{margin:0 auto 24px;max-width:52ch}
.rl .wit{background:var(--wit)}
@media (max-width:960px){
 .rl-hero .wrap{grid-template-columns:1fr}
 .rl-telefoons{height:430px;max-width:520px;margin:0 auto;width:100%}
 .rl-tel{width:170px}.rl-tel.t2{width:190px}
 .rl-statgrid{grid-template-columns:repeat(2,1fr)}
 .rl-grid,.rl-lessen,.rl-pak{grid-template-columns:1fr 1fr}
 .rl-stappen{grid-template-columns:1fr 1fr}
}
@media (max-width:620px){
 .rl section{padding:52px 0}
 .rl-telefoons{height:340px}
 .rl-tel{width:136px;border-radius:24px;padding:6px}.rl-tel img{border-radius:19px}.rl-tel.t2{width:152px}
 .rl-tel .badge{font-size:12px;left:12px;bottom:14px;padding:5px 9px}
 .rl-grid{grid-template-columns:1fr 1fr;gap:12px}
 .rl-info{padding:12px}.rl-info h3{font-size:16px}
 .rl-beeld .play{width:44px;height:44px}
 .rl-lessen,.rl-pak,.rl-stappen,.rl-twee{grid-template-columns:1fr}
}
</style>"""


def _render(e, faq_html):
    t1, t2, t3 = VOORBEELDEN[1], VOORBEELDEN[0], VOORBEELDEN[5]

    def tel(v, cls, laad, label=False):
        naam, titel, _, _, plat = v
        p, n = plat[0]
        badge = f'<span class="badge">▶ <b>{_n(n)}</b> weergaven · {p}</span>' if label else ""
        return (f'<div class="rl-tel {cls}"><img src="img/reels/{naam}.webp" width="360" height="640" alt="Short: {e(titel)}" {laad}>'
                f'{badge}</div>')

    kaarten = "".join(
        f'<a class="rl-kaart" href="https://www.youtube.com/shorts/{yid}" target="_blank" rel="noopener">'
        f'<div class="rl-beeld"><img src="img/reels/{naam}.webp" width="360" height="640" alt="Short: {e(titel)}" loading="lazy">'
        f'<span class="aant">▶ {_n(plat[0][1])}</span><span class="play" aria-hidden="true"></span></div>'
        f'<div class="rl-info"><h3>{e(titel)}</h3><div class="rl-plat">'
        + "".join(f'<span><b>{_n(n)}</b> {p}</span>' for p, n in plat)
        + '</div></div></a>'
        for naam, titel, _, yid, plat in VOORBEELDEN)

    def balk(label, waarde, mx, zwak=False):
        return (f'<div class="r{" zwak" if zwak else ""}"><span>{label}</span><span class="b"><i style="width:{max(3, round(100 * waarde / mx))}%"></i></span>'
                f'<b>{_n(waarde)}</b></div>')

    return f'''<div class="rl">
<section class="rl-hero"><div class="wrap">
<div>
<span class="kicker">Reels · TikTok · YouTube Shorts</span>
<h1>Reels laten maken die mensen <em>laten stoppen</em> met scrollen</h1>
<p class="lead">Jij filmt met je telefoon wat je doet. Wij maken er korte video's van met een sterke opening, ondertitels en een duidelijke afsluiter, klaar om te posten.</p>
<div class="rl-knoppen"><a class="knop geel" href="index.html#contact">Vraag een vaste prijs aan</a><a class="knop rand" href="#voorbeelden">Bekijk onze shorts</a></div>
<ul class="rl-feiten"><li>4 reels vanaf €295</li><li>Klaar in 5 werkdagen</li><li>De video's zijn van jou</li></ul>
</div>
<div class="rl-telefoons" aria-hidden="true">{tel(t1, "t1", 'fetchpriority="high"')}{tel(t2, "t2", 'fetchpriority="high"', True)}{tel(t3, "t3", "")}</div>
</div></section>

<section class="rl-stats"><div class="wrap">
<div class="rl-statgrid">
<div class="rl-stat"><b>6.309</b><span>weergaven voor onze best bekeken YouTube-short</span></div>
<div class="rl-stat"><b>12.680</b><span>weergaven voor onze best bekeken TikTok-video</span></div>
<div class="rl-stat"><b>69.000+</b><span>TikTok-weergaven op 109 korte video's</span></div>
<div class="rl-stat"><b>12×</b><span>meer weergaven voor echte beelden dan voor tekst-quotes</span></div>
</div>
<p class="rl-voet">Gemeten op {PEILDATUM} via Metricool, op ons eigen reiskanaal Thailand Unfiltered. Dit zijn geen klantresultaten.</p>
</div></section>

<section id="voorbeelden"><div class="wrap">
<span class="kicker" style="color:var(--blauw)">Uit eigen werk</span>
<h2>Shorts die het goed deden</h2>
<p class="intro">Elke week maken we korte video's voor ons eigen reiskanaal. Dit zijn de best bekeken, met de weergaven per platform. Tik op een video om hem te bekijken.</p>
<div class="rl-grid">{kaarten}</div>
<p class="rl-voet">Weergaven op {PEILDATUM}. Dezelfde video's, op dezelfde dag gepost op YouTube Shorts en Instagram Reels.</p>
</div></section>

<section class="wit"><div class="wrap">
<span class="kicker" style="color:var(--blauw)">Wat we ervan leerden</span>
<h2>Drie lessen die we in elke video toepassen</h2>
<div class="rl-lessen">
<div class="rl-les"><h3>Echte beelden winnen</h3><p>Onze olifant-shorts haalden gemiddeld ruim tien keer zoveel weergaven als shorts met alleen een quote in beeld.</p>
<div class="rl-balk">{balk("Olifanten (9)", 2869, 2869)}{balk("Quotes (12)", 243, 2869, True)}</div>
<p class="rl-voet" style="margin-top:4px">Gemiddelde weergaven per YouTube-short.</p></div>
<div class="rl-les"><h3>Elk platform is anders</h3><p>Dezelfde video doet het per platform heel verschillend. Daarom leveren we per platform de juiste versie en tekst.</p>
<div class="rl-balk">{balk("Olifanten · YT", 6309, 6309)}{balk("Olifanten · IG", 373, 6309, True)}{balk("Steaks · IG", 2581, 6309)}{balk("Steaks · YT", 1304, 6309, True)}</div></div>
<div class="rl-les"><h3>De eerste seconde telt</h3><p>Al deze shorts hebben een korte zin in beeld, zoals <em>"Who blinks first?"</em>. Die zin moet in de eerste seconde laten zien waar de video over gaat. Mensen kijken vaak zonder geluid, dus de boodschap moet ook stil te volgen zijn.</p>
<p style="margin:0">Daarna één boodschap per video en een duidelijke volgende stap.</p></div>
</div>
</div></section>

<section><div class="wrap">
<span class="kicker" style="color:var(--blauw)">Pakketten</span>
<h2>Vaste prijzen, geen verrassingen</h2>
<div class="rl-pak">
<div class="rl-p"><h3>Reels-pakket</h3><div class="prijs">€295<small>excl. btw</small></div><p style="font-size:15px;margin:0">Eenmalig, klaar in 5 werkdagen</p>
<ul><li>4 video's van 15 tot 30 seconden</li><li>Ondertitels, muziek, je logo en een afsluiter</li><li>1 correctieronde per video</li></ul>
<a class="knop" href="index.html#contact">Vraag dit pakket aan</a></div>
<div class="rl-p uit"><span class="label">Doorlopend zichtbaar</span><h3>Reels per maand</h3><div class="prijs">€495<small>per maand, excl. btw</small></div><p style="font-size:15px;margin:0">Maandelijks opzegbaar</p>
<ul><li>8 video's per maand met een vaste planning</li><li>Korte maandelijkse terugblik: wat werkte het best</li><li>1 correctieronde per video</li></ul>
<a class="knop geel" href="index.html#contact">Start met 8 per maand</a></div>
<div class="rl-p"><h3>Losse bewerking</h3><div class="prijs">€67,50<small>per uur, excl. btw</small></div><p style="font-size:15px;margin:0">In overleg</p>
<ul><li>Een bestaande video inkorten</li><li>Ondertitels toevoegen</li><li>Omzetten naar staand formaat</li></ul>
<a class="knop" href="index.html#contact">Stuur je video</a></div>
</div>
<p class="rl-voet">Alle prijzen zijn exclusief 21% btw. Na betaling zijn de video's van jou en mag je ze overal gebruiken, ook in advertenties.</p>
</div></section>

<section class="wit"><div class="wrap">
<span class="kicker" style="color:var(--blauw)">Zo werkt het</span>
<h2>Van telefoonbeelden naar posts in vier stappen</h2>
<ol class="rl-stappen">
<li><b>Je vertelt wat je wilt laten zien</b>En voor wie: nieuwe klanten, vaste klanten of sollicitanten.</li>
<li><b>Je filmt met je telefoon</b>Je krijgt een korte lijst met shots: staand en bij daglicht. Heb je al beelden, dan kijken we eerst wat daar in zit.</li>
<li><b>Wij monteren</b>Met een sterke opening, ondertitels, muziek en je logo. Je stuurt de beelden via een link.</li>
<li><b>Jij keurt, wij leveren</b>Per video één ronde opmerkingen, daarna de definitieve bestanden.</li>
</ol>
</div></section>

<section><div class="wrap">
<span class="kicker" style="color:var(--blauw)">Voor wie</span>
<h2>Voor bedrijven met iets te laten zien</h2>
<div class="rl-voorwie">
<div><b>Kappers en salons</b><br>Een behandeling van begin tot eind in 20 seconden.</div>
<div><b>Restaurants en cafés</b><br>Een gerecht dat wordt opgemaakt, de zaak, het team.</div>
<div><b>Webshops</b><br>Een product uitpakken, in gebruik, of naast een alternatief.</div>
<div><b>Vakmensen</b><br>Een klus voor en na, kort uitgelegd.</div>
<div><b>Apps en online diensten</b><br>Een schermopname die laat zien hoe het werkt.</div>
</div>
<div class="rl-twee">
<div><h3>Wat we van jou nodig hebben</h3><p>Beelden. Met je telefoon gefilmd is meestal goed genoeg. Muziek kiezen we uit bibliotheken waarvoor gebruik in bedrijfsvideo's is toegestaan.</p></div>
<div><h3>Wat we niet doen</h3><p>We komen niet op locatie filmen en gebruiken geen beelden of muziek van anderen zonder toestemming. Advertentiebudget betaal je rechtstreeks aan het platform; een campagne opzetten is een aparte opdracht.</p></div>
</div>
</div></section>

<section class="wit"><div class="wrap rl-faq">
<h2>Veelgestelde vragen</h2>{faq_html(REELS["faq"])}
<p class="bron" style="margin-top:22px">Zie ook: <a href="prijzen.html#reels">Alle prijzen</a> · <a href="website-laten-maken.html">Website laten maken</a> · <a href="ai-automatisering.html">AI en automatisering</a></p>
</div></section>

<section class="rl-cta"><div class="wrap">
<h2>Klaar om te laten zien wat je doet?</h2>
<p>Vertel kort wat je bedrijf doet. Je krijgt een vaste prijs en een shotlijst om mee te beginnen.</p>
<a class="knop geel" href="index.html#contact">Vraag een vaste prijs aan</a>
</div></section>
</div>'''


REELS = {"slug": "reels-laten-maken", "lang": "nl", "kort": "Reels laten maken",
  "titel": "Reels en korte video's laten maken voor je bedrijf | Collens Group",
  "desc": "Reels laten maken voor TikTok, Instagram en YouTube Shorts, met voorbeelden uit eigen werk. 4 reels vanaf €295 of 8 per maand vanaf €495, excl. btw.",
  "h1": "Reels en korte video's laten maken voor je bedrijf",
  "lead": "",
  "secties": [],
  "faq": [("Wat kost het om reels te laten maken?", "Bij ons kost een pakket van 4 reels van 15 tot 30 seconden vanaf €295. Voor 8 reels per maand betaal je vanaf €495 per maand, maandelijks opzegbaar. Een losse bewerking kost €67,50 per uur. Deze prijzen zijn exclusief 21% btw."),
          ("Zijn de voorbeelden op deze pagina van klanten?", "Nee. Het zijn video's van ons eigen reiskanaal Thailand Unfiltered, met de weergaven zoals we die hebben gemeten. Zo zie je hoe we werken. Wat een video bij jouw publiek doet, hangt af van je onderwerp, je volgers en het platform."),
          ("Moet ik zelf filmen?", "Ja. Je krijgt van ons een korte lijst met shots, en een telefoon is meestal genoeg. Wij komen niet op locatie. Heb je al foto's of video's, dan maken we daar eerst iets van."),
          ("Voor welke platforms zijn de video's geschikt?", "We leveren staande video's die passen op TikTok, Instagram Reels, Facebook en YouTube Shorts. Wil je ook een liggende versie voor je website, dan kan dat in overleg."),
          ("Wie is eigenaar van de video's?", "Jij. Na betaling mag je de video's overal gebruiken, ook in advertenties. De muziek die we gebruiken is geschikt voor bedrijfsvideo's."),
          ("Beloven jullie meer volgers of views?", "Nee. Wat een platform aan mensen laat zien, bepaalt het platform. Wij zorgen voor video's die verzorgd zijn, passen bij je merk en een duidelijke volgende stap hebben."),
          ("Wat als ik niet tevreden ben?", "Per video krijg je één ronde opmerkingen, die we verwerken. Het maandpakket is maandelijks opzegbaar, dus je zit nergens lang aan vast.")],
  "offers": [("Reels-pakket (4 video's)", 295), ("Reels per maand (8 video's)", 495)],
  "rel": [("prijzen.html#reels", "Alle prijzen"), ("website-laten-maken.html", "Website laten maken"), ("ai-automatisering.html", "AI en automatisering")],
  "extra_head": CSS,
  "custom": lambda e, faq_html: _render(e, faq_html)}

REELS_PAGINAS = [REELS]
