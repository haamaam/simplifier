"""Moğollar ve İpek Yolu, birinci yarı: harita, yerler, bozkırdan Macaristan'a. mogollar.py kullanır.
Sınırlar yaklaşık (mog_veri.py). Tarihlerin çoğu Moğolların Gizli Tarihi, Cüveynî, Reşîdüddin geleneğinden; tartışmalı sayılar metinde öyle anılır."""
from ortak import *
import math
F=FF('mog-')
H=json.load(open(f'{KOK}/uret/veri/mog-harita.json',encoding='utf-8'))
MG='#cf7a52';MGA='#e2b394'
def bl(ad,renk,il,x,y,lej=None): return dict(ad=ad,lej=lej or ad.replace('\n',' '),renk=renk,il=il,x=x,y=y)
CEK='MO SIB XX JINK KARA MAV HARZ'
H['bolge']=dict(
 mog=bl('Moğol\nbozkırı',MG,'MO',103,47.6),
 xx=bl('Batı Xia','#b48fc0','XX',102,39.2),jin=bl('Kin (Jin)','#c9b35a','JINK JING',118,41.5),song=bl('Güney\nSong','#8fb06f','SONG',112,28.5),
 kara=bl('Karahıtay','#8fa8cf','KARA',81,43.5),har=bl('Harezmşahlar','#7fb0a8','MAV HARZ HARI',60,35.5),abb=bl('Bağdat\nhalifeliği','#6f9a6f','ABB',45,32.6,'Bağdat halifeliği'),
 sel=bl('Anadolu\nSelçukluları','#7d9fd0','SEL',34.6,39,'Anadolu Selçukluları'),gur=bl('Gürcistan','#b9a0cc','GURC',44,42),rus=bl('Rus\nknezlikleri','#9db9d8','RUS BUL',36,56,'Rus knezlikleri ve Volga Bulgarları'),kip=bl('Kıpçak bozkırı','#d2c58c','KIP',58,49.5),
 mac=bl('Macaristan','#a8c08a','MAC',20.5,47),pol=bl('Polonya','#c0a8b8','POL',19.5,52),mem=bl('Memlûkler','#c9b06a','MEM',30,27.5,'Memlûkler (Mısır ve Suriye)'),
 bir27=bl('Moğol\nİmparatorluğu',MG,CEK,98,46.5,'Moğol İmparatorluğu, 1227'),bir41=bl('Moğol\nİmparatorluğu',MG,CEK+' JING HARI AZER GURC KIP BUL RUS KORE',84,46.5,'Moğollar ve onlara bağlananlar, 1242'),
 yuan=bl('Yuan\n(Büyük Han)','#d99a4e','MO SIB JINK JING XX SONG DALI TIB KORE',108,40,'Yuan: Büyük Han’ın ülkesi'),cag=bl('Çağatay','#8fb06f','KARA MAV',78,43,'Çağatay Hanlığı'),alt=bl('Altın Orda','#d8bf4e','KIP BUL RUS HARZ',52,51),ilh=bl('İlhanlılar','#7d9fd0','HARI ABB AZER GURC SEL',55,34))
H['yazi']=[['Akdeniz',18.5,34.2,1200,7000,0,12,'su'],['Karadeniz',34.4,43.3,600,6000,0,12,'su'],['Hazar',51,41.8,900,6500,0,11.5,'su'],['Hint\nOkyanusu',72,11,3500,14000,0,13,'su'],['Japon\nDenizi',134.5,40,900,6000,0,12,'su'],['Baykal',108.6,54.2,600,3200,0,11.5,'su'],['Aral',60,45,500,2600,0,11.5,'su'],['Doğu Çin\nDenizi',125,29,900,5000,0,12,'su']]
H['karada']=0
P=lambda la,lo:(round((lo-H['b0'])*H['kx']),round((H['e0']-la)*H['ky']))
YER={
'onon':('Onon boyu','Moğol yurdu',49.0,111.5,'Temuçin’in ülkesi','Doğduğu, saklandığı ve 1206’da han seçildiği ırmak boyu.'),
'burkan':('Burkan Kaldun','Moğol yurdu',48.75,109.0,'kutsal dağ','Temuçin’i düşmanından saklayan dağ. Mezarının burada olduğu düşünülür; bulunamadı.','burkan'),
'karak':('Karakurum','bugünkü Moğolistan',47.2,102.8,'bozkırdaki başkent','Ögeday’ın kurdurduğu başkent, 1235. Bugün yanında Erdene Zuu manastırı var.','erdene'),
'zhong':('Zhongdu','bugün Pekin',39.9,116.4,'1215, 1271','Kin’in başkentiydi, 1215’te düştü. Kubilay yanına Hanbalık’ı kurdu.'),
'hanb':('Hanbalık','bugün Pekin',39.9,116.4,'Büyük Han’ın şehri','Kubilay’ın eski Zhongdu’nun yanına kurduğu başkent. Gölleri bugün hâlâ Pekin’in ortasında.'),
'yinc':('Yinchuan','Batı Xia',38.5,106.3,'başkent','Moğolların ilk kuşattığı büyük surlu şehir.'),
'kaifeng':('Kaifeng','Kin',34.8,114.3,'son başkent','Kin 1234’te burada bitti.'),
'xiang':('Xiangyang','Güney Song',32.0,112.1,'1268–73','Beş yıl dayanan ırmak kalesi.'),
'hang':('Hangzhou','Güney Song',30.3,120.2,'başkent','Bir milyona yakın nüfusuyla çağının en kalabalık şehirlerinden. Marco Polo “Kinsay” der.'),
'otrar':('Otrar','Harezmşahlar',42.85,68.3,'sınır kenti','1218’de 450 kişilik kervanın öldürüldüğü yer.','otrar'),
'buhara':('Buhara','Maveraünnehir',39.77,64.42,'medreseler kenti','Şubat 1220’de düştü. Kalyan minaresi o günden beri ayakta.','buhara'),
'semer':('Semerkand','Maveraünnehir',39.65,66.96,'ipek ve kâğıt','Harezmşahların başkentiydi. Kâğıt batıya buradan yayıldı.','semer'),
'urgenc':('Gürgenç','Harezm',42.3,59.15,'eski başkent','1221’de aylarca sokak sokak direndi. Bugün Köneürgenç.'),
'merv':('Merv','Horasan',37.66,62.19,'vaha','Selçuklu sultanı Sancar’ın türbesi buradadır. 1221’de yıkıldı.','merv'),
'kalka':('Kalka ırmağı','Kıpçak bozkırı',47.3,37.5,'31 Mayıs 1223','Rus ve Kıpçak ordularının sahte kaçışa kandığı yer.'),
'derbent':('Derbent','Kafkas geçidi',42.06,48.29,'demir kapı','Dağ ile Hazar arasındaki dar geçit.'),
'ryazan':('Ryazan','Rus knezliği',54.6,39.7,'Aralık 1237','Kış seferinde ilk düşen şehir.'),
'kiev':('Kiev','Rus knezliği',50.45,30.52,'6 Aralık 1240','Rus şehirlerinin en eskisi ve en ünlüsü.'),
'novgorod':('Novgorod','Rus knezliği',58.5,31.3,'kurtulan şehir','Bahar çamuru Moğolları 100 km kala döndürdü.'),
'legnica':('Legnica','Silezya',51.2,16.2,'9 Nisan 1241','Polonyalı ve Alman şövalyelerin yenildiği yer.'),
'mohi':('Mohi','Macaristan',47.95,20.9,'11 Nisan 1241','Macar ordusunun köprü başında kuşatıldığı ova.'),
'kose':('Kösedağ','Anadolu',40.1,38.1,'1243','Anadolu Selçuklu ordusunun dağıldığı yer. Bugün Sivas–Erzincan arası.'),
'sivas':('Sivas','Anadolu',39.75,37.0,'ticaret kenti','Kervan yollarının düğümü. Gök Medrese 1271’den, Moğol yıllarından.','gok'),
'erzurum':('Erzurum','Anadolu',39.9,41.27,'1242','Baycu’nun aldığı ilk büyük Anadolu şehri. Yakutiye Medresesi 1310’da bir İlhanlı emirince yapıldı.','yaku'),
'konya':('Konya','Anadolu',37.87,32.48,'Selçuklu başkenti','Mevlânâ’nın yaşadığı şehir; Moğol yıllarında da sarayını korudu.'),
'sogut':('Söğüt','Bitinya ucu',40.02,30.18,'sınır beyliği','Osman Bey’in küçük beyliğinin yurdu. Moğol valilerinden en uzak köşe.'),
'alamut':('Alamut','Elburz dağları',36.44,50.58,'1256','İsmaililerin kaya kalesi.','alamut'),
'bagdat':('Bağdat','Irak',33.34,44.4,'Şubat 1258','Beş yüz yıllık halifeliğin merkezi.'),
'meraga':('Meraga','Azerbaycan',37.39,46.24,'gözlemevi','Tûsî’nin 1259’da kurduğu gözlemevi.'),
'tebriz':('Tebriz','Azerbaycan',38.08,46.29,'İlhanlı merkezi','İtalyan tüccarların mahallesi olan başkent.'),
'ayn':('Ayn Calut','Filistin',32.55,35.36,'3 Eylül 1260','Memlûklerin Moğolları kendi oyunuyla yendiği yer.'),
'kahire':('Kahire','Mısır',30.05,31.25,'Memlûk başkenti','Moğolların ulaşamadığı büyük İslam şehri.'),
'hakata':('Hakata','Japonya',33.6,130.4,'1274 ve 1281','İki donanmanın çıktığı koy, bugün Fukuoka.','jap'),
'bach':('Bạch Đằng','Dai Viet',20.9,106.75,'9 Nisan 1288','Gelgitin savaş kazandığı ırmak ağzı.'),
'tana':('Tana','Azak',47.1,39.4,'Venedik ve Ceneviz iskelesi','Don ırmağının ağzı; doğu yolunun başlangıcı.'),
'astra':('Saray','Aşağı Volga',47.2,47.5,'Altın Orda başkenti','Volga kıyısında, çoğu çadır büyük pazar şehri.'),
'almalik':('Almalık','İli vadisi',44.1,80.8,'Çağatay merkezi','Elma bahçelerinin arasında; adı da oradan.'),
'kasgar':('Kaşgar','Tarım havzası',39.47,75.99,'yol ayrımı','Taklamakan’ın kuzey ve güney yollarının birleştiği vaha.','taklam'),
'ganz':('Ganzhou','Gansu geçidi',38.93,100.45,'gümrük kapısı','Dağ ile çöl arasındaki koridorun kasabası; doğudan gelen de batıdan gelen de burada durur.'),
'dunh':('Dunhuang','Gansu',40.14,94.66,'çölün kapısı','Bin yılda oyulmuş mağara tapınakları.','dunhu'),
'xian':('Chang’an','bugün Xi’an',34.34,108.94,'yolun doğu ucu','Eski yüzyıllarda İpek Yolu’nun Çin’deki başlangıcı.'),
'trabzon':('Trabzon','Karadeniz',41.0,39.72,'yolun limanı','Tebriz kervanlarının denize indiği yer.'),
'halep':('Halep','Suriye',36.2,37.16,'büyük çarşı','Kervanların Akdeniz’e açılan kapısı.'),
'venedik':('Venedik','İtalya',45.44,12.34,'batıdaki alıcı','Polo ailesinin şehri.'),
'kefe':('Kefe','Kırım',45.03,35.38,'Ceneviz limanı','1346’da vebanın gemilere bindiği yer.','kefe'),
'tanca':('Tanca','Fas',35.77,-5.8,'İbn Battûta’nın evi','1325’te 21 yaşında buradan yola çıktı.','battuta'),
'paris':('Paris','Fransa',48.86,2.35,'1287','Pekinli rahip Sauma’nın kralla görüştüğü şehir.')}
SOL=set('otrar sivas tana legnica novgorod kahire ayn halep urgenc venedik paris buhara'.split())
Y={}
for k,q in YER.items():
  a,c=P(q[2],q[3]);r=dict(a=q[0],i=q[1],k='s',x=a,y=c,n=q[4],d=q[5])
  if k in SOL:r['et']='sol'
  if len(q)>6:r['g']='mog-'+q[6]
  Y[k]=r
def kes(en,km,o=.00272): return round(max(-13.5+km*o,min(en,79.5-km*o)),2)   # harita çerçevesi veri sınırının dışına taşmasın
def M(b,en=42,boy=80,km=9000,t=None,i=None,yeni=0,z=None,**o):
  en=kes(en,km)
  a=dict(k='ghharita',x=240,y=145,en=en,boy=boy,km=km,goster='',sec='',bolge='',boya='',il='',irmak='',yaz='',cizgi='',oklar='',lej='',lejek='',lejyer='sol',boladi=1);a.update(o);r=dict(b=b,a=dict(m=a))
  if t:r['t']=t
  if i:r['i']=i
  if z:r['z']=z
  if yeni:r['yeni']=1
  return r
def MA_(*a,**k): return dict(m=M('',*a,**k)['a']['m'])
def gez(h,b,en,boy,km,yer,av=None,**k):
  en=kes(en,km,.0045)
  r=dict(t='isgez',h=h,b=b,en=en,boy=boy,km=km,yer=yer.split(),**k)
  if av:r['av']=[dict(b=q[0],yer=q[1],ex=q[2],**(dict(ip=q[3]) if len(q)>3 else {})) for q in av]
  return r
def ilk(h,en,boy,km,*t,**k): en=kes(en,km);return dict(t='ghil',h=h,en=en,boy=boy,km=km,tur=[dict(zip(('il','b','ex'),q)) for q in t],**k)
BOZ=dict(zf=ob('fon',240,145,z=-9,c='#d3e4ec'),zz=ob('zemin',240,226,z=-8,c='#b9bf7c'))
KAR=dict(zf=ob('fon',240,145,z=-9,c='#cfd8e2'),zz=ob('zemin',240,226,z=-8,c='#f3f6fa'))
COL=dict(zf=ob('fon',240,145,z=-9,c='#ecdfc2'),zz=ob('zemin',240,226,z=-8,c='#d9bf86'))
def mk(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='kalpak',sc='#5a3d26',c='#8a4a2c',yuz='duz'),**k)))
def ger(x,y=236,/,**k): return ob('mgger',x,y,**k)
def atli(x,y=238,/,**k): return ob('mgatli',x,y,**k)

# ───────── 1
bozkir=D('bozkir','Otun peşinde',11,
 A('Bir çimen denizi',
  M('Macaristan’dan Mançurya’ya **8.000 kilometrelik** bir çimen kuşağı uzanır: **bozkır**. Bu kursun hikâyesi onun doğu ucunda başlıyor, sonunda bütün haritayı kaplıyor.',45,70,9000,bolge='mog',boya='KIP:#e2c08a KARA:#e2c08a MAC:#e2c08a',yaz='bozkır kuşağı@57,49.5'),
  T('Bozkıra yılda 200–350 milimetre yağmur düşer. Buğday için **az**, ot için yeter. İnsan ot yiyemez; koyun yer, insan da koyunu yer, sütünü içer, yününü giyer.',yeni=1,**BOZ,a=ob('mgkoyun',150,240,n=12),b=mk(300,240),c=ger(400,232,s=.8)),
  T('Ama aynı yerde kalırsan sürü otu **kökünden** bitirir. O yüzden ev de göçer: bir aile yılda dört, kurak yerde on kez taşınır. Başıboş dolaşmazlar; her yıl aşağı yukarı aynı yolu izlerler.',a=ob('mgkoyun',310,240,n=12),b=mk(120,240,adim=1),c=ob('mgdeve',200,238,yuk=1))),
 B('kartlar','Beş hayvan',
  ZZ('Koyun','Yünü dövülüp **keçe** olur: evin duvarı, çizme, örtü. Etinden çok sütü içilir.',i='ev ve sofra',**BOZ,a=ob('mgkoyun',240,236,n=12,s=1.4)),
  ZZ('At','Yol ve savaş. Kısrak sütü tulumda mayalanınca **kımız** olur: ekşi, hafif alkollü, yaz boyunca neredeyse tek yiyecek.',i='bacak',**BOZ,a=ob('at',240,238,s=1.7)),
  ZZ('Deve','İki hörgüçlü. Çadırı, eşyayı, kışlığı taşır: **200 kilo** ile çölü geçer.',i='kamyon',**BOZ,a=ob('mgdeve',240,238,s=1.6,yuk=1)),
  ZZ('Sığır','Yaylaya çıkan arabayı çeker. Yüksek ve soğuk yerde görevini tüylü akrabası **yak** alır.',i='çekici',**BOZ,a=ob('kzkagni',230,238,s=1.5)),
  F('Keçi önden gider, kayaya çıkar; sürüyü peşinden **sürükler**. Koyunla keçi hep karışık otlatılır. Bugünün kaşmiri de onun alt tüyü.','keci','Keçi','kılavuz')),
 B('adim','Bir saatte kurulan ev',
  F('Moğolların **ger** dediği, Türkçede **yurt** denen ev. Yuvarlak: rüzgâr tutunacak köşe bulamaz. Tümü yaklaşık 250 kilo, iki deve yükü.','ger'),
  ZZ('Kafes duvar','Söğüt çıtalar akordeon gibi açılır. Kapı hep **güneye** bakar: kuzey rüzgârı arkadan vurur, ışık içeri girer.',**BOZ,a=kt(240,190,'╳╳╳╳╳╳╳╳',220,70,'#e2c99a',z1=30)),
  ZZ('Keçe','Yünden dövme örtü duvarı ve çatıyı sarar. Kışın iki üç kat; eksi otuzda içerisi **ateşle** ısınır.',**KAR,a=ger(240,236,s=1.6)),
  ZZ('Tepe deliği','Duman oradan çıkar, gün ışığı oradan girer. Işığın duvarda durduğu yer **saattir**. Bugün Moğolistan’ın komşusu Kırgızistan’ın bayrağında bu halka var.',**BOZ,a=ob('halka',240,130,w=70,h=12,c='#8a6a42'),b=ob('cizgi',175,130,x2=305,y2=130,c='#8a6a42',w=6),c=ob('cizgi',240,65,x2=240,y2=195,c='#8a6a42',w=6)),giris=1),
 dict(t='mggoc',h='Bir yılın yolu',tur=[
  dict(b='Dört otlağın, dört mevsimin var. Mevsimi seç, sonra yerini. Her otlak yılda **bir kez** yenir.',hedef=1.3,yer=[
   dict(ad='Irmak boyu',**{'not':'ilk yeşeren, alçak'},k=[1.15,.9,1.0,.75],kot='yazın sivrisinek basar, kışın soğuk hava çukura çöker'),
   dict(ad='Yayla',**{'not':'yüksek, serin, bol kar'},k=[.7,1.2,.9,.4],kot='yaz dışında kar altındadır'),
   dict(ad='Güney yamaç',**{'not':'rüzgâr almaz, karı erir'},k=[.95,.85,.9,.95],kot='yazın otu kavrulur; burası kışa **saklanır**'),
   dict(ad='Kuru ova',**{'not':'tuzlu ot, güzün olgun'},k=[.85,.8,1.15,.7],kot='yazın suyu yoktur, kışın rüzgârı kesen bir şey yok')],
   ex='Kışlak en değerli yerdir: yazın oraya **uğranmaz** ki kışa ot kalsın. Yayla ve kışlak sözcükleri Türkçeye bu hayattan kaldı.'),
  dict(b='Ertesi yıl **kurak**. Aynı yolu ezberden yürürsen sürü ölür: notları yeniden oku.',hedef=.98,yer=[
   dict(ad='Irmak boyu',**{'not':'tek su burada kaldı'},k=[.85,1.05,.8,.7],kot='su yalnız yazın asıl derdindi; o mevsime sakla'),
   dict(ad='Yayla',**{'not':'otu geç olgunlaşıyor'},k=[.9,1.0,1.1,.4],kot='bu yıl otu güze kaldı, kışın yine kar altında'),
   dict(ad='Güney yamaç',**{'not':'rüzgâr almaz, karı erir'},k=[.9,.7,.8,.9],kot='yazın kavrulur; kışa saklanır'),
   dict(ad='Kuru ova',**{'not':'erken yağdı, şimdi yeşil'},k=[1.0,.5,.7,.6],kot='bahardan sonra toza döner')],
   ex='Göçebe yolu ezberlemez, **okur**. Bu yüzden her aile, her kurak yılda komşusunun otlağına göz diker. Bozkırdaki kavgaların çoğu buradan çıkar.')]),
 A('Bozkırın yapamadığı',
  T('Bozkır et, süt, yün, at verir. **Tahıl, demir, kumaş** vermez. Bunlar güneydeki tarla ülkelerinde var; onların da at ve deriye ihtiyacı var. İyi yılda pazarda **takas** edilir.',**BOZ,a=ob('at',90,238),b=ob('ok',160,180,x2=320,y2=180,w=5,iki=1),c=ob('cuval',370,238,s=1.1),d=ob('cuval',415,238,s=1.1,c='#b8956a')),
  T('Güneydeki devlet pazarı kapatırsa ya da kabileler birbirine düşerse takasın yerini **akın** alır. Çin sarayları bu yüzden bir kabileyi ötekine karşı besledi: hiçbiri fazla büyümesin diye.',yeni=1,**BOZ,a=atli(110,238,s=.95),b=atli(210,238,s=.95),c=ob('kutu',390,180,w=120,h=110,t='pazar\nkapalı',c='#d9c4a0',z1=20))),tag='Öğren')

# ───────── 2
temucin=D('temucin','Terk edilen çocuk',11,
 A('Kim anlatıyor?',
  F('Temuçin’i en çok **Moğolların Gizli Tarihi**’nden tanıyoruz. Ölümünden sonra, ailesi için yazıldı; Moğolca aslı Çin harfleriyle günümüze geldi. İçinde övgü de var, saklanabilecek ayıplar da.','tarih'),
  M('1162 dolayı, **Onon** ırmağı boyu. Bozkır birbirine düşman kabilelere bölünmüş: Tatar, Merkit, Kereyit, Nayman ve küçük bir halk, **Moğollar**. Babası Yesügey bu küçük halkın bir beyi.',47.5,105,2800,yaz='Tatar@117.5,47.6|Merkit@106,51.2|Kereyit@104,46.4|Nayman@92.5,47.6|Moğol@110.6,48.4',il='MO',ilk='#e2cfae')),
 B('zaman','Kırk yılda bir han',
  ZZ('Dokuz yaş','Babası onu gelecekteki eşi **Börte**’nin ailesine bıraktı. Dönüş yolunda Tatarların sofrasına oturdu ve zehirlendi. Kabile “önder öldü” deyip sürüleri aldı, dul anneyi çocuklarıyla bozkırda **bıraktı**.',**BOZ,a=mk(150,238,kad=1,c='#6a5a4a',yuz='uzgun'),b=mk(230,238,boy='cocuk',yuz='uzgun'),c=mk(280,238,boy='cocuk',c='#5a6a5a'),d=ob('mgdeve',410,238,s=.7,yuk=1,ters=1)),
  ZZ('On üç yaş dolayı','Kök kazıp balık tutarak yaşadılar. Bir balık kavgasında üvey ağabeyini **okla öldürdü**. Gizli Tarih bunu saklamaz; annesinin ona “gölgenden başka dostun yok” dediğini de yazar.',**BOZ,a=mk(170,238,boy='cocuk'),b=yazi(320,210,'🐟',46)),
  ZZ('Boyunduruk','Düşman bir boy onu yakalayıp boynuna ağır **tahta** geçirdi. Şölen gecesi nöbetçiye tahtayla vurup kaçtı, ırmakta saklandı. Onu arayanlardan biri gördü ve sustu.',**GECE,a=mk(240,238,yuz='uzgun'),b=kt(240,150,'',120,16,'#7a5a36')),
  ZZ('Yaklaşık 1180','Merkitler Börte’yi **kaçırdı**. Temuçin iki güçlü dosta gitti: babasının dostu **Tuğrul Han** ve kan kardeşi **Camuka**. Üçü birlikte Merkitleri bastı, Börte’yi geri aldı. Artık bir ordusu vardı.',**BOZ,a=atli(110,238),b=atli(230,238,c='#2f5a8a'),c=atli(350,238,c='#4f6b3a')),
  ZZ('1190’lar','İki kan kardeşi ayrıldı. Camuka soylu ailelerin önderiydi; Temuçin **hizmet edene** ganimet ve görev veriyordu, soyuna bakmadan. Sıradan insanlar ona aktı.',**BOZ,a=mk(130,238,c='#8a2c22',t='Temuçin'),b=mk(350,238,c='#4f6b3a',t='Camuka'),c=ob('kalabalik',200,238,n=5,w=14))),
 kk('Temuçin, küçük bir ordunun başı','Yenilenle ne yaparsın?',
  dict(z='1202, Tatarları yendin',b='Babanı zehirleyenler elinde. Bozkırın âdeti: yenileni soyar, gidersin; birkaç yıla toparlanıp geri gelir.',a=dict(**BOZ,a=mk(140,238,c='#8a2c22',t='sen'),b=ob('kalabalik',350,238,n=9,w=15)),
   o=[['Âdete uyar, ganimeti alır giderim','Adamların memnun. Ama her zafer yarım: düşman yerinde duruyor.'],['Beylerini öldürür, halkı boylarıma dağıtırım','Seçtiği yol buydu. Yetişkin erkeklerin çoğu öldürüldü, kalanlar Moğol çadırlarına bölündü. Tatar diye bir güç kalmadı.']]),
  dict(z='1206’dan önce',b='Yenilen boyun içinden iyi bir okçu çıktı. Savaşta **senin atını** vuran oydu; sorunca saklamadı.',a=dict(b=mk(350,238,c='#4a5a6a',yuz='duz',t='okçu')),
   o=[['Öldürürüm: örnek olsun','Beklenen buydu. Bir daha kimse doğruyu söylemez.','son','Bir düşman eksildi'],['Yanıma alırım: yalan söylemedi','Ona **Cebe** adını verdi: ok ucu. Yirmi yıl sonra Hazar’ın çevresini o dolaşacak.','son','Bir komutan kazandı']]),
  ex='İki kararın ortak yanı: **soy** sayılmıyor. Bey sınıfı yok ediliyor, yetenek yükseliyor. Sonraki derste bunun orduya nasıl çevrildiğini göreceksin.'),
 A('Keçe duvarlı çadırların hanı',
  F('1206 ilkbaharı, Onon’un kaynağı. Bozkırın bütün boyları bir **kurultayda** toplandı: önderlerin seçim ve karar meclisi. Temuçin’e **Cengiz Han** dediler. Portresi ölümünden sonra yapıldı.','cengiz'),
  T('Kırk dört yaş dolayındaydı. Yönettiği halk bir **milyon** kadar, bugünkü bir Anadolu ili. Güneyde Çin’in kuzeyi elli milyon. Hesap tutmuyor; açığı **düzen** kapatacak.',yeni=1,a=cb(150,4,'Moğollar','≈ 1 mn',c=MG,w=90),b=cb(330,170,'Kuzey Çin','≈ 50 mn',c='#c9b35a',w=90))),
 tani('Bozkırdan çıkan ders',
  q3('Bozkırda yüzyıllardır iyi savaşçı vardı. **Yeni** olan neydi?',dict(**BOZ,a=atli(120,238),b=ob('kalabalik',330,238,n=9,w=16)),['Yenilen boyları tek halka karıştırması','Atı ilk onların evcilleştirmesi','Çin’den ordu kiralaması'],'Önceki hanların birliği, han ölünce boylarına **geri** dönüyordu. Boy kalmayınca dönecek yer de kalmadı.',['','At bozkırda binlerce yıl önce evcilleşti.','Henüz Çin’le savaşmadı bile.']),
  q3('Gizli Tarih, kahramanın kardeşini öldürdüğünü **yazıyor**. Tarihçi bundan ne çıkarır?',dict(a=dict(k='resim',x=240,y=145,n='mog-tarih',w=250,cer=1)),['Yazar yalnız övmüyor, güven artıyor','Kitabın tamamı uydurmadır','Olay büyük olasılıkla olmamıştır'],'Bir kaynak **kendi aleyhine** konuştuğunda ona daha çok kulak verilir. Yine de tek tanık odur; dikkat gerekir.',['','Pek çok adı Çin ve İran kaynakları da doğruluyor.','Uyduran biri bunu eklemezdi.'])),tag='Öğren')

# ───────── 3
onluk=D('onluk','Onar onar',9,
 B('adim','Bir halkı orduya çevirmek',
  T('Cengiz Han 1206’da bütün halkı **onluklara** böldü. Yalnız askerleri değil: her aile, savaşta kaç kişi vereceği belli bir onluğa yazıldı.',**BOZ,**{f'k{i}':mk(48+i*42,238,s=.8) for i in range(10)}),
  ZZ('On: arban','On kişi birlikte yer, birlikte savaşır. Biri kaçarsa **onu birden** cezalandırılır; biri esir düşerse ötekiler kurtarır. Komşun senin sigortan.',a=kt(240,140,'● ● ● ● ●\n● ● ● ● ●',200,90,'#f2ddd0',z1=30)),
  ZZ('Yüz, bin','On onluk **yüzlük**, on yüzlük **binlik**. Eski düşman boylar bilerek karıştırıldı: aynı binlikte Kereyit, Nayman, Merkit yan yana.',a=kt(130,140,'100',90,90,'#f2ddd0',z1=34),b=kt(330,140,'1.000',170,120,'#e8c4ae',z1=44)),
  ZZ('On bin: tümen','En büyük birlik **tümen**: on bin atlı. Türk ordusunda bugün de bir birliğin adı. 1206’da toplam 95 binlik yazıldı.',a=kt(240,140,'10.000',300,150,'#dca488',z1=60)),
  ZZ('Bir merdiven, dört basamak','Her komutan yalnız **on kişiye** söyler. Handan tümene, binliğe, yüzlüğe, onluğa: emir dört ağızda on bin kişiye varır.',a=ob('mgger',52,170,s=.62),**{f'o{i}':kt(148+i*82,150,t,70,46,'#fff',z1=17) for i,t in enumerate(['10.000','1.000','100','10'])}),giris=1),
 tani('Merdivende',
  q3('Bir onluğun önderi savaşta öldü. Han uzakta. Yeni önderi kim, **ne kadar sürede** belirler?',dict(**BOZ,a=mk(120,238),b=mk(170,238),c=mk(220,238),d=mk(270,238),e=yazi(380,180,'?',60,K)),['Dokuz kişi kendi aralarında, hemen','Hanın habercisi, haftalar sonra','En soylu ailenin oğlu, gelince'],'Alt basamak **kendi** işini görür, yukarıyı beklemez. Hanın bildiği yalnız tümen komutanlarıdır.',['','O arada savaş biterdi.','Soy artık ölçü değil.']),
  q3('Çin sınırında bir komutan sana gizlice altın yolladı: “Kabileni al, bizim tarafa geç.” **Neden** artık işe yaramıyor?',dict(**BOZ,a=ob('para',330,230,n=14),b=mk(150,238,t='binbaşı')),['Binliğinde bir kabile yok ki götüresin','Altının bozkırda değeri yok','Mektupları kimse okuyamıyor'],'Bin kişi on ayrı boydan. Komutan taraf değiştirse **yalnız** gider. Yüzyıllardır işleyen Çin yöntemi burada tıkandı.',['','Altını çok severlerdi.','Uygur kâtipler ne güne duruyor?'])),
 B('kartlar','Yeni düzenin dört direği',
  ZZ('Yasa','Cengiz’in buyruklarına **yasa** dendi: ordudan kaçmak, hırsızlık, elçiye dokunmak ölümle cezalanırdı. Yazılı metni bugüne kalmadı; parçaları başkaları aktarıyor.',i='kural',a=ob('belge',240,140,w=150,h=170,t='Yasa',z1=24)),
  ZZ('Muhafızlar','On bin kişilik **keşik**: komutanların oğulları hanın çadırında nöbet tutar. Hem okul hem rehine; yarının valileri burada yetişir.',i='okul',**GECE,a=ger(240,236,s=1.3),b=mk(110,240),c=mk(370,240)),
  ZZ('Yazı','Moğolcanın yazısı yoktu. Esir alınan Uygur kâtip **Tatatunga** kendi harflerini Moğolcaya uyarladı. Yukarıdan aşağı yazılan bu yazı bugün de kullanılıyor.',i='kâğıt',a=yazi(226,146,'ᠮᠣᠩᠭᠣᠯ',60,'#3a2c14',r=90)),
  ZZ('Av','Kışın bütün ordu yüzlerce kilometrelik bir **halka** kurar, hayvanları haftalarca sıkıştırır. Halkadan tavşan kaçıran onluk ceza alır. Bu, savaşın provasıdır.',i='tatbikat',**BOZ,a=ob('halka',240,170,w=70,h=5,c='#8a2c22'),b=ob('geyik',240,200,s=.6),**{f'n{i}':ob('daire',240+round(70*math.cos(i*.785)),170+round(70*math.sin(i*.785)),w=7,c='#8a2c22') for i in range(8)})),
 fms('Eski bozkır mı, yeni düzen mi?','Bir haber geliyor. Kabile beylerinin bozkırı mı, 1206 sonrası mı?',[('e','Eski bozkır'),('y','Yeni düzen')],
  ('🏹','Demirci çırağı üç yılda binbaşı oldu','y','Subutay tam da böyle bir aileden: **demirci** oğlu.','Soy mu sayıldı, iş mi?'),
  ('⚱️','Han öldü, boylar ertesi yıl dağıldı','e','Birlik hanın kişiliğine bağlıydı.','Boylar yerinde duruyordu.'),
  ('🐑','Ganimet sayılıp pay pay dağıtıldı','y','Savaş bitmeden yağma **yasak**; sonra pay herkese, şehit ailesine de.','Eskiden alan kaçardı.'),
  ('🚩','Bir bey kızıp obasıyla düşmana geçti','e','Obası onundu, götürebiliyordu.','Binlikte bunu yapabilir miydi?'),
  ('🪢','Esir düşen arkadaşlarını kurtarmaya dokuz kişi döndü','y','Dönmeseler ceza onlara gelecekti.','Onluğun kuralı neydi?')),tag='Öğren')

# ───────── 4
at=D('at','Beş atlı bir adam',9,
 A('Küçük at, uzun yol',
  F('Moğol atı küçüktür: omzu 125–140 santim. Yarışta kaybeder, yolda **kazanır**. Ahır, arpa, nal istemez; karı toynağıyla eşeleyip altındaki otu yer. Kış seferi yapabilmelerinin sırrı bu.','at'),
  T('Ama bir atın gücü biter. Bu yüzden her asker sefere **üç, dört, beş** atla çıkar: birine biner, ötekiler sırtı boş yanında koşar. Yorulan dinlenir, dinlenen binilir.',yeni=1,**BOZ,a=ob('at',90,238,s=.95),b=ob('at',190,238,s=.95,c='#3a2c24'),c=ob('at',290,238,s=.95,c='#a9784a'),d=atli(400,238,s=.95,yay=.2))),
 dict(t='mgat',h='Sürüyü yormadan',tur=[
  dict(b='Önce tek atla **60 km**. Tırıs hızlı ama yorar, yürüyüş dinlendirir. At yüzde 10’un altına inerse çöker.',at=1,km=60,saat=7,ex='İyi binici hep hızlı giden değil, **atın hesabını** bilendir. Tek atla günde 50–60 kilometre: Avrupalı şövalyenin sınırı da bu.'),
  dict(b='Dört atın var, **100 km**. Bineceğin ata dokun, hızını seç, 10’ar kilometre git.',at=4,km=100,saat=10,ex='Yükü dört ata bölünce yol **ikiye** katlandı. Taşıdığın yedek asker değil, yedek **bacak**.'),
  dict(b='Haber acele: beş at, 100 km, **8 saat**. Bu kez yürüyüşe vakit yok.',at=5,km=100,saat=8,ex='Macaristan’da bir Moğol öncü kolunun üç günde 300 kilometre gittiği yazılır. Düşman “daha bir hafta var” derken **kapıdaydılar**.')]),
 B('kartlar','Mutfağı atın sırtında',
  ZZ('Kurutulmuş et','Kışın donup rüzgârda kuruyan et dövülüp toz edilir. Bir öküz bir **torbaya** sığar; sıcak suya bir avuç, çorba hazır.',i='borts',**BOZ,a=ob('cuval',240,238,s=1.8,t='et')),
  ZZ('Kısrak sütü','Orduda kısrak çoktur, çünkü yürüyen **süttür**. Bir kısrak günde yaklaşık iki litre verir; üç dört kısrak bir askeri doyurur.',i='kımız',**BOZ,a=ob('at',200,238,s=1.5),b=kt(370,205,'süt',70,60,'#fff',z1=20)),
  ZZ('Arabasız ordu','Avrupa ordusunu kağnılar, ekmek fırınları izler: günde **15–20 km**. Moğol tümeninin arkasında yalnız sürü var; asıl sınırı ekmek değil, **ot**.',i='hız farkı',**BOZ,a=cb(150,24,'arabalı ordu','18 km',c='#8a9aba',w=90),b=cb(330,115,'Moğol kolu','80 km',c=MG,w=90)),
  ZZ('Üzengi','Ayağını basacak demir. Dörtnalda **ayağa kalkıp** yay çekebilirsin; atın dört ayağının da yerden kesildiği an, eller titremeden.',i='platform',**BOZ,a=atli(240,238,s=1.7,yay=1))),
 tani('Atın zayıf yanı',
  q3('Yüz bin atlı, kişi başı dört at: **400 bin** boğaz. Bu ordu nerede en çok zorlanır?',dict(**BOZ,a=ob('at',150,238,s=1.3),b=cb(340,150,'günlük ot','≈ 4.000 ton',c='#7f9a4a',w=90)),['Ormanda, çeltikte, kumda','Düz ve otlu bozkırda','Karla kaplı düz ovada'],'Bunu aklında tut: Macar ovası, Suriye ve Vietnam derslerinde ordunun nerede durduğunu **ot** açıklayacak.',['','Evi zaten orası.','Karı eşeleyip yerler; en sevdikleri mevsim kıştı.']),
  q3('Düşman komutanısın. Moğol öncüleri 300 km ötede görüldü. Kendi ordunun hızıyla düşünürsen **hangi hataya** düşersin?',dict(a=yazi(240,130,'300 km',52,K),b=yazi(240,190,'senin için 15 gün',24)),['Vaktim var sanırım','Kaçmaya kalkarım','Atları fazla beslerim'],'Üç dört günleri var. Rus, Macar, Harezm kaynaklarının **ortak** cümlesi: “Beklemediğimiz anda geldiler.”',['','Belki de en doğrusu olurdu.','Dert bu değil.'])),tag='Yap')

# ───────── 5
yay=D('yay','Kaçarken kazanmak',10,
 B('adim','Üç malzemeli yay',
  T('Atın üstünde uzun yay olmaz; **kısa** ama güçlü olmalı. Çözüm: tek ağaç yerine üç malzeme, balık tutkalıyla yapıştırılmış.',a=ob('mgyay',240,140,kat=1)),
  ZZ('Boynuz içeride','Karın tarafına boynuz şeritleri. **Sıkışmaya** dayanır: yay gerilirken iç yüz ezilir, boynuz geri iter.',a=ob('mgyay',240,140,kat=2),b=yazi(110,150,'boynuz',17,'#3a3230')),
  ZZ('Sinir dışarıda','Sırt tarafına dövülmüş hayvan siniri. **Uzamaya** dayanır: lastik gibi gerilir. Aradaki ağaç ikisini bir arada tutar.',a=ob('mgyay',240,140,kat=3),b=yazi(110,150,'boynuz',17,'#3a3230'),c=yazi(370,150,'sinir',17,'#7a5a36')),
  ZZ('Ger','Kısa yayda uzun çekiş, çok enerji. 1225 tarihli bir taş yazıt, Yesüngge’nin **500 metreye** yakın ok attığını yazar. Savaşta isabet için 50–100 metreye sokulurlardı.',a=ob('mgyay',260,140,kat=3,ger=1)),
  F('Yağmur tutkalı çözer. Yay kılıfta, kuru saklanır; yapımı **bir yılı** bulur. Bugün Moğolistan’da hâlâ aynı yöntemle yapan ustalar var.','yay','Zayıf yanı'),giris=1),
 A('Mangudai: yem',
  T('Zırhlı süvari yaklaşıyor. Ona **çarpma**. Ok at, dağıl, kaç. Kaçarken de arkana dönüp ok at.',**BOZ,a=atli(330,238,geri=1,yay=1),b=atli(410,200,s=.8,geri=1),c=atli(110,238,mizrak=1,c='#2f5a8a',at='#8d8479')),
  T('Düşman “kaçıyorlar!” der, saf bozulur, en hızlısı öne fırlar. Saatler sonra atları bitmiş, kendileri kilometrelerce yola **serpilmiştir**. Tam o anda kaçanlar taze atlara geçip döner.',**BOZ,a=atli(390,238,yay=1),b=atli(430,200,s=.8),c=atli(250,238,mizrak=1,c='#2f5a8a',at='#8d8479'),d=atli(140,205,s=.7,mizrak=1,c='#2f5a8a',at='#8d8479'),e=atli(50,238,s=.6,mizrak=1,c='#2f5a8a',at='#8d8479')),
  T('Zor yanı kaçmak değil, **kaçar gibi** yapmak. Çok hızlı gidersen vazgeçerler, çok yavaş gidersen yakalarlar. Ve on bin kişi aynı anda dönebilmeli: davul, bayrak, gece fener.',yeni=1,**BOZ,a=atli(200,238,s=1.4,geri=1,yay=.8),b=yazi(380,130,'“Az kaldı!”',24,MV))),
 dict(t='mgricat',h='Yemi çek',b='Öndesin. Ara çok açılırsa vazgeçerler, kapanırsa yakalarlar. Atları yoruldukça **yavaşlıyorlar**. Safları dağılınca dön.',ex='Aradaki mesafe değil, **umut** yönetiliyor. İşe yarayan hız sabit değil: karşındakinin yorgunluğuna göre sürekli azalıyor.'),
 tani('Oyunu gören gözle',
  q3('Karşındaki ordu ilk çarpışmada kaçmaya başladı. **Hangi işaret** bunun tuzak olabileceğini söyler?',dict(**BOZ,a=atli(330,238,geri=1,yay=1),b=atli(420,214,s=.85,geri=1),c=atli(100,238,mizrak=1,c='#2f5a8a',at='#8d8479')),['Kaçarken sıraları bozulmuyor','Atlarının küçük olması','Bağırarak kaçmaları'],'Bozulan ordu silahını atar, herkes ayrı yöne koşar. **Düzenli** kaçan, dönecek demektir.',['','Atları hep küçüktür.','Paniğin de sesi olur.']),
  q3('Şövalyelerin zırhı daha iyi, atı daha iri. Buna rağmen **neden** işe yaramadı?',dict(a=dict(k='resim',x=240,y=145,n='mog-legnica',w=330,cer=1)),['Çarpışacak kimseyi bulamadılar','Zırh oktan hiç korumuyordu','Şövalyeler savaşmayı bilmiyordu'],'Şövalye **çarpma** silahıdır. Çarpacak saf bulamayan zırhlı at, yarım saat sonra yorgun attır.',['','Uzaktan gelen oku çoğu kez durdururdu; atı değil.','Kendi savaşlarının ustasıydılar.'])),tag='Yap')

# ───────── 6
cin=D('cin','Surların önünde',10,
 A('Güneydeki üç devlet',
  M('Bozkır birleşti; şimdi güneye bak. Bugünkü Çin o yıllarda **üç** devletti: batıda Batı Xia, kuzeyde Mançurya kökenli Kin (Çincesi **Jin**), güneyde eski hanedan Song.',38,108,4600,bolge='mog xx jin song',lej='mog xx jin song'),
  M('En zayıfı ilk: **Batı Xia**, 1209. Moğollar meydanda kazandı ama başkentin **surunu** aşamadı. Irmağı çevirip şehri sele vermek istediler; bent patladı, sel kendi kamplarını bastı.',40,106,2200,bolge='mog xx jin',goster='yinc',irmak='sari',oklar='107.5,45.5 107,42.5 106.6,39.6:#8a2c22:7'),
  T('Yine de Batı Xia haraca bağlandı. Cengiz’in çıkardığı ders: atlı, **duvara** tırmanamaz. Bunu bilen birini bulmak gerek.',yeni=1,**BOZ,a=kt(370,170,'sur',190,130,'#a99c86',z1=30),b=atli(120,238))),
 B('zaman','Kin ile yirmi yıl',
  dict(M('Cengiz Han yaklaşık **100 bin** atlıyla sınır duvarını geçti. Bugün gezilen taş Çin Seddi henüz **yok**; o, iki yüzyıl sonra, Moğollar geri gelmesin diye yapıldı. Buradaki toprak bir setti.',40.5,114,2400,bolge='mog xx jin song',goster='zhong',oklar='111,44.5 113,42.2 114.8,40.9:#8a2c22:7'),t='1211'),
  dict(M('Üç kol Kin ülkesini Sarı Irmak’a kadar dolaştı. Açık arazi onların, surlu şehirler değil. Kin sarayı altın, ipek ve 3.000 at verip barış istedi, sonra güneye **Kaifeng’e** taşındı.',37.5,114,2600,bolge='mog xx jin song',goster='zhong kaifeng',irmak='sari',oklar='114,41 114.4,38.5 112.6,36.2:#8a2c22:6|116,40.6 117.4,38 116.8,36:#8a2c22:6'),t='1213–14'),
  dict(M('Sarayın taşınmasını “savaş hazırlığı” saydılar. **Zhongdu**, bugünkü Pekin, aylarca açlıkla kuşatıldı, düştü ve bir ay yandı. Ganimetin en değerlisi altın değildi: **mühendisler**.',40,115,1900,bolge='mog xx jin song',goster='zhong',boya='JINK:#e2b394'),t='1215'),
  dict(M('Cengiz batıya döndü; savaşı komutanı **Mukali** sürdürdü. Yanında çoğu Çinli, Kitan ve Türk piyade vardı. Kin 1234’te, Cengiz’in oğlu Ögeday döneminde bitti.',38,112,3000,bolge='mog xx song',goster='zhong kaifeng',boya='JINK:#cf7a52 JING:#e2b394',lej='mog',lejek='#e2b394=1234’te alınan'),t='1217–34')),
 A('Duvarı duvarcı yıkar',
  T('Üç yılda tablo değişti. Ordunun arkasında artık **mancınık** ustaları, köprücüler, lağımcılar yürüyor. Teslim olan mühendis öldürülmez, işe alınır. Yağmada zanaatkâr ayrı bir sıraya geçirilir.',**BOZ,a=mk(100,238),b=kisi(190,238,c='#4a5a8a',sapka='bere',sc='#23262d'),c=kisi(270,238,c='#6a7a4a',sapka='bere',sc='#23262d'),d=kt(385,190,'mancınık\nustası',130,80,'#e6d3b0',z1=19)),
  F('Barut da bu kuşatmalarda öğrenildi. Çinliler **demir kabuklu bomba** ve ateş mızrağı kullanıyordu. Bu bilgi Moğol ordusuyla batıya yürüyecek.','barut')),
 tani('Atlı ordunun yeni eli',
  q3('Şehir teslim olursa yaşar, direnirse kırılır; haber de **bilerek** yayılır. Bunu askerî açıdan nasıl okursun?',dict(**BOZ,a=kt(350,160,'?',150,110,'#a99c86',z1=50),b=mk(120,238)),['Az askerle çok şehri savaşmadan almak','Öfkelerini gösteriyorlar yalnızca','Halkı kendi dinlerine çeviriyorlar'],'Bir milyonluk halk her surda bin kişi yitiremez. **Korku** bir araçtı; bedelini direnen şehirlerin halkı ödedi.',['','Öfke değil, hesap.','Din değiştirmeye zorlamadılar.']),
  q3('Pekin’de gördüğün taş Çin Seddi’nin önünde “Moğolları durduran duvar” yazıyor. Ne dersin?',dict(a=yazi(240,110,'taş set: 1400’ler–1500’ler',22),b=yazi(240,170,'sefer: 1211',30,K)),['O duvar bu savaştan sonra yapıldı','Doğru, orada durdular','Moğollar duvarı hiç görmedi'],'Bugünkü set **Ming** çağından. 1211’deki toprak setin kapısını, orada görevli bozkırlı askerler kendileri **açtı**.',['','Durmadılar, geçtiler.','Eski setler vardı, geçtiler.'])),tag='Öğren')

# ───────── 7
harezm=D('harezm','Bir kervan yüzünden',12,
 A('Batıdaki komşu',
  M('1218. Moğollar Karahıtay ülkesini de aldı ve yeni bir komşuları oldu: **Harezmşah** Muhammed. Aral’dan Basra Körfezi’ne uzanan, yirmi yılda büyümüş genç bir devlet. Buhara, Semerkand, Merv onun.',41,72,6000,bolge='mog har jin',boya='KARA:#cf7a52',goster='otrar semer buhara merv',lejek='#cf7a52=Moğollar',lej='har jin'),
  T('Cengiz Han elçi yolladı: “Ben doğunun, sen batının hükümdarısın; **tüccarlar** gidip gelsin.” Ardından 450 kişilik bir kervan, 500 deve: altın, gümüş, ipek, samur.',yeni=1,**COL,a=ob('mgdeve',90,238,yuk=1),b=ob('mgdeve',220,238,yuk=1),c=ob('mgdeve',350,238,yuk=1),d=kisi(430,238,sapka='sarik',sc='#fff',c='#4f7a6a'))),
 kk('Harezmşah Muhammed, genç bir devletin sultanı','Otrar’dan mektup',
  dict(z='1218 kışı',b='Sınır kenti Otrar’ın valisi kervanı durdurdu: “Bunlar **casus**.” Haksız da sayılmaz, tüccarlar haber de taşır. Mal çok değerli. Karşındaki hanı ise tanımıyorsun.',a=dict(**ODA,a=kisi(140,238,sapka='sarik',sc='#e8d9a8',c='#3f6b5a',sakal=1,yuz='duz',t='sen'),b=ob('belge',340,140,w=140,h=120,t='casus?',z1=22)),
   o=[['Mala el koyar, hepsini öldürürüm','Olan bu. Vali 450 kişiyi öldürttü, mal Buhara’da satıldı. Bir deveci kaçıp haberi götürdü.'],['Casusları ayırır, kervanı geri yollarım','Bugün çoğu tarihçinin “keşke” dediği yol. Hükümdarlar gözünün önündekini sanır: bozkırdan yeni bir çapulcu daha.']]),
  dict(z='1218',b='Cengiz Han üç elçi yolladı: “Valiyi bana ver, **barış** sürsün.” Vali annenin akrabası; ordunun yarısı da annenin ailesinden.',a=dict(b=mk(340,238,t='elçi')),
   o=[['Valiyi veririm','Orduda isyan çıkabilir. Ama elinde ayakta duran bir ülke kalırdı.','son','Ülkeyi seçtin'],['Elçiyi öldürürüm','Müslüman elçinin başını kestirdi, ikisinin sakalını kazıtıp yolladı. Bozkırda elçi **dokunulmazdır**.','son','Savaşı seçtin']]),
  ex='Harezm sarayının içi bölünmüştü: annesi Terken Hatun ayrı saray, ayrı ordu tutuyordu. Sultan kendi komutanlarına **güvenemediği** için birazdan en büyük hatasını yapacak.'),
 B('zaman','İki yılda bir ülke',
  dict(M('Sultan ordusunu meydana çıkarmadı, **şehirlere** dağıttı: birleşirse komutanları kendisine döner diye korktu. Moğollar Otrar’ı kuşattı. Vali aylarca direndi, yakalanıp öldürüldü.',42,66,2300,bolge='har',boya='KARA:#cf7a52',goster='otrar buhara semer urgenc',oklar='78,44.5 73,43.6 69.6,43:#8a2c22:7'),t='Güz 1219'),
  dict(M('Asıl kol görünmüyordu. Cengiz Han geçilmez sanılan **Kızılkum** çölünü kılavuzla aştı ve cephenin 400 km gerisinde, Buhara’nın önünde belirdi. Şehir üç günde teslim oldu; iç kale direndi, yangında yandı.',41.2,65,1700,bolge='har',boya='KARA:#cf7a52',goster='otrar buhara semer',oklar='68.2,43.2 65.6,43 63.6,41.6 64.2,40.2:#8a2c22:7',yaz='Kızılkum@64.6,42'),t='Şubat 1220'),
  dict(M('Mart: Semerkand beş günde. 30 bin **zanaatkâr** ayrılıp doğuya yollandı. Sultan batıya kaçtı, Hazar’da bir adada hastalıktan öldü; üstünde kefen edecek gömlek kalmadığı anlatılır.',38.5,60,2800,bolge='har',boya='KARA:#cf7a52 MAV:#cf7a52',goster='buhara semer merv urgenc',oklar='66.4,39.4 62,37 55.4,37.4:#4a463e:5'),t='1220'),
  dict(M('Gürgenç aylarca sokak sokak direndi. Horasan’da **Merv, Nişabur, Herat** ayaklandı ve yıkıldı, halkının büyük bölümü öldürüldü. Sulama kanalları bakımsız kaldı; bazı vahalar bir daha eskisi gibi olmadı.',38.2,60,2600,bolge='',boya='KARA:#cf7a52 MAV:#cf7a52 HARZ:#cf7a52 HARI:#e2b394',goster='urgenc merv',lejek='#cf7a52=Moğollar|#e2b394=yıkılan Horasan ve İran'),t='1221')),
 tani('Kronikçinin sayısı',
  q3('Bir tarihçi Merv’de **700 bin**, bir başkası 1,3 milyon ölü yazıyor. Şehrin surlu alanı 400 hektar dolayı; sıkışık bir ortaçağ kentinde hektara 200 kişi sığar. Hesapla.',dict(a=yazi(240,110,'400 hektar × 200 kişi',30),b=yazi(240,170,'= ?',44,K)),['80 bin dolayı','Yaklaşık 700 bin kişi','En çok sekiz bin kişi'],'Çevreden sığınanlarla belki iki üç katı. Sayı şişirilmiş, kırım **gerçek**. Eski yazar “700 bin”le “sayılamayacak kadar çok” der.',['','Hektara 1.750 kişi: bugünün gökdelen mahallesi.','Çarpımı yeniden yap.']),
  q3('Buhara baskınının askerî sırrı neydi?',MA_(41.2,65,1700,bolge='har',goster='otrar buhara semer',oklar='68.2,43.2 65.6,43 63.6,41.6 64.2,40.2:#8a2c22:7'),['Geçilmez denen yerden gelmek','Şehirden daha çok askerle kuşatmak','Kışın savaş yasağına uymak'],'Çölü seçmek deliliğe benzer; kılavuz, su ve yedek at varsa **sürprizdir**. Aynı düşünceyi 1940’ta Ardenler’de tanklar yaptı.',['','Sayılar için kaynaklar anlaşamıyor; farkı yer yarattı.','Şubat zaten kış.'])),tag='Öğren')

# ───────── 8
subutay=D('subutay','Hazar’ın çevresinde bir tur',9,
 A('Kaçan sultanın peşinde',
  M('1220. Cengiz Han iki komutanına, **Cebe** ve **Subutay’a**, yirmi bin atlı verdi: “Sultanı yakalayın.” Sultan Hazar’da ölünce izin istediler: madem buradayız, denizin öbür yanından dönelim.',42,50,3600,bolge='',boya='KARA:#cf7a52 MAV:#cf7a52 HARZ:#cf7a52',goster='semer',oklar='66,39.6 60,37 54,36.4:#8a2c22:6'),
  M('Azerbaycan’da kışladılar, **Gürcistan’ın** ağır süvarisini iki kez yendiler. Gürcü kraliçesi Papa’ya yazdı: “Haç taşıdıklarını sanıp hazırlık yapmadık.”',42,47,1900,bolge='gur',goster='derbent',oklar='50.5,36.6 46.5,38.4 45.2,41:#8a2c22:6'),
  M('Kafkasları kışın aştılar. Karşılarında Alanlar ve **Kıpçaklar** birleşmişti. Kıpçaklara haber gitti: “Biz akrabayız, size hediye verelim, çekilin.” Çekildiler. Sonra sıra onlara geldi.',46,44,2300,bolge='gur kip rus',goster='derbent kalka',oklar='48.2,42.2 46.4,44 43,45.4:#8a2c22:6|42.5,45.8 40,46.6 38.4,47.6:#8a2c22:6')),
 B('adim','Kalka, dokuz gün',
  M('Kaçan Kıpçaklar Rus knezlerine sığındı: “Bugün bizi, yarın **sizi**.” Birkaç knez birleşti, ordu Dinyeper’i geçti.',49,35,2000,bolge='kip rus',goster='kiev kalka',irmak='dinyeper'),
  ZZ('Kaçış','Moğol artçısı göründü, ok attı, **kaçtı**. Sürü bıraktılar, çadır bıraktılar. Bir gün, üç gün, dokuz gün. Knezler birbirinden koptu; kimse ötekini beklemek istemedi.',**BOZ,a=atli(360,238,geri=1,yay=1),b=ob('mgkoyun',240,240,n=6),c=atli(90,238,mizrak=1,c='#2f5a8a',at='#8d8479')),
  dict(M('31 Mayıs 1223. Irmağı geçen ilk birlikler geri dönen Moğollara çarptı. Bozulan Kıpçaklar arkadan gelen Rusların **üstüne** kaçtı. Kiev knezi tepedeki kampından olanı seyretti.',47.6,37.2,900,bolge='kip rus',goster='kalka',oklar='38.9,47.5 38.2,47.4 37.7,47.35:#8a2c22:7|35.4,47.7 36.4,47.6 37.1,47.4:#2f5a8a:6'),t='Dönüş'),
  ZZ('Sofranın altında','Kiev knezi kansız teslim sözüyle çıktı. Sözü kelimesi kelimesine tuttular: soylular tahtaların altına yatırıldı, üstünde **şölen** verildi. Soylu kanı toprağa akıtılmazdı.',**GECE,a=kt(240,200,'',300,18,'#7a5a36'),**{f'k{i}':mk(120+i*60,196,s=.85) for i in range(5)}),giris=1),
 A('Geldikleri gibi gittiler',
  M('Sonra **kayboldular**. Volga’yı geçip Aral’ın kuzeyinden yurda döndüler. Üç yılda yaklaşık 8.000 kilometre: tarihin en uzun keşif akını. Bir Novgorodlu yazdı: “Nereden geldiler, nereye gittiler, bilmiyoruz.”',47,62,6000,bolge='gur kip rus',boya='KARA:#cf7a52 MAV:#cf7a52 HARZ:#cf7a52 MO:#cf7a52',oklar='66,39.6 58,36.6 50,36.4 46,39.6 48,42 43,45.6 38,47.4 46,52.6 56,50.4 68,48.6 84,48.4:#8a2c22:5'),
  T('Bıraktıkları kâğıttaydı: hangi ırmak nerede donar, hangi ova ot tutar, hangi knez hangisiyle **küs**. On dört yıl sonra Subutay aynı kapıdan geri gelecek.',yeni=1,**GECE,a=mk(150,238,t='Subutay',tc='#fff'),b=ob('belge',330,140,w=170,h=140,t='batı',z1=24))),
 tani('Subutay’ın defteri',
  q3('Yirmi bin kişiyle ülke alınmaz, ama gezilir. Bu akının asıl **kazancı** neydi?',MA_(46,48,3400,bolge='gur kip rus',goster='derbent kalka'),['Yol, su ve düşman bilgisi','Kalıcı kaleler kurmak','Avrupa’dan vergi toplamak'],'1237’de ordu **donmuş ırmakları** yol yapacak: nereden bildiklerini artık biliyorsun.',['','Tek bir garnizon bile bırakmadılar.','Avrupa’ya varmadılar.']),
  q3('Kalka’da Rus ordusunun daha kalabalık olduğu sanılıyor. Yenilgiyi en iyi hangi **üç sözcük** özetler?',dict(**BOZ,a=ob('kalabalik',150,238,n=7,w=15,c='#2f5a8a'),b=ob('kalabalik',330,238,n=4,w=15,c='#5a7a9a')),['Çok komutan, dağınık','Az asker, aç','Kötü hava, sis'],'Beş altı knez, beş altı plan. Karşılarında **tek** emirle dönen iki tümen.',['','Sayıca üstün sanılıyorlar.','Mayıs sonuydu.'])),tag='Öğren')

# ───────── 9
olum=D('olum','Mezarı bilinmeyen han',10,
 A('1227',
  M('Batı Xia, Harezm seferine asker vermemişti: “Gücün yetmiyorsa han niye oldun?” Cengiz Han hesabı 1226’da sordu. Kuşatma sürerken, Ağustos 1227’de **öldü**. Son buyruğu: ölümüm gizlensin, şehir bitirilsin.',41,100,3600,bolge='bir27',goster='yinc'),
  T('Neden öldü? Kaynaklar ayrı konuşuyor: avda **attan düşme**, humma, ok yarası. Yeni bir araştırma, ordudaki salgına bakıp vebayı öneriyor. Kesin bilen yok.',yeni=1,a=kt(110,90,'attan\ndüştü',130,80,z1=20),b=kt(240,170,'humma',130,80,z1=20),c=kt(370,90,'ok\nyarası',130,80,z1=20)),
  F('Nereye gömüldü? Kendi isteğiyle **işaretsiz**. Üstünden atlar geçirildiği, ormanın kapladığı anlatılır. Çoğu kişi Burkan Kaldun’a bakıyor; dağ kutsal, kazı izni yok. Bulunmadı.','burkan')),
 kk('Cengiz Han, altmış yaşında','Kimi bırakmalı?',
  dict(z='1219, büyük sefer öncesi',b='Dört oğul. Büyüğü **Cuci**: iyi asker; ama annesi kaçırıldıktan sonra doğdu, kardeşi Çağatay ona açıkça “Merkit’in oğlu” diyor. İkisi az önce yaka paça ayrıldı.',a=dict(**ODA,a=mk(70,238,sakal=1,sac='#cfcfd4',c='#8a2c22',t='sen'),b=mk(182,238,t='Cuci'),c=mk(266,238,c='#4f6b3a',t='Çağatay'),d=mk(350,238,c='#6a5a8a',yuz='mutlu',t='Ögeday'),e=mk(430,238,c='#3f6b7a',t='Toluy')),
   o=[['En büyüğü: Cuci','Çağatay yemin eder ki tanımayacak. Senden bir ay sonra iç savaş.'],['En sert komutan: Toluy','En iyi asker o; ağabeyleri küçük kardeşin önünde diz çökmez.'],['Herkesin sevdiği: Ögeday','İçkiye düşkün, cömert, **uzlaştırıcı**. İki kavgalı kardeş yalnız onda anlaştı.']]),
  dict(z='1219',b='Ötekilere ne vereceksin? Eli boş kalan küser.',a=dict(),
   o=[['Hepsine ayrı bir ülke: ulus','Batı Cuci’ye, Orta Asya Çağatay’a, yurt Toluy’a. Bugün barış; **yüz yıl sonra** dört ayrı devlet.','son','Payı dağıttın'],['Her şey Ögeday’a','Düzenli görünür, ama bozkırda miras paylaşılır; kardeşler isyan ederdi.','son','Kuralı bozdun']]),
  ex='Büyük devletlerin çoğu bu soruda dağıldı. Moğollar **bir seçim ve bir paylaşımla** otuz yıl kazandı. İkisinin de bedeli sonraki derslerde.'),
 B('kartlar','Hanlar kadar güçlü kadınlar',
  ZZ('Börte','Kaçırılan gelin, sonra baş hatun. Temuçin’e Camuka’dan **ayrılmasını** söyleyen oydu. Han seferdeyken yurdu yönetti.',i='ilk eş',**BOZ,a=mk(240,238,kad=1,c='#8a2c22',uzun=1,s=1.3)),
  F('Toluy’un dul eşi. Yönettiği Çin topraklarında köylüyü yağmalatmadı, vergiyi hafifletti. Dört oğlunun üçü **hükümdar** oldu: Möngke, Kubilay, Hülagü.','sork','Sorkaktani','ana'),
  ZZ('Töregene','Kocası Ögeday 1241’de ölünce beş yıl imparatorluğu **o** yönetti. Kocasının seçtiği vârisi atlayıp kendi oğlu Güyük’ü seçtirdi.',i='naip',**ODA,a=mk(240,238,kad=1,c='#3f6b5a',uzun=1,s=1.3)),
  ZZ('Neden bu kadar güçlü?','Göçte ve savaşta erkek yoktu; çadır, sürü, hesap, araba **kadının** işiydi. Hatunun kendi ordugâhı, kendi geliri olurdu.',i='bozkırın düzeni',**BOZ,a=ger(130,232),b=mk(260,238,kad=1,c='#6a5a8a'),c=ob('mgdeve',380,238,yuk=1))),
 A('Devlet kurmak',
  T('Kuzey Çin alınınca bazı komutanlar öneri getirdi: “Bu köylüler işe yaramaz; öldürelim, tarlalar **otlak** olsun.”',**ODA,a=mk(110,238,c='#5a5a4a'),b=mk(180,238,c='#5a5a4a'),c=ob('balon',150,120,t='otlak olsun!'),d=mk(350,238,c='#6a5a8a',t='Ögeday')),
  T('Danışman **Yelü Chucai** kâğıt çıkardı: “Bırakın yaşasınlar, yılda şu kadar gümüş, ipek ve tahıl **vergi** vereyim.” Ögeday denedi; sandıklar dolu geldi. Devlet böyle başladı.',a=None,b=None,c=None,e=kisi(180,238,c='#3f4a6a',sakal=1,uzun=1,yuz='duz',t='Yelü Chucai'),f=ob('para',270,236,n=24))),tag='Öğren')

# ───────── 10
avrupa=D('avrupa','İki günde iki krallık',12,
 A('Kış yolu',
  M('1235 kurultayı batıyı seçti. Başta Cuci’nin oğlu **Batu**, asıl beyin altmış yaşındaki **Subutay**. Önce Volga Bulgarları, sonra Rus şehirleri. Mevsim: **kış**.',53,42,3000,bolge='rus kip mac',boya='KARA:#cf7a52',goster='ryazan kiev novgorod',oklar='60,52 52,53 45,54:#8a2c22:7'),
  T('Rus ormanında yaz çamurdur, yol yoktur. Ama ocakta **ırmaklar** donar: her şehre çıkan, düz, sert bir cadde. Şehirler tahta surlu; ateş oku ve mancınık birkaç gün.',yeni=1,**KAR,a=atli(130,240,yay=0),b=atli(250,240,yay=0),c=ob('agac',400,226,c='#6a7a6a'),d=ob('agac',450,226,c='#6a7a6a',s=.9)),
  M('Aralık 1237 Ryazan, şubat 1238 Vladimir. Mart sonunda **Novgorod’a** yüz kilometre kala buz çözüldü; döndüler. 6 Aralık 1240’ta Kiev düştü. Beş yıl sonra geçen bir rahip, şehirde iki yüz ev saydı.',54,36,2000,bolge='rus kip',goster='ryazan kiev novgorod',oklar='44,54 41.8,54.4 40.2,54.6:#8a2c22:6|40,55.4 37,57 33.4,58:#8a2c22:6|38,51.4 34,50.8 31.4,50.5:#8a2c22:6')),
 A('9 ve 11 Nisan 1241',
  M('Hedef Macaristan ovası: bozkırın batıdaki son parçası. Kuzey kolu Polonya’ya girdi; görevi kazanmak değil, yardımı **bağlamak**. 9 Nisan’da Legnica’da dük Henryk’in ordusunu dağıttı.',50,22.6,1700,bolge='mac pol rus',goster='legnica mohi kiev',oklar='26,50.6 21.6,50.6 17.2,51.1:#8a2c22:6|27,49.4 24,48.6 21.8,48.1:#8a2c22:7'),
  F('İki gün sonra, 500 km güneyde, **Mohi**. Batu köprüde Macarları oyalarken Subutay gece ırmağın aşağısına köprü kurup arkaya dolandı. Kral Béla’nın kampı çember içindeydi.','mohi'),
  T('Çemberde bir yer **açıktı**. Askerler oradan kaçtı; kaçan ordu savaşmaz. İki gün boyunca yolda avlandılar. Bilerek bırakılan kapı, en ağır tuzaktı.',yeni=1,**BOZ,**{f'n{i}':ob('daire',240+round(110*math.cos(i*.524)),130+round(80*math.sin(i*.524)),w=9,c='#8a2c22') for i in range(1,12)},m=ob('daire',240,130,w=34,c='#a8c08a'),o=ob('ok',285,130,x2=440,y2=130,w=5,c=MV,t='açık yer'))),
 A('Ve gittiler',
  M('1241 kışında Tuna **dondu**, karşıya geçtiler; Viyana’nın yakınında atlılar görüldü. Avrupa’da onları durduracak ordu yoktu. 1242 baharında geri döndüler. Bir daha bu kadar derine gelmediler.',47.5,20,1700,bolge='mac pol',goster='mohi legnica',irmak='tuna',oklar='18.6,47.2 21,46 25,45 29,46:#4a463e:6'),
  T('Neden? Avrupalı “duamız kabul oldu” dedi. Tarihçiler ise üç açıklama arasında **tartışıyor**.',yeni=1,a=kt(90,140,'Han\nöldü',120,100,'#f2ddd0',z1=22),b=kt(240,140,'Ot ve\nçamur',120,100,'#dfe8cf',z1=22),c=kt(390,140,'Taş\nkaleler',120,100,'#dcdfe6',z1=22))),
 fms('Kanıt hangi açıklamayı güçlendirir?','Üç açıklama: han öldü, ot ve hava yetmedi, taş kaleler durdurdu. Kanıtı doğru rafa koy.',[('h','Han öldü'),('o','Ot ve hava'),('k','Taş kaleler')],
  ('⚰️','Ögeday 11 Aralık 1241’de öldü; yeni han kurultayda seçilir','h','Prensler seçimde bulunmak ister. Haberin ne zaman vardığı ise belirsiz.','Kim seçilecek, kim orada olmalı?'),
  ('🌳','Ağaç halkaları: 1242 baharı Macaristan’da soğuk ve çok yağışlı','o','2016’da öneren ekip: “Ova bataklığa döndü, at otlayamadı.” İtiraz edenler: “Yağmur otu **çoğaltır**.”','Halka genişliği neyi ölçer?'),
  ('🏰','Esztergom’un iç kalesi ve tepedeki manastırlar alınamadı','k','Macar kralı bunu okudu: sonraki yirmi yılda onlarca **taş** kale yaptırdı.','Ne ayakta kaldı?'),
  ('🐎','Macar ovası Moğol bozkırının yüzde biri kadar','o','Yüz bin atlı orada yıllarca **otlayamaz**.','400 bin boğazı hatırla.'),
  ('🗡️','1285’teki ikinci akın, yeni kalelerin önünde eridi','k','Kırk yıl sonra yağma bile zorlaşmıştı.','Aradaki farkı kim yarattı?')),
 tani('Tek neden aramak',
  q3('Batu, yeni han seçimine **gitmedi**; Volga’da kaldı. Bu bilgi hangi açıklamayı zayıflatır?',dict(**BOZ,a=mk(150,238,c='#8a2c22',t='Batu'),b=ger(350,234)),['Yalnız han öldüğü için döndükleri','Kalelerin zorluğu','Otun yetmediği'],'Güyük’le küstü, “ayağım ağrıyor” dedi. Çoğu tarihçi bugün **birkaç nedenin** üst üste geldiğini düşünüyor.',['','Bununla ilgisi yok.','Bununla da ilgisi yok.']),
  q3('Kral Béla kaçıp kurtuldu, sonra ülkesini yeniden kurdu. Oyunun **kuralını** en iyi hangi kararı gösterir?',dict(**ODA,a=kisi(140,238,sapka='tac',c='#5a3a6a',sakal=1,yuz='duz'),b=kt(340,150,'taş kale',150,110,'#b9b2a4',z1=22)),['Atın çıkamadığı yere kale','Daha çok zırhlı şövalye','Daha hızlı atlar almak'],'Karşısındakinin **güçlü** yanını taklit etmedi, zayıf yanına taş koydu. Budin Kalesi de o yıllarda kuruldu.',['','Mohi’de yeterince vardı.','O yarışı kazanamazdı.'])),tag='Öğren')
