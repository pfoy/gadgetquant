import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {batteryIndex,labelDetail} from '../src/lib/catalog.mjs';
import {devices} from '../src/lib/devices.mjs';
const {notices}=JSON.parse(readFileSync('src/data/power_bank_notices.json'));
const banks=batteryIndex(notices);
assert.equal(banks.filter(b=>b.kind==='Model').length,83);
assert.equal(banks.length,227);
assert.deepEqual(banks.filter(b=>b.kind==='Product ID').map(b=>b.code).sort(),
  ['B00LRK8EVO','B00LRK8HJ8','B00LRK8I7O','B00LRK8IV0','B00LRK8JDC','B00ZQ4JQAA']);
assert.equal(banks.find(b=>b.code==='14362').kind,'Style number');
assert.equal(banks.find(b=>b.code==='1813582').kind,'PO number');
assert.throws(()=>batteryIndex([...notices,{number:'test',models:['14362'],related:[]}]),/Conflicting/);
assert.equal(new Set([...banks,...devices].map(d=>d.id)).size,banks.length+devices.length);
assert.throws(()=>batteryIndex([...notices,notices[0]]),/Duplicate/);
console.log(devices.length,'phones and',banks.length,'battery keys');
import {supportFor} from '../src/lib/support.mjs';
assert.deepEqual(devices.slice(5).map(d=>d.model),['A2482','A2172','A2111']);
assert.equal(supportFor('gq-0001','2026-12-14').releases[0].version,'iOS 27.2.1');
assert.equal(supportFor('gq-0008','2026-12-15').releases[0].version,'iOS 27.3');
assert.equal(banks.find(b=>b.code==='E33A').brands.length,2);
assert(banks.some(b=>b.linked.size));
for(const b of banks){
  assert.deepEqual(b.rows,notices.filter(n=>n.models.includes(b.code)||n.label?.codes.includes(b.code)));
  for(const n of b.linked.values()) assert(!n.models.includes(b.code));
}
assert.throws(()=>batteryIndex([{number:'1',models:['x'],related:[{number:'2'}]}]),/Missing/);
import {ageLabel} from '../src/lib/catalog.mjs';
import {horizon} from '../src/lib/decision.mjs';
assert.match(ageLabel('2026-12-01','2027-01-01'),/Over 30/);
assert.match(ageLabel('2026-12-01','2026-12-31'),/Snapshot/);
const today='2026-12-15', pixel=supportFor('gq-0004');
assert.match(horizon(pixel,10,today),/falls in/);
assert.match(horizon(pixel,12,today),/2 months beyond/);
assert.match(horizon({...pixel,through:'2028-10'},12,today),/10 months between/);
assert.match(horizon(pixel,1,'2027-11-01'),/passed/);
assert.match(horizon(supportFor('gq-0005'),12,today),/Provisional/);
assert.match(horizon(supportFor('gq-0003'),12,today),/Unknown/);
assert.throws(()=>horizon(pixel,1.5,today));
import {repairPlan,describePlan,cents} from '../src/lib/decision.mjs';
for(const v of ['','-1','1e2','1.999','1000000.01']) assert.throws(()=>cents(v));
assert.equal(cents('1.01'),101);
const quotes={repair:'100',purchase:'200',sale:'50',keepResale:'50',newResale:'100'};
const plan=repairPlan(24,quotes);
assert.equal(plan.difference,0);
assert.equal(plan.lowerKeep,-1000);
assert.equal(plan.lowerNew,2000);
assert.match(describePlan(plan),/Equal cost/);
assert.match(describePlan(repairPlan(1,{...quotes,purchase:'0'})),/free repair/);
import {charging,checkKit} from '../src/lib/charging.mjs';
for(const d of devices){
  const profile=charging(d);
  assert(profile.guide.startsWith('https://'));
  const port=d.maker==='Apple'&&Number(d.generation)<15?'Lightning':'USB-C';
  for(const socket of ['USB-C','USB-A']) for(const from of ['USB-C','USB-A']) for(const to of ['USB-C','Lightning']) for(const mode of ['pd','pps','other']){
    const result=checkKit(profile,socket,from+'/'+to,mode);
    assert.equal(result.includes('Both ends fit'),socket===from&&to===port);
    assert.equal(result.includes('fast-charge'),socket===from&&socket==='USB-C'&&to===port&&mode==='pd'&&d.maker==='Apple');
  }
}
assert.throws(()=>charging({id:'other'}));
import {profilePrices} from '../src/lib/iphone.mjs';
import {offer} from '../src/lib/decision.mjs';
assert.equal(new Set(profilePrices.map(p=>p.id)).size,6);
assert.deepEqual(profilePrices.slice(3).map(p=>[p.gb,p.amount]),[[64,699],[64,799],[128,799]]);
const deal={price:'700',extras:'60',trade:'100',plan:'10',credit:'20',exit:'50'};
assert.deepEqual(offer(deal,24,12),{base:66000,full:42000,early:59000,lost:24000});
assert.throws(()=>offer(deal,24,25));
assert.throws(()=>offer(deal,0,0));
for(const file of ['Offer','DevicePlan','Charging']){
  const component=readFileSync('src/components/'+file+'.astro','utf8');
  assert(!/localStorage|fetch\(|sessionStorage/.test(component));
}
assert.equal(offer(deal,24,24).early,offer(deal,24,24).full);

assert.equal(notices.filter(n=>n.models.length||n.label).length,70);
const bead=notices.find(n=>n.number==='20-013');
assert.equal(banks.find(b=>b.code==='545929').kind,'SKU');
assert.equal(banks.find(b=>b.code==='191518582543').kind,'UPC');
assert.match(labelDetail(bead,'545929'),/Black · UPC 191518582543/);
assert.match(labelDetail(bead,'191518582574'),/Iridescent Blue · SKU 545932/);
const broken=structuredClone(bead);
broken.label.pairs['545929'].other='191518582574';
assert.throws(()=>labelDetail(broken,'545929'),/Invalid paired/);
