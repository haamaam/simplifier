# python tests/bos.py [id,id]  (needs dist/)
# presses only the main button on every interactive step: a step that ends in "ok" without any action tests nothing
import subprocess,sys,time,json,glob
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8811','-d','dist'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1.2)
SKIP={'anlat','info','mcq','karar','tani','fmsort','isle','dokun','match','cards','card','takas'}
try:
 with sync_playwright() as p:
  b=p.chromium.launch(channel='msedge',args=['--mute-audio']);pg=b.new_context(viewport={'width':360,'height':740}).new_page()
  only=sys.argv[1].split(',') if len(sys.argv)>1 else None
  for f in sorted(glob.glob('courses/*.json')):
   c=json.load(open(f,encoding='utf-8'))
   if not c.get('flag') or(only and c['id'] not in only):continue
   L=[l for u in c['units'] for l in u['lessons']]
   for i,l in enumerate(L):
    for j,q in enumerate(l['steps']):
     if q['t'] in SKIP:continue
     try:
      pg.goto('about:blank');pg.goto('http://localhost:8811/#'+c['id']);pg.wait_for_selector('.node');pg.evaluate(f'window.__simp.open({i},{j})');pg.wait_for_timeout(120);h=pg.evaluate("document.querySelector('#stage,main')?.innerText.slice(0,40)")
      t=[]
      for k in range(16):
       m=pg.query_selector('#main')
       if not m or m.is_disabled():break
       t.append(m.inner_text().replace('\n',' ')[:22]);m.click();pg.wait_for_timeout(60)
       fb=pg.evaluate("(()=>{const e=document.querySelector('#bar');return [e.className,e.innerText.slice(0,70),e.innerHTML.includes('ok')||/good|dogru|iyi/.test(e.innerHTML)]})()")
       if fb[2] or 'Devam' in fb[1]:t.append('=>'+str(fb[:2]).replace('\\n',' '));break
      if t:print(c['id'],l['id'],j,q['t'],'|'.join(t)[:210],flush=True)
     except Exception as e:print('HATA',c['id'],l['id'],j,q['t'],str(e)[:80])
  b.close()
finally:srv.terminate()
