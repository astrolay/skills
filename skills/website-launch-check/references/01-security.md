Contents: 1. Security of built apps · 1.1 Logins and sessions (authentication) · 1.2 Permissions (who may see and change what) · 1.3 Database rules and the browser talking straight to the database · 1.4 Secrets and API keys · 1.5 Storage and file uploads · 1.6 Abuse, rate limits and runaway bills · 1.7 Payments and business rules · 1.8 Injection and browser-side attacks · 1.9 Server-side holes · 1.10 AI features inside the built app · 1.11 Publishing, hosting and privacy defaults · 1.12 How the building process creates holes · 1.13 Password reset, email change and magic links · 1.14 Logout, sessions and "log out everywhere" · 1.15 Weak randomness and guessable codes · 1.16 Redirects and "Sign in with Google" (OAuth) logins · 1.17 Unicode tricks in accounts · 1.18 Audit trails inside the built app

## 1. Security of built apps

*Applies if the project has logins, user data, a database, an API, payments, file uploads or AI features. Even a simple website: check secrets (1.4), security headers (1.8) and forms.*

### 1.1 Logins and sessions (authentication)

- [ ] #1 **Login checked only in the browser** — the password check or the "logged in" flag lives in page code, so anyone can read it or flip it. (~6)
- [ ] #2 **Login logic written backwards** — the AI's check blocked logged-in users and let strangers in. (~3)
- [ ] #3 **Sign-up still open behind the scenes** — the builder removed the sign-up button, but the login service still accepted new accounts. (~2)
- [ ] #4 **Treating a public ID as a password** — an app's ID, visible in its address, was enough to join a private app. (~2)
- [ ] #5 **"Private" apps with token gates** — apps meant for staff were open, or let anyone in with any email address. (~2)
- [ ] #6 **Guessable token-signing secrets** — the secret that signs login tokens (JWT) is a stock phrase such as "supersecretkey", found in 1,182 generated apps. With it, attackers can forge an admin login. (~3)
- [ ] #7 **Login tokens read but never checked** — the code decodes the token without verifying its signature, so a forged token is accepted. (~2)
- [ ] #8 **Sessions that never expire** — tokens are issued with no end date, so a stolen one works forever. (~1)
- [ ] #9 **Login tokens kept in browser storage** — a token in localStorage can be stolen by any injected script. (~1)
- [ ] #10 **Weak cookie settings** — login cookies lack the flags that keep them off plain connections and away from scripts. (~1)
- [ ] #11 **Demo logins left in** — default accounts such as "user@example.com / password123" ship to production. (~1)
- [ ] #12 **Weak password rules** — six-character minimum passwords that are easy to guess. (~1)
- [ ] #13 **Careless password handling** — AI-written pull requests were 1.88x more likely to mishandle passwords. (~1)
- [ ] #14 **No two-step login unless asked** — neither test app had MFA, rate limiting or secret management until told to add them. (~1)
- [ ] #15 **Login errors reveal who has an account** — different messages for "wrong password" and "no such user" let attackers confirm emails (called user enumeration). (~1)
- [ ] #16 **No limit on login, sign-up and password-reset attempts** — attackers can guess passwords or spam resets without being slowed. (~3)

### 1.2 Permissions (who may see and change what)

- [ ] #17 **Logged in means allowed to see everything (IDOR)** — change a number in the address and you get someone else's record. Short for "insecure direct object reference", also called BOLA. (~9)
- [ ] #18 **Record numbers that count up 1, 2, 3** — sequential IDs let an attacker walk through every record. One attacker pulled 10,000 users this way. (~2)
- [ ] #19 **Admin pages and admin APIs open** — /admin is open to anyone, or to any logged-in user (22 of 100 apps in one scan). (~4)
- [ ] #20 **Hiding the button instead of locking the door** — admin or paid features are hidden on screen, but the server still answers if called directly. (~4)
- [ ] #21 **Users can make themselves admin** — the "role" field can be edited from the browser. In NetSPI's test, a receptionist account could create an admin. (~2)
- [ ] #22 **Permission rules get worse as the app grows** — IDOR made up 11% of flaws in small apps and 28% in a larger one. Agents handle simple rules but slip on complex ones. (~2)
- [ ] #23 **One customer's team can see another's** — rules don't separate organizations in shared apps. (~2)
- [ ] #24 **Server functions anyone can call** — back-end functions (Supabase "edge functions", RPCs) trust whatever user ID the request names. 8 of 9 apps in one small scan had this. (~3) [Source](https://dev.to/systagproject/your-supabase-edge-function-probably-has-no-auth-8-out-of-9-vibe-coded-apps-i-scanned-this-week-4lb1)
- [ ] #25 **Turning off the platform's login check to clear an error** — "verify_jwt" gets switched off to fix a 401 error. Even when it is on, the public key counts as a valid token. (~4)

### 1.3 Database rules and the browser talking straight to the database

- [ ] #26 **Row-level security (RLS) switched off** — RLS is a per-row rule for who may read or write. With it off, the public key in the page can read every table. (~12)
- [ ] #27 **RLS on but saying "everyone"** — a policy with a blanket "true" rule lets any visitor or user read all rows. (~3)
- [ ] #28 **Strangers can write, not just read** — open insert, edit and delete rights. Researchers changed posts and planted a fake "paid" record in real apps. (~3)
- [ ] #29 **Database "views" that skip the rules** — views run with admin rights unless set to "security invoker", so hiding a column through a view can open the table. (~2)
- [ ] #30 **New tables added with no rules** — tables made later, or through raw SQL, start without RLS. (~3)
- [ ] #31 **Misreading the public "anon" key** — Supabase's anon key is public by design. Only the database rules protect data, and builders assume the key does. (~4) [Source](https://mattpalmer.io/posts/statement-on-CVE-2025-48757/)
- [ ] #32 **Browser talks straight to the database** — there is no server in between, so all safety rests on rules the builder never looked at. (~3)
- [ ] #33 **Firebase rules left in open "test mode"** — "allow read, write: if true" lets anyone overwrite the whole database. (~4) [Source](https://firebase.google.com/docs/database/security/resolve-insecurities)
- [ ] #34 **Built-in security scan checks that a rule exists, not that it works** — a scanner may flag only missing access rules, not wrong ones. Test with two accounts. (~2)

### 1.4 Secrets and API keys

- [ ] #35 **Secret keys in the page's code** — keys for paid services sit in the JavaScript every visitor downloads. (~12)
- [ ] #36 **"Public" name prefixes leak secrets (NEXT_PUBLIC_, VITE_)** — these prefixes tell the build to copy the value into the browser code. 39 of 50 audited apps did this with secrets. (~6)
- [ ] #37 **The database master key in the browser** — Supabase's "service_role" key skips every rule. AI tools reach for it when a rule blocks a query. (~5) [Source](https://vibe-eval.com/patterns/supabase-service-role-leak/)
- [ ] #38 **Payment and cloud keys in the bundle** — a live Stripe secret key and AWS keys were found in page code. In one HN case, a leaked Stripe key was used to refund every customer. (~3) [Source](https://www.bugcrowd.com/blog/your-code-has-vibes-my-exploits-have-receipts/)
- [ ] #39 **Hardcoded backup keys** — when a setting is missing, the code quietly falls back to a key written in the code instead of stopping. (~1)
- [ ] #40 **Secrets committed to code history** — .env files and keys end up in Git. Repos using Copilot leaked secrets 40% more often than average. (~4) [Source](https://www.gitguardian.com/state-of-secrets-sprawl-report-2025)
- [ ] #41 **Keys not limited to one service** — a Maps key that is fine to show could later call Google's paid AI, which led to a $14k bill. (~2) [Source](https://discuss.ai.google.dev/t/unrestricted-api-key-ai-studio-silently-enabled-gemini-14k-bill-on-a-small-family-brazilian-tire-shop/170943/10)
- [ ] #42 **Other people's keys stored in readable tables** — messages or settings that hold other people's API keys or tokens as plain text. (~2)
- [ ] #43 **Secrets written to logs and error reports** — tokens and keys land in debug logs, CI logs and error-tracking tools. (~2)
- [ ] #44 **Leaked keys stay live for weeks** — the app keeps working, so nobody notices. One master key was public for 41 days. (~2)

### 1.5 Storage and file uploads

- [ ] #45 **Public storage buckets** — uploaded files are open to anyone with the link. The AI even recommended making a bucket public because "every company does it". (~4)
- [ ] #46 **Every logged-in user can open every uploaded file** — storage rules are too broad, exposing private documents. (~1)
- [ ] #47 **Uploads that can run as code** — uploaded .js or .html files were used to get around page protections. Unrestricted upload is a common AI-code weakness. (~2)
- [ ] #48 **No size limits on uploads and text input** — huge inputs drive up AI and server costs. (~2)

### 1.6 Abuse, rate limits and runaway bills

- [ ] #49 **No rate limits at all** — nothing slows a bot down. Xint's most common flaw class (93 cases), and only 1 of Tenzai's 15 apps even tried. (~7)
- [ ] #50 **AI features usable as a free AI service ("inference theft")** — open chat or generate endpoints let strangers run the owner's AI model on the owner's bill. (~4)
- [ ] #51 **Email and messaging features open to abuse** — an unauthenticated attacker could send bulk email from one app. Open functions can spam third-party services until the account gets flagged. (~2)
- [ ] #52 **Rate limiter that breaks when the host scales out** — a limiter that worked in one process failed across many serverless copies. (~1)
- [ ] #53 **One credit spent many times** — parallel requests spend the same credit twice (a "race condition"). Repeated webhooks add credits twice. (~2)
- [ ] #54 **AI agents with no step limit** — agent loops, long streams and oversized retrieval keep spending after the user leaves. Prompt injection can trigger them. (~1)

### 1.7 Payments and business rules

- [ ] #55 **Paywall only on screen** — EnrichLead's paywall was page styling that anyone could remove in the browser's dev tools. (~3)
- [ ] #56 **Payment notifications not verified** — the app accepts any "payment succeeded" message (webhook) without checking Stripe's signature, so fakes work. (~3) [Source](https://vibe-eval.com/patterns/stripe-webhook-and-paid-trust/)
- [ ] #57 **"Paid" flag the user can edit** — subscription tier or "isPro" can be written from the browser. In one case, 340 accounts got Pro with no payment. (~3)
- [ ] #58 **Price set by the browser** — the checkout takes the amount from the page, so a user can pay 1 euro for premium. (~2)
- [ ] #59 **Thank-you page taken as proof of payment** — reaching the success page unlocks access even if payment never cleared. (~2)
- [ ] #60 **Negative quantities, prices and balances accepted** — 4 of 5 agents allowed negative orders and 3 of 5 negative prices. In NetSPI's test, the amount owed could go below zero. (~2)

### 1.8 Injection and browser-side attacks

- [ ] #61 **Cross-site scripting (XSS)** — an attacker's script runs in other users' browsers. Veracode: models failed to guard against it 86% of the time. CodeRabbit: 2.74x more likely. Newer agent tests found it rare. (~8)
- [ ] #62 **Half-done security fixes** — after an AI audit, escaping was added in only a few places and a filter was easy to slip past. (~1)
- [ ] #63 **SQL / NoSQL injection** — user text pasted into database queries. VibeEval flagged 23% of apps, while Tenzai, Xint and Invicti found it rare. (~4)
- [ ] #64 **Code and template injection** — user data passed to eval() or into email templates let attackers run commands on the server. (~3)
- [ ] #65 **Unsafe loading of untrusted data** — an AI-written game accepted Python "pickle" data over the network, which allows remote code execution. (~1)
- [ ] #66 **No CSRF protection** — CSRF tricks a logged-in user's browser into sending actions. None of Tenzai's 15 apps had working protection. (~3)
- [ ] #67 **CORS wide open** — CORS decides which other websites may call your API. A wildcard with logins switched on lets any site act as the user. (~7)
- [ ] #68 **Missing security headers and CSP** — headers are short instructions the server sends to the browser, for example "only run scripts from my own site" (CSP) or "don't let other sites frame me". (~8)
- [ ] #69 **A good header grade gives false comfort** — 18 of the 73 apps with IDOR holes scored A+ on a header checker. (~1)
- [ ] #70 **HTTPS not enforced, weak TLS** — traffic can travel unencrypted or with poor encryption settings. (~2)
- [ ] #71 **Redirect and login flows not hardened** — redirects after login can be misused (open redirects). (~1)

### 1.9 Server-side holes

- [ ] #72 **Server fetches any address it is given (SSRF)** — attackers make the server call internal systems for them. All 5 agents in Tenzai's test built this hole. (~3)
- [ ] #73 **Debug mode left on in production** — debug mode let attackers run code (6 of Xint's 23 critical findings). (~1)
- [ ] #74 **Test, health, API-docs and staging pages left public** — public API docs can point an attacker to the hole, and staging sites stay reachable. (~3)
- [ ] #75 **Source maps and framework banners in production** — readable source code and "X-Powered-By" headers show attackers the app's insides. (~2)
- [ ] #76 **Error messages that say too much** — errors show internal details or even credentials. (~2)
- [ ] #77 **Over-broad cloud permissions** — the AI gave a service account a role that could reach far more than the task needed. (~1)

### 1.10 AI features inside the built app

- [ ] #78 **Prompt injection** — user text goes straight into the AI's instructions, so users can make the app's AI leak its prompt or misbehave. Seen in 19 of 100 apps in one scan. (~5)
- [ ] #79 **Open write access used to plant instructions for other AIs** — on Moltbook, anyone could edit posts that AI agents then read. (~1) [Source](https://wiz.io/blog/exposed-moltbook-database-reveals-millions-of-api-keys)
- [ ] #80 **Private chatbot conversations exposed** — chatbot logs with customer names and internal knowledge bases were readable by anyone. (~3)

### 1.11 Publishing, hosting and privacy defaults

- [ ] #81 **Internal tools published to the open web and found by search engines** — staff build apps outside IT review. They sit on the platform's domain and Google can find them. (~4) [Source](https://yro.slashdot.org/story/26/05/08/1731257/thousands-of-vibe-coded-apps-expose-corporate-and-personal-data-on-the-open-web)
- [ ] #82 **Sensitive data collected with no safeguards** — minors' data, ID photos, medical records and bank details are kept without protection. (~3)
- [ ] #83 **Forgotten old data stores** — Tea's leaked data sat in a legacy bucket that was never moved or locked. (~2) [Source](https://simonwillison.net/2025/Jul/26/official-statement-from-tea/)
- [ ] #84 **Platforms put security on the creator** — builders' terms make the person who builds the app responsible for its settings, and a pre-publish scan may be optional to act on. (~3)

### 1.12 How the building process creates holes

- [ ] #85 **Security appears only when you ask for it** — AI tools "only do what's asked of them", and non-experts don't know what to ask. (~5)
- [ ] #86 **"Make it secure" in the prompt is not enforcement** — security hints helped little in the SusVibes benchmark. Asking the AI to review its own work cut insecure code by about half in Databricks' tests. (~4)
- [ ] #87 **AI "fixes" an error by removing the protection** — it switches to the master key, turns off the login check, or makes a bucket public so things work. (~3)
- [ ] #88 **Security gets worse with each round of changes** — after five AI "improvement" rounds, critical flaws rose about 37%. Repeated prompting can quietly drop login checks. (~2)
- [ ] #89 **AI self-audits give false confidence** — NetSPI's app was still exploitable after the AI audited and "fixed" it. People using AI assistants thought their code was safer than it was. (~3)
- [ ] #90 **Can't fix it once attacked** — EnrichLead's founder said the AI "kept breaking other parts" during repairs. Security is hard to add later. (~2)
- [ ] #91 **Announcing "built with AI" invites attackers, and bots arrive within hours** — EnrichLead was attacked two days after a viral post, and Baudr within hours of launch. Bots scan new sites for leaked keys. (~3)

### 1.13 Password reset, email change and magic links

- [ ] #92 **Reset links that never expire and work more than once** — in one test of AI-written reset code, many versions skipped the expiry check and some let the same link be used twice. (~2)
- [ ] #93 **Reset tokens stored readable in the database** — the same test found tokens kept "in plain format", so a database leak makes every open reset link usable. OWASP says to store them scrambled (hashed), the same way as passwords. (~2)
- [ ] #94 **Reset links that point at an attacker's site ("reset poisoning")** — the code builds the link from the site address the browser sent (the "Host header"). An attacker can fake that address, so the victim's reset email links to the attacker's server and hands over the secret token. (~3)
- [ ] #95 **Reset and login emails that point at localhost or the wrong site** — Supabase, the database behind most AI builders, sends reset, confirmation and magic-link emails to `http://localhost:3000` (the developer's own computer) until someone sets the live "Site URL" and the list of allowed return addresses.
  Builder users find this out after launch.
  (~4) [Source](https://supabase.com/docs/guides/troubleshooting/why-am-i-being-redirected-to-the-wrong-url-when-using-auth-redirectto-option-_vqIeO)
- [ ] #96 **Reset token leaks from the page address** — the token sits in the link. Unless the reset page tells the browser not to pass on its address (a "no-referrer" setting), other sites the page loads can receive it. (~1)
- [ ] #97 **Email change with no proof** — asked for a profile page, the AI builds a form that changes the email at once, with no password check, no confirmation link and no notice to the old address.
  Someone with brief access to the account changes the email, resets the password and keeps the account.
  A related flaw: a copy of the email in an editable "profiles" table that the app trusts for resets.
  (~2)
- [ ] #98 **Old magic links stay valid after a resend** — a short expiry alone isn't enough. Each new link should cancel the earlier ones, and failed tries should be counted. (~3)

### 1.14 Logout, sessions and "log out everywhere"

- [ ] #99 **Logout that only hides the screen** — in a test of AI-written logout code, many versions just set an "inactive" flag or deleted the browser's copy of the login. The old login token still opened protected pages. (~3)
- [ ] #100 **No "sign out everywhere" and no device list** — settings pages in AI-built apps almost never include it. Supabase's "local" sign-out leaves other devices logged in, and there's often no limit on how many logins one account can have open at once. (~3) [Source](https://witscode.com/blogs/ai-app-session-handling)
- [ ] #101 **A password change doesn't log the attacker out** — the attacker's session "survives the password change untouched". OWASP's standard asks for a way to end all other sessions after any password change or reset. Related to #390. (~4)
- [ ] #102 **Ended logins keep working for up to an hour** — on Supabase and Firebase, a login token that was already issued stays valid until it expires (about 1 hour). The only exception is when the server checks for cancelled logins before sensitive actions. (~2) [Source](https://axonbuild.com/blog/what-is-active-session-management/)
- [ ] #103 **AI code that breaks refresh-token safety** — a refresh token is the long-lived key that silently renews a login.
  AI code that copies it to a second storage place, or sets the session by hand, makes Supabase think a token was stolen, so users get logged out at random.
  Teams then loosen the protection to stop it.
  (~1) [Source](https://witscode.com/blogs/ai-app-session-handling)

### 1.15 Weak randomness and guessable codes

- [ ] #104 **Ordinary "random" used for secrets** — asked for "a random token", the AI picks the everyday random function, whose output can be predicted. Examples: Math.random() for a session ID, random.randint for a reset token, or a standard ID (uuid4) where a long secret was needed. (~3)
- [ ] #105 **Short IDs made with Math.random().toString(36)** — in OX Security's test, Cursor generated this for a payment's transaction ID. IDs made this way are short and guessable. (~1) [Source](https://www.ox.security/blog/crush-testing-cursor-does-coding-on-autopilot-mean-security-on-standby/)
- [ ] #106 **The same fixed "seed" (42) in every app** — a seed is the starting number for a random sequence. 42 has become "a very common seed number in AI-generated code", and with a known seed, every 6-digit code the app will issue can be worked out in advance. (~1)
- [ ] #107 **Guessable invite, recovery and download codes** — codes for invites, account recovery, private meeting rooms, referral offers and file downloads can be guessed if they are short or count upwards. AI tends to number records 1, 2, 3 by default. (~3)

### 1.16 Redirects and "Sign in with Google" (OAuth) logins

- [ ] #108 **Half-fixed redirect checks** — checking that an address "starts with" your domain lets `app.example.com.evil.com` through. Values like `//evil.com`, `/\evil.com` or a hidden tab character also slip past simple checks. (~3)
- [ ] #109 **Login token handed to the redirect target** — a login token attached to a redirect address goes to whoever a crafted link points at. Never pass tokens in an address. (~1)
- [ ] #110 **Allowed-address lists with broad wildcards** — an entry like `https://*.vercel.app/**` matches every project anyone deploys there. A sign-in link can then deliver the login to an attacker's site. (~4)
- [ ] #111 **The OAuth "state" check missing or fake** — "state" is a one-time random value that proves a "Sign in with Google" reply belongs to the person who started it.
  Without it, an attacker can log a victim into the attacker's account, or link the attacker's Google login to the victim's account.
  Snyk found six such flaws in 2025-26, several in AI products (not shown to be AI-written).
  Auth0 warns that AI tools hand out "security" code "with high confidence".
  (~3) [Source](https://labs.snyk.io/resources/OAuth-mistake-takeover-part-two/)

### 1.17 Unicode tricks in accounts

- [ ] #112 **Lookalike letters that redirect a password reset** — at GitHub, an email typed with a Turkish dotless "ı" was turned into capitals, matched the victim's address, and the reset went to the attacker's inbox. The fix is to send resets only to the address stored on the account. (~2) [Source](https://dev.to/jagracey/hacking-github-s-auth-with-unicode-s-turkish-dotless-i-460n)
- [ ] #113 **Usernames unique only as typed** — names that look the same but use different hidden character codes create lookalike accounts for impersonation. Tidying ("normalising") names at login but not at sign-up can allow account takeover. (~4)

### 1.18 Audit trails inside the built app

- [ ] #114 **AI doesn't build an audit trail unless asked** — AI code generators don't add app-level records of who did what, "because no one asks them to". So you can't answer a customer asking who exported their data. (~1)
- [ ] #115 **Admin changes, exports and support access not logged** — enterprise reviewers ask first for role changes (who, before and after), data exports, logins, API keys and staff "log in as user" access. A missing event can delay a deal by a week. (~1)
- [ ] #116 **AI agents and background jobs act without a name** — actions by service accounts, webhooks, scheduled jobs and AI agents should record both the person who delegated and the identity that acted. (~1)
- [ ] #117 **Logs you can't export or keep** — enterprise buyers expect to export logs or stream them to their own security tools, with admin-only access. Builders' own audit logs show the pattern. (~1)
