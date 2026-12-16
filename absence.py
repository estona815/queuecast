"""Paired sensitivity test for QueueCast. Standard library only, no network.
Run python3 -B absence.py in the extracted project. Generated with OpenAI Codex.
"""
import json
from pilot_audit import embedded, rosters, transfers

def loss(day, plan, shift, width):
    # Call-out is reported after scheduling. No replacement or reoptimization.
    backlog = total = 0
    for h, count in enumerate(day):
        present = plan[h//4] - int(h//4 == shift)
        if present < 0:
            raise ValueError("No person to remove")
        backlog = max(0, backlog + count - 12*present)
        if (h+1) % width == 0:
            total += backlog
            backlog = 0
    return total

def audit(sample, staff):
    days = sample['values']
    scheduled = [rosters(days[i-42:i:7], staff)[:2] for i in range(42,len(days))]
    for width in (1,4,24):
        sums=[]
        for shift in (None,0,1,2,3,4,5):
            totals = [0,0]
            for day,pair in zip(days[42:],scheduled):
                for j,plan in enumerate(pair):
                    assert sum(plan)==staff
                    t=loss(day,plan,shift,width)
                    altered=plan.copy()
                    if shift is not None:
                        altered[shift]-=1
                    assert sum(altered)==staff-int(shift is not None)
                    assert t==transfers(day,altered,width)
                    totals[j]+=t
            sums.append([*totals,totals[0]-totals[1]])
        yield dict(sample=sample['name'],staff=staff,hours=width,rows=sums)

if __name__=='__main__':
    print(json.dumps([x for sample in embedded() for staff in sample['budgets']
                      for x in audit(sample,staff)],indent=2))
