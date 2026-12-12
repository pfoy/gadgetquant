import type { APIRoute } from 'astro';
import { CALCULATORS } from '../config';
import { getAllNews, getAllGuides } from '../lib/content';
import hwData from '../data/hardware_companies.json';
import kevData from '../data/cisa_kev.json';
import { SECURITY_VENDORS } from '../data/security_vendors';
import { GLOSSARY_TERMS } from '../data/glossary';

export const GET: APIRoute = () => {
  const byVendor = (kevData as any).byVendor || {};
  const items = [
    { type: 'Tracker', title: 'CISA Known Exploited Vulnerabilities (KEV) Tracker', url: '/security/', excerpt: `Live federal catalog of ${kevData.totalCount.toLocaleString()} actively exploited CVEs across Apple, Microsoft, Google, Cisco, and Fortinet.` },
    { type: 'Tracker', title: '2026 US CPSC Electronics & Battery Recall Tracker', url: '/recalls/', excerpt: 'Live consumer electronics, power bank, charger, and lithium-ion battery recalls from saferproducts.gov.' },
    { type: 'Tracker', title: 'Consumer Tech & Silicon Giants SEC 10-K Scoreboard', url: '/companies/', excerpt: 'Audited annual revenue, net income, margins, and R&D spend across 12 tech hardware and silicon leaders.' },
    { type: 'Glossary', title: 'Consumer Hardware, Silicon & Security Spec Glossary', url: '/glossary/', excerpt: `Engineering reference covering ${GLOSSARY_TERMS.length} hardware specs: OLED vs. Mini-LED, PWM, LTPO, Thunderbolt 5, USB-PD 3.1 EPR, PCIe 5.0, ATX 3.1, Wi-Fi 7 MLO, and CISA KEV.` },
    ...hwData.companies.map((c) => ({
      type: 'Company 10-K',
      title: `${c.name} (${c.ticker}) SEC 10-K Financials & R&D Intensity`,
      url: `/companies/${c.ticker.toLowerCase()}/`,
      excerpt: `${c.segment}: $${c.revenueB.toFixed(2)}B revenue, ${c.netMarginPct?.toFixed(1)}% net margin${c.rdB ? `, $${c.rdB.toFixed(2)}B R&D (${c.rdPctRev}% of rev)` : ''}.`,
    })),
    ...SECURITY_VENDORS.map((v) => {
      const s = byVendor[v.kevVendor];
      return {
        type: 'Security Hub',
        title: `${v.displayName} Security Patch Hub & CISA KEV Tracker`,
        url: `/security/${v.slug}/`,
        excerpt: `${s ? `${s.totalCount} CISA KEV CVEs (${s.added2026} in 2026). ` : ''}${v.shortDesc}`,
      };
    }),
    ...GLOSSARY_TERMS.map((t) => ({
      type: 'Glossary',
      title: `${t.term} (${t.category})`,
      url: `/glossary/${t.slug}/`,
      excerpt: t.summary,
    })),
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
