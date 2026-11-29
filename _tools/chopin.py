import re, html
SITE='/home/claude/portfolio'
tpl=open(f'{SITE}/william-blake/index.html').read()
head,rest=tpl.split('<main',1); after=rest.split('</main>',1)[1]
def page(slug,title,desc,body):
    t=html.escape(title+' | Anita Gregory',quote=True); d=html.escape(desc,quote=True)
    h=re.sub(r'<title>.*?</title>',f'<title>{t}</title>',head)
    h=re.sub(r'<meta name="description" content=".*?">',f'<meta name="description" content="{d}">',h)
    h=re.sub(r'<meta property="og:title" content=".*?">',f'<meta property="og:title" content="{t}">',h)
    h=re.sub(r'<meta property="og:description" content=".*?">',f'<meta property="og:description" content="{d}">',h)
    h=h.replace('https://anitagregory.com/william-blake/',f'https://anitagregory.com/{slug}/')
    import os; os.makedirs(f'{SITE}/{slug}',exist_ok=True)
    open(f'{SITE}/{slug}/index.html','w').write(h+f'<main class="band"><article class="prose">{body}</article></main>'+after)
AM='<a href="/open-textbooks/">Open Textbooks</a> › <a href="/open-anthology-of-american-works-ii/">Open Anthology of American Works II</a>'
BACK='<p class="back"><a href="/open-anthology-of-american-works-ii/">← Back to Open Anthology of American Works II</a></p>'
bio=f'''<p class="crumbs">{AM}</p><h1>Kate Chopin 1850–1904</h1>
<div class="callout"><div class="kg-callout-emoji">💡</div><div class="kg-callout-text">Vogue, the same magazine sold today, published nineteen of Chopin’s stories in the 1890s, including “The Story of an Hour.” At the time it was a weekly aimed at New York society, and it was willing to print her most daring work about women’s lives.</div></div>
<p>Kate Chopin was born Katherine O’Flaherty on February 8, 1850, in St. Louis, Missouri (some sources, including Chopin herself, give 1851). Her father, Thomas O’Flaherty, was an Irish immigrant and a successful merchant; her mother, Eliza Faris, came from a French Creole family. Her father died in a railroad accident in 1855, and she grew up largely in a household of women. She graduated from the St. Louis Academy of the Sacred Heart in 1868.</p>
<p>In 1870 she married Oscar Chopin, a young Louisianan in the cotton business, and moved with him to New Orleans. They had six children, five sons and a daughter. When Oscar’s business failed in 1879, the family moved to Cloutierville, a small town in Natchitoches Parish, Louisiana, where he ran a general store and managed several small plantations. The Creole and Cajun communities of rural Louisiana later became the setting for much of her fiction.</p>
<p>Oscar died of malaria in 1882, leaving Kate with heavy debts and six young children. She ran the businesses herself for a time, then moved back to St. Louis in 1884 to live with her mother, who died the following year. In the late 1880s, needing an income and wanting an intellectual life of her own, Chopin began to write.</p>
<p>She was quickly successful. Her stories appeared in national magazines, and her collections <em>Bayou Folk</em> (1894) and <em>A Night in Acadie</em> (1897) earned her a reputation as a “local color” writer of Louisiana life. Her fiction went further than that label suggests, though. She wrote frankly about marriage, desire, and women’s independence, which places her firmly within American Realism.</p>
<p>Her second novel, <em>The Awakening</em> (1899), follows a wife and mother who breaks away from the roles expected of her. Many reviewers condemned it as immoral, and the reaction hurt Chopin deeply; she published little afterward. She died of a brain hemorrhage on August 22, 1904, after a long day at the St. Louis World’s Fair. Her work was largely forgotten until scholars revived it in the second half of the twentieth century, and today <em>The Awakening</em> and her short stories are among the most widely taught works of the period.</p>
<p>“The Story of an Hour,” written on April 19, 1894, covers a single hour in the life of Louise Mallard after she hears that her husband has been killed. In about a thousand words, it raises questions about marriage, freedom, and how other people read a woman’s feelings that critics still debate today.</p>
<p><a href="/kate-chopin-the-story-of-an-hour/">Read “The Story of an Hour”</a></p>
{BACK}'''
page('kate-chopin','Kate Chopin 1850–1904','Kate Chopin (1850–1904): a short biography for students, from St. Louis and Louisiana to The Awakening and “The Story of an Hour.”',bio)
text='''Knowing that Mrs. Mallard was afflicted with a heart trouble, great care was taken to break to her as gently as possible the news of her husband’s death.
It was her sister Josephine who told her, in broken sentences; veiled hints that revealed in half concealing. Her husband’s friend Richards was there, too, near her. It was he who had been in the newspaper office when intelligence of the railroad disaster was received, with Brently Mallard’s name leading the list of “killed.” He had only taken the time to assure himself of its truth by a second telegram, and had hastened to forestall any less careful, less tender friend in bearing the sad message.
She did not hear the story as many women have heard the same, with a paralyzed inability to accept its significance. She wept at once, with sudden, wild abandonment, in her sister’s arms. When the storm of grief had spent itself she went away to her room alone. She would have no one follow her.
There stood, facing the open window, a comfortable, roomy armchair. Into this she sank, pressed down by a physical exhaustion that haunted her body and seemed to reach into her soul.
She could see in the open square before her house the tops of trees that were all aquiver with the new spring life. The delicious breath of rain was in the air. In the street below a peddler was crying his wares. The notes of a distant song which some one was singing reached her faintly, and countless sparrows were twittering in the eaves.
There were patches of blue sky showing here and there through the clouds that had met and piled one above the other in the west facing her window.
She sat with her head thrown back upon the cushion of the chair, quite motionless, except when a sob came up into her throat and shook her, as a child who has cried itself to sleep continues to sob in its dreams.
She was young, with a fair, calm face, whose lines bespoke repression and even a certain strength. But now there was a dull stare in her eyes, whose gaze was fixed away off yonder on one of those patches of blue sky. It was not a glance of reflection, but rather indicated a suspension of intelligent thought.
There was something coming to her and she was waiting for it, fearfully. What was it? She did not know; it was too subtle and elusive to name. But she felt it, creeping out of the sky, reaching toward her through the sounds, the scents, the color that filled the air.
Now her bosom rose and fell tumultuously. She was beginning to recognize this thing that was approaching to possess her, and she was striving to beat it back with her will—as powerless as her two white slender hands would have been.
When she abandoned herself a little whispered word escaped her slightly parted lips. She said it over and over under her breath: “free, free, free!” The vacant stare and the look of terror that had followed it went from her eyes. They stayed keen and bright. Her pulses beat fast, and the coursing blood warmed and relaxed every inch of her body.
She did not stop to ask if it were or were not a monstrous joy that held her. A clear and exalted perception enabled her to dismiss the suggestion as trivial.
She knew that she would weep again when she saw the kind, tender hands folded in death; the face that had never looked save with love upon her, fixed and gray and dead. But she saw beyond that bitter moment a long procession of years to come that would belong to her absolutely. And she opened and spread her arms out to them in welcome.
There would be no one to live for her during those coming years; she would live for herself. There would be no powerful will bending hers in that blind persistence with which men and women believe they have a right to impose a private will upon a fellow-creature. A kind intention or a cruel intention made the act seem no less a crime as she looked upon it in that brief moment of illumination.
And yet she had loved him—sometimes. Often she had not. What did it matter! What could love, the unsolved mystery, count for in face of this possession of self-assertion which she suddenly recognized as the strongest impulse of her being!
“Free! Body and soul free!” she kept whispering.
Josephine was kneeling before the closed door with her lips to the keyhole, imploring for admission. “Louise, open the door! I beg; open the door—you will make yourself ill. What are you doing, Louise? For heaven’s sake open the door.”
“Go away. I am not making myself ill.” No; she was drinking in a very elixir of life through that open window.
Her fancy was running riot along those days ahead of her. Spring days, and summer days, and all sorts of days that would be her own. She breathed a quick prayer that life might be long. It was only yesterday she had thought with a shudder that life might be long.
She arose at length and opened the door to her sister’s importunities. There was a feverish triumph in her eyes, and she carried herself unwittingly like a goddess of Victory. She clasped her sister’s waist, and together they descended the stairs. Richards stood waiting for them at the bottom.
Some one was opening the front door with a latchkey. It was Brently Mallard who entered, a little travel-stained, composedly carrying his grip-sack and umbrella. He had been far from the scene of accident, and did not even know there had been one. He stood amazed at Josephine’s piercing cry; at Richards’ quick motion to screen him from the view of his wife.
But Richards was too late.
When the doctors came they said she had died of heart disease—of joy that kills.'''
paras=''.join(f'<p>{html.escape(p, quote=False)}</p>' for p in text.split('\n'))
story=f'''<p class="crumbs">{AM} › <a href="/kate-chopin/">Kate Chopin 1850–1904</a></p><h1>Kate Chopin: The Story of an Hour</h1>
<p>Below is a reprint of “The Story of an Hour” (1894). Within the US, this publication is in the public domain; however, commentary and questions on the texts belong to Anita Gregory, PhD.</p>
<p><a href="/kate-chopin/">About Kate Chopin</a> · <a href="/open-anthology-of-american-works-ii/">Open Anthology of American Works II</a></p>
<hr>
<h2>The Story of an Hour</h2>
<p class="meta">Kate Chopin</p>
{paras}
<hr>
<p class="meta">Text from the <a href="https://www.katechopin.org/story-hour/">Kate Chopin International Society</a>, following the version reprinted in <em>St. Louis Life</em> on January 5, 1895. The story was first published in <em>Vogue</em> on December 6, 1894, as “The Dream of an Hour.”</p>
{BACK}'''
page('kate-chopin-the-story-of-an-hour','Kate Chopin: The Story of an Hour','The full text of Kate Chopin’s “The Story of an Hour” (1894), with a short introduction for students.',story)
a=open(f'{SITE}/open-anthology-of-american-works-ii/index.html').read()
n=a.count('Kate Chopin')
a=a.replace('<p>Kate Chopin</p>','<p><a href="/kate-chopin/">Kate Chopin</a></p>',1)
open(f'{SITE}/open-anthology-of-american-works-ii/index.html','w').write(a)
print('chopin mentions',n, 'linked', '/kate-chopin/' in a)
