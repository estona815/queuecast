"""Rebuild the embedded comparison using python3 -B moves.py. OpenAI Codex assisted."""
from pilot_audit import embedded, rosters, transfers
import json


def comparisons():
    for sample in embedded():
        days = sample['values']
        for staff in sample['budgets']:
            schedules = [rosters(days[i-42:i:7], staff) for i in range(42, len(days))]
            assert len(schedules) == 92
            moves = [0, 0, 0]
            for trio in schedules:
                for j, plan in enumerate(trio):
                    assert sum(plan) == staff and min(plan) >= 1
                    moves[j] += sum(max(0, a-b) for a, b in zip(plan, trio[0]))
            totals = {}
            for hours in (1, 4, 24):
                totals[hours] = [sum(transfers(day, trio[j], hours)
                                     for day, trio in zip(days[42:], schedules)) for j in range(3)]
            yield dict(name=sample['name'], staff=staff, moves=moves, totals=totals)


if __name__ == '__main__':
    print(json.dumps(list(comparisons()), ensure_ascii=False, separators=(',', ':')))
