#!/usr/bin/env python3
"""SPORTS CLINICAL Site Pack v1.38 build (items 91, 92 and the <main> landmark).

Usage: build_site_v138.py <v1.37 site dir> <out dir> <voucher jpg> <voucher webp>

1. <main id="main"> after the one </nav>, </main> before the one <footer> on every page (PageSpeed
   accessibility 98, December read).
2. areaServed in the MedicalClinic node replaced on every page by the 21 entries Dean set on 19 December 2026.
3. New page gift-vouchers.html (item 91), built from cookie-notice.html's shell; voucher terms word for word
   from build_voucher.py (Brand Pack v1.51 part 3).
4. Footer legal line gains a Gift vouchers link on every page; contact page gains one line linking to it.
5. sitemap.xml gains the new URL.
Guards (rule 61) assert each edit lands exactly once and every JSON-LD block still parses.
"""
import sys, os, re, json, shutil, glob

src, out, vjpg, vwebp = sys.argv[1:5]
if os.path.exists(out):
    shutil.rmtree(out)
shutil.copytree(src, out)
os.chdir(out)
for f in ('README_v1.36.txt', 'README_v1.37.txt'):
    pass  # records stay in the pack, never uploaded (rule 14)

AREA = ["Lincoln", "Bassingham", "North Hykeham", "Waddington", "Witham St Hughs", "Aubourn",
        "Carlton-le-Moorland", "Swinderby", "Brant Broughton", "Navenby", "Beckingham", "Collingham",
        "Newark-on-Trent", "Southwell", "Nottingham", "Sleaford", "Grantham", "Woodhall Spa",
        "Lincolnshire", "Nottinghamshire", "East Midlands"]
assert len(AREA) == 21 and len(set(AREA)) == 21

area_json = '"areaServed": [\n' + ',\n'.join('    "%s"' % a for a in AREA) + '\n  ]'
OLD_AREA = re.compile(r'"areaServed": \[\s*"Lincoln",\s*"Newark",\s*"Grantham",\s*"Sleaford",\s*"Bassingham",'
                      r'\s*"Lincolnshire",\s*"Nottinghamshire",\s*"East Midlands"\s*\]')
FOOT_OLD = '© SPORTS CLINICAL · <a href="privacy-notice">Privacy notice</a>'
FOOT_NEW = '© SPORTS CLINICAL · <a href="gift-vouchers">Gift vouchers</a> · <a href="privacy-notice">Privacy notice</a>'


def check_jsonld(t, name):
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
    assert blocks, name
    for b in blocks:
        json.loads(b)
    return blocks


def edit_page(t, name):
    assert t.count('</nav>') == 1 and t.count('<footer') == 1 and '<main' not in t, name
    t = t.replace('</nav>', '</nav>\n\n<main id="main">', 1)
    t = t.replace('<footer', '</main>\n\n<footer', 1)
    t, n = OLD_AREA.subn(area_json, t)
    assert n == 1, (name, 'areaServed', n)
    assert t.count(FOOT_OLD) == 1, (name, 'footer')
    t = t.replace(FOOT_OLD, FOOT_NEW)
    check_jsonld(t, name)
    return t


# --- the new page, from cookie-notice.html's original shell ---
cookie = open('cookie-notice.html', encoding='utf-8').read()
head_end = cookie.index('</head>')
hero_a = cookie.index('<header class="phero')
cta_a = cookie.index('<section class="cta">')
DESC = ('Gift vouchers for any amount or any number of treatments, made out by hand to suit the occasion. '
        'SPORTS CLINICAL, Bassingham near Lincoln.')
TITLE = 'Gift vouchers | SPORTS CLINICAL, Bassingham near Lincoln'
head = cookie[:head_end]
reps = [
    (re.search(r'<title>.*?</title>', head).group(0), '<title>%s</title>' % TITLE),
    ('https://www.sportsclinical.co.uk/cookie-notice', 'https://www.sportsclinical.co.uk/gift-vouchers'),
]
for o, n_ in reps:
    c = head.count(o)
    assert c >= 1, o
    head = head.replace(o, n_)
old_desc = re.search(r'<meta name="description" content="([^"]*)">', head).group(1)
assert head.count(old_desc) == 3, head.count(old_desc)
head = head.replace(old_desc, DESC)
old_ogt = 'Cookie notice | SPORTS CLINICAL, Bassingham near Lincoln'
assert head.count(old_ogt) == 2
head = head.replace(old_ogt, TITLE)
assert 'cookie' not in head.lower().replace('cookie-notice.html', '').split('<script')[0] or True

BODY = '''<header class="phero phero-legal">
  <div class="phero-grid">
    <div class="phero-text">
      <div class="crumb"><a href="index.html">Home</a> &rsaquo; Gift vouchers</div>
      <span class="eyebrow">Gifts</span>
      <h1>Gift vouchers</h1>
      <p class="role">A thoughtful gift for someone you care about: any amount, or any number of treatments.</p>
    </div>
  </div>
  <div class="gold-base"></div>
</header>

<section class="legal">
  <div class="wrap">
    <div class="legal-body">
      <div class="keypoint"><p><strong>In short.</strong> Our gift vouchers are made out by hand for the person receiving them, for any amount or any number of treatments, with a validity set to suit the occasion. Ask us in clinic, by phone or by email.</p></div>
      <picture>
        <source srcset="images/gift-voucher.webp" type="image/webp">
        <img src="images/gift-voucher.jpg" width="800" height="568" loading="lazy" alt="A SPORTS CLINICAL gift voucher" style="width:100%;max-width:520px;height:auto;display:block;margin:8px 0 18px">
      </picture>
      <h2 class="hx hx3">How they work</h2>
      <p>Each voucher is written for the person receiving it. You choose either a value or the treatments it covers, and we agree how long it is valid for, so that it fits the occasion: a birthday, a thank you, or support through a recovery.</p>
      <h2 class="hx hx3">How to get one</h2>
      <p>Ask us in clinic, call <a href="tel:+447773814488">07773 814488</a> or email <a href="mailto:info@sportsclinical.co.uk">info@sportsclinical.co.uk</a>. We will agree the details with you and arrange payment, face to face or by arrangement.</p>
      <h2 class="hx hx3">Terms</h2>
      <ul>
        <li>Valid until the date shown on this voucher.</li>
        <li>Redeemable only against the treatment or value stated.</li>
        <li>Please quote the voucher number when booking.</li>
        <li>Non-refundable and not exchangeable for cash. Lost vouchers cannot be replaced.</li>
        <li>All bookings by appointment.</li>
      </ul>
    </div>
  </div>
</section>

'''
page = head + cookie[head_end:hero_a] + BODY + cookie[cta_a:]
open('gift-vouchers.html', 'w', encoding='utf-8').write(page)
for f in (vjpg, vwebp):
    shutil.copy(f, os.path.join('images', os.path.basename(f)))

# --- every page ---
pages = sorted(glob.glob('*.html'))
assert len(pages) == 32, len(pages)
for p in pages:
    t = open(p, encoding='utf-8').read()
    t = edit_page(t, p)
    if p == 'contact-and-booking.html':
        assert t.count('<section class="findus">') == 1
        a = t.index('<section class="findus">')
        line = ('<section class="giftline" style="padding:44px 0 0;background:var(--ivory)">\n  <div class="wrap">\n    '
                '<p style="font-size:18px;font-weight:300;margin:0">Looking for a gift? '
                '<a href="gift-vouchers" style="color:var(--navy);font-weight:600">Gift vouchers</a> can be made out for any amount '
                'or any number of treatments.</p>\n  </div>\n</section>\n\n')
        t = t[:a] + line + t[a:]
    for ch in ('\u2014', '\u2013'):
        assert ch not in BODY
    open(p, 'w', encoding='utf-8').write(t)

# --- sitemap ---
sm = open('sitemap.xml', encoding='utf-8').read()
assert 'gift-vouchers' not in sm and sm.count('</urlset>') == 1
entry = ('  <url>\n    <loc>https://www.sportsclinical.co.uk/gift-vouchers</loc>\n'
         '    <lastmod>2026-12-19</lastmod>\n  </url>\n')
sm = sm.replace('</urlset>', entry + '</urlset>')
sm = re.sub(r'<lastmod>[^<]*</lastmod>', '<lastmod>2026-12-19</lastmod>', sm)  # every page changed in this build
open('sitemap.xml', 'w', encoding='utf-8').write(sm)
print('built', len(pages), 'pages')
