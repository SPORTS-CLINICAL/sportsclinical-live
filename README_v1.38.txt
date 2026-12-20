conformance:document-class governance
SPORTS CLINICAL, Site Pack v1.38, items 91 and 92 and the <main> landmark. Built Saturday 19 December 2026. RECORD: never uploaded (rule 14).

WHY: the December item 18 read found PageSpeed accessibility 98 on every page tested, caused by no <main> landmark (checked on all 31 pages). Item 91: a gift voucher page (Dean, 16 and 17 December). Item 92: areaServed checked against patients treated; Dean set 18 places on 19 December and kept the three regions (21 entries).

CHANGES:
1. Every page: <main id="main"> opens after the one </nav> and closes before the one <footer>. Nothing visible changes.
2. Every page: areaServed in the MedicalClinic node, from Lincoln, Newark, Grantham, Sleaford, Bassingham, Lincolnshire, Nottinghamshire, East Midlands, to Lincoln, Bassingham, North Hykeham, Waddington, Witham St Hughs, Aubourn, Carlton-le-Moorland, Swinderby, Brant Broughton, Navenby, Beckingham, Collingham, Newark-on-Trent, Southwell, Nottingham, Sleaford, Grantham, Woodhall Spa, Lincolnshire, Nottinghamshire, East Midlands. Not visible.
3. New page gift-vouchers.html, in the cookie notice page's shell: how vouchers work, how to get one (in clinic, phone, email; paid face to face or by arrangement), and the five printed terms word for word from build_voucher.py (Brand Pack v1.51 part 3). Image: the voucher front cropped from Gift_Voucher_Preview.png, 800 x 568, jpg and webp (rule 74 sample: 0 wrong-gold, 0 #293781).
4. Every page: the footer legal line gains a Gift vouchers link. contact-and-booking.html gains one line linking to the page, above Find us.
5. sitemap.xml: gift-vouchers added (32 URLs); every lastmod set to 2026-12-19, since every page changed.

CHECKS: build_site_v138.py guards each edit to land once and every JSON-LD block to parse. Every page compared with v1.37 after reversing the intended edits: 0 unintended differences. 133 other files byte-identical to v1.37. Rendered in headless Chrome at 1280 and 390 wide.

UPLOAD (35 files: the 32 pages and sitemap.xml at the top level, the two images into images/, SPORTS-CLINICAL/sportsclinical-live, branch main):
  advanced-sports-therapy.html             sha256 7306ab0cfba5ddc746b339afef2a3cf5fd33e5724df9f5a9aff5a0c75103fff0
  back-pain.html                           sha256 bd5f9dfc6fc93e67b71c72e6a959c477b00793f6b27668ce0028bcde34a70845
  chronic-and-persistent-pain.html         sha256 3f8594660d2035e741f4cc94b92bc7af6e356ed5832991994734ca9ef58378d3
  clinical-remedial-massage.html           sha256 201724c2f5e2f7c62232f2a00de010a974d6815d2841197b50e2d40fdba4813b
  contact-and-booking.html                 sha256 0ecd748cbe7329f593d67732de7a013db89b3420c672d27aa3ac848334d8a3fe
  cookie-notice.html                       sha256 5139a40eb0419b83f112d9eabb1400fff4741cb4bcbdfc42679fa18a1fa41798
  dean-haspey.html                         sha256 a57a3135261ca729df26a0f5be85252951877e55fe71aaec70dd2083d9726267
  faqs.html                                sha256 592738b7cedf460961da0cfc3f1b637ebaad3ce65060c97a5af547862365c8b4
  gift-vouchers.html                       sha256 25f84340dbc4e18494cbc49d86f122e2c39dd130618bb3931dad3f96085210d5
  how-we-help.html                         sha256 62ed853c8e5390bab678398c326d3872bd86a010734dcb99f931ac34d56d8c36
  index.html                               sha256 4c896ee9464445300275b9c906cd727367af13f916b2490196e1cedf65cc521f
  integrated-lifestyle-medicine.html       sha256 0e0c85891f3f5876738037923b535c4eeaf112f6fe4403d7ee4778af4d08e73a
  integrated-rehabilitation.html           sha256 bc7b1ed5a4240ff6895916c0846a775cec40ac3f0623c9880d11bdefe63e5ae4
  medical-acupuncture.html                 sha256 24f8df2537420dd79b65360c06fd44e7608fdc13b004c048950760a4db8145f7
  movement-and-mobility-care.html          sha256 84b9d2c222071089d3c0a966ee215c212183e4db548e4e44b0ea44f5216865c8
  neck-pain-and-headaches.html             sha256 fe8988afd6fe31ae924d912a777daa87462f76a7b52fed3ab4dd53ba1a1f9216
  neurological-conditions.html             sha256 ad774b8d6fb72ded75f6f4e3df3256ec87abe18a4e689f8fd86c547abb2d9c05
  new-patient-intake.html                  sha256 02046fa6be8eb91f77856f93069f610c52468dcafba748919df7e705d7929267
  news-and-reviews.html                    sha256 15355fb0f33cf9388854b333cec13285099d64f6504a5e40ee7938f6e5b49367
  our-approach.html                        sha256 d6b756cf8c04b6657f8e6efc27ad84e78c221998e119f5c05c2366289beb1a05
  our-practice.html                        sha256 427a34b557e079944be285eadc65f38220069aebe69a4b4c54cf7abef0d4d935
  pain-and-injury-support.html             sha256 987500657c6a36eec12a65e2f488eaa6c1899c3f0b3f32e013c2b650e97363ce
  performance-and-wellbeing.html           sha256 a2bae6ddbbd1f7cb66dfc7c094ea3173ed439a2f5c925300b2774fcaa5f00afb
  privacy-notice.html                      sha256 b61a606ccdc208d889f998d673bc5e00f571928e6cceea81e66393bd577a1448
  rebecca-gallop.html                      sha256 b86952ec4975ea6b438c72dd300107068381c4a2ba3bf627688545caecd4b7bb
  recovery-and-rehabilitation.html         sha256 6459536c15f367752a149134b74418a475b18b071dbd6ba016b5c06385e9c42a
  sports-injuries.html                     sha256 0923adb7695a3ec6b6d74f79add7684bfe06c1c05f363b24899bafffdc9d9b79
  stiffness-and-limited-movement.html      sha256 afb8e37341b27c7d63b0a02978053b9efcea01e90bbb5a592547efecfa2bab90
  stress-and-anxiety.html                  sha256 dc880707099f07bfc93b4bc18d51580ef482078a92efb9fb9c6c7346c5826ccc
  terms-of-service.html                    sha256 61c72d59c97491ca3f3ffbc0faaf2ff2b20364d068f606b2aac6d4c070df7746
  what-to-expect.html                      sha256 bc9347301115f968c23dce0d2eb47f0a779a19a7ef08621a2bdffbc9ba3a239b
  what-we-help-with.html                   sha256 1feb28ca6d6832ee33663d6eea7f82b7f0a4ffc4b4756857c5f47e3603abd62c
  sitemap.xml                              sha256 7ac0c1ca6f24ab5cc5d8720403b14e7dd0860b984a5c41a28ea86b74602ddf25
  images/gift-voucher.jpg                  sha256 55b7016553b5b5fdfcf2458364acb23d51a977a0e6723624638f9224986b1d72
  images/gift-voucher.webp                 sha256 50a582acf7f3c02ce2dc09c442e86bc9a09be830ee39524980241191edb4e191
After the commit: hash a sample against raw.githubusercontent.com, check no *_1.html or *_1.xml duplicates exist, check https://www.sportsclinical.co.uk/gift-vouchers loads, then resubmit sitemap.xml in Search Console and Bing Webmaster Tools, and rerun PageSpeed on the homepage (expect accessibility 100). This README and build_site_v138.py are not uploaded (rule 14).

PACK SHAPE: part 1 is v1.37 part 1 with the files above changed or added. PART 2 (responsive images) IS UNCHANGED: keep the v1.36 part 2 zip as part 2 of v1.38, as at v1.37.
