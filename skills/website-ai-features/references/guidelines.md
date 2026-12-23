# Guidelines for AI features

Contents: Sources · 3. Microsoft HAX · 4. Google PAIR · 5. Apple HIG · 6. NN/g · 7. Shape of AI

## Sources (read 2026-12-20)

- Microsoft HAX, 18 guidelines: https://www.microsoft.com/en-us/haxtoolkit/library/
- Google PAIR People + AI Guidebook: https://pair.withgoogle.com/guidebook-v2/patterns (updated 2021-05-18)
- Apple HIG, Generative AI: https://developer.apple.com/design/human-interface-guidelines/generative-ai (changed 2026-06-08)
- NN/g, 10 guidelines for site AI chatbots (2026-04-24): https://www.nngroup.com/articles/ai-chatbots-design-guidelines/
- NN/g, Less chat, more answer (2026-04-17): https://www.nngroup.com/articles/less-chat-more-answer/
- NN/g, Explainable AI in chat interfaces (2025-12-12): https://www.nngroup.com/articles/explainable-ai/
- NN/g, PACED: when to disclose AI use (2026-09-25): https://www.nngroup.com/articles/disclose-ai-paced/
- NN/g, Prompt controls in GenAI chatbots (2024-08-02): https://www.nngroup.com/articles/prompt-controls-genai/
- NN/g, AI chat is not (always) the answer (2024-03-01): https://www.nngroup.com/articles/ai-chat-not-the-answer/
- NN/g, Designing AI products study guide (2026-09-18): https://www.nngroup.com/articles/designing-ai-study-guide/
- Shape of AI patterns: https://www.shapeof.ai/


## 3. Microsoft HAX (18 guidelines)

Initially
- G1 Say what the AI can do: an opening line and suggestions for the current screen.
- G2 Say how well it does it: where it is often wrong (facts about the business, images).

During
- G3 Time it to context: never interrupt typing or a drag with AI offers.
- G4 Show what fits the current task (the selected section, the open page).
- G5 Match social norms: tone fits the audience, no flattery.
- G6 Avoid stereotypes in copy and images it makes.

When wrong
- G7 Easy to call: one shortcut and one place to ask.
- G8 Easy to dismiss: one click or Esc removes a suggestion, nothing lingers.
- G9 Easy to correct: edit, undo, retry next to the result.
- G10 When unsure, ask one short question or narrow the job, don't guess big.
- G11 Say why: what it changed and on what basis, on request.

Over time
- G12 Remember recent turns; the person can refer back ("make it like the last one").
- G13 Learn from what the person keeps and undoes.
- G14 Change behaviour cautiously; no sudden shifts in style between sessions.
- G15 Ask for fine-grained feedback in normal use (keep, undo, thumbs).
- G16 Show how an action changes future behaviour ("Saved as your style").
- G17 Global controls: what the AI may change, what it remembers.
- G18 Tell people when the AI's abilities change.

## 4. Google PAIR Guidebook

- Use AI only where it beats a plain control; rule-based where rules suffice.
- Plan for each kind of error and how it is fixed before shipping.
- Say what data is used and why; let people change it.
- Automate more when stakes are low (copy edits), less when high (publish, delete, domain, billing).
- Start with low automation and raise it as people trust it.
- Make it safe to explore: early actions are reversible, before asking for data.
- Anchor on familiar patterns (familiar editor controls, not a novel AI-only UI).
- Explain the benefit, not the model.
- Explain enough for the moment, not everything; deeper help lives elsewhere.
- Set expectations: what it can't do, stated plainly.
- Show confidence only if people can use it; otherwise don't.
- Let people review, approve and override what the AI did.
- When automation fails, hand control back smoothly (the person edits directly) and offer a human.

## 5. Apple HIG, Generative AI

- Keep people in control: dismiss unwanted output, revert or retry any change.
- Mark where AI is used; never pass AI content off as human-made.
- The product works without the AI: every AI change can also be made by hand in the normal interface.
- State limits up front and why a weak result happened.
- Offer varied example prompts.
- Say plainly that AI content may contain errors; never let it state facts it doesn't have (hours, prices, addresses, reviews).
- Ask before irreversible or costly actions done for the person (publish, delete, buy, send).
- Edit, Undo, Retry and Adjust sit next to the generated result; a correction gives a visible signal it took.
- When a request is refused or fails, coach toward a better request with an example.
- Progress text says what is happening ("Writing the menu section"), not "Processing…".
- Offer distinct alternatives when intent is unclear (two or three versions to pick).
- Feedback on output is optional, quick (thumbs) and out of the way, with room for detail.
- Tell people what is sent to a server and whether it trains a model.
- Keep the model swappable behind the same UI.

## 6. NN/g on AI and chat (2024–2026)

- Don't add chat by default; use it only where it beats a direct control.
- One AI entry point, not several competing ones.
- AI chat reachable from every screen, conversation kept across screens.
- Opening message says what it can do here, tailored to the screen.
- Suggested prompts and follow-ups are buttons.
- No small talk, greetings or "great question".
- Lead with the answer; paragraphs 2–3 sentences; extra detail behind follow-ups.
- State a limitation in the first sentence, then the nearest alternative.
- Ask clarifying questions only when a wrong answer is likely.
- Don't autoscroll to the end of a long reply; keep its start in view.
- Long streamed replies overwhelm; keep them short.
- Collapse long detail (progressive disclosure).
- Chat panel can be resized.
- Useful replies can be copied or saved.
- Disclaimers sit near the input, in plain words, each with an action ("Check prices before you publish").
- Neutral wording; the AI doesn't describe itself as thinking or feeling.
- Shown reasoning is not proof; don't present it as certain.
- Prompt controls: icon plus text label, plain names, grouped, standard behaviour.
- Sparkle icon alone doesn't say "AI"; use words.
- Disclose AI use when law, platform or audience expects it, or when AI made most of the content (PACED).

## 7. Shape of AI patterns that fit

- Suggestions and examples answer the blank input box.
- Inline action: ask about the selected section in place.
- Inpainting: regenerate only the selected part, leave the rest.
- Regenerate without retyping.
- Action plan: for big jobs, show the steps before running them.
- Controls: a Stop button while it works, and stopping keeps what was done.
- Cost estimate shown before a costly action (credits, time).
- Variations: compare and pick.
- Draft mode: changes stay unpublished until the person publishes.
- Branches/footprints: each AI change is a step in history the person can go back to.
- Memory: the person can see and delete what the AI remembers.
- Verification: the person confirms before the AI acts on anything outside the draft.
- Disclosure: AI-made content is marked as such where it matters.
