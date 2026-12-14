import {readFileSync} from 'node:fs';
import {strict as assert} from 'node:assert';
import {sample} from '../src/lib/ownership.mjs';
import {runInNewContext} from 'node:vm';
const html=readFileSync('dist/calculators/device-tco/index.html','utf8');
const body=html.split('id="cost-choice"')[1].split('</form>')[0];
const inputs={};
for(const [,tag] of body.matchAll(/<input ([^>]+)>/g)){
  const name=tag.match(/name="([^"]+)"/)[1];
  inputs[name]={valueAsNumber:Number(tag.match(/value="([^"]+)"/)[1]),validity:{valid:true}};
}
assert.deepEqual(Object.keys(inputs).sort(),Object.keys(sample).sort());
assert(body.includes('$70.00') && body.includes('$230.00'));
const output={},listeners={};
const form={elements:{namedItem:key=>inputs[key]},querySelector:()=>output,addEventListener:(event,fn)=>listeners[event]=fn};
const script=[...html.matchAll(/<script type="module"([^>]*)>(.*?)<\/script>/gs)].map(([,attrs,code])=>{
  const src=attrs.match(/src="([^"]+)"/);
  return src?readFileSync('dist'+src[1],'utf8'):code;
}).find(code=>code.includes('cost-choice'));
assert(script);
runInNewContext(script,{document:{querySelector:()=>form},queueMicrotask});
assert(output.textContent.includes('$160.00'));
inputs.repair.valueAsNumber=260;
listeners.input();
assert(output.textContent.includes('$0.00'));
inputs.repair.validity.valid=false;
listeners.input();
assert(output.textContent.includes('Complete all fields'));
inputs.repair={valueAsNumber:100,validity:{valid:true}};
listeners.reset();
await Promise.resolve();
assert(output.textContent.includes('$160.00'));
console.log('Rendered controls, totals, tie, validation and reset passed');
for(const amount of ['$6.67','$260.00','$154.00','$204.00']) assert(output.textContent.includes(amount));
for(const text of ['https://www.samsung.com/us/support/cracked-screen-repair/','$174','$199','$259','90-day','December 14, 2026']) assert(html.includes(text));
assert.equal(sample.repair,10000);
assert(html.indexOf('href="/recalls/"')<html.indexOf('id="cost-choice"'));
