# Moving, copying and handing over a site

Contents: 1. Before moving · 2. Domain and DNS · 3. Redirects · 4. Forms after a move or copy · 5. After an export · 6. Copies, transfers and restores · 7. The host · 8. What automatic checks miss · 9. Shops

Use with areas 3.11, 4.7 and 7.3 of the checklist, which hold the numbered items.

## 1. Before moving

- Save the old sitemap, redirects, titles and descriptions, form messages and tracking codes.
- List every page and decide where each goes.

## 2. Domain and DNS

- Copy every DNS record before changing nameservers, not only MX. SPF, DKIM, DMARC and site-ownership records (TXT or CNAME) keep email and logins working.
- Before changing nameservers, turn DNSSEC off at the registrar. Turn it on again at the new provider once the domain works. Left on, the domain can become unreachable. https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/
- CAA records, if there are any, must allow the new host's certificate authority, or HTTPS never arrives.
- Confirm the registrant's email within 15 days of registering a domain or changing its contact details, or the registrar can suspend it.
- Don't move DNS and launch on the same day. Move first, check that `www`, the bare domain and email all work, then launch.
- Allow up to 48 hours before calling DNS or HTTPS broken.
- Keep the staging or builder address out of search while the real domain stays in.

## 3. Redirects

- Send each old page to its closest match. Many old pages sent to the homepage may be treated as missing pages. https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
- One hop, straight to the final address: no chains or loops, no targets that don't exist, no rule that hides a live page.
- A page that is gone for good with no close match answers 410 or 404. Don't redirect it to the homepage.
- Check for a real 301 or 308. If the host can only write a page that forwards, the delay must be 0 seconds: Google reads a delayed one as temporary. https://developers.google.com/search/docs/crawling-indexing/301-redirects
- Keep the query string, so campaign tags survive. Test redirects under each language folder.
- After deleting or unpublishing a page, fix the menu, text and form "thank you" links that point to it.
- Keep redirects at least a year.
- After the move, check that Search Console is still verified and submit the new sitemap. If the domain or subdomain changed, also use the Change of Address tool.

## 4. Forms after a move or copy

- Send a real test from the live address and see it arrive, then delete it.
- Check who receives messages. Changing the account's email may not change the form's recipients; an unsubscribe or a bounce can stop them quietly.
- Check the monthly limit and what happens beyond it.
- Check spam protection keys for the new domain.

## 5. After an export

- Exports often leave out collection content, forms, search, shop, SEO details, languages and scripts. Compare page by page with the original.
- Search the code for the old builder's addresses: pictures and scripts may still load from there.
- An imported form may keep its look and send nothing. Meta descriptions may be gone.

## 6. Copies, transfers and restores

- A copied project can still use the original's database, keys and email. Search for them before anyone tests.
- After a copy, transfer or restore, check again: form recipients, spam keys, languages, custom code, domain.
- After removing a private file, open its old address and make sure it is gone.

## 7. The host

- Some free backends pause after about a week without use, and visits don't wake them. The site looks fine and the form fails. Check the plan.
- Hosts can add their own cookies, scripts or badges. Look at the published page, not only the code, and include them in the privacy policy. After a move, update that policy: new host, CDN, form service, analytics.
- Some ad blockers block addresses that start with "ad" or "ads" (a builder's claim).

## 8. What automatic checks miss

- A builder's check can pass empty pages, a logo with the wrong name, invented contact details and fields that don't send. Open every page.
- Audits often skip collection pages, password pages, the 404, lightboxes and pictures inside components. Check one of each by hand.
- Compare the finished site with the brief: an AI can drop a page and still say it is there. Confirm every email address and domain came from the owner.
- Preview runs with your own rights. Test signed out.
- Look for page-covering pop-ups. Google advises a small banner instead, unless the law requires the dialog. https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials

## 9. Shops

- Test every way to pay on the live domain, plus a free order and one below the minimum. Apple Pay usually needs each domain registered with the payment provider, `www` and subdomains included.
