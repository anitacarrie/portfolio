"""Add an explicit all-rights-reserved notice to blog posts (not textbook pages). Safe to re-run.
Run after publishing a new post."""
import re,glob,os
os.chdir(os.path.dirname(__file__)+"/..")
for f in sorted(glob.glob("*/index.html")):
    s=open(f).read()
    if 'class="license"' in s or 'class="rights"' in s: continue
    m=re.search(r'datetime="(\d{4})',s)
    if not m or f.startswith("writing/"): continue
    note=f'<p class="rights">© {m.group(1)} Anita Gregory, PhD. All rights reserved. You’re welcome to link to this post; please ask before reproducing it.</p>'
    i=s.rfind("</article>"); open(f,"w").write(s[:i]+note+s[i:]); print("added",f)
