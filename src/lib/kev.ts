import data from '../data/cisa_kev.json';
export const kev = data;
export type Entry = (typeof data.catalog.vulnerabilities)[number];

export function percent(n: number, total: number) {
  return total ? (100*n/total).toFixed(1)+'%' : 'Unavailable';
}

// Labels describe the catalog row. They do not establish device applicability.
export function deviceGroup({vendorProject:v, product:p}:Entry) {
  if ((v==='Apple' && /^iOS\b/.test(p)) || v==='Android' && /^Android (OS|Kernel)$/.test(p) ||
      (v==='Google' && p==='Pixel')) return 'Phones and tablets';
  if ((v==='Google' && /^(Chrome|Chromium)\b/.test(p)) ||
      (v==='Mozilla' && /^Firefox\b/.test(p))) return 'Browsers';
  if (/\bRouters?\b/i.test(p) && ['TP-Link','D-Link','ASUS','Zyxel','DrayTek','Tenda'].includes(v)) return 'Routers';
  if ((v==='QNAP' && (/\bNAS\b/.test(p) || p==='QTS')) ||
      (v==='Synology' && p==='DiskStation Manager (DSM)')) return 'Network storage';
  return 'Other labels';
}

export function topProducts(rows:Entry[]) {
  const counts = new Map<string,number>();
  for (const {vendorProject,product} of rows) {
    const key = vendorProject+' · '+product;
    counts.set(key,(counts.get(key) ?? 0)+1);
  }
  return [...counts].sort(([a,x],[b,y]) => y-x || a.localeCompare(b,'en')).slice(0,5);
}
