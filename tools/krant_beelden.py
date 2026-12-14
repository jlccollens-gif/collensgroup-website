"""Eigen infographics voor de Collens Newspaper-artikelen.
Schrijft per beeld een HTML-bestand naar /tmp/krantbeeld/ ; tools/krant_beelden.js maakt er JPG's van
(1200x675) in src/img/krant/. Geen stockbeelden; alleen huisstijl, tekst en vormen."""
import os

N, G, B, T, L, Z, R, O = "#14213D", "#F2B705", "#2457D6", "#0E7C86", "#F3F6FA", "#C9D3E1", "#D64545", "#E8912D"
CSS = f"""*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:675px;font-family:Inter,system-ui,sans-serif;background:{L};color:{N};overflow:hidden;position:relative}}
.k{{position:absolute;left:64px;top:56px;font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:{T};font-weight:700}}
h1{{position:absolute;left:64px;top:92px;width:560px;font-size:50px;line-height:1.08;font-weight:800;letter-spacing:-.02em}}
.sub{{position:absolute;left:64px;font-size:21px;line-height:1.45;color:#3D4A66;width:540px}}
.merk{{position:absolute;left:64px;bottom:44px;font-size:15px;color:#5A6782;font-weight:600}}
.merk b{{color:{N}}}
.kaart{{background:#fff;border-radius:22px;box-shadow:0 24px 60px rgba(14,24,48,.14)}}
.vink{{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:{T};color:#fff;font-size:17px;font-weight:800;flex:none}}
.kruis{{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:{R};color:#fff;font-size:17px;font-weight:800;flex:none}}
"""
MERK = '<div class="merk"><b>Collens Newspaper</b> · collensgroup.com</div>'


def pagina(inhoud):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{inhoud}{MERK}</body></html>'


def lijst(items, top, left=660, breed=470, ico="vink"):
    rijen = "".join(f'<div style="display:flex;gap:16px;align-items:center;padding:15px 0;border-top:{"0" if i == 0 else "1px solid #E6EBF2"}"><span class="{ico}">{"✓" if ico == "vink" else "✕"}</span><span style="font-size:21px;font-weight:600">{t}</span></div>' for i, t in enumerate(items))
    return f'<div class="kaart" style="position:absolute;left:{left}px;top:{top}px;width:{breed}px;padding:20px 32px">{rijen}</div>'


B_ = {}

# ---------- 1. Regels voor je website ----------
B_["regels-hero"] = pagina(f'''<div class="k">Gids · Wet en regels</div><h1>Wat moet er in 2027 op je website staan?</h1>
<div class="sub" style="top:330px">De vaste gegevens, privacy, cookies, toegankelijkheid en de nieuwe herroepingsknop, op één rij.</div>
{lijst(["Bedrijfsgegevens + KVK-nummer", "Btw-identificatienummer", "Privacyverklaring", "Eerlijke cookiemelding", "Herroepingsknop (webshop)", "Toegankelijk voor iedereen"], 70)}''')

stap = lambda x, jaar, kop, tekst, kleur: f'''<div style="position:absolute;left:{x}px;top:250px;width:240px">
<div style="width:26px;height:26px;border-radius:50%;background:{kleur};border:6px solid #fff;box-shadow:0 0 0 2px {kleur};margin:0 0 26px 0"></div>
<div style="font-size:16px;font-weight:700;color:{kleur};letter-spacing:.04em">{jaar}</div>
<div style="font-size:25px;font-weight:800;margin:6px 0 10px;line-height:1.15">{kop}</div>
<div style="font-size:17px;line-height:1.45;color:#3D4A66">{tekst}</div></div>'''
B_["regels-tijdlijn"] = pagina(f'''<div class="k">Tijdlijn</div><h1 style="width:1000px;font-size:42px">De regels die je website raken</h1>
<div style="position:absolute;left:76px;right:76px;top:262px;height:4px;background:{Z};border-radius:2px"></div>
{stap(64, "MEI 2018", "AVG", "Privacyverklaring en toestemming voor volgcookies.", B)}
{stap(338, "28 JUNI 2025", "Toegankelijkheid", "Webshops moeten bruikbaar zijn voor mensen met een beperking (micro-ondernemingen uitgezonderd).", T)}
{stap(612, "19 JUNI 2026", "Herroepingsknop", "Online kopen ongedaan maken moet net zo makkelijk zijn als bestellen.", O)}
{stap(886, "2 AUG 2026", "AI Act, art. 50", "Een chatbot moet melden dat je met AI praat.", R)}''')

label = lambda x, y, t: f'<div style="position:absolute;left:{x}px;top:{y}px;background:{G};color:{N};font-weight:700;font-size:16px;padding:7px 13px;border-radius:9px">{t}</div>'
B_["regels-footer"] = pagina(f'''<div class="k">Voorbeeld</div><h1 style="width:1060px;font-size:42px">Zo zet je de verplichte gegevens in je footer</h1>
<div class="kaart" style="position:absolute;left:64px;right:64px;top:220px;height:240px;background:{N};color:#D7DFEC;padding:44px 48px;display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:40px;font-size:19px;line-height:1.8">
<div><div style="color:#fff;font-weight:800;font-size:23px;margin-bottom:8px">Bakkerij Voorbeeld B.V.</div>Dorpsstraat 1, 1234 AB Voorbeeld<br>info@voorbeeld.nl · 030 123 45 67</div>
<div><div style="color:#fff;font-weight:700;margin-bottom:8px">Bedrijf</div>KVK 12345678<br>Btw-id NL001234567B01</div>
<div><div style="color:#fff;font-weight:700;margin-bottom:8px">Juridisch</div>Privacyverklaring<br>Algemene voorwaarden<br><span style="color:{G};font-weight:700">Bestelling herroepen</span></div></div>
{label(96, 480, "Naam, adres, e-mail en telefoon")}{label(512, 480, "KVK-nummer en btw-id")}{label(850, 480, "Op elke pagina vindbaar")}''')

# ---------- 2. Google-bedrijfsprofiel ----------
B_["profiel-hero"] = pagina(f'''<div class="k">Gids · Lokaal gevonden worden</div><h1>Je Google-bedrijfsprofiel: de gratis etalage</h1>
<div class="sub" style="top:330px">Wie 'bij mij in de buurt' zoekt, ziet eerst de kaart. Zo kom jij daarop.</div>
<div class="kaart" style="position:absolute;left:680px;top:70px;width:440px;height:470px;overflow:hidden">
<div style="height:220px;background:linear-gradient(135deg,#DDE7F3 0 25%,#E8EEF6 25% 50%,#DDE7F3 50% 75%,#E8EEF6 75%);background-size:60px 60px;position:relative">
<div style="position:absolute;left:0;right:0;top:120px;height:16px;background:#fff"></div><div style="position:absolute;top:0;bottom:0;left:250px;width:14px;background:#fff"></div>
<div style="position:absolute;left:190px;top:64px;width:56px;height:56px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:{R};box-shadow:0 8px 18px rgba(0,0,0,.25)"></div></div>
<div style="padding:24px 28px"><div style="font-size:26px;font-weight:800">Jouw bedrijf</div>
<div style="color:#5A6782;font-size:17px;margin:6px 0 16px">Categorie · Open tot 17:00</div>
<div style="display:flex;gap:10px">{"".join(f'<span style="border:1px solid {Z};border-radius:20px;padding:8px 14px;font-size:15px;font-weight:600;color:{B}">{t}</span>' for t in ["Route", "Bellen", "Website", "Reviews"])}</div></div></div>''')

cirkel = lambda x, kleur, kop, sub, tekst: f'''<div style="position:absolute;left:{x}px;top:205px;width:330px;text-align:center">
<div style="width:200px;height:200px;border-radius:50%;background:{kleur};margin:0 auto 22px;display:grid;place-items:center;color:#fff;font-size:27px;font-weight:800">{kop}</div>
<div style="font-size:18px;font-weight:700;color:{kleur};margin-bottom:8px">{sub}</div><div style="font-size:18px;line-height:1.5;color:#3D4A66">{tekst}</div></div>'''
B_["profiel-factoren"] = pagina(f'''<div class="k">Hoe Google lokaal rangschikt</div><h1 style="width:1060px;font-size:42px">Drie factoren, volgens Google zelf</h1>
{cirkel(60, B, "Relevantie", "Jij hebt invloed", "Klopt je profiel met wat iemand zoekt? Categorie, diensten en omschrijving.")}
{cirkel(435, Z.replace("#C9D3E1", "#7C8AA5"), "Afstand", "Vast gegeven", "Hoe ver je zit van de zoeker. Daar verander je weinig aan.")}
{cirkel(810, T, "Bekendheid", "Bouw je op", "Reviews, vermeldingen en links op andere sites, en je eigen website.")}''')

B_["profiel-checklist"] = pagina(f'''<div class="k">Checklist</div><h1>Zo maak je je profiel compleet</h1>
<div class="sub" style="top:310px">Elk ingevuld veld maakt het voor Google makkelijker om je aan de juiste zoekopdracht te koppelen.</div>
{lijst(["Juiste hoofdcategorie", "Openingstijden, ook op feestdagen", "Eigen foto's van zaak en werk", "Diensten of producten met prijs", "Elke review beantwoorden", "Zelfde naam en adres als je site"], 70)}''')

# ---------- 3. Snelheid ----------
def balk(y, naam, goed, slecht, pos, eenheid):
    return f'''<div style="position:absolute;left:64px;top:{y}px;width:1072px">
<div style="display:flex;justify-content:space-between;font-size:20px;font-weight:700;margin-bottom:12px"><span>{naam}</span><span style="color:#5A6782;font-weight:600">{eenheid}</span></div>
<div style="display:flex;height:46px;border-radius:12px;overflow:hidden;font-size:17px;font-weight:700;color:#fff">
<div style="flex:{pos[0]};background:{T};display:flex;align-items:center;padding-left:16px">Goed · {goed}</div>
<div style="flex:{pos[1]};background:{O};display:flex;align-items:center;padding-left:16px">Matig</div>
<div style="flex:{pos[2]};background:{R};display:flex;align-items:center;padding-left:16px">Slecht · {slecht}</div></div></div>'''
B_["snelheid-hero"] = pagina(f'''<div class="k">Gids · Snelheid</div><h1>Is je website te traag? Zo meet je het</h1>
<div class="sub" style="top:330px">Drie cijfers van Google vertellen hoe snel en stabiel je site voelt voor echte bezoekers.</div>
<div class="kaart" style="position:absolute;left:760px;top:60px;width:290px;height:520px;border-radius:40px;padding:22px;border:10px solid {N}">
<div style="height:28px;width:120px;background:{N};border-radius:0 0 16px 16px;margin:-22px auto 26px"></div>
<div style="height:150px;background:{L};border-radius:14px;margin-bottom:16px"></div>
<div style="height:16px;background:{L};border-radius:8px;width:90%;margin-bottom:10px"></div><div style="height:16px;background:{L};border-radius:8px;width:70%;margin-bottom:30px"></div>
<div style="height:10px;background:{L};border-radius:5px;overflow:hidden"><div style="height:100%;width:62%;background:{G}"></div></div>
<div style="text-align:center;font-size:44px;font-weight:800;margin-top:34px">2,5 s</div><div style="text-align:center;color:#5A6782;font-size:16px">grens voor 'goed' (LCP)</div></div>''')
B_["snelheid-grenzen"] = pagina(f'''<div class="k">Core Web Vitals · grenzen van Google</div><h1 style="width:1060px;font-size:42px">Wanneer is je site snel genoeg?</h1>
{balk(200, "LCP · grootste element zichtbaar", "≤ 2,5 s", "> 4 s", (25, 15, 20), "laadsnelheid")}
{balk(320, "INP · reactie op een tik of klik", "≤ 200 ms", "> 500 ms", (20, 30, 25), "reactiesnelheid")}
{balk(440, "CLS · verspringende inhoud", "≤ 0,1", "> 0,25", (10, 15, 25), "stabiliteit")}
<div style="position:absolute;left:64px;top:560px;font-size:16px;color:#5A6782">Bron: web.dev (Google). Gemeten bij 75% van de echte bezoeken.</div>''')
B_["snelheid-bounce"] = pagina(f'''<div class="k">Waarom het telt</div><h1>Elke seconde kost bezoekers</h1>
<div class="sub" style="top:310px">Volgens onderzoek van Google stijgt de kans dat een mobiele bezoeker meteen weer vertrekt met 32% als de laadtijd van 1 naar 3 seconden gaat.</div>
<div style="position:absolute;left:700px;top:110px;width:420px;height:420px;display:flex;align-items:flex-end;gap:60px;border-bottom:3px solid {N};padding:0 40px">
<div style="flex:1;text-align:center"><div style="font-size:24px;font-weight:800;margin-bottom:10px">basis</div><div style="height:240px;background:{T};border-radius:12px 12px 0 0"></div><div style="margin-top:12px;font-size:20px;font-weight:700">1 seconde</div></div>
<div style="flex:1;text-align:center"><div style="font-size:24px;font-weight:800;margin-bottom:10px;color:{R}">+32%</div><div style="height:317px;background:{R};border-radius:12px 12px 0 0"></div><div style="margin-top:12px;font-size:20px;font-weight:700">3 seconden</div></div></div>
<div style="position:absolute;left:64px;top:560px;font-size:16px;color:#5A6782">Bron: Google/SOASTA Research, 2017 (Think with Google).</div>''')

# ---------- 4. AI-chatbot ----------
bel = lambda tekst, wie: (f'<div style="display:flex;justify-content:flex-end;margin:12px 0"><div style="background:{B};color:#fff;padding:13px 17px;border-radius:18px 18px 4px 18px;font-size:18px;max-width:300px">{tekst}</div></div>' if wie == "jij"
                          else f'<div style="display:flex;margin:12px 0"><div style="background:{L};padding:13px 17px;border-radius:18px 18px 18px 4px;font-size:18px;max-width:320px;line-height:1.4">{tekst}</div></div>')
B_["chatbot-hero"] = pagina(f'''<div class="k">Gids · AI op je website</div><h1>Een AI-chatbot op je site: wat mag wel en niet?</h1>
<div class="sub" style="top:330px">Sinds 2 augustus 2026 moet een chatbot zeggen dat hij een AI is. Zo regel je dat goed.</div>
<div class="kaart" style="position:absolute;left:690px;top:60px;width:430px;height:500px;overflow:hidden">
<div style="background:{N};color:#fff;padding:18px 24px;font-weight:700;font-size:19px">Klantenservice</div>
<div style="background:#FFF6D6;color:{N};padding:12px 24px;font-size:16px;font-weight:600;border-bottom:1px solid #F0E2A8">🤖 Je praat met een AI-assistent. Liever een mens? Typ 'medewerker'.</div>
<div style="padding:10px 22px">{bel("Wat zijn jullie openingstijden?", "jij")}{bel("We zijn open van maandag tot en met vrijdag, 9:00 tot 17:00.", "ai")}{bel("Kan ik iemand spreken?", "jij")}{bel("Natuurlijk, ik zet je door naar een collega.", "ai")}</div></div>''')
blok = lambda x, kleur, kop, tekst: f'<div class="kaart" style="position:absolute;left:{x}px;top:250px;width:250px;height:230px;padding:26px;border-top:8px solid {kleur}"><div style="font-size:24px;font-weight:800;margin-bottom:12px">{kop}</div><div style="font-size:18px;line-height:1.45;color:#3D4A66">{tekst}</div></div>'
pijl = lambda x: f'<div style="position:absolute;left:{x}px;top:345px;font-size:44px;color:{Z};font-weight:800">→</div>'
B_["chatbot-flow"] = pagina(f'''<div class="k">Zo werkt een goede chatbot</div><h1 style="width:1060px;font-size:42px">AI doet het voorwerk, een mens houdt de regie</h1>
{blok(64, B, "1. Vraag", "Een bezoeker stelt een vraag op je site.")}{pijl(330)}
{blok(380, T, "2. AI-antwoord", "Alleen uit jouw eigen informatie: prijzen, tijden, voorwaarden.")}{pijl(646)}
{blok(696, O, "3. Twijfel?", "Bij een klacht, geld of iets onbekends: doorzetten.")}{pijl(962)}
<div class="kaart" style="position:absolute;left:1010px;top:250px;width:130px;height:230px;display:grid;place-items:center;text-align:center;border-top:8px solid {N};font-size:22px;font-weight:800;padding:12px">4. Mens</div>''')
B_["chatbot-welniet"] = pagina(f'''<div class="k">Wel en niet</div><h1 style="width:1060px;font-size:42px">Spelregels voor een chatbot op je site</h1>
{lijst(["Meld meteen dat het AI is", "Antwoord uit je eigen bronnen", "Altijd door naar een mens", "Leg uit wat je met chats doet"], 200, left=64, breed=520)}
{lijst(["Doen alsof het een mens is", "Garanties of kortingen beloven", "Medisch of juridisch advies", "Gevoelige gegevens vragen"], 200, left=616, breed=520, ico="kruis")}''')

if __name__ == "__main__":
    os.makedirs("/tmp/krantbeeld", exist_ok=True)
    for naam, h in B_.items():
        open(f"/tmp/krantbeeld/{naam}.html", "w").write(h)
    print(len(B_), "beelden")
