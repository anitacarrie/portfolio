import os, re, glob, datetime, html
from PIL import Image, ImageDraw, ImageFont
SITE = '/home/claude/portfolio'
W, H = 1200, 630
im = Image.new('RGB', (W, H), '#2b2350')
d = ImageDraw.Draw(im, 'RGBA')
# unequal circles motif, right side
d.ellipse((900, 140, 1320, 560), fill=(58, 49, 112, 255), outline=(167, 156, 240, 120), width=2)
d.ellipse((800, 235, 1030, 465), fill=(110, 95, 200, 235), outline=(230, 224, 255, 150), width=2)
import random; random.seed(7)
for i in range(26):
    t = random.random(); y = 350 + (random.random() - .5) * 120 * (1 - abs(t - .5) * 2)
    x = 850 + t * 330; c = (255, 107, 74, 230) if i % 9 else (230, 224, 255, 230)
    d.rounded_rectangle((x, y - 3, x + 16, y + 3), radius=3, fill=c)
serif = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
sans = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
d.text((72, 200), 'Anita Gregory, PhD', font=ImageFont.truetype(serif, 64), fill='#f3f0ff')
f2 = ImageFont.truetype(sans, 30)
for i, line in enumerate(['Cultural loneliness, cross-cultural', 'communication, and teaching writing']):
    d.text((74, 300 + i * 42), line, font=f2, fill='#d8d2f5')
d.text((74, 520), 'anitagregory.com', font=ImageFont.truetype(sans, 26), fill='#ff6b4a')
os.makedirs(f'{SITE}/assets', exist_ok=True)
im.save(f'{SITE}/assets/social.png', optimize=True)

open(f'{SITE}/favicon.svg', 'w').write('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#2b2350"/><circle cx="40" cy="34" r="17" fill="#4c4290"/><circle cx="24" cy="34" r="11" fill="#8f80e0"/><rect x="26" y="32" width="12" height="4" rx="2" fill="#ff6b4a"/></svg>''')

# sitemap + robots
urls = ['https://anitagregory.com/']
for p in sorted(glob.glob(f'{SITE}/*/index.html')):
    slug = p.split('/')[-2]
    if slug in ('assets',): continue
    urls.append(f'https://anitagregory.com/{slug}/')
today = datetime.date.today().isoformat()
open(f'{SITE}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
open(f'{SITE}/robots.txt', 'w').write('User-agent: *\nAllow: /\n\nSitemap: https://anitagregory.com/sitemap.xml\n')

# head tags on every page
for p in [f'{SITE}/index.html', f'{SITE}/404.html'] + glob.glob(f'{SITE}/*/index.html'):
    s = open(p).read()
    if 'rel="icon"' in s: continue
    slug = '' if p.endswith('portfolio/index.html') else p.split('/')[-2] + '/'
    if p.endswith('404.html'): slug = None
    m = re.search(r'<title>(.*?)</title>', s); title = m.group(1) if m else 'Anita Gregory, PhD'
    dm = re.search(r'<meta name="description" content="(.*?)">', s); desc = dm.group(1) if dm else ''
    tags = '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
    if slug is not None:
        url = f'https://anitagregory.com/{slug}'
        tags += (f'<link rel="canonical" href="{url}">\n<meta property="og:type" content="website">\n'
                 f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n'
                 f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="https://anitagregory.com/assets/social.png">\n'
                 '<meta name="twitter:card" content="summary_large_image">\n')
    s = s.replace('</head>', tags + '</head>', 1)
    open(p, 'w').write(s)
print(len(urls), 'urls')
