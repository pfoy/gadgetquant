import {devices} from '../lib/devices.mjs';
import type { APIRoute } from 'astro';
import { CALCULATORS } from '../config';
import { getAllNews, getAllGuides } from '../lib/content';
import hwData from '../data/hardware_companies.json';
import kevData from '../data/cisa_kev.json';
import { SECURITY_VENDORS } from '../data/security_vendors';
import { GLOSSARY_TERMS } from '../data/glossary';
import devicesDb from '../data/devices.json';

export const GET: APIRoute = () => {
  const byVendor = (kevData as any).byVendor || {};
  const items = [
    {type:'Directory',title:'Device directory',url:'/devices/',excerpt:'Find US phone models, battery codes in recall notices, and 359 flagship consumer tech device spec sheets.'},
    ...devices.map(d=>({type:'Device',title:d.name+' '+(d.model??d.sku),url:'/devices/'+d.id+'/',excerpt:d.maker+' · '+d.variant+' · US support, charging and repair decisions.'})),
    ...devicesDb.devices.map(d=>({type:'Device Spec',title:d.name,url:'/devices/'+d.slug+'/',excerpt:`${d.brand} ${d.category} (${d.releaseDate}, $${d.msrpUsd}): ${d.chip}, ${d.display}, ${d.battery}.`})),
    { type: 'Comparison', title: 'Universal Side-by-Side Device Spec Comparison Engine', url: '/compare/', excerpt: `Compare any 2 or 3 of ${devicesDb.count} smartphones, laptops, tablets, smartwatches, and headphones side by side.` },
    { type: 'Comparison', title: 'Apple iPad Comparison (Pro M5/M4 vs. Air M3 vs. mini vs. Base)', url: '/ipad-comparison/', excerpt: 'Side-by-side comparison of every recent Apple iPad model across chip, Tandem OLED vs. IPS, battery Wh, and MSRP.' },
    { type: 'Comparison', title: 'Apple Watch Comparison (Ultra 3 vs. Series 11 vs. Series 10 vs. SE)', url: '/apple-watch-comparison/', excerpt: 'Compare Apple Watch Ultra 3, Series 11, Series 10, and SE battery hours, display nits, weight, and 5G RedCap.' },
    { type: 'Directory', title: `eSIM-Compatible Phones & Devices (${devicesDb.esimCount} Models)`, url: '/esim-phones/', excerpt: 'Filterable directory of verified eSIM smartphones, tablets, laptops, and smartwatches with travel eSIM lock guidance.' },
    { type: 'Tracker', title: 'Apple, Samsung & Google Hardware Release Dates & Launch Cycles', url: '/release-dates/', excerpt: 'Historical launch calendar and annual refresh intervals across iPhone, MacBook, iPad, Galaxy S/Z, and Pixel.' },
    { type: 'Tracker', title: 'CISA Known Exploited Vulnerabilities (KEV) Tracker', url: '/security/', excerpt: `Live federal catalog of ${kevData.totalCount.toLocaleString()} actively exploited CVEs across Apple, Microsoft, Google, Cisco, and Fortinet.` },
    { type: 'Comparison', title: 'iPhone 14, 15 and 16 compared', url: '/iphone-comparison/', excerpt: 'Compare US connectors, storage, battery playback and support.' },
    { type: 'Tracker', title: 'Phone software support comparison', url: '/security/phone-support/', excerpt: 'Compare iPhone 11 through 16, Pixel 7 and Galaxy S24 security update windows and release history.' },
    { type: 'Tracker', title: 'CISA KEV federal due dates', url: '/security/kev-due-dates/', excerpt: 'Check the next 30 days of federal deadlines and vendor update guidance.' },
    { type: 'Tracker', title: 'CISA KEV statistics by month', url: '/security/kev-stats/', excerpt: 'Track monthly catalog additions, median federal deadline intervals, product labels and known ransomware campaign use.' },
    { type: 'Tracker', title: 'US CPSC Electronics & Battery Recall Tracker', url: '/recalls/', excerpt: 'Search indexed CPSC notices by product, brand or recall number and check the official source.' },
    { type: 'Tracker', title: 'Power Bank & Battery Pack Recall Finder', url: '/recalls/power-bank-recalls/', excerpt: 'Look up an exact model, brand or CPSC notice number. Compare US recalls, expansions and reannouncements by year.' },
    { type: 'Tracker', title: 'Consumer Tech & Silicon Giants SEC 10-K Scoreboard', url: '/companies/', excerpt: 'Audited annual revenue, net income, margins, and R&D spend across 12 tech hardware and silicon leaders.' },
    { type: 'Lookup', title: 'MAC Address Lookup (IEEE OUI Vendor & Prefix Finder)', url: '/mac-lookup/', excerpt: 'Instant browser-side MAC address and IEEE OUI vendor lookup across 40,796 official IEEE MA-L prefixes, UAA/LAA bit flags, and IPv6 EUI-64.' },
    { type: 'Lookup', title: 'IMEI Check, Luhn Validator & TAC Brand Decoder', url: '/imei-check/', excerpt: 'Validate 15-digit IMEI numbers with ISO/IEC 7812-1 Luhn math, decode 8-digit TAC smartphone models, GSMA RBI regions, and CTIA stolen-phone portals.' },
    { type: 'Lookup', title: 'FCC ID Lookup, Grantee Code Parser & OET Filing Finder', url: '/fcc-id-lookup/', excerpt: 'Parse 3-character and 5-character FCC Grantee Codes and Product Codes across 60 major hardware manufacturers with direct FCC OET EAS search links.' },
    { type: 'Benchmark', title: 'GPU Benchmark Hierarchy (159 Desktop & Laptop GPUs)', url: '/gpu-hierarchy/', excerpt: 'Ranked 1080p, 1440p, 4K raster and ray-tracing scores, VRAM bandwidth, TDP, and MSRP across NVIDIA RTX 50/40/30, AMD RX 9000/7000/6000, Intel Arc, and Apple M-series.' },
    { type: 'Benchmark', title: 'CPU Benchmark Hierarchy (152 Desktop & Laptop CPUs)', url: '/cpu-hierarchy/', excerpt: 'Ranked single-core, multi-core, and gaming performance across AMD Ryzen 9000/7000 X3D, Intel Core Ultra 200S/14th-12th Gen, Apple M5/M4/M3, and Snapdragon X.' },
    { type: 'Calculator', title: 'PC CPU & GPU Bottleneck Calculator (152 CPUs x 159 GPUs)', url: '/bottleneck-calculator/', excerpt: 'Compute resolution-weighted CPU vs. GPU bottleneck percentages across 1080p, 1440p, 1440p Ultrawide, and 4K UHD with VRAM checks and balanced pairing advice.' },
    { type: 'Calculator', title: 'Component-Level ATX 3.1 PSU Wattage Calculator', url: '/psu-wattage-calculator/', excerpt: 'Select your exact CPU and GPU to calculate peak DC wattage, ATX 3.1 200% transient excursion headroom, 12V-2x6 requirements, and US EIA annual electricity cost.' },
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
        excerpt: `${s ? `${s.totalCount} CISA KEV CVEs (${s.addedThisYear} in ${kevData.year}). ` : ''}${v.shortDesc}`,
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
