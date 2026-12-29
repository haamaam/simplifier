"""Selçuklular ve Anadolu, birinci yarı: harita, yerler, Cend'den Miryokefalon'a. selcuklular.py kullanır.
Sınırlar yaklaşık (sel_veri.py). Sayılar tartışmalıysa metinde öyle denir. Malazgirt, Miryokefalon, Kösedağ sayıları: İngilizce Wikipedia'nın andığı yeni araştırma tahminleri."""
from ortak import *
from osmanli_ortak import M,gez,ilk
F=FF('')
def S_(b,g,**k): return F(b,'sel-'+g,**k)
H=json.load(open(f'{KOK}/uret/veri/sel-harita.json',encoding='utf-8'))
def bl(ad,renk,il,x,y,lej=None): return dict(ad=ad,lej=lej or ad.replace('\n',' '),renk=renk,il=il,x=x,y=y)
SR='#cf7a52';BZ='#9a86c0';MVI='#7d9fd0'
ANA='IZN KRS SAR AYD MEN GER HAM TEK ALA SOG ANK KON KRM KIL ANT KAY SIV KAS SIN TRB MAL URF ART MNG SAL AHL'
H['bolge']=dict(
 biz=bl('Bizans',BZ,ANA+' TRK BAL GRC KIB',32.5,39.2,'Bizans, 1064 dolayı'),ani=bl('Ani','#d9a04a','KRZ',43.4,40.7,'Ani: Bizans’ın doğu ucu'),
 gaz=bl('Gazneliler','#8fa8cf','GAZ HOR MER',63,33.5),kar=bl('Karahanlılar','#a8c08a','MAV BZK',66,41,'Karahanlılar ve bozkır'),buv=bl('Büveyhîler','#c9b35a','IAC FAR IRK KRN',51,32.5,'Büveyhîler ve yerel beyler'),
 ilk40=bl('Selçuklular',SR,'HOR MER HAR',58.5,37.2,'Selçuklular, 1040'),gaz40=bl('Gazneliler','#8fa8cf','GAZ',65,33),
 buy=bl('Büyük\nSelçuklu',SR,'IAC HOR FAR KRN MER HAR MAV AZR IRK ERM KRZ AHL ART HAL SAM',54,35,'Büyük Selçuklu, 1092 dolayı'),
 ana92=bl('Süleymanşah’ın\nülkesi',MVI,'IZN SOG ANK KON GER HAM KRM TEK ALA',31.3,38.9,'Anadolu Selçukluları (İznik)'),dan=bl('Danişment','#8fb06f','SIV KAY MAL KAS',36,39.8,'Danişmentliler'),sal=bl('Saltuklu','#d2b45a','SAL',41.5,40.05,'Saltuklular (Erzurum)'),mng=bl('Mengücek','#c98fae','MNG',39,39.6,'Mengücekliler (Erzincan, Divriği)'),cak=bl('Çaka Bey','#6fb0a8','AYD SAR',27.6,38.4,'Çaka Bey (İzmir)'),
 biz92=bl('Bizans',BZ,'KRS MEN SIN TRB TRK BAL GRC KIB',26.5,41.5),erm92=bl('Ermeni beyleri','#b7a58c','KIL URF ANT',36.3,37.2,'Kilikya ve Urfa’daki Ermeni beyleri'),
 sel10=bl('Konya\nSelçukluları',MVI,'KON HAM GER SOG KRM',32,38.3,'Konya Selçukluları'),dan10=bl('Danişment','#8fb06f','SIV KAY MAL KAS ANK',35.6,40,'Danişmentliler'),biz10=bl('Bizans',BZ,'IZN KRS SAR AYD MEN TEK ALA SIN TRB TRK BAL GRC KIB',28.3,39.2),hac=bl('Haçlı\ndevletleri','#e0a0a0','ANT URF FIL',37,37,'Haçlı devletleri'),kil=bl('Kilikya','#b7a58c','KIL',35.1,37,'Kilikya Ermeni beyliği'),art=bl('Artuklu','#a7a0d0','ART',40.8,37.6,'Artuklular'),ahl=bl('Ahlatşahlar','#9fc4a0','AHL KRZ',43,38.7),
 sel77=bl('Anadolu\nSelçukluları',MVI,'KON HAM KRM ANK KAY SIV MAL',34,39,'Anadolu Selçukluları'),biz77=bl('Bizans',BZ,'IZN SOG KRS SAR AYD MEN GER TEK ALA KAS SIN TRB TRK BAL GRC KIB',29,39.4),
 sel36=bl('Anadolu\nSelçukluları',MVI,'KON HAM KRM ANK KAY SIV MAL GER TEK ALA KAS SIN MNG SAL AHL SOG URF',34.5,39.2,'Anadolu Selçukluları, 1236'),izn=bl('İznik\n(Bizans)',BZ,'IZN KRS SAR AYD MEN',28,39.4,'İznik İmparatorluğu (Bizans)'),tra=bl('Trabzon','#b9a0cc','TRB',39.6,40.9,'Trabzon İmparatorluğu'),kil36=bl('Kilikya\nKrallığı','#b7a58c','KIL',35.2,37.1,'Kilikya Ermeni Krallığı'),eyy=bl('Eyyubiler','#c9b06a','HAL SAM FIL MIS ANT ART',38,34.8,'Eyyubiler ve komşuları'),mog=bl('Moğollar','#d98a4a','AZR ERM KRZ GUR IAC HOR MER',46.5,38.8),
 b_kar=bl('Karaman',MVI,'KRM KON',33,37.7,'Karamanoğulları'),b_ger=bl('Germiyan','#d2b45a','GER',29.7,38.9),b_osm=bl('Osman',SR,'SOG',30.4,39.95,'Osmanoğulları'),b_krs=bl('Karesi','#8fb06f','KRS',27.4,39.7),b_sar=bl('Saruhan','#c98fae','SAR',27.8,38.7),b_ayd=bl('Aydın','#6fb0a8','AYD',27.9,38.05),b_men=bl('Menteşe','#a7a0d0','MEN',28.4,37.2),b_ham=bl('Hamit','#c9a07a','HAM TEK',30.6,37.4,'Hamitoğulları'),b_can=bl('Candar','#9fc4a0','KAS',33.4,41.1,'Candaroğulları'),
 ilh=bl('İlhanlı\nvalileri','#d98a4a','ANK KAY SIV MAL MNG SAL AHL KRZ AZR ERM GUR ART IRK IAC SIN',38.5,39.4,'İlhanlılar (Moğol)'),biz00=bl('Bizans','#b8a8d8','IZN TRK BAL GRC',29.6,40.6),mem=bl('Memlûkler','#c9b06a','HAL SAM FIL MIS ANT URF',38,35.2))
H['yazi']=[['Akdeniz',29.5,34.6,300,5000,0,12.5,'su'],['Karadeniz',35.5,43.1,300,5000,0,12.5,'su'],['Ege',25.2,38.4,250,1600,0,12,'su'],['Marmara',28.1,40.68,150,500,0,11.5,'su'],['Hazar',51,41.4,500,5000,0,12,'su'],['Van\nGölü',42.95,38.6,150,520,0,11,'su'],['Tuz\nGölü',33.4,38.75,150,520,0,11,'su'],['Basra\nKörfezi',50.4,28,900,5000,0,12,'su']]
P=lambda la,lo:(round((lo-H['b0'])*H['kx']),round((H['e0']-la)*H['ky']))
YER={
'cend':('Cend','Seyhun ağzı',44.9,64.3,'985 dolayı','Selçuk Bey’in boyuyla gelip yerleştiği sınır kenti.'),
'merv':('Merv','Horasan',37.66,62.19,'Sultan Sancar’ın başkenti','Dandanakan bu şehrin yakınındadır. Sancar’ın türbesi hâlâ ayakta.','sel-sancar'),
'nisa':('Nişabur','Horasan',36.21,58.8,'1038','Tuğrul Bey’in adının ilk kez cuma hutbesinde anıldığı büyük şehir: hükümdar sayıldığının işareti.'),
'rey':('Rey','bugün Tahran’ın güneyi',35.6,51.44,'Tuğrul’un başkenti','Tuğrul Bey’in adını taşıyan kule buradadır.','sel-tugrul'),
'isf':('İsfahan','İran',32.65,51.68,'Melikşah’ın başkenti','Ulu Cami’nin dört eyvanlı avlusu Selçuklu çağında biçimlendi.','sel-isfahan'),
'bag':('Bağdat','Irak',33.34,44.4,'1055','Halifenin şehri. Tuğrul Bey buraya çağrılınca adı bütün İslam dünyasına yayıldı.'),
'ani':('Ani','Kars yakını',40.51,43.57,'1064','İpek Yolu üstünde büyük surlu şehir. Alp Arslan kuşatıp aldı.','tr-ani'),
'malaz':('Malazgirt','Van Gölü’nün kuzeyi',39.14,42.54,'26 Ağustos 1071','Alp Arslan ile İmparator Romen Diyojen’in savaştığı ova.'),
'ahlat':('Ahlat','Van Gölü kıyısı',38.75,42.48,'mezar taşları kenti','Üç metreyi aşan işlemeli mezar taşlarıyla tanınır.'),
'iznik':('İznik','Marmara’nın doğusu',40.43,29.72,'ilk başkent','1075 dolayında Süleymanşah’ın aldığı surlu şehir. 1097’de Bizans’a döndü.'),
'izmir':('İzmir','Ege',38.42,27.14,'Çaka Bey','Çaka Bey 1080’lerde burada donanma kurdu.'),
'esk':('Dorylaion','bugün Eskişehir',39.77,30.52,'1 Temmuz 1097','I. Kılıç Arslan ile Haçlıların savaştığı yer.'),
'konya':('Konya','İç Anadolu',37.87,32.48,'başkent','1097’den sonra başkent. Alaeddin Camii eski kale tepesindedir.','sel-alaed'),
'miryo':('Miryokefalon','yeri tartışmalı',38.1,30.95,'17 Eylül 1176','Araştırmacılar Denizli ile Konya arasında birkaç boğaz önerir. Harita, Göller Yöresi’ndeki öneriyi gösterir.'),
'kay':('Kayseri','İç Anadolu',38.73,35.48,'ikinci başkent','Ticaret yollarının düğümü; 1206’dan bir şifahane ve tıp medresesi burada.'),
'siv':('Sivas','İç Anadolu',39.75,37.02,'tüccarlar kenti','Kuzey–güney ve doğu–batı kervanlarının buluştuğu yer. Gök Medrese 1271’den.','mog-gok'),
'mal':('Malatya','Fırat’ın batısı',38.35,38.31,'sınır kenti','Danişment ile Selçuklu arasında kırk yıl el değiştirdi.'),
'erz':('Erzurum','Doğu Anadolu',39.9,41.27,'Saltuklu başkenti','1242’de Moğolların ilk aldığı büyük Anadolu şehri.','tr-erzurum'),
'div':('Divriği','Mengücek ülkesi',39.37,38.12,'1228–29','Ulu Cami ve şifahanesi UNESCO listesindedir.','sel-divrigi'),
'ant':('Antalya','Akdeniz',36.89,30.7,'1207','I. Gıyaseddin Keyhüsrev’in aldığı ilk büyük liman.'),
'sin':('Sinop','Karadeniz',42.03,35.15,'1214','Karadeniz’e açılan kapı. Burçtaki yazıt iki dildedir: Arapça ve Rumca.','sel-sinop'),
'ala':('Alanya','Akdeniz',36.54,32.0,'1221','Keykubad’ın adını verdiği liman: Alâiyye.','sel-kizilkule'),
'sug':('Suğdak','Kırım',44.85,34.97,'1220’ler','Selçuklu donanmasının deniz aşıp aldığı ticaret limanı.'),
'shan':('Sultan Hanı','Aksaray–Konya yolu',38.25,33.55,'1229','4.900 metrekare: Türkiye’nin en büyük ortaçağ kervansarayı.','sel-sultanhan'),
'kir':('Malya ovası','Kırşehir',39.3,34.2,'1240','Babaîlerin yenildiği yer. Kırşehir ahilerin de şehridir.'),
'ama':('Amasya','Yeşilırmak',40.65,35.83,'1240','Baba İlyas’ın yakalandığı ve öldürüldüğü şehir.'),
'sams':('Samsat','Fırat kıyısı',37.55,38.5,'1239','Babaî ayaklanmasının çıktığı yöre.'),
'kose':('Kösedağ','Sivas’ın doğusu',40.05,38.1,'26 Haziran 1243','II. Gıyaseddin Keyhüsrev’in ordusunun dağıldığı yer.'),
'elb':('Elbistan','Maraş yöresi',38.2,37.2,'1277','Baybars’ın Moğol ordusunu yendiği ova.'),
'krm':('Karaman','Toroslar’ın kuzeyi',37.18,33.22,'Karamanoğulları','Selçuklu’nun mirası için en uzun çekişen beyliğin yurdu.','sel-yunus'),
'sog':('Söğüt','Bitinya ucu',40.02,30.18,'Osman Bey','Bizans sınırındaki küçük uç beyliği.'),
'ist':('İstanbul','Bizans başkenti',41.01,28.97,'Konstantinopolis','İmparatorun şehri.'),
'antk':('Antakya','Suriye kapısı',36.2,36.16,'1084, 1098','Önce Süleymanşah’ın, sonra Haçlıların aldığı şehir.'),
'urfa':('Urfa','Yukarı Mezopotamya',37.16,38.79,'Edessa','1098–1144 arası Haçlı kontluğu.'),
'hal':('Halep','Suriye',36.2,37.16,'büyük çarşı','Güney kervanlarının kapısı.'),
'tra':('Trabzon','Karadeniz',41.0,39.72,'liman','1204’ten sonra Komnenosların küçük devleti.'),
'teb':('Tebriz','Azerbaycan',38.08,46.29,'İlhanlı merkezi','Moğol hanının Anadolu’yu yönettiği yer.')}
SOL=set('malaz sug hal urfa mal sams esk izmir ani cend rey kay'.split());Y={}
for k,q in YER.items():
  a,c=P(q[2],q[3]);r=dict(a=q[0],i=q[1],k='s',x=a,y=c,n=q[4],d=q[5])
  if k in SOL:r['et']='sol'
  if len(q)>6:r['g']=q[6]
  Y[k]=r
BOZ=dict(zf=ob('fon',240,145,z=-9,c='#d6e4ea'),zz=ob('zemin',240,240,z=-8,c='#b9ad6e'))
OVA=dict(zf=ob('fon',240,145,z=-9,c='#ecdcb4'),zz=ob('zemin',240,240,z=-8,c='#c9ad72'))
SAR=dict(zf=ob('fon',240,145,z=-9,c='#cfe0dc'),zz=ob('zemin',240,240,z=-8,c='#b08a5a'))
KGD=dict(zf=ob('fon',240,145,z=-9,c='#efe6d2'))
def hrt(en,boy,km,**o):   # map picture inside a question
  a=dict(k='ghharita',x=240,y=145,en=en,boy=boy,km=km,goster='',sec='',bolge='',boya='',il='',irmak='',yaz='',cizgi='',oklar='',lej='',lejek='',lejyer='sol',boladi=1);a.update(o);return a
def tk(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='kasket',sc='#8a4a2a',c='#a8553a',biyik=1),**k)))
def al(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='sarik',sc='#f4efe2',c='#3f6b5a',sakal=1),**k)))
def su(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='sarik',sc='#f0d27a',c='#8a2f3a',biyik=1),**k)))
def bz(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='bere',sc='#c9a227',c='#6a3f8a',sakal=1),**k)))
def atl(x,y=238,/,**k): return ob('mgatli',x,y,**dict(dict(yay=1),**k))
def ger(x,y=238,/,**k): return ob('mgger',x,y,**k)

# ───────── 1
oguz=D('oguz','Seyhun kıyısında bir boy',8,
 A('Bu kurs neyi anlatıyor?',
  M('Dört yüz yılın hikâyesi: Aral Gölü’nün doğusunda birkaç yüz çadırla başlar, Konya’da bir başkente, sonra **Söğüt’te** bir uç beyliğine varır.',35.4,45.2,4000,goster='cend merv rey bag malaz konya sog',oklar='64.3,44.9 60,38 51.5,35.6 43,39 32.5,37.9:#b5302a:4'),
  T('Sınırlar bu çağda çizgi değil, **kuşaktı**: iki ülke arasında otlak, akın ve pazar yeri. Haritadaki renkler yaklaşıktır; boyanmayan yerler o sayfada anılmıyor demektir.',yeni=1,**BOZ,a=ger(110,238,s=.8),b=ob('mgkoyun',250,236,n=5),c=ob('ev',410,238))),
 B('zaman','Selçuk Bey',
  M('Seyhun boyunda **Oğuzlar** yaşar: koyun ve at güden, boylara ayrılmış Türkler. Selçuk Bey, Oğuz yabgusunun (hükümdarının) ordu komutanıdır.',41.2,57,1900,t='950 dolayı',i='Oğuz bozkırı',goster='cend',bolge='kar',lej='kar',yaz='Oğuzlar@60.5,44.2'),
  ZZ('985 dolayı','Yabguyla arası açılır. Yüz kadar atlı, bin beş yüz deve, elli bin koyunla **Cend**’e göçer. (Sayılar sonraki yüzyılların kitaplarından.) Burada Müslüman olur, sınırda savaşan bir boyun başına geçer.',i='Cend',**BOZ,a=tk(110,t='Selçuk Bey',sakal=1),b=ger(230,238,s=.8),c=ob('at',335,238),d=ob('mgkoyun',430,236,n=3)),
  ZZ('1009 dolayı','Uzun bir ömürden sonra Cend’de ölür. Oğullarının adları dikkat çeker: Mikâil, İsrail, Musa. Aileyi torunları yürütecektir: **Tuğrul** ile **Çağrı**.',i='torunlar',**BOZ,a=tk(170,t='Tuğrul'),b=tk(310,t='Çağrı',c='#4a6a8a'))),
 A('Otlak yoksa savaş var',
  M('Güneyde iki büyük devlet vardı: **Karahanlılar** ve **Gazneliler**. İkisi de Selçuklu atlısını asker olarak ister, komşu olarak istemezdi.',37.6,52,2900,bolge='kar gaz buv',lej='kar gaz buv',goster='cend merv nisa'),
  T('Boy 1034’te Maveraünnehir’den, ertesi yıl Harezm’den çıkarıldı. Kara Kum çölünü geçip Horasan’a geldiler. Gazneli Sultan Mesud’dan **otlak** istediler; ordu gönderdi.',yeni=1,**OVA,a=tk(90),b=ob('mgdeve',200,238,yuk=1,s=.8),c=ob('mgdeve',310,238,yuk=1,s=.8),d=ob('mgkoyun',420,236,n=4)),
  T('Gelen ordu ganimeti bölüşürken basıldı. Sultan bu kez üç kasaba verdi. Verilen, doyurmadı; akınlar sürdü. İş **tek savaşa** kaldı.',yeni=1,**OVA,a=su(140,t='Gazneli elçi',c='#3f5f8a'),b=tk(330,t='Çağrı',c='#4a6a8a'))),
 tani('Neden göçüyorlar?',
  q3('Elli bin koyunla yeni bir ülkeye geliyorsun. Hükümdar “**kal, ama akın yapma**” diyor, dar bir otlak veriyor. İlk kışta ne olur?',dict(**BOZ,a=ob('mgkoyun',240,236,n=8)),['Otlak yetmez, komşuya taşarsın','Herkes toprağı sürer, çiftçi olur','Sürü kışı kolay geçirir'],'Çoban için **yer**, para gibidir: biterse iş biter. Selçuklu göçünün motoru fetih planından çok otlaktı.',['','Bir kışta toprak, tohum ve öküz bulunmaz.','Dar otlak yazdan tükenir.']),
  q3('Selçuk Bey Cend’e yerleşince, uzaktaki yabgunun **vergi toplayıcılarını** şehirden kovdu. Bunu niçin yapabildi?',dict(**BOZ,a=tk(150,t='Selçuk Bey',sakal=1),b=atl(340)),['Şehir onun korumasını seçti','Yabgu bunu kendisi istemişti','Şehirden büyük bir ordusu vardı'],'Sınır kenti, yılda bir vergiye gelen yabguya değil kapısındaki atlıya güvendi. **Koruma** karşılığı yer: bundan sonraki yüz yılın kuralı.',['','Yabguyla zaten kavgalıydı.','Elinde birkaç yüz atlı vardı.'])))

# ───────── 2
tugrul=D('tugrul','Çadırdan sultanlığa',9,
 A('Susuz ordu',
  M('23 Mayıs 1040, **Dandanakan**. Sultan Mesud, filleri ve ağır ordusuyla çölde yürüdü. Selçuklular önünden çekildi ve kuyuları tuttu.',37.4,60.5,1300,goster='merv nisa',oklar='58.8,36.2 60.4,36.3 61.5,36.9:#3f5f8a:5|63,38.6 62.2,37.9:#b5302a:4',yaz='Dandanakan@61.2,36.3'),
  T('Yaklaşık 16 bin Selçuklu atlısı, aç ve susuz bir orduyu yendi. Mesud Hindistan’a doğru kaçtı. **Horasan** bir günde el değiştirdi; ama hazırlığı beş yıl sürmüştü.',yeni=1,**OVA,a=atl(110),b=atl(220,s=.9),c=kt(370,110,'kuyular tutuldu',170,56,'#f3e2b4'))),
 B('adim','Bir boy nasıl devlet olur?',
  T('Atlı bir boy şehri alabilir. **Yönetmek** başka iş: vergi, mahkeme, su yolu. Tuğrul Bey ne yaptı?',**SAR,a=tk(150,t='Tuğrul Bey'),b=al(320,t='şehrin kadısı')),
  ZZ('Yağmalatmadı','1038’de Nişabur’a girdiğinde boyunun ileri gelenleri yağma istedi. İzin vermedi: şehir artık **onlarındı**.',**SAR,a=tk(120,t='Tuğrul Bey',el=1),b=tk(300,c='#6a6a4a',yuz='uzgun'),c=tk(390,c='#5a5a7a',yuz='uzgun')),
  ZZ('Yazanı yanına aldı','İranlı kâtipler defter tutmayı biliyordu. Kılıç Türklerin, **kalem** İranlıların elinde: bu iş bölümü Konya’ya kadar sürecek.',**SAR,a=al(160,t='kâtip'),b=ob('belge',330,150,w=120,h=150,t='defter',z1=20)),
  ZZ('Halifeyi kazandı','Bağdat’taki halife, İranlı Büveyhî beylerinin elindeydi. Tuğrul 1055’te çağrıldı; halife ona **sultan** dedi. Halife dini, sultan orduyu temsil edecekti.',**SAR,a=al(150,c='#2a2a30',sc='#4a4a52',t='halife'),b=tk(330,t='sultan',c='#8a2f3a')),
  ZZ('Boyu uzağa gönderdi','Kendi Türkmenleri yerleşik köylüyü bunaltıyordu. Çözüm: “**Batıya**, Bizans sınırına gidin; otlak da orada, ganimet de.” Anadolu’ya ilk büyük akınlar böyle başladı.',**BOZ,a=tk(110,t='Tuğrul Bey',el=1),b=atl(270),c=atl(390,s=.9)),giris=1),
 A('Rey’deki kule',
  S_('Tuğrul Bey 1063’te çocuksuz öldü. Başkenti **Rey**, bugün Tahran’ın güney mahallesidir. Bu kulenin onun mezarı olduğu söylenir; kesin değildir.','tugrul'),
  T('Yerine kardeşi Çağrı’nın oğlu geçti: **Alp Arslan**. Bizans imparatoruyla karşılaşacak olan o.',yeni=1,**SAR,a=su(240,t='Alp Arslan'))),
 tani('Sultan gibi düşün',
  q3('Şehri aldın. Askerin üç yıldır ganimet bekliyor. **Yağma** yasak dersen ne olur?',dict(**SAR,a=tk(150,t='sen'),b=tk(330,c='#6a6a4a',yuz='uzgun')),['Asker küser, vergi kalır','Kimse bir şey kaybetmez, herkes sevinir','Şehri de askeri de kaybedersin'],'Yağma bir kez, vergi **her yıl** gelir. Küsen asker için başka bir yol gerekir; batı sınırı bu yoldu.',['','Küsen Türkmen beyi, her sultanın baş derdi oldu.','Doyurulursa kalır.']),
  q3('Halife, bozkırdan gelmiş bir beye neden “sultan” dedi?',dict(**SAR,a=al(150,c='#2a2a30',sc='#4a4a52',t='halife'),b=tk(330,t='Tuğrul')),['Onu koruyacak güç oydu','Uzaktan akrabası olduğu için','Ona borcu vardı'],'Halifenin ordusu yoktu, **onayı** vardı. Beyin ordusu vardı, onayı yoktu. İkisi birbirini tamamladı.',['','Akrabalık sonradan, evlilikle kurulmak istendi.','Paradan söz eden kaynak yok.'])))

# ───────── 3
nizam=D('nizam','Büyük Selçuklu’nun kalemi',9,
 A('Ülkenin düzeni',
  T('Alp Arslan’ın ve oğlu Melikşah’ın veziri aynı adamdı: Tuslu Hasan, bilinen adıyla **Nizamülmülk**, “ülkenin düzeni”. Yaklaşık otuz yıl.',**SAR,a=al(170,t='Nizamülmülk'),b=su(330,t='sultan')),
  M('1092’de ülke Seyhun’dan Akdeniz’e uzanıyordu. Başkent **İsfahan**. Bu genişliği at sırtından değil, defterden yönettiler.',35.2,45.2,4000,bolge='buy',lej='buy',goster='isf rey merv bag'),
  S_('İsfahan Ulu Camii. Avlunun dört yanındaki derin kemerlere **eyvan** denir. Aynı düzeni Anadolu’nun medrese ve kervansaraylarında göreceksin.','isfahan')),
 B('kartlar','Üç araç',
  ZZ('İkta','Maaş yerine **vergi hakkı**. Komutana “şu köyün vergisi senin; karşılığında yüz atlı besle” denir. Toprak onun değildir. Osmanlı’daki tımarın atası.',i='ordu',**KGD,a=ob('ev',120,220,s=.8),b=ob('ok',200,170,x2=280,y2=170,w=5),c=atl(380,230)),
  ZZ('Medrese','Bağdat’ta 1067’de açılan **Nizamiye** ve benzerleri: burslu öğrenci, maaşlı hoca. Devlete kadı ve kâtip yetiştirdi. Gazâlî burada ders verdi.',i='insan',**SAR,a=al(130,t='hoca'),b=dict(kisi(270,238,c='#5a6a8a')),c=dict(kisi(360,238,c='#7a5a6a'))),
  S_('Melikşah gökbilimcilere takvim yaptırdı; ekipte **Ömer Hayyam** da vardı. 1079 tarihli Celâlî takvimi yılbaşını baharın ilk gününe koyar. İran bugün hâlâ aynı ilkeyi kullanır.','hayyam',t='Takvim',i='zaman')),
 A('1092: iki ölüm',
  T('Nizamülmülk Ekim 1092’de bir İsmailî fedaisinin bıçağıyla öldü. Bir ay sonra **Melikşah** da öldü, otuz yedi yaşında. Oğulları taht için savaşmaya başladı.',**SAR,a=al(150,yuz='uzgun',t='vezir'),b=su(330,yuz='uzgun',t='Melikşah')),
  M('Büyük devlet parçalandı. Son büyük sultan **Sancar**, Merv’de 1157’ye kadar dayandı. Biz batıya dönüyoruz: aynı yıllarda Anadolu’da **başka** bir Selçuklu kolu büyüyordu.',35.4,45,4000,goster='merv isf iznik konya',oklar='51.6,32.8 45,36 38,39 31,40:#b5302a:4')),
 tani('Vezirin masası',
  q3('Hazinede para yok, on bin atlı lazım. Köyler vergisini ürünle ödüyor. **İkta** neden işe yarar?',dict(**KGD,a=atl(140,230),b=ob('ev',350,220,s=.8)),['Ürün yerinde askere döner','Köylüden hiç vergi alınmamış olur','Atlılar bedava savaşır'],'Buğdayı başkente taşıyıp satıp maaş dağıtmak yerine, asker buğdayın **yanında** yaşar. Tehlikesi: komutan köyü kendinin sanmaya başlar.',['','Vergi aynı, alan değişir.','Karşılığı köyün vergisi.']),
  q3('Sultan ölür ölmez kardeşler savaşıyor. Bozkır geleneğinde ülke kimindi?',dict(**SAR,a=su(140),b=su(250,c='#3f5f8a'),c=su(360,c='#5a7a4a')),['Bütün hanedanın','En büyük oğulun, yazılı kuralla','Halifenin'],'Ülke ailenin **ortak** malı sayılırdı; her erkek üye hak görürdü. Selçukluların kuruluşunda da, bölünmesinde de bu anlayış var. Osmanlı bunu değiştirecek.',['','Öyle olsaydı kavga azalırdı.','Halife yalnız onaylardı.'])))

# ───────── 4
once=D('once','1071’den önce Anadolu',8,
 A('Boş bir ülke değildi',
  M('Bin elli dolayında Anadolu **Bizans**’ındı: Rumca konuşan kıyı kentleri, doğuda Ermeni ve Süryani köyleri, dağlarda Kürt beyleri. Büyük şehirler, manastırlar, bin yıllık yollar.',39.2,35,1700,bolge='biz ani',lej='biz ani',goster='ist kay ani mal antk'),
  T('Doğu sınırını iki şey korurdu: toprağı karşılığı askerlik yapan **köylü asker**, ve Ermeni prenslikleri. 1000’lerde İstanbul ikisini de zayıflattı.',yeni=1,**KGD,a=kt(130,130,'köylü asker:\nvergiye\nbağlandı',180,110,'#ddd3ea',z1=18),b=kt(350,130,'prenslikler:\nİstanbul’a\nkatıldı',180,110,'#ddd3ea',z1=18))),
 B('zaman','Kapı aralanıyor',
  M('Bizans Ani krallığını da kendine kattı. Artık arada tampon yok: imparatorluk doğudan gelen **akıncıyla** doğrudan komşu.',40,42,900,t='1045',i='Ani',goster='ani erz malaz',bolge='biz ani',lej='biz ani'),
  M('Tuğrul’un kardeşi ve kuzenleri **Hasankale** yakınında Bizans’la ilk büyük savaşı yaptı. Akıncılar geldi, yağmaladı, kışa geri döndü.',39.6,42,900,t='1048',i='ilk çarpışma',goster='erz malaz',oklar='46,38.6 43.8,39.4 42,39.9:#b5302a:4',yaz='Hasankale@41.8,40.35'),
  F('Alp Arslan’ın ilk seferi: 25 günlük kuşatmadan sonra **Ani** düştü. Şehir yağmalandı; çok kişi öldü ya da esir alındı. Bugün surları Kars’ta bomboş bir ovada durur.','tr-ani',t='1064',i='Ani'),
  M('Akıncılar kışın dönmemeye başladı. 1067’de Kayseri, 1069’da Konya yağmalandı. Kaleler duruyordu, **ova** artık güvenli değildi.',38.7,36.5,1500,t='1067–69',i='derin akınlar',goster='kay konya ani',oklar='43.3,40.2 39,39.5 35.8,38.9:#b5302a:4|35.2,38.4 33.6,37.9 32.8,37.9:#b5302a:4')),
 A('İki tarafın da istemediği savaş',
  T('Alp Arslan’ın asıl hedefi **Mısır**’dı: rakip halifelik oradaydı. Anadolu’daki Türkmenler ise sultandan çok kendi beylerini dinliyordu.',**SAR,a=su(150,t='Alp Arslan'),b=ob('ok',220,160,x2=300,y2=195,w=5),c=yazi(390,190,'Kahire',24)),
  T('1068’de İstanbul’da tahta bir asker geçti: **Romen Diyojen**. Doğuyu geri almazsa tahtında kalamazdı; saraydaki **Dukas** ailesi düşmesini bekliyordu.',yeni=1,**SAR,a=bz(170,t='Romen Diyojen'),b=bz(330,c='#4a5a7a',yuz='uzgun',t='Dukas'))),
 tani('Kapıyı kim açtı?',
  q3('İmparator köylü askere “**askerlik yapma, vergi ver**” dedi, parayla yabancı asker tuttu. On yıl sonra sınırda ne eksik olur?',dict(**KGD,a=ob('ev',150,220),b=ob('ev',330,220)),['Toprağını savunan biri','Hazinede yeterince para','Kale duvarı'],'Paralı asker sefer süresince vardır; akın ise **her bahar** gelir. Kapı savaşla değil, nöbetçisiz kaldığı için açıldı.',['','Vergi tam da para getirdi.','Duvarlar yerindeydi, içi boştu.']),
  q3('Alp Arslan 1071 baharında **Halep** önünde. Bizans ordusunun doğuya yürüdüğünü duydu. Ne yapmalı?',dict(a=hrt(38.4,37,1500,goster='hal malaz ist',oklar='29.5,41 36,40 41.5,39.6:#6a3f8a:5')),['Kuşatmayı bırakıp dönmeli','Önce Halep’i bitirip sonra bakmalı','Mısır’a yürümeli'],'Romen Diyojen sultanı uzakta sanıyordu. Alp Arslan Fırat’ı aceleyle geçti, yolda çok hayvan kaybetti, ama **zamanında** Van Gölü’ne vardı.',['','O sırada arkası düşerdi.','Doğudaki kaleler giderse dönüş yolu da gider.'])))

# ───────── 5
malazgirt=D('malazgirt','Malazgirt, 26 Ağustos 1071',12,
 A('Bölünen ordu',
  M('Romen Diyojen Erzurum’a vardı. Sultanı uzakta sanıp orduyu **ikiye** böldü: yarısı Ahlat’a, yarısı kendisiyle Malazgirt’e. Ahlat’a giden yarı bir daha görünmedi.',39.1,42.3,460,goster='erz malaz ahlat',oklar='41.3,39.8 42,39.5 42.4,39.2:#6a3f8a:6|42.1,39.3 42.2,38.9:#6a3f8a:4|43.9,37.9 43.8,38.9 43,39.1:#b5302a:6',lejek='#6a3f8a=Bizans|#b5302a=Selçuklu'),
  T('Ordular ne kadardı? Eski kitaplarda yüz binler yazar. Bugünkü tahmin: Bizans yola **40 bin** dolayında çıktı, savaş günü elinde yarısı vardı. Selçuklu **20–30 bin** atlı.',yeni=1,**KGD,a=cb(110,130,'40 bin','yola çıkan',c=BZ,w=90),b=cb(240,66,'20 bin','savaş günü',c=BZ,w=90),c=cb(370,82,'20–30 bin','Selçuklu',c=SR,w=90))),
 B('adim','Savaştan önceki üç gün',
  T('Malazgirt kalesi 23 Ağustos’ta kolayca düştü. İmparator hâlâ karşısında küçük bir birlik olduğunu sanıyordu.',**OVA,a=bz(150,t='Romen Diyojen'),b=ob('fkule',340,238)),
  ZZ('24 Ağustos','Yiyecek toplamaya çıkanlar Selçuklu ordusuna rastladı. Yardıma giden komutan **Basilakes** esir düştü. Karşıdakinin sultan olduğu anlaşıldı.',**OVA,a=atl(110),b=atl(230,s=.9),c=bz(390,c='#7a5a4a',yuz='uzgun')),
  ZZ('25 Ağustos','Bizans’ın ücretli Türk askerlerinden bir bölümü karşıya geçti. Alp Arslan **barış** elçisi gönderdi; imparator, böyle bir orduyu bir daha toplayamayacağını bilerek geri çevirdi.',**OVA,a=al(150,t='elçi'),b=bz(330,yuz='duz',t='imparator')),
  ZZ('26 Ağustos','Alp Arslan beyaz giydi: ölürse **kefeni** olacaktı. Ordusunu dört kilometre öteye, yarım ay biçiminde dizdi. Buna **hilal** denir.',**OVA,a=su(130,c='#f2efe6',sc='#f2efe6',t='Alp Arslan'),b=ob('at',245,238),c=ob('slkhil',385,130,s=.45)),giris=1),
 A('Hilal nasıl çalışır?',
  T('Ağır zırhlı ordu yürür. **Merkez** ok atarak çekilir, kanatlar yanlarda kalır. Yürüyen ordu, kendi isteğiyle bir torbanın içine girer.',**OVA,a=ob('slkhil',230,130,d=.1)),
  T('Sıcak, susuzluk, ok: saflar gevşer. Ama gevşek ordu bile **yüzü sana dönükken** tehlikelidir. Akşam olunca su ve çadır için geri dönmek zorundadır. Saldırı anı odur.',yeni=1,**OVA,a=ob('slkhil',230,130,d=1,duz=45))),
 dict(t='slkhilal',h='Sen Alp Arslan’sın',b='Saat 11. Karşında ağır bir ordu yürüyor. Her saat ne yapacağını seç. Hücumun **tek**: doğru saatte kullan.',ex='Gerçekte de akşama kadar büyük bir çarpışma olmadı. İmparator dönüş emri verince sağ kanat bunu bozgun sandı. Arkayı tutması gereken **Andronikos Dukas** askerini alıp ordugâha çekildi. Merkez yalnız kaldı.'),
 A('Esir imparator',
  S_('Yaralı bir adam sultanın önüne getirildi; imparator olduğuna inanılmadı. Alp Arslan ayağını boynuna koydu, sonra kaldırıp yanına **oturttu**. (Sultanı tahtında gösteren bu resim yüzyıllar sonra çizildi.)','alp'),
  T('Bir hafta aynı sofrada yediler. Anlaşma: birkaç sınır şehri, fidye, yıllık vergi, bir evlilik. **Anadolu’nun içi** anlaşmada yoktu. Sultan onu yüz askerle uğurladı.',yeni=1,**SAR,a=su(150,t='Alp Arslan'),b=ob('kutu',240,215,w=80,h=14,t='',c='#8a5a2a'),c=bz(340,t='Romen Diyojen'))),
 tani('Bir savaşın hesabı',
  q3('Anlaşmada Anadolu’nun içi yok. Öyleyse kapı **nasıl** açıldı?',dict(**SAR,a=bz(150,yuz='uzgun',t='Romen'),b=bz(330,c='#4a5a7a',t='Dukas')),['Bizans’ta iç savaş çıktı','Sultan ertesi gün anlaşmayı bozdu','İmparator Anadolu’yu sattı'],'Dukaslar yeni imparator seçti, Romen Diyojen’i yakalayıp gözlerini kör etti. Anlaşma **onunla** öldü. On yıl süren iç savaşta kimse sınıra bakmadı.',['','Bozan İstanbul oldu; Alp Arslan ertesi yıl öldü.','Öyle bir madde yok.']),
  q3('Orduyu ikiye bölmek neden imparatorun **en pahalı** hatasıydı?',dict(a=hrt(39.1,42.3,460,goster='erz malaz ahlat',oklar='41.3,39.8 42,39.5 42.4,39.2:#6a3f8a:6|42.1,39.3 42.2,38.9:#6a3f8a:4')),['Sultanın yerini bilmeden böldü','İki kale aynı anda kuşatılamazdı','Yarısı atlı değildi'],'Bölmek yanlış olmayabilirdi; **keşif** yapmadan bölmek yanlıştı. Alp Arslan’ın gözcüleri onu her gün izledi; o, sultanın geldiğini 24’ünde öğrendi.',['','Malazgirt bir günde düştü.','Atlı ve yaya, iki yarıda da vardı.'])),tag='Yap')

# ───────── 6
beyler=D('beyler','Beyler Anadolu’da',9,
 A('On yıl',
  M('Bizans’ta taht kavgası eden her general, rakibine karşı **Türkmen** atlısı kiraladı; ücret olarak da şehir gösterdi. Birçok kale savaşla değil, davetle açıldı.',39.3,33.5,1750,bolge='biz92 ana92 dan sal mng cak erm92',goster='iznik izmir erz ist'),
  T('Gelenler aileleri, sürüleri ve dervişleriyle geldi. Şehirlerde Rumlar, Ermeniler, Süryaniler oturmaya devam etti. Yeni halk önce **yaylalara** yerleşti.',yeni=1,**BOZ,a=ger(80,238,s=.7),b=tk(180),c=dict(kisi(250,238,kad=1,c='#b5643a')),d=ob('mgkoyun',335,236,n=3),e=ob('ev',430,238,s=.8))),
 B('kartlar','Beş bey',
  M('Alp Arslan’ın uzak kuzeni; babası sultana baş kaldırıp ölmüştü. 1075 dolayında **İznik**’i aldı: İstanbul’a birkaç günlük yol. Anadolu Selçuklu devleti böyle başladı.',40,31,1000,t='Süleymanşah',i='İznik',bolge='ana92',goster='iznik ist'),
  M('Sivas, Tokat, Amasya, Niksar. Adı “bilgin” demektir. Destanı **Danişmendnâme**. İlk yüz yılda Selçuklunun en güçlü rakibi.',40,36.3,800,t='Danişment Gazi',i='Sivas ve Tokat',bolge='dan',goster='siv'),
  M('**Erzurum**. Doğu yolunun gümrüğü. 1202’ye kadar yaşadı.',40,41.3,600,t='Saltuk Bey',i='Erzurum',bolge='sal',goster='erz'),
  M('Erzincan, Kemah, **Divriği**. En küçük beylik, en ünlü yapı: yüz elli yıl sonra Divriği Ulu Camii’ni bu aile yaptıracak.',39.6,39,600,t='Mengücek Gazi',i='Erzincan',bolge='mng',goster='div'),
  M('İzmir’de **donanma** kurdu, Midilli ile Sakız’ı aldı, İstanbul’u kuşatmayı düşündü. 1090’larda damadı I. Kılıç Arslan’ın elinde öldü: Bizans, ikisinin arasını açmıştı.',38.5,27,600,t='Çaka Bey',i='İzmir',bolge='cak',goster='izmir')),
 A('Süleymanşah’ın sonu',
  M('1084’te Antakya’yı aldı, 1086’da Halep’e yürüdü ve **başka bir Selçukluya**, Suriye meliki Tutuş’a yenilip öldü. Oğlu Kılıç Arslan rehin olarak Melikşah’ın sarayına gönderildi.',37.8,34,1300,goster='iznik antk hal',oklar='29.8,40.3 32.5,38 35.9,36.5:#3f5f8a:5'),
  T('Melikşah 1092’de ölünce genç adam serbest kaldı ve İznik’e döndü. Dört yıl sonra ufukta hiç beklemediği bir ordu göründü.',yeni=1,**OVA,a=su(150,c='#3f5f8a',t='I. Kılıç Arslan'),b=dict(kisi(350,238,c='#8a8f98',t='?')),c=dict(kisi(420,238,c='#8a8f98')))),
 ilk('Kim nerede?',39.4,33.5,1750,('IZN','**Süleymanşah**’ın başkenti hangi yöredeydi? Haritada dokun.','İznik. İstanbul’a bu kadar yakın bir başkent, Haçlı seferini de çağıracak.'),('SIV','**Danişmentlilerin** merkezi?','Sivas, Tokat, Amasya üçgeni.'),('SAL','**Saltuklular**?','Erzurum: doğudan gelen her kervan buradan geçer.'),('AYD','**Çaka Bey** gemilerini nerede yaptırdı?','İzmir. Bu haritada Aydın yöresinin içinde.')),tag='Öğren')

# ───────── 7
hacli=D('hacli','1097: Haçlılar geliyor',10,
 A('Neden geldiler?',
  T('Bizans imparatoru **Aleksios** batıdan paralı asker istemişti. Papa Urban 1095’te bunu kutsal bir çağrıya çevirdi: hedef **Kudüs**. Beklenen birkaç bin yerine on binler yola çıktı.',**SAR,a=bz(130,t='Aleksios'),b=dict(kisi(350,238,c='#f2efe6',sakal=1,t='papa'))),
  M('Önden gelen düzensiz kalabalık 1096 güzünde İznik yakınında yok edildi. Genç Kılıç Arslan bunu yeterli sandı, ordusuyla **Malatya**’ya, Danişment’le çekişmeye gitti.',39.6,33.5,1300,goster='iznik mal ist',oklar='30,40.2 34,39 37.8,38.4:#3f5f8a:5')),
 B('adim','İznik’ten Konya’ya',
  M('1097 baharında asıl ordu geldi: zırhlı şövalyeler, on binlerce yaya. Kılıç Arslan **doğudaydı**; ailesi ve hazinesi İznik’teydi.',40,31,900,goster='iznik ist esk'),
  M('Geri döndü, kuşatmayı yaramadı. Kent, Haçlılara değil gizlice **Bizans**’a teslim oldu. Sultanın ailesi imparatorun elinde kaldı, sonra geri gönderildi.',40.4,29.6,330,t='İznik, haziran',goster='iznik',oklar='29,41 29.4,40.7 29.6,40.5:#6a3f8a:5'),
  M('Eskişehir yakınında Kılıç Arslan, Danişment’le birlik olup öndeki kolu bastı. Altı yedi bin atlı saatlerce ok yağdırdı. Sonra arkadan **ikinci kol** yetişti.',39.9,30.4,340,t='Dorylaion, 1 Temmuz',goster='iznik esk',oklar='29.8,40.4 30.2,40 30.45,39.85:#a8324a:6|31.4,39.6 30.8,39.7:#3f5f8a:5',lejek='#a8324a=Haçlılar|#3f5f8a=Kılıç Arslan'),
  S_('Bu resim yüzyıllar sonra Avrupa’da çizildi. İki savaş biçimi ilk kez karşılaştı: Türk oku zırhı pek delemedi ama **atı** vurdu; şövalye hücumu ise bir kez değdi mi ezdi.','doryl',t='İki savaş biçimi'),
  M('Kılıç Arslan yöntemini değiştirdi: savaşma, **yak**. Kuyular kapatıldı, ekin yakıldı. Haçlılar yaz sıcağında Konya’ya boş kasabalardan geçti; atlarının çoğu öldü.',38.4,33,950,t='Yanık yol',goster='esk konya kay antk',oklar='30.6,39.6 31,38.4 32.4,37.9 35.3,38.6 36.3,36.4:#a8324a:5'),giris=1),
 A('Ne değişti?',
  M('Bizans kıyıları geri aldı. Haçlılar Urfa’da, Antakya’da, Kudüs’te devlet kurdu. Selçuklular **iç yaylaya** çekildi; başkent **Konya** oldu.',38.8,34.5,1950,bolge='sel10 dan10 biz10 hac kil sal mng art ahl',goster='konya'),
  T('1101’de üç Haçlı ordusu daha geldi. Bu kez Kılıç Arslan ile Danişment **birlikteydi** ve düşmanı tanıyorlardı: üçü de Anadolu’yu geçemedi.',yeni=1,**OVA,a=su(120,c='#3f5f8a',t='Kılıç Arslan'),b=tk(240,c='#5a7a4a',t='Danişment'),c=atl(390))),
 kk('I. Kılıç Arslan','Yer mi, ordu mu?',
  dict(z='Temmuz 1097, Dorylaion’dan sonra',b='Başkentin gitti, hazinen gitti. Elinde birkaç bin atlı var. Haçlı ordusu Konya’ya yürüyor; şehrin surları **zayıf**.',a=dict(**OVA,a=su(140,c='#3f5f8a',t='sen'),b=atl(340)),
   o=[['Konya önünde meydan savaşı veririm','Zırhlı hücum ovada seni buldu. Ordu bitti, şehir **yine** düştü.'],['Şehri boşaltır, ekini yakarım','Haçlılar Konya’yı boş buldu, kalmadı, geçti. Sen ordunu ve **ülkeni** korudun.']]),
  dict(z='1101',b='Yeni bir Haçlı ordusu Ankara üstünden doğuya sapıyor. Danişment Bey, dört yıl önce Malatya için kavga ettiğin rakibin, elçi yolluyor: **birlikte** vuralım mı?',a=dict(**BOZ,a=su(150,c='#3f5f8a',t='sen'),b=tk(330,c='#5a7a4a',t='elçi')),
   o=[['Önce Malatya’yı bana bıraksın','İki ordu ayrı ayrı yetişemedi; yol Haçlılara açık kaldı.','son','Yalnız kalan bey'],['Evet, Malatya sonra konuşulur','**Merzifon** ve Ereğli yakınında üç ordu sırayla dağıtıldı. Malatya kavgası da kısa süre sonra kaldığı yerden sürdü.','son','Ortak düşman']]),
  ex='Kılıç Arslan ikisinde de ikinci yolu seçti. 1107’de Musul’u almaya gitti, Habur ırmağında boğularak öldü.'),tag='Öğren')

# ───────── 8
denge=D('denge','Üç güçlü bir satranç',9,
 A('Kim kimin yanında?',
  M('1110’dan sonra Anadolu’da üç büyük güç vardı: Konya **Selçukluları**, **Danişment**, **Bizans**. Kural basitti: ikisi birleşir, en güçlenen üçüncüyü budar.',39.2,33.5,1700,bolge='sel10 dan10 biz10 hac kil',lej='sel10 dan10 biz10 hac kil',boladi=0,goster='konya siv ist mal'),
  T('Din her zaman yol göstermedi. Selçuklu şehzadesi Danişment’e karşı imparatora, Danişment beyi Selçuklu’ya karşı yine imparatora sığındı. Komşuluk **çıkarla** işledi.',yeni=1,**SAR,a=su(110,c='#3f5f8a',t='Selçuklu'),b=bz(240,t='imparator'),c=tk(370,c='#5a7a4a',t='Danişment'))),
 B('zaman','Dengenin altmış yılı',
  ZZ('1116','**I. Mesud**, kayınpederi Danişment beyinin ordusuyla Konya’ya girip tahtı kardeşinden aldı. Uzun süre küçük ortak olarak yaşadı.',i='Konya',**SAR,a=su(150,c='#3f5f8a',t='Mesud'),b=tk(330,c='#5a7a4a',t='kayınpeder')),
  M('**II. Haçlı Seferi**: Alman kralı Konrad Eskişehir yakınında, Fransız kralı Louis güneybatı dağlarında ağır kayıp verdi. Kara yolu kapanıyor; sonrakilerin çoğu denizi seçecek.',38.9,30.5,1000,t='1147',i='II. Haçlı Seferi',goster='esk konya ist ant',oklar='29.2,40.8 30,40.2 30.4,39.9:#a8324a:5|27.5,38 28.8,37.6 30.4,37:#a8324a:5'),
  S_('Tahta **II. Kılıç Arslan** geçti: aksayan, çoğu kez tahtırevanla taşınan, sabırlı bir adam. Bu, Konya’daki sarayından bir çini; onu gösterdiği düşünülür.','kilic2',t='1156',i='yeni sultan'),
  ZZ('1161–62','İstanbul’a gitti; İmparator **Manuel** onu haftalarca ağırladı, altın gümüş verdi. Karşılığında “alacağım büyük şehirleri sana vereceğim” dedi. Döndü, aldı, **vermedi**.',i='İstanbul',**SAR,a=su(130,c='#3f5f8a',t='Kılıç Arslan'),b=ob('kutu',240,206,w=60,h=60,t='altın',c='#e0b84a'),c=bz(350,t='Manuel')),
  M('Manuel’in Balkanlarda ve İtalya’da işi vardı. Bu arada Danişment’in Kayseri’si, Sivas’ı, Malatya’sı **birer birer** Konya’ya geçti; 1178’de beylik bitti.',39.2,35,1300,t='1164–78',i='Danişment biter',bolge='sel77',lej='sel77',goster='konya kay siv mal')),
 tani('Satranç tahtasında',
  q3('Sen Bizans imparatorusun. Danişment zayıflıyor, Konya büyüyor. **Kime** yardım edersin?',dict(**SAR,a=bz(240,t='sen')),['Danişment’e','Büyüyen ve kazanacak olan Konya’ya','Hiçbirine'],'Dengeyi tutan, **zayıfı** besler. Manuel bunu geç yaptı: 1175’te kaçan Danişment beyleri ona sığındığında Konya artık tek güçtü.',['','İki rakibi teke indirirsin.','Boş bırakılan tahtada biri vezir çıkar.']),
  q3('Kılıç Arslan İstanbul’da **bağlılık** yemini edip dönerek ne kazandı?',dict(**SAR,a=su(240,c='#3f5f8a',t='Kılıç Arslan')),['Batıda on yıldan uzun barış','Bizans tahtı üzerinde miras hakkı','Yeni bir din'],'Gururunu verip zaman aldı. Doğuda işini bitirdiğinde Manuel sözünü sordu. Cevap: **hayır**. Savaş kapıdaydı.',['','Öyle bir hak doğmadı.','Böyle bir şey olmadı.'])))

# ───────── 9
miryo=D('miryo','Miryokefalon, 1176',10,
 A('Son büyük sefer',
  M('Manuel bütün gücünü topladı: 25–35 bin asker, **3.000 araba** dolusu kuşatma aleti ve erzak. Hedef Konya. Kılıç Arslan barış önerdi, geri çevrildi.',38.6,30.8,900,goster='konya miryo ist',oklar='28.6,40 28.9,38.6 29.4,37.9 30.6,38.1:#6a3f8a:6',bolge='biz77 sel77',lej='biz77 sel77'),
  T('Türkmenler ordunun önünden **otu ve suyu** kaldırdı: ekini yaktı, kuyuları kirletti. Orduda dizanteri başladı. Yol dar bir boğaza giriyordu.',yeni=1,**OVA,a=bz(130,yuz='uzgun',t='Manuel'),b=kt(340,130,'kuyu: içilmez',160,56,'#f3e2b4')),
  T('Yaşlı komutanlar “dön ya da önce **gözcü** çıkar” dedi, genç prensler “gidelim” dedi. Manuel gençleri dinledi.',yeni=1,**SAR,a=bz(110,c='#6a6a6a',t='yaşlı'),b=bz(240,t='Manuel'),c=bz(370,c='#3f6b8a',sakal=0,t='genç'))),
 A('Uzun bir yılan',
  T('Kilometrelerce uzayan ordu boğaza sırayla girer: **öncüler**, asıl kol, sağ kanat, **arabalar**, sol kanat, imparator, artçı. Baş ovaya çıkarken kuyruk daha girmemiştir.',**KGD,a=kt(56,130,'öncü',84,50,'#cfd8ea',z1=15),b=kt(148,130,'asıl kol',88,50,'#c3d0ea',z1=15),c=kt(240,130,'arabalar',88,50,'#ecd3a8',z1=15),d=kt(332,130,'imparator',88,50,'#dcc3dc',z1=15),e=kt(424,130,'artçı',84,50,'#cfe0d0',z1=15)),
  T('Boğazda ancak birkaç kişi yan yana yürür. Orada takılan bir şeyin arkasındaki ilerleyemez, önündeki geri dönemez. **Neyi** durdurursan orduyu ikiye bölersin?',yeni=1,**OVA,a=bz(130,t='önde kalan'),b=ob('carpi',240,170,w=44),c=bz(350,c='#5a5a7a',t='arkada kalan'))),
 dict(t='slkgecit',h='Sen Kılıç Arslan’sın',b='Atlıların yamaçlarda saklı. Ordu soldan boğaza giriyor. **Tek** baskın hakkın var: doğru anda bas.',ex='Kılıç Arslan da öncüyü ve asıl kolu bıraktı, **arabaların** olduğu bölüme indi. Sağ kanat yok oldu, mancınıklar yakıldı. Kuşatma aleti olmayan ordu Konya’yı alamazdı; sefer orada bitti.'),
 A('Gece gelen elçi',
  T('Akşam Manuel’in ordusunun önemli bir bölümü hâlâ ayaktaydı. Ertesi gün Selçuklu elçisi geldi: iki sınır kalesini **yık**, git. Kılıç Arslan neden bitirmedi?',**SAR,a=al(150,t='elçi'),b=bz(330,yuz='uzgun',t='Manuel')),
  T('Atlıları ganimete dağılmıştı, Bizans’ın öncüsü ve artçısı sağlamdı. Üstelik **zayıf** bir Bizans, yok olmuş bir Bizans’tan iyi olabilirdi: yerine kimin geleceği belli olmazdı.',yeni=1,**SAR,a=su(240,c='#3f5f8a',t='Kılıç Arslan')),
  S_('Manuel’in kendisinin bu yenilgiyi Malazgirt’e benzettiği yazılır. Bizans bir daha Anadolu’nun **içini** geri almaya çıkmadı.','manuel')),
 tani('Ne değişti, ne değişmedi?',
  q3('Miryokefalon’da ordunun çoğu kurtuldu. Yine de neden **dönüm noktası** sayılır?',dict(**KGD,a=kt(130,130,'1071\nkapı açıldı',170,90,'#ddd3ea',z1=22),b=kt(350,130,'1176\nkapanmadı',170,90,'#cfe0f0',z1=22)),['Geri alma umudu bitti','Bizans o yıl tümüyle yıkıldı','İstanbul kuşatıldı'],'Yüz yıldır Bizans, Türklerin **bir gün** çıkarılabileceğini düşünüyordu. Bu yıllarda Avrupalı yazarlar Anadolu’ya “Turchia” demeye başladı.',['','Yirmi sekiz yıl sonra İstanbul’u alan da Türkler değil, Haçlılar oldu.','Kılıç Arslan böyle bir işe girişmedi.']),
  q3('Yeri bilinmeyen bir savaş nasıl aranır?',dict(a=hrt(38,30.8,560,goster='miryo konya',yaz='başka öneriler de var@30.6,38.9')),['Eski metindeki yolu izleyerek','Haritadaki en büyük ovayı seçerek','En güzel boğazı seçerek'],'Manuel’in mektubu ve tarihçi Honiates bir boğaz ve bir ırmak anlatır. Araştırmacılar tarifi **araziye** oturtmaya çalışıyor; birden çok yer uyuyor. “Bilmiyoruz” da bir bilgidir.',['','Kaynaklar açıkça dar geçit diyor.','Güzellik kanıt değil.'])),tag='Yap')
