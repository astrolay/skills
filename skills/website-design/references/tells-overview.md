# Unfinished defaults expose AI-built apps and sites

The most reliable signs that an app or website was made with AI are **leftover defaults that nobody changed**, not any particular color or word, and the rule holds on phones as well as on the web.
On the web the strongest are builder artifacts: a `*.lovable.app`, `*.bolt.host`, `*.replit.app` or `*.base44.app` address, an "Edit with Lovable" or "Made with Bolt" badge, a `gptengineer.js` script in the page source, a "Create Next App" or "Vite + React + TS" tab title, and "lorem ipsum" or "[Your Company]" still in the markup.
On mobile, where Rork, Bolt, Replit, Vibecode and coding agents mostly emit Expo and React Native, the equivalents are Expo's own starter strings, which can be checked against Expo's source: a **"Welcome!" screen with a waving hand and "Home" / "Explore" tabs**, "Open up App.tsx to start working on your app!", a 404 screen reading "This screen does not exist.", an app named "HelloWorld", the blue `#208AEF` default splash, and a **`com.anonymous.*` bundle ID** ([Expo templates](https://github.com/expo/expo/tree/sdk-53/templates/expo-template-default); [Expo CLI source](https://github.com/expo/expo/blob/main/packages/@expo/cli/src/utils/getOrPromptApplicationId.ts)).
Next come functional gaps that are slow to fix: dead buttons, endless spinners, logins lost on refresh, keyboards covering inputs, and Supabase or Firebase tables open to anyone.
Below those sits a fine-grained layer of roughly two dozen **micro-tells** that 2026 design catalogs (including Anthropic's own instructions to its model) now name.
They include a tracked-out ALL-CAPS "eyebrow" above every heading, colored left or top stripes on cards, "ACTIVE"/"VERIFIED" badges with pulsing dots on things that never change, "01 / 02 / 03" numbering on content that is not a sequence, icons in tinted rounded squares above identical cards, emoji-prefixed headings, **bold-colon** bullet lists, "→" welded onto every button, "A · B · C" middot strings, stacked fragment headlines like "Fast.
Simple.
Secure.", leaked `**Markdown**`, and microcopy such as "Oops!
Something went wrong." All of these share one mechanism: models fill vague prompts with the statistical median of the templates they were trained on.
Almost every micro-tell is also a pre-AI human convention, so **evidence comes from density, not from any single cue**.
Even a deterministic DOM audit of about 1,590 sites carried an estimated **5–10% false-positive rate** ([Adrian Krebs](https://adriankrebs.ch/blog/design-slop/)).
A single period at the end of a headline is an old human ad convention (VW, Apple), not a documented AI tell.
On the stores, neither Apple nor Google bans AI-built apps.
The answer to all of this is not to avoid AI.
Senior designers, engineers and product leads use the same tools but **constrain and finish the output**.
They write a brief and design tokens before any code (perceptual OKLCH palettes with tinted neutrals and one accent, a strict type scale, concentric radii, motion under 300ms).
They design every empty, error and loading state, make submits idempotent, enable row-level security on every table, keep secrets on the server, and ship small reviewed diffs with tests.
They meet WCAG 2.2 AA and Core Web Vitals at the 75th percentile.
On mobile they add their own bundle ID, a real icon, 44pt targets, safe areas and native features that clear Apple's 4.2.

## No single cue is proof, and the tells keep moving

This caveat applies with extra force to micro-tells, because **nearly every one is a pre-LLM human convention**.
Eyebrows come from newspaper kickers and Stripe-era SaaS pages.
Numbered steps, icon-tile features, stat rows and arrow CTAs are decades-old marketing.
Left-border callouts come from Bootstrap and docs sites, hover lift from every card library, and period-ended headlines from VW and Apple.
Every source on the topic, including the authors of the tell lists, warns against treating one cue as a verdict. pixelslop's rule is that dark mode, cards, centered layouts, generic fonts and hero sections are fine alone, and signal something only "when combined or executed generically." Its question is whether a human made a choice or the tool fell back to a default ([pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md)).
Krebs says plainly that "AI generation itself is not bad," and his own estimate puts false positives at 5–10% even for deterministic pattern checks ([Adrian Krebs](https://adriankrebs.ch/blog/design-slop/)).
Hacker News commenters pointed out that Bootstrap, Material, shadcn and Framer templates produced the same sameness without any LLM ([HN](https://news.ycombinator.com/item?id=45622944)).
The UW/MSR researchers likewise note that Bootstrap and Tailwind homogenized the web before AI ([arXiv 2603.13036](https://arxiv.org/html/2603.13036v1)).
The Hacker News thread on Finley's gist turned into an argument over whether the gist itself was AI-written, with one commenter finding no tells and another citing its numbered headings ([HN](https://news.ycombinator.com/item?id=50784175)).
That argument shows how unreliable single-cue judgments are.
The reverse error is just as real: a carefully refined AI-built site can score low on every test ([Slopdar](https://slopdar.com/guide/how-to-tell-if-a-website-is-ai-generated)).

The mobile caveat is sharper still, because the AI builders and a large share of professional teams ship the same stack.
Expo, React Native, Ionicons, Lucide, Supabase, Firebase and RevenueCat are signs of a modern toolchain, not of AI.
Even the strong Expo leftovers prove only that nobody replaced a starter, which human beginners also fail to do.
Attribution errors are already on record.
The Tea app breach of July 2025 was widely blamed on vibe coding, but Tea denied AI involvement and the cause was an unauthenticated Firebase bucket, a misconfiguration as old as Firebase ([SANS ISC](https://isc.sans.edu/diary.html?date=2025-07-30); [Simon Willison](https://simonwillison.net/2025/Jul/26/official-statement-from-tea/)).
The 71% secret-leak rate across iOS apps predates the vibe-coding boom ([Malwarebytes](https://www.malwarebytes.com/pt/blog/news/2025/03/research-on-ios-apps-shows-widespread-exposure-of-secrets)).
Apple's own reviewers struggle to explain 4.3 "spam" rejections to developers who bought no templates at all ([Apple Developer Forums](https://developer.apple.com/forums/thread/810743)).
And r/iosapps' "Vibe Coded" flair is a disclosure rule, so even the community most alert to AI-built apps relies on honesty rather than detection ([Digital Trends](https://www.digitaltrends.com/phones/vibecoded-apps-are-flooding-apples-app-store-and-users-are-getting-sick-of-them/)).

Automated text detection does worse than site checks.
A University of Florida study accepted at IEEE S&P 2026 found five commercial AI-text detectors with **false-positive rates from 0.05% to 68.6%** and false-negative rates up to 99.6% ([UF News](https://news.ufl.edu/2026/05/traynor-ai-detector-study/)).
Detectors have also been reported to flag essays by non-native English writers as AI up to 61% of the time ([Programming Insider](https://programminginsider.com/ai-content-detectors-are-wrong-more-often-than-you-think-heres-the-data/)).
Wikipedia's guide cites a 2025 study finding humans no better than chance at spotting LLM text, and it calls its own list descriptive rather than a rulebook ([Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)).
Scale weakens copy tells further.
Ahrefs found that **74.2% of 900,000 new pages** contained some AI content, but only 2.5% were "pure AI" ([Ahrefs](https://ahrefs.com/blog/what-percentage-of-new-content-is-ai-generated)).

The tells also move, and the micro-tells move fastest.
The "post-purple" look exists because vendors trained models away from the first one.
Anthropic's skill now explicitly steers Claude away from eyebrows, middots, arrows, 01/02/03 numbering, single-word accents and Title Case.
Sites built after that guidance will show fewer of those tells, and the over-correction becomes a new fingerprint of its own, as the cream-and-serif "tasteful AI" look shows ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md); [LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb)).
A Hacker News commenter describes the same cycle: early tells were added to avoid-lists and then absorbed through training, pushing output toward muted orange and no gradients ([HN](https://news.ycombinator.com/item?id=50784175)).
The em-dash purge already shows this at the punctuation level, pushing copy toward period-heavy fragments ([Hatim Rih](https://hrih.si/articles/signs-of-ai-writing/)).
Several gaps remain.
No peer-reviewed study measures how often any visual, verbal or micro-typographic tell appears in AI output compared with human output.
No study tests whether visitors can tell AI-built sites apart.
Template-based builders such as Wix's AI builder, Durable and Framer AI likely leave different fingerprints that nobody has documented.
On mobile, no source documents Rork-, a0.dev-, Vibecode- or FlutterFlow-specific defaults, no study counts `com.anonymous` IDs on the stores, and no published scan targets AI-built store apps' security or crash rates.
