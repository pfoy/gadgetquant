import {devices} from '../lib/devices.mjs';
import type { APIRoute } from 'astro';
import { SITE_URL, CALCULATORS } from '../config';
import { getAllNews, getAllGuides } from '../lib/content';
import hwData from '../data/hardware_companies.json';
import { SECURITY_VENDORS } from '../data/security_vendors';
import { GLOSSARY_TERMS } from '../data/glossary';
import devicesDb from '../data/devices.json';

export const GET: APIRoute = () => {
  const today = new Date().toISOString().slice(0, 10);
  const staticUrls = [
    '/devices/',
    ...devices.map(d=>'/devices/'+d.id+'/'),
    ...devicesDb.devices.map(d=>'/devices/'+d.slug+'/'),
    '/compare/',
    '/ipad-comparison/',
    '/apple-watch-comparison/',
    '/esim-phones/',
    '/release-dates/',
    '/',
    '/security/',
    '/iphone-comparison/',
    '/security/phone-support/',
    '/security/kev-due-dates/',
    '/security/kev-stats/',
    '/recalls/',
    '/recalls/power-bank-recalls/',
    '/companies/',
    '/mac-lookup/',
    '/imei-check/',
    '/fcc-id-lookup/',
    '/gpu-hierarchy/',
    '/cpu-hierarchy/',
    '/bottleneck-calculator/',
    '/psu-wattage-calculator/',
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
    ...hwData.companies.map((c) => ({ path: `/companies/${c.ticker.toLowerCase()}/`, lastmod: today })),
    ...SECURITY_VENDORS.map((v) => ({ path: `/security/${v.slug}/`, lastmod: today })),
    ...GLOSSARY_TERMS.map((t) => ({ path: `/glossary/${t.slug}/`, lastmod: today })),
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
