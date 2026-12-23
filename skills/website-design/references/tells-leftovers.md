Contents: Builder fingerprints are the closest thing to proof · Unfinished content exposes the template underneath · Broken flows and open databases are the costliest tells

## Builder fingerprints are the closest thing to proof

Most "AI tells" are matters of taste.
Platform artifacts are different: they are facts you can check in under a minute.
The default hosting subdomains of the big vibe-coding platforms (**`.lovable.app`, `.bolt.host`, `.replit.app`/`.repl.co`, `.base44.app`**) and corner badges reading "Edit with Lovable," "Made with Bolt" or "Built with v0" are named by every detection guide ([HustleToAI](https://www.hustletoai.com/blog/programming-7/how-to-tell-if-a-website-is-vibe-coded-120); [Slopdar](https://slopdar.com/guide/how-to-tell-if-a-website-is-ai-generated)).
Replit documents its optional "Made with Replit" badge in its own docs ([Replit Docs](https://docs.replit.com/hosting/add-a-made-with-replit-badge-to-your-app)).

View Source reveals a second layer.
Lovable-generated projects include a `gptengineer.js` module script in `index.html` with the comment **"IMPORTANT: DO NOT REMOVE THIS SCRIPT TAG OR THIS VERY COMMENT!"** (gpt-engineer was Lovable's earlier name).
Cleanup guides tell developers to strip `lovable-tagger` from devDependencies and the `componentTagger` plugin from `vite.config.ts`, which shows how often those remnants ship ([Delovable README](https://unpkg.com/delovable@0.1.1/README.md); [lovable-cleanup skill](https://claudeskills.info/skills/sickn33/agentic-awesome-skills/lovable-cleanup/)).
Security researchers at Escape.tech identified Lovable apps at scale using a `flock.js` script served from lovable.app, a comment marker and a `lovable.js` CDN reference ([Escape.tech](https://escape.tech/blog/methodology-how-we-discovered-vulnerabilities-apps-built-with-vibe-coding/)).
Generic source searches catch other builders through strings like "lovable," "bolt," "v0," "base44" or "replit," or scripts from `cdn.gpteng.co` ([Slopdar](https://slopdar.com/guide/how-to-tell-if-a-website-is-ai-generated); [77labs](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded)).
Commercial checkers also cite meta tags still reading "Lovable Project," a v0 generator meta tag and a Bolt deployment header, and they weight builder fingerprints at **40%** of their score ([SEO Juice](https://seojuice.com/tools/vibe-coded/)).

The third layer is in DevTools.
A Lovable or Bolt app typically calls Supabase directly from the browser, so the network tab and JS bundle show a **Supabase project URL plus an "anon" JWT**.
Other markers include a near-empty server response (a `<div id="root">` plus one hashed script) and build comments such as `<!-- Hero -->` and `<!-- Testimonials -->` left in the markup ([HustleToAI](https://www.hustletoai.com/blog/programming-7/how-to-tell-if-a-website-is-vibe-coded-120)).
These layers last for different lengths of time.
A custom domain and a paid badge removal erase the obvious tells in minutes.
Bundle-level artifacts (the Supabase client, shadcn component names, tagger remnants in source maps) tend to survive, which makes them the better test for a site that looks "clean."

## Unfinished content exposes the template underneath

The next strongest evidence is content the AI generated as a placeholder and nobody replaced.
Slopdar's simplest test is to search the page source for **"lorem," "[Your" and "as an AI."** Any hit means the site shipped without proofreading ([Slopdar](https://slopdar.com/guide/how-to-tell-if-a-website-is-ai-generated)).
Wikipedia's AI-cleanup editors list the same class of leftovers in prose: placeholder dates and URLs, stray Markdown formatting, and chatbot text hidden in HTML comments ([Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)).
Real examples are blunter than you would expect.
One satirical site shows **"NaN% customer satisfaction"** in its metrics bar, one startup's testimonial screenshots still name an earlier product, and another repeats a glitchy "Latest Additions" heading ([OhhWells](https://www.ohhwells.com/blog/vibe-coded-website)).
Component-library demo data leaks the same way.
"Acme Inc," "m@example.com" and KPI cards reading "+20.1% from last month" are shadcn-style example values that turn up unedited in shipped dashboards ([avoid-ai-design](https://github.com/funboy322/avoid-ai-design)).

Metadata is the second place templates show through, and you can check it without reading a line of code.
Look at the browser tab and at the link preview in a chat app.
A title still reading **"Vite + React + TS," "Create Next App" or "My App,"** the stock Vite or Next.js favicon, or no Open Graph image (so links unfurl as grey boxes) all mean nobody finished the job ([77labs](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded); [Slopdar](https://slopdar.com/guide/how-to-tell-if-a-website-is-ai-generated); [Utsubo](https://www.utsubo.com/blog/built-with-ai-trust-signals-2026)).
Lovable makes one cue structural.
Its docs say the title, description, favicon and social image are generated as one set and applied to every page unless overridden, so **every route sharing the same title and OG image** is a recognizable Lovable pattern ([Lovable docs](https://docs.lovable.dev/features/site-metadata)).
Alt text reading "image," or stock alt text like "diverse team" and "happy customer," is the same failure at the image level ([Utsubo](https://www.utsubo.com/blog/built-with-ai-trust-signals-2026); [pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md)).

The most consequential placeholder content is **fabricated social proof**, because it misleads visitors and not just critics.
Guides describe testimonials from generic people with stock avatars ("Sarah Jenkins, CEO at TechFlow"; "Sarah K., CEO"; "John Doe").
They also describe unbacked statistics like "10,000+ happy users," and near-perfect uptime claims on a domain registered last month ([77labs](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded); [HustleToAI](https://www.hustletoai.com/blog/programming-7/how-to-tell-if-a-website-is-vibe-coded-120); [Codex Design](https://codexdesign.io/guides/ai-ui-design-tells)).
Other examples are "Trusted by 10,000+ teams" above placeholder logos, logo rows of companies that are not customers, and footer links to Privacy, Terms and social profiles that go nowhere ([Codex Design](https://codexdesign.io/guides/ai-ui-design-tells); [21st.dev](https://21st.dev/blog/website-not-look-ai-generated); [77labs](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded)).
Slopdar adds an absence test.
Real projects have **"human surfaces"** such as named people, dated posts, a GitHub link, specific prices and a changelog.
A site with none of these and no Wayback Machine history deserves suspicion ([Slopdar](https://slopdar.com/guide/how-to-tell-if-a-website-is-ai-generated)).
Verifying claims beats any style test.
If the testimonial names, client logos and user counts cannot be traced to anything real, the AI filled a template with plausible fiction, whatever the design looks like.

**Made-up names repeat, because models pick the likeliest one.** For companies, the well-known case is **"Northwind,"** Microsoft's old sample database company; it and "Acme" are now read as signs of AI.
In one design system's blind test, stock sample names were cited in 30% of the "made with AI" answers for its own builds, because agents copied the names from its previews ([Altitude](https://github.com/richlaconte/altitude/issues/410); one project, judged by a model).
By December 2026 people joked that Northwind means Claude wrote it ([AGI Hunt](https://agihunt.info/en/p/1a25bd4409f9020508806843f0e); anecdotal).
"Meridian," "Halcyon," "Arclight" and "Fenwick & Co." turned up beside it in a homepage strip of invented employers, later removed as misleading ([LandIt](https://github.com/MustafaOguzhan/LandIt/pull/50)).
No study found has counted company names, so treat that list as examples.

People's names are better measured.
Claude Sonnet 4.5 named a software developer **"Marcus Chen" in 100 of 100 runs** ([Voss](https://www.seehuhn.de/blog/ai-names/)).
A 2026 paper found defaults by model family: Claude gives Elena Vasquez, Marcus Chen and Amara Okafor; Gemini gives Aris Thorne and Lena Petrova; GPT gives Elara Voss.
They change with each version, and newer Claude models use the old pair far less ([The Ghost Couple](https://arxiv.org/html/2606.02184)).
The same paper found these people in testimonials on live sites, including one from "Northwind Retail Group," and as the defaults in a Framer testimonial component.
Real people and companies have these names too, so a name alone proves nothing.

What to do depends on where the name appears:

- **Claims (testimonials, client logos, case studies, team pages):** never invent a name. Use a real one with permission, or leave the section out. Swapping in a less common fake name only hides the problem.
- **Sample data in demos, mockups and screenshots:** use the owner's real content where possible. Otherwise choose names that fit the trade and place, vary them, and label them as examples. Don't reuse one replacement everywhere, or it becomes the next stock name.
- **Check each invented name** with a web search. One app's placeholder, "Northbeam," was a real company, shown beside an invented quote ([Sincerely](https://github.com/Affivault/sincerely/pull/467)).
- **Sample emails and links** use `example.com`, `example.org` or `example.net`, which are reserved for this ([RFC 2606](https://www.rfc-editor.org/rfc/rfc2606)). `yourcompany.com` belongs to someone.
- **Developer docs and tests** may keep Acme, Contoso or Northwind, where readers expect them.

Imagery adds supporting evidence.
AI-generated visuals are described as "plastic": smooth, symmetrical 3D blobs with an unrealistic sheen.
Generated photos show **mangled text on signs, wrong finger counts and backgrounds that dissolve** ([Utsubo](https://www.utsubo.com/blog/built-with-ai-trust-signals-2026)), alongside the stock "diverse team looking at a laptop in a bright office" photo ([925 Studios](https://www.925studios.co/blog/ai-slop-web-design-guide)).
One catalog adds pastel 3D isometric illustrations with floating icons as template art ([get-design-done](https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/anti-patterns.md)).
Code-generated sites often have no photos at all.
Gradient blobs, glowing orbs and icon tiles fill the space instead, which is part of the visual signature described next.

## Broken flows and open databases are the costliest tells

Functional failures are a better tell than style because they take real engineering to fix, while copy can be rewritten in minutes.
Columbia's DAPLab studied 15+ apps built with Claude, Cline, Cursor, v0 and Replit.
It found that agents "prioritize runnable code over correctness" and add "just enough error handling to run end-to-end." In one app, a backend error was logged only to the developer console while the UI stayed stuck on **"Generating…"** forever.
In another, a placeholder API key made a "Generate AI Summary" button quietly return a hardcoded default ([Columbia DAPLab](https://daplab.cs.columbia.edu/general/2026/01/08/9-critical-failure-patterns-of-coding-agents.html)).
The same study recorded deeper logic slips: a calendar rendering its days in one vertical line, a "10% off orders over $40" discount applied per item rather than per cart, and admin and user roles mixed up ([Columbia DAPLab](https://daplab.cs.columbia.edu/general/2026/01/08/9-critical-failure-patterns-of-coding-agents.html)).

A visitor can surface the common failures in minutes.
Look for **buttons that do nothing**, spinners on a timer with no network request behind them, errors shown as raw browser alerts ("Something went wrong"), and one bad response blanking the whole page ([77labs](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded)).
Check whether **logins or saved items vanish on refresh** because they live only in localStorage, whether inner pages **404 when you reload them**, whether email fields accept "test@test," and whether double-clicking "Pay" creates duplicate charges ([77labs](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded)).
A polished homepage leading to sparse or unstyled inner pages is a structural clue ([77labs](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded)).
So is a contact form where a business clearly needs booking, deposits or checkout ([OhhWells](https://www.ohhwells.com/blog/vibe-coded-website)).
A small browser test of six vibe-coded apps found three that blocked empty submissions only by greying out the button with no message, and two that discarded work in progress on reload ([TestMu AI](https://www.testmuai.com/blog/vibe-coding-risks/)).
Accessibility gaps travel with these: no focus outlines, Tab navigation skipping buttons, clickable divs and missing ARIA labels ([77labs](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded); [prg.sh](https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website)).

Security cues matter most because they have repeatedly turned into breaches.
The recurring architecture is a client-heavy app talking straight to Supabase or Firebase with missing or wrong access rules.
Wiz, in research co-written with Lovable, lists four common weakness classes ([Wiz](https://www.wiz.io/blog/common-security-risks-in-vibe-coded-apps)): client-side-only authentication with the password inside downloaded JavaScript, third-party API keys hardcoded in client code, missing or overly permissive Supabase row-level security (RLS), and admin dashboards left public with no login.

The incidents follow this pattern.
Escape's passive scan of **5,600+ public vibe-coded apps** found **2,000+ vulnerabilities, 400+ exposed secrets and 175 instances of exposed personal data**, including medical records and IBANs ([Escape.tech](https://escape.tech/blog/methodology-how-we-discovered-vulnerabilities-apps-built-with-vibe-coding/)).
Veracode found models chose the insecure option in **45%** of security-relevant coding tasks, with no improvement in newer models ([Veracode via BusinessWire](https://www.businesswire.com/news/home/20250730694951/en)).
And **19.7%** of packages recommended across 576K LLM code samples did not exist ([arXiv 2406.10279](https://arxiv.org/html/2406.10279v3)).

From the outside, the warning signs are secret-looking keys (`sk-`, `service_role`, Stripe secret keys) in the JS bundle, the browser calling paid third-party APIs directly, paywalls or admin areas enforced only on screen while the content still downloads, checkout prices set in the browser, and no rate limiting on login or AI endpoints ([HustleToAI](https://www.hustletoai.com/blog/programming-7/how-to-tell-if-a-website-is-vibe-coded-120); [77labs](https://www.77labs.in/learn/how-to-tell-if-a-website-is-vibe-coded)).
Look only.
Probing a site you do not own for these flaws can be illegal.
SEO is a quieter technical tell.
Many AI-built apps are client-rendered Vite single-page apps, so crawlers that do not run JavaScript get an almost empty root div ([DEV: Bobbink](https://dev.to/jbobbink/why-lovabledev-sites-struggle-with-search-engine-and-llm-indexing-36kp)).
Fetching a page with `curl` and finding an empty shell plus an identical `<title>` on every route strongly suggests an untouched generator setup.
