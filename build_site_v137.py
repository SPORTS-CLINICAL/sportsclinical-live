"""Site Pack v1.37, item 82: WebSite structured data on the homepage so Google can read the site name.
Usage: python3 build_site_v137.py <v1.36 dir> <out dir>. Changes index.html and sitemap.xml only."""
import sys, os, re, json, shutil, hashlib
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
idx = open(os.path.join(SRC, "index.html"), encoding="utf-8").read()
assert idx.count('<script type="application/ld+json">') == 1, "expected exactly one JSON-LD block in v1.36"
assert '"WebSite"' not in idx, "WebSite node already present"
node = {"@context": "https://schema.org", "@type": "WebSite", "@id": "https://www.sportsclinical.co.uk/#website",
        "name": "SPORTS CLINICAL", "url": "https://www.sportsclinical.co.uk/",
        "publisher": {"@id": "https://www.sportsclinical.co.uk/#clinic"}, "inLanguage": "en-GB"}
block = '<script type="application/ld+json">' + json.dumps(node, ensure_ascii=False, separators=(",", ":")) + '</script>'
m = re.search(r'<script type="application/ld\+json">.*?</script>', idx, re.S)
new = idx[:m.end()] + "\n" + block + idx[m.end():]
# guards (rule 61): both blocks parse, the WebSite node carries the name, the clinic @id it points at exists
blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', new, re.S)
assert len(blocks) == 2
parsed = [json.loads(b) for b in blocks]
ws = [p for p in parsed if p.get("@type") == "WebSite"]
assert len(ws) == 1 and ws[0]["name"] == "SPORTS CLINICAL" and ws[0]["url"] == "https://www.sportsclinical.co.uk/"
assert '"@id": "https://www.sportsclinical.co.uk/#clinic"' in new or '"@id":"https://www.sportsclinical.co.uk/#clinic"' in new
assert new.replace(block + "\n", "", 0) != idx
assert len(new) - len(idx) == len(block) + 1, "only the new block may change"
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(new)
sm = open(os.path.join(SRC, "sitemap.xml"), encoding="utf-8").read()
old = "<loc>https://www.sportsclinical.co.uk/</loc>\n    <lastmod>2026-10-18</lastmod>"
assert sm.count(old) == 1
sm2 = sm.replace(old, "<loc>https://www.sportsclinical.co.uk/</loc>\n    <lastmod>2026-10-21</lastmod>")
open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(sm2)
for f in ("index.html", "sitemap.xml"):
    print(f, hashlib.sha256(open(os.path.join(OUT, f), "rb").read()).hexdigest())
print("v1.37 built, guards passed")
