"""Split a WEEK-wise handout (e.g. CS621) into text/W01.txt ... (pages text from pypdf, VUBuddy footer lines removed).
   python tools/split_handout_weeks.py <full_text_with_PAGE_markers.txt> subjects/<CODE>/text
   Make the input with pypdf: one "<<<PAGE n>>>" line before each page text."""
import re, json, sys
src, outdir = sys.argv[1], sys.argv[2]
JUNK = {"CS621 VU","Tap here to join our","WhatsApp Channel","Get it on Google Play","Install VUBuddy App",
        "Free for Chrome","Add VUBuddy Extension"}
lines=[]
for ln in open(src).read().split("\n"):
    s=ln.strip()
    if s.startswith("<<<PAGE") or s in JUNK or re.fullmatch(r"\d{1,3}", s): continue
    lines.append(ln.rstrip())
weeks={}; cur=0
for ln in lines:
    m=re.fullmatch(r"\s*Week\s*(\d+)\s*", ln)
    if m: cur=int(m.group(1)); weeks.setdefault(cur,[]); continue
    weeks.setdefault(cur,[]).append(ln)
import os; os.makedirs(outdir,exist_ok=True)
idx={}
for w,ls in sorted(weeks.items()):
    name="W00-intro" if w==0 else f"W{w:02d}"
    t="\n".join(ls).strip()+"\n"
    open(f"{outdir}/{name}.txt","w").write(t)
    heads=[ls[i-1].strip() for i in range(1,len(ls)) if ls[i].strip()=="Objectives" and ls[i-1].strip()]
    idx[name]={"chars":len(t),"topics":heads}
open(f"{outdir}/index.json","w").write(json.dumps(idx,indent=1))
open(f"{outdir}/full.txt","w").write("\n".join(lines))
for k,v in idx.items(): print(k,v["chars"],v["topics"])
