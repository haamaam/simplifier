"""İkinci Dünya Savaşı, birinci yarı (ikinci-dunya-savasi.py kullanır)."""
from osmanli_ortak import *
F=FF('ikd-')
_kisi=kisi
def kisi(x,y=235,/,**k): return _kisi(x,y,**dict(dict(yuz='duz'),**k))   # nobody smiles by default here
AX='#b98a52';OC='#dcc09a';MT='#7f9bb8';SV='#8fa06a';MA='#a3231b';MM='#2f5a8a'
L1='Almanya ve ortakları';L2='Britanya, Fransa ve ortakları';L3='Sovyetler Birliği'
POLB='BLBA UKVO UKGA LTVI'
SOV='RUS UKR BLR UKRI KAZ UZB TKM KAB GEO GEAB GEBA GEAH AZE ARM'
DOGU='BLR UKR UKRI UKVO BLBA UKGA LTU LVA EST LTVI RUS'
def bl(ad,lej,renk,il,x,y): return dict(ad=ad,lej=lej,renk=renk,il=il,x=x,y=y)
BOLGE=dict(
 alm=bl('Almanya',L1,AX,'DEU PLDE RUKA',11.2,51.6),avs=bl('Avusturya',L1,AX,'AUT',14.2,47.6),
 ita=bl('İtalya',L1,AX,'ITA ITTR HRIS ALB',12.4,43),lib=bl('Libya (İtalya’nın)',L1,AX,'LBY',17.5,28.5),
 mac=bl('Macaristan',L1,AX,'HUN',19.3,47.1),rom=bl('Romanya',L1,AX,'ROU RODO ROTR ROBU UKCE MDA BGDO',25,45.8),
 cek=bl('Çekoslovakya','1938’de bağımsız',NT:='#d9d3c4','CZE SVK UKZA',16.6,49.4),
 pol=bl('Polonya',L2,MT,'POL PLPO PLGA '+POLB,21.5,52.2),
 fra=bl('Fransa',L2,MT,'FRA FRVI FRAL',2.4,46.7),gbr=bl('Britanya',L2,MT,'GBR',-1.6,52.7),mis=bl('Mısır (Britanya üsleri)',L2,MT,'EGY',29.6,26.8),
 sov=bl('Sovyetler Birliği',L3,SV,SOV,36,54.5),
 tur=bl('Türkiye','Tarafsız','#d9c98a','TUR TRTR TRKA',34,39))
H=harita(BOLGE,DENIZ)
Y=yerkur({
'berlin':('Berlin','Almanya',52.52,13.40,'başkent','Savaşın karar verildiği ve bittiği şehir.'),
'munih':('Münih','Almanya',48.14,11.58,'Eylül 1938','Dört devlet, Çekoslovakya’yı masaya çağırmadan böldü.'),
'viyana':('Viyana','Avusturya',48.21,16.37,'Mart 1938','Almanya’ya katıldı.'),
'prag':('Prag','Çekoslovakya',50.08,14.43,'Mart 1939','Alman ordusu direnişle karşılaşmadan girdi.'),
'varsova':('Varşova','Polonya',52.23,21.01,'başkent','1939’da bombalandı, 1943’te gettosu, 1944’te kendisi ayaklandı.'),
'danzig':('Danzig','bugün Gdańsk',54.35,18.65,'1 Eylül 1939','Savaşın ilk top sesleri.'),
'katin':('Katin','Smolensk yakını',54.77,31.79,'1940','Yaklaşık 22 bin Polonyalı esir, Sovyet kararıyla kurşuna dizildi.'),
'paris':('Paris','Fransa',48.86,2.35,'başkent','14 Haziran 1940’ta düştü, 25 Ağustos 1944’te kurtuldu.'),
'sedan':('Sedan','Ardenler',49.70,4.94,'Mayıs 1940','Tankların ormandan çıktığı yer.'),
'dunkirk':('Dunkirk','Fransa',51.03,2.38,'Haziran 1940','338 bin asker denizden kaçırıldı.'),
'vichy':('Vichy','Fransa',46.13,3.43,'1940–44','Almanya ile iş birliği yapan Fransız hükümetinin merkezi.'),
'londra':('Londra','Britanya',51.51,-0.13,'başkent','57 gece üst üste bombalandı.'),
'bletch':('Bletchley','Britanya',52.0,-0.74,'şifreciler','Enigma mesajlarının okunduğu gizli köşk.'),
'coventry':('Coventry','Britanya',52.41,-1.51,'Kasım 1940','Bir gecede merkezi yandı.'),
'lenin':('Leningrad','bugün Petersburg',59.93,30.32,'872 gün','Kuşatmada yaklaşık bir milyon insan öldü, çoğu açlıktan.'),
'moskova':('Moskova','Sovyetler Birliği',55.75,37.62,'başkent','Alman öncüleri Aralık 1941’de 30 km yakınındaydı.'),
'kiev':('Kiev','bugünkü Ukrayna',50.45,30.52,'Eylül 1941','600 binden çok Sovyet askeri kuşatıldı.'),
'stalin':('Stalingrad','bugün Volgograd',48.71,44.51,'1942–43','Savaşın dönüm noktalarından biri.'),
'kursk':('Kursk','Sovyetler Birliği',51.73,36.19,'Temmuz 1943','En büyük tank savaşlarından biri.'),
'baku':('Bakü','Sovyetler Birliği',40.41,49.87,'petrol','Alman ordusunun 1942’deki asıl hedefi.'),
'trablus':('Trablus','Libya',32.89,13.18,'liman','Rommel’in yakıtının geldiği liman.'),
'tobruk':('Tobruk','Libya',32.08,23.96,'liman','Altı kez el değiştiren çölün tek büyük limanı.'),
'alamein':('El Alamein','Mısır',30.83,28.95,'Ekim 1942','Deniz ile geçilmez çukur arasında 60 km.'),
'iskender':('İskenderiye','Mısır',31.20,29.92,'liman','Britanya donanmasının üssü.'),
'ausch':('Auschwitz','işgal altındaki Polonya',50.03,19.18,'1940–45','Yaklaşık 1,1 milyon insan burada öldürüldü.'),
'babi':('Babi Yar','Kiev',50.47,30.45,'Eylül 1941','İki günde 33.771 Yahudi kurşuna dizildi.'),
'rodos':('Rodos','İtalya’nın adası',36.44,28.22,'1944','Konsolos Ülkümen’in görev yeri.'),
'amst':('Amsterdam','Hollanda',52.37,4.90,'saklanan aile','Anne Frank günlüğünü burada yazdı.'),
'ankara':('Ankara','Türkiye',39.93,32.86,'başkent','İki tarafın da büyükelçilerinin aynı baloda dans ettiği şehir.'),
'istanbul':('İstanbul','Türkiye',41.01,28.97,'karartma','Geceleri ışıkları söndürülen, casus dolu liman.'),
'adana':('Adana','Türkiye',37.00,35.32,'Ocak 1943','İnönü ile Churchill bir tren vagonunda buluştu.'),
'norm':('Normandiya','Fransa',49.36,-0.75,'6 Haziran 1944','Beş kumsal, bir gün, 156 bin asker.'),
'calais':('Calais','Fransa',50.95,1.86,'yanlış adres','Almanların çıkarmayı beklediği yer.'),
'dresden':('Dresden','Almanya',51.05,13.74,'Şubat 1945','Bombardımanda yaklaşık 25 bin kişi öldü.'),
'yalta':('Yalta','Kırım',44.49,34.16,'Şubat 1945','Üç lider savaş sonrasını konuştu.'),
'potsdam':('Potsdam','Almanya',52.40,13.06,'Temmuz 1945','Almanya’nın bölünmesi kesinleşti.')},'berlin londra viyana sedan lenin kiev norm ausch bletch vichy potsdam','ikd-')
def er(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='migfer',c='#6b7050'),**k)))
def cb(x,h,t,d='',c='#8a9aba',y=220,w=70): return ob('cubuk',x,y,h=h,w=w,t=t,d=d,c=c)
CAM=dict(zf=ob('fon',240,145,z=-9,c='#cbd0cd'),zz=ob('zemin',240,240,z=-8,c='#7d6a4a'))
KAR=dict(zf=ob('fon',240,145,z=-9,c='#cfd8e2'),zz=ob('zemin',240,232,z=-8,c='#f3f6fa'))
COL=dict(zf=ob('fon',240,145,z=-9,c='#e4eef2'),zz=ob('zemin',240,236,z=-8,c='#dcc48f'))
def MA_(*a,**k): return dict(m=dict(M('',*a,**k)['a']['m']))
def P(b,bo=160,en=12,gen=125,t=None,i=None,yeni=0,**o):   # Pacific
  r=dict(b=b,a=dict(m=dict(dict(k='ikpas',x=240,y=145,bo=bo,en=en,gen=gen,il='',yaz='',oklar='',halka=''),**o)))
  if t:r['t']=t
  if i:r['i']=i
  if yeni:r['yeni']=1
  return r
JP=' '.join(k+':#d98f6a' for k in 'JPN KOR PRK'.split())

# ───────── 1
yol=D('yol','Yirmi yıllık mola',11,
 B('zaman','İki savaş arasında Almanya',
  ZZ('1919','Birinci Dünya Savaşı’nı kaybeden Almanya **Versay** antlaşmasını imzaladı: toprak kaybı, 100 bin kişilik ordu sınırı, ağır tazminat. Uçak ve tank yasak. Sağdaki soldaki herkes bu kâğıttan nefret etti.',**ODA,a=ob('belge',240,130,w=190,h=150,t='Versay\n1919',z1=26)),
  ZZ('1932','Dünya ekonomik bunalımı. **Altı milyon** Alman işsiz. Düzen ve iş vadeden, suçu Yahudilere ve Versay’a atan Nazi partisi mecliste birinci oldu.',**KIR,**{f'k{i}':kisi(60+i*60,236,c=c,yuz='uzgun',sapka='kasket') for i,c in enumerate(['#5a5648','#4a525e','#6a5a4a','#50564a','#5a4a4a','#44505a','#66604e'])}),
  ZZ('1933','**Hitler** başbakan oldu. Aylar içinde öteki partileri kapattı, basını susturdu, ilk toplama kampını açtı.',**ODA,a=ob('gazete',240,140,s=1.9)),
  ZZ('1935–36','Yasak kalktı saydı: zorunlu askerlik, hava kuvveti, tank. 1936’da askersiz olması gereken **Ren** bölgesine yürüdü. Fransa ve Britanya protesto etti, kıpırdamadı.',**KIR,a=ob('sstank',150,236),b=er(270,236,adim=1,c='#7a7f72'),c=er(330,236,adim=1,c='#7a7f72'),d=er(390,236,adim=1,c='#7a7f72'))),
 A('Üç ülke, üç harita',
  M('Hitler ne istediğini 1925’te yazmıştı: Versay’ı silmek, bütün Almanları tek devlette toplamak ve **doğuda** Slavların toprağına yerleşmek. Buna “yaşam alanı” diyordu.',51,19,3000,bolge='alm',oklar='15.5,51.6 20,51.8 26,51.5:#a3231b:9'),
  M('**İtalya’da** Mussolini 1922’den beri iktidardaydı. Akdeniz’de yeni bir Roma istiyordu; 1935’te Etiyopya’ya saldırdı. Milletler Cemiyeti kınadı, petrolünü kesmedi.',40,14,3000,bolge='ita lib'),
  P('**Japonya** 1931’de Çin’in kuzeyini, 1937’de geri kalanını işgale girişti. Nankin’de haftalar içinde, çoğu tahmine göre yüz binden çok sivil ve esir öldürüldü. Asya’da savaş 1939’dan **önce** başlamıştı.',118,34,58,yeni=1,il=JP,oklar='126,42 121,40 116,38:#a3231b|128,32 121.5,31.5 117,31.8:#a3231b',yaz='Nankin@118.8,32.0|Tokyo@139.7,35.7')),
 B('adim','Kan dökülmeden büyümek',
  M('1938 başı. Hitler sınır sınır ilerliyor. Her adımda **öteki ülkelerin ne yaptığına** bak.',49.5,14,1900,bolge='alm avs cek pol',goster='berlin'),
  M('Ordu **Avusturya’ya** girdi. Sokaklarda çiçek atanlar da vardı, aynı gün dükkânından sürüklenen Yahudiler de. Dünya: protesto notası.',48.5,14,1500,t='Mart 1938: Avusturya',bolge='alm avs cek pol',goster='viyana berlin',oklar='12.2,48.9 13.4,48.4 15.4,48.2:#a3231b:8'),
  F('Sırada Çekoslovakya’nın Almanca konuşulan kenarı: **Südet**. Münih’te dört lider masada; Çekler kapıda bekletildi. Soldan ilk Chamberlain, ortada Hitler. Bölge Almanya’ya verildi.','munih','Eylül 1938: Münih'),
  M('Altı ay sonra Hitler “son isteğim” dediği şeyin ötesine geçti ve **Prag’a** girdi. Burada Alman yoktu. Britanya ve Fransa bu kez Polonya’ya söz verdi: sana saldırırsa **savaşırız**.',49.5,16,1500,t='Mart 1939: Prag',boya='CZE:#b98a52 SVK:#dcc09a UKZA:#d9d3c4',bolge='alm avs pol',goster='prag berlin varsova',oklar='13.3,51.6 13.9,50.9 14.3,50.3:#a3231b:8'),
  M('Birbirinin baş düşmanı iki devlet, Hitler’in Almanya’sı ile **Stalin’in** Sovyetler Birliği saldırmazlık anlaşması yaptı. **Gizli** ekinde Doğu Avrupa aralarında bölünmüştü. Hitler artık iki cepheden korkmuyordu.',53,24,2600,t='23 Ağustos 1939',boya='POL:#dcc09a PLPO:#dcc09a PLGA:#dcc09a BLBA:#c3cda8 UKVO:#c3cda8 UKGA:#c3cda8 LTVI:#c3cda8 LVA:#c3cda8 EST:#c3cda8 FIN:#c3cda8',bolge='alm avs sov',lejek='#dcc09a=Almanya’nın payı|#c3cda8=Sovyet payı',cizgi='21.6,54.0 21.1,52.6 21.2,51.6 22,50.2 22.6,49.2:#1d1d22:3:1'),giris=1),
 kk('Neville Chamberlain, Britanya başbakanı','Münih, sen olsan?',
  dict(z='Eylül 1938',b='Hitler Südet’i istiyor, vermezsen savaş. Yirmi yıl önceki savaşta 750 bin ölü verdiniz. Halkın barış istiyor, hava savunman **bir yıl** geride. Çekoslovakya’nın sağlam kaleleri ve iyi bir ordusu var.',a=dict(**ODA,a=kisi(140,238,c='#33353d',biyik=1,t='sen'),b=ob('belge',330,140,w=130,h=110,t='Südet?',z1=22)),
   o=[['İmzalar, zaman kazanırım','Havaalanında kâğıdı sallayıp “çağımızda barış” dedin. Alkışlandın. Çekler kalelerini savaşmadan teslim etti.'],['Reddeder, savaşı göze alırım','Fransa isteksiz, sömürgeler isteksiz. Bugün savaşsaydınız Almanya daha zayıftı; siz de.']]),
  dict(z='Kasım 1938',b='Hitler’in sözüne güvenmeli mi? Bakanların ikiye bölündü.',a=dict(b=ob('gazete',330,140,s=1.4)),
   o=[['Uçak ve radar siparişini ikiye katlarım','1940’ta o radarlar Britanya’yı kurtaracak.','son','Zamanı iyi kullandın'],['Söz verdi, tasarruf ederim','Altı ay sonra Prag’daydı.','son','Kâğıda güvendin']]),
  ex='Münih bugün “**taviz**” sözcüğünün simgesi. Tarihçiler ikiye ayrılır: kimi “Hitler’i 1938’de durdurmak daha ucuzdu” der, kimi “kazanılan yıl Britanya’yı kurtardı.”'),
 tani('Neden durmadı?',
  q3('Ren, Avusturya, Südet, Prag. Hitler her adımdan sonra neden **bir sonrakine** cesaret etti?',MA_(49.5,14,1900,bolge='alm avs cek pol'),['Bedel ödemedi','Halkı onu zorluyordu','Orduları sınırsızdı'],'Generalleri bile 1938’de “bu ordu hazır değil” diyordu. Her başarı onları **susturdu**, Hitler’i haklı çıkardı.',['','Eylül 1938’de Berlinliler sessizdi; savaş istemiyorlardı.','Tersine: eksikleri çoktu.']),
  q3('Stalin neden düşmanı Hitler’le el sıkıştı? Kendi hesabı neydi?',MA_(53,24,2800,bolge='alm avs sov pol'),['Zaman ve toprak kazanmak','Nazizmi beğenmesi','Britanya’nın ricası'],'Ordusunun üst kademesini iki yıl önce kendisi **tasfiye etmişti**, hazır değildi. Batılılarla görüşmeleri de sonuçsuz kalmıştı. Dokuz gün sonra savaş başladı.',['','İkisi yıllarca birbirine karşı propaganda yaptı.','Britanya anlaşmadan şok oldu.'])),tag='Öğren')

# ───────── 2
eylul=D('eylul','1 Eylül 1939',10,
 A('Uydurma bir baskın',
  T('**31 Ağustos gecesi.** Polonya üniformalı adamlar sınırdaki bir Alman radyosunu basıp Lehçe bağırdı. Hepsi Alman polisiydi. Yanlarına “kanıt” olarak bir tutuklunun cesedini bıraktılar.',**GECE,a=ob('kutu',330,190,w=120,h=70,t='RADYO',c='#c9b98a',z1=20),b=er(120,238,c='#5b6148'),c=er(190,238,c='#5b6148')),
  F('Sabah Hitler “**karşılık veriyoruz**” dedi. Bir buçuk milyon asker sınırı geçti. Bu ünlü karede sınır kapısını söküyorlar; sahne fotoğrafçı için birkaç gün sonra **yeniden** oynandı.','polonya'),
  M('Üç yandan saldırı, bir ay. Britanya ve Fransa **3 Eylül’de** savaş ilan etti ama batıda kıpırdamadı. 17 Eylül’de Polonya’ya doğudan **Sovyet** ordusu girdi: gizli ekin sırası gelmişti.',52,20.5,1500,bolge='alm pol sov',boya='CZE:#b98a52 SVK:#dcc09a AUT:#b98a52',goster='varsova danzig',oklar='15.6,52.4 17.8,52.3 20.2,52.2:#a3231b:8|21.6,54.0 21.4,53.2 21.2,52.7:#a3231b:7|18.4,50.4 19.6,51.0 20.7,51.8:#a3231b:7|28.5,53.4 26,53 24.2,52.6:#5a6e34:8|27.5,50.3 25.6,50.2 24.2,50.2:#5a6e34:8')),
 B('kartlar','Yeni olan neydi?',
  ZZ('Telsizli tank','1918’de tank piyadenin yanında yürürdü. Şimdi tanklar **bir arada**, her birinde telsiz: komutan önde, savaş sürerken yön değiştiriyor.',i='hız',**KIR,a=ob('sstank',130,236),b=ob('sstank',270,236),c=ob('sstank',410,236),d=ob('balon',130,150,t='sağa!')),
  F('**Stuka**: neredeyse dik dalıp bombayı hedefin üstüne bırakan uçak. Topçunun yetişemediği yerde tankın önünü açtı. Tekerindeki düdük korkutmak içindi.','stuka','Pike uçağı','uçan top'),
  ZZ('Kuşat, geç','Kaleye saldırma; **yanından geç**, arkasını kes. Yakıtı ve emri gelmeyen ordu birkaç günde çöker. Gazeteciler buna **yıldırım savaşı** (Blitzkrieg) dedi.',i='yöntem',a=ob('kutu',240,140,w=110,h=70,t='kale',c='#c9c2b0',z1=20),b=ok(110,60,230,60,c=MA,w=8),c=ok(230,60,360,140,c=MA,w=8),d=ok(110,225,230,225,c=MA,w=8),e=ok(230,225,360,150,c=MA,w=8)),
  ZZ('At','Filmlerde görünmeyen: Alman ordusunun **beşte dördü** yürüyerek gitti, topunu at çekti. 1941’de Rusya’ya 600 binden çok at girecek.',i='eski olan',**KIR,a=ob('at',150,238,s=1.9),b=er(290,238,adim=1),c=er(355,238,adim=1),d=er(420,238,adim=1))),
 B('soru','Polonya’dan sonra',
  ZZ('Süvariler tanklara mı saldırdı?','**Hayır.** Bir süvari alayı piyadeyi bozdu, sonra gelen zırhlıların ateşinde kaldı. Ertesi gün getirilen gazetecilere “tanklara mızrakla saldırdılar” denildi. Propaganda, sonra efsane oldu.',**KIR,a=ob('at',240,238,s=2.2)),
  M('Sovyetler esir aldığı subay, polis, öğretmen yaklaşık **22 bin** Polonyalıyı 1940’ta gizlice öldürdü. Mezarlar 1943’te bulundu; Moskova suçu Almanlara attı ve ancak **1990’da** kabul etti.',54,26,1700,t='Doğuda ne oldu?',bolge='alm sov',boya='POL:#dcc09a PLPO:#dcc09a PLGA:#dcc09a BLBA:#c3cda8 UKVO:#c3cda8 UKGA:#c3cda8',goster='katin varsova moskova'),
  ZZ('Batıda neden kimse savaşmadı?','Sekiz ay boyunca Fransız sınırında neredeyse sessizlik. İngilizler **oturma savaşı** dedi. Fransızlar 1914’ü hatırlıyor, beton **Maginot** hattının arkasında bekliyordu.',**CAM,a=ob('kutu',240,200,w=300,h=80,t='MAGINOT',c='#a8a49a',z1=26),b=ob('zemin',240,240,z=2,c='#7d6a4a')),
  M('Nisan 1940: Almanya **Danimarka’yı** bir sabahta, **Norveç’i** iki ayda aldı. İsveç’in demiri kışın Norveç limanından geçiyordu. Londra’da Chamberlain düştü; yerine **Winston Churchill** geldi.',61,12,2600,t='Kuzeyde ne oldu?',bolge='alm gbr',boya='DNK:#dcc09a NOR:#dcc09a',oklar='10,54.8 10.2,56:#a3231b:7|7,55 5.5,58.5:#a3231b:7|5,56.5 7.5,62.5 13,66.5:#a3231b:6',yaz='demir yolu@16.5,68.3')),
 tani('İyi bak',
  q3('Filmlerde Alman ordusu tank ve kamyondan ibaret. Gerçekte topların çoğunu ne çekiyordu?',dict(**KIR,a=ob('kutu',240,170,w=120,h=70,t='?',z1=40)),['At','Kamyon','Tren'],'On tümenden yalnız biri ikisi tam motorluydu. Çoğu **1914’teki gibi** yürüyordu: hızlı uç ile yavaş gövde arasında boşluk açılacak.',['','Kamyon ve yakıt hep yetmedi.','Cepheye kadar ray gitmez.']),
  q3('Polonya’nın iki müttefiki savaş ilan etti ama yardım etmedi. Bu Polonyalıların aklında **hangi** soru olarak kaldı?',MA_(51,14,2600,bolge='alm pol fra gbr sov'),['Verilen sözün değeri ne?','Hangi tank daha iyi?','Neden kış erken geldi?'],'“Danzig için ölmeli mi?” diye soruyordu bir Paris gazetesi. Dokuz ay sonra Paris’in **kendi** sırası geldi.',['','Polonya’nın tankı azdı ama asıl dert yalnızlıktı.','Eylül kuru ve sıcaktı; tanklar için kusursuz.'])),tag='Öğren')

# ───────── 3
SW='6.0,49.5 7.0,49.1 8.1,49.0 7.6,48.1 7.55,47.6'
fransa=D('fransa','Altı hafta',11,
 A('Herkes aynı planı bekliyordu',
  M('Fransızlar 1914’ün tekrarını bekledi: Alman ordusu **Belçika’nın düzünden** gelir. En iyi birliklerini oraya koydular. Doğudaki sınır betonla kapalı. Ortada bir orman var: **Ardenler**. “Oradan tank geçmez.”',50,5,900,bolge='alm fra',boya='',goster='paris sedan',yaz='Maginot@6.6,48.9',oklar='2.8,50.3 3.9,50.7 4.6,51.0:#2f5a8a:7'),
  T('Alman general **Manstein** tersini önerdi: kuzeyde gösteri yap, asıl darbeyi ormandan vur. 41 bin araç, dört dar yolda, **250 kilometrelik** trafik kuyruğu. Fransız pilotlar gördü, haber verdi. Karargâh inanmadı.',yeni=1,**KIR,a=ob('agac',60,238,s=1.4),b=ob('agac',420,238,s=1.4),c=ob('sstank',170,238),d=ob('sstank',300,238),e=ob('agac',235,232,z=-1,s=1.2))),
 dict(t='ghcephe',h='Mayıs 1940: orak darbesi',b='Kahverengi yan Alman ordusunda. **Orman** çıkışını ve çizginin denize değdiği anı izle.',goster='paris dunkirk sedan',en=49.6,boy=4.4,km=900,yon='d',alan='NLD BEL LUX FRA FRAL FRVI DEU',renk=[AX,'#a9bdd0'],adlar=['Almanya','Fransa ve ortakları'],kare=[
  dict(t='10 Mayıs',b='Şafakta Hollanda ve Belçika’ya paraşütçüler iniyor. Fransızların ve İngilizlerin en iyi birlikleri **kuzeye koşuyor**. Tuzak tam da bunu istiyordu.',p='7.0,53.2 6.8,52.2 6.0,51.6 6.0,50.7 6.1,50.1 '+SW,ok='2.9,50.4 4.0,50.8 4.8,51.0:#2f5a8a:6'),
  dict(t='14 Mayıs',b='Tanklar üç günde ormandan çıkıp **Sedan’da** ırmağı geçti. Önlerinde yedek birlik yok. Rotterdam bombalandı, Hollanda ertesi gün teslim oldu.',p='4.6,52.4 4.4,51.7 5.0,51.1 4.9,50.5 4.6,50.1 4.3,49.7 4.9,49.55 5.6,49.5 '+SW,ok='6.1,50.1 5.4,49.9 4.6,49.75:#a3231b:8',g='ikd-stuka'),
  dict(t='20 Mayıs',b='On günde **denize** vardılar. Kuzeydeki bir milyondan fazla asker arkadan kesildi. Tanklar yakıtı köy benzinliklerinden doldurdu.',p='3.4,51.45 3.7,51.0 3.4,50.5 2.9,50.35 2.2,50.4 1.55,50.45 1.5,50.2 2.2,49.95 3.4,49.65 4.9,49.55 '+SW,ok='4.6,49.8 3.2,50.0 1.8,50.25:#a3231b:8'),
  dict(t='4 Haziran',b='**Dunkirk** kumsalı boşaldı: 338 bin asker denizden Britanya’ya geçti. Bütün toplar, tanklar ve kamyonlar kumda kaldı.',p='2.5,51.15 2.4,51.05 1.9,50.95 1.6,50.6 1.55,50.3 1.5,50.15 2.2,49.9 3.4,49.6 4.9,49.5 '+SW,ok='2.2,51.1 1.6,51.25 1.0,51.3:#2f5a8a:6',g='ikd-dunkirk'),
  dict(t='22 Haziran',b='Paris savaşmadan verildi. Fransa **ateşkes** imzaladı. Kuzey ve batı kıyısı işgal altında; güneyde Alman isteklerine uyan **Vichy** hükümeti.',p='-1.9,48.7 -1.3,47.0 -1.3,45.0 -1.2,43.5 -0.4,44.6 0.6,46.6 3.2,46.6 5.0,46.8 6.0,46.4 6.3,46.3')],
  tur=[dict(b='Kuzeydeki ordunun **arkası kesildi**.',kare=[2],ip='Kahverengi dil denize hangi karede değdi?',ex='Buna “orak darbesi” dendi. Fransızların tankı daha çok ve daha kalındı; ama dağınıktı ve çoğunda **telsiz yoktu**.'),
       dict(b='Britanya ordusunun **insanı** kurtuldu, silahı kurtulmadı.',kare=[3],ip='Kıyıda minicik bir cep kalan kare.',ex='Churchill’in cümlesi: “Savaşlar **tahliyeyle** kazanılmaz.”')]),
 B('kartlar','Bir kumsal, bir vagon, bir mikrofon',
  F('Dokuz gün. Donanma gemilerinin yanına yüzlerce **balıkçı teknesi, vapur, yat** geldi: derin gemiye götürmek için. Askerler suya girip omuzlarına kadar sırada bekledi.','dunkirk2','Küçük gemiler','26 Mayıs – 4 Haziran'),
  ZZ('Durma emri','Tanklar limana yirmi kilometredeyken **üç gün** durduruldu. Neden? Bataklık zemin, yorgun tanklar, Göring’in “uçaklarım bitirir” sözü. Hitler’in İngilizleri bilerek bıraktığına dair kanıt yok.',i='24 Mayıs',**KIR,a=ob('sstank',150,236),b=ob('kutu',340,150,w=120,h=80,t='DUR',c='#b5302a',tc='#fff',z1=34)),
  F('Hitler ateşkesi, Almanya’nın 1918’de teslim olduğu **aynı vagonda** imzalattı. Vagon bunun için müzeden çıkarıldı. Sonra Almanya’ya götürülüp yok edildi.','vagon','Aynı vagon','Compiègne'),
  F('Az tanınan bir general, **Charles de Gaulle**, BBC’den konuştu: “Fransız direnişinin alevi sönmeyecek.” O gün az kişi duydu; sonra direnişin adı oldu. (Fotoğraf 1941’den.)','degaulle','Londra’dan bir ses','18 Haziran')),
 tani('Masada kim haklı?',
  q3('Fransız tankı daha çok, zırhı daha kalındı. Neden **yetişemedi**?',dict(**KIR,a=ob('sstank',140,236,c='#4a6a8a'),b=ob('sstank',340,236)),['Emir çok yavaş geliyordu','Askerler savaşmadı','Benzin bulamadılar'],'Karargâhta telsiz bile yoktu; emir motosikletle gidiyordu. Alman komutan ise tankın **içindeydi**. Altı haftada 60 bine yakın Fransız askeri öldü.',['','60 bine yakın ölü bunun tersini söylüyor.','Alman tankları köy pompasından doldurdu.']),
  q3('Haziran 1940. Fransa düştü, Britanya **yalnız**. Hitler barış önerdi. Churchill reddetti. Elinde ne vardı?',MA_(51,4,1900,bolge='alm gbr',boya='FRA:#dcc09a BEL:#dcc09a NLD:#dcc09a DNK:#dcc09a NOR:#dcc09a LUX:#dcc09a FRAL:#b98a52 POL:#dcc09a PLPO:#dcc09a'),['Deniz, donanma, 700 avcı uçağı','Dunkirk’ten getirilen tanklar','Amerika’nın verdiği asker'],'Alman ordusu Manş’ı geçmek için önce **gökyüzünü** almak zorundaydı. Sıradaki savaş yalnız havada oldu.',['','Hepsi kumsalda kaldı.','Amerika bir buçuk yıl daha tarafsız kalacak.'])),tag='Yap')

# ───────── 4
britanya=D('britanya','Radar odası',11,
 A('Gökyüzü olmadan olmaz',
  M('Hitler’in planı: Temmuz–Eylül 1940’ta Britanya’nın avcı uçaklarını bitir, sonra denizi geç. Havacılık bakanı **Göring** dört gün yeter dedi.',51.2,1,900,bolge='gbr alm',boya='FRA:#dcc09a BEL:#dcc09a NLD:#dcc09a',goster='londra calais',oklar='2.6,50.6 1.6,51.0 0.6,51.3:#a3231b:7|-0.6,49.4 -0.9,50.2 -1.0,50.8:#a3231b:7'),
  F('Kıyı boyunca bu direkler. **Radar**: radyo dalgası yolla, uçaktan **yansıyanı** dinle. Uçaklar daha Fransa üstünde toplanırken ekranda belirir. İngilizlerin havada boşuna nöbet tutması gerekmez.','radar')),
 B('adim','Haber nasıl uçağa ulaşır?',
  T('Radar tek başına yetmez. Asıl buluş, haberin **dört dakikada** pilota ulaşmasıydı.',**derin(140),a=ob('ikucak',240,80,c='#8a9099'),b=ok(240,250,240,110,c='#2f7d43',w=4,dash=1)),
  ZZ('Direk','Dalga gitti, geldi. Uzaklık ve kabaca sayı belli. Radar kıyıdan **denize** bakar; uçak içeri girince onu göremez.',a=ob('kutu',110,180,w=16,h=160,t='',c='#5b6270'),b=ok(130,120,330,80,'dalga',c=MM,dash=1),c=ob('ikucak',390,70,c='#8a9099')),
  ZZ('Gözcü','İçeride otuz bin gönüllü, **dürbünle**: tip, sayı, yön, yükseklik. Telefon açar.',**KIR,a=kisi(200,236,c='#5b6148',sapka='kasket'),b=ob('balon',300,110,t='Yirmi Heinkel,\nkuzeye!')),
  ZZ('Masa','Haberler büyük bir haritalı masada toplanır. Kadın hava kuvvetleri üyeleri tahta işaretleri çubukla iter. Komutan **yukarıdan** bakar ve filo sayar.',**ODA,a=ob('kutu',240,190,w=300,h=60,t='İNGİLTERE',c='#cfe0c0',z1=22),b=kisi(100,240,kad=1,uzun=1,c='#4a5a7a'),c=kisi(380,240,kad=1,uzun=1,c='#4a5a7a')),
  F('Pilotlar koşar, **Spitfire** ve Hurricane’ler havalanır. Az uçak, doğru yerde, doğru anda. “İnsanlık tarihinde bu kadar çok kişi bu kadar azına borçlanmadı.”','spitfire','Kalkış'),giris=1),
 A('Masanın kuralı',
  T('İki tür iz gelir. **Bombardıman** uçağı ağırdır: kalabalık, saatte 350 km, 4–5 km yüksekte. Onu durdurman gerek; havaalanlarını vurur.',a=ob('ikucak',240,120,s=2.4,c='#6b7050',motor=1),b=yazi(240,215,'350 km/sa · 4–5 km',24,K)),
  T('**Avcı** uçağı hafiftir: 500 km/sa, 8 km yüksekte. Bomba taşımaz; tek işi senin avcılarını havaya çekip vurmak. Komutan **Keith Park’ın** kuralı: yalnız avcı geliyorsa **kalkma**.',yeni=1,a=ob('ikucak',240,90,s=1,c='#b98a52'),b=yazi(240,215,'500 km/sa · 8 km',24,MM))),
 dict(t='ikradar',h='Masanın başındasın',b='Her iz için kaç filo kalkacak? Her **45 bombardıman** uçağına bir filo gerek. Kalkan filo yakıt alıp **iki dalga** sonra hazır olur. Yalnız avcıysa yerinde kal.',hv=4,ak=[
  dict(n=60,y=4,h=340,tip='bom',b='Calais üstünde toplanıp geliyorlar.'),
  dict(n=40,y=8,h=510,tip='av',b='Kıyıya paralel dolaşıyorlar.'),
  dict(n=90,y=5,h=350,tip='bom',b='Thames ağzına doğru.'),
  dict(n=45,y=4,h=330,tip='bom',b='Tek küme, Kent’e.'),
  dict(n=70,y=8,h=520,tip='av',b='Gözdağı mı, hazırlık mı?'),
  dict(n=130,y=5,h=340,tip='bom',b='Bugünün en büyük kümesi.'),
  dict(n=30,y=9,h=530,tip='av',b='Aceleci bir iz.'),
  dict(n=90,y=4,h=350,tip='bom',b='Akşam güneşini arkalarına aldılar.')],
  ex='Park tam böyle yaptı. Göring “son elli Spitfire” diye müjdelerken karşısına hep yenileri çıktı. Alman istihbaratı sayıyı **hep az** tahmin etti. (Gerçekte yükseklik ölçümü kabaydı; burada kolaylaştırdık.)'),
 A('Bir gecenin sonucu',
  F('24 Ağustos gecesi Alman uçakları yanlışlıkla **Londra’ya** bomba bıraktı. İngilizler Berlin’i vurdu. Öfkelenen Hitler havaalanları yerine şehre döndü: **Blitz**. Thames kıvrımının üstünde bir bombardıman uçağı.','londra'),
  T('Londra **57 gece** üst üste. Halk metroda uyudu. İngiltere’de altı yılda 60 bin sivil öldü. Ama havaalanları nefes aldı; çıkarma ertelendi, bir daha gündeme gelmedi.',yeni=1,**GECE,**{f'k{i}':kisi(70+i*85,240,c=c,yuz='uzgun',boy='cocuk' if i%2 else '') for i,c in enumerate(['#5a4a6a','#6a5a3a','#4a5a6a','#7a4a3a','#4a6a5a'])},m=ob('kutu',240,60,w=220,h=46,t='UNDERGROUND',c='#2f4a8a',tc='#fff',z1=24))),
 tani('Az uçakla',
  q3('Almanların uçağı daha çoktu. Vurulan İngiliz pilot neden çoğu kez **ertesi gün** yine uçuyordu?',MA_(51.2,0.6,700,bolge='gbr',goster='londra calais'),['Kendi toprağına düşüyordu','Paraşütü daha iyiydi','Uçağı düşmüyordu'],'Alman pilot ise esir düştü. Üstelik avcısının Londra üstünde yakıtı **on dakika** yetiyordu.',['','Paraşütler benzerdi.','Bin uçak yitirdiler.']),
  q3('Britanya’nın elinde 1940’ta eşi olmayan bir şey vardı. Hangisi?',dict(a=kt(130,130,'radar',150,80,'#dfe6f2',z1=26),b=kt(350,130,'telefon ağı',170,80,'#fff1cc',z1=24),c=ob('yazi',245,140,t='+',z1=34,c=G1)),['Haberi işleyen düzen','Daha hızlı uçak','Daha büyük bomba'],'Almanya’nın da radarı vardı, hatta iyiydi. Fark, **direkten pilota** giden zincirdi. Bugünkü hava trafik kontrolü de bu masanın torunu.',['','Alman avcısı bazı yüksekliklerde daha hızlıydı.','Savunmada bomba işe yaramaz.'])),tag='Yap')

# ───────── 5
barbarossa=D('barbarossa','Doğuya: Barbarossa',12,
 A('Asıl hedef',
  M('22 Haziran 1941, 03.15. **Üç milyondan çok** asker, 3.000 kilometrelik cephe: tarihin en büyük saldırısı. Kod adı Barbarossa. Hitler’in 1925’te yazdığı “doğuda yer” planı buydu.',53,30,3200,bolge='alm avs rom mac sov',boya='POL:#dcc09a PLPO:#dcc09a CZE:#b98a52 SVK:#dcc09a PLGA:#c3cda8 BLBA:#c3cda8 UKVO:#c3cda8 UKGA:#c3cda8 LTVI:#c3cda8 LTU:#c3cda8 LVA:#c3cda8 EST:#c3cda8',goster='lenin moskova kiev',oklar='22,54.6 25,56.8 28.6,59.0:#a3231b:8|23.4,52.8 28,53.8 33,54.8:#a3231b:8|23.6,50.8 26.5,50.6 29.4,50.5:#a3231b:8'),
  T('Stalin’e en az **seksen uyarı** gelmişti: casuslar, Churchill, sınırı yüzüp geçen bir Alman eri. Hepsini kışkırtma saydı. İlk gün 1.200 uçağı yerde yandı. Günlerce ortada görünmedi.',yeni=1,**ODA,a=kisi(150,240,c='#6b7050',biyik=1,t='Stalin'),b=ob('belge',310,130,r=-8,t='uyarı',z1=16),c=ob('belge',350,150,r=6,t='uyarı',z1=16),d=ob('belge',390,130,r=14,t='uyarı',z1=16))),
 dict(t='ghcephe',h='Altı ay doğuya',b='Kahverengi yan Almanya ve ortaklarında. Çizginin **boyuna** ve ay adlarına bak.',goster='lenin moskova kiev',en=53.5,boy=32,km=2300,yon='b',alan=DOGU,renk=[AX,'#b9c79a'],adlar=['Almanya ve ortakları','Sovyetler Birliği'],kare=[
  dict(t='22 Haziran 1941',b='Üç kol: Leningrad’a, Moskova’ya, Kiev’e. Plan: **on haftada** bitir. Kışlık giysi, askerin beşte birine yetecek kadar.',p='21.2,55.4 22.8,54.4 23.6,52.6 23.9,51.2 23.0,49.6 24.9,48.0 27.2,47.6 28.2,45.4',ok='22,55.2 24.5,56.6:#a3231b:7|24,53.2 27,53.7:#a3231b:7|24.2,50.6 26.6,50.4:#a3231b:7'),
  dict(t='Ağustos',b='Yüz binlerce asker cep cep kuşatıldı. Ama her zaferden sonra **yeni** bir ordu çıkıyor. Bir Alman kurmay günlüğüne yazdı: “200 tümen bekledik, 360 saydık.”',p='26.8,59.2 28.8,58.0 30.6,56.0 32.8,54.6 31.6,53.0 30.2,51.0 31.8,49.4 33.6,47.6 32.8,46.2',ok='29.5,54.4 32.4,54.8:#a3231b:7'),
  dict(t='Eylül',b='Hitler Moskova’yı erteledi, tankları **güneye** çevirdi: Kiev’de 600 binden çok esir. Kuzeyde Leningrad kuşatıldı. Takvimde kaybedilen beş hafta geri gelmedi.',p='29.6,60.0 31.6,59.8 31.6,58.0 32.4,56.0 33.0,54.4 34.0,52.4 34.6,50.4 34.8,48.8 35.4,47.0 34.0,46.1',ok='32.6,54.0 33.4,52.4 33.4,50.9:#a3231b:7'),
  dict(t='5 Aralık',b='Ekim yağmuru yolları **çamura** çevirdi, sonra −30. Motorlar altında ateş yakılarak çalıştı. Öncüler Moskova’dan 30 kilometrede **durdu**.',p='29.6,60.0 32.2,59.9 32.4,58.2 35.0,57.0 37.0,56.2 36.9,55.4 38.0,54.2 37.6,52.4 37.2,50.4 38.0,48.4 38.2,47.2'),
  dict(t='Ocak 1942',b='Sibirya’dan gelen kışa hazır tümenler saldırdı. Moskova önünden **150 kilometre** geri. On haftalık savaş dört yıla uzadı.',p='29.6,60.0 32.0,59.8 32.0,57.8 33.0,56.4 34.6,55.6 34.6,54.4 36.4,53.0 37.0,51.0 37.4,49.4 38.2,48.2 38.2,47.2',ok='38.6,56.2 36.6,56.0 35.2,55.8:#5a6e34:8')],
  tur=[dict(b='Bir **şehir** kazanıldı, başkente giden **zaman** kaybedildi.',kare=[2],ip='Tankların güneye döndüğü kare.',ex='Generallerin çoğu karşıydı. Hitler buğdayı ve kömürü istiyordu.'),
       dict(b='Ordu **en ileride**, kışlık giysi hâlâ Polonya’da.',kare=[3],ip='Çizgi Moskova’ya en yakınken.',ex='Kar, savaşı tek başına kazanmadı: yol, yakıt ve yedek **daha önce** bitmişti. Aynı gün Japonya’nın uçak gemileri denizdeydi.')]),
 B('kartlar','Bu savaş farklıydı',
  F('**Leningrad**, 872 gün. En kötü ay günlük ekmek 125 gram, yarısı talaş. Yaklaşık bir milyon insan öldü, çoğu açlıktan. Donmuş gölün üstünden kamyonlar geçti. Şostakoviç senfonisi hoparlörden çalındı.','leningrad','Aç bırakma emri','Eylül 1941 – Ocak 1944'),
  ZZ('Esirler','Alman planı doğudaki milyonların **aç kalmasını** hesaba katmıştı. 5,7 milyon Sovyet esirinin yaklaşık **3,3 milyonu** kamplarda öldü. Batılı esirlerde bu oran yüzde dörttü.',i='bilerek',a=cb(150,140,'Sovyet esirleri','%57',c='#c8553d'),b=cb(330,10,'Batılı esirler','%4')),
  ZZ('Sökülen fabrikalar','Altı ayda **1.500 fabrika** vagonlara yüklenip Uralların arkasına taşındı. Bazıları duvarı örülmeden, karda, çalışmaya başladı.',i='doğuya',**KAR,a=ob('tren',150,232,s=1.3),b=ob('fabrika',370,232)),
  F('**T-34**: eğik zırhı mermiyi sektirir, geniş paleti çamurda batmaz. Kaba, dar, ama ucuz: savaşta elli binden çok yapıldı. Almanlar ilk gördüklerinde şaşırdı.','t34','T-34','kolay yapılan tank')),
 tani('Hesap',
  q3('Napolyon 1812’de, Hitler 1941’de Moskova’ya yürüdü. İkisinin de sorununu **en iyi** hangisi anlatır?',dict(**KAR,a=ob('kamyon',120,232),b=ob('kamyon',240,232),c=ob('kamyon',360,232)),['İlerledikçe ikmal yolu uzar','Rusların generali daha iyiydi','Askerler isteksizdi'],'Üstelik Sovyet rayı daha **genişti**: Alman treni sınırda durdu. Kışlık giysi yerine mermi taşındı, çünkü vagon yetmedi.',['','1941’de çoğu acemiydi.','İkisinde de ordu zaferden emindi.']),
  q3('Aralık 1941’e kadar Britanya yalnızdı. Şimdi yanında **kim** var?',MA_(53,24,4000,bolge='alm avs ita gbr sov',boya='FRA:#dcc09a POL:#dcc09a'),['Sovyetler Birliği','Fransa','İspanya'],'Komünizmin en eski düşmanı Churchill: “Hitler **cehennemi** istila etse, şeytan hakkında iyi bir söz söylerdim.”',['','İşgal altında; de Gaulle’ün küçük birliği dışında.','Franco tarafsız kaldı, Hitler’e bir tümen gönüllü yolladı.'])),tag='Öğren')

# ───────── 6
enigma=D('enigma','Şifre köşkü',12,
 A('Gemiler neden kayboluyor?',
  M('Britanya yiyeceğinin yarısını, yakıtının hepsini **denizden** alıyordu. Alman denizaltıları sürü hâlinde avlanıyor: biri konvoyu görür, telsizle ötekileri çağırır. 1941’de ayda **otuz kırk** gemi battı.',53,-3,2700,bolge='gbr alm',boya='FRA:#dcc09a BEL:#dcc09a NLD:#dcc09a NOR:#dcc09a DNK:#dcc09a',oklar='-2.8,47.5 -7,49.5 -11.5,52.5:#a3231b:7',yaz='denizaltı üsleri@-3.2,47.6'),
  T('Çağırmak için konuşmaları gerek. Telsizi **herkes** duyar. O yüzden Almanlar her sözcüğü bir makineden geçiriyordu: **Enigma**.',yeni=1,**derin(120),a=ob('kutu',240,180,w=200,h=34,t='',c='#3a4048'),b=ob('kutu',240,152,w=50,h=34,t='',c='#3a4048'),c=ob('balon',350,110,t='XQF LMZ OPB'))),
 B('adim','Makineyi açalım',
  F('Daktilo gibi: bir tuşa basarsın, üstte **başka** bir harfin lambası yanar. O harfi yazarsın. Karşıdaki aynı ayarla şifreliyi yazar, doğrusu yanar.','enigma'),
  ZZ('Çarklar','İçeride üç çark. Her tuşta biri **bir diş döner**: aynı harfe iki kez bassan iki ayrı harf çıkar. A bu kez K, sonra T, sonra D.',a=ob('halka',120,130,w=50,c='#8a7a55',h=14),b=ob('halka',240,130,w=50,c='#8a7a55',h=14),c=ob('halka',360,130,w=50,c='#8a7a55',h=14),d=yazi(120,142,'K',34),e=yazi(240,142,'T',34),f=yazi(360,142,'D',34)),
  ZZ('Fişler','Önde kabloyla harfler çift çift değiştirilir. Çark sırası, başlangıç ve fişler birlikte: yaklaşık **159 kentilyon** ayar. 159’un yanına on sekiz sıfır. Ayar her gece yarısı değişir.',a=yazi(240,130,'159.000.000.000.\n000.000.000',38,K)),
  F('İlk çözen Britanya değil **Polonya**. Matematikçi Marian Rejewski 1932’de çarkların içini kâğıt üstünde buldu. Savaştan beş hafta önce her şeyi müttefiklerine verdiler. İş, Londra yakınındaki **bu köşkte** sürdü.','bletchley','Bletchley'),giris=1),
 A('Bir kusur, bir alışkanlık',
  T('Makinenin gizli bir **kusuru** vardı: bir harf asla **kendisine** dönüşmez. A’ya basınca K olur, T olur; A olmaz.',a=ob('kutu',130,130,w=80,h=80,t='A',z1=44),b=ok(180,130,290,130,w=7,c=K),c=ob('kutu',345,130,w=80,h=80,t='A',z1=44),d=ob('carpi',345,130,w=36)),
  T('Almanların da bir alışkanlığı vardı: her sabah aynı saatte, aynı sözcükle başlayan **hava raporu**. Şifreliyi bilmesen de içinde “HAVA RAPORU” yazdığını tahmin edersin. Peki **nerede**?',yeni=1,a=ob('belge',240,135,w=240,h=150,t='06.05\nHAVA RAPORU\nrüzgâr batı, 4',z1=22))),
 dict(t='ikenigma',h='Tahmini kaydır',tur=[
  dict(b='Yakalanan şifrede **HAVA** sözcüğü geçiyor. Alttaki tahmini kaydır: üst üste **aynı harf** gelen yer olamaz. Tek uygun yeri bul. (Gerçekte Almancaydı.)',sif='HTHVAPOAHVGD',tah='HAVA',ex='Yalnız “olamaz”ları eledin ve geriye tek yer kaldı. Hiçbir ayar denemedin.'),
  dict(b='Bir denizaltının konum raporu. İçinde **DENIZALTI** var.',sif='BCDLINNNIGUNLYFAIMR',tah='DENIZALTI',ex='Uzun sözcük daha çok çakışır: tahmin ne kadar **uzunsa** o kadar iyi. Bletchley en çok uzun, sıkıcı, tekrarlı raporları severdi.'),
  dict(b='Sabah 06.05 mesajı: **HAVARAPORU**.',sif='TAPSIHYIOPRORVRIULNLRZ',tah='HAVARAPORU',ex='Yer bulununca harfler arasındaki **zincir** makineye verilir. Turing’in odası büyüklüğündeki “bomba” dolabı ayarları saniyeler içinde eler: çoğu gün ayar kahvaltıdan önce bulunurdu.')]),
 B('kartlar','Köşktekiler',
  F('**Alan Turing**, matematikçi. Çay kupasını radyatöre zincirler, bisiklete gaz maskesiyle binerdi. Bomba dolabının mantığını kurdu. 1952’de eşcinsel olduğu için mahkûm edildi, iki yıl sonra öldü. Devlet 2009’da **özür diledi**.','turing','Alan Turing','1912–1954'),
  ZZ('Sekiz bin kadın','Köşkte çalışan on bin kişinin dörtte üçü **kadındı**: dinlediler, dosyaladılar, makineleri çevirdiler. Kocalarına bile söylemediler. Sır **1974’e** kadar tutuldu.',i='sır',**ODA,**{f'k{i}':kisi(80+i*80,240,kad=1,uzun=1,c=c) for i,c in enumerate(['#4a5a7a','#7a4a5a','#5a6a4a','#6a5a7a','#4a6a6a'])}),
  ZZ('Bilmediğini saklamak','Konvoyu kurtarmak için her denizaltıyı batırırsan Almanlar **anlar**. O yüzden önce bir keşif uçağı “tesadüfen” üstünden geçirilirdi.',i='ikinci sır',**derin(130),a=ob('ikucak',240,70,c='#8a9099'),b=ob('balon',370,100,t='Rastladık!')),
  ZZ('Coventry efsanesi','“Churchill Coventry’nin bombalanacağını biliyordu, sırrı korumak için **susmuş**.” Belgeler böyle demiyor: o gece hedefin Londra olduğu sanılıyordu.',i='doğru değil',**GECE,a=ob('bina',120,240),b=ob('bina',200,240,h=80),c=ob('bina',340,240,h=130))),
 tani('Kazandıran bilgi',
  q3('Alman kurmaylar Enigma’nın kırıldığından birkaç kez kuşkulandı. Her seferinde ne sonuca vardılar?',dict(a=yazi(240,140,'159 kentilyon',42,K)),['Ayar çok, kırılamaz','Makineyi değiştirelim','Telsizi keselim'],'Sayı büyüktü ama kimse sırayla denemedi. Zayıf yer **insandı**: aynı cümle, sevgilinin adı, “AAA” ayarı. Parola kırmak bugün de böyledir.',['','Yalnız donanma bir çark ekledi; on ay körlük yaşattı.','Sürü, telsizsiz avlanamaz.']),
  q3('Mayıs 1943’te tek ayda **41 denizaltı** battı, sürüler çekildi. Şifre bunu tek başına mı yaptı?',dict(**derin(130),a=ob('ikucak',240,70,c='#8a9099'),b=ob('kutu',240,190,w=150,h=26,t='',c='#3a4048')),['Hayır, uçak ve radarla birlikte','Evet, yalnız şifre','Hayır, yakıtları bitti'],'Bilgi **nereye** bakacağını söyler; vurmak için uzun menzilli uçak, küçük radar, eskort gerekir. Bazı tarihçiler savaşın iki yıl kısaldığını düşünür; kimse kesin bilemez.',['','Bilip yetişememek çok yaşandı.','Yakıt dertti ama asıl sebep değil.'])),tag='Yap')

# ───────── 7
pasifik=D('pasifik','Petrol ve Pearl Harbor',10,
 A('Tokyo’nun ibresi',
  P('Japonya’nın kendi petrolü yok. Çin’deki savaş için gereken yakıtın **beşte dördünü** Amerika’dan alıyordu. 1941 yazında Japonlar Fransız Hindiçini’ne girince Washington musluğu **kesti**.',135,20,95,il=JP,yaz='Tokyo@139.7,35.7|Hindiçini@106,16.5',oklar='230,30 200,38 160,37 144,35.7:#8a919e'),
  T('Depoda **bir buçuk yıllık** yakıt. İki yol: Çin’den çekil ya da güneydeki Hollanda sömürgesinin petrolünü al (bugünkü **Endonezya**). Arada Amerikan üsleri var. Hükümet ikinciyi seçti.',yeni=1,a=ob('gosterge',240,130,w=80,v=0.22,kir=0.3) ,b=yazi(240,240,'18 ay',28,K))),
 kk('Amiral Yamamoto, Japon donanması','Kazanamayacağın savaş',
  dict(z='Ocak 1941',b='Amerika’da okudun, fabrikalarını gördün. “Altı ay ortalığı kasıp kavururum, **sonrasına** söz veremem” dedin. Yine de plan yapman istendi. Nereye vurursun?',a=dict(**derin(170),a=kisi(120,238,c='#33405a',sapka='kasket',t='sen'),b=ob('bdsgemi',330,170,s=0.8,duman=0)),
   o=[['Hawaii’deki üsse, ilk gün, uçaklarla','Donanmayı uyurken vurup altı ay kazanmak: planın buydu. 6.000 kilometre, telsiz susarak.'],['Filipinler’i alır, donanmayı beklerim','Kurmayın eski planı. Sen “yarı yolda bizi ezerler” diye reddettin.']]),
  dict(z='7 Aralık 1941, 10.00',b='İki dalga döndü. Sekiz zırhlı vuruldu. Ama uçak gemileri **limanda değildi**; yakıt depoları ve tersane sağlam. Üçüncü dalga?',a=dict(b=ob('ikucak',330,90,c='#8a9099')),
   o=[['Çekiliriz; gemileri riske atmam','Amiral Nagumo tam böyle yaptı. Amerikalılar altı ay sonra o tersaneden çıkan gemiyle karşına gelecek.','son','Yarım kalan iş'],['Depoları vururuz','Yakıt gitse Amerikan donanması aylarca Kaliforniya’dan çıkamazdı. Bunu sonradan Amerikan amirali söyledi.','son','Daha riskli, daha ağır']]),
  ex='Yamamoto 1943’te uçağıyla vuruldu. Uçuş saatini Amerikalı **şifreciler** okumuştu.'),
 B('zaman','7 Aralık 1941, Hawaii',
  ZZ('07.02','İki er, yeni gelen radarda **dev bir iz** gördü. Subayları “bizim uçaklardır, dert etmeyin” dedi. Radar vardı; onu dinleyen bir **masa** yoktu.',**ODA,a=er(120,240),b=ob('kutu',260,170,w=110,h=90,t='• • •\n• • • •',c='#12302a',tc='#7ee0a8',z1=24),c=ob('balon',400,120,t='Dert etme')),
  F('Pazar sabahı. Bu fotoğraf **saldıran uçaktan** çekildi: ada çevresinde sıralı zırhlılar, ortada yükselen su sütunu bir torpido. 353 uçak, iki dalga.','pearl','07.55'),
  ZZ('09.45','2.403 ölü, sekiz zırhlı hasarlı. **Altısı** sonradan yüzdürülüp savaşa döndü. Uçak gemileri denizdeydi: bundan sonraki savaşı onlar yapacak.',a=yazi(120,130,'2.403',40,K),b=yazi(120,165,'ölü',20),c=cb(280,136,'vurulan zırhlı','8'),d=cb(400,102,'savaşa dönen','6',c='#5fb36a')),
  ZZ('Ertesi gün','Roosevelt: “**Alçaklıkla anılacak bir gün**.” Meclis tek ret oyuyla savaş ilan etti. Üç gün sonra Hitler de Amerika’ya savaş açtı; anlaşması onu zorunlu kılmıyordu.',**ODA,a=kisi(170,240,c='#33353d',t='Roosevelt'),b=ob('gazete',340,140,s=1.5))),
 A('Altı ay',
  P('Yamamoto’nun altı ayı: Hong Kong, Malezya, Singapur, Filipinler, Endonezya, Birmanya. Yetmiş gün içinde Singapur’da **80 bin** İngiliz askeri teslim oldu; Asya’da “beyaz adam yenilmez” inancı bitti.',135,14,95,yeni=1,il=JP+' PHL:#e6b595 IDN:#e6b595 MYS:#e6b595 MMR:#e6b595 VNM:#e6b595 KHM:#e6b595 LAO:#e6b595 THA:#e6b595',oklar='121,23 121.3,17:#a3231b|108,16 105,8 103.5,3:#a3231b|128,8 124,2 115,-5:#a3231b|150,20 152,8 152.2,-3:#a3231b',yaz='Singapur@103.8,1.3'),
  T('“Asya Asyalılarındır” sloganıyla gelen Japon ordusu çok yerde yeni bir **efendi** oldu: zorla çalıştırma, açlık, kadınların zorla fuhşa sürülmesi. Bataan’da esirler yüz kilometre güneş altında yürütüldü.',yeni=1,**KIR,**{f'k{i}':kisi(60+i*60,236,c='#8a7f66',yuz='uzgun',adim=1) for i in range(7)}),
  T('Amerika’da ise 120 bin **Japon kökenli** insan, çoğu yurttaş, kampa kapatıldı. Tek suçları soyadlarıydı. Devlet 1988’de özür dileyip tazminat ödedi.',yeni=1,**COL,a=ob('ev',120,236,c='#b9a888'),b=ob('ev',220,236,c='#b9a888'),c=ob('ev',320,236,c='#b9a888'),d=kisi(410,236,boy='cocuk',yuz='uzgun'))),
 tani('Uzun hesap',
  q3('Yamamoto zaferi kutlayanlara neden katılmadı? Amerika 1941’de Japonya’nın **kaç katı** çelik üretiyordu?',dict(a=cb(150,14,'Japonya','7 mn ton',c='#d98f6a'),b=cb(330,150,'ABD','75 mn ton')),['On katından çok','İki katı','Aynı'],'1943’te Amerika neredeyse her ay yeni bir **uçak gemisi** denize indirdi. Bu savaşta asıl cephelerden biri fabrikaydı.',['','Çubuklara bak.','Çubuklara bak.']),
  q3('Hitler 11 Aralık’ta Amerika’ya neden kendi isteğiyle savaş açtı? En çok kabul gören açıklama?',MA_(50,10,4200,bolge='alm avs ita gbr sov'),['Savaşı kaçınılmaz görüyordu','Japonya onu buna zorlamıştı','Amerika önce Almanya’ya saldırdı'],'Denizaltılarını Atlas’ta serbest bırakmak istiyordu. Roosevelt’i büyük bir **dertten** kurtardı: halkı Avrupa’ya ikna etmesi gerekmedi.',['','Anlaşma yalnız savunma içindi.','Bir gün önce bile tarafsızdı.'])),tag='Öğren')

# ───────── 8
midway=D('midway','Suyu bitmiş ada',9,
 A('Hedef: AF',
  T('Mayıs 1942, Hawaii’de bir **bodrum**. Terlikle, sabahlıkla çalışan yarbay Joseph Rochefort Japon donanma şifresinin onda birini okuyor. Bir sözcük durmadan geçiyor: “hedef **AF**.” Neresi?',**ODA,a=kisi(120,240,c='#7a5a4a',t='Rochefort'),b=ob('belge',300,130,w=150,h=130,t='…büyük harekât\nhedef: AF',z1=20)),
  P('Rochefort “**Midway**” dedi: Pasifik’in ortasında bir havaalanı. Washington “Aleut Adaları” dedi, başkası “Hawaii”. Amerika’nın üç uçak gemisi var; yanlış yere giderse savaş kaybolur.',182,36,100,yeni=1,il='JPN:#d98f6a USA:#9fb6cc',yaz='Midway?@182.6,28.2|Hawaii?@202.1,21.3|Aleut?@183,52|Tokyo@139.7,35.7')),
 kk('Yarbay Rochefort’un ekibi','AF neresi?',
  dict(z='19 Mayıs 1942',b='Tahminini **kanıtlaman** gerek. Japonlar senin telsizlerini de dinliyor. Midway’le aranda, Japonların duyamadığı bir **deniz altı kablosu** var.',a=dict(**ODA,a=kisi(120,240,c='#7a5a4a',t='sen'),b=ob('kztelgraf',320,200)),
   o=[['Midway’e kablodan söylerim: açık telsizle “suyumuz bitti” desin','İki gün sonra Japon mesajı: “**AF’de tatlı su sıkıntısı var.**” Bodrumda alkış koptu.'],['Uçak yollar, denizde ararım','Pasifik dünya yüzünün üçte biri. Bulduğunda onlar da seni bulur.'],['Şifrenin kalanı çözülene dek beklerim','Saldırı iki hafta sonra.']]),
  dict(z='27 Mayıs',b='Amiral **Nimitz** sana güvendi. Üç gemisinden Yorktown hasarlı; tersane “üç ay” diyor. Dört Japon gemisine karşı iki mi, üç mü?',a=dict(b=ob('ikgemi',330,190,s=0.9,yama=1)),
   o=[['1.400 işçiyle üç günde yamalarız','**72 saatte** çıktı, içinde işçilerle. Japonlar onu battı sanıyordu.','son','Üç gemi pusuda'],['İkisiyle gideriz','Mümkündü. Ama o gün vurulan dört gemiden **ikisini** Yorktown’ın uçakları vurdu.','son','Riskli']]),
  ex='Sahte su haberi, istihbarat okullarında hâlâ anlatılır: düşmanın bildiğini **ona söyletmek**.'),
 A('Beş dakika',
  F('4 Haziran. Amerikan torpido uçakları alçaktan, korumasız saldırdı: 41’inden 35’i düştü, **tek** isabet yok. Ama Japon avcıları onları kovalarken alçağa inmişti. Kara dumanlar uçaksavar ateşi; altta Yorktown.','midway'),
  T('Tam o anda **yüksekten**, bulutun içinden pike bombardımanları geldi. Güvertede yakıt hortumları, bombalar. Beş dakikada üç uçak gemisi yandı, akşama dördüncüsü.',yeni=1,**derin(170),a=ob('ikgemi',240,195),b=ok(320,40,260,170,c=K,w=7),c=ob('ikucak',345,40,r=60,s=0.7),d=ob('daire',240,170,w=22,c='#ff9d3c')),
  T('Japonya dört gemiyle birlikte **yıllarca** eğittiği mekanikerleri yitirdi. Gemi yapılır; usta kolay yetişmez. Yamamoto’nun altı ayı, tam altı ay sonra doldu.',yeni=1,a=cb(150,140,'Japon kaybı','4 gemi',c='#d98f6a'),b=cb(330,35,'ABD kaybı','1 gemi'))),
 tani('Şans mı?',
  q3('Pike uçakları o beş dakikada **tesadüfen** denk geldi. O zaman Midway bir şans zaferi mi?',dict(**derin(150),a=ob('ikucak',200,60),b=ob('ikucak',300,80)),['Şans, hazır olana yaradı','Evet, tamamen şans','Hayır, her şey planlıydı'],'Nerede bekleyeceklerini **bilmeselerdi**, şansın geleceği yerde olmayacaklardı.',['','Kim neden oradaydı?','Torpido uçaklarının ölümü planda yoktu.']),
  q3('Midway, denizde bir **ilkti**: iki donanma birbirini hiç görmedi. O gün hangi geminin çağı kapandı?',dict(**derin(170),a=ob('bdsgemi',240,175)),['Zırhlının','Denizaltının','Uçak gemisinin'],'En büyük top 40 kilometre atar, uçak 300 kilometre gider. Japonya’nın dev zırhlısı Yamato 1945’te **uçaklarla** batırıldı.',['','Onlar Japonya’yı aç bırakacak.','Tersine, onun çağı başladı.'])),tag='Yap')

# ───────── 9
CK='LBY EGY'
def cl(x,x2=None): return f'{x},33.4 {x},31.6 {x2 or x},29.8 {x2 or x},27.5 {x2 or x},22.2'
afrika=D('afrika','Çöl sarkacı',10,
 A('Kumda bir savaş',
  M('İtalya 1940’ta Libya’dan Mısır’a yürüdü. Hedef: **Süveyş Kanalı**. İngilizler otuz bin kişiyle iki yüz bini dağıtınca Hitler **Erwin Rommel’i** yolladı. (Almanya, İtalya, Japonya ortaklığı: **Mihver**.)',32,21,2900,bolge='ita lib mis alm',goster='trablus tobruk alamein iskender'),
  T('Çölde köy yok, dere yok, pazar yok. Su, ekmek, mermi, benzin: **hepsi limandan** kamyonla gelir. Tek asfalt yol kıyıda. Kamyon da benzin yakar: 1.500 kilometre gidince taşıdığının yarısını kendisi içer.',yeni=1,**COL,a=ob('kamyon',120,236,c='#c9b98a'),b=ob('kamyon',250,236,c='#c9b98a'),c=ob('kamyon',380,236,c='#c9b98a'),d=yazi(240,110,'liman → 1.500 km → cephe',22,K))),
 dict(t='ghcephe',h='İleri, geri, ileri',b='Kahverengi yan İtalya ve Almanya’nın. Her sallanışta çizgi hangi **limandan** ne kadar uzakta, ona bak.',goster='trablus tobruk alamein iskender',en=31,boy=22,km=2300,yon='b',alan=CK,renk=[AX,'#a9bdd0'],adlar=['İtalya ve Almanya','Britanya ve ortakları'],kare=[
  dict(t='Eylül 1940',b='İtalyan ordusu sınırı geçti, 90 kilometre gidip **durdu**: kamyon yetmiyor.',p=cl(26.0,25.0)),
  dict(t='Şubat 1941',b='İngilizler 800 kilometre ilerledi, 130 bin esir aldı. Sonra birliklerin yarısını **Yunanistan’a** yolladılar. Rommel Trablus’a indi.',p=cl(19.2,19.6),ok='25.8,31.0 23.0,31.4 20.2,30.6:#2f5a8a:7'),
  dict(t='Nisan 1941',b='Rommel “bekle” emrini dinlemedi, sınıra dayandı. **Tobruk** arkasında direniyor: limansız kaldı. Kamyonları Trablus’tan 1.600 kilometre yol yapıyor.',p=cl(25.1),ok='19.8,30.8 22,32.0 24.4,31.9:#a3231b:7'),
  dict(t='Ocak 1942',b='İngilizler geri itti; Rommel başladığı yerde. Ama şimdi **onun** limanı yakın, onlarınki uzak.',p=cl(19.4,19.8),ok='24.8,31.4 22.4,31.2 20.4,30.6:#2f5a8a:7'),
  dict(t='Temmuz 1942',b='Rommel Tobruk’u aldı, İskenderiye’ye **100 kilometre**. Kahire’de elçilik evrak yakıyor. Burada deniz ile **Kattara Çukuru** arası yalnız 60 kilometre: dolanacak yer yok.',p='28.9,33.4 28.9,30.9 28.8,30.3 28.2,29.4 25.6,28.6 25.0,27 25.0,22.2',ok='20.2,30.9 23.6,31.9 28.4,31.0:#a3231b:7'),
  dict(t='Ocak 1943',b='**El Alamein**: İngiliz general Montgomery iki kat asker, iki kat tank toplayana dek bekledi, ekimde vurdu. Üç ayda Trablus’a vardı. Sarkaç bir daha dönmedi.',p=cl(12.6,12.4),ok='28.6,30.9 22,31.8 14.4,32.6:#2f5a8a:8',g='ikd-alamein')],
  tur=[dict(b='Rommel en **ileride**, aynı anda en **zayıf**.',kare=[4],ip='İskenderiye’ye en yakın kahverengi.',ex='Limanına 2.000 kilometre. Akdeniz’deki **Malta’dan** kalkan uçaklar tankerlerini batırıyordu; hangi gemi, hangi gün: Enigma’dan.'),
       dict(b='Kazanan ordu, zaferinin ortasında **başka yere** asker gönderdi.',kare=[1],ip='İlk büyük İngiliz ilerleyişi.',ex='Yunanistan’ı da kurtaramadılar, Libya’yı da kaybettiler.')]),
 tani('Sarkacın kuralı',
  q3('Çölde kim ilerlerse zayıflıyor. Bu kuralı **en iyi** hangi cümle anlatır?',dict(**COL,a=ob('kamyon',240,236,s=1.4,c='#c9b98a')),['Kendi limanından uzaklaşan aç kalır','Sıcak saldıranı yorar','Kumda tank yürümez'],'Montgomery bu yüzden acele etmedi, yakıtı **önce** yığdı. Aynı kural Moskova önünde de vardı.',['','İkisi de aynı sıcaktaydı.','Yürüdü: 1.500 kilometre.']),
  q3('Aynı hafta Amerikalılar da Fas ve Cezayir’e çıktı. Mihver Afrika’da iki ateş arasında: Mayıs 1943’te **230 bin** esir. Oradan en yakın Avrupa neresi?',MA_(36,12,2300,bolge='ita',goster='trablus',oklar='-6,33.8 0,35.2 8,36.2:#2f5a8a:7|15,32.6 11.6,33.8 10.4,35.6:#2f5a8a:7'),['Sicilya','Yunanistan','İspanya'],'Temmuz 1943’te Sicilya’ya çıktılar. Mussolini görevden alındı, İtalya teslim oldu; Almanlar **kuzeyini** işgal etti. Roma ancak Haziran 1944’te kurtuldu.',['','Haritada Tunus’un ucuna bak.','Tarafsızdı.'])),tag='Yap')

# ───────── 10
stalingrad=D('stalingrad','Volga’daki şehir',11,
 A('Petrole doğru',
  M('1942 yazı. Alman ordusunun yakıtı bitiyor; hedef **Kafkas petrolü**. Hitler gücünü ikiye böldü: bir kol Bakü’ye, bir kol Volga’yı kesmeye. Volga’daki şehrin adı: **Stalingrad**.',47,40,2300,bolge='sov',goster='stalin baku moskova kursk',oklar='37.5,49.2 41,49.0 43.8,48.8:#a3231b:8|38.5,47.8 40.5,45.6 44.5,43.8:#a3231b:8'),
  F('Bombardıman şehri yıkıntıya çevirdi; yıkıntı ise en iyi **siper**. Tank sokakta kör. Tek bir silo için haftalarca savaşıldı. Sovyetler düşmana iyice yapıştı: uçak o zaman bombalayamaz.','stalingrad'),
  T('Kasımda şehrin onda dokuzu Almanlarda. Sovyetler ırmağın karşısından her gece bir avuç takviye geçiriyor: **şehri tutacak** kadar. Geri kalan bir milyon askeri nereye topladıklarını kimse söylemedi.',yeni=1,**GECE,a=ob('gemi',240,220,yelken=0,s=0.8),b=ob('bina',90,240,h=70),c=ob('bina',400,240,h=90))),
 dict(t='ikkiskac',h='Kıskacı kur',b='Kasım 1942. Sen Sovyet kurmayısın. Şehrin içine asker yığmak yerine **çevresine** bak. Cephenin hangi iki noktasını yarar, arkada buluşursun?',ex='**Uranüs** harekâtı, 19 Kasım, sis ve kar. Zırh delecek topu az olan Rumen orduları bir günde çözüldü. İki kol dört günde Don’da buluştu: yaklaşık **300 bin** kişi içeride.'),
 B('zaman','Çemberin içi',
  ZZ('24 Kasım','Komutan Paulus “yarıp çıkayım” dedi. Göring “uçakla besleriz” dedi. Gereken günde en az **300 ton**. Hitler: “**Kal.**”',a=cb(150,140,'gereken','300 ton'),b=cb(330,48,'gelen','≈ 100 ton',c='#c8553d')),
  ZZ('Aralık','Bir kurtarma ordusu 50 kilometre yaklaştı, geçemedi. İçeride ekmek 100 gram, −30. Atlar yendi.',**KAR,a=er(150,232,c='#7a7f72',yuz='uzgun'),b=er(230,232,c='#7a7f72',yuz='uzgun'),c=er(310,232,c='#7a7f72',yuz='uzgun')),
  ZZ('31 Ocak 1943','Hitler Paulus’a mareşallik verdi: hiçbir Alman mareşali teslim olmamıştı. Mesaj açıktı: **öl**. Ertesi sabah Paulus teslim oldu.',**KAR,a=kisi(240,232,c='#7a7f72',yuz='uzgun',t='Paulus')),
  ZZ('Sonra','91 bin esir. Yıllar sonra eve dönen **beş altı bin**. Sovyet kaybı daha da büyüktü: yaklaşık yarım milyon ölü. Almanya’da radyo üç gün marş çaldı; ilk kez yenilgi **saklanmadı**.',a=cb(150,150,'esir','91.000'),b=cb(330,10,'dönen','≈ 5.500',c='#c8553d'))),
 A('Terazi döndü',
  M('Almanlar son büyük saldırısını temmuzda **Kursk’ta** denedi. Sovyetler yerini ve gününü biliyordu: sekiz sıra siper, yarım milyondan çok mayın. Bir hafta sonra Alman ordusu **geri** yürümeye başladı.',51.5,36,1100,goster='kursk moskova kiev',bolge='sov',oklar='35.8,53.0 36.1,52.3:#a3231b:8|36.4,50.4 36.3,51.1:#a3231b:8|38.6,52.6 37.2,52.9:#5a6e34:7')),
 tani('Ders',
  q3('Uranüs neden **şehre** değil yanlara vurdu?',dict(a=ob('kutu',240,130,w=130,h=70,t='şehir',c='#c9c2b0',z1=22),b=ok(80,60,220,60,c='#5a6e34',w=8),c=ok(80,220,220,220,c='#5a6e34',w=8)),['En iyi birlikler şehirdeydi','Şehir zaten boştu','Volga donmuştu'],'Hitler şehrin **adına** takıldı, bütün iyi tümenlerini içeri yığdı. Yanları, silahı eksik müttefiklere bıraktı. Güçlü noktan, zayıf yanını gösterir.',['','On binlerce asker ev ev savaşıyordu.','Kasımda buz bloklarıyla akıyordu; geçişi zorlaştırdı.']),
  q3('Savaşın sonuna kadar ölen Alman askerlerinin yaklaşık **kaçta kaçı** doğu cephesinde öldü?',MA_(51,20,3600,bolge='alm avs sov gbr fra'),['Beşte dördü','Yarısı','Dörtte biri'],'Hollywood kumsalları gösterir; savaşın ağırlık merkezi **burasıydı**. Sovyetler ise yaklaşık 27 milyon insanını yitirdi.',['','Daha çok.','Çok daha çok.'])),tag='Yap')
