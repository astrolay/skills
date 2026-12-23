# Content and features: collections, filters, forms with steps, consent, media, languages

Contents: 1. Collections (CMS) · 2. Filter, sort and search · 3. Forms with steps and conditions · 4. Password-protected pages · 5. Cookie consent that really holds scripts · 6. Visitor counts without cookies · 7. Video · 8. Pictures and icons · 9. More than one language · 10. Right-to-left · 11. Widths and browsers · 12. Where data is stored

## 1. Collections (CMS)

- Choose field types before entering content; some systems can't change them later. Keep a field's key the same when its label changes.
- Enforce required, unique, minimum and maximum on the server and on import, not only in the editor.
- Renaming an item updates everything that points to it and leaves a redirect. Deleting one shows what would break.
- Repeating groups (opening hours, speakers): each row has a stable id, a one-line summary when folded, a named add button ("Add speaker"), duplicate and reorder.
- Set a smallest and largest number of rows. At the limit, disable the add button and say why.
- Several layouts for one collection: a layout field on the item, with a default. Hide a part when its field is empty.
- Export or back up before an import, and map every column. On Wix, an existing field left unmapped is emptied.
- Pages built from an outside feed or sheet keep a saved copy, so the build survives the source being down.
- Scheduling one post by publishing the whole site also publishes every other unfinished change.
- Before publishing, find every link, menu item and form "thank you" page that points to a draft or hidden item.

## 2. Filter, sort and search

- Offer only controls that fit the field, with options taken from values that exist. Show a count beside each option; dim those that would give nothing.
- Filter, sort and page live in the address, so a view can be shared and Back works. Each numbered page has its own canonical, never page 1. Keep filter and sort addresses out of search with `noindex` or a robots.txt rule, not both: a blocked page's `noindex` is never read. https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading
- Filter all items, not only the loaded ones. The count includes matches not yet loaded.
- For long lists, filter on the server or page the results. Loading thousands of items to filter them in the browser is slow on phones.
- Active filters show as removable tags (real buttons), with clear one and clear all. The empty state holds a clear button.
- Wait briefly while someone types; a slow list gets an Apply button. Go to the top of the list after a change.
- Announce the new count with `aria-live="polite"`. Sort buttons say which way they sort (`aria-sort` in tables).

## 3. Forms with steps and conditions

- Say on the first step how many there are. Put progress first in the page title and in the main heading: "Shipping address (Step 2 of 4)". https://www.w3.org/WAI/tutorials/forms/multi-page/
- Keep answers when going back, link back to finished steps, mark optional steps as easy to skip, set no time limit.
- Check a step when Next is pressed and move focus to the first error.
- Repeat the overall instructions on every step. Announce errors to screen readers. Moving on automatically after a choice is off by default.
- Conditions read as a sentence with "all" or "any"; never mix and with or without grouping. Decide which rule wins on a conflict.
- A hidden field never blocks sending. Decide whether its value is dropped or kept, and test it.
- After deleting or renaming a field or choice, check every condition that used it. The rule can stop working silently.
- Saving unfinished answers is off by default, said plainly, and never includes signatures or sensitive fields.
- Don't nest forms, or links and buttons inside each other. Every field needs a `name`, or it isn't sent.
- Name each form, and replace the default success and error texts.
- A form email comes from your own domain, with the visitor's address as reply-to and the form's name in the subject. Test by pressing Reply.
- Exported submissions: a cell starting with `=`, `+`, `-`, `@`, a tab or a line break (or the full-width versions of those signs) can run as a formula. Put a single quote in front, wrap the cell in double quotes and double any quotes inside. No method is safe in every spreadsheet app. https://community.owasp.org/attacks/CSV_Injection
- Test the whole way through on the live address, then delete the test entry.

## 4. Password-protected pages

- A page password doesn't protect its files. Keep private documents out of public storage.
- Locked items also leave lists, feeds, the sitemap, search and any data sent to the page.
- The lock page is a normal page: label, button, clear error, the site's own look. Say how long a visitor stays unlocked.
- One shared password is not a login. For private or personal data use real accounts.

## 5. Cookie consent that really holds scripts

1. Give every script and embed one category when it is added: necessary, preferences, statistics, marketing. If several fit, the strictest applies.
2. Held scripts are inert in the page (`<script type="text/plain" data-category="statistics">`) until that category is allowed. Held maps and videos show a placeholder that says what it is and offers to load it. Changing the `type` later doesn't run the script: the consent code must insert a new `<script>`.
3. Google Consent Mode: `gtag('consent', 'default', …)` runs before any `config` or `event`, setting `ad_storage`, `analytics_storage`, `ad_user_data` and `ad_personalization`. Call `update` when the visitor answers and again when they change it. Use `wait_for_update` if the banner loads late. Basic mode loads no Google tag before consent; advanced mode does. https://developers.google.com/tag-platform/security/guides/consent
4. Defaults can differ by region, with one default for everywhere else.
5. Accept and reject are equally easy, on the first layer, with nothing pre-ticked.
6. A lasting "Cookie settings" link in the footer reopens the choice.
7. Decide how long a choice lasts (France's regulator suggests 6 months), and ask again after adding a script or category. Under EU rules you must be able to prove consent: keep the date, categories, page and a shortened IP. Safari deletes cookies and storage written by JavaScript after 7 days without a visit that includes interaction; to keep a choice longer, set the cookie from the server. https://webkit.org/tracking-prevention/
8. The banner works by keyboard. A blocking one is a named dialog that holds focus; a bar doesn't trap it. Announce that the choice was saved.
9. Scripts added elsewhere (site settings, apps, pasted code) often escape the banner. Some builders mark custom code as essential by default. Open a private window on the live domain and list what loads before you choose.

This describes how consent tools work, not what the law requires; see `web-platform-2026.md`, section 5.

## 6. Visitor counts without cookies

- The usual method hashes a daily secret, the site, the IP address and the browser, and changes the secret each day (Plausible also deletes the old one). Treat the result as personal data unless a lawyer says otherwise. Whether it needs consent depends on the country; local storage counts as storage too.
- Say what the numbers mean: someone who returns tomorrow counts again, two devices are two visitors, and totals never match Google Analytics.
- Define each number beside it. Useful lists: sources, pages, entry and exit pages, and addresses that gave a 404.
- Leave the owner's and team's visits out of the counts, or say they are included. Show AI assistants as their own source.
- Install each analytics tag in one place only, or visits count twice.

## 7. Video

- MP4 (H.264), one file per browser. Keep looping clips under about 5 MB (Framer's advice: larger ones may download again on every play). Every video has a small poster picture.
- Speech needs captions (`.vtt`). A silent clip that carries meaning needs a short text description.
- If a video shows something the speech doesn't say, add audio description (WCAG 1.2.5, AA). Add a transcript too.
- Turn heavy GIFs into video.

## 8. Pictures and icons

- Automatic `srcset` often skips background pictures, pictures in rich text and imported ones. Check those by hand.
- `image-set()` picks by pixel density and file type, not by width. For width use media queries, or a real `<img>` behind the content.
- Set the focal point per width when a picture is cropped. Keep the original when editing.
- Strip location and camera data from every uploaded photo, including files kept at their original size.
- Share images are JPG or PNG; support for WebP and AVIF in link previews is uneven.
- Icons to supply: favicon (32 and 48 px or larger, square), Apple touch icon (180 px), Android (192 and 512 px, in the manifest).

## 9. More than one language

- Each language has its own address, with `hreflang` both ways and an `x-default`.
- Offer a language switcher and remember the choice. Never redirect automatically by guessed language: Google advises against it, because visitors and crawlers can't reach the other versions. https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites (Dates and numbers may still follow the browser's language.)
- The switcher works without JavaScript and goes to the same page, not the homepage.
- Check titles, descriptions, alt text, 404, forms and redirects in every language. Tools often cover only the main one.
- Machine translation never overwrites human text. Recheck a translation when its source changes.

## 10. Right-to-left

- `dir="rtl"` on `<html>` follows the language. Flex, grid and text then flip by themselves.
- Use logical properties from the start. Left and right margins, absolute positions and transforms don't flip.
- Keep code, phone numbers and web addresses left-to-right (`dir="ltr"`); use `dir="auto"` for text people type.
- Check by hand: arrows and other directional icons, letter spacing (it breaks joined Arabic letters), italics (often wrong in Arabic and Hebrew; use weight or colour for emphasis), and pictures that imply a direction.

## 11. Widths and browsers

- Between breakpoints the page must also look right. To scale evenly, let the body font size follow the window between a smallest and largest size, mixing `rem` with `vw`, with tokens in em. Leave the root at the browser's own size (`100%`), never `16px`. Small text that mustn't shrink stays in rem.
- When scaling this way: set it on `body`, not `:root`. Below tablet use a fixed 1rem and change tokens per breakpoint. Don't nest em type classes; em spacing follows the element's own font size, so convert it when moving it to a wrapper.
- Fluid text must still reach 200 % when a visitor zooms (WCAG 1.4.4). Text sized only in `vw` doesn't; mix in `rem` and test it. https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html
- `row-reverse`, `order` and dense grids change what is seen, not the reading or Tab order.
- Look at the page in Chrome, Safari and Firefox. Playwright runs all three engines, but its WebKit isn't Safari itself: check video on a real Mac or iPhone. Most screenshot services run only Chrome.
- A modal `<dialog>` needs its own close button. It closes on an outside click only with `closedby="any"`, which is new in every browser (December 2026), so older ones need a small script.
- Before deleting CSS that looks unused, search scripts and pasted code for the class.

## 12. Where data is stored

- Ask if the client needs data kept in the EU. Check it by kind: content, uploads, form messages, backups, logs, emails sent, CDN copies. Some usually leave the region.
- Choose the region when the project is created; moving later may not be possible. Location alone isn't GDPR compliance.
