#!/usr/bin/env python3
"""
Parvv venue image generator (Gemini).
Usage:
  export GEMINI_API_KEY=...            # free key: https://aistudio.google.com/apikey
  python gen.py bridal                 # one slot (test)
  python gen.py hero occasions         # whole groups
  python gen.py all                    # everything
  python gen.py --model pro all        # higher quality (gemini-3-pro-image-preview)
Outputs JPEGs into ../site/assets/gen/<key>.jpg at the target W x H.
"""
import os, sys, io
from google import genai
from google.genai import types
from PIL import Image

OUT = os.path.join(os.path.dirname(__file__), "..", "site", "assets", "gen")
os.makedirs(OUT, exist_ok=True)

# Shared brand style appended to every prompt.
STYLE = (
    " Photorealistic premium editorial photograph for a luxury Indian banquet venue. "
    "Warm palette of deep wine red (#7A1428), rich gold (#E3BB63) and cream. "
    "Soft natural daylight blended with warm ambient lighting, shallow depth of field, "
    "elegant and aspirational, ultra detailed, no text, no watermark, no logos, no brand names."
)

# key: (group, W, H, prompt)
SLOTS = {
 # ---- HERO (wide cinematic) ----
 "hero-mandap":   ("hero",1880,1057,"A grand Indian wedding mandap centerpiece inside a vast column-free banquet hall, lavish marigold and rose florals, golden drapes, crystal chandeliers, set up and empty before guests arrive, wide cinematic angle."),
 "hero-stage":    ("hero",1880,1057,"An opulent wedding reception stage with an ornate gold and wine backdrop, cascading floral arrangements, soft uplighting and plush seating, empty, wide angle."),
 "hero-reception":("hero",1880,1057,"An elegant reception dining setup in a luxury banquet hall, round tables with gold chargers and tall floral centerpieces, warm chandelier glow, empty and pristine, wide."),
 "hero-evening":  ("hero",1880,1057,"Evening celebration ambience in an upscale Indian banquet venue, warm fairy lights and golden glow, a decorated stage in the distance, festive yet refined, wide twilight tone."),
 "hero-outdoor":  ("hero",1880,1057,"An outdoor lawn wedding ceremony setup at golden hour, draped canopy, floral aisle, string lights, manicured garden venue, warm and romantic, wide."),
 # ---- OCCASIONS ----
 "occ-weddings":   ("occasions",900,900,"A radiant Indian wedding stage with mandap, marigold garlands and golden decor, joyful and grand."),
 "occ-engagements":("occasions",900,900,"An intimate engagement / ring ceremony decor setup, soft pastel and gold florals, ring platter, romantic close framing."),
 "occ-corporate":  ("occasions",1400,800,"A polished corporate event in a banquet hall: clean stage with podium, rows of seating, LED screen, professional warm lighting, conference / product-launch feel."),
 "occ-parties":    ("occasions",900,900,"A stylish private party / cocktail evening, lounge seating, mood lighting, gold accents, celebratory."),
 "occ-religious":  ("occasions",900,900,"A serene Indian religious ceremony setup, decorated puja mandap, flowers, brass lamps and diyas, devotional and warm."),
 "occ-festive":    ("occasions",900,900,"A festive Diwali-style celebration decor, marigold and diya arrangements, rangoli, golden festive lighting."),
 "occ-sangeet":    ("occasions",900,900,"A vibrant sangeet and cocktail night stage, colourful drapes, dance-floor lighting, energetic and glamorous."),
 "occ-naming":     ("occasions",900,900,"A tasteful naming ceremony / milestone celebration decor, pastel balloons and floral backdrop, cradle motif, warm and tender (no people)."),
 # ---- WHAT WE OFFER ----
 "offer-hall":     ("offer",900,675,"Interior of a large air-conditioned column-free banquet hall, chandeliers, polished floor, ready and empty, clean architectural wide shot."),
 "offer-catering": ("offer",900,675,"A lavish Indian catering buffet spread, gleaming chafing dishes, fresh garnishes, live counter, appetizing and abundant."),
 "offer-rooms":    ("offer",900,675,"A premium guest stay room interior, neatly made bed, warm bedside lighting, elegant and hotel-like, no people."),
 "offer-washrooms":("offer",900,675,"A spotless premium restroom / washroom interior, marble counters, gold fixtures, soft sconce lighting, hospitality-grade, no people."),
 "offer-decor":    ("offer",900,675,"A beautifully decorated event stage with floral backdrop, drapes and warm stage lighting, ready for a celebration."),
 # ---- 3D TOUR (immersive) ----
 "tour-hall":   ("tour",1600,1000,"Immersive interior of a grand banquet hall, 18-foot ceilings, chandeliers, modular stage, column-free, set and empty, wide immersive perspective."),
 "tour-lawn":   ("tour",1600,1000,"Immersive view of an outdoor lawn and terrace event space, manicured greenery, draped pergola, string lights, dusk, wide."),
 "tour-bridal": ("tour",1600,1000,"Immersive interior of a luxury Indian bridal suite, ornate vanity mirror, plush seating, soft window light, gold and wine accents, empty room, no people."),
 "tour-groom":  ("tour",1600,1000,"Immersive interior of a refined groom's suite lounge, leather and wood seating, grooming mirror, warm lamps, masculine elegant decor, empty room, no people."),
 "tour-mandap": ("tour",700,700,"A close ornate Indian mandap with floral and gold detailing, warm spotlight."),
 # ---- APP / CORPORATE ----
 "app-celebration":("misc",900,675,"A joyful Indian celebration moment in a decorated banquet hall, warm golden bokeh, festive."),
 "corp-hero":      ("misc",1880,1057,"A professional corporate event in an upscale banquet hall, stage with podium and large LED screen, rows of seated audience setup, clean corporate lighting, wide."),
 "corp-brand":     ("misc",900,675,"A branded corporate stage with a clean backdrop ready for a product launch, modern spotlighting, professional."),
}

AR = {(16,9):"16:9",(4,3):"4:3",(1,1):"1:1",(3,4):"3:4",(7,4):"16:9",(11,9):"4:3"}
def aspect(w,h):
    import math
    g=math.gcd(w,h); r=(w//g,h//g)
    if r in AR: return AR[r]
    return "16:9" if w/h>1.25 else ("3:4" if w/h<0.85 else "4:3")

def crop_to(im,w,h):
    tr=w/h; sr=im.width/im.height
    if sr>tr: nw=int(im.height*tr); x=(im.width-nw)//2; im=im.crop((x,0,x+nw,im.height))
    else:     nh=int(im.width/tr); y=(im.height-nh)//2; im=im.crop((0,y,im.width,y+nh))
    return im.resize((w,h), Image.LANCZOS)

def main():
    args=[a for a in sys.argv[1:]]
    model="gemini-2.5-flash-image"
    if "--model" in args:
        i=args.index("--model");
        if args[i+1]=="pro": model="gemini-3-pro-image-preview"
        del args[i:i+2]
    key=os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not key: sys.exit("ERROR: set GEMINI_API_KEY (free: https://aistudio.google.com/apikey)")
    sel=set()
    for a in args:
        if a=="all": sel=set(SLOTS)
        elif a in {"hero","occasions","offer","tour","misc"}: sel|={k for k,v in SLOTS.items() if v[0]==a}
        elif a in SLOTS: sel.add(a)
        elif a=="bridal": sel.add("tour-bridal")
    if not sel: sys.exit("Nothing selected. Try: bridal | hero | occasions | offer | tour | misc | all")
    client=genai.Client(api_key=key)
    for k in sorted(sel):
        grp,w,h,prompt=SLOTS[k]
        full=prompt+STYLE
        try:
            cfg=types.GenerateContentConfig(image_config=types.ImageConfig(aspect_ratio=aspect(w,h)))
            resp=client.models.generate_content(model=model,contents=full,config=cfg)
        except Exception as e:
            print(f"[{k}] aspect cfg failed ({e}); retrying plain");
            resp=client.models.generate_content(model=model,contents=full)
        data=None
        for p in resp.candidates[0].content.parts:
            if getattr(p,"inline_data",None) and p.inline_data.data: data=p.inline_data.data; break
        if not data: print(f"[{k}] NO IMAGE returned"); continue
        im=Image.open(io.BytesIO(data)).convert("RGB")
        im=crop_to(im,w,h)
        path=os.path.join(OUT,k+".jpg"); im.save(path,"JPEG",quality=86,optimize=True)
        print(f"[{k}] saved {path} ({w}x{h})")

if __name__=="__main__": main()
