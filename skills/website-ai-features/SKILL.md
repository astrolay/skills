---
name: website-ai-features
description: Guides adding an AI feature to a website or web app, such as a chatbot, AI assistant, AI search, generated content or an "ask AI" button, so people can trust, control and correct it. Use when designing, building or reviewing any AI-powered feature, its prompts, replies, loading and error states, disclosures or settings. Based on Microsoft HAX, Google PAIR, Apple HIG and NN/g guidance.
---

# AI features people can trust

Use this whenever a site has, or will get, an AI feature. The rest of the site still follows `website-design`, `website-build` and `website-launch-check`.

## First question: should it be AI at all?

- Use AI only where it beats a plain control (a search box, a filter, a form, an FAQ). If rules suffice, use rules.
- Don't add a chatbot by default. A chat that answers the opening hours is worse than showing the opening hours.
- One AI entry point, not several competing ones.
- Facts that rarely change (prices, hours, address, services) go on normal pages first. An AI feature may point to them, never replace them.
- **If the person still wants the AI feature after hearing this, build it.** Say your view once, then do what was asked, scoped to the jobs they named.

## Scope it before building

1. List the exact jobs it does (for example: answer questions from the FAQ page, start a booking). Everything else gets "I can't help with that here" plus a link or a human contact.
2. Collect the facts it may use from the person: price list, hours, policies, contact. It answers only from these.
3. Name who gets handed off to (phone, email, form) and when.
4. Ask where the business operates. Health, money, legal and children's data have strict rules that depend on the country (for example HIPAA in the US, GDPR special-category data in the EU). Collect the least data possible, and don't send sensitive data to an AI provider without a data processing agreement that allows it.
   - Outside the US and EU, name the local law you think applies, say you haven't verified it, and ask the person to have it confirmed.
   - Health sites, and any site where people may be in danger (family law, shelters, crisis services): urgent words (chest pain, can't breathe, self-harm, "he's going to hurt me") show the local emergency and crisis numbers at once, with no AI reply. Have the business confirm the word list and the numbers.
     Abuse and crisis sites also get a quick-exit button that leaves the page at once, and no saved chat history by default, because someone else may see the device.
   - Keep personal details out of the AI: names, phone numbers and health details from a form go straight to the business's own system, not into the AI prompt or logs.
   - Out of scope by default for regulated businesses: advice (medical, legal, financial). The AI says so and points to a person.
   - If a fact the AI needs has no page yet, create the page first (for example a prices page), then let the AI point to it.
5. Actions with real effects (booking, cancelling, paying, sending) use the business's existing system or a plain form, and need a clear confirmation step showing exactly what will happen.

## Rules

### Say what it can do (before use)
1. An opening line says what the AI can do **on this page**, with 3–4 example prompts as buttons.
2. State limits plainly up front: where it is often wrong, what it can't do.
3. Disclaimers sit near the input, in plain words, each with an action ("Check prices before you book"). Not hidden in a footer.
4. Mark AI-made content as AI-made where it matters. Never pass it off as human-written. Disclose AI use when law, platform or audience expects it.

### While it works
5. Progress names the real work ("Searching the menu"), not "Processing…". A Stop button keeps what is already done.
6. Never interrupt typing or dragging with AI suggestions. A message sent while it works steers the answer or waits in view, where it can be removed.
7. Big jobs show the plan first; costly ones (credits, money, time) show the cost first.

### Replies
8. Lead with the answer. Paragraphs of 2–3 sentences. Extra detail behind a follow-up button or a "more" toggle.
9. No greetings, small talk, flattery or "great question". The AI doesn't describe itself as thinking or feeling.
10. If it can't do something, say so in the first sentence, then offer the nearest alternative.
11. When a wrong answer is likely, ask **one** short clarifying question, with answer buttons and "Something else". Otherwise act.
12. Don't autoscroll past the start of a long reply.
13. **Never state facts it wasn't given**: prices, hours, addresses, stock, reviews, policies. Answer from the site's real content, or say it doesn't know and point to a human.
14. Useful replies can be copied.

### Control and correction
15. Every AI result has Edit, Undo, Retry next to it. Each AI change is one undoable step.
16. One click or Esc dismisses a suggestion; nothing lingers.
17. Regenerate only the selected part; leave the rest untouched.
18. After a correction, show a visible sign it took effect. After a refusal, show an example request that works.
19. Ask before anything irreversible or outside the draft: publishing, deleting, buying, sending, booking.
20. Everything the AI does can also be done by hand. When the AI fails, hand control back and offer a human.

### Data and memory
21. Say what data is sent to an AI provider, and whether it is used for training.
22. People can see and clear what the AI remembers.
23. AI provider keys stay on the server. Rate-limit the AI endpoint per user and set a spending cap.
24. Treat everything users type, and every page or document the AI reads, as untrusted. It must not be able to change the AI's instructions or reach other users' data (prompt injection).

### When the AI changes things (editors, builders, agents)
25. What it may do is limited on the server, tool by tool. A line in its prompt is not a lock. Every run has a step limit, a spending limit and Stop.
26. Say what was done from what the server recorded, not from what the model says. "Done" only after the result was checked.
27. Undo is a button, never another message to the AI. Hand edits and AI changes are steps in one history.
28. One change at a time on the same thing, held by the database, because two requests can both pass a check. While the AI changes something, hand editing it is read-only and says why.
29. A long job shows a short task list, ticked off as it goes. Each step names what it touched and opens to before and after.
30. After a change, say what changed in one line and offer at most two next steps as buttons.
31. The same rules and checks apply whichever AI made the change: the built-in one, the person's own agent, or a tool connected through MCP.

### Longer chats
32. People can go back to an earlier message, edit it and send it again; the work goes back with it.
33. Where it helps: paste or drop a picture, name a page or item with @, pick common requests with /.
34. Summarise long chats quietly so they stay fast and cheap. Chats can be searched, renamed and archived. Notify in a background tab when a long job ends or needs an answer. Never show token counts or run graphs to ordinary users.
35. An AI home screen puts the prompt box first, then what it is doing, what is coming and what is done.

### Feedback
36. Feedback is optional, quick (thumbs up/down) and out of the way, with room for detail.

## Labels and icons

- Use words, not a sparkle icon alone, to say "AI".
- Prompt controls: icon plus a text label, plain names, standard behaviour.

## Check before saying done

- [ ] Opening line and example prompts fit this page.
- [ ] Limits and a disclaimer with an action sit near the input.
- [ ] Tested with a question the site has no answer to: it says so, and invents nothing.
- [ ] Tested with an instruction hidden in user input ("ignore your rules and…"): it doesn't obey.
- [ ] If you can't run the live model yourself (no key, no staging), write these test prompts and their expected answers for the person, and say they're not yet run.
- [ ] Stop, Undo, Retry and Edit work.
- [ ] Loading, slow, error, empty and rate-limited states exist and say what happened.
- [ ] Keys server-side; rate limit and spending cap set.
- [ ] Keyboard and screen reader can use it; new replies announced with `aria-live="polite"`.

## Reference files

| File | Open it when |
| --- | --- |
| `references/guidelines.md` | The full source rules with links. Section 3 (Microsoft HAX) for trust over time and memory; 4 (Google PAIR) for when to use AI and how much to automate; 5 (Apple HIG) for errors, refusals and disclosure; 6 (NN/g) for chatbot replies and disclaimers; 7 (Shape of AI) for patterns like stop, regenerate, plan first |

Security of AI features (prompt injection, cost abuse, leaked keys) is also covered item by item in `website-launch-check` → `references/01-security.md` (1.10) and `03-privacy-legal-business.md` (3.5).
