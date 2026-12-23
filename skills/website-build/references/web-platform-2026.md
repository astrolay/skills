# Web platform facts, December 2026

Contents: 1. Core Web Vitals · 2. Accessibility law · 3. Security headers · 4. SEO and AI search · 5. Privacy and cookies · 6. Modern HTML and CSS (Baseline)

## 1. Core Web Vitals

- Good: **LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1**. Poor: LCP > 4 s, INP > 500 ms, CLS > 0.25. No threshold change in 2025 or 2026. https://web.dev/articles/vitals
- A page passes when all three are good at the **75th percentile of real visits**, mobile and desktop counted separately.
- INP replaced FID in March 2024. Claims of a new "INP < 150 ms" threshold are false (SEO blogs only).
- Page experience feeds ranking, but relevance comes first; good scores don't guarantee a high rank. https://developers.google.com/search/docs/appearance/page-experience
- TTFB and FCP help diagnose but are not Core Web Vitals. TBT is a lab stand-in for INP.
- Working budgets (addyosmani/web-quality-skills, MIT): page under 1.5 MB, JS under 300 KB, CSS under 100 KB, fonts under 100 KB, above-the-fold images under 500 KB; Lighthouse Performance ≥ 90, Best Practices ≥ 95, SEO ≥ 95. https://github.com/addyosmani/web-quality-skills

## 2. Accessibility law

- **Target WCAG 2.2 AA** everywhere. It is also ISO/IEC 40500:2025.
- **EU, European Accessibility Act:** applies since 28 June 2025 to services newly placed on the market, e-commerce included. Microenterprises (under 10 staff and at most €2 M turnover) are exempt for services. Enforcement is national (for example Germany's BFSG). https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/european-accessibility-act-eaa_en
- **EN 301 549 V4.1.1** was published by ETSI on 2 September 2026 and moves web, software and document requirements to WCAG 2.2 AA. It is not yet cited in the EU Official Journal, so V3.2.1 (WCAG 2.1 AA) still gives presumption of conformity; citation is expected around January 2027 (secondary source). Verified 2026-12-21. https://www.etsi.org/deliver/etsi_en/301500_301599/301549/04.01.01_60/
- **US, ADA Title II** (state and local government sites only): DOJ interim final rule, 91 FR 20902 (FR Doc. 2026-07663, 20 April 2026), moved compliance to **26 April 2027** (population 50,000+) and **26 April 2028** (smaller entities and special districts). Standard: WCAG 2.1 AA. SBA Advocacy asked DOJ to withdraw it in June 2026; no further action found as of December 2026. Verified 2026-12-21. https://www.govinfo.gov/content/pkg/FR-2026-04-20/html/2026-07663.htm ; https://www.ada.gov/resources/2024-03-08-web-rule/
- **US private businesses** (Title III): no web rule, but lawsuits use WCAG 2.1/2.2 AA as the benchmark.
- A small business site should: meet WCAG 2.2 AA, publish an accessibility statement with a contact route, and not rely on overlay widgets.

## 3. Security headers (static and marketing sites)

Source unless noted: OWASP HTTP Headers Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html

| Header | Value |
| --- | --- |
| `Strict-Transport-Security` | `max-age=63072000; includeSubDomains` (add `preload` only once every subdomain is HTTPS) |
| `Content-Security-Policy` | Nonce or hash with `'strict-dynamic'`, plus `object-src 'none'; base-uri 'none'; frame-ancestors 'none'`. Roll out with `Content-Security-Policy-Report-Only` first |
| `X-Content-Type-Options` | `nosniff` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | Turn off what you don't use: `geolocation=(), camera=(), microphone=()` |
| `Cross-Origin-Opener-Policy` | `same-origin` |
| `X-Frame-Options` | `DENY` (older browsers; CSP `frame-ancestors` is the real control) |
| Remove | `X-Powered-By`, detailed `Server`; don't send `X-XSS-Protection` (or set `0`) |

- Don't set COEP `require-corp` on a marketing site: it breaks third-party embeds.
- CSP reports via `report-to` (Reporting API) and Trusted Types are Baseline in 2026. https://web.dev/baseline/2026
- `/.well-known/security.txt` with `Contact:` and `Expires:` (both required). https://www.rfc-editor.org/rfc/rfc9116
- Form spam without puzzles: hidden honeypot field, minimum time to submit, server-side validation and rate limits; optionally an invisible challenge (for example Cloudflare Turnstile).

## 4. SEO and AI search

- Google's guide "Optimizing your website for generative AI features on Google Search" (published 15 May 2026, updated 1–2 December 2026): AI Overviews and AI Mode are rooted in core Search ranking, so **ordinary SEO applies**. No new machine-readable files, AI text files, special markup or Markdown are needed; no special schema (structured data is still worth it for rich results); no need to cut content into small pieces or write differently for AI. Verified 2026-12-21. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- llms.txt neither helps nor hurts in Google Search, which ignores it (Google, 15 June 2026); keep one only for other tools.
- What holds up for AI answers: original first-hand content, current facts, clear headings, crawlable HTML, structured data that matches visible content.
- Mass-produced variant pages aimed at AI answers count as scaled content abuse (spam).
- **Removed rich results:** Course Info, ClaimReview, Estimated Salary, Learning Video, Special Announcement, Vehicle Listing (2025); Practice Problem (2025–26); **FAQ rich results stopped showing from 7 May 2026** and their docs were removed on 15 June 2026. Leaving the markup in does no harm. https://developers.google.com/search/blog/2025/06/simplifying-search-results
- Still worth adding: Organization, LocalBusiness, BreadcrumbList, Product/Offer, Review (not self-serving), Article, Event.
- AI controls: `nosnippet`, `data-nosnippet`, `max-snippet` limit what Google's AI features show. `Google-Extended` is a robots.txt token (no crawler of its own) that controls training of future models and grounding outside Search; it does not affect Search ranking, AI Overviews or AI Mode (those are controlled in Search Console). Google plans a shared `user-agent: __usage_ai-training` signal in early 2027. https://developers.google.com/crawling/docs/google-extended https://developers.google.com/search/docs/fundamentals/gen-ai-controls
- Other AI crawlers: decide search bots and training bots separately in robots.txt. Verified 2026-12-21.

| Company | Agent | What it does |
| --- | --- | --- |
| OpenAI | `OAI-SearchBot` | Shows sites in ChatGPT search; blocking it removes you from search answers |
| OpenAI | `GPTBot` | Crawls content that may train models |
| OpenAI | `ChatGPT-User` | Fetches a page when a user asks; robots.txt may not apply |
| OpenAI | `OAI-AdsBot` | Checks ad landing pages; not used for training |
| Anthropic | `ClaudeBot` | Crawls content that may train models |
| Anthropic | `Claude-SearchBot` | Crawls to improve search answers |
| Anthropic | `Claude-User` | Fetches a page when a user's question needs it |
| Anthropic | `Claude-Agent` | Anthropic-hosted browsers doing tasks for users |

Sources: https://developers.openai.com/api/docs/bots ; https://support.claude.com/en/articles/8896518

## 5. Privacy and cookies

- **EU:** opt-in before any non-essential cookie or tracker; rejecting must be as easy as accepting. **Digital Omnibus** (COM(2025) 837, proposed 19 November 2025) is **not law**. The Commission proposed moving cookie rules into the GDPR; the Council's mandate (21 October 2026) instead keeps them in ePrivacy Art. 5(3) with more consent exemptions (for example measuring contextual advertising). A mandatory browser consent-signal duty was reportedly dropped (secondary sources). Parliament's committees had not voted as of December 2026. Verified 2026-12-21. https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0360(COD)
- **UK (DUAA 2025, ICO guidance April 2026):** first-party statistics about your own site and saving appearance or preference settings may run without consent, with clear information and an easy way to object. Third-party analytics and all advertising still need consent. https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/
- **Google Consent Mode v2:** required for ads measurement and personalisation for EEA, UK and Swiss visitors. Defaults set to denied until the visitor chooses. https://developers.google.com/tag-platform/security/concepts/consent-mode
- **Global Privacy Control:** honour `Sec-GPC: 1` and `navigator.globalPrivacyControl` as an opt-out of sale or sharing; legally required under California's CCPA and some other US states. From 1 January 2027 browsers must offer such a signal in California (AB 566), so expect much more of it.
- A cookie banner must actually block trackers until consent; a banner that blocks nothing is worse than none.

## 6. Modern HTML and CSS (Baseline status, checked 2026-12-21)

Source: web-features explorer, https://web-platform-dx.github.io/web-features-explorer/ and https://web.dev/baseline/2026

**Widely available (use freely):** container size queries, `:has()`, AVIF images, `text-wrap: balance`.

**Newly available (use, with a plain fallback):** `@starting-style`, popover, same-document and **cross-document view transitions**, invoker commands (`command`/`commandfor`), `field-sizing`, scroll-driven animations, anchor positioning, `<dialog closedby>`, `@scope`, container style queries, `contrast-color()`, `:open`, the Navigation API.

**Limited (progressive enhancement only):** `text-wrap: pretty` (no Firefox), `interpolate-size` / `calc-size()` (Chromium only), customisable `<select>` with `appearance: base-select` (no Firefox), `column-rule` and `row-rule` on flex and grid (Chrome and Edge 149+; lines between wrapped groups with none left hanging, elsewhere only the gap shows).

Notes:
- Prefer these over scripts: popover and `<dialog>` instead of modal libraries, view transitions instead of page-transition libraries, `text-wrap: balance` on headings instead of manual line breaks, `field-sizing: content` for growing textareas.
- Scroll-driven animations: always wrap in `@media (prefers-reduced-motion: no-preference)`.
