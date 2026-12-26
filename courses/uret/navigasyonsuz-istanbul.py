import json,os,math
from kur import *
from istanbul_yerler import Y,SEMT,harita
from istanbul_tabela import N,K1,K2,K3
ID='navigasyonsuz-istanbul'
P=lambda lat,lon:(round((lon-28.5)*16792),round((41.35-lat)*22264))
KAY=json.load(open(f'{KOK}/gorsel/kaynak.json',encoding='utf-8'))
yaka={'a':'Avrupa yakası','k':'Anadolu yakası'}
HR,SM,SM2=harita(KOK)
# ── yerler: İstanbul kursundan alınanlar ve kavşaklar
KULLAN='taksim besiktas kadikoy uskudar eminonu karakoy levent bakirkoy atasehir havalimani sabiha akasya istinyepark mall camlica galatakulesi kizkulesi yesilkoy maslak ortakoy sultanahmet moda rumelihisari mecidiyekoy beylikduzu bostanci caddebostan'.split()
KISA=dict(taksim='Taksim',besiktas='Beşiktaş',sultanahmet='Sultanahmet',havalimani='İst. Havalimanı',sabiha='Sabiha Gökçen',camlica='Çamlıca',galatakulesi='Galata Kulesi')
yerler={}
for k in KULLAN:
  ad,ilce,y,la,lo,ne,d,u=Y[k];a,b=P(la,lo);r=dict(a=ad,i=f'{ilce} ilçesi, {yaka[y]}',k='anadolu' if y=='k' else 'avrupa',x=a,y=b,n=ne,d=d,u=u)
  if 'ist-'+k in KAY:r['g']='ist-'+k
  if k in KISA:r['k2']=KISA[k]
  yerler[k]=r
KAV=dict(
 k_cob=('Çobançeşme','E-5 üstünde',40.9925,28.8205,'E-5 ile Basın Ekspres','Batıdaki ilk büyük kavşak. Buradan kuzeye dönen **Basın Ekspres** seni TEM’e çıkarır.'),
 k_top=('Topkapı','E-5 üstünde',41.0180,28.9150,'E-5 ile eski şehir','Surların dibi. Eski şehre, **Aksaray’a** ve sahile buradan inilir. Yolun adı burada O-1 olur.'),
 k_hal=('Haliç Köprüsü','E-5 üstünde',41.0410,28.9400,'Haliç’in üstü','Kısa bir köprü; Boğaz değil, **Haliç**. Sağında ve solunda dar su görürsün. Hâlâ Avrupa’dasın.'),
 k_okm=('Okmeydanı','E-5 üstünde',41.0560,28.9620,'E-5 ile TEM’in kestirmesi','Kuzeye ayrılan yol **Hasdal’a**, yani TEM’e ve İstanbul Havalimanı’na çıkar.'),
 k_zin=('Zincirlikuyu','E-5 üstünde',41.0670,29.0110,'köprüden önce son çıkış','**1. köprüden önce son karar yeri**. Kuzeyi Levent, güneyi Beşiktaş. Kaçırırsan karşıya geçersin.'),
 k_alt=('Altunizade','E-5 üstünde',41.0225,29.0480,'köprüden sonra ilk büyük kavşak','Anadolu yakasında **köprüden sonra**. Üsküdar ve Çamlıca buradan ayrılır.'),
 k_uzu=('Uzunçayır','E-5 üstünde',40.9990,29.0565,'O-1 ile D-100','Boğaz köprüsünden inen yol ile Anadolu’nun E-5’i burada birleşir. **Kadıköy ve Akasya** çıkışları.'),
 k_koz=('Kozyatağı','E-5 üstünde',40.9800,29.0980,'E-5 ile TEM','Doğudaki bağlantı: kuzeye dönen yol **Ataşehir’e ve TEM’e** gider.'),
 k_mah=('Mahmutbey','TEM üstünde',41.0620,28.8150,'TEM ile Basın Ekspres','Batının düğümü: **havalimanı, Edirne, Bakırköy ve Ankara** yönleri burada ayrılır.'),
 k_has=('Hasdal','TEM üstünde',41.1000,28.9650,'TEM ile havalimanı yolu','Havalimanından inen D-020 burada TEM’e bağlanır. **Okmeydanı kestirmesi** de buradan.'),
 k_sey=('Seyrantepe–Levent','TEM üstünde',41.1010,29.0030,'2. köprüden önce son çıkış','Levent, Maslak ve stat çıkışı. **2. köprüden önce** son karar yeri.'),
 k_kav=('Kavacık','TEM üstünde',41.0890,29.0900,'2. köprüden sonra ilk çıkış','Anadolu’ya geçince ilk çıkış: **Beykoz ve sahil**. Köprüyü yanlışlıkla geçen buradan döner.'),
 k_umr=('Ümraniye','TEM üstünde',41.0290,29.1200,'TEM ile Şile yolu','**Çamlıca, Üsküdar, Şile** ayrımı.'),
 k_ana=('Ataşehir ayrımı','TEM üstünde',40.9990,29.1200,'TEM’in ikiye ayrıldığı yer','Bir kol **Ankara’ya** ve Sabiha Gökçen’e, öteki Kozyatağı üzerinden Kadıköy’e.'))
for k,(ad,i,la,lo,n,dd) in KAV.items():
  a,b=P(la,lo);yerler[k]=dict(a=ad,i=i,k='avrupa' if lo<29.03 else 'anadolu',x=a,y=b,n=n,d=dd)
yerler['k_sey']['k2']='Seyrantepe'
for k,ad,n,la,lo in(('aksaray','Aksaray','eski şehrin ortası',41.0100,28.9510),('harem','Harem','araba vapuru iskelesi',41.0125,29.0095),('sariyer','Sarıyer','Boğaz’ın kuzeyi',41.1695,29.0555)):
  a,b=P(la,lo);yerler[k]=dict(a=ad,i=n,k='anadolu' if k=='harem' else 'avrupa',x=a,y=b,n=n,d='')
# ── yol ağı: panellere gerçek yol çizgisi
def pts(s):
  X=Y_=0;r=[]
  for q in s.split():
    a,b=map(int,q.split(','));X+=a;Y_+=b;r.append((X,Y_))
  return r
def enc(p):
  r=[];ax=ay=0
  for x,y in p:
    x,y=round(x),round(y);r.append(f'{x-ax},{y-ay}');ax,ay=x,y
  return ' '.join(r)
CIZ=[pts(s) for k in ('e5','tem','basin','sahil','o7') for s in HR['yol'][k]]+[pts(HR['cad']['bagdat'][0])]
def yol(a,b):
  en=None
  for c in CIZ:
    # sık örnekle
    q=[c[0]]
    for z in c[1:]:
      n=int(math.dist(z,q[-1])//30)+1;l=q[-1];q+=[(l[0]+(z[0]-l[0])*k/n,l[1]+(z[1]-l[1])*k/n) for k in range(1,n+1)]
    i=min(range(len(q)),key=lambda k:math.dist(q[k],a));j=min(range(len(q)),key=lambda k:math.dist(q[k],b));e=math.dist(q[i],a)+math.dist(q[j],b)
    if e<420 and (en is None or e<en[0]): en=(e,q[i:j+1] if i<=j else q[j:i+1][::-1])
  if not en: return None
  p=en[1];s=[p[0]]
  for z in p[1:-1]:
    if math.dist(z,s[-1])>60: s.append(z)
  return enc(s+[p[-1]])
def cizgi(*d):   # d: (enlem,boylam) … → gerçek yol üstünde [[boylam,enlem],…]
  r=[]
  for a,b in zip(d,d[1:]):
    q=yol(P(*a),P(*b))
    for x,y in (pts(q) if q else [P(*a),P(*b)])[1 if r else 0:]: r.append([round(28.5+x/16792,5),round(41.35-y/22264,5)])
  return r
HK=dict(levent=(41.0781,29.0125),akasya=(41.0016,29.0548),besiktas=(41.0417,29.0070),istinyepark=(41.1103,29.0326),mall=(41.0632,28.8070),sabiha=(40.8986,29.3092),uskudar=(41.0265,29.0151),kadikoy=(40.9913,29.0225))
dugum={}
for k,(a,y,la,lo,pan) in N.items():
  x_,y_=P(la,lo);L=[]
  for p in pan:
    p=dict(p)
    if p.get('git'):
      b=N[p['git']];r=yol((x_,y_),P(b[2],b[3]))
      if r:p['r']=r
    h=[q for q in p.get('hedef',[]) if q in HK]
    if h:p['s']=list(P(*HK[h[0]]))
    L.append(p)
  R0=[pts(p['r'])[0] for p in L if p.get('r')]
  if R0:x_,y_=R0[0]   # aracın yeri yolun üstünde
  dugum[k]=dict(a=a,yol=y,x=x_,y=y_,k=L)
  if lo>29.04 or la<41.03 and lo>28.995:dugum[k]['k0']=1   # Anadolu yakası

# ── kısaltmalar
def M(b,en,boy,km,t=None,i=None,g=None,**o):
  a=dict(k='istharita',x=240,y=145,en=en,boy=boy,km=km,goster='',sec='',yol='',hat='',cad='',alan='',yaz='',sur=0);a.update(o)
  r=dict(b=b,a=dict(m=a))
  if t:r['t']=t
  if i:r['i']=i
  if g:r['g']=g
  return r
def B(bicim,h,*b,**k):
  if bicim!='oku':
    for q in b: q['yeni']=1   # her kart kendi başına durur
  return dict(t='anlat',h=h,bicim=bicim,beats=list(b),**k)
def lev(x,y,y1,z1='yesil',w=220,h=130,**k): return dict(k='tblev',x=x,y=y,y1=y1,z1=z1,w=w,h=h,**k)
def gez(h,b,en,boy,km,yer,av=None,**k):
  r=dict(t='isgez',h=h,b=b,en=en,boy=boy,km=km,yer=yer.split(),**k)
  if av:r['av']=[dict(b=q[0],yer=q[1],ex=q[2],**(dict(ip=q[3]) if len(q)>3 else {})) for q in av]
  return r
def koy(h,en,boy,km,tol,*t,**k): return dict(t='iskoy',h=h,en=en,boy=boy,km=km,tol=tol,tur=[dict(yer=q) if isinstance(q,str) else q for q in t],**k)
def soh(h,kisi,ne,*d): return dict(t='sohbet',h=h,kisi=kisi,ne=ne,d=[dict(m=q[0] if isinstance(q[0],list) else [q[0]],o=[list(o) for o in q[1:]]) for q in d])
def sur(ad,hedef,bas,b,ex,**k): return dict(t='tbsur',h='Hedef: '+ad,ad=ad,hedef=hedef,bas=bas,b=b,ex=ex,**k)
def tan(h,*t): return dict(t='tani',h=h,tur=[dict(b=q[0],a=q[1],o=q[2],ex=q[3],no=q[4]) for q in t])
YOL=dict(k='tbyol',x=240,y=145,z=-9)
G=lambda b,g,t=None,i=None:{k:v for k,v in dict(b=b,g=g,t=t,i=i).items() if v}

# ═════════ 1. Tabelayı oku
renk=D('renk','Rengi ne söylüyor?',7,
 A('Tek bakışta bir tabela',
  T('Telefon öldü, İstanbul’da direksiyondasın. Bir tabela **iki üç saniye** görünür. Hepsini okuyamazsın; ama nereye bakacağını bilirsen o süre yeter.',m=YOL,a=lev(240,78,'Beşiktaş\nSarıyer\nAnkara',w=230,h=128,no='O-2',ok1='asagi',f=20)),
  T('Önce **rengi** gör. Yazıyı okumadan önce hangi tür yolda olduğunu söyler. Yeşil: **otoyol**. Işık yok, durmak yok, U dönüşü yok.',m=None,a=dict(x=240,y=140,w=300,h=170,f=26,t='yeşil zemin: otoyol')),
  T('Sonra **oku** gör. Aşağı bakan ok “bu şeritte kal, düz git” demek. Yana yatan ok “buradan ayrıl” demek. İstanbul’da yanlışların çoğu yazıdan değil, oktan olur.',a=dict(x=130,w=210,h=140,f=20,t='düz git'),b=lev(355,140,'Levent\nSarıyer','beyaz',w=210,h=140,f=20,ok1='sag',t='buradan ayrıl')),
  T('Sonra **son satırı** oku. Yakın yer üstte, uzak yer altta yazar. En alttaki büyük ad (Ankara, Edirne) **yönünü** söyler; üsttekiler sırayla geçeceğin yerlerdir.',b=None,a=dict(x=240,w=300,h=170,f=26,hl=3,t='en alttaki: yön')),
  T('Turuncu küçük kutu yolun **numarası**. Ad değişir, semt değişir, numara değişmez. Kaybolunca önce onu ara.',a=dict(hl=0,t='O-2: yolun numarası'),o=ok(90,28,205,66)),
  dict(b='Gerçeği böyle: ok sağa yatık, yani **buradan ayrılıyorsun**. Son satır Ankara, yani doğu. Yeşil alan otoyol; beyaz çerçeve, tabelanın şehir içi bir yolda durduğunu söylüyor.',g='tab-kopru')),
 B('kartlar','Beş renk, beş yol',
  dict(t='Yeşil',i='otoyol',b='**Otoyol.** O-1, O-2 gibi numaralı, ışıksız, kesintisiz büyük yollar. Kiminde gişe var. Yeşile girince bir sonraki çıkışa kadar **geri dönüş yok**. İstanbul’da iki çevreyolu da yeşildir.',a=dict(a=lev(240,140,f'{K2}\nEdirne',w=320,h=160,no='O-2',ok1='asagi',f=25))),
  dict(t='Mavi',i='devlet yolu',b='**Devlet yolu.** D harfiyle başlar. İstanbul’da en ünlüsü D-100, yani **E-5**. Kenarında durak, benzinci, yan yol olur.',a=dict(a=lev(240,140,'Bostancı\nKartal\nKocaeli','mavi',w=300,h=170,no='D-100',ok1='asagi',f=25))),
  dict(t='Beyaz',i='şehir içi',b='**Belediyenin yolu.** Cadde ve sokaklar. Büyük yoldan beyaza saparsan **mahalleye** giriyorsun demektir. Kaybolduğunda ise beyaz tabelada “Çevreyolu” yazısını ararsın.',a=dict(a=lev(240,140,'Levent\nEtiler','beyaz',w=280,h=150,ok1='sag',f=25))),
  dict(t='Kahverengi',i='gezi yeri',g='tab-kahve',b='**Turistik yer.** Müze, saray, kale, tarihî çarşı. Yön bulmak için değil, varınca kapıyı bulmak için yararlı.',a=dict(a=lev(240,140,'Rumeli Hisarı','kahve',w=300,h=110,ok1='sag',f=25))),
  dict(t='Sarı',i='geçici',b='**Yol çalışması.** Öteki tabelalarla çelişirse sarıya uyulur: şerit kapanmış, yol kaydırılmıştır. Sarıyı izle, bitince eski yönüne dön.',a=dict(a=lev(240,140,'Yol çalışması\nsola geç','sari',w=300,h=140,ok1='sol',f=24))),b='Karayolları’nın kuralı bu. Şehir içinde istisna görürsün, ama ilk tahmin için renk yeter.'),
 A('Tabelanın içinde tabela',
  T('Bazen yeşil tabelanın içinde **başka renk** bir kutu olur. Bu bir hata değil, bir haber: o çıkıştan sapınca gireceğin yolun türünü gösterir.',a=lev(240,130,'Kadıköy\nGöztepe',w=320,h=180,no='O-1',ok1='sag',f=25,ic='mavi|Bostancı')),
  T('Tersi de olur: beyaz şehir içi tabelasının içinde yeşil kutu. “Buradan dönersen **otoyola** çıkarsın.” Bilmeden girersen kendini köprüde bulabilirsin.',a=dict(y1='Beşiktaş\nBalmumcu',z1='beyaz',no='',ok1='ust',ic='yesil|Ankara')),
  dict(b='Gerçek bir direk. Üstteki beyaz tabelada **yeşil Çevreyolu** kutusu: sola dönersen otoyola çıkarsın. Alttakinde kahverengi kutu: sağda gezilecek bir yer, Belgrad Ormanı.',g='tab-ormanyol')),
 tan('Rengi oku, yazıyı değil',
  ('Mahallede gidiyorsun. Beyaz tabelanın sağ yanında **yeşil bir kutu** var, içinde “Edirne”. Kutuya doğru saparsan ne olur?',dict(a=lev(240,135,'Mecidiyeköy\nŞişli','beyaz',w=310,h=170,ok1='sag',f=24,ic='yesil|Edirne')),['Otoyola çıkarım','Edirne Caddesi’ne girerim','Bir otoparka girerim'],'Yeşil, **otoyol** demek. Küçük bir yolda bile o kutu çevreyolu girişini haber verir.',['','Sokak adları bu tabelalarda değil, köşedeki küçük levhalarda yazar.','Otoparkın işareti mavi zeminde P harfidir.']),
  ('Yeşil tabelalı yoldasın, çıkışı kaçırdın. Yandaki **beyaz** tabelaya ulaşmak için geri geri gitmeyi düşünüyorsun.',dict(m=YOL,a=lev(240,80,'Edirne',w=240,h=100,no='O-1',ok1='asagi',f=24)),['Sonraki çıkışa kadar giderim','Dörtlüleri yakıp geri giderim','Emniyet şeridinde beklerim'],'Yeşil yolda **geri dönüş yoktur**. Sonraki çıkış en çok beş on dakika ötede; ondan sonra ne yapılacağını bu kursta öğreneceksin.',['','Otoyolda geri gitmek en ölümcül hatalardan biridir.','Şerit arıza içindir; beklemek çıkışı geri getirmez.']),
  ('Tabela mavi, üstünde **D-100** yazıyor. Yoldan geçen birine sorsan bu yola ne der?',dict(m=YOL,a=lev(240,80,'Kartal\nKocaeli','mavi',w=240,h=120,no='D-100',ok1='asagi',f=22)),['E-5','TEM','Sahil yolu'],'Resmî numarası D-100, dildeki adı **E-5**. Tabelada ikisini de görebilirsin.',['','TEM yeşildir; numarası O ile başlar.','Sahil yolunun numarası yazmaz.'])),
 S('Üç satırlı bir tabela: “Altunizade, Kadıköy, Ankara”. Kadıköy’e gideceksin. Bu tabela sana ne söyledi?',['Önce Altunizade’den geçeceksin','Ankara, Kadıköy’den daha yakın','Kadıköy’e buradan sapılır'],'Yakından uzağa dizilir: önce Altunizade, sonra Kadıköy, en sonda **yön** olarak Ankara. Sapma oku da yok; düz gidiyorsun.'),tag='Öğren')

numara=D('numara','O-1, O-2, D-100',7,
 dict(t='iskat',h='Dört numara, bütün şehir',b='Tabelada bu dört numarayı ararsın. Her birine dokun.',en=41.06,boy=28.98,km=70,yer='taksim kadikoy havalimani sabiha bakirkoy levent atasehir'.split(),
  kat=[dict(k='e5',ad='E-5',uzun='E-5: tabelada D-100 ve O-1',b='Şehrin içinden geçer. Tabelada iki numarası var: köprü çevresinde **O-1** (1. Çevreyolu), iki ucunda **D-100**. Aynı çizgi, tek yol gibi düşün.'),
   dict(k='tem',ad='TEM',uzun='TEM: tabelada O-2, O-3, O-4',b='Kuzeydeki otoyol. Ortası **O-2** (2. Çevreyolu), batı ucu **O-3** Edirne’ye, doğu ucu **O-4** Ankara’ya. Hepsinin yanında E-80 de yazar.'),
   dict(k='basin',ad='Basın Ekspres',uzun='Basın Ekspres: tabelada O-7',b='E-5’i TEM’e bağlayan dik yol. “Basın Ekspres” adını tabelada zor bulursun; **O-7, Mahmutbey, İkitelli** yazar.'),
   dict(k='o7',ad='Kuzey yolu',uzun='Kuzey Marmara: tabelada O-7',b='**3. köprünün** ve havalimanının yolu. O da O-7. Adı “Yavuz Sultan Selim Köprüsü” diye geçer. Şehre girmeden karşıya geçirir; içeri gideceksen girme.')],
  tur=[dict(b='Tabelada **O-2** ve E-80 yazıyor. Hangi yoldasın?',kat='tem',ex='O-2, 2. Çevreyolu; halkın diliyle TEM. **E-80** onun Avrupa numarası.'),
   dict(b='Tabelada **O-1** yazıyor, önünde bir **Boğaz köprüsü** var. Hangi yol?',kat='e5',ex='O-1, yani **1.** Çevreyolu, 1. köprüden geçer. Kolay ezber: O-1 → 1. köprü, O-2 → 2. köprü.'),
   dict(b='Bakırköy tarafında **O-7, İkitelli, Mahmutbey** tabelasına girdin.',kat='basin',ex='Güneyde O-7 görürsen bu **Basın Ekspres’tir**: kuzeye, TEM’e çıkıyorsun.',no=dict(o7='O-7’nin kuzeydeki uzun kolu bu. Ama sen Bakırköy tarafındasın.'))]),
 B('kartlar','Tabelada yazan, dilde söylenen',
  dict(t='1. köprü',i='tabelada başka',b='Tabelada **15 Temmuz Şehitler Köprüsü** yazar. Halk “birinci köprü” ya da “Boğaz Köprüsü” der. Üstünden O-1 geçer.',g='ist-x-kopru1',a=dict(a=lev(240,140,'15 Temmuz\nŞehitler Köprüsü',w=320,h=150,no='O-1',ok1='asagi',f=25))),
  dict(t='2. köprü',i='FSM',b='Tabelada **Fatih Sultan Mehmet Köprüsü**, bazen “FSM Köprüsü”. Halk “ikinci köprü” der. Üstünden O-2 geçer.',g='ist-x-kopru2',a=dict(a=lev(240,140,'Fatih Sultan\nMehmet Köprüsü',w=320,h=150,no='O-2',ok1='asagi',f=25))),
  dict(t='3. köprü',i='kuzeyde',b='Tabelada **Yavuz Sultan Selim Köprüsü**. Merkezden çok uzak. Adını ilk kez görüp “bu da bir köprü” diye girersen, iki saat dolaşırsın.',a=dict(a=lev(240,140,'Yavuz Sultan\nSelim Köprüsü',w=320,h=150,no='O-7',ok1='asagi',f=25))),
  dict(t='Çevreyolu',i='numarasız yazılırsa',b='Mahalle içindeki beyaz tabelada yalnız **“Çevreyolu”** yazar. En yakın büyük yola çıkarır demektir. “2. Çevreyolu” yazıyorsa TEM’dir.',a=dict(a=lev(240,140,'Çevreyolu','beyaz',w=280,h=110,ok1='sag',f=28))),
  dict(t='Atatürk Havalimanı',i='eski ad',b='Batıdaki tabelalarda hâlâ yazar. Orası artık yolcu uçuşuna **kapalı**; tabela yalnız Yeşilköy yönünü gösterir. Uçağa gidiyorsan **İstanbul Havalimanı** yazanı izle.',a=dict(a=lev(240,140,'Atatürk Havalimanı\nYeşilköy','beyaz',w=330,h=140,ok1='sag',f=24))),b='Tabeladaki resmî ad ile duyduğun ad farklı. Beş çift.'),
 tan('Hangi köprüye gidiyorsun?',
  ('Üstünde **O-2** yazan tabelanın altından geçtin.',dict(m=YOL,a=lev(240,80,f'{K2}\nAnkara',w=280,h=125,no='O-2',ok1='asagi',f=21)),['İkinci köprüye','Birinci köprüye','Üçüncü köprüye'],'O-**2**, **2.** köprü.',['','Birinci köprünün yolu O-1.','Üçüncü köprünün yolu O-7.']),
  ('Yol tarifi alıyorsun: “Birinci köprüden geç.” Tabelalarda **“birinci köprü”** diye bir yazı göremiyorsun.',dict(m=YOL,a=lev(130,85,K1,w=225,h=120,no='O-1',ok1='asagi',f=17),b=lev(355,85,K2,w=225,h=120,no='O-2',ok1='sag',f=17)),['15 Temmuz yazanı izlerim','Fatih yazanı izlerim','İkisi de aynı yere gider'],'1. köprünün tabeladaki adı **15 Temmuz Şehitler Köprüsü**. Numarası da ipucu: O-1.',['','O, 2. köprü.','İkisi de karşıya geçer, ama 7 kilometre arayla.']),
  ('Yeni havalimanından dönüyorsun, hedef Kadıköy. Yeşil tabelada **Yavuz Sultan Selim Köprüsü, Ankara** yazıyor. Ankara doğru yön gibi…',dict(m=YOL,a=lev(240,80,f'{K3}\nKocaeli\nAnkara',w=280,h=135,no='O-7',ok1='sag',f=20)),['Girmem, bu kuzeydeki 3. köprü','Girerim, Ankara doğuda','Girerim, bütün köprüler merkezde'],'Yön doğru, **yol yanlış**. 3. köprü seni şehrin çok dışından geçirir. Kadıköy için Hasdal’a inilir.',['','Doğuda, ama 40 kilometre kuzeyden dolaşır.','İkisi merkezde, üçüncüsü Karadeniz ağzında.'])),
 S('Telefonda “TEM’e çık” dediler. Mahalle içindesin. Hangi tabelayı ararsın?',['2. Çevreyolu','1. Çevreyolu','D-100'],'TEM’in şehir içindeki resmî adı **2. Çevreyolu**, numarası O-2. “1. Çevreyolu” E-5 tarafına çıkarır.'),tag='Öğren')

yon=D('yon','Ankara doğu, Edirne batı',7,
 A('Şehir adları birer pusuladır',
  M('Beşiktaş’tan Kadıköy’e gidiyorsun, tabelada kocaman **Ankara** yazıyor. Ankara’ya gitmeyeceksin. Ama Ankara **doğuda**; tabela “doğuya giden yol bu” diyor.',41.03,29.0,52,yol='e5 tem',yaz='ANKARA →@29.22,41.0|← EDİRNE@28.78,41.03'),
  M('Bütün büyük yollarda bu iki ad tekrarlanır. **Ankara** görürsen Anadolu yönüne, **Edirne** görürsen Avrupa’nın batısına gidiyorsun. Pusulan bu.',41.03,29.0,64,yol='e5 tem',goster='kadikoy besiktas bakirkoy atasehir',yaz='ANKARA →@29.26,41.06|← EDİRNE@28.74,41.09'),
  M('Kendine tek soru sor: hedefim **doğumda mı, batımda mı?** Levent’ten Akasya’ya: doğuda, Ankara. Kadıköy’den Bakırköy’e: batıda, Edirne. Yolculuğun yarısı bu.',41.01,28.98,40,yol='e5',goster='levent akasya kadikoy bakirkoy')),
 B('kartlar','Altı pusula adı',
  M('**Nereye?** Başkente; 450 kilometre doğuda. Sen o kadar gitmeyeceksin, tabela yalnız yönü söylüyor: iki çevreyolunda da **Anadolu yakasına** doğru. Köprüden önceysen ve düz gidersen karşıya geçersin.',41.02,29.05,44,'Ankara','doğuya',yol='e5 tem',goster='kadikoy atasehir',yaz='ANKARA →@29.22,41.05'),
  M('**Nereye?** Bulgaristan sınırındaki şehre; 240 kilometre batıda. Anadolu’dan bakınca bu yön köprüye, Avrupa’dan bakınca şehrin dışına gider. **Tekirdağ** ve **Avcılar** da aynı yönü gösterir.',41.03,28.85,44,'Edirne','batıya',yol='e5 tem',goster='bakirkoy beylikduzu',yaz='← EDİRNE@28.71,41.1'),
  M('**Nereye?** İstanbul’un doğu komşusu olan ile; merkezi İzmit. E-5’te Kadıköy’ü geçince Ankara yerine sık sık bu yazar. **Bostancı, Maltepe, Kartal ve Pendik** hep bu yol üstünde.',40.94,29.15,34,'Kocaeli','E-5’te doğuya',yol='e5',goster='bostanci sabiha',yaz='KOCAELİ →@29.22,40.99'),
  M('**Nereye?** Eski şehrin ortasındaki büyük meydana. Eski şehir haritadaki turuncu alan: üç yanı su, batısı **sur**; bugünkü **Fatih ilçesi**. E-5’ten **Topkapı’da** ayrılır, Vatan ya da Millet Caddesi’nden üç kilometre inersin. Sultanahmet’e de bu tabelayla gidilir.',41.0165,28.9450,9,'Aksaray','eski şehrin ortası',yol='e5',alan='yarimada',sur=1,sec='aksaray',goster='k_top eminonu sultanahmet',semt=0),
  M('**Nereye?** Üsküdar ile Kadıköy arasındaki iskeleye. Arabalar buradan **vapura biner**, karşıya, Sirkeci’ye geçer. E-5’te batıya giderken bu adı görürsen yol denize iniyor demektir.',41.005,29.025,9,'Harem','Anadolu’da sahil',yol='e5',sec='harem',goster='kadikoy uskudar',semt=0),
  M('**Nereye?** Boğaz’ın Avrupa kıyısındaki en kuzey ilçeye; Levent’ten on kilometre yukarıda. **Maslak’a ve İstinye’ye** giden de bu yazıyı izler, çünkü ikisi yolun üstünde.',41.125,29.04,20,'Sarıyer','kuzeye',yol='tem',sec='sariyer',goster='levent maslak istinyepark',semt=0),b='Tabelalarda en çok bunlar tekrarlanır. Gideceğin yer yazmıyorsa bunlardan biri yazar.'),
 tan('Doğu mu, batı mı?',
  ('**Zincirlikuyu’dasın**, Avrupa yakasında. Kadıköy’e gideceksin.',dict(M('',41.035,29.02,19,yol='e5',sec='k_zin',goster='kadikoy',semt=0)['a']),['Ankara','Edirne','Aksaray'],'Kadıköy karşıda, doğuda. **Ankara** yazan şerit köprüye çıkar.',['','Edirne batıya, Mecidiyeköy’e gider.','Aksaray eski şehir; o da batıda.']),
  ('**Kozyatağı’ndasın**, Anadolu yakasında. Beşiktaş’a gideceksin.',dict(M('',41.01,29.05,20,yol='e5 tem',sec='k_koz',goster='besiktas',semt=0)['a']),['Edirne','Ankara','Kocaeli'],'Beşiktaş batıda. Anadolu’da **Edirne** ve köprü adları aynı yönü gösterir.',['','Ankara seni şehirden çıkarır.','Kocaeli de doğu.']),
  ('**Bakırköy’desin**. Taksim’e gideceksin. İkisi de Avrupa yakasında.',dict(M('',41.02,28.92,22,yol='e5',sec='bakirkoy',goster='taksim',semt=0)['a']),['Ankara','Edirne','Tekirdağ'],'Taksim, Bakırköy’ün doğusunda. Karşıya geçmeyeceksin, ama **aynı yöne** gidiyorsun: Ankara. Köprüden önce çıkarsın.',['','Edirne seni havalimanına ve Avcılar’a götürür.','Tekirdağ da batıda.'])),
 koy('Tabelanın gösterdiği uç',41.03,28.98,60,9,dict(yer='sabiha',b='Tabela: **Kocaeli, Ankara**. Bu yönün en ucundaki havalimanını işaretle.',ex='Doğu ucu: Sabiha Gökçen.'),dict(yer='beylikduzu',b='Tabela: **Avcılar, Tekirdağ, Edirne**. Bu yönün en ucundaki ilçeyi işaretle.',ex='Batı ucu: Beylikdüzü.'),dict(yer='maslak',tol=5,b='Tabela: **Sarıyer**. Levent’in kuzeyindeki iş merkezini işaretle.',ex='Kuzey: Maslak.'),yol='e5 tem'),
 S('Avrupa’da E-5’tesin, hedef Mecidiyeköy. Tabelada Mecidiyeköy yazmıyor; “Okmeydanı, 1. köprü, Ankara” yazıyor. Batıdan geliyorsun.',['Bu şeritte kalırım','Çıkıp sorarım','Geri dönerim'],'Mecidiyeköy, Okmeydanı ile köprünün **arasında**. Tabela her yeri yazamaz; sen hedefin hangi iki ad arasında kaldığını bil.'),tag='Yap')

serit=D('serit','Çıkışa iki bin metre',7,
 B('zaman','Bir çıkış kendini dört kez haber verir',
  T('İlk haber: sağda **kavşağın adı**. Daha yön yok, yalnız ad ve turuncu bir kavşak resmi. Adını duyduğun kavşaksa şimdi **sağ şeride** geçmeye başla.',m=YOL,a=lev(330,95,'Seyrantepe\nKavşağı',w=210,h=110,f=22,dir=1)) | dict(t='2000 m'),
  T('Kenardaki büyük levha: düz giden adlar yukarıda, **ayrılanlar yan okta**. Saatte 90 kilometreyle çıkışa **40 saniyen** var.',m=YOL,a=lev(320,95,'↑ Ankara\n→ Levent\n→ Sarıyer',w=220,h=135,f=21,dir=2)) | dict(t='1000 m'),
  T('Aynı levha bir kez daha. **20 saniye.** Hâlâ sol şeritteysen iki şerit birden atlama; bu çıkış senin değil artık.',m=YOL,a=lev(320,90,'↑ Ankara\n→ Levent\n→ Sarıyer',w=250,h=150,f=23,dir=2)) | dict(t='500 m'),
  T('Yolun üstünde. Tabelanın altındaki şerit **o tabelanındır**: aşağı oklu olanın altında kalan düz gider, yan oklu olanın altındaki ayrılır.',m=YOL,a=lev(150,80,f'{K2}\nAnkara',w=250,h=130,no='O-2',ok1='asagi',cift=1,f=19),b=lev(375,80,'Levent\nSarıyer','beyaz',w=170,h=130,ok1='sag',f=19)) | dict(t='Ayrım')),
 tan('Hangi şerit?',
  ('Levent’e gideceksin. **Orta şerittesin**, 1000 metre kaldı.',dict(m=dict(YOL,ser=0),a=lev(320,90,'↑ Ankara\n→ Levent',w=220,h=110,f=22,dir=2)),['Şimdi sağa geçerim','Son anda geçerim','Ortada beklerim'],'Bir şerit için kırk saniye bol. Son 200 metrede geçmek hem tehlikeli, hem çoğu yerde **düz çizgiyle** yasak.',['','Son anda yer bulamazsın, bulursan arkandaki fren yapar.','Ortası düz gider: köprüye.']),
  ('Yolun üstünde iki tabela var. **İstinye’ye** gidiyorsun; ikisinde de İstinye yazmıyor.',dict(m=YOL,a=lev(140,85,f'{K2}\nAnkara',w=240,h=125,no='O-2',ok1='asagi',f=19),b=lev(370,85,'Levent\nSarıyer','beyaz',w=180,h=125,ok1='sag',f=20)),['Levent, Sarıyer','Köprü, Ankara','İkisinin ortası'],'İstinye, Levent ile **Sarıyer arasında**. Aradığın ad yoksa onun yolundaki adı seç.',['','Karşıya geçersin; İstinye Avrupa’da.','Ortada tabela yok, beton var.']),
  ('Çıkış tabelasını gördüğünde **çizgi düz** olmuş, sen hâlâ yan şerittesin.',dict(m=dict(YOL,ser=0),a=lev(365,85,'Beşiktaş','beyaz',w=170,h=95,ok1='sag',f=22)),['Düz devam ederim','Çizgiyi kesip girerim','Durup beklerim'],'Kaçırılan bir çıkışın bedeli on dakika. Düz çizgiyi kesmenin bedeli bilinmez. **Geçti, bitti.**',['','Yandaki araç seni beklemiyor.','Otoyolda durulmaz.'])),
 dict(t='anlat',h='Kenardaki büyük levha',bicim='adim',giris=1,beats=[
  dict(b='Gerçek bir levha. Yeri: Basın Ekspres, yani TEM’den E-5’e **güneye** inen yol. Üç hedef aynı levhada; sırayla oku.',g='tab-basin',z=[0.46,0.5,1.5]),
  dict(b='Kalın çizgi **üstünde gittiğin yol**. Tepesindeki adlar düz gidince varacağın yerler: Atatürk Havalimanı ve Bakırköy.',g='tab-basin',z=[0.46,0.52,1.75],m=[[0.375,0.5,'']],t='Kalın çizgi'),
  dict(b='Çizgiden sağa ayrılan her kol bir çıkış. **En alttaki kol ilk çıkıştır**: Halkalı. Onu geçersen sıradaki kol gelir.',g='tab-basin',z=[0.46,0.52,1.75],m=[[0.41,0.64,'']],t='En alttaki kol'),
  dict(b='İkinci çıkış: Güneşli ve Yenibosna. Adlar **beyaz** kutuda, çünkü ikisi de semt; çıkınca şehir içi yola girersin.',g='tab-basin',z=[0.46,0.52,1.75],m=[[0.42,0.49,'']],t='Üstteki kol'),
  dict(b='Sağ alttaki sayı **ilk çıkışa kalan yol**: 800 metre. Saatte 90 kilometreyle yaklaşık yarım dakika.',g='tab-basin',z=[0.46,0.52,1.75],m=[[0.545,0.71,'']],t='800 m')]),
 dict(t='anlat',h='Ok aşağı bakıyor, ben nereye gidiyorum?',bicim='soru',giris=1,beats=[
  T('Yolun üstündeki tabelalarda oklar kafa karıştırır. Sürmeden önce dört sorunun cevabına bak.',m=YOL),
  dict(T('Hayır. Ok yalnız **altındaki şeridi** gösterir: “Bu şeritte kal, dümdüz git.” Geri dönmek ya da yokuş inmek demek değil.',yeni=1,m=YOL,a=lev(240,80,'Levent\nEdirne',w=230,h=125,no='O-1',ok1='asagi',f=21),o=ok(240,170,240,235)),t='Aşağı ok aşağı mı götürür?'),
  dict(M('Tabeladaki ok haritayı bilmez. Haritada yukarı **kuzeydir**; tabelada aşağı ok ise **şeridindir**. Altunizade’den Levent’e giderken haritada yukarı çıkarsın, ama yol boyunca tabelalar aşağı oklu olur, çünkü hep şeridinde kalırsın.',41.05,29.03,15,yol='e5',goster='k_alt levent',semt=0,)|dict(yeni=1),t='Levent haritada yukarıda. Ok niye aşağı?'),
  dict(T('Yan yatan ok **ayrıl** demek. Bu tabelanın altındaki şerit birazdan ana yoldan kopar. Levent’e çıkış böyle gelir.',yeni=1,m=YOL,a=lev(140,85,'Mecidiyeköy\nEdirne',w=235,h=125,no='O-1',ok1='asagi',f=19),b=lev(370,85,'Levent\nSarıyer','beyaz',w=180,h=125,ok1='sag',f=20)),t='Ok yana yatıksa?'),
  dict(T('O zaman iki tabela da ayrılmadan ilerleyen şeritleri gösterir. Hedefin hangisinde yazıyorsa **onun altındaki şeride** geçersin; yol ileride kendiliğinden ikiye bölünür.',yeni=1,m=YOL,a=lev(130,85,'Kadıköy','mavi',w=200,h=110,no='D-100',ok1='asagi',f=21),b=lev(350,85,'Ankara',w=200,h=110,no='O-4',ok1='asagi',f=21)),t='İki tabelanın oku da aşağı bakıyorsa?')]),
 sur('Levent','levent','alt_w','İlk sürüş, acelesi yok. **Altunizade’desin**, Anadolu yakasında; Levent karşıda, kuzeyde. Doğru tabelaya **dokun**; takılırsan sağ üstteki **haritaya** bas.','Köprüyü geçtin, düz gittin, Levent çıkışından ayrıldın. İlk tabelada Levent yazmıyordu; orada yalnız **yönü** izledin.'),
 S('90 km/s hızla giderken 500 metre levhasını gördün. Kabaca kaç saniyen var?',['20 saniye','5 saniye','60 saniye'],'90 km/s saniyede 25 metre demek. 500 bölü 25: **20 saniye**. 1000 metre levhası bunun iki katını verir; ona güven.'),tag='Yap')

# ═════════ 2. Yola çık
omurga=D('omurga','Kavşakları sıraya diz',8,
 dict(t='isyol',h='E-5, batıdan doğuya',b='Navigasyonsuz sürücü bütün yolları bilmez. İki ana yolun **kavşaklarını sırayla** bilir. İlki E-5.',arac='araba',km=9,ileri='Sonraki kavşak',yolk='e5',
  yol=cizgi((40.9890,28.7900),(40.9800,29.0980)),
  dur=[dict(yer='k_cob',tb='cob_e',ner='Eski Atatürk Havalimanı’nın hemen kuzeyi. Bir yanında **Yenibosna**, öte yanında **Yeşilköy**; Bakırköy 4 kilometre güneydoğuda.',b='Burada iki büyük yol kesişir: üstünde gittiğin E-5 ve kuzeye, TEM’e çıkan **Basın Ekspres** (tabelada O-7). Düz gidersen Ankara yönü, yani şehrin içi.',sag='Yeşilköy, eski havalimanı'),
   dict(yer='k_top',tb='top_e',ner='Eski şehrin surlarının dibi. Batısı **Zeytinburnu**, doğusu **Fatih**. Topkapı **Sarayı** burada değil; o 5 kilometre ötede, denizin kıyısında.',b='**Aksaray** yazan çıkış seni surdan içeri sokar. Yolun numarası buradan sonra D-100 değil **O-1** olur.',sag='Aksaray, Avrasya Tüneli'),
   dict(yer='k_hal',tb='hal_e',ner='Haliç’te dört köprü var; E-5’inki **en içerideki**. Galata Köprüsü değil: o 4 kilometre ötede, Eminönü’nde. Bunun güney ucu **Ayvansaray**, kuzey ucu Halıcıoğlu.',b='Kısa bir köprü. Yeni gelenler “Boğaz’ı geçtim” sanır. Değil: burası **Haliç**, hâlâ Avrupa’dasın.',sag='Eyüpsultan, Eminönü'),
   dict(yer='k_okm',tb='okm_e',ner='Haliç ile Mecidiyeköy’ün ortası; **Şişli ve Kâğıthane** sınırı.',b='Sağa ayrılan **O-2** yolu kuzeye, TEM üstündeki Hasdal kavşağına çıkar. İstanbul Havalimanı’na giden buradan sapar.'),
   dict(yer='k_zin',tb='zin_e',ner='**Mecidiyeköy ile Levent’in arası**. Kuzeye giden cadde Büyükdere, güneye inen Barbaros Bulvarı.',b='**Köprüden önce son çıkış.** Karşıya geçmeyeceksen burada mutlaka çık.',sag='Beşiktaş'),
   dict(yer='k_alt',tb='alt_e',ner='Anadolu yakası, **Üsküdar’ın üstündeki tepe**. Çamlıca tepesi hemen doğusunda.',b='1. köprüyü geçtin; bu, Anadolu’nun ilk büyük kavşağı. Köprünün kulesi **arkanda** kaldı.',sag='Üsküdar'),
   dict(yer='k_uzu',tb='uzu_s',ner='**Kadıköy’ün 3 kilometre kuzeydoğusu**; Acıbadem ile Fikirtepe’nin arası.',b='Köprüden inen yol, Anadolu’nun E-5’iyle burada birleşir. **Kadıköy, Akasya ve tünel** çıkışları arka arkaya gelir; sağda kal.',sag='Akasya AVM, Kadıköy'),
   dict(yer='k_koz',tb='koz_e',ner='**Bostancı’nın 3 kilometre kuzeyi**, Ataşehir’in güney ucu.',b='Kuzeye dönersen Ataşehir ve TEM. Düz gidersen Bostancı, Kartal, Pendik.')]),
 dict(t='isyol',h='TEM, batıdan doğuya',b='İkinci omurga: O-2. Daha az kavşak, daha hızlı yol, **daha pahalı yanlış**: çıkışların arası uzun.',arac='araba',km=11,ileri='Sonraki kavşak',yolk='tem',
  yol=cizgi((41.0610,28.7900),(40.9975,29.1250)),
  dur=[dict(yer='k_mah',tb='mah_n',tbt='Basın Ekspres’ten gelirken göreceğin tabela',ner='Çobançeşme’nin 8 kilometre kuzeyi. Güneyinde **Güneşli ve Bağcılar**, kuzeyinde **İkitelli ve Başakşehir**.',b='TEM ile Basın Ekspres burada kesişir. **Dört yön** var: Edirne, Ankara, havalimanı ve Bakırköy. Tabelayı iki kez oku.'),
   dict(yer='k_has',tb='has_e',ner='**Kâğıthane ile Kemerburgaz’ın arası**; binaların bitip ormanın başladığı yer.',b='İstanbul Havalimanı yolu D-020 burada bağlanır. Okmeydanı kestirmesi de buradan **E-5’e** iner.'),
   dict(yer='k_sey',tb='sey_e',ner='**Levent’in 3 kilometre kuzeybatısı**. Galatasaray’ın stadı yolun kenarında.',b='**2. köprüden önce son çıkış.** Levent’e, Maslak’a, Beşiktaş’a gidecek olan burada iner.'),
   dict(yer='k_kav',tb='kav_e',ner='Anadolu yakası, 2. köprünün hemen ucu; **Beykoz ilçesinin** güneyi.',b='Köprüden sonraki ilk çıkış: Beykoz ve sahil. Köprüyü yanlışlıkla geçen de buradan döner.'),
   dict(yer='k_umr',tb='umr_e',ner='Üsküdar’ın 9 kilometre doğusu; **Çamlıca’nın arka tarafı**.',b='Üsküdar, Çamlıca ve Karadeniz kıyısındaki **Şile’nin** yolu burada ayrılır.'),
   dict(yer='k_ana',tb='ana_e',ner='**Ataşehir’in doğu kenarı**; Kozyatağı 3 kilometre güneybatıda.',b='Yol ikiye ayrılır. Düz: Ankara ve **Sabiha Gökçen**. Sağ: Ataşehir, Kozyatağı, **Kadıköy**.')]),
 gez('İki omurgayı bağlayanlar','E-5 ile TEM yan yana gider. Birinden ötekine yalnız **birkaç yerden** geçilir. Dört bağlantıyı bul.',41.04,28.97,40,'k_cob k_mah k_okm k_has k_zin k_sey k_koz k_ana',
  [('E-5’te Bakırköy’desin, TEM’e çıkman gerek. **En yakın** bağlantının E-5’teki kavşağı?','k_cob','Çobançeşme’den Basın Ekspres’e, Mahmutbey’de TEM’e.','Batıdaki ilk kavşak.'),
   ('E-5’te Haliç’i geçtin. TEM’e ve havalimanına çıkan **kestirme** nerede ayrılır?','k_okm','Okmeydanı’ndan Hasdal’a.','Haliç Köprüsü’nden hemen sonra.'),
   ('Anadolu yakasında E-5’tesin, **TEM’den Ankara’ya** çıkacaksın.','k_koz','Kozyatağı’ndan kuzeye, Ataşehir ayrımına.','E-5’in doğudaki kavşağı.')],yol='e5 tem basin'),
 dict(t='order',q='Bakırköy’den Kadıköy’e E-5’ten gidiyorsun. Kavşakları geçiş sırasına diz.',items=['Topkapı','Haliç Köprüsü','Okmeydanı','Zincirlikuyu','Altunizade','Uzunçayır'],ex='Bu altı ad şehrin belkemiği. Sırayı bilince “geçtim mi, geçmedim mi?” sorusu biter.'),
 koy('Kavşağı yerine koy',41.03,28.98,34,2.2,dict(yer='k_top',ex='Surların dibi, E-5.'),dict(yer='k_zin',ex='1. köprünün Avrupa ayağına yakın.'),dict(yer='k_uzu',b='**Uzunçayır** nerede?',ex='Kadıköy’ün kuzeydoğusu, E-5’in kıvrımı.'),dict(yer='k_mah',ex='Batıda, TEM üstünde.'),dict(yer='k_kav',ex='2. köprünün Anadolu ayağı.'),yol='e5 tem basin'),tag='İzle')

kagit=D('kagit','Beş satırlık yol kâğıdı',7,
 B('oku','Navigasyondan önce herkes böyle giderdi',
  dict(t='Bir kâğıt, beş satır',b='Kargocular, taksiciler, uzun yola gidenler çıkmadan haritaya bakar, küçük bir kâğıda **beş satır** yazardı. Sokak sokak değil: hangi yol, hangi yön, hangi çıkış. Kâğıt torpidoda dururdu, sürerken bakılmazdı; yazarken zaten akılda kalırdı.'),
  dict(t='1. Yön',b='Önce kaba soru: hedef doğuda mı, batıda mı, karşıda mı? Bu satır tek kelimedir: **Ankara** ya da **Edirne**.',a=dict(a=lev(240,140,'Ankara',w=260,h=110,ok1='asagi',f=30))),
  dict(t='2. Yol ve köprü',b='E-5 mi, TEM mi? Karşıya geçiyorsan **hangi köprü**? Kuralı basit: hedef denize yakınsa E-5, içerideyse TEM. Anadolu’da Kadıköy E-5’ten, Ataşehir TEM’den kolaydır.'),
  dict(t='3. Çıkıştan bir önceki ad',b='En işe yarayan satır budur, çoğu kişi yazmaz. Çıkışın adını herkes yazar; ama onu gördüğünde geç kalmış olabilirsin. **Bir önceki kavşağın adı** sana “hazırlan, sağa geç” der.'),
  dict(t='4. Çıkış',b='Tabelada yazdığı gibi yaz: “birinci köprü” değil **15 Temmuz**, “Akmerkez” değil **Levent, Etiler**. Tabelada olmayan bir ad kâğıtta işe yaramaz.'),
  dict(t='5. Geçtin işareti',b='Son satır güvenlik ağıdır: **bunu görürsen geçtin**. Levent’e gidiyorsan: “Köprü görürsem geçtim.” Bu satır yüzünden insan yirmi dakika yanlış yöne gitmez.')),
 dict(t='order',q='Mecidiyeköy’den Akasya’ya (Acıbadem) yol kâğıdı. Satırları sırala.',items=['Yön: Ankara, yol: E-5','1. köprüden geç','Altunizade’yi geç, sağa yanaş','Çıkış: Akasya AVM, Acıbadem','Göztepe görürsem geçtim'],ex='Yön, geçiş, **bir önceki ad**, çıkış, geçtin işareti.'),
 kk('evden çıkan sürücü','Hangi satırı yazarsın?',
  dict(z='Levent’e, Kadıköy’den',b='Son satır: **geçtin işareti**. 1. köprüden Avrupa’ya geçip Levent çıkışını arayacaksın. Hangisini görürsen geçmiş olursun?',a=dict(M('',41.055,29.0,11,yol='e5',goster='levent mecidiyekoy besiktas')['a']),o=[['Mecidiyeköy’ü görürsem','Doğru işaret: Mecidiyeköy Levent çıkışından **sonra** gelir. Görürsen ilk çıkıştan dönersin.'],['Beşiktaş’ı görürsem','Beşiktaş çıkışı Levent’ten **önce**. Onu görünce geçmiş değil, yaklaşmış olursun. İşaretin Mecidiyeköy olmalıydı.']]),
  dict(z='Ataşehir’e, Levent’ten',b='İki yol var: E-5 ve 1. köprü, ya da TEM ve 2. köprü. Ataşehir **içeride**, denize uzak.',a=dict(M('',41.04,29.07,22,yol='e5 tem',goster='levent atasehir')['a']),o=[['TEM, 2. köprü','Tabelalar az, yol düz: Kavacık, Ümraniye, Ataşehir. Üç adla vardın.'],['E-5, 1. köprü','Olur; ama Uzunçayır ve Kozyatağı’nda iki kez yol değiştirirsin. Daha çok tabela, daha çok hata payı.']]),
  dict(z='Tabelada olmayan ad',b='Arkadaşın “Zorlu’nun orada buluşalım” dedi. E-5’tesin, tabelada **Zorlu yazmıyor**.',a=dict(a=lev(140,110,'Mecidiyeköy\nAksaray\nEdirne',w=230,h=150,no='O-1',ok1='asagi',f=21),b=lev(370,110,'Levent\nSarıyer','beyaz',w=190,h=150,ok1='sag',f=22)),o=[['Kâğıda “Zincirlikuyu, Levent” yazarım','Zorlu o kavşağın kenarında. Mekânı değil, **kavşağı** yazarsın; bina zaten görünür.'],['Kâğıda “Zorlu” yazarım','İki tabela geçtin, ikisinde de yok; köprüye çıkmak üzereydin. Mekân adını en yakın **kavşak adına** çevir.']]),ex='Kâğıdın sırrı: mekânı değil, **tabelada yazanı** yazmak.'),
 S('Kâğıda “Beylerbeyi’nden sonra Altunizade, sonra Uzunçayır” yazdın. Altunizade’yi gördün. Bu ne işe yaradı?',['Doğru yolda olduğunu anladın','Burada çıkman gerektiğini anladın','Ters yönde olduğunu anladın'],'Ara adlar **onaydır**. Beklediğin ad sırayla geliyorsa rahat sürersin. İki ad üst üste gelmezse bir şey yanlıştır; ilk çıkışta dur, bak.'),tag='Yap')

surus1=D('surus1','İki yolculuk',9,
 A('Yola çıkmadan harita',
  M('Birinci yolculuk: **Bakırköy’den Levent’e**. İkisi de Avrupa’da ama Levent doğuda. Yön Ankara, yol E-5. Köprüye **çıkmadan** önceki son kavşakta ineceksin.',41.035,28.95,24,yol='e5',goster='bakirkoy levent',yaz='Zincirlikuyu@29.0,41.075'),
  M('Üstünden geçeceğin adlar sırayla: Topkapı, Haliç Köprüsü, Okmeydanı, Mecidiyeköy. **Mecidiyeköy** “hazırlan” satırın. Köprüye çıkarsan geçtin.',41.045,28.96,18,yol='e5',goster='k_top k_hal k_okm mecidiyekoy levent')),
 sur('Levent','levent','inc_e','**Bakırköy, İncirli.** E-5’e çıktın. Hedefin adı uzun süre yazmayacak; kâğıdına güven.','Levent yazısını ancak son tabelada gördün. Ondan önce seni **Mecidiyeköy, köprü ve Ankara** adları taşıdı. Bu dilin sırrı bu: ara adları izlemek.',not_=['**Ankara** yönü, E-5','Haliç’i geç, köprü yazan şerit','Mecidiyeköy’de sağa yanaş','Çıkış: **Levent, Etiler**','Köprüye çıkarsam geçtim']),
 A('İkincisi karşıya',
  M('**Levent’ten Akasya’ya.** Akasya Acıbadem’de, E-5’in Anadolu’daki kıvrımında. 1. köprü, Altunizade, sonra Uzunçayır çıkışları.',41.04,29.04,17,yol='e5',goster='levent akasya k_alt k_uzu'),
  M('Tuzak Çamlıca’da: yol ikiye ayrılır. **O-4** seni Ankara otoyoluna atar. Akasya için **Kadıköy, D-100** yazan kol.',41.005,29.065,8,yol='e5',goster='akasya k_uzu atasehir')),
 sur('Akasya AVM','akasya','zin_s','**Zincirlikuyu.** Levent’ten aşağı indin. Önce köprüye çıkacaksın.','Çamlıca’da “Ankara” yazan kol artık yanlıştı: hedefe **yaklaşınca** pusula adını bırakır, semt adlarına bakarsın.',not_=['**1. köprü** (15 Temmuz)','Altunizade’yi geç','Çamlıca’da **Kadıköy, D-100** kolu','Çıkış: **Akasya, Acıbadem**','Göztepe görürsem geçtim']),tag='Yap')

kacir=D('kacir','Çıkışı kaçırdın',8,
 B('kartlar','Dört kural',
  dict(t='Geri gitme',i='asla',b='Otoyolda geri vites, U dönüşü, emniyet şeridinden ters gitmek **yok**. Kaçırılan çıkışın bedeli on dakikadır. Bunu yola çıkmadan kabul et; panik böyle biter.',a=dict(m=YOL,a=lev(330,95,'Levent','beyaz',w=180,h=90,ok1='sag',f=24,t=''),x=dict(k='carpi',x=330,y=205) if False else yazi(330,200,'geçti, bitti',20,'#fff'))),
  dict(t='İlk çıkıştan çık',i='adı ne olursa olsun',b='Adını bilmediğin bir semt de olsa ilk çıkıştan in. Düz gitmek seni her dakika **bir buçuk kilometre** daha uzaklaştırır. Hele önünde köprü varsa.',a=dict(m=YOL,a=lev(250,95,'Gayrettepe\nBeşiktaş','beyaz',w=230,h=120,ok1='sag',f=23))),
  dict(t='Çevreyolu ara',i='beyaz tabelada',b='Mahalledesin. Semt adlarına bakma; **“Çevreyolu”** yazan oku izle. Her kavşakta bir tane vardır. Seni geldiğin yola geri çıkarır.',a=dict(a=lev(240,135,'Çevreyolu','beyaz',w=280,h=110,ok1='sag',f=28))),
  dict(t='Ters yönün adını seç',i='Ankara ↔ Edirne',b='Çevreyoluna çıkarken iki tabela görürsün. Ankara yönünde giderken kaçırdıysan dönüş **Edirne**. Edirne’ye giderken kaçırdıysan dönüş **Ankara**.',a=dict(a=lev(130,135,'Çevreyolu\nAnkara','beyaz',w=210,h=130,ok1='sag',f=22),b=lev(350,135,'Çevreyolu\nEdirne','beyaz',w=210,h=130,ok1='sol',f=22))),b='Herkes çıkış kaçırır. Fark, sonraki iki dakikada.'),
 sur('Beşiktaş','besiktas','~hal_e~1','Ankara yönünde, Beşiktaş’a gidiyordun. Şerit seni Eyüpsultan’a indirdi; şu an **ara yoldasın**. Önce ana yola çık.','Beşiktaş hâlâ aynı yönde, doğudaydı. Bu yüzden “ters yön” değil, **aynı yön**: Ankara. Yanlış çıkmak yön değiştirmez.'),
 sur('Levent','levent','bey_e','Levent’i kaçırdın, köprüye çıktın: şimdi **Anadolu yakasındasın**, Ankara yönünde. Levent arkanda. İlk çıkış hangisi?','Beylerbeyi’nden çık, **Çevreyolu, Edirne**, köprü, Levent. Düz gitseydin Altunizade’ye kadar iki kilometre daha uzaklaşırdın.'),
 kk('sürücü','Kaybolduğunu ne zaman anlarsın?',
  dict(z='Kâğıtta “Okmeydanı” var',b='Bakırköy’den doğuya gidiyorsun. Beklediğin ad Okmeydanı. Ama üst üste **Avcılar, Küçükçekmece** tabelaları gördün.',a=dict(a=lev(240,115,'Küçükçekmece\nAvcılar\nTekirdağ','mavi',w=280,h=160,no='D-100',ok1='asagi',f=24)),o=[['İki yanlış ad: ters yöndeyim','İlk çıkıştan indin, **Çevreyolu, Ankara** dedin. Kaybın on dakika.'],['Belki ileride gelir, sürerim','Yirmi dakika sonra Beylikdüzü’ndeydin. **İki** yanlış ad üst üste geldiyse üçüncüyü bekleme.']]),
  dict(z='Sakin bir yer',b='Yönü kestiremiyorsun, kafan karıştı. Otoyoldasın.',a=dict(m=YOL),o=[['İlk benzincide dururum','Benzinci, otopark, dinlenme alanı: **durup düşünülecek** yerler. Kasadaki kişi yolu da bilir.'],['Emniyet şeridine çekerim','Yanından geçen kamyonla araba sallandı. O şerit düşünmek için değil. Bir kilometre sonra benzinciye girdin.']]),ex='Kaybolmak bir an değil, bir **süredir**. Kısa kesen kazanır.'),
 S('Edirne yönünde giderken Beşiktaş çıkışını kaçırdın, Mecidiyeköy’de çıktın. Beyaz tabelada iki seçenek var.',['Çevreyolu, Ankara','Çevreyolu, Edirne','2. Çevreyolu, Sarıyer'],'Geldiğin yön Edirne’ydi, dönüş **Ankara**. Zincirlikuyu’da Beşiktaş çıkışı sağında olacak.'),tag='Yap')

surus2=D('surus2','Uzun yolculuklar',10,
 A('Hız gerçek olunca',
  T('Bu derste tabela **durmaz**. On bir saniyede üstüne gelir, geçer. Bir şey seçmezsen düz gidersin, gerçekte de öyle olur.',m=YOL,a=lev(240,80,f'{K1}\nEdirne',w=260,h=120,no='O-1',ok1='asagi',f=21)),
  T('Hızlı okumanın sırası: **renk, ok, son satır**, sonra kendi adın. Yazıyı baştan sona okumaya çalışma. Aradığın üç dört kelime kâğıdında; gözün yalnız onları tarasın.',a=dict(hl=2,t='')),
  T('Gece fark: uzaktaki tabela **parlar**, kenardaki semt karanlıktır. Tabela far ışığını geri yansıtan kaplamayla yapılır. Kirli cam ve farla bu kaybolur; yola çıkmadan sil.',m=dict(gece=1),a=dict(hl=0))),
 sur('İstinyePark','istinyepark','sog','**Kadıköy, Söğütlüçeşme.** Karşıya, sonra kuzeye. Önce okuyarak git; tabela seni bekler.','Köprüden sonra “Edirne”yi, Levent’te “Sarıyer”i izledin. İstinyePark ancak **Maslak’ta** yazdı.',not_=['**1. köprü, Edirne** yönü','Beşiktaş çıkışını geç','Çıkış: **Levent, Sarıyer**','Köprüye değil, **Maslak**','Son: İstinye']),
 sur('Beşiktaş','besiktas','iha','**İstanbul Havalimanı** çıkışı. Misafirini aldın. Tabela bekler, ama üç yön var ve üçü de makul görünüyor.','Üç otoyol içinden **mavi** D-020’yi seçtin: Hasdal, TEM, Levent, Beşiktaş. Yeşil yollar seni şehrin çevresinden dolaştırırdı.',not_=['Mavi yol: **Kemerburgaz, Hasdal**','TEM: **Ankara, Sarıyer** yönü','Çıkış: **Levent, Beşiktaş**','Büyükdere’den aşağı']),
 sur('Mall of İstanbul','mall','ana_n','**Ataşehir.** Gerçek hız: tabela yaklaşır ve geçer. Yedi ayrım, hepsi TEM üstünde.','Uzun yolun kısa özeti: **O-2, Edirne**, sonunda İkitelli. Aradaki bütün çıkışlar yalnız onaydı.',hiz=1,not_=['TEM, **2. köprü, Edirne**','Levent ve Hasdal’ı geç','Mahmutbey’de: **İkitelli, Mall**']),
 sur('Sabiha Gökçen','sabiha','bes_n','**Beşiktaş, gece 04.30.** Uçak 07.00’de. Gerçek hız, karanlık yol.','Akasya’ya giderken yanlış olan **Ankara, O-4** kolu bu kez doğruydu. Aynı tabela, başka hedef. TEM ve 2. köprüden gidenler de aynı yere çıkar.',hiz=1,gece=1,not_=['**1. köprü, Ankara**','Altunizade’yi geç','Çamlıca’da **O-4, Sabiha Gökçen**']),tag='Yap')

# ═════════ 3. Tabela bitince
ufuk=D('ufuk','Tabelasız yön bulmak',7,
 B('kartlar','Şehrin kendi pusulası',
  dict(t='Su hep aşağıda',i='yokuş aşağı',b='İstanbul tepelerden denize iner. Kaybolduğunda **yokuş aşağı** yürü ya da sür: Haliç’e, Boğaz’a ya da Marmara’ya çıkarsın. Kıyıda da hep bir sahil yolu ve durak vardır.',g='ist-cengelkoy'),
  dict(t='Suyun yanı',i='sağda mı, solda mı?',b='Boğaz kıyısında **kuzeye** giderken su sağındaysa Avrupa’dasın, solundaysa Anadolu’da. Su hangi yanda, yüzün nereye dönük: ikisini bilen, üçüncüyü bulur.',a=M('',41.08,29.05,12)['a']),
  dict(t='Köprü kuleleri',i='1. köprü',b='Uzaktan iki kırmızı ya da gri kule görürsün. Aralarında gökdelen kümesi varsa **Levent** tarafına bakıyorsun; o da Avrupa’dır.',g='ist-x-kopru1'),
  dict(t='Çamlıca Kulesi',i='Anadolu’nun iğnesi',b='İki yakadan da görünen ince, uzun kule. **Nerede görürsen orası Anadolu.** Avrupa’daysan karşıda, doğudadır.',g='ist-camlica'),
  dict(t='Levent kuleleri',i='Avrupa’nın kuzeyi',b='Dizili gökdelenler. Eski şehirden ya da Kadıköy’den bakınca **kuzeyi** gösterir.',g='ist-levent'),
  dict(t='Galata Kulesi',i='Beyoğlu',b='Haliç’in kuzey kıyısındaki yuvarlak taş kule. Eski şehirden bakıyorsan **karşı kıyı** Beyoğlu. Kuleyi arkana alırsan eski şehre yürürsün.',g='ist-galatakulesi'),
  dict(t='Güneş',i='kabaca',b='Sabah doğuda, **Anadolu** tarafında. Öğlen güneyde, **Marmara** tarafında. Akşam batıda, eski şehrin ve Bakırköy’ün arkasında. Bulutluysa öteki işaretlere dön.',a=dict(M('',41.02,28.99,30,yaz='sabah@29.2,41.03|öğle@29.0,40.93|akşam@28.78,41.02')['a'])),b='Telefon yok, tabela yok. Başını kaldır. Yedi işaret, her biri bir yön söyler.'),
 tan('Neredesin?',
  ('Sahilde **kuzeye** yürüyorsun. Su **solunda**, karşı kıyıda gökdelenler var.',dict(M('',41.075,29.05,9)['a']),['Anadolu yakasında','Avrupa yakasında','Haliç’te'],'Kuzeye giderken su soldaysa kıyın **doğu** kıyısıdır: Anadolu. Karşıdaki gökdelenler Levent.',['','Avrupa’da kuzeye giderken su sağında olurdu.','Haliç’in karşısında gökdelen görünmez.']),
  ('Yokuş yukarı bir mahalledesin. İnce uzun **Çamlıca Kulesi** denizin öte yanında. Güneş, tam onun arkasından doğuyor.',dict(M('',41.03,29.02,13)['a']),['Avrupa’dayım, doğuya bakıyorum','Anadolu’dayım, batıya bakıyorum','Avrupa’dayım, güneye bakıyorum'],'Kule Anadolu’da ve denizin ötesinde: sen **Avrupa’dasın**. Güneş doğudan doğar; yüzün doğuya dönük.',['','Anadolu’da olsan kule denizin ötesinde olmazdı.','Güneyde sabah güneşi olmaz.']),
  ('Eminönü’nü arıyorsun, ara sokaklarda kayboldun. Önünde yokuş **aşağı**, arkanda yokuş **yukarı** bir sokak var.',dict(M('',41.0145,28.968,3)['a']),['Aşağı inerim','Yukarı çıkarım','Aynı sokakta dönerim'],'Eminönü kıyıda. Yarımadada aşağısı **su** demek; kuzeye inersen Haliç, güneye inersen Marmara. Kıyıya varınca köprüyü ararsın.',['','Yukarıda Beyazıt ve Süleymaniye var.','Dönmek yer kazandırmaz.'])),
 A('Dur, üç şeye bak',
  T('Kaybolduğunu hissettin. Önce **dur**; yürüyerek ya da sürerek “çözmeye” çalışma. Kaybolanların çoğu, kaybolduktan sonraki on dakikada uzaklaşır.',z=ZEMIN,k=kisi(240,t='sen',yuz='dusun')),
  T('Bir: **eğim**. Aşağısı hangi yanda? İki: **uzaktaki yüksek şey**. Kule, köprü, gökdelen? Üç: **en son bildiğin yer**. Oradan kaç dakika uzaktasın?',k=dict(x=90),a=dict(k='kutu',x=310,y=70,w=230,h=42,c='#d9e8f6'),ay=yazi(310,76,'1. aşağısı neresi?',17),b=dict(k='kutu',x=310,y=125,w=230,h=42,c='#e4f1dc'),by=yazi(310,131,'2. uzakta ne yükseliyor?',17),c=dict(k='kutu',x=310,y=180,w=230,h=42,c='#fbe9c8'),cy=yazi(310,186,'3. en son nereyi bildim?',17)),
  T('Üçü birbirini tutuyorsa yönün var. Tutmuyorsa **bildiğin yere geri dön**. Geri dönmek yenilgi değil; bilinmeyen bir noktadan plan yapılmaz.',a=None,ay=None,b=None,by=None,c=None,cy=None,k=dict(x=240,yuz='mutlu'))),
 S('Karaköy’den yukarı yürüdün, sokaklar karıştı. Taksim’i arıyorsun. Tabela yok, telefon yok. İlk işaretin?',['Yokuş yukarı gitmek','Denize inmek','Kuleyi arkana alıp aşağı inmek'],'Taksim tepede. Karaköy’den ona giden **her yol yukarı** çıkar. Galata Kulesi’ne varınca yarı yoldasın; İstiklal’in ucu hemen üstünde.'),tag='Öğren')

sokak=D('sokak','Sokak levhası ve kapı numarası',8,
 A('Son yüz metre',
  dict(b='Büyük yolu bitirdin, mahalledesin. Artık başını yola değil, **duvara** çevirirsin. İstanbul’da sokak levhası kırmızıdır; köşedeki ilk ve son binada ya da bir direkte durur.',g='tab-sokak1'),
  T('Bir levhada **dört bilgi** var. En büyük yazı sokağın adı. Altında **1→29**: sokaktaki en küçük ve en büyük kapı numarası. Sen **23** arıyorsan doğru sokaktasın; 41 arıyorsan değil.',yeni=1,a=dict(k='tbsok',x=240,y=130,ad='Ahmet Refik',ar='1→29',mah='Göztepe Mahallesi',ilce='KADIKÖY',w=330),o=ok(420,50,385,100,c='#1d1d22')),
  T('Beyaz şeritte **mahalle**, renkli şeritte **ilçe** yazar. Aynı adlı sokak birkaç mahallede olabilir: adresindeki mahalle bu değilse yanlış yerdesin. İlçe şeridinin rengi **ilçeden ilçeye değişir**.',o=ok(60,235,110,168,c='#1d1d22')),
  dict(b='Bu Beyoğlu’ndan: alt şerit **mor**. Kadıköy’ünki turkuazdı. Yürürken şeridin rengi değiştiyse ilçe sınırını geçtin demektir.',g='tab-sokak3',yeni=1),
  dict(b='İlk sokağın **öbür ucundaki** levha: ok bu kez ters, 1←29. Ok, sokağın sana göre hangi yana uzandığını gösteriyor gibi. Resmî bir açıklamasını bulamadık; ipucu say, **ilk iki kapıya** bakıp doğrula.',g='tab-sokak2',yeni=1),
  T('Kapı numaralarının kuralı: sokağın **başından** içeri bakınca solda **tek**, sağda **çift**. 1, 3, 5 solda; 2, 4, 6 sağda.',yeni=1,y=dict(k='kutu',x=240,y=145,w=70,h=290,c='#9a9ea6'),a1=dict(k='tbkapi',x=140,y=225,no=1),a2=dict(k='tbkapi',x=140,y=150,no=3),a3=dict(k='tbkapi',x=140,y=75,no=5),b1=dict(k='tbkapi',x=340,y=225,no=2),b2=dict(k='tbkapi',x=340,y=150,no=4),b3=dict(k='tbkapi',x=340,y=75,no=6),t1=yazi(60,150,'tek',19),t2=yazi(420,150,'çift',19)),
  T('Baş neresi? Bir ucu **caddede** olan sokağın başı, caddeye bağlandığı uçtur. Caddeden sapınca numaralar küçükten başlar. Harfli numara, **12A** gibi, o binanın dükkânıdır.',c=dict(k='kutu',x=240,y=268,w=480,h=44,c='#7c818a'),cy=yazi(240,274,'CADDE',17,'#fff'),o=ok(240,240,240,60,c='#c8372d'))),
 dict(t='tbsokak',h='Kapıyı bul',tur=[
  dict(b='Ihlamur Caddesi’ndesin, yanındaki numaraları görüyorsun. Aradığın kapı **aynı caddede**. Hangi yöne yürüyeceğine numaralara bakıp karar ver.',cad=dict(ad='Ihlamur Cd.',n=22),sok=[dict(ad='Çınar Sk.',p=12,yan='sol',n=8)],bas=dict(yol='cad',p=9,yon=1),hedef=dict(yol='cad',no=11),ex='Yirmi numaradan **on bire** geldin: numaralar küçülene kadar yürüdün. Arkanı dönünce tekler sağına geçti; bina yerinde duruyor, dönen sensin.'),
  dict(b='Bu kez kapı bir **ara sokakta**. Köşe levhalarını oku, sap, sonra tek ve çift yanına bak.',cad=dict(ad='Ihlamur Cd.',n=22),sok=[dict(ad='Çınar Sk.',p=5,yan='sol',n=10),dict(ad='Bademli Sk.',p=12,yan='sag',n=14)],bas=dict(yol='cad',p=7,yon=1),hedef=dict(yol=1,no=18),ex='Caddeden sapınca numaralar 1 ve 2’den başladı; **18** çift, yani sağında.'),
  dict(b='Taksi seni sokağın **öbür ucunda** bıraktı. Yanındaki numaralar büyük ve tekler sağında. Kapıyı bul.',cad=dict(ad='Ihlamur Cd.',n=22),sok=[dict(ad='Bademli Sk.',p=12,yan='sag',n=16)],bas=dict(yol=0,p=14,yon=-1),hedef=dict(yol=0,no=7),ex='Sondan girince her şey tersti: sayılar küçüldü, tekler **sağdaydı**. Kural değişmedi, sen ters yönden baktın.')]),
 tan('Levha ne diyor?',
  ('Adres: **Bademli Sokak No 23, Osmanağa**. Önündeki levha şöyle.',dict(a=dict(k='tbsok',x=240,y=130,ad='Bademli',ar='1→45',mah='Caferağa Mahallesi',ilce='KADIKÖY',w=330)),['Mahalle tutmuyor, burası değil','Sokak doğru, devam ederim','Levha eskidir, önemsemem'],'Ad aynı, mahalle farklı. Aynı adı taşıyan **ikinci** bir sokak arıyorsun.',['','23 numarayı bulsan bile başka kapıyı çalarsın.','Mahalle adı levhanın en işe yarayan satırı.']),
  ('Sokağa girdin. Yanındaki kapılar sırayla **48, 46, 44**. Aradığın kapı No 5.',dict(a=dict(k='tbkapi',x=130,y=120,no=48),b=dict(k='tbkapi',x=240,y=120,no=46),c=dict(k='tbkapi',x=350,y=120,no=44),o=ok(110,190,370,190,c='#1d1d22'),y=yazi(240,225,'yürüdüğün yön',17)),['Aynı yöne devam ederim','Yanlış sokaktayım, dönerim','Numaralar bozuk, sorarım'],'Küçülüyorsa sokağın **başına doğru** gidiyorsun. 5 numara öbür uca yakın, bu kez tekler sağında.',['','Sokağın adı doğruysa sorun yok.','Bozuk değil, düzgün sırada azalıyor.'])),
 S('Kapı numarası 32. Sokağa caddeden giriyorsun. Hangi yanda ve yaklaşık kaçıncı bina?',['Sağda, on altıncı','Solda, otuz ikinci','Sağda, otuz ikinci'],'Çift: **sağda**. Bir yanda yalnız çiftler var: 2, 4, 6… 32, yani **on altıncı** bina.'),tag='Yap')

sor=D('sor','Yol sormanın yolu',6,
 soh('Mahallede kayboldun','Bakkal','Kapısının önünde oturuyor',
  (['Buyur?'],('Kolay gelsin. Bademli Sokak’a buradan nasıl giderim?','Bademli… Düz git, camiyi geç, ikinci sola.','Selam, sonra **tek ve belli** bir soru. Bakkal, berber, durak şoförü mahalleyi bilir.',1),('Buralar neresi?','Nasıl neresi, mahalle işte. Nereye gideceksin?','Soru geniş olunca cevap da geniş olur. **Hedefin adını** söyle.',0)),
  (['Düz git, camiyi geç, ikinci sola.'],('Camiyi geçince ikinci sol. Doğru mu?','Hah, tam. Köşede eczane var.','**Tekrar et.** Yanlış anladıysan şimdi düzelir; bir de fazladan işaret aldın: eczane.',1),('Tamam, sağ olun.','(Yüz metre sonra: cami solda mıydı, sağda mı?)','İnsan tarifin yarısını unutur. Yüksek sesle tekrar etmek işe yarar.',0)),
  (['Yürüyerek mi gideceksin?'],('Yürüyerek. Kaç dakika sürer?','Beş dakika. Eczaneyi görmezsen geçtin.','**Dakika** sor, metre değil. “Az ileride” iki yüz metre de olur, iki kilometre de.',1),('Uzak mı?','Yok canım, şuracık.','“Şuracık” ölçü değildir. Kaç dakika diye sor.',0))),
 B('kartlar','Tarifin çevirisi',
  dict(t='“Düz git”',i='yolu izle',b='Yolu bırakma demektir; yol kıvrılıyorsa **sen de kıvrıl**. Harita gibi dümdüz değil.',a=dict(z=ZEMIN,k=kisi(240,c='#a8501e'),a=dict(k='balon',x=240,y=84,t='Düz git, hiç sapma.'))),
  dict(t='“Şuracıkta”',i='belirsiz',b='Mesafe söylemez. Hemen ardından sor: **“Yürüyerek kaç dakika?”** On dakikadan uzunsa bir kez de yolda sor.',a=dict(z=ZEMIN,k=kisi(240,c='#a8501e'),a=dict(k='balon',x=240,y=84,t='Şuracıkta canım.'))),
  dict(t='“Işıklardan”',i='trafik ışığı',b='Trafik ışığının olduğu kavşak. “İkinci ışıklar” dendiyse yaya geçidinin ışığını da sayıyor mu, **sor**.',a=dict(z=ZEMIN,k=kisi(240,c='#a8501e'),a=dict(k='balon',x=240,y=84,t='İkinci ışıklardan sağa.'))),
  dict(t='“Üst geçitten”',i='E-5 geçişi',b='E-5’in iki yanı ayrı dünyadır. “Üst geçitten karşıya” yolun **öbür kenarı** demek; Boğaz’ın karşısı değil.',a=dict(z=ZEMIN,k=kisi(240,c='#a8501e'),a=dict(k='balon',x=240,y=84,t='Üst geçitten karşıya geç.'))),
  dict(t='“Eski Tekel’in orası”',i='olmayan bina',b='İstanbullu **kalkmış binalarla** tarif eder. Sor: “Şimdi ne var orada?” Bugünkü adını öğrenmeden yürüme.',a=dict(z=ZEMIN,k=kisi(240,c='#a8501e'),a=dict(k='balon',x=240,y=84,t='Eski Tekel’in oradan dön.'))),b='İyi niyetli tarif bile çeviri ister.'),
 kk('yolunu arayan','İki tarif birbirini tutmuyor',
  dict(z='Birinci kişi',b='Genç biri kendinden emin: “Aşağı in, sahile çık.” Telefonuna bakıyor, buralı olmayabilir.',a=dict(z=ZEMIN,k=kisi(150,t='sen'),b=kisi(330,c='#5a7a5a',t='geçen biri')),o=[['Teşekkür eder, bir kişiye daha sorarım','Yirmi adım ötede taksi durağı vardı. Şoför “yukarı çıkacaksın” dedi.'],['Hemen aşağı yürürüm','On dakika indin. Kıyıda bir simitçi “geldiğin yerdeydi, yukarıda” dedi. Geri tırmandın.']]),
  dict(z='Kime inanmalı?',b='Biri **aşağı**, taksi durağındaki şoför **yukarı** diyor.',a=dict(z=ZEMIN,k=kisi(110,t='sen'),b=kisi(260,c='#5a7a5a',t='genç'),c=kisi(390,c='#a8501e',t='şoför')),o=[['Orada çalışana','Her gün o sokaklarda olan bilir: şoför, bakkal, kapıcı, postacı. Beş dakikada vardın.'],['Daha emin konuşana','Emin olmak bilmek değildir. “Bilmiyorum” demeyi ayıp sayan çok kişi vardır. Bir üçüncüye sordun, şoförü doğruladı.']]),ex='Kural: **iki kişiye sor**, ikisi tutuyorsa yürü. Tutmuyorsa orada çalışan üçüncüye.'),
 S('Biri sana “ikinci ışıklardan sola, caminin arkası, yürüyerek on dakika” dedi. En iyi son cümlen?',['Tarifi kısaca tekrar etmek','Kaç metre olduğunu sormak','Haritada göstermesini istemek'],'Telefonun yok zaten. Tekrar etmek, **ikinizin aynı şeyi anladığını** gösterir.'),tag='Yap')

# ═════════ 4. Arabasız
peron=D('peron','Peronda yön',7,
 A('Trenin adı, son durağıdır',
  T('Metroya indin. Panoda “kuzey” ya da “Levent yönü” yazmaz. Hattın **son durağı** yazar. Son durağı bilmeyen, doğru merdivende ters perona iner.',a=dict(k='tbpano',x=240,y=95,hat='M2',c='#009944',yon='Hacıosman',ok1='sagyan',w=340),b=dict(k='tbpano',x=240,y=185,hat='M2',c='#009944',yon='Yenikapı',ok1='solyan',w=340)),
  M('Taksim’desin, **Levent’e** gideceksin. Hattın iki ucuna bak: Yenikapı ve Hacıosman. Levent, Taksim’den sonra hangi uca doğru? Hacıosman. Panoda onu ararsın.',41.07,28.995,30,hat='M2',goster='taksim levent',yaz='Hacıosman@29.03,41.147|Yenikapı@28.945,40.998'),
  T('Demek ki evden çıkarken üç şey yazarsın: **hat, yön, inilecek durak**. “M2, Hacıosman, Levent.” Aktarma varsa ikinci satır.',yeni=1,a=dict(k='kutu',x=240,y=130,w=330,h=150,c='#fff6cf'),t1=yazi(240,95,'M2 → Hacıosman → Levent',21),t2=yazi(240,130,'aktarma: Yenikapı',17,'#7a5a1c'),t3=yazi(240,165,'Marmaray → Gebze → Üsküdar',21))),
 B('kartlar','İşaretlerin dili',
  dict(t='M',i='metro kapısı',g='tab-metro',b='Yer üstündeki **M** levhası metro girişidir. Yanında hattın numarası ve rengi yazar. Renk her yerde aynıdır: M2 yeşil, M4 pembe.'),
  dict(t='U',i='o da metro',b='Bazı kapılarda **U** yazar: Ulaştırma Bakanlığı’nın yaptığı hatlar, örneğin havalimanı metrosu M11. Aynı kart geçer; başka bir şey sanma.',g=None,a=dict(a=dict(k='kutu',x=240,y=130,w=110,h=110,c='#1b3f8f'),t=yazi(240,150,'U',60,'#fff'))),
  dict(t='Marmaray’ın ekranı',i='son durağa bak',b='Bütün trenler hattın sonuna gitmez. Kimi **Halkalı–Gebze**, kimi yalnız **Ataköy–Pendik** arasında çalışır. Halkalı’ya gidiyorsan “Ataköy” yazan trende kalma; Ataköy’de iner, sonrakini beklersin.',a=dict(a=dict(k='tbpano',x=240,y=95,hat='MR',c='#4a5568',yon='Halkalı',w=300),b=dict(k='tbpano',x=240,y=185,hat='MR',c='#4a5568',yon='Ataköy',w=300))),
  dict(t='Aktarma',i='renk izle',b='Aktarmada tünel tünel yürürsün. Ad okuma, **rengi izle**: gideceğin hattın rengi yerde, duvarda, tavanda sürer.',a=dict(a=dict(k='tbpano',x=240,y=130,hat='M7',c='#ee7fa0',yon='Mahmutbey',alt1='aktarma · 3 dk',ok1='sagyan',w=340))),
  dict(t='Çıkış',i='caddeyi oku',b='Büyük duraklarda altı yedi çıkış vardır; yanlışından çıkarsan **caddenin öbür yanında** kalırsın. Çıkmadan önce panodaki cadde ve bina adlarını oku.',a=dict(a=dict(k='tbpano',x=240,y=95,hat='Ç1',c='#3a6ea5',yon='Büyükdere Cd.',ok1='sagyan',w=340),b=dict(k='tbpano',x=240,y=185,hat='Ç2',c='#3a6ea5',yon='Kanyon',ok1='solyan',w=340))),b='Yer altında harita gerekmez; beş işaret yeter.'),
 tan('Hangi peron?',
  ('**Kadıköy’desin**, Sabiha Gökçen’e gideceksin. M4’ün ilk durağındasın.',dict(M('',40.95,29.16,34,hat='M4',goster='kadikoy sabiha')['a']),['Sabiha Gökçen yönü, tek yön var','Kadıköy yönü','Tavşantepe yönü'],'İlk durakta trenler yalnız **bir yöne** gider. Yanlış perona inmek mümkün değil; en rahat biniş yeri uç duraktır.',['','Zaten oradasın.','Bir ara durak; yön olarak son durak yazar.']),
  ('**Levent’tesin**, Yenikapı’ya ineceksin. İki merdiven var.',dict(a=dict(k='tbpano',x=240,y=90,hat='M2',c='#009944',yon='Hacıosman',ok1='sagyan',w=330),b=dict(k='tbpano',x=240,y=180,hat='M2',c='#009944',yon='Yenikapı',ok1='solyan',w=330)),['Yenikapı','Hacıosman','Fark etmez'],'Yenikapı hattın **güney** ucu; gideceğin durak aynı zamanda yönün adı.',['','Kuzeye, ormana doğru gidersin.','Ters trende Hacıosman’a kadar gider, geri dönersin.']),
  ('**Üsküdar’da** Marmaray’a indin, **Bakırköy’e** gideceksin. Gelen trenin ekranında “Ataköy” yazıyor.',dict(M('',41.0,28.94,24,hat='MR',goster='uskudar bakirkoy',yaz='Ataköy@28.845,40.965')['a']),['Binerim, Bakırköy önce','Binmem, Halkalı beklerim','Karşı perona geçerim'],'Ataköy, Bakırköy’den **bir durak sonra**. Son durak hedefinin ötesindeyse o tren sana uyar.',['','Beklemen gerekmez, bu tren de geçiyor.','Orası Gebze yönü.'])),
 dict(t='isgit',h='Kâğıda yaz, sonra bin',tur=[
  dict(saat='Pazar 13.00',b='Telefonsuzsun. **Kadıköy’den Levent’e.** Hat hat bin; her binişte panodaki **son durağı** düşün.',bas='kadikoy',son='levent',araba=45,ex='Kâğıdın üç satır olurdu. Marmaray’da yön **Halkalı**, M2’de yön **Hacıosman**.'),
  dict(saat='Salı 09.00',b='**Bakırköy’den Taksim’e.**',bas='bakirkoy',son='taksim',araba=55,ex='Marmaray’da yön **Gebze** (doğu), Yenikapı’da M2, yön **Hacıosman** (kuzey).')]),tag='Yap')

otobus=D('otobus','Otobüs, minibüs, vapur',6,
 A('Otobüsün alnı',
  T('Otobüsün önünde iki bilgi yazar: **numara** ve **son durak**. Numara yolu, son durak yönü söyler. Aynı numara iki yöne de çalışır; karşı kaldırımda ters gideni bekleyebilirsin.',z=ZEMIN,a=dict(k='tbotobus',x=240,y=235,no='25E',yon='SARIYER',yz=17)),
  T('Yanında **güzergâh** yazar: geçtiği büyük duraklar. Hedefin son durak değilse burada ara. Bulamadıysan kapı açılınca şoföre tek cümle: “Bebek’ten geçer mi?”',a=dict(x=130),b=dict(k='kutu',x=350,y=140,w=200,h=140,c='#fdfdfb'),y1=yazi(350,95,'Kabataş',17),y2=yazi(350,122,'Beşiktaş',17),y3=yazi(350,149,'Bebek',17,'#c8372d'),y4=yazi(350,176,'Sarıyer',17)),
  T('Durak levhasında geçen numaralar yazar. Dikkat: aynı adlı durak yolun **iki yanında** da vardır. Deniz solunda kalacaksa hangi kaldırım? Önce yönünü düşün, sonra karşıya geç.',yeni=1,m=dict(M('',41.075,29.045,5)['a']['m']))),
 B('kartlar','Üç araç, üç tabela',
  dict(t='Minibüs ve dolmuş',i='camdaki levha',b='Ön camda iki ad yazar: **nereden–nereye**. Aradaki yerler yazmaz. Durağı da yoktur: el kaldırır binersin, “müsait bir yerde” der inersin.',a=dict(z=ZEMIN,a=dict(k='kutu',x=240,y=140,w=300,h=110,c='#f5c51d'),t=yazi(240,150,'KADIKÖY – ÜSKÜDAR',24))),
  dict(t='Vapur iskelesi',i='doğru iskele',b='Büyük kıyılarda her hattın iskelesi ayrıdır. Binanın alnında **gidilen yer** yazar: “Kadıköy İskelesi”, Eminönü’nde durur ve Kadıköy’e gider. İskelenin adı bulunduğun yer değil, **varacağın** yerdir. Tek hatlı küçük iskelelerde ise semtin kendi adı yazar.',a=dict(z=ZEMIN,a=dict(k='tbsok',x=240,y=130,ad='KADIKÖY',tur='İSKELESİ',w=260,t='Eminönü’nde'))),
  dict(t='Metrobüs',i='numara değil, son durak',b='Hepsi aynı yoldan gider; numaralar yalnız **nerede biteceklerini** söyler. Ön camda son durak yazar. Köprüyü geçeceksen Söğütlüçeşme tarafına gideni seç.',g='ist-x-metrobus',a=dict(M('',41.02,28.87,46,hat='MB',goster='beylikduzu mecidiyekoy kadikoy')['a'])),b='Her birinin yazısı başka bir şey söyler.'),
 tan('Bin mi, bekle mi?',
  ('Beşiktaş’ta deniz kıyısındaki duraktasın. **Bebek’e** gideceksin. Gelen otobüste “KABATAŞ” yazıyor.',dict(M('',41.057,29.02,12,goster='besiktas ortakoy',yaz='Bebek@29.033,41.081|Kabataş@28.985,41.033')['a']),['Binmem, ters yön','Binerim, sahil yolu','Şoföre Bebek derim, döner'],'Kabataş güneyde, Bebek kuzeyde. **Karşı kaldırımdaki** durağa geç.',['','Aynı yol, ama öbür uca gidiyor.','Otobüs güzergâhından sapmaz.']),
  ('Eminönü’ndesin. İskele binasında büyük harflerle **“ÜSKÜDAR”** yazıyor. Sen Eminönü’nde değil misin?',dict(z=ZEMIN,a=dict(k='tbsok',x=250,y=110,ad='ÜSKÜDAR',tur='İSKELESİ',w=260),k=kisi(80,t='sen')),['Oraya giden vapurun iskelesi','Yanlış semte inmişim','Eski bir tabela, önemi yok'],'İskele **gittiği yerin** adını taşır. Üsküdar’a gidiyorsan doğru kapıdasın.',['','Yerin doğru; okunan ad varış yeri.','Gayet güncel; her hattın ayrı binası var.'])),
 S('Minibüsün camında “Bostancı – Kadıköy” yazıyor. Sen Suadiye’de inmek istiyorsun; adı yazmıyor.',['Yolu üstünde mi diye şoföre sorarım','Yazmıyor, binmem','Kadıköy’den geri dönerim'],'Minibüs yalnız **iki ucunu** yazar. “Suadiye’den geçer mi?” Suadiye ikisinin arasında; geçer.'),tag='Öğren')

sinav=D('sinav','Telefonsuz bir gün',10,
 dict(t='order',q='Yola çıkmadan önce. Doğru sıra hangisi?',items=['Hedef doğuda mı, batıda mı?','Hangi yol, hangi köprü?','Çıkıştan bir önceki ad','Çıkışın tabeladaki adı','Geçtin işareti'],ex='Beş satır. Yazarken zaten **ezberlersin**.'),
 sur('Üsküdar','uskudar','cob_e','**Yeşilköy’den Üsküdar’a**, kâğıt yok. Karşıya geçmenin birden çok yolu var; hangisini seçersen seç, tabelayı oku.','İki doğru yol vardı: Topkapı’dan **Avrasya Tüneli**, ya da düz gidip **1. köprü** ve Beylerbeyi çıkışı. İkisi de tabelada yazıyordu.',iyi=['hal_e']),
 sur('Levent','levent','ana_n','**Ataşehir’den Levent’e**, akşam karanlığı, gerçek hız, kâğıt yok.','TEM, 2. köprü, Levent. **Üç ad**, bir otoyol.',hiz=1,gece=1),
 dict(t='tbsokak',h='Son kapı',tur=[dict(b='Taksiden indin. Caddenin ortasındasın, hangi yöne baktığını bilmiyorsun. **Papatya Sokak No 13.**',cad=dict(ad='Lale Cd.',n=30),sok=[dict(ad='Zambak Sk.',p=6,yan='sag',n=9),dict(ad='Papatya Sk.',p=14,yan='sol',n=12),dict(ad='Menekşe Sk.',p=20,yan='sag',n=9)],bas=dict(yol='cad',p=17,yon=1),hedef=dict(yol=1,no=13),ex='Önce sokağın levhası, sonra tek ve çift: **13** tek, sokağın başından bakınca solda.')]),
 koy('Kafandaki harita',41.03,28.98,46,2.5,dict(yer='k_zin',b='**1. köprüden önce son çıkış**: Zincirlikuyu.',ex='Köprünün Avrupa ayağının kuzeyi.'),dict(yer='k_has',b='Havalimanı yolunun TEM’e bağlandığı yer: **Hasdal**.',ex='TEM üstünde, Levent’in batısı.'),dict(yer='k_koz',b='Anadolu’da E-5’ten TEM’e çıkılan yer: **Kozyatağı**.',ex='Bostancı’nın kuzeyi.'),dict(yer='k_cob',b='Basın Ekspres’in E-5’ten ayrıldığı yer: **Çobançeşme**.',ex='Eski havalimanının yanı.'),yol='e5 tem basin'),
 B('oku','Telefonu kapatmak neye yarar?',
  dict(b='Navigasyon seni götürür, ama **yolu öğretmez**. On kez gittiğin yere on birinci kez yine sorarsın. Tabelayla giden ise ikinci seferde yolu bilir; çünkü kararı kendisi vermiştir.'),
  dict(t='Alıştırma',b='Bildiğin bir yere telefonu kapalı git. Yanında biri olsun, ses kapalı, uygulama yedekte açık kalsın. Yola çıkmadan **beş satırını** yaz. Varınca bak: kaç tabelayı beklediğin sırada gördün?'),
  M('Şimdi önünde iki uzun çizgi var, aralarında dört bağlantı, üstlerinde üç köprü. Bir ad duyunca yerini bilirsin: E-5’te mi, TEM’de mi, köprüden önce mi, sonra mı? **Şehir küçüldü.**',41.04,28.98,50,'Kafanda kalan',yol='e5 tem basin',goster='k_cob k_top k_okm k_zin k_alt k_uzu k_koz k_mah k_has k_sey k_kav k_ana')),tag='Yap')

# ═════════ toplu taşıma ağı (İstanbul kursundan küçük bir parça)
DN=dict(hacios=('Hacıosman',41.1405,29.0275),levent=('Levent',41.0765,29.0140),mecidi=('Mecidiyeköy',41.0650,28.9940),taksim=('Taksim',41.0370,28.9851),yenikapi=('Yenikapı',41.0052,28.9510),kadikoy=('Kadıköy',40.9907,29.0222),ayrilik=('Ayrılık Çeşmesi',41.0002,29.0302),halkali=('Halkalı',41.0180,28.7665),bakirkoy=('Bakırköy',40.9800,28.8744),sirkeci=('Sirkeci',41.0151,28.9769),uskudar=('Üsküdar',41.0255,29.0145),bostanci=('Bostancı',40.9530,29.0945),kabatas=('Kabataş',41.0355,28.9920),eminonu=('Eminönü',41.0175,28.9725),besiktas=('Beşiktaş',41.0410,29.0075),mahmut=('Mahmutbey',41.0560,28.8300))
AG=dict(dugum={k:[a,*P(la,lo)] for k,(a,la,lo) in DN.items()},hat=dict(
 M2=['M2','#009944',4,[['yenikapi',0],['taksim',9],['mecidi',14],['levent',19],['hacios',32]]],MR=['Marmaray','#4a5568',6,[['halkali',0],['bakirkoy',18],['yenikapi',31],['sirkeci',34],['uskudar',38],['ayrilik',42],['bostanci',56]]],
 M4=['M4','#e91e76',4,[['kadikoy',0],['ayrilik',2]]],M7=['M7','#ee7fa0',4,[['mecidi',0],['mahmut',32]]],F1=['Füniküler','#7c7358',4,[['taksim',0],['kabatas',3]]],
 V1=['Vapur','#2457d6',10,[['eminonu',0],['kadikoy',22]]],V3=['Vapur','#2457d6',10,[['besiktas',0],['kadikoy',25]]],V4=['Vapur','#2457d6',10,[['kabatas',0],['kadikoy',25]]],Y4=['Yürü','#6b645c',0,[['sirkeci',0],['eminonu',6]]],Y2=['Yürü','#6b645c',0,[['besiktas',0],['kabatas',20]]]))

UST=dict(id=ID,title='Navigasyonsuz İstanbul',sub='Tabela nasıl okunur, bir yerden bir yere telefonsuz nasıl gidilir? Gerçek kavşaklar, gerçek tabelalar: şeridini seç, köprüyü kaçırma, kaçırınca dön.',cat='kultur',icon='🛣️',theme='yesil',hero='tabela',flag=True)
if not os.path.exists(f'{KOK}/{ID}.json'): json.dump(dict(UST,units=[]),open(f'{KOK}/{ID}.json','w',encoding='utf-8'),ensure_ascii=False)
UN=[('Bölüm 1: Tabelayı oku','Renk, numara, yön, şerit.',[renk,numara,yon,serit]),('Bölüm 2: Yola çık','Kavşak sırası, yol kâğıdı, sürüş, dönüş.',[omurga,kagit,surus1,kacir,surus2]),
 ('Bölüm 3: Tabela bitince','Ufuk, sokak levhası, yol sormak.',[ufuk,sokak,sor]),('Bölüm 4: Arabasız','Peron, durak, iskele ve son sınav.',[peron,otobus,sinav])]
for u in UN:
  for l in u[2]:
    for s in l['steps']:
      if 'not_' in s: s['not']=s.pop('not_')
      for b in s.get('beats',[]):
        if b.get('g') is None: b.pop('g',None)
yaz(ID,UN,**{k:v for k,v in UST.items() if k!='id'},harita=HR,semtler=SM,semt2=SM2,yerler=yerler,ag=AG,yolag=dict(dugum=dugum,hk={k:[round(z) for z in P(*v)] for k,v in HK.items()},asya='akasya sabiha uskudar kadikoy'.split()),
 review=[dict(k='Yeşil tabela',v='Otoyol. Geri dönüş yok, sonraki çıkışa kadar gidilir.'),dict(k='Mavi tabela',v='Devlet yolu; D harfiyle başlar. D-100, yani E-5.'),dict(k='Beyaz tabela',v='Şehir içi. Kaybolunca üstünde “Çevreyolu” yazısını ara.'),dict(k='Tabelada Ankara',v='Doğu yönü. Avrupa’da görürsen düz gidince köprüye çıkarsın.'),dict(k='Tabelada Edirne',v='Batı yönü.'),dict(k='O-1 ve O-2',v='O-1: 1. çevreyolu, 1. köprü. O-2: 2. çevreyolu, 2. köprü, TEM.'),dict(k='1. köprünün tabeladaki adı',v='15 Temmuz Şehitler Köprüsü.'),dict(k='Köprüden önce son çıkışlar',v='E-5’te Zincirlikuyu, TEM’de Seyrantepe–Levent.'),dict(k='Çıkışı kaçırınca',v='Geri gitme. İlk çıkış, beyaz tabelada Çevreyolu, ters yönün adı.'),dict(k='Yol kâğıdının beş satırı',v='Yön, yol ve köprü, bir önceki ad, çıkış, geçtin işareti.'),dict(k='Kapı numaraları',v='Sokağın başından bakınca tek solda, çift sağda. Baş, caddeye bağlanan uçtur.'),dict(k='Metroda yön',v='Panoda hattın son durağı yazar.')])
