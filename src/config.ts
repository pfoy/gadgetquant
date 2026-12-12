export const SITE_NAME = 'GadgetQuant';
export const SITE_URL = 'https://gadgetquant.com';
export const SITE_TAGLINE = 'Quantitative Consumer Tech, Silicon Financials, CISA Security & Battery Safety';
export const SITE_DESCRIPTION =
  'Live CISA Known Exploited Vulnerabilities, US CPSC consumer electronics and lithium-ion battery recalls, audited SEC 10-K hardware financials, and tech calculators.';
export const INDEXNOW_KEY = 'gq61e48b2d9a7c3f05e12b8a4d6c9f7e';
export const EDITORIAL_EMAIL = 'editorial@gadgetquant.com';

export const NAV_LINKS = [
  { label: 'Security (KEV)', href: '/security/' },
  { label: 'Recalls', href: '/recalls/' },
  { label: 'Tech Giants', href: '/companies/' },
  { label: 'Calculators', href: '/calculators/' },
  { label: 'Glossary', href: '/glossary/' },
  { label: 'News', href: '/news/' },
  { label: 'Guides', href: '/guides/' },
];

export const CALCULATORS = [
  {
    slug: 'display-ppi',
    title: 'Display PPI, Megapixels & Retina Viewing Distance Calculator',
    shortTitle: 'Display PPI & Retina',
    category: 'Display Lab',
    description:
      'Compute exact Pixels Per Inch (PPI), dot pitch, aspect ratio, and Retina angular resolution thresholds for smartphones, laptops, and monitors.',
  },
  {
    slug: 'battery-charge-time',
    title: 'USB-C Battery (mAh to Wh), FAA Limit & Fast-Charge Calculator',
    shortTitle: 'Battery Wh & Charge',
    category: 'Power & Batteries',
    description:
      'Convert mAh power banks into Watt-hours, verify FAA 100 Wh airline carry-on legality, and estimate USB-PD 0-80% and 0-100% charge times.',
  },
  {
    slug: 'pc-power-wattage',
    title: 'PC PSU Wattage & Annual Gaming Electricity Cost Calculator',
    shortTitle: 'PC PSU & Power Bill',
    category: 'PC Hardware',
    description:
      'Size your 80+ power supply with safe transient-spike headroom for modern GPUs/CPUs and calculate annual electricity costs at your local kWh rate.',
  },
  {
    slug: 'device-tco',
    title: 'Smartphone & Laptop Upgrade Cost-Per-Day (TCO) Calculator',
    shortTitle: 'Device Upgrade TCO',
    category: 'Tech Economics',
    description:
      'Compare true monthly and daily ownership cost net of trade-in value and AppleCare across 2-year, 3-year, and 5-year upgrade cycles.',
  },
  {
    slug: 'storage-bitrate',
    title: 'SSD / SD Card Usable Capacity & 4K Video Bitrate Calculator',
    shortTitle: 'Storage & 4K Bitrate',
    category: 'Storage & Media',
    description:
      'Calculate real binary GiB usable capacity on SSDs and SD cards plus maximum recording hours across 4K60 ProRes, 4K H.265, and RAW photography.',
  },
];
