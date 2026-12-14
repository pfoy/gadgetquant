import {readFileSync} from 'node:fs'
import {pathToFileURL} from 'node:url'
export const records=JSON.parse(readFileSync(new URL('notices.json',import.meta.url)))
export function search(rows, phrase, model) {
 const key=s=>s.toUpperCase().replace(/[-‐‑– /]/g,'')
 const code=key(model.trim())
 const query=phrase.toLowerCase().trim()
 return rows.filter(r=>{
  if(model.trim()&&(!code||!r.models.some(x=>key(x)===code)))return false
  if(!query)return true
  const label=[r.alias,r.product].join(' ').toLowerCase()
  return r.id===key(query)||r.models.some(x=>key(x)===key(query))||
    query.split(/\s+/).every(word=>label.includes(word))
 })
}
export function mount(rows,search,document){
 const el=id=>document.getElementById(id)
 const esc=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
 const number=id=>id.slice(0,2)+'-'+id.slice(2)
 const remedies={Refund:'Refund',Replace:'Replacement',Dispose:'Disposal guidance',Repair:'Repair'}
 const byId=new Map(rows.map(r=>[r.id,r]))
 function draw(){
  const results=search(rows,el('phrase').value,el('model').value)
  el('status').textContent=results.length?results.length+' possible notice'+(results.length===1?'':'s'):'No match in this sample'
  el('cards').innerHTML=results.map(r=>{
   const other=byId.get(r.related)
   const models=r.models.length?r.models.map(x=>'<code>'+esc(x)+'</code>').join(' '):'Search by name only · check the official description'
   return '<article><header><time>'+r.date+'</time><span>CPSC '+number(r.id)+'</span></header>'+
   '<h2>'+esc([r.alias,r.product].filter(Boolean).join(' · '))+'</h2><div class="models">'+models+'</div>'+
   '<p><b>Listed remedy</b> · '+r.remedy.map(x=>esc(remedies[x]||x)).join(' / ')+'</p>'+
   (r.note?'<p>'+esc(r.note)+'</p>':'')+'<footer><a href="'+esc(r.url)+'">Read notice '+number(r.id)+' ↗</a>'+
   (other?'<a href="'+esc(other.url)+'">Related '+number(other.id)+' ↗</a>':'')+'</footer></article>'
  }).join('')||'<article><h2>Check the full CPSC directory</h2>Try the brand by itself. Some notices have no model indexed here. A missing result cannot establish safety. <a href="https://www.cpsc.gov/Recalls">Search CPSC ↗</a></article>'
 }
 el('phrase').oninput=el('model').oninput=draw
 for(const button of document.querySelectorAll('button')){
  button.onclick=()=>{el('phrase').value=button.dataset.brand||'';el('model').value=button.dataset.model||'';draw()}
 }
 draw()
}
export function render(rows){
 const ids=new Set(rows.map(r=>r.id))
 if(rows.length!==ids.size||!rows.length)throw Error('Missing or duplicate notices')
 for(const r of rows){
  if(!/^\d{5}$/.test(r.id)||!/^https:\/\/(www\.)?cpsc\.gov\/Recalls\//.test(r.url)||
   !/^\d{4}-\d{2}-\d{2}$/.test(r.date)||!r.product||!r.remedy.length||
   (r.related&&!ids.has(r.related)))throw Error('Check record '+r.id)
 }
 return `<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Power bank recall finder · GadgetQuant research</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f4ef;color:#192838;font:16px/1.5 system-ui}main{max-width:1080px;padding:24px 18px;margin:auto}header,footer,.row{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
main>header{font-weight:bold;letter-spacing:.07em;padding:12px 0;border-top:4px solid #132d46}
small,header{font-size:13px}h1{font-size:clamp(34px,6vw,59px);letter-spacing:-.05em;line-height:1.04;margin:20px 0 12px}
h2{font-size:20px;line-height:1.22;margin:14px 0}p{margin:10px 0;max-width:74ch}
section{background:#132d46;color:white;padding:clamp(16px,3vw,32px);border-radius:14px;margin:22px 0}
label{flex:1 1 270px;font-weight:650}input{display:block;width:100%;margin:6px 0;padding:13px;border:0;border-radius:6px;font:400 16px system-ui}
button{color:white;background:transparent;border:1px solid #94b5ca;border-radius:18px;margin:5px 3px 0 0;padding:6px 12px;font:inherit;font-size:14px;cursor:pointer}
button:hover,button:focus-visible{background:#d2f3ec;color:#132d46}
aside{border-left:4px solid #b65c15;background:#fff2dc;padding:14px 18px;margin-bottom:20px}
a{color:#005a68;text-underline-offset:3px;font-weight:650}
#cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,310px),1fr));gap:14px;margin-top:12px}
article{background:white;border:1px solid #d5dad9;border-radius:12px;padding:20px;display:flex;flex-direction:column;overflow-wrap:anywhere}
article header{color:#41556b}footer{margin-top:auto;border-top:1px solid #ddd;padding-top:14px;font-size:14px}
.models{font-size:14px;color:#425568}code{display:inline-block;background:#e6f4f2;margin:2px 0;padding:3px 6px;border-radius:5px;color:#084d55}
</style><main><header>GADGETQUANT <span>US RESEARCH PILOT · DEC 14, 2026</span></header>
<h1>Power bank recall finder</h1>
<p>Search ${rows.length} selected US notices from 2014–2026, including related charging accessories. This sample covers 43 model codes across 25 notices. Other notices are searchable by name.</p>
<section><div class="row"><label>Brand, product or recall number<input type="search" id="phrase" placeholder="Anker or 25-338" autocomplete="off"></label>
<label>Exact model code<input type="search" id="model" placeholder="A1647" autocomplete="off"></label></div>
<p><small>Use either field or both. Search runs locally. Leave serial numbers out.</small></p>
<button data-model="A1647">A1647</button><button data-model="2G505">2G505</button><button data-brand="HALO Lipstick">HALO Lipstick</button><button data-model="BI-B41">BI-B41</button><button>Clear filters</button></section>
<aside><strong>Confirm your unit with the official notice.</strong> Serial numbers, production dates and other restrictions may apply. A search result cannot confirm eligibility or rule out a recall. Follow CPSC instructions for the affected product.</aside>
<div class="row"><strong role="status" id="status"></strong><a href="https://www.cpsc.gov/Recalls">Search all CPSC recalls ↗</a></div>
<noscript>Enable JavaScript for the sample or open the CPSC directory above.</noscript>
<div id="cards"></div><p><small>Source · US Consumer Product Safety Commission. Notices are shown separately, including expansions. Check the linked source for revisions and the full remedy.</small></p></main>
<script>(${mount})(${JSON.stringify(rows).replaceAll('<','\\u003c')},${search},document)</script></html>`
}
if(process.argv[1]&&pathToFileURL(process.argv[1]).href===import.meta.url)console.log(render(records))
