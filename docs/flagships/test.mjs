import {records,render,search} from './finder.mjs'
import {readFileSync} from 'node:fs'
import {runInNewContext} from 'node:vm'
import assert from 'node:assert/strict'
const html=render(records)
assert.equal(html+'\n',readFileSync(new URL('finder.html',import.meta.url),'utf8'))
assert.equal(records.length,36)
const codes=new Set(records.flatMap(r=>r.models))
assert.equal(codes.size,43)
assert.equal(records.filter(r=>r.models.length).length,25)
for(const r of records){
 assert.deepEqual(search(records,r.id.slice(0,2)+'-'+r.id.slice(2),'').map(x=>x.id),[r.id])
 for(const model of r.models)assert(search(records,'',model.toLowerCase()).includes(r))
}
const check=(phrase,model,ids)=>assert.deepEqual(search(records,phrase,model).map(r=>r.id),ids)
check('Anker','a-1647',['25466','25011'])
check('','A1652',['25466','25011'])
check('','2G505',['26011'])
check('','2g505b',['25437'])
check('','2G50',[])
check('','HAL PBK 0060',['27131'])
check('','HAL-PBK-0065',[])
check('Baseus','A1647',[])
check('Velvet Caviar','ZHX-PB21',['25190'])
check('','BS30KP365',['25248'])
check('','---',[])
check('','A1263',['25338'])
assert.throws(()=>render([...records,records[0]]))
assert.throws(()=>render([{...records[0],url:'https://example.com/'}]))
const e={phrase:{value:''},model:{value:''},status:{},cards:{}}
const buttons=[{dataset:{model:'A1647'}},{dataset:{}}]
runInNewContext(html.match(/<script>([\s\S]+)<\/script>/)[1],{document:{getElementById:id=>e[id],querySelectorAll:()=>buttons}})
assert.equal(e.cards.innerHTML.match(/<article>/g).length,36)
buttons[0].onclick()
assert.match(e.status.textContent,/2 possible/)
assert.match(e.cards.innerHTML,/Refund/)
assert.match(e.cards.innerHTML,/Replacement/)
e.model.value='no-match'
e.model.oninput()
assert.match(e.cards.innerHTML,/cannot establish safety/)
buttons[1].onclick()
assert.match(e.status.textContent,/36 possible/)
console.log('Passed notice lookups, 43 model codes, intersections, expansions, no-match, reset and HTML parity.')
if(process.argv.includes('--audit')){
 const r=JSON.parse(readFileSync(new URL('../../src/data/cpsc_recalls.json',import.meta.url)))
 console.log(r.fetchedAt,r.recalls.length,'of',r.electronicsCount,'retained,',r.recalls.filter(x=>x.batteryRelated).length,'of',r.batteryRecallCount,'battery keyword hits')
}
