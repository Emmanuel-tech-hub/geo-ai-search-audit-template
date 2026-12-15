# GEO audit checklist

Use this while filling in [`TEMPLATE.md`](TEMPLATE.md). Each area maps to a row in the score table.

## AI citability (25%)
- [ ] Key pages open with a direct 1-2 sentence answer to the question the page targets
- [ ] Short, self-contained paragraphs (40-60 words) that make sense when quoted alone
- [ ] Facts AI can lift: prices or price ranges, areas served, hours, years in business, numbers
- [ ] An FAQ section written in the customer's own words
- [ ] Comparison or "how to choose" content for the main service

## Brand authority (20%)
- [ ] Business name appears the same way everywhere (website, Google, directories, social)
- [ ] Mentioned on third-party sites: local press, industry directories, partner sites
- [ ] Present where AI looks: Reddit threads, YouTube, LinkedIn company page, Wikipedia or Wikidata if eligible
- [ ] Recent, genuine reviews on Google and one industry platform

## Content trust / E-E-A-T (20%)
- [ ] About page with real people, photos, credentials and history
- [ ] Author names on articles, with a short bio
- [ ] Proof: case studies, before/after, certifications, licences
- [ ] Content updated in the last 12 months, with dates shown
- [ ] Clear contact details and a physical address (local businesses)

## Technical access (15%), covered by `scripts/geo_check.py`
- [ ] robots.txt allows GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, Bingbot
- [ ] `/llms.txt` exists (see [`examples/llms.txt`](examples/llms.txt))
- [ ] sitemap.xml published and listed in robots.txt
- [ ] Main content is in the HTML, not only rendered by JavaScript
- [ ] HTTPS, fast mobile load, one H1, title, meta description, canonical

## Structured data (10%)
- [ ] Organization or LocalBusiness JSON-LD with name, logo, address, phone, `sameAs` social links
- [ ] Service or Product schema on service/product pages
- [ ] FAQPage schema where there is FAQ content
- [ ] Review / AggregateRating **only if** reviews are real and shown on the page

## Platform presence (10%)
- [ ] Google Business Profile complete: categories, services, photos, posts, Q&A
- [ ] Bing Places listing claimed
- [ ] Listed in the top 3 directories for the industry and country
- [ ] Active on at least one platform where customers ask questions (Reddit, Facebook groups, YouTube)
