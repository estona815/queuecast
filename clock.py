"""Compare fixed handoff clocks on synthetic schedules. OpenAI Codex assisted."""
from pilot_audit import embedded, rosters
import json

def windows(net, offset):
    # An empty queue at the opening boundary. Each transfer closes a window.
    start = 0
    for end in [*range(offset or 4, len(net), 4), len(net)]:
        yield max(sum(net[j:end]) for j in range(start, end+1))
        start = end

def rows():
    for sample in embedded():
        days = sample['values']
        for staff in sample['budgets']:
            series = [[], [], []]
            for i in range(42,len(days)):
                for net,plan in zip(series,rosters(days[i-42:i:7],staff)):
                    net.extend(v-12*plan[h//4] for h,v in enumerate(days[i]))
            assert all(len(net)==2208 for net in series)
            clocks=[]
            for offset in range(4):
                cols=[list(windows(net,offset)) for net in series]
                assert all(len(c)==552+bool(offset) for c in cols)
                clocks.append(dict(total=[sum(c) for c in cols],edges=[c[0]+c[-1] if offset else 0 for c in cols]))
            yield dict(name=sample['name'],staff=staff,clocks=clocks)

if __name__=='__main__':
    print(json.dumps(list(rows()),ensure_ascii=False,separators=(',',':')))
