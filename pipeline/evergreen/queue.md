# Evergreen queue (GadgetQuant)

Updated 2026-12-13 from `dupe_check.py` (unique words = words in paragraphs that appear on fewer than 3 pages of the
section). Every page below is `noindex, follow` until `src/data/deep/<section>/<slug>.json` exists.

## P1 data pages (one slice per push)
1. /recalls/power-bank-recalls/ (CPSC SaferProducts API, all years) <- next
2. /security/kev-stats/ (full CISA KEV catalog history)
3. /security/kev-due-dates/
4. Company 5-year 10-K history (XBRL CompanyFacts) for /companies/<ticker>/

## Next 12 to deepen (P2, push 1): all glossary terms
| page | unique words |
|---|---|
| glossary/ltpo-120hz | 189 |
| glossary/silicon-carbon-battery | 197 |
| glossary/atx-3-1-12v-2x6 | 211 |
| glossary/npu-tops | 216 |
| glossary/pcie-5-0-lanes | 216 |
| glossary/wifi-7-mlo | 221 |
| glossary/pwm-dimming | 224 |
| glossary/oled-vs-mini-led | 227 |
| glossary/nvme-dram-cache | 229 |
| glossary/hbm3e-vram-bandwidth | 231 |
| glossary/usb4-vs-thunderbolt-5 | 240 |
| glossary/usb-pd-3-1-epr | 241 |

## After that (P2, push 2): company profiles (best after P1 item 4 adds multi-year history)
companies/gpro 149, companies/hpq 159, companies/sono 160, companies/intc 161, companies/logi 164,
companies/bby 165, companies/grmn 166, companies/qcom 168, companies/dell 168, companies/nvda 171,
companies/amd 176, companies/aapl 187

## Merged (301)
- glossary/cvss-vs-kev -> guides/cisa-kev-vs-cvss-how-to-prioritize-device-security-patches (same concept; guide is
  the deeper page)

## Healthy (no action)
security vendor hubs 10 pages (0% repeated, median 952 unique words), guides 6 (0%, 682), calculators 5 (0%, 496).
