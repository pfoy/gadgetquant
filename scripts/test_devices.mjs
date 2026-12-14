import assert from 'node:assert/strict';
import {devices,byId,indexDevices} from '../src/lib/devices.mjs';
const approved = ['checked','family','generation','id','maker','model','name','region','revision','sku','source','variant'];
for (const row of devices) {
  assert.deepEqual(Object.keys(row).sort(),approved);
  assert.equal(row.region,'US');
  assert.match(row.source,/^https:\/\/(support\.apple\.com|support\.google\.com|image-us\.samsung\.com)\//);
  assert.equal(new Date(row.checked).toISOString().slice(0,10),row.checked);
  assert.equal(byId.get(row.id),row);
}
for (const [id,code] of Object.entries({'gq-0001':'A2649','gq-0002':'A2846','gq-0003':'A3081','gq-0004':'GQML3','gq-0005':'SM-S921UZKAXAA'})) {
  const row=byId.get(id);
  assert.equal(row.model ?? row.sku,code);
}
const first=devices[0];
assert.throws(()=>indexDevices([...devices,first]),/duplicate/);
assert.throws(()=>indexDevices([...devices,{...first,id:'gq-0099'}]),/Ambiguous/);
assert.throws(()=>indexDevices([{...first,model:null}]),/Missing/);
assert.equal(indexDevices([{...first,name:'Renamed'}]).get(first.id).model,first.model);
assert.equal(byId.get('A2846'),undefined);
console.log(devices.length,'public US variants, identity and collision checks passed');

import {observations,checked,supportFor,remaining,galaxyHistory,sources} from '../src/lib/support.mjs';
const reviews = new Set();
for (const item of observations) {
  for (const id of item.ids) {
    assert(byId.has(id));
    assert(!reviews.has(id+item.checked));
    reviews.add(id+item.checked);
  }
  for (const source of item.policySources) assert(sources[source]);
  for (const release of item.releases) {
    assert(release.date<=item.checked && release.scope && sources[release.source]);
  }
}
for (const row of devices) assert(supportFor(row.id));
assert.equal(supportFor('unknown'),null);
assert.equal(supportFor('gq-0004','2026-12-13'),null);
assert.equal(remaining(supportFor('gq-0001').through),null);
assert.equal(remaining('2027-01',checked),1);
assert.equal(remaining('2027-01','2027-02-01'),-1);
assert.equal(remaining('2027-01','2027-01-31'),0);
assert.deepEqual(galaxyHistory.map(o=>[o.os,o.security]),[[4,5],[7,7]]);
console.log('Support review, chronology, rollover and unknown checks passed');
