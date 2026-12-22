# every beat of every guided page, with the clock 40 ms ahead of the first animation frame (what happened on the phone)
import os;KOK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..').replace('\\','/')
import subprocess,sys,time,json
from playwright.sync_api import sync_playwright
C=json.load(open(KOK+'/courses/fotograf.json',encoding='utf-8'))
s=subprocess.Popen([sys.executable,'-m','http.server','8791','-d',KOK+'/dist'],stdout=-3,stderr=-3);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(channel='msedge',args=['--mute-audio']);g=b.new_page(viewport={'width':390,'height':844});er=[];g.on('pageerror',lambda e:er.append((where,str(e)[:90])))
  g.add_init_script("const o=performance.now.bind(performance);performance.now=()=>o()+40;")
  g.goto('http://localhost:8791/#fotograf');g.wait_for_selector('.node');g.wait_for_timeout(500);n=0
  for i,l in enumerate(l for u in C['units'] for l in u['lessons']):
   for j,st in enumerate(l['steps']):
    if st['t']!='anlat':continue
    g.evaluate(f'window.__simp.open({i},{j})')
    for k in range(len(st['beats'])):
      where=f"{st['story']} {k+1}";n+=1;g.wait_for_timeout(150)
      if k<len(st['beats'])-1:g.click('#main')
  print(n,'adim, hata:',len(er));[print(' ',e) for e in er[:12]]
finally:s.kill()
