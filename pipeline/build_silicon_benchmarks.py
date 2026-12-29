#!/usr/bin/env python3
"""
Build reproducible Top 150+ GPU and Top 150+ CPU benchmark hierarchy databases
for GadgetQuant (/gpu-hierarchy/, /cpu-hierarchy/, /bottleneck-calculator/, /psu-wattage-calculator/).

Publishes:
  - src/data/gpus.json and public/api/v1/gpus.json
  - src/data/cpus.json and public/api/v1/cpus.json

Scoring baseline:
  - GPUs: Normalized relative raster & RT index where RTX 4090 = 100.0 (RTX 5090 = 132.0).
  - CPUs: Normalized relative Single-Core, Multi-Core, and Gaming index where Ryzen 7 9800X3D Gaming = 100.0,
          Ryzen 9 9950X Multi-Core = 100.0, Core Ultra 9 285K Single-Core = 100.0.
"""
import json
import os
import re
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC_API = os.path.join(ROOT, "public", "api", "v1")
SRC_DATA = os.path.join(ROOT, "src", "data")


def slugify(name: str) -> str:
    s = name.lower().replace("+", "-plus")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


# Format: (name, vendor, form, arch, year, vram_gb, mem_type, bus_bit, bw_gbs, tdp_w, msrp_usd, s1080, s1440, s4k, rt)
RAW_GPUS = [
    # --- NVIDIA Blackwell RTX 50 Series Desktop ---
    ("NVIDIA GeForce RTX 5090", "NVIDIA", "Desktop", "Blackwell", 2025, 32, "GDDR7", 512, 1792, 575, 1999, 124, 130, 134, 140),
    ("NVIDIA GeForce RTX 5080", "NVIDIA", "Desktop", "Blackwell", 2025, 16, "GDDR7", 256, 960, 360, 999, 98, 99, 96, 102),
    ("NVIDIA GeForce RTX 5070 Ti", "NVIDIA", "Desktop", "Blackwell", 2025, 16, "GDDR7", 256, 896, 300, 749, 88, 87, 83, 89),
    ("NVIDIA GeForce RTX 5070", "NVIDIA", "Desktop", "Blackwell", 2025, 12, "GDDR7", 192, 672, 250, 549, 76, 73, 66, 74),
    ("NVIDIA GeForce RTX 5060 Ti 16GB", "NVIDIA", "Desktop", "Blackwell", 2025, 16, "GDDR7", 128, 448, 180, 429, 63, 59, 51, 58),
    ("NVIDIA GeForce RTX 5060 Ti 8GB", "NVIDIA", "Desktop", "Blackwell", 2025, 8, "GDDR7", 128, 448, 180, 379, 60, 54, 43, 50),
    ("NVIDIA GeForce RTX 5060", "NVIDIA", "Desktop", "Blackwell", 2025, 8, "GDDR7", 128, 448, 145, 299, 53, 47, 37, 44),
    ("NVIDIA GeForce RTX 5050", "NVIDIA", "Desktop", "Blackwell", 2025, 8, "GDDR6", 128, 320, 130, 249, 43, 37, 29, 34),
    ("NVIDIA RTX PRO 6000 Blackwell", "NVIDIA", "Desktop", "Blackwell", 2025, 96, "GDDR7", 512, 1792, 600, 8499, 126, 133, 139, 145),
    ("NVIDIA RTX 5090 D", "NVIDIA", "Desktop", "Blackwell", 2025, 32, "GDDR7", 512, 1792, 575, 1999, 123, 129, 133, 138),

    # --- NVIDIA Ada Lovelace RTX 40 Series Desktop ---
    ("NVIDIA GeForce RTX 4090", "NVIDIA", "Desktop", "Ada Lovelace", 2022, 24, "GDDR6X", 384, 1008, 450, 1599, 100, 100, 100, 100),
    ("NVIDIA GeForce RTX 4090 D", "NVIDIA", "Desktop", "Ada Lovelace", 2024, 24, "GDDR6X", 384, 1008, 425, 1599, 95, 95, 94, 94),
    ("NVIDIA GeForce RTX 4080 SUPER", "NVIDIA", "Desktop", "Ada Lovelace", 2024, 16, "GDDR6X", 256, 736, 320, 999, 88, 86, 82, 85),
    ("NVIDIA GeForce RTX 4080", "NVIDIA", "Desktop", "Ada Lovelace", 2022, 16, "GDDR6X", 256, 717, 320, 1199, 86, 84, 80, 83),
    ("NVIDIA GeForce RTX 4070 Ti SUPER", "NVIDIA", "Desktop", "Ada Lovelace", 2024, 16, "GDDR6X", 256, 672, 285, 799, 80, 77, 72, 76),
    ("NVIDIA GeForce RTX 4070 Ti", "NVIDIA", "Desktop", "Ada Lovelace", 2023, 12, "GDDR6X", 192, 504, 285, 799, 76, 72, 65, 70),
    ("NVIDIA GeForce RTX 4070 SUPER", "NVIDIA", "Desktop", "Ada Lovelace", 2024, 12, "GDDR6X", 192, 504, 220, 599, 72, 68, 60, 66),
    ("NVIDIA GeForce RTX 4070", "NVIDIA", "Desktop", "Ada Lovelace", 2023, 12, "GDDR6X", 192, 504, 200, 599, 64, 60, 52, 58),
    ("NVIDIA GeForce RTX 4060 Ti 16GB", "NVIDIA", "Desktop", "Ada Lovelace", 2023, 16, "GDDR6", 128, 288, 165, 499, 54, 49, 41, 47),
    ("NVIDIA GeForce RTX 4060 Ti 8GB", "NVIDIA", "Desktop", "Ada Lovelace", 2023, 8, "GDDR6", 128, 288, 160, 399, 52, 46, 36, 42),
    ("NVIDIA GeForce RTX 4060", "NVIDIA", "Desktop", "Ada Lovelace", 2023, 8, "GDDR6", 128, 272, 115, 299, 44, 38, 29, 36),
    ("NVIDIA RTX 6000 Ada", "NVIDIA", "Desktop", "Ada Lovelace", 2023, 48, "GDDR6", 384, 960, 300, 6800, 96, 97, 97, 98),
    ("NVIDIA RTX 5000 Ada", "NVIDIA", "Desktop", "Ada Lovelace", 2023, 32, "GDDR6", 256, 576, 250, 4000, 82, 81, 78, 81),
    ("NVIDIA RTX 4500 Ada", "NVIDIA", "Desktop", "Ada Lovelace", 2023, 24, "GDDR6", 192, 432, 210, 2250, 69, 66, 60, 64),
    ("NVIDIA RTX 4000 Ada", "NVIDIA", "Desktop", "Ada Lovelace", 2023, 20, "GDDR6", 160, 360, 130, 1250, 58, 54, 48, 52),
    ("NVIDIA RTX 2000 Ada", "NVIDIA", "Desktop", "Ada Lovelace", 2024, 16, "GDDR6", 128, 224, 70, 625, 39, 34, 27, 32),

    # --- NVIDIA Ampere RTX 30 Series Desktop ---
    ("NVIDIA GeForce RTX 3090 Ti", "NVIDIA", "Desktop", "Ampere", 2022, 24, "GDDR6X", 384, 1008, 450, 1999, 77, 74, 70, 67),
    ("NVIDIA GeForce RTX 3090", "NVIDIA", "Desktop", "Ampere", 2020, 24, "GDDR6X", 384, 936, 350, 1499, 72, 69, 65, 62),
    ("NVIDIA GeForce RTX 3080 Ti", "NVIDIA", "Desktop", "Ampere", 2021, 12, "GDDR6X", 384, 912, 350, 1199, 71, 68, 63, 60),
    ("NVIDIA GeForce RTX 3080 12GB", "NVIDIA", "Desktop", "Ampere", 2022, 12, "GDDR6X", 384, 912, 350, 799, 67, 64, 59, 56),
    ("NVIDIA GeForce RTX 3080 10GB", "NVIDIA", "Desktop", "Ampere", 2020, 10, "GDDR6X", 320, 760, 320, 699, 65, 61, 56, 54),
    ("NVIDIA GeForce RTX 3070 Ti", "NVIDIA", "Desktop", "Ampere", 2021, 8, "GDDR6X", 256, 608, 290, 599, 57, 52, 44, 44),
    ("NVIDIA GeForce RTX 3070", "NVIDIA", "Desktop", "Ampere", 2020, 8, "GDDR6", 256, 448, 220, 499, 54, 49, 41, 41),
    ("NVIDIA GeForce RTX 3060 Ti", "NVIDIA", "Desktop", "Ampere", 2020, 8, "GDDR6", 256, 448, 200, 399, 48, 43, 35, 36),
    ("NVIDIA GeForce RTX 3060 12GB", "NVIDIA", "Desktop", "Ampere", 2021, 12, "GDDR6", 192, 360, 170, 329, 39, 34, 27, 29),
    ("NVIDIA GeForce RTX 3060 8GB", "NVIDIA", "Desktop", "Ampere", 2022, 8, "GDDR6", 128, 240, 170, 299, 33, 28, 22, 24),
    ("NVIDIA GeForce RTX 3050 8GB", "NVIDIA", "Desktop", "Ampere", 2022, 8, "GDDR6", 128, 224, 130, 249, 28, 23, 17, 19),
    ("NVIDIA GeForce RTX 3050 6GB", "NVIDIA", "Desktop", "Ampere", 2024, 6, "GDDR6", 96, 168, 70, 179, 22, 18, 13, 14),
    ("NVIDIA RTX A6000", "NVIDIA", "Desktop", "Ampere", 2020, 48, "GDDR6", 384, 768, 300, 4650, 70, 68, 65, 61),
    ("NVIDIA RTX A5000", "NVIDIA", "Desktop", "Ampere", 2021, 24, "GDDR6", 384, 768, 230, 2250, 61, 58, 53, 51),
    ("NVIDIA RTX A4000", "NVIDIA", "Desktop", "Ampere", 2021, 16, "GDDR6", 256, 448, 140, 1000, 49, 45, 39, 39),

    # --- NVIDIA Turing & Pascal Desktop Classics ---
    ("NVIDIA GeForce RTX 2080 Ti", "NVIDIA", "Desktop", "Turing", 2018, 11, "GDDR6", 352, 616, 250, 999, 54, 50, 43, 39),
    ("NVIDIA GeForce RTX 2080 SUPER", "NVIDIA", "Desktop", "Turing", 2019, 8, "GDDR6", 256, 496, 250, 699, 47, 43, 35, 33),
    ("NVIDIA GeForce RTX 2080", "NVIDIA", "Desktop", "Turing", 2018, 8, "GDDR6", 256, 448, 215, 699, 44, 40, 32, 30),
    ("NVIDIA GeForce RTX 2070 SUPER", "NVIDIA", "Desktop", "Turing", 2019, 8, "GDDR6", 256, 448, 215, 499, 42, 38, 30, 28),
    ("NVIDIA GeForce RTX 2070", "NVIDIA", "Desktop", "Turing", 2018, 8, "GDDR6", 256, 448, 175, 499, 37, 33, 26, 24),
    ("NVIDIA GeForce RTX 2060 SUPER", "NVIDIA", "Desktop", "Turing", 2019, 8, "GDDR6", 256, 448, 175, 399, 36, 32, 25, 23),
    ("NVIDIA GeForce RTX 2060 6GB", "NVIDIA", "Desktop", "Turing", 2019, 6, "GDDR6", 192, 336, 160, 349, 31, 26, 19, 19),
    ("NVIDIA GeForce GTX 1660 Ti", "NVIDIA", "Desktop", "Turing", 2019, 6, "GDDR6", 192, 288, 120, 279, 27, 22, 16, 8),
    ("NVIDIA GeForce GTX 1660 SUPER", "NVIDIA", "Desktop", "Turing", 2019, 6, "GDDR6", 192, 336, 125, 229, 27, 22, 16, 8),
    ("NVIDIA GeForce GTX 1650", "NVIDIA", "Desktop", "Turing", 2019, 4, "GDDR5", 128, 128, 75, 149, 16, 12, 8, 4),
    ("NVIDIA GeForce GTX 1080 Ti", "NVIDIA", "Desktop", "Pascal", 2017, 11, "GDDR5X", 352, 484, 250, 699, 40, 36, 29, 10),
    ("NVIDIA GeForce GTX 1080", "NVIDIA", "Desktop", "Pascal", 2016, 8, "GDDR5X", 256, 320, 180, 599, 31, 27, 21, 8),
    ("NVIDIA GeForce GTX 1070", "NVIDIA", "Desktop", "Pascal", 2016, 8, "GDDR5", 256, 256, 150, 379, 25, 21, 16, 6),
    ("NVIDIA GeForce GTX 1060 6GB", "NVIDIA", "Desktop", "Pascal", 2016, 6, "GDDR5", 192, 192, 120, 249, 18, 14, 10, 4),

    # --- NVIDIA Laptop GPUs (RTX 50 / 40 / 30 Series) ---
    ("NVIDIA GeForce RTX 5090 Laptop", "NVIDIA", "Laptop", "Blackwell", 2025, 24, "GDDR7", 256, 896, 175, 0, 86, 85, 80, 86),
    ("NVIDIA GeForce RTX 5080 Laptop", "NVIDIA", "Laptop", "Blackwell", 2025, 16, "GDDR7", 256, 896, 175, 0, 76, 74, 68, 74),
    ("NVIDIA GeForce RTX 5070 Ti Laptop", "NVIDIA", "Laptop", "Blackwell", 2025, 12, "GDDR7", 192, 672, 140, 0, 64, 61, 54, 60),
    ("NVIDIA GeForce RTX 5070 Laptop", "NVIDIA", "Laptop", "Blackwell", 2025, 8, "GDDR7", 128, 384, 115, 0, 54, 48, 39, 46),
    ("NVIDIA GeForce RTX 5060 Laptop", "NVIDIA", "Laptop", "Blackwell", 2025, 8, "GDDR7", 128, 384, 115, 0, 46, 41, 32, 39),
    ("NVIDIA GeForce RTX 5050 Laptop", "NVIDIA", "Laptop", "Blackwell", 2025, 8, "GDDR7", 128, 384, 100, 0, 38, 33, 25, 31),
    ("NVIDIA GeForce RTX 4090 Laptop", "NVIDIA", "Laptop", "Ada Lovelace", 2023, 16, "GDDR6", 256, 576, 175, 0, 75, 72, 65, 69),
    ("NVIDIA GeForce RTX 4080 Laptop", "NVIDIA", "Laptop", "Ada Lovelace", 2023, 12, "GDDR6", 192, 432, 175, 0, 65, 61, 54, 58),
    ("NVIDIA GeForce RTX 4070 Laptop", "NVIDIA", "Laptop", "Ada Lovelace", 2023, 8, "GDDR6", 128, 256, 140, 0, 48, 42, 33, 39),
    ("NVIDIA GeForce RTX 4060 Laptop", "NVIDIA", "Laptop", "Ada Lovelace", 2023, 8, "GDDR6", 128, 256, 115, 0, 42, 36, 28, 33),
    ("NVIDIA GeForce RTX 4050 Laptop", "NVIDIA", "Laptop", "Ada Lovelace", 2023, 6, "GDDR6", 96, 192, 100, 0, 32, 26, 19, 24),
    ("NVIDIA GeForce RTX 3080 Ti Laptop", "NVIDIA", "Laptop", "Ampere", 2022, 16, "GDDR6", 256, 512, 175, 0, 54, 50, 42, 42),
    ("NVIDIA GeForce RTX 3080 Laptop", "NVIDIA", "Laptop", "Ampere", 2021, 16, "GDDR6", 256, 448, 165, 0, 48, 44, 37, 37),
    ("NVIDIA GeForce RTX 3070 Ti Laptop", "NVIDIA", "Laptop", "Ampere", 2022, 8, "GDDR6", 256, 448, 150, 0, 45, 40, 32, 33),
    ("NVIDIA GeForce RTX 3070 Laptop", "NVIDIA", "Laptop", "Ampere", 2021, 8, "GDDR6", 256, 448, 140, 0, 42, 37, 29, 30),
    ("NVIDIA GeForce RTX 3060 Laptop", "NVIDIA", "Laptop", "Ampere", 2021, 6, "GDDR6", 192, 336, 130, 0, 34, 29, 21, 23),
    ("NVIDIA GeForce RTX 3050 Laptop", "NVIDIA", "Laptop", "Ampere", 2021, 4, "GDDR6", 128, 192, 75, 0, 20, 15, 10, 12),

    # --- AMD RDNA 4 RX 9000 Series Desktop ---
    ("AMD Radeon RX 9070 XT", "AMD", "Desktop", "RDNA 4", 2025, 16, "GDDR6", 256, 640, 304, 599, 86, 85, 80, 77),
    ("AMD Radeon RX 9070", "AMD", "Desktop", "RDNA 4", 2025, 16, "GDDR6", 256, 640, 220, 549, 77, 75, 69, 67),
    ("AMD Radeon RX 9060 XT 16GB", "AMD", "Desktop", "RDNA 4", 2025, 16, "GDDR6", 128, 320, 160, 349, 60, 56, 48, 49),
    ("AMD Radeon RX 9060 XT 8GB", "AMD", "Desktop", "RDNA 4", 2025, 8, "GDDR6", 128, 320, 150, 299, 56, 50, 40, 43),
    ("AMD Radeon RX 9060", "AMD", "Desktop", "RDNA 4", 2025, 8, "GDDR6", 128, 288, 130, 249, 48, 42, 33, 36),

    # --- AMD RDNA 3 RX 7000 Series Desktop ---
    ("AMD Radeon RX 7900 XTX", "AMD", "Desktop", "RDNA 3", 2022, 24, "GDDR6", 384, 960, 355, 999, 89, 88, 84, 65),
    ("AMD Radeon RX 7900 XT", "AMD", "Desktop", "RDNA 3", 2022, 20, "GDDR6", 320, 800, 315, 899, 80, 78, 73, 56),
    ("AMD Radeon RX 7900 GRE", "AMD", "Desktop", "RDNA 3", 2024, 16, "GDDR6", 256, 576, 260, 549, 72, 69, 62, 48),
    ("AMD Radeon RX 7800 XT", "AMD", "Desktop", "RDNA 3", 2023, 16, "GDDR6", 256, 624, 263, 499, 67, 63, 56, 43),
    ("AMD Radeon RX 7700 XT", "AMD", "Desktop", "RDNA 3", 2023, 12, "GDDR6", 192, 432, 245, 449, 59, 54, 46, 36),
    ("AMD Radeon RX 7600 XT", "AMD", "Desktop", "RDNA 3", 2024, 16, "GDDR6", 128, 288, 190, 329, 44, 38, 30, 25),
    ("AMD Radeon RX 7600", "AMD", "Desktop", "RDNA 3", 2023, 8, "GDDR6", 128, 288, 165, 269, 42, 36, 27, 23),
    ("AMD Radeon PRO W7900", "AMD", "Desktop", "RDNA 3", 2023, 48, "GDDR6", 384, 864, 295, 3999, 84, 83, 80, 61),
    ("AMD Radeon PRO W7800", "AMD", "Desktop", "RDNA 3", 2023, 32, "GDDR6", 256, 576, 260, 2499, 72, 70, 65, 49),

    # --- AMD RDNA 2 RX 6000 & RDNA 1 RX 5000 Desktop ---
    ("AMD Radeon RX 6950 XT", "AMD", "Desktop", "RDNA 2", 2022, 16, "GDDR6", 256, 576, 335, 1099, 74, 71, 65, 45),
    ("AMD Radeon RX 6900 XT", "AMD", "Desktop", "RDNA 2", 2020, 16, "GDDR6", 256, 512, 300, 999, 69, 66, 60, 41),
    ("AMD Radeon RX 6800 XT", "AMD", "Desktop", "RDNA 2", 2020, 16, "GDDR6", 256, 512, 300, 649, 66, 62, 56, 38),
    ("AMD Radeon RX 6800", "AMD", "Desktop", "RDNA 2", 2020, 16, "GDDR6", 256, 512, 250, 579, 59, 55, 48, 33),
    ("AMD Radeon RX 6750 XT", "AMD", "Desktop", "RDNA 2", 2022, 12, "GDDR6", 192, 432, 250, 549, 53, 48, 40, 29),
    ("AMD Radeon RX 6700 XT", "AMD", "Desktop", "RDNA 2", 2021, 12, "GDDR6", 192, 384, 230, 479, 50, 45, 37, 27),
    ("AMD Radeon RX 6700 10GB", "AMD", "Desktop", "RDNA 2", 2022, 10, "GDDR6", 160, 320, 175, 369, 44, 39, 31, 22),
    ("AMD Radeon RX 6650 XT", "AMD", "Desktop", "RDNA 2", 2022, 8, "GDDR6", 128, 280, 180, 399, 41, 35, 26, 20),
    ("AMD Radeon RX 6600 XT", "AMD", "Desktop", "RDNA 2", 2021, 8, "GDDR6", 128, 256, 160, 379, 39, 33, 25, 18),
    ("AMD Radeon RX 6600", "AMD", "Desktop", "RDNA 2", 2021, 8, "GDDR6", 128, 224, 132, 329, 34, 28, 21, 15),
    ("AMD Radeon RX 6500 XT", "AMD", "Desktop", "RDNA 2", 2022, 4, "GDDR6", 64, 144, 107, 199, 19, 14, 9, 6),
    ("AMD Radeon RX 5700 XT", "AMD", "Desktop", "RDNA 1", 2019, 8, "GDDR6", 256, 448, 225, 399, 36, 31, 24, 8),
    ("AMD Radeon RX 5700", "AMD", "Desktop", "RDNA 1", 2019, 8, "GDDR6", 256, 448, 180, 349, 32, 27, 21, 7),
    ("AMD Radeon RX 5600 XT", "AMD", "Desktop", "RDNA 1", 2020, 6, "GDDR6", 192, 336, 150, 279, 28, 23, 17, 6),
    ("AMD Radeon RX 580 8GB", "AMD", "Desktop", "Polaris", 2017, 8, "GDDR5", 256, 256, 185, 229, 18, 14, 10, 3),

    # --- AMD Laptop & Integrated RDNA 3.5 / 3 / 2 GPUs ---
    ("AMD Radeon RX 7900M", "AMD", "Laptop", "RDNA 3", 2023, 16, "GDDR6", 256, 576, 180, 0, 64, 60, 52, 41),
    ("AMD Radeon RX 7700S", "AMD", "Laptop", "RDNA 3", 2023, 8, "GDDR6", 128, 288, 100, 0, 39, 33, 25, 20),
    ("AMD Radeon RX 7600M XT", "AMD", "Laptop", "RDNA 3", 2023, 8, "GDDR6", 128, 288, 120, 0, 41, 35, 26, 21),
    ("AMD Radeon RX 7600S", "AMD", "Laptop", "RDNA 3", 2023, 8, "GDDR6", 128, 256, 75, 0, 33, 27, 20, 16),
    ("AMD Radeon RX 6850M XT", "AMD", "Laptop", "RDNA 2", 2022, 12, "GDDR6", 192, 432, 165, 0, 50, 45, 37, 26),
    ("AMD Radeon RX 6800M", "AMD", "Laptop", "RDNA 2", 2021, 12, "GDDR6", 192, 384, 145, 0, 46, 41, 33, 23),
    ("AMD Radeon RX 6700S", "AMD", "Laptop", "RDNA 2", 2022, 8, "GDDR6", 128, 224, 80, 0, 34, 28, 21, 15),
    ("AMD Radeon 8060S (Strix Halo 40CU)", "AMD", "Laptop", "RDNA 3.5", 2025, 32, "LPDDR5X", 256, 256, 120, 0, 45, 40, 32, 28),
    ("AMD Radeon 8050S (Strix Halo 32CU)", "AMD", "Laptop", "RDNA 3.5", 2025, 24, "LPDDR5X", 256, 256, 95, 0, 37, 32, 25, 22),
    ("AMD Radeon 890M (iGPU 16CU)", "AMD", "Laptop", "RDNA 3.5", 2024, 8, "LPDDR5X", 128, 120, 45, 0, 19, 14, 9, 8),
    ("AMD Radeon 880M (iGPU 12CU)", "AMD", "Laptop", "RDNA 3.5", 2024, 8, "LPDDR5X", 128, 120, 35, 0, 15, 11, 7, 6),
    ("AMD Radeon 780M (iGPU 12CU)", "AMD", "Laptop", "RDNA 3", 2023, 8, "LPDDR5X", 128, 120, 35, 0, 14, 10, 6, 5),
    ("AMD Radeon 680M (iGPU 12CU)", "AMD", "Laptop", "RDNA 2", 2022, 4, "LPDDR5", 128, 102, 28, 0, 11, 8, 5, 3),

    # --- Intel Arc Battlemage & Alchemist Desktop & Laptop ---
    ("Intel Arc B580", "Intel", "Desktop", "Battlemage", 2024, 12, "GDDR6", 192, 456, 190, 249, 49, 45, 36, 36),
    ("Intel Arc B570", "Intel", "Desktop", "Battlemage", 2025, 10, "GDDR6", 160, 380, 150, 219, 43, 38, 30, 30),
    ("Intel Arc A770 16GB", "Intel", "Desktop", "Alchemist", 2022, 16, "GDDR6", 256, 560, 225, 349, 42, 37, 29, 28),
    ("Intel Arc A770 8GB", "Intel", "Desktop", "Alchemist", 2022, 8, "GDDR6", 256, 512, 225, 329, 40, 35, 27, 26),
    ("Intel Arc A750", "Intel", "Desktop", "Alchemist", 2022, 8, "GDDR6", 256, 512, 225, 289, 38, 33, 25, 25),
    ("Intel Arc A580", "Intel", "Desktop", "Alchemist", 2023, 8, "GDDR6", 256, 512, 185, 179, 33, 28, 21, 20),
    ("Intel Arc A380", "Intel", "Desktop", "Alchemist", 2022, 6, "GDDR6", 96, 186, 75, 139, 16, 12, 8, 8),
    ("Intel Arc A310", "Intel", "Desktop", "Alchemist", 2022, 4, "GDDR6", 64, 124, 75, 99, 11, 8, 5, 5),
    ("Intel Arc Pro B60", "Intel", "Desktop", "Battlemage", 2025, 24, "GDDR6", 192, 456, 200, 500, 48, 44, 37, 36),
    ("Intel Arc Pro A60", "Intel", "Desktop", "Alchemist", 2023, 12, "GDDR6", 192, 384, 130, 175, 28, 24, 18, 17),
    ("Intel Arc A770M", "Intel", "Laptop", "Alchemist", 2022, 16, "GDDR6", 256, 512, 150, 0, 36, 31, 24, 22),
    ("Intel Arc A730M", "Intel", "Laptop", "Alchemist", 2022, 12, "GDDR6", 192, 336, 120, 0, 30, 25, 19, 17),
    ("Intel Arc A550M", "Intel", "Laptop", "Alchemist", 2022, 8, "GDDR6", 128, 224, 80, 0, 23, 18, 13, 12),
    ("Intel Arc 140V (Lunar Lake iGPU)", "Intel", "Laptop", "Xe2", 2024, 16, "LPDDR5X", 128, 136, 30, 0, 19, 14, 9, 10),
    ("Intel Arc 140T (Arrow Lake-H iGPU)", "Intel", "Laptop", "Xe-LPG+", 2025, 16, "LPDDR5X", 128, 134, 45, 0, 20, 15, 10, 10),
    ("Intel Arc 130V (Lunar Lake iGPU)", "Intel", "Laptop", "Xe2", 2024, 16, "LPDDR5X", 128, 136, 28, 0, 16, 12, 8, 8),
    ("Intel Arc 8-Core (Meteor Lake iGPU)", "Intel", "Laptop", "Xe-LPG", 2023, 16, "LPDDR5X", 128, 120, 35, 0, 14, 10, 6, 6),

    # --- Apple Silicon GPUs (M5 / M4 / M3 / M2 / M1) ---
    ("Apple M4 Max GPU (40-Core)", "Apple", "Laptop", "Apple M4", 2024, 64, "LPDDR5X", 512, 546, 70, 0, 63, 60, 54, 52),
    ("Apple M4 Max GPU (32-Core)", "Apple", "Laptop", "Apple M4", 2024, 36, "LPDDR5X", 384, 410, 60, 0, 52, 49, 44, 42),
    ("Apple M4 Pro GPU (20-Core)", "Apple", "Laptop", "Apple M4", 2024, 24, "LPDDR5X", 256, 273, 45, 0, 36, 33, 28, 28),
    ("Apple M4 Pro GPU (16-Core)", "Apple", "Laptop", "Apple M4", 2024, 24, "LPDDR5X", 256, 273, 40, 0, 30, 27, 22, 22),
    ("Apple M4 GPU (10-Core)", "Apple", "Laptop", "Apple M4", 2024, 16, "LPDDR5X", 128, 120, 22, 0, 19, 15, 11, 12),
    ("Apple M5 GPU (10-Core)", "Apple", "Laptop", "Apple M5", 2025, 16, "LPDDR5X", 128, 153, 22, 0, 25, 20, 15, 17),
    ("Apple M5 Pro GPU (20-Core)", "Apple", "Laptop", "Apple M5", 2026, 24, "LPDDR5X", 256, 307, 45, 0, 44, 41, 35, 36),
    ("Apple M5 Max GPU (40-Core)", "Apple", "Laptop", "Apple M5", 2026, 64, "LPDDR5X", 512, 614, 72, 0, 76, 73, 67, 68),
    ("Apple M3 Ultra GPU (80-Core)", "Apple", "Desktop", "Apple M3", 2025, 96, "LPDDR5", 1024, 800, 140, 0, 82, 81, 77, 74),
    ("Apple M3 Ultra GPU (60-Core)", "Apple", "Desktop", "Apple M3", 2025, 96, "LPDDR5", 1024, 800, 120, 0, 68, 66, 62, 59),
    ("Apple M3 Max GPU (40-Core)", "Apple", "Laptop", "Apple M3", 2023, 48, "LPDDR5", 512, 400, 65, 0, 54, 51, 45, 43),
    ("Apple M3 Max GPU (30-Core)", "Apple", "Laptop", "Apple M3", 2023, 36, "LPDDR5", 384, 300, 55, 0, 43, 40, 34, 33),
    ("Apple M3 Pro GPU (18-Core)", "Apple", "Laptop", "Apple M3", 2023, 18, "LPDDR5", 192, 150, 35, 0, 27, 24, 19, 19),
    ("Apple M3 Pro GPU (14-Core)", "Apple", "Laptop", "Apple M3", 2023, 18, "LPDDR5", 192, 150, 30, 0, 22, 19, 15, 15),
    ("Apple M3 GPU (10-Core)", "Apple", "Laptop", "Apple M3", 2023, 16, "LPDDR5", 128, 100, 20, 0, 16, 13, 9, 10),
    ("Apple M2 Ultra GPU (76-Core)", "Apple", "Desktop", "Apple M2", 2023, 64, "LPDDR5", 1024, 800, 130, 0, 66, 64, 59, 32),
    ("Apple M2 Ultra GPU (60-Core)", "Apple", "Desktop", "Apple M2", 2023, 64, "LPDDR5", 1024, 800, 115, 0, 56, 54, 49, 27),
    ("Apple M2 Max GPU (38-Core)", "Apple", "Laptop", "Apple M2", 2023, 32, "LPDDR5", 512, 400, 60, 0, 44, 41, 35, 20),
    ("Apple M2 Max GPU (30-Core)", "Apple", "Laptop", "Apple M2", 2023, 32, "LPDDR5", 512, 400, 55, 0, 37, 34, 29, 17),
    ("Apple M2 Pro GPU (19-Core)", "Apple", "Laptop", "Apple M2", 2023, 16, "LPDDR5", 256, 200, 35, 0, 25, 22, 17, 11),
    ("Apple M2 GPU (10-Core)", "Apple", "Laptop", "Apple M2", 2022, 16, "LPDDR5", 128, 100, 20, 0, 14, 11, 8, 5),
    ("Apple M1 Ultra GPU (64-Core)", "Apple", "Desktop", "Apple M1", 2022, 64, "LPDDR5", 1024, 800, 120, 0, 52, 49, 44, 20),
    ("Apple M1 Max GPU (32-Core)", "Apple", "Laptop", "Apple M1", 2021, 32, "LPDDR5", 512, 400, 55, 0, 35, 32, 27, 13),
    ("Apple M1 Pro GPU (16-Core)", "Apple", "Laptop", "Apple M1", 2021, 16, "LPDDR5", 256, 200, 30, 0, 21, 18, 14, 8),
    ("Apple M1 GPU (8-Core)", "Apple", "Laptop", "Apple M1", 2020, 8, "LPDDR4X", 128, 68, 15, 0, 11, 8, 5, 3),

    # --- Qualcomm Snapdragon X Adreno GPUs ---
    ("Qualcomm Adreno X1-85 (4.6 TFLOPS)", "Qualcomm", "Laptop", "Adreno X1", 2024, 16, "LPDDR5X", 128, 135, 35, 0, 15, 11, 7, 5),
    ("Qualcomm Adreno X1-85 (3.8 TFLOPS)", "Qualcomm", "Laptop", "Adreno X1", 2024, 16, "LPDDR5X", 128, 135, 30, 0, 13, 9, 6, 4),
    ("Qualcomm Adreno X1-45 (1.7 TFLOPS)", "Qualcomm", "Laptop", "Adreno X1", 2024, 16, "LPDDR5X", 128, 135, 22, 0, 9, 6, 4, 2),
]

# Format: (name, vendor, form, arch, year, cores, threads, boost_ghz, tdp_w, msrp_usd, single_score, multi_score, gaming_score)
RAW_CPUS = [
    # --- AMD Ryzen 9000 / 9000X3D Desktop (Zen 5) ---
    ("AMD Ryzen 9 9950X3D", "AMD", "Desktop", "Zen 5", 2025, 16, 32, 5.7, 170, 699, 98, 100, 101),
    ("AMD Ryzen 9 9900X3D", "AMD", "Desktop", "Zen 5", 2025, 12, 24, 5.5, 120, 599, 96, 80, 98),
    ("AMD Ryzen 7 9800X3D", "AMD", "Desktop", "Zen 5", 2024, 8, 16, 5.2, 120, 479, 95, 58, 100),
    ("AMD Ryzen 9 9950X", "AMD", "Desktop", "Zen 5", 2024, 16, 32, 5.7, 170, 649, 98, 100, 88),
    ("AMD Ryzen 9 9900X", "AMD", "Desktop", "Zen 5", 2024, 12, 24, 5.6, 120, 499, 96, 79, 85),
    ("AMD Ryzen 7 9700X", "AMD", "Desktop", "Zen 5", 2024, 8, 16, 5.5, 65, 359, 95, 56, 84),
    ("AMD Ryzen 5 9600X", "AMD", "Desktop", "Zen 5", 2024, 6, 12, 5.4, 65, 279, 93, 44, 81),
    ("AMD Ryzen 5 9600", "AMD", "Desktop", "Zen 5", 2025, 6, 12, 5.2, 65, 229, 90, 42, 79),

    # --- AMD Ryzen 7000 / 7000X3D Desktop (Zen 4) ---
    ("AMD Ryzen 9 7950X3D", "AMD", "Desktop", "Zen 4", 2023, 16, 32, 5.7, 120, 699, 88, 88, 92),
    ("AMD Ryzen 9 7900X3D", "AMD", "Desktop", "Zen 4", 2023, 12, 24, 5.6, 120, 599, 86, 69, 88),
    ("AMD Ryzen 7 7800X3D", "AMD", "Desktop", "Zen 4", 2023, 8, 16, 5.0, 120, 449, 82, 48, 94),
    ("AMD Ryzen 5 7600X3D", "AMD", "Desktop", "Zen 4", 2024, 6, 12, 4.7, 65, 299, 78, 37, 88),
    ("AMD Ryzen 9 7950X", "AMD", "Desktop", "Zen 4", 2022, 16, 32, 5.7, 170, 699, 89, 90, 82),
    ("AMD Ryzen 9 7900X", "AMD", "Desktop", "Zen 4", 2022, 12, 24, 5.6, 170, 549, 88, 72, 80),
    ("AMD Ryzen 9 7900", "AMD", "Desktop", "Zen 4", 2023, 12, 24, 5.4, 65, 429, 85, 67, 78),
    ("AMD Ryzen 7 7700X", "AMD", "Desktop", "Zen 4", 2022, 8, 16, 5.4, 105, 399, 87, 50, 79),
    ("AMD Ryzen 7 7700", "AMD", "Desktop", "Zen 4", 2023, 8, 16, 5.3, 65, 329, 84, 48, 77),
    ("AMD Ryzen 5 7600X", "AMD", "Desktop", "Zen 4", 2022, 6, 12, 5.3, 105, 299, 85, 39, 76),
    ("AMD Ryzen 5 7600", "AMD", "Desktop", "Zen 4", 2023, 6, 12, 5.1, 65, 229, 82, 37, 74),
    ("AMD Ryzen 5 7500F", "AMD", "Desktop", "Zen 4", 2023, 6, 12, 5.0, 65, 179, 81, 36, 73),
    ("AMD Ryzen 7 8700G", "AMD", "Desktop", "Zen 4", 2024, 8, 16, 5.1, 65, 329, 80, 46, 68),
    ("AMD Ryzen 5 8600G", "AMD", "Desktop", "Zen 4", 2024, 6, 12, 5.0, 65, 229, 78, 35, 65),
    ("AMD Ryzen 5 8500G", "AMD", "Desktop", "Zen 4", 2024, 6, 12, 5.0, 65, 179, 72, 29, 58),

    # --- AMD Ryzen 5000 / 5000X3D Desktop (Zen 3) ---
    ("AMD Ryzen 9 5950X", "AMD", "Desktop", "Zen 3", 2020, 16, 32, 4.9, 105, 799, 71, 64, 67),
    ("AMD Ryzen 9 5900XT", "AMD", "Desktop", "Zen 3", 2024, 16, 32, 4.8, 105, 349, 70, 62, 66),
    ("AMD Ryzen 9 5900X", "AMD", "Desktop", "Zen 3", 2020, 12, 24, 4.8, 105, 549, 70, 52, 66),
    ("AMD Ryzen 7 5800X3D", "AMD", "Desktop", "Zen 3", 2022, 8, 16, 4.5, 105, 449, 65, 37, 79),
    ("AMD Ryzen 7 5700X3D", "AMD", "Desktop", "Zen 3", 2024, 8, 16, 4.1, 105, 249, 61, 35, 75),
    ("AMD Ryzen 7 5800XT", "AMD", "Desktop", "Zen 3", 2024, 8, 16, 4.8, 105, 249, 70, 39, 66),
    ("AMD Ryzen 7 5800X", "AMD", "Desktop", "Zen 3", 2020, 8, 16, 4.7, 105, 449, 69, 38, 65),
    ("AMD Ryzen 7 5700X", "AMD", "Desktop", "Zen 3", 2022, 8, 16, 4.6, 65, 299, 67, 36, 63),
    ("AMD Ryzen 5 5600X", "AMD", "Desktop", "Zen 3", 2020, 6, 12, 4.6, 65, 299, 67, 29, 62),
    ("AMD Ryzen 5 5600", "AMD", "Desktop", "Zen 3", 2022, 6, 12, 4.4, 65, 199, 65, 28, 60),
    ("AMD Ryzen 5 5500", "AMD", "Desktop", "Zen 3", 2022, 6, 12, 4.2, 65, 159, 60, 26, 52),
    ("AMD Ryzen 5 3600", "AMD", "Desktop", "Zen 2", 2019, 6, 12, 4.2, 65, 199, 53, 22, 47),

    # --- AMD Threadripper Workstation ---
    ("AMD Ryzen Threadripper PRO 7995WX", "AMD", "Desktop", "Zen 4", 2023, 96, 192, 5.1, 350, 9999, 82, 245, 72),
    ("AMD Ryzen Threadripper 7980X", "AMD", "Desktop", "Zen 4", 2023, 64, 128, 5.1, 350, 4999, 83, 198, 74),
    ("AMD Ryzen Threadripper 7970X", "AMD", "Desktop", "Zen 4", 2023, 32, 64, 5.3, 350, 2499, 84, 145, 76),
    ("AMD Ryzen Threadripper 7960X", "AMD", "Desktop", "Zen 4", 2023, 24, 48, 5.3, 350, 1499, 84, 118, 77),

    # --- AMD Laptop CPUs (Ryzen AI Max / AI 300 / 9000HX / 8000 / 7000) ---
    ("AMD Ryzen 9 9955HX3D", "AMD", "Laptop", "Zen 5", 2025, 16, 32, 5.4, 55, 0, 92, 86, 94),
    ("AMD Ryzen 9 9955HX", "AMD", "Laptop", "Zen 5", 2025, 16, 32, 5.4, 55, 0, 92, 85, 83),
    ("AMD Ryzen AI Max+ 395", "AMD", "Laptop", "Zen 5", 2025, 16, 32, 5.1, 55, 0, 90, 82, 80),
    ("AMD Ryzen AI Max 390", "AMD", "Laptop", "Zen 5", 2025, 12, 24, 5.0, 55, 0, 88, 65, 76),
    ("AMD Ryzen AI 9 HX 375", "AMD", "Laptop", "Zen 5", 2024, 12, 24, 5.1, 28, 0, 88, 58, 74),
    ("AMD Ryzen AI 9 HX 370", "AMD", "Laptop", "Zen 5", 2024, 12, 24, 5.1, 28, 0, 87, 57, 73),
    ("AMD Ryzen AI 9 365", "AMD", "Laptop", "Zen 5", 2024, 10, 20, 5.0, 28, 0, 85, 50, 70),
    ("AMD Ryzen AI 7 350", "AMD", "Laptop", "Zen 5", 2025, 8, 16, 5.0, 28, 0, 83, 42, 67),
    ("AMD Ryzen 9 7945HX3D", "AMD", "Laptop", "Zen 4", 2023, 16, 32, 5.4, 55, 0, 84, 78, 86),
    ("AMD Ryzen 9 7945HX", "AMD", "Laptop", "Zen 4", 2023, 16, 32, 5.4, 55, 0, 84, 77, 76),
    ("AMD Ryzen 9 8945HS", "AMD", "Laptop", "Zen 4", 2024, 8, 16, 5.2, 45, 0, 80, 44, 68),
    ("AMD Ryzen 7 8845HS", "AMD", "Laptop", "Zen 4", 2024, 8, 16, 5.1, 45, 0, 79, 43, 66),
    ("AMD Ryzen 7 7840HS", "AMD", "Laptop", "Zen 4", 2023, 8, 16, 5.1, 45, 0, 78, 42, 65),
    ("AMD Ryzen 7 7840U", "AMD", "Laptop", "Zen 4", 2023, 8, 16, 5.1, 28, 0, 76, 37, 62),
    ("AMD Ryzen 5 7640HS", "AMD", "Laptop", "Zen 4", 2023, 6, 12, 5.0, 45, 0, 76, 33, 62),
    ("AMD Ryzen Z1 Extreme", "AMD", "Laptop", "Zen 4", 2023, 8, 16, 5.1, 28, 0, 75, 36, 61),
    ("AMD Ryzen Z2 Extreme", "AMD", "Laptop", "Zen 5", 2025, 8, 16, 5.0, 28, 0, 82, 41, 66),
    ("AMD Ryzen 9 6900HX", "AMD", "Laptop", "Zen 3+", 2022, 8, 16, 4.9, 45, 0, 68, 35, 58),
    ("AMD Ryzen 7 6800U", "AMD", "Laptop", "Zen 3+", 2022, 8, 16, 4.7, 28, 0, 65, 31, 55),

    # --- Intel Core Ultra 200S Desktop (Arrow Lake) ---
    ("Intel Core Ultra 9 285K", "Intel", "Desktop", "Arrow Lake", 2024, 24, 24, 5.7, 125, 589, 100, 97, 86),
    ("Intel Core Ultra 9 285", "Intel", "Desktop", "Arrow Lake", 2025, 24, 24, 5.6, 65, 549, 96, 86, 83),
    ("Intel Core Ultra 7 265K", "Intel", "Desktop", "Arrow Lake", 2024, 20, 20, 5.5, 125, 394, 96, 82, 83),
    ("Intel Core Ultra 7 265KF", "Intel", "Desktop", "Arrow Lake", 2024, 20, 20, 5.5, 125, 379, 96, 82, 83),
    ("Intel Core Ultra 7 265", "Intel", "Desktop", "Arrow Lake", 2025, 20, 20, 5.3, 65, 384, 92, 72, 80),
    ("Intel Core Ultra 5 245K", "Intel", "Desktop", "Arrow Lake", 2024, 14, 14, 5.2, 125, 309, 91, 58, 79),
    ("Intel Core Ultra 5 245KF", "Intel", "Desktop", "Arrow Lake", 2024, 14, 14, 5.2, 125, 294, 91, 58, 79),
    ("Intel Core Ultra 5 235", "Intel", "Desktop", "Arrow Lake", 2025, 14, 14, 5.0, 65, 247, 87, 50, 75),
    ("Intel Core Ultra 5 225", "Intel", "Desktop", "Arrow Lake", 2025, 10, 10, 4.9, 65, 236, 85, 39, 72),

    # --- Intel 14th Gen Desktop (Raptor Lake Refresh) ---
    ("Intel Core i9-14900KS", "Intel", "Desktop", "Raptor Lake", 2024, 24, 32, 6.2, 150, 689, 97, 94, 91),
    ("Intel Core i9-14900K", "Intel", "Desktop", "Raptor Lake", 2023, 24, 32, 6.0, 125, 589, 95, 92, 90),
    ("Intel Core i9-14900KF", "Intel", "Desktop", "Raptor Lake", 2023, 24, 32, 6.0, 125, 564, 95, 92, 90),
    ("Intel Core i9-14900", "Intel", "Desktop", "Raptor Lake", 2024, 24, 32, 5.8, 65, 549, 91, 80, 85),
    ("Intel Core i7-14700K", "Intel", "Desktop", "Raptor Lake", 2023, 20, 28, 5.6, 125, 409, 91, 79, 86),
    ("Intel Core i7-14700KF", "Intel", "Desktop", "Raptor Lake", 2023, 20, 28, 5.6, 125, 384, 91, 79, 86),
    ("Intel Core i7-14700", "Intel", "Desktop", "Raptor Lake", 2024, 20, 28, 5.4, 65, 384, 87, 68, 82),
    ("Intel Core i5-14600K", "Intel", "Desktop", "Raptor Lake", 2023, 14, 20, 5.3, 125, 319, 87, 56, 82),
    ("Intel Core i5-14600KF", "Intel", "Desktop", "Raptor Lake", 2023, 14, 20, 5.3, 125, 294, 87, 56, 82),
    ("Intel Core i5-14500", "Intel", "Desktop", "Raptor Lake", 2024, 14, 20, 5.0, 65, 232, 81, 47, 74),
    ("Intel Core i5-14400F", "Intel", "Desktop", "Raptor Lake", 2024, 10, 16, 4.7, 65, 196, 77, 38, 70),
    ("Intel Core i3-14100F", "Intel", "Desktop", "Raptor Lake", 2024, 4, 8, 4.7, 58, 109, 73, 21, 59),

    # --- Intel 13th Gen Desktop (Raptor Lake) ---
    ("Intel Core i9-13900KS", "Intel", "Desktop", "Raptor Lake", 2023, 24, 32, 6.0, 150, 699, 94, 90, 89),
    ("Intel Core i9-13900K", "Intel", "Desktop", "Raptor Lake", 2022, 24, 32, 5.8, 125, 589, 92, 88, 87),
    ("Intel Core i9-13900", "Intel", "Desktop", "Raptor Lake", 2023, 24, 32, 5.6, 65, 549, 88, 76, 82),
    ("Intel Core i7-13700K", "Intel", "Desktop", "Raptor Lake", 2022, 16, 24, 5.4, 125, 409, 88, 69, 83),
    ("Intel Core i7-13700", "Intel", "Desktop", "Raptor Lake", 2023, 16, 24, 5.2, 65, 384, 84, 60, 79),
    ("Intel Core i5-13600K", "Intel", "Desktop", "Raptor Lake", 2022, 14, 20, 5.1, 125, 319, 85, 54, 80),
    ("Intel Core i5-13500", "Intel", "Desktop", "Raptor Lake", 2023, 14, 20, 4.8, 65, 232, 79, 45, 72),
    ("Intel Core i5-13400F", "Intel", "Desktop", "Raptor Lake", 2023, 10, 16, 4.6, 65, 196, 75, 36, 68),
    ("Intel Core i3-13100F", "Intel", "Desktop", "Raptor Lake", 2023, 4, 8, 4.5, 58, 109, 71, 20, 57),

    # --- Intel 12th Gen Desktop (Alder Lake) ---
    ("Intel Core i9-12900KS", "Intel", "Desktop", "Alder Lake", 2022, 16, 24, 5.5, 150, 739, 84, 62, 77),
    ("Intel Core i9-12900K", "Intel", "Desktop", "Alder Lake", 2021, 16, 24, 5.2, 125, 589, 82, 60, 75),
    ("Intel Core i7-12700K", "Intel", "Desktop", "Alder Lake", 2021, 12, 20, 5.0, 125, 409, 79, 50, 73),
    ("Intel Core i7-12700", "Intel", "Desktop", "Alder Lake", 2022, 12, 20, 4.9, 65, 339, 77, 46, 70),
    ("Intel Core i5-12600K", "Intel", "Desktop", "Alder Lake", 2021, 10, 16, 4.9, 125, 289, 77, 40, 70),
    ("Intel Core i5-12400F", "Intel", "Desktop", "Alder Lake", 2022, 6, 12, 4.4, 65, 167, 71, 28, 63),
    ("Intel Core i3-12100F", "Intel", "Desktop", "Alder Lake", 2022, 4, 8, 4.3, 58, 97, 68, 19, 54),

    # --- Intel Laptop CPUs (Core Ultra 200HX/H/V, 100H, 14th/13th/12th HX) ---
    ("Intel Core Ultra 9 285HX", "Intel", "Laptop", "Arrow Lake-HX", 2025, 24, 24, 5.5, 55, 0, 95, 86, 85),
    ("Intel Core Ultra 9 275HX", "Intel", "Laptop", "Arrow Lake-HX", 2025, 24, 24, 5.4, 55, 0, 93, 83, 83),
    ("Intel Core Ultra 7 255HX", "Intel", "Laptop", "Arrow Lake-HX", 2025, 20, 20, 5.2, 55, 0, 89, 70, 79),
    ("Intel Core Ultra 9 285H", "Intel", "Laptop", "Arrow Lake-H", 2025, 16, 16, 5.4, 45, 0, 91, 60, 77),
    ("Intel Core Ultra 7 265H", "Intel", "Laptop", "Arrow Lake-H", 2025, 16, 16, 5.3, 45, 0, 89, 57, 75),
    ("Intel Core Ultra 7 255H", "Intel", "Laptop", "Arrow Lake-H", 2025, 16, 16, 5.1, 28, 0, 86, 54, 73),
    ("Intel Core Ultra 5 225H", "Intel", "Laptop", "Arrow Lake-H", 2025, 14, 14, 4.9, 28, 0, 82, 44, 68),
    ("Intel Core Ultra 9 288V", "Intel", "Laptop", "Lunar Lake", 2024, 8, 8, 5.1, 30, 0, 87, 32, 65),
    ("Intel Core Ultra 7 268V", "Intel", "Laptop", "Lunar Lake", 2024, 8, 8, 5.0, 17, 0, 85, 31, 63),
    ("Intel Core Ultra 7 258V", "Intel", "Laptop", "Lunar Lake", 2024, 8, 8, 4.8, 17, 0, 83, 30, 62),
    ("Intel Core Ultra 7 256V", "Intel", "Laptop", "Lunar Lake", 2024, 8, 8, 4.8, 17, 0, 83, 30, 62),
    ("Intel Core Ultra 5 228V", "Intel", "Laptop", "Lunar Lake", 2024, 8, 8, 4.5, 17, 0, 78, 27, 58),
    ("Intel Core Ultra 9 185H", "Intel", "Laptop", "Meteor Lake", 2023, 16, 22, 5.1, 45, 0, 78, 49, 67),
    ("Intel Core Ultra 7 165H", "Intel", "Laptop", "Meteor Lake", 2023, 16, 22, 5.0, 28, 0, 76, 46, 65),
    ("Intel Core Ultra 7 155H", "Intel", "Laptop", "Meteor Lake", 2023, 16, 22, 4.8, 28, 0, 74, 44, 64),
    ("Intel Core Ultra 5 125H", "Intel", "Laptop", "Meteor Lake", 2023, 14, 18, 4.5, 28, 0, 70, 38, 60),
    ("Intel Core i9-14900HX", "Intel", "Laptop", "Raptor Lake-HX", 2024, 24, 32, 5.8, 55, 0, 90, 77, 83),
    ("Intel Core i7-14700HX", "Intel", "Laptop", "Raptor Lake-HX", 2024, 20, 28, 5.5, 55, 0, 86, 66, 79),
    ("Intel Core i7-14650HX", "Intel", "Laptop", "Raptor Lake-HX", 2024, 16, 24, 5.2, 55, 0, 83, 57, 76),
    ("Intel Core i9-13980HX", "Intel", "Laptop", "Raptor Lake-HX", 2023, 24, 32, 5.6, 55, 0, 88, 74, 81),
    ("Intel Core i9-13900HX", "Intel", "Laptop", "Raptor Lake-HX", 2023, 24, 32, 5.4, 55, 0, 85, 70, 79),
    ("Intel Core i7-13700HX", "Intel", "Laptop", "Raptor Lake-HX", 2023, 16, 24, 5.0, 55, 0, 81, 55, 74),
    ("Intel Core i7-13700H", "Intel", "Laptop", "Raptor Lake-H", 2023, 14, 20, 5.0, 45, 0, 80, 47, 71),
    ("Intel Core i5-13500H", "Intel", "Laptop", "Raptor Lake-H", 2023, 12, 16, 4.7, 45, 0, 76, 40, 66),
    ("Intel Core i9-12900HX", "Intel", "Laptop", "Alder Lake-HX", 2022, 16, 24, 5.0, 55, 0, 79, 53, 72),
    ("Intel Core i7-12700H", "Intel", "Laptop", "Alder Lake-H", 2022, 14, 20, 4.7, 45, 0, 75, 43, 67),

    # --- Apple Silicon CPUs (M5 / M4 / M3 / M2 / M1) ---
    ("Apple M5 Max (16-Core)", "Apple", "Laptop", "Apple M5", 2026, 16, 16, 4.6, 45, 0, 114, 84, 88),
    ("Apple M5 Pro (14-Core)", "Apple", "Laptop", "Apple M5", 2026, 14, 14, 4.5, 35, 0, 113, 72, 85),
    ("Apple M5 (10-Core)", "Apple", "Laptop", "Apple M5", 2025, 10, 10, 4.5, 22, 0, 112, 52, 79),
    ("Apple M4 Max (16-Core)", "Apple", "Laptop", "Apple M4", 2024, 16, 16, 4.5, 45, 0, 104, 76, 84),
    ("Apple M4 Max (14-Core)", "Apple", "Laptop", "Apple M4", 2024, 14, 14, 4.5, 40, 0, 103, 68, 82),
    ("Apple M4 Pro (14-Core)", "Apple", "Laptop", "Apple M4", 2024, 14, 14, 4.5, 35, 0, 103, 65, 81),
    ("Apple M4 Pro (12-Core)", "Apple", "Laptop", "Apple M4", 2024, 12, 12, 4.5, 30, 0, 102, 58, 79),
    ("Apple M4 (10-Core)", "Apple", "Laptop", "Apple M4", 2024, 10, 10, 4.4, 22, 0, 101, 45, 74),
    ("Apple M4 (9-Core)", "Apple", "Laptop", "Apple M4", 2024, 9, 9, 4.4, 20, 0, 100, 41, 72),
    ("Apple M3 Ultra (32-Core)", "Apple", "Desktop", "Apple M3", 2025, 32, 32, 4.1, 100, 0, 88, 106, 80),
    ("Apple M3 Ultra (28-Core)", "Apple", "Desktop", "Apple M3", 2025, 28, 28, 4.1, 90, 0, 88, 95, 79),
    ("Apple M3 Max (16-Core)", "Apple", "Laptop", "Apple M3", 2023, 16, 16, 4.1, 45, 0, 88, 62, 76),
    ("Apple M3 Max (14-Core)", "Apple", "Laptop", "Apple M3", 2023, 14, 14, 4.1, 40, 0, 87, 56, 74),
    ("Apple M3 Pro (12-Core)", "Apple", "Laptop", "Apple M3", 2023, 12, 12, 4.1, 30, 0, 87, 45, 71),
    ("Apple M3 Pro (11-Core)", "Apple", "Laptop", "Apple M3", 2023, 11, 11, 4.1, 28, 0, 86, 41, 69),
    ("Apple M3 (8-Core)", "Apple", "Laptop", "Apple M3", 2023, 8, 8, 4.0, 20, 0, 86, 35, 66),
    ("Apple M2 Ultra (24-Core)", "Apple", "Desktop", "Apple M2", 2023, 24, 24, 3.7, 90, 0, 77, 74, 68),
    ("Apple M2 Max (12-Core)", "Apple", "Laptop", "Apple M2", 2023, 12, 12, 3.7, 40, 0, 76, 43, 65),
    ("Apple M2 Pro (12-Core)", "Apple", "Laptop", "Apple M2", 2023, 12, 12, 3.5, 30, 0, 75, 42, 64),
    ("Apple M2 Pro (10-Core)", "Apple", "Laptop", "Apple M2", 2023, 10, 10, 3.5, 28, 0, 74, 36, 62),
    ("Apple M2 (8-Core)", "Apple", "Laptop", "Apple M2", 2022, 8, 8, 3.5, 20, 0, 74, 29, 58),
    ("Apple M1 Ultra (20-Core)", "Apple", "Desktop", "Apple M1", 2022, 20, 20, 3.2, 85, 0, 67, 58, 60),
    ("Apple M1 Max (10-Core)", "Apple", "Laptop", "Apple M1", 2021, 10, 10, 3.2, 35, 0, 66, 34, 57),
    ("Apple M1 Pro (10-Core)", "Apple", "Laptop", "Apple M1", 2021, 10, 10, 3.2, 30, 0, 66, 33, 56),
    ("Apple M1 (8-Core)", "Apple", "Laptop", "Apple M1", 2020, 8, 8, 3.2, 15, 0, 65, 24, 51),

    # --- Qualcomm Snapdragon X Series (Oryon Arm Laptop) ---
    ("Qualcomm Snapdragon X Elite X1E-84-100", "Qualcomm", "Laptop", "Oryon", 2024, 12, 12, 4.2, 45, 0, 84, 46, 62),
    ("Qualcomm Snapdragon X Elite X1E-80-100", "Qualcomm", "Laptop", "Oryon", 2024, 12, 12, 4.0, 35, 0, 81, 44, 60),
    ("Qualcomm Snapdragon X Elite X1E-78-100", "Qualcomm", "Laptop", "Oryon", 2024, 12, 12, 3.4, 28, 0, 74, 41, 56),
    ("Qualcomm Snapdragon X Plus X1P-64-100", "Qualcomm", "Laptop", "Oryon", 2024, 10, 10, 3.4, 28, 0, 73, 36, 54),
    ("Qualcomm Snapdragon X Plus X1P-42-100", "Qualcomm", "Laptop", "Oryon", 2024, 8, 8, 3.4, 22, 0, 72, 29, 50),
    ("Qualcomm Snapdragon X X1-26-100", "Qualcomm", "Laptop", "Oryon", 2025, 8, 8, 3.0, 20, 0, 64, 25, 45),
]


def gpu_tier(score_1440: float) -> str:
    if score_1440 >= 95:
        return "Flagship 4K Ultra"
    if score_1440 >= 72:
        return "High-End 4K / 1440p"
    if score_1440 >= 50:
        return "Upper-Mid 1440p"
    if score_1440 >= 32:
        return "Mainstream 1080p"
    return "Entry / Integrated"


def cpu_tier(gaming: float, multi: float) -> str:
    if gaming >= 90 or multi >= 95:
        return "Flagship Enthusiast"
    if gaming >= 78 or multi >= 70:
        return "High-End Gaming / Pro"
    if gaming >= 65 or multi >= 45:
        return "Mainstream Performance"
    return "Budget / Ultraportable"


def main():
    os.makedirs(PUBLIC_API, exist_ok=True)
    os.makedirs(SRC_DATA, exist_ok=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    gpus = []
    seen_gpu = set()
    for row in RAW_GPUS:
        name, vendor, form, arch, year, vram, mtype, bus, bw, tdp, msrp, s1080, s1440, s4k, rt = row
        sl = slugify(name)
        if sl in seen_gpu:
            raise ValueError(f"Duplicate GPU slug: {sl}")
        seen_gpu.add(sl)
        gpus.append({
            "slug": sl,
            "name": name,
            "vendor": vendor,
            "formFactor": form,
            "architecture": arch,
            "releaseYear": year,
            "vramGb": vram,
            "memoryType": mtype,
            "memoryBusBit": bus,
            "memoryBandwidthGbs": bw,
            "tdpW": tdp,
            "msrpUsd": msrp if msrp > 0 else None,
            "score1080p": s1080,
            "score1440p": s1440,
            "score4k": s4k,
            "scoreRt": rt,
            "perfPerWatt": round((s1440 / max(1, tdp)) * 100, 1),
            "tier": gpu_tier(s1440),
        })

    gpus.sort(key=lambda x: (-x["score1440p"], -x["score4k"], x["name"]))
    for idx, g in enumerate(gpus, 1):
        g["rank"] = idx

    cpus = []
    seen_cpu = set()
    for row in RAW_CPUS:
        name, vendor, form, arch, year, cores, threads, boost, tdp, msrp, sc, mc, gm = row
        sl = slugify(name)
        if sl in seen_cpu:
            raise ValueError(f"Duplicate CPU slug: {sl}")
        seen_cpu.add(sl)
        cpus.append({
            "slug": sl,
            "name": name,
            "vendor": vendor,
            "formFactor": form,
            "architecture": arch,
            "releaseYear": year,
            "cores": cores,
            "threads": threads,
            "boostGhz": boost,
            "tdpW": tdp,
            "msrpUsd": msrp if msrp > 0 else None,
            "singleCore": sc,
            "multiCore": mc,
            "gamingScore": gm,
            "perfPerWatt": round((mc / max(1, tdp)) * 100, 1),
            "tier": cpu_tier(gm, mc),
        })

    cpus.sort(key=lambda x: (-x["gamingScore"], -x["multiCore"], x["name"]))
    for idx, c in enumerate(cpus, 1):
        c["rank"] = idx

    gpu_payload = {
        "updatedAt": now,
        "baseline": "Relative performance index normalized to NVIDIA GeForce RTX 4090 = 100.0",
        "count": len(gpus),
        "desktopCount": sum(1 for g in gpus if g["formFactor"] == "Desktop"),
        "laptopCount": sum(1 for g in gpus if g["formFactor"] == "Laptop"),
        "gpus": gpus,
    }

    cpu_payload = {
        "updatedAt": now,
        "baseline": "Relative performance index normalized to Ryzen 7 9800X3D (Gaming = 100), Ryzen 9 9950X (Multi = 100), Core Ultra 9 285K (Single = 100)",
        "count": len(cpus),
        "desktopCount": sum(1 for c in cpus if c["formFactor"] == "Desktop"),
        "laptopCount": sum(1 for c in cpus if c["formFactor"] == "Laptop"),
        "cpus": cpus,
    }

    for folder in (PUBLIC_API, SRC_DATA):
        with open(os.path.join(folder, "gpus.json"), "w", encoding="utf-8") as fp:
            json.dump(gpu_payload, fp, indent=2, ensure_ascii=False)
        with open(os.path.join(folder, "cpus.json"), "w", encoding="utf-8") as fp:
            json.dump(cpu_payload, fp, indent=2, ensure_ascii=False)

    print(
        f"Built silicon benchmark databases: {len(gpus)} GPUs "
        f"({gpu_payload['desktopCount']} desktop, {gpu_payload['laptopCount']} laptop) | "
        f"{len(cpus)} CPUs ({cpu_payload['desktopCount']} desktop, {cpu_payload['laptopCount']} laptop)."
    )


if __name__ == "__main__":
    main()
