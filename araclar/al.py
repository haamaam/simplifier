"""al.py list.json : download Commons files, shrink to phone size, save to courses/gorsel and record the credit.
list: [[name, "File:...", "Turkish credit without licence", "alt text", [cropL,cropT,cropR,cropB] 0-1 or null], ...]"""
import sys,json,io,time
import os;KOK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..').replace('\\','/')
sys.argv,L=['wm','none'],json.load(open(sys.argv[1],encoding='utf-8'))
src=open(KOK+'/araclar/wm.py',encoding='utf-8').read().split("if sys.argv[1]=='search'")[0]
exec(src)
from PIL import Image
G=KOK+'/courses/gorsel/'
K=json.load(open(G+'kaynak.json',encoding='utf-8'))
ok=0
for n,f,k,a,*c in L:
  if n in K: ok+=1;continue
  got=False
  try:R=list(info(f,960))
  except SystemExit as e: print('BEKLE',n,str(e)[:60]);time.sleep(25);continue
  for t in R:
    lic=t[2] or '?'
    if not any(q in lic.lower() for q in ('public','cc','no restrictions','pdm')): print('LISANS?',n,lic);break
    try:I=Image.open(io.BytesIO(fetch(t[1].get('thumburl') or t[1]['url']))).convert('RGB')
    except SystemExit as e: print('BEKLE',n,str(e)[:60]);time.sleep(25);break
    if c and c[0]: w,h=I.size;q=c[0];I=I.crop((int(q[0]*w),int(q[1]*h),int(q[2]*w),int(q[3]*h)))
    if I.width>820: I=I.resize((820,round(820*I.height/I.width)),Image.LANCZOS)
    if I.height>900: I=I.resize((round(900*I.width/I.height),900),Image.LANCZOS)
    I.save(G+n+'.jpg',quality=74,optimize=True)
    L2='kamu malı' if 'public' in lic.lower() or 'pdm' in lic.lower() or 'restrictions' in lic.lower() else lic.replace('CC BY','CC BY')
    K[n]=dict(k=f'{k} · {L2}',a=a,s=f);got=True;ok+=1;print(n,I.size,L2)
  if not got: print('OLMADI',n,f)
  json.dump(K,open(G+'kaynak.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);time.sleep(3)
print(ok,'/',len(L))
