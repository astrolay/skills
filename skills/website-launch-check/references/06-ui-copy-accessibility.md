Contents: 6. UI "AI slop", copy and accessibility · 6.1 Colour and effects · 6.2 Typography · 6.3 Layout and page structure · 6.4 Icons and images · 6.5 Motion · 6.6 Interaction and UX gaps · 6.7 Copy: words people flag as AI · 6.8 Copy: sentence patterns · 6.9 Copy: what the page says · 6.10 Accessibility · 6.11 Undo and "are you sure" before deleting · 6.12 Dead ends after errors · 6.13 Settings and account pages · 6.14 Small phone and click problems · 6.15 AI-generated images · 6.16 Accessibility overlays (one-line widgets that claim to fix accessibility) · 6.17 Captions, transcripts and video · 6.18 Navigation, search and other UX gaps

## 6. UI "AI slop", copy and accessibility

*Applies to everything people see or use.*

### 6.1 Colour and effects

- [ ] #588 **Purple/indigo default palette** — Buttons and accents default to indigo/violet, often as a purple-to-blue gradient on white or near-black. (~19)
- [ ] #589 **Gradient text on headlines** — The headline is filled with a colour gradient. (~5)
- [ ] #590 **Gradient blob or "aurora" glow behind the hero** — A soft coloured haze or blob fills the hero background. (~5)
- [ ] #591 **Glow on everything** — Neon glow on cards, buttons, text, gradient borders and hover states. (~6)
- [ ] #592 **Dark mode with neon colours** — A near-black page with many loud colours at equal volume, so nothing is emphasised. (~5)
- [ ] #593 **Glassmorphism everywhere** — Frosted-glass panels on every surface. (~6)
- [ ] #594 **Same rounded corners on everything, pill buttons** — One large radius on every element. (~10)
- [ ] #595 **Same soft drop shadow on every card** — Low-opacity grey shadows on floating cards everywhere. (~10)
- [ ] #596 **Coloured left-border stripe on cards** — Every card or panel gets a coloured left edge, so the emphasis cancels out. One designer called it the visual version of the AI em dash. (~4)
- [ ] #597 **Meaningless status dots** — Little coloured dots on things that have no status. (~2)
- [ ] #598 **Pill badge above the headline** — A small "New" or announcement pill sits over the hero title. (~4)
- [ ] #599 **Sparkles and "AI startup" decoration** — Sparkle icons, a glowing wordmark, a node-graph background, a typewriter prompt box, a fake code-editor window. (~2)
- [ ] #600 **The new "tasteful" default** — Newer models' replacement for purple is a cream background, a serif headline font and a forest-green button, now a tell of its own. (~2)
- [ ] #601 **Builder fingerprints left on** — "Edit with Lovable" badges, .lovable.app or .bolt.host addresses, "Lovable Project" left in page titles. (~2)

### 6.2 Typography

- [ ] #602 **Inter as the only font** — Also Roboto, Arial, Open Sans, Geist or system fonts, with no considered type choice. (~16)
- [ ] #603 **Space Grotesk as the "distinctive" fallback** — When told to avoid Inter, Claude tends to pick Space Grotesk every time instead. (~2) [Source](https://claude.com/blog/improving-frontend-design-through-skills)
- [ ] #604 **Timid type hierarchy** — Weights and sizes are too close together (400 vs 600, small jumps), so headings don't lead. (~3)
- [ ] #605 **Too many font sizes, no type scale** — Many irregular sizes on one page (one audited site went from 10.4px to 67.2px) and mixed typography. (~3)
- [ ] #606 **Title Case and ALL-CAPS labels** — Small all-caps section labels, and Title Case on every heading. (~3)
- [ ] #607 **Oversized headlines** — Display headlines wrap onto 5-6 lines, and hero sections are huge. (~2)

### 6.3 Layout and page structure

- [ ] #608 **Three identical feature cards** — Always three equal cards, each with an icon, a two-word title and one sentence. (~13)
- [ ] #609 **The centred hero formula** — Everything stacked and centred: big H1, a subhead that rewords it, one or two buttons of equal weight, a glow behind. (~7)
- [ ] #610 **Fixed section order** — Hero, logos, three features, testimonials, pricing, FAQ, CTA, footer, on every site. (~5)
- [ ] #611 **Cards inside cards** — Content is wrapped in cards several levels deep, so nothing reads as more important. (~2)
- [ ] #612 **Everything becomes a dashboard** — Even landing pages and portfolios come out looking like a SaaS dashboard: card grid, donut chart top right. (~2)
- [ ] #613 **Uniform everything** — The same padding, radius and card height everywhere flattens the hierarchy. (~3)
- [ ] #614 **No visual hierarchy, everything shown at once** — Too many styles, labels and decorations compete. Every panel and control is visible at the same time. (~5)
- [ ] #615 **Inconsistent spacing** — Spacing is "almost right but not quite", with mixed padding values and no scale. (~5)
- [ ] #616 **Near-misaligned edges** — Things are off by a few pixels, which reads as sloppy. (~2)
- [ ] #617 **Parts that don't belong together** — Mixed button styles, sections that don't match, no single brand system, so the page looks assembled from unrelated pieces. (~4)
- [ ] #618 **Untouched default kit** — stock shadcn/ui cards, Lucide icons at 16px and the default Tailwind setup, so it looks like every other AI-built site. (~3)
- [ ] #619 **No design tokens** — Colours, fonts and spacing aren't decided up front and saved, so every new screen drifts back to the defaults. (~4)
- [ ] #620 **Text overflowing its box** — Long words or labels spill out of buttons and cards. (~2)
- [ ] #621 **Broken on phones** — Missing viewport setting, full-screen-height heroes that don't fit, layouts that only work on desktop. (~4)
- [ ] #622 **Layout doesn't match what was asked** — Example: a calendar's days stacked in a column instead of a grid. (~2)

### 6.4 Icons and images

- [ ] #623 **Emoji as icons** — Rockets, sparkles, lightning bolts and party poppers used as feature icons, bullets or heading decoration. (~9)
- [ ] #624 **Generic thin-line icons that mean nothing** — A zap or shield icon on top of each card, unrelated to the feature. (~4)
- [ ] #625 **Generic illustrations and stock mockups** — Abstract shapes with "floating torsos", stock-style hero art, mock screenshots instead of the real product. (~3)
- [ ] #626 **Decoration nobody asked for** — Floating shapes, badges and full-width images that carry no information. (~3)
- [ ] #627 **Default or missing favicon** — The starter favicon is left in, or a leftover Vite favicon link returns "not found". (~3)

### 6.5 Motion

- [ ] #628 **Animation spam** — Every section fades up on scroll, and every card scales on hover, all with the same timing. (~5)
- [ ] #629 **Scroll hijacking and gimmicks** — Scrolling is taken over, effects follow the cursor, buttons move. (~2)
- [ ] #630 **Gimmick headlines** — Rotating words, typewriter text, animated stat counters. (~1)
- [ ] #631 **No motion or abrupt jumps** — The opposite failure: screens snap between states with no transition, or there is only "minimal animation". (~3)
- [ ] #632 **Hover-only functions** — Features that only appear on mouse hover are hidden from touch users. (~1)

### 6.6 Interaction and UX gaps

- [ ] #633 **Missing empty states** — Nothing designed for "no items yet", or a generic friendly illustration with two vague lines. (~4)
- [ ] #634 **Missing loading states** — A blank white screen while data loads, with no skeleton (grey placeholder shapes), so users think it's broken. (~3)
- [ ] #635 **Vague or swallowed errors** — "An error occurred" with no reason, or the error is hidden and the screen sticks on "Generating…". (~6)
- [ ] #636 **Buttons that do nothing, links to "#"** — Controls that look live but have nothing wired up. (~3)
- [ ] #637 **Menu links to missing pages** — Nav items lead to 404s, or show "Page Not Found" while telling search engines the page is fine. (~2)
- [ ] #638 **Forms with no feedback** — Submitting shows no success or error message, or fails silently because no backend is connected. (~3)
- [ ] #639 **Weak validation** — Errors only show after submitting the whole form, or empty input is accepted (a runway calculator gave a verdict with blank fields), or the button is just greyed out with no explanation. (~3)
- [ ] #640 **Lost work** — Reloading, navigating away or a session timeout wipes what the user typed. (~3)
- [ ] #641 **Back button and slow connections untested** — Backward navigation and weak networks aren't considered. (~2)
- [ ] #642 **Not tested with messy real content** — Very long names, 10,000-character inputs, duplicates, missing fields and mixed date formats break the layout or show up wrong. (~3)
- [ ] #643 **Screens out of sync** — Example: a reordered to-do list shows the wrong order elsewhere. (~1)
- [ ] #644 **Errors in the browser console on first load** — 5 of 6 tested live apps had them (missing favicon, failed requests). (~2)
- [ ] #645 **Instructions leak onto the page** — Notes meant for the developer, or odd descriptions of obvious UI, end up as visible text. (~2)
- [ ] #646 **Inconsistent or weak hover and pressed states** — Similar buttons react differently, or don't visibly react at all. (~3)
- [ ] #647 **Template onboarding** — Three steps, a big headline, progress dots. Users finish it and still email support. (~1)
- [ ] #648 **Pointless tooltips** — Tooltips on labels that already explain themselves. (~1)

### 6.7 Copy: words people flag as AI

- [ ] #649 **Marketing buzzwords** — "Empower", "Unlock", "Transform", "Leverage", "Enable", "Supercharge", "Unleash", "Revolutionize", "cutting-edge", "game-changing", "streamline", "harness". (~5)
- [ ] #650 **AI vocabulary in body text** — "delve", "tapestry", "testament", "pivotal", "underscore", "landscape", "vibrant", "showcase", "crucial", "intricate", "meticulous", "foster", "garner", "bolster", "robust", "realm", "multifaceted". (~6)
- [ ] #651 **Two-noun feature titles** — "Seamless Integration", "Scalable Solution". (~2)
- [ ] #652 **Stock filler phrases** — "That being said", "At its core", "plays a vital role", "stands as a testament", "underscores the importance of", "shed light on". (~3)
- [ ] #653 **Hedging filler** — "Generally speaking", "Arguably", "To some extent", "Tends to". (~1)
- [ ] #654 **Puffed-up promotional words** — "boasts", "nestled", "in the heart of", "rich", "groundbreaking", "renowned", "breathtaking views", "clean and modern". (~2)
- [ ] #655 **Heavy adverbs** — Counted as a content signal by one detector. (~1)
- [ ] #656 **Word lists are unreliable and can be unfair** — The "delve" backlash showed that formal English as taught in Nigeria and other countries gets wrongly flagged. Wikipedia says its list is not a ban, and TechCrunch says AI detectors are basically useless. (~3)

### 6.8 Copy: sentence patterns

- [ ] #657 **"It's not X, it's Y"** — Negative parallelism, including "not just X, but also Y". (~2)
- [ ] #658 **Rule of three in prose** — Lists and descriptions always come in threes. (~2)
- [ ] #659 **Three-beat fragment slogans** — "Save time. Work smarter. Scale faster.", "Build faster. Ship smarter.", "Concise. Direct. Powerful.". (~3)
- [ ] #660 **Em dash overuse, and the debate** — LLMs use more em dashes than casual writers, often with spaces around them. Some newer models were tuned to avoid them, so heavy commas are now the tell. People debate this because many good human writers use dashes. (~4)
- [ ] #661 **Inflated importance and vague authorities** — "a pivotal moment", "a broader movement", "experts argue". (~3)
- [ ] #662 **Trailing "-ing" clauses** — "…, highlighting its significance", "…, reflecting continued relevance". (~2)
- [ ] #663 **Compulsive summaries** — "Overall", "In conclusion", and restating the point at the end of every section. (~2)
- [ ] #664 **False ranges** — "From X to Y" where there is no real spectrum. (~1)
- [ ] #665 **Repetitive sentence rhythm, or synonym swapping** — The same sentence shapes repeated across a page, or awkward synonyms used to avoid repeating a word. (~2)
- [ ] #666 **Formatting overkill** — Heavy bold, "Term: definition" bullets, needless numbered lists, emoji in headers, curly quotes. (~2)
- [ ] #667 **Chatbot leftovers** — "Certainly!", "I hope this helps", "Would you like…", "As an AI language model", knowledge-cutoff lines pasted into the page. (~1)

### 6.9 Copy: what the page says

- [ ] #668 **Generic value propositions** — Copy "could belong to any company", and visitors can't tell what the product does or who it's for. (~7)
- [ ] #669 **Mad-lib headlines** — "The AI-powered [X] for modern [Y]" names a category, not an outcome. (~3)
- [ ] #670 **Subhead repeats the headline** — The second line rewords the first in softer words and adds nothing. (~1)
- [ ] #671 **Throat-clearing intros** — "Welcome to our platform" and generic mission statements. (~1)
- [ ] #672 **Placeholder text shipped** — "Lorem ipsum", "Company Name Here", "[Your Name]", unrewritten hero copy. (~4)
- [ ] #673 **Fake testimonials** — "John Doe", "Jane Smith" or "Sarah J." with stock avatars, or the names models repeat: "Marcus Chen", "Elena Vasquez", "Sarah Chen". (~3)
- [ ] #674 **Fake brand names and logo walls** — "Acme Inc.", "Northwind", "TechCorp", and scrolling rows of customer logos that aren't real. (~4)
- [ ] #675 **Round-number fake stats** — "10,000+ users" with animated counters. (~2)
- [ ] #676 **Over-upbeat microcopy, no brand voice** — Exclamation-heavy buttons and success messages, and polite but empty error text. (~2)
- [ ] #677 **Too wordy** — Paragraphs where a sentence would do, and labels that repeat what's obvious. (~1)
- [ ] #678 **Stale copyright year** — template footers show last year. (~2)

### 6.10 Accessibility

- [ ] #679 **Low colour contrast** — Light grey text, pastel accents, text on gradients, placeholder and disabled text below the 4.5:1 minimum. (~8)
- [ ] #680 **Missing or junk alt text** — Images have no text description for screen readers. (~4)
- [ ] #681 **Placeholder used as the only label** — Form fields have no real label. The grey hint vanishes when you type, and scanners still pass it. (~6)
- [ ] #682 **Clickable divs instead of real buttons and links ("div soup")** — Plain boxes with click code that keyboards and screen readers can't recognise. (~3)
- [ ] #683 **Icon-only buttons and links with no name** — A screen reader just says "button" or "link". (~5)
- [ ] #684 **No keyboard support** — Controls can't be reached with Tab, and Enter/Space do nothing. (~4)
- [ ] #685 **No visible focus** — Keyboard users can't see where they are. (~2)
- [ ] #686 **Broken skip links** — "Skip to content" links present on 12 of 15 AI-built sites, and none actually moved focus. (~1)
- [ ] #687 **Modals and drawers that trap or leak** — No dialog role, focus not kept inside, Escape doesn't close, focus not returned afterwards. (~3) [Source](https://blog.master.dev/ai-generated-ui-is-inaccessible-by-default/)
- [ ] #688 **Menus, toggles and dropdowns don't announce state** — "Open/closed" isn't announced, and custom dropdowns lack list semantics. (~2)
- [ ] #689 **ARIA misuse** — LLMs struggle most with ARIA labels, and few-shot prompting even added new ARIA errors. Across the web, pages using ARIA average about twice the errors. (~2)
- [ ] #690 **No landmarks** — Content sits outside labelled regions (no nav or main), so screen reader users can't jump around. (~3)
- [ ] #691 **Headings out of order or fake** — H1 jumps to H4, several H1s, or titles that are styled divs rather than real headings. (~5)
- [ ] #692 **Missing page language** — No lang setting, so screen readers may mispronounce everything. (~2)
- [ ] #693 **No reduced-motion option** — Sliding and zooming animations ignore the system setting that asks for less motion. (~2)
- [ ] #694 **Small touch targets** — Tap areas smaller than 24x24 px. (~2)
- [ ] #695 **Tiny text** — Text at 10px or smaller, and body copy around 12-13px. (~2)
- [ ] #696 **Meaning shown only visually** — Example: sale price vs original price shown only by styling, so screen reader users can't tell which is the discount. (~1)
- [ ] #697 **Decorative icons read aloud** — Checkmark SVGs and icons aren't hidden from screen readers. (~2)
- [ ] #698 **Auto-reloading pages** — A meta refresh reloads the page on its own. (~1)
- [ ] #699 **No autofill or "required" hints on forms** — None of 5 generators added autocomplete. (~1)
- [ ] #700 **Scanners pass, real people fail** — Automated checks miss runtime problems: focus escaping a modal, menus a screen reader can't reach on a site that scored "perfect", issues that only appear when menus open or forms submit. (~4)
- [ ] #701 **Asking for "accessible" isn't enough** — Tools told to meet WCAG AA still failed level A. Accessibility "skills" help but don't remove all problems and can break functions. (~4)
- [ ] #702 **False confidence** — 81% of surveyed developers believed their AI code met accessibility standards. (~2)
- [ ] #703 **Legal risk** — ADA (US), the European Accessibility Act (fines up to €1M in Spain, 5% of turnover in Italy, criminal liability in Ireland) and the UK Equality Act. 46% of surveyed AI-using organisations had received a complaint, demand letter or lawsuit. (~3)

### 6.11 Undo and "are you sure" before deleting

- [ ] #704 **Delete happens on the first click** — no "are you sure?" step and no way back, so one slip loses work. Guides say: ask first or offer undo, and keep the delete button away from the main buttons. Even an AI company's own app was asked to add this. (~3)
- [ ] #705 **The only "undo" is asking the AI again** — vibe-coded apps copy chat patterns, so when the AI output goes wrong, the user's only option is to send another message, which can widen the damage instead of reversing it. (~2)
- [ ] #706 **No trash and no "restore within 30 days"** — deleted items vanish at once (a "hard delete"). A short undo window or a trash folder is the usual fix. After an AI agent wiped a customer's database, the host Railway made all deletes wait 48 hours first. (~3)
- [ ] #707 **Sends that can't be taken back** — an email or newsletter has "no undo button" once sent. Mature tools run many checks first (Buttondown runs 15, including one that blocks sending the same email twice). A vibe-coded copy of the app doesn't. (~1)

### 6.12 Dead ends after errors

- [ ] #708 **Error screen with no way forward** — the app says something failed but gives no next step, no link back and no saved input. A vague "client-side exception" message cost one company its first customers. (~3)
- [ ] #709 **"Retry" that starts over instead of resuming** — pressing Retry adds a second copy of the work and ignores what was already done, so users get duplicates. (~1)

### 6.13 Settings and account pages

- [ ] #710 **Fake "delete account" buttons** — typical results: a settings screen with only "Sign out", a delete button that just signs you out, or one that opens a support email. Apple rejects these apps. (~2) [Source](https://ptkd.com/journal/app-store-rejection-5-1-1-v-account-deletion-ai-apps)
- [ ] #711 **"Deleted" accounts that can still log in** — the app marks its own records as deleted, but the login record (in Supabase, `auth.users`) and uploaded files stay. The person can still sign in, and their files remain. (~1) [Source](https://axonbuild.com/blog/gdpr-delete-requests-small-saas/)
- [ ] #712 **Hiding is not erasing** — a "deleted" flag hides data but keeps all of it, and copies stay at Stripe, analytics, email tools and in backups. Privacy law asks for real deletion, usually within a month. (~3) [Source](https://axonbuild.com/blog/gdpr-delete-requests-small-saas/)
- [ ] #713 **No "change email" or "change password" while signed in** — only "forgot password" exists, and that reset path is often never tested. (~2)
- [ ] #714 **Email settings are all or nothing** — users can only get every email or none. Unsubscribe links are missing or lead to a "page not found". (~3)
- [ ] #715 **Too many notifications** — 2 to 5 pushes a week already make many people turn notifications off, and some delete the app. (~2)

### 6.14 Small phone and click problems

- [ ] #716 **Zoom blocked on phones** — the page tells phones not to allow pinch-zoom, which hurts people with poor eyesight. 18% of 85 AI-built sites did this. (~1)
- [ ] #717 **Looks clickable, does nothing** — 18% of the same sites had elements styled like buttons or links with nothing behind them ("dead clicks"). (~1)

### 6.15 AI-generated images

- [ ] #718 **Visible AI mistakes** — extra fingers, warped feet, garbled letters on signs and packaging, odd shadows, plastic-smooth skin. Text errors look careless because they are easy to catch. Brands from J.Crew to REI were mocked for them. (~3)
- [ ] #719 **Images that promise what the product isn't** — AI food or product pictures show things the real item lacks. A Japanese food truck apologized after its AI sign suggested cheese the dish didn't have. Mango's AI models were called "false advertising". (~3)
- [ ] #720 **Fake people on the team page** — AI faces shown as staff. Journalists keep exposing them, and then nothing on the site is believed. (~3)
- [ ] #721 **Trust drops once visitors suspect AI** — unlabeled AI images can pass unnoticed, but people who suspect AI rate the site lower, and most want AI images disclosed. (~3)
- [ ] #722 **Broken placeholder images** — AI code uses old "random photo" links (source.unsplash.com stopped working in mid-2024) or made-up image addresses. Live sites then show broken-image icons or photos that don't match the text. (~2)
- [ ] #723 **Nobody checks who is shown, or the small details** — AI doesn't make inclusive or realistic pictures on its own. NN/g says to check who is shown and in what role, plus hands, text, screens, reflections and backgrounds, before publishing. (~1)
- [ ] #724 **Even stock photos are now AI** — designers find AI images in stock-photo searches with the AI filter on, and see uncanny, unfinished edges when editing them. (~1)

### 6.16 Accessibility overlays (one-line widgets that claim to fix accessibility)

- [ ] #725 **Overlay widgets don't fix the page** — they add a toolbar, but they can't add missing labels or fix heading order or keyboard traps, and they can clash with the screen readers disabled people already use.
  In 2025 the FTC (the US consumer regulator) made accessiBe pay $1 million for claiming its AI widget could make any site compliant.
  (~3)
- [ ] #726 **Overlays don't stop lawsuits** — about 456 suits in the first half of 2025 (22.6%), and over 1,400 in the whole year, were against sites that already had a widget. (~4)
- [ ] #727 **Sold as one-click "AI accessibility" in builder app stores** — site-builder marketplaces list AI widgets with AI alt text and a toolbar, and vendors market them as "AI-powered". Even rivals admit AI builders fix the visible things but can't prove compliance. (~3)
- [ ] #728 **Paid reviews posing as independent advice** — the FTC found accessiBe paid for "independent" reviews and articles (one review cost $1,900), so much of what buyers read about overlays is advertising. (~2)

### 6.17 Captions, transcripts and video

- [ ] #729 **Videos with speech but no captions** — deaf visitors, and anyone with the sound off, miss what is said. Lighthouse flags any video without a captions track. (~2)
- [ ] #730 **Machine captions published unchecked** — automatic captions get names, terms and meaning wrong. Too many errors and deaf viewers lose the gist, so a person needs to correct them. (~3)
- [ ] #731 **No transcript** — talks, demos and podcasts have no text version for people who can neither hear nor see them well. (~1)
- [ ] #732 **Autoplay with sound, or moving video with no pause** — WCAG (the accessibility rules) asks for a way to pause moving content and to stop sound that starts by itself. (~4)
- [ ] #733 **Pause button that isn't a real button** — the control itself must work by keyboard and say what it is to screen readers. (~1)

### 6.18 Navigation, search and other UX gaps

- [ ] #734 **Search hidden behind an icon, or missing** — content-heavy sites with only a magnifying-glass icon, or no search at all, make people hunt. On desktop, show an open search box. (~2)
- [ ] #735 **Infinite scroll with a footer you can never reach** — contact, legal and other footer links keep moving away as more loads. A "Load more" button fixes it. (~2)
- [ ] #736 **Single-key shortcuts that fire by accident** — shortcuts on plain letters get set off by voice control and clash with screen-reader keys. WCAG requires a way to turn them off or change them. (~1)
- [ ] #737 **Intro tours that can't be skipped or keep coming back** — NN/g found swipe-through intro tutorials gave no benefit in a 70-person test. Apple says a skipped tour shouldn't show again. (~2) [Source](https://www.nngroup.com/articles/mobile-app-onboarding/)
