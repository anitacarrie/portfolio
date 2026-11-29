import re, html, os
SITE='/home/claude/portfolio'
tpl=open(f'{SITE}/introduction-to-global-leadership/index.html').read()
head,rest=tpl.split('<main',1); after=rest.split('</main>',1)[1]
def page(slug,title,desc,body):
    t=html.escape(title+' | Anita Gregory',quote=True); d=html.escape(desc,quote=True)
    h=re.sub(r'<title>.*?</title>',f'<title>{t}</title>',head)
    h=re.sub(r'<meta name="description" content=".*?">',f'<meta name="description" content="{d}">',h)
    h=re.sub(r'<meta property="og:title" content=".*?">',f'<meta property="og:title" content="{t}">',h)
    h=re.sub(r'<meta property="og:description" content=".*?">',f'<meta property="og:description" content="{d}">',h)
    h=h.replace('https://anitagregory.com/introduction-to-global-leadership/',f'https://anitagregory.com/{slug}/')
    h=h.replace('</head>','<style>.units h2{font-size:26px;margin:1.6em 0 .3em}.units ul{margin:.3em 0 0;padding-left:1.3em}.units li{margin:5px 0}.units .planned{color:var(--soft)}</style>\n</head>',1)
    os.makedirs(f'{SITE}/{slug}',exist_ok=True)
    open(f'{SITE}/{slug}/index.html','w').write(h+f'<main class="band"><article class="prose">{body}</article></main>'+after)
CR='<p class="crumbs"><a href="/open-textbooks/">Open Textbooks</a></p>'
def note(what): return f'<aside class="callout"><div class="kg-callout-text"><strong>In progress.</strong> This open textbook is being built {what}. Items in grey are planned; they become links as they’re published.</div></aside>'
def units(us):
    out='<div class="units">'
    for name, items in us:
        out+=f'<h2>{name}</h2><ul>'
        for it in items:
            out+= f'<li><a href="/{it[1]}/">{it[0]}</a></li>' if len(it)>1 else f'<li class="planned">{it[0]}</li>'
        out+='</ul>'
    return out+'</div>'
BACK='<p class="back"><a href="/open-textbooks/">← Back to Open Textbooks</a></p>'
comp=[
 ('Getting started in college writing',[('Adjusting to Writing for College','adjusting-to-writing-for-college'),('How to School: What I Wish I Knew, and What I Tell My Students','how-to-school'),('What Studying Looks Like','what-studying-looks-like'),('The Writing Process Is Not Straightforward',)]),
 ('Building clear sentences',[('An Introduction to Comma Splices and How to Correct Them','an-introduction-to-comma-splices-and-how-to-correct-them'),('Taming the Wild Run-On Sentence',),('Fixing Sentence Fragments',),('Subject-Verb Agreement',),('Parallel Structure',),('Choosing the Right Pronoun',)]),
 ('Style for academic writing',[('Do We Have to Avoid Contractions in Academic Writing?','do-we-have-to-avoid-contractions-in-academic-writing'),('Avoiding Second Person in Academic Writing',),('Avoiding Sentences That Begin with “There” and “It”',),('Ending Sentences with Prepositions',),('Eliminating Vague Words',),('Cutting Wordiness',),('Using Active Voice',),('Avoiding Slang and Casual Language',),('Expressing Confidence: Cutting Unnecessary Hedges',)]),
 ('Argument',[('Understanding Arguments',),('Crafting an Argumentative Essay',)]),
 ('Writing in the age of AI',[('I Shouldn’t Be Able to Tell You Used AI','i-shouldnt-be-able-to-tell-you-used-ai')]),
]
compbody=f'''{CR}<h1>Composition I</h1>{note('one guide at a time')}
<p>On this page, you can find all of the posts and material for my composition students.</p>
<p>Composition I is your opportunity to make drastic changes in your writing ability. These changes are essential to your success, not only in your academic life but also in your professional life. Changing from unacceptable writing habits to those acceptable in college papers will not be easy and cannot be accomplished overnight. This is a lifelong process that requires great effort on your part. It does not end with passing Composition I or even Composition II; it requires continuously seeking feedback, as well as writing and revising with these concepts in mind.</p>
<p>It is a good idea to consult the references your professors recommend or require. Writing well will help you become more competitive in the workforce. AI tools, no matter how promising, are not a replacement for learning to write well yourself.</p>
{units(comp)}
<p class="meta">All commentary and study questions belong to me, Anita Gregory, PhD. Materials may be used in the classroom with acknowledgment.</p>
{BACK}'''
page('composition-i','Composition I','A free, open textbook for Composition I: short guides to college writing, clear sentences, academic style and argument.',compbody)
tech=[
 ('Foundations',[('What’s the Difference Between Technical and Academic Writing?',),('Audience, Purpose, and Context',),('Building Your Own Style Guide',)]),
 ('Designing documents',[('Document Design and Visuals',),('Usability and Accessibility',)]),
 ('Everyday workplace writing',[('Writing Instructions',),('Letters, Memos, and Email',)]),
 ('Getting the job',[('Résumés and Cover Letters',),('Preparing for the Interview',)]),
 ('Research and persuasion',[('Primary Research Methods',),('Writing a Formal Proposal',),('Writing a Formal Report',)]),
 ('The writing process and AI',[('I Shouldn’t Be Able to Tell You Used AI','i-shouldnt-be-able-to-tell-you-used-ai'),('Showing Your Process: Drafts and Authorship Tracking',)]),
]
techbody=f'''{CR}<h1>Technical Writing</h1>{note('one chapter at a time')}
<p>Since beginning to teach technical writing, I have had many students show up on the first day of class without any idea what the difference is between technical and academic writing. This textbook is my answer: a practical guide to writing that people use to get things done, from instructions and email to proposals, reports, and job applications.</p>
{units(tech)}
<p class="meta">All commentary and study questions belong to me, Anita Gregory, PhD. Materials may be used in the classroom with acknowledgment.</p>
{BACK}'''
page('technical-writing','Technical Writing','A free, open textbook for technical writing: audience, document design, instructions, workplace writing, proposals and reports.',techbody)
# open textbooks index
p=f'{SITE}/open-textbooks/index.html'; s=open(p).read()
lab='<span style="font-size:15px;font-weight:400;color:var(--soft)">(in progress)</span>'
add=f'<h3 id="composition-i"><a href="/composition-i/">Composition I</a> {lab}</h3><h3 id="technical-writing"><a href="/technical-writing/">Technical Writing</a> {lab}</h3>'
a='<h3 id="open-anthology-of-british-works-ii">'; assert s.count(a)==1
s=s.replace(a,add+a,1); open(p,'w').write(s)
p=f'{SITE}/index.html'; s=open(p).read()
a=re.search(r'plus free open textbooks:[^<]*</p>',s).group(0)
s=s.replace(a,'plus free open textbooks for Composition I and Technical Writing, an anthology of British literature, and works in progress on American literature and global leadership.</p>')
open(p,'w').write(s)
