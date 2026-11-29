"""Mark the current section in the top menu (aria-current). Safe to re-run; run after adding pages."""
import re,glob,os
os.chdir(os.path.dirname(__file__)+"/..")
TB=r'open-textbooks|open-anthology|/composition-i/|/technical-writing/|global-leadership'
for f in sorted(glob.glob("*/index.html")):
    p=f.split("/")[0]; s=open(f).read(); o=s
    s=re.sub(r' aria-current="page"','',s)
    m=re.search(r'<p class="crumbs">(.*?)</p>',s); cr=m.group(1) if m else ""
    if p=="open-textbooks" or re.search(TB,cr): t='/open-textbooks/'
    elif p=="writing" or ('datetime="' in s and 'class="rights"' in s): t='/writing/'
    elif p in("teaching-philosophy","next-step-feedback"): t='/#teaching'
    elif p=="cultural-loneliness": t='/#research'
    else: t=None
    if t: s=s.replace(f'<a href="{t}">',f'<a href="{t}" aria-current="page">',1)
    if s!=o: open(f,"w").write(s)
