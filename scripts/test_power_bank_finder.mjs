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
for(const n of notices.filter(n=>n.label)){
  assert(html.includes(n.label.location));
  for(const code of n.label.codes){
    assert.deepEqual(search(code.toLowerCase()),[n.number]);
    assert.deepEqual(search('',n.brand+' '+code),[n.number]);
    assert.deepEqual(search(code,'Wrong brand'),[]);
    assert.deepEqual(search(code.slice(1)),[]);
  }
}
assert.deepEqual(search('B00LRK8IV0'),['18-728']);
assert.deepEqual(search('B00LRK8IVO'),[]);
assert.deepEqual(search('CP556150-03'),['18-096']);
assert.deepEqual(search('CP556150-3'),[]);
assert.deepEqual(search('RF-TRIP'),['18-138']);
assert.deepEqual(search('RFTRIP'),[]);
assert.deepEqual(search('191518582543'),['20-013']);
assert.deepEqual(search('191518582544'),[]);
assert.deepEqual(search('14362'),['10-169']);
assert.deepEqual(search('','10-169'),['10-169']);
assert.deepEqual(search('1813582'),['20-058']);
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

const matrix=notices.find(n=>n.number==='05-204').label.lots;
const lines=articles.find(a=>a.dataset.id==='05-204').querySelectorAll('tr').slice(1);
assert.equal(lines.length,15);
const expected=[];
for(const [part,group] of Object.entries(matrix)){
  for(const [lot,dates] of Object.entries(group)) expected.push([part,lot,dates.join(', ')]);
}
assert.deepEqual(lines.map(row=>[row.querySelectorAll('th')[0].textContent,...row.querySelectorAll('td').map(t=>t.textContent)]),expected);
assert(!ui('combination').hidden);
const options=id=>ui(id).querySelectorAll('option').slice(1).map(o=>o.attrs.value??o.textContent);
assert.deepEqual(options('part'),Object.keys(matrix));
let positives=0, negatives=0;
for(const part of options('part')){
  assert.deepEqual(search(part),['05-204']);
  assert.equal(ui('part').value,part);
  for(const lot of options('lot')) for(const date of options('date')){
    ui('lot').value=lot;
    ui('date').value=date;
    ui('date').onchange();
    const listed=!!matrix[part][lot]?.includes(date);
    assert.match(ui('verdict').textContent,listed?/appears in CPSC/:/cannot establish safety/);
    if(listed) positives++; else negatives++;
  }
}
assert.equal(positives,72);
assert.deepEqual(matrix['B-5942/LI']['10198'],['03O','040','05O']);
assert(matrix['B-5333']['10098'].includes('04O')&&!matrix['B-5333']['10198'].includes('04O'));
ui('part').onchange();
assert.equal(ui('lot').value+ui('date').value,'');
assert.deepEqual(search('B5461'),['05-204']);
assert.equal(ui('part').value,'');
assert.match(ui('status').textContent,/summary spelling only/);
for(const code of ['10098','10230','04O','040']) assert.deepEqual(search(code),[]);
ui('reset').onclick();
assert.equal(ui('part').value,'');
console.log(positives,'listed and',negatives,'unlisted label combinations checked');

for(const code of [...options('part'),'B5461','10098','040','B-5333&lot=10098','constructor']){
  ui('reset').onclick();
  runInNewContext(script,{Date:clock,location:{hash:'#part-'+code},document:{getElementById:byId,querySelectorAll:q=>selectors[q]}});
  const valid=Object.hasOwn(matrix,code);
  assert.equal(ui('part').value,valid?code:'');
  assert.equal(ui('lot').value+ui('date').value,'');
  if(valid) {
    assert(byId('part-'+code));
    assert.deepEqual(visible(),['05-204']);
  }
}

const acer=notices.find(n=>n.number==='07-167').label.weeks;
const acerRows=articles.find(a=>a.dataset.id==='07-167').querySelectorAll('tr').slice(1);
assert.equal(acerRows.length,7);
assert.equal(options('series').length,15); // 14 prefixes and Other
assert.deepEqual(options('pack'),Object.keys(acer));
assert.equal(options('position').length,3);
const weekLookup=(series,position,value)=>{
  ui('series').value=series;
  ui('position').value=position;
  ui('week').value=value;
  ui('week').oninput();
  return ui('week-result').textContent;
};
const fixtures=[
  ['BT00604001','TravelMate 321x','On the red sticker','0521 0545','521 0520 0546'],
  ['BT00804016','Aspire 980x','In front of the barcode','63V 63w 63X 63Y','63U 63Z'],
  ['BT00604005','Aspire 556x','Within the barcode','601 626','600 627'],
  ['BT00807010','Aspire 941x','Within the barcode','614 630','613 631'],
  ['BT00604002','TravelMate C20x','In front of the barcode','5BR 5BZ 5C1 5C9 5CA 5CZ 611 619 621 629 62A','5BQ 5C0 620 62B'],
  ['BT00804011','TravelMate 422x','On the red sticker','0551 0626','0550 0627 06AA'],
  ['BTT4807001','TravelMate 320x','Within the barcode','418 552','417 553']
];
for(const [part,series,position,valid,invalid] of fixtures){
  const row=acerRows.find(r=>r.textContent.includes(part));
  for(const item of [series,position,acer[part].printed]) assert(row.textContent.includes(item));
  assert.deepEqual(search('',series),['07-167']);
  assert.deepEqual(search(part),['07-167']);
  assert.equal(ui('pack').value,part);
  for(const code of valid.split(' ')) assert.match(weekLookup(series,position,code),/within the printed limits/);
  for(const code of invalid.split(' ')) assert.match(weekLookup(series,position,code),/cannot establish safety/);
  for(const name of options('series')) {
    const result=weekLookup(name,position,valid.split(' ')[0]);
    assert.equal(result.includes('within the printed limits'),acer[part].series.includes(name));
  }
  assert.match(weekLookup(series,'wrong','614'),/location again/);
  assert.match(weekLookup(series,position,'123456789'),/only the three/);
  ui('pack').onchange();
  assert.equal(ui('week').value+ui('series').value+ui('position').value,'');
  runInNewContext(script,{Date:clock,location:{hash:'#part-'+part},document:{getElementById:byId,querySelectorAll:q=>selectors[q]}});
  assert.equal(ui('pack').value,part);
  assert(byId('part-'+part));
}
ui('reset').onclick();
assert.equal(ui('pack').value,'');
console.log('Acer pack, notebook, code location, range gaps, clear and link checks passed');

const sonyGroups=notices.find(n=>n.number==='07-011').label.groups;
const sonyRow=articles.find(a=>a.dataset.id==='07-011');
assert.deepEqual(Object.entries(sonyGroups).map(([maker,g])=>[maker,g.notebooks.length,g.batteries.length]),
  [['Fujitsu',9,10],['Gateway',18,5],['Sony',12,2],['Toshiba',14,6]]);
assert.equal(new Set(options('notebook')).size,54);
assert.equal(new Set(options('battery')).size,24);
let same=0,different=0;
for(const [maker,group] of Object.entries(sonyGroups)){
  const section=sonyRow.querySelectorAll('section').find(el=>el.querySelectorAll('h5').length===1 && el.querySelectorAll('h5')[0].textContent===maker);
  for(const name of group.notebooks) assert(section.textContent.includes(name));
  assert.deepEqual(section.querySelectorAll('code').map(c=>c.textContent),group.batteries);
  for(const code of group.batteries){
    runInNewContext(script,{Date:clock,location:{hash:'#part-'+code},document:{getElementById:byId,querySelectorAll:q=>selectors[q]}});
    assert.deepEqual(visible(),['07-011']);
    assert.equal(ui('battery').value,code);
    assert.equal(ui('notebook').value,'');
    assert(byId('part-'+code));
    for(const [other,list] of Object.entries(sonyGroups)) for(const name of list.notebooks){
      ui('notebook').value=name;
      ui('notebook').onchange();
      const output=ui('group-result').textContent;
      assert(output.includes(other)&&output.includes(maker));
      if(maker===other){
        assert.match(output,/does not confirm this specific pairing/);
        same++;
      }else{
        assert.match(output,/Different rows.*cannot establish safety/);
        different++;
      }
    }
  }
}
assert.equal(same,9*10+18*5+12*2+14*6);
assert.equal(same+different,53*23);
assert.deepEqual(search('','Fujitsu P1510'),['07-011']);
assert.equal(ui('notebook').value,'LifeBook P1510');
assert.deepEqual(search('','Toshiba M405'),['07-011']);
assert.equal(ui('notebook').value,'Portege M405');
assert.deepEqual(search('W230','P1510D'),['07-011']);
assert.match(ui('group-result').textContent,/Different rows/);
for(const name of ['Portege M405','Portege S105','Satellite R15','Sony VAIO VGN-T250P','Gateway MX6918b']){
  assert.deepEqual(search('',name),['07-011']);
  assert.equal(ui('notebook').value,name);
  assert.equal(ui('battery').value,'');
}
ui('battery').value='other';
ui('battery').onchange();
assert.match(ui('group-result').textContent,/cannot establish safety/);
ui('reset').onclick();
assert.equal(ui('notebook').value+ui('battery').value,'');
console.log(same,'same-row and',different,'different-row Sony notebook comparisons passed');

const rowentaArticle=articles.find(a=>a.dataset.id==='26-595');
assert(rowentaArticle.querySelectorAll('a').some(a=>a.attrs.href==='https://www.rowentausa.com/recall-campaign-xforce'));
for(const code of ['RH99A2U1','RH99F2U1','ZR0097U2']){
  runInNewContext(script,{Date:clock,location:{hash:'#part-'+code},document:{getElementById:byId,querySelectorAll:q=>selectors[q]}});
  assert.deepEqual(visible(),['26-595']);
  assert(byId('part-'+code));
  assert.equal(ui('rowenta-pack').value,code==='ZR0097U2'?code:'');
  assert.equal(ui('prefix').value,'');
}
for(const model of ['','ZR0097U2','other','unknown']) for(const digits of ['','23','24','other','unknown']){
  ui('rowenta-pack').value=model;
  ui('prefix').value=digits;
  ui('prefix').onchange();
  const result=ui('rowenta-result').textContent;
  assert.equal(result.includes('initial screen'),model==='ZR0097U2'&&['23','24'].includes(digits));
  if([model,digits].includes('unknown')) assert.match(result,/unclear/);
}
assert.deepEqual(search('','X-Force Flex 14.60 Animal'),['26-595']);
assert.deepEqual(search('','X-Force Flex 15.60 Animal'),['26-595']);
assert.deepEqual(search('ZR0097U5'),[]);
ui('reset').onclick();
assert.equal(ui('rowenta-pack').value+ui('prefix').value,'');
console.log('Rowenta appliance, standalone battery, unknown and prefix cases passed');

const vivi=notices.find(n=>n.number==='25-391').label;
const bikeRows=articles.find(a=>a.dataset.id==='25-391').querySelectorAll('tr').slice(1);
assert.equal(bikeRows.length,15);
assert.equal(options('bike-pack').length,35);
let listedPairs=0,unlistedPairs=0;
for(const row of bikeRows){
  const [bike,...packs]=row.querySelectorAll('code').map(c=>c.textContent);
  assert.deepEqual(packs,vivi.bikes[bike]);
  ui('bike').value=bike;
  for(const pack of options('bike-pack').filter(c=>c!=='other')){
    ui('bike-pack').value=pack;
    ui('bike-pack').onchange();
    const verdict=ui('bike-result').textContent;
    if(packs.includes(pack)){
      assert.match(verdict,/Stop using/);
      listedPairs++;
    }else{
      assert.match(verdict,/cannot establish safety/);
      unlistedPairs++;
    }
  }
}
assert.deepEqual([listedPairs,unlistedPairs],[59,451]);
for(const code of vivi.codes){
  const anchor='part-'+code.replaceAll(' ','_');
  assert(byId(anchor));
  runInNewContext(script,{Date:clock,location:{hash:'#'+anchor},document:{getElementById:byId,querySelectorAll:q=>selectors[q]}});
  assert.deepEqual(visible(),['25-391']);
  assert.equal(ui('bike').value+ui('bike-pack').value,code);
}
assert.deepEqual(search('','Tecra S3'),['07-011']);
assert.deepEqual(search('S3'),['25-391']);
assert.deepEqual(search('ZBL-36V8Ah ZK'),['25-391']);
assert.deepEqual(search('ZBL-36V8AHZK'),[]);
search('WT0261');
assert.match(ui('bike-result').textContent,/C26, MT20/);
ui('bike').value='other';
ui('bike').onchange();
assert.match(ui('bike-result').textContent,/cannot establish safety/);
ui('reset').onclick();
assert.equal(ui('bike').value+ui('bike-pack').value,'');
console.log('VIVI 59 listed and 451 unlisted pairs plus 49 links passed');

const drNotice=notices.find(n=>n.number==='25-355');
const drArticle=articles.find(a=>a.dataset.id==='25-355');
const drCodes=['414240','41424','524340','SB11022XEN','T4X3026XEN','T4X3062XENR','CE75021XEN0','CE77021XEN0'];
assert.deepEqual(drNotice.label.codes,drCodes);
assert.deepEqual(drArticle.querySelectorAll('td').map(td=>td.textContent),['100%','75%','60%','40%','25%']);
assert(drArticle.querySelectorAll('a').some(a=>a.attrs.href==='https://www.drpower.com/5AHB-recall'));
for(const code of drCodes){
  runInNewContext(script,{Date:clock,location:{hash:'#part-'+code},document:{getElementById:byId,querySelectorAll:q=>selectors[q]}});
  assert.deepEqual(visible(),['25-355']);
  assert(byId('part-'+code));
  assert.equal(ui('dr-pack').value,code.startsWith('41424')?code:'');
  assert.equal(ui('dr-size').value,'');
}
for(const pack of ['','414240','41424','other']) for(const size of ['','5','2.5','other']){
  ui('dr-pack').value=pack;
  ui('dr-size').value=size;
  ui('dr-size').onchange();
  const result=ui('dr-result').textContent;
  assert.equal(result.includes('match the 5.0'),['414240','41424'].includes(pack)&&size==='5');
  if(size==='2.5') assert.match(result,/excludes/);
}
assert.deepEqual(search('T4X3062XEN'),['25-355']);
assert.match(ui('status').textContent,/photo caption only/);
assert.equal(ui('dr-pack').value+ui('dr-size').value,'');
assert.deepEqual(search('CE75021XEN'),[]);
assert.deepEqual(search('4142'),[]);
console.log('DR Power eight identifiers, caption exception, 16 pack checks and refund schedule passed');

const sprayerBrands={'VP-20A':'Victory Innovations','VP-20B':'Victory Innovations',PX20A:'Protexus',PX20B:'Protexus'};
const sprayArticle=articles.find(a=>a.dataset.id==='21-073');
assert.equal(new Set(sprayArticle.querySelectorAll('a').map(a=>a.attrs.href).filter(h=>h.includes('/s3fs-public/'))).size,3);
let sprayMatches=0;
for(const [model,brand] of Object.entries(sprayerBrands)){
  runInNewContext(script,{Date:clock,location:{hash:'#part-'+model},document:{getElementById:byId,querySelectorAll:q=>selectors[q]}});
  assert.deepEqual(visible(),['21-073']);
  assert(byId('part-'+model));
  assert.equal(ui('spray-pack').value,model);
  assert.equal(ui('spray-brand').value+ui('screws').value+ui('lines').value,'');
  for(const logo of ['Protexus','Victory Innovations','other','']) for(const screws of ['yes','no','other','']) for(const seams of ['yes','no','other','']){
    ui('spray-brand').value=logo;
    ui('screws').value=screws;
    ui('lines').value=seams;
    ui('lines').onchange();
    const result=ui('spray-result').textContent;
    assert.equal(result.includes('match CPSC'),logo===brand&&screws==='yes'&&seams==='no');
    if(result.includes('match CPSC')) sprayMatches++;
  }
}
assert.equal(sprayMatches,4);
assert.deepEqual(search('PX20B','Victory Innovations'),['21-073']);
assert.match(ui('spray-result').textContent,/different rows/);
for(const invalid of ['PX-20A','VP20B','PX20']) assert.deepEqual(search(invalid),[]);
ui('reset').onclick();
assert.equal(ui('spray-pack').value,'');
console.log('256 sprayer model, logo and case states passed');

const sound=articles.find(a=>a.dataset.id==='25-056');
assert.equal(sound.querySelectorAll('input').length,0);
for(const [family,models,url] of [
  ['A3102',['A3102016'],'https://us.soundcore.com/pages/a3102-recall'],
  ['A3302',['A3302011','A3302031'],'https://us.ankerwork.com/pages/a3302-recall']
]){
  assert(sound.querySelectorAll('a').some(a=>a.attrs.href===url && a.textContent.includes(family)));
  for(const key of [family,...models]){
    runInNewContext(script,{Date:clock,location:{hash:'#part-'+key},document:{getElementById:byId,querySelectorAll:q=>selectors[q]}});
    assert.deepEqual(visible(),['25-056']);
    assert(byId('part-'+key));
    assert.equal(ui('speaker').value,key);
    assert(ui('audio-result').textContent.startsWith(key===family?'Family only':'Model listed'));
    assert(ui('audio-result').textContent.includes('Use the '+family));
  }
}
assert.deepEqual(search('A330201112345678'),[]);
assert.equal(ui('speaker').value,'');
assert.deepEqual(search('','Anker PowerConf S3'),['25-056']);
assert.deepEqual(search('','PowerConf S3'),['25-056']);
assert.deepEqual(search('','S3'),['25-391']);
console.log('Anker speaker families, models and serial checker links passed');

const boseArticle=articles.find(a=>a.dataset.id==='27-065');
assert.equal(boseArticle.querySelectorAll('input').length,0);
assert(boseArticle.querySelectorAll('a').some(a=>a.attrs.href==='https://www.bose.com/support/s1-battery-recall'));
const boseKeys=['083723','078352','084105','078591','078592','084106','086409'];
const packLabel=ui('bose-label'), digits=ui('bose-prefix'), boseText=()=>ui('bose-result').textContent;
for(const key of boseKeys){
  runInNewContext(script,{Date:clock,location:{hash:'#part-'+key},document:{getElementById:byId,querySelectorAll:q=>selectors[q]}});
  assert.deepEqual(visible(),['27-065']);
  assert(byId('part-'+key));
  assert.equal(digits.value,key);
  assert.equal(packLabel.value,'');
  assert.match(boseText(),/Confirm the label/);
  packLabel.value='pack';
  packLabel.onchange();
  assert.match(boseText(),/Stop using/);
  packLabel.value='speaker';
  packLabel.onchange();
  assert(digits.disabled);
  assert.equal(digits.value,'');
  assert.deepEqual(search(key+'12345678901'),[]);
  assert.equal(digits.value,'');
}
for(const label of ['','pack','speaker']){
  packLabel.value=label;
  packLabel.onchange();
  for(const key of [...boseKeys,'','other']){
    digits.value=key;
    digits.onchange();
    assert.equal(boseText().includes('is recalled'),label==='pack' && boseKeys.includes(key));
    if(label==='pack' && key==='other') assert.match(boseText(),/does not establish safety/);
  }
}
assert.deepEqual(search('','Bose S1 Pro+'),['27-065']);
assert(!digits.disabled);
assert.equal(digits.value+packLabel.value,'');
console.log('Bose battery prefix lookup passed seven routes and 27 label states');
assert.deepEqual(search('','Quad Lock MAG Battery Pack'),['25-035']);
const quadLinks=articles.find(a=>a.dataset.id==='25-035').querySelectorAll('a').map(a=>a.attrs.href);
for(const url of ['https://www.cpsc.gov/s3fs-public/MAG-1.png','https://www.cpsc.gov/s3fs-public/MAG-2.png','https://support.quadlockcase.com/hc/en-us/articles/11186788258191-MAG-Battery-Pack-Product-Recall']) assert(quadLinks.includes(url));
