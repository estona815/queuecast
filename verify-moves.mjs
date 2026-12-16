// OpenAI Codex assisted. Compare Python generation with the offline browser engine.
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
const rows=JSON.parse(read('moves.html').split('type="application/json">')[1].split('</script>')[0])
assert.deepEqual(rows,JSON.parse(execFileSync('python3',['-B','moves.py'],{cwd:new URL('.',import.meta.url),encoding:'utf8'})))
assert.equal(rows.length,12)
for(const data of samples) for(const staff of data.budgets){
  const moves=[0,0,0], totals={1:[0,0,0],4:[0,0,0],24:[0,0,0]}
  for(let day=42; day<134; day++){
    const past={...data,values:data.values.slice(0,day),dates:data.dates.slice(0,day+1)}
    const history=scenarios(past,day)
    const base=allocate(predict(past,day).forecast,staff,12)
    const plans=[base,oneMove(history,base).plan,decide(history,staff,12)]
    const arrivals=data.values[day]
    for(const [j,p] of plans.entries()){
      moves[j]+=p.reduce((s,x,i)=>s+Math.abs(x-base[i]),0)/2
      for(const w of [1,4,24]) totals[w][j]+=handedOff(data.values[day],p,w)
    }
  }
  assert.deepEqual(rows.find(r=>r.name===data.name && r.staff===staff),{name:data.name,staff,moves,totals})
}
console.log('36 scenarios and 3 plans match')
