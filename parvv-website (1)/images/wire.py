#!/usr/bin/env python3
"""
Swap Pexels placeholder <img> src -> locally generated assets/gen/<key>.jpg.
Maps by alt text (unambiguous). Only rewrites <img>s whose generated file EXISTS,
so it is safe to run after generating any subset. Backs up *.html once.
  python wire.py            # apply
  python wire.py --dry      # show what would change
"""
import os, re, sys, shutil

SITE = os.path.join(os.path.dirname(__file__), "..", "site")
GEN  = os.path.join(SITE, "assets", "gen")

ALT2KEY = {
 # hero
 "indian wedding mandap":"hero-mandap","wedding stage":"hero-stage","reception stage":"hero-reception",
 "evening celebration":"hero-evening","outdoor ceremony":"hero-outdoor",
 # hero thumbnails
 "banquet hall":"offer-hall","guests":"occ-sangeet","mandap and decor":"tour-mandap","all occasions":"occ-festive",
 # occasions
 "weddings":"occ-weddings","engagements":"occ-engagements","corporate events":"occ-corporate",
 "parties":"occ-parties","religious":"occ-religious","festive":"occ-festive",
 "sangeet and cocktail":"occ-sangeet","naming and milestones":"occ-naming",
 # what we offer
 "main hall":"offer-hall","catering":"offer-catering","stay rooms":"offer-rooms",
 "washrooms":"offer-washrooms","decor and stage":"offer-decor",
 # 3d tour
 "main banquet hall":"tour-hall","outdoor lawn and terrace":"tour-lawn",
 "bridal suite interior":"tour-bridal","groom suite lounge interior":"tour-groom","mandap":"tour-mandap",
 # app + corporate
 "celebration":"app-celebration","corporate event hall":"corp-hero","branded corporate stage":"corp-brand",
}

dry = "--dry" in sys.argv
img_re = re.compile(r'<img\b[^>]*>', re.I)
src_re = re.compile(r'src="[^"]*"')
alt_re = re.compile(r'alt="([^"]*)"', re.I)

for fn in ("index.html","corporate.html"):
    p = os.path.join(SITE, fn)
    if not os.path.exists(p): continue
    html = open(p, encoding="utf-8").read()
    n = 0; missing = set()
    def repl(m):
        global n
        tag = m.group(0)
        a = alt_re.search(tag)
        if not a: return tag
        key = ALT2KEY.get(a.group(1).strip().lower())
        if not key: return tag
        if not os.path.exists(os.path.join(GEN, key+".jpg")):
            missing.add(key); return tag
        if "pexels" not in tag and "assets/gen" not in tag: return tag
        n += 1
        return src_re.sub(f'src="assets/gen/{key}.jpg"', tag, count=1)
    new = img_re.sub(repl, html)
    print(f"{fn}: {n} <img> rewired" + (f"  (skipped, not yet generated: {sorted(missing)})" if missing else ""))
    if not dry and new != html:
        bak = p + ".prewire.bak"
        if not os.path.exists(bak): shutil.copy(p, bak)
        open(p, "w", encoding="utf-8").write(new)
