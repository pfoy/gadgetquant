import {devices} from '../src/lib/devices.mjs';
// Static structure only. Assistive technology, layout and focus require a browser.
import {readFileSync} from 'node:fs';
import {parse} from 'parse5';
import {strict as assert} from 'node:assert';
const routes=['devices',...devices.map(d=>'devices/'+d.id),'recalls','recalls/power-bank-recalls','security/kev-stats','security/kev-due-dates',
  'security/phone-support','iphone-comparison','calculators/device-tco','companies/aapl'];
for(const route of routes){
  const html=readFileSync('dist/'+route+'/index.html','utf8');
  const nodes=[];
  function walk(node,ancestors=[]){
    if(node.tagName) nodes.push({tag:node.tagName,attrs:Object.fromEntries(node.attrs.map(a=>[a.name,a.value])),ancestors});
    for(const child of node.childNodes||[]) walk(child,[...ancestors,node.tagName]);
  }
  walk(parse(html));
  const all=tag=>nodes.filter(n=>n.tag===tag);
  const ids=nodes.map(n=>n.attrs.id).filter(Boolean);
  assert.equal(new Set(ids).size,ids.length,route+' duplicate IDs');
  assert.equal(all('h1').length,1,route+' main heading');
  assert.equal(all('main').length,1,route+' landmark');
  assert.equal(all('html')[0].attrs.lang,'en');
  for(const n of nodes){
    const {tag,attrs,ancestors}=n;
    for(const ref of ['aria-controls','aria-labelledby','aria-describedby']){
      if(attrs[ref]) for(const id of attrs[ref].split(' ')) assert(ids.includes(id),route+' '+id);
    }
    if(tag==='a' && attrs.href?.startsWith('#') && attrs.href.length>1) assert(ids.includes(attrs.href.slice(1)),route+' '+attrs.href);
    if(['input','select','textarea'].includes(tag) && attrs.type!=='hidden') {
      assert(ancestors.includes('label') || attrs['aria-label'] || attrs['aria-labelledby'] ||
        attrs.id && all('label').some(n=>n.attrs.for===attrs.id),route+' unlabelled '+attrs.id);
    }
    if(tag==='img') assert('alt' in attrs,route+' missing image alternative');
    if(attrs.tabindex) assert(Number(attrs.tabindex)<=0,route+' positive tab order');
  }
}
console.log(routes.length,'static landmark, label, reference, tab order and alternative text checks passed');
