# Staande Pinterest-pins (1000x1500, LubbyC-stijl)

Sjabloon `pin.html` met URL-parameters: `lab` (klein label), `t` (titel), `s` (ondertitel), `cta` (bijv. "Speel gratis →" of "Gratis reistip →"), en óf `img` (pad naar een echt beeld, bijv. schermbeeld van een spel), óf `svg` (URL-gecodeerd lijnicoon in goud #c9a24a).

Spel-schermbeeld maken: open `src/games/<spel>.html?lang=nl&ads=0` in Playwright (viewport 360x640, deviceScaleFactor 3), klik "Pak 20 munten" weg als die verschijnt, screenshot het menu.

Renderen: Playwright, viewport 1000x1500, `pin.html?...`, screenshot → JPEG (q88) in `src/img/pins/pin-<onderwerp>-<jjjjmmdd>.jpg`. Na push naar main staat het beeld op https://collensgroup.com/img/pins/... (gebruik die URL als media in Metricool).
