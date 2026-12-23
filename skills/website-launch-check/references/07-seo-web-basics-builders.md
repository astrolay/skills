Contents: 7. SEO, web basics and AI builders as products · 7.1 Rendering: can crawlers read the page at all? · 7.2 Indexing switches and launch setup · 7.3 Addresses: canonicals, www, HTTPS, slashes, redirects · 7.4 Page titles, descriptions and share previews · 7.5 Page structure · 7.6 Content quality and Google's policies · 7.7 AI search visibility (GEO/AEO = getting cited by ChatGPT, Claude, Perplexity) · 7.8 Tracking, email and languages · 7.14 Web basics often missing · 7.18 Forms in site builders (beyond "form sends nowhere")

## 7. SEO, web basics and AI builders as products

*Applies to public websites. The "builders as products" groups apply if the project was made with an AI site or app builder, or is one.*

### 7.1 Rendering: can crawlers read the page at all?

- [ ] #738 **Empty page for crawlers (client-side rendering)** — the HTML the server sends holds no text, headings or links. Content appears only after JavaScript runs, so crawlers may see a blank page. (~20)
- [ ] #739 **Google's delayed "second pass" makes indexing slow and flaky** — Google reads the raw HTML first and runs JavaScript later, sometimes days later. Some pages get indexed, others don't. (~5) [Source](https://dev.to/jbobbink/why-lovabledev-sites-struggle-with-search-engine-and-llm-indexing-36kp)
- [ ] #740 **Every address serves the same shell, so pages look thin or duplicate** — Google sees one identical empty page under many URLs and skips them ("crawled, not indexed"). (~3) [Source](https://till-freitag.com/en/blog/google-search-console-vibe-coding-en)
- [ ] #741 **Links that aren't real links** — navigation built from clickable buttons (`onClick`) instead of `<a href>` links, so crawlers can't follow them. (~5)
- [ ] #742 **"#" addresses or query-string routes** — URLs like `/#/pricing` that Google can't treat as separate pages. (~3) [Source](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- [ ] #743 **Soft 404s: missing pages answer "OK"** — a typo URL shows a "not found" message but tells Google the page is fine (status 200), so junk pages get indexed or flagged. (~5) [Source](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- [ ] #744 **robots.txt blocks the site's own JavaScript and CSS** — Google can't load the files that draw the page and sees a bare skeleton. Seen with `/assets/` and `/_next/` rules. (~4) [Source](https://dev.to/aimatey/the-seo-fix-your-vibe-coded-vitereact-site-needs-without-nextjs-4144)
- [ ] #745 **Structured data and meta tags added by JavaScript never reach crawlers** — schema (machine-readable facts for rich results) and tags set at runtime are missing from the HTML, so no rich snippets and no previews. (~4)
- [ ] #746 **Key content tucked into a script file or behind tabs** — text kept in a JS file (even one named llms.txt), or loaded only when someone opens a tab or accordion. Text already in the HTML inside an accordion is fine. (~3)
- [ ] #747 **Late-loading content is missing even after prerendering** — anything fetched after the first render (lazy loading, data calls) can be absent from the copy crawlers get. (~2)
- [ ] #748 **Bot-only prerendering confuses SEO tools** — when only verified bots get the full page, link checkers and third-party SEO scanners still see an empty app and report false problems. (~2)
- [ ] #749 **Stale prerendered copies you can't refresh** — the crawler copy updates on the platform's schedule, and a proxy (such as Cloudflare in proxy mode) in front of the domain can stop updates entirely. (~2) [Source](https://dev.to/jbobbink/why-lovabledev-sites-struggle-with-search-engine-and-llm-indexing-36kp)
- [ ] #750 **The builder's "SEO score" looks great while the real problem remains** — a site can score over 90% in a built-in check while Google gets an empty shell. Lighthouse scores can also hide deeper issues. (~3) [Source](https://aitowordpress.pages.dev/blog/why-ai-website-not-ranking-google/)
- [ ] #751 **You can't choose how pages are built** — some platforms fix the rendering method, so users can't pick "plain HTML first". (~3)
- [ ] #752 **Patch-on workarounds instead of real fixes** — `<noscript>` fallbacks, paid prerender services and bot-routing Cloudflare Workers get bolted on afterwards. (~4) [Source](https://aitowordpress.pages.dev/blog/ai-website-seo-guide/)

### 7.2 Indexing switches and launch setup

- [ ] #753 **"Hide from search" / noindex left on after launch** — a hidden builder setting or a template leftover tells Google to skip the whole site. (~6) [Source](https://forum.figma.com/report-a-problem-6/sharing-my-figma-make-seo-journey-important-lesson-52238)
- [ ] #754 **Password or "private" mode left on** — Google gets "unauthorized" and can't index anything. Restricted projects never appear in search. (~2)
- [ ] #755 **Site still lives on the builder's subdomain** — branded workspace URLs don't rank, and a custom domain (needed for search) costs a paid plan. (~3)
- [ ] #756 **Search Console never set up** — the site was never verified with Google and no sitemap was submitted, so Google has no reason to hurry. Re-verify after a domain change. (~6) [Source](https://www.searchenginejournal.com/googles-john-mueller-flags-seo-issues-in-vibe-coded-website/558393/)
- [ ] #757 **No sitemap** — the list of pages for search engines is missing, so discovery is slow. (~7)
- [ ] #758 **Sitemap points at the wrong domain** — it lists the preview address, placeholder or relative URLs instead of the real domain, and Google rejects it. (~3) [Source](https://dev.to/edom87/i-vibe-coded-beautiful-web-apps-but-ai-still-cant-create-a-simple-sitemap-for-google-search-18nn)
- [ ] #759 **Sitemap breaks or goes stale in production** — it works in preview but 404s live, gets wrapped in HTML by app routing, or never adds new pages. (~3)
- [ ] #760 **robots.txt missing, too strict or full of junk rules** — robots.txt is the crawler rules file. It's absent, blocks useful paths, or has rules that do nothing. (~6)
- [ ] #761 **Trying to "noindex" through robots.txt** — robots.txt can't keep a page out of Google. You need a robots meta tag or header. Sitemaps that list noindexed pages send mixed signals. (~2) [Source](https://github.com/markfulton/VibeCodingSEO)
- [ ] #762 **Stuck in "Discovered / Crawled – currently not indexed"** — Google knows the pages but won't index them. One site had 1 of 36 URLs indexed. (~6) [Source](https://dev.to/aimatey/the-seo-fix-your-vibe-coded-vitereact-site-needs-without-nextjs-4144)
- [ ] #763 **Expecting instant traffic from a brand-new domain** — new sites take weeks to months to show up, with or without AI. Builders launch "into a void" without backlinks or promotion. (~5)
- [ ] #764 **Builder SEO checks don't re-run on publish** — a manual review needs a rescan after changes, so later edits can quietly break things. (~2)

### 7.3 Addresses: canonicals, www, HTTPS, slashes, redirects

- [ ] #765 **No canonical tag, or a wrong one** — duplicate versions of a page split ranking signals, or the canonical points to a preview or another page. (~8)
- [ ] #766 **www and non-www both live** — Google indexes one at random. Pick one, redirect the other and set canonical links. (~3) [Source](https://aitowordpress.pages.dev/blog/ai-website-seo-guide/)
- [ ] #767 **http vs https mix-ups** — old http URLs, http links in the site, and "redirect error" warnings in Search Console. (~4)
- [ ] #768 **Trailing-slash mismatches** — `/about` and `/about/` disagree between the framework, the host, the sitemap and internal links. That creates redirects and duplicates. (~4)
- [ ] #769 **Redirects lost when moving to a new site or host** — moving off a CMS or switching hosts drops old 301 redirects (permanent "moved" signals), metadata and sitemap rules, and rankings fall. (~3)
- [ ] #770 **Auto-made URL slugs that change** — AI-generated slugs are long or messy, and renaming a title silently changes the URL with no redirect. (~2)
- [ ] #771 **Duplicate URLs from parameters, filters and sorting** — dynamic routes create copies of a page under `?x=` addresses. (~3)
- [ ] #772 **Pagination and infinite scroll hide deeper content** — no crawlable "page 2" links, or all pages canonicalized to page 1. (~2)

### 7.4 Page titles, descriptions and share previews

- [ ] #773 **Same title and description on every page** — one app-wide title wastes the strongest ranking signal on every page. (~8)
- [ ] #774 **Default or junk titles** — "Vite App", placeholder text, or a build tag like "v595.0.1" in the title. 30% of 312 apps had a missing, default or unclear title. (~4)
- [ ] #775 **Missing or generic meta descriptions** — the snippet under the link in Google is left empty or vague, so fewer people click. (~5) [Source](https://dev.to/kaplich/i-analyzed-100-vibe-coded-websites-and-found-these-common-mistakes-5275)
- [ ] #776 **No social preview (Open Graph) image or text** — shared links show a blank or generic card. 20% of 312 AI-built apps did. (~7)
- [ ] #777 **Share images in the wrong size or format** — use 1200×630, keep files small, use absolute https URLs. WhatsApp shows nothing for large files. (~2)
- [ ] #778 **Old previews stick after a fix** — LinkedIn and Facebook cache share cards, so changes don't show until you clear their cache with their debug tools. (~2)
- [ ] #779 **Template leftovers** — default favicons, a stale copyright year, and wrong social handles in metadata. (~2)
- [ ] #780 **"Cargo-cult" SEO extras** — the AI adds keyword/author meta tags, hreflang on a one-language site, hidden H1s and junk robots rules that do nothing or look spammy. (~2)

### 7.5 Page structure

- [ ] #781 **Broken heading order** — several H1s, skipped levels (H1 to H4), headings picked for size, not meaning. (~7)
- [ ] #782 **Weak internal linking and orphan pages** — pages are generated one at a time and nothing links them together. (~5)
- [ ] #783 **No structured data (schema)** — no machine-readable facts (organization, breadcrumbs, local business) for rich results and AI answers. FAQ markup no longer gives rich results. (~6)
- [ ] #784 **Invalid or unsupported structured data** — syntax errors, retired types, or types Google doesn't use at all. (~3) [Source](https://www.searchenginejournal.com/googles-john-mueller-flags-seo-issues-in-vibe-coded-website/558393/)
- [ ] #785 **One bad template breaks hundreds of pages** — a flaw in a shared layout repeats wrong titles or broken schema on every page made from it. (~2)
- [ ] #786 **AI edits quietly undo SEO later** — a later prompt removes tags, links or schema, and nothing catches it. (~3)

### 7.6 Content quality and Google's policies

- [ ] #787 **Thin sites: too few pages, too few words** — four to six generated pages with boilerplate give Google little to rank. (~4) [Source](https://aitowordpress.pages.dev/blog/why-ai-website-not-ranking-google/)
- [ ] #788 **Made-up facts and stats in AI-written pages** — invented numbers, quotes and studies hurt trust. (~1)
- [ ] #789 **Mass-produced AI pages can break Google's spam rules** — "scaled content abuse" means many low-value pages made mainly to rank, AI-made or not. City-by-city "doorway" pages are also banned. A manual action can remove a site from Google. (~2) [Source](https://developers.google.com/search/docs/essentials/spam-policies.md.txt)
- [ ] #790 **No blog or CMS, so no new content** — sites without a publishing tool stay small. (~2)
- [ ] #791 **Blog bolted on as a subdomain** — blog.site.com can be treated as a site of its own. site.com/blog is simpler to keep together. (~1)

### 7.7 AI search visibility (GEO/AEO = getting cited by ChatGPT, Claude, Perplexity)

- [ ] #792 **Invisible to AI answer engines** — their crawlers download the HTML but don't run JavaScript, so client-rendered sites aren't cited even when they rank on Google. (~8) [Source](https://vercel.com/blog/the-rise-of-the-ai-crawler?ref=t01.li)
- [ ] #793 **llms.txt confusion** — llms.txt is a proposed "summary for AI" file. Google says it doesn't use it. Some checklists still call it a must-have, and one site hid key content in it. (~4) [Source](https://www.stanventures.com/news/how-to-build-seo-into-vibe-coded-sites-7225.md.txt)
- [ ] #794 **AI crawlers hit many dead links** — about a third of ChatGPT and Claude crawler fetches land on 404 pages (Google: 8%). Stable URLs and clean redirects matter more. (~2) [Source](https://vercel.com/blog/the-rise-of-the-ai-crawler?ref=t01.li)
- [ ] #795 **No deliberate choice about AI bots** — owners never decide whether to allow or block AI crawlers, which take far more than they send back. (~3)

### 7.8 Tracking, email and languages

- [ ] #796 **No analytics or conversion tracking** — 68% of 312 AI-built apps had no visible analytics tool. (~4)
- [ ] #797 **Multilingual done wrong** — hreflang (tags linking language versions) missing, with bad codes or no return links, or added to a one-language site. Builders' docs barely cover multilingual sites. (~6)
- [ ] #798 **Local business basics missing** — no LocalBusiness schema, no specifics about the area served. Mostly mentioned only in passing. (~2)

### 7.14 Web basics often missing

- [ ] #828 **No RSS feed** — blogs ship without a feed (the file that lets feed readers follow a site). When an AI adds one it can break things: a Copilot-made feed stopped a whole blog from exporting. Astro's feed needs the site address set, or the links in it break. (~2) [Source](https://blog.fortrabbit.com/vibe-coding-an-rss-feed)
- [ ] #829 **No print styles** — menus, sidebars and sticky headers get printed too, and fixed-position parts break the printed layout. A short print stylesheet fixes it. (~2)
- [ ] #830 **Phone numbers and emails you can't tap** — plain text instead of `tel:` and `mailto:` links, so phone visitors have to copy them by hand. Write numbers in +country format. A `*` or `#` in the number stops an iPhone from dialing. (~2)
- [ ] #831 **No security.txt** — no small file telling researchers how to report a security hole, so reports go to a general inbox or nowhere. Only about 1% of large sites have one, and fewer than half of those are valid. humans.txt (a credits file) is a rarer nice-to-have. (~3)
- [ ] #832 **No real 404 page** — a client-rendered app has no fallback page unless you add one, so an unknown address shows a blank screen with no link home and no search. (~1)
- [ ] #833 **Incomplete icon set** — only one small favicon: no 180-pixel Apple icon for phone home screens, no app-manifest icons, no version that stays visible on dark browser tabs. (~2) [Source](https://evilmartians.com/chronicles/how-to-favicon-in-six-files-that-fit-most-needs)
- [ ] #834 **Dark mode that ignores the device setting** — a two-way light/dark switch starts in light and, after one click, never follows the system again. The fix is three choices, with "Auto" as the default. (~2)
- [ ] #835 **White flash before dark mode** — dark-mode users see a white flash on every page load, because the theme is applied after the page is drawn. (~2)
- [ ] #836 **Password fields that confuse password managers** — login fields marked "new password", or not marked at all, so the browser offers a new password at login or doesn't fill in the saved one. One no-code app had every field marked "new-password". (~3)

### 7.18 Forms in site builders (beyond "form sends nowhere")

- [ ] #857 **Bots skip reCAPTCHA by posting straight to the form handler** — spam keeps coming with reCAPTCHA on, because bots send data to the handler directly without loading the page. Check on the server. (~3)
- [ ] #858 **Sending a form elsewhere switches off the built-in spam check** — a builder's own spam check may only run when the builder handles the submission. A custom form action (for example to a CRM) silently loses it. (~2)
- [ ] #859 **Spam eats paid submission limits** — plans that meter submissions bill you for bot traffic. (~1)
- [ ] #860 **Built-in filter lets "possible spam" through, and owners clean up by hand** — filters pass borderline spam, and some modes deliver flagged entries too. (~2)
- [ ] #861 **Agencies bolt on a third-party form backend** — tired of spam, agencies move every client form to services like Basin. That's one more account, bill and failure point per site. (~2)
- [ ] #862 **Form alerts land in the owner's spam folder** — builders tell owners to check spam, allowlist the sender and fix the domain's email settings. Leads sit unseen until then. (~3)
- [ ] #863 **Connected destinations break quietly** — a link to a spreadsheet or mailing tool can fail while the form still looks fine. Test it, and read the warning emails. (~3)
- [ ] #864 **Forms die first when a builder closes** — when a platform shuts down, forms, booking and checkout can stop weeks before the pages do. (~1)

