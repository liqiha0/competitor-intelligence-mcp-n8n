#!/usr/bin/env python3
"""Zero-dependency Python 3 quickstart for the Google Ads Transparency Server Actor."""

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = "https://liqihao--google-ads-transparency-scraper.apify.actor"


def fetch_ads(
    token: str,
    domain: str,
    region: str = "ALL",
    ad_format: str = "ALL",
    min_days: int = 30,
    limit: int = 10,
) -> dict:
    payload = json.dumps(
        {
            "domain": domain,
            "region": region,
            "format": ad_format,
            "minDaysActive": min_days,
            "includeDetails": True,
            "extractYouTube": True,
            "limit": limit,
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        f"{BASE_URL}/v1/ads",
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "google-ads-transparency-starter/1.0",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        detail = err.read().decode("utf-8", "ignore")
        raise RuntimeError(f"API HTTP {err.code}: {detail}") from err


def write_csv(items: list[dict], out_path: str) -> None:
    fields = [
        "creativeId",
        "advertiserId",
        "advertiserName",
        "domain",
        "format",
        "daysActiveSpan",
        "longevityTier",
        "isEvergreenWinner",
        "platforms",
        "regions",
        "euTotalReach",
        "youtubeVideoUrl",
        "previewImageUrl",
        "transparencyUrl",
    ]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for item in items:
            row = {k: item.get(k, "") for k in fields}
            if isinstance(row["platforms"], list):
                row["platforms"] = ", ".join(row["platforms"])
            if isinstance(row["regions"], list):
                row["regions"] = ", ".join(row["regions"])
            writer.writerow(row)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Fetch evergreen competitor Google & YouTube ads via Apify Server Actor."
    )
    parser.add_argument("--domain", default="shopify.com", help="Advertiser domain (default: shopify.com)")
    parser.add_argument("--region", default="ALL", help="ISO-2 country code or ALL (default: ALL)")
    parser.add_argument("--format", default="ALL", choices=["ALL", "TEXT", "IMAGE", "VIDEO"], help="Creative format")
    parser.add_argument("--min-days", type=int, default=30, help="Minimum days active (default: 30)")
    parser.add_argument("--limit", type=int, default=10, help="Max items to return (1-50, default: 10)")
    parser.add_argument("--out", default="", help="Optional CSV output path")
    args = parser.parse_args()

    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("Error: APIFY_TOKEN environment variable is required.", file=sys.stderr)
        print('Usage: APIFY_TOKEN="apify_api_..." python3 examples/fetch_ads.py --domain shopify.com', file=sys.stderr)
        return 1

    data = fetch_ads(
        token=token,
        domain=args.domain,
        region=args.region,
        ad_format=args.format,
        min_days=args.min_days,
        limit=args.limit,
    )

    items = data.get("items", [])
    print(f"Fetched {len(items)} creative(s) for {data.get('target', args.domain)}:")
    for ad in items:
        yt = f" | YouTube: {ad['youtubeVideoUrl']}" if ad.get("youtubeVideoUrl") else ""
        plats = ", ".join(ad.get("platforms") or []) or "-"
        print(
            f"- [{ad.get('format')}] {ad.get('advertiserName')} | {ad.get('daysActiveSpan')}d "
            f"({ad.get('longevityTier')}) | {plats}{yt}"
        )

    if args.out:
        write_csv(items, args.out)
        print(f"\nSaved CSV to {args.out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
