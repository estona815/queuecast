// QueueCast. Run node matrix.mjs in a trusted copy of this repository.
// The roster engine is shared with the lab. Handoffs are scored independently.
// Generated with OpenAI Codex. No network calls or dependencies.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import vm from 'node:vm'

const html = readFileSync(new URL('./index.html', import.meta.url), 'utf8')
const engine = html.split('/* ENGINE */')[1].split('/* UI */')[0]
const { samples, predict, allocate, decide, scenarios } = vm.runInNewContext(
  engine + ';({samples,predict,allocate,decide,scenarios})', {}, { timeout: 2000 })

// Within a window, unused capacity cannot be saved. The final backlog is
// the largest sum of arrivals minus capacity over any suffix, including empty.
// This counts leftover work at the boundary, not the time a request waited.
function handoffs(net, width) {
  assert.equal(net.length % width, 0)
  let out = 0
  for (let end = width; end <= net.length; end += width) {
    let subtotal = 0, peak = 0
    for (let h = end - 1; h >= end - width; h--) {
      subtotal += net[h]
      peak = Math.max(peak, subtotal)
    }
    out += peak
  }
  return out
}

const rows = []
const rate = 12
let evaluation = 0
for (const d of samples) {
  const arrivals = d.values.slice(42).flat()
  assert.equal(arrivals.length, 92 * 24)
  assert(arrivals.every(n => Number.isSafeInteger(n) && n >= 0))
  evaluation += arrivals.reduce((a,b) => a+b, 0)
  for (const staff of d.budgets) {
    const net = [[], []]
    for (let i = 42; i < d.dates.length; i++) {
      const plans = [allocate(predict(d,i).forecast, staff, rate),
                     decide(scenarios(d,i), staff, rate)]
      plans.forEach((plan, p) => {
        assert.equal(plan.reduce((a,b) => a+b, 0), staff)
        d.values[i].forEach((n,h) => net[p].push(n - rate * plan[Math.floor(h/4)]))
      })
    }
    const windows = [1, 4, 24, arrivals.length].map(width => {
      const [median, scenario] = net.map(series => handoffs(series, width))
      return {width, median, scenario, saved: median - scenario}
    })
    // Compare the two frozen rosters against the better one under each
    // within-day policy. Quarter-end is a separate stress test.
    const gaps = windows.slice(0,3).map(w => w.saved)
    const medianRegret = Math.max(0, ...gaps)
    const scenarioRegret = Math.max(0, ...gaps.map(x => -x))
    rows.push({sample:d.name, staff, windows, medianRegret, scenarioRegret})
  }
}
assert.equal(evaluation, 3444732)
assert.equal(rows.length, 12)
if (process.argv.includes('--json')) console.log(JSON.stringify({evaluation,rows},null,2))
else {
  console.log('| Sample | Staff | Hourly | 4 hours | Midnight | Quarter end | Median risk | Scenario risk |')
  console.log('|---|---:|---:|---:|---:|---:|---:|---:|')
  for (const {sample, staff, windows, medianRegret, scenarioRegret} of rows) {
    const values = windows.map(w => w.saved.toLocaleString('en-US',{signDisplay:'exceptZero'}))
    console.log('| ' + [sample,staff,...values, medianRegret, scenarioRegret].join(' | ') + ' |')
  }
}
