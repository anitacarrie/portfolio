"""Give a long reprint page a clean contents box and working jump links.

Usage: python3 _tools/fix_toc.py <page/index.html> "<first chapter heading text>" [remove-up-to-heading-text]
Chapter headings are the <h2>s from the first chapter heading on.
"""
import re, sys
from bs4 import BeautifulSoup

ROMAN = re.compile(r'\b([IVXLC]+)\b')
SMALL = {'and', 'of', 'the', 'a', 'to', 'on', 'in', 'at', 'for'}

def tc(t):
    t = t.strip().rstrip('.')
    out = []
    for i, w in enumerate(t.lower().split()):
        if ROMAN.fullmatch(w.upper()) and len(w) <= 6 and w.upper() not in ('I',) or w.upper() in ('I',) and i > 0:
            out.append(w.upper()); continue
        out.append(w if (i > 0 and w in SMALL) else w[:1].upper() + w[1:])
    r = ' '.join(out)
    r = re.sub(r'(\b(?:Mr|Dr|Mrs)\.)', lambda m: m.group(1), r)
    return re.sub(r'’S\b', '’s', r)

def slug(t, used):
    b = re.sub(r'[^a-z0-9]+', '-', t.lower().replace('’', '').replace("'", '')).strip('-')
    k, n = b, 1
    while k in used:
        k = f'{b}-{n}'; n += 1
    used.add(k); return k

path, first = sys.argv[1], sys.argv[2]
s = open(path).read()
a0, a1 = s.find('<article'), s.find('</article>') + len('</article>')
soup = BeautifulSoup(s[a0:a1], 'html.parser'); art = soup.article
page_h1 = art.find('h1')
heads = art.find_all('h2')
start = next(h for h in heads if h.get_text(' ', strip=True).upper().startswith(first.upper()))
# drop the copied title block: everything between the page intro links and the first chapter, except figures
old_toc = art.find(id='contents')
if old_toc:
    nxt = old_toc.find_next_sibling()
    while nxt is not None and nxt is not start and nxt.name != 'h2':
        n2 = nxt.find_next_sibling(); nxt.decompose(); nxt = n2
    old_toc.decompose()
for h in art.find_all(['h1', 'h2', 'h3']):
    if h is page_h1: continue
    if h.sourceline is not None and start.sourceline is not None and h.sourceline < start.sourceline:
        pass
used, items = set(), []
for h in heads:
    if h.parent is None: continue
    if h.sourceline is not None and start.sourceline is not None and (h.sourceline, h.sourcepos) < (start.sourceline, start.sourcepos):
        continue
    title = tc(h.get_text(' ', strip=True))
    h['id'] = slug(title, used); h.string = title
    items.append((title, h['id']))
toc_html = ('<h2 id="contents">Contents</h2><div class="toc" role="navigation" aria-label="Chapters"><ol>'
            + ''.join(f'<li><a href="#{i}">{t}</a></li>' for t, i in items) + '</ol></div>')
start.insert_before(BeautifulSoup(toc_html, 'html.parser'))
for _, i in items[1:]:
    h = art.find(id=i)
    h.insert_before(BeautifulSoup('<p class="to-top"><a href="#contents">↑ Contents</a></p>', 'html.parser'))
art.append(BeautifulSoup('<p class="to-top"><a href="#contents">↑ Contents</a></p>', 'html.parser'))
s = s[:a0] + str(soup) + s[a1:]
style = ('<style>.toc{background:var(--lilac);border-radius:14px;padding:20px 24px;margin:0 0 2em}'
         '.toc ol{margin:0;padding-left:1.6em;columns:2 16em;column-gap:40px}.toc li{margin:3px 0;line-height:1.45;break-inside:avoid}'
         '.to-top{text-align:right;font-size:14px;margin:.5em 0 1.6em}</style>\n</head>')
if '.toc{' not in s:
    s = s.replace('</head>', style, 1)
open(path, 'w').write(s)
print(len(items), [t for t, _ in items][:30])
