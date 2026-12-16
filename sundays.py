"""Offline sensitivity check for QueueCast. Run with Python 3 from the archive.

Observed arrivals, simulated schedules and handoffs. Compare signs within
each date only. Overlapping time windows are not independent samples.
Created with OpenAI Codex.
"""
from datetime import date
from pilot_audit import embedded, rosters, transfers


def comparisons():
    sample = next(s for s in embedded() if '2025-11-02' in s['dates'][42:])
    days, dates = sample['values'], sample['dates']
    eligible = [k for k in range(42, len(days)-42)
                if date.fromisoformat(dates[k]).weekday() == 6]
    for staff in sample['budgets']:
        original = {i: rosters(days[i-42:i:7], staff)[:2] for i in range(42, len(days))}
        for skip in eligible:
            rebuilt = dict(original)
            for i in range(skip + 7, skip + 43, 7):
                history = [days[t] for t in range(i-49, i, 7) if t != skip]
                rebuilt[i] = rosters(history, staff)[:2]
            for window in (1, 4, 24):
                def gap(schedules):
                    return sum(transfers(days[i], pilot, window) - transfers(days[i], base, window)
                               for i, (base, pilot) in schedules.items() if i != skip)
                yield staff, window, dates[skip], gap(original), gap(rebuilt)


if __name__ == '__main__':
    print('staff,hours,skip,pilot_minus_median_fixed,pilot_minus_median_rebuilt')
    for row in comparisons():
        print(*row, sep=',')
