"""Run python3 -B pending.py in the extracted QueueCast repository.

Fictional rosters, 12 requests per worker per hour. Each day starts empty.
Cumulative pending counts are snapshots, not distinct people or waiting times.
Generated using OpenAI Codex. No network or new inputs.
"""
from pilot_audit import embedded, rosters, transfers


def counts(arrivals, plan, period):
    pending = sent = snapshots = 0
    window = []
    for hour, n in enumerate(arrivals):
        excess = n - 12 * plan[hour // 4]
        pending = max(0, pending + excess)
        window.append(excess)
        # Independent check: maximum suffix sum within this handoff window.
        assert pending == max(sum(window[i:]) for i in range(len(window) + 1))
        if (hour + 1) % period == 0:
            sent += pending
            pending = 0
            window.clear()
        else:
            snapshots += pending
    assert sent == transfers(arrivals, plan, period)
    return sent, snapshots


def compare(sample, staff):
    days = sample['values']
    assert len(days) == 42 + 92
    history = [rosters(days[i-42:i:7], staff) for i in range(42, len(days))]
    for period in (4, 24):
        data = [[counts(day, p, period) for p in trio]
                for day, trio in zip(days[42:], history)]
        totals = [tuple(map(sum, zip(*col))) for col in zip(*data)]
        yield period, totals, data


if __name__ == '__main__':
    print('Positive differences mean fewer transfers or fewer pending counts than the median.')
    print('Sample | staff | handoff hours | median transfers / pending | pilot saved / reduction | full saved / reduction')
    for sample in embedded():
        for staff in sample['budgets']:
            for period, (base, pilot, full), _ in compare(sample, staff):
                changes = [tuple(x-y for x,y in zip(base, other)) for other in (pilot, full)]
                print(sample['name'], staff, period, base, *changes, sep=' | ')
