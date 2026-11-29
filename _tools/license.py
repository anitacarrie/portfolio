"""Add the CC BY-NC-SA 4.0 notice to every open-textbook page. Safe to re-run."""
import re,glob,os
os.chdir(os.path.dirname(__file__)+"/..")
URL="https://creativecommons.org/licenses/by-nc-sa/4.0/"
A=f'<a href="{URL}" rel="license">CC BY-NC-SA 4.0</a>'
BLOCK=('<div class="license"><a href="'+URL+'" rel="license"><img src="/assets/cc-by-nc-sa.svg" alt="Creative Commons BY-NC-SA 4.0 license" width="88" height="31"></a>'
 '<p>Commentary, study questions and original materials © Anita Gregory, PhD, licensed under '+A+'. '
 'You may share and adapt them for non-commercial purposes with credit, as long as you share your version under the same license. Reprinted texts are in the public domain.</p></div>')
pages=["open-textbooks"]
for f in sorted(glob.glob("*/index.html")):
    s=open(f).read(); m=re.search(r'<p class="crumbs">(.*?)</p>',s)
    if m and re.search(r'open-textbooks|open-anthology|/composition-i/|/technical-writing/|global-leadership',m.group(1)): pages.append(f.split('/')[0])
for p in pages:
    f=p+"/index.html"; s=open(f).read(); o=s
    s=re.sub(r'All commentary and study questions belong to me, Anita Gregory, PhD\. Handouts available may be used in the classroom with acknowledgment\. ?',
             f'All commentary, study questions and handouts are mine, Anita Gregory, PhD, licensed under {A}, so you’re welcome to use and adapt them in your classroom with credit.',s)
    s=s.replace('commentary and questions on the texts belong to Anita Gregory, PhD.',
                f'commentary and questions on the texts are by Anita Gregory, PhD, and licensed under {A}.')
    if 'class="license"' not in s:
        i=s.rfind("</article>"); s=s[:i]+BLOCK+s[i:]
    if s!=o: open(f,"w").write(s)
print(len(pages),"pages")
