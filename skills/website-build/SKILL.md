---
name: website-build
description: Gives rules for writing a website's code so it works for everyone, which means accessible (WCAG 2.2 AA), fast (Core Web Vitals), with solid forms, states and page structure, and correct SEO basics. Use when writing or reviewing HTML, CSS, JavaScript or components for a website or web app, building forms, navigation, modals, tabs, media, dashboards, CMS collections, filters, cookie consent or multi-language sites, or fixing accessibility, speed, layout or SEO problems.
---

# Website build: code that works for everyone

Use this with `website-design` (how it looks) and before `website-launch-check` (review before going live).
The project's own rules win where they differ from this skill. Say so in one sentence when you follow the project over this skill.

## How to work

1. **Read the project first.** Find its existing components, tokens, CSS approach and helpers. Reuse them. Don't add a second way of doing the same thing.
2. **Native HTML before scripts and ARIA.** `<button>`, `<a href>`, `<dialog>`, `<details>`, `<label>`, `<nav>`, `<main>`. A `div` with a click handler is never a button.
3. **Build every state**, not only the happy path: loading, empty, error, success, slow network, very long text, no image, double click.
4. **Small changes.** Change only what was asked; don't rewrite whole files for small fixes.
5. **Check before you say done** (list at the bottom). Never claim something works or passes without running or opening it.

## Core rules

### Structure and HTML
- One `<h1>` per page: the visible page title, never the logo. No skipped heading levels.
- A skip link to `#main`; landmarks `header`, `nav`, `main`, `footer`; `<html lang>` set.
- Unique `<title>` and meta description per page; the title names the page, then the site.
- Real links for navigation (`<a href>`), so Cmd-click and middle-click work. Buttons for actions.
- Icon-only buttons get an accessible name (`aria-label` or hidden text).
- Images: real `alt` text that says what the image shows (empty `alt=""` only for pure decoration); explicit `width` and `height`.

### Accessibility (WCAG 2.2 AA)
- Text contrast at least 4.5:1; large text (24 px, or 18.7 px bold), icons, field borders and focus rings at least 3:1.
- Every interactive thing works by keyboard, in a sensible order, with a visible focus ring (`:focus-visible`). Never `outline: none` without a replacement.
- A focused element is never fully hidden behind a sticky header, cookie banner or chat widget.
- Pointer targets at least 24 × 24 px (44 px is better on touch).
- Every drag action (slider, reorder, carousel swipe) also works with single clicks or taps, and with the keyboard. Both, not one.
- Colour is never the only signal; add text or an icon.
- Respect `prefers-reduced-motion`. Anything that moves for more than 5 s gets a pause.
- Never disable zoom. Text in `rem` so text-size settings work.
- No accessibility overlay widgets: they don't fix the code and can make things worse.

### Forms
- Every field has a visible `<label>`; clicking it focuses the field. Placeholder is an example, never the label.
- Correct `type`, `name`, `autocomplete` and `inputmode`. Spellcheck off for email, codes and domains. Field text at least 16 px (or iOS zooms).
- Never block paste. Trim spaces before validating.
- The submit button stays enabled until pressed; then it shows progress and can't be sent twice.
- Errors appear next to the field, say how to fix it, and focus moves to the first error.
- Forms must actually send somewhere, with spam protection that isn't a puzzle CAPTCHA (honeypot field, rate limit, or a privacy-friendly check).
- Don't ask again for anything already typed in the same flow.

### States and feedback
- Loading: a skeleton shaped like the final layout, or a spinner that waits about 300 ms before showing, then stays at least 500 ms. Buttons keep their label and add a spinner.
- Empty: explain what goes here and offer the first action.
- Error: what happened, how to fix it, and a way to retry or go back. Never "Oops! Something went wrong."
- Success: only say "Saved" when it saved. Results that arrive later are announced with `aria-live="polite"`.
- Destructive actions confirm or offer Undo.
- Dashboards, settings and logged-in screens: read `references/app-interfaces.md` first.

### Speed
- Core Web Vitals at the 75th percentile: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
- The largest first-screen image (LCP) is eager with `fetchpriority="high"`, never starts hidden or at opacity 0. Every other image is lazy.
- Images in AVIF or WebP with `srcset` and `sizes`. Fonts preloaded only if measured to help; `font-display: swap` with a size-adjusted fallback.
- Movement uses only `transform` and `opacity`. Short colour and background changes are fine. Never `transition: all`.
- Third-party scripts and embeds (maps, chat, video) load late or on first interaction.
- Public pages arrive as real HTML (server or static rendering), so search engines and AI crawlers can read them without JavaScript.

### SEO and sharing basics
- `sitemap.xml`, `robots.txt`, one canonical URL per page, HTTPS, a favicon.
- Open Graph title, description and image per page.
- JSON-LD built with `JSON.stringify`, no empty values (LocalBusiness or Organization for a business site).
- A real 404 page that answers with status 404.
- After renaming a page, add a redirect from the old path, in one hop. After deleting one, fix the links to it.
- More than one language: own addresses, `hreflang`, a switcher, and no automatic redirect by guessed language.

### Code safety
- No secret keys in browser code or in "public" environment variables. Secrets live on the server.
- Every package you add exists, is maintained and is pinned in a lockfile. Check before installing.
- No catch-all error handling that hides failures.

## Check before saying done

- [ ] Keyboard only: can you reach and use everything, and always see where focus is?
- [ ] Contrast checked on real colours (not guessed).
- [ ] Every state seen: loading, empty, error, success, long text, no image.
- [ ] Checked at 390, 768, 1024, 1440 px and zoomed out to 50 %; no sideways scroll.
- [ ] Reduced motion on: nothing left hidden.
- [ ] No console errors or failed requests.
- [ ] Titles, descriptions, alt text and headings checked on every page touched.
- [ ] Say what you checked by running it and what you only read in code.

## Reference files

| File | Open it when |
| --- | --- |
| `references/interface-rules.md` | Detailed interaction, animation, layout, content, form, performance and copy rules (Vercel Web Interface Guidelines, adapted) |
| `references/accessibility.md` | WCAG 2.2 details, what's new in 2.2, WCAG 3 status, and how to compute contrast from OKLCH colours |
| `references/components-and-css.md` | Page shell, sections, tokens, components that hold up, ready-made parts (modal, tabs, FAQ, video…), CSS and performance lessons, static and browser checks |
| `references/app-interfaces.md` | Any screen people work in: dashboards, settings, tables, logged-in pages. Layout, navigation, dialogs, loading, empty and error states, wording, hit areas, keyboard, stress test |
| `references/content-and-features.md` | CMS collections, visitor filters, forms with steps or conditions, password pages, consent that holds scripts, visitor counts, video, more than one language, right-to-left |
| `references/web-platform-2026.md` | Current numbers and laws: Core Web Vitals, accessibility law (EAA, ADA), security headers, SEO and AI search, privacy and cookies, modern CSS/HTML features |
