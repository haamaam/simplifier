"""İstanbul haritasına ayrıntı katmanı: ana caddeler, ara caddeler, yol adları, daha çok semt adı.
Girdi (OpenStreetMap, ODbL; Overpass): <klasör>/yol.json  motorway|trunk|primary|secondary yollar, <klasör>/yer.json  place düğümleri.
Kullanım: python -X utf8 istanbul_yollar.py <klasör>  → veri/istanbul-yollar.json"""
import json,sys,math,collections,os
D=sys.argv[1];K=os.path.dirname(os.path.abspath(__file__))
P=lambda la,lo:((lo-28.5)*16792,(41.35-la)*22264)          # 1 birim = 5 m
W=json.load(open(D+'/yol.json',encoding='utf-8'))['elements'];Q=json.load(open(D+'/yer.json',encoding='utf-8'))['elements']
KX=(28.60,29.36);KY=(40.855,41.215)
ic=lambda p:P(0,KX[0])[0]<=p[0]<=P(0,KX[1])[0] and P(KY[1],0)[1]<=p[1]<=P(KY[0],0)[1]
def sade(p,e):   # Douglas-Peucker
  if len(p)<3:return p
  (a,b),(c,d)=p[0],p[-1];L=math.hypot(c-a,d-b);m=0;j=0
  for i in range(1,len(p)-1):
    x,y=p[i];q=abs((c-a)*(b-y)-(a-x)*(d-b))/L if L>1e-6 else math.hypot(x-a,y-b)
    if q>m:m,j=q,i
  return sade(p[:j+1],e)[:-1]+sade(p[j:],e) if m>e else [p[0],p[-1]]
def enc(p):
  r=[];ax=ay=0
  for x,y in p:
    x,y=round(x),round(y)
    if r and (x,y)==(ax,ay):continue
    r.append(f'{x-ax},{y-ay}');ax,ay=x,y
  return ' '.join(r)
# ── caddeler: çift şerit teke iner, zincirlenir
class Izgara:
  def __init__(s,r):s.r=r;s.d=collections.defaultdict(list)
  def ekle(s,p):s.d[int(p[0]//s.r),int(p[1]//s.r)].append(p)
  def var(s,p):
    a,b=int(p[0]//s.r),int(p[1]//s.r);return any(math.dist(p,q)<s.r for i in(-1,0,1) for j in(-1,0,1) for q in s.d.get((a+i,b+j),()))
def sik(p,ad=6):
  r=[p[0]]
  for z in p[1:]:
    n=int(math.dist(z,r[-1])//ad)+1;l=r[-1];r+=[(l[0]+(z[0]-l[0])*k/n,l[1]+(z[1]-l[1])*k/n) for k in range(1,n+1)]
  return r
def zincir(L):
  L=[list(p) for p in L];B=collections.defaultdict(list)
  for i,p in enumerate(L):B[p[0]].append(i);B[p[-1]].append(i)
  kul=set();R=[]
  for i in sorted(range(len(L)),key=lambda i:-len(L[i])):
    if i in kul:continue
    kul.add(i);p=L[i]
    for _ in range(2):
      while 1:
        a=[j for j in B[p[-1]] if j not in kul]
        if not a:break
        def don(j):
          q=L[j] if L[j][0]==p[-1] else L[j][::-1];u=(p[-1][0]-p[-2][0],p[-1][1]-p[-2][1]);v=(q[1][0]-q[0][0],q[1][1]-q[0][1]);return (u[0]*v[0]+u[1]*v[1])/((math.hypot(*u)*math.hypot(*v)) or 1)
        j=max(a,key=don)
        if don(j)<.3:break
        kul.add(j);q=L[j] if L[j][0]==p[-1] else L[j][::-1];p=p+q[1:]
      p=p[::-1]
    R.append(p)
  return R
I=Izgara(16);out={}
HR=json.load(open(K+'/veri/istanbul-harita.json',encoding='utf-8'))
def dec(s):
  x=y=0;r=[]
  for q in s.split():
    a,b=map(int,q.split(','));x+=a;y+=b;r.append((x,y))
  return r
for k in('e5','tem','basin','o7','sahil'):
  for s in HR['yol'][k]:
    for q in sik(dec(s)):I.ekle(q)
for ad,tur,e,enaz in(('ana',('motorway','trunk','primary'),2.2,60),('ara',('secondary',),2.6,70)):
  L=[[P(q['lat'],q['lon']) for q in w['geometry']] for w in W if w['tags']['highway'] in tur];L=[p for p in L if len(p)>1];S=[]
  for p in sorted(zincir(L),key=lambda p:-len(p)):
    q=sik(p);yeni=[];cur=[];once=None
    for z in q:
      if ic(z) and not I.var(z):
        if not cur and once:cur.append(once)
        cur.append(z)
      else:
        if cur:cur.append(z);yeni.append(cur);cur=[]
      once=z
    if cur:yeni.append(cur)
    for c in yeni:
      if sum(math.dist(a,b) for a,b in zip(c,c[1:]))<enaz:continue
      S.append(enc(sade(c,e)))
      for z in c:I.ekle(z)
  out[ad]=S;print(ad,len(S),sum(map(len,S)))
# ── yol adları (haritada küçük etiket): yolun üstünden seyrek noktalar
et=[]
def noktala(ad,p,ara,kat):
  u=0;s=ara/2
  for a,b in zip(p,p[1:]):
    l=math.dist(a,b)
    while l and u+l>=s:
      f=(s-u)/l;et.append([ad,round(a[0]+(b[0]-a[0])*f),round(a[1]+(b[1]-a[1])*f),kat]);s+=ara
    u+=l
for a,k in(('E-5','e5'),('TEM','tem')):
  for p in HR['yol'][k]:noktala(a,dec(p),360,1)
noktala('Basın Ekspres',max((dec(s) for s in HR['yol']['basin']),key=len),260,2)
CAD={'Büyükdere Caddesi':('Büyükdere Cd.',(41.06,41.115),(28.99,29.03)),'Barbaros Bulvarı':('Barbaros Blv.',(41.04,41.066),(29.0,29.02)),'Adnan Menderes Bulvarı':('Vatan Cd.',(41.008,41.03),(28.92,28.952)),'Turgut Özal Millet Caddesi':('Millet Cd.',(41.0,41.025),(28.92,28.952)),'Kennedy Caddesi':('Sahil yolu',(40.97,41.02),(28.88,28.99)),'Atatürk Bulvarı':('Atatürk Blv.',(41.008,41.025),(28.945,28.965)),'Bağdat Caddesi':('Bağdat Cd.',(40.95,40.985),(29.03,29.11)),'Şile Otoyolu':('Şile yolu',(41.02,41.06),(29.11,29.3)),'Hasdal-Kemerburgaz Yolu':('Havalimanı yolu',(41.09,41.2),(28.88,28.99)),'Avrasya Tüneli':('Avrasya Tüneli',(40.99,41.01),(28.95,29.04)),'Rauf Orbay Caddesi':('Sahil yolu',(40.95,40.985),(28.8,28.9)),'Fahrettin Kerim Gökay Caddesi':('Minibüs Cd.',(40.95,41.0),(29.03,29.12)),'Halaskargazi Caddesi':('Halaskargazi Cd.',(41.04,41.07),(28.97,29.0)),'Piyalepaşa Bulvarı':('Piyalepaşa Blv.',(41.03,41.07),(28.95,28.99))}
for tam,(kisa,(a,b),(c,d)) in CAD.items():
  L=[[P(q['lat'],q['lon']) for q in w['geometry']] for w in W if w['tags'].get('name')==tam and any(a<=q['lat']<=b and c<=q['lon']<=d for q in w['geometry'])]
  if not L:print('ad yok',tam);continue
  noktala(kisa,max(zincir(L),key=lambda p:sum(math.dist(x,y) for x,y in zip(p,p[1:]))),170,3)
# ── kopuk uçlar (tünel, kavşak): yakın iki uç birleşir
ek={}
for k in('tem','o7'):
  U=[(i,p) for i,s in enumerate(HR['yol'][k]) for p in(dec(s)[0],dec(s)[-1])];ek[k]=[]
  for n,(i,p) in enumerate(U):
    c=sorted((math.dist(p,q),j,q) for j,q in U if j!=i)
    if c and 1<c[0][0]<(320 if k=='tem' else 200) and n<U.index((c[0][1],c[0][2])):ek[k].append(enc([p,c[0][2]]))
out['ek']=ek;print({k:len(v) for k,v in ek.items()})
# ── semtler: yakınlaşınca görünen ikinci sıra
var={s[0] for s in HR['semtler']};IST='''Çobançeşme Bahçelievler Güneşli Yeşilköy Yeşilyurt Florya Ataköy Osmaniye Güngören Haznedar Tozkoparan Davutpaşa Zeytinburnu Kazlıçeşme Cevizlibağ Merkezefendi Topkapı Şehremini Fındıkzade Cerrahpaşa Kocamustafapaşa Karagümrük Edirnekapı Ayvansaray Balat Fener Vefa Beyazıt Laleli Sirkeci Yenikapı Eyüpsultan Rami Topçular Silahtarağa Çağlayan Kâğıthane Gültepe Çeliktepe Seyrantepe Ayazağa Maslak Levent Bomonti Nişantaşı Balmumcu Yıldız Ortaköy Arnavutköy Bebek Emirgan Hasdal Kemerburgaz Beylerbeyi Çengelköy Kuzguncuk Bulgurlu Libadiye Harem Selimiye Yeldeğirmeni Moda Feneryolu Merdivenköy Sahrayıcedit Bostancı Suadiye Caddebostan Yenisahra Küçükbakkalköy Kayışdağı Dudullu Esatpaşa Şerifali Başakşehir Kayaşehir Bahçeşehir Küçükçekmece Beşyol Sultangazi Beykent Gürpınar Yakuplu Samandıra Sultanbeyli Sancaktepe Cevizli Soğanlık Yakacık Kaynarca Anadoluhisarı Kanlıca'''.split()
AYRI={'Hasdal':(41.0990,28.9640),'Edirnekapı':(41.0285,28.9345),'Fındıkzade':(41.0100,28.9410),'Harem':(41.0125,29.0095),'Topkapı':(41.0190,28.9230),'Çağlayan':(41.0660,28.9830),'Kocamustafapaşa':(41.0025,28.9290),'Arnavutköy':(41.0675,29.0430),'Selimiye':(41.0085,29.0170),'Anadoluhisarı':(41.0830,29.0680),'Göztepe':(40.98,29.06)}
s2=[]
for n in IST:
  if n in var:continue
  if n in AYRI:la,lo=AYRI[n]
  else:
    c=[e for e in Q if e['tags'].get('name')==n and 'lat' in e]
    if not c:print('semt yok',n);continue
    if len(c)>1:print('çok',n,[(round(e['lat'],3),round(e['lon'],3)) for e in c])
    la,lo=c[0]['lat'],c[0]['lon']
  x,y=P(la,lo);s2.append([n,round(x),round(y)])
s2=[[n,*map(round,P(la,lo))] for n,la,lo in(('Eski Atatürk\nHavalimanı',40.9790,28.8160),('İstanbul Havalimanı',41.2610,28.7420),('Sabiha Gökçen',40.8986,29.3092))]+s2
out['ad']=et;out['semt2']=s2
json.dump(out,open(K+'/veri/istanbul-yollar.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print({k:len(json.dumps(v,ensure_ascii=False)) for k,v in out.items()},len(et),len(s2))
