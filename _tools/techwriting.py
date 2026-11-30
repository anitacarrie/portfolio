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
    def lab(m):
        t=m.group(0); hd=re.findall(r'<th scope="col">(.*?)</th>',t)
        def row(r):
            cells=re.findall(r'<t[hd][^>]*>.*?</t[hd]>',r.group(0)); out=[]
            for k,c in enumerate(cells):
                if c.startswith("<td") and k<len(hd) and hd[k]: c=c.replace("<td>",f'<td data-label="{re.sub("<[^>]+>","",hd[k])}">',1)
                out.append(c)
            return "<tr>"+"".join(out)+"</tr>"
        return re.sub(r"(?s)<tbody>.*?</tbody>",lambda b:re.sub(r"(?s)<tr>.*?</tr>",row,b.group(0)),t)
    body=re.sub(r"(?s)<table.*?</table>",lab,body)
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
<aside class="callout"><div class="kg-callout-text">We’ll cover email in more depth later in <a href="/letters-memos-and-email/">Letters, Memos, and Email</a>. This is a good start.</div></aside>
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
<h2 id="quiz">Is this plagiarism? Try it yourself</h2>
<p>Imagine you’re writing a paper about why forbidden things are so tempting, and one of your sources is Beatrix Potter’s <em>The Tale of Peter Rabbit</em>, first published in 1902. Mrs. Rabbit tells her children:</p>
<blockquote class="src"><p>“You may go into the fields or down the lane, but don’t go into Mr. McGregor’s garden.”</p><p class="attr">— Beatrix Potter, <em>The Tale of Peter Rabbit</em></p></blockquote>
<p>Peter, of course, goes straight to the garden. Decide whether each sentence below is plagiarism, then open the answer.</p>
<ol class="quiz"><li><p>Parents tell children they may go into the fields or down the lane, but not into the garden.</p><details><summary>Is this plagiarism?</summary><p><strong>Yes.</strong> The phrase “go into the fields or down the lane” comes word for word from Potter, with no quotation marks and no citation.</p></details></li><li><p>Parents tell children they “may go into the fields or down the lane.”</p><details><summary>Is this plagiarism?</summary><p><strong>Yes.</strong> The quotation marks show the words belong to someone else, but there’s no citation, so readers can’t tell whose they are.</p></details></li><li><p>Parents tell children they may go into the fields or down the lane (Potter, 1902/2004).</p><details><summary>Is this plagiarism?</summary><p><strong>Yes.</strong> The citation is there, but without quotation marks the sentence presents Potter’s exact words as your own.</p></details></li><li><p>Parents tell children they “may go into the fields or down the lane” (Potter, 1902/2004).</p><details><summary>Is this plagiarism?</summary><p><strong>No.</strong> The quotation is marked and cited, so this is acceptable. Still, most instructors would rather you paraphrase a phrase this ordinary.</p></details></li><li><p>Parents tell children they may go to the meadows or along the road (Potter, 1902/2004).</p><details><summary>Is this plagiarism?</summary><p><strong>Yes.</strong> Swapping in synonyms (<em>meadows</em> for <em>fields</em>, <em>road</em> for <em>lane</em>) keeps Potter’s sentence structure. That’s not a paraphrase, even with a citation.</p></details></li><li><p>Guardians inform their offspring that they are permitted to enter the grassy expanses or proceed along the narrow thoroughfare (Potter, 1902/2004).</p><details><summary>Is this plagiarism?</summary><p><strong>Yes.</strong> Fancier synonyms don’t help. This is still Potter’s sentence with the words replaced one by one.</p></details></li><li><p>Parental delineation of permissible and impermissible territories may paradoxically heighten the salience of the prohibited space for the child (Potter, 1902/2004).</p><details><summary>Is this plagiarism?</summary><p><strong>No.</strong> This is a real paraphrase: it restates Potter’s point in new words and a new structure. But it’s so dense that it’s hard to read.</p></details></li><li><p>When a parent forbids one place and allows the rest, the forbidden place can become the one a child wants most (Potter, 1902/2004).</p><details><summary>Is this plagiarism?</summary><p><strong>No.</strong> This is a clear, accurate paraphrase in the writer’s own words, with a citation.</p></details></li></ol>
<h2 id="reference">The APA references</h2>
<p class="ref-entry">Plain Writing Act of 2010, Pub. L. No. 111-274, 124 Stat. 2861 (2010). <a href="https://www.govinfo.gov/content/pkg/PLAW-111publ274/html/PLAW-111publ274.htm">https://www.govinfo.gov/content/pkg/PLAW-111publ274/html/PLAW-111publ274.htm</a></p>
<p class="ref-entry">Potter, B. (2004). <em>The tale of Peter Rabbit</em>. Project Gutenberg. <a href="https://www.gutenberg.org/ebooks/14838">https://www.gutenberg.org/ebooks/14838</a> (Original work published 1902)</p>
<p>Both sources are in the public domain: the Plain Writing Act because it’s a U.S. federal law, and <em>Peter Rabbit</em> because its copyright has expired. You still have to cite it. Public domain means anyone may reuse it; it doesn’t mean you can pass it off as your own writing.</p>
<h2 id="practice">Practice</h2>
<ol class="questions">
<li>Explain in your own words the difference between a paraphrase and a disguised copy.</li>
<li>Find a paragraph from a source in your field. Write a paraphrase of it with an APA in-text citation and a reference entry.</li>
<li>When might a direct quotation be the better choice in technical writing? Give an example.</li>
</ol>
<h2 id="sources">Sources</h2>
<p>This chapter is adapted from my course presentation, <em>Technical Writing: The Art of Clarity</em>. The four-version comparison follows a model from Nancy Halligan’s <em>A Short Course on Writing Technical Reports</em> (<a href="http://www.technical-writing-course.com/">technical-writing-course.com</a>). The example source and all four versions are new to this chapter. The “Is this plagiarism?” exercise follows the format of Rosiana Azman and Stephen Fox’s presentation <em>Understanding Plagiarism … with Some Help from Dr. Seuss</em> (2013), which uses <em>Green Eggs and Ham</em>; this version uses a public-domain text instead.</p>
{BACK}'''
page("citing-sources-and-avoiding-plagiarism","Citing Sources and Avoiding Plagiarism","When and how to cite sources in technical writing, with four ways to use a source, from plagiarism to an effective paraphrase, and the APA reference.",cite)


# ---------------- Style ----------------
style=f"""{CR}<h1>Style in Technical Writing</h1>
<p class="lede">Style is how you say something: your word choices, sentence structure, tone, and voice. Two writers can share the same facts and still produce documents that feel completely different. In technical writing, the right style is the one that gets your reader to understand and act with the least effort.</p>
<div class="toc" role="navigation" aria-label="In this chapter"><p><strong>In this chapter</strong></p><ol>
<li><a href="#style">What style means</a></li><li><a href="#tone">Tone</a></li><li><a href="#sentences">Sentence structure</a></li><li><a href="#concise">Being concise</a></li><li><a href="#voice">Active and passive voice</a></li><li><a href="#inclusive">Inclusive language</a></li><li><a href="#plain">Plain language and Simplified Technical English</a></li><li><a href="#practice">Practice</a></li></ol></div>

<h2 id="style">What style means</h2>
<p>Every writer has a style, and every field has conventions. Academic style tends toward longer sentences, careful qualification, and a thesis developed over paragraphs. Technical style puts the main point first, uses shorter sentences and lists, and chooses the plainest word that is still precise. Neither is better; each fits its purpose. Your job is to recognize which situation you’re in and adjust.</p>

<h2 id="tone">Tone</h2>
<p>Tone is the writer’s attitude toward the subject and the reader, and it’s part of style. Readers pick up tone quickly, especially in email, so choose it on purpose.</p>
<div class="tablewrap"><table>
<caption>Common tones and when to use them</caption>
<thead><tr><th scope="col">Tone</th><th scope="col">Sounds like</th><th scope="col">Use it for</th></tr></thead>
<tbody>
<tr><th scope="row">Objective</th><td>Neutral, factual, no opinion</td><td>Reports, specifications, instructions</td></tr>
<tr><th scope="row">Authoritative</th><td>Confident and direct</td><td>Policies, safety procedures, requirements</td></tr>
<tr><th scope="row">Persuasive</th><td>Reasoned and focused on benefits</td><td>Proposals, recommendations, cover letters</td></tr>
<tr><th scope="row">Serious</th><td>Formal and careful</td><td>Bad news, incident reports, legal or financial matters</td></tr>
<tr><th scope="row">Friendly</th><td>Warm but still professional</td><td>Customer email, onboarding material, help articles</td></tr>
<tr><th scope="row">Encouraging</th><td>Positive and motivating</td><td>Training material, feedback, announcements</td></tr>
<tr><th scope="row">Casual</th><td>Relaxed and conversational</td><td>Quick messages to close colleagues; rarely in formal documents</td></tr>
</tbody></table></div>

<h2 id="sentences">Sentence structure</h2>
<p>English has four basic sentence types. Each is built from <em>clauses</em>: an independent clause can stand alone as a sentence, and a dependent clause can’t.</p>
<div class="tablewrap"><table>
<caption>The four sentence types</caption>
<thead><tr><th scope="col">Type</th><th scope="col">Structure</th><th scope="col">Example</th></tr></thead>
<tbody>
<tr><th scope="row">Simple</th><td>One independent clause</td><td>The server restarts at midnight.</td></tr>
<tr><th scope="row">Compound</th><td>Two independent clauses joined by a comma and a conjunction, or by a semicolon</td><td>The server restarts at midnight, and the backup runs at 1 a.m.</td></tr>
<tr><th scope="row">Complex</th><td>An independent clause plus at least one dependent clause</td><td>Because the server restarts at midnight, save your work before you leave.</td></tr>
<tr><th scope="row">Compound-complex</th><td>Two or more independent clauses plus at least one dependent clause</td><td>Because the server restarts at midnight, save your work before you leave, and check your files when you log in the next morning.</td></tr>
</tbody></table></div>
<p>Technical writing leans on simple and compound sentences because readers can absorb them in one pass. Complex sentences are useful for showing cause, condition, or timing (<em>because</em>, <em>if</em>, <em>when</em>), but put the main clause where readers find it quickly. Academic writing uses more complex and compound-complex sentences to show how ideas relate.</p>
<p>A few habits keep technical sentences readable:</p>
<ul>
<li><strong>Put the subject first.</strong> Let readers know who or what the sentence is about right away.</li>
<li><strong>Lead with the main clause.</strong> <em>Save your work before 11:45 p.m. if you’re still logged in</em> is easier to act on than burying the instruction at the end.</li>
<li><strong>Don’t start sentences with <em>it</em> when it’s unclear what <em>it</em> means</strong>, or with <em>there is</em>, <em>there are</em>, or <em>here is</em>. <em>There are three steps you need to complete</em> becomes <em>Complete three steps.</em></li>
<li><strong>Don’t string clauses together with <em>and</em> and <em>but</em>.</strong> If a sentence has three of them, split it.</li>
<li><strong>Vary sentence length, but keep it short and simple.</strong> A mix keeps writing from sounding robotic. See <a href="/technical-writing-the-art-of-clarity/#kiss">Keep it short and simple</a>.</li>
</ul>

<h2 id="concise">Being concise</h2>
<p>Every word should have a job. Use strong action verbs, and cut words that repeat or pad.</p>
<div class="tablewrap"><table class="words">
<caption>Wordy phrases and concise alternatives</caption>
<thead><tr><th scope="col">Wordy</th><th scope="col">Concise</th></tr></thead>
<tbody>
<tr><td>due to the fact that</td><td>because, since</td></tr>
<tr><td>at this point in time</td><td>now</td></tr>
<tr><td>the pool was round in shape</td><td>the pool was round</td></tr>
<tr><td>in my personal opinion</td><td>I recommend (or cut it)</td></tr>
<tr><td>make a decision</td><td>decide</td></tr>
<tr><td>conduct an investigation of</td><td>investigate</td></tr>
<tr><td>each and every</td><td>each, every</td></tr>
</tbody></table></div>
<p><em>Round</em> already describes a shape, so <em>in shape</em> adds nothing. And an opinion is always personal, so <em>personal</em> is redundant.</p>
<ul>
<li><strong>Avoid clichés and idioms.</strong> A cliché is an overused expression, such as <em>at the end of the day</em> or <em>think outside the box</em>. An idiom is a phrase whose meaning isn’t literal, such as <em>touch base</em> or <em>ballpark figure</em>. Both are vague, and idioms often confuse readers working in a second language.</li>
<li><strong>Avoid circumlocution,</strong> or talking around a point. <em>We are not in a position to be able to approve the request at this time</em> means <em>We can’t approve the request now.</em></li>
<li><strong>Separate fact from opinion.</strong> When you give a recommendation, own it: <em>I recommend</em> or <em>I suggest</em>. Avoid <em>I feel</em> and <em>I believe</em>, which sound unsure and invite readers to dismiss the point.</li>
</ul>

<h2 id="voice">Active and passive voice</h2>
<p>In <strong>active voice</strong>, the subject performs the action: <em>The committee approved the budget.</em> Use it by default; it’s shorter, clearer, and shows who is responsible.</p>
<p>In <strong>passive voice</strong>, the subject receives the action: <em>The budget was approved.</em> Use it when the actor is unknown or unimportant, when the action matters more than the actor (as in many lab reports), or when you need to be tactful (<em>An error was made in your bill</em>). For more examples, see <a href="/technical-writing-the-art-of-clarity/#active">Use active voice</a>.</p>

<h2 id="inclusive">Inclusive language</h2>
<p>Your audience may include people of any gender. Language that assumes otherwise can distract or alienate readers.</p>
<ul>
<li><strong>Use the plural when you can.</strong> <em>Employees should submit their timesheets</em> avoids the pronoun problem entirely.</li>
<li><strong>Use singular <em>they</em> for a person whose gender is unknown or irrelevant.</strong> <em>Each applicant should bring their ID.</em> APA style, which this course uses, endorses singular <em>they</em>. Some readers still notice it; rewriting in the plural is a good option when you want to avoid the debate.</li>
<li><strong>Use second person in instructions.</strong> <em>You</em> is clear and direct, and it sidesteps third-person pronouns.</li>
<li><strong>Avoid gendered titles and greetings.</strong> Use <em>Dear Hiring Committee</em> instead of <em>Dear Sir</em> or <em>Gentlemen</em>, and use <em>Ms.</em> rather than guessing <em>Miss</em> or <em>Mrs.</em> Choose neutral job titles such as <em>chair</em>, <em>firefighter</em>, and <em>server</em>.</li>
</ul>

<h2 id="plain">Plain language and Simplified Technical English</h2>
<p><strong>Plain language</strong> is writing your audience can understand the first time they read it. U.S. federal agencies are required to use it in documents for the public under the Plain Writing Act of 2010, and many businesses, health systems, and courts have adopted it too.</p>
<p><strong>Simplified Technical English</strong>, also called controlled English, goes further. It limits writers to an approved vocabulary, with one meaning per word, and to strict rules for sentence length and structure. The aerospace industry developed it so that maintenance manuals could be understood by technicians around the world, many of whom read English as a second language. Today it’s maintained as the ASD-STE100 specification and used well beyond aerospace.</p>

<h2 id="practice">Practice</h2>
<ol class="questions">
<li>Rewrite this sentence in an objective tone, then in a friendly tone: <em>Your request was denied because you missed the deadline.</em></li>
<li>Write one example of each sentence type about a task from your job or major.</li>
<li>Make this concise: <em>Due to the fact that the meeting room is small in size, it is my personal opinion that we should consider the option of moving the meeting.</em></li>
<li>Revise for inclusive language: <em>Each nurse should check his schedule before he leaves.</em></li>
<li>Find a cliché or idiom in an email or post you’ve read recently. How would a reader new to English interpret it?</li>
</ol>
<h2 id="sources">Sources and further reading</h2>
<p>This chapter is adapted from my course presentation, <em>Style in Technical Writing</em>.</p>
<ul class="refs">
<li>American Psychological Association. (2020). <em>Publication manual of the American Psychological Association</em> (7th ed.).</li>
<li>ASD. (n.d.). <em>ASD-STE100 Simplified Technical English</em>. <a href="https://www.asd-ste100.org/">https://www.asd-ste100.org/</a></li>
<li>Plain Writing Act of 2010, Pub. L. No. 111-274, 124 Stat. 2861 (2010).</li>
</ul>
{BACK}"""
page("style-in-technical-writing","Style in Technical Writing","Style, tone, sentence structure, conciseness, active and passive voice, inclusive language, plain language, and Simplified Technical English.",style)

# ---------------- Writing Instructions ----------------
pbj_bad='<p><strong>How to Make a Peanut Butter and Jelly Sandwich</strong></p><ol><li>Put peanut butter on bread.</li><li>Put jelly on bread.</li><li>Eat.</li></ol>'
pbj_good='<p><strong>How to Make a Peanut Butter and Jelly Sandwich</strong></p><p class="note">You’ll need: two slices of bread, peanut butter, jelly, a butter knife, and a plate.</p><ol><li>Place two slices of bread side by side on the plate.</li><li>Open the peanut butter jar.</li><li>Use the knife to spread about two tablespoons of peanut butter evenly over one slice.</li><li>Wipe the knife clean, then open the jelly jar.</li><li>Spread about two tablespoons of jelly over the other slice.</li><li>Place one slice on top of the other, spread sides facing in.</li><li>Close both jars.</li></ol>'
instr=f"""{CR}<h1>Writing Instructions</h1>
<p class="lede">Instructions tell a reader how to complete a task, one step at a time. They’re one of the most common technical documents, and one of the easiest to get wrong, because the writer already knows how to do the task and forgets what a beginner doesn’t know.</p>
<div class="toc" role="navigation" aria-label="In this chapter"><p><strong>In this chapter</strong></p><ol>
<li><a href="#detail">Why detail matters</a></li><li><a href="#process">Process explanations versus instructions</a></li><li><a href="#parts">Parts of a set of instructions</a></li><li><a href="#steps">Writing the steps</a></li><li><a href="#notices">Notes, cautions, and warnings</a></li><li><a href="#visuals">Visuals and screenshots</a></li><li><a href="#test">Testing your instructions</a></li><li><a href="#example">A short example</a></li><li><a href="#assignment">Assignment: Instructions</a></li></ol></div>

<h2 id="detail">Why detail matters</h2>
<p>A classic classroom exercise asks students to write instructions for making a peanut butter and jelly sandwich, and then has someone follow them exactly as written. Steps like “put peanut butter on bread” fall apart fast: Open the jar first? With what? How much? Which side of the bread?</p>
{pair(pbj_bad,pbj_good,"Not enough detail","Enough detail")}
<p>The second version names the materials, gives amounts, uses one action per step, and ends with the task finished. Scientists care about this for the same reason technical writers do: a procedure is only useful if someone else can repeat it and get the same result.</p>

<h2 id="process">Process explanations versus instructions</h2>
<p>Instructions and process explanations both describe a sequence of steps, but they do different jobs.</p>
<div class="tablewrap"><table>
<caption>Process explanations and instructions compared</caption>
<thead><tr><th scope="col"></th><th scope="col">Process explanation</th><th scope="col">Instructions</th></tr></thead>
<tbody>
<tr><th scope="row">Purpose</th><td>Helps readers understand how something was, is, or will be done</td><td>Helps readers do something themselves</td></tr>
<tr><th scope="row">Reader’s role</th><td>Learns; doesn’t perform the steps</td><td>Performs each step</td></tr>
<tr><th scope="row">Point of view</th><td>Third person and objective: <em>The lab technician centrifuges the sample.</em></td><td>Second person and imperative: <em>Centrifuge the sample.</em></td></tr>
<tr><th scope="row">Detail</th><td>Enough to understand the process, not to repeat it</td><td>Enough to complete every step without help</td></tr>
<tr><th scope="row">Examples</th><td>How a bill becomes law, how a hospital triages patients, how a vaccine is tested</td><td>How to reset a password, replace a filter, or file a claim</td></tr>
</tbody></table></div>
<p>Both work well in an <strong>ABC format</strong>:</p>
<ul>
<li><strong>Abstract:</strong> the purpose, a short overview, and any materials or requirements</li>
<li><strong>Body:</strong> the steps in chronological order</li>
<li><strong>Conclusion:</strong> what happens next, follow-up steps, and where to send questions</li>
</ul>
<p>For a process with steps that happen at the same time, or that branch depending on a decision, consider a flowchart.</p>
<h2 id="parts">Parts of a set of instructions</h2>
<dl class="qualities">
<dt>Title</dt><dd>Name the task, usually starting with “How to”: <em>How to Save a Google Doc as a PDF</em>.</dd>
<dt>Purpose</dt><dd>One or two sentences on why the task is useful and about how long it takes.</dd>
<dt>Audience</dt><dd>Say who the instructions are for and what they should already know, if anything.</dd>
<dt>Requirements</dt><dd>List the equipment, software, accounts, or files the reader needs before starting.</dd>
<dt>Warnings</dt><dd>Put anything that could cause harm, data loss, or cost before the step it applies to.</dd>
<dt>Steps</dt><dd>Numbered, in order, one action each.</dd>
<dt>Visuals</dt><dd>Screenshots, diagrams, or photos for steps that are hard to describe in words.</dd>
<dt>Wrap-up</dt><dd>What the reader should see when they’re done, plus troubleshooting tips and where to get help.</dd>
</dl>

<h2 id="steps">Writing the steps</h2>
<ul>
<li><strong>Do the task yourself first,</strong> and write down every step as you go, including the ones that feel too obvious to mention.</li>
<li><strong>Number the steps</strong> in the order the reader performs them.</li>
<li><strong>Give each step one action,</strong> and start it with an action verb: <em>Click</em>, <em>Select</em>, <em>Type</em>, <em>Open</em>.</li>
<li><strong>Use second person and the imperative mood.</strong> Write <em>Click Save</em>, not <em>The user should click Save</em>.</li>
<li><strong>Name interface elements exactly as they appear,</strong> and set them in bold: <em>Select <strong>File</strong> &gt; <strong>Download</strong></em>.</li>
<li><strong>Tell readers what should happen</strong> after important steps, so they know they’re on track: <em>A dialog box opens.</em></li>
<li><strong>Define terms</strong> your audience may not know, in parentheses within the step or in a short glossary: <em>Clear your cache (the temporary files your browser stores).</em></li>
<li><strong>Keep steps parallel.</strong> If one step starts with a verb, they all should.</li>
<li><strong>Group long procedures under task headings,</strong> such as <em>Installing the software</em> and <em>Setting up your account</em>.</li>
<li><strong>Avoid subjective words</strong> such as <em>simply</em>, <em>just</em>, and <em>easy</em>. What’s easy for you may not be for your reader, and the words make a struggling reader feel worse.</li>
</ul>

<h2 id="notices">Notes, cautions, and warnings</h2>
<p>Put notices before the step they apply to; a warning after the step comes too late. If a hazard applies to the whole task, put the notice at the start, before step one. Use the label that matches the risk, and use it consistently.</p>
<div class="tablewrap"><table>
<caption>Common notice labels</caption>
<thead><tr><th scope="col">Label</th><th scope="col">Use it when</th></tr></thead>
<tbody>
<tr><th scope="row">Note</th><td>The reader would benefit from extra information or a tip.</td></tr>
<tr><th scope="row">Caution</th><td>The reader could lose data, damage equipment, or suffer minor injury.</td></tr>
<tr><th scope="row">Warning</th><td>The reader could be seriously injured.</td></tr>
<tr><th scope="row">Danger</th><td>The reader will be killed or seriously injured if they don’t avoid the hazard.</td></tr>
</tbody></table></div>
<p>Instructions for online tasks rarely need <em>Warning</em> or <em>Danger</em>, but <em>Caution</em> comes up often: deleting files, changing account settings, or making a payment.</p>

<h2 id="visuals">Visuals and screenshots</h2>
<p>For software and online tasks, screenshots show readers exactly where to click. Make them work:</p>
<ul>
<li>Crop each screenshot to the part of the screen that matters.</li>
<li>Annotate it with an arrow, box, or highlight pointing to the button or field.</li>
<li>Place it right after the step it illustrates, and label it (<em>Figure 1. The Download menu</em>).</li>
<li>Remove personal information such as names, email addresses, and account numbers.</li>
<li>Add alt text that says what the image shows, so readers using screen readers still get the information.</li>
</ul>

<h2 id="test">Testing your instructions</h2>
<p>The only way to know whether instructions work is to watch someone use them. Ask a person from your intended audience, ideally someone who hasn’t done the task before, to follow your instructions exactly while you watch without helping. Note every place they pause, guess, or ask a question, then revise those steps.</p>

<h2 id="example">A short example</h2>
<div class="ex after"><p class="tag">Example</p>
<p><strong>How to Save a Google Doc as a PDF</strong></p>
<p><strong>Purpose:</strong> Many instructors and employers ask for files in PDF format, which looks the same on every device. This task takes about two minutes.</p>
<p><strong>You’ll need:</strong> A Google account and a document open in Google Docs.</p>
<ol>
<li><strong>STEP ONE:</strong> Open the document you want to save.</li>
<li><strong>STEP TWO:</strong> Click <strong>File</strong> in the menu bar at the top of the page.</li>
<li><strong>STEP THREE:</strong> Point to <strong>Download</strong>. A list of file types appears.</li>
<li><strong>STEP FOUR:</strong> Click <strong>PDF Document (.pdf)</strong>. The PDF downloads to your computer.</li>
<li><strong>STEP FIVE:</strong> Open your <strong>Downloads</strong> folder and check that the file opens and looks correct.</li>
</ol>
<p><strong>Need help?</strong> If the file doesn’t download, check whether your browser blocked the download, or see Google’s Docs Editors Help Center.</p>
</div>

<h2 id="assignment">Assignment: Instructions</h2>
<div class="ex"><p class="tag">Assignment</p>
<p>Write instructions, three to five pages long including visuals, for completing a task in an online environment. Your audience is a general, nontechnical reader. Possible topics include creating a webpage, setting up a programming template, downloading and installing software, using a research database, or scanning files or websites for viruses.</p>
<p>Your instructions must include:</p>
<ol>
<li>A purpose statement: why these instructions are useful and about how long the task takes.</li>
<li>A list of required equipment or programs, and any warnings.</li>
<li>Numbered steps in bold (for example, <strong>STEP ONE:</strong>), each limited to one action.</li>
<li>At least two clear visuals, such as annotated screenshots.</li>
<li>Definitions of any terms a general audience may not know.</li>
<li>Follow-up or contact information at the end.</li>
</ol>
<p>Perform the task yourself as you write, and test your instructions with someone from a general audience before you submit them. Format the document in Times New Roman, 12-point, and cite any sources in APA or MLA style.</p>
</div>
<h2 id="sources">Sources and further reading</h2>
<p>This chapter is adapted from my course presentation <em>Process Explanations and Instructions</em> and my materials for the Instructions assignment. The peanut butter and jelly exercise is a long-standing classroom activity; Science Buddies offers a version, <a href="https://www.scientificamerican.com/article/robot-make-me-a-sandwich/">“Robot, Make Me a Sandwich!”</a>, published with <em>Scientific American</em>. The notice labels follow the signal words used in the ANSI Z535 safety-sign standards.</p>
{BACK}"""
page("writing-instructions","Writing Instructions","How to write clear, testable instructions: parts of a set of instructions, writing steps, notices, screenshots, testing, an example, and the Instructions assignment.",instr)


# ---------------- Lab: Canva logo ----------------
canva_steps="""<p><strong>How to make a logo in Canva.</strong> Following these instructions will allow you to customize a logo for your organization with Canva.</p>
<p><strong>Creating a free account</strong> – if you already have an account, you can skip to “Logging In”</p>
<p>Step 1: Go to canva.com<br>Step 2: Select “Sign Up”<br>Step 3: Choose how you want to sign up<br>Step 4: Input your account details</p>
<p>Note: If using email, you will need to retrieve a code from your email to verify your account on the next screen.</p>
<p><strong>Logging In</strong></p>
<p>Step 1: Select “Login”<br>Step 2: Select how you signed up</p>
<p>If it is your first time signing on, you may need to select some options regarding why you are using Canva. They will also ask if you want to start a free trial. You can skip this.</p>
<p><strong>Creating a Logo</strong></p>
<p>Step 1: Type ‘logo’ into the search bar<br>Step 2: Hit enter</p>
<p>There will be several sample logos to choose from. Several of the options are available of the free account. These are the ones that do not say ‘pro’ or have a ‘$.’</p>
<p><strong>Filter for free options</strong></p>
<p>Step 1: Select ‘All Filters.’<br>Step 2: In the window that popped up, scroll down until you see ‘price’<br>Step 3: Select the square that says ‘Free’<br>Step 4: Select the purple button ‘Apply’<br>Step 5: Select the logo option that you like the best.</p>
<p><strong>Customize the Logo</strong></p>
<p>After selecting the logo, a window will appear.</p>
<p>Step 1: Select the purple button that says ‘Customize this template’<br>Step 2: Select the name or initial of the company by double-clicking on the text<br>Step 3: Type the new name or initial<br>Step 4: Adjust sizing if needed by selecting the object and dragging the corner<br>Step 5: Adjust options such as color or font by highlighting the object and selecting options from the tool bar<br>Step 6: Add or subtract objects by selecting the object and pressing delete or selecting ‘elements’ from the left took bar, and selecting the element you want to insert</p>
<p><strong>Downloading your logo</strong></p>
<p>Step 1: Select the button ‘Share’<br>Step 2: Select ‘download’<br>You can choose JPG or PNG<br>Step 3: Select the purple button ‘download’</p>
<p>Congratulations. You have successfully created an organizational logo. If you have any trouble with using Canva, you can consult the resources from the Canva help center below:</p>
<p>For help with your account: <a href="https://www.canva.com/help/account-settings/">canva.com/help/account-settings</a><br>For design help: <a href="https://www.canva.com/help/editing-and-designing/">canva.com/help/editing-and-designing</a><br>For help downloading: <a href="https://www.canva.com/help/downloading-saving-and-sharing/">canva.com/help/downloading-saving-and-sharing</a></p>"""
notice=[
("Purpose and audience","The opening says what you’ll make, but not why a logo is useful, who the instructions are for, or how long the task takes."),
("Requirements","There’s no list of what you need first: a device with a web browser, an email address or Google account, and a business name in mind."),
("Step numbering","Numbering restarts at Step 1 in every section, so “Step 2” could mean any of five different steps. Numbering straight through, or labeling sections clearly, would help readers keep their place."),
("One action per step","Step 6 under <em>Customize the Logo</em> packs several actions and two different tasks (deleting and adding objects) into one step."),
("Vague steps","“Choose how you want to sign up” and “Input your account details” don’t tell a beginner what the options are or which to pick."),
("Proofreading","Typos such as “left took bar” and “available of the free account” make readers stop and guess."),
("Interface changes","Software changes often. If Canva has moved a button or renamed a menu since these were written, every step after that point fails. Good instructions note the date or version they were tested on."),
("What works","The sections follow the order of the task, the skip-ahead note for existing users saves time, the tip about filtering for free templates heads off a common problem, and the help links at the end give readers somewhere to go when they get stuck."),
]
nt='<dl class="qualities">'+"".join(f"<dt>{a}</dt><dd>{b}</dd>" for a,b in notice)+'</dl>'
lab=f"""{CR}<h1>Lab: Following Someone Else’s Instructions</h1>
<p class="lede">The fastest way to learn what makes instructions work is to follow a set that someone else wrote and notice where you get stuck. In this lab, you’ll use a set of instructions I wrote for this activity to make a logo in Canva, a free online design tool, and then reflect on the experience.</p>
<aside class="callout"><div class="kg-callout-text"><strong>Self-check.</strong> This lab is for your own practice. Your logo doesn’t have to be good; what matters is what you notice about the instructions. If you get stuck and can’t finish, that’s useful too: note where and why.</div></aside>
<h2 id="task">Your task</h2>
<ol>
<li>Follow the instructions below to create a logo for a real or fictional business. Choose the business carefully; you can reuse it in later assignments.</li>
<li>Download or screenshot your logo.</li>
<li>As you work, jot down every place you hesitated, guessed, or had to look something up.</li>
<li>Answer the reflection questions.</li>
</ol>
<h2 id="instructions">The instructions</h2>
<p>I wrote these instructions for this lab. They’re reproduced as written, including their errors, so you can evaluate them.</p>
<div class="ex specimen"><p class="tag">Instructions to evaluate</p>{canva_steps}</div>
<h2 id="reflect">Reflect</h2>
<ol class="questions">
<li>Were you able to make your logo? If not, where did you stop, and what would have helped?</li>
<li>What made these instructions easy to follow?</li>
<li>What made them hard to follow?</li>
<li>What would you change to improve them?</li>
<li>Who do these instructions seem written for? Were they a good fit for you, or would they suit a different group of users better?</li>
</ol>
<p>Write your answers in your own words, from your own experience. The point is to sharpen your eye for instructions before you write your own.</p>
<details><summary>Check your thinking: what a careful reader might notice</summary>{nt}</details>
<p>Ready to write your own? See <a href="/writing-instructions/">Writing Instructions</a>.</p>
<h2 id="sources">Credits</h2>
<p>Canva is a trademark of Canva Pty Ltd. This lab is not affiliated with or endorsed by Canva. Help-center links point to Canva’s own documentation.</p>
{BACK}"""
page("lab-following-instructions","Lab: Following Someone Else’s Instructions","A self-check lab: follow a set of instructions to make a logo in Canva, then reflect on what made them clear or confusing.",lab)


# ---------------- Lab: Elevator pitch ----------------
pitch=f"""{CR}<h1>Lab: Your Elevator Pitch</h1>
<p class="lede">An elevator pitch is a short introduction, about 30 to 60 seconds, that tells someone who you are, what you do, and what you’re looking for. The name comes from the idea that you could deliver it to someone during a short elevator ride. You’ll use one at career fairs, networking events, interviews (“Tell me about yourself”), and the first day of class.</p>
<aside class="callout"><div class="kg-callout-text"><strong>Self-check.</strong> Record a short video of your pitch and use the checklist below to review it. If your class shares pitches, watching your classmates’ is a good way to meet them and pick up ideas.</div></aside>
<h2 id="structure">A simple structure</h2>
<ol class="checklist">
<li><strong>Who you are:</strong> your name, plus your program, job, or field.</li>
<li><strong>What you do or want to do:</strong> the work you’re training for or the problem you like to solve.</li>
<li><strong>Something specific:</strong> one skill, experience, or accomplishment that makes you memorable.</li>
<li><strong>What you’re looking for:</strong> an internship, a job, a connection, advice, or simply to get to know classmates.</li>
</ol>
{box("Example",'<p>Hi, I’m Jordan Lee. I’m in the respiratory therapy program, and I’m especially interested in pediatric care. Last summer I volunteered at a children’s asthma camp, where I helped campers learn to use their inhalers correctly, and that’s when I knew I’d picked the right field. I’m looking for a clinical rotation with a pediatric team next fall, so I’d love to hear about your experience at the hospital.</p><p class="count">About 75 words, or 30 seconds spoken</p>',"after")}
<h2 id="tips">Tips</h2>
<ul>
<li><strong>Write it, then say it out loud.</strong> Spoken language uses shorter sentences than written language. Revise anything you stumble over.</li>
<li><strong>Cut jargon</strong> unless you know your listener shares it.</li>
<li><strong>Practice until it sounds natural, not memorized.</strong></li>
<li><strong>Adapt it</strong> for different listeners: a recruiter, a professor, a classmate.</li>
<li><strong>When you record,</strong> face a light source, frame your head and shoulders, use a quiet room, and turn on captions if your video platform offers them.</li>
</ul>
<h2 id="check">Check your pitch</h2>
<ol class="questions">
<li>Is it under 60 seconds?</li>
<li>Would a listener remember one specific thing about you?</li>
<li>Is it clear what you’re looking for?</li>
<li>Did you speak clearly, at a comfortable pace, and look at the camera?</li>
<li>What would you change for a different listener?</li>
</ol>
{BACK}"""
page("lab-elevator-pitch","Lab: Your Elevator Pitch","A self-check lab: plan, practice, and record a 30- to 60-second elevator pitch, with a structure, an example, and a checklist.",pitch)

# ---------------- Style guide ----------------
sg=f"""{CR}<h1>Building Your Own Style Guide</h1>
<p class="lede">A style guide is a set of rules a writer or organization follows so that documents are consistent: how to format dates and numbers, which terms to use, when to capitalize, how to cite sources. Companies, newsrooms, publishers, and software teams all keep one. In this course, you’ll build your own and use it on your major assignments.</p>
<h2 id="why">Why keep a style guide?</h2>
<ul>
<li><strong>Consistency.</strong> Readers trust documents that handle the same thing the same way every time.</li>
<li><strong>Speed.</strong> You decide once whether it’s <em>email</em> or <em>e-mail</em>, and stop re-deciding.</li>
<li><strong>Teamwork.</strong> When several people write one document, a shared guide makes it sound like one voice.</li>
<li><strong>Your career.</strong> Learning the conventions of your field now, such as units, abbreviations, and terminology, makes you more credible later.</li>
</ul>
<h2 id="examples">Style guides you can learn from</h2>
<ul>
<li><a href="https://apastyle.apa.org/">APA Style</a>: psychology, education, nursing, and many social sciences</li>
<li><a href="https://www.chicagomanualofstyle.org/">The Chicago Manual of Style</a>: publishing and history</li>
<li><a href="https://learn.microsoft.com/en-us/style-guide/welcome/">Microsoft Writing Style Guide</a>: software and user interfaces</li>
<li><a href="https://developers.google.com/style">Google developer documentation style guide</a>: technical documentation</li>
<li><a href="https://digital.gov/guides/plain-language">Federal plain language guidelines</a>: writing for the public</li>
</ul>
<h2 id="two-parts">Your style guide has two parts</h2>
<dl class="qualities">
<dt>Conventions</dt><dd>Rules for writing in your field or future workplace: terminology, abbreviations, numbers and units, formatting, citation style, and tone.</dd>
<dt>Weekly takeaways</dt><dd>Each week, a short entry on what you learned and how it applies to the work you actually do.</dd>
</dl>
<h2 id="start">Getting started</h2>
<p>Start with these headings and add to each one as the course goes on:</p>
{box("Starter template",'<ol><li><strong>Audience and purpose:</strong> who reads documents in my field, and what they need</li><li><strong>Tone:</strong> how formal, and when</li><li><strong>Word choice:</strong> preferred terms, terms to avoid, and jargon to define</li><li><strong>Numbers, dates, and units</strong></li><li><strong>Abbreviations and acronyms</strong></li><li><strong>Capitalization and punctuation</strong> decisions, such as the serial comma</li><li><strong>Formatting:</strong> headings, lists, fonts, and visuals</li><li><strong>Citation style</strong></li><li><strong>Weekly notes</strong></li></ol>',"after")}
<aside class="callout"><div class="kg-callout-text"><strong>Save as you go.</strong> If you write your style guide in an online tool, save your progress at the end of every session, and keep a copy for yourself. Some browser-based tools lose your work if you switch browsers or clear your cache and cookies.</div></aside>
<h2 id="weekly">Weekly entries</h2>
<p>Keep your style guide as one continuous document for the whole term; don’t start a new one each week. Each week, add a dated entry with both halves: the conventions you added or revised, and your takeaway from that week.</p>
{box("Sample weekly entry",'<p><strong>Week 4 · September 22</strong></p><p><strong>Conventions added or revised</strong></p><ul><li>Numbers: spell out one through nine; use numerals for 10 and up, and always for measurements (5 mL).</li><li>Lists: start every item with a verb when the list gives directions.</li><li>Fonts: one sans-serif font for headings, one serif font for body text.</li></ul><p><strong>Takeaway</strong></p><p>This week’s work on visual design made me realize that the patient handouts at my clinical site are walls of text. In my field, readers are often anxious or in a hurry, so white space and short lists aren’t decoration; they’re how people actually find the instructions they need.</p>',"specimen")}
<h2 id="assignment">Assignment: Style Guide</h2>
<div class="ex"><p class="tag">Assignment</p>
<p>Build a personal style guide across the entire term. It does two jobs: it records the writing conventions you adopt for your field, and it captures what you take away each week about how the course content applies to the work you actually do.</p>
<ul><li>Add a dated weekly entry with both halves, and submit the current version each week.</li><li>Keep it as one continuous document all term.</li><li>At the end of the term, compile your entries into a final, organized style guide.</li></ul></div>
<h2 id="practice">Practice</h2>
<ol class="questions">
<li>Find a style guide used in your field or by a company you’d like to work for. Name three rules it sets.</li>
<li>Look at a document you wrote recently. Find one thing you handled inconsistently, and write a rule for it.</li>
</ol>
{BACK}"""
page("building-your-own-style-guide","Building Your Own Style Guide","What a style guide is, why writers keep one, examples to learn from, and a starter template for your own.",sg)


# ---------------- Lab: two audiences ----------------
aud=f"""{CR}<h1>Lab: Instructions for Two Audiences</h1>
<p class="lede">Did you know that peanut butter and jelly sandwiches are mostly an American thing? In many other countries, children grow up eating other foods, and plenty of people have never tried a PB&amp;J, let alone made one. In this lab, you’ll write instructions for the same task twice, for two very different readers.</p>
<aside class="callout"><div class="kg-callout-text"><strong>Self-check.</strong> Write both outlines first, then open the “Check your thinking” panel at the end and compare.</div></aside>
<h2 id="audiences">Your two audiences</h2>
<dl class="qualities">
<dt>An alien</dt><dd>Your reader has never encountered human food and doesn’t understand Earth-based concepts. They know nothing about our ingredients, tools, or cooking methods.</dd>
<dt>A Brit</dt><dd>Your reader knows how to make a sandwich but has never made, or eaten, a peanut butter and jelly sandwich. They don’t need basic kitchen instructions; they want clear, efficient steps.</dd>
</dl>
<h2 id="task">Your task</h2>
<p>Create an outline of instructions for each audience, clearly separated, with headings and subheadings. Title each one <em>Creating a Peanut Butter and Jelly Sandwich: Instructions for [an Alien / a Brit]</em>, and include:</p>
<ol>
<li><strong>Introduction:</strong> the purpose of the instructions and any background this reader needs.</li>
<li><strong>Step-by-step instructions:</strong>
<ul><li><em>For the alien,</em> describe every ingredient, tool, and process, and use analogies or comparisons to explain unfamiliar ideas.</li>
<li><em>For the Brit,</em> keep steps concise, skip the basics, and focus on what’s different about this sandwich, with any practical tips.</li></ul></li>
<li><strong>Visuals (optional):</strong> diagrams or illustrations, especially for the alien.</li>
<li><strong>Safety and warnings,</strong> written at the right level for each reader.</li>
<li><strong>Conclusion:</strong> a summary of key points and any final tips.</li>
</ol>
<h2 id="criteria">What makes each outline strong</h2>
<ul>
<li><strong>Alien:</strong> clear explanations, creative analogies, and complete information for a reader who knows nothing.</li>
<li><strong>Brit:</strong> precise, efficient steps with practical tips and no redundant detail.</li>
</ul>
<details><summary>Check your thinking: what changes between the two audiences</summary>
<dl class="qualities">
<dt>Vocabulary</dt><dd>For the alien, every noun needs a definition: <em>bread</em>, <em>slice</em>, <em>jar</em>, <em>knife</em>, even <em>eat</em>. For the Brit, one word does: in British English, <em>jelly</em> usually means a wobbly gelatin dessert, and what Americans call jelly is close to what Brits call <em>jam</em>. Saying so up front prevents a very strange sandwich.</dd>
<dt>Analogies</dt><dd>Analogies help the alien and would only slow the Brit down. Compare ingredients to things the alien might plausibly know, such as textures, colors, and materials, and stay consistent once you pick a comparison.</dd>
<dt>Level of detail</dt><dd>The alien needs steps like opening the jar, which way to turn the lid, and which part of the knife to hold. The Brit needs perhaps five steps, plus tips such as spreading peanut butter on both slices so the jelly doesn’t soak into the bread.</dd>
<dt>Warnings</dt><dd>Both readers need to know about peanut allergies, which can be severe. The alien also needs to know that knives are sharp, which end to hold, and that the jar and lid are not food.</dd>
<dt>Length</dt><dd>The alien outline should be several times longer than the Brit outline. If yours are close in length, one of them is probably pitched at the wrong reader.</dd>
</dl>
<div class="pair"><div class="ex specimen"><p class="tag">For the alien</p><p><strong>Step 3.</strong> Pick up the <em>knife</em>, a flat metal tool about as long as your hand. Hold it by the thick, rounded end (the handle). The thin, flat end (the blade) is what you will use to move the peanut butter.</p></div><div class="ex specimen"><p class="tag">For the Brit</p><p><strong>Step 3.</strong> Spread a thin layer of peanut butter on both slices. It acts as a barrier and keeps the jam from making the bread soggy.</p></div></div>
</details>
<p>For more on adapting to your reader, see <a href="/technical-writing-the-art-of-clarity/#audience">Know your audience</a> and <a href="/writing-instructions/">Writing Instructions</a>.</p>
{BACK}"""
page("lab-instructions-for-two-audiences","Lab: Instructions for Two Audiences","A self-check lab: outline instructions for making a peanut butter and jelly sandwich for an alien and for a Brit, then compare how audience changes your writing.",aud)


# ---------------- Document design ----------------
def bars(vals,ymin,ymax,title,desc):
    W,H,pl,pb,pt=300,190,40,26,14; n=len(vals); bw=(W-pl-20)/n
    out=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="t{ymin} d{ymin}" class="chart"><title id="t{ymin}">{title}</title><desc id="d{ymin}">{desc}</desc>']
    for k in range(5):
        v=ymin+(ymax-ymin)*k/4; y=H-pb-(H-pb-pt)*k/4
        out.append(f'<line x1="{pl}" x2="{W-10}" y1="{y:.1f}" y2="{y:.1f}" class="grid"/><text x="{pl-6}" y="{y+4:.1f}" text-anchor="end" class="lab">{v:g}</text>')
    for k,(lab,v) in enumerate(vals):
        h=(H-pb-pt)*(v-ymin)/(ymax-ymin); x=pl+10+k*bw
        out.append(f'<rect x="{x:.1f}" y="{H-pb-h:.1f}" width="{bw-20:.1f}" height="{h:.1f}" class="bar"/><text x="{x+(bw-20)/2:.1f}" y="{H-8}" text-anchor="middle" class="lab">{lab}</text>')
    return "".join(out)+"</svg>"
V=[("2023",48),("2024",50),("2025",52)]
chart_bad=bars(V,46,52,"Truncated axis","Bar chart with the vertical axis starting at 46, which makes a rise from 48 to 52 look like the bars quadrupled.")
chart_good=bars(V,0,60,"Axis from zero","The same data with the vertical axis starting at zero, showing a modest rise from 48 to 52.")
dd=f"""{CR}<h1>Document Design and Visuals</h1>
<p class="lede">Readers decide whether a document looks easy or hard before they read a word. Design choices such as white space, headings, lists, fonts, color, and graphics shape that first impression, and they determine how quickly readers can find what they need.</p>
<div class="toc" role="navigation" aria-label="In this chapter"><p><strong>In this chapter</strong></p><ol>
<li><a href="#white">White space</a></li><li><a href="#layout">Margins, spacing, and paragraphs</a></li><li><a href="#lists">Lists</a></li><li><a href="#fonts">Fonts</a></li><li><a href="#color">Color</a></li><li><a href="#graphics">Graphics</a></li><li><a href="#types">Choosing the right graphic</a></li><li><a href="#misuse">Misleading graphics</a></li><li><a href="#practice">Practice</a></li></ol></div>
<h2 id="white">White space</h2>
<p>White space is any part of the page without text or images: margins, the space between paragraphs, the room around headings and graphics. It isn’t wasted space. It groups related information, separates unrelated information, and gives the reader’s eye a place to rest. A page crammed edge to edge looks like work before anyone starts reading.</p>
<h2 id="layout">Margins, spacing, and paragraphs</h2>
<ul>
<li><strong>Margins:</strong> 1 to 1.5 inches on all sides.</li>
<li><strong>Headings:</strong> place headings and subheadings at the left margin, with more space above a heading than below it, so it clearly belongs to the text that follows. A thin rule (line) above a major heading can help separate sections.</li>
<li><strong>Line spacing:</strong> single-space short documents such as letters, memos, and short reports, and add a blank line between paragraphs instead of indenting.</li>
<li><strong>Paragraphs:</strong> one topic per paragraph, and in technical writing, usually no more than ten sentences, often far fewer.</li>
</ul>
<h2 id="lists">Lists</h2>
<p>Lists pull important points out of paragraphs so readers can see and scan them.</p>
<ul>
<li><strong>Keep lists short,</strong> about five to nine items. Break longer lists into groups under subheadings.</li>
<li><strong>Use numbers</strong> when order matters, as in steps, or when readers need to refer to items by number. Use bullets otherwise.</li>
<li><strong>Make items parallel.</strong> Start every item with the same part of speech and use the same grammatical form. <em>Install the software, create an account, sign in</em> is parallel; <em>Install the software, account creation, then you sign in</em> is not.</li>
<li><strong>Fragments are fine in lists,</strong> as long as you treat every item the same way.</li>
<li><strong>Indent lists and use hanging bullets or numbers,</strong> so wrapped lines line up under the text, not under the bullet.</li>
<li><strong>Be consistent</strong> with capitalization and end punctuation.</li>
</ul>
<h2 id="fonts">Fonts</h2>
<ul>
<li>Use 10- to 12-point type for body text. Assignments in this course use 12-point.</li>
<li>Headings may use a different font from body text, which helps them stand out.</li>
<li>Limit a document to two fonts, and use bold and italics sparingly.</li>
<li>Avoid novelty and script fonts for anything people need to read; they’re hard to read and look unprofessional.</li>
</ul>
<h2 id="color">Color</h2>
<p>Before adding color, consider:</p>
<ul>
<li><strong>Purpose.</strong> Color should do a job: highlight a warning, group related items, or match an organization’s brand.</li>
<li><strong>Cost and output.</strong> Color printing costs more, and many documents get printed or photocopied in black and white. Check that yours still works in grayscale.</li>
<li><strong>Culture.</strong> Colors carry different meanings in different cultures. White is associated with weddings in some places and with mourning in others; red can signal danger, luck, or celebration.</li>
<li><strong>Accessibility.</strong> Red-green color vision deficiency affects about 1 in 12 men of Northern European ancestry. Never use color as the only way to convey meaning, and keep strong contrast between text and background.</li>
</ul>
<h2 id="graphics">Graphics</h2>
<p>Every graphic should earn its place. Ask three questions:</p>
<ol>
<li><strong>Purpose:</strong> Does it help the reader understand something faster or better than text alone?</li>
<li><strong>Accuracy:</strong> Is the data correct, and does the graphic represent it honestly?</li>
<li><strong>Credit:</strong> If you didn’t create it, or the data came from somewhere else, have you cited the source?</li>
</ol>
<p>Then place it well:</p>
<ul>
<li>Put the graphic on the same page as the text that refers to it, right after the first reference, when you can.</li>
<li>Put a complex graphic on the facing page, or in an appendix if readers only need it for reference.</li>
<li>Refer to every graphic in your text (<em>see Figure 2</em>), and give it a number, a title, and a caption.</li>
<li>Leave white space around it, and don’t crowd several graphics together.</li>
<li>Add alt text to every graphic in a digital document.</li>
</ul>
<h2 id="types">Choosing the right graphic</h2>
<div class="tablewrap"><table>
<caption>Six common types of graphics</caption>
<thead><tr><th scope="col">Type</th><th scope="col">Best for</th><th scope="col">Tips</th></tr></thead>
<tbody>
<tr><th scope="row">Table</th><td>Exact values and comparisons across several categories</td><td>Label rows and columns clearly; keep it as simple as the data allows.</td></tr>
<tr><th scope="row">Pie chart</th><td>Parts of a whole, such as percentages of a budget</td><td>Use few slices; start at 12 o’clock and arrange slices clockwise from largest to smallest.</td></tr>
<tr><th scope="row">Bar chart</th><td>Comparing amounts across categories</td><td>Limit the number of bars; keep bar width and spacing equal; start the axis at zero.</td></tr>
<tr><th scope="row">Line chart</th><td>Trends over time</td><td>Use few lines and label each one directly.</td></tr>
<tr><th scope="row">Flowchart</th><td>Processes, decisions, and sequences</td><td>Use standard shapes and arrows that flow in one direction.</td></tr>
<tr><th scope="row">Technical drawing or photo</th><td>Showing what something looks like or how parts fit together, especially in instructions</td><td>Label parts and crop out distractions.</td></tr>
</tbody></table></div>
<h2 id="misuse">Misleading graphics</h2>
<p>A graphic can be accurate and still mislead. Common problems include an axis that doesn’t start at zero, distorted 3D effects, uneven scales, and leaving out data that doesn’t fit the story. Both charts below show the same hypothetical numbers.</p>
<div class="pair"><figure class="ex before"><p class="tag">Misleading</p>{chart_bad}<figcaption>The axis starts at 46, so a rise from 48 to 52 looks enormous.</figcaption></figure>
<figure class="ex after"><p class="tag">Honest</p>{chart_good}<figcaption>The axis starts at zero, so the rise looks as modest as it is.</figcaption></figure></div>
<h2 id="practice">Practice</h2>
<ol class="questions">
<li>Find a flyer, form, or web page that feels cluttered. Name two design changes that would make it easier to read.</li>
<li>Rewrite this list so it’s parallel: <em>Checking the oil; replace the filter; the tires should be rotated.</em></li>
<li>Which type of graphic would you use to show (a) the steps to apply for financial aid, (b) monthly enrollment over five years, (c) how a scholarship fund is divided?</li>
<li>Print a page of your own writing in grayscale. Does anything you marked with color lose its meaning?</li>
</ol>
<h2 id="sources">Sources</h2>
<p>This chapter is adapted from my course presentation <em>Visual Design</em>. </p>
<ul class="refs"><li>MedlinePlus Genetics. (n.d.). <em>Color vision deficiency</em>. National Library of Medicine. <a href="https://medlineplus.gov/genetics/condition/color-vision-deficiency/">https://medlineplus.gov/genetics/condition/color-vision-deficiency/</a></li></ul>
{BACK}"""
page("document-design-and-visuals","Document Design and Visuals","White space, layout, lists, fonts, color, graphics, choosing the right chart, and spotting misleading graphics.",dd)

# ---------------- Brochure ----------------
panels=('<figure class="trifold" aria-label="Tri-fold brochure panel layout">'
'<div class="side"><p class="sidelabel">Outside (printed side 1)</p><div class="row3"><div><b>5</b>Back flap: testimonials, coupons</div><div><b>6</b>Back: contact information, map, sources</div><div class="cover"><b>1</b>Front cover: the hook</div></div></div>'
'<div class="side"><p class="sidelabel">Inside (printed side 2)</p><div class="row3"><div><b>2</b>Overview and FAQ</div><div><b>3</b>Details</div><div><b>4</b>Details</div></div></div>'
'<figcaption>Panel layout for a tri-fold brochure printed on landscape letter paper. Panel 1 is on the right of the outside sheet, so it becomes the front when the brochure is folded.</figcaption></figure>')
br=f"""{CR}<h1>Designing a Brochure</h1>
<p class="lede">A brochure has to win a reader’s attention in seconds, then deliver information in small, well-organized pieces. That makes it a good place to practice everything in <a href="/document-design-and-visuals/">Document Design and Visuals</a>: white space, headings, lists, color, and graphics, all working together to persuade.</p>
<h2 id="topic">1. Narrow your topic</h2>
<p>Cover one product or service per brochure. A brochure that tries to cover everything ends up saying nothing memorable.</p>
<h2 id="reader">2. Put yourself in your reader’s shoes</h2>
<ul>
<li>Identify your target audience. For most brochures, including the course assignment, that’s a general public audience.</li>
<li>Choose a tone that sells without overwhelming.</li>
<li>Don’t talk over your readers’ heads, and don’t insult their intelligence.</li>
</ul>
<h2 id="benefits">3. Stress the benefits</h2>
<ul>
<li>Lead with what the product or service does for the reader.</li>
<li>Give evidence quickly, and cut anything that isn’t relevant.</li>
<li>Consider a FAQ section; it answers questions before readers have to ask.</li>
<li>Include a logo, a short blurb about the company, and who to contact. If you didn’t create the logo, cite it.</li>
</ul>
<h2 id="layout">4. Set up the layout</h2>
<p>A tri-fold brochure is one sheet of landscape paper, printed on both sides and folded into thirds, which gives you six panels.</p>
{panels}
<dl class="qualities">
<dt>Panel 1</dt><dd>The front cover. This is your hook: a strong visual and a few words that make someone pick the brochure up.</dd>
<dt>Panel 2</dt><dd>The first inside panel. Give a broad overview; a FAQ works well here.</dd>
<dt>Panels 3 and 4</dt><dd>The rest of the inside. Go into detail and explain.</dd>
<dt>Panel 5</dt><dd>The back flap. Use it for testimonials or coupons. Cite any testimonial from an outside source.</dd>
<dt>Panel 6</dt><dd>The middle of the back. Put contact information here, such as phone, email, website, and a map, plus your source citations.</dd>
</dl>
<h2 id="space">5. Make the most of your space</h2>
<ul>
<li>Don’t write too much, and don’t shrink the text to fit more in. Too much text scares readers off.</li>
<li>Let pictures and graphs do some of the work, with a few words to explain them.</li>
<li>Use headings that stand out to break up each panel.</li>
</ul>
<h2 id="hints">6. Final checks</h2>
<ul>
<li>Avoid industry jargon and buzzwords.</li>
<li>Keep sentences short.</li>
<li>Remember your goal: persuade the reader to try the product or service.</li>
<li>Proofread for spelling and grammar, then print a test copy and fold it, to make sure every panel lands where you expect.</li>
</ul>
<h2 id="templates">7. Using a template</h2>
<p>In Microsoft Word, go to <strong>File</strong> &gt; <strong>New</strong> and search for <em>brochure</em>. Microsoft Publisher also has brochure templates. Replace the sample pictures (<strong>Insert</strong> &gt; <strong>Pictures</strong>) and all of the sample text.</p>
<aside class="callout"><div class="kg-callout-text"><strong>Note:</strong> A template doesn’t guarantee good design. Check every panel against the principles in this chapter, and change what doesn’t work.</div></aside>
<h2 id="assignment">Assignment: Visual Design</h2>
<div class="ex"><p class="tag">Assignment</p>
<p>Create a two-page, six-panel brochure that promotes a product or service to a public audience. The product or service can be real or one you invent.</p>
<ul>
<li>Select, create, and use visual design elements appropriately.</li>
<li>Include at least one graphic or table that you created yourself.</li>
<li>Give visual elements appropriate headings and captions.</li>
<li>Cite all images, visual elements, and information from other sources in APA or MLA style on panel six.</li>
<li>Use a Word brochure template, or build your own with Word’s landscape and column features or Microsoft Publisher.</li>
</ul></div>
<h2 id="selfcheck">Self-check</h2>
<ol class="questions">
<li>Would someone pick up your brochure based on the cover alone?</li>
<li>Can a reader find the main benefit in five seconds?</li>
<li>Is there white space on every panel?</li>
<li>Does every visual have a heading or caption, and is every borrowed element cited on panel six?</li>
<li>Did you print and fold a test copy?</li>
</ol>
<h2 id="sources">Sources</h2>
<p>This chapter is adapted from my course handout <em>How to Write Brochures</em>.</p>
{BACK}"""
page("designing-a-brochure","Designing a Brochure","How to plan and lay out a tri-fold brochure: topic, audience, benefits, panel layout, space, templates, and the Visual Design assignment.",br)


# ---------------- Lab: peer review ----------------
broch=('<div class="brochure" role="group" aria-label="Sample rough draft brochure">'
'<p class="sidelabel">Outside</p><div class="bro-row">'
'<section class="bp"><p class="pn">Panel 5</p><h4 class="f-imp">What Our Customers Say</h4><p>“Best groomer ever! My dog actually likes bath day now.” – Google review</p><p>“So convenient. I don’t have to leave work early anymore.” – Dana R.</p><div class="coupon">10% off your frist visit!</div></section>'
'<section class="bp"><p class="pn">Panel 6</p><h4 class="f-imp">Contact Us</h4><p>Call: (740) 555-0142</p><p>www.pawsandgo.example</p><p>Serving central Ohio, Monday–Saturday</p></section>'
'<section class="bp cover"><p class="pn">Panel 1 (cover)</p><h4 class="f-script">Paws &amp; Go</h4><p class="f-script small">Mobile Pet Grooming</p><div class="ph">[Photo: smiling dog in a bathtub]</div><p class="tiny">Paws &amp; Go is a mobile pet grooming company that was founded in 2025 by two friends who love animals and wanted to make grooming easier for busy pet owners in central Ohio, we come to your home in our fully equipped van and groom your dog or cat right in your driveway so you never have to sit in a waiting room or leave your pet in a kennel all day while you are at work.</p></section>'
'</div><p class="sidelabel">Inside</p><div class="bro-row">'
'<section class="bp"><p class="pn">Panel 2</p><h4 class="f-imp">Why Mobile Grooming?</h4><p><b>Is it less stressful for my pet?</b> Yes. Pets stay close to home, with no cages and no barking dogs.</p><p><b>Do I need to be home?</b> Only at the start and end of the appointment.</p><p><b>How long does it take?</b> Most grooms take 60 to 90 minutes.</p></section>'
'<section class="bp"><p class="pn">Panel 3</p><h4 class="f-imp">Our Services</h4><ul><li>Bath and brush</li><li>Nail trimming</li><li>We also clean ears</li><li>Teeth brushing (cats and dogs)</li></ul><table class="mini"><tr><th scope="col">Pet size</th><th scope="col">Full groom</th></tr><tr><td>Small (under 20 lb)</td><td>$65</td></tr><tr><td>Medium (20–50 lb)</td><td>$80</td></tr><tr><td>Large (over 50 lb)</td><td>$95</td></tr><tr><td>Cats</td><td>$75</td></tr></table></section>'
'<section class="bp"><p class="pn">Panel 4</p><h4 class="f-imp">Meet Our Groomers</h4><p class="tiny">Our groomers are certified and have over ten years of combined experience with all breeds, including large dogs, senior pets, and anxious animals. Every groomer completes pet first aid and CPR training and follows a strict cleaning protocol between every appointment, and our van is climate controlled with a hydraulic table and a warm-water tub, so your pet is comfortable in any season.</p><div class="ph">[Photo: groomer trimming a poodle]</div></section>'
'</div></div>')
fb=[
("Cover hook","The name and photo idea are a strong start. The paragraph under the photo is too long for a cover, and it’s a run-on (comma splice after “central Ohio”). Try one short line instead, such as <em>Professional grooming, right in your driveway.</em>"),
("General to specific","Yes. Panel 2 answers broad questions, and panels 3 and 4 get into services, prices, and groomers. This flow works."),
("Fonts","There are three fonts: a script font for the name, a heavy display font for headings, and the body font. The script is hard to read at small sizes. Keep it for the logo only, and use one heading font throughout."),
("Bold and large type","Headings stand out well. The text on panels 1 and 4 is so small it’s hard to read; cut words instead of shrinking the type."),
("White space","Panels 2 and 6 have good breathing room. Panels 1 and 4 are crowded."),
("Contact information","There’s a phone number and website, but no email address or service-area map. Many people would rather email than call."),
("Back panels","The testimonials and coupon are a great idea. “Frist” should be “first.” The coupon also needs terms, such as an expiration date or code."),
("Visuals and citations","The price table is clear and easy to read; give it a heading or caption. The two photos have no sources listed. Add citations on panel 6, as the assignment requires. The Google review quotation also needs a source."),
("Unanswered questions","How do I book? Do you serve my town? What payment methods do you take? A short “How to book” section would answer all three."),
("Errors and lists","The services list isn’t parallel. “We also clean ears” should match the others: <em>Ear cleaning</em>. Fix the run-on on the cover and the typo on the coupon."),
("Other suggestions","This draft has a strong structure and a clear product. The biggest next step is cutting text on panels 1 and 4 so the brochure is easier to skim. Then add your citations on panel 6."),
]
fbhtml='<ol class="feedback">'+"".join(f"<li><strong>{a}.</strong> {b}</li>" for a,b in fb)+'</ol>'
sheet=["Does the first page have a clear graphic and limited, general information that hooks the reader?","Does the brochure move from general to specific information?","Are appropriate fonts used, and not too many?","Is bold and large type used appropriately?","Is there enough white space, or too much?","Does the brochure include appropriate contact information, such as an email address and phone number?","Is the last page effective? Are there testimonials, coupons, or offers?","Are the visuals acceptable and clear? Are they cited where needed?","Does the brochure answer all your important questions about the product or service?","Are spelling and sentence errors avoided? Are lists parallel? Are bullets and numbers used correctly?","What other suggestions do you have?"]
pr=f"""{CR}<h1>Lab: Peer Review of a Brochure Draft</h1>
<p class="lede">Writers need readers. Feedback helps you judge how readable your work is and catch mistakes you can’t see on your own. Reviewing someone else’s draft helps too: you notice, as a reader, what works and what doesn’t, and you bring that back to your own writing.</p>
<aside class="callout"><div class="kg-callout-text"><strong>Self-check.</strong> If you don’t have a classmate to trade drafts with, practice on the sample draft below. Write your own review using the editing sheet, then open the sample feedback and compare.</div></aside>
<h2 id="feedback">Giving useful feedback</h2>
<ul>
<li><strong>Be specific.</strong> “Panel 4 is crowded” helps more than “It’s good.”</li>
<li><strong>Start with what works,</strong> so the writer knows what to keep.</li>
<li><strong>Suggest a next step,</strong> not just a problem. Point to a fix the writer can make.</li>
<li><strong>Prioritize.</strong> Lead with the two or three changes that matter most, before commas and typos.</li>
<li><strong>Respond as a reader.</strong> “I couldn’t find how to book” tells the writer exactly where you got lost.</li>
</ul>
<h2 id="sheet">Editing sheet for the Visual Design assignment</h2>
<ol class="questions">{"".join(f"<li>{q}</li>" for q in sheet)}</ol>
<h2 id="sample">Sample rough draft</h2>
<p>Paws &amp; Go is a fictional business created for this lab. The draft is laid out as a tri-fold, with the outside and inside shown separately; photos are marked as placeholders.</p>
{broch}
<details><summary>Sample feedback: compare with your review</summary>{fbhtml}</details>
<p>For the full assignment and design guidance, see <a href="/designing-a-brochure/">Designing a Brochure</a>.</p>
{BACK}"""
page("lab-peer-review-brochure","Lab: Peer Review of a Brochure Draft","A self-check lab: review a sample brochure rough draft with an editing sheet, then compare your feedback with a model review.",pr)


# ---------------- Resumes and cover letters ----------------
letter='''<div class="letter" role="group" aria-label="Sample cover letter">
<p>Jordan Ramirez<br>123 Elm Street<br>Newark, OH 43055<br>(740) 555-0188 · jordan.ramirez@email.example</p>
<p>March 3, 2027</p>
<p>Ms. Taylor Brooks<br>IT Services Manager<br>Riverbend Health Systems<br>400 River Road<br>Columbus, OH 43215</p>
<p>Dear Ms. Brooks:</p>
<p>I’m applying for the IT Support Technician position posted on Riverbend Health Systems’ careers page. I will graduate in May with an associate degree in information technology, and I’d bring two years of hands-on help-desk experience and a commitment to clear, patient communication with the people I support.</p>
<p>Your posting asks for someone who can troubleshoot hardware and software issues and explain solutions to nontechnical staff. As a student help-desk assistant at my college, I resolve about 30 tickets a week, from password resets to classroom projector failures, and I wrote a set of illustrated how-to guides that reduced repeat calls about our learning management system. I also hold the CompTIA A+ certification.</p>
<p>I’m especially interested in Riverbend because of your recent move to a single electronic health record system. Supporting clinicians through a change like that takes both technical skill and patience, and I enjoy helping people get comfortable with new technology.</p>
<p>My résumé is enclosed. I’d welcome the chance to talk about how I can support your team, and I can be reached at (740) 555-0188 or jordan.ramirez@email.example. Thank you for your time and consideration.</p>
<p>Sincerely,</p>
<p class="sig">Jordan Ramirez</p>
<p>Enclosure: Résumé</p>
</div>'''
rc=f"""{CR}<h1>Résumés and Cover Letters</h1>
<p class="lede">A résumé and cover letter are persuasive technical documents with one audience, a hiring manager, and one purpose: to get you an interview. Like any technical document, they work best when they’re written for a specific reader, organized so that reader can scan them, and backed by concrete evidence.</p>
<div class="toc" role="navigation" aria-label="In this chapter"><p><strong>In this chapter</strong></p><ol>
<li><a href="#posting">Start with the job posting</a></li><li><a href="#resume">Writing your résumé</a></li><li><a href="#letter">Writing your cover letter</a></li><li><a href="#sample">Sample cover letter</a></li><li><a href="#social">Your online presence</a></li><li><a href="#assignment">Assignment</a></li><li><a href="#check">Self-check</a></li><li><a href="#reading">Further reading</a></li></ol></div>

<h2 id="posting">Start with the job posting</h2>
<p>Generic application materials get generic results. Find a real posting for the kind of job you want after graduation, on a general job site, in a publication for your field, or on a company’s careers page, and treat it as your audience analysis.</p>
<ul>
<li><strong>Highlight the requirements</strong>: degrees, certifications, software, and skills.</li>
<li><strong>Note the repeated words.</strong> If the posting says “customer-focused” three times, the employer cares about it. Many employers also use applicant tracking software that scans for these terms.</li>
<li><strong>Research the field.</strong> The U.S. Bureau of Labor Statistics’ <a href="https://www.bls.gov/ooh/">Occupational Outlook Handbook</a> describes what people in hundreds of occupations do, the education they need, typical pay, and job outlook.</li>
<li><strong>Match your evidence</strong> to each requirement before you start writing.</li>
</ul>

<h2 id="resume">Writing your résumé</h2>
<p>A résumé is a one-page summary of your qualifications, or two pages if you have extensive relevant experience. Hiring managers often skim it in seconds, so design it for scanning.</p>
<h3 id="sections">Sections</h3>
<dl class="qualities">
<dt>Contact information</dt><dd>Name, phone, professional email address, city and state, and a LinkedIn profile if you have one. You don’t need a full street address.</dd>
<dt>Summary (optional)</dt><dd>Two or three lines tailored to the job: who you are professionally and what you offer.</dd>
<dt>Education</dt><dd>Degree, school, and graduation date (or expected date). Put this first if you’re a student or recent graduate.</dd>
<dt>Experience</dt><dd>Job title, employer, location, and dates, with three to five bullets per position, most recent first. Internships, clinicals, and volunteer work count.</dd>
<dt>Skills</dt><dd>Technical skills, software, languages, and certifications that match the posting.</dd>
</dl>
<h3 id="bullets">Write strong bullets</h3>
<ul>
<li><strong>Start with an action verb</strong>: <em>resolved</em>, <em>trained</em>, <em>designed</em>, <em>reduced</em>. Skip “Responsible for.”</li>
<li><strong>Show results, with numbers when you can.</strong> <em>Trained 12 new cashiers on the point-of-sale system</em> says more than <em>Helped with training</em>.</li>
<li><strong>Keep bullets parallel</strong>: past tense for past jobs, present tense for your current one.</li>
<li><strong>Tailor</strong> the order and wording of bullets to each posting.</li>
</ul>
{pair('<p>Responsible for answering phones and helping customers with problems.</p>','<p>Resolved an average of 40 customer calls a day, earning a 96% satisfaction rating.</p>',"Weak bullet","Strong bullet")}
<h3 id="format">Format</h3>
<ul>
<li>Use one readable font, 10 to 12 points, with clear headings and consistent spacing.</li>
<li>Skip photos, graphics, columns, and text boxes, which many applicant tracking systems can’t read. To test yours, try the <a href="/lab-testing-your-resume-with-ai/">Testing Your Résumé with an AI Tool</a> lab.</li>
<li>Leave off references, “References available upon request,” and personal details such as age or marital status.</li>
<li>Save and send it as a PDF unless the employer asks for another format, and give the file a professional name: <em>Ramirez_Jordan_Resume.pdf</em>.</li>
</ul>

<h2 id="letter">Writing your cover letter</h2>
<p>Your cover letter connects your résumé to this specific job. It should never be a form letter: name the company and the position, and show that you understand what they need.</p>
<h3 id="block">Business letter format</h3>
<p>Use full block format, with every line starting at the left margin, single spacing, and a blank line between parts:</p>
<ol>
<li>Your contact information</li>
<li>Date</li>
<li>Employer’s name, title, company, and address</li>
<li>Salutation, followed by a colon: <em>Dear Ms. Brooks:</em> If you can’t find a name, use <em>Dear Hiring Manager:</em></li>
<li>Body paragraphs</li>
<li>Closing (<em>Sincerely,</em>), with room for a signature, then your typed name</li>
<li><em>Enclosure: Résumé</em></li>
</ol>
<h3 id="body">The body</h3>
<dl class="qualities">
<dt>Opening</dt><dd>Name the position and where you found it, and give a one-sentence preview of why you’re a strong fit.</dd>
<dt>Middle</dt><dd>One or two paragraphs that match the employer’s top requirements to your best evidence. Tell a short, specific story instead of repeating your résumé.</dd>
<dt>Why this employer</dt><dd>Show you’ve done your research: something about the company’s work, values, or recent news that draws you to it.</dd>
<dt>Closing</dt><dd>Mention your enclosed résumé, ask for an interview, give your contact information, and thank the reader.</dd>
</dl>
<p>Keep it to one page, and proofread it twice. A typo in a cover letter suggests you’ll be careless on the job.</p>

<h2 id="sample">Sample cover letter</h2>
<p>The applicant, company, and contact details below are fictional.</p>
{letter}

<h2 id="social">Your online presence</h2>
<p>Employers often look beyond your résumé, and what they find online can help or hurt you. Smith (2013), writing for <em>Forbes</em>, described social media as a two-way street: job seekers can use it to research employers and hear about openings, while employers use it to get a sense of candidates beyond their application materials. The platforms have changed since then, but the advice holds up.</p>
<ul>
<li>Search for your own name and see what an employer would find.</li>
<li>Review your privacy settings, and remove posts you wouldn’t want a hiring manager to see.</li>
<li>Build a LinkedIn profile that matches your résumé, with a professional photo.</li>
<li>Use a professional email address, such as your name, not a nickname.</li>
</ul>

<h2 id="assignment">Assignment: Cover Letter, Résumé, and Mock Interview</h2>
<div class="ex"><p class="tag">Assignment</p>
<p>Write a cover letter and résumé tailored to a specific job posting in the field you plan to work in after graduation. You may use a single posting or combine a few very similar ones. The person you address and the company may be placeholders, but use real information about yourself, so you can reuse and adapt the materials later.</p>
<ul>
<li>The cover letter must name a specific company and position, avoid generic language, and follow business letter format.</li>
<li>The résumé must be tailored to the employer’s needs.</li>
<li>After you finish both, complete a 20-minute mock interview with your instructor. Bring your materials and dress as you would for a real interview. You’ll be asked questions from instructors in your field along with common general questions, and you’ll receive feedback on your performance. See <a href="/preparing-for-the-interview/">Preparing for the Interview</a>.</li>
</ul></div>

<h2 id="check">Self-check</h2>
<ol class="questions">
<li>Could your cover letter be sent to any other company without changes? If so, it isn’t tailored enough.</li>
<li>Does every major requirement in the posting appear somewhere in your materials?</li>
<li>Does every résumé bullet start with an action verb, and do at least half include a number or result?</li>
<li>Would your résumé make sense to someone who skimmed it for ten seconds?</li>
<li>Did someone else proofread both documents?</li>
</ol>

<h2 id="reading">Further reading</h2>
<ul class="refs">
<li>Bureau of Labor Statistics. (n.d.). <em>Occupational outlook handbook</em>. U.S. Department of Labor. <a href="https://www.bls.gov/ooh/">https://www.bls.gov/ooh/</a></li>
<li>Monster. (n.d.). <em>How to write a resume: Resume tips</em>. <a href="https://www.monster.com/career-advice/article/how-to-write-a-resume">https://www.monster.com/career-advice/article/how-to-write-a-resume</a></li>
<li>Smith, J. (2013, April 16). How social media can help (or hurt) you in your job search. <em>Forbes</em>. <a href="https://www.forbes.com/sites/jacquelynsmith/2013/04/16/how-social-media-can-help-or-hurt-your-job-search/">https://www.forbes.com/sites/jacquelynsmith/2013/04/16/how-social-media-can-help-or-hurt-your-job-search/</a></li>
<li>The Muse. (n.d.). <em>185+ action verbs that will majorly impress hiring managers</em>. <a href="https://www.themuse.com/advice/185-powerful-verbs-that-will-make-your-resume-awesome">https://www.themuse.com/advice/185-powerful-verbs-that-will-make-your-resume-awesome</a></li>
</ul>
{BACK}"""
page("resumes-and-cover-letters","Résumés and Cover Letters","How to tailor a résumé and cover letter to a job posting, with résumé sections, strong bullets, business letter format, a sample cover letter, and the assignment.",rc)

# ---------------- Interview ----------------
iv=f"""{CR}<h1>Preparing for the Interview</h1>
<p class="lede">An interview is a conversation with a purpose: the employer wants to know whether you can do the job and fit the team, and you want to know whether the job fits you. Preparation is what lets you have that conversation calmly.</p>
<h2 id="research">Before the interview</h2>
<ul>
<li><strong>Research the employer</strong>: what they do, who they serve, recent news, and their values.</li>
<li><strong>Reread the posting and your own materials.</strong> Be ready to talk about anything on your résumé.</li>
<li><strong>Prepare examples</strong> that show the skills the posting asks for.</li>
<li><strong>Prepare two or three questions</strong> to ask the interviewer.</li>
<li><strong>Plan the logistics</strong>: the route or video link, what you’ll wear, and copies of your résumé. Arrive, or log in, ten minutes early.</li>
</ul>
<h2 id="star">Answering with STAR</h2>
<p>Many interview questions ask about past experience: <em>Tell me about a time you…</em> The STAR method keeps answers focused:</p>
<dl class="qualities">
<dt>Situation</dt><dd>Set the scene briefly.</dd>
<dt>Task</dt><dd>Explain what you needed to do.</dd>
<dt>Action</dt><dd>Describe what <em>you</em> did. This is the longest part.</dd>
<dt>Result</dt><dd>Share the outcome, with a number if you have one, and what you learned.</dd>
</dl>
{box("Sample STAR answer",'<p><strong>Question:</strong> Tell me about a time you dealt with a frustrated customer.</p><p><strong>Situation:</strong> At my help-desk job, a professor called ten minutes before class because her projector wouldn’t connect. <strong>Task:</strong> I needed to get her presenting before students arrived. <strong>Action:</strong> I stayed calm, walked her through switching the display input over the phone, and when that didn’t work, brought a spare adapter to her room. <strong>Result:</strong> She started class on time, and afterward I added a one-page projector guide to every classroom, which cut those calls noticeably.</p>',"after")}
<h2 id="questions">Common questions to practice</h2>
<ul>
<li>Tell me about yourself. (Your <a href="/lab-elevator-pitch/">elevator pitch</a> is a good starting point.)</li>
<li>Why do you want this job, and why here?</li>
<li>What are your greatest strengths? What’s one area you’re working to improve?</li>
<li>Tell me about a time you worked on a team, solved a problem, or made a mistake.</li>
<li>Where do you see yourself in five years?</li>
<li>Do you have any questions for us?</li>
</ul>
<h2 id="during">During the interview</h2>
<ul>
<li>Dress one step more formally than the workplace’s everyday dress.</li>
<li>Bring copies of your résumé and cover letter.</li>
<li>Listen to the whole question, and take a moment to think before you answer.</li>
<li>Be specific and honest. If you don’t know something, say how you’d find out.</li>
<li>For video interviews, test your camera, microphone, and lighting beforehand, and look at the camera when you speak.</li>
</ul>
<p>To see what <em>not</em> to do, try the <a href="/lab-what-not-to-do-in-an-interview/">What Not to Do in an Interview</a> lab.</p>
<h2 id="after">After the interview</h2>
<p>Send a short thank-you email within a day. Thank the interviewer by name, mention something specific from your conversation, and restate your interest in the position.</p>
<h2 id="mock">The mock interview</h2>
<p>In this course, you’ll complete a 20-minute mock interview with your instructor after writing your cover letter and résumé. Treat it like the real thing: bring your materials, dress for an interview, and expect questions from instructors in your field as well as common general questions. You’ll get feedback on your performance, which is the point of practicing where the stakes are low.</p>
<h2 id="check">Self-check</h2>
<ol class="questions">
<li>Can you answer “Tell me about yourself” in under a minute?</li>
<li>Do you have a STAR story ready for teamwork, problem solving, and a mistake you learned from?</li>
<li>What two questions will you ask the interviewer?</li>
</ol>
{BACK}"""
page("preparing-for-the-interview","Preparing for the Interview","How to prepare for a job interview: research, the STAR method, common questions, video interviews, thank-you notes, and the mock interview.",iv)


# ---------------- Lab: bad interview ----------------
rows=[("Arriving late, or without a résumé or anything to write with","Arrive ten minutes early, with copies of your résumé and a notepad."),
("Dressing too casually","Dress one step more formally than the workplace’s everyday dress."),
("Checking or answering a phone","Silence your phone and put it away before you walk in."),
("Chewing gum, eating, or slouching","Sit up, keep your hands still, and make natural eye contact."),
("Not knowing anything about the company or the job","Research the employer and reread the posting beforehand."),
("Criticizing a past employer or coworkers","Stay positive: talk about what you learned and what you’re looking for next."),
("Giving vague, rambling, or one-word answers","Use specific examples, such as STAR stories, and keep answers to a minute or two."),
("Oversharing personal problems","Keep the focus on your qualifications and the job."),
("Asking only about pay, breaks, or time off","Ask about the work, the team, and what success looks like; save pay for later in the process."),
("Leaving without a thank-you","Thank the interviewer in person, then send a short thank-you email within a day.")]
tbl='<div class="tablewrap"><table><caption>Common unprofessional interview behaviors</caption><thead><tr><th scope="col">Behavior</th><th scope="col">What to do instead</th></tr></thead><tbody>'+"".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in rows)+'</tbody></table></div>'
bi=f"""{CR}<h1>Lab: What Not to Do in an Interview</h1>
<p class="lede">Imagine meeting someone for the first time and realizing they’re unprepared and unaware of their surroundings. How would that affect your trust in them? We usually think about an interaction from our own point of view. This lab asks you to see an interview from the interviewer’s side.</p>
<aside class="callout"><div class="kg-callout-text"><strong>Self-check.</strong> Watch the video, make your list, then open the panel below and compare.</div></aside>
<h2 id="video">Watch</h2>
<p>This short video shows a job interview full of unprofessional behavior. Some of it is exaggerated, but every behavior happens in real interviews, often without the candidate realizing how they come across.</p>
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/akjwDe081lA" title="Job Interview (Bad Example), by Briya Classes" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>
<p class="note"><a href="https://youtu.be/akjwDe081lA">Watch on YouTube</a>. Turn on captions with the CC button.</p>
<h2 id="task">Your task</h2>
<p>List at least five unprofessional behaviors you notice in the video. For each one, write what the candidate should have done instead.</p>
<details><summary>Check your thinking: common unprofessional behaviors</summary><p>You may have spotted these and others. Compare your list:</p>{tbl}</details>
<p>For more on getting ready, see <a href="/preparing-for-the-interview/">Preparing for the Interview</a>.</p>
<h2 id="credits">Credits</h2>
<ul class="refs"><li>Briya Classes. (n.d.). <em>Job interview (bad example)</em> [Video]. YouTube. <a href="https://youtu.be/akjwDe081lA">https://youtu.be/akjwDe081lA</a></li></ul>
{BACK}"""
page("lab-what-not-to-do-in-an-interview","Lab: What Not to Do in an Interview","A self-check lab: watch a video of a bad job interview, list unprofessional behaviors, and say what the candidate should have done instead.",bi)


# ---------------- Lab: AI resume check ----------------
ai=f"""{CR}<h1>Lab: Testing Your Résumé with an AI Tool</h1>
<p class="lede">For many jobs today, your résumé is read by software before a person sees it. Employers use applicant tracking systems, many with AI features, to sort, search, and rank applications. If the software can’t read your résumé correctly, a qualified person can be screened out. Creative layouts, graphics, columns, and text boxes look good to people but often confuse these systems.</p>
<aside class="callout"><div class="kg-callout-text"><strong>Self-check.</strong> Run your own résumé and cover letter through one tool, then answer the questions below. The most important question is whether the tool understood your résumé.</div></aside>
<h2 id="tools">Choose one tool</h2>
<dl class="qualities">
<dt>Writing checkers</dt><dd>Grammar and style tools such as <a href="https://www.grammarly.com/">Grammarly</a> (free version) or <a href="https://www.paperrater.com/">PaperRater</a>. Good for errors and clarity; they won’t tell you how a hiring system reads your layout.</dd>
<dt>Résumé checkers</dt><dd>Job-search tools such as <a href="https://resumeworded.com/">Resume Worded</a> or <a href="https://www.jobscan.co/">Jobscan</a> (free versions). Some compare your résumé to a job posting and show what they extracted from it.</dd>
<dt>Generative AI</dt><dd>Chatbots such as ChatGPT, Claude, or Gemini. Flexible, but the feedback is only as good as your prompt.</dd>
</dl>
<h3 id="prompt">A starting prompt for generative AI</h3>
{box("Sample prompt",'<p>I’m applying for the job posting below. First, list the information you can extract from my résumé: my name, contact details, education, each job with dates, and skills. Then tell me which requirements in the posting my résumé and cover letter don’t clearly address. Don’t rewrite my documents; give me feedback I can act on myself.</p><p>[Paste the job posting]<br>[Paste your résumé]<br>[Paste your cover letter]</p>',"specimen")}
<p>Asking the tool to <em>extract</em> information first shows you what it actually understood. Asking for feedback rather than a rewrite keeps the documents in your own voice.</p>
<aside class="callout"><div class="kg-callout-text"><strong>Protect your privacy.</strong> Before pasting or uploading, remove your street address and phone number, or replace them with placeholders. Read the tool’s privacy policy if you’re not sure what happens to what you upload.</div></aside>
<h2 id="reflect">Reflect</h2>
<ol class="questions">
<li>Did the tool understand your résumé clearly? Compare what it extracted, such as job titles, dates, and skills, with what you wrote.</li>
<li>Did anything get lost, scrambled, or misread? What part of your layout might have caused that?</li>
<li>What areas should you improve before sending these documents with an application?</li>
<li>Did the tool help you find any of those areas? What did it miss, or get wrong?</li>
</ol>
<details><summary>Check your thinking: signs a résumé is hard for software to read</summary>
<dl class="qualities">
<dt>Columns and text boxes</dt><dd>Text gets read out of order, so a job title can end up attached to the wrong employer.</dd>
<dt>Graphics and icons</dt><dd>Skill bars, charts, logos, and icons for phone and email are often skipped entirely.</dd>
<dt>Headers and footers</dt><dd>Some systems ignore them, so contact information placed there can disappear.</dd>
<dt>Creative headings</dt><dd>“Where I’ve Been” instead of <em>Experience</em> can keep a section from being recognized.</dd>
<dt>Missing keywords</dt><dd>If the posting says “customer service” and your résumé says “helping guests,” a keyword search may not match.</dd>
<dt>Inconsistent dates</dt><dd>Mixed formats such as “Jan 2024,” “3/23,” and “Summer ’22” are harder to parse; pick one.</dd>
</dl>
<p>Remember that these tools make mistakes too. Treat their feedback as a second opinion, not a verdict.</p>
</details>
<p>See also <a href="/resumes-and-cover-letters/">Résumés and Cover Letters</a>.</p>
{BACK}"""
page("lab-testing-your-resume-with-ai","Lab: Testing Your Résumé with an AI Tool","A self-check lab: run your résumé and cover letter through a writing, résumé, or AI tool, check whether it understood them, and decide what to improve.",ai)


# ---------------- Evaluating sources ----------------
def vid(i,title): return f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{i}" title="{title}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div><p class="note"><a href="https://youtu.be/{i}">Watch on YouTube</a>. Turn on captions with the CC button.</p>'
srcs=[("A product page from a company that sells water filters, explaining why tap water is unsafe","Purpose is the problem: the page exists to sell filters. It may cite real data, but check its claims against an independent source such as the EPA or your local water utility.","Use with caution"),
("A 2009 government report on smartphone use among college students","Authority and reliability are strong, but currency fails for a fast-changing topic. Look for a newer report, or use this one only for historical comparison.","Probably not"),
("A peer-reviewed journal article from last year, written by nursing researchers, on hand-washing compliance in hospitals","Current, evidence-based, written by experts, and meant to inform. This passes all four tests.","Yes"),
("An anonymous blog post with no sources claiming a supplement cures anxiety","No author, no evidence, and likely a sales or attention motive. It fails authority, reliability, and purpose.","No")]
quiz='<ol class="quiz">'+"".join(f'<li><p>{a}</p><details><summary>Would you use it?</summary><p><strong>{v}.</strong> {e}</p></details></li>' for a,e,v in srcs)+'</ol>'
ev=f"""{CR}<h1>Evaluating and Organizing Research</h1>
<p class="lede">Technical communication is about how we communicate ideas, but those ideas also have to be credible and supported. Sometimes support comes from internal research, such as your organization’s own data, and sometimes from external sources. Either way, you need to judge whether a source deserves your reader’s trust, and keep track of what came from where.</p>
<h2 id="before">Before you watch</h2>
<p>Think about a time you relied on a source that later turned out to be questionable. What did you learn? What do you hope to learn about evaluating and organizing sources?</p>
<h2 id="crap">The CRAP test</h2>
<p>The CRAP test is a quick way to evaluate any source. (You may also see a longer version, the CRAAP test, which adds a separate check for relevance.)</p>
<dl class="qualities">
<dt>Currency</dt><dd>Is the information up to date, and recent enough for your topic?</dd>
<dt>Reliability</dt><dd>Is it accurate and supported by evidence, such as data, citations, or a clear method?</dd>
<dt>Authority</dt><dd>Who wrote or published it, and what are their qualifications?</dd>
<dt>Purpose</dt><dd>Why does it exist: to inform, persuade, entertain, or sell?</dd>
</dl>
{vid("FKaH7PlXx1Q","Evaluating Sources with the CRAP Test, by Columbus State Library")}
<h2 id="why">Why credibility matters</h2>
<ul>
<li><strong>Better decisions.</strong> Readers act on technical documents. Credible sources mean they act on accurate information.</li>
<li><strong>Integrity.</strong> Checking sources keeps misinformation out of your work.</li>
<li><strong>Persuasion.</strong> Reliable sources make your recommendations and arguments stronger.</li>
</ul>
<h2 id="try">Try it: would you use this source?</h2>
<p>Imagine each source below turned up while you were researching a report. Apply the CRAP test, decide, then open the answer.</p>
{quiz}
<h2 id="notes">Organizing your research</h2>
<p>Disorganized notes are one of the most common causes of accidental plagiarism: weeks later, you can’t remember which words are yours and which you copied.</p>
{vid("tEnctzdmC3M","Taking Notes for Research Papers, by Jared Chandler")}
<ul>
<li><strong>Record the full citation</strong> for every source as soon as you find it: author, date, title, publisher, and URL or DOI.</li>
<li><strong>Tag every note with its source</strong> and page or paragraph number.</li>
<li><strong>Mark exact words with quotation marks</strong> in your notes, every time.</li>
<li><strong>Write paraphrases with the source closed,</strong> then check them against the original.</li>
<li><strong>Keep your own ideas separate,</strong> for example with your initials or a different color.</li>
<li><strong>Use a system,</strong> whether a spreadsheet, a document with headings, or a citation manager such as Zotero.</li>
</ul>
<p>For more on quoting, paraphrasing, and citing, see <a href="/citing-sources-and-avoiding-plagiarism/">Citing Sources and Avoiding Plagiarism</a>.</p>
<h2 id="credits">Credits</h2>
<ul class="refs">
<li>Chandler, J. (n.d.). <em>Taking notes for research papers</em> [Video]. YouTube. <a href="https://youtu.be/tEnctzdmC3M">https://youtu.be/tEnctzdmC3M</a></li>
<li>Columbus State Library. (n.d.). <em>Evaluating sources with the CRAP test</em> [Video]. YouTube. <a href="https://youtu.be/FKaH7PlXx1Q">https://youtu.be/FKaH7PlXx1Q</a></li>
</ul>
{BACK}"""
page("evaluating-and-organizing-research","Evaluating and Organizing Research","Evaluate sources with the CRAP test (currency, reliability, authority, purpose), practice on sample sources, and organize research notes to avoid plagiarism.",ev)


# ---------------- Letters, memos, email ----------------
memo='''<div class="letter memo" role="group" aria-label="Sample memo">
<p class="memo-title">MEMORANDUM</p>
<table class="memo-head"><tr><th scope="row">DATE:</th><td>October 14, 2027</td></tr><tr><th scope="row">TO:</th><td>Students enrolled in evening and online courses</td></tr><tr><th scope="row">FROM:</th><td>Sam Patel, Student Government Representative</td></tr><tr><th scope="row">SUBJECT:</th><td>Proposal to extend tutoring center hours</td></tr></table>
<p>I’m proposing that the tutoring center add evening and weekend hours, and I’d like your support before I present the idea to the college president next month.</p>
<p><strong>The problem</strong></p>
<ul><li>The tutoring center closes at 5 p.m. on weekdays and is closed on weekends.</li><li>More than a third of our students take evening or online classes and work during the day.</li><li>Students who can’t reach tutoring often fall behind in gateway courses such as math and English.</li></ul>
<p><strong>The solution</strong></p>
<p>Keep the center open until 8 p.m. Monday through Thursday, and offer online tutoring on Saturday mornings. Trained peer tutors could cover most of these hours at a lower cost than additional staff.</p>
<p><strong>How you can help</strong></p>
<p>Please complete the two-minute survey linked in this week’s student newsletter by October 28. Your responses will show the president how many students would use extended hours.</p>
<p>Questions? Email me at spatel@student.example.edu.</p>
</div>'''
choose=[("Your department needs to tell all employees about a new parking policy, and the notice will be posted in the break room.","Memo","It’s internal, it affects many people, and it will be printed and posted."),
("You need to ask a coworker one quick question about tomorrow’s meeting time.","Email","It’s internal, quick, and about a single subject."),
("You’re asking a supplier outside your company to correct an invoice.","Letter (or a formal email)","The reader is outside your organization, and the request may become part of a record."),
("You’re proposing to your manager that your team switch to a new scheduling tool, with costs and a timeline.","Memo","It’s an internal informal proposal, and your manager may forward or print it for others who must approve it.")]
cq='<ol class="quiz">'+"".join(f'<li><p>{a}</p><details><summary>Letter, memo, or email?</summary><p><strong>{b}.</strong> {c}</p></details></li>' for a,b,c in choose)+'</ol>'
lme=f"""{CR}<h1>Letters, Memos, and Email</h1>
<p class="lede">Letters, memos, and email are the everyday documents of the workplace. Choosing the right one, and formatting it correctly, tells readers you understand professional conventions before they read a word. All three can also carry a short persuasive message called an informal proposal.</p>
<div class="toc" role="navigation" aria-label="In this chapter"><p><strong>In this chapter</strong></p><ol>
<li><a href="#which">Letter, memo, or email?</a></li><li><a href="#letters">Letters</a></li><li><a href="#memos">Memos</a></li><li><a href="#email">Email</a></li><li><a href="#proposals">Informal proposals</a></li><li><a href="#sample">Sample memo proposal</a></li><li><a href="#assignment">Assignment</a></li><li><a href="#practice">Practice</a></li></ol></div>

<h2 id="which">Letter, memo, or email?</h2>
<dl class="qualities">
<dt>Letter</dt><dd>For readers <em>outside</em> your organization, such as clients, other businesses, and officials, or for formal matters that need a record.</dd>
<dt>Memo</dt><dd>For readers <em>inside</em> your organization, especially when the message will be printed, distributed to many people, or posted.</dd>
<dt>Email</dt><dd>For quick, single-subject messages, inside or outside the organization.</dd>
</dl>

<h2 id="letters">Letters</h2>
<p>A business letter has these parts, in order:</p>
<ol>
<li><strong>Sender’s information</strong>, or letterhead: name, address, and contact details</li>
<li><strong>Date</strong></li>
<li><strong>Recipient’s name, title, and address</strong></li>
<li><strong>Salutation</strong>, followed by a colon in business letters: <em>Dear Dr. Smith:</em></li>
<li><strong>Body</strong>, with the purpose stated in the first paragraph</li>
<li><strong>Closing and signature</strong>: <em>Sincerely,</em> then space for your signature and your typed name</li>
<li><strong>Enclosure or attachment line</strong>, if you include other documents</li>
</ol>
<p>Two formats are common:</p>
<ul>
<li><strong>Block format:</strong> every line starts at the left margin. It’s the most common and the simplest. See the sample cover letter in <a href="/resumes-and-cover-letters/#sample">Résumés and Cover Letters</a>.</li>
<li><strong>Modified block format:</strong> the date, closing, and signature start at the center of the page; everything else is aligned left.</li>
</ul>

<h2 id="memos">Memos</h2>
<p>A memo opens with a heading block, then gets straight to the point:</p>
<ul>
<li><strong>Heading:</strong> DATE, TO, FROM, and SUBJECT, each on its own line. The subject line should tell readers exactly what the memo is about.</li>
<li><strong>Body:</strong> clear, brief, and tactful, with the purpose in the first sentence or two. Use headings and lists to break up longer memos.</li>
<li><strong>No salutation or signature.</strong> Some writers initial next to their name in the FROM line.</li>
</ul>

<h2 id="email">Email</h2>
<ol>
<li><strong>Match your style to the reader</strong> and the subject. An email to a college president isn’t a text to a friend.</li>
<li><strong>Write a specific subject line:</strong> <em>Proposal: extended tutoring hours</em>, not <em>Idea</em>.</li>
<li><strong>Think before you reply all.</strong> Only include people who need the message.</li>
<li><strong>Format for easy reading</strong> with short paragraphs, bullets, or numbered lists.</li>
<li><strong>Chunk information</strong> into short sections so readers can scan it.</li>
<li><strong>Offer an opt-out</strong> when you write to a group, if it applies.</li>
<li><strong>Use BCC</strong> (blind carbon copy) when emailing a large group, to protect recipients’ addresses.</li>
<li><strong>Draft important emails in a word processor</strong> first, so you can revise before anything is accidentally sent.</li>
</ol>
<p>See also <a href="/netiquette/">Netiquette</a>.</p>

<h2 id="proposals">Informal proposals</h2>
<p>A proposal is a persuasive document: it tries to convince readers to adopt an idea, a project, a product, or a service. Readers might be people inside your organization, clients, or funders. Some proposals are <strong>solicited</strong>, written in response to a request, and some are <strong>unsolicited</strong>, written because you see a need.</p>
<p>Organizations often ask for proposals with an <strong>RFP</strong>, or request for proposals, when they want several approaches to a problem, competing prices or bids, or applications for grants and fellowships.</p>
<p>An <strong>informal proposal</strong> is short, five pages or fewer, and uses letter or memo format. A <strong>formal proposal</strong> is longer and has distinct parts, such as a title page, table of contents, and executive summary; see <a href="/writing-a-formal-proposal/">Writing a Formal Proposal</a>.</p>
<h3 id="abc">Use the ABC format</h3>
<dl class="qualities">
<dt>Abstract</dt><dd>An opening summary: the problem in a sentence or two and the solution you propose.</dd>
<dt>Body</dt><dd>The problem and why it matters, often as a bulleted list; a transition to your solution; the solution itself; and any people, schedule, or costs involved.</dd>
<dt>Conclusion</dt><dd>The benefits of your solution, what should happen next, and how to reach you or when you’ll follow up.</dd>
</dl>
<h3 id="design">Make it easy to read</h3>
<ul>
<li>Plan before you write: know your reader, your solution, and what you’re asking for.</li>
<li>Use headings, short chunks, bullets, and white space.</li>
<li>Align text to the left. Most readers find a ragged right edge easier to read than justified text, which can leave uneven gaps between words, especially for readers with dyslexia.</li>
<li>Move secondary details, such as cost breakdowns, into attachments to keep the main document short.</li>
<li>Edit carefully before you send it.</li>
</ul>

<h2 id="sample">Sample memo proposal</h2>
<p>The writer, college, and details below are fictional.</p>
{memo}

<h2 id="assignment">Assignment: Letter, Memo, and Email</h2>
<div class="ex"><p class="tag">Assignment</p>
<p>Choose an area for improvement at your college, such as course offerings, student life, child care, tutoring, student wellness, technology, athletic facilities, online courses, or study abroad. Then write three short documents that explain the need for change and a feasible solution, following the conventions of correspondence and informal proposals:</p>
<ul>
<li><strong>A letter</strong> to the college president</li>
<li><strong>A memo</strong> to the students affected by the issue</li>
<li><strong>An email</strong> to your instructor, with the letter and memo attached</li>
</ul>
<p>Each audience is different, so adjust your language, level of detail, and tone for each one, and use correct titles.</p></div>

<h2 id="practice">Practice</h2>
<p>For each situation, decide which form fits best, then open the answer.</p>
{cq}
<h2 id="sources">Sources</h2>
<p>This chapter is adapted from my course handout <em>Letters, Memos, Emails, and Proposals</em> and my presentation <em>Writing Proposals: Introduction to Informal Proposals</em>.</p>
{BACK}"""
page("letters-memos-and-email","Letters, Memos, and Email","When to use a letter, memo, or email; how to format each; how to write an informal proposal; a sample memo; and the Letter, Memo, and Email assignment.",lme)


# ---------------- Usability and accessibility ----------------
us=f"""{CR}<h1>Usability and Accessibility</h1>
<p class="lede">A website, app, or document is usable when the people it’s meant for can do what they came to do quickly and without frustration. It’s accessible when that includes people with disabilities. Designers often build for their own needs and preferences and assume everyone else shares them. Testing with real users is how you find out.</p>
<div class="toc" role="navigation" aria-label="In this chapter"><p><strong>In this chapter</strong></p><ol>
<li><a href="#audience">Start with audience analysis</a></li><li><a href="#what">What a usability study is</a></li><li><a href="#steps">Four steps to a usability study</a></li><li><a href="#accessibility">Checking accessibility</a></li><li><a href="#report">Reporting your findings</a></li><li><a href="#assignment">Assignment</a></li></ol></div>
<h2 id="audience">Start with audience analysis</h2>
<p>Before you can test whether something works for its users, you need to know who they are.</p>
<ul>
<li><strong>Identify the audience:</strong> who uses the website or product?</li>
<li><strong>Analyze their needs:</strong> what problems are they trying to solve, and what do they expect?</li>
<li><strong>Consider demographics and experience:</strong> age, education, comfort with technology, and other relevant factors.</li>
<li><strong>Take an interest inventory:</strong> which features matter most to them?</li>
</ul>
<p>Surveys, interviews, focus groups, and <em>user personas</em> (short profiles of typical users) all help. Use what you learn to decide which tasks to test and whom to recruit.</p>
<h2 id="what">What a usability study is</h2>
<p>A usability study, or usability test, means watching representative users try to complete realistic tasks. It shows where a design isn’t working as intended, and it often reveals user behavior nobody anticipated.</p>
<h2 id="steps">Four steps to a usability study</h2>
<dl class="qualities">
<dt>1. Find representative users</dt><dd>Recruit people from the target audience. For an online store, that’s shoppers who buy that kind of product. For a college website, it might be prospective students, current students, or parents.</dd>
<dt>2. Give them representative tasks</dt><dd>For an online store: find a specific product, add it to the cart and go to checkout, and find a customer service phone number. What would a prospective student, a current student, or a parent try to do on a college website?</dd>
<dt>3. Observe without helping</dt><dd>Write down every step each user takes and whether they succeed. Consider recording the session, with permission. Don’t help, even when they struggle; note how they solve problems on their own. Tell participants at the start that you’re testing the website, not them.</dd>
<dt>4. Summarize your results</dt><dd>After several users, look for patterns. Where did people hesitate, take wrong turns, or give up? How could the design be improved?</dd>
</dl>
<h2 id="accessibility">Checking accessibility</h2>
<p>The international standard for web accessibility is the W3C’s Web Content Accessibility Guidelines (WCAG). They’re organized around four principles: content must be <strong>perceivable</strong>, <strong>operable</strong>, <strong>understandable</strong>, and <strong>robust</strong>. A few quick checks anyone can do:</p>
<ul>
<li><strong>Keyboard:</strong> put the mouse away and use the Tab key. Can you reach and use every link, button, and form field, and can you see where you are?</li>
<li><strong>Images:</strong> do meaningful images have alt text that describes them?</li>
<li><strong>Contrast:</strong> is text easy to read against its background? Light gray on white often fails.</li>
<li><strong>Zoom:</strong> enlarge the page to 200%. Does anything get cut off or overlap?</li>
<li><strong>Video:</strong> are there captions?</li>
<li><strong>Headings and links:</strong> do headings describe their sections, and do links say where they go, instead of “click here”?</li>
</ul>
<p>Free tools such as WebAIM’s <a href="https://wave.webaim.org/">WAVE</a> checker flag many common problems automatically, but they can’t catch everything. Testing with real users, including people who use assistive technology, catches the rest.</p>
<h2 id="report">Reporting your findings</h2>
<ol>
<li><strong>Introduce the website:</strong> its URL, with a screenshot or short video.</li>
<li><strong>Identify the target audience,</strong> such as college students and their parents, or shoppers in a certain age group.</li>
<li><strong>Explain your procedure:</strong> the tasks participants performed.</li>
<li><strong>Describe your participants:</strong> how many, and why they represent the audience. Don’t include names or other identifying details.</li>
<li><strong>Report your results:</strong> common problems, plus any other concerns, including accessibility issues.</li>
<li><strong>Recommend improvements,</strong> each tied to a finding.</li>
</ol>
<h2 id="assignment">Assignment: Usability Study Presentation (group)</h2>
<div class="ex"><p class="tag">Assignment</p>
<p>With your group, assess a website’s usability: analyze its design features and how accessible its information and services are, and recommend how to improve it.</p>
<ul>
<li>Present your findings in a 15-minute narrated presentation, using PowerPoint or a similar tool.</li>
<li>Write a mock external email to the website’s administrator summarizing your suggestions, and send a copy to your instructor.</li>
</ul>
<p>See <a href="/working-in-groups/">Working in Groups</a> and <a href="/delivering-presentations/">Delivering Presentations</a>.</p></div>
<h2 id="sources">Sources</h2>
<p>This chapter is adapted from my course handouts <em>Introduction to a Usability Study</em> and <em>Audience Analysis, Usability Study, and Working Effectively in Groups</em>.</p>
<ul class="refs"><li>W3C. (2023). <em>Web content accessibility guidelines (WCAG) 2.2</em>. <a href="https://www.w3.org/TR/WCAG22/">https://www.w3.org/TR/WCAG22/</a></li></ul>
{BACK}"""
page("usability-and-accessibility","Usability and Accessibility","Audience analysis, the four steps of a usability study, quick accessibility checks, how to report findings, and the Usability Study group assignment.",us)

# ---------------- Working in groups ----------------
wg=f"""{CR}<h1>Working in Groups</h1>
<p class="lede">Most technical documents are team efforts. Working in a group, especially a remote one, takes deliberate organization: clear communication, defined roles, shared files, deadlines, and a plan for handling disagreements.</p>
<h2 id="practices">Best practices for remote collaboration</h2>
<dl class="qualities">
<dt>Communication</dt><dd>Agree on one main channel, such as Microsoft Teams, Slack, a group text, or email, and schedule regular video check-ins.</dd>
<dt>Roles</dt><dd>Define each person’s role, such as project manager, researcher, writer, editor, and presenter, based on strengths and availability.</dd>
<dt>Tasks</dt><dd>Break the project into small tasks, each with one owner and a due date.</dd>
<dt>Shared documents</dt><dd>Work in one cloud document, such as Google Docs or Microsoft OneDrive, instead of emailing copies back and forth. Keep a tracker with the timeline, tasks, owners, and deadlines.</dd>
<dt>Deadlines</dt><dd>Set milestones for each phase, with internal deadlines a few days before the real one.</dd>
<dt>Accountability</dt><dd>Check progress at every meeting. If someone falls behind, raise it early, privately and kindly.</dd>
<dt>Conflict</dt><dd>Talk about disagreements openly and focus on solving the problem, not on blame.</dd>
</dl>
<h2 id="organize">Organizing the project</h2>
<ol>
<li><strong>Kick-off meeting:</strong> discuss goals, scope, and deliverables; assign roles; set expectations, including how quickly to reply to messages.</li>
<li><strong>Planning:</strong> build a timeline with milestones and a shared task tracker.</li>
<li><strong>Doing the work:</strong> update the tracker as you go, and meet regularly to review progress and solve problems.</li>
<li><strong>Finishing:</strong> combine everyone’s work, then review the whole thing together and edit for consistency.</li>
<li><strong>Submitting:</strong> check every requirement, and submit on time.</li>
</ol>
<h2 id="narrated">Creating a narrated group presentation</h2>
<ul>
<li>Each member contributes a section and records the narration for their own slides.</li>
<li>Agree on one template, font, and color scheme before anyone builds slides.</li>
<li>Rehearse together so transitions between speakers are smooth.</li>
<li>Test the recording equipment and software before the final recording.</li>
<li>Have one person combine the clips, then watch the full presentation together before submitting.</li>
</ul>
<h2 id="charter">Self-check: write a team charter</h2>
<p>At your first meeting, write a short agreement that answers these questions. Everyone should have a copy.</p>
<ol class="questions">
<li>How will we communicate, and how quickly will we reply?</li>
<li>Who is responsible for each role and task?</li>
<li>Where will our shared files live?</li>
<li>What are our internal deadlines?</li>
<li>What will we do if someone misses a deadline or we disagree?</li>
</ol>
<h2 id="sources">Sources</h2>
<p>This chapter is adapted from my course handout <em>Audience Analysis, Usability Study, and Working Effectively in Groups</em>.</p>
{BACK}"""
page("working-in-groups","Working in Groups","How to collaborate effectively, especially remotely: communication, roles, shared documents, deadlines, conflict, narrated group presentations, and a team charter.",wg)

# ---------------- Presentations ----------------
def vid2(i,title): return f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{i}" title="{title}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div><p class="note"><a href="https://youtu.be/{i}">Watch on YouTube</a>. Turn on captions with the CC button.</p>'
slides=('<div class="pair"><figure class="ex before"><p class="tag">Hard to use</p><div class="slide bad"><p class="st">Our Findings From The Usability Study That We Conducted</p><p class="sb">The participants in our study, of which there were five, were asked to complete a series of tasks on the website, including finding tuition costs, locating the application, and finding a phone number for financial aid, and most of them had trouble with at least one task, especially the tuition task, which took an average of 3 minutes and 40 seconds…</p></div><figcaption>A full paragraph in small type, a long title, and low-contrast text. The audience reads instead of listening.</figcaption></figure>'
'<figure class="ex after"><p class="tag">Easy to use</p><div class="slide good"><p class="st">Tuition was hardest to find</p><p class="big">4 of 5</p><p class="sb2">participants needed more than 3 minutes</p></div><figcaption>One idea, large type, strong contrast. The speaker explains the details out loud.</figcaption></figure></div>')
dp=f"""{CR}<h1>Delivering Presentations</h1>
<p class="lede">Presentations are part of professional life. You may give one to get hired, to win or keep a client, to share research at a conference, to speak for your company in the community, or to make your case for a promotion. Good presentations are planned, practiced, and designed for listeners, not readers.</p>
<div class="toc" role="navigation" aria-label="In this chapter"><p><strong>In this chapter</strong></p><ol>
<li><a href="#prepare">Preparing and delivering</a></li><li><a href="#slides">Designing slides</a></li><li><a href="#software">Presentation software</a></li><li><a href="#watch">Spot the mistakes</a></li><li><a href="#assignment">Assignment</a></li></ol></div>
<h2 id="prepare">Ten guidelines for preparing and delivering</h2>
<ol>
<li><strong>Know your listeners.</strong> Tailor your content to what they need, and keep it concise.</li>
<li><strong>Use the preacher’s maxim:</strong> tell them what you’re going to tell them, tell them, then tell them what you told them. It’s the ABC format again: introduction, body, conclusion.</li>
<li><strong>Stick to a few main points.</strong> Three well-supported points beat ten rushed ones.</li>
<li><strong>Put your outline on note cards or in the speaker notes,</strong> not on the slides.</li>
<li><strong>Practice, practice, practice:</strong> in front of a mirror, by recording audio to check your pace, in front of a friend for feedback, and on video to check your body language and eye contact.</li>
<li><strong>Speak with energy and purpose,</strong> and show interest in your subject.</li>
<li><strong>Avoid filler words</strong> such as <em>um</em>, <em>uh</em>, and <em>like</em>. A pause sounds more confident than a filler.</li>
<li><strong>Use rhetorical questions</strong> as a hook at the start, to transition between points, or just before the conclusion.</li>
<li><strong>Make eye contact.</strong> In a recorded presentation, look at the camera.</li>
<li><strong>Use natural gestures and confident posture.</strong></li>
</ol>
<h2 id="slides">Designing slides</h2>
<ul>
<li><strong>Ask about your audience’s preferences</strong> if you can: slides, handouts, or a live demo?</li>
<li><strong>Match every visual to your content.</strong> No random pictures.</li>
<li><strong>Keep it simple.</strong> Avoid <em>chartjunk</em>, decoration that doesn’t carry information.</li>
<li><strong>Limit text,</strong> and use white space. A slide is not a document.</li>
<li><strong>Use large type:</strong> at least 24-point for body text, in a sans-serif font, so it can be read from the back of the room.</li>
<li><strong>Vary your visuals</strong> with charts, diagrams, and images, not only bullet lists.</li>
<li><strong>Use color carefully:</strong> three or four colors at most, strong contrast (no yellow on white), and awareness of color and culture.</li>
<li><strong>Leave each slide up long enough</strong> for the audience to absorb it.</li>
<li><strong>Save handouts for the end,</strong> or email the slides afterward, so the audience listens instead of reads.</li>
<li><strong>Plan for technology to fail.</strong> Save copies in several places, and have a backup, such as a printout or an activity.</li>
</ul>
{slides}
<h2 id="software">Presentation software</h2>
<dl class="qualities">
<dt>PowerPoint</dt><dd>The most common choice, with built-in tools for recording narration.</dd>
<dt>Google Slides</dt><dd>Free, browser-based, and easy for groups to edit together.</dd>
<dt>Keynote</dt><dd>Apple’s presentation app for Mac, iPhone, and iPad.</dd>
<dt>LibreOffice Impress</dt><dd>A free, open-source alternative to PowerPoint.</dd>
<dt>Prezi, Canva, and Visme</dt><dd>Design-focused tools with templates and motion. Use effects sparingly so they don’t distract.</dd>
<dt>Screen recorders</dt><dd>Tools that capture your screen and voice, useful for narrated presentations and demos. Your school may provide one.</dd>
</dl>
<h2 id="watch">Spot the mistakes</h2>
<p>Watch this short presentation and list everything the presenter does wrong. If you’re working with a group, compare lists.</p>
{vid2("ATfY8dvbuFg","Delivering a bad presentation - spot the mistakes, by University of Bedfordshire")}
<h2 id="assignment">Assignment: Industry Introduction</h2>
<div class="ex"><p class="tag">Assignment</p>
<p>Create a narrated presentation of about 10 minutes, in PowerPoint, Prezi, or a similar tool, that introduces an industry linked to your major. Include:</p>
<ul>
<li>A description of the industry and its history</li>
<li>A market analysis, including growth trends</li>
<li>The major companies and competitors</li>
<li>The types of products or services offered</li>
<li>A demographic analysis of consumers</li>
<li>Employment possibilities and trends</li>
</ul>
<p>Every statistic must come from a credible source and be cited in APA or MLA style, with in-text citations on the slides and a reference list on the final slide. See <a href="/evaluating-and-organizing-research/">Evaluating and Organizing Research</a>; the <a href="https://www.bls.gov/ooh/">Occupational Outlook Handbook</a> is a good place to start on employment.</p></div>
<h2 id="sources">Sources</h2>
<p>This chapter is adapted from my course materials <em>Preparing for Presentations</em>, <em>Delivering Presentations</em>, and <em>Types of Presentation Software</em>.</p>
<ul class="refs"><li>University of Bedfordshire. (n.d.). <em>Delivering a bad presentation: Spot the mistakes</em> [Video]. YouTube. <a href="https://youtu.be/ATfY8dvbuFg">https://youtu.be/ATfY8dvbuFg</a></li></ul>
{BACK}"""
page("delivering-presentations","Delivering Presentations","Ten guidelines for preparing and delivering presentations, slide design, presentation software, a spot-the-mistakes video, and the Industry Introduction assignment.",dp)

# ---------------- Midterm review ----------------
mr=[("What does KISS stand for, and why does it matter for readers whose first language isn’t English?","Keep it short and simple. Short sentences and simple words are easier for everyone to understand, and especially for readers working in a second language, who may translate as they read.","technical-writing-the-art-of-clarity/#kiss"),
("What are first and second person, and how are they used in technical writing?","First person is the writer (<em>I</em>, <em>we</em>); second person is the reader (<em>you</em>). Second person is standard in instructions because it speaks directly to the person doing the task. First person works for recommendations (<em>I recommend</em>) and correspondence.","style-in-technical-writing/#inclusive"),
("When should you use bullets, and when numbered lists?","Use numbers when order matters, as in steps, or when readers need to refer to items. Use bullets when order doesn’t matter.","document-design-and-visuals/#lists"),
("What’s the difference between active and passive voice, and why is active usually preferred?","In active voice the subject does the action; in passive voice it receives the action. Active voice is shorter and clearer, and it shows who is responsible.","technical-writing-the-art-of-clarity/#active"),
("Why does audience matter? Compare a general audience with a technical one.","Audience decides your vocabulary, level of detail, and examples. A general audience needs terms defined and steps spelled out; a technical audience can handle specialized terms and less background.","technical-writing-the-art-of-clarity/#audience"),
("Why use action verbs in directions?","They tell the reader exactly what to do, make each step one clear action, and keep steps short.","writing-instructions/#steps"),
("What does parallelism mean in a list? Give an example.","Every item uses the same grammatical form. <em>Install the software, create an account, sign in</em> is parallel because each item starts with a verb.","document-design-and-visuals/#lists"),
("What’s the difference between plain English and Simplified English?","Plain language is writing your audience can understand the first time, required in many U.S. federal documents. Simplified Technical English is stricter: a controlled vocabulary and sentence rules, developed in aerospace for international readers.","style-in-technical-writing/#plain"),
("How long should a cover letter and a résumé be?","A cover letter: one page. A résumé: one page, or two if you have extensive relevant experience.","resumes-and-cover-letters/#resume"),
("How do process explanations and instructions differ?","Process explanations help readers understand a process they won’t perform, in objective third person. Instructions help readers do the task themselves, in second person and the imperative mood.","writing-instructions/#process"),
("What is the Occupational Outlook Handbook, and what does it offer?","A free guide from the U.S. Bureau of Labor Statistics describing hundreds of occupations: duties, education, pay, and job outlook.","resumes-and-cover-letters/#posting"),
("Why should a résumé and cover letter be specific to each job?","Employers want evidence you meet their particular needs, and applicant tracking systems often screen for the posting’s keywords. Generic materials get passed over.","resumes-and-cover-letters/#posting"),
("How can a tool such as PaperRater help in a job search?","It checks your résumé and cover letter for grammar and spelling errors before you send them. Résumé-specific tools can also show how software reads your résumé.","lab-testing-your-resume-with-ai"),
("What’s the difference between a letter and a memo, and who reads each?","Letters go to readers outside your organization; memos go to readers inside it, especially when the message will be printed or posted.","letters-memos-and-email/#which"),
("What’s the difference between a simple and a compound sentence, and why are they preferred for a general audience?","A simple sentence has one independent clause; a compound sentence joins two. Both are easy to follow in one reading, so they work well for a general audience.","style-in-technical-writing/#sentences")]
q='<ol class="quiz">'+"".join(f'<li><p>{a}</p><details><summary>Check your answer</summary><p>{b} <a href="/{c}{"" if "#" in c else "/"}">Review this topic</a></p></details></li>' for a,b,c in [(a,b,c if "#" in c else c) for a,b,c in mr])+'</ol>'
mid=f"""{CR}<h1>Midterm Review</h1>
<p class="lede">Use these questions to check your understanding of the first half of the course. Try answering each one in your own words, out loud or on paper, before you open the sample answer. Each answer links to the chapter where the topic is covered.</p>
{q}
{BACK}"""
page("midterm-review","Midterm Review","Fifteen self-check questions covering the first half of the Technical Writing textbook, with sample answers and links to each topic.",mid)


# ---------------- Formal report ----------------
types=[("Equipment evaluation","Assesses the performance, condition, cost, and value of equipment or software","Purpose and equipment description; performance data from tests and observation; costs, including purchase, maintenance, energy, and repairs; strengths, weaknesses, and a recommendation to keep, repair, upgrade, or replace"),
("Progress or periodic report","Updates stakeholders on a project at regular intervals, such as weekly or monthly","Timeline and milestones; work completed and in progress; who did what; measures of progress; problems encountered and how they were handled; next steps"),
("Problem analysis","Investigates a specific problem to find its root causes","A clear definition and scope of the problem; evidence gathered from data, interviews, or documents; analysis of causes; possible solutions and how to judge them"),
("Recommendation report","Argues for a specific course of action, often after a problem analysis","Problem statement; analysis of options with pros and cons; specific, actionable recommendations; an implementation plan with timeline, resources, and risks")]
tt='<div class="tablewrap"><table><caption>Four common types of reports</caption><thead><tr><th scope="col">Type</th><th scope="col">Purpose</th><th scope="col">Usually includes</th></tr></thead><tbody>'+"".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in types)+'</tbody></table></div>'
parts=[("cover","Cover or title page","The report’s title, the authors, the date, and the organization or the reader it’s prepared for. If you’re given a template, follow it; it may differ from APA."),
("transmittal","Letter or memo of transmittal","A short cover note that hands the report to its reader. Use a memo for internal readers and a letter for external ones. Place it right after the cover page, state the report’s purpose and one major finding, thank anyone who helped, and follow normal memo or letter conventions."),
("toc","Table of contents","An outline of the report with page numbers, so readers can jump to what they need. Keep it readable, use parallel wording for entries, consider leaving out low-level headings, list the appendices, and proofread it against the final page numbers."),
("illustrations","List of illustrations","The number, title, and page of every table and figure."),
("summary","Executive summary","A one-page overview for busy readers, often the only page a decision-maker reads. It must make sense on its own: no jargon, no references to the body, only the most important findings, conclusions, and recommendations, in paragraph form. Write it last."),
("intro","Introduction","The report’s purpose, a description of the project, its scope (what is and isn’t covered), and, if helpful, a preview of how the report is organized."),
("discussion","Discussion sections","The heart of the report: methods, findings, and analysis. Move logically from facts to interpretation, use frequent headings and subheadings, break up long paragraphs with lists and visuals, and move excessive detail to an appendix."),
("conclusions","Conclusions and recommendations","What the findings mean, and what the reader should do. Make each recommendation specific and actionable, and tie it to a finding."),
("end","End material","References, appendices, and a glossary if needed. Raw data, survey questions, and interview transcripts belong here.")]
pl='<ol class="anatomy">'+"".join(f'<li id="{k}"><p class="pt">{t}</p><p>{d}</p></li>' for k,t,d in parts)+'</ol>'
rtypes=[("Each month, a clinic manager reports how far along the new scheduling system rollout is, what’s finished, and what’s behind.","Progress or periodic report"),
("A lab tests two models of 3D printer for speed, print quality, and maintenance cost to decide which to keep.","Equipment evaluation"),
("Customer complaints doubled last quarter, and the support team investigates why.","Problem analysis"),
("After studying three tutoring platforms, a committee argues for adopting one and explains how to roll it out.","Recommendation report")]
rq='<ol class="quiz">'+"".join(f'<li><p>{a}</p><details><summary>Which type?</summary><p><strong>{b}.</strong></p></details></li>' for a,b in rtypes)+'</ol>'
fr=f"""{CR}<h1>Writing a Formal Report</h1>
<p class="lede">A report presents information in a structured, organized way so that readers can understand a situation and make decisions. Reports inform, analyze, and persuade, and they’re among the most important documents in any workplace, from a one-page weekly update to a long study with recommendations.</p>
<div class="toc" role="navigation" aria-label="In this chapter"><p><strong>In this chapter</strong></p><ol>
<li><a href="#informal">Informal and formal reports</a></li><li><a href="#types">Four common types</a></li><li><a href="#guidelines">Guidelines for every report</a></li><li><a href="#principles">Three principles of formal reports</a></li><li><a href="#parts">The nine parts of a formal report</a></li><li><a href="#sample">Sample executive summary</a></li><li><a href="#assignment">Assignment</a></li><li><a href="#practice">Practice</a></li></ol></div>
<h2 id="informal">Informal and formal reports</h2>
<div class="tablewrap"><table><caption>Informal and formal reports compared</caption><thead><tr><th scope="col"></th><th scope="col">Informal report</th><th scope="col">Formal report</th></tr></thead><tbody>
<tr><th scope="row">Length</th><td>Short, often one to three pages</td><td>Longer, often six to ten pages or more</td></tr>
<tr><th scope="row">Format</th><td>Memo, letter, or email</td><td>Nine distinct parts, from cover page to appendices</td></tr>
<tr><th scope="row">Scope</th><td>One specific topic or update</td><td>A complex project, often for readers with different levels of technical knowledge</td></tr>
<tr><th scope="row">Tone</th><td>Direct and conversational, but still professional</td><td>Objective and formal: no slang or contractions, and opinions clearly labeled as conclusions</td></tr>
<tr><th scope="row">Readers</th><td>Usually inside the organization</td><td>Inside or outside the organization, such as executives, clients, investors, or agencies</td></tr>
<tr><th scope="row">Examples</th><td>Weekly status updates, meeting minutes, short trip reports</td><td>Feasibility studies, annual reports, research and recommendation reports</td></tr>
</tbody></table></div>
<h2 id="types">Four common types</h2>
{tt}
<h2 id="guidelines">Guidelines for every report</h2>
<ol>
<li><strong>Plan before you write.</strong> Define your purpose, your readers, and what they expect, and build a detailed outline.</li>
<li><strong>Separate fact from opinion.</strong> Move logically from findings, to conclusions, to recommendations, and make it clear which is which.</li>
<li><strong>Make the text easy to read</strong> with headings, lists, and white space.</li>
<li><strong>Use visuals to clarify and persuade:</strong> tables for exact values, charts for trends and comparisons, diagrams for processes. See <a href="/document-design-and-visuals/">Document Design and Visuals</a>.</li>
<li><strong>Analyze your audience first.</strong> Use the worksheet in <a href="/audience-purpose-and-context/#analysis">Audience, Purpose, and Context</a>.</li>
<li><strong>Edit carefully:</strong> first for clarity and organization, then for conciseness, then for style-guide consistency, and finally for spelling and grammar. Have someone else read it too.</li>
</ol>
<h2 id="principles">Three principles of formal reports</h2>
<dl class="qualities">
<dt>Write different parts for different readers</dt><dd>An executive may read only the executive summary; a technical specialist may go straight to the discussion and appendices. Each part should serve the reader most likely to use it.</dd>
<dt>Put important information first</dt><dd>Key findings and recommendations should be easy to find, in the executive summary and again at the start of the conclusions.</dd>
<dt>Repeat key points when necessary</dt><dd>Because readers skip around, it’s fine for the most important points to appear in more than one part.</dd>
</dl>
<h2 id="parts">The nine parts of a formal report</h2>
{pl}
<h2 id="sample">Sample executive summary</h2>
<p>This example is fictional. Notice that it stands on its own: no jargon, no references to sections of the report, and only the most important findings and recommendations.</p>
<div class="letter"><p><strong>Executive Summary</strong></p>
<p>Our team evaluated StudyBuddy, a free mobile app that helps college students plan study time, to decide whether the college should recommend it to new students. Each team member used a different research method: a survey of 42 students, interviews with five frequent users, a two-week diary study of our own use, and a feature comparison with two competing apps.</p>
<p>Students found StudyBuddy’s reminders useful, and most survey respondents who tried it kept using it for at least two weeks. However, the app does not sync with the college’s learning management system, so students must enter every due date by hand, which was the most common complaint in both the survey and the interviews.</p>
<p>We recommend that the college list StudyBuddy as one optional planning tool in new-student orientation, alongside instructions for entering due dates, and that it revisit the recommendation if the app adds calendar syncing.</p></div>
<h2 id="assignment">Assignment: Formal Report (group)</h2>
<div class="ex"><p class="tag">Assignment</p>
<p>With your group, write a formal report of seven to nine pages, for an internal audience, that includes all nine parts. Investigate one mobile or web application (an app, not a website), and have each member use a different primary research method on it, such as a survey, interviews, observation, or a feature comparison. This is not a usability study. Cite all outside sources.</p>
<div class="tablewrap"><table class="words"><caption>Suggested page plan</caption><thead><tr><th scope="col">Part</th><th scope="col">Page</th></tr></thead><tbody>
<tr><td>Cover or title page</td><td>1</td></tr><tr><td>Memo of transmittal</td><td>2</td></tr><tr><td>Table of contents</td><td>3</td></tr><tr><td>List of illustrations</td><td>4</td></tr><tr><td>Executive summary (write it last)</td><td>5</td></tr><tr><td>Introduction</td><td>6</td></tr><tr><td>Discussion sections (at least two pages)</td><td>7–8</td></tr><tr><td>Conclusions and recommendations</td><td>9</td></tr><tr><td>End material: references (usually APA, or the style your style guide specifies) and appendices</td><td>10</td></tr>
</tbody></table></div>
<p>See <a href="/working-in-groups/">Working in Groups</a> and <a href="/evaluating-and-organizing-research/">Evaluating and Organizing Research</a>.</p></div>
<h2 id="practice">Practice: which type of report?</h2>
{rq}
<p>To connect these types to your own career, try the <a href="/lab-four-common-reports/">Four Common Reports in Your Field</a> lab.</p>
<h2 id="sources">Sources</h2>
<p>This chapter is adapted from my course materials <em>Week Overview: Report Writing</em> and <em>Informal and Formal Reports</em>. The four report types and the nine-part structure follow Pfeiffer and Adkins.</p>
<ul class="refs"><li>Pfeiffer, W. S., &amp; Adkins, K. A. (2012). <em>Technical communication fundamentals</em>. Pearson.</li></ul>
{BACK}"""
page("writing-a-formal-report","Writing a Formal Report","Informal and formal reports, four common report types, guidelines, the nine parts of a formal report, a sample executive summary, and the group Formal Report assignment.",fr)


# ---------------- Lab: reports in your field ----------------
ex=[("Nursing and health","Comparing two models of infusion pump on accuracy, safety alarms, and cost","Monthly update on a hospital unit’s fall-prevention initiative","Investigating why medication errors rose on the night shift","Recommending a new patient discharge checklist"),
("Information technology","Deciding whether to repair or replace aging office laptops","Weekly status of a network upgrade","Finding the root cause of repeated email outages","Choosing between two help-desk ticketing systems"),
("Business and accounting","Evaluating whether a point-of-sale system is worth its fees","Quarterly sales report to managers","Analyzing why customer returns increased","Recommending whether to open a second location"),
("Criminal justice","Testing body-worn cameras for battery life and video quality","Progress on a community policing program","Studying why response times are longer in one district","Recommending a new evidence-tracking procedure"),
("Early childhood education","Evaluating classroom tablets for durability and learning value","Periodic report to parents on a reading program","Analyzing why attendance drops on Fridays","Recommending a new curriculum"),
("Engineering technology and trades","Comparing two welding machines on output and maintenance","Progress report on a construction project’s milestones","Investigating repeated failures of a production-line part","Recommending a preventive maintenance schedule")]
lab4=["Equipment evaluation","Progress report","Problem analysis","Recommendation"]
et='<div class="fields">'+"".join(f'<section class="field"><h3>{r[0]}</h3><dl>'+"".join(f"<dt>{lab4[k]}</dt><dd>{c}</dd>" for k,c in enumerate(r[1:]))+'</dl></section>' for r in ex)+'</div>'
lr=f"""{CR}<h1>Lab: The Four Common Reports in Your Field</h1>
<p class="lede">The four common report types show up in almost every career. This lab asks you to imagine where you’ll write, or read, each one in yours.</p>
<aside class="callout"><div class="kg-callout-text"><strong>Self-check.</strong> Write your answers first, then open the examples to compare.</div></aside>
<h2 id="types">The four reports</h2>
<dl class="qualities">
<dt>Equipment evaluations</dt><dd>Assess the performance, functionality, and cost-effectiveness of equipment or technology, often to decide whether to upgrade, replace, or keep it.</dd>
<dt>Progress or periodic reports</dt><dd>Update stakeholders on ongoing projects or tasks, so they can track progress, spot challenges, and adjust.</dd>
<dt>Problem analyses</dt><dd>Identify and understand the root cause of a problem, analyze its impact, and suggest possible solutions.</dd>
<dt>Recommendation reports</dt><dd>Compare options for solving a problem, weigh their pros and cons, and make a well-supported recommendation.</dd>
</dl>
<h2 id="reflect">Reflect</h2>
<ol class="questions">
<li>For each of the four types, describe one report you might write or read in your field. Be specific: what would it evaluate, track, investigate, or recommend?</li>
<li>Who would read each report, and what decision would it help them make?</li>
<li>What kind of evidence would each report need: measurements, cost figures, interviews, observations, or something else?</li>
<li>Which type do you expect to write most often in your career, and why?</li>
</ol>
<details><summary>Check your thinking: examples from different fields</summary>{et}
<p>Notice that the types often connect: a problem analysis leads to a recommendation report, and a progress report tracks the recommendation once it’s adopted.</p></details>
<p>See <a href="/writing-a-formal-report/#types">Four common types</a> in <em>Writing a Formal Report</em>.</p>
{BACK}"""
page("lab-four-common-reports","Lab: The Four Common Reports in Your Field","A self-check lab: connect equipment evaluations, progress reports, problem analyses, and recommendation reports to your own field.",lr)


# ---------------- Audience, purpose, context ----------------
qs=[("Who are your readers?","The student success committee at our college."),
("What organization do they work for, and what are their positions or titles?","The college. The committee includes the dean of students, the director of advising, two faculty members, and the orientation coordinator."),
("What is their occupation, profession, or field?","Higher education administration, academic advising, and teaching."),
("What do they need from this report, or why are they interested?","They choose which tools to recommend to new students at orientation, and they want students to succeed in their first semester. They need to know whether this app actually helps students and whether recommending it could cause problems."),
("How will they use the information?","To decide whether to add the app to the orientation materials, and how to explain it to students. They may forward the executive summary to the vice president, who approves orientation changes."),
("What do they know, and not know, about the topic? What are their technical limitations?","They know a lot about student success and the college’s learning management system, but most haven’t used this app. They’re comfortable with common technology but aren’t app developers, so we should define terms like <em>sync</em> and <em>push notification</em> and avoid technical detail about how the app is built.")]
ws='<ol class="questions">'+"".join(f"<li>{q}</li>" for q,_ in qs)+'</ol>'
sm='<dl class="qualities">'+"".join(f"<dt>{q}</dt><dd>{a}</dd>" for q,a in qs)+'</dl>'
apc=f"""{CR}<h1>Audience, Purpose, and Context</h1>
<p class="lede">Every technical document is written for particular readers, for a particular reason, in a particular situation. Before you draft anything substantial, answer three questions: <em>Who will read this? Why am I writing it? What are the circumstances?</em> The answers drive every choice you make, from vocabulary and level of detail to format and length.</p>
<h2 id="audience">Audience</h2>
<p>Most documents have more than one kind of reader:</p>
<dl class="qualities">
<dt>Primary readers</dt><dd>The people you’re writing to, who will act on the document or make a decision with it.</dd>
<dt>Secondary readers</dt><dd>People who will also read it or parts of it: a supervisor who approves the decision, a technician who carries it out, a colleague it gets forwarded to.</dd>
</dl>
<p>For each group, consider their position, their field, what they already know, what they need, and what they’ll do with your document. Readers with different technical backgrounds may need different parts of the same document, which is why a formal report has an executive summary for decision-makers and detailed discussion sections for specialists.</p>
<h2 id="purpose">Purpose</h2>
<p>Technical documents usually aim to <strong>inform</strong>, <strong>instruct</strong>, or <strong>persuade</strong>, and many do more than one. Write your purpose in a sentence that names what the reader should know or do afterward: <em>After reading this report, the committee will be able to decide whether to recommend the app at orientation.</em></p>
<h2 id="context">Context</h2>
<p>Context is everything about the situation that affects how your document will be read:</p>
<ul>
<li><strong>Timing:</strong> is there a deadline or a meeting where the decision will be made?</li>
<li><strong>Medium:</strong> will it be read on paper, on a laptop, or on a phone?</li>
<li><strong>Attitude:</strong> are readers likely to welcome your message, or resist it?</li>
<li><strong>Constraints:</strong> budget, policy, regulations, or your organization’s style guide.</li>
</ul>
<h2 id="analysis">Audience analysis worksheet</h2>
<p>Answer these questions before you start a major document, such as a formal report. If you’re working in a group, answer them together so everyone writes for the same reader.</p>
{ws}
<details><summary>See a sample audience analysis</summary><p>This sample goes with the fictional app study used for the <a href="/writing-a-formal-report/#sample">sample executive summary</a> in <em>Writing a Formal Report</em>.</p>{sm}</details>
<p>For practice adapting to very different readers, try the <a href="/lab-instructions-for-two-audiences/">Instructions for Two Audiences</a> lab.</p>
<h2 id="sources">Sources</h2>
<p>The audience analysis questions are from my course lab <em>Audience Analysis for the Formal Report</em>.</p>
{BACK}"""
page("audience-purpose-and-context","Audience, Purpose, and Context","How to analyze primary and secondary readers, state your purpose, and account for context, with an audience analysis worksheet and a sample.",apc)


# ---------------- Formal proposal ----------------
fp=f"""{CR}<h1>Writing a Formal Proposal</h1>
<p class="lede">A proposal is a document written to convince readers to adopt an idea, a product, or a service. A formal proposal is built almost exactly like a formal report, with the same nine parts. The difference is purpose: a report informs and analyzes, while a proposal persuades readers to take a specific action.</p>
<div class="toc" role="navigation" aria-label="In this chapter"><p><strong>In this chapter</strong></p><ol>
<li><a href="#kinds">Kinds of proposals</a></li><li><a href="#vs">Reports and proposals compared</a></li><li><a href="#parts">The nine parts, tuned for persuasion</a></li><li><a href="#benefits">Features and benefits</a></li><li><a href="#ideas">Finding a topic</a></li><li><a href="#assignment">Assignment</a></li><li><a href="#check">Self-check</a></li></ol></div>
<h2 id="kinds">Kinds of proposals</h2>
<ul>
<li><strong>Solicited or unsolicited.</strong> A solicited proposal answers a request; an unsolicited proposal is one you initiate because you see a need.</li>
<li><strong>RFPs.</strong> Organizations send out a request for proposals when they want approaches to a problem, bids or pricing, or applications for grants and fellowships. An RFP sets out what the proposal must include, and you must follow it exactly.</li>
<li><strong>In-house, sales, and grant proposals.</strong> In-house proposals go to decision-makers in your own organization; sales proposals go to potential clients; grant proposals ask a funder for money for a project.</li>
</ul>
<div class="tablewrap"><table><caption>Informal and formal proposals</caption><thead><tr><th scope="col"></th><th scope="col">Informal proposal</th><th scope="col">Formal proposal</th></tr></thead><tbody>
<tr><th scope="row">Length</th><td>Five pages or fewer</td><td>More than five pages</td></tr>
<tr><th scope="row">Projects</th><td>Small</td><td>Larger</td></tr>
<tr><th scope="row">Format</th><td>Letter or memo, using the ABC format</td><td>Nine parts, like a formal report</td></tr>
</tbody></table></div>
<p>For informal proposals, see <a href="/letters-memos-and-email/#proposals">Letters, Memos, and Email</a>.</p>
<h2 id="vs">Reports and proposals compared</h2>
<p>You might write a report that evaluates a product and a proposal to adopt it. The topic is the same, but every section of the proposal is aimed at persuasion.</p>
<div class="pair"><div class="ex specimen"><p class="tag">Formal report</p><p><strong>Report</strong></p><p>Purpose: inform and analyze.</p><p>Discussion: what we found, presented objectively.</p><p>Conclusion: what the findings mean and what we recommend.</p></div><div class="ex specimen"><p class="tag">Formal proposal</p><p><strong>Proposal</strong></p><p>Purpose: persuade readers to act.</p><p>Discussion: why this solution is the right one, how it will work, and what it will cost.</p><p>Conclusion: a clear call to adopt the proposal, and the benefits of doing so.</p></div></div>
<h2 id="parts">The nine parts, tuned for persuasion</h2>
<p>The parts are the same as in a <a href="/writing-a-formal-report/#parts">formal report</a>. Here’s what changes:</p>
<dl class="qualities">
<dt>1. Cover or title page</dt><dd>Make the title state what you’re proposing: <em>A Proposal to Add Telehealth Follow-Up Visits</em>.</dd>
<dt>2. Letter or memo of transmittal</dt><dd>A letter for external readers, a memo for internal ones. Name the proposal and its main benefit.</dd>
<dt>3. Table of contents</dt><dd>Finish it last, once page numbers are final.</dd>
<dt>4. List of illustrations</dt><dd>As in a report.</dd>
<dt>5. Executive summary</dt><dd>The most persuasive page in the document, because it may be the only one a decision-maker reads. Summarize the problem or opportunity, your solution, its main benefits, and what you’re asking for. Write it last.</dd>
<dt>6. Introduction</dt><dd>Introduce the problem or opportunity and why it matters now. Because proposal readers are often a mix of technical and non-technical people, define the key terms and ideas readers need to understand your proposal.</dd>
<dt>7. Discussion sections</dt><dd>Describe the solution, its features and benefits, and why it’s feasible. Address readers’ likely concerns, and lay out the implementation plan: steps, timeline, people, and costs.</dd>
<dt>8. Conclusion</dt><dd>Restate the key benefits and clearly ask for the action you want. Leave no doubt about what should happen next.</dd>
<dt>9. Appendices</dt><dd>Supporting data, detailed budgets, research, and references.</dd>
</dl>
<h2 id="benefits">Features and benefits</h2>
<p>A <strong>feature</strong> is what something is or does. A <strong>benefit</strong> is what that feature does for the reader. Proposals persuade with benefits, backed by features.</p>
{pair('<p>The scheduling system includes automated text reminders.</p>','<p>Automated text reminders could reduce missed appointments, recovering revenue and freeing staff from reminder calls.</p>',"Feature only","Feature plus benefit")}
<h2 id="ideas">Finding a topic</h2>
<p>Think about a business or organization in the field you plan to work in. What could it offer, or do better?</p>
<ul>
<li>A <strong>product</strong> you’d like a business in your field to offer</li>
<li>A <strong>service</strong> you’d like a business in your field to offer</li>
<li>A way for an organization to <strong>operate better or more efficiently</strong></li>
</ul>
<h2 id="assignment">Assignment: Formal Proposal</h2>
<div class="ex"><p class="tag">Assignment</p>
<p>Write a formal proposal of seven to nine pages that includes all nine parts. The topic must come from your intended field of employment.</p>
<ul>
<li>The audience is external, so use a <strong>letter of transmittal</strong>.</li>
<li>Because proposal readers often include both technical and non-technical people, your introduction must explain the terms and ideas needed to understand your proposal.</li>
<li>Include an introduction, a description of features and benefits, and a conclusion.</li>
<li>The cover page, table of contents, and list of illustrations don’t count toward the page length.</li>
</ul></div>
<h2 id="check">Self-check</h2>
<ol class="questions">
<li>Could a busy decision-maker understand what you propose, and why, from the executive summary alone?</li>
<li>Does your introduction define every term a non-technical reader would need?</li>
<li>Does each feature you describe come with a benefit to the reader?</li>
<li>Have you answered the reader’s likely objections, such as cost, time, or risk?</li>
<li>Does your conclusion ask for a specific action?</li>
</ol>
<h2 id="sources">Sources</h2>
<p>This chapter is adapted from my course materials <em>Proposals</em> and <em>Formal Proposals</em>. For more detail and a full sample proposal, see the chapter on proposals in Pfeiffer and Adkins.</p>
<ul class="refs"><li>Pfeiffer, W. S., &amp; Adkins, K. A. (2012). <em>Technical communication fundamentals</em>. Pearson.</li></ul>
{BACK}"""
page("writing-a-formal-proposal","Writing a Formal Proposal","How formal proposals differ from formal reports, kinds of proposals and RFPs, the nine parts tuned for persuasion, features and benefits, and the Formal Proposal assignment.",fp)


# ---------------- Final portfolio ----------------
pf=f"""{CR}<h1>Building Your Final Portfolio</h1>
<p class="lede">A portfolio shows what you can do. Instead of telling an employer you can write instructions or a proposal, you show them, and you explain the skills and process behind the work. Your final portfolio collects your best work from this course, revised using the feedback you received.</p>
<h2 id="revise">1. Revise with feedback</h2>
<p>Go back to each assignment and your instructor’s feedback. Make the changes the feedback asks for, and look for patterns: if several assignments had the same comment, fix it everywhere. A portfolio should show your best version of each piece, not the first draft.</p>
<h2 id="platform">2. Choose a platform</h2>
<dl class="qualities">
<dt>LinkedIn</dt><dd>Add documents to the Featured or Projects sections of your profile, where recruiters already look.</dd>
<dt>A personal website or blog</dt><dd>The most flexible option, and one you can keep growing after graduation.</dd>
<dt>Google Drive or OneDrive</dt><dd>A shared folder with a clear landing document. Check the sharing settings so anyone with the link can view.</dd>
<dt>Your school’s portfolio tool</dt><dd>Many learning management systems, including Canvas, offer a portfolio tool.</dd>
</dl>
<p>Whatever you choose, remove personal information you don’t want public, such as your home address or phone number, and get permission before including anything with classmates’ names or work.</p>
<h2 id="reflect">3. Explain each piece</h2>
<p>For each item, write a short reflection that answers:</p>
<ul>
<li><strong>What is it?</strong> The assignment and its audience and purpose.</li>
<li><strong>What skills does it show?</strong> Name them in the words an employer would use: audience analysis, document design, primary research, persuasive writing.</li>
<li><strong>How did you make it?</strong> Your process, from research and drafting to feedback and revision.</li>
<li><strong>What did you change?</strong> What you revised for the portfolio, and why.</li>
</ul>
{box("Sample reflection",'<p><strong>Instructions: How to Save a Google Doc as a PDF</strong></p><p>These instructions were written for a general, nontechnical audience. They show my ability to break a task into single-action steps, use annotated screenshots, and anticipate where readers get stuck. I tested the first draft with a family member who had never used Google Docs; she couldn’t find the File menu, so I added a screenshot with an arrow. For the portfolio, I revised the purpose statement to include the time required and added alt text to every image, based on my instructor’s feedback.</p>',"specimen")}
<h2 id="check">Self-check</h2>
<ol class="questions">
<li>Did you revise every piece based on feedback?</li>
<li>Does each piece have a reflection naming the skills it shows and the process you used?</li>
<li>Can someone who has never met you find their way around your portfolio easily?</li>
<li>Have you removed private information and checked that every link and file opens?</li>
</ol>
{BACK}"""
page("building-your-final-portfolio","Building Your Final Portfolio","How to revise your work with feedback, choose a portfolio platform, and write reflections that explain the skills and process behind each piece.",pf)

# ---------------- Landing page outline ----------------
L=lambda t,s=None: f'<li><a href="/{s}/">{t}</a></li>' if s else f'<li class="planned">{t}</li>'
units=[("Getting started",[L("Netiquette: A Crash Course in Online Etiquette","netiquette"),L("Lab: Following Someone Else’s Instructions","lab-following-instructions"),L("Lab: Your Elevator Pitch","lab-elevator-pitch")]),
("Foundations",[L("Technical Writing: The Art of Clarity","technical-writing-the-art-of-clarity"),L("Style in Technical Writing","style-in-technical-writing"),L("Audience, Purpose, and Context","audience-purpose-and-context"),L("Lab: Instructions for Two Audiences","lab-instructions-for-two-audiences"),L("Building Your Own Style Guide","building-your-own-style-guide")]),
("Designing documents",[L("Document Design and Visuals","document-design-and-visuals"),L("Designing a Brochure","designing-a-brochure"),L("Lab: Peer Review of a Brochure Draft","lab-peer-review-brochure"),L("Usability and Accessibility","usability-and-accessibility")]),
("Everyday workplace writing",[L("Writing Instructions","writing-instructions"),L("Letters, Memos, and Email","letters-memos-and-email")]),
("Presenting and collaborating",[L("Working in Groups","working-in-groups"),L("Delivering Presentations","delivering-presentations")]),
("Getting the job",[L("Résumés and Cover Letters","resumes-and-cover-letters"),L("Lab: Testing Your Résumé with an AI Tool","lab-testing-your-resume-with-ai"),L("Preparing for the Interview","preparing-for-the-interview"),L("Lab: What Not to Do in an Interview","lab-what-not-to-do-in-an-interview")]),
("Research and persuasion",[L("Evaluating and Organizing Research","evaluating-and-organizing-research"),L("Citing Sources and Avoiding Plagiarism","citing-sources-and-avoiding-plagiarism"),L("Primary Research Methods"),L("Writing a Formal Proposal","writing-a-formal-proposal"),L("Writing a Formal Report","writing-a-formal-report"),L("Lab: The Four Common Reports in Your Field","lab-four-common-reports")]),
("Review and portfolio",[L("Midterm Review","midterm-review"),L("Building Your Final Portfolio","building-your-final-portfolio")]),
("The writing process and AI",[L("I Shouldn’t Be Able to Tell You Used AI","i-shouldnt-be-able-to-tell-you-used-ai"),L("Showing Your Process: Drafts and Authorship Tracking")])]
u='<div class="units">'+"".join(f'<h2>{n}</h2><ul>{"".join(i)}</ul>' for n,i in units)+'</div>'
f="technical-writing/index.html"; s=open(f).read()
s=re.sub(r'<div class="units">.*?</div>(?=\s*<)',u,s,count=1,flags=re.S)
open(f,"w").write(s)
print("built")
