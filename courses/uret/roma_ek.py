"""Roma'da bir hayat: imparatorluk haritası, yerler ve yeni dersler (roma-hayat.py kullanır). Yıl 120 dolayları."""
from osmanli_ortak import *
F=FF('rom-')
RM='#b8553d'
RIL='ITA ITTR SMR VAT ESP PRT GIB AND FRA FRAL FRVI MCO LUX BEL CHE LIE GBR IMN JEY GGY AUT SVN HRV HRIS HUN BIH SRB SRNI SRSA MNE MKD ALB KOS GRC GRMK GRBT GREP GRTE GRIO GRKR GRAD GRNA GR12 BGR BGPL BGMK BGRO BGDO ROU ROTR RODO TUR TRKA TRTR CYP SYR LBN ISR PSX JOR EGY LBY TUN DZA MAR MLT ESB'
H=harita(dict(roma=dict(ad='Roma İmparatorluğu',renk=RM,il=RIL,x=13,y=40)),[['Bizim deniz\n(Akdeniz)',17.5,35.2,1500,7000,0,13,'su'],['Karadeniz',34.3,43.4,500,5000,0,12.5,'su'],['Atlas\nOkyanusu',-9.2,46.5,1500,7000,0,12.5,'su'],['Ege',25.2,38.6,200,1500,0,11.5,'su'],['Adriyatik',16.2,42.6,400,2200,40,11.5,'su'],['Kızıldeniz',37.6,21.6,900,5000,55,12,'su']])
Y=yerkur({
'roma':('Roma','bugünkü İtalya',41.89,12.49,'başkent','Bir milyona yakın insan. Bütün yolların taşlarında uzaklık buraya göre yazar.','pantheon'),
'ostia':('Ostia','Roma’nın limanı',41.75,12.29,'liman','Tahıl gemileri buraya yanaşır, yük mavnayla ırmaktan yukarı çekilir. Meydanındaki mozaiklerde nakliyecilerin **reklamları** durur.','ostia'),
'iskenderiye':('İskenderiye','bugünkü Mısır',31.20,29.91,'ekmeğin geldiği yer','Mısır’ın buğdayı Roma’yı doyurur. Buradan kalkan dev gemi, ters rüzgârda Roma’ya **iki ay** gider; dönüşü iki üç hafta sürer.'),
'kartaca':('Kartaca','bugünkü Tunus',36.85,10.32,'eski düşman','Üç savaşta yıkılan rakip şehir, artık Afrika eyaletinin zengin başkenti: tahıl, zeytinyağı, arena için **aslan**.'),
'londra':('Londinium','bugünkü Londra',51.51,-0.09,'dünyanın ucu','Altmış yıl önce kraliçe **Boudica’nın** yaktığı kasaba yeniden kuruldu. Roma’dan gelen mektup bir ayı bulur.'),
'lyon':('Lugdunum','bugünkü Lyon',45.76,4.83,'Galya’nın merkezi','Yolların kavşağı. Galya’da herkes tahta fıçıda **bira** içer; Romalı şarabını amforayla getirtir.'),
'cadiz':('Gades','bugünkü Cádiz',36.53,-6.29,'okyanusun kıyısı','İspanya’nın gümüşü ve **garumu**, yani balık sosu, bu limandan yüklenir.'),
'kudus':('Kudüs','bugünkü İsrail ve Filistin',31.78,35.22,'yıkılmış tapınak','Yahudi isyanı 70 yılında bastırıldı, tapınak yakıldı. On iki yıl sonra yeni bir isyan çıkacak.'),
'antakya':('Antiokheia','bugünkü Antakya',36.20,36.16,'doğunun başkenti','Roma ve İskenderiye’den sonra üçüncü büyük şehir. Geceleri **ışıklandırılan** caddesiyle ünlü.'),
'petra':('Petra','bugünkü Ürdün',30.33,35.44,'kervan şehri','Yemen’den gelen tütsü buradan geçer. Roma on dört yıl önce savaşmadan kattı.'),
'efes':('Ephesos','Selçuk, İzmir',37.94,27.34,'senin şehrin','Asya eyaletinin başkenti, çeyrek milyon insan. **Celsus Kütüphanesi** tam bu yıllarda bitti: bir valinin mezarının üstüne, oğlu yaptırdı.','celsus'),
'bergama':('Pergamon','Bergama, İzmir',39.13,27.18,'hekimlerin şehri','Dik tepede tiyatro, aşağıda ünlü sağlık merkezi **Asklepion**. Dokuz yıl sonra burada Galenos doğacak.','tr:bergama'),
'aspendos':('Aspendos','Serik, Antalya',36.94,31.17,'en sağlam tiyatro','Kırk yıl sonra yapılacak tiyatrosu dünyanın en iyi korunmuşlarından. Su, dağdan **basınçla** indirilip yeniden yükseltilirdi.','aspendos'),
'side':('Side','Manavgat, Antalya',36.77,31.39,'liman','Eskiden korsanların köle pazarı; şimdi zengin bir liman.','tr:side'),
'aizanoi':('Aizanoi','Çavdarhisar, Kütahya',39.20,29.61,'ayakta duran tapınak','**Zeus Tapınağı** bu yıllarda bitmek üzere. Şehirde dünyanın ilk **borsa binalarından** biri sayılan yuvarlak bir pazar yeri de var: duvarında malların fiyat listesi.','aizanoi'),
'ankara':('Ankyra','Ankara',39.94,32.86,'imparatorun vasiyeti','Augustus Tapınağı’nın duvarında imparatorun yaptığı işler **iki dilde** yazılı. Roma’daki aslı kayıp; metni dünyaya Ankara öğretti.','ankara'),
'zeugma':('Zeugma','Nizip, Gaziantep',37.06,37.87,'sınır köprüsü','Fırat’ı geçen köprünün başındaki kışla şehri. Evlerin tabanındaki mozaikler bugün **Gaziantep’te** müzede; şehrin bir bölümü baraj gölünün altında.','zeugma'),
'hierapolis':('Hierapolis','Pamukkale, Denizli',37.92,29.13,'kaplıca','Sıcak suyu, kumaş boyacılığı ve “cehennem kapısı” denen zehirli gazlı mağarasıyla ünlü.','hierapolis'),
'bizans':('Byzantion','İstanbul',41.01,28.98,'küçük bir liman','Şimdilik orta boy bir kasaba. İki yüz yıl sonra imparator **Konstantin** burayı yeni başkent yapacak.'),
'tarsus':('Tarsus','Mersin',36.92,34.89,'öğrenciler şehri','Felsefe okulları Atina’yla yarışır.'),
'pompei':('Pompeii','bugünkü İtalya',40.75,14.49,'gömülü şehir','Kırk yıl önce küllerin altında kaldı.','pompei'),
'cannae':('Cannae','bugünkü İtalya',41.30,16.15,'MÖ 216',''),
'rubikon':('Rubicon','bugünkü İtalya',44.15,12.35,'MÖ 49',''),
'atina':('Atina','bugünkü Yunanistan',37.98,23.73,'okullar şehri','Zengin Romalı oğlunu buraya okumaya yollar.'),
'korint':('Korinthos','bugünkü Yunanistan',37.91,22.88,'iki liman',''),
'delos':('Ege adaları','bugünkü Yunanistan',37.40,25.27,'',''),
'messina':('Messina Boğazı','Sicilya',38.20,15.60,'',''),
},'ostia cadiz lyon side bergama pompei petra kudus londra bizans','rom-')
for q in Y.values():
  if q.get('g','').startswith('rom-tr:'): q['g']='tr-'+q['g'][7:]
SOK=dict(zf=ob('fon',240,145,z=-9,c='#dcebf5'),zz=ob('zemin',240,238,z=-8,c='#b8a888'))
ICE=dict(zf=ob('fon',240,145,z=-9,c='#ecd9bd'),zz=ob('zemin',240,238,z=-8,c='#a8714f'))
KIR=dict(zf=ob('fon',240,145,z=-9,c='#dde8ee'),zz=ob('zemin',240,238,z=-8,c='#8fa06a'))
def sen(x=120,**k): return kisi(x,238,**dict(dict(c='#c8773a',t='sen'),**k))
def rom(x,**k): return kisi(x,238,**dict(dict(c='#f1ece0'),**k))
def kad(x,**k): return kisi(x,238,**dict(dict(c='#7a5a8a',cins='k',uzun=1),**k))

# ───────── Harita ve yol
yol=D('yol','Efes’ten Roma’ya',11,
 A('Denizin çevresi',
  M('Yıl 120 dolayları. Roma, **Akdeniz’in çevresini** dolanan tek devlet. Romalılar ona “bizim deniz” der. Boyalı yerde elli milyondan çok insan yaşıyor. (Sınırlar bugünkü ülkelerden kabaca çizildi.)',40,18,5600,bolge='roma',goster='roma'),
  M('İçeride tek para, tek hukuk, iki ortak dil: batıda **Latince**, doğuda **Yunanca**. Efesli bir tüccar Londra’ya gidebilir. Ama kara pahalıdır: buğdayı **120 kilometre** arabayla taşımak, Akdeniz’i boydan boya geçirmekten çok tutar.',40,18,5600,bolge='roma',boladi=0,goster='roma efes iskenderiye londra')),
 dict(t='isyol',h='Gemiyle Roma’ya',b='**Efes’ten** haziranda yola çıkıyorsun. Yolcu gemisi yok; bir tüccar gemisinin güvertesinde yer pazarlığı yaptın. Yemeğini kendin getirdin.',arac='yelken',km=700,ileri='Yelken aç',bolge='roma',boladi=0,yol=[[27.2,37.9],[26.2,37.5],[25.3,37.3],[24.0,37.5],[23.1,37.8],[22.6,38.1],[21.3,38.2],[19.9,38.0],[17.6,38.0],[15.7,37.9],[15.62,38.3],[14.9,39.2],[13.9,40.6],[12.6,41.4],[12.25,41.72]],dur=[
  dict(yer='efes',t='Efes limanı',b='Liman her yıl biraz daha **kumla** doluyor; işçiler tarıyor. (Bugün deniz sekiz kilometre uzakta.) Kaptan rüzgâra, kurbana ve rüyaya bakıyor: biri kötü görünürse kalkmaz.'),
  dict(k=[25.27,37.30],t='Ege adaları',b='Kaptanlar geceyi limanda geçirmeyi sever; pusula yok, yıldız ve kıyı var. Bu deniz bir zamanlar **korsan** kaynardı. Bugün güvenli.'),
  dict(yer='korint',t='Korinthos',b='Burada kara altı kilometreye iner. Küçük tekneler tekerlekli kızakla **karadan çekilip** öteki denize bırakılır. Böylece Mora’nın fırtınalı burnunu dolaşmazlar.'),
  dict(yer='messina',t='Messina Boğazı',b='Akıntı bir o yana bir bu yana döner. Destanlarda gemileri yutan canavarlar burada yaşar: **Skylla ile Kharybdis**.'),
  dict(k=[13.9,40.6],t='Napoli Körfezi',b='Sağda **Vezüv**. Kırk yıl önce tepesi patladı. Kaptan eliyle gri bir düzlüğü gösterdi: “Orada iki şehir vardı.”',g='rom-vezuv'),
  dict(yer='ostia',t='Ostia',b='İyi havada yaklaşık **üç hafta**. Yüzlerce hamal, tahıl çuvalı, amfora. Kasımdan marta kadar denizler neredeyse kapalıdır; bir ay geç kalsaydın kışı bir limanda geçirecektin.')]),
 B('adim','Bütün yollar böyle yapılır',
  F('Kara yolu istersen o da var: seksen bin kilometreyi aşan taş yol. Bu, en ünlüsü: **Appia Yolu**, MÖ 312. Asker çabuk yürüsün diye yapıldı; tüccar, mektup ve dedikodu da ondan yürüdü.','appia'),
  *[dict(t=t,b=b,a=dict(y=dict(k='rmyolk',x=240,y=145,n=i+1))) for i,(t,b) in enumerate([('Hendek','Yaklaşık bir metre kazılır, dibi **tokmakla** sıkıştırılır.'),('İri taş','Yumruk büyüklüğünde taşlar: su burada birikmeden **süzülür**.'),('Harçlı çakıl','Çakıl kireçle karıştırılır, sertleşince yükü dağıtır.'),('Kum','Üstteki taşlar sallanmasın diye yatak.'),('Levha','Ortası hafif **kambur** döşenir: yağmur iki yandaki oluğa akar. Aynı eğimi bugün asfaltta da görürsün. Her yolda beş kat yoktur; çok yerde çakıl yeterdi.')])],giris=1),
 tani('Yolcunun hesabı',
  q3('Roma yolundaki taşta **LXXII** yazıyor. L 50, X 10, I 1 demek. Taş, Roma’ya uzaklığı **mil** ile verir; bir mil 1,5 kilometre. Yürüyerek günde 30 km gidiyorsun. Kaç gün?',dict(t=ob('rmtas',240,140,yazi='LXXII',z1=60,w=260,h=130)),['Yaklaşık dört gün','Yaklaşık on gün','Yaklaşık yarım gün'],'50 + 10 + 10 + 1 + 1 = 72 mil, 108 km. Bölü 30: **üç buçuk, dört gün**.',['','108 km’yi günde 30’a böl.','Bir günde 108 km yürünmez.']),
  q3('Aynı mermer sütun Roma’ya ya kıyıdan gemiyle 1.500 km ya da karadan 200 km getirilecek. **Ucuzu** hangisi?',dict(m=dict(k='ghharita',x=240,y=145,en=39,boy=20,km=2600,bolge='roma',boladi=0,goster='roma efes')),['Gemi: suda yük kaymaz, itilir','Kara: yol çok daha kısa','İkisi aynı, yük aynı'],'Karada öküz günde 15 km çeker ve **yük kadar** saman yer. Bu yüzden şehirler denize ve ırmağa bakar.',['','Kısa ama tonlarca taşı öküz çekecek.','Yük aynı, taşıyanın masrafı değil.'])),tag='Yap')

# ───────── Yazıt
yazit=D('yazit','Taşı okuyabilirsin',9,
 A('Yedi harfle sayı',
  T('Şehirde her yerde kazınmış sayı var: kapı, sütun, mezar. Yedi harf yeter. **I** 1, **V** 5, **X** 10, **L** 50, **C** 100, **D** 500, **M** 1000.',t=ob('rmtas',240,140,yazi='I V X L\nC D M',z1=52)),
  T('Kural bir: büyükten küçüğe diz, **topla**. LXVI = 50 + 10 + 5 + 1 = 66. Kural iki: küçük harf büyüğün **önüne** geçerse çıkarılır. IV = 4, IX = 9, XL = 40, XC = 90.',t=dict(yazi='LXVI = 66\nXL = 40',z1=44)),
  T('Taş ustası her zaman ikinci kurala uymaz: 4 için **IIII** de yazar. Colosseum’un kapılarında 44, XLIIII diye durur. Bugün saatlerin kadranında da IIII görürsün.',t=dict(yazi='IIII = IV',z1=54))),
 dict(t='rmsayi',h='Sayıyı taşa kazı',tur=[
  dict(b='Colosseum’da **68** numaralı kapı. (IIII gibi uzun yazım da olur.)',sayi=68,ex='LXVIII. Seyircinin elindeki işarette aynı sayı yazardı.'),
  dict(b='Bir askerin mezar taşı: **29** yıl hizmet etti.',sayi=29,ex='XXVIIII ya da XXIX. İkisi de taşlarda görülür.'),
  dict(b='Bugünden bir taş: 1974’te yapılan bir apartman, yılını Roma harfiyle yazdırmak istiyor: **1974**.',sayi=1974,ex='MCMLXXIV: M 1000, CM 900, LXX 70, IV 4. Film jeneriklerinin sonunda da böyle yıllar geçer.')]),
 B('kartlar','Taş neden kısaltır?',
  F('Her harf, usta ve para demek. O yüzden herkesin bildiği sözler **kısaltılır**. Pantheon’un alnındaki yazı: M·AGRIPPA·L·F·COS·TERTIVM·FECIT.','pantheon','Bir cephe','neredeyse hepsi kısaltma'),
  ZZ('SPQR','**Senatus Populusque Romanus**: Roma Senatosu ve Halkı. Devletin imzasıdır. Bugün Roma’nın rögar kapaklarında, çöp kutularında hâlâ yazar.',i='devletin imzası',t=ob('rmtas',240,140,yazi='S P Q R',z1=70)),
  ZZ('L·F','**Lucii Filius**: Lucius’un oğlu. Baba adı kimliktir. Kölenin baba adı yazılmaz; azatlıda F yerine **L** (libertus) ve eski sahibinin adı olur.',i='kimin oğlu',t=ob('rmtas',240,140,yazi='L · F\nL · L',z1=58,vur='L')),
  ZZ('COS','**Consul**: o yılın iki devlet başkanından biri. Yıllar sayıyla değil, konsüllerin adıyla anılırdı: “Filanca ile falancanın yılında.”',i='yılın adı',t=ob('rmtas',240,140,yazi='COS · III',z1=62)),
  ZZ('IMP CAES','**Imperator Caesar**: imparator. Ardından gelen TR P sayısı, kaç yıldır yetkide olduğunu söyler; taşın **yılını** bugün bununla buluruz.',i='imparator',t=ob('rmtas',240,140,yazi='IMP CAES\nTR P VIII',z1=48)),
  ZZ('D M','**Dis Manibus**: ölülerin ruhlarına. Mezar taşı böyle başlar. Sonunda çoğu kez **H S E** gelir: “burada yatıyor”.',i='mezar taşı',t=ob('rmtas',240,140,yazi='D M\nH S E',z1=58)),b='Altı kısaltma öğren, sonra gerçek bir cepheyi okuyacaksın.'),
 tani('Kim, neyi yapmış?',
  q3('Pantheon: **M·AGRIPPA·L·F·COS·TERTIVM·FECIT**. “Fecit” yaptı, “tertium” üçüncü kez demek. Ne yazıyor?',dict(t=ob('rmtas',240,140,yazi='M AGRIPPA L F\nCOS TERTIVM FECIT',z1=36,w=450)),['Lucius oğlu Marcus Agrippa, üçüncü konsüllüğünde yaptı','Marcus ile Agrippa’nın üç oğlu bu tapınağı yaptı','Agrippa üç kez yıkılan tapınağı onardı'],'Oysa binayı bugünkü hâliyle **Hadrianus**, 120’lerde yaptırdı ve eski adı alnında bıraktı. Yazıt doğru okunsa da **yanıltabilir**; tarihi tuğlalardaki damgalar ele verdi.',['','L·F “Lucius’un oğlu” demek, oğulları değil.','Tertium burada konsüllüğün sayısı.']),
  q3('Mezar taşı: **D·M / PRIMO / VIX·AN·XXVI / P·IVLIVS·SECVNDVS / LIBERTO**. “Vix an” yaşadı … yıl. Bu taşı kim, kime dikmiş?',dict(t=ob('rmtas',240,140,yazi='D M PRIMO\nVIX AN XXVI\nP IVLIVS SECVNDVS\nLIBERTO',z1=28,w=420,h=200)),['Publius Iulius, azat ettiği Primus’a','Primus, efendisi Publius’a','Bir baba, 26 yaşındaki oğluna'],'**Libertus**, azatlı demek. Eski efendi, yirmi altı yaşında ölen Primus’a taş diktirmiş. Üç satırda bir ilişki.',['','Taş Primus “için”: ölen o.','Oğul olsaydı F yazardı.'])),tag='Yap')

# ───────── Sofra ve gün
gun=D('gun','Bir gün, on iki saat',10,
 A('Saatin boyu değişir',
  T('Gün doğumundan batımına kadar süre **on ikiye bölünür**: birinci saat, ikinci saat… Gündüz uzunsa saat de uzundur.',s=ob('rmsaat',240,145,gun=12,t='ilkbahar: her saat 60 dakika')),
  T('Yazın gündüz on beş saat sürer; Roma saati **75 dakikaya** çıkar. Kışın dokuz saate iner; bir saat **45 dakikadır**. Hamal yazın daha uzun çalışır, ücreti aynıdır.',s=dict(gun=15,t='yaz: her saat 75 dakika')),
  T('Sokakta sorduğunda kimse dakikayı söylemez. Güneş saatleri birbirini tutmaz; Seneca’nın dediği gibi “filozofları anlaştırmak, **saatleri** anlaştırmaktan kolay”.',s=dict(gun=9,t='kış: her saat 45 dakika'))),
 B('zaman','Yaz günü',
  ZZ('1. saat','Gün ağarır ağarmaz sokak dolar. Yoksul vatandaş, **koruyucusunun** kapısında sıraya girer: selam verir, gerekirse davasında alkışlar; karşılığında yemek parası alır.',**SOK,a=rom(100),b=rom(180,c='#d8c49a'),c=rom(260,c='#c9b89a'),d=kt(390,170,'kapı',90,130,'#8a5a3a',tc='#fff')),
  ZZ('3.–6. saat','Mahkeme, pazar, dükkân, inşaat. Öğretmen sokakta, bir perdenin arkasında ders verir; bağırışı komşular duyar.',**SOK,a=ob('dukkan',160,238,n=6,ad='TABERNA'),b=sen(340)),
  ZZ('6. saat','Tam öğle: **sexta hora**. Ekmek, peynir, zeytin; ardından gölgede uyku. İspanyolca *siesta* sözü buradan gelir.'.replace('*',''),**SOK,a=ob('ekmek',150,230,s=1.4),b=kisi(330,238,c='#c8773a',yuz='mutlu')),
  ZZ('8.–9. saat','**Hamam**. Zengini yoksulu girer, haber burada dolaşır, iş burada bağlanır.',**ICE,a=kt(240,150,'sıcak · ılık · soğuk',300,90,'#bfe0ea')),
  ZZ('9. saatten sonra','Akşam yemeği, **cena**. Yoksulda bulamaç ve sebze; zenginde üç tabak ve uzanarak. Hava kararınca sokağa çıkmak risklidir: aydınlatma yok, hırsız var.',**GECE,a=kt(240,140,'cena',200,90,'#c8773a',tc='#fff',z1=30))),
 A('Uzanarak yemek',
  F('**Triclinium**: üç sedir, ortada masa. Konuk sol dirseğine yaslanır, sağ eliyle yer. Çatal yok; kaşık, bıçak ve parmak var. Yerin kime verildiği, **sıranı** söyler. (Müzede yeniden kurulmuş.)','triclinium'),
  F('Bu bir yer mozaiği: “**süpürülmemiş oda**”. Balık kılçığı, kabuk, üzüm sapı… Zengin, sofrasının bolluğunu tabana resmettirmiş. Gerçek artıkları köleler toplardı.','balik'),
  F('Her yemekte **garum** olurdu: balık tuzla güneşte haftalarca bekletilir, süzülür. Vietnam ve Tayland mutfağının balık sosu neredeyse aynıdır. Tuzluluk ondan gelirdi. (Garum testileri.)','garum')),
 fms('Roma sofrasında olur mu?','Akşam yemeğindesin. Hangileri tabağında **olabilir**, hangileri olamaz? İpucu: Amerika daha bilinmiyor.',[('o','Olabilir'),('y','Olamaz')],
  ('🍅','Domatesli sos','y','Domates Amerika’dan **1500’lerden** sonra geldi. İtalyan mutfağının simgesi bile yeni.','Anayurdu hangi kıta?'),
  ('🍇','Üzüm, incir, ceviz','o','Tatlı tabağının temeli. Şeker yok, tat **baldan** gelir.','Akdeniz’de yetişir mi?'),
  ('🥔','Kızarmış patates','y','Patates And Dağları’ndan. Aynı gemilerle **mısır, biber, kakao** da geldi.','And Dağları nerede?'),
  ('🐭','Ballı yediuyur, küçük bir kemirgen','o','Özel küplerde semirtilirdi; zengin sofrasının gösterişi. Yoksul bunu görmezdi.','Tuhaf gelmesi, imkânsız olması demek değil.'),
  ('🫓','Ekmeğe sürülen sarımsaklı peynir','o','**Moretum**: köylü sabah havanda döver. Tarifini anlatan bir şiir bile var.','İçindekiler nereden?'),
  ('🍝','Makarna','y','Bugünkü anlamıyla yok. “Lagana” denen ince hamur vardı, sosla haşlanmış spagetti **ortaçağın** işi.','Romalı ekmek ve bulamaç yerdi.')),
 tani('Randevu kaçta?',
  q3('Haziran: gündüz on beş saat, güneş 4.30’da doğuyor. Dostun “**dokuzuncu saatin sonunda** yemeğe gel” dedi. Bugünün saatiyle kaçta?',dict(s=ob('rmsaat',240,145,gun=15,su=9,t='haziran')),['16.00’ya doğru','21.00’de','9.00’da'],'Dokuz saat × 75 dakika = 11 saat 15 dakika. 4.30’a ekle: **15.45**. Yemek gün ışığında başlar.',['','O bizim saatimiz; Roma’da saat gün doğumundan sayılır.','Dokuzuncu saat, sabahtan sayılınca öğleden sonradır.']),
  q3('Aralıkta aynı davet: gündüz dokuz saat, güneş 7.30’da doğuyor. Dokuzuncu saatin sonu **ne zaman**?',dict(s=ob('rmsaat',240,145,gun=9,su=9,t='aralık')),['14.15 dolaylarında','15.45’te, haziranla aynı','18.30’da'],'9 × 45 dakika = 6 saat 45 dakika. 7.30 + 6.45 = **14.15**. Aynı söz, bir buçuk saat fark.',['','Kışın saat kısaldı.','Güneş çoktan batmış olur.'])),tag='Yap')

# ───────── Ev içi
aile=D('aile','Babanın sözü, kadının işi',10,
 B('soru','Evde kimin sözü geçer?',
  ZZ('Baba ne kadar güçlü?','**Paterfamilias**, evin en yaşlı erkeği, hukukta herkesin sahibi gibidir: mal onundur, evliliği o onaylar, yeni doğanı **kabul eder ya da etmez**. Kırk yaşındaki oğlunun kazancı bile onundur. Uygulamada çoğu baba bunu sonuna kadar kullanmazdı.',**ICE,a=rom(150,sakal=1,sac='#8a8f96',t='baba'),b=rom(260,c='#d8c49a',t='oğul'),c=kad(360,t='anne')),
  ZZ('Kız kaç yaşında evlenir?','Çoğu on beş ile yirmi arasında, zengin ailede daha erken. Eşi genelde on yaş büyük. Evlilik bir tören değil **anlaşmadır**: birlikte yaşamak ve çeyiz sözleşmesi yeter.',**ICE,a=kad(180,c='#e0902c',t='gelin'),b=rom(290,t='damat')),
  ZZ('Boşanabilir mi?','Evet, **kadın da**. Taraflardan birinin ayrılma isteği yeterlidir. Çeyiz geri döner; çocuklar babada kalır. Bu yüzden zengin çeyizli kadının evde sözü ağırdır.',**ICE,a=kad(130),b=ob('cuval',240,238,s=1.6,t='çeyiz'),c=rom(350,yuz='uzgun')),
  ZZ('Bebek istenmezse?','Yoksulluk, hastalık ya da kız olduğu için sokağa **bırakılanlar** vardı. Çoğunu köle tüccarı ya da çocuksuz aile alırdı. Üç bebekten biri ilk yaşını göremezdi. Bu dünyanın en karanlık yüzlerinden biridir.',**GECE,a=kt(240,190,'',110,40,'#8a6a45'),t=yazi(240,120,'sokak köşesi',20,'#ffffff'))),
 B('kartlar','Dört kadın, dört hayat',
  F('Pompeii’de fırıncı **Terentius Neo** ile eşi. Onun elinde rulo, eşinin elinde **yazı tableti ve kalem**: “Hesapları ben tutuyorum.” Ressama özellikle böyle çizdirmişler.','cift','Fırıncının eşi','dükkânın ortağı'),
  F('Pompeii’nin yün tüccarı ve rahibesi. Forumdaki en büyük binalardan birini kendi parasıyla yaptırdı; heykelini **çamaşırcılar loncası** diktirdi.','eumachia','Eumachia','iş kadını'),
  F('Altı **Vesta rahibesinden** biri. Çocukken seçilir, otuz yıl evlenmez, şehrin hiç sönmemesi gereken ateşini bekler. Babasının sözünden çıkar, vasiyet yazar, arenada en önde oturur.','vesta','Vesta rahibesi','otuz yıllık söz'),
  ZZ('Ebe','Mezar taşlarında adları vardır: **obstetrix**. Doğum en tehlikeli gündür; her yüz doğumda bir iki anne ölürdü. İyi ebenin elleri yumuşak, tırnakları kısa olmalı diye yazar hekim Soranos.',i='obstetrix',**ICE,a=kad(170,c='#4a7a6a',t='ebe'),b=kt(330,190,'doğum sandalyesi',150,70,'#c9a06a')),b='Oy veremez, görev alamazlardı. Ama boş durmadılar.'),
 karar('Dul Iulia’nın yılı',
  dict(z='Ocak',b='Bu kez **Iulia’sın**: kocan öldü, kumaş dükkânı, iki çocuk ve borç kaldı. Kayınbiraderin “yeniden evlen, dükkânı ben yönetirim” diyor. Kadın mal sahibi olabilir, ama büyük sözleşmede bir **vasi**, yani erkek kefil imzası ister.',a=dict(**ICE,a=kad(120,t='sen'),b=rom(350,t='kayınbirader')),
   o=[['Dükkânı kendim yürütür, imzayı azatlımıza attırırım','Eski köleniz, şimdi azatlınız Felix, vasi olmayı kabul etti. Pek çok dul **tam böyle** yapardı.'],['Evlenirim, dükkânı ona bırakırım','Rahat bir yıl geçti. Ama kasanın anahtarı artık sende değil; çeyizini almak için **boşanman** gerekecek.']]),
  dict(z='Haziran',b='Yün gemisi battı. Elinde ya **kızının çeyizi** var ya da tefecinin parası: ayda yüzde bir faiz.',a=dict(b=None,c=ob('cuval',250,238,s=1.5,t='çeyiz'),d=rom(390,c='#8a7a5a',t='tefeci')),
   o=[['Borç alır, sonbahar satışına kadar dayanırım','Faiz ağırdı ama kış öncesi pelerin satışı iyi gitti. Kasımda borç kapandı.','son','Dükkân ayakta'],['Çeyizi harcarım','Dükkân kurtuldu. Kızına iki yıl sonra gelen iyi teklif **çeyizsiz** olduğu için geri çekildi.','son','Bedeli kızın ödedi']]),
  ex='Çocuklu ve **üç doğum yapmış** özgür kadın, vasiden kurtulup kendi imzasını atabilirdi. Hukuk değişmeden insanlar arasından yol buluyordu.'),
 A('Balmumu üstünde okul',
  F('Yazı tahtaları: üstü balmumu, ucu sivri kalemle kazınır, küt ucuyla silinir. Bu incecik ahşap mektuplar da sınırdaki **Vindolanda’dan**. Birinde öğrenci bir dize yazmış, altına öğretmen eklemiş: “**özensiz**”.','tablet'),
  F('Pompeii’den bir duvar resmi: elinde tablet, dudağında kalem. Uzun yıllar şair Sappho sanıldı; büyük olasılıkla **okumuş olduğunu** göstermek isteyen zengin bir genç kız.','safo'),
  T('Okul parasızlar için değildi. Yaklaşık on kişiden biri iyi okurdu. Ders gün doğmadan başlar, öğretmen ezber ve **sopa** kullanırdı. Hesap parmakla ve boncuklu tahtayla: rakamlarla toplama yapmak zordu.',yeni=1,**SOK,a=rom(100,sakal=1,t='öğretmen'),b=kisi(230,238,boy='cocuk',c='#c8773a'),c=kisi(300,238,boy='cocuk',c='#7a9a5a'),d=kisi(370,238,boy='cocuk',c='#5a7a9a'))),tag='Öğren')

# ───────── Tanrılar
tanri=D('tanri','Tanrılarla pazarlık',10,
 A('Veriyorum ki veresin',
  T('Roma dininde önce **inanç** sorulmaz, **iş** sorulur: kurban zamanında kesildi mi, söz doğru okundu mu? Mantığı bir sözleşmedir: “Veriyorum ki veresin.” Yağmur gelmezse belki tören yanlış yapılmıştır.',**ICE,a=rom(130,t='rahip'),b=kt(320,190,'sunak',110,80,'#d6cebd'),c=ob('daire',320,140,w=14,c='#ff8a3a')),
  T('Evin de tanrıları vardır: **Larlar**. Mutfağın köşesinde küçük bir dolap, önünde her sabah bir lokma ekmek, bir damla şarap. Taşınan kutuyu yanına alır.',yeni=1,**ICE,a=kt(340,150,'',110,140,'#8a5a3a'),b=ob('daire',340,130,w=14,c='#ffd257'),c=kad(180)),
  T('Büyük karardan önce **kuşlara** bakılır. Savaşta kutsal tavuk taşırlardı: yemi iştahla yerse saldırılır. Bir komutan yemeyen tavukları “o zaman içsinler” diye denize attı ve savaşı kaybetti.',yeni=1,**SOK,a=ob('rmtavuk',300,238,s=1.5),b=rom(130,yuz='saskin'))),
 B('kartlar','Şehre yeni gelen tanrılar',
  F('Mısır’dan gelen **İsis**: denizcilerin, annelerin koruyucusu. Tapınağı Pompeii’de bile vardı. Rahipleri başını kazıtır, her gün tapınağı açıp kapatır; törenler gizemlidir.','isis','İsis','Mısır’dan'),
  F('**Mithras** boğayı öldürür. Yeraltında, mağara gibi küçük odalarda yalnız erkekler toplanır; çoğu asker ve gümrükçü. Yedi basamaklı üyelik, gizli selam. Ne öğretildiği hâlâ tam bilinmiyor.','mithras','Mithras','sınır boylarından'),
  ZZ('Yahudiler','Tek tanrıya inanır, imparatora kurban kesmezler. Eski bir halkın eski geleneği olduğu için Roma çoğu zaman **ayrıcalık** tanıdı. Yahudiye’de vergi ve saygısızlık yüzünden çıkan isyanlar ise ağır bastırıldı.',i='eski ve tek tanrılı',**ICE,a=kisi(180,238,c='#5a6a8a',sakal=1),b=kt(330,150,'yedi kollu\nşamdan',150,90,'#ffe08a')),
  ZZ('Hristiyanlar','Yahudiliğin içinden doğan yeni bir topluluk. Evlerde toplanır, köleyi ve hanımı **aynı sofraya** oturtur. Kurbana katılmadıkları için “tanrıları kızdırıyorlar” diye kuşku çekerler.',i='yeni ve küçük',**ICE,a=kad(140),b=rom(230,c='#c9b89a'),c=kisi(320,238,c='#8a6a5a')),b='Roma yeni tanrılara açıktı. Yeter ki eskilerine de saygı gösterilsin.'),
 karar('Vali Plinius’a gelen mektup',
  dict(z='Yıl 112, Bitinya (bugünkü Bursa–Kocaeli)',b='Bu kez **vali Plinius’un** kâtibisin. İmzasız bir mektup geldi: içinde Hristiyan olduğu ileri sürülen kişilerin uzun listesi. Vali soruyor: “Ne yapalım?”',a=dict(**ICE,a=rom(120,t='Plinius'),b=ob('belge',250,130,w=100,h=130,t='liste\nimza yok',z1=18),c=sen(390,t='sen')),
   o=[['Listedekilerin hepsini tutuklatalım','Yüzlerce insan. Kimi komşusuna kızan birinin yazdığı ad. Hapis doldu.'],['İmparatora yazıp soralım','Plinius’un gerçekten yaptığı buydu. Mektubu ve cevabı bugün **elimizde**.']]),
  dict(z='İki ay sonra',b='İmparator **Traianus’un** cevabı: “Aranıp bulunmasınlar. Suçlanıp inkâr etmezlerse cezalandırılsınlar. İmzasız ihbar **hiç kabul edilmesin**; çağımıza yakışmaz.” Vali okuyup susuyor.',a=dict(b=dict(t='cevap')),
   o=[['Tutarsız: suçsa neden aranmasın?','İki yüz yıl sonra yazan Hristiyan yazar **Tertullianus** tam bunu söyler: “Aramıyorsun ama cezalandırıyorsun.”','son','Kural kondu'],['Makul: kimse ihbarla yakılmasın','Uygulama şehre ve valiye göre değişti: çoğu yıl sakin, bazı yıllar kanlı.','son','Kural kondu']]),
  ex='İki yüz yıl sonra denge tersine döndü: **313’te** Hristiyanlık serbest oldu, **380’de** devletin dini. Bu kez eski tapınaklar kapatıldı.'),
 tani('Bir inancı anlamak',
  q3('Romalı bir subay Mithras’a, Jüpiter’e ve imparatorun ruhuna **aynı hafta** kurban kesiyor. Bu ona tuhaf gelir miydi?',dict(**ICE,a=kisi(150,238,c='#a8281e',sapka='migfer'),b=kt(340,150,'üç sunak',150,90,'#d6cebd')),['Hayır: tanrılar birbirini dışlamaz','Evet: birini seçmesi gerekirdi','Evet: üçü birbirine düşmandı'],'“Bir din seçmek” fikri **sonradan** geldi. Bugünün gözüyle soru sormak, en sık yapılan hatadır.',['','Bu bizim alışkanlığımız.','Aynı şehirde, yan yana tapınakları vardı.']),
  q3('Bir kaynak: “Hristiyanlar gizlice toplanıp **çocuk yiyor**.” Yazan, onları hiç görmemiş biri. Aynı söylenti başka çağlarda başka azınlıklar için de çıkmış. Ne düşünürsün?',dict(a=ob('balon',240,150,t='Duydun mu…',w=200,z1=22)),['Kapalı topluluklara atılan kalıp bir iftira','Ateş olmayan yerden duman çıkmaz','Kaynak eski olduğu için güvenilir'],'“Eti ve kanı” sözünü duyan biri böyle yorumlamış olabilir. Aynı iftira **aynı biçimde** tekrar ediyorsa, olay değil korku anlatılıyordur.',['','Dumanı çıkaran çoğu zaman söylentinin kendisidir.','Eski olması görmüş olması demek değil.'])),tag='Öğren')

# ───────── Pompeii
pompei=D('pompei','Pompeii’nin son günü',11,
 A('Bir öğle vakti duran şehir',
  F('Pompeii, on bir bin kişilik orta boy bir şehir. Arkada **Vezüv**. Kimse onun yanardağ olduğunu bilmiyordu; yamaçları bağdı, sekiz yüz yıldır uyuyordu.','pompei'),
  F('79 yılı. Ağustos mu, ekim mi? Eski kitaplar ağustos der; kazıda bulunan ve **17 Ekim’e** benzeyen kömür yazı, nar ve kalın giysiler sonbaharı düşündürür. Tarih hâlâ tartışmalı.','kalip')),
 B('zaman','Yirmi dört saat',
  ZZ('12.00','Dağın tepesi patladı. Kül ve gaz **otuz kilometre** yükseğe çıktı, tepede yayıldı. Görgü tanığı genç Plinius onu “fıstık çamına” benzetti.',**SOK,a=ob('ssmantar',240,240,s=1.15,kul=1)),
  ZZ('13.00–18.00','Şehrin üstüne hafif, delikli taşlar yağdı: **süngertaşı**. Saatte on beş santim birikiyordu. Can yakmazdı ama gökyüzü karardı. Kaçanların çoğu **bu saatlerde** kurtuldu.',**GECE,**{f'k{i}':ob('daire',30+i*36,40+(i*53)%170,w=5,c='#c9c2b4') for i in range(12)},a=kisi(200,238,c='#8a6a5a',adim=1),b=kisi(280,238,c='#5a6a8a',adim=1)),
  ZZ('Gece','Çatılar yükü taşıyamayıp çöktü. Evde bekleyenler, “geçer” diyenler taşların altında kaldı. Körfezin karşısında deniz geri çekildi; amiral **Yaşlı Plinius** kurtarmaya giderken kıyıda öldü.',**GECE,a=ob('ev',150,240,s=1.4),b=ob('ev',340,240,s=1.4)),
  ZZ('Sabah 7.30','Sütun çöktü. Üç yüz derecelik gaz ve kül, dağdan aşağı **saatte yüz kilometreyle** indi. Buna piroklastik akıntı denir. Şehirde kalan bin kadar kişi birkaç dakikada öldü.',zf=ob('fon',240,145,z=-9,c='#4a3a34'),a=kt(240,150,'300 °C\n100 km/sa',260,120,'#c8553d',tc='#fff',z1=30)),
  F('Sonra **beş metre** kül. Şehir on yedi yüzyıl unutuldu. (Ressam Brüllov’un 1833’te hayal ettiği son an.)','son','Sessizlik')),
 karar('Fırıncının evinde',
  dict(z='Öğleden sonra iki',b='Fırıncısın. Gökten küçük, hafif taşlar yağıyor; sokakta bileğe geliyor. Fırında **ekmek** var, evde eşin ve yaşlı annen. Komşu “çatının altı güvenli” diyor. Şehir kapısı on dakika.',a=dict(**GECE,a=sen(130,tc='#ffffff'),b=ob('ev',340,240,s=1.4)),
   o=[['Hemen çıkarız, başımıza yastık bağlarız','Plinius’un mektubunda insanlar tam böyle yapar: **yastık**, bezle bağlı. Yürümek zor ama yol açık.'],['İçeride bekler, dinince çıkarız','Taş dinmedi. Akşama kapı dışarıdan **kapandı**; pencereye tırmanmak gerekti.']]),
  dict(z='Akşam altı',b='Kapının dışındasın. İki yol: güneydeki **limana** ya da kuzeydeki yoldan tepelerden **uzağa**. Karanlık. Herkes limana koşuyor.',a=dict(b=None,k1=kt(270,170,'liman',120,60,'#5f9ec4',tc='#ffffff'),k2=kt(405,120,'tepeler',110,60,'#8fa06a',tc='#ffffff')),
   o=[['Uzağa, dağdan ters yöne yürürüz','On beş kilometre. Gece yarısı bir handa durdun. Sabahki akıntı **oraya varmadı**.','son','Kurtuldunuz'],['Limanda gemi bekleriz','Deniz çok dalgalıydı, gemiler yanaşamadı. Komşu şehir Herculaneum’da **kıyıda bekleyen üç yüz kişinin** iskeleti bulundu.','son','Gemi gelmedi']]),
  ex='Pompeii’de on bir bin kişiden yaklaşık **binden fazlasının** kalıntısı bulundu. Çoğu insan zamanında çıktığı için yaşadı. Nereye gittiklerini, başka şehirlerdeki Pompeiili soyadlarından izliyoruz.'),
 tani('Külün sakladığı',
  q3('Kazıcı Fiorelli 1863’te kül tabakasında **boşluklar** olduğunu fark etti: beden çürümüş, külde biçimi kalmıştı. Bu biçimi nasıl görünür yaptı?',dict(a=ob('kutu',240,150,w=300,h=130,t='',c='#8a8278'),b=ob('kutu',240,160,w=120,h=40,t='boşluk',c='#3a342c',tc='#fff')),['Boşluğa sıvı alçı döktü','Külü elekle tek tek ayıkladı','Boşluğun resmini çizdirdi'],'Alçı donunca kül kazındı: bir insanın **son duruşu**, giysi kıvrımı bile çıktı. Bugün saydam reçine de kullanılıyor.',['','Eleyince boşluk da yok olur.','Yalnız kesitini görürdü.']),
  q3('Bir fırında **seksen bir** somun, bir tezgâhta para, bir duvarda seçim yazısı bulundu. Sıradan bir ören yerinden farkı ne?',dict(**ICE,a=ob('ekmek',150,230,s=1.5),b=kt(340,130,'“Seçmenler,\nLucius’a oy verin!”',220,90,'#f1ece0')),['Hayatı terk edilmeden, bir anda durmuş','Çok daha eski bir şehir','Yalnız zenginlerin eşyası kalmış'],'Başka yerlerde insanlar **taşınırken** eşyasını götürür; geriye kırık döküntü kalır. Burada çarşamba öğleni duruyor.',['','Roma’dan bile gençti.','Fırın ve seçim yazısı herkesin.'])),tag='Yap')

# ───────── Hekim
hekim=D('hekim','Bergamalı hekim',9,
 A('Gladyatörlerin doktoru',
  F('**Galenos**, 129’da Bergama’da doğdu. Babası mimardı; rüyasında Asklepios’u görünce oğlunu hekim yaptı. (Bu portre yüzyıllar sonrasından; gerçekte neye benzediğini bilmiyoruz.)','galen'),
  T('İlk işi Bergama’da **gladyatörlerin** hekimliğiydi. İnsan bedenini kesip incelemek hoş görülmezdi; açık yaralar ona “**bedene açılan pencere**” oldu. Döneminde beş dövüşçü öldü; öncekinde altmış.',yeni=1,**ICE,a=rom(150,sakal=1,t='Galenos'),b=kisi(340,238,c='#a8714f',ten='#c98d62',t='gladyatör')),
  T('Sonra Roma’ya gidip imparatorların hekimi oldu. Yazdıkları Arapçaya, Latinceye çevrildi ve **bin üç yüz yıl** ders kitabı kaldı. Doğruları da yanlışları da.',yeni=1,a=ob('cubuk',130,215,h=20,w=80,c='#8a9aba',t='yaşadığı',d='87 yıl'),b=ob('cubuk',340,215,h=165,w=80,c='#b8553d',t='okutulduğu',d='≈ 1.300 yıl'))),
 B('kartlar','Dört sıvı kuramı',
  ZZ('Kan','Sıcak ve ıslak. Bahar. Fazlaysa ateş ve kızarma: hekim **kan alır**. Neşeli insana “kanlı canlı” dememiz buradan.',i='sıcak · ıslak',a=ob('daire',240,140,w=70,c='#c8372d')),
  ZZ('Balgam','Soğuk ve ıslak. Kış. Fazlaysa nezle, uyuşukluk. Çare: sıcak ve **kuru** yiyecek, biber.',i='soğuk · ıslak',a=ob('daire',240,140,w=70,c='#bcd3d8')),
  ZZ('Sarı safra','Sıcak ve kuru. Yaz. Fazlaysa **öfke**. Yunancası *kholē*: “kolera” ve “kolik” buradan.'.replace('*',''),i='sıcak · kuru',a=ob('daire',240,140,w=70,c='#e3b23a')),
  ZZ('Kara safra','Soğuk ve kuru. Sonbahar. Fazlaysa hüzün: **melankoli**, sözcüğü sözcüğüne “kara safra”.',i='soğuk · kuru',a=ob('daire',240,140,w=70,c='#3a342c')),b='Hastalık, dengenin bozulmasıdır. Dört sıvıyı aç; sonra bu kuramın nerede yanıldığını konuşacağız.'),
 tani('İşe yarar mıydı?',
  q3('Hangi Roma uygulaması bugün de **doğru** sayılır?',dict(**ICE,a=rom(140,sakal=1),b=kt(330,150,'şarap, sirke\nsıcak demir',180,90,'#fff')),['Yarayı şarap ve sirkeyle yıkamak','Ateşi olan hastadan kan almak','İltihaplı yarayı “iyi irin” diye açık bırakmak'],'Alkol ve asit mikrobu azaltır. Romalı mikrobu bilmiyordu; **işe yaradığını** görmüştü. Neden bilmeden doğru iş yapılabilir.',['','Zaten halsiz hastayı zayıflatırdı.','Yüzyıllarca sürdü; enfeksiyonun kendisiydi.']),
  q3('Galenos “kan karaciğerde yapılıp uzuvlarda **tüketilir**” diye yazdı. Yanlıştı. 1.400 yıl neden kimse düzeltmedi?',dict(b=ob('belge',240,140,w=170,h=180,t='GALENOS',z1=24)),['Kitabı bedenden daha güvenilir sayıldı','Kimse onu okumuyordu','Kalp o zaman daha küçüktü'],'Beden kitapla çelişince “beden **bozulmuş**” dediler. 1628’de Harvey ölçtü: kalp bir saatte vücut ağırlığından çok kan basıyor. Tüketilemez, **dolaşır**.',['','Tersine, herkes onu okuyordu.','İnsan bedeni değişmedi.'])),
 A('Ordunun getirdiği hastalık',
  M('165 yılında doğudan dönen ordu bir salgın getirdi: ateş, döküntü, ishal. Büyük olasılıkla **çiçek**. İmparatorluğun belki onda birini öldürdü. Belirtileri yazdığı için “**Galenos vebası**” da denir.',39,24,5000,bolge='roma',boladi=0,goster='roma antakya',oklar='43.5,34.5 39.5,36.0 36.4,36.3:#2b2b31:7|35.6,36.0 27,35.6 18,37.5 13.0,41.2:#2b2b31:7|12.0,43 8.5,46.4 5.0,49.5:#2b2b31:6'),
  T('Aynı yollar, aynı gemiler, aynı düzen: buğdayı ve askeri çabuk taşıyan ağ, hastalığı da **çabuk** taşıdı. Bağlı olmanın bedeli, iki bin yıl sonra uçakla da ödendi.',yeni=1,a=kt(125,130,'yol ağı',180,90,'#dcefdf',z1=26),b=kt(355,130,'salgın ağı',180,90,'#f6d0c4',z1=26),o=yazi(240,142,'=',44,K))),tag='Öğren')

# ───────── Cannae
def cn(t,b,f): return dict(t=t,b=b,a=dict(c=dict(k='rmcannae',x=240,y=145,faz=f)))
savas=D('savas','Cannae: kaybetmeyi öğrenmek',10,
 A('Dağları aşan düşman',
  F('MÖ 218. Kartacalı komutan **Hannibal**, yirmi altı yaşında. Babasının ona çocukken ettirdiği söylenen yemin: “Roma’ya asla dost olmayacağım.”','hannibal'),
  M('Romalılar onu denizden bekliyordu. O, **fillerle** İspanya’dan yürüyüp ekimde Alpler’i aştı. Ordusunun yarısını dağda bıraktı. İtalya’ya indiğinde üst üste iki Roma ordusunu yok etti.',42.5,4.5,2700,bolge='roma',boladi=0,goster='roma kartaca cannae',oklar='-0.9,37.8 0.3,40.8 3.4,43.4 6.9,45.0 9.6,44.8:#2f6fa3:7|10,44.4 12.2,43.0 14.4,41.9 15.8,41.4:#2f6fa3:7'),
  T('MÖ 216 yazı. Roma tarihinin en büyük ordusunu topladı: **seksen bin** kişi. Plan basitti: ortadan ezip geç. Hannibal’ın elli bin askeri vardı.',yeni=1,a=ob('cubuk',140,215,h=160,w=100,c='#b5302a',t='Roma',d='80 bin'),b=ob('cubuk',340,215,h=100,w=100,c='#2f6fa3',t='Hannibal',d='50 bin'))),
 B('adim','Yukarıdan bak',
  dict(b='2 Ağustos, düz bir ova. Kırmızı Roma, mavi Hannibal. Atlılar iki kanatta. Hannibal’ın ortasındaki **ince, öne çıkık** yaya kavsine dikkat et.',a=dict(c=dict(k='rmcannae',x=240,y=145,faz=0))),
  cn('Roma yükleniyor','Kalın Roma ortası, karşısındaki ince sıraya çarpar. Romalılar derin dizilmiş: arkadakiler **vuruşamaz**, yalnız iter.',1),
  cn('Orta geri çekiliyor','Hannibal ortasını en gözü pek askerlerine vermişti; yanlarındaydı. Çöküyor gibi görünür ama **kopmaz**: kavis içe döner. Roma sevinçle içine dalar.',2),
  cn('Kanatlar dönüyor','İki yanda bekleyen tecrübeli Afrika piyadesi **içe** döner. Atlılar Roma atlısını dağıtıp arkaya dolanır.',3),
  cn('Çember','Seksen bin kişi kıpırdayamayacak kadar sıkıştı. Akşama kadar **elli bin** Romalı öldü: bir günde, Vietnam’daki on yılın Amerikan kaybı kadar.',4),giris=1),
 karar('Senatoda o gece',
  dict(z='MÖ 216, ağustos',b='Haber geldi. İki konsülden biri ölü, seksen senatör ölü. Kapılarda ağlayan kadınlar. **Senatörsün**. Hannibal, tutsakları para karşılığı geri vermeyi ve barış konuşmayı öneriyor.',a=dict(**ICE,a=rom(120,t='sen'),b=rom(230,yuz='uzgun'),c=rom(340,yuz='uzgun')),
   o=[['Barış konuşulmaz; tutsaklar geri alınmaz','Gerçekte bu oldu. Yas **otuz günle** sınırlandı, şehir kapıları tutuldu, köleler satın alınıp asker yapıldı.'],['Fidyeyi öderiz, adam lazım','Senato bunu reddetti: Hannibal’a para, askere “teslim ol, kurtarırız” demek olacaktı. Sekiz bin tutsak **köle** satıldı.']]),
  dict(z='Ertesi yıl',b='Yeni ordu hazır. Komutan **Fabius** diyor ki: “Onunla açık ovada savaşmayalım. Peşinden gidelim, erzağını keselim, yorulsun.” Genç subaylar ona “korkak” diyor.',a=dict(b=rom(330,sakal=1,sac='#8a8f96',t='Fabius'),c=None),
   o=[['Fabius’u dinleriz','Hannibal İtalya’da on dört yıl daha kaldı, **bir daha büyük zafer** kazanamadı. “Oyalayıcı” lakabı, övgüye döndü.','son','Zaman Roma’nın yanında'],['Bir kez daha açık savaş','Aynı komutana aynı oyunu oynamak. Cannae’den önce iki kez **tam bunu** yapmışlardı.','son','Gerçekte beklediler']]),
  ex='Roma, Hannibal’ı kendi yöntemiyle yendi: genç **Scipio** onu yıllarca izledi, atlısını onunki kadar güçlendirdi, MÖ 202’de Afrika’da **Cannae’yi tersine** uyguladı.'),
 tani('Bu dersten çıkan',
  q3('Roma’nın asıl gücü neydi? Hannibal **her savaşı** kazandı, savaşı kaybetti.',dict(a=ob('cubuk',130,215,h=50,w=90,c='#2f6fa3',t='Hannibal',d='yedek asker'),b=ob('cubuk',340,215,h=165,w=90,c='#b5302a',t='Roma',d='yedek asker')),['Kaybı yerine koyabilen bir düzen','Daha iyi komutanlar','Daha iyi kılıçlar'],'İtalya’daki ortak şehirler **asker** borcu olan müttefiklerdi; çoğu Cannae’den sonra bile ayrılmadı. Bir gün kaybedebilirsin, **düzenin** duruyorsa.',['','O gün karşıda daha iyisi vardı.','Kılıçlar benzerdi.']),
  q3('Bir takım, daha güçlü rakibe karşı ortayı **bilerek** boşaltıyor; rakip oradan dalınca kanatlardan kapatıyor. Hangi unsur olmazsa plan çöker?',dict(c=dict(k='rmcannae',x=240,y=145,faz=2)),['Ortanın çekilirken dağılmaması','Rakibin sayıca az olması','Havanın güneşli olması'],'“Çekiliyormuş gibi yapmak”, gerçekten çekilmekten **daha zordur**. Hannibal bu yüzden oradaydı.',['','Cannae’de rakip daha kalabalıktı.','Rüzgâr ve toz konuşulur, ama belirleyici değildi.'])),tag='Yap')

# ───────── Sezar
sezar=D('sezar','Kendini kurtarmak için cumhuriyeti yıkanlar',10,
 A('Kral istemeyen şehir',
  F('Senin yaşadığın Roma’da imparator var. Yüz elli yıl önce yoktu: **cumhuriyet**, “herkesin işi”. İki konsül, bir yıl için; her biri ötekine **hayır** diyebilir. (Senatoyu gösteren 19. yüzyıl resmi.)','senato'),
  T('Halkın da savunucusu vardı: **tribun**. Tek sözü kararı durdururdu: **veto**, “yasaklıyorum”. Bu söz bugün Birleşmiş Milletler’de aynen kullanılıyor.',yeni=1,**ICE,a=rom(110,t='konsül'),b=rom(210,t='konsül'),c=rom(370,c='#c9b89a',t='tribun'),d=ob('balon',370,70,t='VETO!')),
  T('Düzen, fetihlerle bozuldu. Zengin senatörler savaş esirlerini tarlaya sürdü; köylü asker döndüğünde toprağını satmıştı. İşsiz kalabalık, ona **toprak** söz veren generale bağlandı: devlete değil.',yeni=1,**KIR,a=kisi(140,238,c='#a8281e',sapka='migfer',yuz='uzgun',t='asker'),b=ok(200,140,310,140,c=K),c=rom(380,t='general'))),
 kk('Iulius Caesar','Bir ırmak, bir karar',
  dict(z='Ocak, MÖ 49',b='Sekiz yılda **Galya’yı** aldın: milyona yakın ölü, sayısız köle, sana tapan on bin asker. Senato emrediyor: “Orduyu bırak, sivil gel.” Gelirsen mahkeme bekliyor. İtalya sınırı küçük bir ırmak: **Rubicon**. Orduyla geçmek **iç savaş** demek.',a=dict(m=dict(k='ghharita',x=240,y=145,en=43.7,boy=11,km=900,bolge='roma',boladi=0,goster='rubikon roma',oklar='9.5,45.3 11.0,44.8 12.2,44.25:#2b2b31:7')),
   o=[['Geçerim: zar atıldı','Gerçekte söylediği aktarılan söz bu. Üç ayda İtalya’yı aldı; iç savaş **dört yıl** sürdü.'],['Orduyu bırakır, mahkemeye çıkarım','Düşmanları bunu bekliyordu. Sürgün ya da ölüm; ama cumhuriyet belki **bir kuşak** daha yaşardı. Bilemeyiz.']]),
  dict(z='Şubat, MÖ 44',b='Kazandın. Takvimi düzelttin, borçları hafiflettin, eski düşmanlarını bağışladın. Kendini “**ömür boyu diktatör**” ilan ettirdin. Bir törende dostun Antonius başına taç uzatıyor. Kalabalık susuyor.',a=dict(m=None,**ICE,a=rom(160,t='sen'),b=ob('yazi',300,150,t='taç?',z1=34,c='#7a5a12')),
   o=[['Tacı geri iterim','Üç kez geri itti; kalabalık alkışladı. Ama **ömür boyu** sözü duruyordu.','son','Yetmedi'],['Takarım','Roma’da en ağır suçlama “kral olmak istemek”ti. Bunu görünür yapmak, hançerleri **öne çekerdi**.','son','Gerçekte takmadı']]),
  ex='15 Mart, MÖ 44. Altmış kadar senatör, çoğu onun **bağışladığı** kişiler, onu yirmi üç yerinden bıçakladı. “Cumhuriyeti kurtardık” dediler.'),
 A('Hançer neyi kurtardı?',
  F('Caesar’ın yaşarken yapıldığı sanılan bir başı. Seyrek saçından rahatsız olduğu, defne tacını bu yüzden sevdiği yazılır.','sezar'),
  T('Suikastçılar meydana çıkıp “özgürlük!” diye bağırdı. Halk evine kapandı. Vasiyet okundu: Caesar her yurttaşa **üç aylık ücret** bırakmıştı. Cenaze ayaklanmaya döndü; katiller şehirden kaçtı.',yeni=1,**SOK,a=ob('kalabalik',150,238,n=10),b=ob('belge',350,140,w=110,h=130,t='vasiyet',z1=18)),
  T('On üç yıl daha iç savaş. Sonunda Caesar’ın 18 yaşındaki evlatlığı **Octavianus** herkesi yendi ve Augustus oldu. Cumhuriyeti kurtarmak için vurulan hançer, onun **son çivisi** oldu.',yeni=1,a=kt(110,130,'cumhuriyet',160,80,'#fff'),b=kt(370,130,'imparatorluk',170,80,'#f6d0c4'),o=ok(195,130,280,130,'13 yıl savaş',c=K,ty=-14))),
 tani('Tek adam mı, düzen mi?',
  q3('Caesar olmasaydı cumhuriyet yaşar mıydı? **Hangi olgu** “sorun tek adam değildi” diyenleri destekler?',dict(a=yazi(240,100,'Marius → Sulla → Pompeius',26,G1),b=yazi(240,160,'→ Caesar → Octavianus',26,K)),['Ondan önce de Roma’ya yürüyen oldu','Caesar aynı zamanda iyi bir yazardı','Takvim değişirken bir yıl 445 gün sürdü'],'Sulla, MÖ 88’de aynı şeyi yaptı. Asker maaşını **generalden** beklediği sürece sıradaki biri çıkacaktı.',['','Doğru, ama nedenle ilgisi yok.','Takvimi düzeltirken oldu; cumhuriyetle ilgisi yok.']),
  q3('Bugün “**Rubicon’u geçmek**” deyimini duyduğunda ne anlarsın?',dict(m=dict(k='ghharita',x=240,y=145,en=44,boy=12,km=500,bolge='roma',boladi=0,goster='rubikon')),['Dönüşü olmayan adımı atmak','Zor bir yolu kestirmeden geçmek','Küçük bir işi gereksiz büyütmek'],'Kendisi dar bir dere; yeri bile **tam bilinmiyor**. Anlamı büyüten, arkasındaki yasaktı.',['','Kestirme değil, sınır.','İş zaten büyüktü.'])),tag='Yap')

# ───────── Anadolu
anadolu=D('anadolu','Roma senin yanı başında',10,
 gez('Anadolu’daki Roma','Türkiye’de, İtalya’dakinden **daha çok** ayakta antik tiyatro var. Dokuz yere dokun: o yıllarda neydi, bugün **neresi**?',38.3,32.0,1350,'efes bergama aspendos side aizanoi ankara zeugma hierapolis bizans',[
  ('İmparatorun “Ben şunları yaptım” listesi, Roma’da kayboldu; dünya onu bu şehirdeki tapınağın **duvarından** okudu.','ankara','Hacı Bayram Camii’nin hemen yanında duruyor.','Bugünkü başkent.'),
  ('Fırat kıyısındaki kışla şehri. Mozaiklerdeki **“Çingene Kızı”** buradan çıktı.','zeugma','Baraj suyu yükselirken yapılan kazı, 2000 yılında dünya haberi oldu.','Güneydoğuda.'),
  ('Duvarında **fiyat listesi** olan yuvarlak pazar yeri: “Şu mal en çok şu kadar.”','aizanoi','Diocletianus’un enflasyonla savaşan fermanının bir kopyası.','Kütahya’da.'),
  ('Şu an küçük bir liman. İki yüzyıl sonra **yeni Roma** olacak.','bizans','330’da adı Konstantinopolis oldu. Adını sonra bütün bir devlete verecek: Bizans.','Boğaz’ın kıyısında.')],bolge='roma',boladi=0),
 B('kartlar','Bir ören yerini okumak',
  F('**Tiyatro mu, amfitiyatro mu?** Yarım daireyse tiyatro: oyun ve söz için. Tam daire ya da yumurtaysa amfitiyatro: dövüş için. Anadolu’da neredeyse hepsi **yarım**: gladyatörler tiyatroya sığdırılırdı.','aspendos','Yarım daire','tiyatro'),
  F('Sütunun **başlığına** bak: düz tabaksa Dor, iki kıvrımlı salyangozsa İyon, yaprak demetiyse Korint. Roma, yapraklıyı en çok sevdi. (Aizanoi’de dışta İyon, içte karışık başlık var.)','aizanoi','Sütun başı','üç başlık'),
  F('Ön yüzü süslü, arkası boşsa: **çeşme, kütüphane** ya da sahne duvarıdır. Celsus’ta ortadaki sütunlar kenardakilerden biraz uzun; bina olduğundan **geniş** görünür.','celsus','Gösteriş cephesi','göz aldatmaca'),
  ZZ('Cadde','Geniş, taş döşeli, iki yanı sütunlu yol şehrin ana caddesidir. Taşlardaki **tekerlek izini** ve ortadaki kapakları ara: altında lağım vardır.',i='sütunlu yol',**KIR,**{f's{i}':ob('mrsutun',60+i*60,238,s=0.7) for i in range(7)}),
  ZZ('Kapı üstü','Şehir kapısı ya da hamamda uzun yazıt varsa önce **adları** ara: IMP CAES görürsen imparator; ΑΥΤΟΚΡΑΤΩΡ görürsen aynı sözün Yunancası. Anadolu’da yazıtların çoğu **Yunancadır**: Roma yönetti, halk Yunanca yazdı.',i='iki dil',t=ob('rmtas',240,140,yazi='IMP CAES\nΑΥΤΟΚΡΑΤΩΡ',z1=40,w=440))),
 dict(t='iskoy',h='Bugünkü haritada bul',en=38.6,boy=32.0,km=1500,tol=110,tur=[dict(yer='efes',b='**Ephesos**: Selçuk’un yanında, İzmir’in güneyi.'),dict(yer='zeugma',b='**Zeugma**: Fırat’ın kıyısı, Gaziantep’in doğusu.'),dict(yer='ankara',b='**Ankyra**: adı iki bin yıldır neredeyse aynı.'),dict(yer='aizanoi',b='**Aizanoi**: Kütahya’nın güneybatısı, denizden uzak.'),dict(yer='tarsus',b='**Tarsus**: Çukurova’nın batı ucu.')]),
 tani('Rehbersiz gezi',
  q3('Bir tabelada “antik **amfitiyatro**” yazıyor. Karşında bir yamaca yaslanmış yarım daire basamaklar ve düz bir sahne duvarı var. Doğrusu?',dict(**KIR,a=ob('kutu',240,190,w=280,h=60,t='sahne duvarı',c='#c9bda4')),['Tiyatro: yarım daire','Amfitiyatro: tabela yanılmaz','Stadyum: burada koşu yapılırdı'],'“Amfi” Yunanca **iki yandan** demek: iki tiyatronun birleşmişi. Tabelalarda bile sık karışır.',['','Karıştırılan iki sözcük bunlar.','Stadyum uzun ve dardır.']),
  q3('Müzede bir taş: üstte kabartma adam, altta “**D M … VIX AN LX**”. Neye bakıyorsun?',dict(t=ob('rmtas',240,140,yazi='D M\nVIX AN LX',z1=54)),['Altmış yaşında ölmüş birinin mezarına','Altmışıncı yıl için dikilmiş bir kutlama anıtına','Roma’ya altmış mil kaldığını yazan yol taşına'],'D M: ölülerin ruhlarına. VIX AN: yaşadı … yıl. Artık müzede etiketi **kapatıp** okuyabilirsin.',['','D M ile başlayan taş mezardır.','Yol taşında ölü duası olmaz.'])),tag='Yap')

# ───────── Sınav
sinav=D('sinav','Zaman yolcusu sınavı',9,
 fms('Yıl 120, Roma. Bu sahnede ne yanlış?','Bir film çekiliyor, danışmanı sensin. Hangi ayrıntı **o yıla** ait değil?',[('d','Doğru, kalsın'),('y','Yanlış, çıkar')],
  ('🏢','Beş altı katlı kira evleri, altında dükkânlar','d','İnsula. Seyirci şaşıracak, ama doğrusu bu.','İlk dersteki evi hatırla.'),
  ('🐎','Atlı asker üzengiye basıp doğruluyor','y','Üzengi Avrupa’ya yüzyıllar **sonra** geldi.','Roma’dan mı kaldı, listesine bak.'),
  ('🍅','Sofrada domatesli makarna','y','İkisi de yok: biri Amerika’dan, öteki **ortaçağdan**.','Amerika biliniyor muydu?'),
  ('✍️','Fırıncının eşi balmumu tablete hesap yazıyor','d','Pompeii’deki portre tam bunu gösterir.','Terentius Neo’nun eşinin elinde ne vardı?'),
  ('👍','Tribün, başparmağını **yukarı** kaldırıp yaşam veriyor','y','Kaynak yalnız “çevrilmiş başparmak” diyor; yönü bilmiyoruz. Kesinmiş gibi gösterme.','Arena dersindeki kanıta dön.'),
  ('📚','Efes’te Celsus Kütüphanesi yepyeni','d','Tam o yıllarda bitti.','Senin şehrindi.')),
 dict(t='iskoy',h='Haritada yerine koy',en=40,boy=17,km=4600,tol=420,tur=[dict(yer='iskenderiye',b='Roma’nın **ekmeği** buradan yüklenir.'),dict(yer='kartaca',b='Hannibal’ın şehri.'),dict(yer='londra',b='Mektubun **bir ayda** ulaştığı uç.'),dict(yer='pompei',b='79 yılında kül altında kalan şehir.'),dict(yer='antakya',b='İmparatorluğun **üçüncü** büyük şehri; bugün Türkiye’de.')]),
 tani('Roma’yı tartmak',
  q3('“Roma barışı” (Pax Romana) için bir İskoç önderin ağzından şöyle yazılır: “Yağmaya, öldürmeye **düzen** derler; çöle çevirir, adına barış koyarlar.” Bunu yazan kişi **Romalı** tarihçi Tacitus. Bu bize ne söyler?',dict(a=ob('belge',240,140,w=180,h=170,t='Tacitus',z1=24)),['Roma’nın içinden de eleştiri çıkabiliyordu','Tacitus aslında İskoçtu','Bu söz uydurma, işe yaramaz'],'Konuşmayı büyük olasılıkla kendisi yazdı. Ama bir Romalının bunu **düşünebilmiş** olması, sözün kendisinden önemli.',['','Senatördü, valinin damadıydı.','Uydurma konuşma da yazarın düşüncesine kanıttır.']),
  q3('Yıl 120’de bu şehirde yaşamak ister miydin? Karar vermeden önce sorulacak **ilk** soru?',dict(**SOK,a=rom(100),b=kad(200),c=kisi(300,238,c='#8a6a5a'),d=yazi(400,170,'?',70,K)),['Orada kim olurdum?','Hangi ayda giderdim?','Yemekleri beğenir miydim?'],'Senatör, dul, hamal, köle: aynı sokak, **dört ayrı** Roma. Her çağ için ilk soru budur.',['','Mevsim önemli, ama kaderini belirleyen o değil.','Garuma alışırdın.'])),tag='Yap')
