<p align="center">
  <img src="assets/banner.svg" alt="GEO / AI search visibility audit template" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/dependencies-none-a3e635" alt="No dependencies">
  <img src="https://img.shields.io/badge/checks-11%20AI%20crawlers-2dd4bf" alt="11 AI crawlers">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT">
</p>

<p align="center"><b>A ready-to-use audit that answers one question for any business:<br>when a customer asks ChatGPT, Perplexity or Google AI for a recommendation, do you show up?</b></p>

---

## The problem

Customers now ask AI assistants: *"best dentist near me"*, *"which CRM for a small agency"*, *"who installs solar in Abidjan"*. The assistant gives **one short answer with a few names**.
If a business is blocked from AI crawlers, has no structured data, or never gets mentioned on other sites, it is simply not in that answer, however good its Google ranking was.

GEO (Generative Engine Optimisation) is the work of fixing that.

## What's in this template

| File | What it's for |
| --- | --- |
| [`TEMPLATE.md`](TEMPLATE.md) | The client report: weighted score, what AI says today, findings, 7/30/90-day plan, metrics |
| [`CHECKLIST.md`](CHECKLIST.md) | Everything to check, grouped by the six scored areas |
| [`scripts/geo_check.py`](scripts/geo_check.py) | Automated technical check: AI crawler access, llms.txt, sitemap, schema, page signals |
| [`examples/llms.txt`](examples/llms.txt) | A model `llms.txt` file to give clients |
| [`examples/sample-output-example-com.md`](examples/sample-output-example-com.md) | What the script produces |

## How the audit works

```mermaid
flowchart LR
    A[1 · Ask the AIs<br/>real customer questions] --> B[2 · Run geo_check.py<br/>technical access]
    B --> C[3 · Work the checklist<br/>content, authority, schema]
    C --> D[4 · Score<br/>6 weighted areas]
    D --> E[5 · Action plan<br/>7 / 30 / 90 days]
    E --> F[6 · Re-test monthly<br/>track AI mentions]
```

### Scoring

| Area | Weight | What it measures |
| --- | --- | --- |
| AI citability | 25% | Can an AI lift a clear, quotable answer from the site? |
| Brand authority | 20% | Is the business mentioned on sites AI trusts? |
| Content trust (E-E-A-T) | 20% | Real people, proof, credentials, fresh content |
| Technical access | 15% | Crawlers allowed, llms.txt, sitemap, clean HTML |
| Structured data | 10% | Organization / LocalBusiness / FAQ schema |
| Platform presence | 10% | Google Business Profile, directories, Reddit, YouTube |

## Run the technical check

No installs needed:

```bash
git clone https://github.com/Emmanuel-tech-hub/geo-ai-search-audit-template.git
cd geo-ai-search-audit-template

python scripts/geo_check.py https://your-client.com
python scripts/geo_check.py https://your-client.com --out audit-client.md   # save as Markdown
python scripts/geo_check.py https://your-client.com --json                  # raw data
```

It checks **11 crawlers**: GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, Googlebot, Bingbot, Applebot-Extended and CCBot. You get a **technical score out of 100** and a numbered list of fixes:

```text
**Technical GEO score: 50/100**
| GPTBot        | OpenAI training  | ✅ Allowed |
| PerplexityBot | Perplexity       | ✅ Allowed |
...
### Priority fixes
1. Add an /llms.txt file that summarises the business for AI systems
2. Publish a sitemap.xml and reference it in robots.txt
3. Write a meta description (50-170 characters) that says what you do and where
...
```

> If you see `CERTIFICATE_VERIFY_FAILED`, run `pip install certifi` once. Some Python installs ship without root certificates.

## Use it with a client

1. Ask the four AI assistants the customer questions in section 2 of the template and note who they recommend.
2. Run the script and paste the output into section 3.
3. Work through [`CHECKLIST.md`](CHECKLIST.md) and score each area.
4. Write the summary last, in plain words, for the owner rather than a developer.
5. Re-run monthly and show the change in AI mentions and score.

---

<p align="center">
Built by <a href="https://github.com/Emmanuel-tech-hub"><b>Emmanuel Nyong</b></a>, AI automation and AI-search visibility · English &amp; French
</p>
