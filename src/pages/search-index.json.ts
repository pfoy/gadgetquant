import type { APIRoute } from 'astro';
import { CALCULATORS } from '../config';
import { getAllNews, getAllGuides } from '../lib/content';

export const GET: APIRoute = () => {
  const items = [
    { type: 'Tracker', title: 'CISA Known Exploited Vulnerabilities (KEV) Tracker', url: '/security/', excerpt: 'Live federal catalog of 1,826 actively exploited CVEs across Apple, Microsoft, Google, Cisco, and Fortinet.' },
    { type: 'Tracker', title: '2026 US CPSC Electronics & Battery Recall Tracker', url: '/recalls/', excerpt: 'Live consumer electronics, power bank, charger, and lithium-ion battery recalls from saferproducts.gov.' },
    { type: 'Tracker', title: 'Consumer Tech & Silicon Giants SEC 10-K Scoreboard', url: '/companies/', excerpt: 'Audited annual revenue, net income, margins, and R&D spend across 12 tech hardware and silicon leaders.' },
    ...CALCULATORS.map((c) => ({
      type: 'Calculator',
      title: c.title,
      url: `/calculators/${c.slug}/`,
      excerpt: c.description,
    })),
    ...getAllNews().map((n) => ({
      type: 'News',
      title: n.title,
      url: `/news/${n.slug}/`,
      excerpt: n.excerpt,
    })),
    ...getAllGuides().map((g) => ({
      type: 'Guide',
      title: g.title,
      url: `/guides/${g.slug}/`,
      excerpt: g.excerpt,
    })),
  ];

  return new Response(JSON.stringify(items), {
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
  });
};
