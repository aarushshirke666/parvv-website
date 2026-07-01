# Parvv — AI Image Generation Brief

All site images are Pexels placeholders. This folder generates **on-brand custom
replacements** with Gemini and wires them into `site/index.html` + `site/corporate.html`.

## Brand look (baked into every prompt)
Deep wine `#7A1428` · gold `#E3BB63` / `#F0D38A` · rani pink `#D43A63` · cream `#F6EAD9`
· deep base `#1E0A11`. Warm, aspirational, editorial, photorealistic. **Suites & rooms
show interiors, NOT people** (per earlier feedback). No text / logos / watermarks.

## How to run
```bash
pip install google-genai pillow
export GEMINI_API_KEY=...          # free: https://aistudio.google.com/apikey
cd images
python gen.py bridal               # 1 test image (tour-bridal)
python gen.py hero occasions offer tour misc   # or: python gen.py all
python wire.py                     # swap placeholders -> assets/gen/*.jpg (backs up html)
```
`--model pro` on gen.py uses `gemini-3-pro-image-preview` (sharper, slower).
`wire.py` only swaps images that have been generated, so partial runs are safe.

## Slots (25 unique → 28 placeholder occurrences; small thumbs reuse a slot)

| Group | key | W×H | Fills |
|---|---|---|---|
| Hero | hero-mandap | 1880×1057 | hero slide 1 |
| Hero | hero-stage | 1880×1057 | hero slide 2 |
| Hero | hero-reception | 1880×1057 | hero slide 3 |
| Hero | hero-evening | 1880×1057 | hero slide 4 |
| Hero | hero-outdoor | 1880×1057 | hero slide 5 |
| Occasions | occ-weddings | 900×900 | Weddings tile |
| Occasions | occ-engagements | 900×900 | Engagements tile |
| Occasions | occ-corporate | 1400×800 | Corporate 2-wide tile |
| Occasions | occ-parties | 900×900 | Parties tile |
| Occasions | occ-religious | 900×900 | Religious tile |
| Occasions | occ-festive | 900×900 | Festive tile + hero "all occasions" thumb |
| Occasions | occ-sangeet | 900×900 | Sangeet tile + hero "guests" thumb |
| Occasions | occ-naming | 900×900 | Naming & milestones tile |
| Offer | offer-hall | 900×675 | Main hall + hero "banquet hall" thumb |
| Offer | offer-catering | 900×675 | Catering (offer + hero thumb) |
| Offer | offer-rooms | 900×675 | Stay rooms |
| Offer | offer-washrooms | 900×675 | Washrooms |
| Offer | offer-decor | 900×675 | Decor & stage |
| Tour | tour-hall | 1600×1000 | Main Hall tab |
| Tour | tour-lawn | 1600×1000 | Lawn & Terrace tab |
| Tour | tour-bridal | 1600×1000 | Bridal Suite tab (no people) |
| Tour | tour-groom | 1600×1000 | Groom Suite tab (no people) |
| Tour | tour-mandap | 700×700 | small mandap + hero "mandap & decor" thumb |
| Misc | app-celebration | 900×675 | App-download modal header |
| Misc | corp-hero | 1880×1057 | corporate.html hero |
| Misc | corp-brand | 900×675 | corporate.html brand shot |

Reverting: each html gets a one-time `*.prewire.bak`. Original full site is also at
`../site_v1_backup/`.
