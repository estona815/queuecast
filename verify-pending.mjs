// Run node verify-pending.mjs alongside pending.py to cross-check the 24 comparisons.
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
import {execFileSync} from 'node:child_process'
const rows=execFileSync('python3',['-B','pending.py'],{cwd:new URL('.',import.meta.url),encoding:'utf8'}).trim().split('\n').slice(2)
assert.equal(rows.length,24)
let flips=0
for(const data of samples) for(const staff of data.budgets){
  const totals=[Array(6).fill(0),Array(6).fill(0)]
  for(let day=42; day<134; day++){
    const past={...data,values:data.values.slice(0,day),dates:data.dates.slice(0,day+1)}
    const history=scenarios(past,day)
    const base=allocate(predict(past,day).forecast,staff,12)
    const plans=[base,oneMove(history,base).plan,decide(history,staff,12)]
    const arrivals=data.values[day]
    for(const [i,width] of [4,24].entries()) for(const [j,p] of plans.entries()){
      totals[i][2*j]+=handedOff(arrivals,p,width)
      // Within each block the pending count equals cumulative net demand
      // minus its lowest value so far, including zero before the first hour.
      for(let start=0;start<24;start+=width){
        let sum=0,low=0
        for(let h=start;h<start+width-1;h++){
          sum+=arrivals[h]-12*p[Math.floor(h/4)]
          low=Math.min(low,sum)
          totals[i][2*j+1]+=sum-low
        }
      }
    }
  }
  for(const [i,t] of totals.entries()){
    const [label,count,width,...pairs]=rows.shift().split(' | ')
    assert.deepEqual([label,+count,+width],[data.name,staff,[4,24][i]])
    const expected=pairs.flatMap(x=>JSON.parse(x.replace('(','[').replace(')',']')))
    assert.deepEqual(t.map((x,k)=>k<2?x:t[k%2]-x),expected)
    if(expected[4]*expected[5]<0) flips++
  }
}
console.log('All 24 rows match. Opposite directions for full vs median:',flips)
