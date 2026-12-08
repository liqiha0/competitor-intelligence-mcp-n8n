# Competitor Intelligence MCP, Real-Time APIs & n8n Workflows

Zero-proxy **n8n automation workflows**, **Real-Time Standby HTTPS APIs**, **TypeScript/Python SDK snippets**, and **Claude/Cursor MCP configs** powered by **3 focused, low-cost Apify Actors** — no headless browsers and no third-party proxy subscriptions required.

## Live Apify Store Actors Powered by This Kit

| Intelligence Source | Live Apify Actor | Pricing (Free → Gold+) | Real-Time Standby API |
| --- | --- | --- | --- |
| **Google & YouTube Ads** | [Google Ads Transparency Scraper & Real-Time API](https://apify.com/liqihao/google-ads-transparency-intel) | `$1.00/1k` → `$0.70/1k` all-in | `https://liqihao--google-ads-transparency-intel.apify.actor` |
| **Google Play Reviews & Installs** | [Google Play Reviews & App Scraper API](https://apify.com/liqihao/google-play-intel) | `$0.10/1k` → `$0.07/1k` reviews | `https://liqihao--google-play-intel.apify.actor` |
| **Greenhouse, Lever & Ashby Jobs** | [Greenhouse, Lever & Ashby Jobs Scraper (ATS API)](https://apify.com/liqihao/ats-hiring-signals) | `$0.80/1k` → `$0.56/1k` jobs | Batch & Dataset API |

> **Preset Tasks**: [YouTube Ads Competitor Spy](https://apify.com/liqihao/google-ads-transparency-intel/examples/youtube-ads-competitor-spy) · [Google Search Text Ads Monitor](https://apify.com/liqihao/google-ads-transparency-intel/examples/google-search-ads-monitor) · [Google Play 1-Star Bug & Churn Radar](https://apify.com/liqihao/google-play-intel/examples/competitor-1star-bug-radar) · [Greenhouse Jobs & Tech Stack Scraper](https://apify.com/liqihao/ats-hiring-signals/examples/greenhouse-jobs-scraper) · [Ashby AI Startup Hiring Signals](https://apify.com/liqihao/ats-hiring-signals/examples/ashby-ai-startup-jobs)

---

## 1. Real-Time Standby APIs (Zero Polling)

Call both Standby Multi-Tenant Server Actors synchronously over plain HTTPS with your Apify token:

```bash
# 1. Google & YouTube Evergreen Ads ($1.00 / 1k creatives all-in)
curl -X POST "https://liqihao--google-ads-transparency-intel.apify.actor/v1/ads" \
  -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"domain":"shopify.com","format":"VIDEO","minDaysActive":30,"includeDetails":true,"extractYouTube":true,"limit":10}'

# 2. Google Play 1-Star Reviews & Exact Install Metadata ($0.10 / 1k reviews)
curl -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  "https://liqihao--google-play-intel.apify.actor/v1/reviews?appId=com.openai.chatgpt&sort=newest&score=1&limit=10"
```

### Run Local Code Examples

**TypeScript / Bun** ([`examples/fetch-ads.ts`](examples/fetch-ads.ts)):

```bash
APIFY_TOKEN="apify_api_..." bun run examples/fetch-ads.ts shopify.com
```

**Python 3 (zero external packages)** ([`examples/fetch_ads.py`](examples/fetch_ads.py)):

```bash
APIFY_TOKEN="apify_api_..." python3 examples/fetch_ads.py --domain shopify.com --format VIDEO --min-days 30 --out ads.csv
```

---

## 2. n8n Workflow Template (Zero Community Nodes)

Use [`n8n/competitor-evergreen-google-ads-monitor.json`](n8n/competitor-evergreen-google-ads-monitor.json) to monitor competitor domains weekly, filter for proven `30+` day evergreen Google & YouTube ads, upsert into Google Sheets (`creativeId` deduplicated), and generate a weekly Markdown digest:

1. Download or copy [`n8n/competitor-evergreen-google-ads-monitor.json`](n8n/competitor-evergreen-google-ads-monitor.json).
2. In n8n, open **Workflows → Import from File** (or paste JSON).
3. In the Apify HTTP node, create a **Header Auth** credential named `Apify Bearer Token (Header Auth)`:
   - **Name**: `Authorization`
   - **Value**: `Bearer YOUR_APIFY_TOKEN`
4. Configure your Google Sheet (`EvergreenAds` tab) and optional Slack/Gmail channel.

---

## 3. Claude Desktop & Cursor MCP Integration

Use [`mcp/claude-desktop-config.json`](mcp/claude-desktop-config.json) or [`mcp/cursor-mcp.json`](mcp/cursor-mcp.json) to connect your AI assistant directly to the Apify MCP Server, and see [`mcp/sample-prompts.md`](mcp/sample-prompts.md) for 5 ready-to-run competitive research prompts.

---

## Why Teams Switch to These Actors

- **All-in transparent pricing**: `$1.00/1k` Google Ads (no per-detail or proxy surcharges), `$0.10/1k` Google Play reviews (matching the lowest batch tier + real-time Standby), and `$0.80/1k` across 4 ATS boards (Greenhouse, Lever, Ashby, SmartRecruiters).
- **Real-time Standby API + Batch**: Query `/v1/ads` and `/v1/reviews` synchronously from n8n, Make, or AI agents without polling run queues.
- **Evergreen winner & YouTube ID extraction**: Computes `daysActiveSpan`, `isEvergreenWinner` (`30+` days live), `youtubeVideoId`, and EU DSA reach automatically.
- **Zero proxy overhead**: Pure HTTP/RPC extraction with `$0` billed on empty results or `/health` checks.

## License

MIT — see [LICENSE](LICENSE).
