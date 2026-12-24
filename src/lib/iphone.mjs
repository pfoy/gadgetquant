import { byId } from './devices.mjs';

// Width and height in portrait pixels. Diagonal of the full rectangle in inches.
export const phones=[
  ['gq-0001',111850,1170,2532,6.06,20,'Lightning'],
  ['gq-0002',111831,1179,2556,6.12,20,'USB-C'],
  ['gq-0003',121029,1179,2556,6.12,22,'USB-C'],
].map(([id,page,width,height,diagonal,playback,port])=>({
  ...byId.get(id),width,height,diagonal,playback,port,
  ppi:460,capacity:[128,256,512],battery:'Lithium-ion',
  specs:'https://support.apple.com/en-us/'+page,
}));

export const launches=[
  {id:'gq-0001',announced:'2022-09-07',preorder:'2022-09-09',released:'2022-09-16',
    notice:'https://www.apple.com/newsroom/2022/09/apple-introduces-iphone-14-and-iphone-14-plus/',
    arrival:'https://www.apple.com/newsroom/2022/09/iphone-14-lineup-apple-watch-series-8-and-new-apple-watch-se-arrive-worldwide/',state:'released',revisions:[]},
  {id:'gq-0002',announced:'2023-09-12',preorder:'2023-09-15',released:'2023-09-22',
    notice:'https://www.apple.com/newsroom/2023/09/apple-debuts-iphone-15-and-iphone-15-plus/',
    arrival:'https://www.apple.com/newsroom/2023/09/iphone-15-lineup-and-new-apple-watch-lineup-arrive-worldwide/',state:'released',revisions:[]},
  {id:'gq-0003',announced:'2024-09-09',preorder:'2024-09-13',released:'2024-09-20',
    notice:'https://www.apple.com/newsroom/2024/09/apple-introduces-iphone-16-and-iphone-16-plus/',
    arrival:'https://www.apple.com/newsroom/2024/09/the-iphone-16-lineup-airpods-4-apple-watch-series-10-arrive-around-the-world/',state:'released',revisions:[]},
];
export function validateLaunch(item) {
  const valid = date => /^\d{4}-\d{2}-\d{2}$/.test(date) && Number.isFinite(Date.parse(date)) && new Date(date).toISOString().slice(0,10)===date;
  if (!byId.has(item.id) || !valid(item.announced) || !item.notice || !['announced','revised','cancelled','released'].includes(item.state)) throw Error('Invalid announcement');
  if (item.preorder && (!valid(item.preorder) || item.preorder<item.announced)) throw Error('Invalid preorder');
  if (item.state==='released') {
    if (!item.arrival || !valid(item.released) || item.released<(item.preorder||item.announced)) throw Error('Invalid release');
  } else if (item.released || item.arrival) throw Error('Unconfirmed release');
  if (['revised','cancelled'].includes(item.state) && !item.revisions.length) throw Error('Missing source history');
  let previous=item.announced;
  for (const change of item.revisions) {
    if (!valid(change.date) || change.date<previous || !change.url || !change.note) throw Error('Invalid revision');
    previous=change.date;
  }
}
launches.forEach(validateLaunch);


// Editorial observations of advertised launch prices, not an offer feed.
export const priceHistory=launches.map(event=>({
  id:event.id, date:event.announced, source:event.notice, checked:'2026-12-14',
  seller:'Apple',market:'US',condition:'New',gb:128,currency:'USD',amount:799,
  tax:null,bundle:null,
  activation:{
    'gq-0001':'Includes a $30 discount for carrier activation.',
    'gq-0002':'Includes a $30 discount for activating with AT&T, T-Mobile or Verizon.',
    'gq-0003':null,
  }[event.id],
}));

// Older announcements have different storage tiers. Keep comparison cohorts separate.
export const profilePrices=[
  ...priceHistory,
  ...[
    ['gq-0008','2019-09-10',64,699,'apple-introduces-dual-camera-iphone-11',null],
    ['gq-0007','2020-10-13',64,799,'apple-announces-iphone-12-and-iphone-12-mini-a-new-era-for-iphone-with-5g','Includes a $30 AT&T or Verizon activation discount.'],
    ['gq-0006','2021-09-14',128,799,'apple-introduces-iphone-13-and-iphone-13-mini','Includes a $30 carrier activation discount.']
  ].map(([id,date,gb,amount,slug,activation])=>({
    id,date,gb,amount,activation,seller:'Apple',market:'US',condition:'New',currency:'USD',
    checked:'2026-12-15',tax:null,bundle:null,
    source:'https://www.apple.com/newsroom/'+date.slice(0,7).replace('-','/')+'/'+slug+'/'
  }))
];

export const profileSpecs=[
  ...phones,
  ...[
    ['gq-0008',111865,828,1792,17],
    ['gq-0007',111876,1170,2532,17],
    ['gq-0006',111872,1170,2532,19],
  ].map(([id,page,width,height,playback])=>({
    id,width,height,playback,diagonal:6.06,specs:'https://support.apple.com/en-us/'+page,
  }))
];
