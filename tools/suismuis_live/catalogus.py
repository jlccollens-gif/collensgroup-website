"""Maakt de prijslijst die de betaalserver (Supabase-functie 'suismuis') gebruikt.
Bron: scouting.js (producten) en de WEG-lijst in suismuis.js. De server rekent ALTIJD met deze prijzen, nooit met wat de browser stuurt."""
import json, os, re

def maak(map_assets):
    s = open(os.path.join(map_assets, "scouting.js"), encoding="utf-8").read()
    d = json.loads(s[s.index("["):s.rindex("]") + 1])
    js = open(os.path.join(map_assets, "suismuis.js"), encoding="utf-8").read()
    m = re.search(r"var WEG = \[([0-9,\s]*)\]", js)
    weg = {int(x) for x in m.group(1).split(",") if x.strip()} if m else set()
    k = re.search(r"var GRATIS = ([0-9.]+), VERZEND = ([0-9.]+), CADEAU = ([0-9.]+);", js)
    cat = {}
    for p in d:
        if p.get("nr") in weg:
            continue
        cat[p["id"]] = {"n": p["n"], "p": round(float(p["p"]), 2), "nr": p.get("nr"),
                        "maten": [m + " cm" for m in p.get("maten", [])],
                        "var": [v["n"] for v in p.get("var", [])], "lt": p.get("lt", "")}
        # per-maat prijzen (klant rekent direct af per maat); server leest matenp[mi]
        if isinstance(p.get("matenp"), list):
            cat[p["id"]]["matenp"] = [None if v is None else round(float(v), 2) for v in p["matenp"]]
    uit = {"versie": 1, "gratis": float(k.group(1)), "verzend": float(k.group(2)), "cadeau": float(k.group(3)), "producten": cat}
    with open(os.path.join(map_assets, "catalogus.json"), "w", encoding="utf-8") as f:
        json.dump(uit, f, ensure_ascii=False, separators=(",", ":"))
    # SEO-gegevens voor de server (functions/_middleware.js): titel, omschrijving, foto en schema per product
    t = re.search(r"var TAX = (\[.*?\]);\n", js, re.S)
    tax = json.loads(t.group(1)) if t else []
    cn = {x[0]: x[1] for x in tax}; sn = {s[0]: s[1] for x in tax for s in x[2]}
    vol = {}
    seo = {}
    for p in d:
        if p.get("nr") in weg:
            continue
        vol[p["c"]] = 1
        if p.get("s"): vol[p["s"]] = 1
        img = (p.get("u") or ["img/" + p.get("img", "") + ".jpg"])[0]
        seo[p["id"]] = {"n": p["n"], "p": round(float(p["p"]), 2), "t": p.get("t", ""), "m": p.get("m", ""), "img": img,
                        "c": p["c"], "cn": cn.get(p["c"], ""), "s": p.get("s", ""), "sn": sn.get(p.get("s", ""), ""),
                        "ma": len(p.get("maten", [])) > 1}
    cats = [[x[0], x[1], [s for s in x[2] if vol.get(s[0])]] for x in tax if vol.get(x[0])]
    with open(os.path.join(map_assets, "seo.json"), "w", encoding="utf-8") as f:
        json.dump({"producten": seo, "cats": cats}, f, ensure_ascii=False, separators=(",", ":"))
    return len(cat)

if __name__ == "__main__":
    import sys
    print(maak(sys.argv[1]))
