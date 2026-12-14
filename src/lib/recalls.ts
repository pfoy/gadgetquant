import data from '../data/cpsc_recalls.json';

interface Notice {
  recallNumber: string;
  date: string;
  title: string;
  url: string;
  description?: string;
  product: string;
  company: string;
  units: string;
  hazard: string;
  batteryRelated: boolean;
  matches?: Record<string, string[]>;
  categories?: string[];
  parties?: Record<string, string[]>;
  official?: {
    Products: { Name?: string; Model?: string; NumberOfUnits?: string; Description?: string }[] | null;
    Remedies: { Name?: string }[] | null;
  };
}

interface Snapshot {
  fetchedAt: string;
  start?: string;
  totalCpsc?: number;
  totalCpsc2026?: number;
  electronicsCount: number;
  batteryRecallCount: number;
  recalls: Notice[];
}

function board(source: Snapshot) {
  const rows = source.recalls.map(r => ({
    ...r,
    hazard: r.hazard === 'Fire, burn, or electrical hazard' ? '' : r.hazard,
    company: r.company === 'Consumer Electronics Brand' ? '' : r.company,
    categories: r.categories ?? [],
    number: r.recallNumber.replace(/^(\d{2})(\d{3})$/, '$1-$2'),
  }));
  const start = source.start ?? '2026-01-01'; // Legacy feed boundary
  const through = source.fetchedAt.slice(0, 10);
  return {
    rows, start, through, fetchedAt: source.fetchedAt,
    years: [...new Set(rows.map(r => r.date.slice(0, 4)))],
    count: rows.length, battery: rows.filter(r => r.batteryRelated).length,
    expected: source.electronicsCount, expectedBattery: source.batteryRecallCount,
    partial: rows.length < source.electronicsCount,
    screened: source.totalCpsc ?? source.totalCpsc2026,
    labels: [...new Set(rows.flatMap(r => r.categories))].sort(),
  };
}

export const recalls = board(data);
