"""Japonya: samuraydan Sony'ye, birinci yarı: harita, yerler, adalar → 1877. japonya.py kullanır.
Beylikler bugünkü il sınırlarıyla, YAKLAŞIK gösterilir (jap_veri.py). Tartışmalı sayılar metinde öyle anılır."""
from ortak import *
import math
F=FF('jap-')
H=json.load(open(f'{KOK}/uret/veri/jap-harita.json',encoding='utf-8'))
TR=dict(MANC='Mançurya',PRK='Kuzey Kore',KOR='Güney Kore',TWN='Tayvan',CKUZ='Kuzey Çin',CORT='Orta Çin',CGUN='Güney Çin',CHN='Çin',SAHG='Güney Sahalin',KURIL='Kuriller',PHL='Filipinler',IDN='Endonezya',MYS='Malezya',MMR='Birmanya',THA='Tayland',VNM='Vietnam',RUS='Rusya',MNG='Moğolistan',Hokkaido='Hokkaido',Fukushima='Fukuşima',Hiroshima='Hiroşima',Nagasaki='Nagazaki',Kagoshima='Kagoşima',Yamaguchi='Yamaguçi',Aichi='Aiçi',Kochi='Koçi',Shizuoka='Şizuoka',Shimane='Şimane',Ishikawa='İşikava',Tochigi='Toçigi',Chiba='Çiba',Shiga='Şiga',Tokushima='Tokuşima',Kyoto='Kyoto',Osaka='Osaka',Hyogo='Hyogo',Oita='Oita')
for k,v in TR.items():
  if k in H['ilad']:H['ilad'][k][0]=v
TK='#b5554a';DIS='#6f93b8';YAK='#d3b45a';IMP='#c9574a'
def bl(ad,renk,il,x,y,lej=None): return dict(ad=ad,lej=lej or ad.replace('\n',' '),renk=renk,il=il,x=x,y=y)
KANTO='Tokyo Kanagawa Saitama Gunma Tochigi Chiba Ibaraki Yamanashi'
JAPON=' '.join(k for k in H['il'] if k[1:].islower())
H['bolge']=dict(
 tok=bl('Tokugawa\ntoprağı',TK,KANTO+' Shizuoka Nara Osaka Kyoto Nagasaki',139.4,36.2,'Tokugawa ailesi ve doğrudan toprağı'),
 yakin=bl('Yakın beyler',YAK,'Aichi Mie Shiga Fukui Gifu Nagano Wakayama Hyogo Yamagata Akita Kagawa Ehime Niigata',137.2,35.9,'Eski dostlar ve akrabalar'),
 dis=bl('Dış beyler',DIS,'Kagoshima Miyazaki Yamaguchi Kochi Saga Fukuoka Kumamoto Hiroshima Okayama Tottori Shimane Tokushima Ishikawa Toyama Miyagi Iwate Aomori Fukushima Oita',132,34.2,'Dış beyler (sonradan boyun eğenler)'),
 sat=bl('Satsuma','#8a5aa0','Kagoshima Miyazaki',130.9,31.9),cos=bl('Çoşu','#3f7f8a','Yamaguchi',131.5,34.2),tos=bl('Tosa','#6f9a4a','Kochi',133.4,33.5),hiz=bl('Hizen','#c98a3a','Saga',130.1,33.3),
 jap=bl('Japonya',IMP,JAPON,138.2,36.6),
 s1910=bl('İmparatorluk\n1910',IMP,JAPON+' TWN PRK KOR SAHG KURIL',138.2,36.6,'Japon İmparatorluğu, 1910'),
 s1933=bl('Mançurya','#d98a5a','MANC',125.5,45,'1931–32’de alınan Mançurya'),
 s1938=bl('Çin’de işgal','#dfa97a','CKUZ CORT CGUN',114.5,34,'Çin’de işgal edilen iller (kıyı ve demiryolları)'),
 s1942=bl('1941–42\nişgali','#e6c08f','VNM KHM LAO MMR MYS SGP IDN PHL TLS BRN GUM HKG PNG',113,4,'1941–42’de işgal edilenler'),
 s42t=bl('Tayland','#b9c79a','THA',101,15.5,'Müttefik Tayland'))
H['yazi']=[['Büyük\nOkyanus',147,34.5,900,6700,0,14,'su'],['Japon\nDenizi',134.6,39.6,500,3600,0,13,'su'],['Doğu Çin\nDenizi',125.8,29.6,700,5200,0,12,'su'],['Güney Çin\nDenizi',114.5,14.5,1800,6700,0,12,'su'],['Sarı\nDeniz',123.2,35.6,700,4200,0,12,'su'],['Ohotsk\nDenizi',148.5,47.6,1300,6700,0,12,'su'],['Kore',127.6,36.4,500,2400,0,12,'k']]
H['karada']=1
P=lambda la,lo:(round((lo-H['b0'])*H['kx']),round((H['e0']-la)*H['ky']))
YER={
'edo':('Edo','bugün Tokyo',35.685,139.753,'şogunun şehri','1590’da bataklık kıyısında bir balıkçı köyü; 1700’lerde bir milyon kişilik şehir.','sensoji'),
'tokyo':('Tokyo','Kanto ovası',35.685,139.753,'başkent','1868’e kadar adı Edo’ydu.','shibu'),
'kyoto':('Kyoto','Kansai',35.01,135.768,'imparatorun şehri','794’ten 1868’e imparatorun oturduğu yer.','gion'),
'osaka':('Osaka','Kansai',34.69,135.5,'pirinç borsası','Bütün beyliklerin pirinci burada satılırdı. Lakabı: ülkenin mutfağı.'),
'nagaz':('Nagazaki','Kyuşu',32.75,129.88,'tek açık kapı','İki yüz yıl Avrupa’ya açık tek liman. 9 Ağustos 1945’te ikinci atom bombası buraya atıldı.','oura'),
'hiro':('Hiroşima','Batı Honşu',34.39,132.45,'6 Ağustos 1945','İlk atom bombasının atıldığı şehir.','hiro'),
'fuji':('Fuji Dağı','Orta Honşu',35.36,138.73,'3.776 metre','Uyuyan bir yanardağ. Son patlaması 1707.','fuji'),
'himeji':('Himeji','Batı Honşu',34.84,134.69,'ak balıkçıl kalesi','1609’dan beri ayakta; hiç kuşatılmadı.','himeji'),
'tane':('Tanegaşima','Kyuşu’nun güneyi',30.6,130.98,'1543','Portekizlilerin tüfekle karaya çıktığı ada.'),
'nagas':('Nagaşino','Mikava',34.92,137.56,'1575','Çit ve tüfek savaşı.','nagas'),
'seki':('Sekigahara','dağ geçidi',35.37,136.47,'21 Ekim 1600','Ülkeyi 250 yıllığına belirleyen altı saat.','seki'),
'nikko':('Nikko','Kanto’nun kuzeyi',36.76,139.6,'Ieyasu’nun türbesi','Beylerin kendi parasıyla süslediği türbe.','nikko'),
'uraga':('Uraga','Edo körfezinin ağzı',35.24,139.72,'8 Temmuz 1853','Kara gemilerin demirlediği yer.'),
'yoko':('Yokohama','Edo’nun yanı',35.45,139.64,'1859’da liman','Yabancılara açılan balıkçı köyü. İpek buradan yüklendi.'),
'kago':('Kagoşima','Satsuma beyliği',31.6,130.55,'Satsuma','Saigo’nun şehri; 1877’de son savaşı burada verdi.'),
'hagi':('Hagi','Çoşu beyliği',34.41,131.4,'Çoşu','Meiji önderlerinin çoğu bu küçük kaleden çıktı.'),
'tomi':('Tomioka','Gunma',36.255,138.887,'1872','Devletin kurduğu örnek ipek fabrikası.','tomi'),
'sapp':('Sapporo','Hokkaido',43.06,141.35,'1869 sonrası','Ainu halkının toprağında, ızgara planlı yeni şehir.'),
'naha':('Naha','Ryukyu adaları, bugün Okinawa',26.21,127.68,'ayrı bir krallık','1879’a kadar kendi kralı vardı.'),
'tsus':('Tsuşima','Kore Boğazı',34.4,129.3,'1905','Kore’ye bakan ada. Baltık filosunun yolu burada bitti.','tsus'),
'seul':('Seul','Kore',37.55,126.99,'1910','İlhaktan sonra Japon valiliğinin merkezi.'),
'port':('Port Arthur','Liaodong',38.8,121.25,'1904','Rusların buz tutmayan limanı.'),
'nank':('Nankin','Çin’in o günkü başkenti',32.06,118.78,'Aralık 1937','Şehrin düşüşünden sonra haftalarca süren katliam.'),
'mukden':('Mukden','bugün Shenyang',41.8,123.43,'18 Eylül 1931','Demiryolunda bir patlama: Mançurya işgalinin bahanesi.'),
'pekin':('Pekin','Kuzey Çin',39.9,116.4,'Temmuz 1937','Marco Polo Köprüsü’ndeki çatışma büyük savaşa döndü.'),
'manila':('Manila','Filipinler',14.6,120.98,'1942','ABD yönetimindeki başkent.'),
'sing':('Singapur','Malaya',1.3,103.85,'Şubat 1942','İngiltere’nin “düşmez” kalesi 80 bin askerle teslim oldu.'),
'saipan':('Saipan','Mariana adaları',15.19,145.75,'1944','Düşünce uçaklar Tokyo’ya ulaşır oldu.'),
'okin':('Okinawa','Ryukyu adaları',26.5,127.95,'1945','Savaşın en kanlı kara muharebelerinden.'),
'palemb':('Palembang','Sumatra',-2.98,104.76,'petrol','Hollanda’nın petrol kuyuları: seferin asıl hedefi.'),
'toyota':('Toyota','Aiçi',35.08,137.16,'eski adı Koromo','Şirketin adını alan şehir.'),
'nagoya':('Nagoya','Aiçi',35.17,136.91,'sanayi','Dokuma tezgâhından arabaya.'),
'sendai':('Sendai','Tohoku',38.27,140.87,'11 Mart 2011','Tsunaminin vurduğu kıyı.','tsun'),
'fukus':('Fukuşima Daiichi','Tohoku kıyısı',37.42,141.03,'2011','Dalganın elektriğini kestiği nükleer santral.'),
'aizu':('Aizu','Kuzey Honşu',37.49,139.93,'1868','Şoguna sonuna kadar bağlı kalan beylik.'),
'kana':('Kanazava','Kaga beyliği',36.56,136.66,'bir milyon koku','Tokugawa’dan sonra en zengin beylik; dış bey.')}
SOL=set('himeji nagaz hagi osaka seki nank pekin seul nagoya hiro sing palemb kago fukus'.split())
Y={}
for k,q in YER.items():
  a,c=P(q[2],q[3]);r=dict(a=q[0],i=q[1],k='s',x=a,y=c,n=q[4],d=q[5])
  if k in SOL and k!='fukus':r['et']='sol'
  if len(q)>6:r['g']='jap-'+q[6]
  Y[k]=r
def kes(en,boy,km,o=1.0):   # harita çerçevesi veri sınırının dışına taşmasın
  d=km/222.6*.61*o;b=km/2/90*o;return round(max(-13+d,min(en,52-d)),2),round(max(97+b,min(boy,172-b)),2)
def M(b,en=37,boy=137,km=2100,t=None,i=None,yeni=0,z=None,**o):
  en,boy=kes(en,boy,km)
  a=dict(k='ghharita',x=240,y=145,en=en,boy=boy,km=km,goster='',sec='',bolge='',boya='',il='',irmak='',yaz='',cizgi='',oklar='',lej='',lejek='',lejyer='sol',boladi=1);a.update(o);r=dict(b=b,a=dict(m=a))
  if t:r['t']=t
  if i:r['i']=i
  if z:r['z']=z
  if yeni:r['yeni']=1
  return r
def MA_(*a,**k): return dict(m=M('',*a,**k)['a']['m'])
def gez(h,b,en,boy,km,yer,av=None,**k):
  r=dict(t='isgez',h=h,b=b,en=en,boy=boy,km=km,yer=yer.split(),**k)
  if av:r['av']=[dict(b=q[0],yer=q[1],ex=q[2],**(dict(ip=q[3]) if len(q)>3 else {})) for q in av]
  return r
def ilk(h,en,boy,km,*t,**k): return dict(t='ghil',h=h,en=en,boy=boy,km=km,tur=[dict(zip(('il','b','ex'),q)) for q in t],**k)
BAH=dict(zf=ob('fon',240,145,z=-9,c='#e6eed9'),zz=ob('zemin',240,238,z=-8,c='#a9bd85'))
DEN=dict(zf=ob('fon',240,145,z=-9,c='#dbe7ee'),zz=ob('kutu',240,235,z=-8,w=500,h=50,t='',c='#6f9fbd',cc='#6f9fbd'),zq=ob('zemin',240,246,z=-7,c='#b9a983'))
TAT=dict(zf=ob('fon',240,145,z=-9,c='#efe6cf'),zz=ob('zemin',240,240,z=-8,c='#c9b276'))
SEH=dict(zf=ob('fon',240,145,z=-9,c='#dfe5ea'),zz=ob('zemin',240,240,z=-8,c='#a9adb2'))
KGT=dict(zf=ob('fon',240,145,z=-9,c='#f3ead6'))
def sam(x,y=240,/,**k): return ob('jpsamuray',x,y,**k)
def koy(x,y=240,/,**k): return dict(kisi(x,y,**dict(dict(c='#7a6a4a',sapka='kalpak',sc='#c9a96a',yuz='duz'),**k)))
def bey(x,y=240,/,**k): return dict(kisi(x,y,**dict(dict(c='#2f4a6a',yuz='duz',sac='#1d1d22'),**k)))
def bat(x,y=240,/,**k): return dict(kisi(x,y,**dict(dict(c='#26304a',ceket=1,sapka='silindir',yuz='duz'),**k)))
def res(n,w=420,**k): return dict(k='resim',x=240,y=145,n='jap-'+n,w=w,cer=1,**k)

# ───────── 1
ada=D('ada','Dört ada, bir dağ',10,
 A('Kıyıdan bakmak',
  M('Japonya haritada küçük durur, ama kuzeyden güneye **3.000 kilometredir**: bir ucunda kar festivali, öbür ucunda mercan. Dört büyük ada, binlerce küçük ada.',36,136,3300,bolge='jap',yaz='Hokkaido@142.8,43.4|Honşu@138.4,37.0|Şikoku@133.6,33.6|Kyuşu@130.9,32.4',boladi=0),
  M('Ülkenin dörtte üçü **dağ**. Pirinç yetişen ve şehir kurulan düzlük az; insanlar kıyıdaki birkaç ovaya sıkışır. En büyüğü **Kanto**: bugünkü Tokyo.',36,138,1100,goster='edo osaka nagoya',il='Tokyo Saitama Chiba Ibaraki',ilk='#e0a04a',yaz='Kanto ovası@139.9,36.3'),
  M('Kore 200 kilometre ötede. Yazı, pirinç, Budizm oradan geldi. Ama 200 kilometre deniz, bir ordu için uzun yoldur: Japonya’ya **1945’e kadar** hiçbir ordu yerleşemedi.',35,130,1500,goster='nagaz tsus seul',cizgi='129,35.1 129.3,34.4 130.3,33.6:#b5302a:4:1')),
 gez('Haritada dolaş','Bu kursun yolu dokuz yerden geçecek. Noktalara dokun, sonra sorulanı bul.',35.6,135.6,1500,'edo kyoto osaka nagaz hiro fuji himeji sapp kago',
  [('İmparator bin yıl **burada** oturdu, ama ülkeyi çoğu zaman başkası yönetti.','kyoto','794’ten 1868’e. Asıl güç silah kimdeyse ondaydı.'),
   ('Avrupalı tüccarın iki yüz yıl ayak basabildiği **tek liman**.','nagaz','Nagazaki, batı ucunda. Neden tek olduğunu yedinci derste göreceksin.'),
   ('Bugün 37 milyonluk bir şehir bölgesinin ortası. Eski adı **Edo**.','edo','Dünyanın en kalabalık şehir bölgelerinden.')]),
 A('Sallanan ülke',
  T('Dört yer kabuğu levhası Japonya’nın altında buluşur. Dünyadaki büyük depremlerin yaklaşık **beşte biri** burada olur. Ev hafif ve ahşap yapılır: yıkılır, ama öldürmez; yalnız **yangın** korkutur.',**BAH,a=ob('ev',150,238,c='#c9a26a',cc='#46505a'),b=ob('ev',250,238,c='#c9a26a',cc='#46505a'),c=ob('jptorii',370,238,s=.9)),
  F('**Fuji** uyuyan bir yanardağ; son kez 1707’de patladı. Ressamlar onu her pencereden çizdi. Birazdan sen de basacaksın.','fuji')),
 tani('Coğrafya ne yaptırır?',
  q3('Ülkenin dörtte üçü dağ, düzlük az, yağmur bol. Hangi ürün **bütün düzeni** kurar?',dict(a=dict(k='resim',x=240,y=145,n='jap-pirinc',w=420,cer=1)),['Sulu tarlada pirinç','Geniş çayırda koyun','Kuru tarlada pamuk'],'Az yerden çok kalori. Ama kanal ve bent **birlikte** yapılır: köy işbirliği ister. Beylerin zenginliği de pirinçle ölçülecek.',['','Çayır yok; dağ yamacı dik.','Yağmur fazla, tarla küçük.']),
  q3('Demir ve petrol yok denecek kadar az. 1900’lerden sonra bu neye yol açar?',dict(**MA_(30,128,4200,bolge='jap')),['Hammaddeyi dışarıda aramaya','Sanayiden vazgeçmeye','Yalnız odunla çalışmaya'],'İki yol var: **ticaret** ya da **el koyma**. Kursun ikinci yarısı bu iki yolun hikâyesi.',['','Tam tersi oldu.','Çelik odunla sınırlı kalır.'])),tag='Öğren')

# ───────── 2
samuray=D('samuray','Samuray kimdi?',9,
 A('Hizmet eden',
  F('**Samuray** “hizmet eden” demek. Saraylılar başkentte şiir yazarken taşrada toprağı koruyan silahlı ailelerdi. İlk silahları kılıç değil **at üstünde yaydı**.','samu'),
  T('1185’te bu ailelerden biri ülkenin gerçek yönetimini aldı; önderine **şogun** (başkomutan) dendi. İmparator Kyoto’da kaldı: kutsal, saygın ve **güçsüz**.',yeni=1,**TAT,a=dict(bey(110,c='#e8e2d0'),t='imparator'),b=sam(240,t='şogun'),c=sam(370,c='#2f4a6a',t='bey')),
  T('Beylere **daimyo** denir: “büyük ad”. Daimyonun samurayları, samurayın pirinci vardır. Ücret parayla değil pirinçle ödenir; ölçüsü **koku**: bir kişinin bir yılda yediği, yaklaşık 150 kilo.',yeni=1,**TAT,a=ob('jpcuval',150,238,n=6,t='1 koku ≈ 150 kg'),b=bey(340,t='bir yıl doyar'))),
 B('soru','Filmler ne kadar doğru?',
  ZZ('Hep kılıçla mı savaşırlardı?','Hayır. Önce yay, sonra **mızrak**, 1543’ten sonra tüfek. Kılıç, yakında kalınca çekilen son silahtı; barış yıllarında **simgeye** dönüştü.',**BAH,a=sam(130,yay=1,kilic=0),b=sam(240,mizrak=1,c='#2f4a6a'),c=sam(350,tufek=1,c='#5a6a3a')),
  ZZ('Ölümüne sadık mıydılar?','İç savaş yıllarında taraf değiştirmek **sıradandı**. Sadakat öğüdü en çok, savaşın olmadığı yüzyıllarda yazıldı: ihtiyaç duyulan şey öğütlenir.',**TAT,a=sam(170),b=ob('ok',220,170,x2=290,y2=170,w=5,iki=1),c=sam(340,c='#2f4a6a')),
  ZZ('Kadınlar?','Samuray ailesinin kadını **naginata** (uzun saplı kılıç) öğrenir, bey seferdeyken kaleyi yönetirdi. 1868’de Aizu’da kadınlardan bir birlik kendi isteğiyle savaştı.',**TAT,a=dict(kisi(200,240,kad=1,c='#7a3a5a',uzun=1,sac='#1d1d22')),b=ob('cizgi',232,240,x2=232,y2=110,c='#6b4a2a',w=5),c=ob('cizgi',232,110,x2=246,y2=78,c='#b9c4cc',w=9)),
  ZZ('Ninja var mıydı?','Casus vardı, adı **şinobi**. Kara tulum ise tiyatrodan: sahnede dekor taşıyan “görünmez” işçinin kıyafeti.',**TAT,a=kisi(190,240,c='#1d1d22',pc='#1d1d22',sapka='esarp',sc='#1d1d22',yuz='duz',t='sahnede'),b=koy(300,t='gerçekte'))),
 A('Yüz yıl savaş',
  M('1467’de iki aile şogunluk için savaştı, Kyoto yandı. Merkez çöktü; her kale kendi başına kaldı. Bu döneme **Sengoku**, “savaşan ülkeler” çağı denir. Yüz elli kadar bey, birbirine karşı.',35.4,135.8,1300,goster='kyoto edo osaka nagaz hagi kago kana sendai',bolge='jap',boladi=0),
  T('Bir köylünün oğlu genel komutan, bir yağ satıcısı bey olabiliyordu. “**Aşağıdaki yukarıdakini devirir**” diye bir söz çıktı. Tam o sırada güneyden bir gemi geldi.',yeni=1,**DEN,a=ob('gemi',240,232,s=1.3))),
 tani('Kimin gücü var?',
  q3('1500’lerdesin. Ülkede **bir imparator, bir şogun, yüz elli bey** var. Pirincini kim toplar?',dict(**TAT,a=dict(bey(110,c='#e8e2d0'),t='imparator'),b=sam(240,t='şogun'),c=sam(370,c='#2f4a6a',t='bey')),['En yakın kaledeki bey','Kyoto’daki imparator','Merkezdeki şogun'],'Unvan yukarıda, **kale** aşağıda. Ülkeyi birleştirmek isteyen, kaleleri tek tek almak zorunda.',['','Onun ambarı boşalmış durumda.','1467’den sonra sözü kendi kapısında biter.']),
  q3('Bir bey “benim toprağım **50.000 koku**” diyor. Ne demek?',dict(**TAT,a=ob('jpcuval',240,238,n=10)),['50.000 kişiyi doyuracak pirinç','50.000 kilo gümüş','50.000 askerlik ordu'],'Zenginlik doyurduğun ağızla ölçülür. Beylik sayılmak için eşik sonradan **10.000 koku** olacak.',['','Pirinç ölçüsü, para değil.','Aşağı yukarı 40 kokuya bir savaşçı düşerdi.'])),tag='Öğren')

# ───────── 3
tufek=D('tufek','Tanegaşima’dan çıkan ses',9,
 A('İki silah, bir servet',
  M('**1543**. Fırtına bir Çin gemisini Kyuşu’nun güneyindeki Tanegaşima adasına atıyor. İçinde üç Portekizli ve ellerinde ateş püskürten demir borular var.',31.4,131,700,goster='kago',sec='tane'),
  T('Adanın genç beyi iki tüfeğe **servet** ödüyor ve demircisine veriyor: “Aynısını yap.” Usta namlunun arkasını kapatmayı çözemiyor; ertesi yıl gelen bir Portekizli demirciden **vidayı** öğreniyor.',yeni=1,**TAT,a=sam(140),b=koy(330,c='#5a4a3a',t='demirci'),c=ob('cizgi',210,170,x2=280,y2=160,c='#5a3a20',w=8)),
  T('Otuz yıl içinde Japonya’da **on binlerce** tüfek vardı. Kılıç ustalarının ülkesinde demir işçiliği zaten hazırdı. Öğrenip daha çoğunu yapmak: bu kursta çok göreceğin bir alışkanlık.',yeni=1,**BAH,a=sam(100,tufek=1),b=sam(210,tufek=1,c='#2f4a6a'),c=sam(320,tufek=1,c='#5a6a3a'))),
 A('Nagaşino, 1575',
  F('Sen **Oda Nobunaga’nın** tüfekçi komutanısın. Karşında ülkenin en ünlü süvarisi, Takeda ailesi. Irmak kenarında ahşap **çit** dikiyorsun.','nagas'),
  T('Tüfeğin iki derdi var: 50 metreden ötede **zırhı** delemez ve doldurmak **yarım dakika** sürer. O yarım dakikada at 200 metreden fazla koşar.',yeni=1,**BAH,a=ob('jpcit',170,238,w=150),b=sam(90,tufek=1,s=.9),c=ob('at',390,238,ters=1))),
 dict(t='jptufek',h='Çitin arkası',tur=[
  dict(dalga=2,ara=18,b='300 tüfeğin var. Süvari **iki dalga**, 18 saniye arayla geliyor. Tüfekçileri kaç sıraya böleceksin, kaç metreden ateş?',ex='Hepsi birden atarsa ilk dalga biter, ikinci **boş namlulara** girer. Sıra, tüfeği hızlandırmaz; boşluğu kapatır.'),
  dict(dalga=5,ara=12,b='Bu kez **beş dalga**, 12 saniyede bir. Sıraları ve mesafeyi yeniden ayarla.',ex='Üç sıra, 35 metreden yakın. Atlar gözünün içine bakarken **beklemek** gerekiyor; zor olan nişan değil, sinir.')]),
 A('Efsane mi?',
  F('“Üç bin tüfek, üç sıra, nöbetleşe ateş” anlatısı çok ünlüdür. Bugün tarihçiler sayıyı da dönüşümlü atışı da **tartışıyor**. Üzerinde anlaşılan şey daha sade: **çit, çamur ve çok tüfek**.','tane'),
  T('Kazanılan bir başka şey: ucuz köylü asker (**aşigaru**) üç haftada tüfekçi olur, samuray yirmi yılda yetişir. Savaş artık soya değil **sayıya** bakıyordu.',yeni=1,**BAH,a=koy(120,sapka='migfer',sc='#3a3a40',t='3 hafta'),b=sam(330,t='20 yıl'))),
 tani('Çitin dersi',
  q3('Takeda yağmurlu bir günü beklese ne değişirdi?',dict(**DEN,a=sam(160,tufek=1),b=yazi(330,150,'🌧️',80)),['Islak barut ateş almazdı','Atlar daha hızlı koşardı','Çit suda erirdi'],'Fitilli tüfeğin en büyük düşmanı **su**. Nobunaga’nın adamları fitili ve barutu yağlı örtüyle korumayı öğrendi.',['','Çamurda at yavaşlar.','Kütük birkaç yıl dayanır.']),
  q3('Tüfek kimin işine **en çok** yarar?',dict(**BAH,a=koy(150),b=sam(330)),['Çok köylü toplayabilen büyük beyin','Tek başına dövüşen ünlü samurayın','Dağ başındaki küçük beyin'],'Barut, kurşun ve kalabalık para ister. Küçük kaleler yutulur; geriye birkaç **dev** kalır. Birleşme bundan sonra hızlanır.',['','Bir kurşun, yirmi yıllık eğitimi bitirir.','Barutu alacak limanı yok.'])),tag='Yap')

# ───────── 4
uclu=D('uclu','Üç adam, bir kuş',10,
 A('Ötmeyen guguk kuşu',
  T('Japon çocukları üç birleştiriciyi bir şiirle ezberler: “**Kuş ötmüyorsa…**”',**BAH,a=yazi(240,160,'🐦',90)),
  F('**Nobunaga**: “…öldür.” Üçte birini aldı, manastırları yaktı, tüfeği ve serbest pazarı kullandı. 1582’de kendi komutanının baskınında, yanan bir tapınakta öldü.','nobu'),
  F('**Hideyoshi**: “…öttür.” Bir köylü askerin oğlu; ülkeyi 1590’da birleştirdi. Sonra kapıyı ardından kapattı: köylünün **kılıcını topladı**, kimse sınıfını değiştiremeyecek dedi.','hide'),
  F('**Ieyasu**: “…ötmesini bekle.” Çocukluğu rehinelikte geçti. İkisi de ölünceye kadar bekledi, sonra bir sabah her şeyini ortaya koydu.','ieya')),
 A('Kore’ye iki sefer',
  M('Hideyoshi’nin birleşmiş ama işsiz kalmış bir ordusu vardı. 1592 ve 1597’de Kore’ye saldırdı. Kore donanması ve Çin ordusu durdurdu; savaş Kore’yi **harap etti**.',36,129,1400,goster='seul nagaz tsus',oklar='130,33.7 129.2,34.6 128.4,36 127,37.4:#b5302a:6'),
  T('Hideyoshi 1598’de ölünce ordu döndü. Geriye beş yaşında bir oğul ve ona bakacağına yemin etmiş **beş büyük bey** kaldı. En güçlüsü Ieyasu’ydu. Yemin iki yıl dayandı.',yeni=1,**TAT,a=dict(ob('kisi',120,238,s=1.4,boy='cocuk',c='#c9a24a')),b=sam(230,s=.9),c=sam(300,s=.9,c='#2f4a6a'),d=sam(370,s=.9,c='#5a6a3a'))),
 kk('Tokugawa Ieyasu, 57 yaşında','Sekigahara sabahı',
  dict(z='21 Ekim 1600, sis',b='Dağ geçidinde karşı karşıya iki ordu, toplam **150 bin** kişi. Düşman tepeleri tutmuş; seni çevirebilir. Ama tepedeki genç bey **Kobayakawa** gizlice sana söz verdi.',a=dict(m=M('',35.37,136.6,260,sec='seki',goster='kyoto nagoya')['a']['m']),
   o=[['Saldırıyı başlatırım','Sis kalkarken çarpışma başladı. Saatler geçiyor, kimse üstün değil.'],['Beklerim, onlar insin','Kuş ötene kadar beklemek güzel; ama tepeler onların ve öğlen güneşi sana karşı.']]),
  dict(z='Öğle',b='Kobayakawa **15 bin** adamıyla tepede kımıldamıyor. İki taraf da ona işaret yakıyor.',a=dict(m=None,**BAH,a=sam(130),b=ob('dag',360,238,s=1.2),c=yazi(360,90,'?',50,K)),
   o=[['Onun tepesine ateş açtırırım','Genç bey irkildi ve kararını verdi: yamaçtan **eski dostlarının** üstüne indi. İki saat sonra savaş bitmişti.','son','Tarihte olan'],['Elçi yollar, rica ederim','Elçi yolda; düşman da elçi yollamış. Kararsız adama **soru** değil, baskı karar verdirir.','son','Akşama kadar beklenen elçi']]),
  ex='Tepeye ateş açtırdığı anlatılır; tarihçiler ayrıntıda anlaşamıyor. Sonuç belli: savaş meydanından önce **mektuplarda** kazanıldı.'),
 A('Kazananın haritası',
  M('Ieyasu 1603’te şogun oldu. Kazananlara toprağı **uzaklığa göre** dağıttı: eski dostlar yolların üstüne, sonradan boyun eğenler (**dış beyler**) uçlara. Haritayı iyi oku; 268 yıl sonra yine lazım olacak.',35.6,135.8,1500,bolge='tok yakin dis',lej='tok yakin dis',boladi=0,goster='edo kyoto seki')),
 tani('Kimi nereye?',
  q3('Sen Ieyasu’sun. Savaşta karşına geçmiş, hâlâ zengin bir bey var: **Satsuma**. Nereye koyarsın?',dict(**MA_(35.6,135.8,1500,bolge='tok yakin dis',boladi=0,goster='edo')),['Edo’ya en uzak uçta bırakırım','Edo’nun hemen yanına alırım','Kyoto’ya, imparatorun yanına'],'Güneybatı ucu: ordusunun gelmesi haftalar sürer. Ama uzaktaki bey **gözden de uzaktır**; gemi yapar, silah alır…',['','Yatak odanın yanına düşman koymazsın.','İmparatorla birleşirse işin biter.']),
  q3('Hideyoshi köylünün kılıcını toplarken “eriteceğiz, büyük Buda heykeline **çivi** olacak” dedi. Asıl sonuç?',dict(**TAT,a=koy(150),b=ob('cizgi',220,200,x2=300,y2=150,c='#b9c4cc',w=8)),['Ayaklanacak silah kalmadı','Demir ucuzladı','Köylü samuray oldu'],'Kendi çıktığı merdiveni kaldırdı. Asker ile çiftçi artık **iki ayrı doğum**.',['','Çivi az tutar.','Tam tersi: yol kapandı.'])),tag='Yap')

# ───────── 5
beylik=D('beylik','Bir yıl Edo’da, bir yıl evde',10,
 A('Rehine düzeni',
  T('Artık 260 dolayında bey var ve savaş yok. Bir şogun 260 orduyu nasıl uyutur? Cevap bir **yol**: her bey bir yıl kendi toprağında, bir yıl Edo’da yaşayacak. Eşi ve vârisi ise **hep Edo’da**.',**TAT,a=sam(120),b=ob('ok',170,170,x2=300,y2=170,w=6,iki=1,c=K),c=ob('jpkale',380,238,s=.7)),
  F('Bu düzene **sankin-kotai**, “sırayla hizmet” denir; 1635’te kural oldu. Bayram günü Edo Kalesi’nin önü: yüzlerce beyin alayı, sıraya girmiş.','sankin'),
  T('Bey, yola yüzlerce, büyükse **iki bin** kişiyle çıkar: mızraklar, sandıklar, hizmetçiler. Bütçenin **yarısı ve fazlası** yola ve Edo’daki konağa gider. Savaşa ayıracak para kalmaz. Amaç da biraz buydu.',yeni=1,**BAH,a=ob('kalabalik',200,238,n=16,w=17,c='#3a3a42'),b=sam(400,mizrak=1))),
 dict(t='jpsankin',h='Beyliğin kasası',b='Orta boy bir beysin; yılda **100 pay** gelirin var, 38’i samuraylarının pirinci. Altı yıl sonra kasa eksiye düşmesin, itibarın **75**, gelirin **112** olsun.',ex='Şogun küçük alayı da **fazla** gösterişliyi de sevmezdi; kurallar adam sayısını sınırladı. Akıllı beyler kalanını bende, kâğıda, seramiğe yatırdı. Borçlananlar Osakalı tüccarın eline düştü.'),
 B('kartlar','İstenmeyen armağanlar',
  ZZ('Yollar','Yılda yüzlerce alay geçince beş ana yol, köprü, han ve ulak düzeni kuruldu.',i='1',**BAH,a=ob('kalabalik',240,238,n=20,w=18)),
  ZZ('Ortak dil','Her vâris Edo’da büyüdü: aynı tiyatro, aynı lehçe, aynı moda. 260 küçük ülke **birbirini tanıdı**.',i='2',**TAT,a=dict(ob('kisi',150,238,s=1.4,boy='cocuk',c='#2f4a6a')),b=dict(ob('kisi',240,238,s=1.4,boy='cocuk',c='#8a2c22')),c=dict(ob('kisi',330,238,s=1.4,boy='cocuk',c='#5a6a3a'))),
  ZZ('Tüccar','Pirinç paraya çevrilmeli, para Edo’ya taşınmalı: senet, kredi, borsa. En alt sayılan sınıf **en zengini** oldu.',i='3',**TAT,a=bey(170,c='#6a5a3a',t='tüccar'),b=ob('para',300,236,n=18)),
  F('Ieyasu’nun Nikko’daki türbesi. Süslemesini **beyler ödedi**: bir başka “gönüllü” gider. Üç maymun da bu türbenin ahır duvarındadır.','nikko','Türbe','4')),
 tani('Neden işe yaradı?',
  q3('Bir bey isyanı düşünüyor. Onu ilk ne durdurur?',dict(**TAT,a=sam(150),b=ob('balon',150,82,t='isyan mı?'),c=dict(kisi(330,240,kad=1,c='#7a3a5a',t='Edo’da'))),['Oğlu ve eşi Edo’da','Köylünün tüfeği','İmparatorun ordusu'],'Edo’nun kapılarında iki şey aranırdı: “giren tüfek, **çıkan kadın**.” İkisi de isyanın habercisiydi.',['','Silahlar toplandı.','Ordusu yok.']),
  q3('Yolcu sayısı arttıkça **köylüye** ne olur?',dict(**BAH,a=koy(120),b=ob('at',240,238),c=ob('kalabalik',390,238,n=8)),['At ve hamal vermek zorunda','Vergiden kurtulur','Tarlasına asker yerleşir'],'Yol köyleri alaylara at ve taşıyıcı çıkarır. Han sahibi zengin olur, hamal yorulur: aynı yol iki ayrı **gelir**.',['','Tersine, bir yük daha eklenir.','Asker geçer, kalmaz.'])),tag='Yap')

# ───────── 6
tokaido=D('tokaido','Elli üç durak',9,
 dict(t='isyol',h='Edo’dan Kyoto’ya yürümek',b='Yıl 1830. Edolu bir **kâğıt satıcısısın**; izin kâğıdını aldın, Kyoto’ya hacca gidiyorsun. 490 kilometre, iki hafta: **Tokaido**, doğu denizi yolu.',arac='yuru',km=230,ileri='Yürü',
  yol=[[139.774,35.684],[139.72,35.6],[139.62,35.45],[139.33,35.31],[139.15,35.25],[139.02,35.19],[138.9,35.11],[138.68,35.16],[138.5,35.05],[138.38,34.97],[138.17,34.83],[137.95,34.74],[137.72,34.71],[137.56,34.69],[137.38,34.77],[137.16,34.95],[136.98,35.08],[136.91,35.12],[136.69,35.06],[136.5,34.88],[136.34,34.89],[136.05,34.97],[135.96,35.02],[135.86,35.0],[135.771,35.009]],
  dur=[dict(k=[139.774,35.684],t='Nihonbaşi, Edo',b='Ülkenin **sıfır noktası**: bütün mesafeler bu köprüden ölçülür. Şafakta balık pazarının gürültüsünde yola çıkıyorsun. Sırtında hasır, belinde ufak para.'),
   dict(k=[139.02,35.19],t='Hakone kapısı',b='Dağ geçidinde **denetim**. İzin kâğıdın okunuyor. Kadın yolcuların saçına kadar bakılıyor: kılık değiştirmiş bir beyin eşi olabilir mi?'),
   dict(k=[138.68,35.16],t='Yoşivara',g='jap-fuji',b='**Fuji** bütün gün sağında; bir yerde yol kıvrılıyor, bir süre **solunda** kalıyor. Yolcular o noktayı birbirine gösterir.'),
   dict(k=[138.17,34.83],t='Oi ırmağı',b='Köprü yok, tekne de **yasak**: şogun Edo’ya ordu kolay gelmesin istiyor. Bir hamalın omzunda geçiyorsun. Su yükselirse günlerce handa beklersin.'),
   dict(k=[137.56,34.69],t='Arai',b='Gölün denize açıldığı yer; ikinci büyük denetim. Handa akşam yemeği: pilav, mercimek boyu balıklar ve **yılan balığı**. Yatak paylaşılıyor.'),
   dict(k=[136.91,35.12],t='Miya iskelesi',b='Yol burada denize giriyor: 27 kilometre **tekneyle** Kuvana’ya. Deniz tutan yolcular uzun yoldan dolaşır.'),
   dict(k=[136.34,34.89],t='Suzuka geçidi',b='Son dağ. Kar, eşkıya ve ucuz sandalet. Hasır sandalet üç günde dağılır; her durakta **yenisi** satılır.'),
   dict(k=[135.771,35.009],t='Sanjo köprüsü, Kyoto',g='jap-gion',b='On dördüncü gün. İmparatorun şehri: tapınaklar, dokumacılar, çay. Bir ömürlük hikâyen oldu. Bugün aynı yol trenle **iki saat on dakika**.')]),
 A('Yolu herkes biliyor',
  T('Köylünün yola çıkması yasak sayılırdı; ama **hac** için izin verilirdi. Bazı yıllar birkaç milyon kişi Ise tapınağına yürüdü. Çoğu dönüşte hiç de dindar olmayan şeyler anlattı.',**BAH,a=ob('jptorii',130,238),b=ob('kalabalik',320,238,n=12)),
  T('Ressam **Hiroşige** 1833’te elli üç durağı tek tek çizdi. Yola çıkamayan, baskıyı alıp duvarına astı: ilk **gezi kartpostalı**. O baskılar nasıl yapılıyordu? Üç ders sonra atölyeye gireceğiz.',yeni=1,**KGT,a=ob('jpdalga',240,145,w=380,bl='01234'))),
 tani('Yolun mantığı',
  q3('Oi ırmağına köprü yapılmamasını en çok kim **istemez**?',dict(**DEN,a=koy(150),b=bat(330,sapka='',c='#6a5a3a')),['Bekleyen yolcu ve tüccar','Omzuyla geçiren hamal','Edo’daki şogun'],'Hamalın ekmeği, hancının geliri ve şogunun güvenliği köprüsüzlükten yana. Bir **rahatsızlık** bazen bu yüzden yüzyıllarca kalır.',['','İşini kaybederdi.','Irmak onun hendeği.']),
  q3('Edo ile Osaka arasında **en acil mektup** kaç günde giderdi?',dict(**BAH,a=koy(240,adim=1)),['3–4 günde','14 günde','Aynı gün'],'Koşucular elden ele devreder, gece gündüz. Aynı haber için borsacılar daha hızlısını bulacak: **bayrak**.',['','O, yürüyen yolcunun süresi.','500 kilometre; tel yok.'])),tag='İzle')

# ───────── 7
kapali=D('kapali','Kapı aralık',9,
 A('Haç ve tüfek',
  T('Portekiz gemileri yalnız tüfek değil **rahip** de getirdi. 1600’e doğru üç yüz bin Japon Hristiyandı; bazı beyler de. Şogun soruyordu: bu insanlar bana mı bağlı, **Roma’ya mı**?',**DEN,a=ob('gemi',150,234,s=1.2),b=dict(kisi(320,234,c='#2b2b30')),c=yazi(320,90,'✝',44,G1)),
  M('1614’te Hristiyanlık yasaklandı, çok sayıda kişi öldürüldü. 1637’de **Şimabara’da** aç ve ağır vergili köylüler, çoğu Hristiyan, ayaklandı; kaleleri düşünce kırıldılar. 1639’da Portekizliler kovuldu.',32.8,130.3,420,goster='nagaz',yaz='Şimabara@130.35,32.62'),
  T('Japonların yurt dışına çıkması da yasaklandı: gidip dönen **ölümle** cezalandırılıyordu. Bu düzene sonradan **sakoku**, “zincirli ülke” dendi.',yeni=1,**DEN,a=ob('jptorii',240,238),b=ob('cizgi',200,190,x2=280,y2=190,c='#3a3a40',w=7))),
 A('Dört küçük kapı',
  M('Zincir tam kapalı değildi. **Nagazaki**: Hollandalı ve Çinli. **Tsuşima**: Kore. **Satsuma**: Ryukyu krallığı üstünden Çin. **Matsumae**: kuzeyde Ainu halkı.',36,135,2500,goster='nagaz tsus kago naha',yaz='Matsumae@140.1,41.4',oklar='125.5,31.5 129.6,32.6:#2f5a8a:5|128.7,35.6 129.2,34.7:#2f5a8a:5|128.2,27.5 130.1,31:#2f5a8a:5|142,43 140.6,41.9:#2f5a8a:5'),
  F('Hollandalılar misyoner getirmedi, o yüzden kaldı. Yerleri **Dejima**: 120 metreye 75 metre, yelpaze biçiminde yapay bir ada. Bir köprü, bir kapı, bir nöbetçi. Yılda bir iki gemi.','dejima')),
 kk('Dejima’daki Hollandalı doktor','Meraklı ziyaretçi',
  dict(z='1770’ler, akşam',b='Genç bir Japon hekim, tercümanla geldi. Elinde Hollandaca bir **anatomi atlası**: “Kitaplarımızdaki organlar bununla uyuşmuyor. Hangisi doğru?”',a=dict(**TAT,a=bat(140,sapka='fotr',sc='#3a3230',ceket=0,t='sen'),b=bey(330),c=ob('belge',240,130,w=70,h=90,t='anatomi',z1=13)),
   o=[['“Kesip bak” derim','1771’de Edo’da bir idamlının bedeni açıldı. Atlas, çizgi çizgi **doğruydu**.'],['“Bizim kitap doğrudur” derim','Başını salladı ama inanmadı. Haklı: kitap değil, **bakmak** ikna eder.']]),
  dict(z='Ertesi yıl',b='Hekim ve arkadaşları atlası çevirmeye başladı. Sözlük yok; “burun” sözcüğü için **bir gün** uğraşıyorlar.',a=dict(a=bey(120),b=bey(220,c='#5a6a3a'),c=bey(320,c='#7a3a5a')),
   o=[['Bildiğim sözcükleri yazıp veririm','1774’te *Kaitai Şinşo* basıldı: Batı tıbbının ilk tam çevirisi.'.replace('*',''),'son','Bilgi köprüden geçti'],['Kitabı geri isterim','Vermediler; yine çevirdiler, dört yılda.','son','Yine de geçti']]),
  ex='Bu işe **rangaku**, “Hollanda bilgisi” dendi: tıp, haritacılık, topçuluk. Kapı aralıktı ve aralıktan **kitap** giriyordu.'),
 tani('Kapalı mı?',
  q3('Şogun, dış ticareti neden **bütünüyle** kesmedi?',dict(**MA_(33.5,131,900,goster='nagaz kago')),['Gelir ve haber istiyordu','Donanması kapatmaya yetmedi','Hollandalılar izin vermedi'],'Dejima kaptanı her yıl dünyada olup biteni **rapor ederdi**. Edo, Fransız Devrimi’ni de Çin’in afyon savaşını da biliyordu.',['','Yasak iki yüzyıl tuttu.','Söz hakları yoktu.']),
  q3('Barış, kapalı kapı, kalabalık şehir. 1700’lerde Japonya’da **okuma yazma** nasıldı?',dict(**TAT,a=dict(ob('kisi',150,238,s=1.4,boy='cocuk')),b=dict(ob('kisi',240,238,s=1.4,boy='cocuk',c='#8a2c22')),c=bey(350)),['Avrupa’yla boy ölçüşecek kadar yaygın','Yalnız rahipler arasında','Bütünüyle yasak'],'Tapınak okullarında esnaf ve köylü çocuğu okudu. 1868’de erkeklerin **yüzde kırkı** kadarı okuyordu. Fabrika kurmak, okuyan işçiyle kolaydır.',['','Tüccar defter tutuyordu.','Tersine, bey okulları çoğaldı.'])),tag='Öğren')

# ───────── 8
pirinc=D('pirinc','Pirinçle ödenen maaş',9,
 A('Samurayın derdi',
  T('Sen küçük bir samuraysın. Maaşın yılda **40 koku** pirinç. Yemeğin var; ama ayakkabı, ilaç ve çocuğun okulu **gümüşle** satılıyor. Pirinci satman gerek.',**TAT,a=sam(120,s=.95),b=ob('jpcuval',250,238,n=6),c=ob('ok',310,190,x2=360,y2=190,w=5),d=ob('para',410,236,n=8)),
  T('Hasat bol olunca pirinç **ucuzlar**: çok doyarsın, az kazanırsın. Kıtlıkta fiyat fırlar, bu kez de beyin çuvalı eksik verir. Maaşın hep aynı, hayatın **dalgalı**.',yeni=1,**TAT,a=cb(130,110,'bol hasat','ucuz',c='#8fb06f'),b=cb(330,40,'bol hasat','gümüşün',c='#b9c4cc')),
  T('Fark borçla kapanır. Borcu veren **tüccar**. Kitaptaki sıralama samuray, çiftçi, zanaatkâr, tüccar diye gider; akşam yemeği ise tersinden.',yeni=1,**TAT,a=sam(120,s=.95),b=bey(330,c='#6a5a3a',t='tüccar'),c=ob('belge',225,160,w=60,h=76,t='borç',z1=14,muhur=1))),
 A('Dojima, 1730',
  M('Bütün beyler pirincini Osaka’daki ambarlara yollar. Ambar **makbuz** verir; makbuz elden ele dolaşır. Dojima ırmağının kıyısında tüccarlar her sabah bu kâğıtların fiyatını bağırır.',34.9,135.3,420,goster='osaka kyoto himeji',sec='osaka',oklar='133,34.2 135.2,34.6:#b85a00:5|136.4,36.4 135.8,34.9:#b85a00:5'),
  T('1730’da şogun bir yeniliğe izin verdi: **bugünden**, güzdeki pirincin fiyatında anlaşmak. Çuval ortada yok, söz var. Buna bugün **vadeli işlem** diyoruz; Dojima düzenli ilk örneklerinden.',yeni=1,**TAT,a=kt(130,140,'bugün:\n60 gümüş',150,80,'#fffdf2',z1=20),b=ob('ok',215,140,x2=285,y2=140,w=5),c=kt(370,140,'güzde:\nne olursa olsun',170,80,'#f2ddd0',z1=18))),
 dict(t='jppirinc',h='Beyliğin veznedarı',tur=[
  dict(n=1000,on=60,gider=48,b='Güzde 1000 çuval satacaksın; kışa **48 bin** gümüş gerek. Bugün Dojima güz pirincine **60** veriyor. Fiyat düşerse maaşlar ödenmez. Yüzde kaçını bugünden satarsın?',hal=[dict(ad='Fiyat düşer',f=35,u=1),dict(ad='Aynı kalır',f=60,u=1),dict(ad='Fiyat çıkar',f=85,u=1)],ex='En az **yarısı**. Çıkarsa biraz kazancı kaçırırsın; düşerse maaş **yine** ödenir. Vadeli satış zenginleşmek için değil, uyumak içindir.'),
  dict(n=1000,on=60,gider=46,b='Bu yıl hava kötü gidebilir: hasat **yüzde 70’te** kalırsa söz verdiğin çuvalı bile çıkaramazsın. Kışa **46 bin** gerek.',hal=[dict(ad='Bol hasat',f=35,u=1),dict(ad='Olağan',f=60,u=1),dict(ad='Kıtlık',f=90,u=.7)],ex='Yarı yarıya. Çok satarsan **kıtlıkta** eksik çuvalı pahalıdan alıp teslim edersin; az satarsan bollukta batarsın.')]),
 A('Bayrakla borsa',
  T('Fiyatı ilk öğrenen kazanır. Tüccarlar tepelere adam dikti; dürbünle bakıp **bayrakla** aktardılar. Osaka fiyatı 40 kilometre ötedeki Kyoto’ya **birkaç dakikada**, Hiroşima’ya yarım saatte vardı.',**BAH,a=ob('dag',110,238,s=1),b=koy(110,150,s=.7,el=1),c=ob('dag',370,238,s=1),d=koy(370,150,s=.7,el=1),e=ob('ok',160,110,x2=320,y2=110,w=4,c=K)),
  T('Fiyatı çizerken gün içi en yüksek ve en düşüğü bir **mumla** göstermek de Japon pirinç tüccarlarına bağlanır. Bugün borsa ekranlarındaki **mum grafik** onların çizimi.',yeni=1,**KGT,**{f'k{i}':ob('cubuk',90+i*50,210-h-12,h=w,w=22,c=c) for i,(h,w,c) in enumerate([(20,40,Yy),(45,30,Yy),(50,44,K),(30,36,K),(48,60,Yy),(84,34,Yy),(96,40,K)])},**{f'm{i}':ob('cizgi',90+i*50,210-h-w-24,x2=90+i*50,y2=210-h,c='#4a463e',w=2.5,z=-1) for i,(h,w) in enumerate([(20,40),(45,30),(50,44),(30,36),(48,60),(84,34),(96,40)])})),
 tani('Pirinç ve güç',
  q3('Şogun fiyatı **yükseltmek** istiyor, çünkü samurayın maaşı pirinç. Kim ayaklanır?',dict(**SEH,a=ob('kalabalik',240,238,n=14)),['Şehirde pirinci satın alan halk','Pirinci satan samuray','Ambardaki tüccar'],'1787’de Edo ve Osaka’da pirinççi dükkânları basıldı. Aynı fiyat birine maaş, öbürüne **ekmek**.',['','Eline daha çok gümüş geçer.','Elindeki mal değerlendi.']),
  q3('200 yıllık barışın sonunda beyliklerin çoğu **borçlu**. Bu neyi hazırlar?',dict(**TAT,a=sam(150,s=.95),b=ob('belge',260,160,w=60,h=76,t='borç',z1=14),c=ob('belge',330,160,w=60,h=76,t='borç',z1=14)),['Düzene bağlılığın zayıflamasını','Yeni bir fetih çağını','Tüccarın samuray olmasını'],'Aç samuray, onu aç bırakan düzeni **savunmaz**. Birkaç ders sonra devrimi bu alt rütbeli samuraylar yapacak.',['','Ordunun ayakkabısı bile yok.','Bazısı unvan satın aldı, ama düzeni bu yıkmadı.'])),tag='Yap')

# ───────── 9
baski=D('baski','Bir kâse erişte fiyatına',9,
 A('Bir milyonluk şehir',
  T('1720’lerde Edo’da **bir milyon** kişi yaşıyor: Londra ve Paris’ten kalabalık. Yarısı samuray, yarısı onlara çalışan şehirli. İnsan dışkısı bile gübre diye **satılıyor**; sokaklar bu yüzden Avrupa’nınkinden temiz.',**SEH,**{f'e{i}':ob('ev',70+i*85,238,s=.95,c='#c9a26a',cc='#46505a') for i in range(5)}),
  F('Akşam **kabuki**: abartılı makyaj, donup kalan pozlar, fanatik seyirci. Kadın rollerini de erkekler oynar; kadınlara 1629’da yasaklandı. Ünlü oyuncunun yüzü herkesin duvarında.','kabuki'),
  T('Duvardaki o resim **ukiyo-e**: “akıp giden dünyanın resmi”. Ağaç kalıpla basılır, binlerce çoğaltılır, aşağı yukarı bir **kâse erişte** fiyatına satılır. Müzelik değil, afişti.',yeni=1,**TAT,a=bey(140,c='#6a5a3a'),b=yazi(320,175,'🍜',90))),
 A('Dört kişilik resim',
  T('Resmi **çizen** bir kişi, tahtayı **oyan** başka, **basan** başka, parasını koyup satan **yayımcı** başka. Bizim bildiğimiz tek ad ressamınki.',**TAT,a=bey(80,t='çizer'),b=bey(185,c='#5a6a3a',t='oyar'),c=bey(290,c='#8a5a3a',t='basar'),d=bey(395,c='#6a5a3a',t='satar')),
  T('Her renge **ayrı** bir tahta. Kâğıt her birine sırayla bastırılır; bir milim kayarsa renk çizginin dışına taşar. Çözüm: tahtanın köşesine oyulan küçük bir **işaret**, adı kento.',yeni=1,**KGT,a=ob('jpdalga',125,145,w=210,bl='0'),b=ob('jpdalga',355,145,w=210,bl='03'))),
 dict(t='jpbaski',h='Dalgayı bas',b='Hokusai’nin 1831 dolayındaki dalgasından esinlenen beş tahta. Sıradaki **bloğu** seç, kaydırıp köşedeki işaretleri **üst üste** getir, bastır.',ex='Koyu mavi, Avrupa’dan yeni gelen **Prusya mavisi**: solmuyor ve ucuz. Hollandalıların kapısından giren bir boya, en ünlü Japon resminin rengi oldu.'),
 A('Dalga geri döndü',
  F('Asıl baskı. Ortadaki küçük üçgen Fuji; kayıklarda taze balık yetiştiren kürekçiler. Birkaç bin tane basıldı. Bugün ayakta kalanlar **milyonlarca dolara** satılıyor.','dalga'),
  T('1860’larda Avrupa’ya giden porselenlerin arası bu baskılarla **doldurulmuştu**. Paris’te ressamlar paketi açtı: düz renk, kesik kadraj, boş yer. Van Gogh ve Monet yüzlercesini topladı.',yeni=1,**KGT,a=ob('kutu',150,150,w=130,h=110,t='porselen',c='#d9b98a',z1=20),b=ob('ok',230,150,x2=300,y2=150,w=5),c=ob('jpdalga',385,150,w=150))),
 tani('Atölyede',
  q3('Baskıda **mavi** renk hep çizginin bir parmak sağına taşıyor. Kim, neyi düzeltir?',dict(**KGT,a=ob('jpdalga',240,145,w=380,bl='03')),['Basan, kâğıdı işarete oturtur','Ressam, deseni yeniden çizer','Yayımcı, başka mavi alır'],'Desen de boya da doğru; sorun **hizada**. Bir usta günde iki yüz kâğıdı milim şaşmadan oturtabilirdi.',['','Çizgi doğru yerde.','Renk değil, yer yanlış.']),
  q3('İlk iki yüz baskı daha **pahalıdır**. Neden?',dict(**TAT,a=ob('belge',160,150,w=90,h=110),b=ob('belge',320,150,w=90,h=110,c='#eee5cc')),['Tahta yeniyken çizgi keskindir','Ressam onları kendi boyar','Kâğıt sonra küçülür'],'Tahta aşındıkça ince çizgi kırılır, gökteki geçiş kaybolur. British Museum’daki dalgalar **aşınma izine** bakılarak sıralanıyor.',['','Ressam basıma karışmaz.','Kâğıt aynı.'])),tag='Yap')

# ───────── 10
kilic=D('kilic','Kum, ateş, su',10,
 A('Demiri kumdan',
  F('Japonya’da iyi demir cevheri azdı; ustalar **kum demirini** kil ocakta üç gün üç gece kömürle eritti. Çıkan çeliğin adı **tamahagane**. Karbonu yer yer farklı, elmas gibi parlak bir topak.','tama'),
  T('Topak dövülür, **katlanır**, yine dövülür. Her katlama katmanı ikiye katlar: on katlamada bin, on beşte otuz bin. Amaç gösteriş değil: karbonu **eşit dağıtmak**, cürufu atmak.',yeni=1,**KGT,**{f'k{i}':cb(60+i*60,170/(1.75**(6-i)),f'{i*2+3}',str(2**(i*2+3)) if i<5 else '',c='#8a8f96',w=42) for i in range(7)}),
  T('Sorun: sert çelik keskindir ama **kırılır**; yumuşak çelik esner ama **kesmez**. İkisini tek kılıçta istiyorsun. Sır, son bir saniyede: **su**.',yeni=1,**KGT,a=kt(130,130,'sert\nkeser, kırılır',180,90,'#dfe6ea',z1=20),b=kt(350,130,'yumuşak\nesner, kesmez',180,90,'#f2ddd0',z1=20))),
 dict(t='jpkilic',h='Suya daldır',b='Sırtını ve ağzını **kille** kaplayacaksın. Kalın kil yavaş soğutur, ince kil hızlı. Hızlı soğuyan sertleşir. Ocağı da doğru **renge** getir.',ex='Ağız birden soğudu: sert. Sırt yavaş soğudu: esnek. İkisi farklı küçüldüğü için kılıç **kendiliğinden kıvrıldı**. Ağızdaki dalgalı beyaz çizgi (hamon) iki çeliğin sınırı.'),
 A('Yedi yüz yıllık',
  F('14. yüzyıldan bir kılıç. Barış uzadıkça kılıç kınında kaldı ve **ruh** yüklendi: iki kılıç taşımak samuray olmanın işaretiydi. Kullanan yok, taşıyan çok.','kat')),
 A('Kırk yedi kişi',
  F('**1701**: Ako beyi, Edo Kalesi’nde kendisini aşağılayan bir saray görevlisine kılıç çekti; aynı gün intihara mahkûm edildi. Samurayları efendisiz kaldı: **ronin**. Kırk yedisi iki yıl sarhoş ve bezgin numarası yaptı.','ronin'),
  T('Bir kış gecesi görevlinin konağını basıp başını aldılar, efendilerinin mezarına koydular ve **teslim oldular**. Edo ikiye bölündü: kahraman mı, katil mi?',yeni=1,**GECE,**{f's{i}':sam(90+i*75,s=.85,c=c) for i,c in enumerate(['#3a3a44','#2f4a6a','#3a3a44','#2f4a6a','#3a3a44'])})),
 kk('Şogunun danışmanı','Kırk yediler ne olacak?',
  dict(z='1703 kışı',b='Sadakat öğretiyoruz; onlar sadakat gösterdi. Ama **izinsiz kan** döktüler. Şogun sana bakıyor.',a=dict(**TAT,a=bey(130,t='sen'),b=sam(330,t='şogun')),
   o=[['Affedelim, erdem ödüllenir','Yarın her kapıda biri “efendim için” diye kılıç çeker.'],['İdam edelim, kanun kanundur','Halk onları seviyor; darağacı seni küçültür.']]),
  dict(z='Üçüncü yol',b='Danışman **Ogyu Sorai** şöyle yazdı: “Yaptıkları onurlu, ama yasaya aykırı.” Ne önerirsin?',a=dict(),
   o=[['Onurlu ölüm: seppuku','Suçlu gibi asılmadılar, **samuray gibi** öldüler. Kanun da korundu, onur da. Hikâye üç ay sonra tiyatrodaydı.','son','Tarihte olan'],['Kararı imparatora bırakırım','İmparator bu işlere karışmaz; şogun da **zayıf** görünür.','son','Kimse karar vermedi']]),
  ex='“**Buşido**, samurayın bin yıllık yasası” diye bildiğimiz derli toplu metin ise 1900’de yazıldı: Nitobe Inazo, Amerikalılar için, **İngilizce**.'),
 tani('Söylence ve gerçek',
  q3('Bir film: “Samuray, 700’lerden beri aynı **kutsal yasaya** bağlıydı.” Ne dersin?',dict(a=res('nitobe',300)),['Yasa sonradan, barışta toparlandı','Doğru, hiç değişmedi','Samuray diye biri yoktu'],'Öğütler ve aile kuralları vardı; tek bir yasa **yoktu**. 1900’den sonra bu fikir orduda herkese öğretilecek, sonuçlarını göreceğiz.',['','1500’lerde taraf değiştirmek olağandı.','Vardı, belgesi bol.']),
  q3('Usta neden kılıcı **alacakaranlıkta** suya verir?',dict(**GECE,a=ob('daire',240,140,w=40,c='#d2451e')),['Çeliğin rengini doğru görmek için','Tanrıları uyandırmamak için','Su geceleri daha soğuk diye'],'Termometre yok; 750 dereceyi **gözle** ölçüyor. Gün ışığında kiraz kırmızısı soluk görünür.',['','Tören var, ama asıl neden göz.','Birkaç derece bir şey değiştirmez.'])),tag='Yap')

# ───────── 11
kara=D('kara','Kara gemiler',10,
 A('8 Temmuz 1853',
  T('Uraga’da balıkçılar ufukta **duman** görüyor. Dört kara gemi, rüzgâra karşı, yelkensiz ilerliyor. Biri “yanan ada geliyor” diye bağırıyor.',**DEN,a=ob('jpvapur',250,232,s=1.1),b=ob('gemi',70,240,s=.6)),
  F('Amerikalı komodor **Perry**, başkanın mektubunu getirmiş: kömür, su, ticaret. İstekleri kibar, topları değil. “Baharda **daha çok gemiyle** cevabı almaya geleceğim.”','perry'),
  M('Edo Kalesi’nin topları körfezin ağzına yetişmiyor. Şehrin pirinci denizden geliyor: dört gemi körfezi kapatırsa bir milyon kişi **aç kalır**.',35.45,139.75,150,goster='edo yoko',sec='uraga',oklar='140.1,34.95 139.78,35.2:#1d1d22:6')),
 kk('Abe Masahiro, şogunun baş danışmanı, 34 yaşında','Mektuba cevap',
  dict(z='Yazın sonu',b='Çin on yıl önce İngiltere’ye **afyon savaşında** yenildi; Dejima’dan ayrıntısını okudun. İki yüz elli yıldır hiçbir şogun beylere fikir sormadı.',a=dict(**TAT,a=bey(130,t='sen'),b=ob('belge',300,150,w=90,h=120,t='mektup',z1=15,muhur=1)),
   o=[['Bütün beylere sorarım','700 cevap geldi: çoğu “reddet ama savaşma”. Ve herkes şunu öğrendi: şogun **ne yapacağını bilmiyor**.'],['Kararı tek başıma veririm','Güçlü görünürsün; ama işler kötü giderse suçlu **tek** kişi olur: sen.']]),
  dict(z='Şubat 1854',b='Perry döndü; bu kez **dokuz** gemi. Kıyıda küçük bir trenle telgrafı gösteriyor. Memurlar trenin çatısına binmiş, kahkaha atıyor.',a=dict(),
   o=[['İki limanı açar, zaman kazanırım','Kanagava Antlaşması: savaş yok, ticaret henüz yok. Kazanılan yıllarda **top dökümü** ve donanma okulu.','son','Tarihte olan'],['Topları ateşlerim','Çin’in yaşadığı: limanlar yanar, antlaşma **daha ağır** olur.','son','Çin’in yolu']]),
  ex='Abe zayıf değildi; **eli** zayıftı. Oynadığı kart zamandı.'),
 A('Eşit olmayan imza',
  T('1858’de asıl ticaret antlaşmaları geldi. İki madde yaraladı: suç işleyen yabancıyı **kendi konsolosu** yargılayacak ve Japonya kendi **gümrük vergisini** belirleyemeyecek.',**TAT,a=ob('belge',150,145,w=150,h=150,t='1. yabancıya\nkendi mahkemesi',z1=15),b=ob('belge',330,145,w=150,h=150,t='2. gümrük\nyabancıyla',z1=15)),
  T('İçerisi karıştı. Yabancı, altını gümüşle Japonya’da **üçte bir** fiyatına alıyordu; altın kaçtı, fiyatlar fırladı. Kılıçlılar yabancılara saldırdı. Bir slogan yayıldı: “**İmparatoru yücelt, barbarı kov**.”',yeni=1,**TAT,a=sam(150),b=bat(330),c=ob('ok',190,165,x2=290,y2=165,w=5,c=K))),
 fms('Dejima’dan okunan haber','1840’larda Edo bunları biliyordu. Hangi sonucu çıkarırdın?',[('d','Donanma lazım'),('z','Zaman kazan'),('i','İçeriyi düzelt')],
  ('🚢','Buharlı gemi rüzgâr beklemiyor','d','Kıyı toplarının arkasında bekleyen bir ülke, **seçme** hakkını kaybeder.','Kim nereye gidebilir?'),
  ('💰','Beyliklerin çoğu borçlu, köylü ayaklanıyor','i','Para bitmişse donanma da **kâğıtta** kalır.','Topun parası kimden?'),
  ('🇨🇳','Çin savaştı ve beş liman verdi','z','Hazır olmadan savaşan, masada daha **çok** verir.','Hazır mısın?'),
  ('🔭','Batı on yılda bir yeni silah çıkarıyor','d','Bugün alınan yarın eskir: **yapmayı** öğrenmek gerek.','Satın almak yeter mi?')),
 tani('Yara nerede?',
  q3('Gümrük vergini belirleyemezsen **hangi iş** ilk batar?',dict(**TAT,a=ob('kutu',160,160,w=120,h=70,t='İngiliz\nkumaşı',c='#dfe6ea',z1=17),b=ob('kutu',330,160,w=120,h=70,t='yerli\nkumaş',c='#f2ddd0',z1=17)),['Evde dokunan kumaş','Tapınak onarımı','Pirinç tarlası'],'Buharlı dokumanın kumaşı ucuz gelir, korumak için **vergi koyamazsın**. Bu yetkiyi geri almak 1911’i bulacak.',['','Dışarıyla yarışmıyor.','Dışarıya satış yasaktı.']),
  q3('“İmparatoru yücelt” sözü gerçekte **kime** karşı?',dict(**TAT,a=dict(bey(150,c='#e8e2d0'),t='imparator'),b=sam(330,t='şogun')),['Şoguna','İmparatora','Hollandalılara'],'Şogun ülkeyi imparator **adına** koruyordu. Koruyamadıysa hakkı neydi? 250 yıl önce uçlara konan beyler bu soruyu sevdi.',['','O, sözün bayrağı.','Dejima’dakiler kimsenin derdi değildi.'])),tag='Yap')

# ───────── 12
devrim=D('devrim','Uçlardan gelen devrim',9,
 A('Eski harita uyanıyor',
  M('1600’ün kaybedenlerini hatırla: uçtaki dış beyler. **Satsuma** ve **Çoşu** gizlice İngiliz silahı aldı, gençlerini yasağa rağmen Londra’ya yolladı. Birbirlerinden de nefret ediyorlardı.',33.6,132.6,900,bolge='sat cos tos hiz',goster='kago hagi'),
  T('1866’da **Tosalı** kaçak samuray Sakamoto Ryoma iki tarafı masaya oturttu: Satsuma silah alacak, Çoşu pirinç verecek. Kılıçla değil, **alışverişle** kurulan ittifak.',yeni=1,**TAT,a=sam(120,c='#8a5aa0',t='Satsuma'),b=bey(240,c='#6f9a4a',t='Ryoma'),c=sam(360,c='#3f7f8a',t='Çoşu')),
  M('**3 Ocak 1868**: ittifakın askerleri Kyoto’da sarayı tuttu; 15 yaşındaki imparatorun yönetimi geri aldığı ilan edildi. Şogunun üç kat kalabalık ordusu Toba-Fuşimi’de **yeni tüfeklere** karşı dağıldı.',34.9,135.6,300,goster='osaka',sec='kyoto',oklar='135.55,34.72 135.72,34.9:#b5554a:6')),
 A('Şehir yakılmadı',
  F('Satsuma komutanı **Saigo Takamori** Edo’yu kuşattı. Şogunun adamı Katsu ile çay içtiler; bir milyon kişilik şehir **savaşmadan** teslim oldu. İki gün sonraki saldırı emri iptal edildi.','saigo'),
  M('Kuzeyde **Aizu** bir ay dayandı; ergen çocuklar ve kadınlar da savaştı. 1869’da Hokkaido’daki son direniş bitti. Edo’nun adı **Tokyo** oldu: “doğu başkenti”.',38.5,140,1000,goster='tokyo aizu sapp',oklar='139.9,36 139.95,37.2:#8a5aa0:6|140.6,38.5 140.7,41.5:#8a5aa0:6')),
 A('Kendi dalını kesmek',
  F('**Meiji**, “aydın yönetim” demek. 1868’in sözü: “Bilgi dünyanın **her yanından** aranacak.” Dört yıl önce yabancıyı kovmak için ayaklananlar, şimdi imparatoru Batı üniformasıyla çektiriyordu.','meiji'),
  T('1871’de en güçlü beyler topraklarını **geri verdi**; 260 beylik kalktı, yerine iller geldi. Eski beylere maaş ve unvan, borçlarına devlet güvencesi: isyan etmek için neden bırakılmadı.',yeni=1,**TAT,a=sam(120),b=ob('belge',240,150,w=80,h=100,t='toprak',z1=15,muhur=1),c=bat(360))),
 ilk('Devrimi kim yaptı?',34.6,133.5,1250,
  ('Kagoshima','**Satsuma**: Saigo ve Okubo’nun beyliği. Kyuşu’nun en güney ucu.','Uçtaki bey, denizden silah ve şeker geliriyle güçlendi.'),
  ('Yamaguchi','**Çoşu**: Honşu’nun batı ucu. İlk başbakan Ito buradan.','Meiji hükümetlerinin yarısını bu küçük beyliğin adamları kurdu.'),
  ('Kochi','**Tosa**: Şikoku’nun güney yüzü. Ryoma’nın memleketi.','İttifakı kuran da, sonra “bize meclis” diyen de Tosalılar.'),
  ('Tokyo','Yeni başkent: eski **Edo**.','İmparator şogunun kalesine taşındı; saray bugün hâlâ orada.')),
 tani('Neden tuttu?',
  q3('Bu bir **halk** devrimi miydi?',dict(**TAT,a=sam(110,c='#8a5aa0'),b=sam(210,c='#3f7f8a'),c=koy(330),d=koy(400)),['Daha çok alt rütbeli samurayların işi','Evet, aç köylüler başlattı ve yönetti','Hayır, yabancılar yaptı'],'Yetenekli ama rütbesi düşük, borçlu genç samuraylar. Kendi sınıflarını da **onlar** kaldıracak.',['','Köylü ayaklanmaları vardı, ama yönetimi alan onlar değil.','Silah sattılar, karar vermediler.']),
  q3('“Barbarı kov” diyenler neden iktidara gelince Batı’yı **örnek aldı**?',dict(a=res('meiji',250)),['Kovacak güç Batı’nın bilgisindeydi','Slogana en baştan beri hiç inanmadılar','İngilizler zorladı'],'Satsuma’yı 1863’te İngiliz, Çoşu’yu 1864’te dört ülkenin donanması dövdü. Topu yiyen, topu **merak eder**.',['','Çoğu başta gerçekten inanıyordu.','Kararı kendileri verdi.'])),tag='Yap')

# ───────── 13
ogrenci=D('ogrenci','Dünyanın en iyi öğrencileri',9,
 A('Hükümet gemiye bindi',
  F('Aralık 1871. Hükümetin **yarısı**, elli kadar bakan ve memur ile altmış öğrenci, gemiyle Amerika’ya ve Avrupa’ya gidiyor. 21 ay. Ortadaki, hâlâ topuzlu ve kimonolu: **Iwakura**.','iwak'),
  T('Öğrencilerden biri **altı yaşında** bir kız: Tsuda Ume. On bir yıl Amerika’da kaldı, Japoncasını unuttu, döndü ve kadınlar için bir okul kurdu. Bugün **5.000 yenlik** banknotta onun yüzü var.',yeni=1,**DEN,a=ob('jpvapur',310,232,s=.9),b=dict(ob('kisi',90,234,s=1.5,boy='cocuk',kad=1,c='#a3403a'))),
  T('Amaç eşitsiz antlaşmaları düzeltmekti; kimse yanaşmadı. Bunun yerine **not aldılar**: fabrika, okul, hapishane, meclis. “En iyisi hangisi?” değil, “**hangi işte** kim en iyi?” diye sordular.',yeni=1,**TAT,a=bat(130),b=ob('belge',240,150,w=80,h=100,t='notlar',z1=15),c=bat(350,c='#5a4a3a'))),
 fms('Neyi kimden alalım?','Heyetin sekreterisin. Her kurum için bir örnek ülke yaz.',[('i','İngiltere'),('a','Almanya'),('m','ABD ve Fransa')],
  ('⚓','Donanma','i','Dünyanın en büyüğü. Subaylar **Greenwich’te** okudu, gemiler Newcastle’da yapıldı.','Denizlere kim hâkim?'),
  ('🎖️','Kara ordusu','a','Önce Fransa örnekti; 1871’de Prusya Fransa’yı **yenince** defter değişti.','1870–71 savaşını kim kazandı?'),
  ('📜','Anayasa, 1889','a','Meclis var, ama asıl söz **hükümdarda**: kurucuların istediği buydu.','Kralı güçlü olan hangisi?'),
  ('🏫','İlkokul ve öğretmen okulu','m','Okul bölgeleri Fransa’dan, ders kitabı ve öğretmen ABD’den.','Halk okuluyla ünlü olan?'),
  ('🚂','Demiryolu ve posta','i','İlk hat 1872, Tokyo–Yokohama, **29 kilometre**. Mühendisi İngiliz, 28 yaşında.','Trenin doğduğu yer?'),
  ('🏥','Tıp','a','Tıp öğrencileri dersi **Almanca** gördü; doktor notlarında Almanca sözcükler yüz yıl yaşadı.','Mikrop avcıları neredeydi?')),
 B('kartlar','Bir günde değişen hayat',
  ZZ('Saat','1873’te takvim ve saat değişti. O yılın aralığı **iki gün** sürdü: devlet memurlara bir maaş az ödedi.',i='1873',**SEH,a=yazi(240,185,'🕰️',90)),
  ZZ('Et','Budist gelenekte dört ayaklı hayvan eti pek yenmezdi. 1872’de imparatorun **sığır eti** yediği duyuruldu; güveç dükkânları doldu.',i='1872',**SEH,a=yazi(240,185,'🍲',90)),
  ZZ('Saç','Topuzu kesmek uygarlık sayıldı. Şarkı: “Kesik saça vurursan **uygarlık** sesi çıkar.”',i='1871',**SEH,a=bey(160),b=ob('ok',210,170,x2=280,y2=170,w=5),c=bat(330)),
  ZZ('Okul','Herkese ilkokul. Bazı köyler okulu **yaktı**: çocuk tarlada lazım, okulun parası köyden. 1905’te çocukların yüzde doksan beşi okuldaydı.',i='1872',**SEH,a=dict(ob('kisi',160,238,s=1.4,boy='cocuk')),b=dict(ob('kisi',240,238,s=1.4,boy='cocuk',kad=1,c='#a3403a')),c=dict(ob('kisi',320,238,s=1.4,boy='cocuk',c='#5a6a3a')))),
 tani('Seçerek almak',
  q3('Yabancı uzmanlar Tokyo’daki maaşların **üçte birini** alıyor. Akıllı bakan ne yapar?',dict(**SEH,a=bat(140,t='uzman'),b=ob('para',240,236,n=20),c=bey(350)),['Yanına öğrenecek genç koyar','Hepsini hemen yollar','Sayılarını iki katına çıkarır'],'1875’te 500’den çok uzman vardı, 1890’a doğru **birkaç düzine**. Ücret, dersin ücretiydi.',['','Ders yarım kalır.','Bütçe biter, öğrenen olmaz.']),
  q3('Bir köylü 1873’te yeni düzenden **neden** şikâyetçi olurdu?',dict(**BAH,a=koy(150),b=ob('belge',320,150,w=100,h=120,t='vergi: para\nasker: 3 yıl',z1=14)),['Vergi parayla, oğlu askere','Kılıç taşıması istendi','Pirinç yemesi yasaklandı'],'Vergi artık hasada değil **toprağın değerine** göre, nakit. Oğlu üç yıl askerde. Askerlik duyurusundaki “kan vergisi” sözü ayaklanmalara yol açtı.',['','Kılıç taşımak yasaklanmak üzere.','Yemiyordu zaten; satıyordu.'])),tag='Yap')

# ───────── 14
saigo=D('saigo','Son samuray',8,
 A('Kılıçsız sabah',
  T('Nüfusun **yüzde altısı** kadarı samuray ailesi: iki milyona yakın insan. İş yapmıyor, maaş alıyorlar. Bu maaş devlet gelirinin **üçte birini** yutuyor. Ülke fabrika mı kuracak, kılıç mı besleyecek?',**TAT,a=sam(110),b=sam(190,c='#2f4a6a'),c=ob('jpcuval',350,238,n=10)),
  T('1873: herkese askerlik; savaşmak artık doğuştan hak değil. 1876: maaşlar **tahvile** çevrildi ve sokakta kılıç taşımak yasaklandı. Bin yıllık bir sınıf, üç kâğıtla bitti.',yeni=1,**TAT,a=ob('belge',120,145,w=95,h=120,t='askerlik\n1873',z1=15,muhur=1),b=ob('belge',240,145,w=95,h=120,t='tahvil\n1876',z1=15,muhur=1),c=ob('belge',360,145,w=95,h=120,t='kılıç yasağı\n1876',z1=15,muhur=1))),
 kk('Küçük bir samuray, Kagoşima, 1876','Elindeki kâğıt',
  dict(z='Tahvil geldi',b='Yıllık pirincin yerine bir **tahvil**: faizi seni doyurmuyor. Bildiğin iş yazı yazmak ve kılıç.',a=dict(**TAT,a=sam(140,t='sen'),b=ob('belge',300,150,w=90,h=110,t='tahvil',z1=16,muhur=1)),
   o=[['Satar, dükkân açarım','“**Samuray ticareti**” diye alay edilen iş: çoğu bir yılda battı. Ama bazısı banka kurdu.'],['Okur, polis ya da öğretmen olurum','Yeni devletin memur, öğretmen ve polislerinin çoğu eski samuraylardan çıktı.']]),
  dict(z='Şubat 1877',b='**Saigo** köyünden çıktı; genç samuraylar ordusuna yazılıyor. “Tokyo’ya, soru sormaya gidiyoruz.” Komşun kapıda.',a=dict(b=sam(330,c='#8a5aa0',t='komşun')),
   o=[['Katılırım','Kar altında kuzeye yürüdünüz. Kumamoto kalesinde **köylü çocuklarından** kurulu ordu sizi 50 gün durdurdu.','son','Shiroyama’ya kadar'],['Kalırım','Yazın komşunun ölüm haberi geldi. Sen o sonbahar ilkokulda **okuma** öğretiyordun.','son','Yeni meslek']]),
  ex='İkisi de yaşandı. 1868’i yapan adam, dokuz yıl sonra kendi kurduğu devlete **karşı** öldü.'),
 A('Şiroyama, 24 Eylül 1877',
  M('Yedi ay sonra Saigo 400 adamla Kagoşima’nın arkasındaki tepede; çevresinde **30 bin** asker. Şafakta top ateşi, sonra kılıçla son yürüyüş. Hiçbiri sağ kalmadı.',31.9,130.7,300,sec='kago',oklar='130.7,32.7 130.6,31.75:#2f5a8a:6',yaz='Kumamoto@130.71,32.8'),
  T('Kazanan ordu kimdi? Tüfeği üç ayda öğrenmiş **köylü çocukları**. Nagaşino’da başlayan hikâye 302 yıl sonra bitti. Saigo ise 1889’da affedildi; heykeli bugün Tokyo’da, köpeğiyle.',yeni=1,**BAH,a=koy(140,sapka='kasket',sc='#26304a',c='#26304a'),b=sam(330,c='#8a5aa0'))),
 tani('Ne bitti, ne kaldı?',
  q3('Hollywood “**son samuraylar tüfeği reddetti**” der. Gerçekte?',dict(**BAH,a=sam(240,tufek=1,c='#8a5aa0')),['Saigo’nun ordusunda da tüfek vardı','Doğru, yalnız kılıç kullandılar','Hiç savaş olmadı'],'Mermileri bitince kılıca kaldılar. Savaş tüfekle kılıç arasında değil, **iki devlet fikri** arasındaydı.',['','Cephane bitene kadar tüfekle savaştılar.','30 bine yakın ölü ve yaralı.']),
  q3('Devlet, tahvil yoluyla samuraya ne **yaptırmış** oldu?',dict(**TAT,a=ob('belge',160,150,w=90,h=110,t='tahvil',z1=16,muhur=1),b=ob('ok',220,150,x2=290,y2=150,w=5),c=ob('banka',370,230)),['Parasını yeni bankalara yatırttı','Köyüne geri döndürdü','Donanmaya katılmasını sağladı'],'Tahviller 1876 yasasıyla **banka sermayesi** sayıldı; birkaç yılda 150 banka kuruldu. Eski sınıfın maaşı yeni sanayinin parası oldu.',['','Kiminin köyü bile yoktu.','Donanma seçerek alıyordu.'])),tag='Yap')
