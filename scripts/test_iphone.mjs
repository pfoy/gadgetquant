import {readFileSync} from 'node:fs';
import {strict as assert} from 'node:assert';
import {phones} from '../src/lib/iphone.mjs';
const route='/iphone-comparison/';
const html=readFileSync('dist'+route+'index.html','utf8');
assert.deepEqual(phones.map(p=>p.playback),[20,20,22]);
assert.deepEqual(phones.map(p=>p.port),['Lightning','USB-C','USB-C']);
for(const d of phones){
  const card=html.split('id="'+d.id+'"')[1].split('</article>')[0];
  for(const item of [d.model,d.specs,d.width,d.height,d.port,d.playback,d.diagonal,d.ppi,'128 / 256 / 512']) assert(card.includes(item),item);
  assert(Math.abs(Math.hypot(d.width,d.height)/d.diagonal-d.ppi)<1);
}
for(const page of ['security/phone-support/index.html','sitemap-index.xml','search-index.json']) assert(readFileSync('dist/'+page,'utf8').includes(route));
console.log('Three iPhone models, display estimates, sources and discovery passed');
import {launches,validateLaunch} from '../src/lib/iphone.mjs';
assert.deepEqual(launches.map(l=>l.id),phones.map(p=>p.id));
for (const item of launches) {
  for(const key of ['notice','arrival','announced','preorder','released']) assert(html.includes(item[key]));
  assert.equal(Date.parse(item.released)-Date.parse(item.preorder),7*86400000);
}
const first=launches[0];
assert.throws(()=>validateLaunch({...first,state:'cancelled'}));
assert.throws(()=>validateLaunch({...first,preorder:'2022-09-01'}));
assert.throws(()=>validateLaunch({...first,released:'2022-09-31'}));
for (const state of ['revised','cancelled']) {
  const mock={...first,state,released:null,arrival:null};
  assert.throws(()=>validateLaunch(mock));
  validateLaunch({...mock,revisions:[{date:'2022-09-09',note:'fixture',url:'https://example.org'}]});
}
assert(html.includes('/calculators/device-tco/#decision'));
assert(readFileSync('dist/calculators/device-tco/index.html','utf8').includes('id="decision"'));
console.log('US launch dates, revision, cancellation and ownership path passed');
import {priceHistory} from '../src/lib/iphone.mjs';
for (const p of priceHistory) {
  const block=html.split('data-price="'+p.id+'"')[1].split('</p>')[0];
  for (const token of ['128 GB','USD $799',p.source,p.date,p.checked,p.activation?'$30':'unverified']) assert(block.includes(token),token);
  assert.equal(p.tax,null);
}
console.log('Dated historical starting prices and activation limits passed');
assert.equal(new Set(priceHistory.map(r=>r.id)).size,3);
assert.equal(priceHistory.filter(r=>r.activation===null).length,1);
for(const term of ['bill credit','refurbished','membership','unlocked','no observations between']) assert(html.includes(term));
assert(!html.includes('"@type":"Offer"'));
