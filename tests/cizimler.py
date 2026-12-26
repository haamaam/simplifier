"""cizimler.py outdir [from to]: every drawn beat of every flagship (ids in [from,to)); reports blank canvases, saves the drawings on sheets.
Build first. Reduced motion is on: that is how blank boards were missed before (26 Dec 2026)."""
import subprocess,sys,time,io,json,glob,os,base64,textwrap
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
K=sys.argv[1];srv=subprocess.Popen([sys.executable,'-m','http.server','8797','-d','dist'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1.2)
fn=ImageFont.truetype('arial.ttf',13);BOS=[];n=0;os.makedirs(K,exist_ok=True)
JS='''()=>{const c=document.getElementById('anc');if(!c)return null;const o=document.createElement('canvas');o.width=300;o.height=181;const x=o.getContext('2d');x.drawImage(c,0,0,300,181);const d=x.getImageData(4,4,292,173).data;let f=0;for(let i=0;i<d.length;i+=16)if(Math.abs(d[i]-d[0])+Math.abs(d[i+1]-d[1])+Math.abs(d[i+2]-d[2])>24)f++;return [f/(d.length/16),o.toDataURL('image/png')];}'''
try:
 with sync_playwright() as p:
  for f in sorted(glob.glob('courses/*.json')):
   c=json.load(open(f,encoding='utf-8'))
   if not c.get('flag') or (len(sys.argv)>2 and not sys.argv[2]<=c['id']<sys.argv[3]):continue
   b=p.chromium.launch(channel='msedge',args=['--mute-audio']);pg=b.new_context(viewport={'width':375,'height':720},reduced_motion='reduce').new_page();pg.on('pageerror',lambda e:print('ERR',c['id'],e));pg.goto(f'http://localhost:8797/#{c["id"]}');pg.wait_for_selector('.node');R=[]
   L=[l for u in c['units'] for l in u['lessons']]
   for i,l in enumerate(L):
    for j,s in enumerate(l['steps']):
     if s['t']!='anlat':continue
     bf=s.get('bicim');B=s['beats'];g0=1 if s.get('giris') else 0;pg.evaluate(f'window.__simp.open({i},{j})');pg.wait_for_timeout(330)
     def al(q):
      r=pg.evaluate(JS)
      if r:R.append((f"{l['id']}:{j}.{q}",r[0],r[1],B[min(q,len(B)-1)]['b']))
     if bf=='kartlar':
      for m in range(len(B)-g0):pg.evaluate(f'document.querySelectorAll(".dst button")[{m}].click()');pg.wait_for_timeout(230);al(m+g0);pg.click('#alt');pg.wait_for_timeout(30)
     elif bf=='oku':
      pass
     else:
      if bf!='soru':al(0)
      N=len(B) if bf=='soru' and not g0 else len(B)-1
      for m in range(N):
       if pg.is_enabled('#main'):pg.click('#main')
       pg.wait_for_timeout(230);al(m+1 if not(bf=='soru' and not g0) else m)
   n+=len(R)
   for a in R:
    if a[1]<0.004:BOS.append((c['id'],a[0],round(a[1],4)))
   for z in range(0,len(R),30):
    H=R[z:z+30];w=Image.new('RGB',(6*306,-(-len(H)//6)*262),'white');d=ImageDraw.Draw(w)
    for k,a in enumerate(H):
     x,y=k%6*306,k//6*262;w.paste(Image.open(io.BytesIO(base64.b64decode(a[2].split(',')[1]))).convert('RGB'),(x+3,y+3));d.text((x+3,y+185),a[0],fill='red',font=fn);d.multiline_text((x+3,y+199),'\n'.join(textwrap.wrap(a[3].replace('**',''),46)[:4]),fill='black',font=fn,spacing=0)
    w.save(f"{K}/{c['id']}_{z//30}.png")
   b.close();print(c['id'],len(R),[x for x in BOS if x[0]==c['id']],flush=True)
finally:srv.terminate()
print(n,'çizim; boş:',BOS)
