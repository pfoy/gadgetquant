import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';

const mode = process.argv[2];
const html = readFileSync('dist/recalls/index.html', 'utf8');
const data = JSON.parse(readFileSync('src/data/cpsc_recalls.json'));
const schema = [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)]
  .map(m => JSON.parse(m[1])).find(s => s['@type'] === 'Dataset');
assert.equal(schema.dateModified, data.fetchedAt);
assert.ok(schema.description.includes(data.recalls.length + ' indexed'));
assert.ok(schema.temporalCoverage.endsWith(data.fetchedAt.slice(0,10)));
assert.match(html, /https:\/\/www.cpsc.gov\/Recalls"/);
assert.doesNotMatch(html, /Consumer Electronics Brand|Fire, burn, or electrical hazard/);
const rows = [...html.matchAll(/<article ([^>]+)>([\s\S]*?)<\/article>/g)].map(([,attrs,body], i) => {
  assert.ok(!attrs.includes('hidden'));
  assert.ok(body.includes('href="' + data.recalls[i].url + '"'));
  return { dataset: Object.fromEntries([...attrs.matchAll(/data-(\w+)="([^"]*)"/g)].map(m=>m.slice(1))),
    querySelector(selector) {
      assert.equal(selector,'h2 a');
      return {focus:()=>{this.focused=true;}};
    },
    textContent: body.replace(/<[^>]+>/g, '') };
});
assert.equal(rows.length, data.recalls.length);
const elements = {};
for (const [,id] of html.matchAll(/id="rec-(\w+)"/g)) elements[id] = {value:'', focus(){}};
elements.age.dataset = {date:data.fetchedAt.slice(0,10)};
elements.bat.value = 'ALL';
const script = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].find(m=>m[1].includes('rec-'))[1];
runInNewContext(script, {document:{getElementById: id=>elements[id.slice(4)], querySelectorAll:()=>rows}});
const visible = () => rows.filter(r=>!r.hidden);
const search = value => { elements.search.value=value; elements.search.oninput(); };
assert.equal(visible().length, Math.min(20, rows.length));
if (rows.length > 20) {
  elements.more.onclick();
  assert.ok(rows[20].focused);
  assert.equal(visible().length, Math.min(40, rows.length));
}
elements.bat.value='BAT';
elements.bat.onchange();
assert.ok(elements.status.textContent.endsWith('of '+data.recalls.filter(r=>r.batteryRelated).length+' matching notices'));
for (const label of new Set(data.recalls.flatMap(r=>r.categories ?? []))) {
  elements.bat.value=label;
  elements.bat.onchange();
  const expected = data.recalls.filter(r=>r.categories.includes(label)).map(r=>r.recallNumber);
  assert.deepEqual(visible().map(r=>r.dataset.id),expected.slice(0,20));
}
search('unfindablezzz');
assert.equal(visible().length,0);
assert.equal(elements.empty.hidden,false);
elements.reset.onclick();
if(mode==='partial'){
  assert.match(html,/80 of 170 candidates and 40 of 92/);
} else if(mode==='january'){
  assert.match(html,/Second hazard[\s\S]*Second remedy/);
  assert.match(html,/About 12 in Canada/);
  search('SuffixB');
  assert.deepEqual(visible().map(r=>r.dataset.id),['30169']);
  elements.year.value='2027';
  elements.year.onchange();
  assert.equal(visible().length,0);
  search('');
  assert.deepEqual(visible().map(r=>r.dataset.id),['30170']);
} else if(rows.some(r=>r.dataset.id==='26399')){
  for (const q of ['26-399','26399','VT103']) {
    search(q);
    assert.ok(visible().some(r=>r.dataset.id==='26399'));
  }
}
console.log(mode, rows.length, 'rendered notices passed');
