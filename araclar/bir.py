"""bir.py course out.png  L:S:beat ...  : big pictures of single beats"""
import subprocess,sys,time,io
from playwright.sync_api import sync_playwright
from PIL import Image
srv=subprocess.Popen([sys.executable,'-m','http.server','8778','-d','dist'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1.2);S=[]
try:
 with sync_playwright() as p:
  b=p.chromium.launch(channel='msedge',args=['--mute-audio']);pg=b.new_page(viewport={'width':390,'height':620})
  pg.goto(f'http://localhost:8778/#{sys.argv[1]}');pg.wait_for_selector('.node');pg.wait_for_timeout(400)
  for q in sys.argv[3:]:
   l,s,k=map(int,q.split(':'));pg.evaluate(f'window.__simp.open({l},{s})');pg.wait_for_timeout(400)
   for _ in range(k): pg.click('#main');pg.wait_for_timeout(250)
   pg.wait_for_timeout(1900);S.append(Image.open(io.BytesIO(pg.screenshot(clip=dict(x=0,y=60,width=390,height=400)))))
  b.close()
finally: srv.terminate()
n=4;o=Image.new('RGB',(n*395,(-(-len(S)//n))*405),'#444')
for i,s in enumerate(S): o.paste(s,(i%n*395,i//n*405))
o.save(sys.argv[2])
