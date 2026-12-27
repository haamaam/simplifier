"""Eski sınırlar haritası için ortak araçlar: Osmanlı, Birinci ve İkinci Dünya Savaşı kursları kullanır (eski_veri.py'nin parçaları)."""
from kur import *
H0=json.load(open(f'{KOK}/uret/veri/eski-harita.json',encoding='utf-8'))
AD_TR=dict(GRC='Yunanistan’ın güneyi',GRNA='Kiklad adaları',GR12='On İki Ada',GRMK='Selanik ve çevresi',GRBT='Batı Trakya',GREP='Yanya',GRTE='Tesalya',GRIO='İyonya adaları',GRKR='Girit',GRAD='Midilli, Sakız, Limni',BGR='Kuzey Bulgaristan',BGPL='Doğu Rumeli',BGMK='Pirin',BGRO='Kırcaali',BGDO='Güney Dobruca',SRB='Sırbistan',SRNI='Niş',SRSA='Yenipazar',SRVO='Voyvodina',KOS='Kosova',MKD='Makedonya',ROU='Eflak ve Boğdan',RODO='Dobruca',ROTR='Erdel',ROBU='Bukovina',TRKA='Kars, Ardahan, Artvin',TRTR='Doğu Trakya',TUR='Anadolu ve İstanbul',GEBA='Batum',GEAH='Ahıska',YEKU='Yemen',SAHI='Hicaz',SAAS='Asir',SAHA='Ahsa',SAU='Necid',UKRI='Kırım',PSX='Filistin',ISR='Filistin',KWT='Kuveyt',EGY='Mısır',LBY='Trablusgarp',DZA='Cezayir',TUN='Tunus')
def harita(bolge,yazi=(),kay='Natural Earth · kabartma: Terrain Tiles',disi=''):
  """disi: pieces the course never shows can be dropped to keep the file small"""
  H=json.loads(json.dumps(H0));H['bolge']=bolge;H['yazi']=[list(q) for q in yazi];H['kay']=kay
  for k in disi.split():H['il'].pop(k,0)
  H['ilad']={k:[AD_TR.get(k,H['ilad'][k][0])]+H['ilad'][k][1:] for k in H['il'] if k in H['ilad']}
  for k in H['il']:
    if H['ilad'][k][1:]==[0,0] or H['ilad'][k][1:]==[0.0,0.0]:   # label point: middle of the largest ring
      X=Y=0;P=[]
      for q in H['il'][k][0].split(' '):
        a,b=map(int,q.split(','));X+=a;Y+=b;P.append((X,Y))
      x=(min(p[0] for p in P)+max(p[0] for p in P))/2;y=(min(p[1] for p in P)+max(p[1] for p in P))/2;H['ilad'][k]=[H['ilad'][k][0],round(x/H['kx']+H['b0'],2),round(H['e0']-y/H['ky'],2)]
  return H
DENIZ=[['Akdeniz',18.5,34.0,700,7000,0,12.5,'su'],['Karadeniz',34.3,43.4,500,5000,0,12.5,'su'],['Ege\nDenizi',25.2,38.4,250,1500,0,11.5,'su'],['Adriyatik',16.2,42.6,500,2200,40,11.5,'su'],['Marmara',28.2,40.7,60,420,0,11.5,'su'],['Kuzey\nDenizi',3.2,56.2,700,5000,0,12.5,'su'],['Atlas\nOkyanusu',-9.2,47.5,1500,7000,0,12.5,'su'],['Baltık',19.2,57.2,600,4500,0,11.5,'su'],['Kızıldeniz',37.6,21.6,900,5000,55,12,'su'],['Hazar',51.2,41.6,900,6000,0,12,'su'],['Basra\nKörfezi',50.6,28.0,600,3500,0,11.5,'su']]
P0=lambda la,lo:(round((lo-H0['b0'])*H0['kx']),round((H0['e0']-la)*H0['ky']))
def yerkur(Y,sol='',onek=''):
  """Y {key:(name, where, lat, lon, what, text[, picture[, short name]])}"""
  S=set(sol.split());R={}
  for k,q in Y.items():
    X,Yy=P0(q[2],q[3]);r=dict(a=q[0],i=q[1],k='s',x=X,y=Yy,n=q[4],d=q[5])
    if k in S:r['et']='sol'
    if len(q)>6 and q[6]:r['g']=onek+q[6]
    if len(q)>7:r['k2']=q[7]
    R[k]=r
  return R
def M(b,en=39,boy=32,km=3000,t=None,i=None,yeni=0,**o):
  a=dict(k='ghharita',x=240,y=145,en=en,boy=boy,km=km,goster='',sec='',bolge='',boya='',il='',irmak='',yaz='',cizgi='',oklar='',lej='',lejek='',lejyer='sol',boladi=1);a.update(o);r=dict(b=b,a=dict(m=a))
  if t:r['t']=t
  if i:r['i']=i
  if yeni:r['yeni']=1
  return r
def ZZ(ad,metin,/,i=None,**a):   # card or date with drawn actors
  r=T(metin,yeni=1,**a);r['t']=ad
  if i:r['i']=i
  return r
def FF(onek):
  def F(b,g,t=None,i=None,z=None):
    r=dict(b=b,g=onek+g)
    if t:r['t']=t
    if i:r['i']=i
    if z:r['z']=z
    return r
  return F
def B(bicim,h,*b,**k): return dict(t='anlat',h=h,bicim=bicim,beats=list(b),**k)
def soh(h,kisi_,ne,*d): return dict(t='sohbet',h=h,kisi=kisi_,ne=ne,d=[dict(m=q[0] if isinstance(q[0],list) else [q[0]],o=[list(o) for o in q[1:]]) for q in d])
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def gez(h,b,en,boy,km,yer,av=None,**k):
  r=dict(t='isgez',h=h,b=b,en=en,boy=boy,km=km,yer=yer.split(),**k)
  if av:r['av']=[dict(b=q[0],yer=q[1],ex=q[2],**(dict(ip=q[3]) if len(q)>3 else {})) for q in av]
  return r
def ilk(h,en,boy,km,*t,**k): return dict(t='ghil',h=h,en=en,boy=boy,km=km,tur=[dict(zip(('il','b','ex'),q)) for q in t],**k)
def tani(h,*tur): return dict(t='tani',h=h,tur=list(tur))
def q3(b,a,o,ex,no=('','','')): return dict(b=b,a=a,o=o,ex=ex,no=list(no))
def fms(q,b,bins,*items): return dict(t='fmsort',q=q,b=b,bins=[dict(k=k,n=n) for k,n in bins],items=[dict(zip(('i','t','a','ex','no'),v)) for v in items])
ODA=dict(zf=ob('fon',240,145,z=-9,c='#e6dcc6'),zz=ob('zemin',240,246,z=-8,c='#a88f66'))
GECE=dict(zf=ob('fon',240,145,z=-9,c='#1a2238'),zz=ob('zemin',240,246,z=-8,c='#30384e'))
KIR=dict(zf=ob('fon',240,145,z=-9,c='#dbe6ea'),zz=ob('zemin',240,240,z=-8,c='#a7a270'))
def derin(ust,su='#5f9ec4',gok='#cfe4f0'): return dict(zf=ob('fon',240,145,z=-9,c=su),zz=ob('kutu',240,ust/2-6,z=-8,w=500,h=ust+12,t='',c=gok,cc='#9cc4dc'))
K='#b5302a';Yy='#2f7d43';OR='#b85a00';MV='#2f5a8a';G1='#4a463e'
def fes(x,y=238,/,**k): return dict(kisi(x,y,sapka='kasket',sc='#b23a30',biyik=1),**k)
