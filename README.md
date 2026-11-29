# anitagregory.com

Personal and professional website of Anita Gregory, PhD.

Static site (plain HTML), deployed with Cloudflare Pages from the `main` branch.

The earlier WGU course portfolio is preserved on the `wgu-course-project` branch.

## Maintenance notes

- `_tools/build.py <ghost-export-dir> <site-dir>` regenerated the migrated Ghost pages (one-time; the export is not in this repo because it contains subscriber emails).
- `_tools/assets.py` makes the favicon, social preview image, sitemap and robots.txt, and adds icon/share tags to any page missing them. Re-run it after adding pages.
- New posts: add `/<slug>/index.html` using an existing post as the template, add it to `/writing/` and the homepage list, then run `_tools/assets.py` , `_tools/rights.py` (all-rights-reserved notice) and `_tools/navstate.py` (menu highlight), and add a one-line excerpt (`<p class="ex">`) on /writing/. Textbook pages get the CC BY-NC-SA notice from `_tools/license.py`; blog posts stay all rights reserved.
- `_tools/card.py "Quote" out.png ["Kicker"] ["Subtitle"]` makes a 1080x1350 LinkedIn quote card in the site's style. Needs `npm install @fontsource/newsreader @fontsource/inter` in the working folder and Playwright with Chrome.
- The HTML pages are now the source of truth. Do not re-run `_tools/build.py`: it would overwrite later edits to the migrated pages.
- `_redirects` holds old-to-new address redirects (e.g. /y-b-yeats/ → /w-b-yeats/).
