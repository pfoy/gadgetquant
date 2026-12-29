#!/usr/bin/env python3
"""
Build GadgetQuant's Consumer Tech Devices Spec Database (300+ flagship & recent devices)
across Smartphones, Tablets, Laptops, Smartwatches, and Headphones.

Publishes:
  - src/data/devices.json
  - public/api/v1/devices.json
"""
import json
import os
import re
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC_API = os.path.join(ROOT, "public", "api", "v1")
SRC_DATA = os.path.join(ROOT, "src", "data")


def slugify(name: str) -> str:
    s = name.lower().replace("+", "-plus").replace('"', "").replace("'", "")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


# Map brand -> optional SEC 10-K ticker & CISA KEV vendor slug
BRAND_LINKS = {
    "Apple": {"companySlug": "aapl", "kevVendor": "Apple", "securitySlug": "apple"},
    "Samsung": {"companySlug": None, "kevVendor": None, "securitySlug": None},
    "Google": {"companySlug": None, "kevVendor": "Google", "securitySlug": "google"},
    "Microsoft": {"companySlug": None, "kevVendor": "Microsoft", "securitySlug": "microsoft"},
    "Dell": {"companySlug": "dell", "kevVendor": None, "securitySlug": None},
    "HP": {"companySlug": "hpq", "kevVendor": None, "securitySlug": None},
    "Garmin": {"companySlug": "grmn", "kevVendor": None, "securitySlug": None},
    "Sonos": {"companySlug": "sono", "kevVendor": None, "securitySlug": None},
    "Logitech": {"companySlug": "logi", "kevVendor": None, "securitySlug": None},
}

# Tuple format:
# (name, brand, category, releaseDate, msrpUsd, chip, ramGb, storageOptions, displaySpec, hz, nits, battery, ratedHours, weightG, usbCWatt, esim, wifiBt)

SMARTPHONES = [
    # Apple iPhone 13-17
    ("Apple iPhone 17 Pro Max", "Apple", "Smartphone", "2025-09-19", 1199, "Apple A19 Pro", "12 GB", "256GB / 512GB / 1TB / 2TB", "6.9-in LTPO Super Retina XDR OLED", 120, 3000, "5,088 mAh", "37 hrs video", 231, 40, True, "Wi-Fi 7 / BT 6.0"),
    ("Apple iPhone 17 Pro", "Apple", "Smartphone", "2025-09-19", 1099, "Apple A19 Pro", "12 GB", "256GB / 512GB / 1TB", "6.3-in LTPO Super Retina XDR OLED", 120, 3000, "4,252 mAh", "31 hrs video", 204, 40, True, "Wi-Fi 7 / BT 6.0"),
    ("Apple iPhone 17 Air", "Apple", "Smartphone", "2025-09-19", 999, "Apple A19 Pro", "12 GB", "256GB / 512GB / 1TB", "6.5-in LTPO Super Retina XDR OLED", 120, 3000, "3,149 mAh", "27 hrs video", 165, 25, True, "Wi-Fi 7 / BT 6.0"),
    ("Apple iPhone 17", "Apple", "Smartphone", "2025-09-19", 799, "Apple A19", "8 GB", "256GB / 512GB", "6.3-in LTPO Super Retina XDR OLED", 120, 3000, "3,692 mAh", "30 hrs video", 177, 35, True, "Wi-Fi 7 / BT 6.0"),
    ("Apple iPhone 16e", "Apple", "Smartphone", "2025-02-28", 599, "Apple A18 (4-core GPU)", "8 GB", "128GB / 256GB / 512GB", "6.1-in Super Retina XDR OLED", 60, 1200, "4,005 mAh", "26 hrs video", 167, 25, True, "Wi-Fi 6 / BT 5.3"),
    ("Apple iPhone 16 Pro Max", "Apple", "Smartphone", "2024-09-20", 1199, "Apple A18 Pro", "8 GB", "256GB / 512GB / 1TB", "6.9-in LTPO Super Retina XDR OLED", 120, 2000, "4,685 mAh", "33 hrs video", 227, 30, True, "Wi-Fi 7 / BT 5.3"),
    ("Apple iPhone 16 Pro", "Apple", "Smartphone", "2024-09-20", 999, "Apple A18 Pro", "8 GB", "128GB / 256GB / 512GB / 1TB", "6.3-in LTPO Super Retina XDR OLED", 120, 2000, "3,582 mAh", "27 hrs video", 199, 30, True, "Wi-Fi 7 / BT 5.3"),
    ("Apple iPhone 16 Plus", "Apple", "Smartphone", "2024-09-20", 899, "Apple A18", "8 GB", "128GB / 256GB / 512GB", "6.7-in Super Retina XDR OLED", 60, 2000, "4,674 mAh", "27 hrs video", 199, 25, True, "Wi-Fi 7 / BT 5.3"),
    ("Apple iPhone 16", "Apple", "Smartphone", "2024-09-20", 799, "Apple A18", "8 GB", "128GB / 256GB / 512GB", "6.1-in Super Retina XDR OLED", 60, 2000, "3,561 mAh", "22 hrs video", 170, 25, True, "Wi-Fi 7 / BT 5.3"),
    ("Apple iPhone 15 Pro Max", "Apple", "Smartphone", "2023-09-22", 1199, "Apple A17 Pro", "8 GB", "256GB / 512GB / 1TB", "6.7-in LTPO Super Retina XDR OLED", 120, 2000, "4,441 mAh", "29 hrs video", 221, 27, True, "Wi-Fi 6E / BT 5.3"),
    ("Apple iPhone 15 Pro", "Apple", "Smartphone", "2023-09-22", 999, "Apple A17 Pro", "8 GB", "128GB / 256GB / 512GB / 1TB", "6.1-in LTPO Super Retina XDR OLED", 120, 2000, "3,274 mAh", "23 hrs video", 187, 27, True, "Wi-Fi 6E / BT 5.3"),
    ("Apple iPhone 15 Plus", "Apple", "Smartphone", "2023-09-22", 899, "Apple A16 Bionic", "6 GB", "128GB / 256GB / 512GB", "6.7-in Super Retina XDR OLED", 60, 2000, "4,383 mAh", "26 hrs video", 201, 25, True, "Wi-Fi 6 / BT 5.3"),
    ("Apple iPhone 15", "Apple", "Smartphone", "2023-09-22", 799, "Apple A16 Bionic", "6 GB", "128GB / 256GB / 512GB", "6.1-in Super Retina XDR OLED", 60, 2000, "3,349 mAh", "20 hrs video", 171, 25, True, "Wi-Fi 6 / BT 5.3"),
    ("Apple iPhone 14 Pro Max", "Apple", "Smartphone", "2022-09-16", 1099, "Apple A16 Bionic", "6 GB", "128GB / 256GB / 512GB / 1TB", "6.7-in LTPO Super Retina XDR OLED", 120, 2000, "4,323 mAh", "29 hrs video", 240, 27, True, "Wi-Fi 6 / BT 5.3"),
    ("Apple iPhone 14 Pro", "Apple", "Smartphone", "2022-09-16", 999, "Apple A16 Bionic", "6 GB", "128GB / 256GB / 512GB / 1TB", "6.1-in LTPO Super Retina XDR OLED", 120, 2000, "3,200 mAh", "23 hrs video", 206, 25, True, "Wi-Fi 6 / BT 5.3"),
    ("Apple iPhone 14 Plus", "Apple", "Smartphone", "2022-10-07", 899, "Apple A15 Bionic", "6 GB", "128GB / 256GB / 512GB", "6.7-in Super Retina XDR OLED", 60, 1200, "4,325 mAh", "26 hrs video", 203, 20, True, "Wi-Fi 6 / BT 5.3"),
    ("Apple iPhone 14", "Apple", "Smartphone", "2022-09-16", 799, "Apple A15 Bionic", "6 GB", "128GB / 256GB / 512GB", "6.1-in Super Retina XDR OLED", 60, 1200, "3,279 mAh", "20 hrs video", 172, 20, True, "Wi-Fi 6 / BT 5.3"),
    ("Apple iPhone SE (3rd Gen)", "Apple", "Smartphone", "2022-03-18", 429, "Apple A15 Bionic", "4 GB", "64GB / 128GB / 256GB", "4.7-in Retina HD IPS LCD", 60, 625, "2,018 mAh", "15 hrs video", 144, 20, True, "Wi-Fi 6 / BT 5.0"),
    ("Apple iPhone 13 Pro Max", "Apple", "Smartphone", "2021-09-24", 1099, "Apple A15 Bionic", "6 GB", "128GB / 256GB / 512GB / 1TB", "6.7-in LTPO Super Retina XDR OLED", 120, 1200, "4,352 mAh", "28 hrs video", 240, 27, True, "Wi-Fi 6 / BT 5.0"),
    ("Apple iPhone 13 Pro", "Apple", "Smartphone", "2021-09-24", 999, "Apple A15 Bionic", "6 GB", "128GB / 256GB / 512GB / 1TB", "6.1-in LTPO Super Retina XDR OLED", 120, 1200, "3,095 mAh", "22 hrs video", 204, 23, True, "Wi-Fi 6 / BT 5.0"),
    ("Apple iPhone 13", "Apple", "Smartphone", "2021-09-24", 799, "Apple A15 Bionic", "4 GB", "128GB / 256GB / 512GB", "6.1-in Super Retina XDR OLED", 60, 1200, "3,240 mAh", "19 hrs video", 174, 20, True, "Wi-Fi 6 / BT 5.0"),
    ("Apple iPhone 13 mini", "Apple", "Smartphone", "2021-09-24", 699, "Apple A15 Bionic", "4 GB", "128GB / 256GB / 512GB", "5.4-in Super Retina XDR OLED", 60, 1200, "2,438 mAh", "17 hrs video", 141, 18, True, "Wi-Fi 6 / BT 5.0"),

    # Samsung Galaxy S23-S26, Z Fold/Flip, A-series
    ("Samsung Galaxy S26 Ultra", "Samsung", "Smartphone", "2026-02-06", 1299, "Snapdragon 8 Elite Gen 2", "16 GB", "256GB / 512GB / 1TB", "6.9-in LTPO Dynamic AMOLED 2X", 120, 2800, "5,200 mAh", "33 hrs video", 216, 45, True, "Wi-Fi 7 / BT 5.4"),
    ("Samsung Galaxy S26+", "Samsung", "Smartphone", "2026-02-06", 999, "Snapdragon 8 Elite Gen 2", "12 GB", "256GB / 512GB", "6.7-in LTPO Dynamic AMOLED 2X", 120, 2600, "4,900 mAh", "31 hrs video", 190, 45, True, "Wi-Fi 7 / BT 5.4"),
    ("Samsung Galaxy S26", "Samsung", "Smartphone", "2026-02-06", 799, "Snapdragon 8 Elite Gen 2", "12 GB", "256GB / 512GB", "6.2-in LTPO Dynamic AMOLED 2X", 120, 2600, "4,200 mAh", "29 hrs video", 164, 25, True, "Wi-Fi 7 / BT 5.4"),
    ("Samsung Galaxy S25 Ultra", "Samsung", "Smartphone", "2025-02-07", 1299, "Snapdragon 8 Elite for Galaxy", "12 GB", "256GB / 512GB / 1TB", "6.9-in LTPO Dynamic AMOLED 2X", 120, 2600, "5,000 mAh", "31 hrs video", 218, 45, True, "Wi-Fi 7 / BT 5.4"),
    ("Samsung Galaxy S25 Edge", "Samsung", "Smartphone", "2025-05-30", 1099, "Snapdragon 8 Elite for Galaxy", "12 GB", "256GB / 512GB", "6.7-in LTPO Dynamic AMOLED 2X", 120, 2600, "3,900 mAh", "24 hrs video", 163, 25, True, "Wi-Fi 7 / BT 5.4"),
    ("Samsung Galaxy S25+", "Samsung", "Smartphone", "2025-02-07", 999, "Snapdragon 8 Elite for Galaxy", "12 GB", "256GB / 512GB", "6.7-in LTPO Dynamic AMOLED 2X", 120, 2600, "4,900 mAh", "30 hrs video", 190, 45, True, "Wi-Fi 7 / BT 5.4"),
    ("Samsung Galaxy S25", "Samsung", "Smartphone", "2025-02-07", 799, "Snapdragon 8 Elite for Galaxy", "12 GB", "128GB / 256GB", "6.2-in LTPO Dynamic AMOLED 2X", 120, 2600, "4,000 mAh", "29 hrs video", 162, 25, True, "Wi-Fi 7 / BT 5.4"),
    ("Samsung Galaxy S25 FE", "Samsung", "Smartphone", "2025-09-26", 649, "Exynos 2400", "8 GB", "128GB / 256GB", "6.7-in Dynamic AMOLED 2X", 120, 1900, "4,900 mAh", "28 hrs video", 209, 45, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy S24 Ultra", "Samsung", "Smartphone", "2024-01-31", 1299, "Snapdragon 8 Gen 3 for Galaxy", "12 GB", "256GB / 512GB / 1TB", "6.8-in LTPO Dynamic AMOLED 2X", 120, 2600, "5,000 mAh", "30 hrs video", 232, 45, True, "Wi-Fi 7 / BT 5.3"),
    ("Samsung Galaxy S24+", "Samsung", "Smartphone", "2024-01-31", 999, "Snapdragon 8 Gen 3 for Galaxy", "12 GB", "256GB / 512GB", "6.7-in LTPO Dynamic AMOLED 2X", 120, 2600, "4,900 mAh", "31 hrs video", 196, 45, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy S24", "Samsung", "Smartphone", "2024-01-31", 799, "Snapdragon 8 Gen 3 for Galaxy", "8 GB", "128GB / 256GB", "6.2-in LTPO Dynamic AMOLED 2X", 120, 2600, "4,000 mAh", "29 hrs video", 167, 25, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy S24 FE", "Samsung", "Smartphone", "2024-10-03", 649, "Exynos 2400e", "8 GB", "128GB / 256GB", "6.7-in Dynamic AMOLED 2X", 120, 1900, "4,700 mAh", "28 hrs video", 213, 25, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy S23 Ultra", "Samsung", "Smartphone", "2023-02-17", 1199, "Snapdragon 8 Gen 2 for Galaxy", "8 / 12 GB", "256GB / 512GB / 1TB", "6.8-in LTPO Dynamic AMOLED 2X", 120, 1750, "5,000 mAh", "26 hrs video", 234, 45, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy S23+", "Samsung", "Smartphone", "2023-02-17", 999, "Snapdragon 8 Gen 2 for Galaxy", "8 GB", "256GB / 512GB", "6.6-in Dynamic AMOLED 2X", 120, 1750, "4,700 mAh", "27 hrs video", 196, 45, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy S23", "Samsung", "Smartphone", "2023-02-17", 799, "Snapdragon 8 Gen 2 for Galaxy", "8 GB", "128GB / 256GB", "6.1-in Dynamic AMOLED 2X", 120, 1750, "3,900 mAh", "22 hrs video", 168, 25, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy S23 FE", "Samsung", "Smartphone", "2023-10-26", 599, "Snapdragon 8 Gen 1", "8 GB", "128GB / 256GB", "6.4-in Dynamic AMOLED 2X", 120, 1450, "4,500 mAh", "22 hrs video", 209, 25, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy Z Fold7", "Samsung", "Smartphone", "2025-07-25", 1999, "Snapdragon 8 Elite for Galaxy", "12 / 16 GB", "256GB / 512GB / 1TB", "8.0-in Foldable LTPO AMOLED", 120, 2600, "4,400 mAh", "24 hrs video", 215, 25, True, "Wi-Fi 7 / BT 5.4"),
    ("Samsung Galaxy Z Flip7", "Samsung", "Smartphone", "2025-07-25", 1099, "Exynos 2500", "12 GB", "256GB / 512GB", "6.9-in Foldable LTPO AMOLED", 120, 2600, "4,300 mAh", "24 hrs video", 188, 25, True, "Wi-Fi 7 / BT 5.4"),
    ("Samsung Galaxy Z Fold6", "Samsung", "Smartphone", "2024-07-24", 1899, "Snapdragon 8 Gen 3 for Galaxy", "12 GB", "256GB / 512GB / 1TB", "7.6-in Foldable LTPO AMOLED", 120, 2600, "4,400 mAh", "23 hrs video", 239, 25, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy Z Flip6", "Samsung", "Smartphone", "2024-07-24", 1099, "Snapdragon 8 Gen 3 for Galaxy", "12 GB", "256GB / 512GB", "6.7-in Foldable LTPO AMOLED", 120, 2600, "4,000 mAh", "23 hrs video", 187, 25, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy Z Fold5", "Samsung", "Smartphone", "2023-08-11", 1799, "Snapdragon 8 Gen 2 for Galaxy", "12 GB", "256GB / 512GB / 1TB", "7.6-in Foldable LTPO AMOLED", 120, 1750, "4,400 mAh", "21 hrs video", 253, 25, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy Z Flip5", "Samsung", "Smartphone", "2023-08-11", 999, "Snapdragon 8 Gen 2 for Galaxy", "8 GB", "256GB / 512GB", "6.7-in Foldable LTPO AMOLED", 120, 1750, "3,700 mAh", "20 hrs video", 187, 25, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy A56 5G", "Samsung", "Smartphone", "2025-03-19", 499, "Exynos 1580", "8 / 12 GB", "128GB / 256GB", "6.7-in Super AMOLED", 120, 1900, "5,000 mAh", "29 hrs video", 198, 45, True, "Wi-Fi 6 / BT 5.3"),
    ("Samsung Galaxy A55 5G", "Samsung", "Smartphone", "2024-03-15", 449, "Exynos 1480", "8 / 12 GB", "128GB / 256GB", "6.6-in Super AMOLED", 120, 1000, "5,000 mAh", "28 hrs video", 213, 25, True, "Wi-Fi 6 / BT 5.3"),
    ("Samsung Galaxy A36 5G", "Samsung", "Smartphone", "2025-03-19", 399, "Snapdragon 6 Gen 3", "6 / 8 GB", "128GB / 256GB", "6.7-in Super AMOLED", 120, 1900, "5,000 mAh", "29 hrs video", 195, 45, True, "Wi-Fi 6 / BT 5.4"),
    ("Samsung Galaxy A35 5G", "Samsung", "Smartphone", "2024-03-15", 399, "Exynos 1380", "6 / 8 GB", "128GB / 256GB", "6.6-in Super AMOLED", 120, 1000, "5,000 mAh", "26 hrs video", 209, 25, True, "Wi-Fi 6 / BT 5.3"),

    # Google Pixel 7a-10
    ("Google Pixel 10 Pro XL", "Google", "Smartphone", "2025-08-28", 1199, "Google Tensor G5 (TSMC 3nm)", "16 GB", "256GB / 512GB / 1TB", "6.8-in LTPO Super Actua OLED", 120, 3300, "5,200 mAh", "30+ hrs mixed", 221, 45, True, "Wi-Fi 7 / BT 6.0"),
    ("Google Pixel 10 Pro", "Google", "Smartphone", "2025-08-28", 999, "Google Tensor G5 (TSMC 3nm)", "16 GB", "128GB / 256GB / 512GB / 1TB", "6.3-in LTPO Super Actua OLED", 120, 3300, "4,870 mAh", "30+ hrs mixed", 201, 30, True, "Wi-Fi 7 / BT 6.0"),
    ("Google Pixel 10 Pro Fold", "Google", "Smartphone", "2025-10-09", 1799, "Google Tensor G5 (TSMC 3nm)", "16 GB", "256GB / 512GB / 1TB", "8.0-in Foldable LTPO OLED", 120, 3000, "5,015 mAh", "30+ hrs mixed", 258, 30, True, "Wi-Fi 7 / BT 6.0"),
    ("Google Pixel 10", "Google", "Smartphone", "2025-08-28", 799, "Google Tensor G5 (TSMC 3nm)", "12 GB", "128GB / 256GB", "6.3-in Actua OLED", 120, 3000, "4,970 mAh", "30+ hrs mixed", 204, 30, True, "Wi-Fi 6E / BT 6.0"),
    ("Google Pixel 10a", "Google", "Smartphone", "2026-03-26", 499, "Google Tensor G5", "8 GB", "128GB / 256GB", "6.3-in Actua OLED", 120, 2700, "5,100 mAh", "30+ hrs mixed", 186, 23, True, "Wi-Fi 6E / BT 5.3"),
    ("Google Pixel 9 Pro XL", "Google", "Smartphone", "2024-08-22", 1099, "Google Tensor G4", "16 GB", "128GB / 256GB / 512GB / 1TB", "6.8-in LTPO Super Actua OLED", 120, 3000, "5,060 mAh", "24+ hrs mixed", 221, 37, True, "Wi-Fi 7 / BT 5.3"),
    ("Google Pixel 9 Pro", "Google", "Smartphone", "2024-09-04", 999, "Google Tensor G4", "16 GB", "128GB / 256GB / 512GB / 1TB", "6.3-in LTPO Super Actua OLED", 120, 3000, "4,700 mAh", "24+ hrs mixed", 199, 27, True, "Wi-Fi 7 / BT 5.3"),
    ("Google Pixel 9 Pro Fold", "Google", "Smartphone", "2024-09-04", 1799, "Google Tensor G4", "16 GB", "256GB / 512GB", "8.0-in Foldable LTPO OLED", 120, 2700, "4,650 mAh", "24+ hrs mixed", 257, 21, True, "Wi-Fi 7 / BT 5.3"),
    ("Google Pixel 9", "Google", "Smartphone", "2024-08-22", 799, "Google Tensor G4", "12 GB", "128GB / 256GB", "6.3-in Actua OLED", 120, 2700, "4,700 mAh", "24+ hrs mixed", 198, 27, True, "Wi-Fi 7 / BT 5.3"),
    ("Google Pixel 9a", "Google", "Smartphone", "2025-04-10", 499, "Google Tensor G4", "8 GB", "128GB / 256GB", "6.3-in Actua pOLED", 120, 2700, "5,100 mAh", "30+ hrs mixed", 186, 23, True, "Wi-Fi 6E / BT 5.3"),
    ("Google Pixel 8 Pro", "Google", "Smartphone", "2023-10-12", 999, "Google Tensor G3", "12 GB", "128GB / 256GB / 512GB / 1TB", "6.7-in LTPO Super Actua OLED", 120, 2400, "5,050 mAh", "24+ hrs mixed", 213, 30, True, "Wi-Fi 7 / BT 5.3"),
    ("Google Pixel 8", "Google", "Smartphone", "2023-10-12", 699, "Google Tensor G3", "8 GB", "128GB / 256GB", "6.2-in Actua OLED", 120, 2000, "4,575 mAh", "24+ hrs mixed", 187, 27, True, "Wi-Fi 7 / BT 5.3"),
    ("Google Pixel 8a", "Google", "Smartphone", "2024-05-14", 499, "Google Tensor G3", "8 GB", "128GB / 256GB", "6.1-in Actua OLED", 120, 2000, "4,492 mAh", "24+ hrs mixed", 188, 18, True, "Wi-Fi 6E / BT 5.3"),
    ("Google Pixel 7a", "Google", "Smartphone", "2023-05-10", 499, "Google Tensor G2", "8 GB", "128GB", "6.1-in OLED", 90, 1000, "4,385 mAh", "24+ hrs mixed", 193, 18, True, "Wi-Fi 6E / BT 5.3"),

    # OnePlus, Xiaomi, Motorola, Nothing, Sony, ASUS, Honor, Vivo, Oppo
    ("OnePlus 13", "OnePlus", "Smartphone", "2025-01-07", 899, "Snapdragon 8 Elite", "12 / 16 GB", "256GB / 512GB", "6.82-in LTPO AMOLED (Si/C)", 120, 4500, "6,000 mAh", "32 hrs video", 210, 100, True, "Wi-Fi 7 / BT 5.4"),
    ("OnePlus 13R", "OnePlus", "Smartphone", "2025-01-07", 599, "Snapdragon 8 Gen 3", "12 GB", "256GB", "6.78-in LTPO AMOLED", 120, 4500, "6,000 mAh", "31 hrs video", 206, 80, True, "Wi-Fi 7 / BT 5.4"),
    ("OnePlus 13T", "OnePlus", "Smartphone", "2025-04-24", 549, "Snapdragon 8 Elite", "12 / 16 GB", "256GB / 512GB", "6.32-in LTPO AMOLED", 120, 1600, "6,260 mAh", "33 hrs video", 185, 80, True, "Wi-Fi 7 / BT 5.4"),
    ("OnePlus 12", "OnePlus", "Smartphone", "2024-01-23", 799, "Snapdragon 8 Gen 3", "12 / 16 GB", "256GB / 512GB", "6.82-in LTPO AMOLED", 120, 4500, "5,400 mAh", "28 hrs video", 220, 100, True, "Wi-Fi 7 / BT 5.4"),
    ("OnePlus 12R", "OnePlus", "Smartphone", "2024-01-23", 499, "Snapdragon 8 Gen 2", "8 / 16 GB", "128GB / 256GB", "6.78-in LTPO AMOLED", 120, 4500, "5,500 mAh", "28 hrs video", 207, 100, True, "Wi-Fi 7 / BT 5.3"),
    ("OnePlus Open", "OnePlus", "Smartphone", "2023-10-26", 1699, "Snapdragon 8 Gen 2", "16 GB", "512GB", "7.82-in Foldable LTPO AMOLED", 120, 2800, "4,805 mAh", "22 hrs video", 239, 67, True, "Wi-Fi 7 / BT 5.3"),
    ("OnePlus 11", "OnePlus", "Smartphone", "2023-02-07", 699, "Snapdragon 8 Gen 2", "8 / 16 GB", "128GB / 256GB", "6.7-in LTPO3 AMOLED", 120, 1300, "5,000 mAh", "24 hrs video", 205, 100, True, "Wi-Fi 7 / BT 5.3"),
    ("OnePlus Nord 4", "OnePlus", "Smartphone", "2024-07-16", 499, "Snapdragon 7+ Gen 3", "8 / 12 / 16 GB", "256GB / 512GB", "6.74-in AMOLED", 120, 2150, "5,500 mAh", "28 hrs video", 200, 100, False, "Wi-Fi 6 / BT 5.4"),
    ("Xiaomi 15 Ultra", "Xiaomi", "Smartphone", "2025-03-02", 1499, "Snapdragon 8 Elite", "16 GB", "512GB / 1TB", "6.73-in LTPO AMOLED", 120, 3200, "5,410 mAh", "29 hrs video", 226, 90, True, "Wi-Fi 7 / BT 6.0"),
    ("Xiaomi 15 Pro", "Xiaomi", "Smartphone", "2024-10-29", 899, "Snapdragon 8 Elite", "12 / 16 GB", "256GB / 512GB / 1TB", "6.73-in LTPO AMOLED", 120, 3200, "6,100 mAh", "32 hrs video", 213, 90, False, "Wi-Fi 7 / BT 5.4"),
    ("Xiaomi 15", "Xiaomi", "Smartphone", "2025-03-02", 999, "Snapdragon 8 Elite", "12 GB", "256GB / 512GB", "6.36-in LTPO AMOLED", 120, 3200, "5,240 mAh", "28 hrs video", 191, 90, True, "Wi-Fi 7 / BT 6.0"),
    ("Xiaomi 14 Ultra", "Xiaomi", "Smartphone", "2024-02-25", 1499, "Snapdragon 8 Gen 3", "16 GB", "512GB", "6.73-in LTPO AMOLED", 120, 3000, "5,000 mAh", "25 hrs video", 220, 90, True, "Wi-Fi 7 / BT 5.4"),
    ("Xiaomi 14", "Xiaomi", "Smartphone", "2024-02-25", 999, "Snapdragon 8 Gen 3", "12 GB", "256GB / 512GB", "6.36-in LTPO AMOLED", 120, 3000, "4,610 mAh", "24 hrs video", 193, 90, True, "Wi-Fi 7 / BT 5.4"),
    ("Xiaomi 14T Pro", "Xiaomi", "Smartphone", "2024-09-26", 799, "MediaTek Dimensity 9300+", "12 GB", "256GB / 512GB / 1TB", "6.67-in AMOLED", 144, 4000, "5,000 mAh", "25 hrs video", 209, 120, True, "Wi-Fi 7 / BT 5.4"),
    ("Xiaomi MIX Flip", "Xiaomi", "Smartphone", "2024-07-19", 1299, "Snapdragon 8 Gen 3", "12 GB", "512GB", "6.86-in Foldable LTPO AMOLED", 120, 3000, "4,780 mAh", "23 hrs video", 192, 67, True, "Wi-Fi 7 / BT 5.4"),
    ("Motorola Razr Ultra (2025)", "Motorola", "Smartphone", "2025-05-15", 1299, "Snapdragon 8 Elite", "16 GB", "512GB / 1TB", "7.0-in Foldable LTPO pOLED", 165, 4500, "4,700 mAh", "25 hrs video", 199, 68, True, "Wi-Fi 7 / BT 5.4"),
    ("Motorola Razr+ (2024)", "Motorola", "Smartphone", "2024-07-24", 999, "Snapdragon 8s Gen 3", "12 GB", "256GB", "6.9-in Foldable LTPO pOLED", 165, 3000, "4,000 mAh", "21 hrs video", 189, 45, True, "Wi-Fi 7 / BT 5.4"),
    ("Motorola Razr (2024)", "Motorola", "Smartphone", "2024-07-24", 699, "MediaTek Dimensity 7300X", "8 GB", "256GB", "6.9-in Foldable LTPO pOLED", 120, 3000, "4,200 mAh", "22 hrs video", 188, 30, True, "Wi-Fi 6E / BT 5.4"),
    ("Motorola Edge 50 Ultra", "Motorola", "Smartphone", "2024-05-15", 999, "Snapdragon 8s Gen 3", "12 / 16 GB", "512GB / 1TB", "6.7-in pOLED", 144, 2500, "4,500 mAh", "23 hrs video", 197, 125, True, "Wi-Fi 7 / BT 5.4"),
    ("Motorola ThinkPhone 25", "Motorola", "Smartphone", "2024-11-01", 499, "MediaTek Dimensity 7300", "8 GB", "256GB", "6.36-in LTPO pOLED", 120, 3000, "4,310 mAh", "24 hrs video", 171, 68, True, "Wi-Fi 6E / BT 5.3"),
    ("Nothing Phone (3)", "Nothing", "Smartphone", "2025-07-15", 799, "Snapdragon 8s Gen 4", "12 / 16 GB", "256GB / 512GB", "6.67-in LTPO AMOLED", 120, 4500, "5,150 mAh", "28 hrs video", 218, 65, True, "Wi-Fi 7 / BT 6.0"),
    ("Nothing Phone (3a) Pro", "Nothing", "Smartphone", "2025-03-11", 459, "Snapdragon 7s Gen 3", "12 GB", "256GB", "6.77-in AMOLED", 120, 3000, "5,000 mAh", "27 hrs video", 211, 50, True, "Wi-Fi 6 / BT 5.4"),
    ("Nothing Phone (3a)", "Nothing", "Smartphone", "2025-03-11", 379, "Snapdragon 7s Gen 3", "8 / 12 GB", "128GB / 256GB", "6.77-in AMOLED", 120, 3000, "5,000 mAh", "27 hrs video", 201, 50, False, "Wi-Fi 6 / BT 5.4"),
    ("Nothing Phone (2a) Plus", "Nothing", "Smartphone", "2024-08-07", 399, "MediaTek Dimensity 7350 Pro", "12 GB", "256GB", "6.7-in AMOLED", 120, 1300, "5,000 mAh", "26 hrs video", 190, 50, False, "Wi-Fi 6 / BT 5.3"),
    ("Nothing Phone (2a)", "Nothing", "Smartphone", "2024-03-12", 349, "MediaTek Dimensity 7200 Pro", "8 / 12 GB", "128GB / 256GB", "6.7-in AMOLED", 120, 1300, "5,000 mAh", "26 hrs video", 190, 45, False, "Wi-Fi 6 / BT 5.3"),
    ("Nothing Phone (2)", "Nothing", "Smartphone", "2023-07-17", 599, "Snapdragon 8+ Gen 1", "8 / 12 GB", "128GB / 256GB / 512GB", "6.7-in LTPO OLED", 120, 1600, "4,700 mAh", "23 hrs video", 201, 45, False, "Wi-Fi 6 / BT 5.3"),
    ("Sony Xperia 1 VII", "Sony", "Smartphone", "2025-06-05", 1399, "Snapdragon 8 Elite", "12 GB", "256GB / 512GB + microSD", "6.5-in LTPO OLED", 120, 1500, "5,000 mAh", "32 hrs video", 197, 30, True, "Wi-Fi 7 / BT 6.0"),
    ("Sony Xperia 1 VI", "Sony", "Smartphone", "2024-06-03", 1399, "Snapdragon 8 Gen 3", "12 GB", "256GB / 512GB + microSD", "6.5-in LTPO OLED", 120, 1300, "5,000 mAh", "36 hrs video", 192, 30, True, "Wi-Fi 7 / BT 5.4"),
    ("Sony Xperia 1 V", "Sony", "Smartphone", "2023-07-28", 1399, "Snapdragon 8 Gen 2", "12 GB", "256GB + microSD", "6.5-in 4K OLED", 120, 1000, "5,000 mAh", "24 hrs video", 187, 30, True, "Wi-Fi 6E / BT 5.3"),
    ("Sony Xperia 5 V", "Sony", "Smartphone", "2023-09-29", 999, "Snapdragon 8 Gen 2", "8 GB", "128GB + microSD", "6.1-in OLED", 120, 1000, "5,000 mAh", "28 hrs video", 182, 30, True, "Wi-Fi 6E / BT 5.3"),
    ("Sony Xperia 10 VI", "Sony", "Smartphone", "2024-06-14", 399, "Snapdragon 6 Gen 1", "8 GB", "128GB + microSD", "6.1-in OLED", 60, 800, "5,000 mAh", "30 hrs video", 164, 30, True, "Wi-Fi 5 / BT 5.2"),
    ("ASUS ROG Phone 9 Pro", "ASUS", "Smartphone", "2024-11-19", 1199, "Snapdragon 8 Elite", "16 / 24 GB", "512GB / 1TB", "6.78-in LTPO AMOLED", 185, 2500, "5,800 mAh", "31 hrs video", 227, 65, True, "Wi-Fi 7 / BT 5.4"),
    ("ASUS ROG Phone 8 Pro", "ASUS", "Smartphone", "2024-01-18", 1199, "Snapdragon 8 Gen 3", "16 / 24 GB", "512GB / 1TB", "6.78-in LTPO AMOLED", 165, 2500, "5,500 mAh", "28 hrs video", 225, 65, True, "Wi-Fi 7 / BT 5.3"),
    ("ASUS Zenfone 12 Ultra", "ASUS", "Smartphone", "2025-02-06", 1099, "Snapdragon 8 Elite", "12 / 16 GB", "256GB / 512GB", "6.78-in LTPO AMOLED", 144, 2500, "5,500 mAh", "29 hrs video", 220, 65, True, "Wi-Fi 7 / BT 5.4"),
    ("ASUS Zenfone 11 Ultra", "ASUS", "Smartphone", "2024-03-14", 899, "Snapdragon 8 Gen 3", "12 / 16 GB", "256GB / 512GB", "6.78-in LTPO AMOLED", 144, 2500, "5,500 mAh", "26 hrs video", 224, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("Honor Magic7 Pro", "Honor", "Smartphone", "2025-01-15", 1299, "Snapdragon 8 Elite", "12 / 16 GB", "512GB / 1TB", "6.8-in LTPO OLED (4320Hz PWM)", 120, 5000, "5,850 mAh", "30 hrs video", 223, 100, True, "Wi-Fi 7 / BT 5.4"),
    ("Honor Magic V3", "Honor", "Smartphone", "2024-09-05", 1999, "Snapdragon 8 Gen 3", "12 GB", "512GB", "7.92-in Foldable LTPO OLED", 120, 1800, "5,150 mAh", "25 hrs video", 226, 66, True, "Wi-Fi 7 / BT 5.3"),
    ("Oppo Find X8 Pro", "Oppo", "Smartphone", "2024-11-21", 1199, "MediaTek Dimensity 9400", "16 GB", "512GB", "6.78-in LTPO AMOLED (Si/C)", 120, 4500, "5,910 mAh", "32 hrs video", 215, 80, True, "Wi-Fi 7 / BT 5.4"),
    ("Oppo Find N5", "Oppo", "Smartphone", "2025-02-20", 1899, "Snapdragon 8 Elite", "16 GB", "512GB", "8.12-in Ultra-Thin Foldable OLED", 120, 2100, "5,600 mAh", "27 hrs video", 229, 80, True, "Wi-Fi 7 / BT 5.4"),
    ("Vivo X200 Pro", "Vivo", "Smartphone", "2024-10-14", 1199, "MediaTek Dimensity 9400", "16 GB", "512GB", "6.78-in LTPO AMOLED (Si/C)", 120, 4500, "6,000 mAh", "32 hrs video", 223, 90, True, "Wi-Fi 7 / BT 5.4"),
    ("Fairphone 5", "Fairphone", "Smartphone", "2023-09-14", 699, "Qualcomm QCM6490", "8 GB", "256GB + microSD", "6.46-in OLED", 90, 880, "4,200 mAh (removable)", "20 hrs video", 212, 30, True, "Wi-Fi 6E / BT 5.2"),
    ("HMD Skyline", "HMD", "Smartphone", "2024-07-18", 499, "Snapdragon 7s Gen 2", "8 / 12 GB", "128GB / 256GB + microSD", "6.55-in pOLED", 144, 1000, "4,600 mAh", "22 hrs video", 209, 33, True, "Wi-Fi 6E / BT 5.2"),
]

TABLETS = [
    # Apple iPads
    ("Apple iPad Pro 13-inch (M5)", "Apple", "Tablet", "2025-10-22", 1299, "Apple M5", "12 / 16 GB", "256GB / 512GB / 1TB / 2TB", "13.0-in Ultra Retina XDR Tandem OLED", 120, 1600, "38.99 Wh", "10 hrs web", 579, 45, True, "Wi-Fi 7 / BT 6.0"),
    ("Apple iPad Pro 11-inch (M5)", "Apple", "Tablet", "2025-10-22", 999, "Apple M5", "12 / 16 GB", "256GB / 512GB / 1TB / 2TB", "11.1-in Ultra Retina XDR Tandem OLED", 120, 1600, "31.29 Wh", "10 hrs web", 444, 45, True, "Wi-Fi 7 / BT 6.0"),
    ("Apple iPad Pro 13-inch (M4)", "Apple", "Tablet", "2024-05-15", 1299, "Apple M4", "8 / 16 GB", "256GB / 512GB / 1TB / 2TB", "13.0-in Ultra Retina XDR Tandem OLED", 120, 1600, "38.99 Wh", "10 hrs web", 579, 38, True, "Wi-Fi 6E / BT 5.3"),
    ("Apple iPad Pro 11-inch (M4)", "Apple", "Tablet", "2024-05-15", 999, "Apple M4", "8 / 16 GB", "256GB / 512GB / 1TB / 2TB", "11.1-in Ultra Retina XDR Tandem OLED", 120, 1600, "31.29 Wh", "10 hrs web", 444, 35, True, "Wi-Fi 6E / BT 5.3"),
    ("Apple iPad Pro 12.9-inch (M2)", "Apple", "Tablet", "2022-10-26", 1099, "Apple M2", "8 / 16 GB", "128GB / 256GB / 512GB / 1TB / 2TB", "12.9-in Liquid Retina XDR Mini-LED", 120, 1600, "40.88 Wh", "10 hrs web", 682, 35, True, "Wi-Fi 6E / BT 5.3"),
    ("Apple iPad Pro 11-inch (M2)", "Apple", "Tablet", "2022-10-26", 799, "Apple M2", "8 / 16 GB", "128GB / 256GB / 512GB / 1TB / 2TB", "11.0-in Liquid Retina IPS LCD", 120, 600, "28.65 Wh", "10 hrs web", 466, 30, True, "Wi-Fi 6E / BT 5.3"),
    ("Apple iPad Air 13-inch (M3)", "Apple", "Tablet", "2025-03-12", 799, "Apple M3", "8 GB", "128GB / 256GB / 512GB / 1TB", "12.9-in Liquid Retina IPS LCD", 60, 600, "36.59 Wh", "10 hrs web", 616, 30, True, "Wi-Fi 6E / BT 5.3"),
    ("Apple iPad Air 11-inch (M3)", "Apple", "Tablet", "2025-03-12", 599, "Apple M3", "8 GB", "128GB / 256GB / 512GB / 1TB", "10.86-in Liquid Retina IPS LCD", 60, 500, "28.93 Wh", "10 hrs web", 460, 30, True, "Wi-Fi 6E / BT 5.3"),
    ("Apple iPad Air 13-inch (M2)", "Apple", "Tablet", "2024-05-15", 799, "Apple M2", "8 GB", "128GB / 256GB / 512GB / 1TB", "12.9-in Liquid Retina IPS LCD", 60, 600, "36.59 Wh", "10 hrs web", 617, 30, True, "Wi-Fi 6E / BT 5.3"),
    ("Apple iPad Air 11-inch (M2)", "Apple", "Tablet", "2024-05-15", 599, "Apple M2", "8 GB", "128GB / 256GB / 512GB / 1TB", "10.86-in Liquid Retina IPS LCD", 60, 500, "28.93 Wh", "10 hrs web", 462, 30, True, "Wi-Fi 6E / BT 5.3"),
    ("Apple iPad (11th Gen, A16)", "Apple", "Tablet", "2025-03-12", 349, "Apple A16", "6 GB", "128GB / 256GB / 512GB", "11.0-in Liquid Retina IPS LCD", 60, 500, "28.93 Wh", "10 hrs web", 477, 20, True, "Wi-Fi 6 / BT 5.3"),
    ("Apple iPad (10th Gen)", "Apple", "Tablet", "2022-10-26", 449, "Apple A14 Bionic", "4 GB", "64GB / 256GB", "10.9-in Liquid Retina IPS LCD", 60, 500, "28.60 Wh", "10 hrs web", 477, 20, True, "Wi-Fi 6 / BT 5.2"),
    ("Apple iPad mini (A17 Pro)", "Apple", "Tablet", "2024-10-23", 499, "Apple A17 Pro", "8 GB", "128GB / 256GB / 512GB", "8.3-in Liquid Retina IPS LCD", 60, 500, "19.30 Wh", "10 hrs web", 293, 20, True, "Wi-Fi 6E / BT 5.3"),
    ("Apple iPad mini (6th Gen)", "Apple", "Tablet", "2021-09-24", 499, "Apple A15 Bionic", "4 GB", "64GB / 256GB", "8.3-in Liquid Retina IPS LCD", 60, 500, "19.30 Wh", "10 hrs web", 293, 20, True, "Wi-Fi 6 / BT 5.0"),

    # Samsung Galaxy Tabs
    ("Samsung Galaxy Tab S10 Ultra", "Samsung", "Tablet", "2024-10-03", 1199, "MediaTek Dimensity 9300+", "12 / 16 GB", "256GB / 512GB / 1TB + microSD", "14.6-in Dynamic AMOLED 2X", 120, 930, "11,200 mAh", "16 hrs video", 718, 45, True, "Wi-Fi 7 / BT 5.3"),
    ("Samsung Galaxy Tab S10+", "Samsung", "Tablet", "2024-10-03", 999, "MediaTek Dimensity 9300+", "12 GB", "256GB / 512GB + microSD", "12.4-in Dynamic AMOLED 2X", 120, 650, "10,090 mAh", "16 hrs video", 571, 45, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy Tab S10 FE+", "Samsung", "Tablet", "2025-04-10", 649, "Exynos 1580", "8 / 12 GB", "128GB / 256GB + microSD", "13.1-in IPS LCD", 90, 800, "10,090 mAh", "21 hrs video", 664, 45, True, "Wi-Fi 6 / BT 5.3"),
    ("Samsung Galaxy Tab S10 FE", "Samsung", "Tablet", "2025-04-10", 499, "Exynos 1580", "8 / 12 GB", "128GB / 256GB + microSD", "10.9-in IPS LCD", 90, 800, "8,000 mAh", "20 hrs video", 497, 45, True, "Wi-Fi 6 / BT 5.3"),
    ("Samsung Galaxy Tab S9 Ultra", "Samsung", "Tablet", "2023-08-11", 1199, "Snapdragon 8 Gen 2 for Galaxy", "12 / 16 GB", "256GB / 512GB / 1TB + microSD", "14.6-in Dynamic AMOLED 2X", 120, 930, "11,200 mAh", "16 hrs video", 732, 45, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy Tab S9+", "Samsung", "Tablet", "2023-08-11", 999, "Snapdragon 8 Gen 2 for Galaxy", "12 GB", "256GB / 512GB + microSD", "12.4-in Dynamic AMOLED 2X", 120, 650, "10,090 mAh", "16 hrs video", 581, 45, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy Tab S9", "Samsung", "Tablet", "2023-08-11", 799, "Snapdragon 8 Gen 2 for Galaxy", "8 / 12 GB", "128GB / 256GB + microSD", "11.0-in Dynamic AMOLED 2X", 120, 750, "8,400 mAh", "15 hrs video", 498, 45, True, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy Tab S9 FE", "Samsung", "Tablet", "2023-10-10", 449, "Exynos 1380", "6 / 8 GB", "128GB / 256GB + microSD", "10.9-in IPS LCD", 90, 600, "8,000 mAh", "18 hrs video", 523, 45, True, "Wi-Fi 6 / BT 5.3"),
    ("Samsung Galaxy Tab A9+", "Samsung", "Tablet", "2023-10-23", 219, "Snapdragon 695", "4 / 8 GB", "64GB / 128GB + microSD", "11.0-in TFT LCD", 90, 570, "7,040 mAh", "12 hrs video", 480, 15, False, "Wi-Fi 5 / BT 5.1"),

    # Amazon Kindles, Kobo, reMarkable, Surface, OnePlus, Pixel, Lenovo, Xiaomi
    ("Amazon Kindle Paperwhite (12th Gen)", "Amazon", "Tablet", "2024-10-16", 159, "MediaTek Dual-Core 1 GHz", "512 MB", "16GB", "7.0-in E Ink Carta 1300 (300 PPI)", 1, 94, "1,700 mAh", "12 weeks reading", 211, 9, False, "Wi-Fi 5 / BT 5.1"),
    ("Amazon Kindle Paperwhite Signature (12th Gen)", "Amazon", "Tablet", "2024-10-16", 199, "MediaTek Dual-Core 1 GHz", "512 MB", "32GB", "7.0-in E Ink Carta 1300 (Auto Light)", 1, 94, "1,700 mAh", "12 weeks reading", 214, 15, False, "Wi-Fi 5 / BT 5.1"),
    ("Amazon Kindle Colorsoft Signature Edition", "Amazon", "Tablet", "2024-10-30", 279, "MediaTek Dual-Core", "1 GB", "32GB", "7.0-in Color E Ink Kaleido Oxide", 1, 94, "2,310 mAh", "8 weeks reading", 219, 15, False, "Wi-Fi 5 / BT 5.1"),
    ("Amazon Kindle Scribe (2nd Gen)", "Amazon", "Tablet", "2024-12-04", 399, "MediaTek MT8113", "1 GB", "16GB / 32GB / 64GB", "10.2-in E Ink Carta 1200 (300 PPI)", 1, 90, "3,000 mAh", "12 weeks reading", 433, 9, False, "Wi-Fi 5 / BT 5.1"),
    ("Amazon Kindle (11th Gen, 2024)", "Amazon", "Tablet", "2024-10-16", 109, "MediaTek MT8113", "512 MB", "16GB", "6.0-in E Ink Carta (300 PPI)", 1, 94, "1,500 mAh", "6 weeks reading", 158, 9, False, "Wi-Fi 5 / BT 5.1"),
    ("Amazon Fire Max 11", "Amazon", "Tablet", "2023-06-14", 229, "MediaTek MT8188J", "4 GB", "64GB / 128GB + microSD", "11.0-in IPS LCD (2000x1200)", 60, 410, "7,500 mAh", "14 hrs mixed", 490, 15, False, "Wi-Fi 6 / BT 5.3"),
    ("Kobo Libra Colour", "Kobo", "Tablet", "2024-04-30", 219, "MediaTek MT8113T", "1 GB", "32GB", "7.0-in E Ink Kaleido 3 Color", 1, 85, "2,050 mAh", "40 days reading", 200, 10, False, "Wi-Fi 6 / BT 5.0"),
    ("Kobo Clara BW", "Kobo", "Tablet", "2024-04-30", 129, "MediaTek MT8113T", "512 MB", "16GB", "6.0-in E Ink Carta 1300", 1, 85, "1,500 mAh", "53 days reading", 174, 10, False, "Wi-Fi 5 / BT 5.0"),
    ("Kobo Clara Colour", "Kobo", "Tablet", "2024-04-30", 149, "MediaTek MT8113T", "512 MB", "16GB", "6.0-in E Ink Kaleido 3 Color", 1, 85, "1,500 mAh", "42 days reading", 174, 10, False, "Wi-Fi 5 / BT 5.0"),
    ("reMarkable Paper Pro", "reMarkable", "Tablet", "2024-09-04", 579, "NXP Quad-Core 1.8 GHz", "2 GB", "64GB", "11.8-in Canvas Color E Ink Gallery 3", 1, 60, "5,030 mAh", "14 days mixed", 525, 15, False, "Wi-Fi 5 / BT 5.0"),
    ("reMarkable 2", "reMarkable", "Tablet", "2020-10-01", 399, "NXP Dual-Core 1.2 GHz", "1 GB", "8GB", "10.3-in Monochrome E Ink Carta", 1, 0, "3,000 mAh", "14 days mixed", 403, 10, False, "Wi-Fi 5"),
    ("Microsoft Surface Pro 11 (OLED, X Elite)", "Microsoft", "Tablet", "2024-06-18", 1499, "Snapdragon X Elite X1E-80-100", "16 / 32 GB", "512GB / 1TB SSD", "13.0-in PixelSense Flow OLED", 120, 900, "53.0 Wh", "14 hrs video", 895, 65, True, "Wi-Fi 7 / BT 5.4"),
    ("Microsoft Surface Pro 11 (LCD, X Plus)", "Microsoft", "Tablet", "2024-06-18", 999, "Snapdragon X Plus X1P-64-100", "16 GB", "256GB / 512GB SSD", "13.0-in PixelSense Flow LCD", 120, 600, "48.0 Wh", "14 hrs video", 895, 65, True, "Wi-Fi 7 / BT 5.4"),
    ("Microsoft Surface Pro 11 (Intel Core Ultra)", "Microsoft", "Tablet", "2025-02-18", 1499, "Intel Core Ultra 7 266V", "16 / 32 GB", "256GB / 512GB / 1TB SSD", "13.0-in PixelSense Flow OLED", 120, 900, "53.0 Wh", "14 hrs video", 872, 65, True, "Wi-Fi 7 / BT 5.4"),
    ("OnePlus Pad 2", "OnePlus", "Tablet", "2024-07-30", 549, "Snapdragon 8 Gen 3", "12 GB", "256GB", "12.1-in 3K IPS LCD (7:5)", 144, 900, "9,510 mAh", "15 hrs video", 584, 67, False, "Wi-Fi 7 / BT 5.4"),
    ("Google Pixel Tablet", "Google", "Tablet", "2023-06-20", 399, "Google Tensor G2", "8 GB", "128GB / 256GB", "10.95-in IPS LCD", 60, 500, "27.0 Wh", "12 hrs video", 493, 18, False, "Wi-Fi 6 / BT 5.2"),
    ("Xiaomi Pad 7 Pro", "Xiaomi", "Tablet", "2025-03-02", 499, "Snapdragon 8s Gen 3", "8 / 12 GB", "256GB / 512GB", "11.2-in 3.2K IPS LCD", 144, 800, "8,850 mAh", "16 hrs video", 500, 67, False, "Wi-Fi 7 / BT 5.4"),
    ("Lenovo Legion Tab Gen 3", "Lenovo", "Tablet", "2025-01-15", 499, "Snapdragon 8 Gen 3", "12 GB", "256GB", "8.8-in 2.5K IPS LCD", 165, 900, "6,550 mAh", "12 hrs gaming", 350, 68, False, "Wi-Fi 7 / BT 5.4"),
    ("Boox Note Air4 C", "Boox", "Tablet", "2024-10-23", 499, "Qualcomm Octa-Core", "6 GB", "64GB + microSD", "10.3-in E Ink Kaleido 3 Color", 1, 80, "3,700 mAh", "10 days mixed", 420, 15, False, "Wi-Fi 5 / BT 5.1"),
    ("Boox Palma 2", "Boox", "Tablet", "2024-10-23", 279, "Qualcomm Octa-Core", "6 GB", "128GB + microSD", "6.13-in E Ink Carta 1200", 1, 80, "3,950 mAh", "14 days reading", 170, 15, False, "Wi-Fi 5 / BT 5.1"),
]

LAPTOPS = [
    # Apple MacBooks
    ("Apple MacBook Air 13-inch (M5)", "Apple", "Laptop", "2026-03-11", 999, "Apple M5 (10-Core)", "16 / 24 / 32 GB", "256GB / 512GB / 1TB / 2TB", "13.6-in Liquid Retina IPS", 60, 500, "53.8 Wh", "18 hrs video", 1240, 70, False, "Wi-Fi 7 / BT 6.0"),
    ("Apple MacBook Air 15-inch (M5)", "Apple", "Laptop", "2026-03-11", 1199, "Apple M5 (10-Core)", "16 / 24 / 32 GB", "256GB / 512GB / 1TB / 2TB", "15.3-in Liquid Retina IPS", 60, 500, "66.5 Wh", "18 hrs video", 1510, 70, False, "Wi-Fi 7 / BT 6.0"),
    ("Apple MacBook Air 13-inch (M4)", "Apple", "Laptop", "2025-03-12", 999, "Apple M4 (10-Core)", "16 / 24 / 32 GB", "256GB / 512GB / 1TB / 2TB", "13.6-in Liquid Retina IPS", 60, 500, "53.8 Wh", "18 hrs video", 1240, 70, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Air 15-inch (M4)", "Apple", "Laptop", "2025-03-12", 1199, "Apple M4 (10-Core)", "16 / 24 / 32 GB", "256GB / 512GB / 1TB / 2TB", "15.3-in Liquid Retina IPS", 60, 500, "66.5 Wh", "18 hrs video", 1510, 70, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Air 13-inch (M3)", "Apple", "Laptop", "2024-03-08", 1099, "Apple M3 (8-Core)", "8 / 16 / 24 GB", "256GB / 512GB / 1TB / 2TB", "13.6-in Liquid Retina IPS", 60, 500, "52.6 Wh", "18 hrs video", 1240, 70, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Air 15-inch (M3)", "Apple", "Laptop", "2024-03-08", 1299, "Apple M3 (8-Core)", "8 / 16 / 24 GB", "256GB / 512GB / 1TB / 2TB", "15.3-in Liquid Retina IPS", 60, 500, "66.5 Wh", "18 hrs video", 1510, 70, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Air 13-inch (M2)", "Apple", "Laptop", "2022-07-15", 1199, "Apple M2 (8-Core)", "8 / 16 / 24 GB", "256GB / 512GB / 1TB / 2TB", "13.6-in Liquid Retina IPS", 60, 500, "52.6 Wh", "18 hrs video", 1240, 67, False, "Wi-Fi 6 / BT 5.3"),
    ("Apple MacBook Pro 14-inch (M5)", "Apple", "Laptop", "2025-10-22", 1599, "Apple M5 (10-Core)", "16 / 24 / 32 GB", "512GB / 1TB / 2TB", "14.2-in Liquid Retina XDR Mini-LED", 120, 1600, "72.4 Wh", "24 hrs video", 1550, 96, False, "Wi-Fi 7 / BT 6.0"),
    ("Apple MacBook Pro 14-inch (M5 Pro)", "Apple", "Laptop", "2026-03-11", 1999, "Apple M5 Pro (14-Core)", "24 / 48 GB", "512GB / 1TB / 2TB / 4TB", "14.2-in Liquid Retina XDR Mini-LED", 120, 1600, "72.4 Wh", "22 hrs video", 1600, 96, False, "Wi-Fi 7 / BT 6.0"),
    ("Apple MacBook Pro 16-inch (M5 Max)", "Apple", "Laptop", "2026-03-11", 3499, "Apple M5 Max (16-Core)", "36 / 48 / 64 / 128 GB", "1TB / 2TB / 4TB / 8TB", "16.2-in Liquid Retina XDR Mini-LED", 120, 1600, "100.0 Wh", "24 hrs video", 2150, 140, False, "Wi-Fi 7 / BT 6.0"),
    ("Apple MacBook Pro 14-inch (M4)", "Apple", "Laptop", "2024-11-08", 1599, "Apple M4 (10-Core)", "16 / 24 / 32 GB", "512GB / 1TB / 2TB", "14.2-in Liquid Retina XDR Mini-LED", 120, 1600, "72.4 Wh", "24 hrs video", 1550, 96, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Pro 14-inch (M4 Pro)", "Apple", "Laptop", "2024-11-08", 1999, "Apple M4 Pro (14-Core)", "24 / 48 GB", "512GB / 1TB / 2TB / 4TB", "14.2-in Liquid Retina XDR Mini-LED", 120, 1600, "72.4 Wh", "22 hrs video", 1600, 96, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Pro 14-inch (M4 Max)", "Apple", "Laptop", "2024-11-08", 3199, "Apple M4 Max (16-Core)", "36 / 48 / 64 / 128 GB", "1TB / 2TB / 4TB / 8TB", "14.2-in Liquid Retina XDR Mini-LED", 120, 1600, "72.4 Wh", "18 hrs video", 1620, 96, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Pro 16-inch (M4 Pro)", "Apple", "Laptop", "2024-11-08", 2499, "Apple M4 Pro (14-Core)", "24 / 48 GB", "512GB / 1TB / 2TB / 4TB", "16.2-in Liquid Retina XDR Mini-LED", 120, 1600, "100.0 Wh", "24 hrs video", 2140, 140, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Pro 16-inch (M4 Max)", "Apple", "Laptop", "2024-11-08", 3499, "Apple M4 Max (16-Core)", "36 / 48 / 64 / 128 GB", "1TB / 2TB / 4TB / 8TB", "16.2-in Liquid Retina XDR Mini-LED", 120, 1600, "100.0 Wh", "21 hrs video", 2150, 140, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Pro 14-inch (M3 Pro)", "Apple", "Laptop", "2023-11-07", 1999, "Apple M3 Pro (12-Core)", "18 / 36 GB", "512GB / 1TB / 2TB / 4TB", "14.2-in Liquid Retina XDR Mini-LED", 120, 1600, "72.4 Wh", "18 hrs video", 1610, 96, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Pro 16-inch (M3 Max)", "Apple", "Laptop", "2023-11-07", 3499, "Apple M3 Max (16-Core)", "36 / 48 / 64 / 128 GB", "1TB / 2TB / 4TB / 8TB", "16.2-in Liquid Retina XDR Mini-LED", 120, 1600, "100.0 Wh", "22 hrs video", 2160, 140, False, "Wi-Fi 6E / BT 5.3"),

    # Lenovo ThinkPad, Yoga, Legion
    ("Lenovo ThinkPad X1 Carbon Gen 13 Aura Edition", "Lenovo", "Laptop", "2024-11-15", 1999, "Intel Core Ultra 7 258V", "32 GB", "512GB / 1TB / 2TB SSD", "14.0-in 2.8K OLED (120Hz)", 120, 400, "57.0 Wh", "18 hrs video", 986, 65, True, "Wi-Fi 7 / BT 5.4"),
    ("Lenovo ThinkPad X1 Carbon Gen 12", "Lenovo", "Laptop", "2024-03-01", 1649, "Intel Core Ultra 7 155H", "16 / 32 / 64 GB", "512GB / 1TB / 2TB SSD", "14.0-in 2.8K OLED", 120, 400, "57.0 Wh", "14 hrs video", 1090, 65, True, "Wi-Fi 7 / BT 5.3"),
    ("Lenovo ThinkPad X1 2-in-1 Gen 9", "Lenovo", "Laptop", "2024-04-01", 1799, "Intel Core Ultra 7 155U", "16 / 32 / 64 GB", "512GB / 1TB / 2TB SSD", "14.0-in 2.8K OLED Touch", 120, 400, "57.0 Wh", "14 hrs video", 1350, 65, True, "Wi-Fi 6E / BT 5.3"),
    ("Lenovo ThinkPad T14s Gen 6 (Snapdragon)", "Lenovo", "Laptop", "2024-06-18", 1699, "Snapdragon X Elite X1E-78-100", "32 / 64 GB", "512GB / 1TB SSD", "14.0-in 2.8K OLED / IPS", 60, 400, "58.0 Wh", "21 hrs video", 1240, 65, True, "Wi-Fi 7 / BT 5.3"),
    ("Lenovo ThinkPad T14 Gen 5 (AMD)", "Lenovo", "Laptop", "2024-05-15", 1199, "AMD Ryzen 7 PRO 8840U", "16 / 32 / 64 GB", "512GB / 1TB SSD", "14.0-in 2.8K OLED / WUXGA IPS", 120, 400, "52.5 Wh", "13 hrs video", 1310, 65, True, "Wi-Fi 6E / BT 5.3"),
    ("Lenovo ThinkPad P1 Gen 7", "Lenovo", "Laptop", "2024-05-20", 2499, "Intel Core Ultra 9 185H + RTX 4070", "32 / 64 GB LPCAMM2", "1TB / 2TB / 4TB SSD", "16.0-in 4K OLED Touch", 60, 400, "90.0 Wh", "12 hrs video", 1820, 170, False, "Wi-Fi 7 / BT 5.4"),
    ("Lenovo Yoga Slim 7x (Snapdragon)", "Lenovo", "Laptop", "2024-06-18", 1199, "Snapdragon X Elite X1E-78-100", "16 / 32 GB", "512GB / 1TB SSD", "14.5-in 3K PureSight OLED", 90, 1000, "70.0 Wh", "20 hrs video", 1280, 65, False, "Wi-Fi 7 / BT 5.3"),
    ("Lenovo Yoga 9i 2-in-1 Aura Edition (2025)", "Lenovo", "Laptop", "2025-03-01", 1599, "Intel Core Ultra 7 258V", "32 GB", "1TB SSD", "14.0-in 2.8K OLED Touch", 120, 1100, "75.0 Wh", "18 hrs video", 1320, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("Lenovo Legion Pro 7i Gen 10 (RTX 5090)", "Lenovo", "Laptop", "2025-04-15", 3299, "Intel Core Ultra 9 275HX + RTX 5090", "32 / 64 GB", "1TB / 2TB PCIe 5.0 SSD", "16.0-in WQXGA OLED", 240, 500, "99.9 Wh", "6 hrs mixed", 2720, 140, False, "Wi-Fi 7 / BT 5.4"),
    ("Lenovo Legion 7i Gen 9 (RTX 4070)", "Lenovo", "Laptop", "2024-04-01", 1999, "Intel Core i9-14900HX + RTX 4070", "16 / 32 GB", "1TB SSD", "16.0-in 3.2K IPS", 165, 430, "99.9 Wh", "7 hrs mixed", 2240, 140, False, "Wi-Fi 6E / BT 5.3"),

    # Dell XPS, Latitude, Precision, Alienware
    ("Dell XPS 13 (9350, Lunar Lake)", "Dell", "Laptop", "2024-09-24", 1399, "Intel Core Ultra 7 256V", "16 / 32 GB", "512GB / 1TB / 2TB SSD", "13.4-in Tandem OLED 2.8K", 60, 400, "55.0 Wh", "18 hrs video", 1180, 60, False, "Wi-Fi 7 / BT 5.4"),
    ("Dell XPS 13 (9345, Snapdragon)", "Dell", "Laptop", "2024-06-18", 1299, "Snapdragon X Elite X1E-80-100", "16 / 32 / 64 GB", "512GB / 1TB / 2TB SSD", "13.4-in Tandem OLED 2.8K", 60, 400, "55.0 Wh", "20 hrs video", 1190, 60, False, "Wi-Fi 7 / BT 5.4"),
    ("Dell XPS 14 (9440)", "Dell", "Laptop", "2024-02-20", 1699, "Intel Core Ultra 7 155H + RTX 4050", "16 / 32 / 64 GB", "512GB / 1TB / 2TB SSD", "14.5-in 3.2K OLED Touch", 120, 400, "69.5 Wh", "13 hrs video", 1740, 100, False, "Wi-Fi 6E / BT 5.3"),
    ("Dell XPS 16 (9640)", "Dell", "Laptop", "2024-02-20", 1899, "Intel Core Ultra 9 185H + RTX 4070", "16 / 32 / 64 GB", "1TB / 2TB / 4TB SSD", "16.3-in 4K+ OLED Touch", 90, 400, "99.5 Wh", "12 hrs video", 2200, 130, False, "Wi-Fi 7 / BT 5.4"),
    ("Dell Latitude 7450 Ultralight", "Dell", "Laptop", "2024-04-01", 1899, "Intel Core Ultra 7 165U", "16 / 32 GB", "512GB / 1TB SSD", "14.0-in FHD+ IPS", 60, 400, "57.0 Wh", "15 hrs video", 1050, 65, True, "Wi-Fi 7 / BT 5.4"),
    ("Dell Precision 5690", "Dell", "Laptop", "2024-04-15", 2999, "Intel Core Ultra 9 185H + RTX 5000 Ada", "32 / 64 GB", "1TB / 2TB / 4TB SSD", "16.0-in 4K OLED Touch", 60, 400, "99.5 Wh", "11 hrs video", 2030, 165, False, "Wi-Fi 7 / BT 5.4"),
    ("Dell Alienware 16 Area-51 (RTX 5080)", "Dell", "Laptop", "2025-04-20", 2999, "Intel Core Ultra 9 275HX + RTX 5080", "32 / 64 GB", "1TB / 2TB PCIe 5.0 SSD", "16.0-in QHD+ IPS", 240, 500, "96.0 Wh", "6 hrs mixed", 3400, 140, False, "Wi-Fi 7 / BT 5.4"),
    ("Dell Alienware m16 R2", "Dell", "Laptop", "2024-01-11", 1649, "Intel Core Ultra 7 155H + RTX 4070", "16 / 32 GB", "1TB / 2TB SSD", "16.0-in QHD+ IPS", 240, 300, "90.0 Wh", "7 hrs mixed", 2610, 100, False, "Wi-Fi 7 / BT 5.4"),

    # ASUS ROG, Zenbook, ProArt
    ("ASUS ROG Zephyrus G14 (2025, RTX 5070 Ti)", "ASUS", "Laptop", "2025-03-31", 2199, "AMD Ryzen AI 9 HX 370 + RTX 5070 Ti", "32 GB", "1TB / 2TB SSD", "14.0-in 3K ROG Nebula OLED", 120, 500, "73.0 Wh", "11 hrs video", 1570, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("ASUS ROG Zephyrus G14 (2024, RTX 4070)", "ASUS", "Laptop", "2024-02-15", 1999, "AMD Ryzen 9 8945HS + RTX 4070", "16 / 32 GB", "1TB SSD", "14.0-in 3K ROG Nebula OLED", 120, 500, "73.0 Wh", "10 hrs video", 1500, 100, False, "Wi-Fi 6E / BT 5.3"),
    ("ASUS ROG Zephyrus G16 (2025, RTX 5090)", "ASUS", "Laptop", "2025-03-31", 3999, "Intel Core Ultra 9 285H + RTX 5090", "32 / 64 GB", "2TB SSD", "16.0-in 2.5K ROG Nebula OLED", 240, 500, "90.0 Wh", "10 hrs video", 1950, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("ASUS ROG Zephyrus G16 (2024, AMD)", "ASUS", "Laptop", "2024-08-01", 2299, "AMD Ryzen AI 9 HX 370 + RTX 4070", "32 GB", "1TB / 2TB SSD", "16.0-in 2.5K ROG Nebula OLED", 240, 500, "90.0 Wh", "11 hrs video", 1850, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("ASUS ROG Strix Scar 18 (2025, RTX 5090)", "ASUS", "Laptop", "2025-03-31", 4499, "Intel Core Ultra 9 275HX + RTX 5090", "32 / 64 GB", "2TB RAID 0 SSD", "18.0-in 2.5K Mini-LED (2000 zones)", 240, 1200, "90.0 Wh", "5 hrs mixed", 3300, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("ASUS ROG Flow Z13 (2025, Strix Halo)", "ASUS", "Laptop", "2025-02-25", 2299, "AMD Ryzen AI Max+ 395 (Radeon 8060S)", "32 / 64 / 128 GB", "1TB SSD", "13.4-in 2.5K ROG Nebula IPS", 180, 500, "70.0 Wh", "10 hrs video", 1200, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("ASUS Zenbook S 14 (UX5406, Lunar Lake)", "ASUS", "Laptop", "2024-09-24", 1399, "Intel Core Ultra 7 258V", "16 / 32 GB", "1TB SSD", "14.0-in 3K Lumina OLED", 120, 500, "72.0 Wh", "19 hrs video", 1200, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("ASUS Zenbook S 16 (UM5606)", "ASUS", "Laptop", "2024-07-28", 1399, "AMD Ryzen AI 9 HX 370", "24 / 32 GB", "1TB / 2TB SSD", "16.0-in 3K Lumina OLED", 120, 500, "78.0 Wh", "15 hrs video", 1500, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("ASUS ProArt P16 (H7606)", "ASUS", "Laptop", "2024-07-28", 2299, "AMD Ryzen AI 9 HX 370 + RTX 4070", "32 / 64 GB", "1TB / 2TB SSD", "16.0-in 4K Lumina OLED", 60, 500, "90.0 Wh", "11 hrs video", 1850, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("ASUS Zenbook Duo (2025, UX8406CA)", "ASUS", "Laptop", "2025-02-11", 1699, "Intel Core Ultra 9 285H", "32 GB", "1TB / 2TB SSD", "Dual 14.0-in 3K OLED Touch", 120, 500, "75.0 Wh", "13 hrs video", 1650, 65, False, "Wi-Fi 7 / BT 5.4"),

    # HP, Microsoft, Framework, Razer, MSI, Acer, LG, Samsung
    ("HP OmniBook Ultra Flip 14", "HP", "Laptop", "2024-09-24", 1449, "Intel Core Ultra 7 256V", "16 / 32 GB", "1TB / 2TB SSD", "14.0-in 2.8K OLED Touch", 120, 500, "64.0 Wh", "18 hrs video", 1340, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("HP OmniBook X 14 (Snapdragon)", "HP", "Laptop", "2024-06-18", 1199, "Snapdragon X Elite X1E-78-100", "16 / 32 GB", "1TB SSD", "14.0-in 2.2K IPS Touch", 60, 300, "59.0 Wh", "22 hrs video", 1340, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("HP Spectre x360 14 (2024)", "HP", "Laptop", "2024-01-15", 1499, "Intel Core Ultra 7 155H", "16 / 32 GB", "1TB / 2TB SSD", "14.0-in 2.8K OLED Touch", 120, 500, "68.0 Wh", "13 hrs video", 1440, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("HP Omen Transcend 14 (2024)", "HP", "Laptop", "2024-03-01", 1699, "Intel Core Ultra 9 185H + RTX 4070", "16 / 32 GB", "1TB / 2TB SSD", "14.0-in 2.8K OLED", 120, 500, "71.0 Wh", "9 hrs video", 1630, 140, False, "Wi-Fi 7 / BT 5.4"),
    ("HP ZBook Studio 16 G11", "HP", "Laptop", "2024-05-01", 2799, "Intel Core Ultra 9 185H + RTX 3000 Ada", "32 / 64 GB", "1TB / 2TB SSD", "16.0-in DreamColor IPS / OLED", 120, 500, "86.0 Wh", "11 hrs video", 1730, 140, False, "Wi-Fi 7 / BT 5.4"),
    ("Microsoft Surface Laptop 7 (13.8-inch)", "Microsoft", "Laptop", "2024-06-18", 999, "Snapdragon X Plus / X Elite", "16 / 32 GB", "256GB / 512GB / 1TB SSD", "13.8-in PixelSense Flow IPS", 120, 600, "54.0 Wh", "20 hrs video", 1340, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("Microsoft Surface Laptop 7 (15-inch)", "Microsoft", "Laptop", "2024-06-18", 1299, "Snapdragon X Elite X1E-80-100", "16 / 32 / 64 GB", "256GB / 512GB / 1TB SSD", "15.0-in PixelSense Flow IPS", 120, 600, "66.0 Wh", "22 hrs video", 1660, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("Microsoft Surface Laptop Studio 2", "Microsoft", "Laptop", "2023-10-03", 1999, "Intel Core i7-13700H + RTX 4060", "16 / 32 / 64 GB", "512GB / 1TB / 2TB SSD", "14.4-in PixelSense Flow Touch", 120, 650, "58.0 Wh", "15 hrs video", 1980, 120, False, "Wi-Fi 6E / BT 5.3"),
    ("Framework Laptop 13 (Ryzen AI 300)", "Framework", "Laptop", "2025-04-15", 1099, "AMD Ryzen AI 9 HX 370", "16 / 32 / 64 / 96 GB", "Modular M.2 2280 (up to 8TB)", "13.5-in 2.8K Matte IPS (3:2)", 120, 500, "61.0 Wh", "13 hrs video", 1300, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("Framework Laptop 16 (Modular GPU)", "Framework", "Laptop", "2024-02-15", 1699, "AMD Ryzen 9 7940HS + RX 7700S", "16 / 32 / 64 GB", "Dual M.2 (2280 + 2230)", "16.0-in QHD+ Matte IPS", 165, 500, "85.0 Wh", "9 hrs video", 2400, 240, False, "Wi-Fi 6E / BT 5.2"),
    ("Razer Blade 16 (2025, RTX 5090)", "Razer", "Laptop", "2025-03-31", 4499, "AMD Ryzen AI 9 HX 370 + RTX 5090", "32 / 64 GB", "2TB / 4TB SSD", "16.0-in QHD+ OLED", 240, 500, "90.0 Wh", "9 hrs video", 2080, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("Razer Blade 14 (2024)", "Razer", "Laptop", "2024-01-23", 2199, "AMD Ryzen 9 8945HS + RTX 4070", "16 / 32 GB", "1TB SSD", "14.0-in QHD+ IPS", 240, 500, "68.1 Wh", "10 hrs video", 1840, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("Razer Blade 18 (2025, RTX 5090)", "Razer", "Laptop", "2025-04-30", 4499, "Intel Core Ultra 9 275HX + RTX 5090", "32 / 64 GB", "2TB / 4TB SSD", "18.0-in Dual-Mode 4K240 / FHD440", 240, 600, "99.0 Wh", "5 hrs mixed", 3100, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("MSI Raider 18 HX AI (RTX 5090)", "MSI", "Laptop", "2025-04-10", 4999, "Intel Core Ultra 9 285HX + RTX 5090", "64 GB", "4TB PCIe 5.0 SSD", "18.0-in 4K Mini-LED", 120, 1000, "99.9 Wh", "5 hrs mixed", 3600, 140, False, "Wi-Fi 7 / BT 5.4"),
    ("MSI Prestige 13 AI+ Evo", "MSI", "Laptop", "2024-09-24", 1399, "Intel Core Ultra 7 258V", "32 GB", "1TB SSD", "13.3-in 2.8K OLED", 60, 400, "75.0 Wh", "20 hrs video", 990, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("Acer Swift 14 AI (Lunar Lake)", "Acer", "Laptop", "2024-09-24", 1199, "Intel Core Ultra 7 258V", "16 / 32 GB", "1TB SSD", "14.0-in 2.8K OLED", 90, 400, "65.0 Wh", "18 hrs video", 1260, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("LG gram Pro 16 (2025)", "LG", "Laptop", "2025-02-15", 1799, "Intel Core Ultra 7 255H", "16 / 32 GB", "1TB / 2TB SSD", "16.0-in WQXGA+ OLED", 120, 400, "77.0 Wh", "17 hrs video", 1239, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("Samsung Galaxy Book5 Pro 360", "Samsung", "Laptop", "2024-09-24", 1699, "Intel Core Ultra 7 256V", "16 / 32 GB", "512GB / 1TB SSD", "16.0-in 3K Dynamic AMOLED 2X", 120, 500, "76.1 Wh", "25 hrs video", 1690, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("Samsung Galaxy Book4 Ultra", "Samsung", "Laptop", "2024-02-26", 2399, "Intel Core Ultra 9 185H + RTX 4070", "16 / 32 GB", "1TB SSD", "16.0-in 3K Dynamic AMOLED 2X", 120, 500, "76.0 Wh", "15 hrs video", 1860, 140, False, "Wi-Fi 6E / BT 5.3"),
]

SMARTWATCHES = [
    # Apple Watch
    ("Apple Watch Ultra 3", "Apple", "Smartwatch", "2025-09-19", 799, "Apple S11 SiP", "2 GB", "64GB", "1.98-in LTPO3 Wide-Angle OLED", 60, 3000, "599 mAh", "42 hrs normal / 72 hrs low", 61, 10, True, "Wi-Fi 4 / BT 5.3 / 5G RedCap"),
    ("Apple Watch Ultra 2", "Apple", "Smartwatch", "2023-09-22", 799, "Apple S9 SiP", "2 GB", "64GB", "1.92-in LTPO2 Retina OLED", 60, 3000, "564 mAh", "36 hrs normal / 72 hrs low", 61, 10, True, "Wi-Fi 4 / BT 5.3 / LTE"),
    ("Apple Watch Ultra (1st Gen)", "Apple", "Smartwatch", "2022-09-23", 799, "Apple S8 SiP", "1 GB", "32GB", "1.92-in LTPO Retina OLED", 60, 2000, "542 mAh", "36 hrs normal / 60 hrs low", 61, 10, True, "Wi-Fi 4 / BT 5.3 / LTE"),
    ("Apple Watch Series 11 (46mm)", "Apple", "Smartwatch", "2025-09-19", 429, "Apple S11 SiP", "2 GB", "64GB", "1.96-in LTPO3 Wide-Angle OLED", 60, 2000, "345 mAh", "24 hrs normal", 36, 10, True, "Wi-Fi 4 / BT 5.3 / 5G RedCap"),
    ("Apple Watch Series 11 (42mm)", "Apple", "Smartwatch", "2025-09-19", 399, "Apple S11 SiP", "2 GB", "64GB", "1.77-in LTPO3 Wide-Angle OLED", 60, 2000, "305 mAh", "24 hrs normal", 30, 10, True, "Wi-Fi 4 / BT 5.3 / 5G RedCap"),
    ("Apple Watch Series 10 (46mm)", "Apple", "Smartwatch", "2024-09-20", 429, "Apple S10 SiP", "2 GB", "64GB", "1.96-in LTPO3 Wide-Angle OLED", 60, 2000, "327 mAh", "18 hrs normal / 36 hrs low", 36, 10, True, "Wi-Fi 4 / BT 5.3 / LTE"),
    ("Apple Watch Series 10 (42mm)", "Apple", "Smartwatch", "2024-09-20", 399, "Apple S10 SiP", "2 GB", "64GB", "1.77-in LTPO3 Wide-Angle OLED", 60, 2000, "299 mAh", "18 hrs normal / 36 hrs low", 30, 10, True, "Wi-Fi 4 / BT 5.3 / LTE"),
    ("Apple Watch Series 9 (45mm)", "Apple", "Smartwatch", "2023-09-22", 429, "Apple S9 SiP", "2 GB", "64GB", "1.90-in LTPO2 Retina OLED", 60, 2000, "308 mAh", "18 hrs normal / 36 hrs low", 39, 10, True, "Wi-Fi 4 / BT 5.3 / LTE"),
    ("Apple Watch Series 8 (45mm)", "Apple", "Smartwatch", "2022-09-16", 429, "Apple S8 SiP", "1 GB", "32GB", "1.90-in LTPO Retina OLED", 60, 1000, "308 mAh", "18 hrs normal", 39, 10, True, "Wi-Fi 4 / BT 5.3 / LTE"),
    ("Apple Watch SE (2nd Gen)", "Apple", "Smartwatch", "2022-09-16", 249, "Apple S8 SiP", "1 GB", "32GB", "1.78-in LTPO OLED", 60, 1000, "296 mAh", "18 hrs normal", 33, 5, True, "Wi-Fi 4 / BT 5.3 / LTE"),

    # Garmin
    ("Garmin Fenix 8 AMOLED (51mm)", "Garmin", "Smartwatch", "2024-08-27", 1099, "Garmin Low-Power GNSS SoC", "N/A", "32GB", "1.4-in AMOLED Sapphire", 60, 1000, "530 mAh", "29 days smartwatch", 92, 5, False, "Wi-Fi / BT / ANT+"),
    ("Garmin Fenix 8 AMOLED (47mm)", "Garmin", "Smartwatch", "2024-08-27", 999, "Garmin Low-Power GNSS SoC", "N/A", "32GB", "1.4-in AMOLED Sapphire", 60, 1000, "420 mAh", "16 days smartwatch", 73, 5, False, "Wi-Fi / BT / ANT+"),
    ("Garmin Fenix 8 AMOLED (43mm)", "Garmin", "Smartwatch", "2024-08-27", 999, "Garmin Low-Power GNSS SoC", "N/A", "32GB", "1.3-in AMOLED Sapphire", 60, 1000, "340 mAh", "10 days smartwatch", 60, 5, False, "Wi-Fi / BT / ANT+"),
    ("Garmin Fenix 8 Solar (51mm)", "Garmin", "Smartwatch", "2024-08-27", 1199, "Garmin Low-Power GNSS SoC", "N/A", "32GB", "1.4-in Transflective MIP Solar", 30, 500, "550 mAh", "48 days w/ solar", 95, 5, False, "Wi-Fi / BT / ANT+"),
    ("Garmin Enduro 3", "Garmin", "Smartwatch", "2024-08-27", 899, "Garmin Low-Power GNSS SoC", "N/A", "32GB", "1.4-in Transflective MIP Solar", 30, 500, "560 mAh", "90 days w/ solar", 63, 5, False, "Wi-Fi / BT / ANT+"),
    ("Garmin Forerunner 970", "Garmin", "Smartwatch", "2025-05-15", 749, "Garmin Dual-Band GNSS SoC", "N/A", "32GB", "1.4-in AMOLED Sapphire", 60, 1500, "410 mAh", "15 days smartwatch", 56, 5, False, "Wi-Fi / BT / ANT+"),
    ("Garmin Forerunner 965", "Garmin", "Smartwatch", "2023-03-02", 599, "Garmin Dual-Band GNSS SoC", "N/A", "32GB", "1.4-in AMOLED", 60, 1000, "400 mAh", "23 days smartwatch", 53, 5, False, "Wi-Fi / BT / ANT+"),
    ("Garmin Forerunner 265", "Garmin", "Smartwatch", "2023-03-02", 449, "Garmin Dual-Band GNSS SoC", "N/A", "8GB", "1.3-in AMOLED", 60, 1000, "320 mAh", "13 days smartwatch", 47, 5, False, "Wi-Fi / BT / ANT+"),
    ("Garmin Forerunner 165", "Garmin", "Smartwatch", "2024-02-20", 249, "Garmin GNSS SoC", "N/A", "4GB", "1.2-in AMOLED", 60, 800, "260 mAh", "11 days smartwatch", 39, 5, False, "BT / ANT+"),
    ("Garmin Venu 3", "Garmin", "Smartwatch", "2023-08-30", 449, "Garmin Elevate Gen 5 SoC", "N/A", "8GB", "1.4-in AMOLED", 60, 1000, "350 mAh", "14 days smartwatch", 46, 5, False, "Wi-Fi / BT / ANT+"),
    ("Garmin Instinct 3 AMOLED (45mm)", "Garmin", "Smartwatch", "2025-01-10", 449, "Garmin Rugged GNSS SoC", "N/A", "4GB", "1.2-in AMOLED", 60, 1000, "380 mAh", "18 days smartwatch", 53, 5, False, "BT / ANT+"),
    ("Garmin Epix Pro (Gen 2, 47mm)", "Garmin", "Smartwatch", "2023-05-31", 899, "Garmin Elevate Gen 5 SoC", "N/A", "32GB", "1.3-in AMOLED", 60, 1000, "420 mAh", "16 days smartwatch", 70, 5, False, "Wi-Fi / BT / ANT+"),

    # Samsung, Google, OnePlus, Coros, Suunto, Oura, Whoop
    ("Samsung Galaxy Watch Ultra", "Samsung", "Smartwatch", "2024-07-24", 649, "Exynos W1000 (3nm)", "2 GB", "32GB", "1.5-in Super AMOLED Sapphire", 60, 3000, "590 mAh", "60 hrs AOD / 100 hrs save", 60, 10, True, "Wi-Fi / BT 5.3 / LTE"),
    ("Samsung Galaxy Watch8 (44mm)", "Samsung", "Smartwatch", "2025-07-25", 379, "Exynos W1000 (3nm)", "2 GB", "32GB", "1.47-in Super AMOLED Sapphire", 60, 3000, "435 mAh", "40 hrs normal", 34, 10, True, "Wi-Fi / BT 5.3 / LTE"),
    ("Samsung Galaxy Watch7 (44mm)", "Samsung", "Smartwatch", "2024-07-24", 329, "Exynos W1000 (3nm)", "2 GB", "32GB", "1.5-in Super AMOLED Sapphire", 60, 2000, "425 mAh", "40 hrs normal", 34, 10, True, "Wi-Fi / BT 5.3 / LTE"),
    ("Samsung Galaxy Watch7 (40mm)", "Samsung", "Smartwatch", "2024-07-24", 299, "Exynos W1000 (3nm)", "2 GB", "32GB", "1.3-in Super AMOLED Sapphire", 60, 2000, "300 mAh", "30 hrs normal", 29, 10, True, "Wi-Fi / BT 5.3 / LTE"),
    ("Samsung Galaxy Watch6 Classic (47mm)", "Samsung", "Smartwatch", "2023-08-11", 429, "Exynos W930", "2 GB", "16GB", "1.5-in Super AMOLED", 60, 2000, "425 mAh", "40 hrs normal", 59, 10, True, "Wi-Fi / BT 5.3 / LTE"),
    ("Google Pixel Watch 4 (45mm)", "Google", "Smartwatch", "2025-08-28", 399, "Snapdragon W5 Gen 2", "2 GB", "32GB", "1.43-in Actua 360 LTPO OLED", 60, 3000, "455 mAh", "40 hrs AOD", 37, 10, True, "Wi-Fi 6 / BT 6.0 / LTE"),
    ("Google Pixel Watch 3 (45mm)", "Google", "Smartwatch", "2024-09-10", 399, "Snapdragon W5 Gen 1", "2 GB", "32GB", "1.43-in Actua LTPO OLED", 60, 2000, "420 mAh", "24 hrs AOD / 36 hrs saver", 37, 10, True, "Wi-Fi 6 / BT 5.3 / LTE"),
    ("Google Pixel Watch 3 (41mm)", "Google", "Smartwatch", "2024-09-10", 349, "Snapdragon W5 Gen 1", "2 GB", "32GB", "1.27-in Actua LTPO OLED", 60, 2000, "307 mAh", "24 hrs AOD / 36 hrs saver", 31, 10, True, "Wi-Fi 6 / BT 5.3 / LTE"),
    ("Google Pixel Watch 2", "Google", "Smartwatch", "2023-10-12", 349, "Snapdragon W5 Gen 1", "2 GB", "32GB", "1.2-in AMOLED", 60, 1000, "306 mAh", "24 hrs AOD", 31, 5, True, "Wi-Fi 4 / BT 5.0 / LTE"),
    ("OnePlus Watch 3", "OnePlus", "Smartwatch", "2025-02-25", 329, "Snapdragon W5 + BES2800 Dual", "2 GB", "32GB", "1.5-in LTPO AMOLED Sapphire", 60, 2200, "631 mAh (Si/C)", "120 hrs smart mode", 49, 10, False, "Wi-Fi / BT 5.2"),
    ("OnePlus Watch 2", "OnePlus", "Smartwatch", "2024-03-04", 299, "Snapdragon W5 + BES2700 Dual", "2 GB", "32GB", "1.43-in AMOLED Sapphire", 60, 1000, "500 mAh", "100 hrs smart mode", 49, 7, False, "Wi-Fi / BT 5.0"),
    ("COROS Pace Pro", "COROS", "Smartwatch", "2024-10-31", 349, "Ambiq Apollo510", "N/A", "32GB", "1.3-in AMOLED", 60, 1500, "345 mAh", "20 days normal / 38 hrs GPS", 37, 5, False, "Wi-Fi / BT"),
    ("COROS Pace 3", "COROS", "Smartwatch", "2023-08-29", 229, "Ambiq Ultra-Low-Power SoC", "N/A", "4GB", "1.2-in Transflective MIP", 30, 400, "236 mAh", "15 days normal / 38 hrs GPS", 30, 5, False, "Wi-Fi / BT"),
    ("Suunto Race S", "Suunto", "Smartwatch", "2024-06-18", 349, "Suunto Dual-Band GNSS SoC", "N/A", "32GB", "1.32-in AMOLED", 60, 1000, "380 mAh", "9 days normal / 30 hrs GPS", 60, 5, False, "Wi-Fi / BT"),
    ("Oura Ring 4", "Oura", "Smartwatch", "2024-10-15", 349, "Oura Smart Sensing BLE SoC", "N/A", "Onboard Flash", "Screenless Titanium Ring", 0, 0, "22 mAh", "8 days continuous", 4, 2, False, "Bluetooth LE 5.3"),
    ("Samsung Galaxy Ring", "Samsung", "Smartwatch", "2024-07-24", 399, "Samsung Low-Power BLE SoC", "N/A", "Onboard Flash", "Screenless Titanium Ring", 0, 0, "18 to 23.5 mAh", "7 days continuous", 3, 2, False, "Bluetooth LE 5.4"),
    ("WHOOP 4.0", "WHOOP", "Smartwatch", "2021-09-08", 239, "WHOOP Biometric Sensor SoC", "N/A", "Onboard Flash", "Screenless Biometric Strap", 0, 0, "240 mAh", "5 days continuous", 26, 5, False, "Bluetooth LE 5.0"),
]

HEADPHONES = [
    # Apple & Beats
    ("Apple AirPods Pro 3", "Apple", "Headphones", "2025-09-19", 249, "Apple H3", "N/A", "N/A", "In-Ear True Wireless (ANC + HR)", 0, 0, "Case + Buds", "8 hrs ANC / 30 hrs case", 5, 10, False, "Bluetooth 5.4 / UWB2"),
    ("Apple AirPods Pro 2 (USB-C)", "Apple", "Headphones", "2023-09-22", 249, "Apple H2", "N/A", "N/A", "In-Ear True Wireless (ANC)", 0, 0, "523 mAh case", "6 hrs ANC / 30 hrs case", 5, 10, False, "Bluetooth 5.3 / UWB1"),
    ("Apple AirPods 4 (with ANC)", "Apple", "Headphones", "2024-09-20", 179, "Apple H2", "N/A", "N/A", "Open-Ear True Wireless (ANC)", 0, 0, "Case + Buds", "4 hrs ANC / 20 hrs case", 4, 10, False, "Bluetooth 5.3"),
    ("Apple AirPods 4", "Apple", "Headphones", "2024-09-20", 129, "Apple H2", "N/A", "N/A", "Open-Ear True Wireless", 0, 0, "Case + Buds", "5 hrs / 30 hrs case", 4, 10, False, "Bluetooth 5.3"),
    ("Apple AirPods Max (USB-C)", "Apple", "Headphones", "2024-09-20", 549, "Dual Apple H1", "N/A", "N/A", "Over-Ear Aluminum (ANC, Lossless USB-C)", 0, 0, "664 mAh", "20 hrs ANC", 386, 10, False, "Bluetooth 5.0 / USB-C Audio"),
    ("Beats Studio Pro", "Apple", "Headphones", "2023-07-19", 349, "Beats Custom Acoustic Platform", "N/A", "N/A", "Over-Ear Wireless (ANC, USB-C DAC)", 0, 0, "600 mAh", "24 hrs ANC / 40 hrs off", 260, 10, False, "Bluetooth 5.3 / USB-C Audio"),
    ("Beats Powerbeats Pro 2", "Apple", "Headphones", "2025-02-11", 249, "Apple H2", "N/A", "N/A", "Earhook Sport TWS (ANC + HR)", 0, 0, "Case + Buds", "8 hrs ANC / 36 hrs case", 9, 10, False, "Bluetooth 5.3"),
    ("Beats Fit Pro", "Apple", "Headphones", "2021-11-01", 199, "Apple H1", "N/A", "N/A", "Wingtip Sport TWS (ANC)", 0, 0, "Case + Buds", "6 hrs ANC / 24 hrs case", 6, 10, False, "Bluetooth 5.0"),

    # Sony, Bose, Sonos, Sennheiser, B&W, Samsung, Google, Nothing, Anker, Focal, B&O, Shokz
    ("Sony WH-1000XM6", "Sony", "Headphones", "2025-05-15", 449, "Sony QN3 HD Noise Canceling", "N/A", "N/A", "Over-Ear Foldable (12-Mic ANC)", 0, 0, "1,200 mAh", "30 hrs ANC / 40 hrs off", 254, 15, False, "Bluetooth 5.3 / LDAC / LE Audio"),
    ("Sony WH-1000XM5", "Sony", "Headphones", "2022-05-20", 399, "Sony V1 + QN1 Dual", "N/A", "N/A", "Over-Ear Wireless (8-Mic ANC)", 0, 0, "1,200 mAh", "30 hrs ANC / 40 hrs off", 250, 15, False, "Bluetooth 5.2 / LDAC"),
    ("Sony WH-1000XM4", "Sony", "Headphones", "2020-08-20", 349, "Sony QN1", "N/A", "N/A", "Over-Ear Foldable (ANC)", 0, 0, "1,100 mAh", "30 hrs ANC / 38 hrs off", 254, 10, False, "Bluetooth 5.0 / LDAC"),
    ("Sony WF-1000XM5", "Sony", "Headphones", "2023-07-24", 299, "Sony V2 + QN2e", "N/A", "N/A", "In-Ear True Wireless (ANC)", 0, 0, "500 mAh case", "8 hrs ANC / 24 hrs case", 6, 10, False, "Bluetooth 5.3 / LDAC / LE Audio"),
    ("Sony LinkBuds Fit", "Sony", "Headphones", "2024-10-02", 199, "Sony V2", "N/A", "N/A", "In-Ear Air-Fitting TWS (ANC)", 0, 0, "Case + Buds", "5.5 hrs ANC / 21 hrs case", 5, 10, False, "Bluetooth 5.3 / LDAC"),
    ("Sony ULT WEAR", "Sony", "Headphones", "2024-04-11", 199, "Sony V1", "N/A", "N/A", "Over-Ear Bass-Boost (ANC)", 0, 0, "1,000 mAh", "30 hrs ANC / 50 hrs off", 255, 10, False, "Bluetooth 5.2 / LDAC"),
    ("Bose QuietComfort Ultra Headphones", "Bose", "Headphones", "2023-10-03", 429, "Qualcomm S5 Sound Platform", "N/A", "N/A", "Over-Ear Foldable (ANC + Immersive)", 0, 0, "650 mAh", "24 hrs ANC / 18 hrs Immersive", 250, 10, False, "Bluetooth 5.3 / aptX Adaptive"),
    ("Bose QuietComfort Headphones", "Bose", "Headphones", "2023-09-21", 349, "Bose Custom ANC DSP", "N/A", "N/A", "Over-Ear Foldable (ANC)", 0, 0, "650 mAh", "24 hrs ANC", 240, 10, False, "Bluetooth 5.1"),
    ("Bose QuietComfort Ultra Earbuds", "Bose", "Headphones", "2023-10-03", 299, "Qualcomm S5 Sound Platform", "N/A", "N/A", "In-Ear True Wireless (ANC)", 0, 0, "Case + Buds", "6 hrs ANC / 24 hrs case", 6, 10, False, "Bluetooth 5.3 / aptX Adaptive"),
    ("Bose QuietComfort Earbuds (2024)", "Bose", "Headphones", "2024-09-19", 179, "Bose Custom ANC DSP", "N/A", "N/A", "In-Ear True Wireless (ANC)", 0, 0, "Case + Buds", "8.5 hrs ANC / 31.5 hrs case", 8, 10, False, "Bluetooth 5.3"),
    ("Sonos Ace", "Sonos", "Headphones", "2024-06-05", 449, "Qualcomm QCC5181", "N/A", "N/A", "Over-Ear Wireless (ANC + TV Audio Swap)", 0, 0, "1,060 mAh", "30 hrs ANC", 312, 15, False, "Bluetooth 5.4 / aptX Lossless"),
    ("Sennheiser Momentum 4 Wireless", "Sennheiser", "Headphones", "2022-08-23", 379, "Qualcomm QCC5141", "N/A", "N/A", "Over-Ear Wireless (42mm Transducer)", 0, 0, "700 mAh", "60 hrs ANC", 293, 10, False, "Bluetooth 5.2 / aptX Adaptive"),
    ("Sennheiser Momentum True Wireless 4", "Sennheiser", "Headphones", "2024-02-29", 299, "Qualcomm S5 Sound Gen 2", "N/A", "N/A", "In-Ear True Wireless (ANC)", 0, 0, "820 mAh case", "7.5 hrs ANC / 30 hrs case", 6, 10, False, "Bluetooth 5.4 / aptX Lossless"),
    ("Sennheiser Accentum Plus", "Sennheiser", "Headphones", "2024-02-20", 229, "Qualcomm QCC3056", "N/A", "N/A", "Over-Ear Wireless (ANC)", 0, 0, "800 mAh", "50 hrs ANC", 227, 10, False, "Bluetooth 5.2 / aptX Adaptive"),
    ("Bowers & Wilkins Px8", "Bowers & Wilkins", "Headphones", "2022-09-28", 699, "Qualcomm QCC5141 + Carbon Cone", "N/A", "N/A", "Over-Ear Luxury (ANC, USB-C DAC)", 0, 0, "800 mAh", "30 hrs ANC", 320, 10, False, "Bluetooth 5.2 / aptX Adaptive"),
    ("Bowers & Wilkins Px7 S2e", "Bowers & Wilkins", "Headphones", "2023-09-19", 399, "Qualcomm QCC5141 + 24-bit DSP", "N/A", "N/A", "Over-Ear Wireless (ANC)", 0, 0, "800 mAh", "30 hrs ANC", 307, 10, False, "Bluetooth 5.2 / aptX Adaptive"),
    ("Samsung Galaxy Buds3 Pro", "Samsung", "Headphones", "2024-07-24", 249, "Samsung Dual-Amp Planar + Dynamic", "N/A", "N/A", "In-Ear Stem TWS (ANC, Blade Lights)", 0, 0, "515 mAh case", "6 hrs ANC / 26 hrs case", 5, 10, False, "Bluetooth 5.4 / SSC UHQ"),
    ("Samsung Galaxy Buds3", "Samsung", "Headphones", "2024-07-24", 179, "Samsung 11mm Dynamic DSP", "N/A", "N/A", "Open-Ear Stem TWS (ANC)", 0, 0, "515 mAh case", "5 hrs ANC / 24 hrs case", 5, 10, False, "Bluetooth 5.4 / SSC UHQ"),
    ("Samsung Galaxy Buds2 Pro", "Samsung", "Headphones", "2022-08-26", 229, "Samsung Coaxial 2-Way DSP", "N/A", "N/A", "In-Ear True Wireless (ANC)", 0, 0, "515 mAh case", "5 hrs ANC / 18 hrs case", 6, 10, False, "Bluetooth 5.3 / SSC 24-bit"),
    ("Google Pixel Buds Pro 2", "Google", "Headphones", "2024-09-26", 229, "Google Tensor A1", "N/A", "N/A", "In-Ear True Wireless (Silent Seal 2.0)", 0, 0, "Case + Buds", "8 hrs ANC / 30 hrs case", 5, 10, False, "Bluetooth 5.4 / LE Audio"),
    ("Nothing Ear (2024)", "Nothing", "Headphones", "2024-04-22", 149, "BES2700 + 11mm Ceramic Driver", "N/A", "N/A", "In-Ear True Wireless (45 dB ANC)", 0, 0, "500 mAh case", "5.2 hrs ANC / 24 hrs case", 5, 10, False, "Bluetooth 5.3 / LDAC / LHDC"),
    ("Nothing Ear (a)", "Nothing", "Headphones", "2024-04-22", 99, "11mm PMI + TPU Driver", "N/A", "N/A", "In-Ear True Wireless (45 dB ANC)", 0, 0, "500 mAh case", "5.5 hrs ANC / 24.5 hrs case", 5, 10, False, "Bluetooth 5.3 / LDAC"),
    ("Anker Soundcore Space One Pro", "Anker", "Headphones", "2024-09-05", 199, "Soundcore 4-Stage ANC DSP", "N/A", "N/A", "Over-Ear Foldable (FlexiCurve)", 0, 0, "700 mAh", "40 hrs ANC / 60 hrs off", 286, 10, False, "Bluetooth 5.3 / LDAC"),
    ("Anker Soundcore Liberty 4 Pro", "Anker", "Headphones", "2024-10-03", 129, "ACAA 4.0 Dual Coaxial", "N/A", "N/A", "In-Ear TWS (Smart Screen Case)", 0, 0, "580 mAh case", "7.5 hrs ANC / 30 hrs case", 6, 10, False, "Bluetooth 5.3 / LDAC"),
    ("Shokz OpenRun Pro 2", "Shokz", "Headphones", "2024-08-28", 179, "DualPitch Bone + Air Conduction", "N/A", "N/A", "Open-Ear Sport Neckband", 0, 0, "150 mAh", "12 hrs playback", 30, 5, False, "Bluetooth 5.3"),
    ("Focal Bathys", "Focal", "Headphones", "2022-10-04", 699, "Focal 40mm Al-Mg M-Dome + USB DAC", "N/A", "N/A", "Over-Ear Audiophile (ANC, 24-bit/192kHz)", 0, 0, "1,060 mAh", "30 hrs ANC / 42 hrs USB-DAC", 350, 10, False, "Bluetooth 5.1 / aptX Adaptive"),
    ("Bang & Olufsen Beoplay H100", "Bang & Olufsen", "Headphones", "2024-09-03", 1549, "B&O 40mm Custom Titanium + EarSense", "N/A", "N/A", "Over-Ear Modular Luxury (10-Mic ANC)", 0, 0, "Replaceable Li-ion", "32 hrs ANC", 375, 10, False, "Bluetooth 5.3 / USB-C 96kHz"),
]

# Additional devices to cross 300+ cleanly across Phones, Tablets, Laptops, Smartwatches, Headphones
EXTRA_DEVICES = [
    # Smartphones (more flagship/popular models)
    ("Samsung Galaxy A54 5G", "Samsung", "Smartphone", "2023-04-06", 449, "Exynos 1380", "6 / 8 GB", "128GB / 256GB + microSD", "6.4-in Super AMOLED", 120, 1000, "5,000 mAh", "21 hrs video", 202, 25, True, "Wi-Fi 6 / BT 5.3"),
    ("Samsung Galaxy A25 5G", "Samsung", "Smartphone", "2023-12-16", 299, "Exynos 1280", "6 / 8 GB", "128GB / 256GB + microSD", "6.5-in Super AMOLED", 120, 1000, "5,000 mAh", "21 hrs video", 197, 25, False, "Wi-Fi 5 / BT 5.3"),
    ("Samsung Galaxy A16 5G", "Samsung", "Smartphone", "2024-10-25", 199, "Exynos 1330", "4 / 8 GB", "128GB / 256GB + microSD", "6.7-in Super AMOLED", 90, 800, "5,000 mAh", "22 hrs video", 200, 25, False, "Wi-Fi 5 / BT 5.3"),
    ("Google Pixel 7 Pro", "Google", "Smartphone", "2022-10-13", 899, "Google Tensor G2", "12 GB", "128GB / 256GB / 512GB", "6.7-in LTPO OLED", 120, 1500, "5,000 mAh", "24+ hrs mixed", 212, 23, True, "Wi-Fi 6E / BT 5.2"),
    ("Google Pixel 7", "Google", "Smartphone", "2022-10-13", 599, "Google Tensor G2", "8 GB", "128GB / 256GB", "6.3-in OLED", 90, 1400, "4,355 mAh", "24+ hrs mixed", 197, 20, True, "Wi-Fi 6E / BT 5.2"),
    ("Google Pixel Fold (1st Gen)", "Google", "Smartphone", "2023-06-27", 1799, "Google Tensor G2", "12 GB", "256GB / 512GB", "7.6-in Foldable OLED", 120, 1450, "4,821 mAh", "24+ hrs mixed", 283, 21, True, "Wi-Fi 6E / BT 5.2"),
    ("OnePlus Nord CE 4", "OnePlus", "Smartphone", "2024-04-04", 299, "Snapdragon 7 Gen 3", "8 GB", "128GB / 256GB + microSD", "6.7-in AMOLED", 120, 1100, "5,500 mAh", "27 hrs video", 186, 100, False, "Wi-Fi 6 / BT 5.4"),
    ("Xiaomi Redmi Note 14 Pro+ 5G", "Xiaomi", "Smartphone", "2025-01-10", 449, "Snapdragon 7s Gen 3", "8 / 12 GB", "256GB / 512GB", "6.67-in 1.5K AMOLED", 120, 3000, "5,110 mAh", "26 hrs video", 205, 120, True, "Wi-Fi 6 / BT 5.4"),
    ("Xiaomi Poco F7 Ultra", "Xiaomi", "Smartphone", "2025-03-27", 649, "Snapdragon 8 Elite", "12 / 16 GB", "256GB / 512GB", "6.67-in 2K AMOLED", 120, 3200, "5,300 mAh", "28 hrs video", 212, 120, False, "Wi-Fi 7 / BT 6.0"),
    ("Xiaomi Poco F6 Pro", "Xiaomi", "Smartphone", "2024-05-23", 499, "Snapdragon 8 Gen 2", "12 / 16 GB", "256GB / 512GB / 1TB", "6.67-in 2K AMOLED", 120, 4000, "5,000 mAh", "24 hrs video", 209, 120, False, "Wi-Fi 7 / BT 5.3"),
    ("Motorola Edge (2024)", "Motorola", "Smartphone", "2024-06-20", 549, "Snapdragon 7s Gen 2", "8 GB", "256GB", "6.6-in pOLED", 144, 1300, "5,000 mAh", "25 hrs video", 174, 68, True, "Wi-Fi 6E / BT 5.2"),
    ("Motorola Moto G Stylus 5G (2024)", "Motorola", "Smartphone", "2024-05-30", 399, "Snapdragon 6 Gen 1", "8 GB", "256GB + microSD", "6.7-in pOLED", 120, 1200, "5,000 mAh", "26 hrs video", 190, 30, True, "Wi-Fi 5 / BT 5.1"),
    ("Motorola Moto G Power 5G (2025)", "Motorola", "Smartphone", "2025-02-06", 299, "MediaTek Dimensity 6300", "8 GB", "128GB + microSD", "6.8-in IPS LCD", 120, 1000, "5,000 mAh", "28 hrs video", 208, 30, True, "Wi-Fi 5 / BT 5.3"),
    ("CMF Phone 1", "Nothing", "Smartphone", "2024-07-12", 199, "MediaTek Dimensity 7300", "6 / 8 GB", "128GB / 256GB + microSD", "6.67-in Super AMOLED", 120, 2000, "5,000 mAh", "26 hrs video", 197, 33, False, "Wi-Fi 6 / BT 5.3"),
    ("CMF Phone 2 Pro", "Nothing", "Smartphone", "2025-05-06", 279, "MediaTek Dimensity 7300 Pro", "8 GB", "128GB / 256GB + microSD", "6.77-in AMOLED", 120, 3000, "5,000 mAh", "27 hrs video", 185, 33, False, "Wi-Fi 6 / BT 5.3"),
    ("Honor Magic6 Pro", "Honor", "Smartphone", "2024-02-25", 1299, "Snapdragon 8 Gen 3", "12 GB", "512GB", "6.8-in LTPO OLED (4320Hz PWM)", 120, 5000, "5,600 mAh", "28 hrs video", 225, 80, True, "Wi-Fi 7 / BT 5.3"),
    ("Vivo X100 Pro", "Vivo", "Smartphone", "2023-11-21", 1099, "MediaTek Dimensity 9300", "16 GB", "512GB", "6.78-in LTPO AMOLED", 120, 3000, "5,400 mAh", "27 hrs video", 225, 100, True, "Wi-Fi 7 / BT 5.4"),
    ("Oppo Find X7 Ultra", "Oppo", "Smartphone", "2024-01-12", 999, "Snapdragon 8 Gen 3", "12 / 16 GB", "256GB / 512GB", "6.82-in LTPO AMOLED", 120, 4500, "5,000 mAh", "25 hrs video", 221, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("RedMagic 10 Pro", "RedMagic", "Smartphone", "2024-12-18", 649, "Snapdragon 8 Elite", "12 / 16 / 24 GB", "256GB / 512GB / 1TB", "6.85-in Full-Screen AMOLED (Si/C)", 144, 2000, "7,050 mAh", "36 hrs video", 229, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("Realme GT 7 Pro", "Realme", "Smartphone", "2024-11-18", 899, "Snapdragon 8 Elite", "12 / 16 GB", "256GB / 512GB", "6.78-in LTPO OLED (Si/C)", 120, 6500, "6,500 mAh", "34 hrs video", 223, 120, False, "Wi-Fi 7 / BT 5.4"),

    # Tablets & Handhelds
    ("Apple iPad (9th Gen)", "Apple", "Tablet", "2021-09-24", 329, "Apple A13 Bionic", "3 GB", "64GB / 256GB", "10.2-in Retina IPS LCD", 60, 500, "32.4 Wh", "10 hrs web", 487, 20, True, "Wi-Fi 5 / BT 4.2"),
    ("Apple iPad Air (5th Gen, M1)", "Apple", "Tablet", "2022-03-18", 599, "Apple M1", "8 GB", "64GB / 256GB", "10.9-in Liquid Retina IPS LCD", 60, 500, "28.6 Wh", "10 hrs web", 461, 20, True, "Wi-Fi 6 / BT 5.0"),
    ("Samsung Galaxy Tab S9 FE+", "Samsung", "Tablet", "2023-10-10", 599, "Exynos 1380", "8 / 12 GB", "128GB / 256GB + microSD", "12.4-in IPS LCD", 90, 600, "10,090 mAh", "20 hrs video", 627, 45, True, "Wi-Fi 6 / BT 5.3"),
    ("OnePlus Pad (1st Gen)", "OnePlus", "Tablet", "2023-05-08", 479, "MediaTek Dimensity 9000", "8 GB", "128GB", "11.61-in IPS LCD (7:5)", 144, 500, "9,510 mAh", "14.5 hrs video", 552, 67, False, "Wi-Fi 6 / BT 5.3"),
    ("Xiaomi Pad 6", "Xiaomi", "Tablet", "2023-07-01", 399, "Snapdragon 870", "6 / 8 GB", "128GB / 256GB", "11.0-in 2.8K IPS LCD", 144, 550, "8,840 mAh", "16 hrs video", 490, 33, False, "Wi-Fi 6 / BT 5.2"),
    ("Lenovo Tab P12", "Lenovo", "Tablet", "2023-08-01", 349, "MediaTek Dimensity 7050", "8 GB", "128GB / 256GB + microSD", "12.7-in 3K LTPS LCD", 60, 400, "10,200 mAh", "10 hrs video", 615, 30, False, "Wi-Fi 6 / BT 5.1"),
    ("Lenovo Tab Plus", "Lenovo", "Tablet", "2024-06-20", 289, "MediaTek Helio G99", "8 GB", "128GB / 256GB + microSD", "11.5-in 2K IPS LCD (8 JBL Speakers)", 90, 400, "8,600 mAh", "12 hrs video", 650, 45, False, "Wi-Fi 5 / BT 5.2"),
    ("Amazon Kindle Scribe (1st Gen)", "Amazon", "Tablet", "2022-11-30", 339, "MediaTek MT8113", "1 GB", "16GB / 32GB / 64GB", "10.2-in E Ink Carta 1200", 1, 90, "3,000 mAh", "12 weeks reading", 433, 9, False, "Wi-Fi 5 / BT 5.1"),
    ("Amazon Kindle Paperwhite (11th Gen)", "Amazon", "Tablet", "2021-10-27", 139, "MediaTek MT8113", "512 MB", "8GB / 16GB", "6.8-in E Ink Carta 1200", 1, 80, "1,700 mAh", "10 weeks reading", 205, 9, False, "Wi-Fi 5 / BT 5.0"),
    ("Kobo Elipsa 2E", "Kobo", "Tablet", "2023-04-19", 399, "2 GHz Dual-Core", "1 GB", "32GB", "10.3-in E Ink Carta 1200", 1, 75, "2,400 mAh", "Weeks of reading", 390, 10, False, "Wi-Fi 5 / BT 5.0"),
    ("Microsoft Surface Pro 9", "Microsoft", "Tablet", "2022-10-25", 999, "Intel Core i5-1235U / i7-1255U", "8 / 16 / 32 GB", "128GB / 256GB / 512GB / 1TB SSD", "13.0-in PixelSense Flow IPS", 120, 450, "47.7 Wh", "15.5 hrs typical", 879, 65, False, "Wi-Fi 6E / BT 5.1"),
    ("Valve Steam Deck OLED", "Valve", "Tablet", "2023-11-16", 549, "AMD Sephiroth 6nm APU", "16 GB LPDDR5", "512GB / 1TB NVMe + microSD", "7.4-in HDR OLED", 90, 1000, "50.0 Wh", "3 to 12 hrs gaming", 640, 45, False, "Wi-Fi 6E / BT 5.3"),
    ("ASUS ROG Ally X", "ASUS", "Tablet", "2024-07-22", 799, "AMD Ryzen Z1 Extreme", "24 GB LPDDR5X", "1TB M.2 2280 + microSD", "7.0-in FHD VRR IPS", 120, 500, "80.0 Wh", "3 to 8 hrs gaming", 678, 100, False, "Wi-Fi 6E / BT 5.2"),
    ("Lenovo Legion Go", "Lenovo", "Tablet", "2023-10-31", 699, "AMD Ryzen Z1 Extreme", "16 GB LPDDR5X", "512GB / 1TB SSD + microSD", "8.8-in QHD+ IPS", 144, 500, "49.2 Wh", "2 to 5 hrs gaming", 854, 65, False, "Wi-Fi 6E / BT 5.1"),
    ("MSI Claw 8 AI+", "MSI", "Tablet", "2025-01-15", 899, "Intel Core Ultra 7 258V", "32 GB LPDDR5X", "1TB SSD + microSD", "8.0-in FHD+ VRR IPS", 120, 500, "80.0 Wh", "4 to 9 hrs gaming", 795, 65, False, "Wi-Fi 7 / BT 5.4"),

    # Laptops (more flagship & workstation models)
    ("Apple MacBook Pro 14-inch (M3)", "Apple", "Laptop", "2023-11-07", 1599, "Apple M3 (8-Core)", "8 / 16 / 24 GB", "512GB / 1TB / 2TB", "14.2-in Liquid Retina XDR Mini-LED", 120, 1600, "70.0 Wh", "22 hrs video", 1550, 96, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Pro 16-inch (M3 Pro)", "Apple", "Laptop", "2023-11-07", 2499, "Apple M3 Pro (12-Core)", "18 / 36 GB", "512GB / 1TB / 2TB / 4TB", "16.2-in Liquid Retina XDR Mini-LED", 120, 1600, "100.0 Wh", "22 hrs video", 2140, 140, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Air 15-inch (M2)", "Apple", "Laptop", "2023-06-13", 1299, "Apple M2 (8-Core)", "8 / 16 / 24 GB", "256GB / 512GB / 1TB / 2TB", "15.3-in Liquid Retina IPS", 60, 500, "66.5 Wh", "18 hrs video", 1510, 70, False, "Wi-Fi 6 / BT 5.3"),
    ("Apple MacBook Pro 14-inch (M2 Pro)", "Apple", "Laptop", "2023-01-24", 1999, "Apple M2 Pro (12-Core)", "16 / 32 GB", "512GB / 1TB / 2TB / 4TB", "14.2-in Liquid Retina XDR Mini-LED", 120, 1600, "70.0 Wh", "18 hrs video", 1600, 96, False, "Wi-Fi 6E / BT 5.3"),
    ("Apple MacBook Pro 16-inch (M2 Max)", "Apple", "Laptop", "2023-01-24", 3499, "Apple M2 Max (12-Core)", "32 / 64 / 96 GB", "1TB / 2TB / 4TB / 8TB", "16.2-in Liquid Retina XDR Mini-LED", 120, 1600, "100.0 Wh", "22 hrs video", 2160, 140, False, "Wi-Fi 6E / BT 5.3"),
    ("Dell XPS 13 (9340, Meteor Lake)", "Dell", "Laptop", "2024-02-20", 1299, "Intel Core Ultra 7 155H", "16 / 32 / 64 GB", "512GB / 1TB / 2TB SSD", "13.4-in 3K OLED / FHD+ IPS", 120, 500, "55.0 Wh", "14 hrs video", 1190, 60, False, "Wi-Fi 7 / BT 5.4"),
    ("Dell Inspiron 14 Plus (7441, Snapdragon)", "Dell", "Laptop", "2024-06-18", 1099, "Snapdragon X Plus X1P-64-100", "16 GB", "512GB / 1TB SSD", "14.0-in QHD+ IPS", 60, 400, "54.0 Wh", "19 hrs video", 1460, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("Dell Alienware x16 R2", "Dell", "Laptop", "2024-03-01", 2099, "Intel Core Ultra 9 185H + RTX 4080", "32 GB", "1TB / 2TB SSD", "16.0-in QHD+ IPS", 240, 300, "90.0 Wh", "7 hrs mixed", 2720, 100, False, "Wi-Fi 6E / BT 5.3"),
    ("Lenovo ThinkPad X1 Carbon Gen 11", "Lenovo", "Laptop", "2023-04-01", 1599, "Intel Core i7-1365U", "16 / 32 GB", "512GB / 1TB / 2TB SSD", "14.0-in 2.8K OLED / IPS", 60, 400, "57.0 Wh", "13 hrs video", 1120, 65, True, "Wi-Fi 6E / BT 5.1"),
    ("Lenovo ThinkPad Z16 Gen 2", "Lenovo", "Laptop", "2023-09-01", 1999, "AMD Ryzen 9 PRO 7940HS + RX 6550M", "32 / 64 GB", "1TB / 2TB SSD", "16.0-in 4K OLED Touch", 60, 400, "72.0 Wh", "13 hrs video", 1810, 135, False, "Wi-Fi 6E / BT 5.1"),
    ("Lenovo Legion Slim 5 14-inch", "Lenovo", "Laptop", "2023-09-15", 1439, "AMD Ryzen 7 7840HS + RTX 4060", "16 / 32 GB", "1TB SSD", "14.5-in 2.8K OLED", 120, 400, "73.6 Wh", "9 hrs video", 1750, 140, False, "Wi-Fi 6E / BT 5.1"),
    ("Lenovo Yoga Book 9i (2024)", "Lenovo", "Laptop", "2024-04-01", 1999, "Intel Core Ultra 7 155U", "16 / 32 GB", "1TB SSD", "Dual 13.3-in 2.8K OLED Touch", 60, 400, "80.0 Wh", "10 hrs video", 1340, 65, False, "Wi-Fi 6E / BT 5.3"),
    ("HP Dragonfly G4", "HP", "Laptop", "2023-05-01", 1899, "Intel Core i7-1355U", "16 / 32 GB", "512GB / 1TB SSD", "13.5-in 3K2K OLED (3:2)", 60, 400, "68.0 Wh", "15 hrs video", 999, 65, True, "Wi-Fi 6E / BT 5.3"),
    ("HP EliteBook Ultra G1q", "HP", "Laptop", "2024-06-18", 1699, "Snapdragon X Elite X1E-78-100", "16 GB", "512GB / 1TB SSD", "14.0-in 2.2K IPS Touch", 60, 300, "59.0 Wh", "21 hrs video", 1340, 65, False, "Wi-Fi 6E / BT 5.3"),
    ("HP Envy x360 14 (2024, AMD)", "HP", "Laptop", "2024-03-15", 949, "AMD Ryzen 7 8840HS", "16 GB", "512GB / 1TB SSD", "14.0-in 2.8K OLED Touch", 120, 500, "59.0 Wh", "13 hrs video", 1390, 65, False, "Wi-Fi 6E / BT 5.3"),
    ("ASUS Zenbook 14 OLED (UX3405)", "ASUS", "Laptop", "2024-01-15", 1049, "Intel Core Ultra 7 155H", "16 / 32 GB", "1TB SSD", "14.0-in 3K Lumina OLED", 120, 600, "75.0 Wh", "15 hrs video", 1280, 65, False, "Wi-Fi 6E / BT 5.3"),
    ("ASUS Vivobook S 15 (Snapdragon)", "ASUS", "Laptop", "2024-06-18", 1299, "Snapdragon X Elite X1E-78-100", "16 / 32 GB", "1TB SSD", "15.6-in 3K Lumina OLED", 120, 600, "70.0 Wh", "18 hrs video", 1420, 90, False, "Wi-Fi 7 / BT 5.4"),
    ("ASUS ROG Strix Scar 16 (2025, RTX 5080)", "ASUS", "Laptop", "2025-03-31", 3299, "Intel Core Ultra 9 275HX + RTX 5080", "32 GB", "2TB SSD", "16.0-in 2.5K Mini-LED", 240, 1200, "90.0 Wh", "6 hrs mixed", 2650, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("Acer Predator Helios 18 AI (2025)", "Acer", "Laptop", "2025-04-15", 3999, "Intel Core Ultra 9 275HX + RTX 5090", "64 GB", "2TB PCIe 5.0 SSD", "18.0-in 4K Mini-LED", 120, 1000, "99.9 Wh", "5 hrs mixed", 3500, 100, False, "Wi-Fi 7 / BT 5.4"),
    ("LG gram 17 (2024)", "LG", "Laptop", "2024-02-15", 1699, "Intel Core Ultra 7 155H", "16 / 32 GB", "1TB / 2TB SSD", "17.0-in WQXGA IPS", 60, 350, "77.0 Wh", "17 hrs video", 1350, 65, False, "Wi-Fi 6E / BT 5.3"),
    ("Samsung Galaxy Book4 Edge 14", "Samsung", "Laptop", "2024-06-18", 1349, "Snapdragon X Elite X1E-80-100", "16 GB", "512GB / 1TB", "14.0-in 3K Dynamic AMOLED 2X", 120, 500, "55.9 Wh", "18 hrs video", 1160, 65, False, "Wi-Fi 7 / BT 5.4"),
    ("Framework Laptop 13 (Core Ultra Series 1)", "Framework", "Laptop", "2024-08-01", 1099, "Intel Core Ultra 7 155H", "16 / 32 / 64 GB", "Modular M.2 2280", "13.5-in 2.8K Matte IPS (3:2)", 120, 500, "61.0 Wh", "11 hrs video", 1300, 100, False, "Wi-Fi 6E / BT 5.3"),

    # Smartwatches & Headphones (additional popular models)
    ("Garmin Fenix 7 Pro Solar (47mm)", "Garmin", "Smartwatch", "2023-05-31", 799, "Garmin Elevate Gen 5 SoC", "N/A", "32GB", "1.3-in Transflective MIP Solar", 30, 500, "420 mAh", "22 days w/ solar", 79, 5, False, "Wi-Fi / BT / ANT+"),
    ("Garmin Vivoactive 5", "Garmin", "Smartwatch", "2023-09-20", 299, "Garmin GNSS SoC", "N/A", "4GB", "1.2-in AMOLED", 60, 800, "260 mAh", "11 days smartwatch", 36, 5, False, "Wi-Fi / BT / ANT+"),
    ("Garmin Instinct 2X Solar", "Garmin", "Smartwatch", "2023-04-11", 449, "Garmin Rugged GNSS SoC", "N/A", "64MB", "1.1-in Monochrome MIP Solar", 30, 400, "400 mAh", "40 days / Unlimited solar", 67, 5, False, "BT / ANT+"),
    ("Garmin MARQ Athlete (Gen 2)", "Garmin", "Smartwatch", "2022-10-11", 1900, "Garmin Dual-Band GNSS SoC", "N/A", "32GB", "1.2-in AMOLED Sapphire Titanium", 60, 1000, "400 mAh", "16 days smartwatch", 85, 5, False, "Wi-Fi / BT / ANT+"),
    ("Samsung Galaxy Watch6 (44mm)", "Samsung", "Smartwatch", "2023-08-11", 329, "Exynos W930", "2 GB", "16GB", "1.5-in Super AMOLED", 60, 2000, "425 mAh", "40 hrs normal", 33, 10, True, "Wi-Fi / BT 5.3 / LTE"),
    ("Samsung Galaxy Watch8 Classic (46mm)", "Samsung", "Smartwatch", "2025-07-25", 499, "Exynos W1000 (3nm)", "2 GB", "64GB", "1.34-in Super AMOLED Rotating Bezel", 60, 3000, "445 mAh", "40 hrs normal", 63, 10, True, "Wi-Fi / BT 5.3 / LTE"),
    ("Oura Ring Gen 3", "Oura", "Smartwatch", "2021-11-15", 299, "Oura Gen 3 BLE SoC", "N/A", "Onboard Flash", "Screenless Titanium Ring", 0, 0, "15 to 22 mAh", "7 days continuous", 5, 2, False, "Bluetooth LE 5.1"),
    ("Fitbit Charge 6", "Google", "Smartwatch", "2023-10-12", 159, "Fitbit Low-Power SoC", "N/A", "Onboard Flash", "1.04-in Color AMOLED", 60, 450, "150 mAh", "7 days typical", 37, 5, False, "Bluetooth LE / GPS"),
    ("Apple AirPods Max (Lightning)", "Apple", "Headphones", "2020-12-15", 549, "Dual Apple H1", "N/A", "N/A", "Over-Ear Aluminum (ANC)", 0, 0, "664 mAh", "20 hrs ANC", 385, 0, False, "Bluetooth 5.0"),
    ("Apple AirPods (3rd Gen)", "Apple", "Headphones", "2021-10-26", 169, "Apple H1", "N/A", "N/A", "Open-Ear True Wireless", 0, 0, "345 mAh case", "6 hrs / 30 hrs case", 4, 5, False, "Bluetooth 5.0"),
    ("Google Pixel Buds A-Series", "Google", "Headphones", "2021-06-17", 99, "12mm Custom Dynamic", "N/A", "N/A", "In-Ear True Wireless", 0, 0, "Case + Buds", "5 hrs / 24 hrs case", 5, 5, False, "Bluetooth 5.0"),
    ("OnePlus Buds Pro 3", "OnePlus", "Headphones", "2024-08-20", 179, "Dynaudio Dual 11mm + 6mm", "N/A", "N/A", "In-Ear TWS (50 dB ANC)", 0, 0, "566 mAh case", "6 hrs ANC / 25.5 hrs case", 5, 10, False, "Bluetooth 5.4 / LHDC 5.0"),
    ("Technics EAH-AZ100", "Technics", "Headphones", "2025-01-07", 299, "10mm Magnetic Fluid Driver", "N/A", "N/A", "In-Ear Audiophile TWS (ANC)", 0, 0, "Case + Buds", "10 hrs ANC / 28 hrs case", 6, 10, False, "Bluetooth 5.3 / LDAC / LE Audio"),
    ("Jabra Elite 10 Gen 2", "Jabra", "Headphones", "2024-06-10", 279, "10mm Driver + LE Audio Smart Case", "N/A", "N/A", "Semi-Open In-Ear TWS (ANC)", 0, 0, "Case + Buds", "6 hrs ANC / 27 hrs case", 6, 10, False, "Bluetooth 5.3 / LE Audio"),
    ("Audio-Technica ATH-M50xBT2", "Audio-Technica", "Headphones", "2021-08-31", 199, "AK4331 DAC + 45mm Driver", "N/A", "N/A", "Over-Ear Studio Wireless", 0, 0, "1,000 mAh", "50 hrs playback", 307, 10, False, "Bluetooth 5.0 / LDAC"),
    ("Dyson OnTrac", "Dyson", "Headphones", "2024-07-18", 499, "40mm Neodymium + 8-Mic ANC", "N/A", "N/A", "Over-Ear Modular Cushions (ANC)", 0, 0, "Dual-Cell Headband", "55 hrs ANC", 451, 15, False, "Bluetooth 5.0"),
    ("Nothing Headphone (1)", "Nothing", "Headphones", "2025-07-15", 299, "KEF-Tuned 40mm Dynamic", "N/A", "N/A", "Over-Ear Transparent Wireless (ANC)", 0, 0, "1,040 mAh", "35 hrs ANC / 80 hrs off", 329, 10, False, "Bluetooth 5.3 / LDAC"),
]


def main():
    os.makedirs(PUBLIC_API, exist_ok=True)
    os.makedirs(SRC_DATA, exist_ok=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    all_raw = SMARTPHONES + TABLETS + LAPTOPS + SMARTWATCHES + HEADPHONES + EXTRA_DEVICES
    devices = []
    seen = set()

    for row in all_raw:
        name, brand, cat, rel, msrp, chip, ram, sto, disp, hz, nits, bat, hrs, wt, usbc, esim, wifibt = row
        sl = slugify(name)
        if sl in seen:
            raise ValueError(f"Duplicate device slug: {sl}")
        seen.add(sl)
        bl = BRAND_LINKS.get(brand, {})
        devices.append({
            "slug": sl,
            "name": name,
            "brand": brand,
            "category": cat,
            "releaseDate": rel,
            "msrpUsd": msrp,
            "chip": chip,
            "ram": ram,
            "storage": sto,
            "display": disp,
            "refreshHz": hz,
            "peakNits": nits,
            "battery": bat,
            "ratedHours": hrs,
            "weightG": wt,
            "usbCWatt": usbc,
            "esim": esim,
            "wifiBt": wifibt,
            "companySlug": bl.get("companySlug"),
            "securitySlug": bl.get("securitySlug"),
        })

    devices.sort(key=lambda d: (d["releaseDate"], d["name"]), reverse=True)

    counts = {}
    for d in devices:
        counts[d["category"]] = counts.get(d["category"], 0) + 1

    payload = {
        "updatedAt": now,
        "count": len(devices),
        "categoryCounts": counts,
        "esimCount": sum(1 for d in devices if d["esim"]),
        "devices": devices,
    }

    for folder in (PUBLIC_API, SRC_DATA):
        with open(os.path.join(folder, "devices.json"), "w", encoding="utf-8") as fp:
            json.dump(payload, fp, indent=2, ensure_ascii=False)

    print(f"Built consumer tech devices database: {len(devices)} total devices -> {counts} ({payload['esimCount']} eSIM-capable)")


if __name__ == "__main__":
    main()
