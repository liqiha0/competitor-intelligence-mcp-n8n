# Sample Claude & Cursor MCP Prompts

Once you connect `liqihao/google-ads-transparency-scraper` (plus `google-play-reviews-scraper` & `ats-hiring-signals`) via `mcp/claude-desktop-config.json` or `mcp/cursor-mcp.json`, try these prompts:

1. **Find Competitor Evergreen Winners**
   > Use the Google Ads Transparency Actor to pull the top 20 ads for `shopify.com` that have been active for at least 30 days (`minDaysActive: 30`). Group them by format and summarize their longest-running value propositions.

2. **Extract Competitor YouTube Ad Creatives**
   > Look up `klaviyo.com` (`format: "VIDEO"`, `minDaysActive: 30`, `extractYouTubeVideoId: true`) and list all extracted `youtubeVideoUrl` links alongside how many countries each ad is running in.

3. **Benchmark EU Reach & Google Surfaces**
   > Compare `monday.com` vs `asana.com` in Germany (`region: "DE"`). Show how their ads split across Google Search, YouTube, and Shopping, and summarize EU DSA reach and audience targeting disclosures.

4. **Track Recent Creative Launches**
   > Check `notion.so` creatives shown in the US (`region: "US"`) since `2026-11-01` and separate brand-new tests (`< 7` days) from proven evergreen creatives.

5. **Resolve Verified Advertiser IDs First**
   > Search verified Google Ads Transparency advertiser profiles for `"hubspot"` and return their `advertiserId` (`AR...`), verification status, and estimated ad count range before fetching creatives.
