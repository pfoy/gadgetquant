// Permanent public keys. Never derive these from titles or reuse retired keys.
const apple = 'https://support.apple.com/en-us/108044';
const pixel = 'https://support.google.com/pixelphone/answer/7158570?hl=en';
const galaxy = 'https://image-us.samsung.com/SamsungUS/business/solutions/industries/government/msrp-price-sheets/07142025/Samsung-HHP-MSRP-Price-File-%28June-2025%29.pdf';
function device(id, maker, family, generation, variant, model, sku, source, checked='2026-12-14') {
  return {id, maker, family, generation, name:family+' '+generation, variant,
    region:'US', revision:null, model, sku, source, checked};
}
export const devices = [
  device('gq-0001','Apple','iPhone','14','US base model','A2649',null,apple),
  device('gq-0002','Apple','iPhone','15','US base model','A2846',null,apple),
  device('gq-0003','Apple','iPhone','16','US base model','A3081',null,apple),
  device('gq-0004','Google','Pixel','7','5G mmWave and sub-6 GHz','GQML3',null,pixel),
  device('gq-0005','Samsung','Galaxy','S24','Unlocked, Onyx Black, 128 GB',null,'SM-S921UZKAXAA',galaxy),
  device('gq-0006','Apple','iPhone','13','US base model','A2482',null,apple,'2026-12-15'),
  device('gq-0007','Apple','iPhone','12','US base model','A2172',null,apple,'2026-12-15'),
  device('gq-0008','Apple','iPhone','11','Base model shared with Canada','A2111',null,apple,'2026-12-15'),
];

export function indexDevices(rows) {
  const index = new Map();
  const codes = new Set();
  for (const row of rows) {
    if (!/^gq-\d{4}$/.test(row.id) || index.has(row.id)) throw Error('Invalid or duplicate device ID');
    if (!row.model && !row.sku) throw Error('Missing product identifier');
    for (const code of [row.model,row.sku].filter(Boolean)) {
      const key = [row.maker,row.region,code,row.revision].join('/');
      if (codes.has(key)) throw Error('Ambiguous device identifier');
      codes.add(key);
    }
    index.set(row.id,row);
  }
  return index;
}
export const byId = indexDevices(devices);
