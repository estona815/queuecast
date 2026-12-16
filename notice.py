"""Rebuild the schedule notice table. Run python3 -B notice.py from the ZIP.
Only public aggregates. No network. Generated with OpenAI Codex.
"""
from datetime import date, timedelta
from functools import lru_cache
from pilot_audit import embedded, rosters, transfers

def rows():
    for sample in embedded():
        dates=list(map(date.fromisoformat,sample['dates']))
        series=dict(zip(dates,sample['values']))
        targets=dates[70:]  # 42 history days + 28 for the longest notice
        assert len(targets)==64 and (targets[-1]-targets[0]).days==63
        for staff in sample['budgets']:
            @lru_cache(None)
            def plan(last):
                days=[series[last-timedelta(weeks=k)] for k in range(6)]
                schedules=rosters(days,staff)
                assert all(sum(p)==staff and min(p)>=1 for p in schedules)
                return schedules
            for notice in (0,7,14,28):
                totals=[[0,0,0] for _ in range(3)]
                for day in targets:
                    cutoff=day-timedelta(days=notice)
                    last=cutoff-timedelta(days=7)
                    assert last.weekday()==day.weekday() and last<cutoff
                    for i,hours in enumerate((1,4,24)):
                        for j,p in enumerate(plan(last)):
                            totals[i][j]+=transfers(series[day],p,hours)
                yield [sample['name'],staff,notice,*[v for a,b,c in totals for v in (a,a-b,a-c)]]

def report():
    print("""# How early must shifts be fixed?

Can a planner still use the proposal if rosters must be final four weeks before each workday? Each row simulates the same final 64 dates of one quarter. Earlier dates supply history. Do not compare these totals directly with the full 92-day dashboard.

Read each triplet as **median transfers / pilot savings / full savings**. Positive savings mean fewer transfers than the median roster with the same notice. Negative means more. The pilot moves at most one person a day. Both alternatives optimize hourly coverage, even when transfers happen less often.

The roster is fixed at the start of the cutoff date. Only completed matching weekdays are available. For a Friday with seven days of notice, the previous Friday is still starting at cutoff, so the newest usable Friday is two weeks back. At 0, 7, 14 and 28 days of notice the most recent input is 7, 14, 21 and 35 days old. Each plan uses six matching days. This assumes immediate data availability after midnight and daily planning, without holidays, individual work rules or late corrections.

| City and quarter | Staff | Notice in days | Hourly | Every 4 hours | Midnight |
|---|---:|---:|---:|---:|---:|""")
    for name,n,k,*x in rows():
        cells=[' / '.join([f'{a:,}',f'{b:+,}',f'{c:+,}']) for a,b,c in zip(x[::3],x[1::3],x[2::3])]
        print('|',name,'|',n,'|',k,'|',' | '.join(cells),'|')
    print("""
Run `python3 -B notice.py` from the extracted folder. The model reuses the frozen [NYC](https://data.cityofnewyork.us/d/erm2-nwe9) and [Chicago](https://data.cityofchicago.org/d/v6vf-nfxy) counts in index.html. These are retrospective simulations under a fixed 12 requests per staff-hour. They do not measure actual transfers, waiting times or savings. The same dates appear in multiple scenarios. Generated with OpenAI Codex.""")
if __name__=='__main__':
    report()
