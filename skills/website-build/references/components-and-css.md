# Components, page structure and CSS lessons

Contents: 1. Page shell · 2. Sections · 3. Tokens and type · 4. Components that hold up · 5. States · 6. Ready-made parts · 7. CSS lessons · 8. Performance lessons · 9. Images and video · 10. Forms · 11. SEO and headings · 12. Style guide page · 13. Static checks · 14. Browser checks

Each rule names the fault it prevents where that isn't obvious.

## 1. Page shell

```
body
├── a.skip-link → #main
├── div.nav-wrap          optional top bar lives here too
│   └── nav
├── div.main-wrap         flex column, min-height 100svh
│   └── main#main         grows, so the footer sits at the bottom of short pages
└── div.footer-wrap
    ├── section.footer-cta   optional
    └── footer
```

- Wrappers handle position and stacking; the real `nav`, `main` and `footer` sit inside them, so a bar above the nav or a band under the footer belongs to the same part.
- Every page uses the same shell, the 404 page included.

## 2. Sections

- `section#anchor` › optional background layer (`aria-hidden`, media plus overlay) › inner wrapper (max width, centred).
- Modifiers start with `is-`: `is-hero` (first section, full height, clears the nav), `is-top` (first section with no hero), `is-dark`.
- Anchor ids are lowercase words joined by hyphens.

## 3. Tokens and type

- Name tokens by role, not value: `--color-text-secondary`, never `--grey-60`. Primitives first (`--color-ink`), then roles (`--color-text`), so changing one role never changes another.
- A section that switches theme sets `color` and every aliased variable.
- Layout tokens: `--section-pad-y`, `--section-pad-x`, `--container-max`, `--nav-height`, `--gap`.
- Type roles: display, h1–h6, body, body-large, body-small, label; each with size, line height, weight and tracking. Bare `h1`–`h6` tags get their role's style, so a plain `<h2>` is already right.
- Heading level and heading look are separate. A component takes `level` and `size`, so the look can change without breaking the outline.
- Text sizes in `rem`, never `px`, so browser text size settings work. Only a page that scales with the window uses em tokens: see `content-and-features.md`, section 11.

## 4. Components that hold up

- A component is **open** (takes a slot, content varies) or **closed** (props only, always looks the same). Say which in its top comment.
- It must hold up with twice the text, with no image, and with each optional part empty. Empty optional data hides the part: no empty box, no `href="#"`.
- Image component: fixed aspect ratio, required alt prop, `loading` and `fetchpriority` props, so only the first large image is eager.
- No hard-coded `target` or `rel` on a component's root link; `target` is a prop.
- Text styled in pieces (a number, then a title) gets one prop per piece.
- Dates without a time are stored at `T12:00:00Z` and formatted with `Intl.DateTimeFormat` and `timeZone: 'UTC'`, so no visitor sees the wrong day. Month-only dates use the 15th.
- Behaviour keys on `data-*` attributes, not classes, so restyling never breaks it.

## 5. States

- Every control has hover, focus-visible, pressed and disabled where they apply. Disabled has no hover style, but still shows its explanation on hover and focus.
- One focus ring per control, drawn on the wrapper with `:has(:focus-visible)`, inset inside clipping parents.
- Set `letter-spacing`, `word-spacing` and `text-transform` to `inherit` on `<button>`; browsers reset them.

## 6. Ready-made parts

Add a part only when a site needs it. Every part works without JavaScript (content visible, final state), respects reduced motion, has a pause button if it moves for more than 5 s, and loads no outside script unless it says what and why.

| Part | How to build it |
| --- | --- |
| Smooth scroll | Lenis (MIT) only if asked; off under reduced motion; call `resize()` after height changes. Pin the version, load its CSS, set `allowNestedScroll`, and pass the instance on (`window.lenis` holds a version, not the instance) |
| Anchor scroll | Same-page links clear any sticky bar (measured at click time, plus 24 px); `/page#id` corrected after load; focus moves to the target; jumps under reduced motion |
| Modal | Native `<dialog>` (focus trap, Escape and inert come free); opens from `#name` links and `data-modal-open`; arriving at `/page#name` opens it; scroll lock on `html` only; one at a time |
| Background video | Lazy sources, plays only on screen, visitor's pause wins, reduced motion keeps the poster, refused autoplay (iOS Low Power) retries on first tap; pause button whose label says what a press does |
| Count-up number | The written text is the final value; screen readers hear it once; width is held; left alone if on screen at load |
| Marquee | Observe the clipping parent, not the moving row; pause on focus and hover; without JS the row wraps |
| FAQ | Native `<details>`; script only for "one open at a time"; the heading goes inside: `<summary><h3>Question</h3></summary>`. In a scripted version the `h3` holds the button |
| Tabs | Roles, arrow keys, Home and End; without JS all panels show |
| Page loader | Only if the design asks: CSS exit 4 s after first paint at most, none under reduced motion |
| Page transitions | Native cross-document view transitions (`@view-transition { navigation: auto; }`), CSS only |
| Icons | Inline SVG from one set (Lucide, Phosphor), not an icon font |
| Searchable select | Native `<datalist>` first |

## 7. CSS lessons

- Use `overflow: clip`, not `hidden`, around sticky children (`hidden` breaks `position: sticky`).
- Keep `backdrop-filter`, `filter` and `transform` off wrappers that hold fixed children (they become the containing block).
- Lock scrolling on `html` only.
- Sideways scrollers set `overflow-y: hidden`.
- Never nest `:has()`.
- Delete dead CSS rather than comment it out.
- Repeat a modifier at each breakpoint where its base changes.
- Any class that sets `display` must still respect `[hidden]` (`[hidden] { display: none !important; }`).
- Put `gap` on the direct parent of repeated items.
- Centre a nav with a three-column grid, not absolute positioning.
- A capped full-bleed uses `max()`.
- Interactive parts inside a `pointer-events: none` layer set `pointer-events: auto`.
- A state border starts transparent, so the layout doesn't jump when it appears.

## 8. Performance lessons

- Never start the largest first-screen element (LCP) at opacity 0 or hidden by an entrance animation.
- The LCP image is eager with `fetchpriority="high"`; every other image is lazy.
- A full-screen hero image ends 2 px short of the screen height.
- Decorative hero art can be a tiny inline image.
- No `backdrop-filter` on moving things.
- `content-visibility: auto` only below the fold, with `contain-intrinsic-size`.
- Font fallbacks use `size-adjust` so the swap doesn't shift layout.
- Keep a preload only if measuring shows it helps.
- Posters for videos lower on the page load late.
- Third-party widgets (maps, chat, video embeds) load near the viewport or on first interaction.
- Movement uses only `transform` and `opacity`. Short colour and background changes are fine. Never `transition: all`.
- A speed number is the median of several runs, read with its spread. A change smaller than the spread is noise; a fix that doesn't move its number is reverted.

## 9. Images and video

- `aspect-ratio` on images whose CSS sets only a width.
- No `<img>` at all when the image is missing.
- Content images as WebP or AVIF, about 1520 px wide. Full-width pictures need larger versions for sharp screens. Always `srcset` and `sizes`.
- Make a cut-out from the same file as the photo it sits on, so they line up.
- All video: MP4 H.264, fast start, keyframe at 0, a 720p phone version, a poster from frame 0, a background colour behind it. Add WebM only if it is smaller. Phone heroes get a 3:4 portrait crop.
- Background loops also have no audio track and crossfade back to frame 0.
- `<video autoplay>` always has `muted`, `playsinline` and `poster`.

## 10. Forms

- While sending, the button keeps its label and focus, shows a spinner and ignores repeats (`aria-disabled`). Read the values before disabling any field: disabled fields aren't sent.
- Reserve space for an embedded third-party form, and show contact details if it fails to load.
- No id that shadows a document property (`forms`, `images`) or equals a section anchor.
- Every label's `for` points to an existing id.

## 11. SEO and headings

- Build JSON-LD with `JSON.stringify`; leave out empty values; no HTML entities (`&#39;`) inside it.
- One Organization `@id` per site.
- Build internal links from data, not typed paths. After renaming a page, search every page for the old path and add a redirect.
- Items that only link elsewhere get no page of their own.
- The h1 is the visible page title, never the logo; at most 70 characters, close to the `<title>`.
- Eyebrows, stats, buttons, names and footer column titles are not headings.
- A repeated component keeps one heading level everywhere.
- No headings inside the nav or footer; no two equal headings on one page; interface headings don't end in a full stop; a marketing headline may, if the site does it everywhere.

## 12. Style guide page

A `/style-guide` page, `noindex`, out of the sitemap, never linked. Generated from the real tokens (colours, type roles, spacing, radius) with a specimen of each component rendered from the real component. One page to judge a token change. A check lists components with no specimen and tokens used nowhere.

## 13. Static checks on built HTML

- `data-placeholder` or other "fill me" markers left on a page.
- A label's `for` with no matching id.
- Words glued at `<br>` ("Built.Together" in text output).
- `tel:` not in international form (`tel:+44…`); malformed `mailto:`.
- `<video autoplay>` without `muted`, `playsinline` or `poster`.
- JSON-LD with HTML entities or empty values.
- The first large image lazy-loaded; `srcset` without `sizes`; `<img>` with empty `src`.
- More than one viewport meta; requests to localhost.
- A missing page that answers 200 (soft 404).
- A tag name inside an HTML comment in `<head>`.
- A `noindex` page listed in the sitemap.
- Dead and `#` links, missing anchors, http content, duplicate ids, missing page language, missing or duplicate titles and descriptions, more than one h1, heading skips, missing alt, broken JSON-LD, missing favicon, sitemap or robots.txt.
- Forms that send nowhere or have no privacy policy, fields with no label, a stray `noindex`, several canonicals, titles or descriptions too long or short, headings over 70 characters or repeated, headings in the nav or footer, images with no size, missing sharing tags or image, example text left in, no contact link or business details.

## 14. Browser checks

- Overflow sweep at 2560, 1920, 1440, 1280, 1024, 768, 390 and 360 px, plus 1 px either side of every breakpoint the CSS uses. Find the first element whose edge passes the screen (skip clipped marquees and off-canvas menus).
- Every `#link` lands with its section's top below the nav.
- Reduced motion: nothing is left hidden.
- First screen during load: nothing flashes or starts invisible.
- No console errors or failed requests on any page.
- Pause buttons exist for video and marquees.
- Each finding says whether it was **measured** or **read from code**.

## How the AI should behave

- When a request breaks a house rule, do what you can, name the rule in one sentence, and offer the person's way.
- Wrap up long jobs as: Done (with numbers), Not done (and why), Needs you.
- When corrected, fix the same thing everywhere it applies, and say so.
