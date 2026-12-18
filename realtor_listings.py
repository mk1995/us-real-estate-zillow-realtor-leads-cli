#!/usr/bin/env python3
"""Scrape Realtor.com US property listings & agent contacts via devil_port369-owner/usa-real-estate-scraper."""
import argparse
import csv
import os
import sys
from apify_client import ApifyClient

ACTOR_ID = "devil_port369-owner/usa-real-estate-scraper"
FIELDS = ["status", "mlsStatus", "propertyType", "formattedAddress", "city", "state", "zipCode", "listPrice", "beds", "baths", "sqft", "agentName", "agentEmail", "agentPhone", "brokerName", "propertyUrl"]


def main() -> int:
    p = argparse.ArgumentParser(description="Scrape Realtor.com listings (for_sale, for_rent, sold, foreclosures).")
    p.add_argument("--locations", nargs="+", required=True, help="Cities or ZIP codes")
    p.add_argument("--listing-type", default="for_sale", choices=["for_sale", "for_rent", "sold"])
    p.add_argument("--foreclosure", action="store_true", help="Foreclosures only")
    p.add_argument("--max-items", type=int, default=100)
    p.add_argument("--out", default="realtor_listings.csv")
    args = p.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: Set APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 1

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={
        "locations": args.locations,
        "listingType": args.listing_type,
        "foreclosure": args.foreclosure,
        "enrichDetails": True,
        "maxItems": args.max_items,
    })
    rows = [{k: item.get(k, "") for k in FIELDS} for item in client.dataset(run["defaultDatasetId"]).iterate_items()]
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"Exported {len(rows)} Realtor.com listings -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
