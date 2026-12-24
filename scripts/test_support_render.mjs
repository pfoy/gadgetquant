import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {devices} from '../src/lib/devices.mjs';
import {sources,checked,supportFor} from '../src/lib/support.mjs';
const route='/security/phone-support/';
const html=readFileSync('dist'+route+'index.html','utf8');
assert(html.includes(checked));
for (const d of devices) {
  const section=html.split('id="'+d.id+'"')[1].split('</article>')[0];
  const row=html.split('data-device="'+d.id+'"')[1].split('</tr>')[0];
  assert(section.includes(d.model??d.sku) && section.includes(d.source));
  assert(row.includes(d.name) && row.includes('#'+d.id));
  const o=supportFor(d.id);
  for (const r of o.releases) assert(section.includes(r.version) && section.includes(r.date));
  if (checked.startsWith('2026-12')) assert(row.includes(d.maker==='Apple'?'Unknown':d.maker==='Google'?'10 months':'49 months'));
}
for(const url of Object.values(sources)) assert(html.includes(url),url);
for(const page of ['security/index.html','sitemap-index.xml','search-index.json']) assert(readFileSync('dist/'+page,'utf8').includes(route));
console.log('Support dates, links, release versions and discovery passed');
