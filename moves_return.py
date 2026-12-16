"""Playwright regression for QueueCast. Run python3 -B moves_return.py. OpenAI Codex assisted."""
from pathlib import Path
import json,os,sys
from playwright.sync_api import sync_playwright

source=Path(__file__).resolve().with_name('moves.html')
rows=json.loads(source.read_text().split('type="application/json">')[1].split('</script>')[0])
url='https://estona815.github.io/queuecast/moves.html' if '--live' in sys.argv else source.as_uri()
with sync_playwright() as pw:
 for engine,width in [(pw.chromium,320),(pw.webkit,1100)]:
    browser=engine.launch(executable_path=os.getenv('PLAYWRIGHT_WEBKIT_PATH') if engine==pw.webkit else None)
    p=browser.new_page(viewport={'width':width,'height':780})
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(8000)
    assert p.goto(url).body()==source.read_bytes()
    def verify(i,period,w):
        row=rows[i]
        totals=row['totals'][period]
        scores=[10*(totals[0]-n)-w*m for n,m in zip(totals,row['moves'])]
        winners=[name for name,score in zip(['Median','Pilot','Full'],scores) if score==max(scores)]
        title=('Tie · ' if len(winners)>1 else 'Highest score · ')+' and '.join(winners)
        state=p.evaluate("""()=>[...['sample','period','weight','value','winner','why'].map(id=>{
            const c=document.getElementById(id);return c.value??c.textContent}),
            [...document.querySelectorAll('tbody tr')].map(tr=>[...tr.querySelectorAll('td')].map(td=>Number(td.textContent.replaceAll(',','')))),
            [...document.querySelectorAll('button[aria-pressed=true]')].map(b=>b.textContent)]""")
        assert state[:5]==[str(i),period,f'{w/10:g}',f'{w/10:g}',title],state
        assert state[6]==[[x,totals[0]-x,m,s/10] for x,m,s in zip(totals,row['moves'],scores)],state
        assert state[7]==([f'{w/10:g}'] if w in (0,50,100) else [])
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        return state
    p.wait_for_timeout(100)
    verify(1,'1',50)
    for i,period,w in [(10,'24',100),(2,'4',37),(0,'1',0),(11,'24',120)]:
        p.select_option('#sample',index=i)
        p.select_option('#period',period)
        if w in (0,100):p.click(f'button:text-is("{w//10}")')
        else:p.locator('#weight').evaluate("(s,v)=>{s.value=v;s.dispatchEvent(new Event('input'))}",w/10)
        before=verify(i,period,w)
        p.click('header a')
        p.wait_for_url('**/index.html#pilot')
        p.go_back()
        p.wait_for_timeout(180)
        assert verify(i,period,w)==before
        p.reload()
        p.wait_for_timeout(180)
        assert verify(i,period,w)==before
    assert not errors,errors
    print(engine.name,'4 round trips and reloads, correct table and recommendation')
    browser.close()
