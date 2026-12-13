/**
 * Evergreen deep-content files (pipeline/evergreen/EVERGREEN.md). A page whose section/slug has a file at
 * src/data/deep/<section>/<slug>.json renders that content and is indexed; thin pages without one are
 * `noindex, follow` and left out of the sitemap until rewritten. Adding the file re-indexes the page.
 */
export interface DeepEntry {
  slug: string;
  updated: string; // YYYY-MM-DD, shown as "Last reviewed"
  title?: string;
  metaDescription?: string;
  sections: { h: string; paras: string[]; table?: { headers: string[]; rows: string[][] } }[];
  faqs: { q: string; a: string }[];
  sources: { title: string; url: string; publisher?: string }[];
  related?: string[];
  links?: { href: string; label: string }[];
}

const files = import.meta.glob<DeepEntry>('../data/deep/*/*.json', { eager: true, import: 'default' });

export function getDeep(section: 'glossary' | 'companies', slug: string): DeepEntry | undefined {
  return files[`../data/deep/${section}/${slug}.json`];
}

export function isIndexed(section: 'glossary' | 'companies', slug: string): boolean {
  return Boolean(getDeep(section, slug));
}
