import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
import vm from 'node:vm'
const src=readFileSync(new URL('./index.html',import.meta.url),'utf8').split('/* ENGINE */')[1].split('/* UI */')[0]
const {samples,evaluate,scenarios,decide}=vm.runInNewContext(src+';({samples,evaluate,scenarios,decide})',{}, {timeout:2000})
const totals=[[204976,117735,62008],[214455,118663,57232],[331758,288685,246819],[150438,72006,28927]]
let n=0,wins=0,count=0
for(const [k,d] of samples.entries()){
 for(const [j,staff] of d.budgets.entries()){
  const {rows,total,forecast}=evaluate(d,42,staff,12)
  assert.equal(rows.length,92)
  if(!j)count+=total
  const loss=rows.reduce((a,r)=>a+r.scenarioLoss,0)
  assert.equal(loss,totals[k][j])
  if(forecast.loss>loss)wins++
  console.log(d.name,staff,forecast.loss,loss)
  for(let day=42;day<134;day++){
   const plan=decide(scenarios(d,day),staff,12)
   assert.equal(plan.reduce((a,b)=>a+b),staff)
   let dp=Array(staff+1).fill(Infinity),cost=0
   dp[0]=0
   for(let shift=0;shift<6;shift++){
    const costs=Array.from({length:staff+1},(_,m)=>{
     let v=0
     for(let t=day-42;t<day;t+=7)for(let h=shift*4;h<shift*4+4;h++)v+=Math.max(0,d.values[t][h]-12*m)
     return v
    })
    cost+=costs[plan[shift]]
    const next=Array(staff+1).fill(Infinity)
    for(let i=shift+1;i<=staff;i++)for(let m=1;m<=i-shift;m++)next[i]=Math.min(next[i],dp[i-m]+costs[m])
    dp=next
   }
   assert.equal(dp[staff],cost);n++
  }
 }
}
assert.equal(count,3444732);assert.equal(wins,11);assert.equal(n,1104)
console.log('Verified',count,'requests and',n,'scenario optima')
