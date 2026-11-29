import re, html, os
SITE='/home/claude/portfolio'
tpl=open(f'{SITE}/kate-chopin/index.html').read()
head,rest=tpl.split('<main',1); after=rest.split('</main>',1)[1]
slug='cultural-loneliness'; title='Cultural Loneliness'
desc='Cultural loneliness: the longing for connection with someone who understands your background, even when you have supportive relationships. Research by Anita Gregory, PhD.'
t=html.escape(title+' | Anita Gregory',quote=True); d=html.escape(desc,quote=True)
h=re.sub(r'<title>.*?</title>',f'<title>{t}</title>',head)
h=re.sub(r'<meta name="description" content=".*?">',f'<meta name="description" content="{d}">',h)
h=re.sub(r'<meta property="og:title" content=".*?">',f'<meta property="og:title" content="{t}">',h)
h=re.sub(r'<meta property="og:description" content=".*?">',f'<meta property="og:description" content="{d}">',h)
h=h.replace('https://anitagregory.com/kate-chopin/',f'https://anitagregory.com/{slug}/')
h=h.replace('</head>','''<style>
.lede{font-family:Newsreader,Georgia,serif;font-size:clamp(22px,2.6vw,28px);line-height:1.3;margin:0 0 1.4em}
.compare{display:grid;grid-template-columns:repeat(auto-fit,minmax(14em,1fr));gap:14px;margin:1em 0 1.6em}
.compare div{background:var(--lilac);border-radius:12px;padding:14px 16px}
.compare b{display:block;font-family:Newsreader,Georgia,serif;font-size:20px;font-weight:600;margin-bottom:4px}
.label{display:inline-block;font-size:13px;font-weight:600;color:var(--soft);margin-bottom:4px}
.forms{list-style:none;padding:0;margin:1em 0}
.forms li{border-top:1px solid var(--line);padding:10px 0}
.forms li:last-child{border-bottom:1px solid var(--line)}
.forms b{font-weight:600}
.pres-mini{padding-left:1.2em}.pres-mini li{margin:0 0 .7em}
</style>
</head>''',1)
body='''<p class="crumbs"><a href="/#research">Research</a></p>
<h1>Cultural Loneliness</h1>
<p class="lede">The longing for connection with someone who understands your background, even when you otherwise have supportive relationships.</p>
<p>Most of us know what loneliness looks like: no one to call, no one to spend time with. Cultural loneliness is quieter. You can have friends, a partner, and colleagues who care about you, and still feel alone because no one around you shares the frame of reference you grew up with. Explaining yourself becomes ongoing work, and much of it goes unseen.</p>

<h2>How it differs from related experiences</h2>
<div class="compare">
  <div><b>Homesickness</b>Missing the people, places, and things from home, or rejecting the current environment.</div>
  <div><b>Culture shock</b>Struggling in a new environment because it doesn’t match what you expected.</div>
  <div><b>Cultural loneliness</b>Longing for someone who understands your background, even when you are settled and have supportive relationships.</div>
</div>
<p>Someone can adjust well to a new country, stop feeling homesick, and get past culture shock, and still experience cultural loneliness.</p>

<h2>From the study</h2>
<span class="label">Empirical findings, PhD dissertation, Tiffin University, 2026</span>
<p>My dissertation asked a simple question: <strong>How do American expatriates describe their experiences of loneliness?</strong> I conducted 19 semi-structured interviews with Americans living abroad and analyzed them using reflexive thematic analysis. All participants are protected by pseudonyms, and locations are described by region only.</p>
<p>I looked at four forms of loneliness:</p>
<ul class="forms">
  <li><b>Emotional loneliness</b>: the absence of a close, intimate attachment (Weiss, 1973).</li>
  <li><b>Social loneliness</b>: the absence of a wider network of friends and community (Weiss, 1973).</li>
  <li><b>Physical loneliness</b>, which was the most prevalent form in participants’ accounts.</li>
  <li><b>Cultural loneliness</b>, which appeared in several participants’ accounts.</li>
</ul>
<p>The full dissertation will be linked here once it is published through ProQuest.</p>

<h2>Developing theory</h2>
<span class="label">Work in progress</span>
<p>Building on the study, I am developing a theoretical article on <em>asymmetric cultural understanding</em>: the idea that cultural loneliness grows when understanding runs one way, and one person carries most of the work of interpreting and explaining. The article places cultural loneliness alongside existing theories of intercultural communication, uncertainty, and identity, and shows where it adds something new.</p>

<h2>Presentations on this research</h2>
<ul class="pres-mini">
  <li><strong>Perceived unfairness and the communication of loneliness: From ostracism to connection.</strong> Eastern Communication Association Convention, Pittsburgh, PA, April 2026.</li>
  <li><strong>Social support as a pathway to sustainable intercultural learning.</strong> 10th International Conference on the Development and Assessment of Intercultural Competence, University of Arizona, February–March 2026.</li>
  <li><strong>Lonely abroad: Connection, culture, and the expat experience.</strong> 89th Annual Ohio Communication Association Conference, Ohio Wesleyan University, October 2025.</li>
</ul>

<h2>Follow this research</h2>
<p>Sign up below for occasional updates when new articles and publications come out, or connect with me on <a href="https://www.linkedin.com/in/anitagregory">LinkedIn</a>.</p>
<p class="meta">Reference: Weiss, R. S. (1973). <em>Loneliness: The experience of emotional and social isolation</em>. MIT Press.</p>
<p class="back"><a href="/#research">← Back to Research</a></p>'''
os.makedirs(f'{SITE}/{slug}',exist_ok=True)
open(f'{SITE}/{slug}/index.html','w').write(h+f'<main class="band"><article class="prose">{body}</article></main>'+after)
# homepage link
p=f'{SITE}/index.html'; s=open(p).read()
a='<span class="status">Manuscript in preparation</span>'
assert s.count(a)==1
s=s.replace(a,a+'\n        <p style="margin-top:14px"><a href="/cultural-loneliness/">Read more about cultural loneliness →</a></p>')
open(p,'w').write(s)
