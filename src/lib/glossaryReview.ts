import type { GLOSSARY_TERMS } from '../data/glossary';
const reference: Record<string,string> = {
  "usb-pd-3-1-epr": "https://www.usb.org/usb-charger-pd"
};
export const reviewedSource = (t:typeof GLOSSARY_TERMS[number]) =>
  t.comparisonTable?.rows.length && t.keySpecs.length ? reference[t.slug] : undefined;
