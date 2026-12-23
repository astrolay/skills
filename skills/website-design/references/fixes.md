Contents: Senior teams use AI heavily, then constrain, verify and finish · AI default, and what seniors do instead · Typography: a role-based system, not a font swap · Color: generate palettes perceptually and spend the accent sparingly · Layout and hierarchy: one purpose, one focal point, real structure · Craft details: radius, shadow, borders, icons and motion follow rules · Imagery and proof: real assets earn attention, filler is ignored · Copy and UX writing: specific, plain, consistent · States and flows: design the unhappy paths first · Launch readiness and performance: measure in the field, against fixed targets · Security: treat the database as public and the agent as untrusted · Code quality with AI: plan first, small diffs, tests, rules files, refactor passes · Accessibility: WCAG 2.2 AA is the polish floor · Mobile polish: finish the starter, go native, and pass review on the first try · Process: how seniors steer AI tools · Conclusion

## Senior teams use AI heavily, then constrain, verify and finish

The sources that catalog AI tells are, almost without exception, also guides to using AI tools better, and that framing matters.
Nothing in this section asks anyone to stop building with AI.
Anthropic's frontend-design skill, impeccable.style's agent hooks, Supabase's "Vibe Coding Master Checklist" and Lovable's pre-publish security scan were all built to make AI-generated output better, and the senior practices below are the inputs those tools ask for.
Addy Osmani's "70% problem" names the gap they fill.
AI produces a fast first draft, but the last 30% (error handling, edge cases, race conditions, performance, security hardening, accessibility, integration testing and deployment) takes longer than the first 70%.
Better prompts, specs and context lift output to roughly **80–85%**, and human judgment closes the rest ([Addy Osmani](https://addyosmani.com/agentic-engineering/the-70-percent-problem/)).
Osmani also observes that experienced developers benefit more from AI tools than juniors do, because code review becomes the bottleneck ([Zed blog](https://zed.dev/blog/ai-70-problem-addy-osmani)).
The academic account of web homogenization points the same way: lay creators tend to **accept the model's default output rather than iterate**, and that acceptance drives the sameness ([arXiv 2603.13036](https://arxiv.org/html/2603.13036v1)).
Every tell in this report is a default that survived.
The senior difference lies in specification before generation and judgment after it, not in typing the code by hand.
Simon Willison calls this "vibe engineering" and notes that in his own work vibe coding and agentic engineering are converging ([Simon Willison](https://simonwillison.net/2025/Oct/7/vibe-engineering/); [Simon Willison, May 2026](https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering)).

### AI default, and what seniors do instead

**How to read this:** where it says "ban" or "never", read "flag it when nobody chose it". A brand choice stays.

The table maps each family of tells from earlier sections to the practice that replaces it. The subsections that follow give the numbers, formulas and tools behind each row.

| AI default (the tell) | What seniors do instead | Key sources |
|---|---|---|
| Purple/indigo gradient, Tailwind `indigo-500`, timid evenly spread palette | One brand hue chosen for meaning; perceptual OKLCH/LCH ramp; neutrals tinted toward the brand hue; one dominant color plus one sharp accent; semantic colors only for real states | Anthropic, Linear, Stripe, Evil Martians, Refero |
| Inter everywhere, or a swap to Space Grotesk / Playfair italic | A role-based type system (display, text, mono, numeric) chosen for the subject's world; big jumps in size and weight; 45–90-character measure; tabular numerals | Anthropic, Butterick, Vercel, Linear |
| Centered hero, pill badge, three icon cards, fixed hero-features-pricing-FAQ order | Start from the visitor's one job and real content; one focal point and one primary action per view; the subject's most characteristic element first; boldness spent in one place | Anthropic SKILL.md, ice-ice-bear, Refero |
| Cards in cards, same 16px radius and soft shadow on everything | Group with spacing, dividers and columns; the "remove the card" test; concentric radii; a 5-level elevation scale with layered, tinted shadows | Refero, Vercel, Cloud Four, Josh Comeau |
| Colored side stripes, "ACTIVE"/"VERIFIED" pills, pulsing dots | Stripe or badge only when its meaning fits in one word; status wired to real data; color never alone | Refero, Vercel, Finley |
| Eyebrows, 01/02/03, middots, "→" on every CTA, single accented word | Structural devices must encode information; numbering only for real sequences; remove one decorative element before shipping | Anthropic SKILL.md |
| Emoji as icons, icon tiles in rounded squares | One icon library (Lucide, Phosphor, Heroicons) or SVG; real product visuals instead of tiles | Refero, impeccable |
| Fade-up on every section, scale on every card, bounce easing | One orchestrated motion moment; under 300ms, ease-out, `transform`/`opacity` only; reduced-motion fallback | Anthropic, Emil Kowalski, Vercel, Rauno Freiberg |
| Stat banners, fake testimonials, stock "diverse team" photos, CSS-drawn fakes | Real screenshots, real named people, one sourced number in context; art-directed placeholders when no asset exists | NN/g, Refero |
| "Unlock your potential," Title Case buttons, "Continue," fragment stacks | Specific, plain, active copy; specific button labels; consistent terms; the "cut 30%" test | Vercel, Anthropic, Refero |
| "Oops! Something went wrong," no empty state, endless spinner | A state matrix per screen; errors that name the fix; empty states that teach and offer an action; delayed, minimum-duration loaders | NN/g, Vercel |
| Double-submits, buttons with no effect | Idempotency keys plus DB unique constraints plus a disabled-with-progress button | Stripe, Supabase |
| "Create Next App" title, one OG image for every route, builder badge and subdomain | Per-route metadata via the framework API; custom domain; a written launch checklist; field Core Web Vitals | Next.js, web.dev, Supabase |
| Supabase without RLS, keys in the bundle, client-side paywalls | RLS on every table tested per role; secrets server-side only; CAPTCHA and rate limits; security advisors as a publish gate | Supabase, Lovable, OWASP |
| Hallucinated packages, giant unreviewed AI diffs | Package existence and age checks; lockfiles with `npm ci`; plan-first small PRs; human review of every file; tests the agent did not write | OWASP, Willison, Anthropic, Thoughtworks |
| Clickable divs, invisible focus, tiny targets | WCAG 2.2 AA: 24×24px targets, focus never hidden, semantic elements, contrast checked | W3C, Vercel |
| Expo defaults, `com.anonymous`, WebView wrapper, notch collisions | Own bundle ID and name; real icon and splash tested in a production build; native features that clear 4.2; 44pt targets, Dynamic Type, safe areas | Apple, Expo |
| "Make it look less vibecoded" prompts | A brief, tokens and a ban list before generation; screenshot critique after; one fix at a time | Anthropic, impeccable, practitioners |

### Typography: a role-based system, not a font swap

**Our choice where sources differ:** line height 1.4–1.6 and 65–75 characters; 45 and 80 are the limits.

The first senior move is diagnostic.
Anthropic traces the Inter-and-purple look to **"distributional convergence"**: models sample the high-probability center of their training data.
Its steering prompt therefore bans Inter, Roboto, Open Sans, Lato and default system fonts, and suggests alternatives by register.
For code aesthetics it offers JetBrains Mono, Fira Code and Space Grotesk, for editorial Playfair Display and Crimson Pro, for technical IBM Plex and Source Sans 3, and for distinctive work Bricolage Grotesque and Newsreader ([Anthropic blog](https://claude.com/blog/improving-frontend-design-through-skills)).
The same article concedes the trap that follows.
Banned from Inter, models converge on a new default (Space Grotesk), so the prompt must also demand varied, unexpected choices.
Linear shows that the problem is undifferentiated use rather than the font itself.
Its redesign kept Inter for UI text but set headings in **Inter Display**, the optical-size cut for large sizes, "to add expression while keeping them readable" ([Linear](https://linear.app/now/how-we-redesigned-the-linear-ui)).
Swapping Inter for the next trendy face recreates the Space Grotesk or serif-italic tell.
A role-based system (display, text, mono, numeric) applied the same way everywhere does not.

The numbers seniors work to are well established.
Anthropic asks for high-contrast pairings (display plus monospace, serif plus geometric sans), weights pushed to extremes (**100/200 against 800/900, not 400 against 600**) and **size jumps of 3x or more** rather than 1.5x for display moments ([Anthropic blog](https://claude.com/blog/improving-frontend-design-through-skills)).
Its current skill asks for one family or two clearly distinct ones, a clear scale with intentional weights, widths and spacing, and line length under about 80 characters.
Serif body text can run slightly longer but needs a little more leading ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Matthew Butterick's rules set the body-text envelope: **15–25px on the web, line spacing of 120–145% of the point size, and 45–90 characters per line**.
Bold and italic should be used as little as possible and never together.
All caps belong only on runs shorter than one line, with **5–12% extra letterspacing**.
Centered text should be used sparingly, and paragraphs take an indent or space between them, never both.
Kerning stays on, and body text gets a professional font rather than a system or most free fonts ([Practical Typography](https://practicaltypography.com/summary-of-key-rules.html)).
Vercel adds the product-UI details that separate finished from generated.
Numbers being compared get `font-variant-numeric: tabular-nums` or a mono face.
Text uses curly quotes and the single "…" character, avoids widows and orphans, and puts a non-breaking space between number and unit (`10&nbsp;MB`).
Mobile inputs need **16px or larger text so iOS does not zoom** on focus ([Vercel Web Interface Guidelines](https://vercel.com/design/guidelines)).
Secondary summaries of *Refactoring UI* describe hierarchy in three tiers: primary (large, dark, bold), secondary (smaller, medium grey) and tertiary (small, light).
Emphasis uses weights 600–700 and normal text 400–500, because "not everything can be important" ([Refactoring UI summary](https://sglavoie-github-io.pages.dev/posts/2023/09/09/book-summary-refactoring-ui/)).
Practitioner checklists also suggest slight negative tracking on very large headings, but no primary source in this research gives values.

### Color: generate palettes perceptually and spend the accent sparingly

**Our choice where sources differ:** WCAG 2 AA is the pass mark and APCA a second look only. Name 4–6 colours in the plan, written in OKLCH. Neutrals are plain grey, or one hue at chroma 0.005–0.02.

Seniors never ship default Tailwind indigo or violet.
Refero's anti-slop reference calls `#6366f1`, `#8b5cf6` and `#7c3aed` the "universal fingerprint of AI-generated design." It replaces them with a brand color chosen for meaning, for example a trust blue (`#2563eb`) or a fresh teal (`#0d9488`)
([Refero anti-ai-slop.md](https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md)).
Anthropic's principle is that **dominant colors with sharp accents beat "timid, evenly distributed palettes,"** defined as CSS variables and drawn from sources like IDE themes and cultural aesthetics ([Anthropic blog](https://claude.com/blog/improving-frontend-design-through-skills)).
Its skill requires **4–6 named hex colors in a written plan before building**, and it lists the new palette clichés to avoid as well as the old.
Those clichés are warm cream with a high-contrast serif and a terracotta near `#D97757` (Anthropic's own accent), near-black with a single acid-green or vermilion accent, and tinted near-blacks like `#0B0B0B` or `#111` ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).

The craft lies in generating colors in a perceptual space.
Linear moved its theme generation from HSL to **LCH**, which is perceptually uniform.
Each theme went from **98 hand-set variables to 3 inputs (base, accent and contrast)**, blue was limited "to give a more neutral, timeless look," and the contrast input enables high-contrast accessibility themes ([Linear](https://linear.app/now/how-we-redesigned-the-linear-ui)).
Stripe built its palette tool in **CIELAB** because HSL lightness does not match perception, and tuned every hue to follow the same lightness curve so yellow gets the same contrast range as blue.
Its targets are WCAG **4.5:1 for small text and 3:1 for large text**.
Its rule of thumb is that any two colors **at least five levels apart** pass for small text, and four levels apart for icons and large text ([Stripe](https://stripe.com/blog/accessible-color-systems)).
In CSS the modern tool is **OKLCH**, where equal L looks equally bright across hues, unlike HSL, where "adding 10% lightness will have different results for blue and purple." Evil Martians show how to derive state variants with relative color syntax, such as `oklch(from var(--error) calc(l - 0.1) c h)` for a border or `calc(l + 0.1)` for hover.
They note that backgrounds with **L ≥ 87%** contrast well with black text and that wide-gamut P3 values belong inside `@media (color-gamut: p3)` ([Evil Martians](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)).

Neutrals and semantics are where AI defaults leak most.
Vercel recommends **APCA over WCAG 2** for contrast and wants hover, active and focus states to have more contrast than rest.
Color must never be the only status signal, charts use color-blind-safe palettes, and on non-neutral backgrounds borders, shadows and text are tinted toward the same hue ([Vercel](https://vercel.com/design/guidelines)).
Summaries of *Refactoring UI* add that grey text should never sit on a colored background (use the background's hue at adjusted saturation and lightness).
A UI needs **8–10 shades of grey** because almost all of it is grey, and design should start in grayscale so hierarchy comes from spacing, contrast and size before color ([Refactoring UI summary](https://cdn.jsdelivr.net/npm/claude-code-skills@0.5.0/data/skills/ux-ui-design-system/references/refactoring-ui.md)).
Refero names "token role drift" as a tell of its own: a CTA-only accent must stay on CTAs, and semantic colors must carry real meaning ([Refero](https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md)).
One practitioner's first de-slop step is to strip everything to monochrome, removing gradients and multi-color schemes, and add color back only where it is needed ([ice-ice-bear](https://ice-ice-bear.github.io/posts/2026-04-15-vibe-coding-design/)).
Put together, the recipe is one hue from the product's world, an 8–12-step OKLCH ramp, neutrals at the same hue with very low chroma, one accent reserved for the primary action and focus, and success, warning and error colors only for real system states.
That recipe also disposes of the pulsing green "live" dot and the colored status border, because if nothing is live or failing, the color has nothing to say.
No source gives exact chroma values for tinted neutrals.
The guidance is directional.

### Layout and hierarchy: one purpose, one focal point, real structure

Seniors start from what the visitor should do first and make every element justify itself against that action.
One practitioner found that telling the model the specific purpose, instead of asking for "a nice landing page," was the biggest single prompt improvement.
The same practitioner starts from a stripped base, cuts competing CTAs to one and removes icons, emoji and decoration, re-adding only what is needed, because default LLM output is tuned to look impressive in a screenshot.
The method also calls for two kinds of reference before building, aesthetic and competitive, with more weight on the competitive (where rivals place the hero CTA, how they show outputs and pricing), departing from those norms only on purpose ([ice-ice-bear](https://ice-ice-bear.github.io/posts/2026-04-15-vibe-coding-design/)).
Anthropic's skill says to open with **"the most characteristic element of the subject's world"** rather than the big-number, small-label, gradient default, and to **"spend your boldness in one place,"** keeping the rest restrained and removing one decorative element before finishing ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).

Structure comes from space rather than boxes.
Refero's card test is the sharpest rule in the literature.
If removing a card's border, shadow, background and radius does not hurt interaction or understanding, remove the card, group the content with sections, columns, dividers or media blocks, and keep cards for interactive containers.
Refero also calls for tension through asymmetry and whitespace, breaking the grid with **one element, not everything**, avoiding both center-everything and the default left-text, right-image hero, and adding one signature detail that makes the first viewport unmistakably the brand's.
Its advice on references is to pick one primary reference and keep its signature traits, borrowing only one or two details from others: **"Synthesis means choosing and adapting, not finding the least risky intersection"** ([Refero](https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md)).
Vercel supplies the precision layer.
Every element aligns to a grid, baseline, edge or optical center, nudged by ±1px for optical alignment.
Hit targets are at least **24px (44px on mobile)**, and safe areas are respected with `env()`.
Layouts are tested at mobile, laptop and ultra-wide (zoom to 50%), and with short, average and very long content ([Vercel](https://vercel.com/design/guidelines)).
*Refactoring UI*, via summaries, adds a predefined spacing scale instead of arbitrary pixel values, starting with too much whitespace and removing it, and leaving typefaces, shadows and icons until layout and hierarchy work ([Refactoring UI summary](https://sglavoie-github-io.pages.dev/posts/2023/09/09/book-summary-refactoring-ui/)).
Linear's redesign shows the same discipline in product UI.
It cut visual noise in the sidebar, tabs, headers and panels, increased navigation density, and aligned labels, icons and buttons on both axes ([Linear](https://linear.app/now/how-we-redesigned-the-linear-ui)).
In practice, the fixed hero, features, testimonials, pricing and FAQ order gives way to sections ordered around the visitor's purpose and objections, with varied rhythm (a full-bleed product shot, a dense comparison table, one quote with a real name) instead of five repetitions of the same card grid.
The two-equal-CTAs tell becomes one filled primary button with the secondary demoted to a text link.

### Craft details: radius, shadow, borders, icons and motion follow rules

**Our choice where sources differ:** an inner radius never goes below half the outer. A tight shadow may have a faint see-through edge; a hairline border with a wide blurred shadow is the tell.

Polish comes from a few systematic rules applied without exception.
**Radii nest concentrically**: a child's radius is never larger than its parent's ([Vercel](https://vercel.com/design/guidelines)), and the exact formula is **inner radius = outer radius − (padding + border width)**.
A 24px outer radius with 8px padding gives a 16px inner radius, clamped at zero when padding exceeds the radius ([Cloud Four](https://cloudfour.com/thinks/the-math-behind-nesting-rounded-corners/)).
Uniform `rounded-2xl` on everything gives way to a radius scale tied to element size: small on inputs and chips, larger on modals, concentric when nested.

**Shadows** follow a single light source.
Josh Comeau's method keeps every shadow's x:y offset ratio the same (his demo uses y = 2x).
As elevation rises, offset and blur increase while opacity falls, several low-opacity layers stack, and shadows take the background's hue and saturation at lower lightness instead of black, which looks grey and desaturates the page.
Non-rectangular shapes use `filter: drop-shadow` ([Josh W.
Comeau](https://www.joshwcomeau.com/css/designing-shadows/)).
Vercel asks for **at least two layers (ambient plus direct)** and pairs shadows with semi-transparent borders for edge clarity ([Vercel](https://vercel.com/design/guidelines)).
*Refactoring UI* summaries recommend a fixed elevation scale of about **five levels**, and borders or background-color steps instead when a system avoids shadows ([Refactoring UI summary](https://cdn.jsdelivr.net/npm/claude-code-skills@0.5.0/data/skills/ux-ui-design-system/references/refactoring-ui.md)).
The senior result is that a shadow means "floats above" (menus, popovers, dialogs), and flat content gets a border or background step.

**Borders, badges and icons** must carry meaning.
Refero's test for colored side stripes is the one-word rule: use a stripe only to signal status, priority, owner or selection, and **"If you can't name the color's meaning in one word, remove it."** Emoji used as icons give way to one icon library (Lucide, Phosphor, Heroicons), Unicode symbols or SVG ([Refero](https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md)).
Fake status badges and pulsing dots give way to real states wired to real data, labeled with text as well as color. impeccable.style packages these rules into a **63-check detector**.
It flags italic serif display headings, side-tab borders, hero eyebrow chips, nested cards, icon-tile stacks, numbered section labels, "AI beige" palettes, pulsing or "AI is thinking" motion, placeholder-only form labels and low-contrast text ([impeccable.style](https://impeccable.style)).
Optical icon sizing (stroke weight matched to text weight) is a common practitioner concern that no primary source in this research covers.

**Motion** is brief, purposeful and interruptible.
Anthropic wants one orchestrated moment, such as a page-load sequence, rather than fade-and-slide on every section and hover effects on every card.
It welcomes motion that responds to a user action and shows what changed ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Emil Kowalski's numbers are the working standard.
Durations stay usually **under 300ms**, `ease-out` is the default, and only `transform` and `opacity` animate, at 60fps.
Animations must be interruptible, and under `prefers-reduced-motion` movement is replaced with a fade.
Animation is skipped entirely for keyboard-initiated, high-frequency actions, because a 500ms entrance on a keyboard-opened tool feels sluggish.
And designers consider how often a user will see an animation before adding it ([Emil Kowalski](https://emilkowal.ski/ui/great-animations)).
Vercel adds that `transition: all` is banned, that animations must be cancelable by input, and that auto-playing motion longer than 5 seconds needs a pause.
Transform origin sits where the motion physically starts, and easing matches what is changing.
Loading indicators get a **150–300ms show-delay and a 300–500ms minimum visible time** so they never flicker ([Vercel](https://vercel.com/design/guidelines)).
Rauno Freiberg's interaction principles explain the feel.
Interfaces reuse real-world physics (momentum, interruptibility) and match triggers to intent, so lightweight actions fire mid-gesture and destructive ones on release.
They respond immediately, keep spatial consistency so things emerge from where they live, and animate less for frequent actions. macOS menus appear instantly and flash the selected item to confirm ([Rauno Freiberg](https://rauno.me/craft/interaction-design)).
Kowalski tunes easing by trial and error and re-reviews animations after a break ([Emil Kowalski](https://emilkowal.ski/ui/great-animations)).
No primary source here gives canonical cubic-bezier values.

### Imagery and proof: real assets earn attention, filler is ignored

The evidence against stock imagery is old and strong.
NN/g's eye-tracking studies found that users ignore generic stock photos as "pure filler" and scrutinize real people and products.
On FreshBooks' site, real team portraits got about **10% more viewing time than text bios that took up 316% more space**, and detailed product thumbnails were studied while generic ones were skipped.
NN/g's recommendations are real staff and product photos, no decorative images, and investment in professional shoots ([NN/g](https://www.nngroup.com/articles/photos-as-web-content/)).
Refero's rule for AI builds follows: use a real product screenshot or a provided asset, and use code-native primitives for diagrams, charts and grids.
Where no asset exists, use an intentional placeholder with a fixed aspect ratio, art direction, alt text and a caption, and **"Don't draw weak CSS fakes of photos or illustrations"** ([Refero](https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md)).
Images get explicit dimensions to prevent layout shift ([Vercel](https://vercel.com/design/guidelines)).
For proof, the replacement for "10,000+ happy users" is a specific, checkable figure ("8,432 partners," in the Laith0003 ban list's example) shown in context ([Laith0003](https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list)).
The replacement for "Sarah K., CEO" is a few real quotes with full name, role, company and photo, or nothing at all.
A stat banner and decorative sparklines become one real, sourced number or a real chart from the product.
No recent primary study measures how AI-generated imagery specifically affects trust, so NN/g's stock-photo findings are the closest evidence.

### Copy and UX writing: specific, plain, consistent

Senior UX writing is concrete and testable.
Anthropic's skill asks for copy written from the user's perspective in plain, active language and sentence case, with action labels kept consistent through a flow ("Publish" leads to "Published").
Errors say what happened and how to fix it without apologizing, and empty states invite action ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Vercel's guidelines specify active voice ("Install the CLI."), second person, numerals for counts ("8 deployments"), and **specific button labels ("Save API Key," not "Continue")**.
An ellipsis marks menu items that open a follow-up ("Rename…") and loading states ("Saving…").
Error messages state the fix, product terms stay consistent with as few new terms as possible, and currency uses 0 or 2 decimals consistently ([Vercel](https://vercel.com/design/guidelines)).
Refero's editing test is blunt: **if cutting 30% of the text improves the page, keep cutting** ([Refero](https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md)).
The hero should be one sentence stating the problem the product solves ([ice-ice-bear](https://ice-ice-bear.github.io/posts/2026-04-15-vibe-coding-design/)).
Butterick allows one exclamation point in any document longer than three pages and asks for ampersands to be used sparingly ([Practical Typography](https://practicaltypography.com/summary-of-key-rules.html)).

The sources disagree on one point, and seniors resolve it by choosing and applying a rule consistently.
**Vercel uses Title Case for headings and buttons in product UI and sentence case on marketing pages, while Anthropic asks for sentence case throughout** ([Vercel](https://vercel.com/design/guidelines); [anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
The humbleteam UX-writing skill sides with sentence-case buttons ("Save changes")
([humbleteam/ux-writing](https://github.com/humbleteam/ux-writing)).
The tell is never one convention or the other.
It is the *mix*, Title Case H2s and buttons beside sentence-case body copy, that signals nobody decided.
Headline periods work the same way.
None of the senior sources prescribes or bans them (Vercel's period in "Install the CLI." belongs to instructional copy, not headings), so the senior move is a house rule applied everywhere rather than a habit that varies from section to section.
The template chrome Anthropic lists (middot meta strings, "WORD — fragment" labels, arrows appended to links and buttons) is cut unless it carries information ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).

### States and flows: design the unhappy paths first

Screenshots show the happy path, and seniors design everything else.
Vercel asks for empty, sparse, dense and error states on every screen, each with a next step or recovery path.
Skeletons must match final content exactly, loading buttons keep their label plus an indicator, and optimistic updates roll back or offer Undo.
Destructive actions are confirmed or undoable, and async updates are announced through a polite `aria-live` region.
Every form control has a label (no placeholder-only fields), and submit buttons are never pre-disabled.
Paste is never blocked, errors appear inline with focus moved to the first one on submit, unsaved changes trigger a warning, and `autocomplete` is set ([Vercel](https://vercel.com/design/guidelines)).
NN/g's error guidelines, built on its ninth heuristic (help users recognize, diagnose and recover), put the error **next to its source**, match prominence to severity, hide obscure codes except for diagnostics, and describe the problem concisely and precisely ([NN/g](https://www.nngroup.com/articles/error-message-guidelines/)).
Good empty states **teach how the feature works and offer the first action**, such as "Star your favorites to list them here" next to a Create button ([NN/g](https://nngroup.com/articles/empty-state-interface-design)).
Together these replace "Oops!
Something went wrong." and "No projects yet." with a per-screen state matrix: loading (a layout-matched skeleton), first-use empty, no-results empty, error with retry, offline, partial and success.
Seniors prompt the AI for each state explicitly instead of accepting the default happy path.

Duplicate submissions get a three-layer fix.
The first layer is the button: disable it and show progress.
The second is an **idempotency key** on every mutating request, following Stripe's pattern.
The client sends a unique key (a V4 UUID is suggested, up to 255 characters), and the server stores the status and body of the first request so retries get the same result, including 500s.
A retry with different parameters is rejected, validation failures and concurrency conflicts are not stored (so they can be retried), and keys can be pruned after 24 hours or more ([Stripe Docs](https://docs.stripe.com/api/idempotent_requests); [Stripe blog](https://stripe.com/blog/idempotency)).
The third layer is the database.
Supabase's checklist backs input validation with constraints: unique on email, username and phone, NOT NULL where appropriate, integer types for whole numbers, and foreign keys and junction tables.
Error messages must stay free of sensitive details and database connection info ([Supabase](https://supabase.com/blog/the-vibe-coding-master-checklist)).
That three-layer fix answers the "double-click Pay, get charged twice" test from the audit.
Osmani's last 30% names what remains, such as null where an empty array was expected and race conditions that appear only under load ([Addy Osmani](https://addyosmani.com/agentic-engineering/the-70-percent-problem/)).
Columbia's DAPLab findings (the endless "Generating…" spinner, the per-item discount bug) are exactly these gaps ([Columbia DAPLab](https://daplab.cs.columbia.edu/general/2026/01/08/9-critical-failure-patterns-of-coding-agents.html)).

### Launch readiness and performance: measure in the field, against fixed targets

Builder fingerprints disappear when someone owns a launch checklist.
The first item is to remove the platform residue: a custom domain, a removed badge, and no `gptengineer.js`, `lovable-tagger` or `componentTagger` remnants in `index.html` and `vite.config.ts` ([Delovable README](https://unpkg.com/delovable@0.1.1/README.md)).
The second is per-route metadata.
Next.js's production checklist says to use the **Metadata API for the title and description of every page**, run `next build` to catch errors and `next start` to test in a production-like setting, and report vitals with `useReportWebVitals` ([Next.js production checklist](https://nextjs.org/docs/app/guides/production-checklist)).
For client-rendered Vite apps, Lovable's own FAQ recommends prerendering so crawlers do not see an empty root div ([Lovable FAQ](https://lovable.dev/faq/seo)).
Supabase's Vibe Coding Master Checklist (August 2025) covers the rest of deployment.
It keeps separate dev and prod configs with secrets in environment variables, adds error boundaries and friendly 404, 500 and network-error pages, and sets up performance monitoring, error tracking and analytics.
Deploys run automatically from GitHub with basic tests first, dev code and `console.log` calls are removed, and SEO meta tags, responsive layouts, the custom domain and SSL all get tested ([Supabase](https://supabase.com/blog/the-vibe-coding-master-checklist)).

Performance has hard numbers.
Google's Core Web Vitals call a page good at **LCP ≤ 2.5s, INP ≤ 200ms and CLS ≤ 0.1, measured at the 75th percentile of page loads and split by mobile and desktop**.
A page passes only if all three metrics pass.
Field tools (CrUX, PageSpeed Insights, Search Console, the `web-vitals` library) matter more than lab tools.
Lighthouse cannot measure INP at all, because there is no user input, so Total Blocking Time is its lab proxy ([web.dev](https://web.dev/articles/vitals)).
Seniors treat "Lighthouse 100" as a vanity number and gate on field p75 per template (home, listing, detail) on mobile.
Supabase's performance items are concrete.
They compress images to **"≤100KB where possible,"** lazy-load them and consider WebP, remove unused JS and CSS, minify, split large bundles, add loading states, paginate large data sets, and reserve image dimensions to protect CLS ([Supabase](https://supabase.com/blog/the-vibe-coding-master-checklist)).
The backend side of Supabase's production checklist runs the Performance Advisor, adds indexes for common queries, and finds slow ones with `pg_stat_statements`.
It load-tests on staging (k6 is suggested) and enables Point-in-Time Recovery once the database passes 4 GB.
It switches to custom SMTP for auth email and upgrades off the free plan, which **pauses projects after 7 days of low activity and offers no backup downloads**.
Migrations deploy from `main` via GitHub.
One subtle trap is that email scanners pre-fetch links and can burn single-use magic links.
The fix is a page on your own domain with a sign-in button before the redirect, plus link tracking turned off on custom SMTP ([Supabase Production Checklist](https://supabase.com/docs/guides/deployment/going-into-prod)).
Sitemaps, canonical URLs and OG image specifications were not covered by primary sources in this research.

### Security: treat the database as public and the agent as untrusted

The core senior shift is to **authorize on the server, every time**.
Client-side checks are UX only, and row-level security policies or server route handlers are the real paywall and auth boundary.
Supabase's production security checklist starts there.
It enables RLS on every table, because without it any client can read and modify data, and enables RLS on replicated tables too, using Broadcast with Realtime Authorization because RLS does not filter Postgres Changes DELETE events.
It turns on SSL enforcement and network restrictions, enforces MFA on the account and org with more than one owner, requires email confirmation, removes test phone numbers, sets **OTP expiry to 3600s or less**, uses custom SMTP on your own domain, and calls for a threat review that includes the OWASP Top 10.
The Security Advisor can run at any time.
Supabase emails weekly findings and alerts owners when a table is created with RLS disabled ([Supabase security checklist](https://supabase.com/docs/guides/security/production-checklist); [Supabase Security Retro 2025](https://supabase.com/blog/supabase-security-2025-retro)).
Auth endpoints get CAPTCHA on sign-up, sign-in and password reset, plus a review of the default rate limits.
Those defaults are **2 emails per hour** (changeable only with custom SMTP), 360 OTPs per hour with 60 seconds between requests, 360 verifications per hour per IP, 1,800 token refreshes per hour per IP, 15 MFA challenges per minute per IP and 30 anonymous sign-ins per hour per IP ([Supabase Production Checklist](https://supabase.com/docs/guides/deployment/going-into-prod)).
The practical tests are manual.
Log in and out repeatedly and open private URLs while logged out.
Create one test account per role (admin, member, visitor) and confirm each sees only its own data.
Watch the Network tab for leaked passwords or PII, fire rapid repeated requests to test rate limiting, and scan the codebase for exposed keys ([Supabase](https://supabase.com/blog/the-vibe-coding-master-checklist)).
Lovable now runs a pre-publish scan of database access rules, dependencies and MCP exposure, and a workspace setting, **"Block publishing with critical findings,"** turns that scan into a gate.
Lovable sets up basic RLS automatically but tells users to review it early ([Lovable docs](https://docs.lovable.dev/features/security)).
Seniors turn the gate on.

The supply chain and the agent need their own controls, and OWASP's Secure Coding with AI Cheat Sheet is the most complete source.
Every AI-suggested package must exist on the registry.
Seniors check its downloads, maintainer history and creation date, and treat packages **younger than about 30 days**, with very few downloads or with a single unrelated maintainer as suspicious.
They watch for typosquat names, enforce a minimum package age in a pre-install hook or CI, keep an internal allowlist, run `npm audit` or `pip-audit` with CI failing on known CVEs, pin versions and cross-check against NVD, GHSA and OSV ([OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)).
The threat is real: **19.7%** of packages recommended across 576,000 LLM code samples did not exist ([arXiv 2406.10279](https://arxiv.org/html/2406.10279v3)).
Lockfiles are committed and CI runs `npm ci` rather than `npm install` ([Digital Applied](https://www.digitalapplied.com/blog/slopsquatting-ai-hallucinated-packages-supply-chain-defense)).
Lockfiles have limits, though.
`npx`, global installs, `uvx` and scaffolders resolve fresh, and Socket found that **3 of 5 package managers it tested installed a tampered lockfile entry without complaint** ([Socket](https://socket.dev/glossary/lockfile)). npm provenance proves only where a package was built, not that its code is safe, so it is one layer alongside existence checks, `--ignore-scripts` and human review ([Digital Applied](https://www.digitalapplied.com/blog/slopsquatting-ai-hallucinated-packages-supply-chain-defense)).
On review, OWASP requires humans to read **every file in an agent PR**, not just those the summary names, flagging lockfile, CI, test and out-of-scope changes.
CODEOWNERS approval covers CI configs, Dockerfiles, deploy scripts and rules files, and reviews scan for hidden Unicode and homoglyphs.
Secrets live in environment variables or vaults, never in files the agent can read, and are excluded through ignore lists such as `.cursorignore`, because **`.gitignore` does not stop AI tools from reading files**.
Rules files (`CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `copilot-instructions.md`, `.windsurfrules`) count as security-critical configuration.
Changes to them need explicit approval and CI flags, and agents may not edit their own rules.
Agents run sandboxed with command allowlists, egress controls and short-lived scoped credentials, auto-accept modes stay off on untrusted repos, and GitHub Actions are pinned to commit SHAs.
Authentication, authorization, input-validation and crypto tests are written by hand or independently of the generating agent, with negative and adversarial cases.
CI flags deleted tests and drops in assertion count, and **"Don't treat a green test suite as evidence of security."** Every AI change has a named human owner and an audit trail recording the approver, the tool and the model version ([OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)).
The OpenSSF's guide adds that AI code-assistant instructions should require adherence to the OWASP Top 10 and, where applicable, OWASP ASVS ([OpenSSF](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions)).
Figures for how often AI code is insecure conflict.
Veracode reported insecure choices in **45%** of security-relevant tasks ([Veracode via BusinessWire](https://www.businesswire.com/news/home/20250730694951/en)), and secondary summaries cite a later 38% that this research could not verify at the source.

### Code quality with AI: plan first, small diffs, tests, rules files, refactor passes

Experienced engineers still lean on AI.
What changes is where they put their effort: from writing code to evaluating it.
Willison's vibe-engineering list is the clearest statement of what makes agents reliable: automated tests, planning in advance, comprehensive documentation, and good version-control habits (agents can run `git bisect`).
It continues with automation (CI, auto-formatting and linting, preview deploys), a culture of fast, thorough code review, managing the agent like a collaborator, strong manual QA, research before building, preview environments, knowing what to outsource, and updated estimation ([Simon Willison](https://simonwillison.net/2025/Oct/7/vibe-engineering/)).
His shortest rule: "tests are non-negotiable, and AI removes all excuses to not write them… But always review the assertions!" ([Simon Willison](https://simonwillison.net/2025/Jun/10/ai-assisted-coding/)).
Anthropic's Claude Code guidance warns that the context window fills fast and performance degrades as it fills.
It says to separate research from implementation with plan mode, because otherwise the agent may "solve the wrong problem," and to follow an **explore → plan → code → commit** loop with project memory in `CLAUDE.md` ([Claude Code docs](https://code.claude.com/docs/en/best-practices); [Anthropic Engineering](https://www.anthropic.com/engineering/claude-code-best-practices)).
Community practice keeps `CLAUDE.md` lean and plans before any edit.
It uses subagents for noisy research, parallel agents in git worktrees and hooks as guardrails, and some teams make `AGENTS.md` primary and symlink `CLAUDE.md` to it ([OpenHands](https://www.openhands.dev/blog/claude-code-best-practices-agentic-coding)).
Thoughtworks' Technology Radar warned against "complacency with AI-generated code," noting that coding agents make change sets larger and harder to review.
It recommended reinforcing TDD and static analysis, accepting AI output for throwaway prototypes but not relying on it for production ([Thoughtworks](https://www.thoughtworks.com/radar/techniques/complacency-with-ai-generated-code)).
A later Radar volume lists **spec-driven development and Agent Skills as feedforward controls** and **mutation testing as a feedback control** for coding agents ([iTWire](https://itwire.com/business-it-news/data/as-ai-accelerates-software-complexity%2C-thoughtworks-technology-radar-urges-a-return-to-engineering-fundamentals-to-combat-cognitive-debt)).

Refactoring passes are budgeted explicitly because the data shows why.
GitClear's 2025 study of 211 million changed lines found **copy/pasted lines rising from 8.3% to 12.3%** between 2021 and 2024.
"Moved" lines, its proxy for refactoring, fell from 25% to under 10%. 2024 was the first year copy/paste exceeded moved code, and blocks with five or more duplicated lines rose eightfold ([GitClear](https://www.gitclear.com/ai_assistant_code_quality_2025_research); [DevClass](https://www.devclass.com/ai-ml/2025/02/20/ai-is-eroding-code-quality-states-new-in-depth-report/1626250)).
Its 2026 follow-up of 623 million changes found **moved code falling from 21% of changed lines in 2022 to 3.8% in 2026**, with legacy refactoring down 74% since 2023.
GitClear notes the caveats: "moved lines" misses refactors done in place, and DORA 2024 associated AI adoption with 3.4% better code quality but lower delivery stability ([GitClear](https://gitclear.com/the_ai_code_quality_maintainability_gap)).
The resulting senior loop runs as follows.
Write a short spec or plan (the AI can draft it, a human edits it) and generate in small slices, one feature per PR.
Run typecheck, lint and tests in CI on every PR with a preview deploy, and have a human review every file.
Run periodic "find duplicate components and consolidate" passes.
Record conventions in `CLAUDE.md` or `AGENTS.md`: the component library, folder structure, no narrating comments, and how state, errors and loading are handled.
Lint rules and the rules file, not human eyes, catch narrating comments, unused imports and duplicate components.
OWASP adds that AI review comments never replace human review ([OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)).

### Accessibility: WCAG 2.2 AA is the polish floor

Seniors target **WCAG 2.2 AA**, which became a W3C Recommendation on October 5, 2023 and added nine success criteria ([W3C](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)).
Two of its new criteria catch AI output often.
**2.5.8 Target Size (Minimum)** requires pointer targets of at least **24×24 CSS pixels**, with exceptions for adequate spacing and inline text links.
The AAA level (2.5.5) is 44×44 ([W3C](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/); [WebAIM](https://webaim.org/standards/wcag/wcag22)).
**2.4.11 Focus Not Obscured (Minimum)** fails any focused component that is entirely hidden by author content, which in practice means sticky headers and cookie banners ([Deque](https://dequeuniversity.com/resources/wcag-2.2)).
Contrast targets follow Stripe's 4.5:1 and 3:1, or APCA as Vercel prefers ([Stripe](https://stripe.com/blog/accessible-color-systems); [Vercel](https://vercel.com/design/guidelines)).
Anthropic's own quality floor for generated frontends is responsive layout, visible keyboard focus, reduced-motion support, accessible contrast and harmonious palettes ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Osmani lists accessibility among the last 30% that generated code tends to skip ([Addy Osmani](https://addyosmani.com/agentic-engineering/the-70-percent-problem/)).
That matches the audit cues of missing focus outlines, skipped Tab stops and clickable divs ([77labs](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded)).
A standard senior pass, which the sources support in principle rather than item by item, has six steps.
Tab through every flow with a visible, never-hidden focus ring, run axe or Lighthouse accessibility checks in CI, use `<button>` rather than clickable `<div>`, write alt text that describes content, respect `prefers-reduced-motion`, and do one manual VoiceOver or NVDA pass on core flows.

### Mobile polish: finish the starter, go native, and pass review on the first try

On mobile, seniors start by deleting every Expo default listed earlier.
That means running the reset script or removing the starter screens, setting a real name, slug, scheme and a reverse-DNS bundle ID they own instead of `com.anonymous`, and replacing the blue splash and Expo mark.
Expo's rules for doing so are specific.
The splash icon must be PNG or production builds fail, and the source icon must be square, with EAS generating sizes up to **1024×1024**.
Google Play needs a separate store icon, while Apple takes its icon from the bundle.
The splash must be tested **in a preview or production build, not Expo Go or a dev client**, which show their own splash.
The accounts cost **$99 a year for Apple's Developer Program and $25 once for Google Play** ([Expo: Splash screen and app icon](https://docs.expo.dev/develop/user-interface/splash-screen-and-app-icon/); [Expo: App stores](https://docs.expo.dev/distribution/app-stores.md)).
Expo's tutorial adds pre-release items: test on multiple devices in production mode, remove console logs and debug code, bump the version in `app.json`, verify icon and splash, and test deep links.
It also reminds developers that over-the-air updates are JavaScript-only, so native changes need a new build ([Expo tutorial mirror](https://www.mintlify.com/expo/expo/tutorial/build-and-deploy)).
A separate launch checklist recommends forcing a test crash in a production build to confirm crash reporting works ([DEV](https://dev.to/famitha_ma_b9c13ab1d324e/mobile-app-launch-checklist-25-things-to-verify-before-you-hit-publish-194p)).

Native feel follows Apple's Human Interface Guidelines.
Seniors use **hit targets of at least 44×44 pt**, prepare for Dynamic Type size changes, and keep content inside the safe area, which excludes navigation bars, tab bars and toolbars and leaves ample space around the Home indicator.
They use the system-defined haptics consistently rather than custom buzzes on every tap ([Apple HIG: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility); [Apple HIG: Layout](https://developer.apple.com/design/human-interface-guidelines/layout); [Apple Design Tips](https://developer.apple.com/design/tips)).
In React Native terms, that means importing `SafeAreaView` from `react-native-safe-area-context`, handling the keyboard with `react-native-keyboard-controller` on long forms as Expo recommends ([Expo keyboard guide](https://docs.expo.dev/guides/keyboard-handling/)), and keeping haptics for meaningful moments ([RapidNative](https://www.rapidnative.com/blogs/how-we-handle-animations-and-gestures-in-ai-generated-apps)).
Material Design specifics such as Android's 48dp targets and predictive back were not covered by primary sources in this research.

Store readiness is where AI-built mobile apps most often fail, and Apple's guideline text works as a checklist.
Under **2.1(a)**, submissions must be final, with complete metadata and working URLs, and "placeholder text, empty websites, and other temporary content should be scrubbed before submission." Binaries that crash or show obvious technical problems are rejected, and under 2.1(b) in-app purchases must be complete, visible to the reviewer and functional.
Under **2.3.3**, "Screenshots should show the app in use, and not merely the title art, login page, or splash screen." **4.2** requires features, content and UI that "elevate it beyond a repackaged website," and 4.2.2 bars apps that are primarily marketing, web clippings or link collections.
**4.3** bars multiple bundle IDs for one app and apps "indistinguishable from what's already widely available." **5.1.1(v)** requires in-app account deletion wherever accounts can be created, and **4.8** requires an equivalent privacy-focused login option when third-party or social login is the primary account method ([Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)).
Developers report that WebView-wrapped web apps are rejected repeatedly under 4.2 because reviewers want iOS-specific, app-like features ([Apple Developer Forums](https://developer.apple.com/forums/thread/785584)).
RevenueCat's advice for 4.3 is to find a real way to set the app apart ([RevenueCat](https://www.revenuecat.com/blog/growth/the-ultimate-guide-to-app-store-rejections)).
The moves that plausibly clear 4.2 are native navigation stacks and tabs, push notifications, offline caching, widgets, haptics on key actions, share sheets and Sign in with Apple.
Each adds the "app-like" value reviewers ask for, an inference from 4.2's wording and the developer reports.
Seniors also keep AI-provider keys on a server, disclose and get explicit permission for any personal data sent to third-party AI under 5.1.2(i), and on Google Play budget for the **12-tester, 14-day closed test** that new personal accounts require ([MadRobot](https://madrobot.blog/2026/10/30/vibe-coded-apps-app-store-google-play-rules/)).
A TestFlight beta with real users before submission catches the 2.1 crashes and placeholder content that reviewers reject.

### Process: how seniors steer AI tools

Seniors do not prompt harder.
They constrain.
Anthropic's frontend-design skill encodes a four-step process.
First, **plan**: 4–6 named hex colors, type roles, a layout concept with ASCII wireframes, alignment choices and guiding principles.
Second, **review the plan against the brief** and revise anything that reads as a generic default.
Third, **build** from the revised plan, watching CSS specificity.
Fourth, **critique via screenshots**, note what was tried, and **remove one decorative element before finishing**.
The skill tells the model to act as a design lead whose client wants a distinct identity, grounding choices in the subject's industry, audience and vernacular.
If the brief names no subject, the model should propose one and confirm it, and clichés are legitimate when the brief actually calls for them ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Packaging the guidance as a skill of about 400 tokens loads it only for frontend work, and named themes (an RPG style with parchment textures and medieval serif headers, in Anthropic's example) set an overall direction ([Anthropic blog](https://claude.com/blog/improving-frontend-design-through-skills)). impeccable.style builds the same loop into an agent.
A `PRODUCT.md` (users, purpose, accessibility goals) and a `DESIGN.md` (the visual system) are read before any design work.
The codebase is scanned so existing tokens and components get reused.
Hooks run the 63-check anti-pattern detector on every UI edit, and the agent fixes its findings in a second pass.
Commands such as critique, audit, typeset, layout, colorize, quieter, distill and polish target one dimension at a time ([impeccable.style](https://impeccable.style)).
Practitioner reports, available here only as search summaries of paywalled articles, agree that telling the model what *not* to do helps (no purple-blue gradients, no glassmorphism, no card-in-card).
Asking it to "make it look less vibecoded" does not work on its own.
What works is learning to recognize each component of slop and directing fixes one at a time ([UX Planet](https://uxplanet.org/i-tried-to-make-claude-code-stop-producing-ai-slop-fa594f6b5981); [uxdesign.cc](https://uxdesign.cc/how-to-de-slopify-your-designs-4c40c57c1dc9)).

The senior habit underneath is building systems rather than one-off values.
Linear collapsed 98 theme variables into 3 inputs, and Stripe built a CIELAB color tool rather than hand-picking swatches ([Linear](https://linear.app/now/how-we-redesigned-the-linear-ui); [Stripe](https://stripe.com/blog/accessible-color-systems)).
Linear's redesign also shows the time it takes to do this properly.
Two designers and two engineers paired daily for about six weeks, through hundreds of exploratory Figma screens focused on the chrome, stress tests, behavior definitions, a feature-flagged refresh with an internal old/new toggle, a private beta and then general availability ([Linear](https://linear.app/now/how-we-redesigned-the-linear-ui)).
One practitioner's build order for an AI-assisted landing page runs background first, then a navbar with one CTA, then a hero with a one-sentence problem statement, a distinctive font and the primary CTA, then only the sections the purpose requires.
The same practitioner saves reference sites during everyday browsing ([ice-ice-bear](https://ice-ice-bear.github.io/posts/2026-04-15-vibe-coding-design/)).
Product polish closes the loop with people.
Willison's "strong manual QA" means people exercise the software by hand and anticipate edge cases beyond automated tests, with preview environments making that safe ([Simon Willison](https://simonwillison.net/2025/Oct/7/vibe-engineering/)).
Practitioner synthesis, not a cited playbook, adds three more habits: a timeboxed "paper-cuts" bug bash on real devices with real accounts before launch, legal pages written for the app's actual data flows rather than generated boilerplate, and a real support contact and public changelog.

The workflow below assembles those sources into one sequence that works with any AI builder or coding agent.

| Step | What a senior does | Output that the AI then follows | Sources |
|---|---|---|---|
| 1. Brief | Name the subject, audience, the visitor's one job, one primary reference and one or two competitive references | A short `PRODUCT.md` or prompt preamble | Anthropic SKILL.md, ice-ice-bear, impeccable |
| 2. Tokens | Type roles and scale; OKLCH palette with tinted neutrals and one accent; radius, elevation, spacing scales; motion durations and easing | `DESIGN.md` / CSS variables | Anthropic, Linear, Stripe, Evil Martians, Comeau, Kowalski |
| 3. Constraints | Ban list drawn from the tells catalog; "spend boldness in one place"; structural devices must carry information | Rules file / skill (`CLAUDE.md`, `AGENTS.md`) | Anthropic, Refero, impeccable, OWASP (rules files as security config) |
| 4. Plan | Plan mode or written spec, reviewed against the brief before code | Approved plan | Claude Code docs, Thoughtworks (spec-driven development) |
| 5. Build | Grayscale or monochrome first, section by section, small PRs | Reviewed diffs with CI and preview deploys | Refactoring UI summaries, ice-ice-bear, Willison |
| 6. States | Prompt for every empty, error, loading, offline and success state; idempotent mutations | State matrix per screen | Vercel, NN/g, Stripe |
| 7. Critique | Screenshots at mobile, laptop and ultra-wide; automated detectors (impeccable, pixelslop, design-slop-cop) | Fix list, addressed one item at a time | Anthropic, Vercel, impeccable |
| 8. Harden | RLS per table tested per role; secrets server-side; package checks; independent auth tests; security advisor gate | Security sign-off with named owner | Supabase, Lovable, OWASP |
| 9. Polish | Vercel guidelines as QA checklist (tabular numbers, curly quotes, concentric radii, focus, reduced motion); WCAG 2.2 AA; remove one decorative element | Release candidate | Vercel, W3C, Anthropic |
| 10. Launch | Per-route metadata, custom domain, monitoring, field CWV at p75; on mobile, production-build icon/splash, TestFlight, store-guideline pass | Launched product with a changelog | Next.js, web.dev, Supabase, Expo, Apple |

## Conclusion

The tells and the fixes turn out to be one list read in two directions.
Every high-confidence cue in this report, on the web or on a phone, is a default that survived: a builder badge, a "Welcome!" tab with a waving hand, a `com.anonymous` bundle ID, an "Oops!" error, a pulsing "ACTIVE" pill, an open Supabase table.
Every senior practice is a decision that replaces one: a named brand hue instead of indigo, a state matrix instead of a happy path, an idempotency key instead of a hopeful button, a real bundle ID instead of the CLI's suggestion.
That symmetry gives Anthropic's own criterion a second job.
Structural devices should "encode useful information about the content rather than decorate it." The same test that exposes decoration standing in for information also tells a builder what to delete.
Micro-tells that make false or empty claims (fake status, context leakage, restating hints, leaked Markdown, starter screens) behave like the strong placeholder and fabricated-proof cues.
Micro-tells that are merely habitual (arrows, middots, eyebrows, numbering, case) count only in clusters.

The more useful question is no longer "was this made with AI?" but "did anyone finish it?" Most new pages are already AI-assisted.
Apple's new-app count nearly doubled against flat downloads, and both Apple and Google now judge apps on completeness, distinctiveness and app-likeness rather than on authorship.
Google Search takes the same position, penalizing only "scaled content abuse" that adds no value ([Google Search Central](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content)).
The senior playbook is not an argument against AI.
It is the specification, review and finishing work that the AI vendors' own skills, checklists and security gates already ask for, and it closes the last 30% that separates a generated draft from a product.
Done properly, it removes nearly every high-confidence tell as a side effect, because the tells were never really about AI.
They were about nobody making the next decision.
