// Exercise the built inline filter against the real, parsed static notice markup.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { runInNewContext } from 'node:vm';
import { parse } from 'parse5';

const read = file => readFileSync(file, 'utf8');
const {notices,asOf} = JSON.parse(read('src/data/power_bank_notices.json'));
const path = '/recalls/power-bank-recalls/';
const html = read('dist'+path+'index.html');
for (const file of ['recalls/index.html','calculators/battery-charge-time/index.html',
  'guides/usb-c-power-delivery-mah-to-wh-and-faa-airline-limits/index.html','sitemap-index.xml','search-index.json','methodology/index.html']) {
  assert.ok(read('dist/'+file).includes(path),file);
}
const nodes = [];
function visit(node) {
  const attrs = Object.fromEntries((node.attrs ?? []).map(a => [a.name,a.value]));
  const data = Object.entries(attrs).filter(([name])=>name.startsWith('data-'));
  const element = {
    tag:node.tagName,attrs,dataset:Object.fromEntries(data.map(([k,v])=>[k.slice(5),v])),
    value:'',hidden:'hidden' in attrs,focus(){this.focused=true;},
    classList:{toggle(key,value){this[key]=value;}},
  };
  nodes.push(element);
  const children = (node.childNodes ?? []).map(visit);
  element.textContent = node.value ?? children.map(c=>c.textContent).join('');
  element.descendants = children.flatMap(c=>[c,...c.descendants]);
  element.querySelectorAll = tag => element.descendants.filter(e=>e.tag===tag);
  element.querySelector = query => {
    assert.equal(query,'h3 a');
    return element.querySelectorAll('h3')[0].querySelectorAll('a')[0];
  };
  return element;
}
visit(parse(html));
const find = tag => nodes.filter(n=>n.tag===tag);
const byId = id => nodes.find(n=>n.attrs.id===id);
const ui = key => byId('pb-'+key);
const articles = ui('list').querySelectorAll('article');
const examples = nodes.filter(n=>n.dataset.example);
const schema = find('script').filter(n=>n.attrs.type==='application/ld+json')
  .map(n=>JSON.parse(n.textContent)).find(s=>s['@type']==='Dataset');
assert.equal(schema.dateModified,asOf);
assert.ok(find('link').some(n=>n.attrs.rel==='canonical' && n.attrs.href.endsWith(path)));
assert.equal(articles.length,notices.length);
assert.equal(new Set(notices.map(r=>r.number)).size,notices.length);
assert.ok(ui('controls').hidden);
assert.ok(find('noscript').length);
const annual = new Map();
for (const [i,n] of notices.entries()) {
  const item = articles[i];
  assert.ok(!item.hidden);
  assert.equal(item.dataset.id,n.number);
  assert.equal(item.querySelector('h3 a').attrs.href,n.url);
  assert.ok(!i || notices[i-1].date>=n.date);
  for (const rel of n.related) assert.ok(item.querySelectorAll('a').some(a=>a.attrs.href===rel.url));
  assert.ok(item.textContent.includes(n.remedy));
  const images = item.querySelectorAll('img');
  assert.equal(images.length,n.photos.length);
  for (const [index,image] of images.entries()) {
    assert.ok(image.attrs.alt && image.attrs.loading==='lazy');
    assert.equal(createHash('sha256').update(readFileSync('dist'+image.attrs.src)).digest('hex'),n.photos[index].sha256);
  }
  const y=n.date.slice(0,4);
  if (!annual.has(y)) annual.set(y,[0,0,0]);
  const buckets=annual.get(y);
  buckets[n.scope.includes('power bank')?0:1]++;
  buckets[2]++;
}
const table = find('tbody')[0].querySelectorAll('tr');
assert.equal(table.length,annual.size);
for (const row of table) {
  const year=row.querySelectorAll('th')[0].textContent;
  assert.deepEqual(row.querySelectorAll('td').map(t=>Number(t.textContent)),annual.get(year));
}
const bars=nodes.filter(n=>n.attrs.class==='column');
assert.deepEqual(bars.map(b=>Number(b.querySelectorAll('b')[0].textContent)),[...annual.values()].reverse().map(v=>v[2]));

const script=find('script').find(s=>s.textContent.includes('pb-list article')).textContent;
const selectors={'#pb-list article':articles,'[data-example]':examples};
const clock = {parse:Date.parse, now:()=>Date.parse(asOf)+32*86400000};
runInNewContext(script,{Date:clock,document:{getElementById:byId,querySelectorAll:q=>selectors[q]}});
const visible=()=>articles.filter(a=>!a.hidden).map(a=>a.dataset.id);
const search=(model='',name='',year='',type='')=>{
  ui('model').value=model;
  ui('name').value=name;
  ui('year').value=year;
  ui('type').value=type;
  ui('model').oninput();
  return visible();
};
assert.ok(!ui('controls').hidden);
assert.equal(visible().length,12);
assert.match(ui('age').textContent,/32 days old/);
assert.equal(ui('results').attrs.tabindex,'-1');
assert.equal(ui('status').attrs.role,'status');
for (const input of [...find('input'),...find('select')]) {
  if (!input.attrs.id?.startsWith('pb-')) continue;
  assert.ok(find('label').some(label=>label.descendants.includes(input)));
  assert.equal(input.attrs.name,undefined);
}
for (const field of ['model','name']) {
  let prevented=false;
  ui('results').focused=false;
  ui(field).onkeydown({key:'Enter',isComposing:true});
  assert.equal(ui('results').focused,false);
  ui(field).onkeydown({key:'Enter',preventDefault(){prevented=true;}});
  assert.ok(prevented && ui('results').focused);
}
ui('results').focused=false;
ui('show').onclick();
assert.ok(ui('results').focused);
assert.ok(!ui('message').textContent);

while (!ui('more').hidden && visible().length<articles.length) {
  const old=visible().length;
  ui('more').onclick();
  assert.ok(visible().length>old && articles[old].querySelector('h3 a').focused);
}
assert.equal(visible().length,articles.length);
const codes = new Set(notices.flatMap(n=>n.models));
for (const code of codes) {
  const expected=notices.filter(n=>n.models.includes(code)).map(n=>n.number);
  assert.deepEqual(search(' '+code.toLowerCase()+' '),expected,code);
  assert.deepEqual(search('',code),expected);
}
for (const n of notices) {
  search('',n.product);
  while (!ui('more').hidden) ui('more').onclick();
  assert.ok(visible().includes(n.number),n.product);
  assert.deepEqual(search('',n.number),[n.number]);
  assert.deepEqual(search('',n.number.replace('-','')),[n.number]);
  if (n.brand) for (const code of n.models) assert.ok(search(code,n.brand).includes(n.number));
}
assert.deepEqual(search('A1061'),['06-245','05-179']);
assert.deepEqual(search('A1148'),['06-245']);
assert.deepEqual(search('A1079','Apple','2005'),['05-179']);
assert.deepEqual(search('MP3750'),['10-744']);
assert.deepEqual(search('fb-bar'),['14-162']);
assert.deepEqual(search('CP556150-2'),['15-249']);
assert.deepEqual(search('CP556150'),[]);
assert.deepEqual(search('E33A'),['26-610','26-418','25-227']);
assert.ok(!ui('guidance').hidden);
assert.deepEqual(search('E33A','Casely'),['26-418','25-227']);
assert.deepEqual(search('E33A','Flaunt'),['26-610']);
assert.ok(!ui('code').hidden);
ui('code').onclick();
assert.equal(visible().length,3);
assert.deepEqual(search('','Anker A1647'),['25-466','25-011']);
assert.deepEqual(search('A1652'),['25-466','25-011']);
assert.deepEqual(search('A1263'),['25-338']);
assert.deepEqual(search('BS-30KP365'),['25-248']);
assert.deepEqual(search('2G505','ESR'),['26-011']);
assert.deepEqual(search('2G505B','ESR'),['25-437']);
assert.deepEqual(search('HAL-PBK-0060'),['27-131']);
assert.deepEqual(search('VGP-BPS26'),['17-732','16-197']);
for (const invalid of ['HAL-PBK-0065','A164','2G505C','HAL-PBK-060','<script>']) {
  assert.deepEqual(search(invalid),[]);
  assert.match(ui('message').textContent,/cannot establish safety/);
}
assert.deepEqual(search('E33A','Anker'),[]);
assert.ok(!ui('brand').hidden);
ui('brand').onclick();
assert.ok(visible().includes('25-011'));
assert.deepEqual(search('A1647','','2025'),['25-466']);
assert.deepEqual(search('A1647','','','bundled pack'),[]);
ui('reset').onclick();
assert.equal(visible().length,12);
assert.ok(ui('model').focused && ui('guidance').hidden);
for (const example of examples) {
  example.onclick();
  assert.equal(ui('model').value,example.dataset.example);
  assert.ok(visible().length);
}
console.log(notices.length,'notices,',codes.size,'codes,',annual.size,'years, photos, controls and no-script HTML passed.');
