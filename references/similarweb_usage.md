# SimilarWeb API Reference

## Setup

```python
import sys
sys.path.append('/opt/.manus/.sandbox-runtime')
from data_api import ApiClient
client = ApiClient()
```

## Available Endpoints

| Endpoint | Path | Default Range | Notes |
|---|---|---|---|
| Total Visits | `SimilarWeb/get_visits_total` | 6 months | Monthly trend; use for competitor chart |
| Global Rank | `SimilarWeb/get_global_rank` | 6 months | Site authority indicator |
| Traffic Sources (Desktop) | `SimilarWeb/get_traffic_sources_desktop` | 3 months | Organic / Paid / Direct / Social / Referral / Display / Email |
| Traffic Sources (Mobile) | `SimilarWeb/get_traffic_sources_mobile` | 3 months | Same channels, mobile split |
| Bounce Rate | `SimilarWeb/get_bounce_rate` | 6 months | Engagement quality |
| Traffic by Country | `SimilarWeb/get_total_traffic_by_country` | **3 months max** | Top countries; use `limit: 5` |
| Unique Visits | `SimilarWeb/get_unique_visit` | 6 months | Unique visitor count |

**Maximum historical range: 12 months back from today.**

## Common Query Parameters

```python
query = {
    'country': 'world',        # 'world', 'us', 'gb', 'de', etc.
    'granularity': 'monthly',  # only 'monthly' is supported
    'start_date': '2025-02',   # YYYY-MM format
    'end_date': '2026-01',     # YYYY-MM format; default = last complete month
}
```

## Response Structures

### visits_total
```json
{
  "visits": [
    { "date": "2025-02-01", "visits": 1240.0 },
    { "date": "2025-03-01", "visits": 1580.0 }
  ]
}
```

### traffic_sources_desktop
```json
{
  "data": [
    {
      "date": "2025-12-01",
      "organic_search": 620.4,
      "paid_search": 0.0,
      "direct": 310.2,
      "social": 88.5,
      "referral": 95.1,
      "display_ads": 12.3,
      "email": 1.8
    }
  ]
}
```

### get_total_traffic_by_country
```json
{
  "data": [
    {
      "country_name": "United States",
      "country_code": "us",
      "visits_share": 0.62,
      "visits": 780.0
    }
  ]
}
```

## Critical Rules

1. **Save after each domain** — credits can deplete mid-run; use the batch script which saves incrementally
2. **Country API: 3-month max** — use a separate, shorter date range for this endpoint
3. **Low-traffic sites are normal** — B2B niche sites often have 100–1,000 visits/month; this is expected
4. **Zero / null values** — SimilarWeb returns 0 or null for months with insufficient data; display as "N/A" in charts rather than 0
5. **Date format** — always `YYYY-MM`, never `YYYY-MM-DD`
6. **No subdomains by default** — set `main_domain_only: True` only if the competitor uses subdomains for different products
