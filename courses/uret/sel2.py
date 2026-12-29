"""Selçuklular ve Anadolu, ikinci yarı: limanlar, Keykubad, kervan, şehir, sanat, Babaîler, Kösedağ, beylikler."""
from sel1 import *

# ───────── 10
bolusme=D('bolusme','On bir oğul ve bir Alman imparatoru',7,
 A('Ülkeyi paylaştırmak',
  T('II. Kılıç Arslan yaşlanınca ülkeyi sağlığında **on bir** erkek akrabasına, çoğu oğlu, böldü. Her birine bir şehir. Amaç kavgayı önlemekti; tersi oldu.',**SAR,a=su(90,c='#3f5f8a',sakal=1,t='baba'),b=su(210,s=.8,c='#7a5a3a'),c=su(280,s=.8,c='#5a7a4a'),d=su(350,s=.8,c='#7a4a6a'),e=su(420,s=.8,c='#4a6a7a')),
  M('Oğulların her biri kendi şehrinde küçük bir sultan gibi davrandı. Baba şehirden şehre gitti, kendisini **yanına alacak** birini aradı.',39.2,34.5,1200,bolge='sel77',lej='sel77',goster='konya kay siv mal')),
 B('zaman','1190: Barbarossa',
  M('**III. Haçlı Seferi**. Alman imparatoru Friedrich Barbarossa kara yolunu seçti. Baba sultan geçiş izni verdi; oğlu Kutbeddin, Türkmenlerle birlikte saldırdı.',38.5,31,1000,t='Bahar',goster='konya ist',oklar='28.8,38.3 30,38.2 32.2,37.9:#a8324a:6'),
  ZZ('18 Mayıs','Aç Alman ordusu Konya’ya girdi. Şehir yağmalandı, sur içi kale dayandı. Birkaç gün sonra anlaşma oldu; ordu güneye **geçti**.',i='Konya',**SAR,a=ob('fkule',150,238),b=dict(kisi(330,238,c='#a8324a',sakal=1,t='Barbarossa'))),
  M('Barbarossa Silifke’de **Göksu** ırmağında boğuldu. Ordusu dağıldı. Kudüs yolunda Selçuklu’yu yenen, bir ırmağa yenildi.',36.8,33.6,500,t='10 Haziran',i='Göksu',yaz='Göksu@33.9,36.5',goster='konya krm')),
 A('Toparlanma',
  T('Baba 1192’de öldü, oğullar on iki yıl çekişti. Sonunda **I. Gıyaseddin Keyhüsrev** iki kez tahta çıktı. Arada İstanbul’da sürgün yaşamış, Rumca öğrenmiş, bir Bizans soylusunun kızıyla evlenmişti.',**SAR,a=su(170,t='Keyhüsrev'),b=dict(kisi(320,238,kad=1,c='#6a3f8a'))),
  M('1204’te **IV. Haçlı Seferi** Kudüs’e değil İstanbul’a yürüdü, şehri yağmaladı ve elli yedi yıl tuttu. Bizans soyluları İznik’te ve Trabzon’da iki küçük devlet kurdu. Konya birden bölgenin **en güçlüsü** oldu.',39.6,34,1700,bolge='izn tra',lej='izn tra',goster='ist iznik tra konya')),
 tani('Miras sorunu',
  q3('Ülkeyi sağlığında oğullara bölmek neden **kavgayı** önlemedi?',dict(**SAR,a=su(140),b=su(250,c='#3f5f8a'),c=su(360,c='#5a7a4a')),['Hepsine birer ordu verdi','Çünkü payları eşit değildi','Oğulları onu hiç sevmiyordu'],'Şehir demek vergi, vergi demek **asker** demek. Baba kavgayı bitirmedi, silahlandırdı.',['','Eşit olsaydı da her biri hepsini isterdi.','Sevgi değil, güç sorunu.']),
  q3('1204’te İstanbul’u Haçlılar aldı. Bu, **Konya** için neden iyi haberdi?',dict(a=hrt(39.6,33.5,1500,bolge='izn tra',goster='ist konya iznik')),['Güçlü komşusu parçalandı','Haçlılar Konya’nın eski dostuydu','İstanbul kendisine kaldı'],'Batıda ve kuzeyde büyük bir devlet yerine üç küçük devlet vardı; hepsi **birbiriyle** uğraşıyordu. Kıyılara inmenin zamanıydı.',['','Yüz yıldır savaşıyorlardı.','Şehir Haçlılarda kaldı.'])))

# ───────── 11
liman=D('liman','Denize inmek',9,
 A('Yarı yolda duran kervan',
  M('Halep’ten, Tebriz’den gelen mal Sivas’a, Konya’ya varıyor; ama gemiye binecek **liman** başkasının. Gümrüğü o alıyor, kapıyı o kapatabiliyor.',38.8,35.5,1500,goster='siv konya kay teb hal ant sin',cizgi='46.3,38.1 41.3,39.9 37,39.75 35.5,38.7 32.5,37.9 30.7,36.9:#8a6a2a:4|37.2,36.2 36.5,37.5 35.5,38.7 37,39.75 35.2,42:#8a6a2a:4',bolge='sel77',lejek='#8a6a2a=kervan yolları'),
  T('Antalya’da Mısırlı tüccarların malına el kondu; tüccarlar Konya’ya gidip **sultana** yakındı. Keyhüsrev bunu sefer sebebi yaptı.',yeni=1,**SAR,a=al(140,yuz='uzgun',t='tüccar'),b=su(330,t='Keyhüsrev'))),
 B('zaman','On dört yılda üç liman',
  M('**Antalya**. Akdeniz’e ilk büyük kapı. Birkaç yıl içinde Kıbrıs ve Venedik ile ticaret anlaşmaları yapıldı: gümrük belli, tüccarın malı **güvende**.',37.2,31.5,700,t='1207',i='I. Keyhüsrev',goster='ant konya',oklar='32.3,37.7 31.4,37.3 30.8,37:#b5302a:5'),
  M('**Sinop**. Türkmenler, avlanan Trabzon hükümdarı Aleksios’u yakaladı. Şehir, hükümdarın **özgürlüğü** karşılığında 1 Kasım’da teslim edildi. Karadeniz’e kapı.',41.3,35.5,700,t='1214',i='I. Keykâvus',goster='sin siv tra',oklar='36.5,40.3 35.7,41.2 35.2,41.9:#b5302a:5'),
  S_('Sinop surları. Keykâvus on beş beye onarttı; her biri kendi bölümünü ödedi. Burçtaki yazıt **Arapça ve Rumca**: ustalardan biri Sebastos adlı bir Rum’du.','sinop',t='1215',i='surlar'),
  S_('**Alanya**. Keykubad kaleyi uzun kuşatmadan sonra anlaşmayla aldı, şehre kendi adını verdi: Alâiyye. Kızılkule limanı, arkasındaki beş gözlü **tersane** gemileri korur.','kizilkule',t='1221',i='I. Keykubad'),
  M('**Suğdak**. Selçuklu donanması Karadeniz’i geçip Kırım’ın ticaret limanını aldı. Yüz elli yıl önce deniz görmemiş bir boyun torunları.',43.2,35.2,900,t='1220’ler',i='deniz aşırı',goster='sin sug',oklar='35.1,42.2 34.9,43.6 34.95,44.7:#b5302a:5')),
 tani('Limanın değeri',
  q3('Liman aldın. Gemiciler korkuyor: “Sultan malıma el koyarsa?” Onları **geri getirmek** için ilk iş?',dict(**SAR,a=su(140,t='sen'),b=dict(kisi(330,238,c='#3f6b8a',yuz='uzgun',t='Venedikli'))),['Yazılı güvence ve sabit gümrük','Limana büyük bir saray yaptırmak','Gümrüğü iki katına çıkarmak'],'1216 ve 1220’deki anlaşmalar tam bunu yaptı: Venedikliye yüzde iki dolayında gümrük, batan geminin malı **sahibine**. Tüccar belirsizlikten korkar, vergiden değil.',['','Taş, güven vermez.','Yandaki limana giderler.']),
  q3('Biri kuzeyde, biri güneyde iki liman. Aradaki **Konya–Sivas** yolu için ne değişir?',dict(a=hrt(39.2,34,1200,goster='sin ant konya siv',cizgi='35.2,42 36.5,40.4 37,39.7 35.5,38.7 32.5,37.9 30.7,36.9:#8a6a2a:5')),['İki denizi bağlayan köprü olur','Gemiler varken karadan gitmeye gerek kalmaz','Yalnız askerler kullanır'],'Kırım’ın kürkü ve buğdayı güneye, Mısır’ın şekeri ve baharatı kuzeye: hepsi **Anadolu’nun içinden**. Sıradaki derslerdeki hanlar bu yola dizilecek.',['','Tersine, asıl şimdi kalabalıklaşır.','Asker de geçer; ama taş hanı dolduran kervandır.'])))

# ───────── 12
keykubad=D('keykubad','Keykubad’ın kesesi',11,
 A('Hapisten tahta',
  S_('Kubadâbâd sarayından bir çini. **I. Alaeddin Keykubad** kardeşi Keykâvus’a karşı ayaklanmış, yıllarca kalede tutulmuştu. 1220’de kardeşi ölünce beyler onu hücreden alıp tahta oturttu.','keykub'),
  T('İlk yıllarda kendisini tahta çıkaran çok güçlü beyleri tek tek **tasfiye** etti. Ondan sonra on beş yıl kimse Konya’ya karşı ses çıkarmadı.',yeni=1,**SAR,a=su(150,t='Keykubad'),b=tk(300,yuz='uzgun',c='#6a6a4a'),c=tk(390,yuz='uzgun',c='#5a5a7a'))),
 A('Doğudan gelen haber',
  M('1220–21’de Moğollar Buhara’yı, Semerkant’ı, Merv’i yıktı. Horasan’dan bilginler, ustalar, **Türkmen** boyları Anadolu’ya aktı. Arkalarından ne geldiğini biliyorlardı.',38.5,48,3000,goster='merv konya siv teb',oklar='61.8,37.6 52,37.5 46.5,38.4 38,39.6:#6a6a4a:5',bolge='sel36',lej='sel36'),
  M('Kaçan bir hükümdar da vardı: Harezmşah **Celaleddin**. Ahlat’ı aldı. Keykubad 1230’da Yassıçimen’de onu yendi; Moğol’la arasındaki son duvarı da kendi eliyle yıkmış oldu.',39.4,40.5,900,goster='siv erz ahlat teb',oklar='37.2,39.75 38.6,39.9:#3f5f8a:5|42.4,38.9 40.8,39.6 39.6,39.8:#8a4a2a:5',yaz='Yassıçimen@39.2,40.25',lejek='#3f5f8a=Keykubad|#8a4a2a=Celaleddin')),
 A('Para nereden, nereye?',
  T('Hazineyi dolduran ticaretti: gümrük, pazar vergisi. Harcayan üç şey: **yol ve han**, sur, ordu. Hanı yaparsan para geç gelir ama sürer; yalnız sur yaparsan güvendesin, ama aç.',**KGD,a=kt(120,90,'yol, han, liman\n→ ticaret',190,70,'#dcebd6',z1=17),b=kt(350,90,'sur, ordu\n→ savunma',190,70,'#f6d9d0',z1=17),c=kt(240,195,'hazine',150,56,'#f0dc9a',z1=22)),
  T('Bir de görünmez hesap: beslenen ordu ve yeni gelen boylar köyün otunu yer. **Huzursuzluk** birikirse ayaklanma çıkar. Moğol’a gönderilen elçi ve hediye ise zaman satın alır.',yeni=1,**BOZ,a=tk(120,yuz='uzgun'),b=ob('mgkoyun',240,236,n=3),c=al(370,t='elçi'))),
 dict(t='slkkese',h='On sekiz yıl, on iki iş',b='1220. Her dönem iki iş seç. 1237’ye **ticaret ve savunma** hedefini tutturarak var; hazine boşalmasın, huzursuzluk taşmasın.',hedef=[17,17],ex='Keykubad da ikisini birden yaptı: Konya, Kayseri ve Sivas surları, Alanya tersanesi, büyük **Sultan Hanları**, Moğol hanına elçiler. 1237’de bir ziyafette yediği yemekten sonra öldü; zehirlendiği söylenir.'),
 tani('Doruk',
  q3('Bu harita 1236. Ülke hiç olmadığı kadar geniş. Hangi sınır **en tehlikelisi**?',dict(a=hrt(39,36.5,1900,bolge='sel36 izn tra kil36 eyy mog',lej='sel36 izn tra kil36 eyy mog',boladi=0)),['Doğudaki','Batıdaki, İznik sınırı','Güneydeki'],'İznik ile barış, Eyyubilerle (Selahaddin’in ailesi; Mısır, Suriye) denge vardı. Doğuda ise Azerbaycan’a yerleşmiş, **otuz bin** atlılık bir ordu duruyordu ve henüz yalnız vergi istemişti.',['','İznik Bizans’ı kendi işiyle, İstanbul’la uğraşıyordu.','Eyyubi beyleri 1234’te geri çekilmişti.']),
  q3('Keykubad, Moğol’dan kaçan Celaleddin’i yendi. Sonradan bazıları “**yanlış** yaptı” dedi. Neden?',dict(**SAR,a=su(150,t='Keykubad'),b=su(330,c='#8a4a2a',t='Celaleddin')),['Aradaki tampon kalktı','Çünkü savaşı kaybetti','Celaleddin Moğol’un dostuydu'],'Celaleddin yağmacı bir komşuydu ama Moğol’un **hedefiydi**. O ölünce (1231) sıra kapıdakine geldi. Yanında olsa kazanır mıydı? Kimse bilmiyor.',['','Kazandı.','Tersine, ömrü onlardan kaçmakla geçti.'])),tag='Yap')

# ───────── 13
kervan=D('kervan','Bir günlük yol: kervansaray',9,
 A('Neden 30–40 kilometrede bir?',
  T('Yüklü bir deve gün doğumundan batımına **30–40 kilometre** yürür. Akşam ovada kalmak hırsız ve kurt demektir. Selçuklular bu aralıkla taş hanlar dizdi; iki yüz dolayında olduğu düşünülür.',**OVA,a=ob('mgdeve',110,238,yuk=1,s=.8),b=ob('mgdeve',230,238,yuk=1,s=.8),c=ob('mghan',390,238,s=.8) ),
  M('Konya’dan Sivas’a, Kayseri üstünden. Yoldaki her nokta bir günlük menzil. Bu dizide **Sultan Hanı** ilk büyük duraklardan.',38.6,34.8,620,goster='konya shan kay siv',cizgi='32.5,37.9 33.55,38.25 34.6,38.5 35.5,38.75 36.2,39.2 37,39.75:#8a6a2a:4')),
 B('adim','Sultan Hanı’na bir akşam',
  S_('1229, Keykubad’ın emriyle. **4.900 metrekare**. Dıştan bir kale gibi: penceresiz duvar, tek kapı.','sultanhan'),
  S_('On üç metrelik mermer **taç kapı**. Gün batınca kapanır, davul çalınır. Sabah herkes malını sayar, “tamam” der, kapı ancak o zaman açılır.','agzikara',t='Kapı'),
  ZZ('Avlu','44’e 58 metre. Ortasında dört ayak üstünde küçük bir **mescit**; develer altından geçebilir. Yanlarda ahır, üstünde odalar, bir kenarda hamam.',**OVA,a=ob('mghan',240,238)),
  ZZ('Kış salonu','Arkada üstü kapalı, yüksek kemerli bölüm. Tepedeki tek açıklıktan ışık ve duman gider. Hayvanın **sıcaklığı** insanı ısıtır.',**GECE,a=ob('mgdeve',140,238,s=.8),b=al(280),c=al(360,c='#6a5a3a')),
  ZZ('Üç gün bedava','Vakıf kuralı: din, dil, zengin, yoksul ayrımı olmadan **üç gün** yemek ve yatak. Hekim, baytar, ayakkabıcı da vardı. Parası, vakfa bağlanmış köylerin gelirinden.',**SAR,a=al(120,t='vakıf görevlisi'),b=ob('kutu',240,206,w=80,h=50,t='çorba',c='#e6c98a'),c=dict(kisi(360,238,c='#3f6b8a',t='yolcu'))),giris=1),
 A('Devlet sigortası',
  T('Yolda soyulan tüccarın zararını **hazine** öderdi. Sultan için pahalı görünür; ama soygun olmazsa bedava, olursa da soyguncuyu bulmak için iyi bir nedendir.',**SAR,a=al(150,yuz='uzgun',t='tüccar'),b=ob('kutu',250,206,w=60,h=60,t='altın',c='#e0b84a'),c=su(360,t='hazine')),
  S_('Yol yalnız handan ibaret değildi. **Malabadi Köprüsü**, 1147, Artuklular: yaklaşık 40 metrelik tek kemer. İçinde yolcuların kışın sığındığı odalar var.','malabadi')),
 tani('Han hesabı',
  q3('Sultan yolcuya üç gün **bedava** bakıyor. Bu parayı nasıl geri alıyor?',dict(**OVA,a=ob('mghan',240,238)),['Limandaki ve pazardaki vergiden','Dördüncü gün çok yüksek ücretten','Geri almıyor'],'Han kâr etmek için değil, **yolu doldurmak** için. Kervan geçerse her pazarda ve gümrükte vergi verir. Bugünün bedava otoyol bağlantısı gibi.',['','Dördüncü gün yola çıkman beklenirdi.','Dolaylı olarak fazlasıyla alıyor.']),
  q3('Kapı sabah neden **ancak** herkes malını saydıktan sonra açılıyor?',dict(**OVA,a=al(130),b=ob('mgdeve',250,238,yuk=1,s=.8),c=al(370,c='#6a5a3a')),['Hırsız varsa hâlâ içeridedir','Vergiyi o anda toplamak için','Herkes kahvaltı etsin diye'],'Basit ve ucuz bir **güvenlik** kuralı. Bir kişi “eksiğim var” derse kapı açılmaz. Ertesi hafta herkes bu hanı seçer.',['','Vergi pazarda ve gümrükte alınır.','Kahvaltı bir yan yarar.'])))

# ───────── 14
sehir=D('sehir','1230’da Konya’da bir gün',9,
 B('oku','Sabahtan akşama',
  dict(S_('Kale tepesinde **Alaeddin Camii** ve saray. İçindeki sütunların çoğu eski Bizans ve Roma yapılarından: başlıkları birbirini tutmaz. Avluda Selçuklu sultanlarının türbesi var.','alaed'),t='Tepe'),
  ZZ('Çarşı','Kuyumcu, bakırcı, deri. Sokakta **Rumca, Ermenice, Türkçe**; dükkânda pazarlık hangisi yürürse. Bir Venedikli kumaş soruyor. Köle pazarı da bu çarşının bir parçasıydı.',**SAR,a=ob('dukkan',110,238,ad='BAKIRCI',c='#8a5a2a',s=.8),b=al(230),c=dict(kisi(310,238,c='#6a3f8a')),d=dict(kisi(390,238,kad=1,c='#b5643a'))),
  ZZ('Divan','Sarayda yazışma **Farsça**, medresede ders **Arapça**, evde ve orduda **Türkçe**. Üç dil, üç iş. Türkçenin yazı dili olması için bir kuşak daha gerekecek.',**KGD,a=kt(95,130,'Farsça\nşiir, devlet',150,80,'#cfe0f0',z1=17),b=kt(245,130,'Arapça\nbilim, din',140,80,'#dcebd6',z1=17),c=kt(390,130,'Türkçe\nev, ordu',140,80,'#f6d9d0',z1=17)),
  dict(S_('Akşam medresede müzik ve ders. **Karatay Medresesi** (1251) kubbesinin altında bir havuz vardır: yıldızlı kubbe suda yansır. Bugün çini müzesi.','karatay'),t='Medrese')),
 B('kartlar','Şehri ayakta tutanlar',
  ZZ('Ahiler','Zanaatkâr kardeşliği. Çırak, kalfa, usta; bozuk mal satanın pabucu **dama** atılırdı. Gündüz iş, akşam ortak sofra. Kurucu sayılan **Ahi Evran** bir dericiydi; Kırşehir’de öldü.',i='esnaf',**SAR,a=al(130,t='usta'),b=dict(kisi(250,238,c='#7a5a3a',t='kalfa')),c=dict(ob('kisi',350,238,s=1.4,boy='cocuk',c='#c88a20'),t='çırak')),
  ZZ('Şifahane','Kayseri’de 1206’da **Gevher Nesibe** adına: bir yanı hastane, bir yanı tıp okulu. Hastadan para alınmaz. Akıl hastalarını su sesi ve müzikle yatıştırdıkları anlatılır.',i='hastane',**SAR,a=al(130,t='hekim'),b=ob('yatan',330,225) ),
  ZZ('Kadınlar','Hanedan kadınları kendi vakıflarıyla yapı yaptırdı: **Mahperi Hatun** Kayseri’de bir külliye ve yol boyunca hanlar; Turan Melek Divriği’de şifahane.',i='yaptıran',**SAR,a=dict(kisi(240,238,kad=1,c='#7a2f5a',t='Mahperi Hatun'))),
  S_('**Aslan ve güneş**: II. Keyhüsrev’in gümüş parası, 1240 dolayı. Yaygın bir anlatıya göre güneş, Gürcü karısı Tamar’ı gösterir. Sultan insan yüzünü paraya koymaktan çekinmedi.','keyhus',t='Para',i='sikke')),
 tani('Kim kimdir?',
  q3('Kasada defter tutacak birini arıyorsun. Hangi dili **iyi yazan** birini seçersin?',dict(**SAR,a=al(240,t='kâtip')),['Farsça','Türkçe, çünkü sultan Türk','Rumca, çünkü halkın çoğu Rum'],'Devletin defteri Farsçaydı; İranlı kâtip geleneği Tuğrul Bey’den beri sürüyordu. Konuşulan dil ile **yazılan** dil aynı olmak zorunda değil.',['','Türkçe henüz konuşma ve ordu dili.','Rumca yazışma da yapılırdı ama merkez defteri değil.']),
  q3('Ahiler çürük mal satan ustanın dükkânını kapatıyor. Bundan **en çok** kim kazanır?',dict(**SAR,a=al(150),b=al(330,c='#7a5a3a')),['Öteki ustalar','Yalnızca sultanın hazinesi','Kapatılan usta'],'Alıcı “Konya bakırı” deyince güvenir; **ad** ortaktır. Bir ustanın hilesi hepsinin malını ucuzlatır. Bugünün marka ve standart kurumu.',['','Sultana dolaylı yararı olur.','O yalnız ders alır.'])))

# ───────── 15
sanat=D('sanat','Taç kapı: taşa geçen geometri',10,
 A('Sade duvar, coşkun kapı',
  F('Selçuklu yapısını uzaktan tanı: **bomboş** duvar, ortada işlenmiş dev bir kapı. Kapı, “burada bir şey var” der. İnce Minareli Medrese, Konya, 1260’lar.','mim-ince'),
  S_('**Divriği** (1228–29), Mengücekliler. Kapıdaki bitkiler taştan fışkırır, hiçbiri öbürünün aynısı değildir. Ustası Ahlatlı Hürremşah. Kuzey kapıya eğik gelen ışık öğleden sonra değişen gölgeler çizer.','divrigi'),
  S_('Büyük Selçuklu’dan gelen miras: İran’da **Harrekan** kuleleri, 1067–93. Taş yok, tuğla var; tuğlanın dizilişi desen olmuş. Anadolu’da taş bol olduğu için desen **taşa** geçti.','kharraqan')),
 B('kartlar','Ne nedir?',
  ZZ('Kümbet','Gövdesi silindir ya da çokgen, üstü sivri külah: **anıt mezar**. Çadırı andırır. Altında mezar odası, üstünde boş bir oda.',i='mezar',a=ob('slkkum',240,238),**BOZ),
  S_('Kapının tepesindeki bal peteği gibi **basamaklı** oyuklar. Düz duvardan derin nişe geçişi yumuşatır; gölgesi derinlik verir. Bu, Ağzıkarahan’ın kapısı.','agzikara',t='Mukarnas',i='bal peteği'),
  ZZ('Turkuvaz çini','Fırınlanmış levha, bakırla **turkuvaz**, kobaltla lacivert, manganla mor. Kırılan parçalar alçıya dizilir: çini mozaik. Kubbe böyle göğe benzer.',i='renk',**KGD,a=ob('slkyld',130,140,n=8,atla=3,boy=80),b=ob('slkyld',350,140,n=8,atla=2,boy=80,c2='#22306a')),
  ZZ('Çift başlı kartal','Kalelerde, kapılarda, çinilerde. Doğuya da batıya da bakan **güç** işareti. Bizans ve sonra Avrupa hanedanları da kullandı; tek sahibi yok.',i='simge',**KGD,a=ob('slkkartal',240,150))),
 A('Yıldızın sırrı: pergel ve cetvel',
  T('Usta önce bir **çember** çizer. Açı ölçer kullanmaz; pergelle çemberi eşit parçalara böler.',**KGD,a=ob('slkyld',240,140,n=8,atla=3,ad=0)),
  T('Sekiz nokta. Şimdi her noktayı **üçüncü** komşusuna bağla: birden üç ileri, ondan üç ileri… Kalemi kaldırmadan başa dönersin.',yeni=1,**KGD,a=ob('slkyld',130,140,n=8,atla=3,ad=1),b=ob('slkyld',350,140,n=8,atla=3,ad=2)),
  T('İki sayı bütün yıldızı söyler: **kaç nokta, kaçıncıya**. Uç sayısı birincidir. İkinci büyüdükçe uçlar sivrilir, ortadaki göbek küçülür.',yeni=1,**KGD,a=ob('slkyld',90,140,n=12,atla=3,boy=66,t='12, üçüncü'),b=ob('slkyld',240,140,n=12,atla=4,boy=66,t='12, dördüncü'),c=ob('slkyld',390,140,n=12,atla=5,boy=66,t='12, beşinci'))),
 dict(t='slkyildiz',h='Usta örneği verdi, sen çiz',tur=[
  dict(n=8,k=3,ad='Sekiz köşeli yıldız',b='Örneğe bak. Çemberi kaça bölmüş, noktayı **kaçıncıya** bağlamış?',ex='Kubadâbâd çinilerinin yıldızı da sekiz köşelidir; aralarını **haç** biçimli çiniler doldurur.'),
  dict(n=10,k=4,ad='On köşeli yıldız',b='Uçlar daha sivri. Önce uçları say.',ex='On köşe, beşgenden gelir; pergelle bölmesi sekizden **zordur**. Gelişmiş atölye işareti.'),
  dict(n=12,k=5,ad='On iki köşeli yıldız',b='Taç kapıların gözdesi.',ex='On iki, altıgenin iki katı: pergelin açıklığını bozmadan çember üstünde altı adım, sonra **ortaları**. Karatay’ın kubbesindeki yıldızlar daha da çok köşelidir.')]),
 tani('Göz sınavı',
  q3('Anadolu’da bir yapı: düz taş duvar, ortada mukarnaslı dev kapı, avlu, arkada kapalı büyük salon. Şehir **dışında**, yol kenarında. Ne bu?',dict(**OVA,a=ob('mghan',240,238)),['Kervansaray','Medrese, çünkü avlusu var','Kümbet'],'Kapı ve avlu medresede de olur. Ayıran şey **yeri** ve arkadaki kış salonu: orası hayvanla birlikte uyunan bölüm.',['','Medrese şehirde, öğrencinin yanında olur.','Kümbet tek odalı bir kuledir.'])
  ,q3('Neden İran’da **tuğla**, Anadolu’da **taş**?',dict(**KGD,a=kt(130,130,'İran\nkil ovası',170,90,'#e6b48a',z1=22),b=kt(350,130,'Anadolu\nyanardağ taşı',180,90,'#d8d2c4',z1=22)),['Ayaklarının altında o vardı','Taş, dinî bir kural gereğiydi','Tuğlayı bilmiyorlardı'],'Usta desenini getirir, malzemeyi **yerinde** bulur. Aynı yıldız Rey’de tuğladan, Ahlat’ta kırmızı tüften, Konya’da mermerden yapılır.',['','Böyle bir kural yok.','Minarelerde tuğlayı da kullandılar.'])),tag='Yap')

# ───────── 16
ses=D('ses','Mevlânâ, Yunus, Hacı Bektaş',9,
 A('Sığınılan ülke',
  M('Moğol’dan kaçanlar arasında Belhli bir vaiz ailesi de vardı. Yıllarca yol gittiler, 1228 dolayında Keykubad’ın çağrısıyla **Konya**’ya yerleştiler. Küçük oğul Celaleddin yirmi bir yaşındaydı.',37,48.5,3500,goster='bag konya krm nisa',oklar='66.5,36.7 58.8,36.2 51,35.5 44.6,33.5 38,37 32.7,37.9:#6a5a8a:4',yaz='Belh@66.9,36.2'),
  F('**Mevlânâ** (“efendimiz”) Celaleddin Rumî. *Rumî*, Rum ülkesinden, yani Anadolulu demek. 1244’te gezgin derviş **Şems** ile karşılaştı; hocalığı bıraktı, şiire ve semaya döndü. Türbesi bugün Konya’nın simgesi.'.replace('*Rumî*','Rumî'),'tr-konya')),
 B('kartlar','Üç ses, üç dinleyici',
  ZZ('Mevlânâ','**Farsça** yazdı: Mesnevî, 25 bin beyit dolayında. Dinleyicisi şehirliydi; cenazesinde Müslümanların yanında Rumlar ve Yahudiler de yürüdü.',i='1207–1273, Konya',**SAR,a=al(240,c='#5a4a6a',t='Mevlânâ')),
  S_('**Türkçe** söyledi: “Sevelim, sevilelim, dünya kimseye kalmaz.” Hayatı az bilinir; birçok köy mezarını sahiplenir. Yazı dili Farsça iken şiirin Türkçe de olabileceğini gösterdi.','yunus',t='Yunus Emre',i='1240?–1320?'),
  ZZ('Hacı Bektaş Veli','Horasan’dan geldi, Kırşehir yakınında bir köye yerleşti. Dinleyicisi **göçebe** Türkmenlerdi. Öğretisi sonraki yüzyıllarda Bektaşilik olarak yayıldı.',i='1209?–1271',**BOZ,a=al(150,c='#7a6a4a',t='Hacı Bektaş'),b=ger(330,238,s=.8)),
  S_('Akşehir ve Sivrihisar’da yaşadığı anlatılır. Fıkraların çoğu sonradan eklendi; Moğol valisinin karşısında **gülebilen** birine herkesin ihtiyacı vardı.','hoca',t='Nasreddin Hoca',i='13. yüzyıl')),
 A('Neden hepsi aynı yüzyılda?',
  T('Yıkılmış şehirlerden kaçanlar, köklerinden kopmuş göçebeler, eski halk, yeni din. Herkes aynı soruyu soruyordu: **şimdi neye tutunacağız?** Dervişlerin tekkesi hem sofra hem okul hem haber merkeziydi.',**SAR,a=al(120),b=tk(210),c=dict(kisi(300,238,kad=1,c='#7a5a6a')),d=dict(kisi(390,238,c='#6a3f8a')))),
 tani('Kime sesleniyor?',
  q3('Aynı düşünceyi köydeki **göçebeye** ulaştırmak istiyorsun. Mesnevî’yi neden seçmezsin?',dict(**BOZ,a=tk(150),b=dict(kisi(250,238,kad=1,c='#b5643a')),c=ger(380,238,s=.7)),['Farsça bilmiyor','Çünkü konusu yalnız savaş','Göçebeler şiir sevmez'],'Yunus’un önemi burada: derin sözü **evde konuşulan** dille söyledi. Yüz yıl sonra beyler kitapları Türkçeye çevirtmeye başlayacak.',['','Konusu aşk, ayrılık, insan.','Tersine, ezberleyip taşıyan onlardı.'])
  ,q3('Mevlânâ’nın türbesine neden “**Yeşil Kubbe**” denip Konya’nın simgesi oldu da, sultanların türbesi pek bilinmez?',dict(a=yazi(240,150,'1274 · Yeşil Kubbe',28)),['Ziyaret hiç kesilmedi','Sultanların mezarları yıkıldığı için','Kubbesi daha yüksek'],'Sultanların mezarı Alaeddin Camii’nin avlusunda duruyor. Devlet biter, **ziyaretçi** kalır.',['','Hâlâ yerinde.','Boyu değil, geleni.'])))

# ───────── 17
babai=D('babai','1239: Babaî ayaklanması',8,
 A('Dar gelen yayla',
  M('Yirmi yılda doğudan gelen **Türkmen** boyları Fırat boylarına, Maraş ve Malatya yaylalarına yığıldı. Otlak yetmedi. Köylü şikâyetçi, vergi memuru sert.',38.5,37,900,goster='sams mal elb ama',bolge='sel36',boladi=0,lej='sel36',oklar='43,39 40.5,38.6 38.8,38:#6a6a4a:5'),
  T('Konya’da ise yeni sultan **II. Gıyaseddin Keyhüsrev** on altı yaşlarında tahta çıktı. Vezir Sadettin Köpek rakiplerini bir bir öldürttü; deneyimli komutan kalmadı. Sonunda o da öldürüldü.',yeni=1,**SAR,a=su(150,sakal=0,biyik=0,t='II. Keyhüsrev'),b=al(330,c='#4a4a5a',t='Sadettin Köpek'))),
 B('zaman','Bir yılda',
  M('Türkmenlerin saygı duyduğu bir şeyh vardı: Amasya’daki **Baba İlyas**. Halifesi **Baba İshak** Samsat’tan ayaklanmayı başlattı: “Sultan yoldan çıktı.”',38.6,37.3,800,t='1239, Samsat',i='başlangıç',goster='sams ama'),
  M('Silahlı köylü ve çoban, kadın çocuk birlikte yürüdüler. Üzerlerine gönderilen orduları **birkaç kez** yendiler. Malatya, Tokat, Amasya yolu.',39.2,37,850,t='1240',i='yayılma',goster='sams mal siv ama',oklar='38.5,37.6 38.1,38.4 37.1,39.6 36,40.5:#8a5a2a:5'),
  M('Baba İlyas Amasya’da yakalanıp öldürüldü. Ayaklanma durmadı, Konya’ya yöneldi. **Malya ovasında** ücretli Franklar (Batı Avrupalı atlılar) öne sürüldü; Babaîler dağıtıldı, çok kişi öldürüldü.',39.6,35,700,t='1240, Malya',i='son',goster='ama kir konya',oklar='35.8,40.5 35,39.8 34.4,39.4:#8a5a2a:5|32.7,38 33.6,38.8 34.1,39.2:#3f5f8a:5',lejek='#8a5a2a=Babaîler|#3f5f8a=sultanın ordusu',lejyer='sag')),
 A('Geriye ne kaldı?',
  T('Kaynakların çoğunu sultanın tarafı yazdı; Baba İlyas’ın ailesinden gelen bir kitap olayı başka anlatır. **Kesin olan**: düzenin en kalabalık halkıyla arası açıldı.',**KGD,a=kt(130,130,'saray tarihçisi:\n“isyancı”',180,90,'#cfe0f0',z1=18),b=kt(350,130,'torununun oğlu:\n“haksızlığa uğradı”',190,90,'#f6e3c8',z1=18)),
  T('Azerbaycan’daki Moğol komutanı **Baycu** haberleri dinliyordu: Selçuklu ordusu çobanları bile zorla yendi. Demek korkulacak bir ordu değilmiş.',yeni=1,**BOZ,a=dict(kisi(150,238,sapka='kasket',sc='#4a3a2a',c='#5a6a4a',biyik=1,t='Baycu')),b=atl(330))),
 tani('Neden patladı?',
  q3('Aynı yaylaya beş yılda iki kat sürü geldi. Sen **vali** olsan ilk ne yapardın?',dict(**BOZ,a=ob('mgkoyun',240,236,n=8)),['Yeni gelene başka otlak gösteririm','Vergiyi iki katına çıkarırım','Hepsini birden şehre yerleştiririm'],'Keykubad böyle yapmış, boyları Toros ve batı **uçlarına** dağıtmıştı. Oğlunun çağında bu iş aksadı.',['','Tam da ayaklanmayı besleyen bu oldu.','Sürü şehirde beslenmez.']),
  q3('Ordu, silahsız sayılacak bir kalabalığı ancak **ücretli Frank** süvarisiyle durdurdu. Bu neyi gösterir?',dict(**OVA,a=su(140,yuz='uzgun'),b=dict(kisi(330,238,c='#8a8f98',t='ücretli asker'))),['Kendi askeri vurmak istemedi','Frankların sayısı çok fazlaydı','Babaîlerin topu vardı'],'Ordunun çekirdeği de **Türkmendi**; karşısındaki akrabası sayılırdı. Kaynaklar askerlerin çekindiğini yazar. Üç yıl sonra bu orduyla Moğol karşılanacak.',['','Birkaç yüz ile bin arası anılır.','Top daha icat edilmemişti buralarda.'])))

# ───────── 18
kosedag=D('kosedag','Kösedağ, 1243',9,
 A('Doğu kapısı',
  M('1242: Baycu **Erzurum**’u aldı. 1243 yazında 30 bin Moğol, yanında Gürcü ve Ermeni birlikleriyle geri geldi. Sultan 80 bin kişilik bir ordu topladı; içinde ücretli Franklar, Rumlar, yardımcı kuvvetler vardı.',39.8,39.8,800,goster='erz siv kose',oklar='41.2,39.9 39.8,39.9 38.5,40.05:#d9702a:6|36.9,39.7 37.8,39.9:#3f5f8a:6',lejek='#d9702a=Moğollar|#3f5f8a=Selçuklu')),
 kk('Deneyimli bir bey','Sivas’taki savaş meclisi',
  dict(z='Haziran 1243, Sivas',b='Sultan yirmi yaşlarında. Sivas’ın suru sağlam, erzak bol. Genç beyler dağ geçidine çıkıp Moğol’u **orada** vurmak istiyor. Yardımcı kuvvetlerin bir bölümü daha yolda.',a=dict(**SAR,a=al(120,t='sen'),b=su(240,biyik=0,t='sultan'),c=tk(370,t='genç bey')),
   o=[['Sivas’ta bekleyelim, düşman yorulsun','Genç beyler “korkak” dedi. Sultan onları dinledi; ordu yine de **Kösedağ’a** çıktı.'],['Hemen çıkalım, dağı tutalım','Sultan sevindi. Ordu surdan ve sudan uzaklaştı, yardımcılar **yetişmedi**.']]),
  dict(z='26 Haziran, akşam',b='Öncülerin aceleyle saldırdı, Moğollar kaçar gibi yaptı, sonra dönüp öncüyü yok etti. Ana ordun hâlâ **duruyor**. Gece oldu; çadırlarda “sultan gitti” fısıltısı dolaşıyor.',a=dict(**GECE,a=al(150,t='sen',tc='#e8e0c8'),b=ob('mgger',340,238,s=.8),c=None),
   o=[['Sabaha kadar safları tutmaya çalışırım','Sultan gerçekten gitmişti. Başsız ordu gece **kendiliğinden** dağıldı.','son','Başsız ordu'],['Ben de adamlarımı alıp giderim','Herkes aynı şeyi düşündü. Ordu sabaha **yoktu**.','son','Boş ordugâh']]),
  ex='Seksen bin kişilik ordu büyük bir çarpışma görmeden eridi. Sabah Baycu boş çadırları tuzak sandı, bir gün **bekledi**; sultanın kaçabilmesi bu yüzdendir.'),
 A('Yenilginin faturası',
  M('Sivas kapısını açtı, üç gün yağmayla kurtuldu. **Kayseri** direndi; alındı, çok kişi öldürüldü. Sultan Antalya’ya kaçtı. Vezir, sultana sormadan Baycu’ya gidip barış yaptı.',38.8,35.5,1200,goster='kose siv kay konya ant',oklar='38,40 37.1,39.7 35.6,38.8:#d9702a:6|36.8,39.6 34,38.2 31,37:#3f5f8a:4',lejek='#d9702a=Moğollar|#3f5f8a=sultanın kaçışı',lejyer='sag'),
  T('Her yıl **vergi**: yüz binlerce gümüş para, bin deve, binlerce koyun, at, kumaş. Devlet yerinde durdu, sultan tahtında kaldı; ama artık kimin sultan olacağını **başkası** söyleyecekti.',yeni=1,**KGD,a=kt(110,130,'gümüş para',130,60,'#dcdce4',z1=18),b=ob('mgdeve',240,190,s=.8),c=ob('mgkoyun',375,170,n=4))),
 tani('Bir gecede mi yıkıldı?',
  q3('80 bin kişi 30 bini neden **karşılayamadı**?',dict(**KGD,a=cb(150,150,'80 bin','Selçuklu',c=MVI,w=90),b=cb(330,56,'30 bin','Moğol',c='#d98a4a',w=90)),['Tek bir ordu değildi','Silahları çok daha kötüydü','Moğollar daha kalabalıktı'],'Yarısı ücretli ya da zorla gelmiş, komutanlar birbirini sevmiyor, Türkmen küskün, sultan deneyimsiz. Karşıda ise onluk düzende **otuz yıldır** birlikte savaşan bir ordu.',['','Yay ve zırh benzerdi.','Sayılara bak.']),
  q3('Baycu boş ordugâhı görünce neden bir gün **bekledi**?',dict(**BOZ,a=ger(120,238,s=.7),b=ger(230,238,s=.7),c=dict(kisi(370,238,sapka='kasket',sc='#4a3a2a',c='#5a6a4a',biyik=1,t='Baycu'))),['Kendi oyunu sandı','Askerleri çok yorulmuştu','Kar yağıyordu'],'**Sahte kaçış** Moğolların en ünlü hilesiydi. Kendi kullandığın hileyi herkesten beklersin.',['','Öyle olsa çadırlara hemen girerlerdi.','Haziran sonuydu.'])),tag='Yap')

# ───────── 19
vesayet=D('vesayet','Gölge sultanlar',8,
 B('zaman','Altmış beş yıl',
  ZZ('1249','Üç küçük şehzade aynı anda tahta oturtuldu: paralarda üç ad yan yana. Her birinin arkasında bir bey, her beyin arkasında Moğol kampında bir **tanıdık**.',i='üç kardeş',**SAR,a=su(140,s=.85,biyik=0),b=su(240,s=.85,biyik=0,c='#3f5f8a'),c=su(340,s=.85,biyik=0,c='#5a7a4a')),
  ZZ('1261–77','Asıl güç bir vezirdeydi: **Muînüddin Pervâne**. Moğol’u memnun etti, sultanı boğdurttu, çocuk oğlunu tahta oturttu. Aynı yıllarda medreseler ve hanlar da yaptırdı.',i='Pervâne',**SAR,a=al(170,c='#4a4a6a',t='Pervâne'),b=su(330,s=.75,biyik=0,t='çocuk sultan')),
  M('Mısır sultanı **Baybars** gizlice çağrıldı, Elbistan’da Moğol ordusunu yendi, Kayseri’ye girdi. Ama Selçuklu beyleri yanına gelmedi; Pervâne kararsız kaldı. Baybars döndü.',38,36.8,800,t='1277, bahar',i='Baybars',goster='elb kay hal',oklar='37,36.5 37.1,37.6 37.2,38.1 35.7,38.7:#8a7a2a:6'),
  M('Aynı karışıklıkta **Karamanoğlu Mehmed Bey** birkaç hafta Konya’yı tuttu. “Divanda Türkçeden başka dil konuşulmasın” buyruğu ona bağlanır; dönemin tarihçisi İbn Bîbî aktarır.',37.5,33,500,t='1277, mayıs',i='Türkçe buyruğu',goster='krm konya',oklar='33.2,37.3 32.9,37.6 32.6,37.8:#b5302a:5'),
  ZZ('1277, yaz','İlhan **Abaka** intikam için geldi: Kayseri ile Erzurum arasında on binlerce kişi öldürüldü. Pervâne de idam edildi. İki tarafı idare eden, iki tarafa da yaranamadı.',i='Abaka',**BOZ,a=dict(kisi(150,238,sapka='kasket',sc='#6a3a2a',c='#7a3f2a',biyik=1,t='Abaka')),b=al(330,c='#4a4a6a',yuz='uzgun',t='Pervâne'))),
 A('Sessiz son',
  F('Bu yıllar aynı zamanda büyük yapıların yılları. Sivas’ta 1271’de **aynı yıl** üç medrese bitti. Vergi Tebriz’e gidiyordu; yöneticiler servetlerini el konulmasın diye **vakfa** çeviriyordu.','mog-gok'),
  T('Son sultan II. Mesud 1308’de Kayseri’de öldü. Savaş yok, düşen kale yok. Yerine kimse **atanmadı**, hepsi bu.',yeni=1,**SAR,a=kt(240,190,'taht: boş',150,70,'#e0b84a',z1=22))),
 tani('Pervâne’nin ikilemi',
  q3('Pervâne hem Moğol’a hem Baybars’a mektup yazıyordu. Neden sonunda **ikisini** de kaybetti?',dict(**SAR,a=al(240,c='#4a4a6a',t='Pervâne')),['İki taraf da ona güvenemedi','Mektupları hiç yerine ulaşmadı','İkisi birbiriyle anlaştı'],'İki kapıyı açık tutmak **savaşa kadar** işler. Savaş günü birinin yanında görünmen gerekir; o gün Pervâne Tokat’a kaçtı.',['','Ulaştı; sorun buydu.','Onlar savaştı.']),
  q3('Servetini **vakfa** çevirmek neden onu koruyordu?',dict(**KGD,a=kt(130,130,'benim malım',150,70,'#f6d9d0',z1=20),b=ob('ok',215,130,x2=265,y2=130,w=5),c=kt(355,130,'medresenin malı',170,70,'#dcebd6',z1=20)),['Vakıf malına el konmaz sayılırdı','Vakıflar Moğollardan ordu isterdi','Vakıf malı gizli tutulurdu'],'Mal medresenin olur, ama vakfı **ailen** yönetir, maaşını oradan alır. Bugün gördüğün taç kapıların bir bölümü, biraz da bu korkunun eseri.',['','Öyle bir hakları yoktu.','Tersine, kapısına yazılırdı.'])))

# ───────── 20
beylik=D('beylik','Boşluktan beylikler',9,
 A('Uçtaki kalabalık',
  M('Moğol’dan kaçan Türkmen, ondan en **uzak** yere gitti: batıya, Bizans sınırına. Buraya **uç** denirdi. Konya’nın sözü geçmiyor, Tebriz’in kolu yetişmiyordu.',39.2,33.5,1700,bolge='ilh biz00',lej='ilh biz00',boladi=0,goster='konya sog teb',oklar='38,39.6 34,39.4 30.6,39.4:#6a6a4a:6|37,38.6 33,37.3 29.5,37.5:#6a6a4a:5'),
  M('1300 dolayında her vadinin bir **beyi** var. İznik Bizans’ı 1261’de İstanbul’u geri aldı ve doğu sınırını boşladı: aynı hata, iki yüz yıl sonra yeniden.',38.9,31.5,1300,bolge='b_kar b_ger b_osm b_krs b_sar b_ayd b_men b_ham b_can biz00 ilh kil36')),
 B('kartlar','Dört aday',
  M('Kendini Konya’nın **mirasçısı** saydı ve Osmanlı’ya en uzun direnen oldu: 1487’ye kadar. Toros geçitlerini tutuyordu.',37.4,33,600,t='Karaman',i='en iddialı',bolge='b_kar',goster='konya krm'),
  M('Kütahya. 1300’de **en güçlüsü** bunlardı; Aydın ve Saruhan beyleri onun komutanlarıydı. Yüz yıl sonra topraklarının bir bölümü çeyiz olarak Osmanlı’ya geçti.',39,29.6,600,t='Germiyan',i='en güçlü',bolge='b_ger b_ayd b_sar'),
  M('İzmir ve Efes. **Umur Bey** 300 gemiye varan donanmayla Ege’yi taradı. Venedik’le ticaret yapan, denize bakan beylik.',38.2,27.8,500,t='Aydın',i='denizci',bolge='b_ayd',goster='izmir'),
  M('Söğüt. **En küçüklerden**. Ama Bizans’a en yakını: gaza isteyen, toprak arayan, işsiz kalan herkes buraya aktı. Karşısında birleşik bir düşman da yoktu.',40.2,30,450,t='Osman',i='en küçük',bolge='b_osm biz00',lej='b_osm biz00',goster='sog iznik ist')),
 ilk('Beylikler haritası',38.9,31.5,1300,('KRM','Konya’nın mirasçısı olduğunu söyleyen **Karaman** yurdu?','Toroslar’ın kuzeyi. Konya sonra ellerine geçti.'),('GER','1300’de en güçlü olan **Germiyan**?','Kütahya. Batıdaki birçok beyin eski efendisi.'),('SOG','**Osman Bey**’in küçük uç beyliği?','Söğüt ile Eskişehir arası. İznik’e iki günlük yol.'),('KAS','Karadeniz’deki **Candar**?','Kastamonu; sonra Sinop da.'),('MEN','Güneybatının denizcileri, **Menteşe**?','Muğla ve Milas.')),
 tani('Neden Osman?',
  q3('Karaman’ın adı, Germiyan’ın ordusu daha büyük. **Osman**’ın elinde onlarda olmayan ne vardı?',dict(a=hrt(39.4,31,1000,bolge='b_osm b_ger b_kar biz00',goster='sog iznik ist')),['Bizans’a bitişik bir sınır','Selçuklu sultanının kızıyla evlilik','En büyük şehir'],'Büyüyebileceği **yer** ve oraya koşan insan. Karaman ise dört yanından öteki Türk beyleriyle, Moğol’la ve Memlûk’le çevriliydi.',['','Böyle bir evlilik bilinmiyor.','Bir kasabası ve yaylası vardı.']),
  q3('1040’ta Horasan’da olan neydi, 1300’de Söğüt’te olan ne? **Benzerliği** söyle.',dict(**BOZ,a=tk(150,t='1040'),b=tk(330,c='#4a6a8a',t='1300')),['Sınırda, otlak arayan küçük bir boy','İkisinde de Bağdat’taki halifenin çağrısı','İkisinde de çok büyük bir ordu'],'Büyük devletlerin **kenarında**, kaybedecek az şeyi olan bir boy. Hikâye üç yüz yılda bir tur attı.',['','Halife Tuğrul’u on beş yıl sonra çağırdı.','İkisi de komşularından zayıftı.'])))

# ───────── 21
miras=D('miras','Geriye kalan',10,
 B('kartlar','Bugün hâlâ',
  ZZ('Yer adı','Avrupalı yazarlar 1190’da bu ülkeye **Turchia** dedi. Selçuklular ise kendi ülkelerine “Rum” derdi: Roma toprağı.',i='Türkiye',**KGD,a=kt(130,130,'“Rum”\nkendileri',160,90,'#cfe0f0',z1=22),b=kt(350,130,'“Turchia”\nAvrupalılar',180,90,'#f6d9d0',z1=22)),
  S_('Konya, Kayseri, Sivas, Erzurum: eski çekirdeği hâlâ Selçuklu **camisi, medresesi, kalesi**. Seyahatte artık kapıdan tanırsın.','gok',t='Şehirler',i='taş'),
  S_('Cizreli **el-Cezerî**, Artuklu sarayında, 1206: su saatleri, otomatlar, krank kolu çizimleri. Bu filli saat kitabından. Aynı çağın mühendisi.','ebul',t='Makineler',i='bilgi'),
  ZZ('Kurumlar','İkta **tımara**, medrese ve vakıf Osmanlı medresesine, uç beyi akıncı beyine, ahi loncaya döndü. Osmanlı boş bir sayfaya başlamadı.',i='devlet',**SAR,a=su(150,c='#3f5f8a',t='Selçuklu'),b=ob('ok',210,170,x2=270,y2=170,w=6),c=su(340,sc='#f4efe2',t='Osmanlı')),
  ZZ('Dil','1071’de Anadolu’da Türkçe konuşan yok denecek kadar azdı; 1300’de Yunus şiir söylüyordu. Göç, evlilik, din değiştirme ve **yüzyıllar**: bir günde değil.',i='Türkçe',**SAR,a=tk(120),b=dict(kisi(210,238,kad=1,c='#6a3f8a')),c=dict(kisi(300,238,c='#7a5a3a')),d=dict(ob('kisi',380,238,s=1.4,boy='cocuk',c='#c88a20')))),
 gez('Bütün hikâye tek haritada','Yerlere dokun, hatırla. Sonra soruları **haritada** bul.',39,38,2600,'cend merv rey isf bag ani malaz iznik konya miryo siv kay ant sin ala shan div kose elb krm sog',
  [('Tuğrul Bey’in halifeden **sultan** adını aldığı şehir?','bag','Bağdat, 1055.'),('Süleymanşah’ın ilk **başkenti**?','iznik','İznik, 1075 dolayı.'),('Bir hükümdarın özgürlüğü karşılığı alınan **liman**?','sin','Sinop, 1 Kasım 1214.'),('Mengüceklilerin UNESCO listesindeki eseri nerede?','div','Divriği.'),('Büyük bir ordunun **bir gecede** dağıldığı dağ?','kose','Kösedağ, 26 Haziran 1243.')]),
 fms('Hangi yüzyılın işi?','Olayı yerine koy.',[('a','1000–1100'),('b','1100–1200'),('c','1200–1300')],
  ('🏹','Dandanakan','a','1040: boydan devlete.','Gazneli Mesud kiminle savaştı?'),
  ('🏰','Miryokefalon','b','1176: II. Kılıç Arslan.','Malazgirt’ten yüz beş yıl sonra.'),
  ('⛵','Alanya tersanesi','c','1220’ler: Keykubad.','Limanlar ne zaman alındı?'),
  ('✝️','I. Haçlı Seferi Anadolu’da','a','1097: İznik ve Dorylaion.','İlk başkent ne zaman gitti?'),
  ('🐎','Kösedağ','c','1243.','Hangi sultanın oğlu?'),
  ('👑','Barbarossa Göksu’da','b','1190.','III. Haçlı Seferi.')),
 tani('Son iki soru',
  q3('Malazgirt, Miryokefalon, Kösedağ. Üçünde de kaybedenin **ortak** eksiği neydi?',dict(**KGD,a=kt(90,130,'1071',110,60,'#ddd3ea',z1=24),b=kt(240,130,'1176',110,60,'#ddd3ea',z1=24),c=kt(390,130,'1243',110,60,'#cfe0f0',z1=24)),['Keşif yapmadan ilerlemek','Askerinin karşıdakinden az olması','Kötü hava'],'Üçünde de kalabalık olan **kaybetti**: karşısındakinin yerini ve niyetini bilmeden dar ya da kötü bir yere yürüdü, içindeki çatlağı da görmedi.',['','Üçünde de daha kalabalıktılar.','İkisi yaz, biri eylül başı güzdü.']),
  q3('Selçuklu devleti 1308’de bitti ama Konya’da hayat sürdü. Sence bir devletten **en uzun** ne yaşar?',dict(**SAR,a=al(120),b=ob('dukkan',240,238,ad='HAN',c='#8a5a2a',s=.8),c=dict(kisi(370,238,kad=1,c='#b5643a'))),['Yollar, kurumlar, dil','Sınırlar ve bayraklar','Hanedanın soyu'],'Sınırları sekiz kez değişti. Ama kervan yolu bugün **karayolu**, vakıf hâlâ vakıf, Yunus’un dili bu cümlenin dili.',['','En çabuk değişen onlar.','Son şehzadelerin izi kaybolur.'])),tag='Yap')
