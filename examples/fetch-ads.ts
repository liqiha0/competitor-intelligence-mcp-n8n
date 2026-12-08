/**
 * Quickstart TypeScript/Bun example for Google Ads Transparency Real-Time Server Actor.
 *
 * Usage:
 *   export APIFY_TOKEN="apify_api_..."
 *   bun run examples/fetch-ads.ts shopify.com
 */

const BASE_URL = 'https://liqihao--google-ads-transparency-scraper.apify.actor';

interface AdvertiserSuggestion {
    advertiserId: string;
    advertiserName: string;
    countryCode: string | null;
    isVerified: boolean;
}

interface AdCreativeRecord {
    creativeId: string;
    advertiserName: string;
    domain: string | null;
    format: string;
    daysActiveSpan: number | null;
    longevityTier: string;
    isEvergreenWinner: boolean;
    platforms: string[];
    regions: string[];
    youtubeVideoUrl: string | null;
    transparencyUrl: string;
}

async function main(): Promise<void> {
    const token = process.env.APIFY_TOKEN?.trim();
    if (!token) {
        console.error('Error: APIFY_TOKEN environment variable is required.');
        console.error('Usage: APIFY_TOKEN="apify_api_..." bun run examples/fetch-ads.ts [domain]');
        process.exit(1);
    }

    const domain = (process.argv[2] ?? 'shopify.com').trim();
    const headers = {
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json',
    };

    console.log(`Looking up verified advertisers for "${domain}"...`);
    const advRes = await fetch(
        `${BASE_URL}/v1/advertisers?query=${encodeURIComponent(domain)}&limit=5`,
        { headers },
    );
    if (!advRes.ok) {
        throw new Error(`GET /v1/advertisers failed: HTTP ${advRes.status} ${await advRes.text()}`);
    }
    const advData = (await advRes.json()) as {
        advertisers: AdvertiserSuggestion[];
        domains: string[];
    };
    console.log(`Found ${advData.advertisers.length} advertiser match(es), ${advData.domains.length} domain(s).`);

    console.log(`\nFetching evergreen (30+ days) Google & YouTube creatives for "${domain}"...`);
    const adsRes = await fetch(`${BASE_URL}/v1/ads`, {
        method: 'POST',
        headers,
        body: JSON.stringify({
            domain,
            region: 'ALL',
            format: 'ALL',
            minDaysActive: 30,
            includeDetails: true,
            extractYouTube: true,
            limit: 10,
        }),
    });
    if (!adsRes.ok) {
        throw new Error(`POST /v1/ads failed: HTTP ${adsRes.status} ${await adsRes.text()}`);
    }

    const adsData = (await adsRes.json()) as {
        count: number;
        items: AdCreativeRecord[];
    };

    console.log(`Returned ${adsData.count} evergreen creative(s):\n`);
    console.table(
        adsData.items.map((ad) => ({
            creativeId: ad.creativeId,
            advertiser: ad.advertiserName,
            format: ad.format,
            daysActive: ad.daysActiveSpan,
            tier: ad.longevityTier,
            platforms: ad.platforms.join(', '),
            regionsCount: ad.regions.length,
            youtubeVideoUrl: ad.youtubeVideoUrl ?? '-',
        })),
    );
}

main().catch((err: unknown) => {
    console.error(err instanceof Error ? err.message : String(err));
    process.exit(1);
});
