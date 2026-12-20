SPORTS CLINICAL Site Pack v1.36
18 October 2026. Supersedes v1.35 (live since 17 October 2026, verified 166 of 166 against raw GitHub).
APPROVED by Dean, 18 October 2026, after options review (navy tags rejected as bitty).

CHANGES FROM v1.35: the remaining gold text on ivory or white (site sweep, 18 Oct)
  Team role lines (index .person .role, our-practice .tcard .trole): navy, with a 36 x 2 px gold bar beneath.
  "you are here" in the services list (16 service and condition pages): navy (markup changed from inline gold,
    class "here" added) with an 8 px gold dot hung 16 px to the left, so long names do not wrap.
  At a glance / In short labels (contact-and-booking, new-patient-intake .row .lbl): navy with an 8 px gold dot before.
  Left gold by decision: the 46 px decorative quote mark on news-and-reviews.
  Sweep after the build: no other gold text on a light background.

RENDER CHECK v1.35 against v1.36, the 20 changed pages, desktop 1440 and phone 412
  Only the intended changes. Page height changes only on index and our-practice (+10 px desktop, +20 px phone,
  the role bars). An earlier version added the dot inline and wrapped long service names to two lines; fixed by
  hanging the dot.

DEPLOY (20 pages and the sitemap; no images):
  advanced-sports-therapy, back-pain, chronic-and-persistent-pain, clinical-remedial-massage, contact-and-booking,
  index, integrated-lifestyle-medicine, integrated-rehabilitation, medical-acupuncture, movement-and-mobility-care,
  neck-pain-and-headaches, neurological-conditions, new-patient-intake, our-practice, pain-and-injury-support,
  performance-and-wellbeing, recovery-and-rehabilitation, sports-injuries, stiffness-and-limited-movement,
  stress-and-anxiety (.html), and sitemap.xml (lastmod 2026-10-18 for these 20, 2026-10-17 for the rest).
RECORD, do NOT upload: README_v1.36.txt, build_site_v136.py, analyse.py, analysis_v132.json,
  image_manifest.json, image_variants_v136.json.

REBUILD: python3 -I build_site_v136.py --src <v1.32> --out <v1.36> --analysis analysis_v132.json

DEPLOYMENT RECORD (added at the i68 close, 18 October 2026)
  v1.35 (items 78 and 79) deployed by Dean on Saturday 17 October 2026, three commits through
    the GitHub web upload (100-file limit): images part A (67), images part B (67), then 31 pages
    and sitemap.xml at the top level. Verified the same night: 166 of 166 uploaded files
    byte-identical to raw.githubusercontent.com (SPORTS-CLINICAL/sportsclinical-live, main);
    no _1 duplicates; no sitemap_1.xml; the six record files return 404. Dean confirmed the
    label bar and the larger strip names live.
  v1.36 deployed by Dean on Sunday 18 October 2026, one commit of 21 files (20 pages and
    sitemap.xml). Verified: 21 of 21 byte-identical on raw GitHub; the other 11 pages still
    match the pack; no duplicates; records 404. Dean: "Site looking good".
  This pack therefore matches the live site file for file (inferred for the unchanged images,
    fonts and favicons from v1.32's 156 of 156 check on 14 October plus the two deploys above).
  Optional, open: resubmit sitemap.xml in Google Search Console and Bing Webmaster Tools.

RECORDS IN THIS PACK, NEVER UPLOADED (rule 14)
  README_v1.36.txt, build_site_v136.py, analyse.py, analysis_v132.json, image_manifest.json,
  image_variants_v136.json, SPORTS_CLINICAL_Website_Items_79_78_Review_v1.pdf (the 15 October
  review sheet; its alt text section described v1.33, where that change had silently failed,
  fixed in v1.34).
  Rebuild needs Site Pack v1.32 as --src; keep SPORTS_CLINICAL_Site_Pack_v1_32.zip with the records.

DECISIONS IN THIS BUILD (Dean)
  Wording: seven pieces agreed one at a time on 16 October (see the handover i68 and the
  Closed Items Archive v8). No opening hours in the structured data (the site says by
  appointment only; the Business Profile carries hours). No Business Profile link in sameAs.
  Labels: navy with a gold bar beneath (Option B), not gold, not tags. Strip 12.5 px on phones.
  Role lines: navy with the gold bar. "You are here": navy with an 8 px gold dot in the margin.
  Step labels: navy with an 8 px gold dot. Decorative quote mark: stays gold.

CARRIED IN TWO PARTS (from v1.36, because one zip is about 34 MB, over the attach limit)
  part1of2_site_and_original_images: the 31 pages, sitemap, robots, favicons, og-image, fonts,
    the 110 original images and sc-email-lockup.png, and the records (163 files).
  part2of2_responsive_images: the 134 responsive copies added in v1.33 (800, 1200, 1600 px).
  Unzip both into one folder: 297 files.
