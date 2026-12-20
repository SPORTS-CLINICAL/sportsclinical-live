conformance:document-class governance
SPORTS CLINICAL, Site Pack v1.37, item 82. Built 21 October 2026. RECORD: never uploaded (rule 14).

WHY: Google Search showed the site name as "sports clinical" in lowercase (Dean's private-window check, 21 October
2026, 14:01). The homepage carried og:site_name "SPORTS CLINICAL" but no WebSite structured data, which is what
Google mainly reads for the site name (Google's guidance; inferred, not tested on this site).

CHANGE: index.html gains a second JSON-LD block, a WebSite node: name "SPORTS CLINICAL", url
https://www.sportsclinical.co.uk/, @id #website, publisher pointing at the existing #clinic MedicalClinic, inLanguage
en-GB. Nothing visible changes. sitemap.xml: homepage lastmod 2026-10-18 to 2026-10-21. No other file changes.
Source: v1.36 index.html, hash-identical to live on raw GitHub before the build
(5321cb5aa2c8aa3ed5521ad0338bf372417207a8a6016691d92da67b9f8f2eaa).

BUILD: build_site_v137.py <v1.36 dir> <out>. Guards (rule 61): exactly one JSON-LD block in the source, no WebSite
node already present, both blocks parse after the edit, the node carries the agreed name and url, only the new block
is added, the sitemap line exists exactly once.

UPLOAD (two files, top level of SPORTS-CLINICAL/sportsclinical-live, branch main):
  index.html   sha256 0e869b2241ba758d5d99997b2eff51ab550ba22a179be0ef7c013e90b1affabe
  sitemap.xml  sha256 6aa944ec0de505b536b6d1cc5f1fbda3ffaff5572cd57c9295ebfa866456479e
After the commit: hash both against raw.githubusercontent.com, check for index_1.html or sitemap_1.xml, then resubmit
sitemap.xml in Search Console (and Bing Webmaster Tools). Expect the site name to update over days to weeks;
Google treats the node as a strong hint, not a guarantee.

DEPLOYED AND VERIFIED, Wednesday 21 October 2026 (Dean committed both files at the top level of
SPORTS-CLINICAL/sportsclinical-live, branch main): index.html HTTP 200 sha256 0e869b22..., sitemap.xml HTTP 200
sha256 6aa944ec..., both identical to this build on raw GitHub; index_1.html and sitemap_1.xml 404; this README and
build_site_v137.py 404 (rule 14). Sitemap resubmitted in Google Search Console (success) and Bing Webmaster Tools
(success) the same evening; homepage indexing requested in Search Console.

PACK SHAPE, i69. This pack is v1.36 part1of2 with index.html, sitemap.xml and these two record files changed or
added. PART 2 (responsive_images, 134 files) IS UNCHANGED FROM v1.36: keep SPORTS_CLINICAL_Site_Pack_v1_36_part2of2_
responsive_images.zip as part 2 of v1.37. It unzips into a folder named SPORTS_CLINICAL_Site_Pack_v1.36; to rebuild
the full live tree, move its contents into this v1.37 folder (the images/ subfolders merge, no names collide).
The v1.37 part 2 zip could not be re-cut at i69 because that part was not attached to the closing chat.
