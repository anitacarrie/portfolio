import re, html, os
SITE='/home/claude/portfolio'
tpl=open(f'{SITE}/cultural-loneliness/index.html').read()
head,rest=tpl.split('<main',1); after=rest.split('</main>',1)[1]
slug='next-step-feedback'; title='Write Less, Coach More: Next Step Feedback'
desc='A teaching case study: how Anita Gregory used TextExpander snippets with dropdown choices to give students personalized feedback at scale and free time for live conversations.'
t=html.escape(title+' | Anita Gregory',quote=True); d=html.escape(desc,quote=True)
h=re.sub(r'<title>.*?</title>',f'<title>{t}</title>',head)
h=re.sub(r'<meta name="description" content=".*?">',f'<meta name="description" content="{d}">',h)
h=re.sub(r'<meta property="og:title" content=".*?">',f'<meta property="og:title" content="{t}">',h)
h=re.sub(r'<meta property="og:description" content=".*?">',f'<meta property="og:description" content="{d}">',h)
h=h.replace('https://anitagregory.com/cultural-loneliness/',f'https://anitagregory.com/{slug}/')
h=h.replace('</head>','<style>.snip{background:var(--lilac);border-radius:12px;padding:16px 20px;margin:1em 0 .4em;font-size:16px}.snip .pick{display:inline-block;border:1.5px solid var(--link);border-radius:6px;padding:0 6px;margin:2px 0;font-size:15px;color:var(--link)}</style>\n</head>',1)
body='''<p class="crumbs"><a href="/#teaching">Teaching</a></p>
<h1>Write Less, Coach More: Next Step Feedback</h1>
<p class="lede">How I kept feedback personal while giving more of it, and freed up time to talk with students instead of writing to them.</p>
<span class="label">Teaching case study · Presented at the WGU General Education Summit, Nashville, November 2025</span>

<h2>The problem</h2>
<p>Students need feedback on their drafts and answers to their emails, and the volume adds up quickly. Templates save time, but students can tell when they’re reading a form letter, and generic feedback rarely helps anyone revise. Writing every response from scratch, though, left little time for what helps students most: real conversations by phone and video.</p>
<p>We wanted three things at once: feedback that stays personal, more of it reaching students, and more of our time spent talking with students rather than typing to them.</p>

<h2>The approach</h2>
<p>I built a set of feedback snippets in TextExpander. Instead of fixed templates, each snippet includes dropdown menus and choices, so I can assemble a response that fits the student and the draft in front of me. The snippets cover the feedback and answers we give most often, and I still add my own comments wherever the student needs something specific.</p>
<p>The name says what the feedback is for: every response points the student to a clear next step.</p>
<p>A simplified example of how a snippet works:</p>
<div class="snip">Your thesis <span class="pick">is clear and arguable ▾</span>. As a next step, <span class="pick">focus on supporting each body paragraph with evidence ▾</span>. <span class="pick">Let’s talk it through on a quick call this week ▾</span></div>
<p class="meta">Illustrative only; the choices in each menu are written for the course and assignment.</p>

<h2>What changed</h2>
<ul>
  <li><strong>More feedback reached students,</strong> because routine responses took far less time to write.</li>
  <li><strong>It stayed personal.</strong> The choices and my own additions keep each response specific to the student’s work.</li>
  <li><strong>We spent more time with students live,</strong> on phone and video calls, where coaching works best.</li>
</ul>

<p class="back"><a href="/#teaching">← Back to Teaching</a></p>'''
os.makedirs(f'{SITE}/{slug}',exist_ok=True)
open(f'{SITE}/{slug}/index.html','w').write(h+f'<main class="band"><article class="prose">{body}</article></main>'+after)
p=f'{SITE}/index.html'; s=open(p).read()
a='''        <li>Health, fitness and wellness</li>
      </ul>'''
assert s.count(a)==1
s=s.replace(a,a+'''
      <div class="panel" style="margin-top:28px;background:var(--bg)">
        <span class="tag">Teaching innovation</span>
        <h3>Write less, coach more</h3>
        <p>How I use snippets with dropdown choices to give students personalized feedback at scale, and spend the time saved on live conversations.</p>
        <p><a href="/next-step-feedback/">Read the case study →</a></p>
      </div>''')
open(p,'w').write(s)
