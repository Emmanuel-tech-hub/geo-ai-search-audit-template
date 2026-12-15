## Technical GEO check: https://example.com

*Run on 2026-12-15 with `scripts/geo_check.py`*

**Technical GEO score: 50/100**

### AI crawler access (robots.txt not found, so everything is allowed by default)

| Crawler | Used by | Access |
| --- | --- | --- |
| GPTBot | OpenAI training | ✅ Allowed |
| OAI-SearchBot | ChatGPT search | ✅ Allowed |
| ChatGPT-User | ChatGPT browsing | ✅ Allowed |
| ClaudeBot | Anthropic / Claude | ✅ Allowed |
| Claude-SearchBot | Claude search | ✅ Allowed |
| PerplexityBot | Perplexity | ✅ Allowed |
| Google-Extended | Gemini / Google AI | ✅ Allowed |
| Googlebot | Google Search & AI Overviews | ✅ Allowed |
| Bingbot | Bing / Copilot | ✅ Allowed |
| Applebot-Extended | Apple Intelligence | ✅ Allowed |
| CCBot | Common Crawl (feeds many models) | ✅ Allowed |

### Page signals

| Check | Result |
| --- | --- |
| Homepage status | 200 |
| HTTPS | ✅ |
| llms.txt | ❌ |
| Sitemap | ❌  |
| Title | Example Domain |
| Meta description | ❌ missing |
| H1 count | 0 |
| Canonical | ❌ |
| Open Graph | ❌ |
| Structured data | ❌ none |
| Readable words | 27 |

### Priority fixes

1. Add an /llms.txt file that summarises the business for AI systems
2. Publish a sitemap.xml and reference it in robots.txt
3. Write a meta description (50-170 characters) that says what you do and where
4. Use exactly one H1 that names the main service
5. Add a canonical link tag
6. Add Open Graph title and description
7. Add Organization or LocalBusiness JSON-LD (name, address, phone, sameAs links)
8. Add more readable text (300+ words) answering what customers ask
