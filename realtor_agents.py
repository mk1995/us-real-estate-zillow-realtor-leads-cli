#!/usr/bin/env python3
"""Extract US Realtor.com agent emails, phones & brokerages via devil_port369-owner/realtor-agent-leads-scraper."""
import argparse
import csv
import os
import sys
from apify_client import ApifyClient

ACTOR_ID = "devil_port369-owner/realtor-agent-leads-scraper"
FIELDS = ["fullName", "email", "phone", "officeName", "brokerName", "licenseNo", "reviewScore", "reviewCount", "city", "state", "profileUrl"]


def main() -> int:
    p = argparse.ArgumentParser(description="Export US real estate agent emails & phones from Realtor.com.")
    p.add_argument("--locations", nargs="+", required=True, help="Cities or ZIP codes (e.g. 'Austin, TX' 90210)")
    p.add_argument("--min-rating", type=float, default=0, help="Minimum agent rating (default: 0)")
    p.add_argument("--max-items", type=int, default=50, help="Max agent leads (default: 50)")
    p.add_argument("--out", default="realtor_agents.csv", help="Output CSV path")
    args = p.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: Set APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 1

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={
        "locations": args.locations,
        "minRating": args.min_rating,
        "maxItems": args.max_items,
        "enrichProfiles": True,
    })
    rows = [{k: item.get(k, "") for k in FIELDS} for item in client.dataset(run["defaultDatasetId"]).iterate_items()]
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"Exported {len(rows)} agent leads -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
