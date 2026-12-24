import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {devices} from '../src/lib/devices.mjs';
const read=file=>readFileSync('dist/'+file,'utf8');
const directory=read('devices/index.html');
const search=read('search-index.json'),map=read('sitemap-index.xml');
for(const d of devices) {
  const path='devices/'+d.id+'/';
  for(const file of [search,map,directory]) assert(file.includes('/'+path),path);
  const html=read(path+'index.html');
  assert(html.includes('specifications'));
  if(d.maker==='Apple') {
    assert.equal(html.includes('/iphone-comparison/#'+d.id),Number(d.generation)>=14);
    assert(html.includes(Number(d.generation)===11?'$699':'$799'));
  }
  assert.equal(html.includes('Activation Lock'),d.maker==='Apple');
  assert.equal(html.includes('$174'),d.id==='gq-0005');
  for(const value of ['id="kit"','id="projection"','id="quote"',d.source,d.model??d.sku,'/security/phone-support/#'+d.id]) assert(html.includes(value),value);
}
assert.equal(directory.match(/data-kind="pack"/g).length,227);
for(const label of ['PO number 1813582','Style number 14362','SKU 545930','UPC 191518582550','Part number 6500760','Product number CP556150-03','Product ID B00LRK8IV0']) assert(directory.includes(label));
console.log('Profile coverage and discovery passed');

// Exercise emitted handlers with a minimal document, without claiming browser QA.
import {renderedModule} from './rendered_module.mjs';
import {runInNewContext} from 'node:vm';
const page=read('devices/gq-0001/index.html');
const fields=(attribute,entries)=>Object.entries(entries).map(([key,value])=>({dataset:{[attribute]:key},value}));
const costs=fields('cost',{repair:'100',purchase:'200',sale:'0',keepResale:'0',newResale:'0'});
const amounts=fields('key',{price:'500',extras:'20',trade:'100',plan:'10',credit:'20',exit:'0'});
const controls={hidden:true,querySelectorAll:()=>costs};
const select=key=>nodes[key.slice(1)];
const nodes={
  plan:{dataset:{phone:'gq-0001'},querySelector:()=>controls},months:{valueAsNumber:24},projection:{},
  quote:{querySelectorAll:()=>amounts,querySelector:select},term:{valueAsNumber:24},stay:{valueAsNumber:12},totals:{},
  kit:{dataset:{port:'Lightning',maker:'Apple'},querySelector:select},socket:{value:'USB-C'},
  cable:{value:'USB-C/Lightning'},mode:{value:'pd'},fit:{}
};
const document={getElementById:key=>nodes[key],querySelector:select};
for(const marker of ['#plan','#quote','#kit']) runInNewContext(renderedModule(page,marker),{document});
assert.match(nodes.projection.textContent,/Keep saves \$100.00/);
costs[0].value='-1';
controls.oninput();
assert.match(nodes.projection.textContent,/Enter both/);
assert.match(nodes.totals.textContent,/Full term \$180.00/);
nodes.stay.valueAsNumber=25;
nodes.quote.oninput();
assert.match(nodes.totals.textContent,/Choose a term/);
assert.match(nodes.fit.textContent,/fast-charge/);
nodes.socket.value='USB-A';
nodes.kit.onchange();
assert.match(nodes.fit.textContent,/Adapter end/);
assert(nodes.mode.disabled);
const rows=['A2482','E33A'].map((textContent,i)=>({textContent,dataset:{kind:i?'pack':'phone'},querySelector:()=>null}));
Object.assign(nodes,{lookup:{value:'e33a'},category:{value:''},filters:{},count:{}});
document.querySelectorAll=()=>rows;
runInNewContext(renderedModule(directory,'#lookup'),{document});
assert(rows[0].hidden&&!rows[1].hidden);
nodes.category.value='phone';
nodes.category.onchange();
assert.match(nodes.count.textContent,/No match/);
console.log('Directory filters, quotes, ownership and charger handlers passed');

assert.equal(directory.match(/href="\/recalls\/power-bank-recalls\/#part-/g).length,119);
assert(directory.includes('/recalls/power-bank-recalls/#part-B-5942/LI'));
for(const code of ['W230','CP229720-01','VGP-BPS3A','PA3191U-4BRS']){
  assert(directory.includes('/recalls/power-bank-recalls/#part-'+code));
}
for(const code of ['RH99A2U1','RH99F2U1','ZR0097U2']){
  assert(directory.includes('/recalls/power-bank-recalls/#part-'+code));
}
for(const code of ['A3102','A3102016','A3302','A3302011','A3302031']){
  assert(directory.includes('/recalls/power-bank-recalls/#part-'+code));
}
for(const code of ['083723','078352','084105','078591','078592','084106','086409']){
  assert(directory.includes('Battery serial prefix '+code));
  assert(directory.includes('/recalls/power-bank-recalls/#part-'+code));
}
