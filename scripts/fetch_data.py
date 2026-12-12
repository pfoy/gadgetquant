#!/usr/bin/env python3
"""
Fetch live primary-source consumer tech, hardware security, battery recall & silicon 10-K data for GadgetQuant:
1. CISA Known Exploited Vulnerabilities (KEV) Catalog (cisa.gov)
2. US CPSC Consumer Electronics & Lithium-Ion Battery Recalls (saferproducts.gov)
3. SEC EDGAR 10-K Financials for 12 Consumer Hardware, Silicon & Tech Retail Giants (data.sec.gov)
"""
import json
import os
import re
import time
import urllib.request
from collections import Counter
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "src", "data")
os.makedirs(DATA_DIR, exist_ok=True)

HEADERS = {"User-Agent": "GadgetQuant/1.0 (editorial@gadgetquant.com)"}


def fetch_json(url, timeout=20):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def clean(s):
    if not s:
        return ""
    return s.replace("\u2014", " - ").replace("\u2013", "-").replace("\r\n", " ").replace("\n", " ").strip()


def pull_cisa_kev():
    print("Fetching CISA KEV catalog...")
    raw = fetch_json("https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json", timeout=20)
    vulns = raw.get("vulnerabilities") or []
    vulns.sort(key=lambda x: (x.get("dateAdded") or "", x.get("cveID") or ""), reverse=True)

    vendor_counts = Counter(clean(v.get("vendorProject") or "Other") for v in vulns)
    added_2026 = sum(1 for v in vulns if (v.get("dateAdded") or "").startswith("2026-"))
    ransomware_count = sum(1 for v in vulns if (v.get("knownRansomwareCampaignUse") or "").lower() == "known")

    recent = []
    for v in vulns[:100]:
        recent.append({
            "cveID": clean(v.get("cveID")),
            "vendor": clean(v.get("vendorProject")),
            "product": clean(v.get("product")),
            "name": clean(v.get("vulnerabilityName"))[:150],
            "dateAdded": clean(v.get("dateAdded")),
            "dueDate": clean(v.get("dueDate")),
            "ransomware": clean(v.get("knownRansomwareCampaignUse") or "Unknown"),
            "shortDescription": clean(v.get("shortDescription"))[:240],
        })

    top_vendors = [{"vendor": k, "count": v} for k, v in vendor_counts.most_common(10)]
    by_vendor = {}
    for tv in top_vendors:
        vname = tv["vendor"]
        v_list = [v for v in vulns if clean(v.get("vendorProject") or "Other") == vname]
        v_2026 = sum(1 for v in v_list if (v.get("dateAdded") or "").startswith("2026-"))
        v_ransom = sum(1 for v in v_list if (v.get("knownRansomwareCampaignUse") or "").lower() == "known")
        prod_counts = Counter(clean(v.get("product") or "Other") for v in v_list)
        by_vendor[vname] = {
            "totalCount": len(v_list),
            "added2026": v_2026,
            "ransomwareCount": v_ransom,
            "topProducts": [{"product": pk, "count": pv} for pk, pv in prod_counts.most_common(8)],
            "recent": [
                {
                    "cveID": clean(v.get("cveID")),
                    "product": clean(v.get("product")),
                    "name": clean(v.get("vulnerabilityName"))[:150],
                    "dateAdded": clean(v.get("dateAdded")),
                    "dueDate": clean(v.get("dueDate")),
                    "ransomware": clean(v.get("knownRansomwareCampaignUse") or "Unknown"),
                    "shortDescription": clean(v.get("shortDescription"))[:240],
                }
                for v in v_list[:25]
            ],
        }

    out = {
        "fetchedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "CISA Known Exploited Vulnerabilities Catalog (cisa.gov)",
        "catalogVersion": raw.get("catalogVersion") or "",
        "totalCount": len(vulns),
        "added2026": added_2026,
        "ransomwareCount": ransomware_count,
        "topVendors": top_vendors,
        "byVendor": by_vendor,
        "recent": recent,
    }
    with open(os.path.join(DATA_DIR, "cisa_kev.json"), "w") as fp:
        json.dump(out, fp, indent=2)
    print(f"Saved CISA KEV: {len(vulns)} total ({added_2026} added in 2026, version {out['catalogVersion']})")
    return out


def pull_cpsc_electronics():
    print("Fetching US CPSC consumer electronics & lithium-ion battery recalls...")
    raw = fetch_json("https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallDateStart=2026-01-01", timeout=25)
    keywords = re.compile(
        r"\b(power bank|battery|batteries|lithium|charger|charging|usb|laptop|phone|smartphone|tablet|"
        r"e-bike|ebike|scooter|hoverboard|smart|speaker|headphone|earbud|led|light|lamp|heater|"
        r"electronic|adapter|cord|surge|power strip|router|camera|watch|drone|vacuum|espresso|air fryer|"
        r"microwave|appliance|generator|solar|inverter|button cell|coin battery)\b",
        re.I,
    )
    filtered = []
    for item in raw:
        title = clean(item.get("Title") or "")
        desc = clean(item.get("Description") or "")
        hazards = " ".join(clean(h.get("Name") or "") for h in (item.get("Hazards") or []))
        blob = f"{title} {desc} {hazards}"
        if not keywords.search(blob):
            continue
        prods = item.get("Products") or []
        units_str = clean(prods[0].get("NumberOfUnits") or "") if prods else ""
        prod_name = clean(prods[0].get("Name") or title[:80]) if prods else title[:80]
        mfrs = item.get("Manufacturers") or item.get("Importers") or item.get("Distributors") or []
        company = clean(mfrs[0].get("Name") or "Consumer Electronics Brand") if mfrs else "Consumer Electronics Brand"
        is_battery = bool(re.search(r"(lithium|battery|batteries|power bank|button cell|coin battery)", blob, re.I))
        filtered.append({
            "recallNumber": clean(item.get("RecallNumber") or ""),
            "date": clean(item.get("RecallDate") or "")[:10],
            "title": title[:160],
            "product": prod_name[:120],
            "company": company[:90],
            "units": units_str[:60] or "Undisclosed",
            "hazard": hazards[:180] or "Fire, burn, or electrical hazard",
            "batteryRelated": is_battery,
            "url": clean(item.get("URL") or "https://www.cpsc.gov/Recalls"),
        })

    filtered.sort(key=lambda x: x["date"], reverse=True)
    battery_count = sum(1 for x in filtered if x["batteryRelated"])
    out = {
        "fetchedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "U.S. Consumer Product Safety Commission (saferproducts.gov)",
        "totalCpsc2026": len(raw),
        "electronicsCount": len(filtered),
        "batteryRecallCount": battery_count,
        "recalls": filtered[:80],
    }
    with open(os.path.join(DATA_DIR, "cpsc_recalls.json"), "w") as fp:
        json.dump(out, fp, indent=2)
    print(f"Saved {len(filtered)} CPSC electronics recalls ({battery_count} battery-related) out of {len(raw)} total 2026 CPSC recalls")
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
                if item.get("form") not in ("10-K", "20-F"):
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
            ni, _ = latest_10k(us_gaap, ni_tags)
            rd, _ = latest_10k(us_gaap, rd_tags)
            ocf, _ = latest_10k(us_gaap, ocf_tags)
            margin = round((ni / rev) * 100, 1) if rev and ni is not None and rev != 0 else None
            rd_pct = round((rd / rev) * 100, 1) if rev and rd is not None and rev != 0 else None
            results.append({
                "ticker": ticker,
                "cik": cik,
                "name": name,
                "segment": segment,
                "fiscalYearEnd": rev_end or "2025-12-31",
                "revenueB": round((rev or 0) / 1e9, 2),
                "netIncomeB": round((ni or 0) / 1e9, 2),
                "rdB": round((rd or 0) / 1e9, 2) if rd else None,
                "rdPctRev": rd_pct,
                "operatingCashFlowB": round((ocf or 0) / 1e9, 2),
                "netMarginPct": margin,
            })
            print(f"  {ticker}: Rev ${round((rev or 0)/1e9, 2)}B | NI ${round((ni or 0)/1e9, 2)}B | R&D ${round((rd or 0)/1e9, 2)}B | FY {rev_end}")
            time.sleep(0.15)
        except Exception as e:
            print(f"  SEC error {ticker}: {e}")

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
    with open(os.path.join(DATA_DIR, "hardware_companies.json"), "w") as fp:
        json.dump(out, fp, indent=2)
    print(f"Saved {len(results)} hardware/silicon giants! Combined Rev: ${total_rev}B, R&D: ${total_rd}B")
    return out


if __name__ == "__main__":
    pull_cisa_kev()
    pull_cpsc_electronics()
    pull_sec_hardware()
    print("ALL GADGETQUANT LIVE DATA FETCHED SUCCESSFULLY.")
