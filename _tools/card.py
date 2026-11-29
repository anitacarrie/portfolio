"""Make a LinkedIn quote card in the anitagregory.com style.

Usage: python3 card.py "Quote" out.png ["Kicker"] ["Subtitle"]
"""
import sys, asyncio, html, pathlib
from playwright.async_api import async_playwright

q, out = sys.argv[1], sys.argv[2]
kicker = sys.argv[3] if len(sys.argv) > 3 else 'New on the blog'
sub = sys.argv[4] if len(sys.argv) > 4 else ''
F = pathlib.Path('node_modules/@fontsource').resolve()

marks = []
for i in range(13):
    x = 215 + i * 34
    y = int(240 - i * 3.2 + (12 if i % 3 == 1 else -9 if i % 3 == 2 else 0))
    fill = '#e6e0ff' if i in (3, 9) else '#ff6b4a'
    op = 0.55 + 0.45 * min(i, 12 - i) / 6
    marks.append(f'<rect x="{x}" y="{y}" width="22" height="7" rx="3.5" fill="{fill}" opacity="{op:.2f}"/>')

css = f"""
@font-face{{font-family:N;src:url(file://{F}/newsreader/files/newsreader-latin-500-normal.woff2)}}
@font-face{{font-family:I;src:url(file://{F}/inter/files/inter-latin-400-normal.woff2)}}
@font-face{{font-family:I;font-weight:500;src:url(file://{F}/inter/files/inter-latin-500-normal.woff2)}}
html,body{{margin:0;width:1080px;height:1350px;background:#2b2350;overflow:hidden}}
.c{{position:relative;width:1080px;height:1350px;box-sizing:border-box;padding:110px 96px}}
.k{{font:500 30px I;color:#ff6b4a;margin-bottom:46px}}
.q{{font:500 104px/1.05 N;color:#f3f0ff;letter-spacing:-.02em;max-width:880px;text-wrap:balance}}
.sub{{font:400 34px/1.45 I;color:#d8d2f5;max-width:760px;margin-top:40px}}
.who{{position:absolute;left:96px;bottom:100px;font:400 30px/1.5 I;color:#d8d2f5}}
.who b{{display:block;font:500 40px N;color:#f3f0ff}}
svg{{position:absolute;right:-150px;bottom:200px}}
"""

svg = (
    '<svg width="760" height="460" viewBox="0 0 760 460">'
    '<circle cx="520" cy="230" r="215" fill="#3a3170" stroke="#a79cf0" stroke-opacity=".5" stroke-width="2"/>'
    '<circle cx="250" cy="240" r="135" fill="#6e5fc8" fill-opacity=".92" stroke="#e6e0ff" stroke-opacity=".6" stroke-width="2"/>'
    + ''.join(marks) + '</svg>'
)

page = (
    f'<!DOCTYPE html><html><head><style>{css}</style></head><body><div class="c">'
    f'<div class="k">{html.escape(kicker)}</div>'
    f'<div class="q">{html.escape(q)}</div>'
    + (f'<div class="sub">{html.escape(sub)}</div>' if sub else '')
    + svg
    + '<div class="who"><b>Anita Gregory, PhD</b>anitagregory.com</div>'
    '</div></body></html>'
)
pathlib.Path('card.html').write_text(page)


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        await pg.goto('file://' + str(pathlib.Path('card.html').resolve()))
        await pg.wait_for_timeout(500)
        await pg.screenshot(path=out)
        await b.close()

asyncio.run(main())
