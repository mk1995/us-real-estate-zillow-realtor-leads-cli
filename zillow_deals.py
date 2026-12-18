#!/usr/bin/env python3
"""Scrape Zillow listings and rank homes priced below Zestimate via devil_port369-owner/zillow-scraper."""
import argparse
import csv
import os
import sys
from apify_client import ApifyClient

ACTOR_ID = "devil_port369-owner/zillow-scraper"
FIELDS = [
    "formattedAddress", "city", "state", "zipCode", "homeType", "listPrice",
    "zestimate", "zestimate_discount_usd", "zestimate_discount_pct",
    "beds", "baths", "sqft", "daysOnZillow", "agentName", "brokerName", "propertyUrl",
]


def main() -> int:
    p = argparse.ArgumentParser(description="Scrape Zillow listings & sort below-Zestimate deals.")
    p.add_argument("--locations", nargs="+", required=True, help="US cities or ZIP codes")
    p.add_argument("--listing-type", default="for_sale", choices=["for_sale", "for_rent", "sold"])
    p.add_argument("--max-items", type=int, default=100)
    p.add_argument("--out", default="zillow_deals.csv")
    args = p.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: Set APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 1

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={
        "locations": args.locations,
        "listingType": args.listing_type,
        "maxItems": args.max_items,
    })

    rows = []
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        price = item.get("listPrice") or 0
        zest = item.get("zestimate") or 0
        disc_usd = (zest - price) if (isinstance(price, (int, float)) and isinstance(zest, (int, float)) and price > 0 and zest > 0) else ""
        disc_pct = round((disc_usd / zest) * 100, 2) if isinstance(disc_usd, (int, float)) and zest else ""
        row = {k: item.get(k, "") for k in FIELDS}
        row["zestimate_discount_usd"] = disc_usd
        row["zestimate_discount_pct"] = disc_pct
        rows.append(row)

    rows.sort(key=lambda r: r["zestimate_discount_pct"] if isinstance(r["zestimate_discount_pct"], (int, float)) else -999, reverse=True)
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"Exported {len(rows)} Zillow listings ranked by Zestimate discount -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
