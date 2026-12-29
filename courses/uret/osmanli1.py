"""Osmanlı'nın son yüzyılı, birinci yarı (osmanli-son-yuzyil.py kullanır)."""
from osmanli_ortak import *
F=FF('osm-')
def fes(x,y=238,/,**k): return dict(kisi(x,y,sapka='fes',biyik=1),**k)
def sarik(x,y=238,/,**k): return dict(kisi(x,y,sapka='sarik',sakal=1),**k)
SEHO=dict(zf=ob('fon',240,145,z=-9,c='#dbe2e8'),zz=ob('zemin',240,240,z=-8,c='#a9a295'))
def hrt(en,boy,km,**o):
  a=dict(k='ghharita',x=240,y=145,en=en,boy=boy,km=km,goster='',sec='',bolge='',boya='',il='',irmak='',yaz='',cizgi='',oklar='',lej='',lejek='',lejyer='sol',boladi=0);a.update(o);return dict(m=a)
def KP(don,once,simdi,metin):
  """dersin ilk kartı: kim tahtta, önceki dersten ne kaldı, şimdi ne geliyor"""
  return T(metin,yeni=1,ust=ob('kutu',240,44,w=400,h=46,t=don,c='#5a4632',tc='#fffaf0',z1=19),a=kt(118,165,once,190,110,'#e9e2d2',z1=20),o=ok(220,165,258,165,c=G1),b=kt(362,165,simdi,190,110,'#fff1cc',z1=20))
OS='#c8963a';BG='#e6cf94';RU='#7c8f63';AH='#a08bb0';YE='#7fa9c4'
OSK='TUR TRKA TRTR GEBA GEAH GRC GRNA GR12 GRMK GRBT GREP GRTE GRKR GRAD BGR BGPL BGMK BGRO BGDO SRB SRNI SRSA KOS MKD BIH ALB RODO CYP SYR LBN ISR PSX JOR IRQ KWT SAHI'
BAG='ROU MDA EGY LBY TUN DZA MNE'
def cik(s,yok): return ' '.join(k for k in s.split() if k not in yok.split())
O1878=cik(OSK,'TRKA GEBA GEAH GRC GRNA SRB SRNI BIH BGR BGPL RODO BGDO CYP')
O1914=cik(O1878,'GRTE GRKR GR12 GRMK GRBT GREP GRAD BGMK BGRO SRSA KOS MKD ALB KWT')+' SAAS YEKU'
RUS='RUS UKR BLR EST LVA LTU LTVI LTKL BLBA UKVO UKRI FIN POL KAZ GEO GEAB AZE ARM UZB TKM KAB'
AHM='AUT HUN CZE SVK SVN HRV HRIS SRVO ROTR ROBU UKGA UKZA UKCE PLGA ITTR'
BOLGE=dict(
 cek=dict(ad='Osmanlı Devleti',lej='Doğrudan İstanbul’dan yönetilen',renk=OS,il=OSK,x=33,y=39),
 bag=dict(ad='bağlı eyaletler',lej='Bağlı, kendi beyi ya da valisi güçlü',renk=BG,il=BAG,x=28,y=27),
 rusya=dict(ad='Rusya',renk=RU,il=RUS,x=40,y=52),avus=dict(ad='Avusturya',lej='Avusturya',renk=AH,il=AHM,x=16.5,y=47.6),
 o1878=dict(ad='Osmanlı',renk=OS,il=O1878,x=33,y=39),o1914=dict(ad='Osmanlı',renk=OS,il=O1914,x=33,y=39))
H=harita(BOLGE,DENIZ)
Y=yerkur({
'istanbul':('İstanbul','başkent',41.01,28.97,'başkent','Saray ve hükümet burada. Hükümetin oturduğu binaya **Bâb-ı Âli**, “yüce kapı” denir.','dolmabahce'),
'kahire':('Kahire','Mısır',30.05,31.25,'bağlı eyalet','Başında, İstanbul’un atadığı ama kendi ordusunu kuran bir vali olacak: **Mehmet Ali Paşa**.','mehmetali'),
'cezayir':('Cezayir','Kuzey Afrika',36.75,3.06,'bağlı eyalet','Kendi seçtiği dayılar yönetir. İstanbul’a asker değil, arada bir hediye yollar. 1830’da **Fransa** alacak.'),
'tunus':('Tunus','Kuzey Afrika',36.80,10.18,'bağlı eyalet','Bir aile kuşaktan kuşağa yönetir; hutbe padişah adına okunur. 1881’de Fransa alacak.'),
'trablus':('Trablusgarp','bugünkü Libya',32.89,13.19,'bağlı eyalet','1835’te İstanbul yeniden doğrudan yönetmeye başlar. 1911’de **İtalya** çıkarma yapacak.'),
'bagdat':('Bağdat','bugünkü Irak',33.31,44.37,'uzak eyalet','İstanbul’dan buraya bir emir haftalarca at sırtında gider. **Dicle** kıyısında, İran sınırına yakın.'),
'sam':('Şam','bugünkü Suriye',33.51,36.29,'hac yolunun kapısı','Her yıl binlerce hacı burada toplanıp Medine’ye yürür: kırk gün çöl.'),
'mekke':('Mekke','Hicaz',21.42,39.83,'kutsal şehir','Padişahın “halife” ve “iki kutsal şehrin hizmetkârı” sayılmasının dayanağı. Şehri yerel bir aile, **şerifler** yönetir.'),
'selanik':('Selanik','bugünkü Yunanistan',40.64,22.94,'liman','Balkanların büyük limanı. Yahudi, Türk, Rum ve Bulgar yan yana yaşar. Yüz yıl sonra **1908 devrimi** burada örgütlenecek.'),
'saray':('Saraybosna','bugünkü Bosna-Hersek',43.86,18.41,'sınır eyaleti','Avusturya sınırına yakın. Halkının büyük bölümü Müslüman ve Slavca konuşur.'),
'bukres':('Bükreş','bugünkü Romanya',44.43,26.10,'bağlı beylik','Eflak beyliğinin merkezi. Beyini padişah atar, vergi yollar; ama ülkeyi yerli soylular yönetir.'),
'belgrad':('Belgrad','bugünkü Sırbistan',44.80,20.46,'sınır kalesi','1804’te burada başlayan ayaklanma, Sırplara adım adım özerklik getirecek.'),
'navarin':('Navarin','bugünkü Yunanistan',36.94,21.70,'1827 deniz savaşı','Osmanlı ve Mısır donanması bir öğleden sonrada yandı.','navarin'),
'edirne':('Edirne','bugünkü Türkiye',41.68,26.56,'eski başkent','Balkan yollarının düğüm noktası.'),
'konya':('Konya','Anadolu',37.87,32.49,'1832 savaşı','Mısır ordusu burada padişahın ordusunu yendi.'),
'kutahya':('Kütahya','Anadolu',39.42,29.98,'ordunun durduğu yer','1833.'),
'akka':('Akka','Filistin kıyısı',32.93,35.08,'liman kalesi','1832’de İbrahim Paşa aldı.'),
'nizip':('Nizip','Gaziantep yakını',37.01,37.79,'1839 savaşı','Osmanlı ordusu bir kez daha yenildi.'),
'sinop':('Sinop','Karadeniz kıyısı',42.02,35.15,'1853 baskını','Rus donanması limandaki Osmanlı filosunu yaktı.'),
'silistre':('Silistre','Tuna kıyısı',44.12,27.26,'dayanan kale','1854.'),
'sivastopol':('Sivastopol','Kırım',44.61,33.52,'349 günlük kuşatma','Rus Karadeniz donanmasının üssü.','sivastopol'),
'varna':('Varna','Karadeniz kıyısı',43.21,27.91,'müttefik limanı','1854.'),
'plevne':('Plevne','bugünkü Bulgaristan',43.41,24.62,'beş aylık savunma','1877.'),
'sipka':('Şıpka','bugünkü Bulgaristan',42.75,25.33,'dağ geçidi','1877.'),
'yesilkoy':('Ayastefanos','bugünkü Yeşilköy',40.96,28.82,'antlaşma','1878. İstanbul’un hemen dışı.'),
'kars':('Kars','doğu sınırı',40.60,43.10,'doğu cephesi','1877’de düştü.'),
'erzurum':('Erzurum','doğu',39.91,41.27,'doğu cephesi','1877’de halk tabyaları savundu.'),
'filibe':('Filibe','bugünkü Plovdiv',42.15,24.75,'Doğu Rumeli’nin merkezi',''),
'manastir':('Manastır','bugünkü Bitola',41.03,21.33,'üçüncü ordu',''),
'resne':('Resne','bugünkü Kuzey Makedonya',41.09,21.01,'dağa çıkan yüzbaşı','1908.'),
'amman':('Amman','bugünkü Ürdün',31.95,35.93,'istasyon',''),
'maan':('Maan','bugünkü Ürdün',30.19,35.73,'istasyon',''),
'tebuk':('Tebük','bugünkü Suudi Arabistan',28.38,36.57,'istasyon',''),
'medine':('Medine','Hicaz',24.47,39.61,'hattın sonu',''),
'derne':('Derne','bugünkü Libya',32.76,22.64,'çöl savunması','1911–12.'),
'tobruk':('Tobruk','bugünkü Libya',32.08,23.96,'liman',''),
'rodos':('Rodos','On İki Ada',36.44,28.22,'İtalya’nın aldığı adalar','1912.'),
'luleburgaz':('Lüleburgaz','Trakya',41.40,27.35,'1912 savaşı',''),
'catalca':('Çatalca','İstanbul’un batısı',41.14,28.46,'son savunma hattı','1912.'),
'kumanova':('Kumanova','bugünkü Kuzey Makedonya',42.13,21.71,'1912 savaşı',''),
'canakkale':('Çanakkale','boğaz',40.15,26.40,'1915–16','İtilaf donanması boğazı geçemedi, karaya çıkan ordu sekiz ay sonra çekildi. Ayrı bir kursta anlatılıyor.','gelibolu'),
'sarikamis':('Sarıkamış','Kafkas cephesi',40.33,42.59,'Aralık 1914','Enver Paşa kış ortasında dağları aşıp Rus ordusunu kuşatmak istedi. On binlerce asker savaşamadan **dondu**. Fotoğraf Rus siperleri.','sarikamis'),
'suveys':('Süveyş Kanalı','Mısır',30.42,32.35,'Şubat 1915','Ordu Sina Çölü’nü geçip kanala saldırdı, geçemedi. Amaç İngiltere’nin Hindistan yolunu kesmekti.','kanal'),
'kut':('Kutülamare','bugünkü Irak',32.51,45.82,'Nisan 1916','Kuşatılan 13 bin kişilik İngiliz-Hint birliği **teslim oldu**. Bir yıl sonra İngilizler Bağdat’ı aldı.','kut'),
'kudus':('Kudüs','Filistin',31.78,35.22,'Aralık 1917','Şehir İngilizlere geçti. General Allenby, saygı göstergesi olarak kapıdan **yaya** girdi.','kudus'),
'medinec':('Medine','Hicaz',24.47,39.61,'1916–1919','Fahrettin Paşa’nın kuşatılan birliği, savaş bittikten sonra bile **iki ay** teslim olmadı.'),
'galicya':('Galiçya','bugünkü Ukrayna ve Polonya',49.55,25.60,'1916–17','Müttefik Avusturya’ya yardım için iki tümen yollandı. Osmanlı askeri Avrupa’nın ortasında savaştı.'),
'mondros':('Mondros','Limni adası',39.87,25.27,'30 Ekim 1918','Ateşkesin imzalandığı liman.','mondros'),
'berlin':('Berlin','Almanya',52.52,13.40,'1878 kongresi',''),
},'navarin plevne sipka belgrad manastir resne luleburgaz edirne filibe kudus suveys tunus','osm-')
FIRAT=dict(irmak='tuna')

# ───────── 1
harita1=D('harita1','Üç kıtada bir devlet',10,
 A('1800’de harita böyleydi',
  M('Koyu sarı yerler **Osmanlı Devleti**. Balkanlar, Anadolu, Suriye, Irak, Hicaz. Kuzeyde büyüyen komşusu **Rusya**, batısında **Avusturya**. Kurs, bu haritanın adım adım nasıl küçüldüğünü anlatıyor.',36,30,5600,bolge='cek bag rusya avus'),
  M('Açık sarı yerler de Osmanlı sayılıyordu ama başka türlü: Mısır, Tunus, Cezayir, Eflak, Boğdan. Kendi beyi, kendi ordusu, kendi hazinesi vardı. Padişaha **bağlılık** gösterir, vergi ya da hediye yollarlardı.',34,24,5600,bolge='cek bag',lej='cek bag',boladi=0),
  T('Neden doğrudan yönetmiyordu? Uzaktı. İstanbul’dan Bağdat’a bir emir **haftalarca** at sırtında giderdi. Uzakta güçlü bir vali varsa merkez çoğu zaman pazarlık ederdi.',yeni=1,**KIR,a=ob('at',150,236,s=1.4),b=yazi(330,110,'İstanbul → Bağdat\nhaftalar',24,G1)),
  T('İçeride de tek bir hukuk yoktu. Müslümanlar kadıya giderdi; Rumlar, Ermeniler, Yahudiler evlenme ve miras işini **kendi din adamına** götürürdü. Bu düzene **millet** düzeni denirdi: millet, “din topluluğu” demekti.',yeni=1,**ODA,a=sarik(80,t='Müslüman'),b=kisi(190,238,c='#33353d',sakal=1,sapka='kalpak',t='Rum'),c=kisi(300,238,c='#5a4a6a',sakal=1,sapka='kalpak',t='Ermeni'),d=kisi(410,238,c='#4a5a6a',sakal=1,sapka='kalpak',t='Yahudi'))),
 gez('On iki şehir, on iki ayrı bağ','Bir şehre dokun: 1800’lerin başında oraya **kim söz geçiriyordu?** Bazılarını kursta yeniden göreceksin.',35,24,5200,'istanbul kahire cezayir tunus trablus bagdat sam mekke selanik saray bukres belgrad',[
  ('Valisi kendi ordusunu kuracak ve otuz yıl sonra **İstanbul’a yürüyecek**.','kahire','Mehmet Ali Paşa’nın ordusu 1833’te Kütahya’ya kadar gelecek.','Nil kıyısında.'),
  ('Yönetimi yitirilirse padişahın **halifelik** iddiası en çok burada zayıflar.','mekke','Hicaz, topraktan çok saygınlık demekti.','Kızıldeniz’in doğusunda.'),
  ('Kuzey Afrika’da ilk kaybedilecek yer: **1830**.','cezayir','Fransa bir borç kavgasını bahane edip çıkarma yaptı.','Haritanın batı ucuna yakın.')],bolge='cek bag',boladi=0,lej=''),
 B('kartlar','1800’de bir köylünün devleti',
  ZZ('Vergi','Devlet vergiyi kendi toplamaz. Köyün vergisini toplama hakkını **peşin para veren** birine satar. Adam verdiğini fazlasıyla çıkarmaya bakar. Buna **iltizam**, alana **mültezim** denir.',i='iltizam',**ODA,a=kisi(120,238,c='#8a6a3a',sapka='sarik',yuz='uzgun'),b=kisi(340,238,c='#7a3a2a',sapka='sarik',biyik=1,t='mültezim'),p=ob('cuval',240,240,c='#c9a24a',t='')),
  ZZ('Asker','Başkentin asıl ordusu **yeniçeri**. Eskiden yetiştirilip kışlada yaşardı; artık çoğu evli, esnaf ve talimsiz. Ama silahı var ve maaş alıyor.',i='yeniçeri',**ODA,a=sarik(150,c='#8a2f2a'),b=ob('kutu',330,170,w=130,h=110,t='dükkân',c='#e9d6ac')),
  ZZ('Ayan','Taşrada düzeni **ayan** denen güçlü aileler sağlar: kendi askeri, kendi hesabı olan yerel ağalar. Devlet onlara muhtaçtır, onlardan çekinir de.',i='yerel güç',**KIR,a=ob('ev',240,236,s=1.6),b=sarik(120,c='#6a4a7a')),
  ZZ('Haber','Gazete yok. Kitap basan birkaç matbaa var. Padişahın emrini köyde **tellal** bağırarak duyurur.',i='gazete yok',**KIR,a=sarik(150,c='#5a6a4a'),b=ob('balon',300,90,t='Duyduk duymadık\ndemeyin!')),b='Dört kart: vergi, asker, güç, haber. Hepsi bu yüzyılda değişecek.'))

# ───────── 2
nizam=D('nizam','İki ordulu devlet',9,
 B('zaman','Yeni ordu fikri',
  M('27 yaşındaki **III. Selim** tahta çıktı. Rusya ve Avusturya’yla yeni bir savaş sürüyordu ve kötü gidiyordu. Kırım altı yıl önce kaybedilmişti. Selim’in kararı: ordu değişmezse sıra başka yerlere gelecek.',44,33,2600,t='1789',bolge='cek rusya',boladi=0,boya='UKRI:#d9d24a',yaz='Kırım@34.2,45.3'),
  F('Selim Avrupa’ya elçi yolladı, adamlarından rapor istedi. Sonra talimli, üniformalı yeni bir ordu kurdu: **Nizam-ı Cedid**, “yeni düzen”. Parası için yeni vergi koydu. Eski ordu olan yeniçerilere dokunmadı.','selim','1793'),
  ZZ('Hoşnutsuzlar','Yeni düzen çok kişiyi korkuttu. Yeniçeriler **işini**, taşradaki ağalar gücünü yitirmekten çekiniyordu. Halk yeni vergilere kızgındı. Din bilginlerinin bir bölümü de Avrupa usulünü doğru bulmuyordu.',a=kt(125,85,'yeniçeri: işim',200,70,'#f6d0c4',z1=20),b=kt(355,85,'ağa: gücüm',200,70,'#e9e2d2',z1=20),c=kt(125,195,'halk: vergi',200,70,'#fff1cc',z1=20),d=kt(355,195,'ulema: usul',200,70,'#dfe6f2',z1=20)),
  ZZ('Mayıs 1807','Boğaz’daki kale askerlerine yeni üniforma giydirilmek istenince **Kabakçı Mustafa** önderliğinde ayaklandılar. Selim yeni orduyu kendi eliyle dağıttı, yetmedi. Tahttan indirildi; yerine kuzeni **IV. Mustafa** geçti.',**ODA,a=sarik(100,c='#8a2f2a'),b=sarik(200,c='#7a3a2a'),c=sarik(300,c='#8a4a2a'),d=ob('balon',240,60,t='Yeni düzeni istemeyiz!')),
  M('Selim’i destekleyenler de vardı. Tuna kıyısındaki Rusçuk’un güçlü ağası **Alemdar Mustafa Paşa**, ordusuyla İstanbul’a yürüdü. Amacı Selim’i yeniden tahta çıkarmaktı.',42.6,27,1000,t='Temmuz 1808',bolge='cek',boladi=0,goster='istanbul',yaz='Rusçuk@25.9,44.15',oklar='26.0,43.7 27.0,42.4 28.5,41.3:#7a1f18:7'),
  ZZ('Sarayın kapısında','IV. Mustafa tahtını korumak için Selim’i ve kendi kardeşi Mahmud’u öldürtmek istedi. Selim öldürüldü. **Mahmud** damdan kaçırılarak kurtuldu. Alemdar içeri girince tahta o çıktı: **II. Mahmud**.',**GECE,a=sarik(150,c='#5a6a4a',t='Alemdar',tc='#ffffff'),b=ob('kutu',340,160,w=130,h=160,t='saray\nkapısı',c='#c9b48a')),
  ZZ('Ekim 1808','Sadrazam, yani başbakan olan Alemdar, ayanları İstanbul’a çağırdı. Bir senet imzalandı: ayanlar padişaha sadık kalacak, padişah da onların yerini tanıyacak. Adı **Sened-i İttifak**, “anlaşma senedi”.',b=ob('belge',240,140,w=170,h=180,t='Sened-i\nİttifak',z1=20,muhur=1)),
  ZZ('Kasım 1808','Alemdar yeni orduyu başka bir adla yeniden kurdu. Yeniçeriler bunu görünce konağını bastı. Alemdar cephaneliği **havaya uçurdu** ve öldü. Genç Mahmud, kendisini tahta çıkaran adamı kaybetti.',**GECE,a=ob('ev',170,236,s=1.5),b=yazi(340,170,'💥',90))),
 B('soru','Yeniçeri neden değişmek istemedi?',
  ZZ('Askerlik onların neyiydi?','Çoğu için bir **gelir kâğıdı**. Yeniçeri defterindeki adını gösteren belge maaş getirirdi; alınıp satılırdı. Deftere yazılı on binlerce ad vardı, savaşa gelen çok daha azdı.',**ODA,a=sarik(150,c='#8a2f2a'),b=ob('belge',320,140,w=120,h=140,t='maaş\nkâğıdı',z1=18)),
  ZZ('Halk neden onlara kızmıyordu?','Yeniçeri aynı zamanda mahalledeki hamal, kahveci, kasaptı. Ekmek pahalanınca saraya karşı **sesi çıkan** da onlardı. Birçok İstanbullu için hem bela hem kalkandılar.',**ODA,a=sarik(120,c='#8a2f2a'),b=kisi(240,238,c='#6a7a4a',sapka='sarik'),c=kisi(350,238,c='#8a6a3a',sapka='sarik')),
  ZZ('Neden hep kazanıyorlardı?','Başkentte silahlı ve örgütlü **tek güçtüler**. Son yüz yılda birkaç padişahı ve pek çok sadrazamı devirmişlerdi. Yeni bir ordu, bu gücün sonu demekti.',**ODA,a=sarik(100,c='#8a2f2a'),b=sarik(190,c='#8a2f2a'),c=sarik(280,c='#8a2f2a'),d=sarik(370,c='#8a2f2a'))),
 kk('Sultan II. Mahmud','Sabır mı, hız mı?',
  dict(z='Kasım 1808',b='23 yaşındasın. Alemdar öldü, eski padişah Mustafa da. Yeniçeriler sarayın çevresinde. Hanedanın **tek erkeği** sensin; seni öldürürlerse taht boş kalır. Yeni orduyu dağıtmanı istiyorlar.',a=dict(**ODA,a=dict(sarik(130,c='#3a5a4a'),t='sen'),b=sarik(300,c='#8a2f2a'),c=sarik(390,c='#8a2f2a')),
   o=[['Dağıtırım, zaman kazanırım','Gerçekte böyle yaptı. Ve **on sekiz yıl** bekledi: önce taşradaki ayanların gücünü kırdı, topçuyu ve din adamlarını kendi yanına çekti.'],['Direnir, orduyu korurum','Selim de korumaya çalışmıştı. Yeni ordu birkaç bin kişiydi, yeniçeri on binlerce.']]),
  dict(z='Haziran 1826',b='On sekiz yıl geçti. Topçular sana bağlı; en üst din görevlisi, şeyhülislam, yeni asker için onay verdi. İlk talimin ertesi günü yeniçeriler kazan kaldırdı: Aksaray’daki **Et Meydanı’nda** toplanıyorlar.',a=dict(**ODA,a=dict(sarik(110,c='#3a5a4a'),t='sen'),b=None,c=None,d=ob('ftop',340,236,s=1.3)),
   o=[['Halkı sancak altına çağır, topçuyu yolla','Halkın büyük bölümü bu kez padişahın yanında durdu. Kışlalar topa tutuldu. Birkaç saat içinde **dört buçuk yüzyıllık** ocak bitti. Resmî adı: Vaka-i Hayriye, “hayırlı olay”.','son','Ocak kaldırıldı'],['Yine geri adım at','Selim’in sonu tam böyle gelmişti: geri adım, ayaklanmayı **durdurmamış**, büyütmüştü.','son','Gerçekte geri adım atmadı']]),
  ex='Aynı amaç, iki yöntem. Selim yenisini eskinin **yanına** koydu ve yıkıldı. Mahmud eskinin dostlarını tek tek aldıktan **sonra** vurdu. Binlerce yeniçeri öldürüldü, binlercesi sürüldü.'),
 A('Padişahın yeni kılığı',
  F('II. Mahmud’un bir portresi. Kavuk ve kaftan yok: **fes**, pantolon, pelerin. 1829’da memurlara fes zorunlu oldu. Bir kuşak sonra fes “eski ve bize ait” sayılacak; yüz yıl sonra bu kez o yasaklanacak.','mahmud'),
  F('1831: ilk Türkçe resmî gazete, **Takvim-i Vekayi**. Aynı yıl ilk genel **nüfus sayımı**: yalnız erkekler sayıldı, çünkü amaç asker ve vergi bilmekti.','matbaa'),
  T('Yeni okullar da onun dönemindendir: ordu için **Tıbbiye** (1827) ve **Harbiye** (1834). Mahallelere **muhtar** atandı. Yüz yılın sonunda sarayı devirecek subaylar o okullardan çıkacak.',yeni=1,**ODA,a=fes(120,c='#3a4a6a',t='hekim'),b=fes(240,c='#3a3a42',t='subay'),c=fes(360,c='#6a5a3a',t='muhtar'))),tag='Yap')

# ───────── 3
yunan=D('yunan','Üç donanma, bir öğleden sonra',9,
 A('Bir isyan nasıl Avrupa meselesi oldu?',
  KP('1821 · padişah II. Mahmud','yeniçeriler\nhâlâ duruyor','Mora’da\nisyan','Beş yıl geri gidelim. Yıl 1821: yeniçeri ocağı daha **kaldırılmamış**, Mahmud uygun anı bekliyor. Tam o sırada elindeki eski ordunun işe yarayıp yaramadığını gösterecek bir olay çıktı.'),
  T('Rum tüccarlar Avrupa’yla ticarette zenginleşmiş, çocuklarını orada okutmuştu. Fransız Devrimi’nden yayılan düşünceyi getirdiler: aynı dili konuşan halkın **kendi devleti** olmalı. Buna milliyetçilik denir.',yeni=1,**ODA,a=kisi(130,238,c='#33353d',ceket=1,t='tüccar'),b=kisi(230,238,c='#4a5a7a',ceket=1,s=.95,t='öğrenci'),c=ob('gazete',370,150,s=1.4)),
  M('1821’de **Mora’da**, bugünkü Yunanistan’ın güneyinde, Rumlar ayaklandı. İki taraftan da binlerce sivil öldürüldü. Yeniçeriler isyanı üç yıl boyunca bastıramadı.',38.6,23.6,900,bolge='cek',boladi=0,yeni=1,il='GRC',ilk='#4f86b0',yaz='Mora@22.2,37.5|Ege@25.2,38.6'),
  M('Mahmud bunun üzerine Mısır valisi **Mehmet Ali Paşa’dan** yardım istedi. Onun Fransız usulü eğitilmiş ordusu 1825’te oğlu **İbrahim Paşa** ile Mora’ya çıktı ve kazanmaya başladı. Vali karşılığında toprak bekliyordu.',34.5,26.5,1900,yeni=1,bolge='cek bag',boladi=0,goster='kahire navarin',oklar='30.3,31.3 26.5,33.4 22.2,36.2:#7a1f18:7'),
  T('İsyan sönerken **Avrupa** karıştı. Halk eski Yunan’a hayrandı; gönüllüler gitti, şair Byron orada öldü. Hükümetler ise birbirini kolluyordu: Rusya araya tek başına girip bölgeye **yerleşmesin**.',yeni=1,**ODA,a=kisi(140,238,c='#3a3a42',ceket=1,t='Byron'),b=ob('gazete',330,150,s=1.6))),
 B('oku','Navarin, 20 Ekim 1827',
  F('İngiltere, Fransa ve Rusya “iki taraf da dursun” dedi. Mahmud “bu benim iç işim” diye reddetti. Üç devlet donanmalarını yolladı. Osmanlı–Mısır donanması Navarin koyunda demirliydi. Müttefikler koya **savaş ilan etmeden** girdi. Kimin ilk ateşi açtığı bugün de tartışılır. Dört saat sonra altmışa yakın Osmanlı ve Mısır gemisi yanmış ya da batmıştı; müttefikler gemi kaybetmedi.','navarin','Dört saat'),
  M('Donanmasız kalan padişah savaş ilan edince Rus ordusu Tuna’yı geçti ve **Edirne’ye** kadar geldi. 1829’da burada barış yapıldı. Bir yıl sonra **Yunanistan** bağımsızdı: Osmanlı’dan kopup devlet kuran ilk halk.',41.5,26.5,1900,'Edirne Barışı, 1829',bolge='cek bag rusya',boladi=0,boya='GRC:#4f86b0 GRNA:#4f86b0',goster='edirne navarin',oklar='28.6,45.8 27.0,43.8 26.6,42.0:#4a5a34:7'),
  M('Donanmasızlığın ikinci faturası hemen geldi. Aynı yıl, 1830’da, **Fransa** bir borç kavgasını gerekçe gösterip Cezayir’e çıktı. İstanbul yalnız protesto edebildi; yollayacak donanması yoktu. Fransa orada 132 yıl kalacak.',37,8,2300,'Aynı yıl, başka kıyı',bolge='cek bag',boladi=0,boya='DZA:#7fa9c4',goster='cezayir tunus')),
 tani('Navarin’den kalan soru',
  q3('Mahmud isyanı bastırmak için **kendi valisinden** ordu istedi. Bu tercih, birkaç yıl sonra neden başına iş açacak?',dict(**ODA,a=dict(sarik(130,c='#3a5a4a'),t='padişah'),b=dict(sarik(350,c='#6a4a2a'),t='vali')),['Valinin ordusu merkezden güçlü olduğunu gördü','Vali parasını peşin almıştı','Vali Avrupa’yla akrabaydı'],'Mehmet Ali Mora’yı ve gemilerini kaybetti, karşılığında **Suriye’yi** istedi. Alamayınca gelip kendisi aldı.',['','Tersine, karşılığını alamadı.','Böyle bir bağı yoktu.']),
  q3('Yunanistan küçücük bir devletti: bugünkünün yarısı bile değil. Yine de Balkanlar için **neden büyük** bir haberdi?',dict(m=dict(k='ghharita',x=240,y=145,en=40,boy=23,km=1500,bolge='cek',boladi=0,boya='GRC:#4f86b0 GRNA:#4f86b0',yaz='Yunanistan 1830@21.6,37.0')),['Ayrılmanın mümkün olduğunu gösterdi','Osmanlı’nın en zengin eyaletiydi','Bütün Balkan Rumlarını içine aldı'],'Sırplar, Romenler, Bulgarlar bunu izledi. Rumların çoğu ise hâlâ sınırın **dışındaydı**; Yunanistan yüz yıl onları da katmaya çalışacak.',['','Hayır, yoksul ve dağlık bir yerdi.','Rumların çoğu dışarıda kaldı.'])),tag='Öğren')

# ───────── 4
misir=D('misir','Valinin ordusu Kütahya’da',10,
 B('zaman','Kahire’den Kütahya’ya',
  F('**Mehmet Ali Paşa** kimdi? Kavala’lı bir subay. Napolyon’un ordusunu çıkarmaya giden birliklerle Mısır’a geldi, doğan boşlukta güçlendi ve 1805’te vali oldu. Pamuk ektirdi, fabrika kurdu, Fransız subaylara ordu eğittirdi.','mehmetali','1801–1830'),
  ZZ('1831: ödenmeyen borç','Mora’da askerini ve gemilerini padişah için harcamıştı. Karşılığında **Suriye’yi** istedi. Mahmud yalnız Girit’i verdi. Vali kendi ordusunun İstanbul’unkinden güçlü olduğunu görmüştü; istediğini almaya karar verdi.',a=kt(125,130,'istediği\nSuriye',180,100,'#f6d0c4',z1=23),b=kt(355,130,'verilen\nGirit',180,100,'#e9e2d2',z1=23)),
  M('Oğlu **İbrahim Paşa** Suriye’ye girdi. Akka altı ay kuşatmadan sonra düştü, ardından Şam ve Halep.',33.5,34.5,1500,t='1831–32',bolge='cek',boladi=0,boya='EGY:#b0563a ISR:#b0563a PSX:#b0563a LBN:#b0563a SYR:#d98a6a JOR:#d98a6a',goster='kahire akka sam',oklar='31.4,30.4 33.4,31.2 35.0,32.6 36.3,33.8:#7a1f18:7'),
  M('Aralık 1832, **Konya**. Mısır ordusu padişahın sadrazamını tutsak aldı. İstanbul yolu açıktı. Şubatta öncüleri **Kütahya’daydı**.',37,33,1700,t='Aralık 1832',bolge='cek',boladi=0,boya='EGY:#b0563a ISR:#b0563a PSX:#b0563a LBN:#b0563a SYR:#b0563a JOR:#b0563a',goster='konya kutahya istanbul',oklar='36.6,36.4 34.6,37.2 32.7,37.8:#7a1f18:7|32.2,38.0 31,38.8 30.2,39.3:#7a1f18:7'),
  M('II. Mahmud İngiltere ve Fransa’dan yardım istedi, alamadı. “Denize düşen yılana sarılır” diyerek yüz yıllık düşmanını çağırdı: Rus donanması **Boğaz’a** demirledi. İbrahim Paşa durdu.',42.5,32,2100,t='Şubat 1833',bolge='cek rusya',boladi=0,goster='istanbul kutahya',oklar='33.4,44.5 31.6,42.9 29.4,41.4:#4a5a34:8'),
  ZZ('Temmuz 1833','Rusya yardımının karşılığını aldı: **Hünkâr İskelesi** Antlaşması. Gizli maddeye göre savaş çıkarsa Osmanlı, Çanakkale Boğazı’nı başka devletlerin savaş gemilerine kapatacaktı. İngiltere öğrenince telaşa kapıldı.',b=ob('belge',240,140,w=180,h=180,t='gizli\nmadde',z1=20,muhur=1)),
  M('Mahmud Suriye’yi geri almak istedi. Ordusu **Nizip’te** yine yenildi; haber gelmeden öldü. Bu kez Avrupa araya girdi: Mehmet Ali Suriye’den çekildi, **Mısır** babadan oğula onun ailesinde kaldı.',34.5,34.5,1900,t='1839–1841',bolge='cek',boladi=0,boya='EGY:#b0563a',goster='nizip kahire istanbul')),
 A('Desteğin faturası: Baltalimanı',
  T('Bir yıl geri: 1838. Vali Suriye’dedir, Mahmud **İngiltere’nin** desteğini arar. İngiltere karşılığını ticarette ister. Baltalimanı’nda imzalanan antlaşma, sınırdaki vergiyi, yani gümrüğü sabitler.',a=kt(125,130,'Mahmud’un istediği\nsiyasi destek',200,100,'#dfe6f2',z1=18),b=kt(355,130,'İngiltere’nin istediği\nserbest ticaret',200,100,'#fff1cc',z1=18)),
  T('Yeni kural: yabancının getirdiği maldan **yüzde 5**, dışarı satılan maldan **yüzde 12** vergi. Osmanlı bu oranları artık tek başına değiştiremeyecekti.',yeni=1,a=kt(125,130,'İthal mal\n%5',180,100,'#d9f0dd',z1=24),b=kt(355,130,'İhraç mal\n%12',180,100,'#f6d0c4',z1=24)),
  T('Devletin kendine ayırdığı satış tekelleri de kaldırıldı. Yerli tüccar ise malını bir şehirden ötekine götürürken **iç gümrük** ödemeyi sürdürdü. İngiliz fabrikası ucuz pamuklu dokuyordu; el tezgâhının işi zordu.',yeni=1,**ODA,a=ob('tezgah',150,230,s=0.9),b=fes(350,c='#6a5a3a',yuz='uzgun'))),
 tani('İki top kumaş',
  q3('Bursalı Hasan ile Manchesterlı John, 100 kuruşluk aynı kumaşı Halep’te satacak. John gümrükte %5 verir, başka vergi ödemez. Hasan malını iç gümrüklerden geçirirken **%8** öder. Kim daha ucuza satabilir?',dict(a=kt(125,130,'John\n100 + 5',180,100,'#dfe6f2',z1=24),b=kt(355,130,'Hasan\n100 + 8',180,100,'#fff1cc',z1=24)),['John, yabancı olduğu hâlde','Hasan, yerli olduğu için','İkisi de aynı fiyata'],'Yerli mal, kendi ülkesinde yabancıdan **pahalıya** geliyordu. İç gümrük ancak 1874’te kalktı.',['','Yerli olması vergisini azaltmıyordu; artırıyordu.','105 ile 108 aynı değil.']),
  q3('Bu antlaşma bir **işgal** değildi. Yine de tarihçiler onu bir dönüm noktası sayar. Neden?',dict(b=ob('belge',240,140,w=170,h=170,t='1838',z1=26,muhur=1)),['Devlet gümrüğünü artık tek başına belirleyemiyordu','İngiliz askeri Bursa’ya yerleşti','Osmanlı dışarıya mal satamaz oldu'],'Vergisini kendi koyamayan devlet, ne sanayisini koruyabilir ne hazinesini rahatça doldurabilir. Etkisi ne kadar büyüktü, hâlâ **tartışılıyor**: el dokuması tümüyle yok olmadı, bazı yerlerde büyüdü.',['','Asker gelmedi.','Tahıl, pamuk, kuru üzüm satışı arttı.'])),tag='Öğren')

# ───────── 5
tanzimat=D('tanzimat','Can, mal, namus',11,
 A('Bahçede okunan söz',
  KP('1839 · yeni padişah Abdülmecid','ordu yenildi,\nII. Mahmud öldü','kanunla\ngüven kazan','1839 yazında her şey üst üste geldi: ordu Nizip’te yenildi, Mahmud öldü, donanma Mısır’a kaçtı. Tahta 16 yaşındaki oğlu **Abdülmecid** çıktı. Devletin hem içeride hem Avrupa’da **güvene** ihtiyacı vardı.'),
  F('Dışişleri Bakanı **Mustafa Reşid Paşa’nın** planı: devlet kendini kanunla bağlasın. 3 Kasım 1839’da **Gülhane** bahçesinde padişah adına bir ferman, yani padişah buyruğu okudu. Elçiler, din adamları, esnaf dinledi.','resit'),
  T('Herkesin **canı, malı ve namusu** güvendedir. Kimse mahkemesiz öldürülemez, malına el konamaz. Vergi gücüne göre, askerlik belli süreyle olacak. Padişah da bu kurallara uymaya **yemin etti**.',yeni=1,a=kt(90,130,'can',120,80,'#fff1cc',z1=26),b=kt(240,130,'mal',120,80,'#fff1cc',z1=26),c=kt(390,130,'namus',120,80,'#fff1cc',z1=26)),
  T('O güne kadar padişah bir paşayı tek emirle öldürtüp malını alabilirdi. Buna **müsadere** denirdi. Fermanla başlayan otuz yedi yıllık döneme **Tanzimat** denir: “düzenlemeler”.',yeni=1,**ODA,a=fes(150,c='#3a4a6a'),b=ob('belge',330,140,w=140,h=170,t='Hatt-ı\nŞerif',z1=20,muhur=1))),
 B('kartlar','Söz neye dönüştü?',
  ZZ('Mahkeme','Müslümanla Hristiyanın birlikte yargılandığı **karma mahkemeler** kuruldu. Yazılı ceza ve ticaret kanunları çıktı. Kadı mahkemeleri de sürdü; iki düzen yan yana yaşadı.',i='yeni kanunlar',**ODA,a=ob('terazi',240,230,s=1.3)),
  ZZ('Vergi','Mültezim kaldırıldı, yerine maaşlı memur yollandı. Memur köyü tanımıyordu, gelir düştü. **İki yıl** sonra iltizam geri geldi. Her reform tutmadı.',i='geri dönen reform',**KIR,a=fes(150,c='#3a4a6a',t='memur'),b=kisi(340,238,c='#8a6a3a',sapka='sarik',t='köylü')),
  ZZ('Askerlik','Kur’a çekildi: adı çıkan genç **beş yıl** asker. Eskiden ömür boyu sürebilirdi. Gayrimüslimler önce alınmadı, yerine bir vergi ödedi: **bedel**.',i='kur’a',**ODA,a=fes(120,c='#3a4a6a'),b=ob('cuval',240,236,s=1.4,t='kur’a'),c=kisi(360,238,c='#8a6a3a',sapka='fes')),
  ZZ('Okul','Kızlar için ortaokul (1859), öğretmen okulu (1870), Fransızca eğitim veren **Galatasaray** Lisesi (1868). 1869’da kâğıt üstünde ilkokul herkese zorunlu oldu; köylerin çoğuna okul yetişmedi.',i='1868–1870',**ODA,a=kisi(150,238,boy='cocuk',cins='k',c='#a8433a'),b=kisi(240,238,boy='cocuk',c='#3a4a6a',sapka='fes'),c=kt(370,150,'ders',120,80,'#2f4a3a',tc='#ffffff')),
  ZZ('1856: eşitlik','Kırım Savaşı’nın sonunda ikinci ferman, **Islahat**. Din farkı gözetilmeden herkes memur, öğrenci, asker olabilecek. Avrupalı müttefikler istemişti; içeride “gâvura gâvur denmeyecek” diye alay eden de, umutlanan da oldu.',i='Islahat Fermanı',**ODA,a=fes(100,c='#3a4a6a'),b=kisi(200,238,c='#33353d',sapka='fes'),c=kisi(300,238,c='#5a4a6a',sapka='fes'),d=kisi(400,238,c='#4a5a6a',sapka='fes'))),
 soh('Bir kasaba kahvesi, 1841','Halil Ağa','eski mültezim, kahvenin baş köşesinde',
  (['Sen İstanbul’dan gelen yeni memursun demek. Söyle bakalım, bu **Tanzimat** bana ne getiriyor?'],['Vergiyi artık devlet toplayacak','Yani ben toplamayacağım! Ben bu hakka peşin para verdim, evlat.','Eski düzenden kazananlar değişikliğe ilk karşı çıkanlardı.'],['Canın ve malın güvende olacak','Benim malıma zaten kimse dokunamaz. **Köylüye** söyle sen onu.','Ferman en çok, kendini koruyamayanlara söz veriyordu.']),
  (['Peki şu köşedeki kilise zangocu Yorgi ile ben **aynı** mahkemeye mi çıkacağım?'],['Evet, ticaret davasında yan yana','Dedem görseydi… Neyse. Yorgi dürüst adamdır, sözüne inanılır.','Günlük hayatta insanlar zaten yan yanaydı; yeni olan, kanunun bunu tanımasıydı.'],['Bazı davalarda, evet','Bazı… Demek bazılarında hâlâ kadıya. İki kapı, iki kanun. İşi bilen kendine uygun kapıyı seçer.','Haklıydı: karma mahkeme ile kadı mahkemesi yıllarca yan yana çalıştı.']),
  (['Son sorum. Memur maaşla çalışacakmış. Maaş **geç kalırsa** ne yiyeceksin?'],['Devlet öder','Devletin parası varsa.','Memur maaşları gerçekten aylarca gecikti. Rüşvetin bir nedeni buydu.'],['Onu ben de düşünüyorum','İşte şimdi anlaştık. Kahven benden.','Reformun en zayıf yeri niyeti değil, **parasıydı**. İki ders sonra göreceksin.'])),
 tani('Tanzimat’ı tartmak',
  q3('Vergi reformu iki yılda geri alındı. **Neden** başarısız oldu?',dict(**KIR,a=fes(150,c='#3a4a6a',t='memur',yuz='uzgun'),b=ob('cuval',330,236,s=1.3,t='az')),['Tanımayan memur, eskisi kadar toplayamadı','Köylüler vergi vermeyi yasakladı','Padişah fermanı geri aldı'],'Mültezim köyü, tarlayı, kaçağı biliyordu. **Bilgi** de bir güçtür; kanunla el değiştirmez.',['','Böyle bir yasak olamazdı.','Ferman yürürlükte kaldı.']),
  q3('Bir Osmanlı aydını 1860’larda yazıyor: “Kanun önünde eşitiz, ama kanunu **tek kişi** değiştirebiliyor.” Ne istiyor?',dict(b=ob('gazete',240,150,s=1.8)),['Padişahı da bağlayan bir anayasa','Eski yeniçeri düzeninin dönmesini','Ülkenin bölünmesini'],'Bunlara **Genç Osmanlılar** dendi. Namık Kemal onlardan biriydi. İstedikleri 1876’da, bir süreliğine olacak.',['','Eskiyi değil, daha fazlasını istiyorlardı.','Tersine, birlikte kalmanın yolunu arıyorlardı.'])),tag='Öğren')

# ───────── 6
kirim=D('kirim','Kırım: yan yana savaşan eski düşmanlar',10,
 A('Neden Kırım’da savaşıldı?',
  KP('1853 · padişah Abdülmecid','Tanzimat’ın\n14. yılı','Rusya güneye\ninmek istiyor','Yeni kanunlar on dört yıldır yerleşmeye çalışıyordu. Kuzeydeki komşu ise beklemedi. Rusya’nın hedefi eskiydi: Karadeniz’den **Boğazlar yoluyla** Akdeniz’e inmek.'),
  M('Çar, Osmanlı’dan “kollarımızda **hasta bir adam** var” diye söz ediyordu. 1774’ten kalan iddiayı öne sürdü: Ortodoksların koruyucusu benim. Reddedilince ordusu **Tuna boylarına** girdi.',45,29,2000,yeni=1,bolge='cek bag rusya avus',boladi=0,oklar='28.8,48.2 27.6,46.4 26.8,45.0:#4a5a34:8',goster='silistre',irmak='tuna',yaz='Eflak ve Boğdan@25.4,46.4'),
  M('Kasım 1853. Rus donanması **Sinop** limanındaki Osmanlı filosunu yaktı. İngiltere ve Fransa için bu, Rusya’nın Boğazlar’a inmesi demekti. İki eski rakip, Osmanlı’nın **yanında** savaşa girdi.',43,33,1700,bolge='cek rusya',boladi=0,goster='sinop istanbul varna sivastopol',oklar='33.6,44.3 34.4,43.4 35.0,42.3:#4a5a34:7'),
  M('Müttefikler Rus donanmasının yuvasına, **Sivastopol’a** çıktı. Kısa sürecek sanılan kuşatma 349 gün sürdü. Siperler, soğuk, kolera. Ölenlerin çoğu kurşunla değil **hastalıkla** öldü.',44.6,33,1100,bolge='cek rusya',boladi=0,goster='sivastopol varna',oklar='28.3,43.4 30.6,44.3 33.1,44.9:#2f5a8a:7')),
 B('kartlar','Bu savaşın ilkleri',
  F('Yaralılar Üsküdar’daki **Selimiye Kışlası’na** taşındı. Lağım tıkalı, çarşaf yok, her on yaralıdan dördü ölüyordu. Bina bugün de Haydarpaşa’nın yanında duruyor.','selimiye','Kışladan hastane','Üsküdar'),
  F('İngiliz hemşire **Florence Nightingale** 38 kadınla geldi. Temizlik, mutfak, kayıt. Asıl silahı **sayılardı**: neyin öldürdüğünü grafiklerle gösterdi. Ölüm oranı aylar içinde keskin biçimde düştü.','nightingale','Lambalı kadın','1854'),
  ZZ('İlk telgraf','Karadeniz’in altından Varna ile Kırım arasına **kablo** döşendi; İstanbul 1855’te Avrupa’ya bağlandı. Haftalar süren haber saatlere indi. Osmanlı bu aletin değerini çabuk anladı: yirmi yılda her vilayete ulaşan bir ağ kurdu.',i='1855',**ODA,t=ob('kztelgraf',240,200,s=1.2)),
  ZZ('İlk savaş muhabiri','Bir gazeteci cepheden hataları olduğu gibi yazdı; Londra’da hükümet düştü. Fotoğrafçı da ilk kez savaş alanına gitti. **Evdekiler** artık savaşı görüyordu.',i='gazete ve fotoğraf',**ODA,g=ob('gazete',240,150,s=2)),
  F('Savaşın parası yetmedi. Osmanlı Devleti 1854’te tarihinde ilk kez **dışarıdan borç** aldı. Aynı yıllarda Boğaz’da yeni bir saray bitti: Dolmabahçe. Borç yirmi yılda katlanacak; sıradaki ders bu.','dolmabahce','İlk dış borç','1854')),
 A('Paris’te bir sandalye',
  T('1856 Paris Barışı’nda Osmanlı “**Avrupa devletler ailesinin** üyesi” sayıldı. Karadeniz’de iki taraf da savaş gemisi bulunduramayacaktı: kazanan taraftaydı, ama kendi denizinde donanmasız kaldı.',**ODA,a=fes(100,c='#3a4a6a',t='Osmanlı'),b=kisi(190,238,c='#a8433a',ceket=1,t='İngiltere'),c=kisi(280,238,c='#2f4a7a',ceket=1,t='Fransa'),d=kisi(390,238,c='#5a6a4a',ceket=1,t='Rusya')),
  M('Savaştan sonra **Kırım Tatarları**, 1864’te de **Çerkesler** Rus yönetiminden kaçıp Osmanlı topraklarına göçtü. Yüz binlerce insan; pek çoğu yolda öldü. Bugün birçok köyün hikâyesi buradan başlar.',43,36,2100,yeni=1,bolge='cek rusya',boladi=0,oklar='34.2,45 31.6,43.6 29.6,41.8:#6a4a2a:6|39.4,43.8 38.0,42.3 37.0,41.3:#6a4a2a:6',yaz='Tatarlar@33.6,46.1|Çerkesler@41.2,44.7')),
 tani('Kırım’dan sonra',
  q3('Osmanlı savaşı **kazanan** taraftaydı. Sonraki yirmi yılda onu en çok ne zorlayacak?',dict(a=ob('cubuk',120,220,h=20,w=70,c='#8a9ab0',t='1854'),b=ob('cubuk',240,220,h=80,w=70,c='#b0563a',t='1865'),c=ob('cubuk',360,220,h=165,w=70,c='#c8372d',t='1875')),['Savaşla birlikte başlayan dış borç','Rus donanmasının geri dönmesi','Fransa’nın Kırım’ı alması'],'Bir kez borç kapısı açılınca kapatmak zordu. Çubuklar borcun büyüyüşünü gösteriyor.',['','Rus donanması 1871’e kadar yasaktı.','Kırım Rusya’da kaldı.']),
  q3('Nightingale’in yönteminden hangisi **bugün** bir iş yerinde aynen işe yarar?',dict(**ODA,k=kisi(240,238,cins='k',c='#33353d')),['Önce say, sonra neyi düzelteceğini seç','Herkesi daha çok çalıştır','Yaralıları hemen eve yolla'],'O, “askerler yaradan ölüyor” sanılırken asıl katilin **pislik** olduğunu sayıyla gösterdi.',['','Çalışmak sorunu bulmaz.','Yolda ölürlerdi.'])),tag='Öğren')

# ───────── 7
borc=D('borc','Yüz yazıp kırk almak',11,
 A('Tahvil nedir?',
  KP('1854–1875 · Abdülmecid, sonra Abdülaziz','Kırım Savaşı\nborçla kazanıldı','yirmi yılda\non beş borç','1854’te savaş için açılan borç kapısı kapanmadı. Tanzimat’ın okulu, ordusu, sarayı da para istiyordu ve vergi yetmiyordu. Ne olduğunu anlamak için önce bir devletin **nasıl borç aldığına** bakalım.'),
  T('Devlet borç alırken bir kâğıt satar: “Bana bugün para ver, sana her yıl **faiz** öderim, sonunda da kâğıtta yazanı geri veririm.” Bu kâğıda **tahvil** denir. Üstünde 100 lira yazsın, yılda 6 lira faiz versin.',yeni=1,a=kt(240,130,'TAHVİL\n100 lira · yılda 6',270,120,'#fffdf6',z1=24)),
  T('Alıcı devlete güvenmiyorsa 100 yazan kâğıda 100 vermez. “**60** verirsem alırım” der. Devletin eline 60 geçer, ama her yıl yine 6 öder ve sonunda **100** borçludur.',yeni=1,a=kt(120,120,'kâğıtta\n100',150,90,'#fffdf6',z1=24),b=kt(350,120,'kasaya giren\n60',180,90,'#f6d0c4',z1=24),o=ok(200,120,255,120,c=K)),
  T('Gerçek faizi bulmak kolay: yılda ödenen bölü **eline geçen**. 6 bölü 60 = 0,10, yani **yüzde 10**. Kâğıtta “yüzde 6” yazmasına aldanma.',yeni=1,a=yazi(240,130,'6 ÷ 60 = %10',44,K),b=yazi(240,190,'kâğıtta yazan: %6',20,G1))),
 tani('Hangi borç daha ucuz?',
  q3('İki banka teklif veriyor. **A:** 100 yazan kâğıda 80 veriyor, yılda 6 alacak. **B:** 100 yazan kâğıda 50 veriyor, yılda 4 alacak. Gerçek faizi düşük olan hangisi?',dict(a=kt(125,130,'A\n6 ÷ 80',180,100,'#dfe6f2',z1=26),b=kt(355,130,'B\n4 ÷ 50',180,100,'#fff1cc',z1=26)),['A: yüzde 7,5','B: yüzde 8’den az','İkisi de aynı'],'6 ÷ 80 = 0,075. 4 ÷ 50 = 0,08. B’nin “yüzde 4”ü **daha pahalı**; üstelik 50 alıp 100 geri ödeyeceksin.',['','4 ÷ 50 tam yüzde 8 eder, A’dan yüksek.','Böl ve bak: 0,075 ile 0,08.']),
  q3('1874’te Osmanlı 100 yazan tahvillerini yaklaşık **43,5’e** satabildi; yılda 5 ödüyordu. Bu fiyat neyi söylüyor?',dict(a=yazi(240,120,'5 ÷ 43,5',46,K),b=yazi(240,180,'≈ %11,5',34,G1)),['Alıcılar paranın geri gelmeyeceğinden korkuyor','Osmanlı ucuza borçlanıyor','Kâğıdın üstünde yanlış yazıyor'],'Güven azaldıkça fiyat düşer, borç **pahalanır**, ödemek zorlaşır, güven daha da azalır. Bu bir sarmaldır.',['','Tersine, yüzde 11’den pahalıya.','Yanlışlık yok; bilerek öyle satılıyordu.'])),
 dict(t='oshazine',h='Hazine senin elinde, 1854–1875',b='Maliye bakanısın. Beş dönüm noktasında bir karar ver. Yılda ödediğin faiz, devlet gelirinin **üçte birini** geçerse hazine batar.',gelir=12,artis=1.5,esik=0.33,tur=[
  dict(yil='1854',b='Kırım Savaşı. Orduya hemen para gerek.',sec=[['Londra’dan borç: 100’lük kâğıt 80’e',0.6,0,'İlk borç makul koşullarla geldi, çünkü savaşta müttefiktiniz.'],['Galata bankerlerinden kısa vadeli borç',1.3,0,'Çabuk geldi ama faizi iki katı.'],['Karşılığı olmayan kâğıt para bas',0.2,-1.5,'Fiyatlar fırladı. Memurun maaşı kâğıt oldu, vergi de kâğıtla geldi.']]),
  dict(yil='1860',b='Memur maaşları altı aydır ödenmedi. Eski borcun taksiti de geldi.',sec=[['Yeni borç al, ikisini de öde',1.4,0,'Alacaklı bankerin kendisi de sonra battı.'],['Sarayın ve ordunun giderini kıs',0,0,'Herkes kızdı, ama hazine nefes aldı. Gerçekte de arada bir denendi, uzun sürmedi.']]),
  dict(yil='1865',b='Eski borçların taksiti yeni borcun yarısını yutuyor.',sec=[['Eskiyi ödemek için daha büyük borç',1.8,0,'Borcu borçla kapatmak: kâğıtta rahatlama, gerçekte büyüyen yük.'],['Ağnam ve tütün vergisini artır',0,0.8,'Gelir arttı, köylerde homurtu da. On yıl sonra bir vergi isyanı Balkanları tutuşturacak.']]),
  dict(yil='1869',b='Süveyş Kanalı açıldı, dünya hızlanıyor. Paris para vermeye hazır. **Neye** harcarsın?',sec=[['Zırhlı donanma ve yeni saraylar',2.4,0,'Dünyanın üçüncü büyük donanması oldu. Gemileri yürütecek makinist azdı.'],['Demiryolu ve liman',2.4,2.6,'Hat açılan yerde tahıl pazara indi, vergi arttı. Borç **kendini ödeyen** bir işe gitti.'],['İkisi birden',4.8,2.6,'Gerçekte yapılan buna yakındı.']]),
  dict(yil='1874',b='Dünya borsaları çöktü, Anadolu’da kuraklık ve kıtlık var. Tahvilin artık 43,5’e satılıyor.',sec=[['Yine sat, taksitleri ödemeyi sürdür',3.2,0,'40 milyonluk kâğıt satıldı, kasaya 17 milyon girdi.'],['Alacaklılarla otur, taksitleri küçült',0.4,0,'Onur kırıcıydı ama pazarlık batmadan önce yapıldı.']])],
  ex='Gerçekte hepsi “en kolay” yoldan geçti: 1875’te gelirin **yarısından fazlası** borca gidiyordu. Ekim 1875’te hükümet faizin yarısını ödemeyeceğini duyurdu. Bir yıl sonra ödeme tümüyle durdu.'),
 A('Alacaklıların maliyesi',
  F('Cağaloğlu’ndaki bu bina bugün **İstanbul Lisesi**. 1897’de bir devlet dairesi gibi yapıldı, ama devletin değildi: **Düyun-ı Umumiye**, “genel borçlar” idaresi. 1881’de alacaklılar kurdu.','duyun'),
  T('Tuz, tütün, pul, ipek, balık vergilerini **doğrudan** o toplardı; beş binden fazla memuru vardı. Tütünü ayrı bir şirket, **Reji**, denetledi; kaçakçılarla kolcular yıllarca çatıştı.',yeni=1,a=kt(90,90,'tuz',110,60,'#fff1cc'),b=kt(240,90,'tütün',110,60,'#fff1cc'),c=kt(390,90,'ipek',110,60,'#fff1cc'),d=kt(165,190,'pul',110,60,'#fff1cc'),e=kt(315,190,'balık',110,60,'#fff1cc')),
  T('Borç devletten uzun yaşadı. Lozan’da eski topraklardaki ülkeler arasında **bölüşüldü**; Türkiye payını ödedi. Son taksit 1954’te verildi: ilk borçtan tam **yüz yıl** sonra.',yeni=1,a=yazi(130,140,'1854',40,G1),b=yazi(350,140,'1954',40,K),o=ok(190,130,290,130,c=G1))),tag='Yap')
