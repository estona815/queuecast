// QueueCast | Is the quarterly result driven by one stretch of days?
// node stability.mjs        or        node stability.mjs --json
// Use all original samples and budgets. Only the scoring mask changes.
// Forecasts retain their six preceding matching weekdays, even on masked dates.
// This is a descriptive stress test, not a confidence interval or missing-data model.
// Code and analysis assisted by OpenAI Codex.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import vm from 'node:vm'

const html = readFileSync(new URL('./index.html', import.meta.url), 'utf8')
const engine = html.split('/* ENGINE */')[1].split('/* UI */')[0]
const {samples, evaluate} = vm.runInNewContext(engine + ';({samples,evaluate})', {}, {timeout:2000})

function scan(rows, staff, sample, width) {
  // Positive values mean fewer simulated requests above capacity under scenario staffing.
  const cumulative = [0]
  for (const row of rows) {
    assert.ok(Number.isInteger(row.scenarioLoss) && Number.isInteger(row.forecast.loss))
    cumulative.push(cumulative.at(-1) + row.forecast.loss - row.scenarioLoss)
  }
  const full = cumulative.at(-1)
  const values = []
  for (let i=0; i<=rows.length-width; i++) {
    const omitted = cumulative[i+width] - cumulative[i]
    values.push({start:rows[i].date, end:rows[i+width-1].date, remaining:full-omitted})
  }
  const ranked = values.slice().sort((a,b) => a.remaining-b.remaining)
  return {sample, staff, width, full, windows:values.length,
    min:ranked[0], max:ranked.find(v => v.remaining === ranked.at(-1).remaining),
    reversed:values.filter(v => v.remaining * full < 0).length,
    tied:values.filter(v => v.remaining === 0).length}
}

const results = []
for (const data of samples) for (const staff of data.budgets) {
  const {rows} = evaluate(data,42,staff,12)
  assert.equal(rows.length,92)
  for (let i=1; i<rows.length; i++)
    assert.equal(Date.parse(rows[i].date)-Date.parse(rows[i-1].date),86400000)
  for (const width of [7,14]) results.push(scan(rows,staff,data.name,width))
}
assert.equal(results.length,24)
if (process.argv.includes('--json')) console.log(JSON.stringify(results,null,2))
else {
  console.log('Median minus scenario excess. Positive favors scenario. No re-training.')
  console.log('Sample | staff | omitted days | full | remaining range | reversals | ties')
  for (const r of results) {
    console.log([r.sample,r.staff,r.width,r.full,r.min.remaining+' to '+r.max.remaining,
      r.reversed+'/'+r.windows,r.tied].join(' | '))
    if (r.reversed) {
      const flip = r.full > 0 ? r.min : r.max
      console.log('  Omit '+flip.start+' through '+flip.end+' inclusive: '+flip.remaining)
    }
  }
  console.log('Windows overlap. Counts are not independent trials or probabilities.')
}
