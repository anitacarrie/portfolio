# anitagregory.com

Personal and professional website of Anita Gregory, PhD.

Static site (plain HTML), deployed with Cloudflare Pages from the `main` branch.

The earlier WGU course portfolio is preserved on the `wgu-course-project` branch.

## Maintenance notes

- `_tools/build.py <ghost-export-dir> <site-dir>` regenerated the migrated Ghost pages (one-time; the export is not in this repo because it contains subscriber emails).
- `_tools/assets.py` makes the favicon, social preview image, sitemap and robots.txt, and adds icon/share tags to any page missing them. Re-run it after adding pages.
- New posts: add `/<slug>/index.html` using an existing post as the template, add it to `/writing/` and the homepage list, then run `_tools/assets.py`.
