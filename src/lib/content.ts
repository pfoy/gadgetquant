import newsItems from '../data/news.json';
import guideItems from '../data/guides.json';

export interface NewsArticle {
  slug: string;
  title: string;
  category: string;
  publishedAt: string;
  readTime: string;
  author: string;
  image: string;
  imageAlt: string;
  excerpt: string;
  keyTakeaways: string[];
  body: string[];
  sources: { label: string; url: string }[];
  /** Credit for a licensed cover (Wikimedia Commons / US government); AI-generated covers need none. */
  imageCredit?: ImageCredit;
  /** In-article visuals (MLQ model), each rendered after body paragraph `after` (0-based). */
  exhibits?: Exhibit[];
}

export interface ImageCredit {
  text: string; // e.g. 'Photo: Raimond Spekking, CC BY-SA 4.0, via Wikimedia Commons'
  url: string; // file/source page
}

/** One visual per exhibit. Schema: src/components/StoryExhibit.astro. Brief: desks/SLOT.md "Visuals where they fit". */
export interface Exhibit {
  after: number;
  figure?: { src?: string; fetch?: string; page?: number; alt?: string; caption?: string; source?: string; sourceUrl?: string; credit?: string };
  embed?: { type: 'x' | 'youtube'; url: string; caption?: string };
  quote?: { text: string; attribution?: string; role?: string };
  chart?: { type?: 'bar' | 'line' | 'hbar'; title?: string; categories?: string[]; series?: { name: string; data: number[] }[]; y_axis_format?: string; footnote?: string };
  table?: { caption?: string; headers: string[]; rows: string[][] };
  agenda?: { title?: string; items: { date?: string; time?: string; title: string; detail?: string }[] };
}

export interface GuideArticle {
  slug: string;
  title: string;
  category: string;
  updatedAt: string;
  readTime: string;
  image: string;
  imageAlt: string;
  excerpt: string;
  keyFacts: { label: string; value: string }[];
  sections: { heading: string; paragraphs: string[] }[];
  table?: {
    heading: string;
    headers: string[];
    rows: string[][];
  };
  checklist?: string[];
  sources?: { label: string; url: string }[];
  relatedLinks?: { label: string; href: string }[];
  imageCredit?: ImageCredit;
}

export function getAllNews(): NewsArticle[] {
  return [...(newsItems as NewsArticle[])].sort((a, b) =>
    b.publishedAt.localeCompare(a.publishedAt)
  );
}

export function getAllGuides(): GuideArticle[] {
  return [...(guideItems as GuideArticle[])];
}

export function formatShortDate(iso: string): string {
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return iso;
  return d.toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric',
    timeZone: 'UTC',
  });
}

/**
 * Fixed newsroom desks. `category` in news.json must be exactly one of these names (enforced by
 * desks/qa_news.py CATEGORIES and listed in desks/SLOT.md). Keys match desks/desks.json.
 */
export const DESKS = [
  { key: 'hardware', category: 'Devices & Gaming' },
  { key: 'silicon', category: 'Silicon & Chips' },
  { key: 'security', category: 'Device Security' },
  { key: 'safety', category: 'Battery Safety' },
  { key: 'os', category: 'OS & Software' },
  { key: 'earnings', category: 'Tech Economics' },
] as const;
