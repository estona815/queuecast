// Run node notice-check.mjs to compare the published table against the demo.
// OpenAI Codex generated this independent replay under participant direction.
import {readFileSync} from 'node:fs'
import vm from 'node:vm'
import assert from 'node:assert/strict'
const read = name => readFileSync(new URL(name,import.meta.url),'utf8')
const html=read('index.html')
const engine=html.split('/* ENGINE */')[1].split('/* UI */')[0]
const transfer=html.slice(html.indexOf('function handedOff('),html.indexOf('const csvHeader'))
const {samples,allocate,predict,scenarios,decide,oneMove,handedOff}=vm.runInNewContext(
  engine+transfer+';({samples,allocate,predict,scenarios,decide,oneMove,handedOff})',{}, {timeout:3000})
const entries=read('NOTICE_TEST.md').split('\n').filter(x=>/^\| (New York|Chicago)/.test(x))
let position=0
for (const data of samples) for(const staff of data.budgets) for(const lag of [0,7,14,28]){
  const totals=Array(9).fill(0)
  for(let day=70;day<134;day++){
    const cutoff=day-lag
    // Hide every row on or after cutoff before allocating any staff.
    const past={...data,values:data.values.slice(0,cutoff),dates:data.dates.slice(0,cutoff+1)}
    const base=allocate(predict(past,cutoff).forecast,staff,12)
    const history=scenarios(past,cutoff)
    const plans=[base,oneMove(history,base).plan,decide(history,staff,12)]
    for(const [i,width] of [1,4,24].entries()){
      const [a,b,c]=plans.map(p=>handedOff(data.values[day],p,width))
      totals[3*i]+=a
      totals[3*i+1]+=a-b
      totals[3*i+2]+=a-c
    }
  }
  const [,name,count,days,...values]=entries[position++].split('|').map(x=>x.trim())
  assert.deepEqual([name,+count,+days],[data.name,staff,lag])
  assert.deepEqual(values.slice(0,3).flatMap(cell=>cell.replaceAll(',','').split('/').map(Number)),totals)
}
assert.equal(entries.length,48)
assert.equal(position,48)
console.log('Verified 48 rows × 9 counts using the app engine with future requests withheld.')
