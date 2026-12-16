"""QueueCast | python3 -B pilot_audit.py [--json] from the extracted repository.

Read only the frozen public hourly aggregates. Independently reconstruct all
three schedules without executing JavaScript. Positive savings mean fewer
simulated transfers. Omit one date from scoring only, retaining that date in
all later training windows. This sensitivity check is not a confidence interval.
Generated with OpenAI Codex. Standard library only. No network or model calls.
"""
import json
import sys
from functools import lru_cache
from itertools import permutations
from statistics import median
from audit import embedded


def schedule(days, staff, use_history=False):
    # For the baseline use half-up rounded hourly medians.
    series = days if use_history else [[int(median(col) + 0.5) for col in zip(*days)]]
    shifts = [[v for d in series for v in d[4*i:4*i+4]] for i in range(6)]
    demand = list(map(sum, shifts))

    @lru_cache(None)
    def cost(i, n):
        return sum(max(0, v - 12*n) for v in shifts[i])

    plan = [1]*6
    for _ in range(staff-6):
        def rank(i):
            n = plan[i]
            return cost(i, n)-cost(i, n+1), -n if use_history else demand[i]/n
        plan[max(range(6), key=rank)] += 1
    return plan


def rosters(days, staff):
    base = schedule(days, staff)
    full = schedule(days, staff, use_history=True)
    # Enumerate no move and every feasible directed transfer. Strict ties
    # retain the earlier choice, starting with no change.
    @lru_cache(None)
    def loss(i, n):
        return sum(max(0, v-12*n) for d in days for v in d[4*i:4*i+4])

    choices = [base]
    for a, b in permutations(range(6), 2):
        if base[a] > 1:
            trial = base.copy()
            trial[a] -= 1
            trial[b] += 1
            choices.append(trial)
    pilot = min(choices, key=lambda p: sum(loss(i, n) for i, n in enumerate(p)))
    return base, pilot, full


def transfers(day, plan, width):
    # Backlog at each handoff equals the maximum suffix sum, including zero.
    net = [v - 12*plan[h//4] for h, v in enumerate(day)]
    return sum(max(sum(net[j:end]) for j in range(end-width, end+1))
               for end in range(width, 25, width))


def replay(sample, staff):
    volumes = sample['values']
    dates = sample['dates'][42:]
    plans = [rosters(volumes[i-42:i:7], staff) for i in range(42, len(volumes))]
    for width in (1, 4, 24):
        scores = [[transfers(day, p, width) for p in trio]
                  for day, trio in zip(volumes[42:], plans)]
        savings = [b-p for b, p, _ in scores]
        total = sum(savings)
        omitted = [total-x for x in savings]
        yield dict(sample=sample['name'], staff=staff, hours=width,
                   median_transfers=sum(b for b, _, _ in scores),
                   pilot_saved=total, full_saved=sum(b-f for b, _, f in scores),
                   pilot_worse_days=sum(x < 0 for x in savings),
                   pilot_move_days=sum(b != p for b, p, _ in plans),
                   omit_one_min=min(omitted), omit_one_max=max(omitted),
                   reversals=[d for d, v in zip(dates, omitted) if v*total < 0],
                   ties=[d for d, v in zip(dates, omitted) if v == 0])


if __name__ == '__main__':
    results = [r for sample in embedded() for staff in sample['budgets']
               for r in replay(sample, staff)]
    if '--json' in sys.argv:
        print(json.dumps(results, indent=2))
    else:
        print('Simulated transfers saved relative to median. Range omits one scoring day.')
        for r in results:
            print('{sample} | {staff} staff | {hours}h | pilot {pilot_saved:+d} | '
                  'full {full_saved:+d} | pilot range [{omit_one_min:+d}, '
                  '{omit_one_max:+d}]'.format(**r), '| reversals', len(r['reversals']))
