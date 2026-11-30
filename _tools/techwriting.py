"""Build Technical Writing chapter pages. Re-run after editing; then run license.py, navstate.py, assets.py."""
import re, html, os
os.chdir(os.path.dirname(__file__)+"/..")
tpl=open("teaching-philosophy/index.html").read()
HEAD,rest=tpl.split('<article',1); TAIL=rest.split('</article>',1)[1]
def page(slug,title,desc,body):
    t=html.escape(title+" | Anita Gregory",quote=True); d=html.escape(desc,quote=True)
    h=re.sub(r"<title>.*?</title>",f"<title>{t}</title>",HEAD)
    for k in ('name="description"','property="og:description"'):
        h=re.sub(rf'(<meta {k} content=")[^"]*',lambda m:m.group(1)+d,h)
    h=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+t,h)
    h=h.replace("/teaching-philosophy/",f"/{slug}/")
    os.makedirs(slug,exist_ok=True)
    open(f"{slug}/index.html","w").write(h+'<article class="prose tw">'+body+'</article>'+TAIL)
CR='<p class="crumbs"><a href="/open-textbooks/">Open Textbooks</a> › <a href="/technical-writing/">Technical Writing</a></p>'
BACK='<p class="back"><a href="/technical-writing/">← Back to Technical Writing</a></p>'
def pair(before,after,blabel="Before",alabel="After"):
    return (f'<div class="pair"><div class="ex before"><p class="tag">{blabel}</p>{before}</div>'
            f'<div class="ex after"><p class="tag">{alabel}</p>{after}</div></div>')
def box(label,inner,cls=""): return f'<div class="ex {cls}"><p class="tag">{label}</p>{inner}</div>'

# ---------------- Netiquette ----------------
net=f'''{CR}<h1>Netiquette: A Crash Course in Online Etiquette</h1>
<p class="lede">Good etiquette matters wherever we go, and it matters even more online. Without body language or tone of voice, readers can easily misread what we write and get the wrong idea about what we mean. Pay attention to tone and implied meaning, and keep the following advice in mind.</p>
<h2 id="email">1. Give every email a subject, greeting, and closing</h2>
<p>Professional and academic email should look like a short letter. A subject line tells the reader what the message is about before they open it, a greeting addresses them by name and title, and a closing tells them who you are.</p>
<figure class="email" aria-label="Sample email to an instructor">
<p><span class="k">Subject:</span> Question about next week’s test</p>
<p>Dear Dr. Jones,</p>
<p>Will next week’s test in ENGL 208 cover Chapter 12?</p>
<p>Thank you,<br>Susie Miller</p>
</figure>
<h2 id="details">2. Include the details your reader needs</h2>
<p>When you email an instructor, give them enough information to answer quickly and completely: your full name, the course and section, the assignment, and your specific question. Instructors have many students, and the more specific you are, the faster you’ll get a useful answer.</p>
<h2 id="permanent">3. Assume anything you write can be shared</h2>
<p>Everything you write online can be copied, forwarded, or screenshotted. Before you send a message, ask yourself whether you’d be comfortable with someone other than the recipient reading it.</p>
<h2 id="caps">4. Don’t write in all caps</h2>
<p>ALL CAPS READS AS SHOUTING. It’s also harder to read, because the letters lose their distinctive shapes. Use bold or italics sparingly if you need emphasis.</p>
<h2 id="wait">5. Wait before you respond to a stressful message</h2>
<p>Take a deep breath, and maybe wait overnight, before you reply to a message that upsets you. The same goes for sending one: reread it the next morning before you hit send.</p>
<aside class="callout"><div class="kg-callout-text">We’ll cover email in more depth later in the course, in <em>Letters, Memos, and Email</em>. This is a good start.</div></aside>
{BACK}'''
page("netiquette","Netiquette: A Crash Course in Online Etiquette","Five rules for professional email and online communication: subject lines, specific details, privacy, all caps, and waiting before you reply.",net)

# ---------------- Chapter: Art of Clarity ----------------
art=f'''{CR}<h1>Technical Writing: The Art of Clarity</h1>
<p class="lede">Technical writing gives a specific audience the information they need to understand something, make a decision, or complete a task. A recipe, a software help article, a safety procedure, a grant proposal, and an email asking your manager to approve a purchase all count. Most of the writing you’ll do at work is technical writing.</p>
<div class="toc" role="navigation" aria-label="In this chapter"><p><strong>In this chapter</strong></p><ol>
<li><a href="#different">How technical writing differs</a></li>
<li><a href="#qualities">Qualities of effective technical writing</a></li>
<li><a href="#readers">What technical readers need</a></li>
<li><a href="#principles">Seven principles</a></li>
<li><a href="#checklist">Checklist</a></li>
<li><a href="#practice">Practice</a></li>
<li><a href="#sources">Sources and further reading</a></li></ol></div>

<h2 id="different">How technical writing differs</h2>
<p>Many students arrive in a technical writing course after years of essays and creative assignments. Those skills still matter, but technical writing asks for different choices.</p>
<div class="tablewrap"><table>
<caption>Technical, academic, and creative writing compared</caption>
<thead><tr><th scope="col"></th><th scope="col">Technical</th><th scope="col">Academic</th><th scope="col">Creative</th></tr></thead>
<tbody>
<tr><th scope="row">Purpose</th><td>Inform, instruct, or persuade someone to act</td><td>Analyze, argue, and contribute to knowledge</td><td>Entertain, provoke, or inspire</td></tr>
<tr><th scope="row">Audience</th><td>Specific readers with a specific need</td><td>Instructors, scholars, and other students</td><td>General readers</td></tr>
<tr><th scope="row">Content</th><td>Factual and direct</td><td>Evidence and interpretation</td><td>Imaginative and symbolic</td></tr>
<tr><th scope="row">Tone</th><td>Objective</td><td>Formal and measured</td><td>Personal and subjective</td></tr>
<tr><th scope="row">Vocabulary</th><td>Precise, specialized only when the reader knows it</td><td>Discipline-specific</td><td>Evocative</td></tr>
<tr><th scope="row">Organization</th><td>Sequential and easy to scan, with headings and lists</td><td>Thesis-driven paragraphs</td><td>Shaped by the artistic goal</td></tr>
</tbody></table></div>
<p>The challenge is that technical writing often turns flat and tedious. It doesn’t have to. The real skill is expressing complex ideas simply, so the reader gets what they need without working for it.</p>

<h2 id="qualities">Qualities of effective technical writing</h2>
<dl class="qualities">
<dt>Clear</dt><dd>The intended reader understands it the first time, with no ambiguity.</dd>
<dt>Accurate</dt><dd>It is factual, correct, and free from bias.</dd>
<dt>Correct</dt><dd>It follows grammatical conventions and the conventions of its field.</dd>
<dt>Complete</dt><dd>It contains everything the reader needs to act.</dd>
<dt>Concise</dt><dd>It says what it needs to without extra or repeated words.</dd>
<dt>Accessible</dt><dd>Readers can find their way through it, with headings, lists, and a table of contents where needed, and people using screen readers or other assistive technology can use it too.</dd>
</dl>

<h2 id="readers">What technical readers need</h2>
<p>Hardly anyone reads a technical document from start to finish. People skim, search, and jump to the part they need. Present your information so readers can:</p>
<ul class="needs">
<li><strong>Pick out the main points</strong> without reading the whole document</li>
<li><strong>Find specific information</strong> quickly</li>
<li><strong>Absorb key information</strong> the first time they read it</li>
</ul>
<p>The seven principles below all serve those three needs.</p>

<h2 id="principles">Seven principles</h2>

<h3 id="goals">1. Identify your goals</h3>
<p>Know what kind of document you’re writing. A concept proposal, a requirements specification, a user guide, a troubleshooting manual, and API documentation each call for a different approach. Before you draft, write down your aim by answering two questions: <em>Why am I writing this?</em> and <em>What should the reader be able to do when they finish?</em> If you can, make the second answer measurable, such as “A new employee can submit an expense report without help.”</p>
<p>A clear goal keeps the document focused and stops it from growing into something the reader didn’t need.</p>

<h3 id="audience">2. Know your audience</h3>
<p>Audience drives every choice you make, from vocabulary to examples to how much you explain.</p>
<ul>
<li><strong>Match what your readers already know.</strong> When you aren’t sure, choose the simpler approach. Experts rarely mind a clear explanation, but beginners can’t use one they don’t understand.</li>
<li><strong>Layer information for mixed audiences.</strong> Put the essentials first and the details later, or in an appendix, so each reader can stop when they have enough.</li>
<li><strong>Define your terms.</strong> Technical vocabulary shifts quickly. If you have to define many terms, add a glossary.</li>
</ul>

<h3 id="structure">3. Structure your document well</h3>
<ul>
<li>Use headings and subheadings, with a consistent numbering scheme if your document needs one.</li>
<li>Don’t refer to information by number alone. Write “see Section 3, Safety Precautions,” not just “see 3.”</li>
<li>Break facts and steps into bulleted or numbered lists.</li>
<li>Use bold or italics for emphasis, sparingly. Avoid underlining, which readers mistake for links.</li>
</ul>
{pair('<p>To be reimbursed for travel, you need to submit an expense report. You should do this within 30 days of your trip, and you will need to attach your receipts, which must be itemized, although you don’t need receipts for anything under $25. Your manager has to approve the report before it goes to Accounts Payable, which usually takes about two weeks to process payment.</p>',
'<p><strong>Getting reimbursed for travel</strong></p><ol><li>Submit an expense report within 30 days of your trip.</li><li>Attach itemized receipts for every expense of $25 or more.</li><li>Send the report to your manager for approval.</li></ol><p>Accounts Payable usually pays within two weeks of approval.</p>',"Wall of text","Structured")}
<p>The second version uses the same facts, but a heading, numbered steps, and a separate note on timing let a reader see the whole process at a glance and find any detail in seconds.</p>

<h3 id="illustrate">4. Clarify and illustrate</h3>
<p>Support your text with:</p>
<ul>
<li><strong>Examples and scenarios</strong> that connect an abstract idea to a real situation</li>
<li><strong>Illustrations and diagrams</strong> that show how parts relate</li>
<li><strong>Flowcharts, graphs, and tables</strong> that make patterns and sequences visible</li>
</ul>
<p>If a description is complex, explain it a second way. And give every visual a caption, plus alt text when it appears online, so readers who can’t see it still get the information.</p>

<h3 id="kiss">5. Keep it short and simple</h3>
<p><strong>Avoid long sentences that present several facts.</strong> This 60-word sentence makes the reader juggle four conditions at once:</p>
{box("Hard to follow",'<p>If a customer requests a refund within 30 days of purchase, the agent should process it, unless the item was marked final sale, the customer already received store credit for the same order, or more than half of the items in the order have been used, in which case the agent should send the request to a supervisor for review.</p>',"before")}
{box("Easier to follow",'<p>Process refund requests made within 30 days of purchase. Send the request to a supervisor instead if any of these apply:</p><ul><li>The item was marked final sale.</li><li>The customer already received store credit for the order.</li><li>More than half of the items have been used.</li></ul>',"after")}
<p><strong>Break up sentences that carry too much.</strong></p>
{pair('<p>The new help center, which launched in March and replaces the old FAQ page that many users had complained was difficult to search, offers two kinds of support, a searchable knowledge base that answers common questions about accounts, billing, and setup, and a live chat option that connects users with an agent who can resolve more complicated problems during business hours.</p><p class="count">One sentence, 61 words</p>',
'<p>The new help center replaced the hard-to-search FAQ page in March. It offers two kinds of support. A searchable knowledge base answers common questions about accounts, billing, and setup, and live chat connects you with an agent during business hours.</p><p class="count">Three sentences, 40 words</p>')}
<p><strong>Omit needless words.</strong></p>
{pair('<p>It is absolutely essential that each and every employee who is working in the warehouse makes sure to wear the required safety goggles at all times while they are out on the floor, in order to protect their eyes from any potential injuries that might occur.</p><p class="count">46 words</p>',
'<p>Warehouse employees must wear safety goggles on the floor.</p><p class="count">9 words</p>')}
<p>The shorter version keeps the whole message. “Absolutely essential,” “each and every,” and “at all times” add length, not meaning, and readers already know what goggles are for.</p>
<p><strong>Choose simple words.</strong> Simple words make your writing easier for everyone, including readers working in a second language and readers outside your field.</p>
<div class="tablewrap"><table class="words">
<caption>Simpler alternatives to common inflated words</caption>
<thead><tr><th scope="col">Instead of</th><th scope="col">Try</th></tr></thead>
<tbody><tr><td>utilize</td><td>use</td></tr><tr><td>commence</td><td>start, begin</td></tr><tr><td>prior to</td><td>before</td></tr><tr><td>in the event that</td><td>if</td></tr><tr><td>in order to</td><td>to</td></tr><tr><td>facilitate</td><td>help, make easier</td></tr><tr><td>sufficient</td><td>enough</td></tr><tr><td>approximately</td><td>about</td></tr><tr><td>it is required that you verify</td><td>you must check</td></tr></tbody></table></div>

<h3 id="active">6. Use active voice</h3>
<p>In active voice, the subject of the sentence does the action: <em>The technician replaced the filter.</em> In passive voice, the subject receives it: <em>The filter was replaced.</em> Passive sentences tend to be longer, vaguer, and duller, and they often hide who is responsible.</p>
{pair('<p>The application form must be completed and signed by the applicant, and it must be submitted to the registrar’s office, where it will be reviewed by a staff member before a decision is made.</p><p class="count">34 words</p>',
'<p>Complete and sign the application, then submit it to the registrar’s office. A staff member will review it and make a decision.</p><p class="count">22 words</p>',"Passive","Active")}
<p>Active voice also shows the <em>agent</em>, the person or thing doing the action. That matters when someone needs to know who is responsible.</p>
{pair('<p>The customer records were deleted during the update.</p><p class="note">Who deleted them? A person, a script, the vendor?</p>',
'<p>The cleanup script deleted the customer records during the update.</p><p class="note">Now the reader knows what to investigate.</p>',"Passive: agent hidden","Active: agent named")}
<p>Passive voice still has a place. Use it when the agent is unknown or unimportant, as in <em>The building was built in 1962</em>, or when the action matters more than who did it, as in a lab report’s methods section.</p>

<h3 id="ambiguity">7. Avoid ambiguity</h3>
<p>Your sentence should mean one thing only. Ambiguity hides in pronouns, modifiers, and words with more than one meaning. Each of these sentences can be read two ways:</p>
<ul class="ambig">
<li><em>The technician told the manager that she needed to update the software.</em> Who needs to update it?</li>
<li><em>We need to review the policy for new employees.</em> Review it for their sake, or review the policy that applies to them?</li>
<li><em>Click the button next to the field that is highlighted.</em> Is the button highlighted, or the field?</li>
<li><em>Back up the files on the shared drive.</em> Back up the files that are on the shared drive, or save backups to it?</li>
</ul>
<p>Newspaper headlines are famous for this problem. In “Kids Make Nutritious Snacks,” are the kids cooking or on the menu? When you revise, read each sentence once as a reader who wants to misunderstand you, and fix whatever they could twist.</p>

<h2 id="checklist">Checklist</h2>
<ol class="checklist">
<li><strong>Goals:</strong> I know what kind of document this is and what the reader should be able to do afterward.</li>
<li><strong>Audience:</strong> My vocabulary and level of detail fit my readers, and I’ve defined unfamiliar terms.</li>
<li><strong>Structure:</strong> Headings, lists, and formatting let readers scan and find information.</li>
<li><strong>Illustration:</strong> Examples and visuals support complex ideas, and every visual has a caption and alt text.</li>
<li><strong>Simplicity:</strong> My sentences are short, my words are simple, and I’ve cut needless words.</li>
<li><strong>Active voice:</strong> My sentences say who does what, unless there’s a reason not to.</li>
<li><strong>Ambiguity:</strong> Each sentence can be read only one way.</li>
</ol>

<h2 id="practice">Practice</h2>
<ol class="questions">
<li>Find a set of instructions you’ve used recently, such as a product manual, a help article, or a form. Which of the six qualities does it meet, and where does it fall short?</li>
<li>Rewrite this sentence in active voice and name the agent: <em>The deadline was extended because errors were found in the data.</em></li>
<li>Cut this sentence to 12 words or fewer without losing meaning: <em>At this point in time, we are currently in the process of making a determination as to whether or not the meeting will be held on Friday.</em></li>
<li>Explain the two possible meanings of <em>Students may not submit late work without a documented excuse from the instructor</em>, then revise it so it means only one.</li>
<li>Choose a topic from your field and write one sentence explaining it to an expert, then rewrite it for someone with no background. What did you change?</li>
</ol>

<h2 id="sources">Sources and further reading</h2>
<p>This chapter is adapted from my course presentation, <em>Technical Writing: The Art of Clarity</em>. The organization of the seven principles follows Nancy Halligan’s <em>A Short Course on Writing Technical Reports</em>, a free online course that I recommend for more examples. All examples in this chapter are original.</p>
<ul class="refs">
<li>Dupré, L. (1998). <em>Bugs in writing: A guide to debugging your prose</em> (Rev. ed.). Addison-Wesley.</li>
<li>Google for Developers. (n.d.). <em>Technical writing one</em>. <a href="https://developers.google.com/tech-writing/one">https://developers.google.com/tech-writing/one</a></li>
<li>Halligan, N. (n.d.). <em>A short course on writing technical reports</em>. <a href="http://www.technical-writing-course.com/">http://www.technical-writing-course.com/</a></li>
<li>Plain Language Action and Information Network. (2011). <em>Federal plain language guidelines</em>. <a href="https://digital.gov/guides/plain-language">https://digital.gov/guides/plain-language</a></li>
</ul>
{BACK}'''
page("technical-writing-the-art-of-clarity","Technical Writing: The Art of Clarity","How technical writing differs from academic and creative writing, the qualities of effective technical documents, and seven principles for clear writing, with before-and-after examples.",art)

# ---------------- Citing sources ----------------
SRC='<blockquote class="src"><p>“The purpose of this Act is to improve the effectiveness and accountability of Federal agencies to the public by promoting clear Government communication that the public can understand and use.”</p><p>“The term ‘plain writing’ means writing that is clear, concise, well-organized, and follows other best practices appropriate to the subject or field and intended audience.”</p><p class="attr">— Plain Writing Act of 2010, §§ 2–3</p></blockquote>'
cite=f'''{CR}<h1>Citing Sources and Avoiding Plagiarism</h1>
<p class="lede">Technical writers build on other people’s work all the time: research studies, manuals, data, and standards. Citing those sources shows readers where your information comes from, lets them check it, and gives credit to the people who did the work.</p>
<h2 id="how">How and when to cite</h2>
<ul>
<li><strong>How:</strong> This course uses APA style. Cite the source in your text and list it in your references.</li>
<li><strong>When:</strong> Whenever you quote, summarize, or paraphrase someone else’s words, ideas, data, or visuals.</li>
</ul>
<p>Plagiarism, presenting someone else’s work as your own, has real consequences: academic penalties, ethical violations, copyright infringement, and lasting damage to your reputation and credibility. Citing sources well does the opposite. It shows integrity and makes your work more convincing.</p>
<h2 id="example">Four ways to use a source</h2>
<p>Suppose you’re writing a report on why government agencies use plain language. Your source is the Plain Writing Act of 2010, which says:</p>
{SRC}
<p>Here are four ways a writer might use it, from worst to best.</p>
<h3 id="copied">1. Copied: plagiarism</h3>
{box("Plagiarized",'<p>The Plain Writing Act was passed to improve the effectiveness and accountability of federal agencies to the public by promoting clear government communication that the public can understand and use. Plain writing is writing that is clear, concise, well-organized, and follows other best practices appropriate to the subject and intended audience.</p>',"before")}
<p><strong>Why it’s plagiarism:</strong> The wording is nearly identical to the original, with no quotation marks and no citation. Changing a word or two doesn’t make writing your own.</p>
<h3 id="disguised">2. Disguised: still plagiarism</h3>
{box("Plagiarized",'<p>The Plain Writing Act aimed to make federal agencies more effective and accountable to citizens by encouraging clear communication from the government that people can understand and use. It defines plain writing as writing that is concise, clear, and well organized and that uses best practices suited to its field and audience.</p>',"before")}
<p><strong>Why it’s still plagiarism:</strong> Swapping in synonyms and rearranging sentences keeps the original’s structure and ideas, and there’s still no citation. Running a source through a paraphrasing tool produces the same result.</p>
<h3 id="overquoted">3. Over-quoted: legal but weak</h3>
{box("Weak",'<p>According to the Plain Writing Act of 2010, its purpose is “to improve the effectiveness and accountability of Federal agencies to the public.” The Act says it does this “by promoting clear Government communication that the public can understand and use.” It defines plain writing as writing that is “clear, concise, well-organized” (Plain Writing Act of 2010, 2010).</p>',"mid")}
<p><strong>Why it’s weak:</strong> It’s properly quoted and cited, so it isn’t plagiarism. But it strings quotations together with almost nothing from the writer. It reads choppily and doesn’t show that the writer understands the source.</p>
<h3 id="own">4. In your own words: best practice</h3>
{box("Effective",'<p>Since 2010, federal law has required agencies to write documents for the public in plain language. The goal is practical: people should be able to understand and act on information about benefits, services, and requirements the first time they read it. The law treats plain writing as more than short sentences. It means writing that is organized and suited to its audience and field (Plain Writing Act of 2010, 2010). For technical writers, that standard is a useful model even outside government.</p>',"after")}
<p><strong>Why it works:</strong> The writer explains the idea in their own sentence structure and vocabulary, adds context and their own point, and cites the source. It shows understanding, not just copying.</p>
<h2 id="reference">The APA reference</h2>
<p class="ref-entry">Plain Writing Act of 2010, Pub. L. No. 111-274, 124 Stat. 2861 (2010). <a href="https://www.govinfo.gov/content/pkg/PLAW-111publ274/html/PLAW-111publ274.htm">https://www.govinfo.gov/content/pkg/PLAW-111publ274/html/PLAW-111publ274.htm</a></p>
<p>The Plain Writing Act is a U.S. federal law, so its text is in the public domain. You still have to cite it. Public domain means anyone may reuse it; it doesn’t mean you can pass it off as your own writing.</p>
<h2 id="practice">Practice</h2>
<ol class="questions">
<li>Explain in your own words the difference between a paraphrase and a disguised copy.</li>
<li>Find a paragraph from a source in your field. Write a paraphrase of it with an APA in-text citation and a reference entry.</li>
<li>When might a direct quotation be the better choice in technical writing? Give an example.</li>
</ol>
<h2 id="sources">Sources</h2>
<p>This chapter is adapted from my course presentation, <em>Technical Writing: The Art of Clarity</em>. The four-version comparison follows a model from Nancy Halligan’s <em>A Short Course on Writing Technical Reports</em> (<a href="http://www.technical-writing-course.com/">technical-writing-course.com</a>). The example source and all four versions are new to this chapter.</p>
{BACK}'''
page("citing-sources-and-avoiding-plagiarism","Citing Sources and Avoiding Plagiarism","When and how to cite sources in technical writing, with four ways to use a source, from plagiarism to an effective paraphrase, and the APA reference.",cite)

# ---------------- Landing page outline ----------------
L=lambda t,s=None: f'<li><a href="/{s}/">{t}</a></li>' if s else f'<li class="planned">{t}</li>'
units=[("Getting started",[L("Netiquette: A Crash Course in Online Etiquette","netiquette")]),
("Foundations",[L("Technical Writing: The Art of Clarity","technical-writing-the-art-of-clarity"),L("Audience, Purpose, and Context"),L("Building Your Own Style Guide")]),
("Designing documents",[L("Document Design and Visuals"),L("Usability and Accessibility")]),
("Everyday workplace writing",[L("Writing Instructions"),L("Letters, Memos, and Email")]),
("Getting the job",[L("Résumés and Cover Letters"),L("Preparing for the Interview")]),
("Research and persuasion",[L("Citing Sources and Avoiding Plagiarism","citing-sources-and-avoiding-plagiarism"),L("Primary Research Methods"),L("Writing a Formal Proposal"),L("Writing a Formal Report")]),
("The writing process and AI",[L("I Shouldn’t Be Able to Tell You Used AI","i-shouldnt-be-able-to-tell-you-used-ai"),L("Showing Your Process: Drafts and Authorship Tracking")])]
u='<div class="units">'+"".join(f'<h2>{n}</h2><ul>{"".join(i)}</ul>' for n,i in units)+'</div>'
f="technical-writing/index.html"; s=open(f).read()
s=re.sub(r'<div class="units">.*?</div>(?=\s*<)',u,s,count=1,flags=re.S)
open(f,"w").write(s)
print("built")
