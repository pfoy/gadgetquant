/**
 * Centralized primary-source regulatory, statutory, and engineering standards registry for GadgetQuant.
 * Every numeric benchmark must cite an official .gov, standards body, or vendor specification document.
 */

export interface VerifiedFactSource {
  id: string;
  title: string;
  authority: string;
  citation: string;
  sourceUrl: string;
  verifiedDate: string;
}

export const FACT_SOURCES: Record<string, VerifiedFactSource> = {
  FAA_49_CFR_175_10: {
    id: 'FAA_49_CFR_175_10',
    title: 'FAA PackSafe Lithium-Ion Battery Passenger Carry-On Limits',
    authority: 'U.S. Federal Aviation Administration / DOT PHMSA',
    citation: '49 CFR 175.10(a)(18)',
    sourceUrl: 'https://www.faa.gov/hazmat/packsafe/lithium-batteries',
    verifiedDate: '2026-12-12',
  },
  EIA_RESIDENTIAL_KWH: {
    id: 'EIA_RESIDENTIAL_KWH',
    title: 'U.S. Average Residential Price of Electricity to Ultimate Customers',
    authority: 'U.S. Energy Information Administration (EIA)',
    citation: 'Electric Power Monthly, Table 5.6.A',
    sourceUrl: 'https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a',
    verifiedDate: '2026-12-12',
  },
  CISA_KEV: {
    id: 'CISA_KEV',
    title: 'Known Exploited Vulnerabilities catalog data',
    authority: 'Cybersecurity and Infrastructure Security Agency',
    citation: 'KEV JSON catalog',
    sourceUrl: 'https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json',
    verifiedDate: '2026-12-14',
  },
  CISA_BOD_26_04: {
    id: 'CISA_BOD_26_04',
    title: 'Prioritizing Security Updates Based on Risk',
    authority: 'Cybersecurity and Infrastructure Security Agency',
    citation: 'Binding Operational Directive 26-04',
    sourceUrl: 'https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk',
    verifiedDate: '2026-12-14',
  },
  CISA_BOD_22_01: {
    id: 'CISA_BOD_22_01',
    title: 'Reducing the Significant Risk of Known Exploited Vulnerabilities',
    authority: 'Cybersecurity and Infrastructure Security Agency (CISA)',
    citation: 'Binding Operational Directive 22-01 (KEV Catalog)',
    sourceUrl: 'https://www.cisa.gov/known-exploited-vulnerabilities-catalog',
    verifiedDate: '2026-12-12',
  },
  NIST_BINARY_PREFIXES: {
    id: 'NIST_BINARY_PREFIXES',
    title: 'SI Decimal Prefixes vs. IEC Binary Prefixes for Digital Storage',
    authority: 'National Institute of Standards and Technology (NIST) / IEC 80000-13',
    citation: 'NIST Reference on Constants, Units, and Uncertainty (Binary Multiples)',
    sourceUrl: 'https://physics.nist.gov/cuu/Units/binary.html',
    verifiedDate: '2026-12-12',
  },
  APPLE_PRORES_WP: {
    id: 'APPLE_PRORES_WP',
    title: 'Apple ProRes Target Data Rates by Resolution and Frame Rate',
    authority: 'Apple Inc.',
    citation: 'Apple ProRes White Paper (UHD 3840x2160 at 59.94 fps)',
    sourceUrl: 'https://www.apple.com/final-cut-pro/docs/Apple_ProRes.pdf',
    verifiedDate: '2026-12-12',
  },
  INTEL_ATX_3_1: {
    id: 'INTEL_ATX_3_1',
    title: 'ATX Version 3.1 Multi-Rail Desktop Platform Power Supply Design Guide',
    authority: 'Intel Corporation',
    citation: 'ATX 3.1 Design Guide Rev 2.1a (12V-2x6 & Power Excursion Limits)',
    sourceUrl: 'https://edc.intel.com/content/www/us/en/design/ipla/software-development-platforms/client/platforms/alder-lake-desktop/atx-version-3-0-multi-rail-desktop-platform-power-supply-design-guide/',
    verifiedDate: '2026-12-12',
  },
  USB_PD_3_1: {
    id: 'USB_PD_3_1',
    title: 'USB Power Delivery Specification Revision 3.1 (Extended Power Range)',
    authority: 'USB Implementers Forum (USB-IF)',
    citation: 'USB-PD 3.1 Spec (SPR 100W / EPR 240W)',
    sourceUrl: 'https://www.usb.org/document-library/usb-power-delivery',
    verifiedDate: '2026-12-12',
  },
  SNELLEN_ACUITY: {
    id: 'SNELLEN_ACUITY',
    title: 'Standard 20/20 Visual Acuity Angular Resolution Threshold',
    authority: 'ISO 8596 / Clinical Optometry Standard',
    citation: '1 arcminute (1/60 degree) minimum angle of resolution',
    sourceUrl: 'https://www.iso.org/standard/69042.html',
    verifiedDate: '2026-12-12',
  },
};

/** FAA 49 CFR 175.10(a)(18) Lithium-Ion Battery Carry-On Limits */
export const FAA_BATTERY = {
  standardLimitWh: 100,
  airlineApprovalMaxWh: 160,
  maxSpareWithApproval: 2,
  nominalLiIonVoltageV: 3.7,
  equivMahAt37V: 27027, // 100 Wh / 3.7 V * 1000
  source: FACT_SOURCES.FAA_49_CFR_175_10,
} as const;

/** US EIA Electric Power Monthly Table 5.6.A Residential Electricity Benchmarks */
export const EIA_ELECTRICITY = {
  usResidentialAvgUsdPerKwh: 0.1817, // 18.17 cents/kWh
  usResidentialAvgCentsPerKwh: 18.17,
  lowRegionRangeUsdPerKwh: 0.13,
  highRegionRangeUsdPerKwh: 0.28,
  source: FACT_SOURCES.EIA_RESIDENTIAL_KWH,
} as const;

/** NIST / IEC 80000-13 Decimal vs. Binary Storage Conversion Constants */
export const STORAGE_MATH = {
  decimalGbBytes: 1_000_000_000,
  binaryGibBytes: 1_073_741_824, // 2^30
  gbToGibRatio: 1_000_000_000 / 1_073_741_824, // 0.9313225746
  tbToTibRatio: 1_000_000_000_000 / Math.pow(1024, 4), // 0.9094947018
  proRes422Hq4k60Mbps: 1768, // Apple ProRes White Paper (3840x2160 @ 59.94p)
  proRes422Std4k60Mbps: 1178, // Apple ProRes White Paper (3840x2160 @ 59.94p)
  sourceNist: FACT_SOURCES.NIST_BINARY_PREFIXES,
  sourceProRes: FACT_SOURCES.APPLE_PRORES_WP,
} as const;

/** Intel ATX 3.1 Power Excursion & Efficiency Constants */
export const ATX_3_1 = {
  max12V2x6Watts: 600,
  excursion100usPct: 200,
  excursion1msPct: 180,
  excursion10msPct: 160,
  excursion100msPct: 120,
  holdUpTimeMs: 12,
  gold50LoadEfficiency: 0.9,
  source: FACT_SOURCES.INTEL_ATX_3_1,
} as const;

/** Display Angular Resolution Constant (1 arcminute = 1/60 deg => 1 / (2 * tan(0.5/60 deg)) ~= 3437.75) */
export const DISPLAY_OPTICS = {
  retinaConstantInchPpi: 3437.75,
  pixelsPerDegreeThreshold: 57.3,
  mmPerInch: 25.4,
  source: FACT_SOURCES.SNELLEN_ACUITY,
} as const;
