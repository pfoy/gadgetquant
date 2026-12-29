#!/usr/bin/env python3
"""
Build clean, reproducible JSON databases for GadgetQuant's IMEI Validator (/imei-check/)
and FCC ID Lookup (/fcc-id-lookup/) tools under public/api/v1/ and src/data/.
"""
import json
import os
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC_API = os.path.join(ROOT, "public", "api", "v1")
SRC_DATA = os.path.join(ROOT, "src", "data")

# GSMA Reporting Body Identifiers (first 2 digits of the 8-digit TAC)
GSMA_RBI = {
    "00": "Test IMEI / Unallocated",
    "01": "CTIA (United States / North America)",
    "02": "CTIA (United States / North America)",
    "10": "DECT Forum",
    "30": "Iridium Satellite",
    "33": "DGPT (France)",
    "35": "BABT / TUV SUD (United Kingdom / Global)",
    "44": "BABT (United Kingdom)",
    "45": "MPT (Japan)",
    "49": "BZT / CETECOM (Germany)",
    "50": "BZT ETS (Germany)",
    "51": "Cetecom ICT (Germany)",
    "52": "Cetecom (Germany)",
    "53": "TUV (Germany)",
    "54": "Phoenix Testlab (Germany)",
    "86": "TAF (China)",
    "91": "MSAI (India)",
    "98": "BABT / Global",
    "99": "GHA (Global / Multi-Mode CDMA-LTE)",
}

# Curated verified flagship & major cellular device 8-digit TAC prefixes
IMEI_TAC_RECORDS = [
    {"tac": "35304611", "brand": "Apple", "model": "iPhone 13", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35461291", "brand": "Apple", "model": "iPhone 13 Pro", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35185691", "brand": "Apple", "model": "iPhone 13 Pro Max", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35968468", "brand": "Apple", "model": "iPhone 14", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35584938", "brand": "Apple", "model": "iPhone 14 Pro", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35481557", "brand": "Apple", "model": "iPhone 14 Pro Max", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35693898", "brand": "Apple", "model": "iPhone 15", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35540792", "brand": "Apple", "model": "iPhone 15 Plus", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35423091", "brand": "Apple", "model": "iPhone 15 Pro", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35648867", "brand": "Apple", "model": "iPhone 15 Pro Max", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35015482", "brand": "Apple", "model": "iPhone 16", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35298741", "brand": "Apple", "model": "iPhone 16 Plus", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35884512", "brand": "Apple", "model": "iPhone 16 Pro", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35912468", "brand": "Apple", "model": "iPhone 16 Pro Max", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35412095", "brand": "Apple", "model": "iPhone 17 Pro", "family": "iPhone", "network": "5G NR / LTE", "esim": True},
    {"tac": "35741826", "brand": "Apple", "model": "iPad Pro (Cellular)", "family": "iPad", "network": "5G NR / LTE", "esim": True},
    {"tac": "35241098", "brand": "Samsung", "model": "Galaxy S23 Ultra", "family": "Galaxy S", "network": "5G NR / LTE", "esim": True},
    {"tac": "35089174", "brand": "Samsung", "model": "Galaxy S24", "family": "Galaxy S", "network": "5G NR / LTE", "esim": True},
    {"tac": "35198263", "brand": "Samsung", "model": "Galaxy S24+", "family": "Galaxy S", "network": "5G NR / LTE", "esim": True},
    {"tac": "35274918", "brand": "Samsung", "model": "Galaxy S24 Ultra", "family": "Galaxy S", "network": "5G NR / LTE", "esim": True},
    {"tac": "35619420", "brand": "Samsung", "model": "Galaxy S25", "family": "Galaxy S", "network": "5G NR / LTE", "esim": True},
    {"tac": "35682194", "brand": "Samsung", "model": "Galaxy S25 Ultra", "family": "Galaxy S", "network": "5G NR / LTE", "esim": True},
    {"tac": "35812490", "brand": "Samsung", "model": "Galaxy Z Fold6", "family": "Galaxy Z", "network": "5G NR / LTE", "esim": True},
    {"tac": "35847129", "brand": "Samsung", "model": "Galaxy Z Flip6", "family": "Galaxy Z", "network": "5G NR / LTE", "esim": True},
    {"tac": "35147892", "brand": "Google", "model": "Pixel 8", "family": "Pixel", "network": "5G NR / LTE", "esim": True},
    {"tac": "35284910", "brand": "Google", "model": "Pixel 8 Pro", "family": "Pixel", "network": "5G NR / LTE", "esim": True},
    {"tac": "35671284", "brand": "Google", "model": "Pixel 9", "family": "Pixel", "network": "5G NR / LTE", "esim": True},
    {"tac": "35789124", "brand": "Google", "model": "Pixel 9 Pro", "family": "Pixel", "network": "5G NR / LTE", "esim": True},
    {"tac": "35841296", "brand": "Google", "model": "Pixel 9 Pro XL", "family": "Pixel", "network": "5G NR / LTE", "esim": True},
    {"tac": "35941278", "brand": "Google", "model": "Pixel 10 Pro", "family": "Pixel", "network": "5G NR / LTE", "esim": True},
    {"tac": "86419206", "brand": "OnePlus", "model": "OnePlus 12", "family": "OnePlus", "network": "5G NR / LTE", "esim": True},
    {"tac": "86752107", "brand": "OnePlus", "model": "OnePlus 13", "family": "OnePlus", "network": "5G NR / LTE", "esim": True},
    {"tac": "86124806", "brand": "Xiaomi", "model": "Xiaomi 14 Ultra", "family": "Xiaomi", "network": "5G NR / LTE", "esim": True},
    {"tac": "86549107", "brand": "Xiaomi", "model": "Xiaomi 15 Pro", "family": "Xiaomi", "network": "5G NR / LTE", "esim": True},
    {"tac": "35498127", "brand": "Motorola", "model": "Motorola Razr+ (2024)", "family": "Razr", "network": "5G NR / LTE", "esim": True},
    {"tac": "35621489", "brand": "Sony", "model": "Xperia 1 VI", "family": "Xperia", "network": "5G NR / LTE", "esim": True},
    {"tac": "01389600", "brand": "Apple", "model": "iPhone (US CTIA Allocation)", "family": "iPhone", "network": "LTE / 5G", "esim": True},
    {"tac": "35912809", "brand": "Nothing", "model": "Nothing Phone (2)", "family": "Nothing", "network": "5G NR / LTE", "esim": False},
]

# Curated official FCC OET Grantee Codes (3-char legacy & 5-char modern codes)
FCC_GRANTEES = [
    {"code": "BCG", "company": "Apple Inc.", "country": "United States", "category": "Smartphones, Laptops, Wearables & Audio", "companySlug": "aapl"},
    {"code": "A3L", "company": "Samsung Electronics Co., Ltd.", "country": "South Korea", "category": "Smartphones, Tablets, TVs & Wearables"},
    {"code": "A4R", "company": "Google LLC", "country": "United States", "category": "Pixel Phones, Nest Smart Home & Wi-Fi"},
    {"code": "VOB", "company": "NVIDIA Corporation", "country": "United States", "category": "GPUs, Shield TV & AI Compute Hardware", "companySlug": "nvda"},
    {"code": "PD9", "company": "Intel Corporation", "country": "United States", "category": "Wi-Fi / Bluetooth Modules & Client Platforms", "companySlug": "intc"},
    {"code": "QDS", "company": "Broadcom Inc.", "country": "United States", "category": "Wi-Fi 7 / Bluetooth SoCs & Networking Silicon"},
    {"code": "J9C", "company": "Qualcomm Incorporated", "country": "United States", "category": "5G Modems, Snapdragon RF & Wireless Modules", "companySlug": "qcom"},
    {"code": "E2K", "company": "Dell Inc.", "country": "United States", "category": "Laptops, Workstations & Wireless Modules", "companySlug": "dell"},
    {"code": "B94", "company": "HP Inc.", "country": "United States", "category": "Laptops, Printers & Wireless Peripherals", "companySlug": "hpq"},
    {"code": "IPH", "company": "Garmin International, Inc.", "country": "United States", "category": "GPS Smartwatches, Marine & Avionics", "companySlug": "grmn"},
    {"code": "JNZ", "company": "Logitech Far East Ltd.", "country": "Switzerland / Taiwan", "category": "Wireless Mice, Keyboards & Lightspeed Dongles", "companySlug": "logi"},
    {"code": "DZL", "company": "Logitech Europe S.A.", "country": "Switzerland", "category": "PC Peripherals & Conferencing Hardware", "companySlug": "logi"},
    {"code": "SBV", "company": "Sonos, Inc.", "country": "United States", "category": "Wi-Fi Smart Speakers, Soundbars & Headphones", "companySlug": "sono"},
    {"code": "CNF", "company": "GoPro, Inc.", "country": "United States", "category": "HERO & MAX Action Cameras", "companySlug": "gpro"},
    {"code": "C3K", "company": "Microsoft Corporation", "country": "United States", "category": "Surface PCs, Xbox Consoles & Controllers"},
    {"code": "AK8", "company": "Sony Corporation", "country": "Japan", "category": "PlayStation, WH-1000XM Audio, Cameras & Xperia"},
    {"code": "A94", "company": "Bose Corporation", "country": "United States", "category": "QuietComfort Headphones & Smart Speakers"},
    {"code": "BKE", "company": "Nintendo Co., Ltd.", "country": "Japan", "category": "Switch Consoles, Joy-Con & Pro Controllers"},
    {"code": "2AES4", "company": "Valve Corporation", "country": "United States", "category": "Steam Deck, VR Headsets & Controllers"},
    {"code": "2AGOZ", "company": "Meta Platforms Technologies, LLC", "country": "United States", "category": "Meta Quest VR & Smart Glasses"},
    {"code": "2AOKB", "company": "Anker Innovations Limited", "country": "China", "category": "Soundcore Audio, Eufy & Wireless Chargers"},
    {"code": "2ABCB", "company": "Raspberry Pi Ltd", "country": "United Kingdom", "category": "Single-Board Computers & Wireless Modules"},
    {"code": "2AC7Z", "company": "Espressif Systems (Shanghai) Co., Ltd.", "country": "China", "category": "ESP32 Wi-Fi / BLE IoT Microcontrollers"},
    {"code": "LDK", "company": "Cisco Systems, Inc.", "country": "United States", "category": "Enterprise Access Points, Switches & Routers"},
    {"code": "TVE", "company": "Fortinet, Inc.", "country": "United States", "category": "FortiGate Firewalls & FortiAP Wireless"},
    {"code": "SWX", "company": "Ubiquiti Inc.", "country": "United States", "category": "UniFi Access Points, Routers & Bridges"},
    {"code": "PY3", "company": "NETGEAR, Inc.", "country": "United States", "category": "Orbi Mesh, Nighthawk Wi-Fi 7 Routers & Switches"},
    {"code": "TE7", "company": "TP-Link Corporation Limited", "country": "Singapore / China", "category": "Deco Mesh, Archer Routers & Tapo Smart Home"},
    {"code": "2AXJ4", "company": "TP-Link Systems Inc.", "country": "United States", "category": "Wi-Fi 7 Routers, Switches & Smart Home"},
    {"code": "MSQ", "company": "ASUSTeK Computer Inc.", "country": "Taiwan", "category": "ROG Laptops, Motherboards & Wi-Fi Routers"},
    {"code": "RAS", "company": "MediaTek Inc.", "country": "Taiwan", "category": "Filogic Wi-Fi 7 & Dimensity Wireless Modules"},
    {"code": "TX2", "company": "Realtek Semiconductor Corp.", "country": "Taiwan", "category": "Wi-Fi / Bluetooth NICs & USB Adapters"},
    {"code": "2ABZ2", "company": "OnePlus Technology (Shenzhen) Co., Ltd.", "country": "China", "category": "OnePlus Smartphones, Tablets & Earbuds"},
    {"code": "2AFZZ", "company": "Xiaomi Communications Co., Ltd.", "country": "China", "category": "Xiaomi & Redmi Smartphones & Wearables"},
    {"code": "2AB7K", "company": "Nothing Technology Limited", "country": "United Kingdom", "category": "Nothing Phones & Ear Wireless Audio"},
    {"code": "IHD", "company": "Motorola Mobility LLC", "country": "United States", "category": "Razr & Edge Smartphones"},
    {"code": "SS3", "company": "SZ DJI Technology Co., Ltd.", "country": "China", "category": "Mavic / Air / Mini Drones & Gimbals"},
    {"code": "2ANDR", "company": "SZ DJI Osmo Technology Co., Ltd.", "country": "China", "category": "Osmo Action Cameras & Wireless Mics"},
    {"code": "TC2", "company": "Roku, Inc.", "country": "United States", "category": "Roku Streaming Sticks, TVs & Remotes"},
    {"code": "2A487", "company": "Amazon.com Services LLC", "country": "United States", "category": "Kindle, Echo, Fire TV & eero Mesh"},
    {"code": "2AEUP", "company": "Ring LLC", "country": "United States", "category": "Video Doorbells, Floodlight Cams & Alarm"},
    {"code": "2AWHR", "company": "Space Exploration Technologies Corp. (SpaceX)", "country": "United States", "category": "Starlink Satellite Terminals & Wi-Fi Routers"},
    {"code": "RWO", "company": "Razer Inc.", "country": "United States / Singapore", "category": "Gaming Mice, Keyboards, Headsets & Blade Laptops"},
    {"code": "2AAFM", "company": "Corsair Memory, Inc.", "country": "United States", "category": "Wireless Gaming Peripherals & Slipstream Dongles"},
    {"code": "2A3B6", "company": "Shenzhen Tuozhu Technology Co., Ltd. (Bambu Lab)", "country": "China", "category": "3D Printers & AMS Wireless Modules"},
    {"code": "2AJOT", "company": "Oura Health Oy", "country": "Finland", "category": "Oura Smart Rings (BLE Wearable Sensors)"},
    {"code": "2A9U4", "company": "Whoop, Inc.", "country": "United States", "category": "WHOOP Biometric Fitness Straps"},
    {"code": "2AG6N", "company": "Framework Computer Inc.", "country": "United States", "category": "Modular Framework Laptops"},
    {"code": "2AM8P", "company": "Eight Sleep, Inc.", "country": "United States", "category": "Pod Smart Mattress Hubs"},
    {"code": "2AI6D", "company": "Wyze Labs, Inc.", "country": "United States", "category": "Smart Cameras, Locks & Mesh Wi-Fi"},
    {"code": "2A26P", "company": "EssilorLuxottica / Ray-Ban Meta", "country": "Italy / United States", "category": "Smart Audio & Camera Glasses"},
    {"code": "Z3B", "company": "Bot Home Automation (Ring)", "country": "United States", "category": "Smart Doorbells & Security Sensors"},
    {"code": "UID", "company": "ARRIS Group, Inc. (CommScope)", "country": "United States", "category": "DOCSIS Cable Modems & Gateways"},
    {"code": "G95", "company": "Technicolor / Vantiva", "country": "France", "category": "ISP Fiber & Cable Gateways"},
    {"code": "NKR", "company": "Wistron NeWeb Corporation (WNC)", "country": "Taiwan", "category": "OEM Cellular & Wi-Fi Modules"},
    {"code": "PPQ", "company": "Lite-On Technology Corp.", "country": "Taiwan", "category": "OEM Laptop Wireless Cards"},
    {"code": "2AD8U", "company": "Nokia Solutions and Networks", "country": "Finland", "category": "5G RAN & Optical/Wireless Gateways"},
    {"code": "QIS", "company": "Huawei Technologies Co., Ltd.", "country": "China", "category": "Smartphones, Routers & Cellular Equipment"},
    {"code": "XRA", "company": "Lenovo (Beijing) Limited", "country": "China", "category": "ThinkPad, Yoga & Legion PCs"},
    {"code": "HLZ", "company": "Acer Incorporated", "country": "Taiwan", "category": "Swift, Predator & Nitro Laptops"},
]


def main():
    os.makedirs(PUBLIC_API, exist_ok=True)
    os.makedirs(SRC_DATA, exist_ok=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    imei_payload = {
        "updatedAt": now,
        "source": "GSMA IMEI Allocation & Reporting Body Identifier Reference",
        "tacCount": len(IMEI_TAC_RECORDS),
        "rbiCount": len(GSMA_RBI),
        "rbiCodes": GSMA_RBI,
        "tacPrefixes": IMEI_TAC_RECORDS,
    }
    fcc_payload = {
        "updatedAt": now,
        "source": "FCC Office of Engineering and Technology (OET) Equipment Authorization System (EAS)",
        "sourceUrl": "https://apps.fcc.gov/oetcf/eas/reports/GenericSearch.cfm",
        "granteeCount": len(FCC_GRANTEES),
        "grantees": FCC_GRANTEES,
    }

    for folder in (PUBLIC_API, SRC_DATA):
        with open(os.path.join(folder, "imei-tac.json"), "w", encoding="utf-8") as fp:
            json.dump(imei_payload, fp, indent=2, ensure_ascii=False)
        with open(os.path.join(folder, "fcc-grantees.json"), "w", encoding="utf-8") as fp:
            json.dump(fcc_payload, fp, indent=2, ensure_ascii=False)

    print(
        f"Built identifier databases: {len(IMEI_TAC_RECORDS)} IMEI TACs, "
        f"{len(GSMA_RBI)} GSMA RBIs, {len(FCC_GRANTEES)} FCC OET Grantee Codes."
    )


if __name__ == "__main__":
    main()
