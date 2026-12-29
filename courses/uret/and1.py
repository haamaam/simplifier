"""Endülüs, birinci yarı: harita, yerler, 711 öncesinden 1031'e. endulus.py kullanır.
Sınırlar yaklaşık (and_veri.py). Ordu sayıları ortaçağ kitaplarından ya da bugünkü tahminlerden; metinde öyle denir."""
from ortak import *
from osmanli_ortak import M,gez
F=FF('and-')
H=json.load(open(f'{KOK}/uret/veri/and-harita.json',encoding='utf-8'))
def bl(ad,renk,il,x,y,lej=None): return dict(ad=ad,lej=lej or ad.replace('\n',' '),renk=renk,il=il,x=x,y=y)
EN='#6fa67a';HR='#d9a05a';BER='#c98fae';FR='#8fa8cf'
KUZ='GAL AST LEO KAS NAV ARA KAT';GUN='ZAR TOR VAL BAL MUR TOL BAD LIZ POR ALG SEV KUR JAE GRA ALM MAL CEB'
def cik(s,yok): return ' '.join(k for k in s.split() if k not in yok.split())
H['bolge']=dict(
 viz=bl('Vizigot\nKrallığı','#b9a27a',KUZ+' '+GUN+' NRB',-4.2,40,'Vizigot Krallığı, 700 dolayı'),
 eme=bl('Emevî\nhalifeliği',EN,'SAM MIS LIB IFR TUR BEC CEZ TLM FAS TNC',30,33,'Emevî halifeliği, 709 dolayı (batısı ve ortası)'),
 e740=bl('Endülüs',EN,GUN+' LEO KAS KAT ARA NRB',-4.3,39.4,'Endülüs, 732 dolayı'),ast=bl('Asturias',HR,'AST GAL',-6.5,43.1,'Asturias'),frk=bl('Franklar',FR,'FRK AKV PRV',2,46.5,'Franklar ve Akitanya'),
 abb=bl('Abbasîler','#5a5f6a','SAM MIS LIB IFR',31,31,'Abbasîler'),
 emir=bl('Kurtuba\nEmirliği',EN,GUN,-4,39,'Kurtuba Emirliği, 800 dolayı'),kuz8=bl('kuzey',HR,'GAL AST',-6.5,43.1,'Asturias Krallığı'),frk8=bl('Frank ülkesi',FR,'FRK AKV PRV NRB KAT',1.5,45,'Frank ülkesi'),bos=bl('boş kuşak','#d8cfae','LEO KAS',-5,41.7,'Az nüfuslu sınır kuşağı'),
 hal=bl('Kurtuba\nHalifeliği',EN,GUN+' TNC',-4,39,'Kurtuba Halifeliği, 1000 dolayı'),leon=bl('León',HR,'GAL AST LEO KAS',-5.8,42.6,'León Krallığı ve Kastilya'),navb=bl('Navarra',BER,'NAV ARA',-0.9,42.6,'Navarra'),bar=bl('Barselona',FR,'KAT',1.8,41.8,'Barselona Kontluğu'),fat=bl('Fâtımîler','#8a7ab0','IFR LIB MIS SAM BEC',14,32,'Fâtımîler ve bağlıları'),
 t_sev=bl('Sevilla',EN,'SEV KUR ALG CEB',-5.8,37.5,'Sevilla'),t_bad=bl('Badajoz','#d2b45a','BAD LIZ',-7,39,'Badajoz'),t_tol=bl('Toledo','#c9826a','TOL',-3.6,39.6,'Toledo'),t_zar=bl('Zaragoza','#7fb0b8','ZAR',-0.9,41.4,'Zaragoza'),t_gra=bl('Granada','#a7a0d0','GRA MAL JAE',-3.7,37.2,'Granada'),t_alm=bl('Almería','#c9a07a','ALM MUR',-1.7,37.7,'Almería ve Murcia'),t_val=bl('Valencia','#b0b85a','VAL TOR BAL',-0.5,39.6,'Valencia, Tortosa, Denia'),kas=bl('León ve\nKastilya',HR,'GAL AST LEO KAS POR',-5.4,42,'León ve Kastilya'),kas85=bl('Kastilya',HR,'GAL AST LEO KAS POR TOL',-4.6,41.2,'León ve Kastilya, 1085'),
 mur=bl('Murâbıtlar','#4f8a86','SCL MRK FAS TNC TLM SEV KUR ALG CEB BAD LIZ GRA MAL JAE ALM MUR VAL TOR BAL ZAR',-5,32.5,'Murâbıtlar, 1115 dolayı'),kas15=bl('Kastilya',HR,'GAL AST LEO KAS POR TOL',-4.6,41.2,'León ve Kastilya'),ara15=bl('Aragon',BER,'NAV ARA',-0.7,42.6,'Navarra ve Aragon'),
 muv=bl('Muvahhidler','#7a8fb8','SCL MRK FAS TNC TLM CEZ BEC IFR SEV KUR ALG CEB BAD GRA MAL JAE ALM MUR VAL BAL',-4,33,'Muvahhidler, 1200 dolayı'),por=bl('Portekiz','#7fb0b8','POR LIZ',-8.3,39.8,'Portekiz'),leo12=bl('León','#d2b45a','GAL AST LEO',-6.4,42.4,'León'),kas12=bl('Kastilya',HR,'KAS TOL',-3.6,40.8,'Kastilya'),ara12=bl('Aragon',BER,'ARA KAT ZAR TOR',0,41.6,'Aragon'),nav12=bl('Navarra','#c9a07a','NAV',-1.7,42.8,'Navarra'),
 gir=bl('Granada\nEmirliği',EN,'GRA MAL ALM CEB',-3.8,37,'Granada Emirliği, 1250 dolayı'),kas13=bl('Kastilya',HR,'GAL AST LEO KAS TOL BAD SEV KUR JAE MUR',-4.4,40.2,'Kastilya (León ile birleşik)'),ara13=bl('Aragon',BER,'ARA KAT ZAR TOR VAL BAL',-0.3,41,'Aragon'),por13=bl('Portekiz','#7fb0b8','POR LIZ ALG',-8.2,39.8,'Portekiz'),mer=bl('Merînîler','#4f8a86','FAS TNC MRK',-5.5,33.5,'Merînîler (Fas)'))
H['yazi']=[['Atlas\nOkyanusu',-11,40.5,900,6000,0,12.5,'su'],['Akdeniz',2.6,37.9,400,2600,0,12.5,'su'],['Akdeniz',18.5,34.6,2500,7000,0,12.5,'su'],['Biskay\nKörfezi',-4,45,600,4000,0,12,'su'],['Cebelitarık\nBoğazı',-6.4,35.95,60,420,0,11.5,'su']]
P=lambda la,lo:(round((lo-H['b0'])*H['kx']),round((H['e0']-la)*H['ky']))
YER={
'sam':('Şam','Emevî başkenti',33.51,36.29,'661–750','Emevî halifelerinin şehri. 750’de hanedan burada devrildi.'),
'kayr':('Kayrevan','bugünkü Tunus',35.68,10.1,'Mağrib’in merkezi','Kuzey Afrika valisinin oturduğu ordugâh kenti.'),
'sebte':('Sebte','boğazın güneyi',35.89,-5.31,'geçiş limanı','Boğazın Afrika yakası: karşısı açık havada görünür.'),
'cebel':('Cebelitarık','boğazın kuzeyi',36.14,-5.35,'711','Tarık’ın çıktığı kaya. Adı “Cebel-i Tarık”: **Tarık’ın dağı**.','and-cebel'),
'sidon':('Guadalete','savaş yeri kesin değil',36.55,-5.85,'Temmuz 711','Kral Rodrigo’nun yenildiği ırmak boyu.'),
'tol':('Toledo','orta yayla',39.86,-4.02,'Vizigot başkenti','Üç yanı ırmak, kayalık bir şehir. Sonra çeviri merkezi olacak.','and-toledo'),
'kur':('Córdoba','Vâdilkebîr kıyısı',37.88,-4.78,'Kurtuba','Emirliğin ve halifeliğin başkenti.','and-mezq'),
'orih':('Orihuela','Murcia yakını',38.08,-0.94,'713 antlaşması','Vizigot beyi Teodomiro’nun anlaşmayla elinde tuttuğu yöre.'),
'kova':('Covadonga','Asturias dağları',43.31,-5.05,'722 dolayı','Pelayo’nun küçük bir birliği püskürttüğü dağ mağarası.','and-kovadonga'),
'poit':('Poitiers','bugünkü Fransa',46.58,0.34,'732','Charles Martel’in ordusuyla karşılaşma yeri; tam yeri kesin değil.'),
'almu':('Almuñécar','Granada kıyısı',36.73,-3.69,'755','Abdurrahman’ın karaya çıktığı kumsal.'),
'zar':('Zaragoza','Ebro boyu',41.65,-0.88,'kuzey sınırı','Yukarı Sınır’ın merkezi. 11. yüzyıldan Aljafería Sarayı burada.','and-aljaf'),
'ronc':('Roncesvalles','Pireneler',43.01,-1.32,'778','Frank kralı Charlemagne’ın ardçısının Basklarca vurulduğu geçit.'),
'sev':('Sevilla','Vâdilkebîr’in aşağısı',37.39,-5.99,'İşbiliye','844’te Vikinglerin bastığı, sonra taifa ve Muvahhid başkenti olan liman.','and-giralda'),
'zeh':('Medînetü’z-Zehrâ','Córdoba’nın batısı',37.89,-4.87,'936','Halifenin saray kenti. 1010 dolayında yağmalandı.','and-zehra'),
'bob':('Bobastro','Málaga dağları',36.9,-4.78,'880–928','İbn Hafsûn’un kırk yıl dayandığı kale.'),
'alm':('Almería','Akdeniz',36.84,-2.46,'donanma limanı','Halifeliğin tersanesi ve ipek limanı.','and-almeria'),
'sant':('Santiago','Galiçya',42.88,-8.54,'997','Hıristiyan hac merkezi. Mansûr’un bastığı şehir.'),
'med':('Medinaceli','orta yayla',41.17,-2.43,'1002','Mansûr’un gömüldüğü sınır kalesi.'),
'val':('Valencia','Akdeniz',39.47,-0.38,'Belensiye','Kanallarıyla ünlü ova. 1094–1099 arası El Cid’in elinde.','and-acequia'),
'bada':('Badajoz','Guadiana boyu',38.88,-6.97,'taifa','Batının büyük taifası.'),
'zal':('Zellâka','Badajoz yakını',39.05,-6.8,'23 Ekim 1086','Murâbıtların Alfonso’yu yendiği ova.'),
'marr':('Marakeş','Atlas eteği',31.63,-7.99,'1070 dolayı','Murâbıtların kurduğu, Muvahhidlerin aldığı başkent.','and-kutubiyya'),
'agm':('Agmat','Marakeş yakını',31.42,-7.8,'1095','Sevilla kralı Mu‘temid’in sürgünde öldüğü kasaba.'),
'alar':('Alarcos','orta yayla',38.95,-4.0,'1195','Muvahhidlerin son büyük zaferi.'),
'nav':('Las Navas de Tolosa','Sierra Morena’nın güneyi',38.28,-3.55,'16 Temmuz 1212','Üç krallığın Muvahhid ordusunu yendiği yer.','and-navas'),
'jae':('Jaén','Granada’nın kuzeyi',37.77,-3.79,'1246','Granada emirinin Kastilya kralına bağlandığı yer.'),
'gra':('Granada','Sierra Nevada eteği',37.18,-3.6,'Gırnata','Son emirliğin başkenti, Elhamra’nın şehri.','and-elham'),
'mal':('Málaga','Akdeniz',36.72,-4.42,'1487','Granada’nın büyük limanı; üç buçuk ay dayandı.','and-gibralfaro'),
'ron':('Ronda','dağ kenti',36.74,-5.16,'1485','Uçurum üstündeki kale kent; topa on beş gün kadar dayandı.','and-ronda'),
'alh':('Alhama','Granada’nın batısı',37.0,-3.98,'1482','Savaşın başladığı baskın.'),
'baz':('Baza','Granada’nın doğusu',37.49,-2.77,'1489','Altı aylık kuşatma.'),
'sfe':('Santa Fe','Granada ovası',37.19,-3.72,'1491','Kuşatma için kurulan taştan ordugâh.'),
'fas':('Fas','Mağrib',34.04,-5.0,'sığınak kenti','Endülüslülerin kuşaklar boyu göçtüğü şehir.'),
'tun':('Tunus','İfrîkıye',36.8,10.18,'1609','On binlerce Morisko’nun yerleştiği ülke.'),
'sel':('Selanik','Osmanlı',40.64,22.94,'1492','İspanya’dan gelen Yahudilerin en büyük kentlerinden biri.'),
'ist':('İstanbul','Osmanlı',41.01,28.97,'1492','II. Bayezid’in gelenlere kapı açtığı başkent.')}
SOL=set('cebel sev bada zal zar val kova sant marr alh sfe ron sidon zeh'.split());Y={}
for k,q in YER.items():
  a,c=P(q[2],q[3]);r=dict(a=q[0],i=q[1],k='s',x=a,y=c,n=q[4],d=q[5])
  if k in SOL:r['et']='sol'
  if len(q)>6:r['g']=q[6]
  Y[k]=r
OVA=dict(zf=ob('fon',240,145,z=-9,c='#f0dfb8'),zz=ob('zemin',240,240,z=-8,c='#c4a368'))
DAG=dict(zf=ob('fon',240,145,z=-9,c='#d5e3e6'),zz=ob('zemin',240,240,z=-8,c='#8f9f6a'))
SAR=dict(zf=ob('fon',240,145,z=-9,c='#f1e4cb'),zz=ob('zemin',240,240,z=-8,c='#b5814f'))
KGD=dict(zf=ob('fon',240,145,z=-9,c='#efe6d2'))
SU=dict(zf=ob('fon',240,145,z=-9,c='#cfe6ee'),zz=ob('zemin',240,240,z=-8,c='#4f93b8'))
GEC=dict(zf=ob('fon',240,145,z=-9,c='#1c2440'),zz=ob('zemin',240,240,z=-8,c='#3a3a4a'))
def al(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='sarik',sc='#f4efe2',c='#3f7a5a',sakal=1),**k)))   # Endülüslü
def be(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='sarik',sc='#3f5f8a',c='#7a5a3a',biyik=1),**k)))   # Berberî
def hr(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='bere',sc='#c9a227',c='#a8452f',sakal=1),**k)))    # kuzeyli kral, bey
def hs(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='bere',sc='#6a6f78',c='#8a7a5a',biyik=1),**k)))
def KP(don,once,simdi,metin):
  """dersin ilk kartı: kim başta, önceki dersten ne kaldı, şimdi ne geliyor"""
  return T(metin,yeni=1,**KGD,ust=ob('kutu',240,44,w=420,h=46,t=don,c='#2f5a48',tc='#fffaf0',z1=19),a=kt(118,165,once,190,110,'#e2dcc6',z1=20),o=ok(220,165,258,165,c=G1),b=kt(362,165,simdi,190,110,'#dcebd8',z1=20))

# ───────── 1
once=D('once','711’den önceki yarımada',9,
 A('Bu kurs neyi anlatıyor?',
  M('Bugün İspanya ve Portekiz olan yarımadanın bir bölümü, 711’den 1492’ye kadar Müslüman hükümdarların elindeydi. Bu ülkeye **Endülüs** denir. Büyüklüğü durmadan değişti.',40,-4,1500,goster='kur tol sev gra val zar',bolge='hal'),
  T('Baştan bir soru, sona kadar aklında dursun: 781 yıl süren bir ülke **nasıl kurulur**, ne üretir, neden parça parça biter?',yeni=1,**KGD,a=ob('enkmr',240,250,boy=25,n=4))),
 B('zaman','Yedi yüz yılı beş dakikada geç',
  ZZ('MÖ 206 – MS 409','Yarımada altı yüz yıl **Roma’nındı**. Adı Hispania. Yollar, köprüler, su kemerleri, Latince ve sonunda Hıristiyanlık bu dönemden kaldı.',i='Roma',**OVA,a=ob('rmkemerli',240,238)),
  ZZ('409 – 507','Roma batıda çökerken kuzeyden kavimler geldi. En güçlüsü **Vizigotlar**: Germen kökenli savaşçılar. Sayıları azdı; altlarında Latince konuşan milyonlarca insan vardı.',i='Vizigotlar',**OVA,a=hs(120,t='Vizigot'),b=hs(200,c='#6a6a4a'),c=dict(kisi(340,238,c='#8a6a4a')),d=dict(kisi(410,238,kad=1,c='#6a7a8a'))),
  M('Vizigotlar krallıklarını Toledo’dan yönetti. Kral **seçimle** gelirdi; bu yüzden her ölümde beyler arasında kavga çıkardı. Yahudilere ağır baskı yapan yasalar da çıkardılar.',41,-3,1700,t='569 – 710',i='Toledo',goster='tol',bolge='viz',lej='viz'),
  M('Aynı yüzyılda doğuda başka bir şey oldu: 632’de Hz. Muhammed’in ölümünden sonra Müslüman ordular Suriye’yi, Mısır’ı ve bütün **Kuzey Afrika’yı** aldı. Başkent: Şam.',35,14.2,5000,t='632 – 709',i='Emevîler',goster='sam kayr sebte',bolge='eme viz',lej='eme viz'),
  ZZ('710','Kral Witiza öldü. Bir grup bey **Rodrigo’yu** kral yaptı, Witiza’nın ailesi kabul etmedi. Ülke ikiye bölündü. Tam o yıl boğazın karşı kıyısında bir ordu duruyordu.',i='taht kavgası',**OVA,a=hr(140,t='Rodrigo'),b=hs(330,t='Witiza’nın ailesi',yuz='kizgin'))),
 A('Kim kimdir?',
  T('Üç ad baştan karışmasın. **Arap**: Arabistan ve Suriye’den gelen yönetici ve askerler. **Berberî**: Kuzey Afrika’nın yerli halkı, çoğu yeni Müslüman. **Hispano**: yarımadanın eski halkı.',yeni=1,**OVA,a=al(100,t='Arap'),b=be(240,t='Berberî'),c=dict(kisi(380,238,c='#8a6a4a',t='Hispano'))),
  T('Avrupalılar sonradan bunların hepsine birden “**Mağribî**” (Moor) dedi. Ama 10. yüzyıl Endülüs’ünde Müslümanların çoğu, din değiştirmiş yerli halkın torunuydu.',yeni=1,**OVA,a=al(120,c='#6a4a7a'),b=dict(kisi(240,238,kad=1,c='#3f7a8a')),c=al(360,c='#a86a3a',sakal=0))),
 tani('710’da kral olsan',
  q3('Kral her seferinde **seçimle** geliyor. Yeni kral en çok neden korkmalı?',dict(**SAR,a=hr(150,t='yeni kral'),b=hs(330,yuz='kizgin'),c=hs(400,c='#5a6a7a',yuz='kizgin')),['Seçilmeyen adayın ordusundan','Roma’nın bir gün geri dönmesinden','Halkın kralı beğenmemesinden'],'Kaybeden aday beyliğine döner ve askeri elinde kalır. Dışarıdan bir ordu geldiğinde de **onunla anlaşabilir**.',['','Batı Roma iki yüz yıl önce bitti.','Köylünün ordusu ve oyu yoktu.']),
  q3('Yarımadada, gelen bir orduya karşı **kralı savunmak için** en az nedeni olan kim?',dict(**OVA,a=kt(100,130,'saray\nbeyleri',120,74,'#e9d2b4',z1=19),b=kt(240,130,'kilise',120,74,'#e9d2b4',z1=19),c=kt(380,130,'Yahudi\ncemaati',120,74,'#e9d2b4',z1=19)),['Yahudi cemaati','Toledo’daki kilise','Rodrigo’yu seçen beyler'],'Yasalar onların ibadetini ve malını hedef alıyordu. Kaynaklar, bazı şehirlerde yeni gelenlere **yardım ettiklerini** söyler.',['','Kilise krallığın ortağıydı.','Kralı onlar yaptı.'])))

# ───────── 2
gecis=D('gecis','711: boğazı geçenler',9,
 A('On dört kilometre',
  KP('711 · kral Rodrigo','Vizigot beyleri\nikiye bölündü','karşı kıyıda\nbir ordu','Kuzey Afrika’nın valisi **Mûsâ bin Nusayr**. Tanca’daki komutanı ise Berberî bir azatlı: **Târık bin Ziyâd**. Karşı kıyı oradan çıplak gözle görünür.'),
  M('711 ilkbaharında Târık yedi bin kadar askerle boğazı geçti. Askerlerin neredeyse hepsi **Berberî** idi. Çıktığı kayanın adı ondan kaldı: Cebel-i Târık, bugün Cebelitarık.',36.1,-5.4,170,goster='sebte cebel',oklar='-5.31,35.92 -5.36,36.1:#2f7d43:6'),
  F('Cebelitarık kayası: 426 metre. Târık’ın “**gemileri yaktığı**” anlatılır. En erken kaynaklarda bu yoktur; öykü yüzyıllar sonraki kitaplarda çıkar.','cebel')),
 B('adim','Bir yazda bir krallık',
  T('Rodrigo o sırada en kuzeyde, Basklarla savaşıyordu. Haber gelince bütün yarımadayı aşağı indi. Arkasında güvenmediği beyler vardı.',**OVA,a=hr(140,t='Rodrigo'),b=hs(280),c=hs(350,c='#5a6a7a')),
  M('Temmuz 711, **Guadalete** ırmağı boyu. Savaş sırasında kralın bazı kanatları çekildi. Rodrigo öldü ya da kayboldu; cesedi bulunamadı.',37.2,-5.2,520,t='Guadalete',goster='cebel sidon sev kur',oklar='-5.4,36.2 -5.8,36.5:#2f7d43:6|-4.8,37.8 -5.7,36.75:#b5432f:6',lejek='#2f7d43=Târık|#b5432f=Rodrigo'),
  M('Kral ölünce karşılarında toplanacak **ikinci bir ordu** çıkmadı. Târık sahilde beklemedi: aynı yıl Córdoba ve başkent Toledo ele geçti.',38.3,-4.6,800,t='Boş kalan başkent',goster='sidon kur tol',oklar='-5.7,36.7 -4.9,37.8:#2f7d43:5|-4.7,38 -4.1,39.7:#2f7d43:6'),
  M('712’de Mûsâ bin Nusayr, çoğu Arap olan daha büyük bir orduyla geldi. Dört yılda yarımadanın büyük bölümü alındı. 714’te halife ikisini de **Şam’a çağırdı**; bir daha dönmediler.',40,-4,1500,t='Mûsâ da geliyor',goster='sev tol zar',oklar='-5.6,36.2 -6,37.3 -6.3,38.8 -4.2,39.8:#c88a20:6|-3.8,40.2 -1,41.6:#c88a20:5'),giris=1),
 A('Elde kalan bir sözleşme',
  M('Birçok şehir **anlaşmayla** teslim oldu. Birinin metni duruyor: 713’te Orihuela beyi Teodomiro ile yapılan. Bey yerinde kalıyor, halkı kendi dininde.',38.1,-1.2,420,goster='orih'),
  T('Karşılığı kişi başına yılda: 1 **dinar** (altın para), birkaç ölçek buğday ve arpa, üzüm suyu, sirke, bal, zeytinyağı. Köleler için yarısı. Bir de şart: düşmanı saklama.',yeni=1,**KGD,a=ob('belge',110,140,w=130,h=170,t='713',z1=22),b=ob('kavanoz',260,225,s=.7),c=ob('kavanoz',340,225,s=.7),d=kt(300,75,'1 dinar\n+ buğday, bal, yağ',200,64,'#f3e2b4',z1=18))),
 kk('Teodomiro, Orihuela beyi','Teslim mi, savaş mı?',
  dict(z='713, Orihuela surları',b='Kral öldü, başkent düştü. Kapında komutan Abdülazîz var. Surun iyi ama asker **az**. Kuzeyden kimse gelmeyecek.',a=dict(**OVA,a=hs(130,t='sen',c='#5a6a7a'),b=ob('fkule',260,238),c=al(390,t='Abdülazîz')),
   o=[['Vergiyi kabul eder, beyliğimi korurum','İmzaladın. Yöre, oğlunun zamanında bile “**Tudmîr ülkesi**” diye anıldı: senin adınla.'],['Son askere kadar dayanırım','Şehir aylar sonra **zorla** alındı. Zorla alınan yerde pazarlık olmaz: toprak da mal da gider.']]),
  ex='Gelenler azınlıktı; yönetmek için yerel beylere muhtaçtılar. İki tarafın da **işine gelen** anlaşmalar, hızın yarısını açıklar.'),
 tani('Bu kadar hızlı olmasının nedeni',
  q3('Aynı ordu Anadolu’da Bizans’ı elli yıl zorladı, alamadı. Vizigot krallığı neden **üç dört yılda** bitti?',dict(**KGD,a=kt(130,130,'Bizans',150,70,'#ddd3ea',z1=22),b=kt(350,130,'Vizigotlar',150,70,'#e9d2b4',z1=22)),['Kral ölünce yerini alan çıkmadı','Yarımadada hiç kale ya da sur yoktu','Târık’ın ordusu çok kalabalıktı'],'Bizans’ta imparator ölür, başkent ayakta kalır, devlet **sürer**. Vizigotlarda kral, ordu ve birlik aynı günde gitti.',['','Toledo doğal bir kaleydi.','Yedi bin kişiyle başladı.']),
  q3('Târık Toledo’ya vardığında önünde iki yol var: **kışı beklemek** ya da boş kalan başkente hemen girmek. Hızın kazancı ne?',dict(**OVA,a=be(150,t='Târık'),b=ob('fkule',340,238)),['Yeni bir kral seçilemez','Daha çok ganimet toplanır','Kışın yiyecek bulunur'],'Vizigot kralı seçimle gelirdi; seçecek beylerin toplandığı yer de **Toledo’ydu**. Toplanacak yer kalmayınca her bey kendi başının çaresine baktı.',['','Ganimet beklerdi; fırsat beklemezdi.','Sefer yolunda yiyecek daha zordur.'])))

# ───────── 3
sinir=D('sinir','Yayılmanın sınırı',9,
 A('Nerede durdular?',
  KP('718–750 · Şam’daki halifenin valileri','yarımada\nalındı','Pireneler’in\nötesi','Yarımada artık uzak bir **eyalet**: valisini Kayrevan ya da Şam atıyor. Kırk yılda yirmiden çok vali değişti. Ordu ise akına alışkındı, kuzeye baktı.'),
  M('Yeşil: 730 dolayında Endülüs, Pireneler’i aşıp **Narbonne’a** kadar. En kuzeydeki yağmurlu dağlara ise pek girilmedi: yol yok, şehir yok, vergi yok.',42,-3,1700,bolge='e740 ast frk',lejyer='sag',lej='e740 ast frk',goster='kova poit zar')),
 B('zaman','Üç kırılma',
  F('Pelayo adlı bir bey, Asturias dağlarındaki bir mağaranın önünde küçük bir birliği geri çevirdi. Arap kitapları “**otuz eşek**” der geçer; kuzeyliler krallıklarını buradan başlatır.','kovadonga',t='722 dolayı',i='Covadonga'),
  M('Vali Abdurrahman el-Gâfikî zengin manastırlara akın etti. **Poitiers** yakınında Frank komutanı Charles Martel’in sıkı piyadesi yer değiştirmedi. Vali öldü, ordu gece çekildi.',44.4,-0.6,1100,t='732',i='Poitiers',goster='poit zar',oklar='-1,42 -1.2,43.6 -0.5,44.8 0.2,46.3:#2f7d43:6|2.2,48.5 0.7,46.9:#3f5f8a:6',lejek='#2f7d43=Endülüs|#3f5f8a=Franklar'),
  ZZ('740','Asıl darbe içeriden geldi. Fetihte en çok savaşan **Berberîler** en kötü toprakları almış, üstelik Müslüman oldukları hâlde vergi ödüyordu. Boğazın iki yakasında ayaklandılar.',i='Berberî isyanı',**OVA,a=be(100,yuz='kizgin',t='Berberî'),b=be(180,yuz='kizgin',c='#5a6a4a'),c=al(370,t='Arap vali')),
  M('İsyan ve ardından gelen kıtlık yüzünden Berberî köylüler Duero boyunu bıraktı. İki dünya arasında, yüzyıllarca **az insanlı** bir kuşak kaldı.',41,-4.5,1300,t='750 dolayı',i='boş kuşak',bolge='kuz8 bos emir',lejyer='sag',lej='kuz8 bos emir',irmak='duero',yaz='Duero@-5,41.35')),
 tani('Poitiers’in ağırlığı',
  q3('732’den sonra **yirmi yıl** daha Narbonne’u ellerinde tuttular. Demek ki Poitiers…',dict(**KGD,a=cb(130,60,'732','Poitiers',c='#8fa8cf',w=90),b=cb(330,150,'740','Berberî isyanı',c='#c98fae',w=90)),['Sınırı tek başına çizmedi','Bütün Endülüs ordusunu yok etti','Hiçbir önemi olmayan bir öyküdür'],'Kuzeye büyük ordu **isyandan** sonra çıkamaz oldu. Avrupa’da yüzyıllarca her şeyi belirleyen savaş diye anlatıldı; bugün tarihçiler ikisini birlikte tartar.',['','Akınlar birkaç yıl sonra yeniden başladı.','Frank gücünü gösterdi; Martel’in ailesi krallığa çıktı.']),
  q3('Müslüman olmuş Berberî asker hangi cümleyi söylemiş olabilir?',dict(**OVA,a=be(240,yuz='kizgin')),['“Savaşta eşitiz, vergide değiliz”','“Eski dinimize geri dönmek istiyoruz”','“Arapça bilmeyen kimse kalmasın”'],'İsyancılar İslam’ı değil, **Arap üstünlüğünü** reddetti. Eşitliği savunan Hâricî düşüncesi bu yüzden aralarında yayıldı.',['','İsyanın dili de İslam’dı.','Çoğu Berberîce konuşuyordu.'])))

# ───────── 4
kacak=D('kacak','Kaçak şehzade',10,
 A('Şam’da bir hanedan bitiyor',
  KP('750 · Şam’da Emevîler devrildi','Endülüs sahipsiz\nbir eyalet','kaçan bir\nşehzade','Doğuda **Abbasîler** ayaklandı, Emevî ailesini tek tek öldürdü. Söylenene göre bir barış yemeğine çağrılanlar sofrada öldürüldü. Biri kurtuldu.'),
  T('**Abdurrahman**, yirmi yaşında, eski bir halifenin torunu. Annesi Kuzey Afrikalı bir Berberî’ydi. Bu, hayatını kurtaracak.',yeni=1,**GEC,a=al(170,sakal=0,t='Abdurrahman',tc='#e8e0c8'),b=al(320,c='#6a5a4a',t='azatlısı Bedr',tc='#e8e0c8'))),
 kk('Abdurrahman','Beş yıllık kaçış',
  dict(z='750, Fırat kıyısı',b='Atlılar köye girdi. Kardeşinle suya atladınız. Kıyıdakiler bağırıyor: “Dönün, **canınız bağışlandı!**” Kardeşin yoruldu, dönmek istiyor.',a=dict(**SU,a=al(150,sakal=0,t='sen'),b=al(240,sakal=0,c='#6a7a4a',t='kardeşin',yuz='uzgun'),c=ob('at',400,238)),
   o=[['Yüzmeye devam ederim','Karşıya vardın. Geri dönen kardeşin on üç yaşındaydı; kıyıda **gözünün önünde** öldürüldü.'],['Söze inanır, dönerim','Söz tutulmadı. Hikâye burada **biterdi**.']]),
  dict(z='751–754, Kuzey Afrika',b='Filistin, Mısır, Kayrevan. Buranın valisi kendi başına hükümdar olmak istiyor; bir halife torunu ona **rakip**. Adamları seni arıyor.',a=dict(**OVA,a=al(130,sakal=0,t='sen'),b=ob('mgdeve',300,238,s=.8),c=None),
   o=[['Valinin sarayında hizmet isterim','Sarayda başka Emevîler de vardı. Vali ikisini **öldürttü**.'],['Annemin kabilesine sığınırım','Fas kıyısındaki **Nefze** Berberîleri seni sakladı. Artık karşı kıyıya bakıyordun.']]),
  dict(z='755, Fas kıyısı',b='Endülüs’te Araplar kendi içinde bölünmüş: **Kaysî** ile **Yemenî** kabileler. Ailenin eski askerleri de orada. Azatlın Bedr’i yolladın; iki taraf da seni istemiyor değil.',a=dict(**SU,a=al(110,sakal=0,t='sen'),b=al(210,c='#6a5a4a',t='Bedr'),c=ob('engemi',360,236,s=.9)),
   o=[['İktidardaki Kaysîlerle anlaşırım','Vali Yûsuf sana kızını ve toprak önerdi, taht değil. Kabul etsen zengin bir **damat** olurdun.','son','Rahat bir hayat'],['Dışarıda kalan Yemenîlere giderim','Dışarıda kalanın kaybedecek şeyi yoktur. Eylül 755’te **Almuñécar’a** çıktın.','son','Karaya çıkış']]),
  ex='Mayıs 756’da Córdoba önünde vali Yûsuf’u yendi, **emir** oldu. Abbasîlerin 763’te yolladığı orduyu da dağıttı. Rakibi halife ona “Kureyş’in şahini” dedi.'),
 A('Yolun haritası',
  M('Fırat’tan Córdoba’ya beş yıl, **beş bin kilometreden** uzun bir yol. Doğuda biten hanedan, en batıda yeniden başladı ve 275 yıl daha sürdü.',36,14.2,5000,goster='sam kayr sebte kur',oklar='38.5,35.2 36.2,33.4 31.3,30.6 20.5,32.3 10.2,35.5 1,35.6 -4,35.3 -3.7,36.7 -4.7,37.8:#b5302a:4',bolge='abb',lej='abb'),
  T('Bahçesine Suriye’den getirttiği bir **hurma ağacı** diktirdi ve ona şiir yazdı: “Sen de benim gibi, yurdundan uzakta bir yabancısın.”',yeni=1,**OVA,a=al(170,t='Abdurrahman'),b=ob('enpalm',350,238,boy=130))),
 tani('Emir, ama halife değil',
  q3('Abdurrahman, Bağdat’taki halifeyi tanımıyor ama kendine de halife demiyor; yalnız “**emir**” (komutan) diyor. Neden?',dict(**SAR,a=al(240,t='emir')),['“Tek halife” fikrine karşı çıkmamak için','Halifelik unvanı parayla satın alındığı için','Emir daha yüksek bir unvan olduğu için'],'Halife, bütün Müslümanların **tek** başı sayılırdı. İkinci bir halife ilan etmek dinî bir meydan okumaydı. Torunlarından biri 173 yıl sonra bunu yapacak.',['','Satılık bir makam değildi.','Tersi: emir, halifenin altındadır.']),
  q3('Fırat kıyısında güzel söze inanmayan, Kayrevan’da saraya girmeyen bu adam, Endülüs’te **kime** güvendi?',dict(**OVA,a=al(150,sakal=0,t='Abdurrahman'),b=be(330)),['Ona ihtiyacı olanlara','Onu en çok övenlere','En güçlü olanlara'],'Annesinin kabilesi, ailesinin eski askerleri, dışarıda kalmış Yemenîler: hepsinin onda bir **çıkarı** vardı. Vali Yûsuf ise güçlüydü ve ona ihtiyacı yoktu.',['','“Canınız bağışlandı” da övgü kadar tatlıydı.','Kayrevan valisi güçlüydü.'])))

# ───────── 5
kemer=D('kemer','Kurtuba Camii ve çift kemer',10,
 A('Eldeki taşlarla',
  KP('786 · emir I. Abdurrahman','otuz yılda\nülke tutuldu','başkente\nbüyük bir cami','Otuz yıl isyan bastırdıktan sonra, ömrünün son yıllarında başkenti **Kurtuba’ya** (Córdoba) bir ulu cami yaptırdı. Bir sorunu vardı: sütunlar.'),
  T('Yeni sütun yontmak yıllar alırdı. Ustalar Roma ve Vizigot yapılarından **eski sütunları** topladı. Renkleri başka, boyları başka; en çok üç metre.',yeni=1,**SAR,a=ob('ensutun',110,238,boy=92,c='#6f7f8a'),b=ob('ensutun',200,238,boy=76,c='#a8705e'),c=ob('ensutun',290,238,boy=88,c='#7d8a6a'),d=al(400,t='usta')),
  T('Bu boyla kemer kurarsan tavan başının hemen üstüne gelir. Oysa salon, binlerce kişi için **geniş**. Alçak ve geniş salon karanlık olur. Çözümü sen bul.',yeni=1,**SAR,a=ob('enkmr',240,238,boy=26,n=5,h=.6,alt=0))),
 dict(t='enkemer',h='Üç metrelik sütunla yüksek tavan',b='Sütunun başına taştan bir **ayak** ekleyebilirsin. Boyunu ve enini ayarla. İskeleyi sökünce sıra ayakta kalmalı, tavan da istenen yere varmalı.',ex='Kurtuba’nın buluşu: üstteki kemer çatıyı taşır, alttaki kemer hiçbir şey taşımaz, uzun ayakları **belinden bağlar**. Benzeri Roma su kemerlerinde vardı.'),
 A('Orman gibi',
  F('Sıra sıra yinelenince ortaya bu çıktı. Kırmızı tuğla ile açık renk taşın **dönüşümlü** dizilişi, duvar yüzünde boyadan çok yapının kendisidir.','kemer'),
  F('Üç torunu camiyi büyüttü: 830’larda, 960’larda, 987’de. Bugün sekiz yüzden çok sütun ayakta. Ortadaki yüksek yapı, 16. yüzyılda içine kurulan **katedral**.','mezq')),
 tani('Taşa bakınca',
  q3('Üstteki kemer, alttakinden daha **kalın**. Neden?',dict(**SAR,a=ob('enkmr',240,250,boy=27,n=3)),['Çatıyı o taşıyor','Göze daha güzel görünsün diye','Alttakinden önce yapıldığı için'],'Yük üstten gelir: kalın kemer çatıyı ve damdaki su oluğunu taşır. Alttaki yalnız bir **bağ**; ince olması ışığı da geçirir.',['','Güzellik, çözümün yan kazancı.','Alttaki önce kurulur.']),
  q3('Sütunların boyu birbirini tutmuyor. Usta tabanda **ne yapar**?',dict(**SAR,a=ob('ensutun',150,238,boy=92,c='#6f7f8a'),b=ob('ensutun',250,238,boy=70,c='#a8705e'),c=ob('ensutun',350,238,boy=84,c='#7d8a6a')),['Kısaya altlık koyar, uzunu gömer','Bütün sütunları en kısaya göre keser','Uzun sütunların üstüne kemer koymaz'],'Kemerler aynı hizadan başlamalı. Eldeki parçayı kesmeden **eşitlemenin** yolu budur; bazı tabanlar bu yüzden zeminin altındadır.',['','Zaten kısa olan sütunu daha da kısaltır.','Sıranın yarısı boş kalırdı.'])))

# ───────── 6
moda=D('moda','Kurtuba nasıl Bağdat’a benzedi?',8,
 A('Uzak eyaletten saraya',
  KP('822 · emir II. Abdurrahman','emirlik\nyerleşti','para var,\nzevk nerede?','Kurucunun torununun oğlu tahtta. Vergi düzenli geliyor. Dünyanın gözü ise **Bağdat’ta**: müzik, giysi, kitap, yemek oradan soruluyor.'),
  T('O yıl Kuzey Afrika’dan bir müzisyen geldi: **Ziryâb**, “karatavuk”. Bağdat’ta yetişmiş, sarayla arası açılınca batıya gitmişti. Emir ona yüksek bir maaş bağladı.',yeni=1,**SAR,a=al(150,c='#3a3a4a',sakal=0,t='Ziryâb'),b=ob('enud',280,150,s=.9),c=al(400,c='#7a2f4a',t='emir'))),
 B('kartlar','Ona yazılanlar',
  ZZ('Ud','Ud dört telliydi. Ziryâb’ın **beşinci teli** eklediği, tahta mızrap yerine kartal tüyü kullandığı yazılır. Şehirde bir müzik okulu açtı.',i='beşinci tel',**SAR,a=al(130,c='#3a3a4a',sakal=0),b=ob('enud',310,150,s=1.1)),
  ZZ('Sofra','Yemeğin karışık değil **sırayla** gelmesi: çorba, et, tatlı. Ağır metal kupa yerine cam bardak. Kuşkonmaz yemek.',i='sırayla',**SAR,a=kt(110,130,'1. çorba',120,60,'#f3e2b4',z1=19),b=kt(240,130,'2. et',120,60,'#ecc9a8',z1=19),c=kt(370,130,'3. tatlı',120,60,'#f0d0d8',z1=19)),
  ZZ('Giysi','Yazın beyaz, kışın koyu ve kürklü: **mevsime göre** renk. Kısa kesilmiş saç, dişler için macun.',i='mevsim',**SAR,a=al(150,c='#f4f0e6',sakal=0,t='yaz'),b=al(330,c='#5a3a4a',t='kış'))),
 A('Peki doğru mu?',
  T('Bunların çoğunu bize 17. yüzyılda yazan **el-Makkarî** anlatır: olaydan sekiz yüz yıl sonra. Daha eski kaynaklarda aynı Ziryâb’ın borçları ve rakipleri de geçer.',yeni=1,**KGD,a=kt(120,130,'822\nolay',130,70,'#dcebd8',z1=20),o=ok(195,130,285,130,'800 yıl',c=G1),b=kt(365,130,'1620’ler\nkitap',150,70,'#f3e2b4',z1=20)),
  T('Bir şehrin zevki tek kişiyle değişmez. Ama bütün bu modalar gerçekten doğudan geldi: tüccarla, hacıyla, cariye şarkıcıyla. Ziryâb, kalabalık bir akımın **tek adı** oldu.',yeni=1,**OVA,a=al(80,c='#3a3a4a',sakal=0),b=dict(kisi(170,238,kad=1,c='#8a3f6a')),c=ob('mgdeve',300,238,yuk=1,s=.8),d=al(420,c='#a86a3a'))),
 tani('Tarihçi gözü',
  q3('Bir kitap “sofraya **ilk kez** o çatal getirdi, saçı ilk o kestirdi, dişi ilk o fırçaladı” diyor. Bu cümleyi görünce ilk ne yaparsın?',dict(**KGD,a=ob('belge',240,145,w=150,h=180,t='“ilk kez o…”',z1=20)),['Kitabın ne zaman yazıldığına bakarım','Hepsini uydurma sayar, bir yana atarım','Ünlü biriyse doğru kabul ederim'],'Tek kişiye yığılan “ilk”ler **efsane** belirtisidir. Atmak da gerekmez: anlatının gösterdiği moda gerçek, adresi şüpheli.',['','Müzisyenin kendisi gerçek.','Ün, efsaneyi büyütür.']),
  q3('844’te **Vikingler** Atlantik’ten gelip Sevilla’yı bastı, sonra yenildi. Emir bundan sonra neye para ayırır?',dict(**SU,a=ob('engemi',200,232,tip='viking'),b=al(400,t='emir')),['Donanma ve kıyı kulelerine','Kuzeydeki krallıklara daha çok akına','Yeni bir saray bahçesine'],'O güne kadar düşman karadan gelirdi. Sevilla’ya sur, ırmak ağzına gözcü, limana **tersane** yapıldı. Sonraki baskınlar kıyıda karşılandı.',['','Vikingler kuzeydeki krallıkları da yağmaladı.','Bahçe gemiyi durdurmaz.'])))

# ───────── 7
su=D('su','Suyu paylaşmak',10,
 A('Kuru toprakta bahçe',
  KP('9.–10. yüzyıl · emirler çağı','başkent\nbüyüyor','bu kadar insanı\nkim doyuracak?','Kurtuba artık Batı Avrupa’nın en büyük şehri. Yarımadanın güneyi ise yazın **dört ay** yağmur görmez. Sır, sudaydı.'),
  T('Romalılardan kalan kanallar vardı. Suriye’den, Yemen’den, Kuzey Afrika’dan gelenler kendi bildiklerini ekledi: dağ suyunu **kanalla** indirmek, kuyuyu hayvanla çevirmek.',yeni=1,**OVA,a=be(110,t='kanalcı'),b=ob('mgdeve',255,238,s=.9),c=al(400,c='#6a7a4a',t='bahçıvan'))),
 B('kartlar','Üç araç',
  F('**Noria**: akan suyun döndürdüğü tekerlek. Kenarındaki kovalar suyu yukarı alır, kanala döker. Bu, Córdoba’da Vâdilkebîr üstünde yeniden kurulmuş bir örnek.','noria',t='Su tekerleği',i='yükselt'),
  ZZ('Kanal','Arapça **es-sâkıye**, İspanyolcada bugün *acequia*. Yamaca eğimi az bir hendek kazılır; su kendi ağırlığıyla, pompasız kilometrelerce gider.'.replace('*acequia*','“acequia”'),i='taşı',**dict(DAG,zz=None),a=ob('enkanal',240,145)),
  ZZ('Yeni ürünler','Pirinç, şeker kamışı, pamuk, patlıcan, ıspanak, turunç, limon: çoğu sıcak ve sulak yer ister. Kanal olunca aynı tarla **yazın da** ekildi.',i='ek',**OVA,a=kt(90,120,'pirinç',110,56,'#fff',z1=18),b=kt(210,120,'patlıcan',110,56,'#dccbe6',z1=18),c=kt(330,120,'turunç',110,56,'#f6cf9a',z1=18),d=kt(150,190,'şeker kamışı',140,56,'#dcebc8',z1=18),e=kt(290,190,'pamuk',110,56,'#f4f4f4',z1=18))),
 A('Kavga çıkmasın diye',
  T('Kanal tek, tarla çok. Kural: su, ölçüyle değil **süreyle** paylaşılır. “Salı gün doğumundan öğleye senin.” Süre toprağının büyüklüğüne göredir. Kurak yılda herkesin süresi birlikte kısalır.',yeni=1,**OVA,a=al(110,t='su ağası'),b=kt(240,95,'sabah: Yusuf',150,42,'#fff',z1=17),e=kt(240,143,'öğle: Marta',150,42,'#fff',z1=17),f=kt(240,191,'ikindi: İshak',150,42,'#fff',z1=17),c=dict(kisi(390,238,c='#8a6a4a')))),
 dict(t='ensu',h='Bugün su nöbetini sen dağıt',tur=[
  dict(b='Kanal bugün **12 saat** akacak. Üç bahçe var. Her dönüme aynı su düşsün.',saat=12,tar=[['Yusuf',1,0],['Marta',2,0],['İshak',3,0]],ex='Toplam 6 dönüm, 12 saat: dönüm başına iki saat. Su kişiye değil **toprağa** verilir.'),
  dict(b='Kuraklık: su yalnız **9 saat** akıyor. Dört bahçe, yine eşit pay.',saat=9,tar=[['Yusuf',2,0],['Marta',4,0],['İshak',1,0],['Ömer',2,0]],ex='Kısıntı herkese aynı oranda. En çok toprağı olan en çok saati **kaybeder**; kimse susuz kalmaz.'),
  dict(b='Ömer’in bahçesi kanalın en ucunda: suyun **yarısı** yolda toprağa sızıyor. 12 saati paylaştır.',saat=12,tar=[['Yusuf',2,0],['Marta',2,0],['Ömer',1,.5]],ex='Bir dönüme iki dönümlük süre. Uçtakinin hakkı, **varan** suyla ölçülür. Kanalı temizlemek de bu yüzden ortak iştir.')]),
 A('Hâlâ toplanan mahkeme',
  F('Valencia, her perşembe öğlen, katedralin kapısı. Sekiz kanalın seçilmiş temsilcisi **su davalarına** bakar: sözlü, ücretsiz, tutanaksız. Kendi kanalının davasında temsilci oy vermez.','acequia'),
  T('Kökeni çoğunlukla halifelik çağına bağlanır; kesin belge yok. Kesin olan: 1238’de şehri alan kral, su düzenini “**eskiden nasılsa öyle**” sürdürdü. 2009’dan beri UNESCO listesinde.',yeni=1,**KGD,a=ob('belge',240,140,w=140,h=170,t='1238',z1=24))),
 tani('Su yargıcı',
  q3('Bir çiftçi kendi nöbetinde suyu **satıp** toprağını kuru bıraktı. Kural “su toprağındır” diyor. Karar?',dict(**OVA,a=al(120,t='yargıç'),b=dict(kisi(330,238,c='#8a6a4a',t='çiftçi'))),['Ceza öder, su sıradakine geçer','Haklıdır, nöbetindeki su onun malıdır','Toprağına da el konur'],'Valencia’da su topraktan **ayrı satılmaz**. Kimi başka vadilerde ise açık artırmayla satılırdı; her kanalın kendi kuralı vardı.',['','Süre onun, su değil.','Ceza, zararla ölçülür.']),
  q3('Kanalın başındaki çiftçi “su **benim** toprağımdan geçiyor, önce ben alırım” diyor. Uymazsa en çok kim zarar görür?',dict(**OVA,a=dict(kisi(110,238,c='#8a6a4a',t='kanal başı')),o=ok(160,190,320,190,c='#2f6f9a'),b=dict(kisi(380,238,c='#6a7a8a',t='kanal ucu',yuz='uzgun'))),['En uçtaki bahçe','Şehirdeki su satıcısı','Kendi komşusu'],'Baştaki herkes biraz fazla alırsa uca hiçbir şey **varmaz**. Uçtakiler giderse kanalı temizleyecek el de azalır; sonunda baştaki de kaybeder.',['','O suyu ırmaktan alır.','Komşusu da kanalın başına yakın.'])),tag='Yap')

# ───────── 8
halife=D('halife','929: ikinci bir halife',10,
 A('Dağdaki isyancı',
  KP('912 · emir III. Abdurrahman','sofra ve bahçe\nzengin','ülkenin yarısı\nsöz dinlemiyor','21 yaşında tahta çıktığında kendi vergisini toplayamayan bir ülke buldu. En büyük dert: Málaga dağlarında **kırk yıldır** direnen bir kale.'),
  M('Kalenin beyi **İbn Hafsûn**, din değiştirmiş yerli bir aileden geliyordu; “Araplar sizi eziyor” diyerek taraftar topladı, sonunda Hıristiyan oldu. Bobastro 928’de düştü.',37.3,-4.6,420,goster='bob kur sev mal')),
 A('Neden şimdi halife?',
  M('Güneyden yeni bir tehlike yükseldi. 909’da Tunus’ta **Fâtımîler** kendi halifelerini ilan etti. Artık “tek halife” sözü zaten bozulmuştu.',36,8,4200,bolge='hal fat',lej='hal fat',goster='kur kayr'),
  T('16 Ocak 929 cuma günü camilerde okundu: Abdurrahman artık **halife**. Altın para bastırdı; altın yalnız halifenin hakkıydı.',yeni=1,**SAR,a=al(150,c='#7a2f4a',sc='#f0e2b0',t='III. Abdurrahman'),b=ob('enpara',330,140,boy=56)),
  F('Onun gümüş dirhemi. Yazı var, **resim yok**: bir yüzünde hükümdarın adı ve unvanı, öbüründe inanç cümlesi. Para, her cebe giren duyuruydu.','abd3')),
 B('zaman','Bir elçinin gözünden saray',
  F('936’da şehrin beş kilometre batısında, yamaçta üç basamaklı yeni bir saray kenti: **Medînetü’z-Zehrâ**. En üstte halife, ortada divan, altta çarşı ve cami.','zehra',t='Kent',i='üç basamak'),
  ZZ('Yol','Elçiler kapıdan kapıya bekletilir, iki sıra askerin arasından geçirilirdi. Bir anlatıya göre salonda **cıva** dolu bir havuz vardı; sallanınca ışık duvarlarda koşardı.',i='bekletmek',**SAR,a=hs(90,t='elçi'),b=al(210,c='#5a3a4a'),c=al(270,c='#5a3a4a'),d=al(330,c='#5a3a4a'),e=al(390,c='#5a3a4a')),
  ZZ('Armağan','Bizans imparatoru 949 dolayında resimli bir **bitki ve ilaç kitabı** yolladı: Dioskorides. Yunanca okuyan yoktu; bir keşiş getirtildi. Yahudi hekim **Hasdây**, onunla birlikte çevirdi.',i='kitap',**SAR,a=al(110,c='#4a4a7a',t='Hasdây'),b=ob('belge',240,150,w=100,h=130,t='bitkiler',z1=17),c=dict(kisi(370,238,c='#4a3a2a',sakal=1,t='keşiş'))),
  ZZ('León kralı Sancho','Tahtını yitiren kral çok **şişmandı**, ata binemiyordu. Büyükannesi kraliçe Toda onu Kurtuba’ya getirdi. Hasdây zayıflattı, halife asker verdi, tahtına döndü.',i='hasta kral',**SAR,a=al(110,c='#4a4a7a',t='Hasdây'),b=hr(240,t='Sancho'),c=dict(kisi(370,238,kad=1,c='#6a3f5a',t='Toda')))),
 tani('Sarayın dili',
  q3('Elçiyi saatlerce bekletip bin askerin arasından geçirmek ne işe yarar?',dict(**SAR,a=hs(100,t='elçi'),b=al(260,c='#5a3a4a'),c=al(330,c='#5a3a4a'),d=al(400,c='#5a3a4a')),['Savaşmadan güç gösterir','Elçiyi kızdırıp savaş çıkarır','Hazırlık için zaman kazandırır'],'Elçi gördüğünü kralına anlatır. Bir tören, bir seferden **ucuzdur**; León ve Navarra yıllarca vergi yolladı.',['','Armağanlarla uğurlanırlardı.','Hazırlık aylar önce biterdi.']),
  q3('İki ayrı halife varken sıradan bir tüccar bunu en çok **nerede** hisseder?',dict(**OVA,a=al(130,c='#a86a3a',t='tüccar'),b=ob('dukkan',330,238,ad='ÇARŞI',c='#5a7a5a',s=.8)),['Cuma duasında ve parada','Günlük namaz saatlerinde','Konuştuğu dilde'],'Hükümdar olduğunun iki işareti: **hutbede** adın okunur, **parada** adın yazar. Bağdat’ın adı ikisinden de silindi.',['','Namaz vakti güneşe göredir.','Dil değişmedi.'])))

# ───────── 9
sehir=D('sehir','Kurtuba’da bir gün',10,
 A('Bin yıl önce, yazın bir sabah',
  KP('970 · halife II. Hakem','güçlü baba\nöldü','kitap toplayan\noğul','II. Hakem halife olduğunda kırk altı yaşındaydı ve bir **kitap delisiydi**. Bugün onun başkentinde bir gün geçiriyorsun. Sen: Toledo’dan gelen genç bir kâğıt tüccarısın.'),
  T('Nüfusu kesin bilinmiyor; tahminler yüz binden birkaç yüz bine uzanır. Paris o yıllarda belki **yirmi bindi**. Sokaklar taş döşeli, geceleri bazılarında kandil yanıyor.',yeni=1,**KGD,a=cb(150,170,'Kurtuba','100 bin+',c=EN,w=90),b=cb(330,28,'Paris','≈20 bin',c=FR,w=90))),
 soh('Köprü başında bir satıcı','Süleyman','kitapçı',
  (['Kâğıt mı getirdin? İyi. Parşömen için bir **sürü** koyun gerekir, kâğıt için eski keten yeter.','Halifenin adamları Kahire’de, Bağdat’ta kitap kovalıyor.'],['Kütüphanesi ne kadar büyük?','“Dört yüz bin cilt” derler. Kimse **saymadı**; yalnız katalogu kırk dört defter diye anlatılır.'],['Kitapları kim çoğaltıyor?','Elle yazıcılar. Batı mahallesinde yüz yetmiş **kadın** yalnız Kur’an kopyalarmış, öyle yazıyorlar.']),
  (['Arkandaki dükkân Yahudi, yanındaki Hıristiyan. Üçümüz de **Arapça** pazarlık ederiz.'],['Hepiniz eşit misiniz?','Hayır. Müslüman olmayan **cizye** denen kişi vergisini öder, ibadet eder, mahkemesi ayrıdır; ama vali, yargıç olması zordur.'],['Hiç sorun çıkmaz mı?','850’lerde kırk sekiz Hıristiyan, İslam’a açıkça hakaret edip **idam** edildi. Kendi piskoposları bile durdurmaya çalışmıştı.'])),
 B('kartlar','O gün tanıştıkların',
  ZZ('Cerrah','**Zehrâvî** otuz ciltlik bir tıp kitabı yazıyor. Son cildinde iki yüze yakın aletin **çizimi** var: neşter, testere, forseps. Avrupa’da beş yüz yıl okutuldu.',i='Zehrâvî',**SAR,a=al(140,c='#f0ece0',t='Zehrâvî'),b=ob('belge',330,145,w=130,h=160,t='aletler',z1=20)),
  ZZ('Gökbilimci','Usturlap: yıldızın yüksekliğinden **saati** ve enlemi bulan pirinç alet. Kıbleyi, namaz vaktini, yıldız haritasını aynı alet verir.',i='usturlap',**GEC,a=al(130,c='#4a5a8a',t='gökbilimci',tc='#e8e0c8'),b=ob('enustur',330,150)),
  ZZ('Yazman','Saray yazıcısı **Lübnâ**: kaynaklar onu halifenin kâtibi, matematikçi ve şair diye anar. Bir cariye olarak doğmuştu.',i='Lübnâ',**SAR,a=dict(kisi(240,238,kad=1,c='#3f6a8a',t='Lübnâ')),b=ob('belge',380,160,w=90,h=120,t='katalog',z1=16))),
 tani('Bir arada yaşamak',
  q3('Bazıları bu çağa “**hoşgörü cenneti**” der, bazıları “baskı dönemi”. Gördüklerine göre hangisi daha doğru?',dict(**SAR,a=al(100),b=dict(kisi(210,238,c='#4a4a7a',sapka='kasket',sc='#2a2a3a')),c=dict(kisi(320,238,c='#8a6a4a')),d=dict(kisi(410,238,kad=1,c='#8a3f6a'))),['Eşitlik yok, yaşayacak yer var','Herkes her konuda birbirine tam eşit','Başka dinler tümüyle yasak'],'Kural eşitsizdi, çarşı ortaktı. Aynı yüzyılda Avrupa’nın çoğunda azınlığın **yasal yeri** yoktu. İki tek kelimelik yargı da gerçeği kesip atar.',['','Cizyeyi ve makamları hatırla.','Kilise ve havra açıktı.']),
  q3('Kâğıt, parşömenin yerini alınca **ilk** ne değişir?',dict(**KGD,a=kt(130,130,'parşömen:\n1 kitap = bir sürü',180,80,'#f0dcb8',z1=17),b=kt(350,130,'kâğıt:\npaçavradan',160,80,'#ffffff',z1=17)),['Kitap ucuzlar, okuyan artar','Kitaplar kısalır, konular daralır','Yazıcılar işsiz kalır'],'Malzeme ucuzlayınca yazıcıya **daha çok** iş çıkar. Kurtuba’nın kitap merakı, kâğıdın batıya ulaşmasıyla aynı yüzyıldadır.',['','Zehrâvî’ninki otuz cilt.','Tersine, iş arttı.'])))

# ───────── 10
cokus=D('cokus','Yirmi iki yılda çöküş',9,
 A('Çocuk halife, güçlü vezir',
  KP('976 · halife II. Hişâm, 11 yaşında','kitapsever baba\nöldü','tahtta çocuk,\nyanında vezir','Sarayda annesi Subh’un güvendiği bir memur yükseldi: **İbn Ebû Âmir**. Rakiplerini tek tek saf dışı bıraktı, halifeyi saraya kapattı, bir unvan aldı: **el-Mansûr**, “muzaffer”.'),
  M('Tahtta hakkı yoktu; hakkını **zaferle** üretti. 25 yılda elliden çok sefer. 997’de Santiago’yu yaktı, çanlarını tutsakların sırtında Kurtuba’ya taşıttı, camiye kandil yaptırdı.',40.5,-5.4,1300,goster='kur sant med zar',oklar='-4.9,38 -7,40.4 -8.4,42.7:#2f7d43:6|-4.4,38.2 -3,41 -1,42.5:#2f7d43:4|-4.2,38.1 -0.5,40.8 1.8,41.4:#2f7d43:4',bolge='hal leon navb bar',lejyer='sag',lej='hal leon navb bar')),
 A('Zaferin gizli faturası',
  T('Yerli askere güvenmedi; ordusunu Kuzey Afrika’dan gelen **ücretli Berberîler** ve kuzeyli paralı askerlerle doldurdu. Bağlılıkları ülkeye değil, maaşı verene.',yeni=1,**OVA,a=al(90,c='#7a2f4a',t='Mansûr'),b=be(220),c=be(300,c='#5a6a4a'),d=hs(390,t='paralı asker')),
  T('1002’de seferde öldü. Oğlu altı yıl idare etti. İkinci oğlu 1008’de daha ileri gitti: çocuksuz halifeye kendini **veliaht** yazdırdı. Ne Emevîler kabul etti ne halk.',yeni=1,**SAR,a=al(150,c='#6a5a4a',t='halife',yuz='uzgun'),b=al(330,sakal=0,c='#7a2f4a',t='ikinci oğul'))),
 kk('Kurtuba’da bir çarşı ağası','1009–1013',
  dict(z='Şubat 1009',b='İkinci oğul kuzeyde seferde. Bir Emevî şehzadesi sarayı bastı, kalabalık **Mansûr’un sarayını** yağmalıyor. Komşuların seni de çağırıyor.',a=dict(**GEC,a=al(130,c='#a86a3a',t='sen',tc='#e8e0c8'),b=al(280,yuz='kizgin'),c=dict(kisi(360,238,c='#8a6a4a',yuz='kizgin'))),
   o=[['Gidip payımı alırım','Eve altın getirdin. Ama ordu **maaşını** o saraydan alıyordu. Şimdi maaş yok, asker sokakta.'],['Dükkânımı kilitler, beklerim','Yağma üç gün sürdü. Ordunun hazinesi **halkın evlerine** dağıldı. Asıl dert şimdi başlıyor.']]),
  dict(z='1010',b='Yeni halife, Berberî askerleri şehirden kovdu; halk evlerini bastı. Onlar da kendi halifelerini seçip geri geliyor. Üstelik **Kastilya kontunu** da yanlarına almışlar.',a=dict(**OVA,a=al(110,c='#a86a3a',t='sen',tc='#1d1d22'),b=be(290,yuz='kizgin'),c=be(360,c='#5a6a4a',yuz='kizgin'),d=hs(430)),
   o=[['Surda nöbet tutarım','İki yıldan uzun kuşatma, veba ve açlık. 1013’te şehir yine **düştü**; Zehrâ çoktan kül olmuştu.','son','Surun içinde'],['Ailemi alıp Almería’ya giderim','Hekim, şair, zanaatkâr, binlercesi senin gibi gitti. Kurtuba’nın boşalan ustaları **küçük şehirleri** dolduracak.','son','Göç yolunda']]),
  ex='Yirmi iki yılda dokuz kadar halife değişti. 1031’de Kurtuba’nın ileri gelenleri makamı **kaldırdı**. Kimse yerine birini aramadı bile.'),
 tani('Neyin çöktüğünü bul',
  q3('Halifelik en geniş sefere çıktığı yıllardan **on yıl** sonra dağıldı. En iyi açıklama?',dict(**KGD,a=cb(120,160,'997','sefer',c=EN,w=80),b=cb(240,130,'1008','oğullar',c='#a9c08a',w=80),c=cb(360,24,'1031','halife yok',c='#c9826a',w=80)),['Güç makamda değil, tek kişideydi','Kuzeydeki krallıklar Kurtuba’yı aldı','Ülkenin parası kalmamıştı'],'Mansûr halifeyi boş bir **sembole** çevirdi. Kendi ölünce ne sembol kaldı ne güç; elde yalnız maaş bekleyen bir ordu vardı.',['','Kastilyalılar geldi, ama çağrılan paralı asker olarak.','Çarşı ve vergi yerindeydi; taifalar bununla zengin oldu.']),
  q3('Mansûr neden kendine **halife** demedi, unvanla yetindi?',dict(**SAR,a=al(150,c='#7a2f4a',t='Mansûr'),b=dict(ob('kisi',330,238,s=1.4,boy='cocuk',c='#6a5a4a',t='halife'))),['Soyu yetmezdi, isyan çıkardı','Bu makamı hiç istemiyordu','Bağdat ona izin vermedi'],'Halifeliğin gerekçesi **soydu**. Mansûr bunu bildi, gücü aldı ama adı aldı demedi. Oğlu bu çizgiyi aşınca üç ayda her şeyini yitirdi.',['','İstemek başka, göze almak başka.','Kurtuba, Bağdat’ı zaten tanımıyordu.'])))
