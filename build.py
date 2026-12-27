"""Baut aus einer Wochen-JSON die Seite, die Bring! importiert.
Aufruf: python3 build.py woche-JJJJ-MM-TT.json ausgabe.html"""
import html, json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
r = {"@context": "https://schema.org", "@type": "Recipe", "name": d["name"],
     "author": {"@type": "Person", "name": "Wochenplaner"}, "recipeYield": "1",
     "recipeIngredient": d["zutaten"]}
ld = json.dumps(r, ensure_ascii=False, indent=1).replace("<", "\\u003c")
li = "\n".join(f"<li>{html.escape(z)}</li>" for z in d["zutaten"])
n = html.escape(d["name"])
open(sys.argv[2], "w", encoding="utf-8").write(f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<title>{n}</title>
<script type="application/ld+json">
{ld}
</script></head><body><h1>{n}</h1><ul>
{li}
</ul></body></html>
""")
print(len(d["zutaten"]), "Zutaten")
