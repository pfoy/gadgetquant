#!/usr/bin/env python3
"""
Download the official IEEE Registration Authority MA-L (OUI) MAC vendor registry
from https://standards-oui.ieee.org/oui/oui.csv and publish:
  - public/api/v1/oui/0.json .. f.json (16 hex-prefix shards for instant client lookup)
  - public/api/v1/oui-summary.json (public API metadata + top 30 vendors)
  - src/data/oui_summary.json (SSG build summary for /mac-lookup/)
"""
import csv
import io
import json
import os
import re
import urllib.request
from collections import Counter
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC_API = os.path.join(ROOT, "public", "api", "v1")
OUI_SHARD_DIR = os.path.join(PUBLIC_API, "oui")
SRC_DATA = os.path.join(ROOT, "src", "data")

IEEE_OUI_URL = "https://standards-oui.ieee.org/oui/oui.csv"
HEADERS = {
    "User-Agent": "GadgetQuant/1.0 (+https://gadgetquant.com/mac-lookup/)",
    "Accept": "text/csv,text/plain,*/*",
}


def clean(val: str) -> str:
    if not val:
        return ""
    val = val.replace("\u2014", " - ").replace("\u2013", "-").replace("\r", " ").replace("\n", " ")
    return re.sub(r"\s+", " ", val).strip()


def format_oui(hex6: str) -> str:
    return f"{hex6[0:2]}:{hex6[2:4]}:{hex6[4:6]}"


def sync_ieee_oui():
    os.makedirs(OUI_SHARD_DIR, exist_ok=True)
    os.makedirs(SRC_DATA, exist_ok=True)

    print(f"Downloading IEEE OUI CSV from {IEEE_OUI_URL}...")
    req = urllib.request.Request(IEEE_OUI_URL, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=45) as resp:
        raw_bytes = resp.read()
    text = raw_bytes.decode("utf-8", errors="replace")

    reader = csv.DictReader(io.StringIO(text))
    shards = {h: {} for h in "0123456789abcdef"}
    vendor_counts = Counter()
    vendor_sample_oui = {}
    total = 0

    for row in reader:
        assignment = clean(row.get("Assignment") or "").upper()
        if len(assignment) != 6 or not all(c in "0123456789ABCDEF" for c in assignment):
            continue
        org = clean(row.get("Organization Name") or "Private / Unlisted")
        addr = clean(row.get("Organization Address") or "")
        first_hex = assignment[0].lower()
        shards[first_hex][assignment] = [org, addr]
        vendor_counts[org] += 1
        if org not in vendor_sample_oui:
            vendor_sample_oui[org] = format_oui(assignment)
        total += 1

    if total < 20000:
        raise RuntimeError(f"Unexpectedly low IEEE OUI row count: {total}")

    for hex_char, mapping in shards.items():
        shard_path = os.path.join(OUI_SHARD_DIR, f"{hex_char}.json")
        with open(shard_path, "w", encoding="utf-8") as fp:
            json.dump(mapping, fp, separators=(",", ":"), ensure_ascii=False)

    top_vendors = [
        {
            "vendor": v,
            "prefixCount": c,
            "sampleOui": vendor_sample_oui.get(v, ""),
        }
        for v, c in vendor_counts.most_common(30)
    ]

    fetched_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    summary = {
        "fetchedAt": fetched_at,
        "source": "IEEE Registration Authority MA-L (OUI) Public Registry",
        "sourceUrl": IEEE_OUI_URL,
        "totalPrefixes": total,
        "uniqueVendors": len(vendor_counts),
        "shardCount": len(shards),
        "shardUrlTemplate": "/api/v1/oui/{firstHexChar}.json",
        "topVendors": top_vendors,
    }

    with open(os.path.join(PUBLIC_API, "oui-summary.json"), "w", encoding="utf-8") as fp:
        json.dump(summary, fp, indent=2, ensure_ascii=False)
    with open(os.path.join(SRC_DATA, "oui_summary.json"), "w", encoding="utf-8") as fp:
        json.dump(summary, fp, indent=2, ensure_ascii=False)

    print(
        f"Synced IEEE OUI registry: {total:,} prefixes across {len(vendor_counts):,} unique organizations "
        f"(16 shards written to public/api/v1/oui/)"
    )
    return summary


if __name__ == "__main__":
    sync_ieee_oui()
