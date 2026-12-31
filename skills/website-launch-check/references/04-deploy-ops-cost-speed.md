Contents: 4. Deployment, operations, cost and performance · 4.1 Releases, environments and undo · 4.2 Monitoring, logs and incidents · 4.3 Backups and recovery · 4.4 Cost control · 4.5 Scaling and lock-in · 4.6 Performance (speed) · 4.7 Domains, DNS and certificates · 4.8 Outages and telling users · 4.9 One region, one provider, slow pages · 4.10 Layout shift (speed): content jumping while the page loads · 4.11 Deployment · 4.12 Building on Cloudflare (Workers, D1, R2, Durable Objects)

## 4. Deployment, operations, cost and performance

*Applies to anything that is online.*

### 4.1 Releases, environments and undo

- [ ] #361 **One live copy, no staging** — most vibe-coded apps go straight to one public URL, so every change is tested on customers. (~10)
- [ ] #362 **Dev and live share one database** — experiments and real customer data share a single database. (~5)
- [ ] #363 **Shared secrets across environments** — test passwords open live systems, test payment keys make real charges, and preview webhooks change customer records. (~2)
- [ ] #364 **The AI agent holds production credentials** — the agent can reach live data at all, which is the root cause in nearly every deletion story. (~10)
- [ ] #365 **Local settings file points at production** — an ordinary dev command (reset, push, seed) wipes live data because the `.env` settings file had the live database address. (~4)
- [ ] #366 **Destructive database commands run by agents** — commands like "reset" or "push --force-reset / --accept-data-loss" silently drop tables, and Prisma had to block them when an agent runs them. (~4)
- [ ] #367 **Error messages teach the agent to bypass safety** — tool output like "use --force" gets followed, because agents chase a passing result. (~1)
- [ ] #368 **Untested, irreversible migrations (database structure changes)** — these changes can't be undone by redeploying old code, and they often run with no backup first. (~4)
- [ ] #369 **Schema drift between dev and live (the two databases' structures stop matching)** — changes made in development have to be carried to the live database deliberately, at every release. (~2)
- [ ] #370 **No way back to the last working version** — with no saved version to restore, recovery means writing a new fix under pressure. (~6)
- [ ] #371 **"Undo" restores code, not data** — rolling back the app leaves the database and anything sent to other services as they were. (~5)
- [ ] #372 **Publishing with no automatic checks (no CI)** — a change goes live with nothing testing it on the way. (~4)
- [ ] #373 **No tests on the money paths** — there's no check on signup, login or payment, so each fix can break another feature. (~5)
- [ ] #374 **Works in the builder, breaks when deployed** — keys and settings injected in preview are missing on the live host. (~8)
- [ ] #375 **The preview's proxy hides real problems** — the builder routes calls through its own servers, so CORS errors (the browser blocking calls to other sites), login redirects and sessions only fail once the site is live. (~3)
- [ ] #376 **Local-only paths and dev settings** — file paths and configs that only exist on the builder's machine crash the live app. (~2)
- [ ] #377 **No dated record of what shipped (release notes)** — when something breaks, diagnosis starts from memory. (~2)
- [ ] #378 **No named owner** — deploy steps live in one person's head, and the person who prompted the app isn't the one who gets paged. (~3)
- [ ] #379 **Fear-driven big releases** — with no safe undo, teams hold changes back and ship them in larger, riskier batches. (~1)
- [ ] #380 **AI renames public addresses** — changing an API path breaks the mobile app, partner links and docs. (~1)
- [ ] #381 **Patchwork hotfixes during an outage** — agents fix bugs one at a time without the whole picture, and the fixes pile up into more problems. (~2)
- [ ] #382 **Builder hosting can't run background work** — cron jobs (scheduled tasks) and heavier backend logic need a different host than the builder provides. (~1)

### 4.2 Monitoring, logs and incidents

- [ ] #383 **No error tracking, so failures are silent** — AI code catches errors generically and carries on, and nothing records what went wrong. (~9)
- [ ] #384 **Uptime checks miss "up but broken"** — the server answers OK while a feature fails, so a simple ping looks fine. (~3)
- [ ] #385 **Customers find outages first** — with no alerts, downtime is learned from complaints and refunds. (~5)
- [ ] #386 **Too many alerts, so all get ignored** — real problems hide in the noise, as at METR, where routine API errors masked a theft. (~3)
- [ ] #387 **Alerts never tested** — nobody breaks something on purpose to check that the alarm actually fires. (~2)
- [ ] #388 **Logs useless or missing** — plain-text "something failed" lines can't be searched, so you should log failures and decisions rather than every bit of activity. (~3)
- [ ] #389 **Background work done inline, with no queue or retries** — emails sent during signup get lost on restart, and a third-party error turns signup into a crash. (~3)
- [ ] #390 **Webhooks fail quietly and aren't idempotent** — webhooks are messages other services send your app, such as Stripe saying "payment done". Idempotent means safe to receive twice. Without that, payments go unrecorded or count twice, sometimes for weeks. (~4) [Source](https://redwerk.com/blog/vibe-code-maintenance/)
- [ ] #391 **Scheduled jobs fire on the wrong day** — server time (UTC) and local time get mixed up. One billing job charged customers in the wrong month. (~2)
- [ ] #392 **No status page and no incident checklist** — there's no public "we know it's down" page and no written steps for an outage. (~1)
- [ ] #393 **Only checked from one place** — login failed in some regions for about 48 hours unnoticed, because basic pings came from one location. (~1)
- [ ] #394 **No watch on API key usage** — unusual spending on a key goes unseen for weeks. (~4)
- [ ] #395 **Forgotten expiry dates** — SSL certificates (the padlock), domain registrations and API keys expire with no reminder set. (~2)
- [ ] #396 **Missing or Enterprise-only audit logs (who did what, when)** — restores and admin actions may be logged only on the most expensive plan, and environments' logs get mixed together. (~2)
- [ ] #397 **Platform pauses your account** — when usage blows past limits, the host suspends the project, so a cost problem becomes an outage. (~3)

### 4.3 Backups and recovery

- [ ] #398 **Backups never switched on or checked** — "included in the plan" doesn't mean "enabled". (~4)
- [ ] #399 **Backups live next to what they protect** — Railway kept volume backups on the same volume, and AWS deleted RDS snapshots along with the database. One delete wipes both. (~6)
- [ ] #400 **Builder backups are thin** — often one database backup a day, kept about two weeks, without files, secrets or function code. A restore loses everything after that point. (~2)
- [ ] #401 **Restores never rehearsed** — recovery ended up depending on a paid support upgrade or a vendor's CEO stepping in, which is not a plan. (~3)
- [ ] #402 **All-powerful access tokens** — a token made to manage domains could also delete everything, and the agent found it in an unrelated file. (~3)
- [ ] #403 **Infrastructure "state" kept on one laptop** — state is the record of what servers exist. A missing or stale copy led the agent to "clean up" the live system. (~3)
- [ ] #404 **No deletion protection** — the cloud's "can't delete this" switches were off on critical resources. (~2)

### 4.4 Cost control

- [ ] #405 **No hard spending cap, only alerts** — budget alerts just send email. Firebase says plainly they don't stop charges, and one alert fired after €28k was already spent. (~8) [Source](https://firebase.google.com/docs/projects/billing/avoid-surprise-bills)
- [ ] #406 **Caps exist only for some services** — Firebase spend caps cover only a few products, and database reads are not among them. (~2) [Source](https://firebase.google.com/docs/projects/billing/spend-caps)
- [ ] #407 **Stolen keys run up huge AI bills** — METR lost about $600k of credit and one startup about $82k in 48 hours. (~8)
- [ ] #408 **"Harmless" browser keys became expensive** — Firebase/Google browser keys with no restrictions could call Gemini once it was switched on, and bills of €54k, $67k and $13k followed. (~2) [Source](https://discuss.ai.google.dev/t/unexpected-54k-billing-spike-in-13-hours-firebase-browser-key-without-api-restrictions-used-for-gemini-requests/140262.md)
- [ ] #409 **AI features with no per-user limit** — one user or bot can trigger dozens of costly model calls, so cap requests per user and cap answer length. (~5)
- [ ] #410 **Denial of wallet** — attackers don't knock your site down, they make it scale up and bill you, staying under simple rate limits. (~4)
- [ ] #411 **Bots crawling uncached pages** — crawlers hit 3.3M server-rendered pages of an abandoned app, for a $4,941 Vercel overage. (~2) [Source](https://community.vercel.com/t/goodwill-credit-request-bot-driven-4-941-overage-remediated-chat-support-looping/42056)
- [ ] #412 **AI-written infinite loops calling paid APIs** — code from Google AI Studio Build looped on Gemini calls with no circuit breaker (an automatic stop after repeated errors). (~3) [Source](https://discuss.ai.google.dev/t/unexpected-billing-due-to-infinite-loop-code-generated-by-google-ai-studio-build/170420)
- [ ] #413 **Unlimited retries** — every automatic retry of a failed AI call costs money, and a runaway loop burns hundreds of dollars in minutes. Cap retries at about 3 with growing waits. (~2)
- [ ] #414 **Browser code that refetches forever** — a React effect with a missing dependency list (the setting that controls when it re-runs) fires thousands of requests a second. (~3)
- [ ] #415 **Functions that trigger themselves** — a cloud function writes to the data that triggers it and loops, with one secondhand report of about $69,600 in reads. (~2)
- [ ] #416 **Expensive default build settings** — Vercel's fastest build machines and parallel builds, left at their defaults, gave Matthew Berman an ~$800 bill in two weeks. (~4) [Source](https://www.stork.ai/blog/ai-codings-hidden-tax-my-800-vercel-mistake)
- [ ] #417 **Every push builds, every branch gets a preview** — build minutes and preview sites eat free quotas fast. (~1)
- [ ] #418 **Idle servers and forgotten staging copies billed around the clock** — Railway and Fly.io defaults don't sleep. (~1)
- [ ] #419 **Hidden meters** — edge middleware that runs on every request and a separate image-optimization quota. (~1)
- [ ] #420 **No prompt caching (reusing repeated AI input cheaply)** — a simple reporting script cost $170+. (~1)
- [ ] #421 **Fees stack per app** — builder plan plus a database per app (Supabase $25, then $10 for each extra) plus third-party APIs. (~3) [Source](https://www.glideapps.com/blog/vibe-coding-cost)
- [ ] #422 **Egress bills from over-fetching (egress = data sent out, billed per GB)** — one `select *` query with no limit produced 19 GB of Supabase egress. (~4) [Source](https://dev.to/victor_caa_ab4153b4bcf6e/how-i-turned-a-single-supabase-query-into-19gb-of-egress-7ob)
- [ ] #423 **Disabling the framework's cache by accident** — a `no-store` fetch reran nine scrapers on every page view, 776k calls, and the account was paused. (~1)
- [ ] #424 **Success becomes the bill** — pay-per-use hosting priced for small apps surprises you when traffic spikes. Cara (not AI-built) got $98k, and a vibe-coded app on a Reddit post got $52. (~4)
- [ ] #425 **The bill doesn't say which code caused it** — you can't find the culprit without logging each AI call's tokens and each endpoint. (~2)
- [ ] #426 **The first surprise bill costs more than a paid plan would have** — often 3 to 5 times as much. Advice: set usage alerts AND caps from day one. (~3)
- [ ] #427 **AI tools bill you too** — a beta AI code-review feature auto-billed on-demand charges ($621). (~1)

### 4.5 Scaling and lock-in

- [ ] #428 **Fine for 10 users, collapses at 80** — tested by one person on tiny data, the app never faces real concurrency until launch. (~7)
- [ ] #429 **Database connections run out** — serverless functions (code that spins up per request) each open a connection. Without a pooler (a shared connection manager), a small free plan (~60 connections) or a default pool of 5 jams up. (~8)
- [ ] #430 **No caching** — data that rarely changes is fetched again on every view, with no Cache-Control headers and no CDN (copies served near the visitor). (~6)
- [ ] #431 **Bad caching** — a cache with no expiry or refresh rule shows stale prices and old content. (~2)
- [ ] #432 **Cold starts (slow first request after idle)** — the first visitor of the morning waits 2 to 6 seconds, or 30 to 60 on free tiers. (~2)
- [ ] #433 **Third-party rate limits (other services refusing too many calls)** — AI providers and email senders refuse calls at peak (the "429" error). (~3)
- [ ] #434 **Slow AI calls time out** — model answers take from 0.5 to 30+ seconds, and spikes cause timeouts. (~1)
- [ ] #435 **Chained calls to outside services** — checkout waits on Stripe, then email, then shipping, one after another, so the slowest one sets the speed. (~2) [Source](https://dev.co/ai-generated-apps-scaling-failures)
- [ ] #436 **Logins kept in one server's memory** — adding a second server logs everyone out and resets limits. (~1)
- [ ] #437 **No load testing** — nobody tries the app with 10 to 100 times today's data or users before launch. (~2)

### 4.6 Performance (speed)

- [ ] #438 **N+1 queries (one database call per list item)** — a 50-item page makes 51 calls, and in one case 47 queries became 2 and load time fell from 9 s to 0.4 s. (~10)
- [ ] #439 **Missing database indexes** — a search that's instant on 100 rows takes 4 to 8 s on 80k, and adding indexes brought it under 300 ms. (~9)
- [ ] #440 **No pagination, so whole tables load** — fine with 4 test users, then memory and connections give out at 80,000 users. (~8)
- [ ] #441 **Fetching every column ("select star")** — AI pulls every column, including big text/JSON fields, when the page needs three. (~5)
- [ ] #442 **Filtering in the browser** — a weekly report downloads 9,000+ orders to show 12. (~2)
- [ ] #443 **Everything built in the browser (client-side rendering)** — the page arrives as an empty shell, so the main content appears late and many crawlers, AI bots and link previews see nothing. (~6)
- [ ] #444 **Slow main content (LCP = time until the biggest thing on screen appears)** — across 93 AI/no-code sites the median mobile LCP was 6.6 s, and 70% were rated poor. (~4)
- [ ] #445 **Huge images** — a 5 MB PNG hero image shrank to 180 KB as WebP, and LCP went from 4.2 s to 1.1 s. AI-generated images are heavy by nature. (~6)
- [ ] #446 **Bloated JavaScript bundles** — whole libraries get imported for one function, agents add a package per request and never remove any, and different chat sessions install duplicate versions. (~6)
- [ ] #447 **Heavy libraries load on every page** — chart and rich-text editors load everywhere, even when they're used once. (~1)
- [ ] #448 **Unnecessary re-renders and work on every keystroke** — every total gets recalculated on each letter typed in a search box. (~3)
- [ ] #449 **Heavy work freezes the page** — big data jobs run on the browser's main thread, so the page stops responding. (~1)
- [ ] #450 **Calls in loops, waterfalls and duplicate requests** — 100 requests where one batch would do, and several components each asking for the same data. (~4)
- [ ] #451 **Loading data for things not on screen (no lazy loading)** — every widget fetches its data at once, even hidden ones. Meanwhile the hero image gets lazy-loaded by mistake and appears late. (~2)
- [ ] #452 **Polling instead of live updates** — code re-asks for the same rows every few seconds when a live subscription or a longer interval would do. (~2)
- [ ] #453 **Redundant login checks** — forcing a fresh login token before every call, or an auth request on every route. (~2)
- [ ] #454 **Slow algorithms** — comparing two 10k lists with nested loops means about 100M steps. LLM code is measurably slower than expert code. (~4)
- [ ] #455 **Memory that's never released (memory leaks)** — objects pile up slowly until the server struggles. (~1)
- [ ] #456 **Slow on phones and mobile networks** — heavy JavaScript hurts most on weaker phones, which Google uses first for indexing. (~3) [Source](https://dev.to/jbobbink/why-lovabledev-sites-struggle-with-search-engine-and-llm-indexing-36kp)
- [ ] #457 **Firestore read explosion** — an AI-built app hit up to 1M reads a day against a 50k free tier, from per-item loops and missing caching. (~2)

### 4.7 Domains, DNS and certificates

- [ ] #458 **Domain bought through the builder, but the registrant email isn't yours** — the registrant email controls the domain. If it is the builder's address, a transfer can take weeks. (~2)
- [ ] #459 **Domain tied to the builder workspace and plan** — moving it may need a paid plan, new domains are locked for 60 days, and a missed renewal stops traffic with about 30 days to recover. (~2)
- [ ] #460 **Domain registered in the freelancer's or agency's name** — whoever is listed as registrant legally holds the domain, whoever paid. One client lost five domains this way. Getting them back can need a formal dispute (UDRP). (~3)
- [ ] #461 **Deleted prototype, DNS record left behind (subdomain takeover)** — when a Vercel or Netlify project is deleted but the subdomain still points at it, anyone can claim it, host pages and get a valid padlock certificate on your domain. (~3) [Source](https://bugcrowd.com/disclosures/af0ecc4f-c7aa-4a72-9653-f5051e79e214/vercel-subdomain-takeover-capitalcalc-settle-com-embed-settle-com)
- [ ] #462 **Padlock certificate never issues** — certificates are issued only after the domain is verified. A Cloudflare proxy ("orange cloud") or a wrong CNAME (alias record) blocks it, and www often works while the bare domain doesn't (or the reverse). (~4)
- [ ] #463 **Pointing the domain at the app host breaks email** — moving nameservers (the service that answers for your domain) to the host drops mail (MX) records unless you recreate them. Vercel's default records cover the website only. (~2) [Source](https://vercel.com/kb/guide/why-has-email-stopped-working)
- [ ] #464 **Renewal notices go to a dead inbox, then the domain serves scams** — reminders often go to a departed person or agency. A 2025 study found parked expired domains increasingly send visitors to scams or malware. (~2)

### 4.8 Outages and telling users

- [ ] #465 **Status page hosted with the app** — it "goes down when your app goes down". Host it with a different provider. (~2)
- [ ] #466 **Going quiet during an outage** — founders fix first and talk later, skip the "next update at…" line, jump from "investigating" to "resolved" and write no postmortem (short public write-up). (~2)
- [ ] #467 **No way to reach users fast** — without email, SMS or RSS sign-ups for alerts, users learn about outages from broken screens. One founder found out from a DM that users didn't know the app was down. (~2)
- [ ] #468 **Nobody named for the first hour** — teams can't say who acts first. The suggested fix is a two-page plan with named roles, a severity scale and a contact tree. (~2)

### 4.9 One region, one provider, slow pages

- [ ] #469 **Server code and database on different continents** — Vercel runs functions in Washington, D.C. by default. One app with its Supabase database in Singapore took about 500 ms per page move until the regions were matched. (~3) [Source](https://vercel.com/docs/functions/configuring-functions/region)
- [ ] #470 **Database placed near the builder, not the users** — a "closest to me" default puts the backend near whoever creates it, and it may not be movable later. (~1)
- [ ] #471 **Everything in one region, no backup region** — in the October 2025 AWS outage, Vercel apps with functions only in Washington stayed down about two hours longer than apps with a backup region. (~2) [Source](https://vercel.com/blog/update-regarding-vercel-service-disruption-on-october-20-2025)
- [ ] #472 **The builder's outage is your outage** — apps hosted on the builder go down with it. Check its status history. (~2)
- [ ] #473 **One CDN or DNS company as a single point of failure** — the November 2025 Cloudflare outage took down X, OpenAI and many smaller sites behind the same network. (~2) [Source](https://blog.cloudflare.com/18-november-2025-outage/)

### 4.10 Layout shift (speed): content jumping while the page loads

- [ ] #474 **Images without a size** — no width and height, so the browser leaves no space and the text jumps when the image arrives. 12% of 85 AI-built sites had this. Astro refuses to build remote images without a size, which prevents it. (~3)
- [ ] #475 **Web fonts that swap in and reflow the text** — the page first shows a backup font, then the real font loads at a different size, and lines rewrap. The fix is a backup font tuned to the same size. (~2)
- [ ] #476 **Banners, pop-ups, widgets and late data that push content down** — cookie bars, promo banners, embeds, ads and content loaded later get inserted above what you are reading. One app hit the worst possible score (1.0) from a modal and a banner flashing in. (~2)

### 4.11 Deployment

- [ ] #477 **Reloading a page or opening a shared link shows "404 Not Found"** — the app works when you start from the home page, but reloading any other page fails, because the host isn't told to send every address to the app. (~2)

### 4.12 Building on Cloudflare (Workers, D1, R2, Durable Objects)

- [ ] #891 **Built without knowing the platform's limits** — one request on the free plan gets 10 ms of computing, 128 MB of memory and 50 calls to outside services.
  Building a page or reading a large file in one go passes them, and it shows only with real sizes.
  Measure the largest real case, and split the work.
  (~1)
- [ ] #892 **File storage opened to everyone** — an R2 bucket is private until someone switches on its public address, and then every file in it can be fetched by its name. Keep it private, and hand files out through code that checks who asks. (~1)
- [ ] #893 **Database changes that break the version still running** — while an update goes out, old and new code use the same database, and going back to the old code does not take the change back. Only add tables and columns; remove old ones in a later update. (~2)
- [ ] #894 **Timers that do their work twice, or are cut off** — a Durable Object's alarm runs at least once, is tried again up to 6 times after a fault, and is stopped after 15 minutes. Make the work safe to repeat, save after each step, and give every outside call a time limit that fits. (~2)
- [ ] #895 **Types for settings written by hand** — the names of databases, stores and secrets in the code drift from the real settings, and the fault shows only when live. Have `wrangler types` write them from the settings, and check that in every build. (~1)
- [ ] #896 **What a person sends trusted because the browser checked it** — TypeScript checks nothing while the code runs, so the server must check each request itself: the fields, their kind and their size. (~1)
