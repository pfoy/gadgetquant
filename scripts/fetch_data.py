#!/usr/bin/env python3
"""
Fetch live primary-source consumer tech, hardware security, battery recall & silicon 10-K data for GadgetQuant:
1. CISA Known Exploited Vulnerabilities (KEV) Catalog (cisa.gov)
2. US CPSC Consumer Electronics & Lithium-Ion Battery Recalls (saferproducts.gov)
3. SEC EDGAR 10-K Financials for 12 Consumer Hardware, Silicon & Tech Retail Giants (data.sec.gov)
"""
import json
import os
import time
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "src", "data")
os.makedirs(DATA_DIR, exist_ok=True)

HEADERS = {"User-Agent": "GadgetQuant/1.0 (editorial@gadgetquant.com)"}


def fetch_json(url, timeout=20):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def pull_cisa_kev():
    if __package__:
        from . import kev_catalog
    else:
        import kev_catalog
    path = os.path.join(DATA_DIR, "cisa_kev.json")
    try:
        raw = fetch_json(kev_catalog.URL, timeout=30)
        out = kev_catalog.snapshot(raw, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        kev_catalog.install(path, out)
    except Exception as error:
        if not os.path.exists(path):
            raise
        print(f"CISA refresh failed, retaining dated snapshot: {error}")
        with open(path) as fp:
            return json.load(fp)
    print(f"Saved CISA catalog {out['catalogVersion']} with {out['totalCount']} entries")
    return out


def pull_cpsc_electronics():
    if __package__:
        from . import recall_board
    else:
        import recall_board
    path = os.path.join(DATA_DIR, "cpsc_recalls.json")
    try:
        raw = fetch_json(recall_board.URL, timeout=25)
        out = recall_board.snapshot(raw, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        recall_board.install(path, out)
    except Exception as error:
        if not os.path.exists(path):
            raise
        print(f"CPSC refresh failed, retaining dated snapshot: {error}")
        with open(path) as fp:
            return json.load(fp)
    print(f"Saved {len(out['recalls'])} candidate notices from {len(raw)} CPSC records")
    return out


def pull_sec_hardware():
    print("Fetching SEC EDGAR 10-K filings for 12 consumer tech & silicon giants...")
    companies = [
        ("AAPL", "0000320193", "Apple Inc.", "Smartphones & Devices"),
        ("NVDA", "0001045810", "NVIDIA Corporation", "GPUs & AI Silicon"),
        ("DELL", "0001571996", "Dell Technologies", "PCs & Infrastructure"),
        ("HPQ", "0000047217", "HP Inc.", "PCs & Printers"),
        ("INTC", "0000050863", "Intel Corporation", "CPUs & Foundry"),
        ("BBY", "0000764478", "Best Buy Co.", "Electronics Retail"),
        ("QCOM", "0000804328", "Qualcomm Inc.", "Mobile Silicon"),
        ("AMD", "0000002488", "Advanced Micro Devices", "CPUs & GPUs"),
        ("GRMN", "0001121788", "Garmin Ltd.", "Wearables & GPS"),
        ("LOGI", "0001032975", "Logitech International", "PC Peripherals"),
        ("SONO", "0001314727", "Sonos Inc.", "Smart Audio"),
        ("GPRO", "0001500435", "GoPro Inc.", "Action Cameras"),
    ]

    rev_tags = [
        "RevenueFromContractWithCustomerExcludingAssessedTax",
        "Revenues",
        "RevenueFromContractWithCustomerIncludingAssessedTax",
        "SalesRevenueNet",
    ]
    ni_tags = ["NetIncomeLoss", "ProfitLoss"]
    rd_tags = ["ResearchAndDevelopmentExpense", "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost"]
    ocf_tags = ["NetCashProvidedByUsedInOperatingActivities"]

    def latest_10k(us_gaap, tags):
        best = None
        for tag in tags:
            node = us_gaap.get(tag)
            if not node:
                continue
            for item in (node.get("units") or {}).get("USD") or []:
                if item.get("form") not in ("10-K", "10-K/A", "20-F", "20-F/A"):
                    continue
                if item.get("start") and item.get("end"):
                    try:
                        d1 = datetime.strptime(item["start"], "%Y-%m-%d")
                        d2 = datetime.strptime(item["end"], "%Y-%m-%d")
                        if (d2 - d1).days < 300:
                            continue
                    except Exception:
                        continue
                end_dt = item.get("end") or ""
                filed = item.get("filed") or ""
                val = item.get("val")
                if val is None:
                    continue
                cand = (end_dt, filed, float(val))
                if best is None or cand[:2] > best[:2]:
                    best = cand
        return (best[2], best[0]) if best else (None, None)

    results = []
    for ticker, cik, name, segment in companies:
        url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"
        try:
            data = fetch_json(url, timeout=20)
            us_gaap = (data.get("facts") or {}).get("us-gaap") or {}
            rev, rev_end = latest_10k(us_gaap, rev_tags)
            ni, ni_end = latest_10k(us_gaap, ni_tags)
            rd, rd_end = latest_10k(us_gaap, rd_tags)
            ocf, ocf_end = latest_10k(us_gaap, ocf_tags)
            if not rev or not rev_end or ni_end != rev_end or ocf_end != rev_end:
                raise ValueError('Incomplete or inconsistent annual periods')
            if rd_end != rev_end:
                rd = None
            margin = round((ni / rev) * 100, 1) if rev and ni is not None and rev != 0 else None
            rd_pct = round((rd / rev) * 100, 1) if rev and rd is not None and rev != 0 else None
            results.append({
                "ticker": ticker,
                "cik": cik,
                "name": name,
                "segment": segment,
                "fiscalYearEnd": rev_end,
                "revenueB": round((rev or 0) / 1e9, 2),
                "netIncomeB": round((ni or 0) / 1e9, 2),
                "rdB": round(rd / 1e9, 2) if rd is not None else None,
                "rdPctRev": rd_pct,
                "operatingCashFlowB": round((ocf or 0) / 1e9, 2),
                "netMarginPct": margin,
            })
            print(f"  {ticker}: Rev ${round((rev or 0)/1e9, 2)}B | NI ${round((ni or 0)/1e9, 2)}B | R&D ${round((rd or 0)/1e9, 2)}B | FY {rev_end}")
            time.sleep(0.15)
        except Exception as e:
            print(f"  SEC error {ticker}: {e}")

    path = os.path.join(DATA_DIR, "hardware_companies.json")
    if len(results) != len(companies):
        print("Incomplete SEC refresh, keeping the previous snapshot")
        with open(path) as fp:
            return json.load(fp)
    results.sort(key=lambda r: r["revenueB"], reverse=True)
    total_rev = round(sum(r["revenueB"] for r in results), 1)
    total_ni = round(sum(r["netIncomeB"] for r in results), 1)
    total_rd = round(sum((r["rdB"] or 0) for r in results), 1)

    out = {
        "fetchedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "SEC EDGAR XBRL CompanyFacts 10-K Filings (data.sec.gov)",
        "companyCount": len(results),
        "combinedRevenueB": total_rev,
        "combinedNetIncomeB": total_ni,
        "combinedRdB": total_rd,
        "companies": results,
    }
    if __package__:
        from .recall_snapshots import replace
    else:
        from recall_snapshots import replace
    def guard(old, new):
        dates = {c['ticker']:c['fiscalYearEnd'] for c in new['companies']}
        for c in old['companies']:
            if dates.get(c['ticker'],'') < c['fiscalYearEnd']:
                raise ValueError('Missing issuer or earlier annual period')
    replace(path, json.dumps(out, indent=2).encode(), validate=guard)
    print(f"Saved {len(results)} hardware/silicon giants! Combined Rev: ${total_rev}B, R&D: ${total_rd}B")
    return out


if __name__ == "__main__":
    pull_cisa_kev()
    pull_cpsc_electronics()
    pull_sec_hardware()
    print("GadgetQuant refresh finished. Check individual feed timestamps.")
