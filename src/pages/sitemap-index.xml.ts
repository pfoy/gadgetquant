import {reviewedSource} from '../lib/glossaryReview';
import type { APIRoute } from 'astro';
import { SITE_URL, CALCULATORS } from '../config';
import { getAllNews, getAllGuides } from '../lib/content';
import hwData from '../data/hardware_companies.json';
import { SECURITY_VENDORS } from '../data/security_vendors';
import { GLOSSARY_TERMS } from '../data/glossary';
import { reviewedCompany } from '../lib/companyReview';
import { isIndexed } from '../lib/deep';

export const GET: APIRoute = () => {
  const today = new Date().toISOString().slice(0, 10);
  const staticUrls = [
    '/',
    '/security/',
    '/iphone-comparison/',
    '/security/phone-support/',
    '/security/kev-due-dates/',
    '/security/kev-stats/',
    '/recalls/',
    '/recalls/power-bank-recalls/',
    '/companies/',
    '/calculators/',
    '/glossary/',
    '/news/',
    '/guides/',
    '/about/',
    '/methodology/',
    '/editorial-policy/',
    '/contact/',
    '/privacy/',
    '/terms/',
    '/search/',
  ];

  const entries = [
    ...staticUrls.map((p) => ({ path: p, lastmod: today })),
    ...hwData.companies.filter((c) => isIndexed('companies', c.ticker.toLowerCase()) || reviewedCompany(c)).map((c) => ({ path: `/companies/${c.ticker.toLowerCase()}/`, lastmod: today })),
    ...SECURITY_VENDORS.map((v) => ({ path: `/security/${v.slug}/`, lastmod: today })),
    ...GLOSSARY_TERMS.filter((t) => isIndexed('glossary', t.slug) || reviewedSource(t)).map((t) => ({ path: `/glossary/${t.slug}/`, lastmod: today })),
    ...CALCULATORS.map((c) => ({ path: `/calculators/${c.slug}/`, lastmod: today })),
    ...getAllNews().map((n) => ({ path: `/news/${n.slug}/`, lastmod: n.publishedAt.slice(0, 10) })),
    ...getAllGuides().map((g) => ({ path: `/guides/${g.slug}/`, lastmod: g.updatedAt.slice(0, 10) })),
  ];

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${entries
  .map((e) => `  <url><loc>${SITE_URL}${e.path}</loc><lastmod>${e.lastmod}</lastmod></url>`)
  .join('\n')}
</urlset>`;

  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
