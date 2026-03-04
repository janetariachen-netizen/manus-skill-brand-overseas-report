#!/usr/bin/env python3
"""
SimilarWeb Competitor Data Collector
Batch-collects traffic data for competitor domains and saves to JSON.

Usage:
    python collect_competitors.py --domains "site1.com,site2.com" --output /tmp/competitor_data.json
    python collect_competitors.py --domains "site1.com,site2.com" --months 6 --output /tmp/data.json
"""

import sys
import json
import argparse
from datetime import datetime

sys.path.append('/opt/.manus/.sandbox-runtime')
from data_api import ApiClient


def get_date_range(months_back: int = 12) -> tuple[str, str]:
    """Return (start_date, end_date) in YYYY-MM format. Max 12 months back."""
    from dateutil.relativedelta import relativedelta
    end = datetime.now() - relativedelta(months=1)
    start = end - relativedelta(months=min(months_back, 12) - 1)
    return start.strftime('%Y-%m'), end.strftime('%Y-%m')


def collect_domain(client: 'ApiClient', domain: str, start: str, end: str) -> dict:
    """Collect all available SimilarWeb metrics for one domain."""
    result = {"domain": domain, "collected_at": datetime.now().isoformat()}

    endpoints = [
        ("visits_total",            "SimilarWeb/get_visits_total",
         {"country": "world", "granularity": "monthly", "start_date": start, "end_date": end}),
        ("global_rank",             "SimilarWeb/get_global_rank", {}),
        ("bounce_rate",             "SimilarWeb/get_bounce_rate",
         {"country": "world", "granularity": "monthly", "start_date": start, "end_date": end}),
        ("traffic_sources_desktop", "SimilarWeb/get_traffic_sources_desktop",
         {"country": "world", "granularity": "monthly", "start_date": start, "end_date": end}),
    ]

    # Country endpoint has a 3-month maximum range
    from dateutil.relativedelta import relativedelta
    end_dt = datetime.strptime(end, '%Y-%m')
    country_start = (end_dt - relativedelta(months=2)).strftime('%Y-%m')
    endpoints.append(
        ("traffic_by_country", "SimilarWeb/get_total_traffic_by_country",
         {"start_date": country_start, "end_date": end, "limit": "5"})
    )

    for key, api_path, query in endpoints:
        try:
            params = {"domain": domain}
            api_result = client.call_api(api_path, path_params=params, query=query) if query \
                else client.call_api(api_path, path_params=params)
            result[key] = api_result
            print(f"  ✓ {key}")
        except Exception as exc:
            result[key] = None
            print(f"  ✗ {key}: {exc}")

    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect SimilarWeb data for competitor domains")
    parser.add_argument("--domains", required=True,
                        help='Comma-separated domains, e.g. "site1.com,site2.com"')
    parser.add_argument("--output", default="/tmp/competitor_data.json",
                        help="Output JSON file path (default: /tmp/competitor_data.json)")
    parser.add_argument("--months", type=int, default=12,
                        help="Months of history to retrieve (max 12, default 12)")
    args = parser.parse_args()

    domains = [d.strip() for d in args.domains.split(",") if d.strip()]
    start_date, end_date = get_date_range(args.months)

    print(f"\n📊 Collecting SimilarWeb data")
    print(f"   Domains  : {', '.join(domains)}")
    print(f"   Date range: {start_date} → {end_date}\n")

    client = ApiClient()
    all_results = []

    for domain in domains:
        print(f"🔍 {domain}")
        data = collect_domain(client, domain, start_date, end_date)
        all_results.append(data)

        # Save after every domain to prevent data loss on credit depletion
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(all_results, f, ensure_ascii=False, indent=2)
        print(f"   💾 Saved → {args.output}\n")

    # Summary
    print("✅ Collection complete\n📈 Summary:")
    for entry in all_results:
        visits = entry.get("visits_total")
        if visits and isinstance(visits, dict):
            monthly = visits.get("visits", [])
            if monthly:
                latest = monthly[-1]
                print(f"   {entry['domain']}: latest monthly visits = {latest.get('visits', 'N/A')}")
                continue
        print(f"   {entry['domain']}: no visits data available")


if __name__ == "__main__":
    main()
