import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
import assert from 'node:assert/strict';
const page=readFileSync('dist/my-devices/index.html','utf8');
const offline=readFileSync('dist/my-devices/offline/index.html','utf8');
const data=html=>JSON.parse(html.split('id="saved-catalog"')[1].split('>')[1].split('</script')[0]);
const catalog=data(page);
assert.equal(catalog.length,88);
assert.deepEqual(catalog,data(offline));
assert(!/<script[^>]+src=|<link[^>]+stylesheet/.test(offline));
for (const item of catalog) {
  assert.equal(new Set(item.events.map(e=>e.id)).size,item.events.length);
  for(const e of item.events) assert(/^https:\/\//.test(e.url),item.name);
}
const {notices}=JSON.parse(readFileSync('src/data/power_bank_notices.json','utf8'));
for(const bank of catalog.filter(d=>d.id.startsWith('pb-'))) {
  const exact=notices.filter(n=>n.models.includes(bank.id.slice(3)));
  const ids=exact.map(n=>n.number);
  const related=new Set(exact.flatMap(n=>n.related.map(r=>r.number)).filter(id=>!ids.includes(id)));
  const numbers=rows=>rows.map(e=>e.id.slice('notice-'.length));
  assert.deepEqual(numbers(bank.events.filter(e=>!e.context)),ids,bank.id);
  assert.deepEqual(new Set(numbers(bank.events.filter(e=>e.context))),related,bank.id);
  for(const event of bank.events) {
    const source=notices.find(n=>'notice-'+n.number===event.id);
    assert.equal(event.url,source.url);
    assert.equal(event.date,source.date);
  }
}
const key='gq.saved.v1';
const db=new Map();
const storage={getItem:k=>db.get(k),setItem:(k,v)=>db.set(k,v),removeItem:k=>db.delete(k)};
function node(tag){
  return {tag,textContent:'',children:[],dataset:{},focus(){this.focused=true},append(el){this.children.push(el)},replaceChildren(){this.children=[]}};
}
function visit(items=catalog,backend=storage,file=false){
  const html=file?offline:page;
  const script=[...html.matchAll(/<script[^>]*>(.*?)<\/script>/gs)].find(m=>m[1].includes('gq.saved.v1'))[1];
  const nodes=Object.fromEntries([...html.matchAll(/id="([^"]+)"/g)].map(m=>[m[1],node(m[1])]));
  nodes['saved-catalog'].textContent=JSON.stringify(items);
  nodes['saved-root'].dataset.offline=String(file);
  const document={createElement:node,getElementById:id=>nodes[id]};
  runInNewContext(script,{document,localStorage:backend,location:{protocol:file?'file:':'https:'}});
  const content=()=>nodes['saved-list'].children.flatMap(n=>[n,...n.children]);
  return {nodes,save(id){nodes['device-choice'].value=id;nodes['save-device'].onclick()},
    click(label){content().find(n=>n.tag==='button' && n.textContent.startsWith(label)).onclick()},
    text(){return content().map(n=>n.textContent).join(' ')},status(){return nodes['save-status'].textContent}};
}
let view=visit();
assert(!db.size && view.text().includes('No models'));
view.save('gq-0004');
view.save('pb-E33A');
assert(!db.get(key).includes('Pixel'));
view=visit();
for (const token of ['Pixel 7','25-227','26-418','26-610']) assert(view.text().includes(token));
view.click('Remove Pixel');
assert(!visit().text().includes('Pixel'));
const before=db.get(key);
const denied=new Proxy({},{get(){throw Error('denied')}});
const temp=visit(catalog,denied);
temp.save('pb-A1647');
assert(temp.text().includes('25-466') && temp.status().includes('unavailable'));
const local=visit(catalog,denied,true);
local.save('pb-A1647');
assert(local.status().includes('Session only') && local.text().includes('25-011'));
assert.equal(db.get(key),before);
view.nodes['forget-devices'].onclick();
assert.equal(db.size,0);
console.log('Opt-in, return, shared codes, delete, storage denial and offline checks passed');

// Two synthetic refreshes, using the same DOM contract as the rendered viewer.
view=visit();
view.save('pb-E33A');
view.save('gq-0004');
const next=structuredClone(catalog);
const bank=next.find(item=>item.id==='pb-E33A');
const phone=next.find(item=>item.id==='gq-0004');
bank.date=phone.date='2026-12-15';
bank.events.push({...bank.events[0],id:'notice-99-001',title:'Fixture only',hash:'1'.repeat(24)});
bank.events[0].detail='Expanded coverage fixture';
bank.events[0].hash='2'.repeat(24);
phone.events[0].detail='Revised commitment fixture';
phone.events[0].hash='3'.repeat(24);
const firstRefresh=visit(next);
assert.equal(firstRefresh.text().match(/New record/g).length,1);
assert.equal(firstRefresh.text().match(/Changed record/g).length,2);
assert(firstRefresh.text().includes('observed 2026-12-15'));
firstRefresh.save('pb-E33A');
assert(visit(next).text().includes('New record'));
firstRefresh.click('Mark changes');
firstRefresh.click('Mark changes');
const repeat=structuredClone(next);
for (const item of repeat) {
  item.date='2026-12-16';
  item.events.reverse();
  item.offers=[{expires:'2025-01-01',text:'expired offer fixture'}];
}
const secondRefresh=visit(repeat);
assert(!/New record|Changed record|expired offer/.test(secondRefresh.text()));
bank.events.pop();
assert(visit(next).text().includes('missing from this snapshot'));
assert(visit(next.filter(item=>item!==bank)).text().includes('missing from this catalog'));
assert(!/expired offer/.test(db.get(key)));
console.log('Two refreshes, new and expanded notices, policy edits, stale offer exclusion and unavailable models passed');
const gap=visit(next.filter(item=>item!==bank));
gap.save('gq-0001');
assert(visit(catalog).text().includes('E33A'));
gap.nodes['forget-devices'].onclick();
assert.equal(db.size,0);
for(const item of catalog) view.save(item.id);
assert(!visit().text().includes('New record'));
console.log('Missing model retention and complete catalog replay passed');

const esr=visit(catalog,denied,true);
esr.save('pb-2G505B');
assert.match(esr.text(),/25-437.*Related notice.*26-011.*Codes indexed for this notice include 2G505\./);
assert.equal(esr.text().match(/Related notice/g).length,1);
console.log('All exact matches and separate related CPSC notices verified');
