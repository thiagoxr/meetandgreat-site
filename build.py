#!/usr/bin/env python3
"""Regenera llms.txt (portfólio e cases) e o JSON-LD ItemList de portfolio.html a partir de content/*.json.
Roda no deploy da Netlify (netlify.toml). Falhas não derrubam o deploy."""
import json, re, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://meetandgreat.co"
L = lambda p: json.load(open(p, encoding="utf-8"))

def visible(x): return not x.get("hidden")

def build():
    port = L("content/portfolio.json"); home = L("content/home.json")
    verts = []
    for v in port["verticals"]:
        cards = [c for c in v.get("cards", []) if visible(c)]
        if visible(v) and cards: verts.append((v, cards))
    # llms.txt
    out = ["## Oportunidades de patrocínio (portfólio)", ""]
    for v, cards in verts:
        out += ["### " + v["navLabel"], ""]
        for c in cards:
            loc = " (%s)" % c["location"] if c.get("location") else ""
            out.append("- **%s**%s: %s Investimento: %s. Período: %s." % (c["name"], loc, c["description"].strip(), c["value"], c["period"]))
        out.append("")
    cases = ["## Cases", ""]
    for it in [i for i in home["cases"]["items"] if visible(i)]:
        meta = ", ".join(x for x in (it.get("category"), it.get("date")) if x)
        cases.append("- **%s** (%s): %s" % (it["title"], meta, it["description"].strip()))
    cases.append("")
    t = open("llms.txt", encoding="utf-8").read()
    a = t.index("## Oportunidades de patrocínio (portfólio)"); b = t.index("## Cases"); c = t.index("## Contato")
    t = t[:a] + "\n".join(out) + "\n" + "\n".join(cases) + "\n" + t[c:]
    open("llms.txt", "w", encoding="utf-8").write(t)
    # JSON-LD ItemList
    items, n = [], 0
    for v, cards in verts:
        for c in cards:
            n += 1
            items.append({"@type": "ListItem", "position": n, "item": {"@type": "Thing", "name": c["name"], "description": c["description"].strip(), "url": "%s/portfolio#%s" % (BASE, v["slug"])}})
    p = open("portfolio.html", encoding="utf-8").read()
    def fix(m):
        j = json.loads(m.group(1))
        for node in j.get("@graph", [j]):
            if node.get("@type") == "ItemList":
                node["numberOfItems"] = n; node["itemListElement"] = items
        return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False, separators=(",", ":")) + "</script>"
    p = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, p, flags=re.S)
    open("portfolio.html", "w", encoding="utf-8").write(p)
    print("build.py ok:", n, "oportunidades")

try: build()
except Exception as e: print("build.py falhou (ignorado):", e); sys.exit(0)
