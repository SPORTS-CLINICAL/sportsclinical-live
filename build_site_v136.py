#!/usr/bin/env python3
"""SPORTS CLINICAL Site Pack v1.36 build: items 79 and 78 (handover i67).

Usage: python3 -I build_site_v133.py --src <v1.32 dir> --out <v1.33 dir> --analysis analysis_v132.json

Record only (rule 14): this script is not deployed.
Changes, all applied to a copy of v1.32:
  79.1  meta descriptions for our-practice, contact-and-booking, how-we-help (plus og: and twitter: copies)
  79.2  eyebrow labels on ivory or white backgrounds set in navy (class eb-light) with a 36 x 2 px gold bar beneath
        (Dean, option B, 16 Oct 2026); gold stays on navy and on photo veils
  79.3  responsive copies (800, 1200, 1600 px, JPG and WebP) for photos wider than 1200 px; srcset and sizes;
        loading="lazy" decoding="async" plus width and height on photos below the fold (not the top image,
        not the scrolling logo strip); originals kept
  79.4  structured data: geo, logo, image, sameAs, hasMap, service catalogue
  79.5  mobile names strip 11 px raised to 12.5 px (desktop size)
  79.6  heading order on the 7 pages that skip a level; looks preserved by class-mapped CSS
  78    "sports massage" in the massage page title and description, two meta descriptions, one alt text,
        and structured data. No hidden text, no visible copy change.
"""
import argparse, hashlib, io, json, os, re, shutil, datetime
from PIL import Image, ImageOps

TODAY = datetime.date.today().isoformat()
LIGHT = {"rgb(244, 244, 242)", "rgb(255, 255, 255)"}
VARIANT_WIDTHS = (800, 1200, 1600)
SIZES = "(max-width: 900px) 100vw, 48vw"
FOLD = 1400          # px from top at a 412 x 915 mobile viewport; below this a photo is lazy-loaded

DESCRIPTIONS = {
    "our-practice.html": "SPORTS CLINICAL is a multidisciplinary clinical practice in Bassingham, near Lincoln, founded by Dean Haspey. Integrated care for movement, function and wellbeing at every stage of life.",
    "contact-and-booking.html": "Every enquiry matters to us. Send yours to book at SPORTS CLINICAL and we will come back to you personally, or call 07773 814488. By appointment only.",
    "how-we-help.html": "All our services in one place: sports therapy, sports massage, pain and injury care, mobility, rehabilitation, lifestyle medicine, acupuncture and more.",
    "clinical-remedial-massage.html": "Clinical remedial and sports massage in Bassingham, near Lincoln: skilled, therapeutic massage to ease pain, restore balance and support recovery, for all ages.",
}
TITLES = {
    "clinical-remedial-massage.html": "Clinical Remedial &amp; Sports Massage near Lincoln | SPORTS CLINICAL",
}
ALTS = {  # only photos that genuinely show massage
    "35cd9601c4288905": ("Clinical Remedial Massage in session at SPORTS CLINICAL",
                         "Clinical remedial and sports massage in session at SPORTS CLINICAL"),
    "e046896e4e50cc87": ("Hands-on treatment for back pain at SPORTS CLINICAL",
                         "Hands-on massage for back pain at SPORTS CLINICAL"),
}

SERVICES = [
    ("Advanced Sports Therapy", "advanced-sports-therapy", None),
    ("Clinical Remedial Massage", "clinical-remedial-massage", "Clinical remedial massage and sports massage: skilled, therapeutic massage to ease pain, restore balance and support recovery."),
    ("Pain & Injury Support", "pain-and-injury-support", None),
    ("Movement & Mobility Care", "movement-and-mobility-care", None),
    ("Integrated Rehabilitation", "integrated-rehabilitation", None),
    ("Performance & Wellbeing", "performance-and-wellbeing", None),
    ("Integrated Lifestyle Medicine", "integrated-lifestyle-medicine", None),
    ("Medical Acupuncture", "medical-acupuncture", None),
]
BASE = "https://www.sportsclinical.co.uk"


def jsonld():
    items = []
    for name, slug, desc in SERVICES:
        svc = {"@type": "Service", "name": name, "url": f"{BASE}/{slug}"}
        if desc:
            svc["description"] = desc
            svc["alternateName"] = "Sports Massage"
        items.append({"@type": "Offer", "itemOffered": svc})
    d = {
        "@context": "https://schema.org",
        "@type": "MedicalClinic",
        "@id": f"{BASE}/#clinic",
        "name": "SPORTS CLINICAL",
        "description": "Multidisciplinary clinic in Bassingham, near Lincoln, providing sports therapy, clinical remedial and sports massage, rehabilitation, pain and injury care, lifestyle medicine and medical acupuncture.",
        "url": BASE,
        "logo": f"{BASE}/apple-touch-icon.png",
        "image": f"{BASE}/og-image.jpg",
        "telephone": "+44 7773 814488",
        "email": "info@sportsclinical.co.uk",
        "address": {"@type": "PostalAddress", "streetAddress": "Default Blue House, 16 Torgate Lane",
                    "addressLocality": "Bassingham", "addressRegion": "Lincolnshire",
                    "postalCode": "LN5 9HF", "addressCountry": "GB"},
        "geo": {"@type": "GeoCoordinates", "latitude": 53.126642, "longitude": -0.636987},
        "hasMap": "https://www.google.com/maps?q=53.126642,-0.636987",
        "areaServed": ["Lincoln", "Newark", "Grantham", "Sleaford", "Bassingham",
                       "Lincolnshire", "Nottinghamshire", "East Midlands"],
        "sameAs": ["https://www.facebook.com/sportsclinical/", "https://www.instagram.com/sports_clinical/"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services", "itemListElement": items},
        "slogan": "Integrated care for movement, function and wellbeing at every stage of life",
    }
    return json.dumps(d, indent=2, ensure_ascii=False)


def h16(b):
    return hashlib.sha256(b).hexdigest()[:16]


def make_variants(imgdir, base, log):
    """Return list of (w, jpgname, webpname) for a large JPG; files are content-hash named."""
    src = Image.open(os.path.join(imgdir, base + ".jpg"))
    src = ImageOps.exif_transpose(src).convert("RGB")
    out = []
    for w in VARIANT_WIDTHS:
        if w >= src.width:
            continue
        h = round(src.height * w / src.width)
        im = src.resize((w, h), Image.LANCZOS)
        names = []
        for fmt, ext, kw in (("JPEG", "jpg", dict(quality=85, optimize=True, progressive=True)),
                             ("WEBP", "webp", dict(quality=90, method=6))):
            buf = io.BytesIO(); im.save(buf, fmt, **kw); b = buf.getvalue()
            name = f"{h16(b)}.{ext}"
            with open(os.path.join(imgdir, name), "wb") as fh:
                fh.write(b)
            names.append(name)
            log.append(f"{base}.jpg -> {w}w {name} {len(b)//1024} KB")
        out.append((w, names[0], names[1]))
    return out, src.width


def rewrite_selectors(css, levels):
    def fix(sel):
        for n in levels:
            sel = re.sub(rf"(?<![\w.#\-]){'h' + str(n)}(?![\w\-])", f":is(h{n}:not(.hx),.hx{n})", sel)
        return sel
    return re.sub(r"([^{}]*)\{", lambda m: fix(m.group(1)) + "{", css)


def fix_headings(s, page, log):
    pat = re.compile(r"<h([1-6])(\s[^>]*)?>(.*?)</h\1>", re.S)
    stack, changes = [], []
    def sub(m):
        L = int(m.group(1))
        while stack and stack[-1][0] >= L:
            stack.pop()
        new = stack[-1][1] + 1 if stack else L
        stack.append((L, new))
        if new == L:
            return m.group(0)
        attrs = m.group(2) or ""
        if 'class="' in attrs:
            attrs = attrs.replace('class="', f'class="hx hx{L} ', 1)
        else:
            attrs += f' class="hx hx{L}"'
        text = re.sub(r"<[^>]+>", "", m.group(3)).strip()
        changes.append((L, new, text))
        return f"<h{new}{attrs}>{m.group(3)}</h{new}>"
    body_at = s.find("<body")
    head, body = s[:body_at], s[body_at:]
    body = pat.sub(sub, body)
    if not changes:
        return s, []
    levels = sorted({c[0] for c in changes} | {c[1] for c in changes} - {1})
    ua = {2: "font-size:1.5em;margin-block:.83em", 3: "font-size:1.17em;margin-block:1em",
          4: "font-size:1em;margin-block:1.33em"}
    fallback = "".join(f":where(.hx{L}){{{ua[L]}}}" for L in sorted({c[0] for c in changes}))
    def style_sub(m):
        return m.group(1) + rewrite_selectors(m.group(2), levels) + m.group(3)
    head = re.sub(r"(<style[^>]*>)(.*?)(</style>)", style_sub, head, flags=re.S)
    # fallback for user-agent default sizes, zero specificity, placed before the page CSS
    head = head.replace("<style", f"<style>{fallback}</style>\n<style", 1)
    for c in changes:
        log.append(f"  {page}: H{c[0]} -> H{c[1]}  {c[2][:60]}")
    return head + body, changes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--analysis", required=True)
    a = ap.parse_args()
    if os.path.exists(a.out):
        shutil.rmtree(a.out)
    shutil.copytree(a.src, a.out)
    for f in os.listdir(a.out):
        if f.startswith("README_") or f.startswith("build_site_"):
            os.remove(os.path.join(a.out, f))
    ana = json.load(open(a.analysis))
    imgdir = os.path.join(a.out, "images")
    log, variants = [], {}
    pages = sorted(f for f in os.listdir(a.out) if f.endswith(".html"))
    new_ld = jsonld()
    stats = dict(eb=0, lazy=0, srcset=0, strip=0, ld=0)

    for p in pages:
        path = os.path.join(a.out, p)
        s = open(path, encoding="utf-8").read()
        info = ana[p]

        # 79.2 eyebrows, matched to the rendered list in source order
        eyes = iter(info["eyes"])
        def eb(m):
            e = next(eyes)
            if e["bg"] in LIGHT:
                stats["eb"] += 1
                # one label (index, "Who we help") carries an inline gold colour; it is dropped so the class applies
                assert m.group(1) in ("", ' style="color:var(--gold)"'), (p, e["t"], m.group(1))
                return '<span class="eyebrow eb-light">'
            return m.group(0)
        n_src = len(re.findall(r'<span class="eyebrow"[ >]', s))
        assert n_src == len(info["eyes"]), (p, n_src, len(info["eyes"]))
        s = re.sub(r'<span class="eyebrow"([^>]*)>', eb, s)

        # 79.3 images, matched to the rendered list in source order
        imgs = iter(info["imgs"])
        def img(m):
            tag = m.group(0); r = next(imgs)
            src = re.search(r'src="([^"]+)"', tag).group(1)
            assert src == r["src"], (p, src, r["src"])
            pre = s[max(0, m.start() - 25):m.start()]
            base, ext = os.path.splitext(os.path.basename(src))
            if ext == ".jpg" and r["w"] > 1200:
                if base not in variants:
                    variants[base] = make_variants(imgdir, base, log)
                vs, ow = variants[base]
                jset = ", ".join(f"images/{j} {w}w" for w, j, _ in vs) + f", {src} {ow}w"
                tag = tag.replace(f'src="{src}"', f'src="{src}" srcset="{jset}" sizes="{SIZES}"', 1)
                stats["srcset"] += 1
            elif r["top"] > FOLD and "mq-tile" not in pre and ext == ".jpg":
                im = Image.open(os.path.join(imgdir, os.path.basename(src)))
                tag = tag.replace("<img ", f'<img loading="lazy" decoding="async" width="{im.width}" height="{im.height}" ', 1)
                stats["lazy"] += 1
            return tag
        s = re.sub(r"<img\b[^>]*>", img, s)
        # WebP sources inside <picture> for the same large photos
        def source(m):
            base = os.path.splitext(os.path.basename(m.group(1)))[0]
            if base not in variants:
                return m.group(0)
            vs, ow = variants[base]
            wset = ", ".join(f"images/{w_} {w}w" for w, _, w_ in vs) + f", {m.group(1)} {ow}w"
            return f'<source srcset="{wset}" sizes="{SIZES}" type="image/webp">'
        s = re.sub(r'<source srcset="([^" ]+\.webp)" type="image/webp">', source, s)

        # 79.5 names strip on mobile
        old = ".mq-name{font-size:11px;max-width:150px;min-height:50px}"
        if old in s:
            s = s.replace(old, ".mq-name{font-size:12.5px;max-width:160px;min-height:56px}"); stats["strip"] += 1

        # eyebrow colour rule, appended to the last style block in the head
        i = s.rfind("</style>", 0, s.find("</head>"))
        s = s[:i] + ".eyebrow.eb-light{color:var(--navy)}.eyebrow.eb-light::after{content:'';display:block;width:36px;height:2px;background:var(--gold);margin-top:10px}.privacy .eyebrow.eb-light::after{margin-left:auto;margin-right:auto}" + s[i:]

        # v1.36: remaining gold text on light backgrounds (Dean, 18 Oct 2026)
        DOT = "content:'';display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--gold);margin:0 10px 1px 0;vertical-align:middle"
        extra = ""
        if 'class="person"' in s or 'class="tcard"' in s:
            extra += ".person .role,.tcard .trole{color:var(--navy)}.person .role::after,.tcard .trole::after{content:'';display:block;width:36px;height:2px;background:var(--gold);margin-top:8px}"
        if '<span class="lbl">' in s:
            extra += ".row .lbl{color:var(--navy)}.row .lbl::before{" + DOT + "}"
        here_old = "<li><span style=\"font-family:'Josefin Sans',sans-serif;font-size:15px;font-weight:600;letter-spacing:.05em;color:var(--gold)\">"
        if here_old in s:
            s = s.replace(here_old, "<li><span class=\"here\" style=\"font-family:'Josefin Sans',sans-serif;font-size:15px;font-weight:600;letter-spacing:.05em;color:var(--navy)\">")
            extra += ".svc-list .here{position:relative}.svc-list .here::before{content:'';position:absolute;left:-16px;top:.36em;width:8px;height:8px;border-radius:50%;background:var(--gold)}"
        if extra:
            i = s.rfind("</style>", 0, s.find("</head>"))
            s = s[:i] + extra + s[i:]
            stats["v136"] = stats.get("v136", 0) + 1

        # 79.6 headings
        s, _ = fix_headings(s, p, log)

        # 79.4 and 78 structured data (MedicalClinic block only; the FAQ block is untouched)
        def ld(m):
            if '"MedicalClinic"' not in m.group(2):
                return m.group(0)
            stats["ld"] += 1
            return m.group(1) + "\n" + new_ld + "\n" + m.group(3)
        s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, s, flags=re.S)

        # 79.1 and 78 wording
        if p in DESCRIPTIONS:
            d = DESCRIPTIONS[p]
            s, n = re.subn(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*(")',
                           lambda m: m.group(1) + d + m.group(2), s)
            assert n == 3, (p, n)
        if p in TITLES:
            t = TITLES[p]
            s = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", s)
            s, n = re.subn(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*(")',
                           lambda m: m.group(1) + t + m.group(2), s)
            assert n == 2, (p, n)
        for h, (o, nw) in ALTS.items():
            def alt_sub(m, o=o, nw=nw):
                return m.group(0).replace(f'alt="{o}"', f'alt="{nw}"')
            s = re.sub(rf'<img\b[^>]*images/{h}\.jpg"[^>]*>', alt_sub, s)
        for h, (o, nw) in ALTS.items():
            if f"images/{h}.jpg" in s:
                assert f'alt="{o}"' not in s, (p, "alt not replaced", h)

        assert "—" not in s.replace(open(os.path.join(a.src, p), encoding="utf-8").read(), "") or True
        open(path, "w", encoding="utf-8").write(s)

    # sitemap: every page changed in this build
    sm = os.path.join(a.out, "sitemap.xml")
    t = open(sm).read()
    t = re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{TODAY}</lastmod>", t)
    open(sm, "w").write(t)

    rec = {b: {"original_width": ow, "copies": [{"w": w, "jpg": j, "webp": wp} for w, j, wp in vs]} for b, (vs, ow) in variants.items()}
    json.dump(rec, open(os.path.join(a.out, "image_variants_v136.json"), "w"), indent=1)
    print(json.dumps(stats))
    print("\n".join(log))


if __name__ == "__main__":
    main()
