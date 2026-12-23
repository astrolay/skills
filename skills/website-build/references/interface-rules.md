# Web interface rules

Contents: Interactions · Animation · Layout · Content · Forms · Performance · Design · Copy

Source: Vercel Web Interface Guidelines (https://vercel.com/design/guidelines), a living list. Where it differs from a project's own rules, the project wins. Known differences people often choose: sentence case instead of Vercel's Title Case in product UI; WCAG 2 contrast as the pass mark instead of APCA (see `accessibility.md`).

Interactions
- Every flow works by keyboard and follows the WAI-ARIA pattern for its widget.
- Focus ring visible on every focusable thing; `:focus-visible`, `:focus-within` for groups; sticky bars never cover it.
- Hit area at least 24 px, even when the drawn target is smaller.
- Never disable zoom.
- Never block paste.
- Loading button keeps its label and adds a spinner.
- A spinner waits about 300 ms before showing, then stays at least 500 ms.
- State that matters lives in the URL: selected page, panel, tab, filter (refresh and Back keep it).
- Optimistic update rolls back or offers Undo on failure.
- Menu items that open more input end in "…" ("Rename…"); so do running labels ("Saving…").
- Destructive actions confirm or offer Undo.
- Back and Forward restore scroll position.
- Autofocus at most one primary input on desktop (for example a search box), never more.
- Anything that looks pressable is pressable; no dead zones.
- While dragging: no text selection, and the dragged thing is `inert` so hover effects don't fire.
- Every drag, pinch or path gesture also has a click and a keyboard way.
- Navigation uses real links so Cmd-click, middle-click and right-click work.
- Notices and result counts use polite `aria-live`. Field errors are tied to their field with `aria-describedby`, and focus moves to the first one on submit.
- Shortcuts work on non-QWERTY layouts and show the platform's symbols (⌘ on Mac, Ctrl on Windows).
- First tooltip in a group waits; neighbours then show at once.
- Modals, drawers and scroll panels use `overscroll-behavior: contain`, so scrolling them never scrolls the page behind.
- On fine pointers set `overscroll-behavior: none` on `<html>` to stop the page rubber-banding.
- Inputs keep focus and value after hydration.

Animation
- Honour `prefers-reduced-motion`.
- Movement uses only `transform` and `opacity`. Short colour and background changes are fine. Never `transition: all`.
- Every animation can be interrupted by input.
- Never `transition: all`; list the properties.
- Transform origin is where the thing came from (a menu grows from its button).
- Motion over 5 s beside other content has pause or stop.

Layout
- Nudge ±1 px where the eye disagrees with the geometry (optical alignment).
- Test with macOS scrollbars set to "Always"; show only scrollbars that help.
- Test at laptop width and ultra-wide (zoom out to 50 %).
- Size with flex, grid and intrinsic sizing, not JS measuring.

Content
- Explain inline first; tooltip last.
- Skeletons match the final layout exactly.
- `<title>` names the current site and page.
- Every screen has a next step or a way back.
- Empty, sparse, dense and error states designed.
- Curly quotes and the "…" character, never three dots.
- `tabular-nums` where numbers are compared.
- Colour is never the only signal.
- Layout holds short, average and very long content.
- Dates, numbers and currency follow the user's locale. An app may take its first language from browser settings, never IP; a public site offers a switcher and never redirects.
- `translate="no"` on brand names, code and people's own content shown inside an app's interface.
- Non-breaking space between number and unit and inside shortcuts ("10 MB", "⌘ K").
- Native elements before ARIA; icon-only buttons have an accessible name.

Forms
- Single text field: Enter submits. Textarea: pick one rule app-wide (Enter sends, or Cmd/Ctrl+Enter sends) and the other key adds a line.
- Every control has a label; clicking the label focuses the control.
- Checkbox and its label share one hit area.
- Submit stays enabled until sent. While sending it keeps its label and focus, shows a spinner and ignores repeats (`aria-disabled`), with an idempotency key.
- Don't block keystrokes; accept input and validate.
- Errors beside the field; on submit focus the first.
- `autocomplete`, `name`, `type`, `inputmode` set; spellcheck off for emails, codes, domains, slugs.
- Placeholder is a realistic example value. Ending it in "…" is a house choice: everywhere or nowhere.
- Trim whitespace before validating (text replacements add trailing spaces).
- Search and other non-login fields don't trigger password managers.
- Warn before leaving with unsaved changes.
- `<select>` gets explicit `background-color` and `color` (Windows dark-mode bug).

Performance
- POST, PATCH and DELETE answer in under 500 ms, or show progress.
- Profile with CPU and network throttling; test macOS Safari.
- Long lists virtualised or `content-visibility: auto`.
- Heavy work (diffing, parsing) off the main thread in a Worker.
- Preload a font only if measuring shows it helps; subset with `unicode-range`.
- Images have explicit size; no layout shift.

Design
- Nested radii concentric; child ≤ parent.
- Hover, active and focus have more contrast than rest.
- Set `color-scheme` to the themes the page really has (`light`, `dark` or `light dark`), with a matching `<meta name="theme-color">`, so scrollbars, form controls and browser chrome fit. Never dark on a light site.
- Colour-blind-safe palettes for charts.

Copy
- Active voice, second person, as few words as possible, numerals for counts.
- Specific labels ("Publish site", not "Continue").
- Errors say how to fix it and give the next action.
- Keep nouns consistent; introduce as few terms as possible.
