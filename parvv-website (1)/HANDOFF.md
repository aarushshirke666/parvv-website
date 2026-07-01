# Parvv — Website Handoff

Marketing website for **Parvv**, a banquet / celebration venue in **Dombivali East, Mumbai**.
Positioning: *"Manaao Garv se"* — premium, choice-led (the site's job is to **qualify leads**, not just collect them).

This package is **self-contained and static** — plain HTML/CSS/JS, no build step, no dependencies,
all images bundled locally. Open it on any device and it just runs.

---

## 1. What's in this folder

```
parvv-website/
├─ site/                     ← THE WEBSITE (this is what you deploy)
│  ├─ index.html             ← main consumer page (weddings, parties, venue tour, pricing, enquiry)
│  ├─ corporate.html         ← separate corporate-events page (conferences, launches, AGMs)
│  └─ assets/
│     ├─ parvv-logo-gold.png   (logo — used on light backgrounds)
│     ├─ parvv-logo-cream.png  (logo — used on dark backgrounds)
│     ├─ parvv-logo-mono.png   (logo — spare, dark monochrome)
│     └─ gen/                  ← all 30 site photos (local, cropped to size)
├─ images/                   ← OPTIONAL image-regeneration pipeline (see §6)
│  ├─ gen.py  wire.py  BRIEF.md
└─ HANDOFF.md                ← this file
```

## 2. How to run / preview

**Easiest:** double-click `site/index.html` — it opens in any browser.

**Local server (recommended, avoids file:// quirks):** from inside `site/`:
```
python -m http.server 5179
```
then open <http://127.0.0.1:5179/index.html>.

## 3. How to deploy (going live)

It's a static site, so any static host works — **Netlify, Vercel, Cloudflare Pages, GitHub
Pages, Hostinger, or any cPanel/FTP web host**. Upload the **contents of `site/`** so that
`index.html` is at the web root. No server-side runtime is needed (until you wire real OTP — see §5).

---

## 4. Pages & features

### `index.html` (consumer)
- Gold-mandala **logo intro** animation, light/dark **theme toggle** (light is default).
- **Hero** slideshow of grand 5-star-style Indian banquet halls.
- **Occasions grid** (8 tiles). Clicking a tile opens an **interactive detail modal** with copy,
  a "what's included" list, and a 3-photo gallery. The **Corporate** tile links to `corporate.html`.
- **What We Offer**, **3D Venue Tour** (Main Hall / Bridal Suite / Groom Suite — drag cursor to look
  around; **indoor-only**, no lawn), **Why Parvv**, and a **dynamic pricing calculator**.
- **Pricing:** Silver tier = live surge-pricing calculator; Gold/Platinum = "By enquiry".
- **Enquiry modal** with name/email/phone + optional details, **inline phone OTP**, and WhatsApp/email
  handoff. Auto-opens ~12s into a visit (mandatory once, then dismissible).
- **Pure-vegetarian** catering throughout (no non-veg).

### `corporate.html`
- **Professional navy + azure** colour scheme (distinct from the consumer site's wine/gold).
- Indian corporate imagery; **Layouts** shown as real photos (Theatre / Classroom / Boardroom /
  Banquet rounds); AV & power, "fine print", a corporate-specific enquiry modal.

### Key config (search these variable names; set in **both** html files where present)
| Setting | Variable / location |
|---|---|
| WhatsApp number | `WHATSAPP_NUMBER` = `919324299398` |
| Owner email | `ENQUIRY_EMAIL` = `hello@parvv.in` *(placeholder)* |
| ConvertKit lead capture | `CONVERTKIT_FORM_ID` + `CONVERTKIT_API_KEY` *(empty until you fill them)* |
| Auto pop-up delay | the `12000` in the "AUTO LEAD-GATE POP-UP" script |
| Theme default | `<html data-theme="light">` |

**Note:** by design, **no price is ever included** in enquiry or WhatsApp messages — the on-page
calculator shows estimates, but outgoing messages only carry the contact + event details.

---

## 5. ⚠ Before going fully live (developer checklist)

1. **Real OTP** — the phone OTP is currently a **front-end demo** (the code is generated in the
   browser and shown on screen). Replace `generateOtp()` / the browser check with a real SMS provider
   (MSG91 / Twilio / Firebase Phone Auth) **sent + verified server-side**, then delete the on-screen
   demo-code box. (Both html files.)
2. **ConvertKit** — set `CONVERTKIT_FORM_ID` + `CONVERTKIT_API_KEY` to start pushing verified leads.
3. **Contact details** — confirm `WHATSAPP_NUMBER` and replace the `hello@parvv.in` placeholder email.
4. **App-store links** — the App Store / Google Play buttons currently link to `#`.
5. **Photos** — all images are licensed **stock** chosen to match the 5-star Indian aesthetic. They are
   **not photos of the actual Parvv hall** — for trust, replace them with real venue photos when available
   (see §6 for the swap mechanism).

---

## 6. Images — how to swap or regenerate

Every photo is a **local file** in `site/assets/gen/<name>.jpg`. To replace one, just drop your own
photo in with the **same filename** (and similar aspect ratio) — it appears instantly, no code change.
Each swap point is also tagged in the HTML with an `« IMAGE: ... »` comment.

Optional pipeline in `images/` (`BRIEF.md` documents every slot):
- `gen.py` can AI-generate a fully bespoke, on-brand image set via Google Gemini (needs a
  `GEMINI_API_KEY` with image generation / billing enabled — flash-image ≈ $0.04/image).
- `wire.py` swaps the placeholders for generated files.
Requires: `pip install google-genai pillow`. The site already works without ever running these.

---

## 7. Status summary

**Done:** full consumer site + corporate page, interactive occasion modals, indoor 3D venue tour,
dynamic pricing calculator, OTP enquiry flow (demo), ConvertKit wiring, price-free messaging,
pure-veg positioning, fully-localised Indian/5-star image set, light/dark themes, mobile-responsive.

**Pending (see §5):** real server-side OTP, ConvertKit keys, real contact email, app-store links,
real venue photos.

Brand: WhatsApp **+91 93242 99398** · Dombivali East, Maharashtra.
