// Annual revenue and net income matched to SEC Company Facts, 2026-12-15.
// Retain the editorial path for future periods, then review the next filing.
import type data from '../data/hardware_companies.json';
const verified: Record<string, (number|string|null)[]> = {
  "AAPL": [
    "2026-09-26",
    478.83,
    132.18
  ],
  "NVDA": [
    "2026-01-25",
    215.94,
    120.07
  ],
  "DELL": [
    "2026-01-30",
    113.54,
    5.94
  ],
  "HPQ": [
    "2026-10-31",
    60.53,
    2.42
  ],
  "INTC": [
    "2025-12-27",
    52.85,
    -0.27
  ],
  "QCOM": [
    "2026-09-27",
    43.12,
    13.63
  ],
  "BBY": [
    "2026-01-31",
    41.69,
    1.07
  ],
  "AMD": [
    "2025-12-27",
    34.64,
    4.33
  ],
  "GRMN": [
    "2025-12-27",
    7.25,
    1.66
  ],
  "LOGI": [
    "2026-03-31",
    4.84,
    0.71
  ],
  "SONO": [
    "2026-10-03",
    1.55,
    0.09
  ],
  "GPRO": [
    "2025-12-31",
    0.65,
    -0.09
  ]
};
export function reviewedCompany(c: typeof data.companies[number]) {
  const row=verified[c.ticker];
  return !!row && row[0]===c.fiscalYearEnd && row[1]===c.revenueB && row[2]===c.netIncomeB && !!c.cik && !!c.name;
}
