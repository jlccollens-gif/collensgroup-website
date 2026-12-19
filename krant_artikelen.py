"""Collens Newspaper: redactionele gidsen voor ondernemers (14-12-2026).
Echte artikelen met bronnen, eigen infographics (src/img/krant/, gemaakt met tools/krant_beelden.py)
en een eerlijke disclaimer. Geen verzonnen cijfers: elk getal heeft een bron in de bronnenlijst."""
import re

AUTEUR = "Jeffrey Collens"
DATUM = "2026-12-14"


def fig(naam, alt, onder):
    return (f"<figure class='kr-fig'><a href='img/krant/{naam}.jpg' title='Afbeelding vergroten'><img src='img/krant/{naam}.jpg' alt='{alt}' width='1200' height='675' loading='lazy' decoding='async'></a>"
            f"<figcaption>{onder}</figcaption></figure>")


def bron(naam, url):
    return f"<a href='{url}' rel='nofollow noopener'>{naam}</a>"


ARTIKELEN = []

# ---------------------------------------------------------------- 1
ARTIKELEN.append({
 "slug": "regels-website-ondernemer",
 "seo": "Regels voor je website in 2027: checklist | Collens",
 "titel": "Regels voor je website in 2027: de checklist voor ondernemers",
 "desc": "Welke gegevens moeten op je website, wat zeggen de regels over privacy, cookies, toegankelijkheid en de nieuwe herroepingsknop? Een complete checklist met bronnen.",
 "h1": "Regels voor je website in 2027: wat moet erop staan?",
 "lead": "Een website is meer dan een visitekaartje: er gelden wettelijke regels voor. Sommige al jaren, zoals je KVK-nummer en een privacyverklaring. Andere zijn nieuw, zoals de herroepingsknop voor webshops sinds juni 2026. In deze gids zetten we alles op een rij, met wat het voor jou betekent en waar je het nakijkt.",
 "hero": ("regels-hero", "Checklist: bedrijfsgegevens, btw-id, privacyverklaring, cookiemelding, herroepingsknop en toegankelijkheid"),
 "secties": [
  ("Waarom dit ertoe doet", f"""<p>De regels voor websites zijn geen papieren tijger. De Autoriteit Consument &amp; Markt (ACM) controleert webshops en online dienstverleners, en de Autoriteit Persoonsgegevens (AP) kijkt naar privacy en cookies. Consumenten kunnen bij ACM ConsuWijzer melden als een website de regels niet volgt, en die meldingen gebruikt de ACM om te bepalen waar ze optreedt.</p>
<p>Voor de meeste kleine ondernemers is het goede nieuws: je hoeft geen jurist te zijn om het grootste deel goed te regelen. Het gaat vooral om een paar vaste gegevens op de juiste plek, eerlijk zijn over wat je met gegevens doet, en je site zo bouwen dat iedereen hem kan gebruiken. Hieronder lopen we het per onderwerp door.</p>
{fig("regels-tijdlijn", "Tijdlijn: AVG in 2018, toegankelijkheidsregels op 28 juni 2025, herroepingsknop op 19 juni 2026 en AI Act artikel 50 op 2 augustus 2026", "De regels die je website raken, op een rij.")}"""),
  ("1. Je bedrijfsgegevens", f"""<p>Klanten moeten kunnen zien met wie ze zaken doen. Volgens de KVK moeten deze gegevens op je website staan, en wel zo dat bezoekers ze vinden voordat ze iets kopen:</p>
<ul><li>de bedrijfsnaam waarmee je bij de KVK staat ingeschreven;</li><li>je KVK-nummer;</li><li>je btw-nummer;</li><li>het adres waarop je bedrijf is gevestigd;</li><li>je e-mailadres;</li><li>je telefoonnummer.</li></ul>
<p>De ACM voegt daar in haar checklist voor webwinkels iets belangrijks aan toe: zet niet alleen een contactformulier op je site in plaats van een e-mailadres. Een klant moet je direct kunnen mailen en daarnaast op minstens één andere manier persoonlijk bereiken. Heb je een chat, of ben je aangesloten bij een geschillencommissie, dan vermeld je dat ook.</p>
<p>Heb je een bv of nv, dan hoort ook de volledige naam van de vennootschap en de plaats van vestiging (de statutaire zetel) op je site. Werk je als eenmanszaak vanuit huis, dan kun je in het Handelsregister je bezoekadres laten afschermen; Ondernemersplein noemt dat als uitzondering op het vermelden van je adres.</p>
<p><strong>Waar zet je het?</strong> De praktische plek is de footer: die staat onderaan elke pagina, dus de gegevens zijn overal vindbaar zonder dat ze je ontwerp in de weg zitten.</p>
{fig("regels-footer", "Voorbeeld van een website-footer met bedrijfsnaam, adres, e-mail, telefoon, KVK-nummer, btw-id en links naar privacyverklaring, voorwaarden en herroepen", "Een footer met alle verplichte gegevens. Het bedrijf en de nummers zijn verzonnen voorbeelden.")}
<p><strong>Btw-nummer of btw-id?</strong> Ondernemersplein spreekt van het btw-identificatienummer (btw-id). Dat is het nummer dat je naar buiten gebruikt, op je site en je facturen. Gebruik niet je omzetbelastingnummer, dat bedoeld is voor contact met de Belastingdienst.</p>"""),
  ("2. Een privacyverklaring", f"""<p>Zodra je via je website persoonsgegevens verwerkt, moet je bezoekers vertellen wat je ermee doet. Dat geldt al bij een simpel contactformulier, want daarin laten mensen hun naam en e-mailadres achter. Ondernemersplein noemt dit de informatieplicht en zegt het kort: plaats een privacyverklaring op je website en zorg dat die makkelijk te vinden is.</p>
<p>Een goede privacyverklaring is geen juridische lap tekst, maar een eerlijk overzicht in gewone taal:</p>
<ul><li>welke gegevens je verzamelt (bijvoorbeeld naam, e-mail, bestelgegevens);</li><li>waarvoor je ze gebruikt en op welke grond;</li><li>met wie je ze deelt, zoals je webhost, je betaalprovider of je mailprogramma;</li><li>hoe lang je ze bewaart;</li><li>welke rechten bezoekers hebben (inzage, correctie, verwijdering) en dat ze een klacht kunnen indienen bij de AP.</li></ul>
<p>Gebruik je een standaardtekst van internet, lees hem dan echt na. Een privacyverklaring die diensten noemt die je niet gebruikt, of juist diensten mist die je wel gebruikt, is erger dan geen hulp.</p>"""),
  ("3. Cookies: wanneer vraag je toestemming?", f"""<p>Over cookies bestaan veel misverstanden. De regel is simpeler dan veel cookiebanners doen vermoeden. Volgens de Rijksoverheid heb je voor cookies die geen of weinig inbreuk maken op de privacy geen toestemming nodig. Denk aan functionele cookies die je site laten werken, zoals een winkelmandje, en analytische cookies met weinig gevolgen voor de privacy.</p>
<p>Voor cookies die bezoekers volgen, bijvoorbeeld voor advertenties of over meerdere websites heen, moet je wél vooraf toestemming vragen. Ondernemersplein zegt erbij: ook als geen toestemming nodig is, moet je bezoekers vertellen dat je cookies plaatst, bijvoorbeeld in je privacyverklaring.</p>
<p>Waar het in de praktijk vaak misgaat, is de manier waarop toestemming wordt gevraagd. Een paar vuistregels van de AP:</p>
<ul><li>Weigeren moet net zo makkelijk zijn als accepteren. Een felle knop 'Akkoord' en een verstopt linkje 'instellingen' is niet in orde.</li><li>Geen vooraf aangevinkte vakjes.</li><li>Leg uit waarvoor je de cookies gebruikt.</li><li>Een cookiemuur, waarbij je de site alleen in mag als je alles accepteert, is volgens de AP niet toegestaan.</li></ul>
<p>Dat het vaak misgaat, blijkt uit een steekproef van de Consumentenbond in 2025: bij 38% van de onderzochte websites met een cookiebanner was weigeren moeilijker dan accepteren. De AP heeft aangekondigd elk jaar vijfhonderd websites aan te schrijven die zonder geldige toestemming cookies plaatsen.</p>
<p><strong>Tip:</strong> de eenvoudigste oplossing is vaak minder meten. Gebruik je alleen statistieken die weinig privacygevoelig zijn ingesteld, dan heb je soms helemaal geen banner nodig, alleen een vermelding in je privacyverklaring.</p>"""),
  ("4. Toegankelijkheid: sinds 28 juni 2025", f"""<p>Sinds 28 juni 2025 gelden in Nederland de regels uit de Europese Toegankelijkheidsrichtlijn (de European Accessibility Act). Websites en apps waarop bedrijven producten of diensten aan consumenten verkopen, moeten ook bruikbaar zijn voor mensen met een beperking. De ACM houdt daar toezicht op bij webshops en communicatiediensten. Volgens de ACM gaat het om ruim 2,5 miljoen mensen in Nederland met een functiebeperking.</p>
<p><strong>Geldt het voor jou?</strong> De ACM schrijft dat de verplichtingen gelden voor bedrijven met 10 of meer medewerkers en/of een jaaromzet van meer dan 2 miljoen euro. Een kleine zzp'er of micro-onderneming valt daar voor diensten dus meestal buiten. Maar ook dan is toegankelijkheid verstandig: het maakt je site beter voor iedereen, ook voor mensen die op een kleine telefoon in de zon lezen.</p>
<p>Dat het nodig is, liet de ACM zelf zien. Uit tests bij ongeveer 100 van de grootste Nederlandse webwinkels en websites van telecom- en energieaanbieders bleek dat een meerderheid niet goed toegankelijk was.</p>
<p>Wat maakt een website toegankelijk? De norm daarvoor is WCAG. Een paar dingen die je zelf kunt controleren:</p>
<ul><li>Elke afbeelding met inhoud heeft een beschrijvende alt-tekst.</li><li>Tekst heeft genoeg contrast met de achtergrond.</li><li>Je kunt de hele site, ook het afrekenen, met alleen het toetsenbord gebruiken.</li><li>Formuliervelden hebben een zichtbaar label, niet alleen een grijze voorbeeldtekst die verdwijnt.</li><li>Foutmeldingen zeggen wát er fout is, niet alleen 'ongeldige invoer'.</li></ul>"""),
  ("5. De herroepingsknop voor webshops", f"""<p>Verkoop je online aan consumenten, dan is dit de belangrijkste wijziging van 2026. Sinds 19 juni 2026 moeten webshops en apps een duidelijke herroepingsknop hebben, ook wel ontbindingsfunctie genoemd. De ACM vat het doel samen: consumenten moeten een online aankoop net zo makkelijk kunnen annuleren als ze die hebben gedaan.</p>
<p>De knop komt uit de Europese Richtlijn (EU) 2023/2673 en staat in Nederland in het nieuwe artikel 6:230oa van het Burgerlijk Wetboek. Let op: Ondernemersplein vermeldt 25 juni 2026 als ingangsdatum, terwijl de ACM en de KVK 19 juni 2026 noemen. Ben je nu nog niet klaar, dan maakt dat verschil niet meer uit.</p>
<p>Wat moet je weten?</p>
<ul><li><strong>Geen account verplicht.</strong> Klanten mogen niet gedwongen worden eerst een account aan te maken of in te loggen om te annuleren. Inloggen mag een optie zijn.</li><li><strong>Ook voor een deel.</strong> Wil een klant van een bestelling met meerdere producten er één terugsturen, dan moet dat via de functie ook kunnen.</li><li><strong>Het modelformulier blijft.</strong> Volgens de KVK vervangt de knop het standaard modelformulier voor herroeping niet; de knop is een extra, makkelijkere route.</li><li><strong>Ook voor diensten.</strong> Het geldt niet alleen voor webshops met producten, maar ook voor diensten die je online afsluit.</li></ul>
<p>De bedenktijd zelf is niet veranderd: die is nog steeds 14 dagen. Nieuw is alleen dat het gebruiken van die bedenktijd niet meer verstopt mag zitten.</p>"""),
  ("6. Reviews en beoordelingen", f"""<p>De KVK noemt het in haar basisregels voor online verkopen kort maar krachtig: plaats alleen reviews van echte klanten. Zelf reviews schrijven, ze laten schrijven of ze kopen is misleidend. Ook selectief alleen de positieve reviews tonen terwijl je zegt dat het 'alle beoordelingen' zijn, mag niet. Toon je reviews, vertel dan hoe je controleert dat ze van echte klanten komen.</p>
<p>Echte reviews zijn bovendien gewoon sterker. Bezoekers herkennen nepreviews steeds beter, en twee eerlijke ervaringen met naam en context zeggen meer dan tien juichende zinnen zonder afzender.</p>"""),
  ("7. Een chatbot of AI op je site", f"""<p>Gebruik je een AI-chatbot op je website, dan geldt sinds 2 augustus 2026 een extra regel uit de Europese AI-verordening: je moet duidelijk maken dat bezoekers met een AI praten. Dat onderwerp is groot genoeg voor een eigen gids: lees <a href='ai-chatbot-website-regels.html'>een AI-chatbot op je website: wat mag wel en niet</a>.</p>"""),
  ("De checklist in één overzicht", f"""<div class='scroll'><table class='tabel vergelijk'><tr><th>Onderwerp</th><th>Voor wie</th><th>Wat moet er staan of werken</th></tr>
<tr><td>Bedrijfsgegevens</td><td>Iedere ondernemer met een website</td><td>Naam zoals bij KVK, KVK-nummer, btw-id, adres, e-mail en telefoon</td></tr>
<tr><td>Privacyverklaring</td><td>Iedereen die persoonsgegevens verwerkt, al bij een contactformulier</td><td>Wat, waarom, met wie, hoe lang, en welke rechten</td></tr>
<tr><td>Cookies</td><td>Iedere site met cookies</td><td>Toestemming voor volgcookies, eerlijke banner, uitleg in privacyverklaring</td></tr>
<tr><td>Toegankelijkheid</td><td>Bedrijven vanaf 10 medewerkers of € 2 miljoen omzet die online aan consumenten verkopen</td><td>Bruikbaar met toetsenbord, alt-teksten, contrast, duidelijke formulieren</td></tr>
<tr><td>Herroepingsknop</td><td>Iedereen die online aan consumenten verkoopt</td><td>Duidelijke ontbindingsfunctie, zonder verplicht account</td></tr>
<tr><td>Reviews</td><td>Iedereen die reviews toont</td><td>Alleen echte reviews, eerlijk over hoe je ze verzamelt</td></tr>
<tr><td>AI-chatbot</td><td>Iedereen met een chatbot</td><td>Melden dat het AI is</td></tr></table></div>
<p class='bron'>Dit is algemene informatie en geen juridisch advies. Twijfel je over jouw situatie, kijk dan op de sites van de KVK, de ACM en de AP, of vraag het na bij een jurist.</p>"""),
 ],
 "faq": [
  ("Moet mijn KVK-nummer echt op mijn website?", "Ja. De KVK en Ondernemersplein noemen het KVK-nummer als verplicht gegeven op je website, samen met je bedrijfsnaam zoals ingeschreven, je btw-nummer, je vestigingsadres, je e-mailadres en je telefoonnummer. De footer is daar de handigste plek voor, omdat die op elke pagina staat."),
  ("Heb ik een cookiebanner nodig?", "Alleen als je cookies of vergelijkbare technieken gebruikt waarvoor toestemming nodig is, zoals volgcookies voor advertenties. Voor functionele cookies en analytische cookies met weinig gevolgen voor de privacy is volgens de Rijksoverheid geen toestemming nodig. Je moet bezoekers wel vertellen dat je cookies plaatst, bijvoorbeeld in je privacyverklaring."),
  ("Geldt de herroepingsknop ook als ik diensten verkoop?", "Ja, als je die diensten online aan consumenten verkoopt. De verplichting geldt volgens de ACM voor webwinkels en online dienstverleners. Voor zakelijke klanten (b2b) geldt het herroepingsrecht niet."),
  ("Ik ben zzp'er zonder personeel. Moet mijn site toegankelijk zijn?", "Volgens de ACM gelden de toegankelijkheidsregels voor bedrijven met 10 of meer medewerkers en/of een jaaromzet boven 2 miljoen euro. Als zzp'er val je daar meestal buiten. Toegankelijk bouwen blijft verstandig: het maakt je site voor iedereen beter bruikbaar."),
 ],
 "bronnen": [
  ("KVK: Online verkopen? Deze 10 basisregels moet je kennen", "https://www.kvk.nl/wetten-en-regels/online-verkopen-deze-regels-moet-je-kennen/"),
  ("KVK: Herroepingsknop verplicht voor webshops", "https://www.kvk.nl/wetten-en-regels/herroepingsknop-verplicht-voor-webshops/"),
  ("ACM: Bedrijfsgegevens vermelden", "https://www.acm.nl/nl/verkoop-aan-consumenten/consumenten-informeren/bedrijfsgegevens-vermelden"),
  ("ACM: online retailers voorbereiden op herroepingsknop", "https://www.acm.nl/nl/publicaties/acm-roept-online-retailers-op-zich-voor-te-bereiden-op-herroepingsknop"),
  ("ACM: regels toegankelijkheid websites en apps", "https://www.acm.nl/nl/publicaties/acm-roept-bedrijven-op-zich-voor-te-bereiden-op-regels-toegankelijkheid-websites-en-apps"),
  ("Ondernemersplein: regels voor bedrijfscorrespondentie", "https://ondernemersplein.overheid.nl/regels-voor-bedrijfscorrespondentie/"),
  ("Ondernemersplein: gebruik van cookies op uw website", "https://ondernemersplein.overheid.nl/wetten-en-regels/gebruik-van-cookies-op-uw-website/"),
  ("Ondernemersplein: webshops moeten een herroepingsknop hebben", "https://ondernemersplein.overheid.nl/wetswijzigingen/webshops-moeten-een-herroepingsknop-hebben/"),
  ("Rijksoverheid: mag een website ongevraagd cookies plaatsen?", "https://www.rijksoverheid.nl/themas/overheid-en-democratie/privacy-en-persoonsgegevens/vraag-en-antwoord/telecommunicatie/mag-een-website-ongevraagd-cookies-plaatsen"),
  ("Consumentenbond: onderzoek cookiebanners (2025)", "https://www.consumentenbond.nl/acties-claims/nieuws/2025/onderzoek-cookies-nog-steeds-teveel-opgedrongen"),
  ("NOS: toezichthouder pakt websites aan die illegaal cookies plaatsen", "https://nos.nl/l/2563725"),
  ("Consumentenbond: herroepingsknop", "https://www.consumentenbond.nl/juridisch-advies/recht-reeks/herroepingsknop"),
 ],
 "rel": [("wat-kost-een-webshop.html", "Wat kost een webshop"), ("webshop-laten-maken.html", "Webshop laten maken"), ("website-snelheid-core-web-vitals.html", "Is je website te traag?")],
})

# ---------------------------------------------------------------- 2
ARTIKELEN.append({
 "slug": "google-bedrijfsprofiel-lokaal-gevonden-worden",
 "seo": "Google-bedrijfsprofiel: lokaal gevonden worden",
 "titel": "Google-bedrijfsprofiel: zo word je lokaal beter gevonden",
 "desc": "Hoe Google lokale bedrijven rangschikt, hoe je je bedrijfsprofiel compleet maakt, hoe je eerlijk aan reviews komt en welke fouten je zichtbaarheid kosten. Stap voor stap.",
 "h1": "Google-bedrijfsprofiel: zo word je lokaal beter gevonden",
 "lead": "Zoekt iemand 'kapper in de buurt' of 'loodgieter Utrecht', dan toont Google eerst een kaart met een paar bedrijven. Wie daar staat, krijgt de telefoontjes. Een Google-bedrijfsprofiel is gratis en voor veel lokale ondernemers waardevoller dan een advertentie. In deze gids lees je hoe Google kiest wie er staat, en wat jij eraan kunt doen.",
 "hero": ("profiel-hero", "Schets van een Google-kaart met een rode pin en een bedrijfsprofiel met knoppen voor route, bellen, website en reviews"),
 "secties": [
  ("Wat is een Google-bedrijfsprofiel?", f"""<p>Een bedrijfsprofiel (vroeger Google Mijn Bedrijf) is de vermelding van je bedrijf in Google Zoeken en Google Maps. Er staan je naam, categorie, adres of werkgebied, openingstijden, telefoonnummer, website, foto's en reviews op. Klanten kunnen er direct op bellen, een route plannen of naar je site gaan, zonder dat ze eerst ergens op hoeven te klikken.</p>
<p>Het profiel kost niets. Je beheert het met je Google-account, en Google vraagt je te bewijzen dat het bedrijf echt van jou is (verifiëren). Google zegt zelf dat een geverifieerd bedrijf eerder in de zoekresultaten verschijnt.</p>"""),
  ("Hoe kiest Google wie er bovenaan staat?", f"""<p>Google houdt de precieze werking geheim, maar noemt in zijn eigen hulppagina drie hoofdfactoren voor lokale resultaten: relevantie, afstand en bekendheid.</p>
{fig("profiel-factoren", "Drie factoren voor lokale ranking: relevantie (jij hebt invloed), afstand (vast gegeven) en bekendheid (bouw je op)", "De drie factoren die Google noemt voor lokale zoekresultaten.")}
<ul><li><strong>Relevantie</strong>: hoe goed je profiel past bij wat iemand zoekt. Hier heb je de meeste invloed op, met een juiste categorie, duidelijke diensten en een complete omschrijving.</li>
<li><strong>Afstand</strong>: hoe ver je bedrijf van de zoeker of de gezochte plaats ligt. Daar verander je weinig aan.</li>
<li><strong>Bekendheid</strong>: hoe bekend je bedrijf is, online en offline. Google noemt daarbij het aantal reviews en de beoordeling, en informatie van elders op internet, zoals links, artikelen en vermeldingen in bedrijvengidsen. Ook hoe goed je eigen website gevonden wordt, telt mee.</li></ul>
<p>Belangrijk om te weten: je kunt volgens Google niet betalen voor een betere lokale positie. Advertenties staan apart en zijn gemarkeerd. Wie belooft dat hij je 'tegen betaling bovenaan zet', verkoopt iets wat niet bestaat.</p>"""),
  ("Stap 1: aanmaken en verifiëren", f"""<p>Ga naar Google Bedrijfsprofiel, zoek je bedrijf op en claim het, of maak een nieuw profiel. Vul de naam in precies zoals je bedrijf heet, dus zonder plaatsnaam of zoekwoorden erachter. 'Kapsalon Lotte' is goed; 'Kapsalon Lotte | beste kapper Amersfoort goedkoop' is tegen de richtlijnen van Google en kan je profiel kosten.</p>
<p>Daarna volgt de verificatie. Google bepaalt zelf welke methode je krijgt, bijvoorbeeld een korte video waarin je laat zien dat het bedrijf bestaat, een telefoontje of een code. Neem de tijd voor de video: laat je bedrijfsnaam, je werkplek of bus en iets waaruit blijkt dat jij de eigenaar bent goed zien.</p>
<p><strong>Werk je bij klanten thuis?</strong> Dan hoef je je huisadres niet te tonen. Je kunt een servicegebied opgeven, bijvoorbeeld de plaatsen waar je werkt, en je adres verbergen.</p>
<p>Wees geduldig na het aanmaken. Volgens Google kan het tot een maand duren voordat een nieuw bedrijf goed in de zoekresultaten verschijnt.</p>"""),
  ("Stap 2: maak je profiel compleet", f"""<p>Een half ingevuld profiel is een gemiste kans. Elk veld helpt Google begrijpen voor welke zoekopdrachten jij een goed antwoord bent.</p>
{fig("profiel-checklist", "Checklist voor een compleet profiel: hoofdcategorie, openingstijden, eigen foto's, diensten met prijs, reviews beantwoorden en dezelfde naam en adres als de website", "Zes onderdelen die je profiel compleet maken.")}
<ul><li><strong>Hoofdcategorie</strong>: kies de categorie die het beste beschrijft wat je bént, niet alles wat je doet. Een installatiebedrijf dat vooral cv-ketels doet, kiest dus niet 'aannemer'. Extra categorieën kun je toevoegen voor je andere werk.</li>
<li><strong>Openingstijden</strong>: vul ook speciale tijden in rond feestdagen. Een klant die voor een dichte deur staat, schrijft geen goede review.</li>
<li><strong>Foto's</strong>: echte foto's van je zaak, je team en je werk. Geen stockfoto's; die herkennen mensen direct.</li>
<li><strong>Diensten of producten</strong>: noem ze bij naam, met een korte omschrijving en waar mogelijk een (vanaf-)prijs.</li>
<li><strong>Omschrijving</strong>: in gewone taal wat je doet, voor wie en waar. Zet er geen rij zoekwoorden in.</li>
<li><strong>Website</strong>: link naar je eigen site, het liefst naar een pagina die bij je profiel past.</li></ul>"""),
  ("Stap 3: reviews, eerlijk verzameld", f"""<p>Reviews tellen volgens Google mee voor je lokale positie: zowel het aantal als de score. Maar het gaat niet alleen om Google. Voor een klant is een rij recente, echte ervaringen het sterkste argument om voor jou te kiezen.</p>
<p>Hoe kom je eraan zonder de regels te breken?</p>
<ul><li><strong>Vraag het op het goede moment</strong>, direct nadat je een klant goed hebt geholpen. Een korte link per mail of WhatsApp werkt het best. Google biedt in je profiel een eigen reviewlink.</li>
<li><strong>Beloon geen reviews</strong>: geen korting of cadeau in ruil voor een (positieve) review. Dat is tegen de regels van Google en misleidend.</li>
<li><strong>Schrijf ze nooit zelf</strong> en koop ze nooit. Ook in Nederland is dat misleidend; de KVK noemt 'alleen reviews van echte klanten' als basisregel.</li>
<li><strong>Beantwoord elke review</strong>, ook de negatieve. Een rustig, behulpzaam antwoord op kritiek maakt vaak meer indruk dan een vijfsterrenreview.</li></ul>"""),
  ("Stap 4: houd het actueel", f"""<p>Een profiel is geen eenmalige klus. Zet nieuwe foto's van recent werk erop, pas tijden aan bij vakanties en beantwoord vragen die mensen via je profiel stellen. Met berichten kun je een actie, een nieuwe dienst of een evenement laten zien.</p>
<p>Controleer ook af en toe of anderen niets aan je profiel hebben veranderd. Iedereen kan wijzigingen voorstellen, en Google neemt die soms over. Een verkeerd telefoonnummer kost je klanten zonder dat je het merkt.</p>"""),
  ("Veelgemaakte fouten", f"""<ul><li><strong>Zoekwoorden in de bedrijfsnaam</strong>: tegen de richtlijnen en riskant.</li>
<li><strong>Verschillende gegevens op verschillende plekken</strong>: een ander adres op je site dan op je profiel en in de KVK maakt Google onzeker over wie je bent. Zorg dat naam, adres en telefoonnummer overal exact hetzelfde zijn.</li>
<li><strong>Een postbus of virtueel kantoor als adres</strong>: Google wil een plek waar je klanten ontvangt, of een servicegebied.</li>
<li><strong>Nepreviews of beloonde reviews</strong>: kunnen leiden tot verwijderde reviews of een geschorst profiel.</li>
<li><strong>Het profiel vergeten</strong>: oude openingstijden, geen reacties op vragen en foto's van vijf jaar geleden.</li></ul>"""),
  ("En je website?", f"""<p>Google zegt het zelf: hoe goed je website gevonden wordt, telt ook mee voor je lokale positie. Een profiel en een website versterken elkaar. Op je site kun je per dienst uitleggen wat je doet, voor wie en in welke plaatsen, met foto's van echt werk. Dat helpt Google je profiel aan de juiste zoekopdrachten te koppelen. Zorg wel dat je site snel is op mobiel; daarover lees je meer in <a href='website-snelheid-core-web-vitals.html'>is je website te traag?</a></p>"""),
 ],
 "faq": [
  ("Kost een Google-bedrijfsprofiel geld?", "Nee. Een bedrijfsprofiel aanmaken en beheren is gratis. Je kunt ook niet betalen voor een betere positie in de lokale resultaten; advertenties van Google Ads staan daar los van en zijn als advertentie gemarkeerd."),
  ("Moet ik mijn huisadres laten zien als ik vanuit huis werk?", "Nee. Kom je bij klanten in plaats van dat zij bij jou komen, dan kun je een servicegebied opgeven en je adres verbergen. Ontvang je wel klanten op je adres, dan is het juist handig dat ze dat zien."),
  ("Hoe snel sta ik bovenaan?", "Daar is geen vaste termijn voor. Google schrijft dat het tot een maand kan duren voordat een nieuw bedrijf goed in de resultaten verschijnt. Daarna bepalen relevantie, afstand en bekendheid je positie, en bekendheid bouw je in maanden op, niet in dagen."),
  ("Mag ik klanten een korting geven voor een review?", "Nee. Google staat geen beloningen toe in ruil voor reviews, en ook in Nederland is het misleidend. Vraag gewoon op het juiste moment om een eerlijke review en maak het makkelijk met een directe link."),
 ],
 "bronnen": [
  ("Google: tips om je positie in lokale zoekresultaten te verbeteren", "https://support.google.com/business/answer/7091?hl=nl"),
  ("Google: hulp bij Bedrijfsprofiel (nieuwe bedrijven in de zoekresultaten)", "https://support.google.com/business/answer/145585?hl=nl"),
  ("Google: richtlijnen voor het vertegenwoordigen van je bedrijf", "https://support.google.com/business/answer/3038177?hl=nl"),
  ("KVK: Online verkopen? Deze 10 basisregels moet je kennen", "https://www.kvk.nl/wetten-en-regels/online-verkopen-deze-regels-moet-je-kennen/"),
 ],
 "rel": [("website-laten-maken.html", "Website laten maken"), ("regels-website-ondernemer.html", "Regels voor je website"), ("website-snelheid-core-web-vitals.html", "Is je website te traag?")],
})

# ---------------------------------------------------------------- 3
ARTIKELEN.append({
 "slug": "website-snelheid-core-web-vitals",
 "seo": "Website te traag? Core Web Vitals uitgelegd",
 "titel": "Is je website te traag? Core Web Vitals uitgelegd voor ondernemers",
 "desc": "Wat LCP, INP en CLS betekenen, welke grenzen Google hanteert, hoe je je eigen site meet en wat de meeste kleine websites traag maakt. Met concrete oplossingen.",
 "h1": "Is je website te traag? Core Web Vitals uitgelegd",
 "lead": "Een trage website kost klanten, vaak zonder dat je het merkt: ze zijn al weg voordat je pagina geladen is. Google meet de snelheid van websites met drie cijfers, de Core Web Vitals. In deze gids leggen we uit wat ze betekenen, hoe je ze meet en wat je eraan doet, zonder technisch jargon.",
 "hero": ("snelheid-hero", "Telefoon met een website die laadt en de grens van 2,5 seconden voor goede laadsnelheid"),
 "secties": [
  ("Waarom snelheid ertoe doet", f"""<p>Iedereen kent het: je klikt op een zoekresultaat, je ziet een wit scherm, en na twee seconden ga je terug. Onderzoek van Google bevestigt dat gevoel. Volgens Google en SOASTA (2017) stijgt de kans dat een mobiele bezoeker meteen weer vertrekt met 32% als de laadtijd van 1 naar 3 seconden gaat. In eerder onderzoek uit 2016 schreef Google dat 40% van de mensen een pagina verlaat die langer dan drie seconden laadt.</p>
{fig("snelheid-bounce", "Staafdiagram: bij 3 seconden laadtijd is de kans dat een bezoeker vertrekt 32% hoger dan bij 1 seconde", "Elke seconde telt, vooral op mobiel. Bron: Google/SOASTA Research, 2017.")}
<p>Voor een ondernemer betekent dat: je kunt de beste teksten en mooiste foto's hebben, maar als de pagina te lang wit blijft, ziet een deel van je bezoekers ze nooit.</p>"""),
  ("De drie Core Web Vitals", f"""<p>Google kijkt naar drie dingen die een bezoeker echt merkt:</p>
<ul><li><strong>LCP (Largest Contentful Paint)</strong>: hoe snel het grootste stuk inhoud zichtbaar is, meestal je hoofdfoto of kop. Dat voelt als 'de pagina is er'.</li>
<li><strong>INP (Interaction to Next Paint)</strong>: hoe snel de pagina reageert als je ergens op tikt of klikt, bijvoorbeeld een menu of een knop.</li>
<li><strong>CLS (Cumulative Layout Shift)</strong>: hoeveel de pagina verspringt tijdens het laden. Je kent het: je wilt op een knop tikken en net op dat moment schuift alles naar beneden.</li></ul>
{fig("snelheid-grenzen", "Grenzen van Google: LCP goed tot 2,5 seconde en slecht boven 4 seconden; INP goed tot 200 milliseconden en slecht boven 500; CLS goed tot 0,1 en slecht boven 0,25", "De grenzen die Google hanteert. Bron: web.dev.")}
<p>Google zet per cijfer een grens voor 'goed' en voor 'slecht', met daartussen 'verbetering nodig':</p>
<div class='scroll'><table class='tabel vergelijk'><tr><th>Cijfer</th><th>Goed</th><th>Slecht</th></tr>
<tr><td>LCP (laden)</td><td>tot 2,5 seconde</td><td>meer dan 4 seconden</td></tr>
<tr><td>INP (reageren)</td><td>tot 200 milliseconden</td><td>meer dan 500 milliseconden</td></tr>
<tr><td>CLS (verspringen)</td><td>tot 0,1</td><td>meer dan 0,25</td></tr></table></div>
<p>Belangrijk detail: Google kijkt naar het 75e percentiel van echte bezoeken. Je pagina is dus 'goed' als minstens driekwart van de bezoekers een goede ervaring heeft, niet alleen jij op je snelle wifi thuis.</p>"""),
  ("Zo meet je je eigen website", f"""<p>Je hoeft niets te installeren om te zien hoe je site ervoor staat.</p>
<ul><li><strong>PageSpeed Insights</strong> (pagespeed.web.dev): vul een adres in en je krijgt twee soorten cijfers. Bovenaan staan echte gebruikersgegevens, als je site genoeg bezoekers heeft. Daaronder een test in het lab, met concrete verbeterpunten. Test altijd de mobiele versie; daar zit meestal het probleem.</li>
<li><strong>Google Search Console</strong>: het rapport Core Web Vitals toont hoe groepen vergelijkbare pagina's het doen bij echte bezoekers, op mobiel en desktop. Een groep pagina's krijgt de status van het slechtste van de drie cijfers. Heeft je site weinig bezoekers, dan is er soms nog te weinig data voor dit rapport.</li></ul>
<p>Schrik niet van een lage labscore. Die test simuleert een gemiddelde telefoon op een trage verbinding. Kijk vooral naar de echte gebruikersgegevens en naar de concrete punten die de test noemt.</p>"""),
  ("Wat maakt kleine websites traag?", f"""<p>Bij de websites die we bekijken, komen steeds dezelfde boosdoeners terug.</p>
<ul><li><strong>Te grote foto's.</strong> Een foto rechtstreeks van je telefoon is al snel 4 tot 8 MB, terwijl hij op een scherm maar een paar honderd pixels breed is. Google noemt het juiste bestandsformaat als een van de makkelijkste winsten: een eenvoudige afbeelding als JPEG in plaats van PNG opslaan kan het bestand meer dan halveren. Moderne formaten zoals WebP en AVIF zijn vaak nog kleiner.</li>
<li><strong>Te veel scripts van anderen.</strong> Chatwidgets, social media-knoppen, trackers, pop-ups: elk stukje code van een andere partij moet ook geladen worden. Google raadt aan die scripts regelmatig na te lopen en te schrappen wat je niet echt gebruikt.</li>
<li><strong>Sliders en grote video's bovenaan.</strong> Een carrousel met vijf grote foto's is het grootste element op je pagina, en dus precies wat je LCP vertraagt. Eén sterke, goed verkleinde foto werkt sneller en vaak beter.</li>
<li><strong>Zware thema's en plug-ins.</strong> Een WordPress-thema dat alles kan, laadt ook alles, ook wat je niet gebruikt.</li>
<li><strong>Afbeeldingen zonder vaste maat.</strong> Als de browser niet weet hoe groot een foto wordt, schuift de tekst opzij zodra hij binnenkomt. Dat is de klassieke oorzaak van een slechte CLS.</li>
<li><strong>Trage hosting.</strong> Goedkope gedeelde hosting kan er bij drukte lang over doen om de eerste byte te sturen.</li></ul>"""),
  ("Oplossingen per cijfer", f"""<h3>LCP verbeteren (laden)</h3><ul><li>Verklein en comprimeer je hoofdfoto, en gebruik een modern formaat.</li><li>Laad de hoofdfoto met voorrang en de foto's verderop pas als iemand ernaartoe scrolt (lazy loading).</li><li>Vervang een slider bovenaan door één foto.</li><li>Kies hosting met een CDN, zodat je site dicht bij de bezoeker wordt geserveerd.</li></ul>
<h3>INP verbeteren (reageren)</h3><ul><li>Schrap scripts die je niet gebruikt, vooral van derden.</li><li>Laad chatwidgets en andere extra's pas na het laden van de pagina, of pas als iemand erop klikt.</li><li>Houd je pagina's eenvoudig; duizenden elementen op één pagina maken alles trager.</li></ul>
<h3>CLS verbeteren (verspringen)</h3><ul><li>Geef elke afbeelding en video een vaste breedte en hoogte.</li><li>Reserveer ruimte voor banners en meldingen, of laat ze over de pagina heen komen in plaats van alles naar beneden te duwen.</li><li>Laad lettertypes zo dat de tekst niet verspringt als het lettertype binnenkomt.</li></ul>"""),
  ("Telt snelheid mee in Google?", f"""<p>Ja, maar niet zo zwaar als vaak wordt beweerd. Google noemt een goede paginabeleving, waaronder de Core Web Vitals, als een van de signalen die zijn systemen gebruiken. Tegelijk zegt Google dat het altijd de meest relevante inhoud wil tonen, ook als de beleving minder goed is. Een snelle pagina met een slecht antwoord wint dus niet van een iets tragere pagina met het beste antwoord.</p>
<p>De echte reden om snelheid serieus te nemen, is niet Google maar je bezoeker. Een snelle site verkoopt beter, wordt vaker tot het einde gelezen en levert meer aanvragen op.</p>"""),
  ("Checklist: tien minuten werk", f"""<ol><li>Test je homepage en je belangrijkste dienstpagina in PageSpeed Insights, op mobiel.</li><li>Noteer de drie cijfers en de bovenste drie verbeterpunten.</li><li>Zoek de grootste foto op je homepage en controleer hoe groot het bestand is.</li><li>Maak een lijst van alle plug-ins, widgets en trackers, en schrap wat je niet gebruikt.</li><li>Kijk of iets verspringt als je de pagina op je telefoon laadt.</li><li>Test na elke wijziging opnieuw.</li></ol>"""),
 ],
 "faq": [
  ("Wat is een goede laadtijd voor een website?", "Google noemt een LCP tot 2,5 seconde 'goed': binnen die tijd moet het grootste stuk inhoud zichtbaar zijn. Boven 4 seconden geldt als 'slecht'. Kijk vooral naar mobiel, want daar zijn de verbindingen en telefoons trager."),
  ("Waarom is mijn PageSpeed-score lager dan wat ik zelf zie?", "De labtest simuleert een gemiddelde telefoon op een tragere verbinding, terwijl jij waarschijnlijk op een snelle telefoon met goede wifi test. Kijk daarom vooral naar de echte gebruikersgegevens bovenaan PageSpeed Insights of in Search Console, als je site genoeg bezoekers heeft."),
  ("Moet ik een score van 100 halen?", "Nee. Wat telt is dat je drie Core Web Vitals in het groene gebied liggen voor echte bezoekers. Een labscore van 100 jagen kost veel tijd en levert weinig extra op."),
  ("Helpt een snellere website mijn positie in Google?", "Een goede paginabeleving is één van de signalen van Google, maar relevante inhoud weegt zwaarder. De grootste winst van een snelle site is dat minder bezoekers afhaken voordat ze je aanbod zien."),
 ],
 "bronnen": [
  ("web.dev: hoe de Core Web Vitals-grenzen zijn bepaald", "https://web.dev/articles/defining-core-web-vitals-thresholds"),
  ("Google Search Console Help: Core Web Vitals-rapport", "https://support.google.com/webmasters/answer/9205520"),
  ("Google Search Central: paginabeleving", "https://developers.google.com/search/docs/appearance/page-experience?hl=nl"),
  ("Think with Google: page load time statistics", "https://thinkwithgoogle.com/data/page-load-time-statistics"),
  ("Think with Google: why marketers should care about mobile page speed (2016)", "https://thinkwithgoogle.com/intl/en-gb/marketing-strategies/app-and-mobile/mobile-page-speed-load-time"),
 ],
 "rel": [("website-laten-maken.html", "Website laten maken"), ("google-bedrijfsprofiel-lokaal-gevonden-worden.html", "Google-bedrijfsprofiel"), ("regels-website-ondernemer.html", "Regels voor je website")],
})

# ---------------------------------------------------------------- 4
ARTIKELEN.append({
 "slug": "ai-chatbot-website-regels",
 "seo": "AI-chatbot op je website: regels van de AI Act",
 "titel": "Een AI-chatbot op je website: wat mag wel en niet sinds de AI Act",
 "desc": "Sinds 2 augustus 2026 moet een chatbot melden dat bezoekers met een AI praten. Wat de AI Act en de AVG vragen, wat een chatbot goed kan en waar je de grens trekt.",
 "h1": "Een AI-chatbot op je website: wat mag wel en niet?",
 "lead": "Een AI-chatbot kan de vragen beantwoorden die je tien keer per dag krijgt, ook 's nachts. Maar sinds 2 augustus 2026 gelden er nieuwe regels uit de Europese AI-verordening, en de privacyregels gelden al langer. In deze gids lees je wat er moet, wat een chatbot goed kan, en waar je beter een mens laat antwoorden.",
 "hero": ("chatbot-hero", "Chatvenster van een klantenservice met bovenaan de melding dat je met een AI-assistent praat en de mogelijkheid om een medewerker te vragen"),
 "secties": [
  ("Wat de AI Act nu vraagt", f"""<p>De Europese AI-verordening (de AI Act) gaat stap voor stap in. Voor bijna elke ondernemer met een chatbot is artikel 50 het belangrijkst: de transparantieverplichtingen. Die gelden sinds 2 augustus 2026.</p>
<p>De kern is eenvoudig: als iemand met een AI-systeem communiceert, moet hij weten dat het een AI is, tenzij dat al overduidelijk is uit de situatie. Voor een chatbot op je website betekent dat in de praktijk een duidelijke melding aan het begin van het gesprek. Advocatenkantoor CMS geeft als voorbeeld een melding als 'Je praat met een AI-systeem', aangevuld met een zichtbaar AI-icoon.</p>
<p>Twee punten die vaak worden vergeten:</p>
<ul><li><strong>Ook bij een mix met mensen.</strong> Beantwoordt de chatbot eerst de vraag en neemt daarna een medewerker het over, dan blijft de meldplicht volgens advocatenkantoor Stibbe gewoon gelden.</li><li><strong>Ook voor bestaande chatbots.</strong> De meldplicht geldt niet alleen voor nieuwe systemen. Een chatbot die al jaren op je site draait, moet zich ook bekendmaken.</li></ul>
<p>Overtredingen van de transparantieregels kunnen volgens CMS leiden tot boetes tot 15 miljoen euro of 3% van de wereldwijde jaaromzet, afhankelijk van wat hoger is. Voor een kleine ondernemer is het belangrijkste punt echter vertrouwen: klanten voelen zich bedrogen als ze later merken dat 'Sanne van de klantenservice' een computer was.</p>"""),
  ("En de privacyregels (AVG)?", f"""<p>Een chatgesprek bevat al snel persoonsgegevens: een naam, een e-mailadres, een ordernummer, soms een klacht. De AVG gold al vóór de AI Act en blijft gelden. Dat betekent:</p>
<ul><li><strong>Vermeld de chatbot in je privacyverklaring</strong>: wat er met chatgesprekken gebeurt, hoe lang je ze bewaart en welke partij de AI levert.</li><li><strong>Maak afspraken met je leverancier.</strong> De partij achter het AI-model verwerkt de gesprekken voor jou. Leg in een verwerkersovereenkomst vast wat die partij met de gegevens mag doen, en of de gesprekken gebruikt worden om modellen te trainen.</li><li><strong>Vraag niet meer dan nodig.</strong> Een chatbot hoeft geen burgerservicenummer, medische gegevens of rekeningnummer te vragen. Richt hem zo in dat hij dat ook niet doet.</li></ul>
<p>Meer over de privacyverklaring lees je in onze gids <a href='regels-website-ondernemer.html'>regels voor je website</a>.</p>"""),
  ("Wat een chatbot goed kan", f"""<p>Een goed ingerichte chatbot is geen vervanger van jou, maar een assistent die het voorwerk doet. Hij is sterk in vragen met een vast antwoord:</p>
<ul><li>openingstijden, adres en bereikbaarheid;</li><li>prijzen en wat er bij een pakket inbegrepen zit;</li><li>levertijden, verzendkosten en retourvoorwaarden;</li><li>hoe je een afspraak maakt of een offerte aanvraagt;</li><li>doorverwijzen naar de juiste pagina op je site.</li></ul>
{fig("chatbot-flow", "Stroomschema: een bezoeker stelt een vraag, de AI antwoordt uit eigen informatie, bij twijfel gaat het gesprek naar een mens", "Een goede chatbot doet het voorwerk en geeft het stokje op tijd door.")}
<p>Het geheim zit in de bron. Een chatbot die antwoordt op basis van jóuw informatie (je eigen pagina's, je prijslijst, je voorwaarden) geeft betere antwoorden dan een algemene AI die van alles weet maar niets van jouw bedrijf. Laat hem bij voorkeur ook zeggen waar het antwoord vandaan komt, met een link naar de pagina.</p>"""),
  ("Waar je de grens trekt", f"""<p>AI-modellen kunnen overtuigend klinkende antwoorden geven die niet kloppen. Voor veel vragen is dat geen ramp, maar voor sommige wel. Trek daarom een duidelijke grens.</p>
{fig("chatbot-welniet", "Wel: meld dat het AI is, antwoord uit eigen bronnen, altijd door naar een mens, leg uit wat je met chats doet. Niet: doen alsof het een mens is, garanties of kortingen beloven, medisch of juridisch advies, gevoelige gegevens vragen", "Spelregels voor een chatbot op je website.")}
<ul><li><strong>Geen beloftes namens jou.</strong> Een chatbot mag niet zelf korting toezeggen, een levering garanderen of een klacht afhandelen. Wat hij zegt, kan je klant later aan je voorhouden.</li><li><strong>Geen medisch, juridisch of financieel advies.</strong> Verwijs door naar een mens of een betrouwbare bron.</li><li><strong>Altijd een uitweg naar een mens.</strong> Maak het makkelijk: een knop, of het woord 'medewerker'. Een klant die vastloopt in een chatbot is een klant die je kwijtraakt.</li><li><strong>Bij twijfel: zeggen dat hij het niet weet.</strong> Een eerlijk 'dat weet ik niet zeker, ik zet je door' is beter dan een gok.</li></ul>"""),
  ("Zo richt je het in: een praktische aanpak", f"""<ol><li><strong>Begin met je tien meest gestelde vragen.</strong> Schrijf de antwoorden op zoals je ze zelf zou geven.</li><li><strong>Geef de chatbot alleen je eigen bronnen</strong>: die antwoorden, je website, je prijslijst en je voorwaarden.</li><li><strong>Zet de melding erin</strong>: aan het begin van elk gesprek, in gewone taal, met de mogelijkheid om een mens te vragen.</li><li><strong>Test het met lastige vragen</strong>: vragen waar het antwoord niet in je bronnen staat, een boze klant, een vraag om korting. Kijk wat hij doet.</li><li><strong>Lees de eerste weken mee.</strong> Je ziet snel welke vragen hij goed afhandelt en waar je antwoorden moet aanvullen.</li><li><strong>Werk je privacyverklaring bij</strong> en regel de verwerkersovereenkomst met je leverancier.</li></ol>"""),
  ("Wat kost het?", f"""<p>De kosten bestaan meestal uit twee delen: het eenmalig inrichten en het gebruik van het AI-model. Dat laatste is voor een kleine website vaak een paar euro tot enkele tientjes per maand, afhankelijk van het aantal gesprekken. Wil je weten wat een chatbot op je eigen informatie bij ons kost, kijk dan op <a href='chatbot-laten-maken.html'>AI-chatbot laten maken</a>.</p>
<p class='bron'>Dit is algemene informatie en geen juridisch advies. De AI Act en de bijbehorende richtsnoeren worden nog verder uitgewerkt; controleer bij twijfel de actuele bronnen of vraag een jurist.</p>"""),
 ],
 "faq": [
  ("Moet ik melden dat mijn chatbot een AI is?", "Ja. Sinds 2 augustus 2026 verplicht artikel 50 van de AI Act dat mensen weten dat ze met een AI communiceren, tenzij dat al overduidelijk is. Voor een chatbot op je website betekent dat een duidelijke melding aan het begin van het gesprek."),
  ("Geldt dat ook als mijn chatbot al lang op de site staat?", "Ja. De meldplicht voor chatbots geldt sinds 2 augustus 2026 ook voor systemen die al eerder draaiden. Alleen voor het technisch markeren van door AI gemaakte beelden, video en tekst geldt een overgangstermijn tot 2 december 2026 voor systemen die al op de markt waren."),
  ("Mag een chatbot een naam en een foto hebben?", "Een naam en een vriendelijke uitstraling mogen, zolang het voor de bezoeker duidelijk blijft dat het een AI is. Een menselijke foto en een naam zonder melding wekken de indruk dat er een mens zit, en dat is precies wat de regels willen voorkomen."),
  ("Worden mijn klantgesprekken gebruikt om de AI te trainen?", "Dat hangt af van je leverancier en je instellingen. Leg het vast in je verwerkersovereenkomst en vermeld het eerlijk in je privacyverklaring. Veel zakelijke abonnementen gebruiken gesprekken standaard niet voor training, maar controleer het voor jouw situatie."),
 ],
 "bronnen": [
  ("CMS: EU AI Act transparency, real-world examples", "https://cms.law/en/bel/legal-updates/eu-ai-act-transparency-real-world-examples"),
  ("Stibbe: disclosure obligations for interactive AI", "https://www.stibbe.com/publications-and-insights/disclosure-obligations-for-interactive-ai"),
  ("ICTRecht: AI Act transparency obligations now in effect", "https://www.ictrecht.nl/en/blog/heads-up-ai-act-transparency-obligations-now-in-effect"),
  ("artificialintelligenceact.eu: practical guide to Article 50", "https://artificialintelligenceact.eu/it/transparency-rules-article-50/"),
 ],
 "rel": [("chatbot-laten-maken.html", "AI-chatbot laten maken"), ("bedrijf-automatiseren-met-ai.html", "Bedrijf automatiseren met AI"), ("regels-website-ondernemer.html", "Regels voor je website")],
})

# ---------------------------------------------------------------- RAG (16-12-2026)
ARTIKELEN.insert(0, {
 "slug": "rag-chatbot-laten-bouwen",
 "datum": "2026-12-16",
 "seo": "RAG-chatbot laten bouwen: uitleg, kosten en valkuilen",
 "titel": "RAG-chatbot laten bouwen: een chatbot die antwoordt uit je eigen documenten",
 "desc": "Wat is een RAG-chatbot, wanneer heb je er een nodig en wanneer niet, wat kost het en waar gaat het vaak mis? Een eerlijke uitleg voor ondernemers.",
 "h1": "RAG-chatbot laten bouwen: zo werkt een chatbot op je eigen documenten",
 "lead": "Een gewone AI-chatbot weet veel over de wereld, maar niets over jouw bedrijf. Een RAG-chatbot zoekt eerst in jouw eigen informatie en antwoordt pas daarna, met de bron erbij. In deze gids lees je hoe dat werkt, wanneer het de moeite waard is, wat het kost en welke fouten je voorkomt.",
 "hero": ("rag-hero", "Schema van een RAG-chatbot: een klantvraag, zoeken in je eigen bronnen en een antwoord met bronvermelding"),
 "secties": [
  ("Wat is RAG, in gewone taal?", """<p>RAG staat voor <em>retrieval-augmented generation</em>: antwoorden maken met behulp van opgezochte informatie. Het werkt in drie stappen:</p>
<ol><li><strong>Voorbereiden.</strong> Je documenten (website, prijslijst, handleidingen, voorwaarden) worden opgeknipt in korte stukken en doorzoekbaar gemaakt.</li><li><strong>Zoeken.</strong> Stelt een klant een vraag, dan zoekt het systeem de paar stukken die het beste bij die vraag passen.</li><li><strong>Antwoorden.</strong> Het AI-model krijgt de vraag én die stukken, en schrijft een antwoord dat daarop gebaseerd is. Een goede chatbot zet de bron erbij.</li></ol>
<p>Het grote voordeel: de chatbot hoeft niets uit zijn hoofd te weten. Verandert je prijslijst, dan pas je het document aan en de chatbot gebruikt meteen de nieuwe versie. En omdat het antwoord op jouw tekst leunt, verzint hij minder.</p>"""),
  ("Heb je RAG eigenlijk nodig?", """<p>Niet altijd. Dit is de vraag die veel aanbieders overslaan. Anthropic, de maker van Claude, schrijft het zelf: is je kennisbank kleiner dan ongeveer 200.000 tokens (ruwweg 500 pagina's), dan kun je alles gewoon in één keer aan het model meegeven, zonder zoeksysteem ervoor.</p>
<p>Voor de meeste kleine bedrijven is dat genoeg: een website van tien pagina's, een prijslijst en een paar pagina's voorwaarden passen daar ruim in. Dat is eenvoudiger, goedkoper om te bouwen en er kan minder misgaan.</p>
<div class='scroll'><table class='tabel'><tr><th>Situatie</th><th>Beste aanpak</th></tr>
<tr><td>Website, prijslijst en FAQ (tientallen pagina's)</td><td>Alles direct meegeven aan het model</td></tr>
<tr><td>Honderden producten, handleidingen of dossiers</td><td>RAG: eerst zoeken, dan antwoorden</td></tr>
<tr><td>Informatie die per klant verschilt (orders, contracten)</td><td>RAG of een koppeling met je systeem, met strikte rechten per gebruiker</td></tr></table></div>"""),
  ("Waar het vaak misgaat", """<p>Bij een RAG-chatbot zit de meeste ellende niet in het schrijven van het antwoord, maar in het <strong>zoeken</strong>. Vindt het systeem het verkeerde stuk tekst, dan krijg je een overtuigend maar fout antwoord. De bekendste valkuilen:</p>
<ul><li><strong>Stukken zonder context.</strong> Een los stuk tekst als 'de levertijd is 3 dagen' zegt niet over welk product het gaat. Anthropic liet zien dat het toevoegen van een korte uitleg per stuk (contextual retrieval) het aantal mislukte zoekacties met 49% verlaagt, en met 67% als je daarna de resultaten nog eens laat herordenen.</li>
<li><strong>Alleen op betekenis zoeken.</strong> Productcodes, artikelnummers en namen vind je beter met ouderwets zoeken op exacte woorden. De beste systemen combineren beide.</li>
<li><strong>Oude documenten.</strong> Staan er drie versies van je voorwaarden in, dan kiest de chatbot er misschien de verkeerde. Ruim op voordat je begint.</li>
<li><strong>Geen 'ik weet het niet'.</strong> Een chatbot moet mogen zeggen dat hij het niet zeker weet, en dan doorverwijzen naar een mens.</li></ul>"""),
  ("Zo test je of hij goed werkt", """<p>Vertrouw niet op een demo met drie mooie vragen. Doe het zo:</p>
<ol><li>Verzamel 30 tot 50 echte vragen van klanten, uit je mail of WhatsApp, inclusief lastige en rare.</li><li>Schrijf bij elke vraag op wat het goede antwoord is en uit welk document het komt.</li><li>Laat de chatbot alle vragen beantwoorden en controleer twee dingen: klopt het antwoord, en noemt hij de juiste bron?</li><li>Herhaal de test na elke wijziging in je documenten of instellingen.</li></ol>
<p>Zo zie je in een uur of de chatbot klaar is voor je klanten, en waar hij nog de mist in gaat.</p>"""),
  ("Privacy en de AI Act", """<p>Een chatbot moet sinds 2 augustus 2026 melden dat de bezoeker met een AI praat. Daarnaast gelden de privacyregels: vermeld de chatbot in je privacyverklaring en maak afspraken met de leverancier van het AI-model. Gaat het om informatie die per klant verschilt, zorg dan dat de chatbot alleen de gegevens van die ene klant kan zien. In onze gids <a href='ai-chatbot-website-regels.html'>AI-chatbot op je website: de regels</a> lees je precies wat er moet.</p>"""),
  ("Wat kost een RAG-chatbot?", """<p>De kosten bestaan uit het inrichten (eenmalig) en het gebruik van het AI-model (per gesprek). Voor een klein bedrijf met een overzichtelijke kennisbank is dat gebruik meestal een paar euro tot enkele tientjes per maand. Het inrichten hangt vooral af van hoe netjes je documenten zijn en of er koppelingen met andere systemen nodig zijn.</p>
<p>Bij Collens Group begint een AI-chatbot op je eigen informatie bij €1.495 eenmalig, exclusief 21% btw. Daarin zitten het verzamelen en opschonen van je informatie, de inrichting, een test met echte klantvragen en de plaatsing op je site. Bij een kleine kennisbank kiezen we de eenvoudige aanpak zonder zoeksysteem; RAG zetten we pas in als het echt nodig is. Meer weten? Bekijk <a href='chatbot-laten-maken.html'>AI-chatbot laten maken</a>.</p>
<p class='bron'>Dit is algemene informatie. Prijzen van AI-modellen veranderen regelmatig; controleer de actuele tarieven van je leverancier.</p>"""),
 ],
 "faq": [
  ("Wat is het verschil tussen een RAG-chatbot en ChatGPT?", "Een algemene chatbot zoals ChatGPT antwoordt uit wat hij tijdens zijn training heeft geleerd. Een RAG-chatbot zoekt eerst in jouw eigen documenten en baseert zijn antwoord daarop. Daardoor kent hij je prijzen en voorwaarden, en kun je zien waar een antwoord vandaan komt."),
  ("Kan een RAG-chatbot nog steeds fouten maken?", "Ja. Als het zoeken het verkeerde stuk tekst oplevert of je documenten elkaar tegenspreken, kan het antwoord fout zijn. Daarom test je met echte klantvragen, laat je de chatbot zijn bron noemen en geef je hem de ruimte om te zeggen dat hij het niet weet."),
  ("Welke documenten kan ik gebruiken?", "Vrijwel alles met tekst: je website, pdf's, handleidingen, prijslijsten, voorwaarden en veelgestelde vragen. Gescande documenten moeten eerst omgezet worden naar tekst. Gebruik alleen informatie die je klant ook mag zien."),
  ("Hoe snel staat een chatbot op mijn site?", "Bij een overzichtelijke kennisbank meestal binnen ongeveer een week na de intake, inclusief de test met echte klantvragen. Met koppelingen naar andere systemen duurt het langer; dat hoor je vooraf."),
 ],
 "bronnen": [
  ("Anthropic: Introducing Contextual Retrieval", "https://www.anthropic.com/news/contextual-retrieval"),
  ("ICTRecht: AI Act transparency obligations now in effect", "https://www.ictrecht.nl/en/blog/heads-up-ai-act-transparency-obligations-now-in-effect"),
 ],
 "rel": [("chatbot-laten-maken.html", "AI-chatbot laten maken"), ("ai-chatbot-website-regels.html", "Regels voor een AI-chatbot"), ("bedrijf-automatiseren-met-ai.html", "Bedrijf automatiseren met AI")],
})


# ---------------------------------------------------------------- Animatie (17-12-2026)
ARTIKELEN.insert(0, {
 "slug": "animatievideo-laten-maken-kosten",
 "datum": "2026-12-17",
 "seo": "Wat kost een animatievideo laten maken? Prijzen 2027",
 "titel": "Wat kost een animatievideo laten maken? Prijzen en keuzes in 2027",
 "desc": "Wat kost een animatievideo of uitlegvideo laten maken? Echte vanaf-prijzen van Nederlandse aanbieders, prijzen per minuut per stijl en waar je op let.",
 "h1": "Wat kost een animatievideo laten maken in 2027?",
 "lead": "Een animatievideo laten maken kost tussen een paar honderd en een paar duizend euro per video, en voor uitgebreid 3D- of personagewerk nog meer. Het verschil zit vooral in de stijl, de lengte, de personages en het aantal correctierondes. In deze gids zie je wat aanbieders openlijk vragen, wat de prijs opdrijft en hoe je zelf de goede keuze maakt.",
 "hero": ("animatie-hero", "Still uit de animatieserie Manu en Khanun: Manu en babyolifant Khanun bij een Thaise tempel"),
 "secties": [
  ("Prijzen in Nederland: wat aanbieders zelf noemen", """<p>Searchlab zette op 9 november 2026 de vanaf-prijzen op een rij die Nederlandse aanbieders op hun eigen website noemen. Een greep daaruit, allemaal vanaf-prijzen en geen offertes:</p>
<div class='scroll'><table class='tabel'><tr><th>Soort video</th><th>Vanaf-prijs</th></tr>
<tr><td>Korte AI-video-advertentie</td><td>vanaf €199 per video</td></tr>
<tr><td>AI- of animatievideo, full service</td><td>vanaf €499 excl. btw</td></tr>
<tr><td>Klassieke animatie van 30 seconden</td><td>€1.950 excl. btw</td></tr>
<tr><td>Klassieke animatie van 60 seconden</td><td>€2.950 excl. btw (met script €3.500)</td></tr>
<tr><td>Grotere AI-videoprojecten</td><td>vaak rond €10.000</td></tr></table></div>
<p>De grote spreiding komt doordat 'animatievideo' heel verschillende dingen kan zijn: van een korte bewegende advertentie tot een complete film met eigen personages en stemmen.</p>"""),
  ("Prijs per minuut per stijl", """<p>Internationaal rekenen studio's vaak per minuut. Het Amerikaanse bureau Darvideo geeft voor 2026 deze gemiddelden:</p>
<div class='scroll'><table class='tabel'><tr><th>Stijl</th><th>Per minuut (USD)</th></tr>
<tr><td>Motion graphics (eenvoudige 2D)</td><td>$1.500 tot $4.000</td></tr>
<tr><td>Op maat gemaakte 2D</td><td>$2.500 tot $8.000</td></tr>
<tr><td>2D met personages</td><td>$4.000 tot $10.000 en meer</td></tr>
<tr><td>3D</td><td>$6.000 tot $15.000 en meer</td></tr></table></div>
<p>Let op: een korte video is per minuut vaak duurder, omdat het voorwerk (idee, script, stijl) niet kleiner wordt als de film korter is.</p>"""),
  ("Wat maakt een animatie duurder?", """<ul><li><strong>Personages.</strong> Een figuur die praat, emoties toont en in elke scène hetzelfde moet blijven, kost het meeste werk.</li>
<li><strong>Aantal scènes.</strong> Elke nieuwe plek of situatie moet bedacht en getekend worden.</li>
<li><strong>Stem en geluid.</strong> Een professionele voice-over, muziek en geluidseffecten maken de film af, maar tellen mee.</li>
<li><strong>Correctierondes.</strong> Spreek vooraf af hoeveel rondes erin zitten. Elke extra ronde kost tijd.</li>
<li><strong>Talen.</strong> Een tweede taal betekent een nieuwe voice-over en vaak nieuwe ondertiteling.</li></ul>"""),
  ("AI-animatie: goedkoper, maar let op", """<p>Met AI kan een animatie sneller en goedkoper gemaakt worden. Maar AI maakt ook fouten: een personage dat er per shot anders uitziet, een dier met een poot te veel of vreemde vormen op de achtergrond. Het verschil tussen goed en slecht zit in de controle achteraf. Vraag een aanbieder daarom hoe hij elk shot nakijkt en wat er gebeurt als je een fout ziet.</p>
<p>Bij onze eigen kinderserie <a href='app-manu-en-khanun.html'>Manu en Khanun</a> lopen we elk fragment beeld voor beeld na en gooien we shots weg waarin het personage niet klopt. Hieronder zie je fragmenten die die controle hebben doorstaan.</p>
<figure class='showreel'><video src='img/manu-showreel.mp4' poster='img/manu-showreel-poster.jpg' muted loop playsinline controls preload='none' width='960' height='540' aria-label='Fragmenten uit Manu en Khanun'></video><figcaption>Fragmenten uit Manu en Khanun, gemaakt door Collens Group.</figcaption></figure>
<p>Over de rechten: in Nederland en de EU is nog niet uitgekristalliseerd of beelden die grotendeels door AI zijn gemaakt auteursrechtelijk beschermd zijn. Spreek daarom vooraf af wie wat mag gebruiken.</p>"""),
  ("Zo kies je de juiste aanbieder", """<ol><li>Bekijk echt werk, liefst bewegend en niet alleen stilstaande plaatjes.</li><li>Vraag wat er in de prijs zit: script, stem, muziek, correctierondes, formaten voor social media.</li><li>Vraag naar levertijd en wanneer je een eerste versie ziet.</li><li>Vraag wie de eigenaar is van de film en van de personages.</li><li>Vergelijk prijzen altijd voor dezelfde lengte en hetzelfde soort video.</li></ol>"""),
  ("Wat kost een animatie bij Collens Group?", """<p>Wij maken animaties met dezelfde werkwijze als onze eigen serie. Een korte animatieclip tot 30 seconden kost vanaf €495, een uitlegvideo of merkfilm tot 90 seconden met voice-over vanaf €1.495, en een eigen personage met een mini-serie van drie afleveringen vanaf €3.950. Alle prijzen exclusief 21% btw. Bekijk de pakketten op <a href='animatie-laten-maken.html'>animatiefilm laten maken</a>.</p>
<p class='bron'>Prijzen van andere aanbieders kunnen sinds de genoemde datum veranderd zijn; controleer ze altijd op hun eigen website.</p>"""),
 ],
 "faq": [
  ("Wat kost een uitlegvideo van 60 seconden?", "Bij Nederlandse aanbieders zie je voor een klassieke animatie van 60 seconden vanaf-prijzen rond €2.950 excl. btw. Met AI-animatie kan het goedkoper; bij Collens Group begint een uitlegvideo tot 90 seconden met voice-over bij €1.495 excl. btw."),
  ("Hoe lang duurt het maken van een animatievideo?", "Een korte clip kan in ongeveer een week klaar zijn. Een uitlegvideo met script en voice-over duurt meestal twee tot drie weken, een serie met eigen personages vier tot zes weken."),
  ("Is AI-animatie net zo goed als klassieke animatie?", "Dat hangt af van de controle. AI maakt sneller beelden, maar ook fouten. Goede aanbieders kijken elk shot na en vervangen wat niet klopt. Vraag altijd om bewegend voorbeeldwerk."),
  ("Kan ik een eigen mascotte laten maken?", "Ja. Een vast personage dat er in elke video hetzelfde uitziet, kun je terug laten komen in advertenties, uitlegvideo's en op social media. Dat vraagt wel extra werk bij het ontwerp."),
 ],
 "bronnen": [
  ("Searchlab: Wat kost een AI-video laten maken in 2026? (9 november 2026)", "https://searchlab.nl/kosten/wat-kost-een-ai-video"),
  ("Darvideo: Animated Video Cost in 2026", "https://darvideo.tv/blog/animated-video-cost-in-2026/"),
 ],
 "rel": [("animatie-laten-maken.html", "Animatiefilm laten maken"), ("app-manu-en-khanun.html", "Manu en Khanun"), ("reels-laten-maken.html", "Reels laten maken")],
})

ARTIKELEN.insert(0, {
 "slug": "website-check-gratis",
 "datum": "2026-12-19",
 "seo": "Gratis website-check: 7 punten die je zelf kunt testen",
 "titel": "Gratis website-check: zo test je in 5 minuten of je website klanten kost",
 "desc": "Doe een gratis website-check: snelheid, mobiel, Google-basis, veiligheid en contact. Met de grenswaarden die Google zelf noemt en wat je eraan doet.",
 "h1": "Gratis website-check: test in 5 minuten of je website klanten kost",
 "lead": "Een website kan er prima uitzien en toch bezoekers kosten: omdat hij traag laadt op een telefoon, omdat Google niet goed snapt waar hij over gaat, of omdat een bezoeker nergens met één tik kan bellen. Met deze zeven punten zie je snel waar het misgaat. Liever direct een uitslag? Doe de gratis website-check.",
 "hero": ("website-check-hero", "Uitslag van de gratis website-check van Collens Group met scores voor snelheid, mobiel, Google, contact en veiligheid"),
 "secties": [
  ("1. Snelheid: hoe lang wacht een bezoeker?", "<p>Google meet de ervaring van bezoekers met de Core Web Vitals. Voor een goede score moet het grootste element op de pagina (meestal de hoofdfoto of kop) binnen 2,5 seconden in beeld staan, moet de pagina binnen 200 milliseconden reageren op een tik of klik, en mag de indeling tijdens het laden nauwelijks verspringen (een CLS van 0,1 of lager). Dat zijn de grenswaarden die Google zelf hanteert.</p><p>Je eerste aanwijzing is de reactietijd van de server: duurt het al langer dan een seconde voordat er iets terugkomt, dan haal je die 2,5 seconden op een telefoon zelden. Veelvoorkomende oorzaken zijn goedkope gedeelde hosting, zware plug-ins en foto's die veel groter zijn dan nodig.</p>"),
  ("2. Mobiel: werkt de site op een telefoon?", "<p>Google kijkt voor de beoordeling van je site vooral naar de mobiele versie. Open je site op je eigen telefoon en let op drie dingen: valt er tekst of een logo buiten het scherm, moet je inzoomen om iets te lezen, en zijn knoppen groot genoeg om met je duim te raken? Technisch hoort er in de broncode een zogenoemde viewport-instelling te staan; zonder die regel toont een telefoon de pagina als een verkleinde desktopsite.</p>"),
  ("3. De basis voor Google: titel, omschrijving en kop", "<p>Elke pagina heeft een titel nodig die in de zoekresultaten verschijnt. Houd hem kort genoeg om niet afgekapt te worden en zet je belangrijkste dienst en plaats vooraan. Daarnaast helpt een omschrijving (meta description) van een à twee zinnen: Google gebruikt die vaak als tekstje onder je titel. Op de pagina zelf werkt één duidelijke hoofdkop (H1) het best, met tussenkoppen eronder.</p>"),
  ("4. Afbeeldingen met een beschrijving", "<p>Geef elke inhoudelijke afbeelding een korte beschrijving (alt-tekst). Die lezen zoekmachines en schermlezers voor blinde en slechtziende bezoekers. Ontbreekt die, dan weet Google niet wat er op de foto staat en mis je vindbaarheid in Google Afbeeldingen.</p>"),
  ("5. Gestructureerde gegevens", "<p>Met gestructureerde gegevens vertel je Google in een vaste vorm wie je bent: bedrijfsnaam, adres, telefoonnummer en openingstijden. Het is geen garantie op een opvallende weergave in de zoekresultaten, maar het maakt je bedrijfsgegevens wel eenduidig leesbaar voor zoekmachines en AI-assistenten.</p>"),
  ("6. Veiligheid: opent je site via https?", "<p>Typ je adres in zonder https en kijk wat er gebeurt. Krijg je een melding als 'Niet veilig', of opent de site alleen via http, dan schrikt dat bezoekers af. Een gratis certificaat regelt dit bij vrijwel elke hostingpartij.</p>"),
  ("7. Contact: kan een bezoeker je meteen bereiken?", "<p>Een bezoeker die klaar is om te kiezen, wil niet zoeken. Zet je telefoonnummer zo neer dat je er op een telefoon met één tik mee belt, en zorg voor een kort contact- of offerteformulier dat op mobiel goed werkt. Een WhatsApp-knop werkt voor veel kleine bedrijven goed als extra route.</p>"),
  ("Liever direct een uitslag?", "<p>Met de <a href='website-check.html'>gratis website-check</a> vul je je webadres in en zie je binnen een halve minuut hoe je homepage scoort op snelheid, mobiel, Google, contact en veiligheid, met de punten die je bezoekers of vindbaarheid kosten. Wil je zien hoe het er opgelost uitziet, dan maken we binnen 48 uur gratis een concept van je nieuwe homepage. Bekijk ook <a href='website-laten-maken.html'>website laten maken</a> en <a href='website-snelheid-core-web-vitals.html'>website-snelheid en Core Web Vitals</a>.</p>"),
 ],
 "faq": [
  ("Wat is een goede laadtijd voor een website?", "Google noemt een Largest Contentful Paint van 2,5 seconden of sneller als goed. Dat is het moment waarop het grootste element van de pagina in beeld staat. Daarnaast moet de pagina binnen 200 milliseconden reageren op een tik of klik en mag de indeling nauwelijks verspringen."),
  ("Is een website-check hetzelfde als een SEO-audit?", "Nee. Een website-check is een snelle eerste meting van de basis, meestal van je homepage. Een volledige audit kijkt naar alle pagina's, zoekwoorden, concurrentie en links. De check laat wel snel zien of er grote problemen zijn die je bezoekers of vindbaarheid kosten."),
  ("Wat kost het om de punten uit de check op te lossen?", "Dat hangt af van de oorzaak. Een ontbrekende titel of omschrijving is snel aangepast; een trage site op zware hosting vraagt soms om een nieuwe opbouw. Bij Collens Group begint een nieuwe one-page website bij €795 excl. btw, en je krijgt eerst een gratis concept en een vaste prijs."),
 ],
 "bronnen": [
  ("web.dev (Google): Web Vitals", "https://web.dev/articles/vitals"),
  ("Google Search Central: Mobile-first indexing", "https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing"),
  ("Google Search Central: Titellinks in zoekresultaten", "https://developers.google.com/search/docs/appearance/title-link"),
  ("Google Search Central: Fragmenten en meta descriptions", "https://developers.google.com/search/docs/appearance/snippet"),
 ],
 "rel": [("website-check.html", "Gratis website-check"), ("website-laten-maken.html", "Website laten maken"), ("website-snelheid-core-web-vitals.html", "Website-snelheid en Core Web Vitals"), ("wat-kost-een-website.html", "Wat kost een website?")],
})

KRANT_SLUGS = {a["slug"] + ".html" for a in ARTIKELEN}


def _id(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def _woorden(a):
    t = " ".join([a["lead"]] + [h for _, h in a["secties"]] + [x for q in a["faq"] for x in q])
    return len(re.sub(r"<[^>]+>", " ", t).split())


def bouw(page, e, faq_html, faq_ld, base_url):
    pages, items = [], []
    MND = ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"]
    for a in ARTIKELEN:
        dt = a.get("datum", DATUM); y, m, d = map(int, dt.split("-")); datum_nl = f"{d} {MND[m-1]} {y}"
        min_ = max(3, round(_woorden(a) / 220))
        toc = "".join(f"<li><a href='#{_id(h)}'>{e(h)}</a></li>" for h, _ in a["secties"])
        body = "".join(f'<h2 id="{_id(h)}">{e(h)}</h2>{html}' for h, html in a["secties"])
        bronnen = "".join(f"<li>{bron(n, u)}</li>" for n, u in a["bronnen"])
        rel = " · ".join(f"<a href='{h}'>{e(t)}</a>" for h, t in a["rel"])
        hero, hero_alt = a["hero"]
        html = f"""<article class="tekst breed kr-artikel"><p class="kr-rubriek"><a href="artikelen.html">Collens Newspaper</a> · Gids voor ondernemers</p>
<h1>{e(a["h1"])}</h1>
<p class="kr-byline">Door <strong>{AUTEUR}</strong> · <time datetime="{dt}">{datum_nl}</time> · {min_} minuten lezen</p>
<p class="lead2">{e(a["lead"])}</p>
<figure class='kr-fig kr-hero'><img src='img/krant/{hero}.jpg' alt='{e(hero_alt)}' width='1200' height='675' fetchpriority='high' decoding='async'></figure>
<nav class="kr-toc" aria-label="Inhoud"><strong>In dit artikel</strong><ol>{toc}<li><a href='#veelgestelde-vragen'>Veelgestelde vragen</a></li><li><a href='#bronnen'>Bronnen</a></li></ol></nav>
{body}
<h2 id="veelgestelde-vragen">Veelgestelde vragen</h2>{faq_html(a["faq"])}
<h2 id="bronnen">Bronnen</h2><ul class="kr-bronnen">{bronnen}</ul>
<div class="kr-auteur"><strong>Over de auteur</strong><p>Jeffrey Collens is oprichter van Collens Group. Hij bouwt websites, webshops, apps en AI-toepassingen voor ondernemers, en eigen projecten zoals de reisapp LubbyC. In de Collens Newspaper schrijft hij praktische gidsen, zonder verkooppraat.</p></div>
<p class="bron" style="margin-top:22px">Lees ook: {rel}</p></article>"""
        ld = {"@type": "Article", "headline": a["h1"], "description": a["desc"], "inLanguage": "nl",
              "image": f"{base_url}/img/krant/{hero}.jpg", "datePublished": dt, "dateModified": dt,
              "author": {"@type": "Person", "name": AUTEUR}, "publisher": {"@id": "#org"},
              "mainEntityOfPage": f"{base_url}/{a['slug']}"}
        pages.append(page(f"{a['slug']}.html", a["seo"], a["desc"], html,
                          crumbs=[("Home", "index.html"), ("Collens Newspaper", "artikelen.html"), (a["titel"].split(":")[0], f"{a['slug']}.html")],
                          extra_ld=[ld, faq_ld(a["faq"])]))
        items.append((f"{a['slug']}.html", a["titel"], a["desc"]))
    return pages, items
