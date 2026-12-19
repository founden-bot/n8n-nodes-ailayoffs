"""Quickstart client for the AI Layoffs US WARN CSV & API Data Pass ($99/mo).

Pulls filtered US WARN Act layoff and facility closure notices across 43 states and DC
with zero third-party dependencies.

Get an instant API key at https://ailayoffs.org/pricing?from=github-py#pro-plans
or a free 30-day trial key at https://ailayoffs.org/integrations.

Usage:
    export AILAYOFFS_API_KEY="your_api_key_here"
    python3 warn_data_pass_quickstart.py --state CA,NY,TX --min-jobs 50 --upcoming
"""

import argparse
import csv
import io
import json
import os
import sys
import urllib.parse
import urllib.request

BASE_URL = "https://ailayoffs.org"


def fetch(path: str, api_key: str, params: dict) -> str:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v not in (None, "", False)})
    url = f"{BASE_URL}{path}" + (f"?{query}" if query else "")
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {api_key}",
            "User-Agent": "ailayoffs-python-quickstart/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch US WARN notices from AI Layoffs Data Pass")
    parser.add_argument("--state", help="Comma-separated US state codes, e.g. CA,TX,NY")
    parser.add_argument("--min-jobs", type=int, help="Minimum affected jobs")
    parser.add_argument("--closure", action="store_true", help="Facility closures only")
    parser.add_argument("--upcoming", action="store_true", help="Effective date today or later")
    parser.add_argument("--since", help="First seen on or after YYYY-MM-DD")
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    parser.add_argument("--out", help="Write full output to file path")
    args = parser.parse_args()

    api_key = os.environ.get("AILAYOFFS_API_KEY", "").strip()
    if not api_key:
        print("Set AILAYOFFS_API_KEY first (https://ailayoffs.org/pricing?from=github-py#pro-plans)", file=sys.stderr)
        sys.exit(1)

    params = {
        "state": args.state,
        "min_jobs": args.min_jobs,
        "closure": "true" if args.closure else None,
        "upcoming": "true" if args.upcoming else None,
        "since": args.since,
    }

    if args.format == "csv":
        body = fetch("/api/licensed/warn-notices.csv", api_key, params)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(body)
            print(f"Wrote CSV to {args.out}")
        else:
            rows = list(csv.DictReader(io.StringIO(body)))
            print(f"Fetched {len(rows)} WARN notices. First 5:")
            for r in rows[:5]:
                print(f"  {r.get('effective_date') or r.get('notice_date')} | {r.get('state')} | {r.get('employer')} | jobs={r.get('jobs')}")
    else:
        params["limit"] = 200
        body = fetch("/api/v1/warn-notices", api_key, params)
        data = json.loads(body)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
            print(f"Wrote JSON to {args.out}")
        else:
            items = data.get("warn_notices", [])
            print(f"Fetched {len(items)} WARN notices (count={data.get('count')}). First 5:")
            for r in items[:5]:
                print(f"  {r.get('effective_date') or r.get('notice_date')} | {r.get('state')} | {r.get('employer')} | jobs={r.get('jobs')}")


if __name__ == "__main__":
    main()
