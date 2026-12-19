# 2026-2027 Tech & AI Layoffs Dataset & US WARN Feed (CC BY 4.0)

An open, primary-source-verified dataset of corporate job cuts linked to AI, published by [AI Layoffs](https://ailayoffs.org) under **CC BY 4.0**, alongside our daily-updated US WARN Act database covering 43 states and DC.

## Live Keyless Endpoints (Updated Daily)

- **Live JSON Index & Register**: `https://ailayoffs.org/api/index`
- **Live Complete Register CSV**: `https://ailayoffs.org/api/register.csv`
- **US WARN Notice Search JSON**: `https://ailayoffs.org/api/warn/search?q=<employer>`
- **Remote MCP Server (Streamable HTTP, no key)**: `https://ailayoffs.org/api/mcp` ([docs](https://ailayoffs.org/mcp))
- **OpenAPI 3.1 Spec**: `https://ailayoffs.org/api/v1/openapi.json`
- **Agent & AI Docs**: `https://ailayoffs.org/.well-known/agent-card.json`, `https://ailayoffs.org/llms.txt`, `https://ailayoffs.org/llms-full.txt`

## Full US WARN CSV & API Data Pass ($99/mo)

Need every listed and private US WARN notice (9,574+ notices since Jan 2025 across 43 states and DC, plus 7,100+ ticker-keyed notices since 2019) updated daily for finance, recruiting, outplacement, employment law, or workforce analytics?

- **All-employers CSV**: `GET https://ailayoffs.org/api/licensed/warn-notices.csv` (`?state=`, `?min_jobs=`, `?closure=true`, `?upcoming=true`, `?since=`)
- **Ticker-keyed CSV (2019+)**: `GET https://ailayoffs.org/api/licensed/warn-notices-by-ticker.csv`
- **REST API (up to 1,000 rows / 365 days)**: `GET https://ailayoffs.org/api/v1/warn-notices`
- **Self-serve checkout**: [Activate CSV & API Data Pass ($99/mo or $990/yr)](https://ailayoffs.org/pricing?from=github-dataset#pro-plans)
- **Python quickstart**: [../examples/warn_data_pass_quickstart.py](../examples/warn_data_pass_quickstart.py)

## Included Snapshots

- `ai-layoffs-register.csv`: source-cited AI layoff events with employer quotes and evidence tiers
- `summary-by-company.json`: companies with disclosed role totals and latest dates
- `summary-by-sector.json`: industry sector rollups
- `LICENSE`: CC BY 4.0

## Commercial & Academic Options

- [CSV & API Data Pass ($99/mo) & Pro Alerts ($29/mo)](https://ailayoffs.org/pricing?from=github-dataset#pro-plans)
- [One-Time US WARN Notices CSV ($49)](https://ailayoffs.org/warn-notices/download)
- [Academic Research Licence ($990/yr)](https://ailayoffs.org/data/research-licence)
- [Institutional Ticker Feed (30-day free trial)](https://ailayoffs.org/data/layoff-dataset)
- [B2B Sponsorships](https://ailayoffs.org/sponsor)
