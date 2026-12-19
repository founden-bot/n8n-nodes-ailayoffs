# US WARN Layoff Notices in Google Sheets, Excel Power Query, and Slack

This guide shows non-engineering teams (wealth advisors/RIAs, recruiting and outplacement agencies, employment law practices, industrial liquidators, and workforce-analytics teams) how to pull daily US WARN Act filings across 43 states and DC without writing backend code.

Get an instant Bearer API key with the **CSV & API Data Pass ($99/mo or $990/yr)** at [ailayoffs.org/pricing](https://ailayoffs.org/pricing?from=github-sheets#pro-plans), or test with a free 30-day key at [ailayoffs.org/integrations](https://ailayoffs.org/integrations).

## 1. Excel Power Query (Auto-Refreshing Workbook)

1. In Excel, open **Data > Get Data > From Other Sources > From Web**.
2. Switch to **Advanced**.
3. **URL parts**:
   `https://ailayoffs.org/api/licensed/warn-notices.csv?upcoming=true&min_jobs=50`
   (Optional filters: `state=CA,NY,TX`, `closure=true`, `since=2026-01-01`. For 2019+ stock-ticker-keyed filings, use `https://ailayoffs.org/api/licensed/warn-notices-by-ticker.csv`.)
4. Under **HTTP request header parameters**, add:
   - Header: `Authorization`
   - Value: `Bearer YOUR_API_KEY`
5. Click **OK > Load**. Click **Refresh All** anytime to pull the latest filings.

## 2. Google Sheets (Apps Script Daily Sync)

Open **Extensions > Apps Script**, paste the snippet below, set `API_KEY`, and add a daily time-driven trigger (e.g. 7:00 AM):

```javascript
function syncWarnNotices() {
  const API_KEY = "YOUR_API_KEY";
  const url = "https://ailayoffs.org/api/licensed/warn-notices.csv?upcoming=true&min_jobs=50";
  const res = UrlFetchApp.fetch(url, {
    headers: { Authorization: "Bearer " + API_KEY },
  });
  const rows = Utilities.parseCsv(res.getContentText());
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  sheet.clearContents();
  if (rows.length > 0) {
    sheet.getRange(1, 1, rows.length, rows[0].length).setValues(rows);
  }
}
```

## 3. Slack or Microsoft Teams (Live RSS Feed, No Key Required)

Receive new US WARN filings directly in a team channel:

- **Slack**: run `/feed subscribe https://ailayoffs.org/warn-notices/feed.xml` in any channel.
- **Feedly / Inoreader / Zapier RSS**: add `https://ailayoffs.org/warn-notices/feed.xml`.

## 4. AI Assistants (Claude, Cursor, ChatGPT via Remote MCP)

Connect the free keyless Streamable HTTP MCP server at `https://ailayoffs.org/api/mcp` (`org.ailayoffs/ai-layoffs`) to query WARN notices and verified AI layoff events in natural language.
