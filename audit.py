"""Compare the frozen demo to city-published counts. No individual rows requested."""
from datetime import date, timedelta, datetime, timezone
from pathlib import Path
import argparse, json, subprocess, urllib.parse

NY = 'https://data.cityofnewyork.us/resource/erm2-nwe9.json'
CHI = 'https://data.cityofchicago.org/resource/v6vf-nfxy.json'
DAY = timedelta(days=1)

def check(condition, detail):
    if not condition:
        raise ValueError(detail)

def embedded():
    text = Path(__file__).with_name('index.html').read_text(encoding='utf-8')
    samples, _ = json.JSONDecoder().raw_decode(text.split('const samples=',1)[1])
    check(len(samples)==4, 'Expected four samples')
    return samples

def query(city, first, end):
    fields = 'date_trunc_ymd(created_date),date_extract_hh(created_date)'
    params = {'$select':fields.replace(',', ' as day,')+' as hour,count(*) as n',
              '$where':f"created_date >= '{first}T00:00:00' AND created_date < '{end}T00:00:00'",
              '$group':fields,'$limit':'10000'}
    url = city+'?'+urllib.parse.urlencode(params)
    raw = subprocess.check_output(['curl','-fsS','--max-time','100','--retry','1',url])
    rows = json.loads(raw)
    check(isinstance(rows,list) and 0<len(rows)<10000, 'Unexpected response or truncated result')
    counts = {}
    for row in rows:
        day = date.fromisoformat(row['day'][:10])
        key = day, int(row['hour'])
        check(first<=day<end and 0<=key[1]<24 and key not in counts, 'Invalid or repeated group')
        counts[key] = int(row['n'])
    return counts

def run(live,spot):
    seen, total, slots = {}, 0, 0
    for s in embedded():
        city = CHI if s['name'].startswith('Chicago') else NY
        days = [date.fromisoformat(d) for d in s['dates']]
        check(len(days)==len(s['values'])==134 and all(b-a==DAY for a,b in zip(days,days[1:])), 'Bad date sequence')
        value = 0
        for i,(day,hours) in enumerate(zip(days,s['values'])):
            check(len(hours)==24 and all(type(n)==int and n>=0 for n in hours),'Invalid hourly counts')
            for h,n in enumerate(hours):
                key = city, day, h
                check(seen.setdefault(key,n)==n, 'Inconsistent history overlap')
                slots+=1
            if i>=42:
                value+=sum(hours)
        total+=value
        print(s['name'], 'evaluation requests',value,flush=True)
    print('Sample hours',slots,'unique city-hours',len(seen),'evaluation requests',total,flush=True)
    check(total==3444732 and len(seen)==11856, 'Frozen totals changed')
    # Fixed rosters from the demo, in order from midnight. Recompute hourly
    # excess separately to make the distinction from reported counts explicit.
    rosters = ((15,16,54,49,37,39),(17,20,51,48,36,38))
    day = date(2025,12,19)
    losses = []
    for plan in rosters:
        check(sum(plan)==210, 'Unexpected staff total')
        losses.append(sum(max(0,seen[NY,day,h]-12*plan[h//4]) for h in range(24)))
    print('Dec 19 modeled excess with fixed example rosters:',losses)
    check(losses==[754,838], 'Example does not reproduce')
    if spot:
        day = date(2025,12,19)
        subset = query(NY,day,day+DAY)
        check(len(subset)==24,'Incomplete day')
        delta = [h for h in range(24) if seen[NY,day,h]!=subset[day,h]]
        print('New York,',day,'requests',sum(subset.values()),'mismatched hours',delta)
        if delta:
            raise SystemExit(1)
    if not live:
        return
    print('UTC check started',datetime.now(timezone.utc).isoformat(),flush=True)
    fresh={}
    for city,start,end in [(NY,'2025-05-20','2026-01-01'),(NY,'2026-05-20','2026-10-01'),(CHI,'2025-05-20','2025-10-01')]:
        data=query(city,date.fromisoformat(start),date.fromisoformat(end))
        fresh.update({(city,d,h):n for (d,h),n in data.items()})
        print(city,start,end,'groups',len(data),flush=True)
    check(seen.keys()==fresh.keys(),'Missing or extra groups. No missing hour treated as zero.')
    changed=[k for k in seen if seen[k]!=fresh[k]]
    print('Different hours',len(changed),'absolute count difference',sum(abs(fresh[k]-seen[k]) for k in changed))
    for k in sorted(changed)[:10]:
        print(k[0],k[1],k[2],'snapshot',seen[k],'portal',fresh[k])
    if changed:
        raise SystemExit(1)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live',action='store_true',help='Fetch hourly aggregates from both public city portals with curl.')
    parser.add_argument('--spot',action='store_true',help='Check only the December 19 example against NYC Open Data.')
    args=parser.parse_args()
    run(args.live,args.spot)
