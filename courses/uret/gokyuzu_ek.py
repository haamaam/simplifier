"""Gökyüzünü oku: derinleştirme (27 Aralık 2026). gokyuzu.py bunu içeri alır."""
from ortak import *
F=FF('gky-')
W='#ffffff';SR='#ffd98a';AC='#b9c7e6';KR='#ff9a8a'
U=dict(fon=ob('uzay',240,145,z=-9))
def Y(x,y,t,z=17,c=W,**k): return yazi(x,y,t,z,c,**k)
def rs(x,y,n,w,t='',**k): return ob('resim',x,y,n='gky-'+n,w=w,t=t,cer=0,**k)
def ku(x,y,w,c,t='',**k): return ob('kure',x,y,w=w,c=c,kara=k.pop('kara',0),t=t,tc=W,**k)
def gk(t,az,alt,fov=80,**k): return ob('gokkare',240,145,n=t,az=az,alt=alt,fov=fov,z=-8,**k)
def G(h,b,zaman,az,alt,hedef=None,**k):
  r=dict(t='gok',h=h,b=b,zmn=zaman,az=az,alt=alt,**k)
  if hedef:r['hedef']=hedef
  return r
ODG=dict(zf=ob('fon',240,145,z=-9,c='#1a2238'),zz=ob('zemin',240,246,z=-8,c='#30384e'))

# ───────── Ay
ayyuz=D('ayyuz','Ay’ın yüzündeki harita',10,
 A('Lekeler ne?',
  F('Dolunayda gördüğün koyu lekelere eskiler **deniz** demiş, adları da öyle kalmış. İçlerinde su yok: üç milyar yıl önce çukurlara dolup donmuş **lav ovaları**. Açık renkli yerler daha eski, dağlık ve delik deşik.','ay'),
  T('Her çukur bir **çarpmanın** izi. Dünya’ya da en az o kadar taş düştü; ama bizde yağmur, rüzgâr ve kayan kıtalar izleri sildi. Ay’da hava yok: bir ayak izi **milyonlarca yıl** durur.',yeni=1,**U,a=ku(150,150,60,'#a9a493'),b=ob('daire',130,135,w=13,c='#8a8576'),c=ob('daire',172,168,w=9,c='#8a8576'),d=ob('daire',150,185,w=6,c='#8a8576'),e=ku(350,150,60,'#3f7fc0',kara=1),t1=Y(150,238,'silinmez',18,AC),t2=Y(350,238,'silinir',18,AC)),
  T('Bir tuhaflık: bize hep **aynı yüzünü** gösterir. Çünkü kendi çevresinde de Dünya çevresinde de **aynı sürede** döner. Dünya’nın çekimi onu milyarlarca yılda böyle yavaşlatıp kilitledi.',yeni=1,**U,d=ku(240,145,30,'#3f7fc0','Dünya',kara=1),**{f'a{i}':ku(x,y,16,'#d8d2bd') for i,(x,y) in enumerate([(110,145),(240,40),(370,145),(240,252)])},**{f'n{i}':ob('daire',x,y,w=5,c='#c8372d') for i,(x,y) in enumerate([(124,145),(240,54),(356,145),(240,238)])})),
 dict(t='dokun',h='Ay’da yolunu bul',a=dict(fon=ob('fon',240,145,z=-9,c='#05070d'),a=ob('resim',240,145,n='gky-ay',w=305,cer=0)),
  yer=dict(tycho=[208,218,'Tycho'],sessiz=[313,140,'Sessizlik Denizi'],kriz=[354,134,'Bunalımlar Denizi'],yagmur=[243,58,'Yağmurlar Denizi'],kopernik=[215,106,'Kopernik']),d=[
  dict(b='En genç büyük çukur: **108 milyon** yıllık. Çarpmanın saçtığı açık renkli taşlar, buradan **ışın gibi** her yana uzanıyor.',hedef='tycho',ok='**Tycho**. Çapı 85 kilometre. Çıplak gözle bile parlak bir nokta gibi seçilir; dürbünle ışınları Ay’ın yarısını aşar.',yan=dict(kopernik='Onun da ışını var ama daha kısa. Daha belirgin olanı ara.')),
  dict(b='Ötekilerden **kopuk**, kenarda tek başına duran küçük, yuvarlak leke.',hedef='kriz',ok='**Bunalımlar Denizi**. Küçük görünür ama Marmara Denizi’nin on beş katı. Yeni aydan üç gün sonra ilk o belirir.',yan=dict(sessiz='O, komşularıyla birleşik.')),
  dict(b='20 Temmuz 1969: ilk insan ayağı. Kenardaki tek lekenin **hemen yanındaki** büyük düzlük.',hedef='sessiz',ok='**Sessizlik Denizi**. Düz olduğu için seçildi. Dürbünle iniş yeri görünmez: araç bu ölçekte bir bakterinin boyunda.',yan=dict(yagmur='Oraya Apollo 15 indi, iki yıl sonra. Kenardaki lekeye komşu olanı ara.'))],
  ex='Ay göğe her gece biraz **dönük** çıkar: doğarken başka, tepede başka durur. Tycho’yu bulunca gerisi yerine oturur.'),
 A('Orada bulunanlar',
  F('1969 ile 1972 arasında **on iki** insan orada yürüdü. 382 kilo taş getirdiler. Taşların yaşı ve bileşimi, Ay’ın, genç Dünya’ya **Mars büyüklüğünde** bir cismin çarpmasıyla doğduğunu düşündürüyor.','ayak'),
  F('Elli üç yıl sonra, Nisan 2026’da **Artemis II** dört kişiyi Ay’ın çevresinden geçirip geri getirdi. İnmediler. Bu kare o yolculuktan: ufukta, bütün tanıdıklarınla birlikte **sen** varsın.','artemis')),
 tani('Ay’a bakarken',
  q3('Dürbünle bakacaksın. Çukurların **gölgeli, derin** görünmesi için hangi gece?',dict(**U,a=ob('ay',130,140,gun=7.4,w=60,t='yarım ay',tc=W),b=ob('ay',350,140,gun=14.8,w=60,t='dolunay',tc=W)),['Yarım ay gecesi','Dolunayda, her yer aydınlıkken','Yeni ayda, gökyüzü en karanlıkken'],'Aydınlıkla karanlığın **sınırına** bak: orada Güneş ufuktadır, bir taş bile kilometrelerce gölge atar. Dolunay ise öğle güneşi gibidir: dümdüz ve göz alıcı.',['','Gölge yok, derinlik de yok.','Yeni ay görünmez.']),
  q3('“Ay’ın **karanlık yüzü**” sözü doğru mu? Bizden saklı olan yüz hep gecede mi?',dict(**U,o=ok(20,60,120,60,'güneş ışığı',c=SR),d=ku(180,160,26,'#3f7fc0','Dünya',kara=1),a=ob('kure',360,160,w=40,c='#d8d2bd',kara=0,golge=1)),['Hayır, ona da güneş vurur','Evet, o yüz hiç ışık almaz','Evet, ama yalnız kış aylarında'],'Yeni ayda, görmediğimiz yüz **tam gündüzdedir**. Doğru ad: **uzak yüz**. Orada neredeyse hiç deniz yok.',['','Orada da iki hafta gündüz, iki hafta gece olur.','Ay’da mevsim yok denecek kadar az.'])),tag='Yap')

gelgit=D('gelgit','Denizi çeken Ay',9,
 A('Günde iki kez',
  T('Fransa’nın Manş kıyısında sabah tekneler yüzer, öğleden sonra **çamurda yatar**. Deniz altı saatte on metre iner, sonra geri gelir. Günde iki kez. Balıkçı saatine değil, **çizelgeye** bakar.',a=derin(120,'#4d8fb0','#dcebf5')['zf'],b=derin(120,'#4d8fb0','#dcebf5')['zz'],c=ob('gemi',240,132,yelken=0,s=1.1),o=ok(420,120,420,220,'10 metre',c=W,tc=W,iki=1,tx=-44)),
  T('Ay, Dünya’nın **yakın yüzündeki** suyu ötekinden fazla çeker: orada kabarma olur. Uzak yüzde ise su, Dünya’nın kendisinden daha az çekildiği için **geride kalır**: orada da kabarma.',yeni=1,**U,g=ob('gkgelc',240,150,gm=0,kab=24)),
  T('Dünya bu iki kabarmanın altında döner. Kıyın birinin altından geçer: deniz yükselir. Altı saat sonra aradan: alçalır. Ay da ilerlediği için çizelge her gün **50 dakika** kayar.',g=dict(gm=30))),
 dict(t='gkgel',h='Hangi gün?',tur=[
  dict(b='Manş kıyısı. Çok uzağa çekilen denizin altında kalan **eski orman köklerini** görmek istiyorsun. Çekilme en **büyük** hangi gün?',is_='',ex='Yeni ay ve dolunay: Güneş, Ay ve Dünya **aynı çizgide**, iki çekim birleşir. Buna büyük gelgit denir; ayda iki kez olur.'),
  dict(b='Aynı kıyı. Çocukla sığ bir koyda **sakin** bir gün: su çok inip çıkmasın.',is_='',ex='İlk ve son dördünde Güneş, Ay’ın işini **bozar**. Çekilme yarıdan aza iner.')]),
 A('Peki bizde neden yok?',
  T('Akdeniz, dar **Cebelitarık** kapısıyla okyanusa bağlı koca bir küvet. Altı saatte dolup boşalamaz. Bizim kıyılarda fark otuz santimi zor bulur; Karadeniz’de birkaç santim.',a=cb(110,8,'Karadeniz','5 cm'),b=cb(240,18,'Ege','30 cm'),c=cb(370,190,'Kanada, Fundy','16 m',c='#4d8fb0')),
  T('Bizde denizi oynatan **rüzgâr ve basınçtır**. Lodos İstanbul’da suyu yarım metre kabartır, poyraz çeker. Çanakkale’de batı kıyısına çekilme görünce suçlu Ay değil, hava.',yeni=1,a=derin(150,'#4d8fb0','#dcebf5')['zf'],b=derin(150,'#4d8fb0','#dcebf5')['zz'],o=ok(80,90,330,90,'lodos',c=OR,w=6))),
 tani('Çeken kim?',
  q3('Güneş Ay’dan 27 milyon kat **ağır**. Öyleyse gelgiti neden daha çok Ay yapıyor?',dict(**U,a=ku(110,145,70,'#ffd98a','Güneş: çok uzak'),b=ku(370,145,18,'#d8d2bd','Ay: çok yakın')),['Yakın olan, iki yüzü daha farklı çeker','Ay suyu daha çok sever','Güneş yalnız havayı çeker'],'Gelgiti çekimin kendisi değil, Dünya’nın iki yüzü arasındaki **farkı** yapar. Güneş 400 kat uzak: bu fark onda yarıdan az.',['','Çekim madde seçmez.','Her şeyi çeker, suyu da.']),
  q3('Gelgit Dünya’yı bir fren gibi yavaşlatıyor; Ay da her yıl **3,8 santim** uzaklaşıyor. 400 milyon yıl önce bir gün kaç saatti?',dict(**U,g=ob('gkgelc',240,150,gm=20,kab=24)),['Yaklaşık 22','Yaklaşık 26','Tam 24'],'O çağın mercan taşlarında yılda **400** günlük büyüme çizgisi sayılıyor. Ay’ın uzaklaştığını ise astronotların bıraktığı **aynaya** lazer tutup ölçüyoruz.',['','Yavaşlıyorsa eskiden daha hızlı dönüyordu.','O bugünün sayısı.'])),tag='Yap')
gelgit['steps'][1]['tur'][0]['is']='buyuk';gelgit['steps'][1]['tur'][1]['is']='kucuk'
for q in gelgit['steps'][1]['tur']: q.pop('is_')

takvim=D('takvim','Takvimi gökten okumak',9,
 A('Üç saat, üç takvim',
  T('Gökte üç saat var. **Gün**: Dünya’nın dönüşü. **Ay**: Ay’ın turu, 29,5 gün. **Yıl**: Güneş çevresindeki tur, 365 gün 5 saat 49 dakika. Sorun şu: hiçbiri ötekine **tam bölünmüyor**.',**U,a=ku(90,140,30,'#3f7fc0','gün',kara=1),b=ob('ay',240,140,gun=5,w=30,t='ay',tc=W),c=ku(390,140,34,'#ffd98a','yıl')),
  T('**Ay takvimi**: 12 × 29,5 = **354 gün**. Hicri takvim böyledir; bir aya 29, ötekine 30 gün verir. Yıldan 11 gün kısa olduğu için Ramazan her yıl **11 gün öne** gelir, 33 yılda bütün mevsimleri dolaşır.',yeni=1,a=cb(150,170,'Güneş yılı','365',c='#e0a030'),b=cb(330,165,'12 ay turu','354',c='#8a9aba')),
  T('**Güneş takvimi**: 365 gün; artan altı saat dört yılda bir gün eder, **29 Şubat** olur. Ama altı saat değil, 5 saat 49 dakika: 11 dakikalık fazla, yüzyıllar içinde birikti.',yeni=1,a=yazi(240,110,'5 sa 49 dk × 4 ≈ 1 gün − 45 dk',25,OR))),
 B('zaman','Kaybolan on gün',
  dict(t='MÖ 46',b='**Sezar**, karışan Roma takvimini düzeltir: 365 gün, dört yılda bir 366. Jülyen takvimi.',a=dict(a=kt(240,140,'365 + ¼',220,100,'#fff1cc',z1=34))),
  dict(t='1582',b='Baharın başı 21 Mart’tan **11 Mart’a** kaymış. Papa Gregorius on günü siler: 4 Ekim’in ertesi günü **15 Ekim** olur.',a=dict(a=kt(125,140,'4 Ekim',170,90,'#fff',z1=26),b=kt(355,140,'15 Ekim',170,90,'#fff',z1=26),o=ok(215,140,265,140))),
  dict(t='Yeni kural',b='100’e bölünen yıllar artık değil, **400’e** bölünenler artık. 1900 değildi, 2000’di, 2100 olmayacak. Hata: üç bin yılda **bir gün**.',a=dict(o=None,b=None,a=kt(240,140,'2000 ✓   2100 ✗',300,100,'#dcefdf',z1=30))),
  dict(t='1 Ocak 1926',b='Türkiye uluslararası takvime ve 24 saatlik güne geçer. Ondan önce işler hicri, vergi **rumi**, dış yazışmalar miladi takvimle yürürdü: aynı masada üç tarih.',a=dict(a=kt(240,140,'hicri · rumi · miladi',340,90,'#d5e6f2',z1=26)))),
 A('Hafta nereden geldi?',
  T('Yedi gün, gökte **yer değiştiren yedi ışıktan**: Güneş, Ay, Mars, Merkür, Jüpiter, Venüs, Satürn. Batı dillerinde gün adları hâlâ onlarındır: Monday **Ay** günü, Sunday Güneş günü.',**U,**{f'k{i}':ku(50+i*63,140,r,c,t) for i,(r,c,t) in enumerate([(24,'#ffd98a','Güneş'),(17,'#d8d2bd','Ay'),(13,'#d9704a','Mars'),(9,'#a9a493','Merkür'),(20,'#e6c9a0','Jüpiter'),(14,'#f3ecd0','Venüs'),(17,'#e8d29a','Satürn')])}),
  T('Nevruz, ekinoks, 21 Haziran, 21 Aralık: hepsi Dünya’nın yolundaki **dört köşe**. Takvim yokken köylü Ülker’e bakardı: sonbaharda akşam doğarsa ekim, baharda batarsa **hayvanı yaylaya çıkarma** vakti.',yeni=1,**U,g=ku(240,145,26,'#ffd98a'),h=ob('halka',240,145,w=100,c='#5b6b8c'),**{f'n{i}':ku(x,y,10,'#3f7fc0',t,kara=1) for i,(x,y,t) in enumerate([(140,145,'21 Mart'),(240,46,'21 Haziran'),(340,145,'23 Eylül'),(240,240,'21 Aralık')])})),
 tani('Takvimci',
  q3('2027’de Ramazan **şubatın ilk haftasında** başlıyor. On yıl sonra, 2037’de kabaca ne zaman?',dict(a=yazi(240,130,'10 yıl × 11 gün',32,OR)),['Ekim ortası','Haziran başı','Yine şubat'],'110 gün **öne**: şubattan geriye say, ekim ortası. Kışın oruç kısa, yazın uzun: 33 yılda herkes ikisini de yaşar.',['','Öne kayar, ileri değil.','Güneş takvimiyle bağlı değil.']),
  q3('29 Şubat’ta doğan biri **2096’da** doğum günü kutladı. Sonraki gerçek doğum günü?',dict(a=kt(240,140,'29 Şubat',220,100,'#fff',z1=32)),['2104','2100','2097'],'2100, 100’e bölünür ama 400’e bölünmez: **artık yıl değil**. Sekiz yıl bekler. Bunu yaşayacak insanlar bugün hayatta.',['','Kural orada araya giriyor.','Dört yılda bir.'])),tag='Öğren')

saat=D('saat','Güneş saati ve gerçek öğlen',9,
 A('Saat duvarda, öğlen gökte',
  F('1650’den bir duvar saati: pili, çarkı yok; sayıların üstünde bir **çubuğun gölgesi** gezer. Doğru yapılırsa bugün de birkaç dakikaya kadar doğrudur. Ama kolundaki saatle uyuşmaz. Hangisi yanlış?','gunessaati'),
  T('Hiçbiri. Dünya 24 saatte 360 derece döner: saatte **15 derece**, dört dakikada bir. Yani öğlen, doğudan batıya yürür: Iğdır’da Güneş tepedeyken Edirne’ye **bir saatten çok** var.',yeni=1,**U,d=ku(240,145,60,'#3f7fc0',kara=1),o=ok(330,60,150,60,'öğlen batıya yürür',c=SR,tc=SR)),
  T('Her şehrin kendi öğlenini kullanması trenler gelince çöktü: 1884’te dünya **dilimlere** bölündü. Türkiye bütün yıl tek saat kullanır; bu saat Iğdır’ın üstünden geçen **45. boylama** göredir.',yeni=1,a=kt(125,130,'İstanbul\n13.04',170,90,'#d5e6f2',z1=26),b=kt(355,130,'Iğdır\n12.04',170,90,'#f2d9a8',z1=26),c=yazi(240,225,'Güneş’in tepede olduğu an, kabaca',17,G1))),
 dict(t='isle',h='Yarım saatte güneş saati',b='Karton, kurşun kalem, iletki, düz ve güneşli bir yer. İşleri **sırayla** yap.',a=dict(z=KIR['zf'],zz=KIR['zz'],k=ob('kutu',240,170,w=220,h=20,t='',c='#efe6cf')),**{'is':[
  dict(t='Kartonu düz zemine koy, su terazisi ya da bir bardak suyla ayarla',ok='Eğik zeminde sabah ile akşam farklı ölçülür.',a=dict(k=dict(t=''))),
  dict(t='Kuzeyi bul',er='Önce düz bir zeminin olsun.',ok='Gece Kutup Yıldızı’ndan ya da öğlen **en kısa gölgenin** yönünden. Pusula Türkiye’de 5–6 derece **doğuya** sapar.',a=dict(o=ok(240,140,240,60,'kuzey',c=K))),
  dict(t='Çubuğu kuzeye doğru, enlemin kadar eğik dik',er='Çubuk kuzeye bakmalı; önce kuzeyi bul.',ok='İstanbul’da **41**, Antalya’da 37 derece. Çubuk artık Kutup Yıldızı’na, yani Dünya’nın eksenine **paralel**.',a=dict(o=None,c=ob('cizgi',240,162,x2=290,y2=100,c='#b8702e',w=6))),
  dict(t='Her saat başı gölgenin ucunu işaretle',er='Çubuk oynarsa bütün işaretler boşa gider: önce o sabitlenir.',ok='Dokuz işaret. Yarın bakınca saati gösterir; çubuk eksene paralel olduğu için **bütün yıl** geçerli.',a=dict(k=None,c=None,g=ob('gkgnom',240,140,sa=15)))]},ex='Dimdik çubuk da gölge verir ama saat çizgileri **mevsimle kayar**. Eğim, bütün sırdır.'),
 tani('Gölgenin söylediği',
  q3('Güneş saatinde gölge **öğleden sonrayı** gösterecek. Çubuğun hangi yanına düşer?',dict(g=ob('gkgnom',240,140,sa=12)),['Doğuya','Batıya','Güneye'],'Güneş batıya geçti, gölge **karşı tarafa**, doğuya düşer. Kuzey yarımkürede gölge soldan sağa yürür; ilk mekanik saatler onu taklit etti: **saat yönü** buradan gelir.',['','Orası sabahın yeri.','Türkiye’de gölge güneye hiç düşmez.']),
  q3('Aynı tatilde iki arkadaş: biri **Edirne’de**, biri **Hakkâri’de**. Akşam telefonlaşıyorlar, saat 19.30. Hakkâri’de hava karanlık. Edirne’de?',dict(**U,o=ok(400,70,90,70,'gece batıya yürür',c=AC,tc=AC),d=ku(240,160,60,'#3f7fc0',kara=1)),['Hâlâ aydınlık','Daha da karanlık','Aynı karanlık'],'Aralarında 18 derece: **72 dakika**. Aynı saati kullanırlar ama gökleri aynı değil.',['','Batıda gün daha geç biter.','Saat aynı, Güneş değil.'])),tag='Yap')

# ───────── Güneş sistemi
gezegenler=D('gezegenler','Sekiz dünya',11,
 A('İki aile',
  T('Güneş’e yakın dördü **kaya**: küçük, katı, basılabilir. Uzak dördü **dev**: gaz ve buz, basacak yer yok. Aralarında asteroit kuşağı: bir gezegen olamamış taşlar.',**U,**{f'k{i}':ku(x,150,r,c,t) for i,(x,r,c,t) in enumerate([(24,5,'#a9a493',''),(52,9,'#f3ecd0',''),(84,10,'#3f7fc0',''),(114,7,'#d9704a',''),(200,48,'#e6c9a0',''),(300,40,'#e8d29a',''),(380,22,'#b9e0ea',''),(440,21,'#7fb0e6','')])},a=Y(70,215,'kaya',18,AC),b=Y(320,235,'dev',18,AC)),
  T('Sırayı akılda tutmak için: **M**erkür, **V**enüs, **D**ünya, **M**ars, **J**üpiter, **S**atürn, **U**ranüs, **N**eptün. “**M**erak **V**eren **D**ayım **M**arketten **J**ambon, **S**üt, **U**n, **N**ane aldı.”',a=None,b=None)),
 B('kartlar','Yedi komşu',
  F('Bir günü **176 Dünya günü**. Gündüz 430, gece eksi 180 derece: ısıyı tutacak havası yok. Yılı yalnız 88 gün.','merkur','Merkür','bir günü iki yılı kadar'),
  F('En yakına gelen, **en sıcak** olan: 465 derece. Merkür’den uzak ama kalın karbondioksit havası ısıyı bırakmıyor. Havası denizde 900 metre derinlik kadar ezer. İnen araçlar iki saat dayandı.','venus','Venüs','sera etkisi neye benzer?'),
  F('Kurumuş ırmak yatakları, kutuplarda buz, 22 kilometrelik yanardağ. Bir günü 24 saat 37 dakika. Üstünde şu anda **tekerlekli robotlar** geziyor.','mars','Mars','bir zamanlar suluydu'),
  F('İçine 1.300 Dünya sığar. Kırmızı leke, en az yüz elli yıldır dönen, **Dünya’dan geniş** bir fırtına. Uydusu Europa’nın buzunun altında bizimkinden büyük bir okyanus olabilir.','jupiter','Jüpiter','ötekilerin toplamından ağır'),
  F('Halkaları 280.000 kilometre geniş, çoğu yerde **on, yirmi metre** kalın: tozdan eve kadar buz parçaları. Kendisi sudan hafif. Küçük bir teleskopla halka **görünür**; ilk gören kimse unutmaz.','saturn','Satürn','halkalı buz'),
  F('**Yan yatmış** döner, bir tekerlek gibi. Her kutbunda 42 yıl gündüz, 42 yıl gece. Çok eski bir çarpma onu devirmiş olabilir.','uranus','Uranüs','devrilmiş'),
  F('Görülmeden **hesapla bulundu**: Uranüs yolundan sapıyordu, onu çeken neydi? 1846’da kâğıttaki noktaya bakıldı, oradaydı. Rüzgârı saatte 2.000 kilometreyi geçer.','neptun','Neptün','kalemle bulunan')),
 A('Dokuzuncuya ne oldu?',
  F('**Plüton** 1930’da bulundu, 2006’da listeden çıktı. Çünkü benzerleri bulundu ve kural netleşti: gezegen, yolunu **temizlemiş** olmalı. Plüton’un yolu kalabalık. 2015’te yanından geçen araç üstünde dev bir **kalp** gördü.','pluto')),
 fms('Hangi gezegendesin?','Pencereden bakıp anlayacaksın.',[('v','Venüs'),('m','Mars'),('s','Satürn’ün uydusu')],
  ('🌅','Gün batımı mavi, gökyüzü tozlu pembe. Ağırlığın üçte bire inmiş','m','İnce tozlu hava ışığı bizdekinin tersine saçar: gökyüzü pembe, batan Güneş’in çevresi mavi.','Hangi gezegenin tozu paslı?'),
  ('♨️','Bulutlar sarı, hava çorba gibi, kurşun eriyor','v','465 derece ve asit bulutları. **En yakın** komşumuz, en kötü tatil.','Kurşun kaç derecede erir?'),
  ('💍','Gökyüzünün yarısını kaplayan ince, parlak bir çizgi var','s','Halkaya **yandan** bakıyorsun: çok ince olduğu için çizgi gibi görünür.','Kimin çizgisi bu?'),
  ('🏔️','Everest’in iki buçuk katı bir dağ, ama yamacı o kadar yatık ki dağda olduğunu anlamıyorsun','m','Olympus Dağı. Eteği Türkiye’nin **üçte birinden** geniş.','En yüksek yanardağ kimdeydi?')),
 tani('Mantığıyla',
  q3('Yeni bir gezegen keşfettin: yıldızına **çok yakın** ve hiç havası yok. Gecesi nasıl?',dict(**U,a=ku(90,145,60,'#ffd98a'),b=ob('kure',300,145,w=30,c='#a9a493',kara=0,golge=1)),['Dondurucu','Gündüz kadar sıcak','Ilık'],'Merkür gibi. Isıyı tutan **uzaklık değil havadır**. Venüs’ün gecesi gündüzü kadar sıcak, Ay’ın gecesi eksi 170.',['','Havası olsaydı doğruydu.','Arayı bulan şey, hava ve denizdir.']),
  q3('İki gezegende aynı anda doğum günü. Biri Merkür’de, biri Neptün’de, ikisi de Dünya hesabıyla **60 yaşında**. Yerel yıla göre?',dict(**U,g=ku(240,145,20,'#ffd98a'),h1=ob('halka',240,145,w=40,c='#a9a493'),h2=ob('halka',240,145,w=125,c='#7fb0e6'),m=ku(280,145,6,'#a9a493'),n=ku(115,145,11,'#7fb0e6'),t1=Y(300,175,'Merkür: 88 gün',15),t2=Y(110,185,'Neptün: 165 yıl',15)),['Merkür’deki 249, Neptün’deki daha 1 değil','İkisi de 60','Neptün’deki daha yaşlı'],'Neptün’ün yılı **165** Dünya yılı. Bulunduğu 1846’dan beri Güneş’i yalnız bir kez dolandı.',['','Yılın tanımı gezegene göre değişir.','Uzaktaki yavaş döner.'])),tag='Öğren')

hikaye=D('hikaye','Yıldızların adları nereden?',10,
 A('Arapça bir gökyüzü',
  T('**Altair**: uçan kartal. **Deneb**: kuyruk. **Betelgeuse**: Avcı’nın eli. **Aldebaran**: izleyen, çünkü Ülker’in ardından doğar. Adlar neden Arapça? Yunan bilgisi Bağdat’ta, Semerkant’ta **ölçülüp düzeltildi**.',g=gk('2026-08-10T22:30',130,66,110,l='lyr cyg aql',isim=1)),
  T('**Uluğ Bey**, 1437, Semerkant: kırk metrelik bir taş yayla 1.018 yıldızın yerini ölçtü. Teleskop yoktu. Bir yılın uzunluğunu **bir dakika** yanılgıyla buldu.',yeni=1,**ODG,a=ob('halka',240,250,w=170,c='#c9a86a'),b=kisi(110,240,c='#2f7d43',sapka='sarik'),c=yazi(270,170,'1.018 yıldız',24,SR))),
 B('kartlar','Aynı yıldızlar, başka masallar',
  dict(t='Demirkazık',i='Türk halkları',b='Kutup Yıldızı göğe çakılmış bir **kazık**. İki at, Akboz ve Gökboz, ona iple bağlı döner durur. Küçük Ayı’nın iki yıldızı.',yeni=1,a=dict(g=gk('2027-03-20T21:00',0,45,70,l='umi',isim=1))),
  dict(t='Yedi kardeş, bir kepçe',i='her halkta',b='Büyük Ayı: Anadolu’da **Yedigir** ya da Yedikardeş, Çin’de memurun tartısı, Amerika’da kepçe. Ayı, Yunan’ın: kıskanılan bir kızın dönüştüğü hayvan.',yeni=1,a=dict(g=gk('2027-04-15T21:30',20,60,70,l='uma',isim=1))),
  dict(t='Avcı ile Akrep',i='asla bir arada',b='Avcı “her hayvanı öldürürüm” diye övünür, onu bir akrep sokar. Tanrılar ikisini göğün **iki ucuna** koyar: Akrep doğarken Avcı batar. Kışın biri, yazın öteki.',yeni=1,a=dict(g=gk('2026-07-10T22:30',190,22,75,l='sco',isim=1))),
  dict(t='Andromeda’nın ailesi',i='sonbahar göğü',b='Kraliçe kızını över, deniz tanrısı kızar, kız kayaya zincirlenir; **Kanatlı At** ile kahraman yetişir. Kraliçe, Andromeda, Kanatlı At gökte **yan yanadır**.',yeni=1,a=dict(g=gk('2026-10-20T21:30',80,62,100,l='cas and peg',isim=1)))),
 G('Akrebin kalbi','**Temmuz gecesi**, güney ufku. Akrep’in kalbi turuncu bir yıldızdır; adı “Mars’ın rakibi” demek. Ona dokun.','2026-07-10T22:30',185,22,'antares',ciz2=['sco'],ad2=1,ip='Güneyde, alçakta, en parlak turuncu nokta.',ex='**Antares**. Güneş’in yerine konsaydı Mars’ı da içine alırdı.'),
 G('En uzak görebildiğin','**Ekim gecesi**. Kanatlı At’ın karesinden, Andromeda’nın iki yıldızı boyunca yürü, sonra yukarı kıvrıl: sönük, puslu lekeye dokun.','2026-10-20T21:30',80,62,'m31',ciz=['peg','and','cas'],ip='Andromeda çizgisinin ortasındaki yıldızdan yukarı, W’ye doğru.',ex='Bu ışık yola çıktığında yeryüzünde **insan yoktu**. Karanlık bir yerde çıplak gözle görünür: 2,5 milyon ışık yılı.'),
 A('Burçlar ve gökyüzü',
  T('Güneş, bir yılda on iki değil **on üç** takımyıldızın önünden geçer. Yılancı’yı astroloji saymaz. Üstelik iki bin yılda gök **bir burç** kaydı: “Koç” gününde Güneş artık Balık’tadır.',a=yazi(240,110,'12 değil 13',36,OR),b=yazi(240,170,'iki bin yılda bir burç kaydı',20,G1)),
  T('Kaymanın nedeni: Dünya’nın ekseni bir **topaç** gibi, 26.000 yılda bir tur yalpalar. Piramitler yapılırken kutbu başka yıldız gösteriyordu; 12.000 yıl sonra Vega gösterecek.',yeni=1,**U,d=ku(240,190,40,'#3f7fc0',kara=1),c=ob('cizgi',240,190,x2=285,y2=70,c=SR,w=4),h=ob('cizgi',195,70,x2=285,y2=70,c=AC,w=2),t=Y(320,60,'Kutup Yıldızı',16),u=Y(150,60,'12.000 yıl sonra: Vega',16))),
 tani('Gökten okumak',
  q3('Filmde aynı gece göğünde hem **Avcı** hem **Akrep** tepede parlıyor. Gökbilimci neden güler?',dict(g=gk('2027-01-15T21:30',165,36,75,l='ori',isim=1)),['İkisi birlikte görünmez','Akrep yalnız çöllerden görünür','Avcı yalnız gündüz çıkar'],'Göğün karşı uçlarındalar. Masal, gözlemi **ezberletiyor**: Akrep doğunca Avcı kaçar.',['','Türkiye’den de görünür, yazın.','Yazın gündüz göktedir ama göremezsin.']),
  q3('Yeni bir yıldız atlasında adı **al-** ile başlayan yıldızlar: Aldebaran, Algol, Alnilam. “Al” ne?',dict(a=kt(240,140,'al-gol · al-nilam',300,90,'#fff1cc',z1=30)),['Arapça bir ön ek','Yunanca yıldız sözcüğü','Yıldızı bulanın soyadı'],'İngilizcedeki “the” gibi, belirli bir şeyi gösterir: **alkol**, **algoritma**. Algol: “gulyabani”; çünkü üç günde bir gözle görülür biçimde sönüp geri parlar.',['','Yunancası “aster”.','Yıldızlara soyadı verilmezdi.'])),tag='Yap')

# ───────── Bakmak
durbun=D('durbun','Dürbün ve teleskop',10,
 A('Önce dürbün',
  F('Çoğu insanın ilk teleskobu dolapta çürür. Önce **dürbün**: 7×50 ya da 10×50. İlk sayı **büyütme**, ikincisi öndeki camın **çapı**, milimetre. Büyük cam çok ışık toplar; geceleyin asıl iş budur.','durbun'),
  T('Gözbebeğin karanlıkta 7 milimetre açılır. 50 milimetrelik cam onun **elli katı** ışık toplar: Jüpiter’in dört uydusu, Ay’ın çukurları, Ülker’in onlarca yıldızı.',yeni=1,**U,a=ob('daire',130,140,w=10,c='#b9c7e6'),b=ob('daire',330,140,w=74,c='#b9c7e6'),t1=Y(130,190,'göz, 7 mm'),t2=Y(330,240,'dürbün, 50 mm')),
  F('**Ülker**. Çıplak gözle altı yedi nokta, dürbünde bir avuç elmas. Şehirden bile güzel: dürbünün ilk hedefi olsun. Dirseğini bir yere daya; 10 kat büyütme, **titremeyi** de on kat büyütür.','ulker')),
 A('Teleskop: üç sayı',
  F('Üstünde **130/900** yazar. 130: aynanın çapı, milimetre. 900: **odak uzunluğu**. Kutudaki “525 kat büyütür!” yazısı ise bir uyarıdır: iyi teleskobun kutusunda çap yazar.','teleskop'),
  T('Büyütme = teleskobun odağı ÷ **göz merceğinin** odağı. 900 ÷ 25 = 36 kat. Merceği değiştirince büyütme değişir: **küçük sayı, büyük büyütme**.',yeni=1,a=yazi(240,120,'900 ÷ 25 = ×36',30,OR),b=yazi(240,175,'900 ÷ 10 = ×90',30,OR)),
  T('Sınır: çapın **iki katı**. 130 milimetreyle en çok 260. Üstü boş büyütmedir: resim irileşir, bulanır, kararır. Büyütme arttıkça **gördüğün alan** da daralır.',yeni=1,a=cb(150,130,'sınır','×260',c='#5fb36a'),b=cb(330,190,'kutudaki söz','×525',c='#c8553d'))),
 dict(t='gktel',h='Doğru merceği tak',tur=[
  dict(b='**Satürn**. Halkasını ayrı görmek için en az 100 kat gerek; sınırı da aşma. (Çizimde görüntü dört kat yakınlaştırıldı.)',foto='gky-saturn',ad='Satürn',aci=0.0125,kat=4,min=100,D=130,F=900,ep=[25,10,6,3],ex='×150. Gerçekte bir **mercimek** kadar görünür, ama halkası keskin. Kimse o ilk bakışı unutmaz.'),
  dict(b='**Ay’ın tamamı**, olabildiğince büyük. Ay gökte yarım derece yer tutar.',foto='gky-ay',ad='Ay',aci=0.52,min=60,D=130,F=900,ep=[25,10,6,3],ex='×90’da Ay, alanı **tam doldurur**. Göz kamaştırır; bir süre gece görüşünü yitirirsin.'),
  dict(b='**Orion Bulutsusu**: Avcı’nın kılıcında, yıldızların doğduğu gaz bulutu. Bir derece geniş ve **sönük**.',foto='gky-orion',ad='Orion Bulutsusu',aci=1.0,min=35,D=130,F=900,ep=[32,20,10,6],ex='Sönük ve geniş şeyde **az** büyütme kazanır: ışık küçük alanda toplanır. Gözünle renkleri göremezsin; bu pembe, saatlerce toplanan ışıktır. Sen **gümüşi** bir pus görürsün.')]),
 tani('Almadan önce',
  q3('Aynı para: **A** 70 mm çap, “450 kat”, ince ayaklı. **B** 150 mm çap, tahta kutulu, elle çevrilen Dobson.',dict(a=kt(125,130,'A\n70 mm, ×450',180,90,'#f6d9cf',z1=22),b=kt(355,130,'B\n150 mm, ×300',180,90,'#dcefdf',z1=22)),['B','A, daha çok büyütüyor','Fark etmez, ikisi de aynı göğe bakar'],'B dört kattan çok ışık toplar. A’nın gerçek sınırı **140**. Sallanan ayak ise her şeyi bozar. Kural: önce çap, sonra ayak, **en son** büyütme.',['','450 kat orada yalnız kutuda.','Topladıkları ışık çok farklı.']),
  q3('Teleskobu sıcak odadan balkona çıkardın. Jüpiter **kaynıyor**, dalgalanıyor.',dict(**ODG,a=ob('daire',240,120,w=30,c='#e6c9a0'),b=ob('halka',240,120,w=42,c='#8a7a55')),['Soğumasını beklerim','Daha büyük büyütme takarım','Aynayı bezle silerim'],'Yarım saat yeter. Ayna havadan sıcak: üstünde hava titreşir, yazın asfaltın üstü gibi. Komşunun **bacasının** üstünden bakma. Aynayı da silme: çizilir.',['','Titremeyi de büyütürsün.','Toz neredeyse zararsız, çizik kalıcı.'])),tag='Yap')

foto=D('foto','Gökyüzünün fotoğrafı',8,
 A('Telefonla olur mu?',
  F('Olur. Üç şey ister: **kımıldamayan** telefon, uzun **pozlama** (ışığın toplandığı süre) ve karanlık. Taşa yasla, zamanlayıcıyı kur, “gece” ya da “profesyonel” kipini aç.','goktasi'),
  T('Ama Dünya dönüyor: süre uzarsa yıldız **çizgi** olur. Sınır: **500 ÷ odak**. Telefonun geniş merceği 26 milimetreye denk: 500 ÷ 26 ≈ 19 saniye. Yakınlaştırırsan süre kısalır.',yeni=1,a=yazi(240,130,'500 ÷ 26 ≈ 19 saniye',30,OR)),
  F('Çizgiyi **isteyerek** de yapabilirsin: bir saat boyunca yüzlerce kare çek, üst üste koy. Ortadaki kımıldamayan nokta kim? Kutup Yıldızı. (Bu kare güney yarımküreden: orada merkezde parlak yıldız **yok**.)','izler')),
 fms('Ne kadar süre?','Üç ayaklı sehpa var. Deklanşör ne kadar açık kalsın?',[('k','Saniyenin yüzde biri'),('o','10–20 saniye'),('u','Bir saat, parça parça')],
  ('🌕','Dolunayın yüzü','k','Ay, güneşli bir **taş**: gündüz gibi çekilir. Uzun süre verirsen beyaz bir top olur. En sık hata bu.','Ay’ın üstü gece mi, gündüz mü?'),
  ('🌌','Samanyolu, karanlık yaylada','o','Yıldızlar nokta kalsın, sönük ışık toplansın. Ayarı (ISO) 1600–3200 yap.','500 kuralını hatırla.'),
  ('🌠','Kutup çevresinde yıldız izleri','u','Tek uzun poz yerine yüzlerce kısa kare: bir uçak ya da araba farı yalnız **bir** kareyi bozar.','Çizgi olması için ne gerek?'),
  ('🛰️','Uzay istasyonunun geçişi','o','Boydan boya bir **çizgi** çizer. Kadrajı geniş tut, geçişten iki saniye önce başlat.','İstasyon kaç dakikada geçiyordu?')),
 tani('Kare neden bozuk?',
  q3('Ay’ı çektin: **bembeyaz, parlak bir top**. Lekeler yok.',dict(**ODG,a=ob('daire',240,120,w=50,c='#ffffff')),['Ay’a dokunup kısarım','Gece kipini açar, beklerim','Flaş kullanırım'],'Telefon karanlık göğe göre ayarladı. Ay’a dokununca parlaklık ona göre ölçülür; güneş simgesini **aşağı** çek.',['','Işığı daha da toplar, daha beyaz olur.','Flaşın 384.000 kilometreyi bulmaz.']),
  q3('Samanyolu karende yıldızlar kısa **virgüller** gibi, ama yerdeki çadır net.',dict(g=gk('2026-08-10T23:00',190,40,80)),['Pozlama uzun','Sehpa sallanmış','Odak ayarı bozuk'],'Gök döndü. Sallansaydı çadır da çizilirdi. Süreyi yarıya indir, ISO’yu iki katına çıkar: aynı ışık, **nokta** yıldız.',['','O zaman çadır da net olmazdı.','Bozuk odakta yıldız yuvarlak leke olur.'])),tag='Yap')

# ───────── Uzay çağı
uydu=D('uydu','Düşmeden düşmek',10,
 A('Newton’un topu',
  T('1687. **Newton** hayal kurar: çok yüksek bir dağdan top at. Hızlı atarsan uzağa düşer. Daha hızlı: daha uzağa. Dünya yuvarlak; peki o kadar hızlı atarsan ki yer, top düştükçe **aynı ölçüde aşağı kıvrılsa**?',**U,d=ku(240,230,90,'#3f7fc0',kara=1),a=ok(240,130,330,170,c=SR),b=ok(240,130,380,230,c=SR)),
  T('Top düşmeye devam eder ama yere **hiç varamaz**. Yörünge budur: sürekli düşmek ve ıskalamak. Astronotlar yerçekimi olmadığı için değil, istasyonla **birlikte düştükleri** için yüzer.',yeni=1,**U,d=ku(240,145,70,'#3f7fc0',kara=1),h=ob('halka',240,145,w=100,c=SR),i=ob('daire',311,74,w=7,c=W))),
 dict(t='gkyor',h='Topu sen fırlat',tur=[
  dict(b='400 kilometre yukarıdasın, uzay istasyonunun yüksekliği. Topu öyle bir hızla at ki **yuvarlak** bir yörüngede kalsın.',is_='daire',ex='Saniyede 7,7 kilometre: İstanbul’dan Ankara’ya **bir dakikadan az**. Bir tur 92 dakika; istasyondakiler günde 16 gün doğumu görür.'),
  dict(b='Şimdi yolun öbür ucu **36.000 kilometreye** değsin: televizyon uydularının yeri. Yeşil kesikli çizgiye bak.',is_='uzak',ex='Roketler böyle yapar: önce oval yörünge, uçta bir itiş daha, yuvarlak olur. O yükseklikte bir tur **24 saat**: uydu gökte **duruyor** gibi görünür.'),
  dict(b='Topu Dünya’dan **sonsuza dek** kurtar.',is_='kac',ex='Kaçış hızı: 400 kilometreden 10,85, yerden 11,2 kilometre/saniye. Ay’a, Mars’a gitmenin **bilet fiyatı** budur.')]),
 B('kartlar','Üstünden geçenler',
  F('400 kilometre. Bir futbol sahası büyüklüğünde, 2000’den beri **hiç boş kalmadı**. Güneş batımından sonraki bir saat içinde, batıdan doğuya, sessiz ve titremeden geçer. Geçiş saatini uygulamalar söyler.','iss','Uzay istasyonu','çıplak gözle'),
  F('20.200 kilometre, otuzdan çok uydu. Her biri “saat şu, ben buradayım” der. Telefonun **dört uydunun** sinyal gecikmesini karşılaştırıp yerini bulur. Sana hiçbir şey sormazlar; yalnız dinlersin.','uydu','GPS','yerini söyleyen saatler'),
  ZZ('Türksat','36.000 kilometrede, ekvatorun üstünde, 42 derece doğu. Yerinde durduğu için çanağı **bir kez** ayarlarsın. Türkiye’de bütün çanaklar **güneye** bakar: pusulasız kaldıysan çatılara bak.',i='kımıldamayan',**ODG,a=ob('ev',150,240,s=1.3),b=ob('daire',208,160,w=16,c='#c9ced6'),o=ok(222,152,400,70,'güney',c=SR,tc=SR,ty=-26)),
  ZZ('Uydu sürüleri','Binlerce internet uydusu 550 kilometrede. Kırsala internet getirdi; gökbilimcilerin karelerine de **çizgi** çekti. Ömrü dolanlar düşüp yanar: yavaş, parçalanan kayan yıldız.',i='tren gibi dizili',g=gk('2026-08-10T22:30',300,45,80),**{f'u{i}':ob('daire',90+i*26,190-i*12,w=2.4,c=W) for i in range(12)})),
 tani('Yörüngeden sorular',
  q3('İstasyondaki astronot dışarıda **anahtarını bıraktı**. Anahtar nereye gider?',dict(**U,d=ku(240,330,190,'#3f7fc0',kara=1),a=kt(240,80,'istasyon',130,44,'#c9ced6'),b=ob('daire',330,84,w=5,c=SR)),['Yanında kalır','Hemen yere düşer','Uzayın derinine fırlar'],'Anahtar da saatte 28.000 kilometreyle gidiyordu; bırakınca **değişmez**. 2008’de bir alet çantası böyle kaçtı, dokuz ay döndü, sonra yandı.',['','Yan hızı kaybolmadı ki düşsün.','Onu iten bir şey yok.']),
  q3('Uydu alçalınca çok ince havaya sürtünüyor. Yavaşlıyor ama **turu kısalıyor**, yani daha hızlı dolanıyor. Nasıl olur?',dict(**U,d=ku(240,145,60,'#3f7fc0',kara=1),h=ob('halka',240,145,w=84,c=SR),i=ob('halka',240,145,w=120,c='#5b6b8c')),['Düştükçe hızlanır','Bir ölçüm hatası var','İnce hava onu ileri iter'],'Alçak yörünge daha hızlıdır. Yokuş aşağı bisiklet gibi: fren tutar, yokuş hızlandırır. İstasyon da bu yüzden ayda bir **yükseltilir**.',['','Hesap da gözlem de böyle.','Hava geri iter.'])),tag='Yap')
for q in uydu['steps'][1]['tur']: q['is']=q.pop('is_')

uzaycag=D('uzaycag','Yukarı çıkanlar',9,
 B('zaman','Altmış dokuz yılda',
  F('4 Ekim 1957. **Sputnik**: basketbol topundan büyük, dört antenli bir küre. Yaptığı tek şey “bip bip” demek. Bütün dünya radyodan dinledi; yarış başladı.','sputnik','1957'),
  F('12 Nisan 1961. **Yuri Gagarin**, 27 yaşında, marangoz bir babanın oğlu. 108 dakikada Dünya’yı dolandı, paraşütle bir tarlaya indi. Onu ilk gören, patates eken bir kadın ve torunuydu.','gagarin','1961'),
  F('24 Aralık 1968. **Apollo 8** Ay’ın çevresinde. Pencerede beklenmedik bir şey: Dünya **doğuyor**. “Ay’ı keşfetmeye gittik, Dünya’yı keşfettik” dediler. Çevre hareketinin simgesi oldu.','dunyadogusu','1968'),
  F('1977. İki **Voyager** yola çıkar: dört yıllık iş için. Hâlâ konuşuyorlar. 2026’nın sonunda birincisi yaklaşık **bir ışık günü** uzakta: “nasılsın” desen cevap iki günde gelir. İçinde altın bir plak: 55 dilde selam, biri Türkçe.','voyager','1977'),
  F('25 Aralık 2021. **James Webb**: altı buçuk metrelik altın kaplı ayna, katlanıp fırlatıldı, uzayda açıldı. Isıyı görür: tozun arkasını ve evrenin **ilk gökadalarını**. 1,5 milyon kilometre uzakta; tamire gidilemez.','webb','2021'),
  ZZ('2024','19 Ocak. **Alper Gezeravcı**, uzaya çıkan ilk Türkiye vatandaşı. Uzay istasyonunda iki haftayı aşkın kaldı, on üç deney yaptı: bitki, kas hücresi, alev.',**U,d=ku(240,330,190,'#3f7fc0',kara=1),a=kt(240,90,'istasyon, 400 km',220,60,'#c9ced6',z1=20)),
  F('Nisan 2026. **Artemis II**: elli üç yıl sonra ilk kez insanlar Ay’a kadar gidip döndü. Dört kişi, on gün.','artemis','2026')),
 A('Neden bu kadar pahalı?',
  T('Bir roketin **onda dokuzu yakıttır**. Çünkü yakıtı kaldırmak için de yakıt gerekir. Yükün payı yüzde üç, dört: bir kamyonun, bir çanta taşımak için kendini yakması gibi.',a=cb(130,170,'yakıt','%90',c='#c8553d'),b=cb(250,14,'gövde','%6',c='#8a8f96'),c=cb(360,7,'yük','%4',c='#5fb36a')),
  T('2015’te bir roketin ilk katı ilk kez **geri dönüp ayaklarının üstüne** indi. Uçağı her seferden sonra çöpe atmayı bırakmak gibi: fiyat birkaç kat düştü, uydu sayısı patladı.',yeni=1,**ODG,a=ob('kutu',240,160,w=26,h=130,t='',c='#e6e9ee'),b=ob('cizgi',227,222,x2=205,y2=244,c='#c9ced6',w=5),c=ob('cizgi',253,222,x2=275,y2=244,c='#c9ced6',w=5),o=ok(330,60,330,200,'geri iniyor',c=SR,tc=SR,tx=62))),
 tani('Uzayda günlük hayat',
  q3('Astronot altı ay sonra döndü. **Yürümekte zorlanıyor**. Neden?',dict(**ODG,a=kisi(240,240,c='#e07a2a',yuz='uzgun')),['Kas ve kemik yük taşımayınca eridi','Uzayda oksijen az','Çok uyudu'],'Ayda yüzde bir kemik gider. Bu yüzden her gün **iki saat** spor yaparlar, lastiklerle koşu bandına bağlanarak.',['','İçerideki hava deniz seviyesindekiyle aynı.','Uykuları genelde kısadır.']),
  q3('Mars’taki robota “dur, uçurum var!” diyeceksin. Sinyal **12 dakikada** gidiyor.',dict(**U,a=ku(90,145,30,'#3f7fc0','Dünya',kara=1),b=ku(390,145,20,'#d9704a','Mars'),o=ok(130,130,360,130,'12 dakika',c=SR,tc=SR)),['Robot kendi karar vermeli','Daha güçlü anten kurarım','Daha erken uyanırım'],'Işıktan hızlı mesaj yok. O yüzden robotlar taşı **kendileri görüp** dolanır; insan yalnız “şu tepeye git” der.',['','Anten sinyali güçlendirir, hızlandırmaz.','Gecikme yine 12 dakika.'])),tag='Öğren')

# ───────── Yıldızlar ve gökadalar
omur=D('omur','Bir yıldızın ömrü',10,
 A('Doğum',
  F('**Orion Bulutsusu**: Avcı’nın kılıcındaki puslu nokta. İçinde şu anda yüzlerce yıldız doğuyor. Gaz kendi ağırlığıyla çöker, sıkışır, ısınır.','orion'),
  T('Merkez **on milyon dereceyi** geçince hidrojen helyuma dönüşmeye başlar. Kaybolan azıcık madde ışık olur. Yıldız artık bir **denge**: ağırlık içeri iter, ışık dışarı.',yeni=1,**U,a=ku(240,145,60,'#ffd98a'),**{f'i{i}':ok(x,y,x2,y2,c=AC) for i,(x,y,x2,y2) in enumerate([(110,145,170,145),(370,145,310,145)])},t1=Y(110,120,'ağırlık'),t2=Y(240,232,'ışık dışarı iter',17,SR)),
  T('Güneş 4,6 milyar yaşında, **yarı yolda**. Her saniye dört milyon ton hafifler; buna rağmen beş milyar yıl daha yeter.',yeni=1,a=cb(150,85,'yaşı','4,6 milyar',c='#e0a030'),b=cb(330,95,'kalanı','5 milyar',c='#5fb36a'))),
 dict(t='gkomur',h='Yıldızın ağırlığını seç',tur=[
  dict(b='Dünya’da düşünen canlı **4,5 milyar yılda** çıktı. Yıldızın en az o kadar yansın ama **olabildiğince ağır** olsun.',lo=1.12,hi=1.31,az='Yeterince yaşar, ama daha ağırı da yeterdi. Ömrü 4,5 milyar yıla yaklaştır.',cok='Bu yıldız, canlılar daha **tek hücreliyken** söner. Hafiflet.',ex='Biraz ağırlaşınca ömür **hızla** kısalıyor. Ağır yıldızın yakıtı çok ama savurganlığı daha çok.'),
  dict(b='Patlasın ve geriye 20 kilometrelik **nötron yıldızı** bıraksın.',lo=8,hi=20,az='Bu, sessizce söner: geriye beyaz cüce kalır.',cok='Bu kadarı nötron yıldızında durmaz, **kara deliğe** çöker.',ex='Bir çay kaşığı nötron yıldızı, **bir dağ** kadar ağırdır.'),
  dict(b='En sönük, en kırmızı, en **uzun ömürlü** cins: evrendeki yıldızların dörtte üçü böyle. Ömrü yüz milyar yılı aşsın.',lo=0.12,hi=0.44,az='Daha hafifi yıldız olamaz, içi tutuşmaz.',cok='Hâlâ fazla parlak. Cimri olmalı.',ex='**Kırmızı cüce**. Evren 13,8 milyar yaşında: bugüne kadar **hiçbiri** yaşlılıktan ölmedi. En yakın komşumuz Proxima böyledir ve çıplak gözle görünmez.')]),
 A('Ölüm',
  T('Güneş’in sonu: şişer, Merkür’ü ve Venüs’ü yutar, **kırmızı dev** olur. Sonra dış katlarını üfler; ortada Dünya büyüklüğünde, sönen bir kor kalır: **beyaz cüce**.',**U,a=ku(120,145,26,'#ffd98a','bugün'),b=ku(270,145,76,'#ff8a5a','kırmızı dev'),c=ku(420,145,6,'#e8f0ff','beyaz cüce')),
  F('Ağır olanlar **patlar**: süpernova. 1054’te Çinliler gündüz görünen bir yıldız yazdı; yirmi üç gün sürdü. Yerinde bugün bu bulut var: **Yengeç Bulutsusu**. Ortasında saniyede otuz kez dönen bir nötron yıldızı.','yengec'),
  F('En ağırların çöküşünü hiçbir şey durduramaz: **kara delik**, ışığın bile çıkamadığı yer. 2019’da bir tanesinin çevresindeki kızgın gazın resmi çekildi. Bunun ağırlığı **altı buçuk milyar Güneş**.','karadelik'),
  T('Kanındaki **demir**, dişindeki kalsiyum, soluduğun oksijen: hepsi bir yıldızın içinde pişti ve patlayınca saçıldı. Güneş ikinci ya da üçüncü kuşaktır; sen de.',yeni=1,**U,a=kisi(240,240,c='#4a6a8a',yuz='mutlu'),t=Y(240,60,'yıldız tozu',26,SR))),
 tani('Renkten oku',
  q3('Avcı’da **Betelgeuse** turuncu, **Rigel** mavi. İkisi de dev. Hangisi **daha serin**?',dict(g=gk('2027-01-15T21:30',165,40,60,l='ori',isim=1)),['Betelgeuse','Rigel','İkisi aynı'],'Demirci gibi düşün: önce kızıl, sonra sarı, en sıcakta **mavi beyaz**. Betelgeuse yarın da patlayabilir, yüz bin yıl sonra da. Patlarsa yarım ay kadar parlar, bize zararı olmaz.',['','Mavi 12.000 derece dolayında.','Renkleri farklıysa sıcaklıkları da.']),
  q3('“Kara delik her şeyi **emer**; Güneş kara deliğe dönüşse Dünya’yı yutar” diyor arkadaşın.',dict(**U,a=ku(150,145,8,'#000000'),h=ob('halka',150,145,w=14,c='#ff9a5a'),b=ku(360,145,14,'#3f7fc0','Dünya',kara=1),c=ob('halka',150,145,w=210,c='#3a4a6a')),['Dünya aynı yolda dönmeye devam eder','Dünya bir yılda içine düşer','Dünya uzaya fırlar'],'Ağırlık aynı, uzaklık aynı: **çekim aynı**. Yalnız kararır ve donardık. Güneş zaten bunun için çok hafif.',['','Çekim bir süpürge değil.','Çekim azalmadı ki.'])),tag='Yap')

gokada=D('gokada','Samanyolu ve ötesi',9,
 A('Şehrimiz',
  F('Yaz gecesi, karanlık bir yer: gökyüzünü bölen o bant **Samanyolu**. Yassı bir tepside yüz milyarlarca yıldız; biz tepsinin **içindeyiz**, kenardan bakıyoruz. Koyu yarıklar boşluk değil, toz.','samanyolu'),
  F('Dışarıdan baksaydın buna benzerdi. Bir uçtan ötekine **100.000 ışık yılı**. Güneş merkezden 26.000 ışık yılı uzakta, bir kolun kenarında. Bir turu 230 milyon yıl: son turun başında **ilk dinozorlar** vardı.','galaxy'),
  F('En yakın büyük komşu **Andromeda**: 2,5 milyon ışık yılı. Bize yaklaşıyor. Birkaç milyar yıl sonra birleşebiliriz; son hesaplara göre ihtimal **yarı yarıya**. Yıldızlar çarpışmaz: araları çok boş.','andromeda')),
 B('adim','Uzağı nasıl ölçüyorlar?',
  dict(b='Metre götüremezsin. Gökbilimciler bir **merdiven** kurar: her basamak bir sonrakini ölçer.',a=dict(**U,a=Y(240,150,'dört basamak',30,SR))),
  ZZ('Radar','Yakındaki gezegenlere radyo dalgası yolla, dönüşünü ölç. Güneş sistemi böyle **metresine** kadar biliniyor.',**U,a=ku(90,145,26,'#3f7fc0','Dünya',kara=1),b=ku(390,145,18,'#f3ecd0','Venüs'),o=ok(126,132,362,132,'gidiş dönüş',c=SR,tc=SR,iki=1)),
  ZZ('Parmak kayması','Parmağına bir sol, bir sağ gözünle bak: yer değiştirir. Dünya ocakta ve temmuzda yolunun **iki ucundadır**: yakın yıldızlar kayar. Ne kadar az kayarsa o kadar uzak.',**U,g=ku(90,145,14,'#ffd98a'),a=ku(90,60,9,'#3f7fc0','ocak',kara=1),b=ku(90,230,9,'#3f7fc0','temmuz',kara=1),y=ku(330,145,7,W),c=ob('cizgi',90,60,x2=460,y2=195,c=AC,w=2),d=ob('cizgi',90,230,x2=460,y2=95,c=AC,w=2)),
  ZZ('Bilinen ampul','Bazı yıldızlar nabız gibi parlar; nabzı yavaş olan **gerçekte daha parlaktır**. 1912’de **Henrietta Leavitt** buldu. Gerçek parlaklığı bilince sönüklükten uzaklığı çıkarırsın.',**U,a=ku(130,145,26,'#ffe9a8','yakın'),b=ku(350,145,9,'#ffe9a8','uzak')),
  ZZ('Kızaran ışık','Uzak gökadaların ışığı **kırmızıya** kayar: uzay gererken dalgayı da uzatır. Ne kadar kırmızı, o kadar uzak. 1929, Hubble: **evren genişliyor**.',**U,**{f'k{i}':ku(70+i*85,145,18-i*2.4,c) for i,c in enumerate(['#cfe0ff','#ffe9c0','#ffc890','#ff9a5a','#e2583a'])},t=Y(240,220,'uzaklaştıkça kırmızı',18,KR)),giris=1),
 A('Boş görünen nokta',
  F('Hubble göğün **bomboş** bir noktasına, dolunayın onda birinden küçük bir yere, on bir gün baktı. Çıkan bu: her leke bir yıldız değil, bir **gökada**. On bin tane. En uzağının ışığı 13 milyar yıldır yolda.','hubble'),
  T('Bütün göğe yayarsan **yüz milyarlarca** gökada eder. Evrenin merkezi yok: her yerden bakan, ötekilerin kendisinden uzaklaştığını görür, kabaran hamurdaki **üzümler** gibi.',yeni=1,**{f'u{i}':ob('daire',130+(i%4)*74,90+(i//4)*62,w=9,c='#5a3a2a') for i in range(12)},h=ob('kutu',240,152,z=-3,w=330,h=220,t='',c='#ecd3a2'))),
 tani('Ölçek',
  q3('Bir yıldızın ocak ve temmuz fotoğrafları **birebir aynı**; hiç kaymamış. Ne anlarsın?',dict(**U,a=ku(150,145,8,W),b=ku(330,145,8,W)),['Çok uzakta: kayma ölçülemiyor','Çok yakında','Dünya dönmemiş'],'Kayma azaldıkça uzaklık artar. Gaia uydusu, Ay’daki bir **madeni parayı** seçecek kadar küçük kaymaları ölçtü: iki milyara yakın yıldız.',['','Yakın olan en çok kayar.','Dünya altı ayda yolunun öbür ucuna geçti.']),
  q3('Teleskopla 5 milyar ışık yılı uzakta bir gökada gördün. Orada biri **aynı anda** bize bakıyor. Dünya’yı nasıl görür?',dict(**U,a=ku(90,145,20,'#3f7fc0','biz',kara=1),b=ku(390,145,16,'#ffc890','onlar'),o=ok(125,130,360,130,'5 milyar yıl',c=SR,tc=SR)),['Dünya daha yok','Dinozorlarla','Bugünkü hâliyle'],'Bizden 5 milyar yıl önce çıkan ışığı görüyor; Dünya **4,5 milyar** yaşında. Bakmak hep geçmişe bakmaktır, karşılıklı olsa bile.',['','O, 100 milyon ışık yılı uzaktan bakan için.','Işık daha yolda.'])),tag='Öğren')

gece=D('gece','Gece planı',8,
 A('Karanlığı bulmak',
  F('Gözleminin düşmanı bulut değil, **sokak lambası**. Şehirden 60–80 kilometre uzakta, önünde dağ olan bir vadi yeter. Işık kirliliği haritalarında mavi ve gri yerlere bak: Toroslar, Doğu Anadolu, Kazdağı.','isikkirli'),
  T('Göğün ne kadar karanlık olduğunu Küçük Ayı söyler. Yedi yıldızının **hepsini** sayabiliyorsan orası çok iyi. Yalnız üçünü görüyorsan şehirdesin.',yeni=1,g=gk('2027-03-20T21:30',5,40,60,l='umi',isim=1)),
  T('Tarih: **yeni aya** yakın hafta sonu. Dolunay, bütün sönük şeyleri siler. Meteor gecesine dolunay denk geldiyse yarıdan azını görürsün.',yeni=1,**U,a=ob('ay',130,140,gun=0.6,w=46,t='git',tc=W),b=ob('ay',350,140,gun=14.8,w=46,t='bekle',tc=W))),
 fms('Çantaya girsin mi?','Ağustos, yayla, meteor gecesi. Saat 23–03 arası.',[('e','Alırım'),('h','Bırakırım')],
  ('🧥','Kışlık mont ve uyku tulumu','e','Ağustosta bile yaylada gece 5 derece. Kımıldamadan yatmak insanı **çok** üşütür.','Dört saat yerde yatacaksın.'),
  ('🔭','Teleskop','h','Meteor için **zararlı**: göğün binde birini görürsün. En iyi alet çıplak göz ve şezlong.','Nereden çıkacağını biliyor musun?'),
  ('🔦','Kırmızı bantla kaplı el feneri','e','Kırmızı ışık gece görüşünü bozmaz.','Alışman kaç dakika sürüyordu?'),
  ('📱','Telefonum, tam parlaklıkta, yıldız uygulamasıyla','h','Bir bakış, yirmi dakikalık alışmayı **siler**. Alacaksan ekranı kırmızıya çevir.','Beyaz ekran göze ne yapıyor?')),
 G('Meteorların kapısı','**12 Ağustos 2027**, 23.30, kuzeydoğu. Perseidler, W’nin altındaki kahramanın yıldızından saçılır gibi görünür: **Mirfak**. Ona dokun.','2027-08-12T23:30',35,38,'mirfak',ciz=['cas'],ip='W’nin altına, ufka doğru in; orada tek başına parlak.',ex='Kapıya **bakma**: meteorlar oradan yelpaze gibi açılır; en uzun izler kapıdan uzakta olur. Tepeye bak. O gece Ay ilk dördünü geçmiş: gece yarısından sonra batınca gök kararır.'),
 karar('Yayla gecesi',
  dict(z='23.10, vardınız',b='Üç araba, on kişi. Çocuklar “hani yıldız?” diyor. Herkes telefonuna bakıyor, bir arabanın farı açık.',a=dict(**ODG,a=kisi(120,240,c='#4a6a8a'),b=kisi(220,240,c='#8a5a4a',boy='cocuk'),c=ob('araba',380,240,s=0.8)),
   o=[['Farları söndürür, “20 dakika telefon yok” derim','On beşinci dakikada bir çocuk “**bulut mu o?**” dedi. Samanyolu’ydu.'],['Uygulamayı açıp tek tek gösteririm','Ekran parlak, gök siyah. Yarım saat sonra herkes üşüdü.']]),
  dict(z='01.30',b='Kırk meteor saydınız. Aşağıdaki köpekler havlıyor; araba yolunun çukurunda bir **genç**, telefonunu arıyor.',a=dict(c=None),
   o=[['Kırmızı fenerle iner, birlikte ararım','Buldunuz. Dönüşte herkes çöpünü de topladı: karanlık yerler, temiz kalırsa **açık** kalır.','son','Bir gece, on kişi'],['Farları yakarım, daha çabuk olur','Buldunuz ama on kişinin gözü yirmi dakika geri gitti.','son','Çabuk ama pahalı']]),
  ex='TÜBİTAK her yaz ücretsiz bir **gözlem şenliği** düzenler; yeri değişir (2025 Erzurum, 2026 Afyonkarahisar), başvuru baharda, kurayla.'),tag='Yap')

sinav=D('sinav','Gökyüzü sınavı',9,
 G('Bir','**Nisan gecesi**. Kepçenin sapını kıvrımı boyunca uzat; vardığın turuncu yıldıza dokun.','2027-04-15T22:30',72,60,'arcturus',fov=100,ip='Sapın son iki yıldızının çizdiği yayı doğuya doğru sürdür.',ciz2=['uma','boo'],goster=[['alkaid','arcturus',1]],ex='**Arcturus**, “ayının bekçisi”. Göğün dördüncü parlağı.'),
 G('İki','**Aralık akşamı**, çizgi yok. Avcı’nın kemerini sağa yukarı uzat, turuncuyu geç, **küçük yıldız öbeğine** var.','2026-12-28T20:30',135,52,'alcyone',ip='Aldebaran’ı geç, aynı yönde devam et: minik, sık bir kepçe.',ciz2=['ori','tau'],goster=[['alnitak','alcyone',1]],ex='**Ülker**. Çoban takviminin saati.'),
 fms('Doğru mu, efsane mi?','Bir kısmını artık açıklayabilirsin.',[('d','Doğru'),('e','Efsane')],
  ('🌞','Yazın Dünya Güneş’e daha yakındır','e','Temmuzda en **uzaktayız**. Yazı eğiklik yapar.','Ocakta neredeydik?'),
  ('👨‍🚀','İstasyonda yerçekimi neredeyse yoktur','e','Buradakinin onda dokuzu. Birlikte **düşüyorlar**.','Newton’un topu ne yapıyordu?'),
  ('🌗','Yarım ayda dürbünle daha çok ayrıntı görülür','d','Gölge sınırında dağlar kabarır.','Gölge ne zaman uzun?'),
  ('🌠','Kayan yıldız, düşen bir yıldızdır','e','Kum tanesi kadar taş, yüz kilometre yukarıda yanar.','Yıldız düşse Dünya kalır mıydı?'),
  ('🔭','Teleskopta en önemli sayı çaptır','d','Işık toplar ve büyütmenin **sınırını** koyar.','Kutudaki 525 kat neydi?'),
  ('🩸','Kanımızdaki demir yıldızlarda oluştu','d','Patlayan yıldızların mirası.','Yengeç Bulutsusu ne saçtı?')),
 karar('Yolunu kaybettin',
  dict(z='Kasım, 22.00, dağ yolu',b='Telefonun şarjı yok, sis dağıldı, gök açık. Köy **kuzeyde**. Kepçe ağaçların arkasında.',a=dict(g=gk('2026-11-20T22:00',0,56,100,l='cas',isim=1)),
   o=[['W’yi bulur, ortadaki ucundan aşağı inerim','Kutup Yıldızı. Tam altına bir **ağaç** seçtin, ona yürüdün.'],['En parlak yıldıza doğru giderim','En parlak yıldız Sirius: gece boyunca **yer değiştirir**, güneydoğudan doğar. Ters yön.']]),
  dict(z='Saat olmadan',b='Ay **yarım**, solu aydınlık, doğu ufkundan yeni çıktı. Saat kabaca kaç?',a=dict(g=None,**ODG,a=ob('ay',240,150,gun=22,w=40)),
   o=[['Gece yarısı dolayı','Solu aydınlık yarım ay **son dördün**: gece yarısı doğar. Köye bir saat var, vaktin de.','son','Göğü okudun'],['Akşam yedi','O, dolunayın saati olurdu.','son','Beş saat şaştın']]),
  ex='Pusula, saat, takvim, harita: hepsi yukarıdaydı. Bu gece bir dakika **pencereye** çık.'),tag='Yap')
REV=[dict(k='Ay’ın lekeleri',v='Donmuş lav ovaları. Işınlı parlak çukur: Tycho.'),dict(k='Büyük gelgit',v='Yeni ay ve dolunayda: Güneş ile Ay aynı çizgide çeker.'),dict(k='Ramazan neden kayar?',v='12 Ay turu 354 gün: yıldan 11 gün kısa.'),dict(k='Artık yıl kuralı',v='4’e bölünür; 100’e bölünen değil, 400’e bölünen artık. 2100 değil.'),dict(k='Güneş saatinin çubuğu',v='Kuzeye bakar, enlem kadar eğik durur.'),dict(k='Gezegen sırası',v='Merkür, Venüs, Dünya, Mars, Jüpiter, Satürn, Uranüs, Neptün.'),dict(k='Teleskop büyütmesi',v='Teleskobun odağı ÷ merceğin odağı. En çok çapın iki katı.'),dict(k='Yıldız fotoğrafı süresi',v='500 ÷ odak uzunluğu, saniye.'),dict(k='Yörünge',v='Sürekli düşmek ve ıskalamak. 400 km’de saniyede 7,7 km.'),dict(k='Ağır yıldızın ömrü',v='Kısa: yakıtı çok, savurganlığı daha çok.'),dict(k='Mavi mi turuncu mu sıcak?',v='Mavi beyaz daha sıcak.')]
