---
name: website-design
description: Guides designing or restyling a website so it looks deliberately made, not AI-generated. Use when choosing fonts, colours, layout, sections, icons, images, motion or page copy, when building a landing page or hero, when setting up tokens or a design system, or when asked to make a site look "less AI", "less generic" or "more polished". Teaches the common AI-made tells, how strong each one is, when it is fine, and what to do instead.
---

# Website design: know the AI tells, then do better

## Read this first: tells are flags, not bans

A **tell** is a default that AI tools produce again and again, so people read it as "nobody decided this".
Nothing in this skill is banned.

1. **If the brand or the person chose it, keep it.** A brand font that happens to be Inter, Geist or Space Grotesk stays. A purple brand stays purple. A real three-step process keeps its 1, 2, 3.
2. **Flag a tell only when it appears as an unchosen default.** Ask: did someone pick this for a reason, or did it just appear?
3. **One tell means little. A cluster means a lot.** Three or more weak tells on one page read as "AI-made". Fix the cluster, not every single item. Count only tells nobody chose: a brand choice never adds to a cluster.
4. **When a request includes a tell, do what was asked.** Mention it once, in one sentence at most, and only if it helps. Never refuse, never argue, never silently swap it for something else.
5. **Removing a tell must not remove what it did.** Before you delete a badge, stripe or animation, say what it told the visitor, and keep that meaning in a better form.
6. **Repetition in a designer's file is a system, not a tell.** An AI tool repeats a default because nobody decided. A designer repeats a treatment because they did. If a glow, pattern or badge is applied the same way across a file, built into its components, variables or text styles, or copied from the file's source pages, treat it as chosen.
7. **Keep the moment you named.** If your audit calls something the page's one bold moment, its treatment (gradient, glow, size) stays.

### Where to look for evidence that something was chosen

Before you flag a font, colour or treatment, check:
- The file's variables, text styles, effect styles and components (in Figma: `get_variable_defs`, or the local styles and components).
- The source pages the design was copied from (other pages, earlier versions of the same frame).
- The live site or brand guide, if you have them.
- Two competing sources (for example one font in the variables and another in the frames) are a question for the person, not a tell.

## Auditing someone else's design

When the person asks for an audit of an existing design, give every finding a verdict, not just a strength:

| Verdict | Use for | What happens on "apply the fixes" |
| --- | --- | --- |
| **Fix** | Leftovers (first table), placeholder or internal-note text, broken or fake status, copy tells, case mixes | Apply |
| **Ask** | Visual treatments (glows, patterns, gradients, radii, motion) in a file a human designer made, unless the evidence above shows they are unchosen | Do not apply; list them and ask |
| **Keep** | Brand choices and anything the evidence shows was chosen | Never touch |

Strength says how much a tell reads as AI-made. The verdict says how safe it is to change. They are different columns.

**Not tells in design files** (don't hide or delete them): handoff and interaction cues for developers, such as stacked or ghost cards behind a card, carousel peeks, hover and active states shown side by side, annotation notes, and "prototype" or "stand-in" labels. They exist to explain behaviour, not to decorate.

### Applying fixes to an existing design

1. **Save a version first** (in Figma: a named version in version history), so every change can be rolled back.
2. **Record original values before you overwrite them**: fills, gradients, text, component properties. Put them in your notes or the version description. A restore then needs no detective work.
3. **Hide rather than delete.** Hidden layers can be shown again in one step.
4. **Use the existing system.** If a fix needs a component variant that does not exist (for example a button with no icon), use an instance override or ask. Never add a variant to make a fix work.
5. **Screenshot every section you touched** after the change. Look for gaps left by hidden layers, such as a background that ended because its glow layer was hidden.

## How to work (in this order)

1. **Brief.** Write down: what the business is, who visits, the visitor's one main job on the page, one primary reference site and one or two competitor sites. If you don't know, ask. Don't invent facts about the business.
2. **Tokens before pages.** Decide type roles and sizes, a colour palette, a spacing scale, a radius scale and motion timings as CSS variables. Use the brand's existing ones when they exist.
3. **Check the plan against the tells table below.** For each default that slipped in, either give it a reason or replace it.
4. **Build in greyscale first**, section by section. Hierarchy should work from size, weight and spacing before colour is added.
5. **Design every state**: loading, empty, error, success, long text, no image (see `references/fixes.md`, "States and flows").
6. **Critique with screenshots** at phone (390 px), laptop (1440 px) and ultra-wide (zoom out to 50 %). Count the tells you can still see.
7. **Remove one decorative thing before you finish.** Only on your own design. On someone else's, suggest it instead, and never count interaction cues or brand treatments as decoration.

## The tells table

Strength: **near-proof** (only an AI tool makes it), **strong**, **moderate**, **weak** (common on human sites too; only counts in a cluster).

### Leftovers (the strongest tells)

| Tell | Strength | Fine when | Do instead |
| --- | --- | --- | --- |
| Builder badge or address (`*.lovable.app`, `*.bolt.host`, "Edit with Lovable", "Made with Bolt") | near-proof | Never on a finished site | Custom domain; remove the badge and builder scripts |
| Chat leftovers in the page: literal `**` or `###`, "as an AI", `oaicite`, `utm_source=chatgpt.com` | near-proof | Never | Read every string on the page before shipping |
| Placeholder text: "lorem ipsum", "[Your Company]", "Acme Inc", `m@example.com`, `NaN` | strong | Never on a live page | Real content, or a clearly marked gap the owner must fill |
| Stock made-up names: companies "Northwind", "Acme", "Meridian", "Halcyon"; people "Marcus Chen", "Elena Vasquez", "Sarah Chen" | strong as a customer, quote or team member; moderate as sample data | They are real, or it is developer docs or tests | In claims: real names with permission, or drop the section; never a fresher fake. In sample data: the owner's content, or varied names that fit the trade and place, searched first and marked as examples; emails at `example.com`. See `references/tells-leftovers.md` |
| Default tab title ("Create Next App", "Vite + React + TS", "My App") or the same title on every page | strong | Never | A unique title and description per page |
| Footer links that go to `#`, buttons that do nothing | strong | Never | Every link and button works, or is removed |
| UI text that describes a feature that doesn't exist ("processed locally" with no upload) | strong | Never | Every label says only what the product really does |
| "VERIFIED", "ACTIVE", "LIVE" badges or pulsing dots that nothing checks | strong | The status is real and wired to data | Show status only when it is real, with words, not colour alone |
| Made-up proof: round stats ("10,000+ users"), testimonials from "Sarah K., CEO", logos of non-customers | strong | They are real and checkable | One real number in context; real quotes with full name and role, or none |

### Visual defaults

| Tell | Strength | Fine when | Do instead |
| --- | --- | --- | --- |
| Purple/indigo or violet-to-blue gradient (`#6366f1`, `#8b5cf6`, `#667eea → #764ba2`, `indigo-500`) | moderate | Purple is the brand colour | One brand hue chosen for meaning; an OKLCH ramp; neutrals tinted toward it |
| Gradient-filled headline text, aurora blobs, glow on cards and buttons | moderate | One deliberate moment that fits the brand | Solid colour; spend boldness in one place |
| Inter, Roboto, Arial or system font for everything, with no type system | weak alone | It is the brand font, used with a real scale | Type roles (display, text, mono, numbers) and big size and weight jumps |
| The "escape Inter" swap: Space Grotesk, Instrument Serif, Geist, or one italic serif word in an Inter headline | moderate | It is the brand font | Choose a face for the business's world, not the next trendy one |
| "Tasteful AI": cream background (~`#F4F1EA`), serif headline (Fraunces, Playfair), terracotta (~`#D97757`) or sage accent, mono labels | moderate | It is the brand's real look | Derive colours and type from the business, not from a mood |
| Near-black page with one acid-green or vermilion accent; hairline rules and zero radius "broadsheet" | moderate | It is the brand | Same: decide from the business |
| Italic serif display headline, or one accented word in a headline | moderate | It is the brand's type | A type system applied the same way everywhere |
| Neo-brutalism by default: hard offset shadows, thick borders, "sticker" badges | moderate | The brand is playful and chose it | Decide from the business |
| Decorative grid or dot backgrounds, radial glow behind content, very large card radius (~44 px), oversized headline with extreme negative tracking | weak; moderate in cluster | One deliberate choice | Restraint; spend boldness in one place |
| Sparkle icon on anything AI, shimmering "thinking" placeholders | weak | A real AI feature, labelled in words | Say what the feature does |
| One global "average" look for every audience (sparse minimal layout where the local norm is dense) | moderate | — | Follow the audience's own conventions |
| Centered hero, pill badge above the H1, two equal buttons | weak | — | One focal point; one filled primary button, the other a text link |
| Three identical cards with an icon tile on top | moderate | There really are three equal things | Vary the rhythm: a product shot, a table, one real quote |
| Same large radius and soft shadow on everything | weak alone | — | A radius scale by element size, nested radii concentric; shadows only on things that float |
| Cards inside cards | moderate | — | The "remove the card" test: if taking away border, shadow and fill loses nothing, group with space instead |
| Glassmorphism on every surface | weak | One floating layer over real content | Solid surfaces |
| Emoji as icons (🚀 ✨ 💡) | moderate | Playful brand, chosen on purpose | One icon set (Lucide, Phosphor, Heroicons) or custom SVG |
| Fixed section order: hero, features, testimonials, pricing, FAQ | weak | — | Order sections around the visitor's job and their objections |

### Micro-tells (only count in clusters)

| Tell | Strength | Fine when | Do instead |
| --- | --- | --- | --- |
| Caps or mono "eyebrow" label above every heading ("HOW IT WORKS", "01 // OVERVIEW") | moderate when on every section | One or two that carry real information | Let the heading do the work |
| Coloured left or top stripe on every card | moderate | The colour means one nameable thing (status, owner, priority) | "If you can't name the colour's meaning in one word, remove it" |
| 01 / 02 / 03 on things that are not steps | moderate | It is a real sequence | Number only real sequences |
| Middot strings ("Fast · Secure · Simple"), "→" on every button, "WORD — fragment" labels | weak; moderate in cluster | — | Plain labels |
| Stat banner ("10k+ · 99.9% · 4.9★"), decorative sparklines with no data | moderate | The numbers are real and sourced | One real number, or a real chart |
| Every section fades up the same way; every card scales on hover; bounce easing | moderate | — | One orchestrated motion moment; motion answers an action |
| Status-chip soup: many coloured chips per screen | moderate | — | Colour only for real states, always with words |

### Copy

| Tell | Strength | Fine when | Do instead |
| --- | --- | --- | --- |
| Copy that could sell any product ("Unlock your potential", "Your all-in-one platform") | strong | — | Name the product, the customer and the result |
| Hype words: elevate, unleash, supercharge, seamless, unlock, empower, effortless | weak alone | — | Plain words that describe a feature |
| "Not just X, but Y"; "It's not X, it's Y" | moderate | — | Say what it is |
| Fragment stacks ("Fast. Simple. Secure.") and rule-of-three lists everywhere | moderate | — | One clear sentence |
| Puffery and filler: "stands as a testament", "plays a pivotal role", "…ensuring", "…fostering", "serves as" | moderate | — | Cut it, or use "is" |
| Redundant heading pairs ("Our features" over "Explore the features we offer") | moderate | — | One heading that says something |
| Title Case buttons and H2s next to sentence-case body | moderate (the mix is the tell) | One rule applied everywhere | Pick one case rule and apply it everywhere |
| Bold-colon bullets everywhere ("**Speed:** lightning-fast") | moderate | — | Plain list items or short paragraphs |
| "Oops! Something went wrong", bare "No projects yet" | moderate | — | Errors say what happened and how to fix it; empty states teach and offer the first action |
| 2026 phrases: "this matters", "why … matters", "matters most", "looking ahead", "dependable", "steady", empty superlatives ("the most powerful") | weak alone | — | Say the specific thing |
| Staged run-ups ("The part nobody tells you?") and one-line closers ("That's the real win.") | moderate | — | State it directly |
| Em dashes and "delve" | weak and fading | — | Don't hunt them; a page without them proves nothing |

**Not tells** (common on human-made sites, don't "fix" them): a period at the end of a single headline, ⌘K command palettes, logo marquees of real customers, "Most popular" pricing badge, checkmark lists, announcement bars, curly quotes, the "…" character, an FAQ accordion.

## Rules with numbers

These are for public pages. For tools and logged-in screens use `website-build`'s `app-interfaces.md`, and `references/design-system.md` section 4.

**Type**
- Body text 16–20 px on the web (never under 16 px in form fields, or iOS zooms in), line height 1.4–1.6, 45–80 characters per line.
- Display sizes jump big: about 3× body or more, with clear weight contrast (for example 300 against 700, not 400 against 500).
- All caps only on runs shorter than one line, with 5–12 % letter spacing.
- `font-variant-numeric: tabular-nums` where numbers are compared.
- `text-wrap: balance` on headings, so no single word sits alone on the last line.
- Heading level and heading look are separate: an `<h2>` can look small, a card title can be an `<h3>`.

**Colour**
- Write colours in OKLCH. Build an 8–12-step ramp from one brand hue. Neutrals are plain grey, or one hue at chroma 0.005–0.02 across the whole ramp.
- One accent, for the primary action, the current selection and focus; one filled accent button per view. Green, amber and red only for real states, always with words.
- Contrast: WCAG 2 AA, 4.5:1 for body text, 3:1 for large text (24 px, or 18.7 px bold), icons, field borders and focus rings.
- Never grey text on a coloured background: use the background's hue, lighter or darker.

**Layout and spacing**
- A spacing scale (for example 4, 8, 12, 16, 24, 32, 48, 64, 96). No other values.
- One primary action per view. Start with too much white space, then remove.
- Nested radius: inner = outer − border − padding, never below half the outer. From about 16 px of padding, the inner part keeps its own.
- Shadows mean "floats above" (menus, dialogs). Flat content gets a border or a background step instead.

**Motion**
- Small feedback 100–150 ms, menus and tooltips 150–250 ms, modals and drawers 200–300 ms; exits about 20 % faster than entrances.
- `ease-out` for entering and leaving, `ease-in-out` for moving on screen. Enter small things from `scale(0.95)` and large surfaces from `0.98`, never `scale(0)`.
- Movement uses only `transform` and `opacity`. Short colour and background changes are fine. Never `transition: all`.
- Every animation can be interrupted; under `prefers-reduced-motion` drop the movement and keep fades, colour and progress.
- Anything moving longer than 5 seconds gets a pause button.
- No animation on fast, repeated keyboard actions.

**Images and proof**
- Real photos of the real business beat stock. No decorative images that say nothing.
- No asset yet: a marked placeholder with a fixed aspect ratio and a note, never a fake drawn in CSS.
- AI images: check hands, text on signs and logos; never use one to show a real place, person or product as if it were a photo of it.

**Copy**
- Sentence case, active voice, "you". Specific button labels ("Book a table", not "Continue").
- The hero is one sentence: what you do, for whom.
- Cut 30 %. If the page gets better, cut again.
- Never state a fact about the business you weren't given (prices, hours, awards, reviews, numbers). Leave a marked gap.

## Finished means

- [ ] No leftovers from the first table.
- [ ] Fewer than three tells per page that nobody chose (count each distinct tell once).
- [ ] Every structural device (border, badge, number, label, divider) carries information.
- [ ] Every state designed, not only the happy path.
- [ ] Checked at 390, 768, 1024 and 1440 px and zoomed out to 50 %, with long text and with no image.
- [ ] One decorative thing removed (your own design), or suggested (someone else's).
- [ ] When editing someone else's design: a version saved first, original values recorded, only **Fix** items applied.
- [ ] Any tell the person asked for is kept, and mentioned once if useful.

## Reference files (open the one you need)

| File | Open it when |
| --- | --- |
| `references/tells-overview.md` | You need the big picture, or why no single cue is proof |
| `references/tells-leftovers.md` | Checking for builder fingerprints, placeholder content, broken flows |
| `references/tells-visual.md` | Choosing colours, fonts and the overall look; the two "eras" of AI look |
| `references/tells-micro.md` | Reviewing small details: labels, badges, stripes, numbering, copy habits |
| `references/tells-copy.md` | Writing or reviewing page copy |
| `references/tells-audit.md` | Doing a full 15-minute review of a page, with confidence tiers (add the Fix / Ask / Keep verdict from "Auditing someone else's design") |
| `references/tells-mobile.md` | The project is a mobile app (Expo / React Native) |
| `references/tells-2026-update.md` | Newest tells (late 2026), image tells, other open skill repos, extra motion and spacing numbers |
| `references/design-system.md` | Setting up tokens, colour ramps, dark and light, type, spacing, corners, icons, motion and component specs; or when something looks slightly off and you can't say why |
| `references/fixes.md` | The detailed "what seniors do instead": type, colour, layout, craft, imagery, copy, states, launch, security, accessibility, process |

Other skills in this collection: `website-build` (code, accessibility, forms, performance), `website-launch-check` (review before going live), `website-ai-features` (sites with a chatbot or AI feature).
