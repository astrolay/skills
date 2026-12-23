# AI tells: what changed in 2026

Contents: 1. Design tells · 2. Copy tells · 3. Image tells · 4. Open skill and rule repos · 5. Extra checkable rules

The defaults keep moving: purple in 2022–2025, cream and italic serif in 2026. Learn why outputs converge (models pick the most likely option) rather than memorising a fixed list. The fix is always the same: decide from the brief, not from the average.

## 1. Design tells

- **Italic serif display headline** is now a tell of its own, separate from serif headlines in general. https://impeccable.style/slop (free and open, with a paid tier (V))
- **Different models, different defaults.** Claude tends toward beige paper and italic serif; GPT toward neo-brutalism: hard offset shadows, thick borders, "sticker" badges. Same source.
- **Anthropic's frontend-design skill names five looks its model falls into** (Apache-2.0): (1) cream ~`#F4F1EA`, high-contrast serif, terracotta ~`#D97757`; (2) near-black with one acid-green or vermilion accent; (3) broadsheet: hairline rules, zero radius, dense columns; (4) SaaS card kit: uniform radius, `rgba(0,0,0,.1)` shadow, gradient washes; (5) template chrome: tracked caps eyebrows, middot meta, "WORD — fragment" labels, tinted near-blacks (`#0B0B0B`, `#111`), small mono labels, "→". Also: accenting one word in a headline, and the "big number + small label + gradient" hero. The skill says to follow the brief exactly when it asks for one of these looks. https://github.com/anthropics/skills/tree/main/skills/frontend-design
- **More tells from impeccable's catalogue:** decorative grid backgrounds; repeating-gradient stripes; 1 px hairline border with a wide blurred shadow; very large card radius (around 44 px); oversized hero headline; extreme negative letter spacing; radial glow or spotlight behind content; a decorative blinking cursor; jagged organic image masks; images washed out under heavy overlays; one word alone on a heading's last line; rough hand-drawn SVG doodles. https://impeccable.style/slop
- **"AI product house style":** a sparkle icon on anything AI, shimmering gradient "thinking" placeholders, token-by-token streaming text, thin small icons. https://kompozy.io/guides/the-ai-aesthetic-design-language (2026-07-31, (V))
- **Dashboard tell:** small fonts and dense uniform panels that look like AI provider consoles; glow on text; navy-plus-gradient schemes. Geist and Roboto named next to Inter as defaults. https://news.ycombinator.com/item?id=49290499
- **Local norms flattened.** Models apply one global average look, for example a sparse minimal layout for a Japanese retail site where dense layouts are normal. Design for the audience's own norms. https://arxiv.org/html/2603.13036v1 (UW / Microsoft Research, 2026)
- **Trust and SEO tells:** no real proof (no product screenshots, named customers or numbers), templated meta descriptions, a default share image, weak alt text. https://www.utsubo.com/blog/built-with-ai-trust-signals-2026 (studio (V))

## 2. Copy tells

- **Vocabulary moved in 2026.** Graphite compared phrase rates in AI-written and human articles on 9,974 matched topics (human baseline from before November 2022; a phrase counts if it appears at least twice as often). Graphite is a marketing firm (V). Verified 2026-12-21 against the original pages: https://graphite.io/five-percent/research/ai-tells (16 September 2026) and https://graphite.io/five-percent/research/ai-tells-opus-5-5-update (1 October 2026).
  - Against human writing: "this matters" 116×, "why … matters" 92×, "looking ahead the" 40×, "dependable" 23×, "matters most" 12×, "steady" 11×; for GPT-6 Astra, "practical" 26×.
  - Between models only (not against humans): Opus 5.5 uses "is especially helpful" 12× and "can help you" 8× more than Opus 5; superlatives like "the most popular" and "the most powerful" far more than GPT-6 Astra; Astra uses the hedge "not necessarily" 17× more than Opus 5.5.
  - Em dashes: Opus 5.5 uses 0.015 per 1,000 words against 2.92 for Opus 5, about 99 % fewer.
  - "quietly" and a standalone "matters" appear only in secondary press, not in Graphite's pages.
- So: **em dashes are a weak, legacy signal.** Older models and builders still produce them; their absence proves nothing.
- **Structure outweighs vocabulary:** rule of three; negative parallelism ("not X, but Y"); staged run-ups ("The part nobody tells you about?"); one-line closers ("That's the real win."); "-ing" tails; borrowed authority ("experts say"); bold used as decoration; chatbot leftovers. https://github.com/blader/humanizer (MIT); https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- Also: aphoristic, forced-contrast cadence; calling things "theater"; the same text repeated inside one block; stock openers ("In today's fast-paced world"); emoji-led feature lists.

## 3. Image tells

- Illustrations and 3D renders that are too smooth, symmetrical and "plastic"; garbled text on signs.
- Photos: wrong hands (extra fingers, rings melting into skin), warped or cloned background objects, shadows in conflicting directions, wobbly text on packaging, waxy poreless skin, repeated textures in hair, grass or fabric. https://clutch.co/resources/signs-of-ai-generated-photos (V)
- People are bad at spotting them (57 % failed a test), and about 90 % want AI images disclosed. Same source.
- **Nuance:** in an NN/g test, AI hero images did not lower trust on otherwise identical pages (small test). The problem is genericness, not AI as such. https://www.nngroup.com/articles/ai-generated-images
- Rule: never present an AI image as a photo of a real place, person, product or result. Use real photos of the business where it matters.

## 4. Open skill and rule repos worth reading

| Repo | Licence | Adds |
| --- | --- | --- |
| anthropics/skills `frontend-design` https://github.com/anthropics/skills | Apache-2.0 | Plan, review, build, critique loop; 4–6 named colours and ASCII wireframes before code; "one memorable element, the rest disciplined" |
| pbakaus/impeccable https://github.com/pbakaus/impeccable | Apache-2.0, plus a paid tier | ~68 anti-patterns, a CLI detector (`npx impeccable detect`), checks against a DESIGN.md |
| leonxlnx/taste-skill https://github.com/leonxlnx/taste-skill | MIT | Writes the first sentence before choosing a layout; many style directions so outputs vary; browser sweep 320–1920 px |
| samber/cc-skills `frontend-design-deslop` https://github.com/samber/cc-skills | MIT | Targets why outputs converge rather than a fixed blocklist; strategy (purpose, audience, adjectives) before tokens |
| vercel-labs/web-interface-guidelines https://github.com/vercel-labs/web-interface-guidelines | MIT | The interface rules in `website-build` |
| addyosmani/web-quality-skills https://github.com/addyosmani/web-quality-skills | MIT | Performance, Core Web Vitals, accessibility, SEO audits with budgets |
| emilkowalski/skills https://github.com/emilkowalski/skills | MIT | Animation review and what not to animate |
| blader/humanizer https://github.com/blader/humanizer | MIT | Copy-tell taxonomy |
| google-labs-code/design.md https://github.com/google-labs-code/design.md | Apache-2.0 (alpha) | A standard `DESIGN.md`: tokens plus written reasons. A good place to record brand choices that override tells |

## 5. Extra checkable rules

**Type:** `text-wrap: balance` on headings (no lone last word); flag body text under ~14 px, justified body text, caps or wide tracking on body text.

**Spacing:** flag the same spacing everywhere (no rhythm), cramped padding, text touching the screen edge, a heading closer to the section above than to its own content. `scroll-margin-top` on anchor targets; `env(safe-area-inset-*)` on full-bleed layouts.

**Motion (Emil Kowalski):**
- Enter from `scale(0.95)`, never `scale(0)`; pressed buttons `scale(0.97)`.
- Durations: small feedback 100–150 ms; tooltips and menus 150–250 ms; modals and drawers 200–300 ms. Exits about 20 % faster than entrances.
- Easing: `ease-out` for things entering or leaving; `ease-in-out` for things moving on screen; `linear` only for constant motion.
- `transform-origin` at the trigger; no delay on tooltips after the first; blur under 20 px.

**Choices, not tells:** Vercel uses Title Case for headings and buttons in product UI; Anthropic and most writing guides use sentence case. Either is fine; mixing them is the tell.
