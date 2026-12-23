# Building a design system, and the small details that make it look right

Contents: 1. Tokens · 2. Colour ramps · 3. Dark and light · 4. Type · 5. Spacing · 6. Corners · 7. Depth and edges · 8. Icons · 9. Should it move? · 10. How it moves · 11. Component specs · 12. Critique · 13. Where skilled sources disagree

## 1. Tokens

- Two layers. Primitives name a value and never appear in a component. Role tokens name a job, and components use only those. A theme remaps roles, never components.
- One naming shape and one word per idea (text, bg, border, accent). Names say the role, not the look. No numbered role names.
- "Primary" means the most prominent of its group, never the brand colour.
- Use a token only in its role; if a role has none, add one. A separator and a border are different roles.
- Work from a full role list: surfaces (page, surface, raised, sunken, scrim), text (primary, secondary, disabled, inverse, on accent), borders (subtle, default, strong, focus, separator), accent (subtle background, border, solid, solid hover, text), and the same for each status you ship. Controls get their own fill, border and focus tokens.
- Don't make a token or step nothing uses. Check for raw values, duplicates and gaps.
- Tokens record decisions made on real screens; they don't create the look. Note each group's purpose and allowed variation.

## 2. Colour ramps

- One neutral ramp, one accent ramp, and only the status ramps you show. Neutrals carry 80–90 % of an interface and need the most steps.
- The accent covers a small share of the screen, a few percent up to about 10 %. Neutrals do the rest.
- Each step has a job. A ramp keeps one hue and peaks in chroma in the middle. Steps are about 0.04–0.05 L apart at the light end and 0.07–0.10 in the middle; under 0.03 is one step too many. Stop short of pure black and white.
- Build ramps with a colour library, not by eye, for sRGB first; P3 is an extra. Across hues, match lightness step by step, and chroma as a share of each hue's maximum.
- Grey neutrals are fine. If tinted: chroma 0.005–0.02, one hue, the whole ramp.
- One colour, one meaning. Keep status hues at least 15° from the accent.
- In a tool, colour belongs to the data (status, charts, customer logos), not to the frame around it.
- In a tool, a selected row is a slightly different grey with stronger words. Rows are 28–32 px, with generous space around groups.
- Measure contrast on the pair as drawn, in every theme, and fix lightness first. A background near L 0.75 can't carry body text. Put text on solid colours: a see-through one can't be checked alone.
- Shades from one colour with relative colours: light edge L + 0.1, dark edge L − 0.15.
- A checkbox needs 3:1 on its edge, not its fill: keep the brand fill, add an inner ring.
- Patterns carry meaning (hatching means booked, stripes mean danger) and never cross a headline.

## 3. Dark and light

- Choose by where people use it, not by product type. Design both together, with the same structure.
- Dark isn't light reversed: lower the accent's chroma, widen the dark end, tone down status colours, measure every pair again.
- In dark, depth is lighter surfaces, not shadows; text is off-white. In light, lift comes from a shadow or an edge.
- One switch for the theme, with transitions off while it changes. Set `color-scheme`. Style selection, caret, scrollbars and focus ring too.
- Offer stronger contrast under `prefers-contrast: more`, moving each pair at least 0.15 L further apart. Keep system colours in forced-colours mode.

## 4. Type

- A small scale; each size has its line height, weight and role. In a dense tool, one family, fixed sizes, steps of about 1.125–1.2.
- Weight and colour carry hierarchy more than size. At most three weights. Nothing under 400 below 18 px.
- Line heights without units; text of three lines or more needs at least 1.4. Prose is 65–75 characters wide.
- Tracking by size, in em: tighter on large text, zero on body, never negative on small text. Light text on dark wants slightly more line height, a little more tracking and, if needed, one weight step up.
- Load every weight you use; no faked bold or italic. Monospace only for code and data.
- Store text in natural case and style it with CSS.
- Typographic characters: "…", curly quotes, en dash in ranges, non-breaking space between number and unit.
- An external-link arrow never wraps alone: `::after` with content `"\2060" / ""`, the arrow as a mask, room from `padding-inline-start`. Not `nowrap` (the whole link jumps) and not `inline-block` (it overflows in Chromium).
- `kbd` keys in em, about 0.875em, borders `max(1px, 0.06em)`.

## 5. Spacing

- One scale on a 4 px base. Name spacing by use: inset, stack, inline, gap. A denser view goes one step down the scale; it isn't tightened by eye.
- Side padding looks right when it matches the visible top gap: side = top + (1lh − 1cap) / 2, because line height adds empty space above letters. Padding in em scales with the text.
- An icon in a button has the same space on all sides: make it `1lh` tall and give it a negative inline margin of (top padding − side padding). Give edge spacing to the first and last child, so an icon can sit at either end, or alone.
- An icon beside wrapping text sits on the first line: `align-items: start`, block margin (1lh − icon) / 2.
- A pill's round end eats space: add r × (1 − π/4) beside text, r being half the height.
- An icon in a round end is pulled in until it is concentric with the curve.
- Centre an icon by its weight, not its box. An equal-sided play triangle moves a sixth of its width towards its point: `translate: calc(100% / 6)`, or `calc((100% - 2 * var(--r)) / 6)` with corners of radius r. Check play, send, chevrons and arrows in round buttons by their gaps to the edge.
- Form labels take their own width (`max-content` beside `minmax(0, 1fr)`, rows through `subgrid`), so long languages still fit.

## 6. Corners

- Inner radius = outer − border − padding. Count the border: 12 − 1 − 4 = 7.
- It stops working with large padding. Never go below half the outer radius; from about 16 px of padding, let the inner part keep its own.
- A notch round a corner badge has radius = half the badge + the gap. When the first tab flows into its panel, square that panel corner. `corner-shape` is Chromium only; give it a plain fallback.
- Radius by size of thing: small for controls, medium for cards, large for dialogs. Not everything is a pill.

## 7. Depth and edges

- One way to show depth, declared once. A tight shadow may have a faint see-through edge; a hairline border with a wide blurred shadow is the tell. A shadow has an offset; a coloured halo is decoration.
- Borders are quiet, in a short series: soft, standard, strong, focus. If they are the first thing seen, they're too strong.
- A menu sits one level above what it opens from.
- Photos get a 1 px inset line in black or white at 10 %, never tinted.
- Expressive pictures and gradients belong to moments (sign-in, welcome, upgrade), never behind a working screen.

## 8. Icons

- One set, one size, one stroke. The icon box has one width in every row. Icons take their text's colour, and a stroke that fits its weight.
- Outline by default, filled for active, if you use both.

## 9. Should it move?

| How often | Motion |
| --- | --- |
| 100 or more times a day, or started by a key | None |
| Tens of times a day | None, or barely there |
| Now and then (dialogs, sheets, notices) | Standard |

- Name the purpose in one word: feedback, place, state, or softening a jump. "Looks good" isn't one.
- Never animate: focus rings, highlight moving through a menu, typed text, first paint, theme switch, checks on each key, window resize, data being read.
- Motion is never the only cue. No endless pulses or glows on things that aren't working.

## 10. How it moves

- 4 to 6 shared durations with names by use. Small things fast, large ones slower. Leaving is shorter and quieter than entering, and never delayed.
- Use transitions, not keyframes, for things that open and close, so a reversal carries on from where it is.
- One small spatial cue plus opacity: 4 px for rows, 8–32 px for most things. Large surfaces scale from 0.98. Dialogs grow from the centre, menus from their trigger, sheets from their edge.
- Dense rows change only background or colour on hover. Hover never moves the layout, and only applies to pointers that hover.
- Hover comes in fast (about 120 ms) and leaves more softly. Tooltips close at once.
- Same speed, not same duration: duration = (scrollWidth − clientWidth) / speed, for example 75 px a second.
- Lists don't animate in on first render, while filtering or on paging. A removed row fades, then the gap closes.
- Changing numbers use tabular figures and a held width.
- Reduced motion keeps fades, colour and progress and drops movement. Show the information another way: let scrolling text wrap, or open it in full on a press.
- Write motion as a table: component by state, what moves, or "instant". Judge it at a tenth of the speed and interrupted halfway.

## 11. Component specs

Each has: when to use it and when not, parts, variants, sizes, every state (default, hover, focus, pressed, selected, disabled, read-only, loading, error), keyboard, content rules, tokens. Draw it as a row of its states, light and dark.

- One component per job (callout, empty state, badge, notice), used everywhere. Good defaults beat options.
- Hover, focus and pressed are stronger than rest. A press sinks: darker, about 0.97 scale.
- Images and avatars have a fallback. Destructive actions look different.
- An avatar with no picture shows initials on a colour derived from the name. Overlapping avatars are cut out with a ring in the background colour.
- A design turned into code uses the project's tokens and components, never pasted generated styles.

## 12. Critique

- Order: first impression, usability, hierarchy, consistency, accessibility. Say what works too.
- Measured checks (contrast, 24 px targets) can pass while a screen still feels wrong. Look at it full size and use it.
- A reference picture the person sends is a request for its look: match its details, nav and footer included, section by section. Say so if you change something they named, such as a font.
- With no facts about the business, ask two or three questions first (what it is, who for, the main action) instead of building a page of placeholders.

## 13. Where skilled sources disagree

| Topic | Safe choice |
| --- | --- |
| Distinctive or familiar | Distinctive for marketing pages, familiar for tools |
| Target size | 24 px is WCAG 2.2 AA; 44 px for touch |
| Checking fields | On leaving for format, on submit always |
| Undo or confirm | Undo where safe, confirm where not |
| Exit easing | Ease-out both ways; no ease-in |
| Durations | 100–150 ms for small feedback, 150–250 ms for other motion in tools, under 300 ms elsewhere; a full-height sheet up to 400 ms |
| Bounce | None in tools; small and rare elsewhere |
| Skeleton or spinner | Skeleton where the layout is known, spinner for short or unknown work |
| Required or optional marks | Mark the rarer one, and explain the mark |
