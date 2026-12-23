Contents: Two dozen micro-tells form a finer fingerprint · Component micro-tells: chrome that decorates instead of informing · Typography and copy micro-tells: text that gestures instead of saying · Micro-tell reference table · What the sources did not support

## Two dozen micro-tells form a finer fingerprint

The macro look (palette, font, hero layout) is the first thing people notice.
It is also the easiest to change, and vendors are actively steering models away from it.
The micro-tells sit one level down, in labels, borders, badges, numbering, punctuation and button strings.
They matter for two reasons.
First, they survive a palette swap: a site can drop purple and still put "01 // OVERVIEW" above every H2.
Second, a model vendor has now confirmed several of them.
Anthropic's frontend-design skill lists, as "template chrome that appears whatever the subject," a tracked-out ALL-CAPS eyebrow above every heading, "WORD — fragment" labels with a spaced em dash, monospace for small data labels, middot meta strings and "→" appended to link and button text.
It calls these "defaults rather than choices" ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
The skill's governing rule is the best single test for this whole section.
Structural devices like "outlines, borders, numbering, eyebrows, dividers, labels" should "encode useful information about the content rather than decorate it."

**How strong is this evidence?** No catalog reports per-pattern frequencies in AI output versus human output.
The strength ratings below therefore come from two proxies: how many independent catalogs name a pattern, and whether a deterministic detector scores it.
The independent catalogs are Finley's gist, Krebs's audit, Anthropic's skill, pixelslop, impeccable, get-design-done, Laith0003, Corey Haines's copywriting skill, Codex Design, SCALR, Falia and avoid-ai-design. pixelslop assigns a severity of 1–3 to each of its 26 patterns, each with a DOM rule ([pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md)).
The one large measurement is Adrian Krebs's April 2026 audit of Show HN landing pages using deterministic Playwright DOM/CSS checks.
It found **22% with 4+ patterns, 32% with 2–3 and 46% with 0–1**, with an estimated 5–10% false-positive rate.
It did not separate AI-built pages from human-built ones, so it measures the look, not AI use ([Adrian Krebs](https://adriankrebs.ch/blog/design-slop/)).
The primary sources also disagree on the numbers.
Krebs's prose says "16 patterns," his category lists hold 18 items, and the released tool scores **14** checks.
He also gives both "~1400" and "1,590" as the sample size ([Adrian Krebs](https://adriankrebs.ch/blog/design-slop/); [design-slop-cop README](https://raw.githubusercontent.com/AdrianKrebs/design-slop-cop/main/README.md)).
Secondary write-ups that quote "15 elements" or "500 sites" are garbling those figures.

**Why does AI produce micro-chrome at all?** The sources offer three overlapping explanations.
The first is distributional convergence: the model reproduces the average of SaaS templates, Tailwind UI blocks and tutorials, where eyebrows, numbered steps and icon cards are common ([Kosta Canatselis](https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c)).
The second is what Finley calls the **RLHF "Flamboyance Trap"**: hurried human raters reward output that *looks* high-effort, so decoration gets over-rewarded.
The third is component-library inheritance.
Alert components supply colored side stripes, and simulated dashboards in training data supply status pills ([LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb)).
The RLHF explanation is a hypothesis, not a measured finding.
Finley's own audit test is the practical version: every animation, gradient and border should communicate state or hierarchy, and the red-flag justification is "it looked too plain without it."

### Component micro-tells: chrome that decorates instead of informing

**Colored one-side stripes on cards** are among the best-supported micro-tells.
The pattern is a thick colored border on only the left or top edge of a card, callout or list row, with thin or no borders on the other sides, applied to every card whether or not it signals anything.
Krebs's tool scores it as "Accent stripe." pixelslop flags it (#15, severity 2) when more than two elements carry one. impeccable calls it "Side-tab," and get-design-done makes side-stripe borders a hard ban (BAN-01) rather than a scored smell ([design-slop-cop README](https://raw.githubusercontent.com/AdrianKrebs/design-slop-cop/main/README.md); [pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md); [impeccable](https://impeccable.style); [get-design-done](https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/anti-patterns.md)).
SCALR explains the origin: the stripe is "borrowed from alert components" ([SCALR](https://scalr.sg/blog/20-signs-a-website-was-made-by-ai/)).
Finley's variant is the **"fingernail" card**, with a colored, curved top border or pill tab, which Kosta Canatselis also describes as a "left-edge coloured line with a curve on a panel" ([LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb); [Kosta Canatselis](https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c)).
A designer quoted by Developers Digest calls colored left borders "almost as reliable a sign of AI-generated design as em-dashes for text" ([Developers Digest](https://www.developersdigest.tech/blog/ai-design-slop-and-how-to-spot-it)).
Left-border admonitions in GitHub, Docusaurus and Bootstrap docs are long-standing human conventions.
The stripe means something when it marks a real warning, and it becomes a tell when it is decoration repeated on every feature card.
Strength: **moderate to strong** when repeated across cards.

**Status color used as decoration** is the product-UI version of the same habit.
Finley's Smell #3, "Pulsing Badges & Fake Telemetry," covers "ACTIVE," "VERIFIED," "LIVE," "SYNCED" and "SYSTEM READY" pills, plus pulsing neon dots, on states that are always true.
Examples include an "ACTIVE" badge on a profile that cannot be inactive, "VERIFIED" beside an internal logo, and "// SYSTEM STATUS: OPTIMAL" on a static page.
The gist attributes this to training data dense with SaaS landing pages that simulate dashboards.
Its fix is to badge only exceptional or in-flight states such as "DISCONNECTED," "ERROR" or "SYNCING (3 items left)," and to animate only real background processes ([LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb)).
Tim Schipper, auditing his own AI-built student app, called the pulsing "active" badge on a student ID a fair hit because an inactive session would simply log you out.
He called the "Verified" tick fair too, because "no API call ever verified anything" ([Tim Schipper](https://tim-schipper.nl/en/blog/ai-slop-ui-tells)).
Related named patterns include impeccable's **"Status-chip soup"** (many chips competing on one screen) and "Pulsing dot" ([impeccable](https://impeccable.style)), Falia's "status dots… with no real status behind them" ([Falia](https://falia.co/en/insights/web-design/spot-ai-built-website/)), and get-design-done's **"Rainbow Status Badges"** (SLOP-08).
That last one is a different hue for every status, where a disciplined system uses only green, yellow, red and gray ([get-design-done](https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/anti-patterns.md)).
Strength: **moderate to strong** in product UI, because a badge that reports a state nothing ever checks is a semantic failure, not a matter of taste.
One inference is not sourced: the tinted `bg-green-100 text-green-700` pill as the specific Tailwind recipe behind these chips.
No source names it.

**The pill badge above the hero H1**, reading "✨ New," "Introducing," "AI-Powered" or "Backed by Y Combinator," is scored by Krebs's tool ("Headline badge") and named by impeccable ("Hero eyebrow chip"), CodeMySpec, SCALR (#13) and Falia. avoid-ai-design's scanner pairs it with a centered hero as rule L1 ([design-slop-cop README](https://raw.githubusercontent.com/AdrianKrebs/design-slop-cop/main/README.md); [impeccable](https://impeccable.style); [CodeMySpec](https://codemyspec.com/blog/vibe-coded-websites-look-the-same); [SCALR](https://scalr.sg/blog/20-signs-a-website-was-made-by-ai/); [avoid-ai-design](https://github.com/funboy322/avoid-ai-design)).
Strength: **moderate**.
It is very common on human SaaS sites, but it is one of the most consistent co-occurring parts of the kit.

**Decorative numbering** is the "bullet numbers everywhere" tell, and the sources state its criterion precisely: numbering is a tell **when the content is not actually a sequence**.
Anthropic's skill says "many generic designs use numbered markers (01 / 02 / 03), but that's only appropriate if the content actually is a sequence" ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Krebs scores "Numbered '1, 2, 3' step sequences" ([Adrian Krebs](https://adriankrebs.ch/blog/design-slop/)), and impeccable names "Numbered section labels," meaning "01 / 02 / 03" above section headings ([impeccable](https://impeccable.style)).
Codex Design, Falia and avoid-ai-design ("Decorative numbering: features labeled 01 / 02 / 03") repeat it ([Codex Design](https://codexdesign.io/guides/ai-ui-design-tells); [Falia](https://falia.co/en/insights/web-design/spot-ai-built-website/); [avoid-ai-design](https://github.com/funboy322/avoid-ai-design)).
Laith0003 bans "numbered lists with no order significance" ([Laith0003](https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list)).
Finley's eyebrow example "01 — FUNCTION, NOT FORM" shows numbering merging with label chrome, and the gist allows numbers only for real serial numbers or terminal output ([LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb)).
The same habit shows up in prose: on Hacker News, a commenter cited a numbered heading ("1.
The Core Philosophy…") as evidence the gist itself was AI-written ([HN](https://news.ycombinator.com/item?id=50784175)).
Schipper's self-audit shows the test in practice.
He removed "01" markers from his home page and process steps but kept plain part numbers in a series that really is ordered ([Tim Schipper](https://tim-schipper.nl/en/blog/ai-slop-ui-tells)).
A three-step "How it works" row for a real onboarding flow is decades-old marketing.
Numbered features, values and FAQ items running 01–06 are the tell.
Strength: **moderate**, and stronger in monospace or combined with "//".

**Icon tiles above identical cards** are the micro-anatomy of the three-card row.
Each card has an icon in a rounded, tinted square, then a heading, then one line of text, repeated three or four times at equal weight. get-design-done calls this "Icon in Rounded Square" (SLOP-07), impeccable calls it "Icon tile stack," and pixelslop scores it twice: #18 "Icon-Above-Heading" when three or more headings are preceded by an icon, and #7 "Identical Card Grids" ([get-design-done](https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/anti-patterns.md); [impeccable](https://impeccable.style); [pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md)). 21st.dev calls the result "perfect and empty," and SCALR notes the count is "often chosen to fit a grid rather than the content" ([21st.dev](https://21st.dev/blog/website-not-look-ai-generated); [SCALR](https://scalr.sg/blog/20-signs-a-website-was-made-by-ai/)).
The icon itself has its own tells.
**Emoji standing in for icons** in navs, sidebars and headings is a scored Krebs check ("Emoji nav") and Finley's Smell #6.
Finley explains emoji as "a zero-dependency shorthand for icons" that the model reaches for when it has no icon library wired up ([design-slop-cop README](https://raw.githubusercontent.com/AdrianKrebs/design-slop-cop/main/README.md); [LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb)).
Codex Design describes a sparkle, rocket or lightning bolt in a colored circle where real product visuals should be ([Codex Design](https://codexdesign.io/guides/ai-ui-design-tells)).
The **sparkles icon** needs care.
NN/g documents that it has become the industry's shorthand for AI features, though an ambiguous one ([NN/g](https://www.nngroup.com/articles/ai-sparkles-icon-problem/)).
Red Hat's design system says to use it only where content really is AI-generated ([Red Hat UX](https://ux.redhat.com/ai-guidelines/iconography/)).
A sparkle on an actual AI feature is a deliberate convention.
A ✨ on "Smart Workflows" or on a "New" pill is the tell.
Strength: icon-tile grids **moderate** (pre-AI Bootstrap convention, but heavily co-occurring), emoji icons in B2B UI **moderate to strong**.

**Cards-in-cards and uniform containers** are the layout micro-tells.
Finley's Smell #5 names "card inception," meaning bordered, rounded, shadowed boxes nested in other boxes on rigid auto-fit grids, often written as `border border-slate-200 rounded-xl p-4 shadow-sm` repeated a dozen times.
The fix the gist proposes is to structure content with spacing, divider rules and type scale instead ([LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb)).
The pattern is independently cataloged as pixelslop #9 "Nested Cards" and #23 "Cards Wrapping Everything" (more than six card containers in main), get-design-done SLOP-06 "Card-in-Card," and impeccable's "Nested cards" ([pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md); [get-design-done](https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/anti-patterns.md); [impeccable](https://impeccable.style)).
Related checks flag 8–20px radius plus a soft shadow on more than four containers (pixelslop #10), the default Tailwind `shadow-md` with no elevation system (SLOP-10), and impeccable's "GPT thin border, wide shadow." The Laith0003 list bans animated rainbow borders made from rotating conic gradients, identical `<hr>` dividers between every section, glow rings under floating elements, and same-direction 135° gradients ([Laith0003](https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list)).
The second-generation inverse, hairline rules with zero radius and dense broadsheet columns, is flagged by Anthropic's own skill ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Strength: card inception **moderate to strong** (four catalogs plus detectors), uniform radius and shadow **weak** alone.

**Stat banners and decorative data** round out the components.
A row of big numbers with small labels ("10k+ users · 99.9% uptime · 4.9★") is a scored Krebs check ("Stat banner").
It is pixelslop #6 "Hero Metric Layout" at **severity 3, the catalog's top tier**, and Anthropic's skill names "a big number with a small label, supporting stats, and a gradient accent" as the default hero treatment ([design-slop-cop README](https://raw.githubusercontent.com/AdrianKrebs/design-slop-cop/main/README.md); [pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md); [anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Gradient text on stat values is also severity 3 in pixelslop.
Laith0003 bans round numbers ("10,000+") in favor of specific ones ("8,432 partners")
([Laith0003](https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list)).
**Decorative sparklines**, small SVG trend lines that encode no data, appear in pixelslop (#11) and get-design-done (SLOP-09), and impeccable flags "Everything equal," where every metric gets the same visual weight ([pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md); [get-design-done](https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/anti-patterns.md); [impeccable](https://impeccable.style)).
Strength: stat banners **moderate**, and **strong** when the numbers are round and unverifiable on a young domain.
Decorative sparklines are **moderate**.

**Buttons and CTAs** carry weaker but real signals.
"→" appended to link and button text is named in Anthropic's skill, avoid-ai-design ("arrows are welded onto CTAs") and Falia.
Schipper removed arrows from his buttons, links and pagination after his audit ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md); [avoid-ai-design](https://github.com/funboy322/avoid-ai-design); [Falia](https://falia.co/en/insights/web-design/spot-ai-built-website/); [Tim Schipper](https://tim-schipper.nl/en/blog/ai-slop-ui-tells)).
Laith0003 bans "identical-weight hero CTA pairs." pixelslop #20 "Every Button is Primary" flags more than 60% style uniformity across three or more buttons ([Laith0003](https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list); [pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md)).
The sources disagree on the hero's button count. 21st.dev describes "two buttons," while MindStudio describes "a single centered call-to-action button," so the CTA count is not itself a reliable tell ([21st.dev](https://21st.dev/blog/website-not-look-ai-generated); [MindStudio](https://www.mindstudio.ai/blog/avoid-vibecoded-landing-pages)).
Even a page listing AI tells, SCALR's, uses → glyphs on its own links, which shows how human the arrow is ([SCALR](https://scalr.sg/blog/20-signs-a-website-was-made-by-ai/)).
Strength: **weak** alone.
The arrow counts when it appears on every CTA alongside other template chrome.

**Uniform motion** is the last strong component tell.
Anthropic's skill names "fade-and-slide-up entrances on each section and hover transitions on every card" as default motion.
It says motion should be one orchestrated moment or a response to user action ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)). pixelslop detects it by simulating hover.
Its #26 "Uniform Image Hover-Zoom" flags three or more images sharing an identical transform, which suggests one copy-pasted card component, and its #13 flags bounce and elastic easing ([pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md)). impeccable flags "Spring overshoot" ([impeccable](https://impeccable.style)), Laith0003 bans fade-up on every element and parallax on every section, and Kosta Canatselis and Utsubo both describe everything fading in "with the same timing" ([Laith0003](https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list); [Kosta Canatselis](https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c); [Utsubo](https://www.utsubo.com/blog/built-with-ai-trust-signals-2026)).
Strength: **moderate**, with five-plus independent sources.
Finally, the **FAQ accordion** (three or more collapsible Q&As under "Frequently asked questions") is a scored Krebs check.
The fixed hero-features-proof-pricing-FAQ-footer sequence is in CodeMySpec ([design-slop-cop README](https://raw.githubusercontent.com/AdrianKrebs/design-slop-cop/main/README.md); [CodeMySpec](https://codemyspec.com/blog/vibe-coded-websites-look-the-same)).
Both are **weak**: SCALR's human-written page has a five-question FAQ ([SCALR](https://scalr.sg/blog/20-signs-a-website-was-made-by-ai/)).

### Typography and copy micro-tells: text that gestures instead of saying

**Eyebrows** are the most-cited second-wave tell.
An eyebrow is a small, tracked-out, ALL-CAPS label above a heading, often monospace, often numbered, and often decorated with "//" or a spaced em dash.
Examples are "HOW IT WORKS," "WHY CHOOSE US," "01 // OVERVIEW," and Finley's archetype "01 — FUNCTION, NOT FORM // ACTIVE | 37 UNITS." Finley's Smell #1, "Monospace 'Eyebrows' & Tactical Furniture," explains it as the model cargo-culting a "technical" or "futuristic" look, and gives the audit red flag as "a numbered, monospace tag above an H2." The fix is to delete the label, since the header should stand alone ([LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb)).
Anthropic lists "a tracked-out ALL-CAPS eyebrow label above every heading," "labels built as 'WORD — fragment'," "a monospace face for small data labels," "using all caps for labels" and "adding unnecessary typographic labels above content" ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Krebs scores all-caps headings and section labels, especially in perma-dark themes. impeccable names the "AI kicker." pixelslop #12 flags monospace on non-code text ("Monospace for 'Tech Vibes'").
Corey Haines's skill caps "Eyebrow on every section" at one, above the hero H1.
Schipper's ten-tells list says AI "adds these // whenever anything close to tech is mentioned" ([Adrian Krebs](https://adriankrebs.ch/blog/design-slop/); [impeccable](https://impeccable.style); [pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md); [Corey Haines](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/references/ai-tells.md); [Tim Schipper](https://tim-schipper.nl/en/blog/ai-slop-ui-tells)).
Gulabi Mango notes that "OUR SERVICES" and "FEATURES" lose all meaning when every section has one ([Gulabi Mango](https://www.gulabimango.com/notes/every-ai-website-looks-the-same)).
The counter-evidence matters.
Laith0003's ban list explicitly *permits* caps for "short labels, badges, eyebrow text," and Anthropic says these traits are "not banned outright" when a brief calls for them ([Laith0003](https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list); [anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Newspaper kickers and Stripe-era SaaS pages used eyebrows long before LLMs, which is likely how models learned them.
Strength: one eyebrow **weak**.
An eyebrow on every section, especially monospace, numbered or slashed on a non-technical product, is **moderate to strong**.

**Middot meta strings and spaced-dash labels** are a related family.
"5 min read · Design · Dec 2026" or "Fast · Private · Open source" separated by middle dots is named by Anthropic, avoid-ai-design and Falia.
Schipper replaced his middots with spacing ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md); [avoid-ai-design](https://github.com/funboy322/avoid-ai-design); [Falia](https://falia.co/en/insights/web-design/spot-ai-built-website/); [Tim Schipper](https://tim-schipper.nl/en/blog/ai-slop-ui-tells)).
Corey Haines's skill bans Unicode decoration in body copy: arrows, ×, and bold Unicode letters ([Corey Haines](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/references/ai-tells.md)).
These are recent tells, partly acknowledged by a vendor, so they help most on sites built before vendors trained them out.
Strength: **moderate** in a cluster, **weak** alone (blogs have used middot bylines for years).

**Periods at the end of headlines** were the user's specific question, and the evidence splits sharply.
No source names a single period-terminated headline ("Ship faster.") as an AI tell.
The form has a long human history.
A secondary source traces the period-ended sans-serif headline to Helmut Krone's 1958 VW "Think Small" campaign and notes that Apple kept the convention after others dropped it ([Gregory Schmidt](https://gregory-schmidt-54al.squarespace.com/writing/full-stops-on-apple-ads)).
Leadpages and copywriting guides use "Ship faster." as model benefit copy ([Leadpages](https://new.leadpages.com/)).
Microsoft's and Google's style guides do say not to end headings with periods, so the form breaks mainstream style rules, but brand copywriters break them on purpose ([Microsoft Style Guide](https://learn.microsoft.com/en-us/style-guide/punctuation/periods); [Google developer style](https://developers.google.com/style/periods)).
What *is* documented is the **stacked fragment headline**: three or more one-to-three-word sentences in a row.
Codex Design lists "Fast.
Secure.
Simple." as filler copy ([Codex Design](https://codexdesign.io/guides/ai-ui-design-tells)).
Corey Haines's skill caps "fragment stacks" ("Simple.
Fast.
Done.") at one per section because they read as "manufactured punch," and separately caps "staccato bursts" ("It's fast.
It's simple.
And it just works.")
([Corey Haines](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/references/ai-tells.md)).
Hatim Rih calls three fragments in a row ("Faster.
Smarter.
Simpler.") a "rhythm trick" ([Hatim Rih](https://hrih.si/articles/signs-of-ai-writing/)).
Finley flags the login-screen "slogan stack" ("Thoughtful practice.
Your pace.
Your progress."), and Schipper conceded his app's "one campus. one app." read "like a management prompt" ([LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb); [Tim Schipper](https://tim-schipper.nl/en/blog/ai-slop-ui-tells)).
The fragment stack is the landing-page form of the rule-of-three habit catalogued in prose.
Period-heavy copy may also be rising for an ironic reason.
Rih warns that text using only commas and periods is "a newer pattern of its own," because people now strip em dashes from AI output ([Hatim Rih](https://hrih.si/articles/signs-of-ai-writing/)).
Wikipedia notes a reported mid-2026 shift toward more periods and shorter sentences, but flags its source for that claim as unreliable ([Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)).
None of the senior style sources reviewed for the playbook below (Vercel, Anthropic, Butterick) prescribes or bans headline periods either.
Vercel's "Install the CLI." uses a period in instructional copy, not in a heading ([Vercel](https://vercel.com/design/guidelines)).
Strength: lone period-ended headline **weak** (unsupported as an AI tell).
A period convention applied inconsistently, on some headings and not others, signals that nobody decided more than either choice does.
A fragment stack, especially repeated across hero, login and empty states, is **moderate**.

**Title Case versus sentence case** is a real but era-dependent tell.
Wikipedia lists "title case instead of sentence case" in section titles among features "not expected to be found as often in human-made articles." French Wikipedia's list notes "extra capitals in headings" ([Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing); [Falia](https://falia.co/en/insights/web-design/spot-ai-built-website/)).
Copy skills flag "Title Case Everywhere" (Corey Haines) and Title Case headings (Rih).
The humbleteam UX-writing skill names **Title Case buttons** as an interface-specific tell: "Save changes," not "Save Changes." avoid-ai-design lists "Get Started" as the default generic CTA ([Corey Haines](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/references/ai-tells.md); [Hatim Rih](https://hrih.si/articles/signs-of-ai-writing/); [humbleteam/ux-writing](https://github.com/humbleteam/ux-writing); [avoid-ai-design](https://github.com/funboy322/avoid-ai-design)).
The counter-signal is strong, though.
Anthropic now tells Claude to write "plain verbs, sentence case, no filler," so newer Claude output leans the other way ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Senior style guides also disagree with each other.
Vercel's Web Interface Guidelines use **Title Case for headings and buttons in product UI** and sentence case on marketing pages, the opposite of Anthropic's rule ([Vercel](https://vercel.com/design/guidelines)), so a Title Case button in a dashboard can be a deliberate house style.
Title Case H1s are also standard human marketing practice, and one Hacker News commenter called the case tell "debatable" ([HN](https://news.ycombinator.com/item?id=50784175)).
The more telling mix is Title Case on mid-page H2s ("Why Choose Us," "How It Works") and buttons next to sentence-case body copy.
Strength: **moderate** for buttons and H2s, **weak** for a hero H1.
In 2026 the ALL-CAPS tracked label is the stronger case-related tell.

**Bold-colon lists, emoji bullets and bullets everywhere** form one of the best-supported groups because they come straight from chat-window formatting.
The **inline-header list**, a bolded lead-in followed by a colon ("**Fast:** Loads in milliseconds"), is one Wikipedia says AI uses "frequently." Wikipedia also lists "overuse of boldface" and emoji affixed "at the beginning of section titles or list entries" ([Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)).
Corey Haines's skill limits bold lead-ins on every bullet to reference tables, caps "parallel bullet openers" (Ensures… / Provides… / Enables…), and **bans "emoji as structure" in B2B copy** ([Corey Haines](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/references/ai-tells.md)).
Rih flags "bold-label bullets" whose label just restates the item ("Speed: Lightning-fast performance") and lines that open with ✅, 🚀, ✨ or 💡 ([Hatim Rih](https://hrih.si/articles/signs-of-ai-writing/)).
Finley's examples "🚀 Fast Performance," "✨ Smart Workflows" and "💡 Pro Tip" show the same pattern in UI, and SCALR notes emoji headings "often mask a vague heading" ([LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb); [SCALR](https://scalr.sg/blog/20-signs-a-website-was-made-by-ai/)).
French Wikipedia's list adds "bullet lists everywhere" and "repeated bold" ([Falia](https://falia.co/en/insights/web-design/spot-ai-built-website/)).
Wikipedia adds one fair caveat: editors who used heavy bold and list formatting before November 2022 are *less* likely to be using AI now, so some humans had this habit first ([Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)).
Strength: emoji-led headings and nav in B2B UI **moderate to strong**, bold-colon lists across every section **moderate**.

**Leaked Markdown** is the strongest text-level tell, because it is a mechanical artifact rather than a style.
Wikipedia names Markdown among "the most common signs of newly AI-generated text." Its examples are literal asterisks for bold, `#` headings, `---` dividers, `[url](text)` links, and triple backticks, which it calls the "most unambiguous of all." It also calls exposed ChatGPT citation markup such as `contentReference[oaicite:1]` "an unambiguous indicator" ([Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)).
Rih adds invisible characters (zero-width spaces, soft hyphens, BOMs) and chat leftovers like "[cite: 3]" or `utm_source=chatgpt.com` on links, which Falia also cites ([Hatim Rih](https://hrih.si/articles/signs-of-ai-writing/); [Falia](https://falia.co/en/insights/web-design/spot-ai-built-website/)).
The mechanism is a renderer mismatch.
Markdown from a model is shown in a surface that does not parse it, as widely reported for Cursor-to-Slack messages and for ChatGPT and Copilot copy-paste ([Cursor forum](https://forum.cursor.com/t/cloud-agent-slack-messages-show-literal-bold-instead-of-slack-mrkdwn-bold/167228); [Unmarkdown](https://unmarkdown.com/blog/why-do-asterisks-appear-when-i-paste-from-chatgpt)).
On websites, look in CMS-pasted blog posts, app-store listings, transactional emails and the output of the site's own AI-chat features.
No report ties leaked Markdown specifically to Lovable or Bolt page templates.
A related website analogue of a Wikipedia tell is **incorrect heading levels**, such as multiple H1s on one page ([Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)).
**Curly quotes are disputed.** Wikipedia lists curly quotes and apostrophes, with the caveat that word processors and phones produce them, while Rih explicitly lists them as *not* evidence ([Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing); [Hatim Rih](https://hrih.si/articles/signs-of-ai-writing/)).
Strength: leaked Markdown and citation tokens **strong** for AI-written text (near-proof for `oaicite`), curly quotes **weak**.

**Stock microcopy** is where text tells become functional tells.
The strongest are **semantic failures**: strings that describe something the product does not do, or say nothing.
Finley's **context leakage** examples include "Built with Hugo.
Written from Neovim." in a footer, "All files processed locally in your browser for privacy." on a file input that uploads nothing, "Real services, no mocks.", and a database field rendered as a label ("[Save 3 contacts as known people]").
The cause is the prompt or the stack bleeding into the UI ([LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb)).
His "performative copy" smell covers "Welcome back, Alex! ✨ Ready to unleash today's potential?", a hint that restates its own button, and **disabled buttons labeled with instructions** ("[Select items to import]").
He summed up the effect: "Every screen reads like an insecure startup landing page" ([LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb)).
The humbleteam skill uses **"Oops!
Something went wrong.
Please try again later."** as its failing error example.
It also fails a bare "Nothing here yet." empty state, a "Save changes" tooltip on a "Save changes" button, "Learn more" links that name no destination, and generic "Are you sure?" dialogs ([humbleteam/ux-writing](https://github.com/humbleteam/ux-writing)). avoid-ai-design lists "No projects yet," "Something went wrong" toasts, getting-started checklists, tip-of-the-day cards and AI-insights banners ([avoid-ai-design](https://github.com/funboy322/avoid-ai-design)). pixelslop scores **redundant heading pairs**, a heading whose words overlap the following paragraph by more than 40% ([pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md)). impeccable flags placeholder-only form labels and the generic "Get started" CTA ([impeccable](https://impeccable.style)).
Marketing strings are weaker.
Gulabi Mango describes the filled "Get started" beside an outlined "Learn more," a grayscale logo row under "Trusted by," and "500+ projects. 98% satisfaction. 24/7 support." ([Gulabi Mango](https://www.gulabimango.com/notes/every-ai-website-looks-the-same)).
Corey Haines bans "Join thousands of happy customers," "Say goodbye to X / Say hello to Y," "in just a few clicks," tidy closers like "Because your team deserves better.", exclamation stacks like "Ready to level up?!" and self-narration like "Here's why this matters." ([Corey Haines](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/references/ai-tells.md)).
Strength: context leakage and buttons whose labels or hints restate or misdescribe themselves **strong**.
"Oops" errors and bare empty states **moderate**.
"Get started" + "Learn more" and "No credit card required" **weak**, since humans have used them for a decade.

**Symmetry** is the last textual tell, and it is hard to see until you look for it.
Feature cards whose descriptions are all about the same length and share one grammatical frame ("Ensures…", "Provides…", "Enables…") suggest one generation pass writing every card against a single template.
Human copy runs uneven because real features differ.
Corey Haines caps "perfect balance" (same heading, two sentences, three bullets per section) and "uniform rhythm." He also flags **synonym cycling**, where one page calls the same thing a dashboard, interface, portal and hub ([Corey Haines](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/references/ai-tells.md)).
Gulabi Mango's version is "three features, three icons, three short sentences" ([Gulabi Mango](https://www.gulabimango.com/notes/every-ai-website-looks-the-same)).
Anthropic also flags **accenting a single word or phrase in a headline**, the gradient or serif-italic accent word ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).
Strength: **moderate** in a cluster.
Nobody has measured it.

### Micro-tell reference table

| Micro-tell | What it looks like | Why AI produces it | Evidence |
|---|---|---|---|
| Eyebrow above every heading | "HOW IT WORKS," "01 // OVERVIEW," tracked caps, often mono | Landing-page trope; gestures at "technical" polish | **Moderate–strong** when systematic (Anthropic, Finley, Krebs, impeccable, pixelslop, Haines) |
| "//" prefixes, "WORD — fragment," mono labels | "// SYSTEM STATUS," "FUNCTION — NOT FORM" | Same "tactical furniture" family | Moderate (Anthropic, Finley, Schipper) |
| Colored one-side stripe / "fingernail" card | Thick left or top accent border on every card | Borrowed from alert/callout components | **Moderate–strong** (Krebs, pixelslop, impeccable, get-design-done ban, SCALR, Kosta) |
| Fake status badges, pulsing dots | "ACTIVE," "VERIFIED," "LIVE" on static states | Training data full of simulated dashboards; RLHF rewards busy UI | **Moderate–strong** in product UI (Finley, impeccable, Falia, Schipper) |
| Status-chip soup / rainbow badges | Many chips per screen; a hue per status | Decoration over a semantic color system | Moderate (impeccable, get-design-done) |
| Pill badge above H1 | "✨ New," "Introducing," "Backed by YC" | Tailwind UI/SaaS hero template | Moderate (Krebs, impeccable, CodeMySpec, SCALR, Falia) |
| Decorative 01/02/03 numbering | Numbered features, values, FAQ with no order | Template habit; numbering looks structured | Moderate (Anthropic, Krebs, impeccable, Codex, Falia, Laith0003) |
| Icon tile above identical cards | Tinted rounded-square icon + heading + one line, ×3 | One component repeated to fill a grid | Moderate (get-design-done, pixelslop, impeccable, Krebs, SCALR) |
| Emoji as icons / bullets | "🚀 Fast Performance," emoji nav items | Zero-dependency icon shorthand; chat formatting | **Moderate–strong** in B2B (Krebs, Finley, Wikipedia, Haines, Rih) |
| Cards in cards | Bordered rounded boxes nested two-deep | Borders used in place of spacing and hierarchy | **Moderate–strong** (Finley, pixelslop, get-design-done, impeccable) |
| Stat banner / hero metric | "10k+ · 99.9% · 4.9★," gradient numbers | Default hero recipe | Moderate; severity 3 in pixelslop |
| Decorative sparklines | Tiny trend lines with no data | Simulated dashboards | Moderate (pixelslop, get-design-done) |
| Uniform motion | Every section fades up; every card scales on hover | One animation utility applied globally | Moderate (Anthropic, pixelslop, Laith0003, Kosta, Utsubo) |
| "→" on every CTA | "Get started →," "Learn more →" | Template chrome | Weak alone; moderate in cluster (Anthropic, avoid-ai-design, Falia) |
| Middot meta strings | "A · B · C" | Template chrome | Weak alone; moderate in cluster (Anthropic, avoid-ai-design, Falia, Schipper) |
| Fragment-stack headline | "Fast. Simple. Secure." | Rule-of-three rhythm; em-dash avoidance | Moderate (Codex, Haines, Rih, Finley, Schipper) |
| Lone period-ended headline | "Ship faster." | Human ad convention | **Not supported** as an AI tell |
| Title Case buttons and H2s | "Save Changes," "Why Choose Us" | Older chat-output habit | Moderate for buttons and H2s; weak for H1; fading |
| Bold-colon list items | "**Speed:** Lightning-fast performance" | Chat-window formatting | Moderate (Wikipedia, Haines, Rih) |
| Leaked Markdown / chat tokens | Literal `**`, `###`, `oaicite`, `utm_source=chatgpt.com` | Renderer mismatch; unedited paste | **Strong**; near-proof for citation tokens |
| Curly quotes | “ ” ’ | Model default, but also word processors | **Weak / disputed** |
| Context leakage | "All files processed locally…" with no upload | Prompt or stack bleeding into UI | **Strong** (Finley; Foundra) |
| Self-restating hints / instruction buttons | Tooltip repeats button; disabled "[Select items…]" | Each string generated without the screen in view | Strong-moderate (Finley, humbleteam, pixelslop) |
| "Oops! Something went wrong." / "No projects yet" | Cute, causeless errors; bare empty states | Happy-path design, stock strings | Moderate (humbleteam, avoid-ai-design) |
| Card-copy symmetry, synonym cycling | Equal-length descriptions; parallel openers | One pass writing all cards at once | Moderate, unmeasured (Haines, SCALR, Gulabi Mango) |

### What the sources did not support

Several cues people commonly suspect found **no documentary support**, and an honest checklist should say so rather than quietly include them.
The **lone period at the end of a headline** is the clearest case.
As shown above, it traces to VW's 1958 "Think Small" and Apple's house style, and it is used by mainstream human-written products.
Only *stacked* fragment headlines are a cited tell.
Nobody has measured how often v0, Lovable or Bolt end hero headlines with periods.
**⌘K shortcut chips and command palettes** were not named as tells anywhere, and get-design-done actually lists "floating command palettes" as a *legitimate* use of backdrop blur ([get-design-done](https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/anti-patterns.md)).
**Animated logo marquees** were not named.
The documented logo cue is fabricated proof ("logos of companies who are not customers"), not the scrolling strip ([21st.dev](https://21st.dev/blog/website-not-look-ai-generated)).
**Fake terminal windows with traffic-light dots** were not named.
**"Most Popular" middle-tier badges and checkmark pricing lists** were not named by any design-tell catalog.
One detection guide describes cookie-cutter three-tier pricing ("Starter $0 / Pro $29 / Enterprise Custom") with identical checkmark lists as part of a generated template, but none treats the checkmark or the badge itself as a signal ([77labs](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded)).
Codex Design explicitly does not cover checkmark lists, and the checkmark becomes notable only when it is a ✅ emoji rather than an icon.

The same is true of grid and dot background patterns, static gradient or "shine" borders, announcement bars, and "Beta"/"New" pills in navs. It also holds for the ellipsis character (…), stale "© 2024" footers (more likely an abandoned template or a hard-coded year), "Built with ❤️," "Simple, transparent pricing," "Loved by teams worldwide," and the literal "Frequently asked questions" heading.
The claim that every H2 gets a restating subhead is supported only indirectly, through pixelslop's redundancy check and the restating-hint examples.
These may well be common in AI output, but nobody has documented them as AI tells, and all of them appear on hand-built SaaS sites.
Treat them as folk heuristics at most.
