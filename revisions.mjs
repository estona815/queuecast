// Replay the seven aggregate differences observed on 2026-12-15 UTC.
// The two public portals can change again. This does not fetch live records.
import {readFileSync} from 'node:fs'
import vm from 'node:vm'
import assert from 'node:assert/strict'
const engine=readFileSync(new URL('./index.html',import.meta.url),'utf8').split('/* ENGINE */')[1].split('/* UI */')[0]
const {samples,evaluate}=vm.runInNewContext(engine+';({samples,evaluate})',{}, {timeout:2000})
const revisions=[
 ['2025-10-01',23,398,399],
 ['2026-07-15',11,714,715],
 ['2026-07-15',12,650,649],
 ['2026-08-28',13,564,565],
 ['2026-08-28',14,617,616],
 ['2026-08-29',9,407,408],
 ['2026-09-13',21,567,568]
]
const revised=structuredClone(samples)
for(const [date,h,original,current] of revisions){
 const targets=revised.filter(s=>s.name.startsWith('New York')&&s.dates.includes(date))
 assert.equal(targets.length,1)
 const row=targets[0].values[targets[0].dates.indexOf(date)]
 assert.equal(row[h],original)
 row[h]=current
}
const summarize=(sample,budget)=>{
 const {rows,total,forecast}=evaluate(sample,42,budget,12)
 const scenario=rows.reduce((n,r)=>n+r.scenarioLoss,0)
 return [total,forecast.loss,scenario,forecast.loss-scenario]
}
let oldTotal=0,newTotal=0
console.log('City and quarter | staff | snapshot / later replay: requests, median excess, scenario excess, difference')
for(const [i,sample] of samples.entries()){
 for(const [j,budget] of sample.budgets.entries()){
  const a=summarize(sample,budget),b=summarize(revised[i],budget)
  if(!j){oldTotal+=a[0];newTotal+=b[0]}
  console.log(sample.name,budget,a.join(' '),'/',b.join(' '))
 }
}
console.log('Evaluation requests:',oldTotal,'→',newTotal)
const d=samples[1], fresh=revised[1]
const rows=v=>evaluate(v,42,240,12).rows
const orig=rows(d),now=rows(fresh)
const {predict,allocate}=vm.runInNewContext(engine+';({predict,allocate})')
for(let i=0;i<orig.length;i++){
 if(orig[i].forecast.loss!==now[i].forecast.loss){
  console.log(orig[i].date,orig[i].forecast.loss,now[i].forecast.loss)
  for(const source of [d,fresh]){
   const f=predict(source,i+42).forecast
   console.log(allocate(f,240,12),f.join(' '))
  }
 }
}
