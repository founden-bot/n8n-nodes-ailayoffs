# n8n-nodes-ailayoffs

Official n8n community node, open dataset mirror, and Python/REST quickstart for [AI Layoffs](https://ailayoffs.org): primary-source US WARN Act layoff notices across 43 states and DC plus the verified AI Layoffs Register.

Built for **finance and wealth management teams (RIAs), recruiting and outplacement agencies, employment law practices, and workforce-analytics teams** tracking mass layoffs and facility closures 60 days ahead of effective dates.

[Installation](#installation) · [CSV & API Data Pass](#csv--api-data-pass-99mo) · [Operations](#operations) · [Python & Sheets Quickstart](#python--curl-quickstart) · [MCP Server](#remote-mcp-server) · [Resources](#resources)

## Installation

Follow the [installation guide](https://docs.n8n.io/integrations/community-nodes/installation/) in the n8n community nodes documentation: in n8n, open **Settings > Community Nodes > Install** and enter `n8n-nodes-ailayoffs`.

## CSV & API Data Pass ($99/mo)

For teams ingesting every US WARN filing into spreadsheets, CRMs, or internal models:

- **All-employers US WARN CSV (`GET /api/licensed/warn-notices.csv`)**: 9,574+ 2025+ listed and private US WARN notices across 43 states and DC, filterable by `?state=`, `?min_jobs=`, `?closure=true`, `?upcoming=true`, and `?since=YYYY-MM-DD`.
- **Ticker-keyed WARN CSV (`GET /api/licensed/warn-notices-by-ticker.csv`)**: 7,100+ historical US WARN filings since 2019 mapped to stock tickers.
- **High-limit REST API (`GET /api/v1/warn-notices`, `/api/v1/layoffs`, `/api/v1/company`)**: up to 1,000 rows and 365 days per request, JSON or `format=csv`, closure and upcoming filters.
- **Self-serve activation**: [$99/month or $990/year](https://ailayoffs.org/pricing?from=github#pro-plans) (1 seat) or **$249/month ($2,490/year) 5-seat Team Data Pass** (self-serve Team Seat Manager + single Stripe business tax invoice) with instant API key provisioning, or start with a free 30-day evaluation key at [ailayoffs.org/integrations](https://ailayoffs.org/integrations).

Lower-volume alternatives: [Pro Layoff Alerts ($29/mo, 14-day free trial)](https://ailayoffs.org/layoff-alerts), [one-time US WARN CSV ($49)](https://ailayoffs.org/warn-notices/download), or per-lookup company enrichment ($0.04 per matched company, misses free).

## Operations

**AI Layoffs Trigger** (polling)
- **New WARN Notice**: each new US WARN notice, filterable by US state codes, employer keywords, or minimum jobs affected.
- **New Layoff**: each job cut AI Layoffs records worldwide, optionally filtered to AI-linked cuts, country, or employer.

**AI Layoffs**
- **Company > Find Layoffs**: one company's job cuts, employer statements on AI and headcount, and US WARN notices since 2019, by web domain, ticker, or company name.
- **WARN Notice > Get Many**: newest US WARN notices with state, closure, upcoming, headcount, and `since` filters.
- **Layoff > Get Many**: newest job cuts recorded worldwide.

The AI Layoffs node can also be used as a tool by n8n's AI Agent.

## Python & cURL Quickstart

See [examples/warn_data_pass_quickstart.py](./examples/warn_data_pass_quickstart.py) for a zero-dependency Python client that pulls filtered US WARN CSV and JSON feeds into pandas, Excel, or Slack/CRM workflows.

```bash
# Download upcoming US facility closures (50+ jobs) as CSV
curl -s -H "Authorization: Bearer $AILAYOFFS_API_KEY" \
  "https://ailayoffs.org/api/licensed/warn-notices.csv?upcoming=true&closure=true&min_jobs=50" \
  -o upcoming_closures.csv

# Query California WARN notices from the last 30 days as JSON
curl -s -H "Authorization: Bearer $AILAYOFFS_API_KEY" \
  "https://ailayoffs.org/api/v1/warn-notices?state=CA&limit=200"
```

## Remote MCP Server

AI Layoffs exposes a free, keyless Streamable HTTP MCP server (`org.ailayoffs/ai-layoffs`) for Claude, Cursor, ChatGPT, and custom agents:

- **Endpoint**: `https://ailayoffs.org/api/mcp`
- **Discovery manifests**: `https://ailayoffs.org/.well-known/mcp/server-card.json` and `https://ailayoffs.org/.well-known/agent-card.json`
- **Tools**: `search_warn_notices`, `get_company`, `search_events`, `get_index`, `count_job_losses`, `calculate_severance_runway`, `get_layoff_recovery_guide`

## Credentials

1. Activate instant access at [ailayoffs.org/pricing#pro-plans](https://ailayoffs.org/pricing?from=github#pro-plans) ($99/mo CSV & API Data Pass) or request a free 30-day key at [ailayoffs.org/integrations](https://ailayoffs.org/integrations).
2. In n8n, create an **AI Layoffs API** credential and paste your Bearer API key.

## Compatibility

Built and tested with n8n 1.x (n8n nodes API version 1). No runtime dependencies.

## Resources

- [CSV & API Data Pass Pricing ($99/mo)](https://ailayoffs.org/pricing?from=github#pro-plans)
- [OpenAPI 3.1 Specification](https://ailayoffs.org/api/v1/openapi.json)
- [AI Layoffs Integrations Guide (Zapier, Make, n8n, Google Sheets, Airtable)](https://ailayoffs.org/integrations)
- [CC BY 4.0 Open Dataset Mirror](./dataset/README.md)
- [US WARN Notice Database](https://ailayoffs.org/warn-notices)

## Version history

- 0.1.0: first release (trigger, company lookup, WARN notices and layoffs).

## Node.js CLI & Client (`@ailayoffs/warn-cli`)

Query US WARN notices and export filtered Data Pass CSVs straight from the terminal or Node.js 18+ with zero dependencies:

```bash
# Keyless live index & US WARN search
npx @ailayoffs/warn-cli index
npx @ailayoffs/warn-cli search "california"

# Full 2025+ all-employer US WARN CSV (Data Pass: $99/mo at https://ailayoffs.org/pricing#pro-plans)
AILAYOFFS_API_KEY=your_key npx @ailayoffs/warn-cli export-warn --state CA,NY --min-jobs 50 > warn.csv
```

## B2B Sales, RevOps & Clay Signal Feed Template

For B2B sales leaders, RevOps teams, and outbound agencies routing domain-matched US WARN filings and verified AI-replacement restructurings into Clay, HubSpot, Salesforce, or Slack:

- Ready-to-import workflow JSON: [`examples/n8n-revops-layoff-signals.json`](examples/n8n-revops-layoff-signals.json) (polls `GET https://ailayoffs.org/api/v1/revops-feed?window=recent-30d&has_domain=true&min_jobs=50`, deduplicates on `signal_id`, classifies the outbound play, and forwards to a Clay Webhook or CRM node).
- Interactive signal explorer, target-account matcher, free 25-row Clay CSV sample, and self-serve Stripe Data Pass ($99/mo Individual or $249/mo 5-Seat Team): https://ailayoffs.org/data/revops
