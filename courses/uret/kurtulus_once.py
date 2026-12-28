"""Kurtuluş Savaşı kursunun hızlı girişi: 1876–1918. Harita ve renkler Osmanlı'nın son yüzyılı kursundan; kurtulus-cumhuriyet.py kullanır."""
from osmanli1 import *
B0={k:BOLGE[k] for k in('cek','bag','rusya','avus','o1878','o1914')}
B0['c1876']=dict(ad='Osmanlı',lej='Doğrudan İstanbul’dan yönetilen',renk=OS,il=cik(OSK,'GRC GRNA SRB')+' LBY SAAS YEKU',x=33,y=39);B0['b1876']=dict(ad='bağlı',lej='Bağlı: kendi yöneticisi olan',renk=BG,il='SRB ROU EGY TUN MNE',x=28,y=27)
OH=harita(B0,DENIZ)
OY={k:Y[k] for k in 'istanbul selanik manastir resne edirne catalca luleburgaz trablus derne sarikamis canakkale suveys kut kudus medinec galicya mondros berlin'.split()}
OY.update(yerkur({
'sofya':('Sofya','Bulgaristan',42.70,23.32,'Eylül 1918','Müttefik Bulgaristan teslim olunca Almanya ile Osmanlı arasındaki yol kesildi.'),
'nablus':('Nablus','Filistin',32.22,35.26,'Eylül 1918','Üç Osmanlı ordusunun birkaç günde dağıldığı yer.'),
'halep':('Halep','Suriye',36.20,37.16,'Ekim 1918','Geri çekilen ordunun son durduğu yer. Kuzeyindeki hat aşağı yukarı bugünkü sınır oldu.'),
'odesa':('Odessa','Karadeniz',46.48,30.73,'29 Ekim 1914','Osmanlı bayraklı gemilerin top ateşine tuttuğu Rus limanlarından biri.')},'sofya nablus halep',''))
for k,g in(('mondros','osm-mondros'),):OY[k]['g']=g
_F=F
def F(b,g,*a,**k):
  r=_F(b,g,*a,**k);r['g']=r['g'].replace('osm-../','');return r
def sub(x,/,**k): return dict(kisi(x,238,**dict(dict(c='#6f7355',sapka='kalpak',yuz='duz'),**k)))
def sivil(x,/,**k): return fes(x,**dict(dict(c='#3a4a6a',yuz='duz'),**k))

# ───────── 1
eriyen=D('once-harita','Kırk yılda eriyen harita',7,
 A('Hikâye 1918’de başlamadı',
  T('Bu kursun ortasında İstanbul işgal edilecek, Ankara’da bir Meclis açılacak. Ama oradaki komutanlar, partiler ve korkular **önceki kırk yılda** yetişti. Yedi kısa derste oraya varıyoruz.',a=kt(80,130,'1876\nanayasa',120,80,'#e9e2d2',z1=18),b=kt(240,130,'1908\ndevrim',120,80,'#fff1cc',z1=18),c=kt(400,130,'1918\nişgal',120,80,'#f8ded8',z1=18),o=ob('ok',146,130,x2=174,y2=130,w=5),o2=ob('ok',306,130,x2=334,y2=130,w=5)),
  M('**1876**. Koyu renk İstanbul’dan yönetilen, açık renk kâğıt üstünde bağlı yerler. O yıl ilk **anayasa** ilan edildi, birkaç ay sonra ilk Meclis toplandı.',38,31,4700,bolge='c1876 b1876',lej='c1876 b1876',boladi=0,goster='istanbul'),
  M('**1878**. Rusya’yla savaş (93 Harbi) kaybedildi; Rus ordusu İstanbul’un dibine geldi. Sırbistan, Romanya, Bulgaristan, Kars, Kıbrıs gitti. Meclis de **kapatıldı**; otuz yıl açılmayacak.',39.5,31,3300,bolge='o1878',boladi=0,boya='BGR:#d9884a BGPL:#e8bd8a SRB:#4f9a8a SRNI:#4f9a8a ROU:#4f9a8a RODO:#4f9a8a TRKA:#7c8f63 GEBA:#7c8f63 BIH:#a08bb0 CYP:#7fa9c4',lejek='#c8963a=Osmanlı|#4f9a8a=ayrılanlar|#d9884a=Bulgaristan|#7c8f63=Rusya’ya|#a08bb0=Avusturya’ya',goster='istanbul')),
 B('kartlar','II. Abdülhamid’in otuz yılı',
  F('1876’da tahta çıktı, 1909’a kadar kaldı. Meclisi kapattı, ülkeyi **Yıldız Sarayı’ndan** telgrafla ve ihbar mektuplarıyla (jurnal) yönetti. Gazeteler sansürlüydü.','abdulhamid','Padişah','1876–1909'),
  F('Borç ödenemeyince 1881’de alacaklılar kendi idaresini kurdu: **Düyun-ı Umumiye**. Tuz, tütün, balık vergisini doğrudan onlar topladı.','duyun','Borç','1881'),
  ZZ('Okullar','Aynı yıllarda çok sayıda **okul** açıldı: harbiye, tıbbiye, mülkiye. Yani düzeni devirecek gençleri, düzenin kendi okulları yetiştirdi.',i='tersine etki',**ODA,a=sub(130,sapka='fes'),b=sivil(240,c='#2b2b30'),c=ob('belge',350,150,w=80,h=100,t='yasak\nkitap',z1=16)),
  F('Balkanlardan ve Kafkasya’dan her savaşta yüz binlerce Müslüman kaçıp geldi. 1919’da “**bir kez daha** sürülürüz” diye korkanların çoğu, bu göçmenlerin çocuklarıydı.','muhacir','Göçmenler','muhacir')),
 tani('Korku nereden geliyor?',
  q3('1890’larda **Harbiye’de** okuyan bir gençsin. Her sınıfta haritadan bir parça siliniyor. En çok ne istersin?',dict(**ODA,a=sub(150,sapka='fes',t='sen'),b=ob('belge',320,145,w=110,h=130,t='harita')),['Anayasa ve Meclis geri gelsin','Padişah daha sert yönetsin','Ordu dağıtılsın'],'O kuşağa göre erimenin nedeni **tek kişinin** yönetimiydi. Mustafa Kemal de Enver de bu sıralarda okudu.',['','Sarayın savunduğu buydu.','Savunmasız kalmak kimsenin planı değildi.']),
  q3('Vergiyi yabancı alacaklılar topluyor. Bu, **otuz yıl sonra** Lozan’da neyi pazarlık konusu yapacak?',dict(a=dict(k='resim',x=240,y=145,n='osm-duyun',w=360,cer=1)),['Borçları ve yabancı ayrıcalıklarını','Başkentin nerede olacağını','Hangi alfabenin kullanılacağını'],'Ankara, askerî zaferden sonra bile **ekonomik** bağımsızlık için aylarca masada kalacak. O dersi bu bina açıklıyor.',['','Buna Ankara kendi karar verdi.','O, 1928’in konusu.'])),tag='Öğren')

# ───────── 2
ittihat=D('once-ittihat','Gizli dernek',9,
 A('Gözü bağlı yemin',
  T('1889, İstanbul. Dört **tıp öğrencisi** okul bahçesinde gizli bir dernek kurdu: padişahı yeniden anayasaya bağlamak için. Sonradan adı **İttihat ve Terakki** oldu: “birlik ve ilerleme”.',**ODA,a=sivil(110,c='#2b2b30'),b=sivil(200,c='#3a3a42'),c=sivil(290,c='#2b2b30'),d=sivil(380,c='#3a3a42')),
  M('Asıl gücünü **Selanik’te** kazandı. Orada maaşı aylarca ödenmeyen genç subaylar ve postane memuru **Talat** gibi siviller vardı. Yeni üye gözü bağlı, silah ve Kur’an üstüne yemin ederdi.',41.2,23.4,1300,bolge='o1878',boladi=0,sec='selanik',goster='manastir resne istanbul'),
  F('Temmuz 1908: Resneli **Niyazi Bey** iki yüz adamla dağa çıktı, ardından binbaşı **Enver**. Üzerlerine yollanan birlikler ateş etmedi, katıldı. Selanik’ten Yıldız’a telgraf: “Anayasa ya da İstanbul’a yürürüz.”','niyazi')),
 B('zaman','On ay',
  F('Padişah boyun eğdi, anayasa geri geldi: **İkinci Meşrutiyet**. Sokaklarda imamla papaz kucaklaştı. Slogan: özgürlük, eşitlik, kardeşlik.','hurriyet','24 Temmuz 1908','1908'),
  M('Komşular beklemedi. Aynı hafta Avusturya **Bosna’yı** kattı, **Bulgaristan** bağımsız oldu, **Girit** Yunanistan’a katıldığını duyurdu.',41,22,2000,'Ekim 1908','Ekim',bolge='o1878',boladi=0,boya='BIH:#a08bb0 BGR:#d9884a BGPL:#d9884a GRKR:#4f86b0',yaz='Bosna@17.8,44.3|Bulgaristan@25.2,43.0|Girit@24.9,36.3'),
  F('İstanbul’da bir taburun askerleri “şeriat isteriz” diye ayaklandı: **31 Mart Olayı** (eski takvimle). Selanik’ten **Hareket Ordusu** geldi, bastırdı. Kurmayları arasında Mustafa Kemal de vardı.','m31','13 Nisan 1909','Nisan'),
  ZZ('27 Nisan 1909','Meclis II. Abdülhamid’i tahttan indirdi, Selanik’e yolladı. Yerine kardeşi **V. Mehmed Reşad** geçti: yaşlı, yumuşak ve artık **yetkisiz**.',i='yeni padişah',**ODA,a=sivil(150,c='#5a3a4a',sakal=1,t='V. Mehmed'),b=sub(330,t='subaylar'))),
 B('kartlar','Bu adları tut',
  F('**Enver**, 1881 doğumlu. Dağa çıkan binbaşı, 1908’in yıldızı. Cesur, sabırsız, Alman ordusuna hayran. 32 yaşında Savaş Bakanı olacak.','enver','Enver Bey','subay'),
  F('**Talat**, 1874 doğumlu. Selanik’te postane memuru. Derneğin örgütçüsü: herkesi tanır, sessizce ikna eder. İçişleri Bakanı, sonra sadrazam olacak.','talat','Talat Bey','sivil'),
  F('**Cemal**, 1872 doğumlu. Demiryolu denetiminde çalışırken örgütü istasyon istasyon yaydı. Donanma Bakanı ve Suriye’deki ordunun komutanı olacak.','cemal','Cemal Bey','subay'),
  F('**Mustafa Kemal** (solda), 1881, Selanik. Aynı derneğin üyesi, ama “ordu siyasetten çıksın” dediği için kenarda kaldı. Enver’le yıldızları **hiç barışmadı**.','derne','Mustafa Kemal','subay')),
 fms('Kim söyledi?','Cümleyi üçünden birine ver.',[('e','Enver'),('t','Talat'),('m','Mustafa Kemal')],
  ('⚔️','“Subay ya kışlada kalsın ya partide. İkisi birden olmaz.”','m','1909 kongresinde böyle konuştu. On yıl sonra kendi hareketinde de bunu **istedi**.','Kim kenara itilmişti?'),
  ('📮','“Ben subay değilim, ama telgrafları ben çekerim.”','t','Örgütün düğümü **haberleşmeydi**. Bu bilgi 1919’da Ankara’nın da işine yarayacak.','Postanede kim çalışıyordu?'),
  ('🏔️','“Dağa çıktık; padişah artık bizi dinlemek zorunda.”','e','Kartpostallarda “**hürriyet kahramanı**” diye satıldı. Şöhret, terfiden hızlı geldi.','1908’in yıldızı kimdi?'),
  ('🇩🇪','“En iyi ordu Almanların ordusu. Onlardan öğrenmeliyiz.”','e','1909’da Berlin’de askerî ataşe oldu. 1914’teki karar oradan **filizlendi**.','Kim Berlin’e gitti?')),tag='Yap')

# ───────── 3
balkan=D('once-balkan','İki savaş, bir sürgün',9,
 A('Çölde başladı',
  M('Eylül 1911: **İtalya**, Osmanlı’nın Afrika’daki son toprağına, Trablusgarp’a (Libya) saldırdı. Donanma zayıf, kara yolu İngiliz Mısır’ından geçiyor: ordu **gidemedi**.',35.5,20,3300,bolge='o1914',boladi=0,boya='LBY:#c8963a ITA:#7fa9c4',goster='derne istanbul',oklar='15.2,38.0 14.4,36.0 13.4,33.4:#2f5a8a:7',yaz='İtalya@12.6,42.6|Trablusgarp@15.5,29.5'),
  T('Enver, Mustafa Kemal ve başka genç subaylar kılık değiştirip gizlice geçti, yerel halkı örgütledi. İtalyanlar kıyıda kaldı. Sonra İstanbul’dan haber geldi: **evin kapısı** yanıyor.',yeni=1,**KIR,a=sub(150,sapka='sarik',sc='#e9dfc4',c='#c9b58a'),b=ob('mgdeve',330,238,s=.9))),
 dict(t='ghcephe',h='Trakya’da altı hafta',b='Ekim 1912: **Bulgaristan, Sırbistan, Yunanistan, Karadağ** birlikte saldırdı. Çizgi, Bulgar ordusunun vardığı yer.',en=41.4,boy=27.3,km=520,yon='b',alan='TRTR TUR BGPL BGRO GRBT',renk=['#c86a4a','#d3a24e'],adlar=['Bulgaristan','Osmanlı'],goster='edirne luleburgaz catalca istanbul',kare=[
  dict(t='Ekim 1912',b='Savaşın ilk günü. Sınır **Edirne’nin** hemen kuzeyinde.',p='28.1,42.6 28.0,42.0 27.2,42.1 26.6,41.95 26.1,41.75 25.8,41.4 25.2,41.25 24.6,41.4 24.4,40.4'),
  dict(t='Kasım 1912',b='**Çatalca**, İstanbul’a kırk kilometre. Top sesi şehirden duyuluyor. Edirne arkada kuşatılmış, dayanıyor.',p='28.75,42.4 28.45,41.55 28.4,41.2 28.4,40.95 28.0,40.6 27.3,40.45 26.7,40.35 26.2,40.2 25.6,39.8',ok='29.4,41.05 29.0,41.1 28.6,41.15:#7a1f18:6'),
  dict(t='Mayıs 1913',b='Edirne 155 gün sonra açlıktan düştü. Barış: sınır **Midye–Enez**, yani Edirne Bulgaristan’ın.',p='28.6,42.4 28.1,41.65 27.6,41.35 27.0,41.0 26.4,40.8 26.0,40.72 25.8,40.5 25.7,40.2 25.6,39.8'),
  dict(t='Temmuz 1913',b='Kazananlar birbirine girince Osmanlı ordusu Edirne’yi **geri aldı**. Bugünkü sınır o günlerden.',p='28.4,42.4 28.0,42.0 27.3,42.08 26.6,41.98 26.35,41.72 26.6,41.35 26.3,40.95 26.0,40.72 25.7,40.0',ok='28.1,41.2 27.4,41.45 26.75,41.65:#7a1f18:6')],
  tur=[dict(b='**İstanbul’dan top sesinin duyulduğu** kare.',kare=[1],ip='Çizginin başkente en yakın olduğu an.',ex='Çatalca. Tıpkı sekiz yıl sonra **Sakarya’da** olacağı gibi: son savunma hattı başkentin önünde.'),
       dict(b='Hükümeti deviren kavganın konusu olan şehrin **kaybedildiği** kare.',kare=[2],ip='Edirne hangi karede karşı tarafta kalıyor?',ex='Edirne. Bir sonraki ders bu şehir yüzünden basılan bir binayı anlatıyor.')]),
 A('Kaybın haritası',
  M('Arnavutluk, Makedonya, Batı Trakya, adalar ve **Selanik** gitti. Selanik hem 1908’in başladığı hem Mustafa Kemal’in doğduğu şehirdi. Avrupa’daki toprakların **beşte dördü** birkaç ayda bitti.',41.2,24,1500,bolge='o1914',boladi=0,boya='ALB:#b9a98a SRSA:#7f9a6a KOS:#7f9a6a MKD:#7f9a6a GRMK:#4f86b0 GREP:#4f86b0 GRKR:#4f86b0 GRAD:#4f86b0 GRC:#4f86b0 GRTE:#4f86b0 GRNA:#4f86b0 GRBT:#d9884a BGMK:#d9884a BGRO:#d9884a BGR:#d9884a BGPL:#d9884a SRB:#7f9a6a SRNI:#7f9a6a',yaz='Arnavutluk@19.4,41.0|Sırbistan@21.0,43.6|Yunanistan@22.0,39.2|Bulgaristan@25.2,43.0',goster='selanik istanbul'),
  T('**Dört yüz bin** kadar Müslüman Anadolu’ya göçtü. Subaylar arasında bir söz: “Artık çekilecek yer kalmadı.” Geriye **Anadolu** kalmıştı; Kurtuluş Savaşı’nın kadrosu bu bozgunda yaşlandı.',yeni=1,**KIR,a=ob('kzkagni',170,236,s=1.1),b=kisi(330,238,cins='k',c='#7a5a4a',sapka='esarp',yuz='uzgun'),c=kisi(400,238,boy='cocuk',c='#5a6a4a',yuz='uzgun'))),
 tani('Bozgunun dersi',
  q3('1912’de İttihatçı subay, muhalif subayın emrini **dinlemedi**. Ankara 1920’lerde bundan hangi kuralı çıkardı?',dict(**ODA,a=sub(150,sapka='fes',yuz='uzgun'),b=sub(330,sapka='fes',c='#5a6a7a',yuz='uzgun')),['Subay mebus olacaksa üniformayı bırakır','Subaylar parti kursun','Ordu Meclis’i yönetsin'],'1924’te komutan mebuslar ikisinden birini **seçmek** zorunda kaldı. Kökü burada.',['','Sorunun kendisi buydu.','1913’te denendi; sıradaki derste.']),
  q3('Nüfusun büyük bölümü artık **Müslüman**. Bu, devletin kendini anlatışını nasıl değiştirdi?',dict(m=dict(k='ghharita',x=240,y=145,en=38,boy=34,km=3000,bolge='o1914',boladi=0)),['Türkçülük ve İslamcılık güçlendi','Osmanlı kimliği herkesi birleştirdi','Balkanlardan vazgeçilmedi'],'Kalan Rum, Ermeni ve Arap nüfus için ise **belirsizlik** arttı. 1908’in “kardeşlik” kartpostalı dört yılda soldu.',['','Umut buydu, savaş bitirdi.','Asıl değişen, içerideki dil oldu.'])),tag='Yap')

# ───────── 4
baskin=D('once-baskin','Babıâli Baskını',9,
 A('Edirne verilecek mi?',
  T('Ocak 1913. İktidarda İttihatçılar **yok**; yaşlı sadrazam **Kâmil Paşa** var. Büyük devletler “Edirne’yi verin, barış olsun” diyor. Hükümet kabule yakın. Şehir ise hâlâ dayanıyor.',**ODA,a=sivil(130,sakal=1,sac='#e4e0d8',c='#3a3a42',t='Kâmil Paşa'),b=ob('belge',300,150,w=120,h=130,t='Edirne’yi\nverin',z1=19)),
  T('Hükümetin oturduğu binaya **Bâb-ı Âli**, “yüce kapı” denir. Bugün İstanbul Valiliği. Gülhane Parkı’nın karşısından yürüyüp önünden geçebilirsin.',yeni=1,**KIR,a=ob('banka',240,236,s=1.6,ad='BABIÂLİ',c='#b9a98a'))),
 B('adim','23 Ocak 1913, öğleden sonra',
  T('Perşembe. Bakanlar toplantıda; masadaki konu Edirne.',**KIR,a=ob('banka',240,236,s=1.5,ad='BABIÂLİ',c='#b9a98a')),
  ZZ('15.00 · Beyaz at','**Enver Bey** beyaz bir atla, yanında elli altmış kişiyle yokuştan iniyor. Hatip Ömer Naci bağırıyor: “Edirne’yi satıyorlar!” Kalabalık büyüyor; telgraf telleri **kesilmiş**.',**KIR,a=ob('at',130,238,s=1.1,c='#f4f0e8'),e=sub(205,t='Enver'),b=ob('kalabalik',350,238,n=11,w=16)),
  F('Muhafız taburu direnmiyor: komutanı önceden **ayarlanmış**. Fotoğraf: Ocak 1913’te aynı kapının önü.','babiali','15.20 · Kapı'),
  ZZ('15.30 · Silah sesi','Harbiye Nazırı **Nâzım Paşa** gürültüye çıkıyor: “Ne oluyor?” İttihatçı Yakup Cemil’in kurşunuyla ölüyor. İki yaver ve birkaç kişi daha vuruluyor.',**ODA,a=sub(150,sapka='fes',t='Nâzım Paşa',yuz='saskin'),b=ob('balon',160,80,t='Ne oluyor?'),c=yazi(350,150,'✕',60,K)),
  ZZ('15.45 · İstifa','Enver, sadrazam Kâmil Paşa’nın odasında: “Millet sizi istemiyor.” Paşa “cihet-i askeriyeden” gelen istek üzerine **istifasını** yazıyor.',**ODA,a=sub(130,t='Enver'),b=sivil(340,sakal=1,sac='#e4e0d8',c='#3a3a42',t='Kâmil Paşa'),c=ob('belge',240,170,w=60,h=76,t='istifa',z1=14)),
  ZZ('Akşam · Yeni hükümet','Sadrazam: **Mahmut Şevket Paşa**. İktidar artık İttihat ve Terakki’nin. Bütün iş üç saat sürdü.',**ODA,a=sub(240,sakal=1,sapka='fes',t='Mahmut Şevket Paşa')),giris=1),
 A('Baskından sonra',
  T('Edirne yine de **düştü**, martta. Haziranda yeni sadrazam arabasında vuruldu. Cevap sert oldu: muhalifler asıldı ya da sürüldü. Meclis vardı, seçim vardı; **rakip yoktu**.',a=kt(110,130,'mart\nEdirne düştü',160,90,'#f8ded8',z1=18),b=kt(290,130,'haziran\nsadrazam vuruldu',180,90,'#f8ded8',z1=18),c=yazi(420,140,'→',40,K)),
  T('Temmuzda Edirne geri alınınca Enver bir kez daha **kahraman** oldu. 1914 başında Savaş Bakanı, padişahın yeğeniyle evli ve paşaydı: 32 yaşında. Ülkeyi artık fiilen üç kişi yönetiyordu: **Enver, Talat, Cemal**.',yeni=1,**ODA,a=sub(110,t='Enver'),b=sivil(240,t='Talat'),c=sub(370,sakal=1,sapka='fes',t='Cemal'))),
 tani('Bir baskının bedeli',
  q3('İttihatçılar 1908’de “**anayasa ve Meclis**” diye dağa çıkmıştı. 1913’te ne yapmış oldular?',dict(a=dict(k='resim',x=240,y=145,n='osm-babiali',w=360,cer=1)),['Hükümeti Meclis’e sormadan devirdiler','Yapılan ilk serbest seçimi kazanıp geldiler','Padişahın emrini uyguladılar'],'Amaç Edirne’ydi, araç **silah**. Araç kaldı: 1914’te savaş kararı da Meclis’e sorulmayacak.',['','Seçim yapılmadı.','Padişah istifayı önüne gelince öğrendi.']),
  q3('“Baskın olmasa Edirne verilecekti” diyen de var, “baskın bir **darbeydi**” diyen de. İkisi aynı anda doğru olabilir mi?',dict(a=kt(125,130,'amaç:\nEdirne',180,100,'#d9f0dd',z1=22),b=kt(355,130,'yöntem:\nsilah',180,100,'#f8ded8',z1=22)),['Evet: biri amaç, öbürü yöntem','Hayır, ikisinden biri yalan olmalı','Hayır, Edirne konusu uydurmaydı'],'Tarihte sık olur. Sorulacak iki soru var: **ne istediler**, **nasıl** aldılar?',['','İkisinin de belgesi var.','O gün herkesin konuştuğu konuydu.'])),tag='Öğren')

# ───────── 5
giris=D('once-savas','Savaşa nasıl girildi?',10,
 A('Yalnız bir ülke',
  T('1914 yazı. Avrupa iki bloğa ayrılmış. Osmanlı’nın hazinesi boş, müttefiki yok. En büyük korku: **Rusya** Boğazlar’ı ister. Ve Rusya, İngiltere ile Fransa’nın dostu.',a=kt(125,130,'İtilaf\nİngiltere, Fransa,\nRusya',200,120,'#dfe6f2',z1=20),b=kt(355,130,'İttifak\nAlmanya,\nAvusturya',200,120,'#f6e0d6',z1=20)),
  T('Cemal Paşa Paris’e gidip ittifak önerdi: **kibarca** geri çevrildi. Talat Rusya’ya gitti: aynısı. İttihatçı önderlerin çoğuna göre geriye tek kapı kalmıştı: **Berlin**.',yeni=1,**ODA,a=sub(120,sakal=1,sapka='fes',t='Cemal'),b=ob('belge',240,150,w=80,h=100,t='hayır',z1=20),c=sivil(360,t='Talat'))),
 B('zaman','Yüz gün',
  ZZ('2 Ağustos','Almanya ile **gizli ittifak**. Sadrazam Said Halim Paşa’nın yalısında imzalandı. Enver ve Talat biliyordu; bakanların çoğu, Cemal bile, **sonradan** öğrendi.',i='gizli imza',**ODA,a=sub(120,t='Enver'),b=ob('belge',240,150,w=80,h=100,t='gizli',z1=20,muhur=1),c=sivil(360,sakal=1,t='Said Halim')),
  ZZ('3 Ağustos','İngiltere, parası bağışlarla ödenmiş iki Osmanlı savaş gemisine **el koydu**. Halk öfkelendi: kadınlar o gemi için bileziğini vermişti.',i='iki gemi gitti',**derin(170),g1=ob('gemi',140,226,yelken=0,s=1.2),g2=ob('gemi',330,226,yelken=0,s=1.2),x=ob('carpi',240,120,w=34)),
  F('İngilizlerden kaçan iki Alman gemisi Çanakkale’den içeri alındı. “Satın aldık” dendi; adları **Yavuz** ve **Midilli** oldu, Alman denizcilere fes giydirildi.','../bds-yavuz','10 Ağustos','iki gemi geldi'),
  ZZ('9 Eylül','Hükümet **kapitülasyonları** kaldırdı: yabancıların vergi ve mahkeme ayrıcalıkları. Sokaklar bayram yaptı. Almanya bile kızdı.',i='ayrıcalıklar',a=ob('belge',240,140,w=170,h=170,t='kapitülasyon',z1=20),x=ob('carpi',240,160,w=44)),
  ZZ('Ekim','Berlin’den trenle **iki milyon altın lira** geldi. Enver, Alman amiral Souchon’a gizli emri verdi: Karadeniz’e çık.',i='altın',**ODA,a=ob('para',150,236,n=26),b=sub(330,t='Enver')),
  M('Yavuz ve öbür gemiler Osmanlı bayrağıyla **Rus limanlarını** topa tuttu. Bakanların çoğu haberi sonradan aldı; dördü istifa etti. Birkaç gün içinde Rusya, İngiltere ve Fransa savaş ilan etti.',43.8,31.5,1700,'29 Ekim','top sesi',goster='istanbul odesa',oklar='29.2,41.4 30.4,43.5 30.7,46.1:#b5302a:6|29.4,41.4 31.5,43 33.3,44.4:#b5302a:6',yaz='Sivastopol@33.6,44.9',bolge='o1914 rusya',boladi=0)),
 fms('29 Ekim sabahı kim biliyordu?','Gemiler ateş açmadan önce plandan kimin haberi vardı?',[('b','Biliyordu'),('h','Bilmiyordu')],
  ('🪖','Savaş Bakanı Enver Paşa','b','Emri yazan oydu.','Emri kim verdi?'),
  ('⚓','Alman amiral Souchon','b','Gemilerin **komutanı** hâlâ oydu.','Gemiyi kim yönetiyordu?'),
  ('🏛️','Meclis','h','Tatildeydi; kararı **aylar sonra**, olmuş bitmiş onayladı.','Toplantıda mıydı?'),
  ('📜','Sadrazam Said Halim Paşa','h','İstifa etmek istedi, vazgeçirdiler. Hükümetin başı, savaşa girildiğini sonradan öğrendi.','Kim istifa etmek istedi?'),
  ('👑','Padişah V. Mehmed Reşad','h','Yine de iki hafta sonra **cihat** çağrısı onun adıyla okundu.','Yetkisi kalmış mıydı?')),
 tani('Başka yol var mıydı?',
  q3('Tarihçiler “**tarafsız kalınabilir miydi?**” sorusunda nasıl ayrılıyor?',dict(**ODA,a=sivil(130),b=sivil(350,c='#5a3a4a'),c=kt(240,100,'?',80,70,z1=40)),['İki ayrı görüş var, uzlaşma yok','Hepsi savaşa girmeyi doğru bulur','Hepsi savaşa girmeyi yanlış bulur'],'Kimi “zaman **kazanılırdı**” der, kimi “Rusya yine Boğazlar’ı alırdı”. Tartışılmayan: kararın **birkaç kişi** arasında, gizlice verildiği.',['','Tek görüş yok.','Tek görüş yok.']),
  q3('1921’de Ankara’daki Meclis, ordunun başına geçen Mustafa Kemal’e yetkiyi bile yalnız **üç aylığına** ve oylayarak verdi. Neden?',dict(**ODA,a=ob('kalabalik',240,238,n=16,w=20)),['1914’ün bedelini unutmamışlardı','Avrupa devletleri öyle istemişti','Telgraf bozuktu'],'Mebusların çoğu o savaşta oğul ya da kardeş kaybetmişti. Yetki her uzatılışta yeniden **tartışıldı**.',['','Avrupa o Meclis’i tanımıyordu bile.','Tersine, telgraf en güçlü yanlarıydı.'])),tag='Yap')

# ───────── 6
dort=D('once-cepheler','Dört yıl, yedi cephe',10,
 gez('Cepheleri dolaş','Üç milyona yakın kişi askere alındı. Yedi noktaya dokun, sonra soruları bul.',36.5,34.5,4300,'canakkale sarikamis suveys kut kudus medinec galicya',[
  ('Aralık 1914: Enver Paşa’nın planıyla, karda dağları aşarken on binlerce askerin **donduğu** yer.','sarikamis','Enver ordunun başındaydı; yenilgiden sonra İstanbul’a döndü ve gazetelere yazdırmadı.','Doğuda, Kars’ın yanında.'),
  ('1915: bir donanmanın ve bir ordunun **geçemediği** boğaz. Yarbay Mustafa Kemal’in adını duyurduğu yer.','canakkale','İki yandan yüz binlerce ölü ve yaralı. 1919’da insanların onu dinlemesinin nedeni biraz da **bu**.','İstanbul’un kapısı.'),
  ('1916: kuşatılan 13 bin kişilik İngiliz-Hint birliğinin **teslim olduğu** kasaba.','kut','Kutülamare. Ertesi yıl İngilizler Bağdat’ı aldı.','Dicle kıyısında, Irak’ta.')],bolge='o1914',boladi=0),
 B('kartlar','Çanakkale, üç bakış',
  F('18 Mart 1915: müttefik donanması boğazı zorladı. Gece gizlice döşenen **26 mayın** ve topçular üç zırhlıyı batırdı. Donanma bir daha denemedi.','../bds-nusret','Deniz','18 Mart'),
  F('25 Nisan: karaya çıktılar. Mustafa Kemal, emir beklemeden alayını **Conkbayırı’na** sürdü. Sekiz ay sonra müttefikler sessizce çekildi.','../bds-anzak','Kara','25 Nisan'),
  F('İki tarafta toplam **yüz binden çok** ölü, kat kat fazla yaralı ve hasta. İstanbul’daki bazı liselerin o yıl **mezunu olmadı**.','../bds-abide','Bedel','1915–16')),
 B('kartlar','Cephenin arkasında',
  ZZ('1915','Hükümet, Rus ordusuyla iş birliği yapıldığı gerekçesiyle Anadolu’daki **Ermenileri** Suriye’ye sürme kararı aldı. Yüz binlerce insan yolda ve sürgünde öldü. Birçok ülke ve tarihçi bunu **soykırım** sayar; Türkiye bu tanımı reddeder, savaş koşullarını ve karşılıklı ölümleri vurgular.',i='tehcir',a=kt(240,130,'1915',200,100,'#e9e2d2',z1=44)),
  M('1916: Mekke Şerifi **Hüseyin**, İngilizlerin krallık sözüne güvenip ayaklandı. Aynı yıl İngiltere ve Fransa aynı toprakları **gizlice** bölüşmüştü: Sykes–Picot.',30,38.5,2500,'Gizli harita','1916',bolge='o1914',boladi=0,boya='SYR:#7fa9c4 LBN:#7fa9c4 IRQ:#d99a8a JOR:#d99a8a',goster='medinec',lejek='#7fa9c4=Fransa’ya ayrılan|#d99a8a=İngiltere’ye ayrılan'),
  ZZ('Açlık','Tarlada kadınlar ve çocuklar. Kâğıt para dört yılda değerinin **dörtte üçünden** çoğunu yitirdi. Askerin yarısından çoğu kurşundan değil **hastalıktan** öldü.',i='ekmek ve tifüs',**KIR,a=kisi(150,238,cins='k',c='#8a5a4a',sapka='esarp',yuz='uzgun'),b=kisi(240,238,boy='cocuk',c='#5a6a4a',yuz='uzgun'),c=ob('ekmek',360,236)),
  ZZ('1917','Rusya’da **devrim** oldu, Rus ordusu dağıldı. Doğu cephesi bir anda boşaldı. Yeni yönetim gizli paylaşım haritalarını gazetede yayımladı.',i='Rusya çıkıyor',a=ob('gazete',240,145,ust='1917',t='Gizli\nantlaşmalar',w=190,h=130,z1=24))),
 tani('Bağlantıyı kur',
  q3('1919’da halk neden **Mustafa Kemal’e** kulak verdi, Enver’e değil?',dict(a=dict(k='resim',x=240,y=145,n='bds-anzak',w=360,cer=1)),['Biri Çanakkale’yle, öbürü Sarıkamış’la anılıyordu','Biri saraydandı, öbürü değildi','İkisi de tanınmıyordu'],'Enver ayrıca **ülkeden kaçmıştı**. Mustafa Kemal ise yenilgi günlerinde ordusunun başındaydı.',['','Saraya damat olan Enver’di.','İkisi de çok ünlüydü.']),
  q3('Rusya’nın savaştan çıkması, 1920’de **Ankara’nın** işine nasıl yarayacak?',dict(m=dict(k='ghharita',x=240,y=145,en=42,boy=38,km=2600,bolge='o1914 rusya',boladi=0,goster='istanbul sarikamis')),['Yeni Rusya silah ve altın yollayacak','Rus ordusu Anadolu’yu koruyacak','Hiçbir etkisi olmayacak'],'Ortak düşman: İngiltere. Eski düşmanın altını, İnebolu’dan **kağnılarla** cepheye taşınacak; iki bölüm sonra o yolu sen kuracaksın.',['','Asker değil, malzeme geldi.','Tam tersine, belirleyici oldu.'])),tag='Yap')

# ───────── 7
cokus=D('once-cokus','Bir gecede kaçanlar',8,
 A('Eylül 1918',
  M('**Filistin**: İngiliz ordusu Nablus önünde hattı yardı; üç Osmanlı ordusu birkaç günde dağıldı. Geri çekilen birlikleri **Halep’in kuzeyinde** Mustafa Kemal Paşa toparladı.',34.2,37,1300,bolge='o1914',boladi=0,sec='nablus',goster='halep kudus',oklar='34.9,32.2 35.6,33.4 36.6,35.2:#b5302a:7'),
  M('Aynı ay **Bulgaristan** teslim oldu. Almanya’dan gelen trenin, cephanenin, kömürün yolu kesildi. İstanbul’un batısında ordu yok. Savaş orada bitti.',42.5,24,2400,bolge='o1914',boladi=0,boya='BGR:#b9b2a2 BGPL:#b9b2a2 BGRO:#b9b2a2',sec='sofya',goster='berlin istanbul',cizgi='13.4,52.5 16.4,48.2 20.5,44.8 23.3,42.7:#6a6a5a:5:1'),
  F('Talat Paşa hükümeti çekildi. **30 Ekim 1918**: Limni adasının Mondros limanında, bir İngiliz savaş gemisinde ateşkes. Osmanlı’da yedi yüz binden çok asker ölmüştü.','mondros')),
 B('zaman','Üç paşanın sonu',
  ZZ('1–2 Kasım 1918, gece','**Enver, Talat, Cemal** ve birkaç kişi, bir Alman torpidobotuyla Karadeniz’e çıktı. Parti kendini kapattı. Ertesi sabah gazeteler sordu: “**Nerede bunlar?**”',i='kaçış',**GECE,a=ob('gemi',240,236,yelken=0,s=1.4,c='#3a424c')),
  F('**Talat** Berlin’de yaşadı. 1921’de sokakta, ailesini 1915’te yitirmiş bir Ermeni genci tarafından vuruldu. İstanbul’daki mahkeme onu daha önce **gıyabında** ölüme mahkûm etmişti.','talat','1921, Berlin','Talat'),
  F('**Cemal** Berlin’den Afganistan’a geçti, oranın ordusunu eğitti. 1922’de Tiflis’te sokakta vuruldu.','cemal','1922, Tiflis','Cemal'),
  F('**Enver** Moskova’ya, oradan Orta Asya’ya gitti. 1921’de Sakarya günlerinde Anadolu’ya geçmek için **sınırda bekledi**; Ankara izin vermedi. 1922’de Kızıl Ordu’yla çarpışırken öldü.','enver','1922, Orta Asya','Enver')),
 dict(t='order',q='Hangisi önce? Eskiden yeniye sırala.',items=['93 Harbi, Meclis kapanıyor','İkinci Meşrutiyet','Babıâli Baskını','Yavuz Karadeniz’de','Çanakkale','Mondros'],ex='1878, 1908, 1913, 1914, 1915, 1918. Her biri bir sonrakinin **kapısını** açtı.'),
 fms('Mirasta ne vardı?','1918’de geriye kalanlar. 1919’da direnenlerin işine **yaradı mı**, onlara **yük mü** oldu?',[('y','Yaradı'),('k','Yük oldu')],
  ('📡','Ülkeyi saran telgraf ağı ve tellerin başındaki memurlar','y','Kongre çağrıları, mitingler, emirler **telgrafla** gidecek.','Sivas’a çağrı nasıl yayıldı?'),
  ('🎖️','On yıldır savaşan tecrübeli subaylar','y','Trablus, Balkan, Çanakkale: hepsi aynı kadro.','Orduyu kim kuracak?'),
  ('🏷️','“Bunlar yine İttihatçı” kuşkusu','k','Sivas’ta delegeler partiyi diriltmeyeceklerine **yemin** etti.','Halk yeni bir savaş istiyor muydu?'),
  ('🗄️','İttihatçıların bazı şehirlerde sakladığı silahlar','y','Karakol adlı gizli örgüt bunları Anadolu’ya **kaçırdı**.','Ateşkes silahları nereye topluyordu?'),
  ('🥀','Tükenmiş köyler, hasta askerler, değersiz para','k','Ordu kurmanın en zor yanı top değil, **bezmiş** insanlardı. Yüz binlerce kaçak vardı.','On yıl savaştan sonra kim gönüllü olur?')),
 tani('Kapıda',
  q3('13 Kasım 1918. Düşman gemileri Boğaz’a girerken cepheden dönen bir general, küçük bir teknede bekletiliyor. Yanındakine ne der?',dict(**derin(150),g1=ob('gemi',110,206,yelken=0,s=1.2,c='#5a626c'),g2=ob('gemi',370,206,yelken=0,s=1.2,c='#5a626c'),a=sub(240,s=.8)),['“Geldikleri gibi giderler”','“Artık yapacak bir şey yok”','“Berlin’e gidelim”'],'Mustafa Kemal’in yaverine söylediği anlatılır. Şimdi asıl hikâye başlıyor: gemiler demirledi, ülke **silahsız**.',['','O gün çok kişi böyle düşünüyordu.','Oraya gidenler çoktan gitmişti.']),
  q3('Yönetim değişti, ama şu soru kaldı: “Kararı **kim** verecek?” Son kırk yıl nasıl cevaplamıştı?',dict(a=kt(90,130,'1878\npadişah',130,80,'#e9e2d2',z1=18),b=kt(240,130,'1913\nüç kişi',130,80,'#fff1cc',z1=18),c=kt(390,130,'1918\ngalipler',130,80,'#f8ded8',z1=18)),['Padişah, sonra bir parti, sonra galipler','Hep seçilmiş Meclis','Hep halk oylaması'],'Bir buçuk yıl sonra Ankara’da duvara yeni bir cevap yazılacak: “**Egemenlik kayıtsız şartsız milletindir**.”',['','Meclis otuz yıl kapalıydı.','Hiç yapılmadı.'])),tag='Öğren')
ONCE=[eriyen,ittihat,balkan,baskin,giris,dort,cokus]
