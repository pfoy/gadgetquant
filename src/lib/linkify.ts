import { getAllNews } from './content';

// Story text may mention internal pages as bare paths ("/companies/nvda/").
// Split such text into plain-text and link segments with readable labels.
export type Segment = { text: string; href?: string };

const SECTION_LABELS: Record<string, string> = {
  '/news/': 'news',
  '/security/': 'security tracker',
  '/recalls/': 'recall tracker',
  '/calculators/': 'calculators',
  '/guides/': 'guides',
  '/companies/': 'company pages',
  '/glossary/': 'glossary',
};

const PATH_RE = /(?<![\w.:/])(\/(?:news|security|recalls|calculators|guides|companies|glossary)\/(?:[a-z0-9-]+\/)*)/g;

let newsTitles: Map<string, string> | undefined;

function labelFor(path: string): string {
  if (SECTION_LABELS[path]) return SECTION_LABELS[path];
  const [, section, slug] = path.split('/');
  if (section === 'news') {
    newsTitles ??= new Map(getAllNews().map((a) => [a.slug, a.title]));
    return newsTitles.get(slug) ?? 'our earlier report';
  }
  if (section === 'companies') return `${slug.toUpperCase()} company page`;
  return slug.replace(/-/g, ' ');
}

export function linkify(text: string): Segment[] {
  const out: Segment[] = [];
  let last = 0;
  for (const m of text.matchAll(PATH_RE)) {
    const i = m.index ?? 0;
    if (i > last) out.push({ text: text.slice(last, i) });
    out.push({ text: labelFor(m[1]), href: m[1] });
    last = i + m[1].length;
  }
  if (last < text.length) out.push({ text: text.slice(last) });
  return out;
}
