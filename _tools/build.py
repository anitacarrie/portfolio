"""Convert the Ghost export into static pages for the new site.

Usage: python3 -I build.py <ghost-export-dir> <site-dir>
"""
import json, re, sys, html, os
from bs4 import BeautifulSoup

SRC, OUT = sys.argv[1], sys.argv[2]
db = json.load(open(os.path.join(SRC, 'export.json')))['data']
by_slug = {p['slug']: p for p in db['posts']}

POSTS = [
    'adjusting-to-writing-for-college',
    'do-we-have-to-avoid-contractions-in-academic-writing',
    'an-introduction-to-comma-splices-and-how-to-correct-them',
    'how-to-school',
    'what-studying-looks-like',
    'so-you-arent-fluent',
]
SKIP = {'coming-soon', 'about'}

published = [p for p in db['posts'] if p['status'] == 'published' and p['slug'] not in SKIP]
pages = [p for p in published if p['type'] == 'page']

# Work out each page's parent for breadcrumbs.
parent = {}
for p in pages:
    if p['slug'] in ('open-anthology-of-british-works-ii', 'open-anthology-of-american-works-ii', 'introduction-to-global-leadership'):
        parent[p['slug']] = 'open-textbooks'
# Author pages are linked from the British anthology; works are linked from author pages.
def links(h):
    return [m.strip('/').split('/')[-1] for m in re.findall(r'href="(?:__GHOST_URL__|https?://anitagregory\.(?:com|ghost\.io))/([^"#?]+)', h or '')]
for s in links(by_slug['open-anthology-of-british-works-ii']['html']):
    parent.setdefault(s, 'open-anthology-of-british-works-ii')
for p in pages:
    if parent.get(p['slug']) == 'open-anthology-of-british-works-ii':
        for s in links(p['html']):
            if s in by_slug and s not in parent:
                parent[s] = p['slug']
for p in pages:
    parent.setdefault(p['slug'], 'open-anthology-of-british-works-ii' if p['slug'] != 'open-textbooks' else None)

def clean(h):
    h = h.replace('__GHOST_URL__/', '/')
    h = re.sub(r'Anita Gregory, MH, MEd\.?', 'Anita Gregory, PhD.', h)
    h = re.sub(r'https?://anitagregory\.(?:com|ghost\.io)/([^"#?]*?)/?(?=["#?])', lambda m: '/' + m.group(1) + ('/' if m.group(1) else ''), h)
    # Links on the old site that pointed at slugs that never existed.
    for old, new in {'matthew-arnold': 'matthew-dover', 'on-the-origin-of-species': 'charles-darwin-on-the-origin-of-species-excerpt',
                     'the-strange-case-of-dr.-jekyll-and-mr.-hyde': 'robert-louis-stevenson-the-strange-case-of-dr-jekyll-and-mr-hyde',
                     'w-b-yeats': 'y-b-yeats'}.items():
        h = h.replace(f'href="/{old}/"', f'href="/{new}/"')
    soup = BeautifulSoup(h, 'html.parser')
    for img in soup.find_all('img'):
        if img.get('src', '').startswith('blob:'):
            fig = img.find_parent('figure')
            (fig or img).decompose()
        else:
            img['loading'] = 'lazy'
    for a in soup.find_all('a', href=True):
        if a['href'].startswith('#/portal'):
            a['href'] = '/#contact'
    for card in soup.select('div.kg-toggle-card'):
        head = card.select_one('.kg-toggle-heading-text')
        body = card.select_one('.kg-toggle-content')
        d = soup.new_tag('details', attrs={'class': 'toggle'})
        s = soup.new_tag('summary'); s.string = head.get_text(' ', strip=True) if head else 'Show more'
        d.append(s)
        if body:
            body.name = 'div'; body.attrs = {'class': 'toggle-body'}
            d.append(body.extract())
        card.replace_with(d)
    for card in soup.select('div.kg-callout-card'):
        card.attrs = {'class': 'callout'}
    return str(soup)

NAV = '''<nav aria-label="Main"><a class="me" href="/">Anita Gregory, PhD</a><a href="/#research">Research</a><a href="/#teaching">Teaching</a><a href="/writing/">Writing</a><a href="/open-textbooks/">Open textbooks</a><a href="/#contact">Contact</a></nav>'''
FOOT = '''<footer class="jacket"><div class="wrap"><span>© 2026 Anita Gregory</span><a href="/">anitagregory.com</a></div></footer>'''

SIGNUP = """<section class="signup-band jacket"><div class="prose"><h2>Get occasional updates</h2><p>New writing and student guides, a few times a year.</p><form class="signup" action="https://app.kit.com/forms/10256160/subscriptions" method="post">
  <label for="su-email">Email address</label>
  <div class="signup-row"><input id="su-email" name="email_address" type="email" required autocomplete="email" placeholder="you@example.com"><button class="btn" type="submit">Subscribe</button></div>
  <p class="note">A few emails a year. Unsubscribe anytime. I use your email only to send these updates and never share or sell it.</p>
</form></div></section>"""

def page(title, body, desc='', signup=True):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Anita Gregory</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,500;6..72,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css"></head>
<body>{NAV}
{body}
{SIGNUP if signup else ''}
{FOOT}</body></html>
'''

def fmt_date(p):
    raw = p.get('published_at') or ''
    if not raw: return '', ''
    import datetime
    from zoneinfo import ZoneInfo
    dt = datetime.datetime.fromisoformat(raw.replace('Z', '+00:00')).astimezone(ZoneInfo('America/New_York')).date()
    d = dt.isoformat()
    return d, dt.strftime('%b %-d, %Y')

def crumbs(slug):
    chain = []
    s = parent.get(slug)
    while s:
        chain.append(s); s = parent.get(s)
    chain.reverse()
    if not chain: return ''
    parts = [f'<a href="/{c}/">{html.escape(by_slug[c]["title"])}</a>' for c in chain]
    return '<p class="crumbs">' + ' › '.join(parts) + '</p>'

def write(slug, content):
    d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(content)

for p in published:
    slug = p['slug']
    iso, nice = fmt_date(p)
    is_post = p['type'] == 'post'
    meta = f'<p class="meta"><time datetime="{iso}">{nice}</time></p>' if is_post and iso else ''
    top = '<p class="crumbs"><a href="/writing/">My thoughts on writing</a></p>' if is_post else crumbs(slug)
    desc = p.get('custom_excerpt') or BeautifulSoup(p['html'] or '', 'html.parser').get_text(' ', strip=True)[:155]
    body = f'''<main class="band"><article class="prose">{top}<h1>{html.escape(p["title"])}</h1>{meta}
{clean(p["html"] or "")}
</article></main>'''
    write(slug, page(p['title'], body, desc))

# Writing index
items = ''.join(
    f'<li><a href="/{s}/">{html.escape(by_slug[s]["title"])}</a><time datetime="{fmt_date(by_slug[s])[0]}">{fmt_date(by_slug[s])[1]}</time></li>'
    for s in POSTS)
write('writing', page('My thoughts on writing', f'''<main class="band"><div class="prose"><h1>My thoughts on writing</h1>
<p>Short guides for better college writing and beyond.</p></div>
<ul class="posts wrap">{items}</ul></main>''', 'Practical guides to college and academic writing by Anita Gregory, PhD.'))

print('pages written:', len(published) + 1)
print('parents:', {k: v for k, v in parent.items() if k in by_slug and by_slug[k]['status'] == 'published'})
