# US Real Estate & Realtor Lead Scrapers (Zillow + Realtor.com Python Toolkit)

Three production-ready Python CLIs to extract **US real estate agent emails/phones/brokerages**, **Realtor.com listings & foreclosures**, and **Zillow homes + Zestimate under-valued deals** with **zero official MLS or Zillow API keys required**.

Powered by DataFusionX Apify Actors:
1. **[Realtor.com Agent Leads Scraper](https://apify.com/devil_port369-owner/realtor-agent-leads-scraper)** — Agent emails, phones, brokerages & MLS licenses (`From $3.20/1K`)
2. **[Realtor.com Property Scraper](https://apify.com/devil_port369-owner/usa-real-estate-scraper)** — Homes for sale, rent, sold, foreclosures & listing-agent contacts (`From $1.75/1K`)
3. **[Zillow Data Scraper](https://apify.com/devil_port369-owner/zillow-scraper)** — US homes for sale, rent, sold, Zestimates & days on market (`From $2.00/1K`)

---

## Quickstart

```bash
pip install -r requirements.txt
export APIFY_TOKEN="your_apify_api_token"
```

### 1. Export Realtor.com Agent Emails, Phones & Brokerages by City/ZIP
```bash
python realtor_agents.py --locations "Austin, TX" "90210" --min-rating 4.5 --max-items 50 --out austin_agents.csv
```

### 2. Scrape Realtor.com Homes for Sale, Sold Comps & Foreclosures
```bash
python realtor_listings.py --locations "Austin, TX" --listing-type for_sale --max-items 100 --out austin_realtor_listings.csv
```

### 3. Find Zillow Homes Priced Below Zestimate
```bash
python zillow_deals.py --locations "Austin, TX" --listing-type for_sale --max-items 100 --out austin_zillow_deals.csv
```
Automatically computes `zestimate_discount_usd` and `zestimate_discount_pct` and sorts biggest below-Zestimate deals to the top!

---

## Hosted 1-Click Apify Tasks
* [Export US Realtor Emails & Phones by City or ZIP Code](https://apify.com/devil_port369-owner/realtor-agent-emails-phones-by-zip)
* [Scrape Realtor.com Homes for Sale + Agent Contacts](https://apify.com/devil_port369-owner/realtor-homes-for-sale-agent-contacts)
* [Export Zillow Homes for Sale & Zestimates to CSV](https://apify.com/devil_port369-owner/zillow-homes-for-sale-zestimate-export)

### Apify MCP Server Config

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com/?tools=devil_port369-owner/realtor-agent-leads-scraper,devil_port369-owner/usa-real-estate-scraper,devil_port369-owner/zillow-scraper"
    }
  }
}
```

MIT License.
