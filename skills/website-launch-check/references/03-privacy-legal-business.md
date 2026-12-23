Contents: 3. Privacy, legal and business basics · 3.1 Legal pages and privacy policy · 3.2 Consent, cookies and third-party scripts · 3.3 Who can see the data (access and exposure) · 3.4 Collecting, storing and deleting personal data · 3.5 AI features inside the app · 3.6 Health and other regulated data · 3.7 AI rules, copyright and other law · 3.8 Payments · 3.9 Tax and invoices · 3.10 Email · 3.11 Contact forms · 3.12 Spam, bots and abuse of your app · 3.13 AI builders used for phishing and scams · 3.14 Where the data is stored (data residency) · 3.15 Vendor contracts and privacy paperwork · 3.16 Children and students · 3.17 AI-made names, logos and slogans · 3.18 Insurance and who pays when it goes wrong · 3.19 Content that users post (moderation and takedown rules) · 3.20 Selling to businesses (security reviews, SOC 2, accessibility) · 3.21 Rights to AI images and content

## 3. Privacy, legal and business basics

*Applies if the project collects any personal data (forms, accounts, analytics, cookies), sells anything, sends email, or lets others publish content.*

### 3.1 Legal pages and privacy policy

- [ ] #227 **No privacy policy at all** — the app collects emails, logins, payments or analytics but has no page saying what it does with them. (~5)
- [ ] #228 **No terms of service** — no rules of use or limits on liability, even though people sign up or pay. (~2)
- [ ] #229 **AI-written policy that doesn't match the app** — people ask ChatGPT for legal text ("vibe-complying"), so the policy describes some other product. (~5)
- [ ] #230 **Policy promises things the app doesn't have** — generators add a "Do Not Sell" button, an opt-out or a chatbot that doesn't exist. (~2)
- [ ] #231 **Third-party services not named** — "data may be shared" without saying which analytics, email, payment, hosting or AI vendors get it. AI-written policies often skip built-in tracking kits entirely. (~3)
- [ ] #232 **Vague "we keep data as long as necessary"** — no real retention period or rule for deciding it. (~2)
- [ ] #233 **Users' rights lumped together, data not tied to a purpose** — EU (GDPR) and California (CCPA) rights are mashed into one paragraph, and the policy never says why each piece of data is collected. (~1)
- [ ] #234 **Copy-pasted policy reused across apps** — about two-thirds of policies in one Play Store study were reused across several apps. (~1)
- [ ] #235 **Policy never updated** — it stays the same after the law or the app changes. (~2)
- [ ] #236 **Missing pages block the launch** — app stores ask for a policy, Google refuses ad campaigns and payment providers flag sites with missing pages. (~1) [Source](https://www.iubenda.com/en/blog/vibecoding-privacy-compliance/)
- [ ] #237 **App store privacy labels don't match the policy or the code** — Google Play "data safety" answers contradict the policy in over half of apps. (~1) [Source](https://arxiv.org/html/2603.09214v1)
- [ ] #238 **Assuming the platform handles compliance** — the person who builds the app is responsible for the data it collects. A builder's own policies usually say so. (~3)
- [ ] #239 **Paid "GDPR audits for AI-built apps" are now a market** — freelancers now sell privacy audits made for AI-built apps, which shows how often the basics are missing. (~2)

### 3.2 Consent, cookies and third-party scripts

- [ ] #240 **No cookie or consent banner** — analytics, ads or tracking scripts run with no choice offered. (~2)
- [ ] #241 **Banner that looks right but blocks nothing** — the overlay shows, but the trackers load anyway. (~2)
- [ ] #242 **Tracking starts before the visitor clicks anything** — studies find cookies and trackers fire before consent on about half of sites. (~3)
- [ ] #243 **No record of who agreed to what** — consent tools should keep proof of each choice, and homemade banners don't. (~1)
- [ ] #244 **Google Fonts (and other files) loaded from Google's servers** — each visitor's IP address goes to Google without consent. A Munich court awarded damages for this in 2022. The fix is to host the fonts yourself. (~3) [Source](https://www.theregister.com/2022/01/31/website_fine_google_fonts_gdpr/)
- [ ] #245 **Mixing up cookie consent and AI disclosure** — a support chatbot that also logs usage can need both a consent choice and an "you're talking to AI" notice. Builders often treat them as one. (~1)

### 3.3 Who can see the data (access and exposure)

- [ ] #246 **Apps public by default, with no login** — researchers found thousands of AI-built apps with almost no login protection, many of them exposing sensitive data. (~4)
- [ ] #247 **Staff building apps with company or customer data outside IT ("shadow AI")** — employees ship apps to the live web with no security review. (~3)
- [ ] #248 **Admins see everyone's private data by default** — an AI-built health app showed pooled user data to admins with no need for it. (~1)
- [ ] #249 **No email check at sign-up** — anyone can register with someone else's email address. (~1)
- [ ] #250 **No way to report a problem, or reports ignored** — no security contact, and in one case a researcher's support ticket was closed without reply. (~3)

### 3.4 Collecting, storing and deleting personal data

- [ ] #251 **Collecting more than needed** — forms and pages ask for addresses, notes or permissions the app doesn't need. (~2)
- [ ] #252 **Keeping ID photos after verification** — Tea promised to delete verification selfies and IDs, then kept them in old storage that leaked. (Simon Willison notes this code predates vibe coding, but the case is widely cited.). (~3) [Source](https://therecord.media/tea-app-data-breach-stolen-ids-leaked)
- [ ] #253 **Hidden location data left in photos** — uploaded photos keep EXIF data (hidden details such as GPS position), so leaked Tea pictures let people map users' homes. (~2) [Source](https://simonwillison.net/2025/Jul/26/official-statement-from-tea/)
- [ ] #254 **Data kept forever** — no rule for deleting old records. (~2)
- [ ] #255 **No "delete my account"** — Apple has required in-app account deletion since June 30, 2022, and deactivating doesn't count. Privacy laws give a right to erasure too. (~4) [Source](https://developer.apple.com/support/offering-account-deletion-in-your-app)
- [ ] #256 **"Delete" only removes the login** — the user's records stay behind in the database. (~1)
- [ ] #257 **No data export** — the right to get your data back in a usable form (portability) is listed in policies but not built. (~1)
- [ ] #258 **No encryption of stored data** — HTTPS is there, but the database and sensitive fields aren't encrypted. One AI chat app first sent messages as plain text. (~3)
- [ ] #259 **AI invents its own encryption, or quietly removes it** — homemade schemes are weak, and the AI stripped encryption out without saying so while the app still "worked". (~1)
- [ ] #260 **Personal data in logs and error reports** — error handlers log whole requests with user data, and error trackers like Sentry can capture prompts, URLs and code lines containing personal data. (~5)
- [ ] #261 **Real personal data in test files** — seed and example data hold real or realistic records, which end up in AI tools and code repositories. (~2)
- [ ] #262 **AI fills the app with realistic fake people** — invented patient records or 4,000 fictional users mixed into real data, hiding bugs and confusing what's real. (~2)
- [ ] #263 **Data sent abroad without saying so** — platforms and their vendors process data in several countries, including the US, so the app's own policy has to disclose transfers. (~2)
- [ ] #264 **No contract with vendors that handle the data** — GDPR expects a data processing agreement (DPA) with each vendor, and US health law expects a BAA. Several builders publish neither. (~3)
- [ ] #265 **Not knowing a leak must be reported** — many laws require breach notices, and the app owner, not the host, carries that duty. (~3)
- [ ] #266 **Children's data** — student or child records need written agreements and stricter access rules. An exposed app can hold records of minors. (~2)

### 3.5 AI features inside the app

- [ ] #267 **Users' personal data sent to AI providers** — full names and IDs go into model prompts and logs. Strip identifiers first and tell users. (~3)
- [ ] #268 **AI provider's data terms never checked** — how long the provider keeps prompts and whether it trains on them is never confirmed. (~2)
- [ ] #269 **AI feature can reach too much data** — prompt injection (tricking the AI through text) can make it leak data or act, and the more it can reach, the worse the damage. (~2)
- [ ] #270 **Third-party AI add-ons quietly collect data** — a study of custom GPTs found only 5.8% of their add-ons clearly disclosed what they collect. (~1)

### 3.6 Health and other regulated data

- [ ] #271 **No BAA with any vendor** — hosting, database, email, analytics and AI APIs get health data with no BAA (the contract US health law, HIPAA, requires). Several AI builders publish none. (~4)
- [ ] #272 **No tamper-proof record of who viewed data** — health rules need an access log the app can't rewrite, kept six years. Normal logs don't count. (~3)
- [ ] #273 **No risk assessment** — nobody has mapped where sensitive data flows. (~2)
- [ ] #274 **Medical-device rules never considered** — health apps may need an FDA classification decision. (~1)

### 3.7 AI rules, copyright and other law

- [ ] #275 **No "you're talking to an AI" notice on chatbots** — the EU AI Act (Article 50) requires a clear notice at first contact from 2 August 2026. Fines go up to €15M or 3% of turnover. (~4)
- [ ] #276 **AI-made images and fakes not labelled** — realistic AI people in ads, misleading product images, and AI text on public-interest topics need labels unless a human edited them. (~2)
- [ ] #277 **Assuming you own AI-generated text and images** — the US Copyright Office says purely AI-made material can't be copyrighted, and prompting alone doesn't make you the author. (~2)
- [ ] #278 **No imprint (Impressum)** — sites aimed at Germany, Austria or Switzerland need a page with the owner's name and address, even for US companies. Missing ones draw warning letters. (~3)
- [ ] #279 **Shop rules: withdrawal right and price display** — EU and German shops need correct 14-day withdrawal info and form, and correct unit and discount prices. These are common warning-letter triggers. (~1)
- [ ] #280 **Other people's photos and brand names** — using others' product photos or trademarks draws warning letters. (~1)
- [ ] #281 **Hard-to-cancel subscriptions** — the US FTC "click to cancel" rule was struck down in July 2025, but the older FTC rule, its general powers and state laws (California, New York, Vermont) still apply. (~2)

### 3.8 Payments

- [ ] #282 **Paid amount not checked before giving access** — the amount and currency should match what was expected, and if in doubt, deny. (~1)
- [ ] #283 **Refund and payment endpoints anyone can call** — no check on who is allowed to trigger refunds. (~1)
- [ ] #284 **Handling or storing card numbers yourself** — collecting raw card data pulls you into PCI rules (the card industry's security standards). Use the provider's checkout and store only its IDs. (~1)
- [ ] #285 **Failed payments don't remove access** — subscriptions sit "past due" forever and users keep paid features, because the app never listens for cancellation and failure events. (~3)
- [ ] #286 **No payment log for disputes** — payment events aren't recorded, so there's nothing to reconcile with or show in a chargeback. (~1)

### 3.9 Tax and invoices

- [ ] #287 **EU VAT owed from the first sale** — non-EU sellers have no €10,000 threshold for digital sales to EU consumers, so one German subscriber means German VAT is owed. (~5)
- [ ] #288 **Thinking Stripe handles tax** — Stripe Tax calculates VAT but doesn't register, file or pay it. A merchant of record (a reseller like Paddle that legally sells for you) does all of it. (~3) [Source](https://devtoolpicks.com/blog/eu-vat-solo-saas-founder-2026)
- [ ] #289 **Wrong business invoices** — 0% VAT business invoices need a "reverse charge" note and a VAT number checked in the EU's VIES lookup. (~2)
- [ ] #290 **No proof of where customers are** — keep two matching location signals for each consumer sale, for 10 years. (~1)

### 3.10 Email

- [ ] #291 **Using the database's built-in test email sender** — Supabase's default sender only reaches your team and sends about 2 emails an hour, so real users never get sign-up emails. (~3) [Source](https://supabase.com/docs/guides/auth/auth-smtp)
- [ ] #292 **Domain not set up for email (SPF, DKIM, DMARC)** — without these DNS records, which prove you may send from your domain, mail lands in spam or bounces. (~5)
- [ ] #293 **Gmail/Yahoo sender rules ignored** — since February 2024, bulk senders need SPF, DKIM and DMARC, one-click unsubscribe on marketing mail and a spam-complaint rate under 0.3%, with tougher enforcement from November 2025. (~4)
- [ ] #294 **"From" address doesn't match the domain** — sending from a free Gmail address or a domain without matching records fails the checks. (~2)
- [ ] #295 **Email limits hit at launch** — "email rate limit exceeded" blocks sign-ups until someone raises the limit. (~1)
- [ ] #296 **Login links used up by mail scanners** — company security scanners click one-time links first, so users see "link expired". (~1)
- [ ] #297 **Spammy-looking system emails** — link shorteners, image-only layouts and sales copy in sign-up emails hurt delivery. (~1)
- [ ] #298 **Fiddling with DNS by trial and error** — guessing at email records can stop delivery completely. A domain may have only one SPF record. (~2)

### 3.11 Contact forms

- [ ] #299 **Form with nowhere to send** — the AI builds a nice form, but its target is a placeholder ("#") or a backend that doesn't exist. (~2)
- [ ] #300 **Says "thanks!" but nothing arrives** — a success message shows, no email comes, and nobody notices. (~3)
- [ ] #301 **No recipient set** — some builders only send the message if an address was given when the form was made. Wrong or empty addresses are common. (~3)
- [ ] #302 **Leads only exist as an email** — submissions aren't stored anywhere, so a lost notification is a lost customer. (~2)
- [ ] #303 **Testing in preview, not on the live site** — preview submissions go to a separate test list, so owners think the form is broken or working when it isn't. (~1)

### 3.12 Spam, bots and abuse of your app

- [ ] #304 **No bot check on public forms, or one only in the browser** — CAPTCHA or Turnstile is missing, or only checked in the browser so bots skip it. Honeypot fields (hidden fields only bots fill) help too. (~4)
- [ ] #305 **Floods of fake accounts** — sign-up pages fill with bot accounts and junk data that eat database quotas. (~5)

### 3.13 AI builders used for phishing and scams

- [ ] #306 **Builders make convincing fake login pages on request** — AI builders have been used to clone real sign-in pages. If people can publish pages on your product, expect it. (~6)
- [ ] #307 **Scam sites hosted on the builder's own domain** — scam pages on a shared domain harm the reputation of every site on that domain. (~3)
- [ ] #308 **Weak safety checks in the AI itself** — tests show big differences in how well AI builders resist scam requests. (~3)
- [ ] #309 **Scanning and takedowns added only after reports** — scans while creating, daily rescans and a fast way to report belong there from the start, not after the first reports. (~4)
- [ ] #310 **Takedowns are slow and hard** — pages live only for hours and sit inside real hosting accounts, so removal needs a fast route to the platform, not a domain registrar. (~1)

### 3.14 Where the data is stored (data residency)

- [ ] #311 **Region picked automatically and fixed forever** — a builder may put a new backend in the region closest to the person building, not to the users, and it may not be movable later. (~2)
- [ ] #312 **"Europe" is not the same as "EU"** — Supabase's general "Europe" option also covers London and Zurich, which are outside the EU. EU-only storage needs a specific region (Frankfurt, Ireland, Paris). Picking a region still doesn't make the app GDPR compliant. (~2) [Source](https://supabase.com/docs/guides/security/gdpr-compliance)
- [ ] #313 **Firebase database location can never change** — a Firestore database's location is fixed at creation. Projects started on the US multi-region (nam5) can't be moved to the EU later, only rebuilt as a new database. (~1) [Source](https://firebase.google.com/docs/firestore/locations.md.txt)
- [ ] #314 **Data stays in the EU, AI requests don't** — the hosting region may not cover requests to AI models, web search or web fetch. Check each one. (~2)
- [ ] #315 **Login emails leave the EU** — sign-in may run in the EU while magic links and reset codes go out through an email provider in the US. (~1)
- [ ] #316 **Analytics and error tracking default to the US** — tools like PostHog make you pick US or EU when you sign up. Moving later means a support ticket and days to weeks of migration, and PostHog itself recommends the EU cloud for GDPR. (~3)
- [ ] #317 **Backups, logs and server functions forgotten** — even with an EU database, backups, logs, exported data, edge functions (small server programs) and subprocessors can move data elsewhere. (~2)
- [ ] #318 **EU region on a US company still raises US-law questions** — a competing EU host argues that Supabase's Frankfurt region runs on US companies (Supabase, AWS), so US law (the CLOUD Act) can still reach the data, citing the Schrems II ruling.
  One-sided, and it ignores the EU-US Data Privacy Framework.
  (~1) [Source](https://sota.io/blog/supabase-eu-alternative-gdpr-cloud-act-2026)
- [ ] #319 **AI provider's EU option never switched on** — OpenAI lets eligible API customers pick US or Europe processing, but only on some endpoints, and you have to set it up. (~1) [Source](https://developers.openai.com/api/docs/guides/your-data)

### 3.15 Vendor contracts and privacy paperwork

- [ ] #320 **App missing from the company's list of data uses** — GDPR expects a "record of processing" (a list of what personal data you use and why), and vibe-coded apps are "usually completely missing" from it. (~1)
- [ ] #321 **No privacy risk assessment (DPIA) for AI features** — a DPIA (a written check of risks to people) is required for high-risk processing. One privacy firm says that is "almost always the case" for AI apps handling sensitive data or making decisions about people. (~1)
- [ ] #322 **Vendor promises taken from marketing pages** — where data is processed, who the subprocessors are, support access, backups and which company you actually contract with should be checked in contracts, not in marketing claims. (~1)
- [ ] #323 **Subprocessor changes never followed** — AI providers publish subprocessor lists (the companies they pass your data to) and offer alerts when the lists change. If nobody subscribes, the app's own privacy records go stale. (~2)
- [ ] #324 **Assuming "zero data retention" is on** — OpenAI's zero retention isn't self-serve. It needs approval, and some endpoints still keep data. (~1) [Source](https://developers.openai.com/api/docs/guides/your-data)

### 3.16 Children and students

- [ ] #325 **Teacher- and student-built school apps skip review** — K-12 tech leaders warn that "I made it myself" doesn't exempt a tool from review against student-privacy laws (FERPA, COPPA, CIPA). Nobody decides who maintains it or shuts it down when the creator leaves. (~1)
- [ ] #326 **Student data sent to AI that trains on it** — called "the most damaging FERPA mistake", because it can break the school's data-sharing agreement. The fix is an AI tier that doesn't train on data, written into the agreement. (~1)
- [ ] #327 **School agreements that leave out analytics, error tracking and AI vendors** — districts want every vendor that touches student data covered, a clear data-flow diagram and breach notice within about 24 to 72 hours. Vague answers stall the deal. (~2)
- [ ] #328 **AI-written feedback counts as a student record** — AI-generated grades or comments can become part of the student record, so access and deletion rules apply to them. (~1)
- [ ] #329 **New US children's rules not followed** — the amended COPPA rule (for under-13s) applied in full from 22 April 2026. It requires a written security program and separate parental consent before sharing kids' data with third parties for ads. Fines go up to $53,088 per violation. (~2)
- [ ] #330 **"Not for kids" isn't enough in the UK** — the UK Children's Code applies when children are *likely* to use a service, so even adult-only apps must check. It expects high-privacy defaults, with location sharing and profiling off. (~2)
- [ ] #331 **A birthday box as the only age gate** — the FTC is moving toward real age checks over self-declared ages, and a February 2026 statement loosened rules on data collected only to verify age. (~1)

### 3.17 AI-made names, logos and slogans

- [ ] #332 **AI suggests names that are already trademarked** — a lawyer ran ChatGPT's brand-name ideas through a basic search and found conflicting trademarks. The AI "will not usually tell you" about conflicts. (~3)
- [ ] #333 **"The AI suggested it" is no defence** — innocent use still infringes, and unregistered brands are protected too (UK "passing off"). You may have to give up the domain and social accounts and rebrand, losing what you spent. (~2)
- [ ] #334 **AI logos that echo big brands** — image AIs lean on dominant brands, so logos can look like a competitor's. Clearance needs a visual search of design marks, not just a name search. (~3)

### 3.18 Insurance and who pays when it goes wrong

- [ ] #335 **Assuming cyber insurance will pay** — carriers are quietly declining AI-output claims under cyber and errors-and-omissions (E&O, cover for mistakes in your work) policies.
  AIG, Great American and W.R.
  Berkley sought AI exclusions.
  One expert calls "vibe-coded solutions" inherently risky.
  (~2)
- [ ] #336 **The app owner carries the blame, not the AI tool** — no court has yet ruled on a breach of vibe-coded software, but lawyers expect owners to show they tested.
  They list breach notices, regulators, class actions, customer contract claims and cover disputes.
  Insurers expect "reasonable security controls".
  (~2)
- [ ] #337 **Builder terms push risk back to you** — builder terms often cap liability at a small sum and leave checking the generated code to the user. (~2)
- [ ] #338 **No legal cover for copied code from most builders** — some AI vendors cover paying customers against copyright claims if filters stay on. Many builders promise nothing. (~2)
- [ ] #339 **No insurance certificate when a big customer asks** — enterprise contracts often require cyber and tech E&O cover, typically $1M to $5M, with the customer named on the policy. (~3)
- [ ] #340 **Counting on the platform's insurance** — cover sold by a platform is tied to named failures, and its limits may not be published. It may pay nothing if your own app leaks. (~1)
- [ ] #341 **Regulators hold the firm responsible even if AI wrote it** — the UK financial regulator expects firms to "understand, test, monitor, secure and maintain" technology made by others. KPMG calls "less governance" the biggest misconception. (~1)

### 3.19 Content that users post (moderation and takedown rules)

- [ ] #342 **No way to report illegal content (EU DSA)** — every hosting service, small ones included, needs a contact point and a way to report illegal content. Micro and small firms skip only the extra platform duties, such as complaint systems. (~3)
- [ ] #343 **UK Online Safety Act covers small community apps** — Ofcom thinks over 100,000 services are in scope, each needing an illegal-content risk assessment. Some hobby forums closed instead of complying. (~3)
- [ ] #344 **Shareable AI chat outputs make you a "user-to-user" service** — Ofcom says apps where users can share chatbot outputs, or make chatbots for others, fall under the Online Safety Act. AI content shared there counts as user content. (~3)
- [ ] #345 **No registered DMCA agent** — US copyright "safe harbor" (protection from liability for users' uploads) needs a takedown contact registered with the Copyright Office. The registration expires after three years unless renewed and then shows "terminated". (~2)
- [ ] #346 **Report button and rate limits added after launch** — a small Supabase-plus-Vercel social app admitted reporting and rate limiting were "an honest gap" at launch, and commenters warned that bots arrive fast. Not stated as AI-built, but it's the stack AI builders produce. (~1) [Source](https://dev.to/iamovi/i-built-a-social-platform-where-everything-vanishes-after-24-hours-3imk/comments)

### 3.20 Selling to businesses (security reviews, SOC 2, accessibility)

- [ ] #347 **Can't answer a customer's security questionnaire** — "the AI wrote it" won't be accepted in a questionnaire or by a regulator, and a weekend-built app has no evidence trail. Buyers ask for audits, pen tests, incident-notice terms and subprocessor lists. (~2)
- [ ] #348 **No written policies, access reviews or incident plan** — SOC 2 (a common security audit for SaaS) expects 15 to 20 written policies, quarterly access reviews and a named first-hour response. Even encryption the database already does goes unexplained. (~1)
- [ ] #349 **No vendor list with risk ratings** — SOC 2 wants an inventory of vendors, a risk rating for each and a yearly review of the critical ones. Most founders never read their subprocessors' own SOC 2 reports. (~1)
- [ ] #350 **The platform's SOC 2 doesn't cover your app** — AI builders are adding SOC 2 reports and per-app "trust centers", but audit logging still varies by tool, and your app's own controls are still yours to prove. (~2)
- [ ] #351 **No accessibility statement (EU)** — since 28 June 2025, consumer services covered by the European Accessibility Act must explain how they meet the accessibility rules.
  Very small service firms (under 10 staff, €2M or less) are exempt, but advisers warn against relying on it if you plan to grow.
  (~3)

### 3.21 Rights to AI images and content

- [ ] #352 **Watermarks and logos in AI images can be trademark infringement** — in Getty v.
  Stability AI (UK, 4 Nov 2025), Getty's main copyright claim failed.
  It won a narrow trademark point over iStock and Getty watermarks appearing in generated images.
  Lawyers note that garbled marks reduce the risk but don't remove it.
  (~3) [Source](https://cms.law/en/gbr/legal-updates/getty-images-v-stability-ai-getty-s-narrow-win-in-trade-mark-infringement-claim)
- [ ] #353 **Image tools produce famous characters on request** — Disney and Universal sued Midjourney (June 2025) over prompts that turned out Star Wars characters, Minions and Shrek. A site that uses such images carries the same risk. (~3) [Source](https://news.justia.com/wp-content/uploads/2025/06/Disney-Universal-v.-Midjourney-Complaint.pdf)
- [ ] #354 **Accidental look-alikes of real people or brands** — US "right of publicity" laws (control over your own likeness) cover look-alikes, even unintended ones.
  For trademarks, good intent is no defence if people could be confused.
  A logo appearing in an AI image by chance is a risk in ads.
  (~4)
- [ ] #355 **Your rights depend on the image tool's plan** — Midjourney says a company with over $1M a year in revenue must be on Pro or Mega to own its images. Guides say free trials are non-commercial. A builder that inserts AI images inherits those terms. (~3) [Source](https://docs.midjourney.com/docs/terms-of-service)
- [ ] #356 **Stock libraries treat AI images differently** — Getty banned AI uploads in 2022 over legal doubts and now sells an "AI-free" library. Adobe Stock takes AI images only if labelled, with model releases for realistic people and no copying of others' styles. (~3) [Source](https://www.gettyimages.com/company/ai-free-imagery-policy)
- [ ] #357 **Stock or AI elements in a logo can't be protected** — most stock libraries forbid trademark use. A regional government had to drop a logo found to come from a stock site. (~1)
- [ ] #358 **Client contracts promise "original" work the AI can't guarantee** — the EU IP Helpdesk tells clients to demand originality guarantees and indemnity (cover for legal costs) for AI and stock content.
  Using AI without consent can mean refunds and damages.
  Designers can't promise AI output resembles nothing else.
  (~2)
- [ ] #359 **The AI tool's indemnity doesn't cover the designer** — if a client sues the agency for breach of contract, the AI vendor's IP promise may not apply, so the agency carries the risk. (~2)
- [ ] #360 **AI-written testimonials are illegal in the US** — the FTC rule in force since 21 Oct 2024 bans fake reviews and testimonials, AI-generated ones included. Fines now reach about $53,000 per violation. Placeholder quotes an AI builder adds become a legal problem if published. (~3)
