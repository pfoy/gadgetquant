#!/usr/bin/env python3
"""
Sync 60+ public consumer tech, semiconductor, PC, networking, storage, and hardware leaders
directly from the official U.S. SEC EDGAR XBRL CompanyFacts API (data.sec.gov).

Publishes:
  - src/data/hardware_companies.json
  - public/api/v1/companies.json
"""
import json
import os
import time
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "src", "data")
PUBLIC_API = os.path.join(ROOT, "public", "api", "v1")
HEADERS = {"User-Agent": "GadgetQuant/1.0 (editorial@gadgetquant.com)"}

# (ticker, display_name, segment, brand_key)
# All 12 original companies are included plus 60+ additional hardware/silicon/networking leaders
TARGET_COMPANIES = [
    # Original 12
    ("AAPL", "Apple Inc.", "Smartphones & Devices", "Apple"),
    ("NVDA", "NVIDIA Corporation", "GPUs & AI Silicon", "NVIDIA"),
    ("DELL", "Dell Technologies", "PCs & Infrastructure", "Dell"),
    ("HPQ", "HP Inc.", "PCs & Printers", "HP"),
    ("INTC", "Intel Corporation", "CPUs & Foundry", "Intel"),
    ("QCOM", "Qualcomm Inc.", "Mobile Silicon", "Qualcomm"),
    ("BBY", "Best Buy Co.", "Electronics Retail", "Best Buy"),
    ("AMD", "Advanced Micro Devices", "CPUs & GPUs", "AMD"),
    ("GRMN", "Garmin Ltd.", "Wearables & GPS", "Garmin"),
    ("LOGI", "Logitech International", "PC Peripherals", "Logitech"),
    ("SONO", "Sonos Inc.", "Smart Audio", "Sonos"),
    ("GPRO", "GoPro Inc.", "Action Cameras", "GoPro"),

    # Big Tech Hardware & Ecosystems
    ("MSFT", "Microsoft Corporation", "PCs, Gaming & Cloud", "Microsoft"),
    ("GOOGL", "Alphabet Inc. (Google)", "Pixel & AI Silicon", "Google"),
    ("AMZN", "Amazon.com Inc.", "Kindle, Ring & Silicon", "Amazon"),
    ("META", "Meta Platforms Inc.", "XR Headsets & AI", "Meta"),

    # Semiconductors & Analog/RF Silicon
    ("AVGO", "Broadcom Inc.", "Networking & Custom AI Silicon", "Broadcom"),
    ("TXN", "Texas Instruments Inc.", "Analog & Embedded Chips", "Texas Instruments"),
    ("MU", "Micron Technology Inc.", "DRAM, HBM & NAND Memory", "Micron"),
    ("ADI", "Analog Devices Inc.", "Analog & Mixed-Signal", "Analog Devices"),
    ("NXPI", "NXP Semiconductors", "Automotive & NFC Silicon", "NXP"),
    ("MRVL", "Marvell Technology Inc.", "Data Center & Optical Silicon", "Marvell"),
    ("MCHP", "Microchip Technology Inc.", "Microcontrollers & Analog", "Microchip"),
    ("ON", "ON Semiconductor Corp.", "Power & Image Sensors", "onsemi"),
    ("MPWR", "Monolithic Power Systems", "Power Management ICs", "Monolithic Power"),
    ("SWKS", "Skyworks Solutions Inc.", "5G RF Front-End Silicon", "Skyworks"),
    ("QRVO", "Qorvo Inc.", "5G RF & UWB Silicon", "Qorvo"),
    ("SLAB", "Silicon Laboratories Inc.", "IoT Wireless SoCs", "Silicon Labs"),
    ("LSCC", "Lattice Semiconductor Corp.", "Low-Power FPGAs", "Lattice"),
    ("CRUS", "Cirrus Logic Inc.", "Mobile Audio & Haptic ICs", "Cirrus Logic"),
    ("SYNA", "Synaptics Inc.", "Touch, Display & Edge AI ICs", "Synaptics"),
    ("RMBS", "Rambus Inc.", "DDR5 & Memory Interface ICs", "Rambus"),
    ("ALGM", "Allegro MicroSystems Inc.", "Magnetic & Power ICs", "Allegro"),
    ("SMTC", "Semtech Corporation", "LoRa & Optical Silicon", "Semtech"),
    ("POWI", "Power Integrations Inc.", "GaN Charger & Power ICs", "Power Integrations"),
    ("DIOD", "Diodes Incorporated", "Discrete & Analog Silicon", "Diodes"),
    ("MTSI", "MACOM Technology Solutions", "RF & Photonics Silicon", "MACOM"),
    ("COHR", "Coherent Corp.", "Optical Transceivers & Lasers", "Coherent"),
    ("GFS", "GlobalFoundries Inc.", "Specialty Foundry", "GlobalFoundries"),

    # Semiconductor Equipment, Packaging & EDA
    ("AMAT", "Applied Materials Inc.", "Wafer Fab Equipment", "Applied Materials"),
    ("LRCX", "Lam Research Corp.", "Etch & Deposition Equipment", "Lam Research"),
    ("KLAC", "KLA Corporation", "Wafer Inspection & Metrology", "KLA"),
    ("TER", "Teradyne Inc.", "Chip Test & Robotics", "Teradyne"),
    ("SNPS", "Synopsys Inc.", "Chip Design EDA & IP", "Synopsys"),
    ("CDNS", "Cadence Design Systems", "Chip Design EDA & IP", "Cadence"),
    ("ENTG", "Entegris Inc.", "Semiconductor Materials", "Entegris"),
    ("AMKR", "Amkor Technology Inc.", "Advanced Chip Packaging", "Amkor"),

    # Servers, Storage, PC Peripherals & EMS
    ("HPE", "Hewlett Packard Enterprise", "Enterprise Servers & Aruba", "HPE"),
    ("SMCI", "Super Micro Computer Inc.", "AI & Liquid-Cooled Servers", "Supermicro"),
    ("WDC", "Western Digital Corp.", "HDD & Flash Storage", "Western Digital"),
    ("STX", "Seagate Technology", "High-Capacity HDD Storage", "Seagate"),
    ("NTAP", "NetApp Inc.", "Enterprise Flash Storage", "NetApp"),
    ("PSTG", "Pure Storage Inc.", "All-Flash Storage Arrays", "Pure Storage"),
    ("CRSR", "Corsair Gaming Inc.", "PC Components & Peripherals", "Corsair"),
    ("JBL", "Jabil Inc.", "Electronics Contract Mfg", "Jabil"),
    ("FLEX", "Flex Ltd.", "Electronics Contract Mfg", "Flex"),
    ("SANM", "Sanmina Corporation", "Hardware & Optical EMS", "Sanmina"),

    # Networking, Edge & Security Appliances
    ("CSCO", "Cisco Systems Inc.", "Enterprise Networking & Security", "Cisco"),
    ("ANET", "Arista Networks Inc.", "AI & Cloud Ethernet Switches", "Arista"),
    ("FTNT", "Fortinet Inc.", "Firewalls & Security Appliances", "Fortinet"),
    ("PANW", "Palo Alto Networks Inc.", "Network Security Appliances", "Palo Alto Networks"),
    ("UI", "Ubiquiti Inc.", "UniFi Wi-Fi & Networking", "Ubiquiti"),
    ("NTGR", "NETGEAR Inc.", "Consumer Wi-Fi & Mesh Routers", "NETGEAR"),
    ("FFIV", "F5 Inc.", "Application Delivery Hardware", "F5"),
    ("CIEN", "Ciena Corporation", "Optical Networking Hardware", "Ciena"),
    ("KEYS", "Keysight Technologies Inc.", "RF & Hardware Test Instruments", "Keysight"),
    ("MSI", "Motorola Solutions Inc.", "Mission-Critical Radios & Video", "Motorola Solutions"),

    # Consumer Hardware, Glass, Sensors & Streaming
    ("ROKU", "Roku Inc.", "Streaming Devices & Smart TVs", "Roku"),
    ("ZBRA", "Zebra Technologies Corp.", "Rugged Mobile & RFID Hardware", "Zebra"),
    ("TRMB", "Trimble Inc.", "Precision GNSS & Hardware", "Trimble"),
    ("GLW", "Corning Incorporated", "Gorilla Glass & Fiber Optics", "Corning"),
    ("OLED", "Universal Display Corp.", "OLED Emitter Materials & IP", "Universal Display"),
]

REV_TAGS = [
    "RevenueFromContractWithCustomerExcludingAssessedTax",
    "Revenues",
    "SalesRevenueNet",
    "RevenueFromContractWithCustomerIncludingAssessedTax",
]
NI_TAGS = ["NetIncomeLoss", "ProfitLoss"]
RD_TAGS = [
    "ResearchAndDevelopmentExpense",
    "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost",
    "ResearchAndDevelopmentExpenseSoftwareExcludingAcquiredInProcessCost",
]
OCF_TAGS = [
    "NetCashProvidedByUsedInOperatingActivities",
    "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations",
]


def fetch_json(url: str, timeout: int = 25):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def latest_annual(us_gaap: dict, tags: list[str]):
    best = None
    for tag in tags:
        units = ((us_gaap.get(tag) or {}).get("units") or {}).get("USD") or []
        for item in units:
            form = item.get("form") or ""
            if form not in ("10-K", "10-K/A", "20-F", "20-F/A"):
                continue
            start = item.get("start") or ""
            end = item.get("end") or ""
            if not start or not end:
                continue
            try:
                d0 = datetime.strptime(start, "%Y-%m-%d")
                d1 = datetime.strptime(end, "%Y-%m-%d")
                days = (d1 - d0).days
            except ValueError:
                continue
            if days < 330 or days > 395:
                continue
            val = item.get("val")
            if val is None:
                continue
            filed = item.get("filed") or ""
            cand = (end, filed, float(val))
            if best is None or cand[0] > best[0] or (cand[0] == best[0] and cand[1] > best[1]):
                best = cand
    if best is None:
        return None, None
    return best[2], best[0]


def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(PUBLIC_API, exist_ok=True)

    # Preserve existing 12 companies as fallback if any single SEC request fails
    existing_path = os.path.join(DATA_DIR, "hardware_companies.json")
    existing_map = {}
    if os.path.isfile(existing_path):
        old = json.load(open(existing_path, encoding="utf-8"))
        for c in old.get("companies") or []:
            existing_map[c["ticker"]] = c

    print("Fetching official SEC company_tickers.json CIK map...")
    tickers_raw = fetch_json("https://www.sec.gov/files/company_tickers.json", timeout=30)
    cik_by_ticker = {}
    for entry in tickers_raw.values():
        t = (entry.get("ticker") or "").upper()
        cik = str(entry.get("cik_str") or "").zfill(10)
        if t and cik:
            cik_by_ticker[t] = cik

    results = []
    failed = []
    for ticker, name, segment, brand_key in TARGET_COMPANIES:
        cik = cik_by_ticker.get(ticker) or (existing_map.get(ticker) or {}).get("cik")
        if not cik:
            failed.append((ticker, "CIK not found"))
            continue
        url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"
        try:
            data = fetch_json(url, timeout=25)
            us_gaap = (data.get("facts") or {}).get("us-gaap") or {}
            rev, rev_end = latest_annual(us_gaap, REV_TAGS)
            ni, ni_end = latest_annual(us_gaap, NI_TAGS)
            rd, rd_end = latest_annual(us_gaap, RD_TAGS)
            ocf, ocf_end = latest_annual(us_gaap, OCF_TAGS)

            if not rev or not rev_end or ni is None or ocf is None:
                raise ValueError("Missing core 10-K revenue/NI/OCF")
            if ni_end != rev_end or ocf_end != rev_end:
                # Allow 1-2 day fiscal end rounding quirks; otherwise skip
                if abs((datetime.strptime(ni_end, "%Y-%m-%d") - datetime.strptime(rev_end, "%Y-%m-%d")).days) > 10:
                    raise ValueError(f"Mismatched NI end {ni_end} vs {rev_end}")
                if abs((datetime.strptime(ocf_end, "%Y-%m-%d") - datetime.strptime(rev_end, "%Y-%m-%d")).days) > 10:
                    raise ValueError(f"Mismatched OCF end {ocf_end} vs {rev_end}")
            if rd_end != rev_end:
                rd = None

            margin = round((ni / rev) * 100, 1) if rev != 0 else None
            rd_pct = round((rd / rev) * 100, 1) if (rd is not None and rev != 0) else None

            results.append({
                "ticker": ticker,
                "cik": cik,
                "name": name,
                "brandKey": brand_key,
                "segment": segment,
                "fiscalYearEnd": rev_end,
                "revenueB": round(rev / 1e9, 2),
                "netIncomeB": round(ni / 1e9, 2),
                "rdB": round(rd / 1e9, 2) if rd is not None else None,
                "rdPctRev": rd_pct,
                "operatingCashFlowB": round(ocf / 1e9, 2),
                "netMarginPct": margin,
            })
            print(f"  OK {ticker:5s} | Rev ${rev/1e9:7.2f}B | NI ${ni/1e9:6.2f}B | R&D {f'${rd/1e9:.2f}B' if rd else 'N/A':>8s} | FY {rev_end}")
            time.sleep(0.14)
        except Exception as exc:
            if ticker in existing_map:
                rec = dict(existing_map[ticker])
                rec["brandKey"] = brand_key
                results.append(rec)
                print(f"  FALLBACK {ticker:5s} ({exc})")
            else:
                failed.append((ticker, str(exc)))
                print(f"  SKIP {ticker:5s}: {exc}")
            time.sleep(0.14)

    if len(results) < 60:
        raise RuntimeError(f"Expected >= 60 synced SEC companies, got {len(results)} (failed: {failed})")

    results.sort(key=lambda r: r["revenueB"], reverse=True)
    total_rev = round(sum(r["revenueB"] for r in results), 1)
    total_ni = round(sum(r["netIncomeB"] for r in results), 1)
    total_rd = round(sum((r["rdB"] or 0) for r in results), 1)

    payload = {
        "fetchedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "SEC EDGAR XBRL CompanyFacts 10-K Filings (data.sec.gov)",
        "companyCount": len(results),
        "combinedRevenueB": total_rev,
        "combinedNetIncomeB": total_ni,
        "combinedRdB": total_rd,
        "companies": results,
    }

    with open(existing_path, "w", encoding="utf-8") as fp:
        json.dump(payload, fp, indent=2, ensure_ascii=False)
    with open(os.path.join(PUBLIC_API, "companies.json"), "w", encoding="utf-8") as fp:
        json.dump(payload, fp, indent=2, ensure_ascii=False)

    print(
        f"\nSynced {len(results)} SEC EDGAR hardware & silicon companies! "
        f"Combined Rev: ${total_rev:,.1f}B | Combined NI: ${total_ni:,.1f}B | Combined R&D: ${total_rd:,.1f}B "
        f"(skipped: {len(failed)})"
    )


if __name__ == "__main__":
    main()
