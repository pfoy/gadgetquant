import { byId } from './devices.mjs';

export const checked = '2026-12-15';
export const sources = {
  ios:'https://support.apple.com/en-us/100100',
  pixelPolicy:'https://support.google.com/pixelphone/answer/4457705?hl=en',
  pixelStart:'https://support.google.com/pixelphone/answer/15738422?hl=en',
  pixelRelease:'https://support.google.com/pixelphone/thread/479958812',
  s23:'https://news.samsung.com/us/samsung-new-galaxy-s23-series-take-passions-further-designed-premium-experience-today-beyond-unpacked-2023/',
  s24:'https://news.samsung.com/us/enter-new-era-of-mobile-ai-samsung-galaxy-s24-series/',
  knox:'https://www.samsungknox.com/en/knox-platform/supported-devices',
  cadence:'https://security.samsungmobile.com/workScope.smsb',
  galaxyRelease:'https://doc.samsungmobile.com/SM-S921U1/028715240131/eng.html',
};

// Append a new observation when a promise changes. Never overwrite an earlier observation.
export const observations = [
  {
    ids:['gq-0001','gq-0002','gq-0003'], checked:'2026-12-14',
    promise:'US minimum duration unknown. Apple lists eligible devices for each update.',
    policySources:['ios'], cadence:'No fixed interval verified', through:null, end:null,
    releases:[{date:'2026-11-09',version:'iOS 27.2.1',scope:'iPhone 11 and later',source:'ios'}],
  },
  {
    ids:['gq-0004'], checked:'2026-12-14',
    promise:'Five years of OS and security updates from first US Google Store availability in October 2022.',
    policySources:['pixelStart','pixelPolicy'], cadence:'Monthly rollout observed, timing varies by carrier',
    through:'2027-10', end:null,
    basis:'Calculated from the first US sale month plus five years. A later purchase does not restart this period.',
    releases:[{date:'2026-12',version:'CP4A.261205.008.B2',scope:'Pixel 7 global build, staged Android 17 rollout',source:'pixelRelease'}],
  },
  {
    ids:['gq-0005'], checked:'2026-12-14',
    promise:'Seven generations of OS upgrades and seven years of security updates.',
    policySources:['s24','knox','cadence'], cadence:'Monthly security list, subject to change',
    through:'2031-01', end:null,
    basis:'Samsung Knox lists January 2031 for Galaxy S24. We could read the indexed listing only. Confirm the model and carrier before relying on this month.',
    releases:[{date:'2026-10-21',version:'S921U1UEU6EZIF',scope:'SM-S921U1 only. The retail SKU above has no confirmed firmware match.',source:'galaxyRelease'}],
  },
];

observations.push({
  ...observations[0], ids:['gq-0001','gq-0002','gq-0003','gq-0006','gq-0007','gq-0008'],
  checked:'2026-12-15',
  releases:[{date:'2026-12-14',version:'iOS 27.3',scope:'iPhone 11 and later',source:'ios'}, ...observations[0].releases],
});

export const galaxyHistory = [
  {year:2023, model:'Galaxy S23 series',os:4,security:5,source:'s23'},
  {year:2024, model:'Galaxy S24 series',os:7,security:7,source:'s24'},
];

export function supportFor(id, asOf=checked) {
  if (!byId.has(id)) return null;
  return observations.filter(o=>o.ids.includes(id) && o.checked<=asOf)
    .sort((a,b)=>b.checked.localeCompare(a.checked))[0] ?? null;
}
export function remaining(through, asOf=checked) {
  if (through===null) return null;
  const monthIndex = date => Number(date.slice(0,4))*12+Number(date.slice(5,7));
  return monthIndex(through)-monthIndex(asOf);
}
