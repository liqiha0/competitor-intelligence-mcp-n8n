# Competitor Intelligence MCP, Real-Time APIs & n8n Workflows

Zero-proxy **n8n automation workflows**, **Multi-Tenant Real-Time HTTPS APIs**, **TypeScript/Python SDK snippets**, and **Claude/Cursor MCP configs** connecting **8 live B2B intelligence Apify Actors** without headless browsers or third-party proxy subscriptions.

## Live Apify Store Actors Powered by This Kit

| Intelligence Source | Live Apify Actor | Real-Time Server API Base URL |
| --- | --- | --- |
| **Google & YouTube Ads** | [Google Ads Transparency Center Scraper & Server API](https://apify.com/liqihao/google-ads-transparency-intel) | `https://liqihao--google-ads-transparency-intel.apify.actor` |
| **Google News & URL Decoder** | [Google News Scraper & Real-Time Article API](https://apify.com/liqihao/google-news-intel) | `https://liqihao--google-news-intel.apify.actor` |
| **Google Play Reviews & Installs** | [Google Play Reviews & App Intelligence API](https://apify.com/liqihao/google-play-intel) | `https://liqihao--google-play-intel.apify.actor` |
| **Apple App Store Reviews & Charts** | [Apple App Store Reviews, Charts & App API](https://apify.com/liqihao/apple-app-store-intel) | `https://liqihao--apple-app-store-intel.apify.actor` |
| **SEC EDGAR Filings & XBRL KPIs** | [SEC EDGAR Filings, Financials & Search API](https://apify.com/liqihao/sec-edgar-intel) | `https://liqihao--sec-edgar-intel.apify.actor` |
| **Shopify App Store VoC** | [Shopify App Store Pain-Point & Review Intelligence](https://apify.com/liqihao/shopify-appstore-intel) | Batch & Dataset API |
| **ATS Hiring Signals** | [ATS Hiring Signals (Greenhouse, Lever & Ashby)](https://apify.com/liqihao/ats-hiring-signals) | Batch & Dataset API |
| **UK Corporate Registry** | [UK Companies House B2B Registry](https://apify.com/liqihao/uk-companies-house-intel) | Batch & Dataset API |

> **Preset Ad Spy Task**: [YouTube Ads Competitor Spy](https://apify.com/liqihao/google-ads-transparency-intel/examples/youtube-ads-competitor-spy) · **1-Star Play Store Radar**: [Google Play 1-Star Bug & Churn Radar](https://apify.com/liqihao/google-play-intel/examples/competitor-1star-bug-radar) · **1-Star iOS Radar**: [iOS App Store 1-Star Bug & Churn Radar](https://apify.com/liqihao/apple-app-store-intel/examples/ios-1star-bug-churn-radar) · **Big Tech SEC Filings Tracker**: [Big Tech SEC 10-K, 8-K & Form 4 Insider Tracker](https://apify.com/liqihao/sec-edgar-intel/examples/mag7-sec-filings-insider-tracker) · **AI News Digest**: [AI & Tech News Daily Digest](https://apify.com/liqihao/google-news-intel/examples/ai-news-daily-digest)

---

## 1. n8n Workflow Templates (Zero Community Nodes)

### Recommended (v2): AI Multi-Source Competitor Intelligence Radar

Use [`n8n/ai-competitor-intelligence-radar-v2.json`](n8n/ai-competitor-intelligence-radar-v2.json) for a full end-to-end competitive intelligence pipeline powered by **native n8n + official LangChain nodes** and **3 live Apify Server Actors** (`google-ads-transparency-intel`, `google-news-intel`, `google-play-intel`):

- **Google Sheets Watchlist & Delta Deduplication**: Reads active competitors from `Watchlist` and deduplicates against `SignalsLog` (`signalId`) so you only analyze and archive net-new signals.
- **Parallel 3-Source Collection**: Fetches 30+ day evergreen Google/YouTube ads, decoded breaking news (`when=7d`), and 1-star Google Play bug complaints in parallel with `continueRegularOutput` error resilience.
- **AI Executive Brief & Conditional Routing**: Synthesizes prioritized strategic briefs with `OpenAI Chat Model` + `Structured Output Parser`, escalates `high`-priority shifts to Slack, and emails the weekly digest via Gmail.

### Lightweight Starter (v1): Google & YouTube Ads Monitor

Use [`n8n/competitor-evergreen-google-ads-monitor.json`](n8n/competitor-evergreen-google-ads-monitor.json) to monitor competitor domains weekly, filter for proven `30+` day evergreen ads, upsert into Google Sheets (`creativeId` deduplicated), and generate a weekly Markdown digest.

1. Download or copy [`n8n/ai-competitor-intelligence-radar-v2.json`](n8n/ai-competitor-intelligence-radar-v2.json) (or the v1 starter).
2. In n8n, open **Workflows → Import from File** (or paste JSON).
3. In the Apify HTTP nodes, create a **Header Auth** credential named `Apify Bearer Token (Header Auth)`:
   - **Name**: `Authorization`
   - **Value**: `Bearer YOUR_APIFY_TOKEN`
4. Configure your Google Sheets (`Watchlist` & `SignalsLog` tabs for v2, or `EvergreenAds` for v1), OpenAI credential, and optional Slack/Gmail channels.

---

## 2. Real-Time Server Actor APIs (Zero Polling)

Call all three Standby Multi-Tenant Server Actors synchronously over plain HTTPS:

```bash
# 1. Google & YouTube Evergreen Ads ($2.00 / 1k creatives)
curl -X POST "https://liqihao--google-ads-transparency-intel.apify.actor/v1/ads" \
  -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"domain":"shopify.com","format":"VIDEO","minDaysActive":30,"includeDetails":true,"extractYouTube":true,"limit":10}'

# 2. Google News with Real Publisher URL Decoding ($1.50 / 1k headlines)
curl -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  "https://liqihao--google-news-intel.apify.actor/v1/news?query=OpenAI&when=7d&decodeUrls=true&limit=10"

# 3. Google Play 1-Star Reviews & Exact Install Metadata ($0.40 / 1k reviews)
curl -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  "https://liqihao--google-play-intel.apify.actor/v1/reviews?appId=com.openai.chatgpt&sort=newest&score=1&limit=10"

# 4. Apple App Store Reviews & Top Charts ($0.40 / 1k reviews)
curl -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  "https://liqihao--apple-app-store-intel.apify.actor/v1/reviews?appId=6448311069&country=us&score=1&limit=10"

# 5. SEC EDGAR Filings & Standardized US-GAAP Financials ($1.00 / 1k filings)
curl -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  "https://liqihao--sec-edgar-intel.apify.actor/v1/filings?ticker=AAPL&forms=10-K,8-K,4&limit=10"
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

## 3. Claude Desktop & Cursor MCP Integration

Use [`mcp/claude-desktop-config.json`](mcp/claude-desktop-config.json) or [`mcp/cursor-mcp.json`](mcp/cursor-mcp.json) to connect your AI assistant directly to the Actor, and see [`mcp/sample-prompts.md`](mcp/sample-prompts.md) for 5 ready-to-run competitive research prompts.

---

## Why Teams Switch to This Workflow

- **Real-time Server API + Batch**: Call `/v1/ads` synchronously from n8n/Make/AI agents or run full batch sweeps.
- **Evergreen winner detection**: Automatically calculates `daysActiveSpan`, `isEvergreenWinner` (`30+` days live), and `longevityTier` (`new`, `testing`, `proven`, `evergreen`).
- **YouTube video extraction**: Pulls exact `youtubeVideoId`, `youtubeVideoUrl`, and thumbnail links via pure HTTP.
- **EU DSA reach & targeting**: Returns `platforms` (`Google Search`, `YouTube`, `Google Shopping`, `Maps`), active ISO-2 countries, `euTotalReach`, and audience targeting flags.
- **Predictable volume-discounted pricing**: `$2.00 / 1k` creatives on the Free tier (`$1.40 / 1k` on Gold+), zero proxy overhead, and `$0` on empty results or `/health` checks.

## Sample API Response Item

```json
{
  "creativeId": "CR00357288450929459201",
  "advertiserId": "AR01625195283841286145",
  "advertiserName": "Shopify Inc.",
  "domain": "shopify.com",
  "format": "VIDEO",
  "daysActiveSpan": 585,
  "isEvergreenWinner": true,
  "longevityTier": "evergreen",
  "youtubeVideoId": "hgxfmuyMkzE",
  "youtubeVideoUrl": "https://www.youtube.com/watch?v=hgxfmuyMkzE",
  "platforms": ["YouTube"],
  "regionCount": 22,
  "euTotalReach": 1000,
  "transparencyUrl": "https://adstransparency.google.com/advertiser/AR01625195283841286145/creative/CR00357288450929459201"
}
```

## License

MIT — see [LICENSE](LICENSE).
