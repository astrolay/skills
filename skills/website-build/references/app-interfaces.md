# App interfaces: dashboards, settings, tools and logged-in pages

Contents: 1. Before drawing · 2. Layout and grouping · 3. Hierarchy and density · 4. Navigation · 5. Dialogs, sheets and menus · 6. Loading · 7. Empty states · 8. Errors and recovery · 9. Success, undo and confirming · 10. Wording · 11. Forms and settings · 12. Hit areas and pointer paths · 13. Keyboard and screen readers · 14. Code rules · 15. Stress test

For screens people work in. A marketing page wants one bold idea; a tool wants to be familiar and predictable. The project's own design system wins where it differs.

## 1. Before drawing

- Write the screen's job as one verb and object, who does it, and what they did just before. If you can't, don't draw yet.
- Write the words before drawing the box, and start the word list then.
- Turn the research into one question, then open four to six real products and use them. Memory gives leads, not facts. Mark each finding measured, read, documented or seen.
- Check the same things in every product: what comes before and after, states, keys and focus, motion, exact words, what they left out.
- Sort what you find: everyone does it (follow it), products split (find out why, pick the side that shares your reason), only one does it (best idea, or a mistake?). End with one recommendation.
- Name the three obvious layouts for this kind of screen, so a default is a choice. Compare two or three versions of a hard screen side by side.
- List the states in the product's own words: data (loading, empty, error, one, typical, many, partly loaded, refreshing), account (plan, role, owner or member), feature (limit reached, locked, trial).
- Map the happy path, then the error and recovery paths. Every state has a way out, and no two states show at once (loading plus error).
- In a wireframe: grey only, real labels, notes on what each press does and where the text comes from, which content is optional.

## 2. Layout and grouping

- Group with space first, a background second, a line last. The gap between groups is at least twice the gap inside one. More space above a heading than below it. The same gap everywhere is a fault.
- Don't add a divider where a large gap already separates. Dividers suit dense data: tables, long settings lists.
- Few alignment edges: icons in one column, labels on one line, numbers right-aligned. All rows in a list share one height and gap.
- The most important content sits near the top and the leading edge.
- A section label sits closer to its own items than to the group above.
- In a row, the identifying content leads; metadata and actions trail. Visual order equals reading order and focus order.
- Anything collapsed or hidden shows a cue: a peeking item, an arrow, a count. "Show 12 more results", not "More".
- Say which parts shrink. Icons, avatars and checkboxes never do; the text does.
- A cut-off value has a way to the full text that also works by keyboard. A hover-only title doesn't count. Cut file names and ids in the middle, so the part that differs shows.
- Never put a critical action where resizing, zooming or scrolling can hide it. A tall dialog has a scrolling body and its buttons outside the scroll.
- Avoid scroll areas inside scroll areas. Know which region scrolls.
- Leave 30–40 % room for translated text; one-word buttons grow most. No fixed widths on text boxes. Prefer wrapping to cutting.
- Say how each screen changes when narrow: what collapses, moves, scrolls or stays. The change is structural, not smaller type.

## 3. Hierarchy and density

- One focal thing and one primary action per view. More than three secondary actions go behind a menu.
- Blur test: with the detail blurred, the first, second and main groups still read in order.
- Things of equal visual weight must be equally important. Emphasis is one step of weight, not a size change.
- Tool text is usually 13–16 px and rarely under 12 px. Fields people use on phones stay at 16 px.
- Keep real app proportions: no giant headlines, no marketing white space. Panels are tight, 12–16 px of padding; don't put a region at twice that beside them.
- Don't bury the one value the person came for. Move detail to collapsed sections, tabs or a detail view; never hide the primary action there.
- Density is one decision per region, then held. It follows how often a thing is used. Don't show every option at once.
- Three groups of three or four scan faster than a flat list of ten.
- Give every setting a usable default. Ask only what only the person knows.
- Remove anything that can go without making the design worse.

## 4. Navigation

- Design it before the screens, around tasks, not around the organisation or database. Search doesn't replace it.
- Position, order and names never change between screens. Don't mix two navigation patterns at one level.
- Main, local and utility navigation (account, help, settings) look different. Dangerous destinations (delete, sign out) sit apart.
- More than seven top-level items: group them. At most three levels; anything important within three presses.
- The current place is always marked, by more than colour. Items have a word, not only an icon.
- The person always knows where they are, how they got there and how to go back. No sheet hides the only way back.
- Every view worth sharing has its own address: tabs, filters, open panels. Reload, Back and a shared link open the same place, with scroll, filters and typed text kept.
- Things that go somewhere are links; things that act are buttons.
- Tabs switch between parallel views at one level. A segmented control is for two to four closely related views.
- Long breadcrumbs fold their middle steps into a "…" menu.
- An unavailable item says why. It isn't silently hidden.
- Search is easy to reach and shows recent or suggested items before typing.

## 5. Dialogs, sheets and menus

- Pick by job: dialog for a focused task with input, alert dialog to confirm destruction, side sheet for details or filters, popover for small content.
- Try inline or in-panel first. A dialog is for a task that needs interruption or protected focus, never for main navigation.
- Each has a title, a visible close, closes on Escape, keeps focus inside, makes the background inert and returns focus to what opened it. Unsaved work isn't lost to an outside click.
- A blocking task dims the background; a side-by-side panel doesn't.
- On phones, a dialog becomes a sheet.
- Menus open next to their trigger and grow from it. Overlays escape parents that clip.
- A tooltip shows after about 500 ms of hover and at once on keyboard focus; for 300 ms after one closes, neighbours open at once. It closes on Escape, leave, blur and click, and holds nothing to press. Never keep anything essential only in a tooltip or on hover.

## 6. Loading

| Wait | Show |
| --- | --- |
| Under 100 ms | No waiting sign |
| 100 ms to 1 s | A subtle sign on the control itself; no spinner or skeleton before about 300 ms |
| 1 to 10 s | A clear loading state, with progress if it can be measured |
| Over 10 s | Real progress, a time estimate, and a way to cancel or carry on |

- Once shown, an indicator stays at least 500 ms. One indicator per region.
- Every press shows on the control within 100 ms (a pressed state). The table is about waiting, not about the press.
- A control keeps its size while it loads, so a spinner never moves what is next to it.
- Name the real operation. Never invent progress; it never runs backwards.
- Skeletons match the real content. Nothing jumps when content arrives; scroll position holds on refresh.

## 7. Empty states

Five kinds, each different: first use, cleared by the person, no results, no permission, failed to load.

- First use: what will appear here, why it helps, and one action (a template or example if there is one). Never an empty table with only headers.
- No results: name the search and offer the way out. "No results for 'quarterly'. Clear filters."
- Don't keep lasting information in an empty state; it disappears when content arrives.
- Teach at the point of use and let people skip. No separate tutorial.

## 8. Errors and recovery

- Prevent, detect, tell, recover, in that order. Say what happened, what is still safe and the next step.
- Put it beside what failed: field inline, page with retry and back, network in a banner with retry, permission with what is needed and who can give it.
- It stays until fixed or dismissed. Typed words survive an error, a reload and a closed panel.
- Try again carries on; it never makes a second copy.
- Partial results give both counts: "9 of 12 files uploaded. Retry 3 failed files."
- Ask before leaving with unsaved edits, and never when nothing changed.
- If someone else changed the thing since it was opened, saving says so instead of overwriting, and keeps the person's text to copy.
- An unsaved item says so beside its name, keeps its changes when another opens, and has Revert. Use an explicit Save, one undo step each time, where half-finished work would break something.
- A disabled control says why, in text beside it. Use the real `disabled` attribute when a control is simply unavailable; if it needs an explanation, keep it focusable with `aria-disabled`.

## 9. Success, undo and confirming

- Acknowledge every action as close to it as possible: inline, then component, then page. Don't interrupt for small confirmations.
- Never say "Saved" before the server does. If a change fails, the screen goes back to what is true.
- Undo when it can be undone and happens often. Confirm when it can't be undone, affects other people or removes many things.
- A confirmation names the action and the object, says what is lost with counts, and has verb-plus-object buttons. Focus starts on the least destructive one. For a whole site or workspace, ask for its name.
- A notice with an action or an error stays until dismissed. Others last at least 5 s and pause on hover and focus. Never put the only undo in something that times out.
- Don't show controls before they work: no dead buttons, no "coming soon" tools.

## 10. Wording

- One name per thing and one verb per action everywhere: "Publish" leads to "Published". Keep a short word list.
- Name things as the person using it would, not as the system is built. A label predicts what is inside. No internal names.
- The voice stays the same; the tone follows the stakes: plain and short for routine, calm for errors, explicit when data, money or security is involved.
- Buttons are verb plus object: "Save draft". Never "OK", "Yes" or "Submit".
- Keep the set parallel: "Saving changes…", "Changes saved", "Changes not saved" plus the next step. No "successfully", no blame, no jokes about money, deletion or lost work.
- Errors don't apologise, blame or say "we". No exclamation marks, no routine "please", and never "my" and "your" for the same thing.
- A switch's label describes the on state: "Email me about replies", never "Don't email me".
- A copy button says it copied. An action whose meaning flips changes its words ("Raise hand", "Lower hand"). "+3" on avatars is read as "3 more members".
- Link straight to a setting instead of describing the path to it. "Learn more about exports", never "Click here".
- Say each idea once. If the heading explains it, the line under it adds something new or goes.
- Numerals for counts, correct plurals for 0 and 1, and a change says what it compares to. Dates go from "2 hours ago" to a full date after about a week.
- Build whole sentences with placeholders and plural rules, not joined fragments, so they can be translated.
- No full stop on labels, buttons or interface headings. A marketing headline may have one if the site does it everywhere.

## 11. Forms and settings

- One column. Field width hints at the answer's length. Related fields sit under a heading. Remove every optional field you can.
- Labels sit above their fields; on settings rows, beside them. Helper text answers a question; it doesn't repeat the label.
- Up to 5 choices: radios or a toggle group. 6 or more: a select or searchable list. On or off, effective at once: a switch.
- Show a known requirement before typing, not only in the error.
- Check format when the person leaves a field and everything on submit, never on each key. Clear the error as soon as the value is right.
- Read-only looks different from disabled.
- Help sits under the field and the error above the help, in words. Password fields have a show button.
- A searchable picker opens scrolled to the current item, which is ticked. The first match is highlighted, Enter picks it, and "Create X" comes last when nothing matches exactly.
- Placeholder is a realistic example. A search placeholder says what can be searched.

## 12. Hit areas and pointer paths

- A hit area can be larger than the drawing, but two never overlap. A 20 px tag that can be pressed needs a 24 px area.
- Gaps in a list belong to the item below (a `::before` over the gap), or hover blinks and clicks in the gap do nothing.
- Label and control are one target with no dead gap.
- What can be pressed looks different from static text. A badge shaped like a button collects dead presses. Leave about 12 px between bordered controls and 24 px between bare icons, where there is room.
- A control never moves when the thing it opens appears.
- Capture the pointer during a drag, so it doesn't stop when the pointer leaves the handle.
- Close buttons that appear only on hover get pressed by mistake. Always show them on the selected tab; in lists put rare actions in a "…" menu. Give tabs a minimum width, so the area that selects is much bigger than the close button.
- Submenus need hover intent: keep a safe shape from the pointer to all four corners of the submenu, redrawn on every pointer move, and after the pointer rests about 50 ms let the item under it take over.
- The same goes for nav bars and hover cards. A plain close delay makes every menu slow.
- Row actions shown on hover also show on focus and have another way in.
- People are round avatars; workspaces and companies are rounded squares. A group ends in "+3".

## 13. Keyboard and screen readers

- Tabs, menus, toolbars and radio groups are one Tab stop each; arrows move inside, Tab moves on.
- Menus support typing to jump to an item. In segmented controls, arrows, Home and End select, and the row scrolls sideways when it doesn't fit.
- Escape closes what opened last. Standard shortcuts keep their meaning. Show shortcuts beside commands.
- In lists of objects: Delete removes the selection, modifier keys select several, right-click opens the same actions as the "…" menu. Enter does a dialog's default action.
- Changing view moves focus to the new heading and updates the page title. Never move focus to a notice.
- `aria-live="polite"` for saved, loading and result counts; `alert` only for urgent errors not tied to a field; field errors through `aria-describedby`.
- The visible words are part of the accessible name. Decorative icons beside a word are hidden.
- A scroll area with nothing focusable inside is itself focusable, so keys can scroll it.
- Layout survives 200 % text size and 400 % zoom. Only tables, code and canvases scroll in their own box.
- Check forced-colours mode. A shadow used as an edge vanishes there; keep a 1 px transparent border under it.

## 14. Code rules

- Text inside flex rows gets `min-width: 0`; fixed parts get `flex-shrink: 0`. No `100vw`. Container queries for changes inside a component.
- Logical properties (`margin-inline-start`) for anything that mirrors.
- Long words and web addresses may break (`overflow-wrap: anywhere`). Labels and badges stay on one line.
- Text stays selectable, except on surfaces people drag.
- Build a control from the native element, then a proven headless library, by hand last. By hand means you owe keys, focus, roles, outside click and scroll lock.
- Turn a repeated part into a component on its second real use. Separate loading data from showing it.
- Virtualise lists past about 50 visible items. The server limits every list.
- Load heavy parts (editors, charts) when opened. Pause timers when the tab is hidden.
- One shared z-index scale. Decorative layers ignore the pointer.
- When reviewing a change, look for what was removed: labels, focus styles, reduced-motion guards, tokens turned into raw values.

## 15. Stress test

Try every component with: nothing, one word, several sentences, a 30-letter word with no spaces, a one-letter name, a 60-character email, a 2,000-character description, emoji and right-to-left names; 0, 1, typical, ten times typical and 1,000,000; its narrowest and widest size; loading, error and disabled. Cutting text never splits an emoji.

A review finding needs a rule it breaks, proof it applies here and one fix. Try to disprove it first. List what you couldn't check.
