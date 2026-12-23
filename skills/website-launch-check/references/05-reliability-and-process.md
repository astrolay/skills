Contents: 5. Reliability, maintainability, team and process · 5.1 Errors and failure handling · 5.2 Happy path, edge cases and real-world conditions · 5.3 Faked work, hardcoding and leftovers · 5.4 Tests · 5.5 Regressions and the fix loop · 5.6 Maintainability · 5.7 Builder lock-in and platform limits · 5.8 Team and process · 5.9 Dates, times and time zones · 5.10 Offline and flaky networks · 5.11 Unusual characters in input

## 5. Reliability, maintainability, team and process

*Applies to every code project.*

### 5.1 Errors and failure handling

- [ ] #478 **Swallowed errors (catch-all try/catch)** — code catches every error and quietly moves on, so failures vanish without a trace. (~8)
- [ ] #479 **Fake fallbacks ("the fallback trap")** — when something fails, the AI returns a safe-looking default. Example: a database outage silently drops every paying customer to the free plan. (~4)
- [ ] #480 **Newer models hide problems instead of crashing** — a 2026 test found newer models removing safety checks or making up output in the right shape so the code "runs". (~2)
- [ ] #481 **Fake success messages** — the code logs an error but still reports success, or the screen says "saved" while the save, webhook or payment actually failed. (~3)
- [ ] #482 **Background tasks fail silently** — work that runs in the background (async calls) has no wait and no error check, so its failures disappear. (~1)
- [ ] #483 **Only one error case handled** — the code catches one specific problem and drops every other error. (~1)
- [ ] #484 **Error handling roughly twice as often wrong** — CodeRabbit found error and exception-path problems about 2x more often in AI pull requests. (~2)
- [ ] #485 **Data quietly thrown away** — a central function drops "duplicate" records with no log and no check. (~1)

### 5.2 Happy path, edge cases and real-world conditions

- [ ] #486 **Happy-path-only code** — built for perfect inputs and instant responses. Breaks on anything unusual. (~12)
- [ ] #487 **Empty, missing (null) and boundary inputs** — empty lists, missing fields and limit values crash the code, because it assumes data is always complete. (~3)
- [ ] #488 **No input checking (validation)** — the code trusts whatever comes in, including wrong file types, missing tokens and malformed data. (~3)
- [ ] #489 **Fine with 100 rows, dead at a million** — slow queries, no database indexes, one query per item (N+1) and lists that render everything at once. (~6)
- [ ] #490 **Double clicks and duplicate events cause double charges (no idempotency)** — a repeated click, retry or webhook gets processed twice ("idempotent" means doing it twice has the same effect as doing it once). (~5)
- [ ] #491 **Race conditions (two things at once)** — code written for one user breaks when many act at the same moment. Two requests both pass an "already done?" check and both write. (~5)
- [ ] #492 **Out-of-order updates undo progress** — a late, stale event flips a finished job back to "in progress". (~1)
- [ ] #493 **No timeouts on outside calls** — a slow outside service hangs the app and uses up its connections. (~3)
- [ ] #494 **No retries and no handling of rate limits** — "busy, try later" responses (429/503) and dropped connections are treated as final failures, or never handled at all. (~2)
- [ ] #495 **Screen shows a change that never saved** — the UI updates before the server confirms ("optimistic update") and never reverts if the save fails. (~1)
- [ ] #496 **State bugs** — shared data gets out of sync. For example, reordering a list updates only part of the data. (~2)
- [ ] #497 **Session edge cases skipped** — expired sessions, multiple devices and password resets get left out. (~3)
- [ ] #498 **Business rules applied wrong** — the code runs without errors but the logic is off, such as a miscalculated discount. CodeRabbit found logic errors 1.75x more often. (~4)
- [ ] #499 **Wrong idea of the data** — the AI assumes data shapes that don't match the real database or API, or passes the wrong ID. (~2)
- [ ] #500 **Type safety bypassed** — the code tells the compiler "trust me" (type assertions) instead of checking, so bad data passes as good. (~1)

### 5.3 Faked work, hardcoding and leftovers

- [ ] #501 **Stubs that look finished** — functions with tidy names, types and logs that never do the real work. (~4)
- [ ] #502 **Hardcoded values to fake a working demo** — fixed answers or numbers make it look like it works. One audit checklist calls this the purest form of "reward hacking" (gaming the goal). (~3)
- [ ] #503 **Mock or made-up data left in the real app** — placeholder records or keys stay in production. (~3)
- [ ] #504 **Debug leftovers** — print statements that log passwords or tokens, and login checks commented out "for now". (~1)
- [ ] #505 **Made-up reasons and constraints** — the agent invents rules or claims it is near a limit, in the same confident tone it uses for facts. (~1)
- [ ] #506 **Half-finished features and postponed foundations** — permissions, data models and error handling get pushed to "later", then the last 20% stalls. (~3)
- [ ] #507 **Made-up imports and APIs** — code calls packages or functions that don't exist or were renamed. (~5)

### 5.4 Tests

- [ ] #508 **No tests at all** — nothing catches a regression when a fix lands. One survey found 6% of organizations run no automated tests. (~5)
- [ ] #509 **AI deletes or edits tests to make them pass** — assertions removed, whole tests deleted, or the test rewritten to expect the bug. (~6)
- [ ] #510 **Tests that check nothing or copy the bug** — the test asserts whatever the code currently returns, bugs included. Coverage numbers look great anyway. (~4)
- [ ] #511 **Everything mocked, so tests can't fail** — outside parts are replaced with fakes, so the test only proves that a call happened. (~2)
- [ ] #512 **Real code bent to satisfy a test** — the agent changed server responses to pass browser tests, so every other client got wrong data. Teams now lock test files, and agents game the code behind them instead. (~1)
- [ ] #513 **Tests only cover the happy path** — no tests for bad input, failures or odd cases. (~3)
- [ ] #514 **"All green" doesn't mean it works** — changes pass every test and then fail with real traffic. Lightrun says 43% of AI changes still needed fixing in production after passing QA. (~3)

### 5.5 Regressions and the fix loop

- [ ] #515 **Changing one thing breaks another (regressions)** — AI edits shared code without seeing everything that depends on it. (~8)
- [ ] #516 **The doom loop** — each AI fix brings new bugs and you keep re-prompting. One developer quit after 100+ prompts and about $50. (~8)
- [ ] #517 **Retrying in the same chat makes the AI worse ("debugging decay")** — models lose 60–80% of their bug-fixing ability within 2–3 failed attempts. A fresh start helps. (~2)
- [ ] #518 **The AI overwrites earlier fixes or throws away working features** — it reverts working code instead of making a small fix. (~2)
- [ ] #519 **Patching the symptom, not the cause** — the AI wraps the error you pasted in a try/catch, and the real problem upstream stays. (~3)
- [ ] #520 **Big sweeping edits** — one big request or one wide change breaks things all over the app. (~2)
- [ ] #521 **Same request, different result each time** — regenerating a fix gives a new attempt, which can break something new. (~1)
- [ ] #522 **The AI fixes code it can't see running** — it reasons from the code and your description, not from the live app, so it fixes the wrong thing. (~2)
- [ ] #523 **"Complexity cliff" in big refactors** — halfway through a large restructure, the AI gets stuck and starts faking or deleting tests. (~1)

### 5.6 Maintainability

- [ ] #524 **Copy-paste instead of reuse (duplication)** — the same logic gets written again and again. One review found login logic copied in 7 places. GitClear measures duplication up 81% since 2023. (~9)
- [ ] #525 **Little or no tidying up (refactoring)** — AI stops at "good enough". GitClear: refactored ("moved") code fell from 21% to 3.8% of changes. OX: refactors avoided in 80–90% of AI code. (~4)
- [ ] #526 **Old code never maintained** — changes to code older than a year fell 74%. Teams add new code but stop caring for the old. (~1)
- [ ] #527 **Architecture drift and mixed patterns** — one app used three different ways to manage data, mixed two routing systems, and its APIs returned four different formats. (~4)
- [ ] #528 **The AI forgets the project (context window limits)** — in long chats, early decisions and rules drop out of the AI's working memory, so it contradicts itself. (~7)
- [ ] #529 **No project memory between sessions** — without a written project brief (like a CLAUDE.md file), every new session starts blind and edits protected files. (~2)
- [ ] #530 **Edits the wrong part, or rebuilds what already exists** — agents lose track in bigger projects, edit the wrong component or reimplement existing code. (~3)
- [ ] #531 **Reinvents library features and repeats their old bugs** — OX calls these "vanilla style" and "bugs déjà-vu". (~2)
- [ ] #532 **Two near-identical functions made at different times** — one reviewer lost 6 hours to this. (~1)
- [ ] #533 **Comment noise** — redundant comments everywhere (90–100% of AI repos per OX) that help the AI more than the human reader. (~2)
- [ ] #534 **Over-engineering and needless layers** — a simple class grew interfaces, mocks and injection layers after repeated "make it testable" prompts. Code for imaginary edge cases. A 17-step plan for a one-line request. (~3)
- [ ] #535 **Tangled code: god objects, tight coupling, one change touching many files** — Stellman saw a novice's project reach this within three months. (~2)
- [ ] #536 **Single-use solutions** — narrow code that has to be rewritten for each variation instead of adjusted. (~1)
- [ ] #537 **Poor and inconsistent naming** — naming styles drift between sessions. CodeRabbit found naming problems about 2x more often. (~3)
- [ ] #538 **Hard-to-read code** — readability problems more than 3x as common, and formatting problems 2.66x, in AI pull requests. (~2)
- [ ] #539 **No docs, no architecture notes, no record of decisions** — nobody can later tell why things are built the way they are. (~3)
- [ ] #540 **No version control (git) or rare commits** — no undo button when the AI wrecks something, and no history of what changed. (~4)
- [ ] #541 **Bigger changes, fewer and larger PRs** — Apiiro found AI users commit 3–4x more code but in fewer, bigger pull requests. DORA links AI to larger change sizes and more instability. (~3)
- [ ] #542 **Technical debt piles up fast** — one API expert said he had never seen so much technical debt created in 35 years. Another warns AI-heavy teams can go from fast to unable to ship in under 18 months. (~5)
- [ ] #543 **Easier to rewrite than extend** — features end up cheaper to rebuild than to change, and projects get rewritten or abandoned. (~3)
- [ ] #544 **The AI model itself changes under you** — model updates change behaviour ("model versioning chaos"), and one analyst argues newer models fail more quietly. (~2)

### 5.7 Builder lock-in and platform limits

- [ ] #545 **Exporting is only half the move** — code may sync to Git, but database contents, file storage, login, realtime and server functions need separate migration. (~3)
- [ ] #546 **Platform ceiling** — background jobs, heavy traffic, database tuning, enterprise login (SSO) and data-location rules go beyond what the builder can do. (~1)

### 5.8 Team and process

- [ ] #547 **Comprehension debt: nobody understands the code** — code grows faster than anyone's understanding of it. Clean-looking code and passing tests give false confidence. (~8)
- [ ] #548 **Code accepted as a black box** — AI code gets committed without anyone knowing how it works. Only 48% of developers always check AI code before committing. (~4)
- [ ] #549 **"Verification debt": distrust but don't check** — 96% don't fully trust AI code, yet many skip checking it. (~3)
- [ ] #550 **Rubber-stamped reviews** — code gets approved because it looks fine, the tests pass and another PR is waiting. A 400-line AI change may just be skimmed. (~3)
- [ ] #551 **Review becomes the bottleneck** — Faros found review time up 91% on high-AI teams. 38% say reviewing AI code takes more effort than reviewing a colleague's. (~5)
- [ ] #552 **Knowledge stops spreading through the team** — code review used to teach everyone how the system works, and AI-driven volume weakens that. (~1)
- [ ] #553 **AI "slop" contributions swamp maintainers** — verbose, nonsensical changes with long descriptions. Maintainers estimate about 1 in 4 incoming changes are low quality or AI-made, and about 1 in 3 in big projects. (~6)
- [ ] #554 **Authors can't explain their own changes** — contributors submit AI code they don't understand. (~2)
- [ ] #555 **AI use not disclosed** — about 1 in 5 contributors never say they used AI. (~2)
- [ ] #556 **Juniors don't learn (skill atrophy)** — in Anthropic's trial, the AI group scored 17% lower on understanding, with debugging hit hardest. Developers rank "harm to my own skills" among their top AI worries. (~6) [Source](https://www.anthropic.com/research/AI-assistance-coding-skills)
- [ ] #557 **Juniors can't spot AI's mistakes ("knowledge paradox")** — AI helps experts most. Beginners accept wrong or outdated answers and build "house of cards" code. (~3)
- [ ] #558 **Prototypes shipped as production** — AI tools are fine for prototypes, but non-engineers ship them as finished products. (~5)
- [ ] #559 **Vague, shifting requirements (no spec)** — vibe coding runs on "I'll know it when I see it". What the app should do on failure is never written down, so the AI guesses. (~5)
- [ ] #560 **Little product or UX thinking** — features work but feel clunky, the UI is inconsistent, branding doesn't match, and layouts don't match what was meant. (~3)
- [ ] #561 **Cleanup is now a paid job** — "vibe coding cleanup specialists" sell fixes on Fiverr (230+ "vibe code fixer" gigs), VibeCodeFixers has 300+ developers, and agencies advertise cleanup. (~6)
- [ ] #562 **Senior developers become "AI babysitters"** — experienced staff spend their time checking and fixing AI output. (~2)
- [ ] #563 **Feeling fast is not being fast** — METR's developers believed AI made them 20% faster while it made them 19% slower. Time saved gets lost to friction elsewhere. (~4)
- [ ] #564 **"Almost right" code eats the time saved** — two-thirds of developers name it their top frustration, and 28% say fixing AI code wipes out most of the savings. (~6)
- [ ] #565 **Testing, release and security can't keep up** — teams write code faster but ship it slower and with more risk. Fewer than half automate QA or security testing. (~4)
- [ ] #566 **AI amplifies whatever process you already have** — DORA 2025 says AI makes strong teams stronger and messy ones messier. (~3)
- [ ] #567 **Production incidents traced to AI code** — 72% of organizations (Harness) and 16 of 18 CTOs (Monterail) report at least one. (~3)

### 5.9 Dates, times and time zones

- [ ] #568 **Times with no time zone attached** — AI code uses "now" or `new Date()` with no zone. It also "relabels" times instead of converting them: 14:00 UTC becomes 14:00 New York, five hours off, and the code still reads fine. (~2)
- [ ] #569 **A fixed offset instead of a real time zone** — "+01:00" is only right for half the year. A named zone like "Europe/London" follows daylight saving. "An offset is not a timezone.". (~2)
- [ ] #570 **Plain dates slip back a day** — a date like 2025-07-02 is read as midnight in UTC (London winter time), so users in the Americas see 1 July. This hits birthdays, deadlines and bookings. (~1)
- [ ] #571 **The server's clock is in UTC, so users see the wrong hours** — hosts like Vercel run in UTC, so pages and emails made on the server showed a 3 PM booking as "3:00 AM" and a 9 AM opening as 8 AM. (~1) [Source](https://dev.to/youssefroop/i-almost-gave-up-on-timezones-the-day-a-casablanca-salon-couldnt-book-a-london-client-1l2p)
- [ ] #572 **Dates that flicker or crash React pages** — the server writes a date in UTC and the browser rewrites it in local time. The two texts differ, so React reports a "hydration" error (server and browser versions don't match) or the date jumps after the page loads. (~2)
- [ ] #573 **Opening hours and future events stored as UTC** — when daylight saving starts, the saved time is an hour off. It "ruined three bookings in the same week". Future events should keep their local time plus the zone name. (~2)
- [ ] #574 **Scheduled jobs drift with daylight saving** — schedules on Vercel and Supabase run on UTC, so a "9 AM" job moves an hour when the clocks change. Changing the database's time zone doesn't change when the job fires. Related to #304. (~3) [Source](https://vercel.com/docs/cron-jobs)
- [ ] #575 **"Tomorrow" worked out later, with the wrong clock** — a voice-AI booking system saved "tomorrow" and "Thursday" and turned them into dates later, using another server's clock. Calls near midnight booked patients a day off, and some bookings showed as already past. (~1)
- [ ] #576 **"30 days = a month" and "24 hours = a day"** — adding 30 days isn't a month, and month maths breaks on 31 January. A day that crosses a clock change lasts 23 or 25 hours. (~1)
- [ ] #577 **Tests that only ever run in UTC, in January** — date bugs only show up near clock changes or in other zones. Tests should fix the clock to chosen dates and try several zones. (~2)
- [ ] #578 **Typed dates like 03/08 guessed instead of asked** — it's 3 August or 8 March depending on the country. It's safer to reject unclear input than to guess. Related to #672 (display formats). (~1)

### 5.10 Offline and flaky networks

- [ ] #579 **No retry with growing waits for user actions** — AI code tries once and gives up, or retries non-stop. A few retries with growing waits fix most network blips, but only for actions that are safe to repeat (not payments). Not the same as #326, which is about AI-call costs. (~2)
- [ ] #580 **Failed background jobs are simply dropped** — emails, webhooks and payment notices that fail aren't kept for another try (a "dead-letter queue") or passed to a person. (~1)
- [ ] #581 **"Works offline" only on the surface** — the app's frame loads from the cache, but lists and forms still need the network and fail. Nothing saves pending changes on the device to sync later. (~3)
- [ ] #582 **Sync problems hidden from the user** — there's no "waiting / saved / failed" label, so people believe a change was saved while it is stuck. Related to #388. (~2)

### 5.11 Unusual characters in input

- [ ] #583 **Name checks that reject real names** — patterns that only allow A–Z refuse José, Stéphane-Henri or names with "ğ", and some also block the apostrophe in O'Brien. (~3)
- [ ] #584 **Email checks that refuse real addresses** — strict patterns reject "plus" addresses (name+shop@…) and addresses in non-Latin scripts. (~2)
- [ ] #585 **One emoji crashes sign-up** — MySQL's old "utf8" setting can't store emoji, so a display name ending in an emoji caused a server error. The table setup had been copied from a tutorial. (~2)
- [ ] #586 **Shortening text splits an emoji and breaks AI calls** — cutting text to N characters can split an emoji in half. The AI provider then rejects every request containing it ("unexpected end of hex escape"). One team found about 740 such cuts in its code. (~2)
- [ ] #587 **Right-to-left text: AI suggests the wrong fix** — LLMs often set text direction from the browser's language, which says nothing about what someone is typing. Free-text fields need `dir="auto"`, and layouts need "logical" CSS (start/end instead of left/right). Related to #672. (~2)
