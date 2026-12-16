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
const rows=JSON.parse(read('clock.html').split('type="application/json">')[1].split('</script>')[0])
const ref=JSON.parse(execFileSync('python3',['-B','clock.py'],{cwd:new URL('.',import.meta.url),encoding:'utf8'}))
assert.deepEqual(rows,ref)
const aligned=JSON.parse(read('moves.html').split('type="application/json">')[1].split('</script>')[0])
let checked=0
for(const data of samples)for(const staff of data.budgets){
  const line=rows.find(r=>r.name===data.name&&r.staff===staff)
  assert.deepEqual(line.clocks[0].total,aligned.find(r=>r.name===data.name&&r.staff===staff).totals[4])
  const flow=[[],[],[]]
  for(let day=42; day<134; day++){
    const past={...data,values:data.values.slice(0,day),dates:data.dates.slice(0,day+1)}
    const history=scenarios(past,day)
    const base=allocate(predict(past,day).forecast,staff,12)
    const plans=[base,oneMove(history,base).plan,decide(history,staff,12)]
    const arrivals=data.values[day]
    for(const [j,p] of plans.entries()){

      for(let h=0;h<24;h++)flow[j].push([arrivals[h],12*p[Math.floor(h/4)]])
    }
  }
  for(const [j,list] of flow.entries()){
    assert.equal(list.length,2208)
    for(let offset=0;offset<4;offset++){
      let n=0,sum=0,edges=0,start=0
      list.forEach(([v,c],h)=>{
        n=Math.max(0,n+v-c)
        if((h+1)%4===offset||h===2207){
          sum+=n
          if(h+1-start<4)edges+=n
          start=h+1
          n=0
        }
      })
      assert.equal(sum,line.clocks[offset].total[j])
      assert.equal(edges,line.clocks[offset].edges[j])
      checked++
    }
  }
  if(staff===60 && data.name==='Chicago · 2025 Q3'){
    assert.equal(data.dates[42],'2025-07-01')
    assert.deepEqual(flow[0].slice(23,27),[[78,84],[68,24],[44,24],[36,24]])
    assert.deepEqual(flow[2].slice(23,27),[[78,72],[68,12],[44,12],[36,12]])
  }
}
assert.equal(checked,144)
console.log('144 totals and clipped-edge contributions matched. Chicago trace verified.')
