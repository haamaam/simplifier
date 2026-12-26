"""Türkiye'yi tanı kursunun yerleri: id: (ad, bağlı olduğu il, bölge, enlem, boylam, ne, neden bilinir, nasıl gidilir)
Konumlar GeoNames ile denetlenir: python -X utf8 turkiye_yerler.py <TR.txt>"""
BOLGE=dict(
 mar=dict(ad='MARMARA',uzun='Marmara',renk='#d98a4a',il='34 59 39 22 17 10 16 77 41 54 11',x=28.3,y=40.35),
 ege=dict(ad='EGE',uzun='Ege',renk='#5b9bd0',il='35 45 09 48 20 64 43 03',x=28.7,y=38.35),
 akd=dict(ad='AKDENİZ',uzun='Akdeniz',renk='#e0b43a',il='07 15 32 33 01 80 31 46',x=32.3,y=36.75),
 ica=dict(ad='İÇ ANADOLU',uzun='İç Anadolu',renk='#c9a07a',il='06 26 42 70 68 51 50 40 71 18 66 58 38',x=33.4,y=39.0),
 kar=dict(ad='KARADENİZ',uzun='Karadeniz',renk='#57a773',il='14 81 67 74 78 37 57 55 05 19 60 52 28 61 29 69 53 08',x=35.6,y=41.05),
 dog=dict(ad='DOĞU ANADOLU',uzun='Doğu Anadolu',renk='#9b83c4',il='25 24 62 23 44 12 49 13 65 30 04 76 36 75',x=41.6,y=39.2),
 gun=dict(ad='GÜNEYDOĞU',uzun='Güneydoğu Anadolu',renk='#d0705f',il='27 79 63 02 21 47 72 56 73',x=39.6,y=37.55))
IL={'01':'Adana','02':'Adıyaman','03':'Afyonkarahisar','04':'Ağrı','05':'Amasya','06':'Ankara','07':'Antalya','08':'Artvin','09':'Aydın','10':'Balıkesir','11':'Bilecik','12':'Bingöl','13':'Bitlis','14':'Bolu','15':'Burdur','16':'Bursa','17':'Çanakkale','18':'Çankırı','19':'Çorum','20':'Denizli','21':'Diyarbakır','22':'Edirne','23':'Elazığ','24':'Erzincan','25':'Erzurum','26':'Eskişehir','27':'Gaziantep','28':'Giresun','29':'Gümüşhane','30':'Hakkâri','31':'Hatay','32':'Isparta','33':'Mersin','34':'İstanbul','35':'İzmir','36':'Kars','37':'Kastamonu','38':'Kayseri','39':'Kırklareli','40':'Kırşehir','41':'Kocaeli','42':'Konya','43':'Kütahya','44':'Malatya','45':'Manisa','46':'Kahramanmaraş','47':'Mardin','48':'Muğla','49':'Muş','50':'Nevşehir','51':'Niğde','52':'Ordu','53':'Rize','54':'Sakarya','55':'Samsun','56':'Siirt','57':'Sinop','58':'Sivas','59':'Tekirdağ','60':'Tokat','61':'Trabzon','62':'Tunceli','63':'Şanlıurfa','64':'Uşak','65':'Van','66':'Yozgat','67':'Zonguldak','68':'Aksaray','69':'Bayburt','70':'Karaman','71':'Kırıkkale','72':'Batman','73':'Şırnak','74':'Bartın','75':'Ardahan','76':'Iğdır','77':'Yalova','78':'Karabük','79':'Kilis','80':'Osmaniye','81':'Düzce'}
Y={
# ── Marmara
'istanbul':('İstanbul','İstanbul','mar',41.0138,28.9497,'en kalabalık şehir','İki kıtaya yayılan, nüfusun neredeyse **beşte birinin** yaşadığı şehir. Türkiye’nin yolları, uçakları ve parası burada düğümlenir.','Her yerden uçak. Ankara’dan hızlı trenle 4 saat 30 dakika kadar.'),
'edirne':('Edirne','Edirne','mar',41.6772,26.5557,'Avrupa kapısı','Bulgaristan ve Yunanistan sınırında. İstanbul’dan önce Osmanlı’nın başkentiydi; Mimar Sinan’ın **Selimiye Camii** burada. Yemeği tava ciğeri.','İstanbul’dan O-3 otoyoluyla 2,5 saat. Bulgaristan’a **Kapıkule** kapısından geçilir.'),
'kirklareli':('Kırklareli','Kırklareli','mar',41.7351,27.2252,'Trakya’nın kuzeyi','Istranca ormanları ve üzüm bağları. **İğneada** kıyısında, suyun içinde büyüyen longoz ormanı var.','İstanbul’dan arabayla 2,5–3 saat.'),
'tekirdag':('Tekirdağ','Tekirdağ','mar',40.9781,27.5117,'köfte ve ayçiçeği','Marmara kıyısında liman şehri. Çevresi ayçiçeği tarlası. **Tekirdağ köftesi** ve bağlarıyla bilinir.','İstanbul’dan sahil yoluyla 2 saat.'),
'canakkale':('Çanakkale','Çanakkale','mar',40.1467,26.4086,'boğazın şehri','İkinci boğaz burada. 1915’te deniz ve kara savaşı yaşandı; şehitlikler karşı kıyıda, **Gelibolu Yarımadası’nda**. Truva da 30 km güneyde.','İstanbul’dan arabayla 4 saat; boğaz 2022’de açılan **1915 Çanakkale Köprüsü’yle** geçilir.'),
'gelibolu':('Gelibolu şehitlikleri','Çanakkale','mar',40.2340,26.2800,'1915’in savaş alanı','Conkbayırı, Anzak Koyu, 57. Alay şehitliği. Türk, Anzak, İngiliz ve Fransız mezarlıkları **aynı yarımadada**.','Çanakkale’den Eceabat’a feribot, sonra araba ya da tur.'),
'truva':('Truva','Çanakkale','mar',39.9573,26.2386,'destanın şehri','Homeros’un anlattığı kuşatmanın geçtiği yer sayılır. Aynı tepede **dokuz şehir** üst üste kuruldu. Yanında çağdaş bir müze var.','Çanakkale’den minibüsle yarım saat.'),
'bozcaada':('Bozcaada','Çanakkale','mar',39.8350,26.0700,'bağ ve kale adası','Türkiye’nin iki büyük Ege adasından küçüğü. Kalesi, bağları ve taş sokakları var. Büyüğü, kuzeydeki **Gökçeada**.','Çanakkale’nin **Geyikli** iskelesinden feribot, yarım saat.'),
'bursa':('Bursa','Bursa','mar',40.1826,29.0665,'Osmanlı’nın ilk büyük başkenti','Uludağ’ın eteğinde. İpek, hanlar, **otomobil fabrikaları** ve İskender kebabı. İlk padişahların türbeleri burada.','İstanbul’dan Osmangazi Köprüsü üstünden arabayla 2 saat ya da Mudanya’ya deniz otobüsü.'),
'uludag':('Uludağ','Bursa','mar',40.0700,29.2215,'kayak dağı','Marmara Bölgesi’nin en yüksek dağı, **2.543 metre**. Türkiye’nin en eski kayak merkezlerinden.','Bursa’dan teleferik ya da araba.'),
'iznik':('İznik','Bursa','mar',40.4286,29.7211,'çininin şehri','Göl kıyısında, surları duran küçük bir ilçe. Osmanlı camilerini süsleyen **mavi çiniler** burada yapılırdı.','Bursa’dan ya da Yalova’dan 1–1,5 saat.'),
'yalova':('Yalova','Yalova','mar',40.6550,29.2769,'kaplıca ve feribot','Türkiye’nin **yüzölçümü en küçük** ili. İzmit Körfezi’nin güney kıyısı; termal suları ünlü.','İstanbul Yenikapı ve Pendik’ten feribot.'),
'kocaeli':('İzmit (Kocaeli)','Kocaeli','mar',40.7654,29.9408,'sanayi körfezi','İlin adı Kocaeli, merkezinin adı **İzmit**. Otomobil, kimya ve rafineri tesisleri. Tatlısı pişmaniye.','İstanbul’dan arabayla 1–1,5 saat.'),
'sakarya':('Adapazarı (Sakarya)','Sakarya','mar',40.7569,30.3780,'yolların geçtiği ova','İlin adı Sakarya, merkezi **Adapazarı**. İstanbul–Ankara yolu buradan geçer. Güneyinde Sapanca Gölü.','İstanbul’dan arabayla 2 saat; hızlı tren Arifiye’de durur.'),
'balikesir':('Balıkesir','Balıkesir','mar',39.6484,27.8826,'iki denizli il','Hem Marmara’ya hem Ege’ye kıyısı var. Ayvalık, Edremit, Erdek, Bandırma **hep buraya bağlı**.','İstanbul’dan O-5 otoyoluyla 3,5 saat.'),
'ayvalik':('Ayvalık','Balıkesir','mar',39.3191,26.6954,'zeytinyağı kasabası','Taş evler, zeytinyağı fabrikaları, tost. Köprüyle bağlı **Cunda** adası. Ege kıyısında ama ili Balıkesir.','İzmir’den 2 saat. Karşısındaki Yunan adası Midilli’ye feribot var.'),
'bilecik':('Bilecik','Bilecik','mar',40.1419,29.9793,'Osmanlı’nın doğduğu yer','Osmanlı Beyliği bu çevrede, **Söğüt’te** kuruldu. Ertuğrul Gazi’nin türbesi orada.','İstanbul–Ankara hızlı treni Bilecik’te durur.'),
# ── Ege
'izmir':('İzmir','İzmir','ege',38.4189,27.1287,'Ege’nin büyük şehri','Üçüncü kalabalık şehir. Kordon’da yürüyüş, Kemeraltı Çarşısı, boyoz ve **kumru**. Ege’nin limanı.','İstanbul’dan O-5 otoyoluyla 3,5–4 saat ya da uçakla 1 saat.'),
'cesme':('Çeşme ve Alaçatı','İzmir','ege',38.3228,26.3064,'rüzgâr ve taş evler','Yarımadanın ucu. **Alaçatı** taş evleri ve rüzgâr sörfüyle, Çeşme kalesi ve ılıcalarıyla bilinir.','İzmir’den O-32 otoyoluyla 1 saat.'),
'efes':('Efes ve Selçuk','İzmir','ege',37.9395,27.3417,'antik liman kenti','Roma çağında yüz binden çok insanın yaşadığı düşünülen şehir. **Celsus Kütüphanesi’nin** yüzü ayakta. Yanındaki ilçe Selçuk.','İzmir’den trenle ya da arabayla 1–1,5 saat.'),
'bergama':('Bergama','İzmir','ege',39.1200,27.1800,'dik tiyatro, parşömen','Antik Pergamon. Tepeden sarkan çok dik bir tiyatrosu var. **Parşömen** adı bu şehirden gelir.','İzmir’den 1,5–2 saat.'),
'manisa':('Manisa','Manisa','ege',38.6191,27.4289,'şehzadeler şehri','Osmanlı şehzadeleri burada yöneticilik öğrenirdi. Ovası **çekirdeksiz üzüm** bağı. Baharatlı mesir macunu her bahar saçılır.','İzmir’den 45 dakika.'),
'sardes':('Sardes','Manisa','ege',38.4886,28.0400,'ilk para','Lidya’nın başkenti. Bilinen **ilk madeni paralar** bu ülkede basıldı. Zenginliğiyle dillere düşen Karun, yani Kroisos, buranın kralıydı.','İzmir’den 1,5 saat, Salihli yakını.'),
'kusadasi':('Kuşadası','Aydın','ege',37.8579,27.2610,'yolcu gemisi limanı','Efes’e gelen gemi yolcularının indiği liman. Güneyinde **Dilek Yarımadası** millî parkı.','İzmir’den 1,5 saat.'),
'aydin':('Aydın','Aydın','ege',37.8450,27.8396,'incir ovası','Büyük Menderes Ovası. Dünyada satılan **kuru incirin** yaklaşık yarısı Türkiye’den, çoğu bu çevreden çıkar.','İzmir’den O-31 otoyoluyla 1,5 saat.'),
'denizli':('Denizli','Denizli','ege',37.7765,29.0864,'havlu ve horoz','Dokuma şehri: havlu, bornoz. Uzun öten **Denizli horozu** simgesidir. Pamukkale’nin kapısı.','İzmir’den 2,5–3 saat.'),
'pamukkale':('Pamukkale','Denizli','ege',37.9204,29.1212,'beyaz teraslar','Sıcak su kireç bırakır, kireç beyaz basamaklar oluşturur. Üstünde antik **Hierapolis**.','Denizli’den minibüsle yarım saat.'),
'mugla':('Muğla','Muğla','ege',37.2153,28.3636,'kıyısı en uzun il','Bodrum, Marmaris, Fethiye, Datça, Dalyan **hepsi Muğla’da**. Merkezi ise denizden içeride, sakin.','İki havalimanı: kuzeyde Milas–Bodrum, güneyde **Dalaman**.'),
'bodrum':('Bodrum','Muğla','ege',37.0344,27.4305,'beyaz evler, kale','Beyaz evli yarımada. Kalesindeki **Sualtı Arkeoloji Müzesi** batık gemileri sergiler. Antik adı Halikarnas.','Milas–Bodrum Havalimanı’ndan 40 dakika.'),
'marmaris':('Marmaris','Muğla','ege',36.8550,28.2742,'çamlı koy','Çam ormanının denize indiği, tepelerle çevrili koy. **Datça** yarımadasına buradan gidilir.','Dalaman Havalimanı’ndan 1,5 saat.'),
'datca':('Datça','Muğla','ege',36.7280,27.6860,'uzun ince yarımada','Bademi, balı, rüzgârı. Ucundaki **Knidos** antik kentinde Ege ile Akdeniz buluşur.','Marmaris’ten virajlı yolla 1,5 saat ya da Bodrum’dan feribot.'),
'dalyan':('Dalyan','Muğla','ege',36.8340,28.6430,'kaplumbağa kumsalı','Kaya mezarlarının altından tekneyle geçilir, **İztuzu** kumsalına varılır. Caretta kaplumbağaları orada yumurtlar.','Dalaman Havalimanı’ndan yarım saat.'),
'fethiye':('Fethiye ve Ölüdeniz','Muğla','ege',36.6219,29.1164,'lagün ve yamaç paraşütü','**Ölüdeniz** lagünü, Babadağ’dan yamaç paraşütü, boş Rum köyü Kayaköy. Likya Yolu yürüyüşü buradan başlar.','Dalaman Havalimanı’ndan 45 dakika.'),
'usak':('Uşak','Uşak','ege',38.6823,29.4082,'halı ve kanyon','Uşak halıları yüzyıllarca Avrupa saraylarına gitti. **Ulubey Kanyonu’na** cam terastan bakılır.','İzmir’den 3 saat.'),
'kutahya':('Kütahya','Kütahya','ege',39.4242,29.9833,'bugünün çinisi','İznik’te sönen çinicilik burada yaşadı. **Aizanoi’deki** Zeus Tapınağı ülkenin en iyi korunanlarından.','Eskişehir’den 1 saat.'),
'afyon':('Afyonkarahisar','Afyonkarahisar','ege',38.7507,30.5567,'mermer, sucuk, kaplıca','Kayanın tepesinde kara bir kale. **Yolların kavşağı**: İzmir, Antalya ve Ankara yolları burada ayrılır. 1922’de Büyük Taarruz burada başladı.','Ankara’dan 3 saat, Antalya’dan 3,5 saat.'),
# ── Akdeniz
'antalya':('Antalya','Antalya','akd',36.8841,30.7056,'turizmin başkenti','Kaleiçi’nin eski limanı, Konyaaltı ve Lara kumsalları. Yazın yurt dışından gelen tatilcilerin **en çok indiği** havalimanlarından biri burada.','İstanbul’dan uçakla 1 saat 15 dakika. Ankara’dan arabayla 6 saat.'),
'kas':('Kaş ve Kalkan','Antalya','akd',36.2020,29.6410,'dalış kasabası','Dağların denize dik indiği küçük kasaba. Karşısında Yunan adası **Meis**. Yakınında ünlü Kaputaş koyu.','Dalaman’dan 2,5 saat, Antalya’dan 3 saat; kıyı yolu virajlı.'),
'demre':('Demre ve Kekova','Antalya','akd',36.2440,29.9870,'batık şehir','Noel Baba efsanesinin kaynağı **Aziz Nikolaos** burada piskoposluk yaptı. Kekova’da depremle suya gömülmüş evler görünür.','Kaş’tan 1 saat.'),
'olympos':('Olympos ve Çıralı','Antalya','akd',36.4090,30.4730,'sönmeyen ateş','Yamaçtan çıkan doğal gaz binlerce yıldır yanar: **Yanartaş**, eski adıyla Kimera.','Antalya’dan 1,5 saat.'),
'side':('Side ve Manavgat','Antalya','akd',36.7670,31.3890,'deniz kıyısında tapınak','Apollon Tapınağı’nın sütunları denizin kenarında. Yakınında **Aspendos**: Roma tiyatrosunun sahne binası neredeyse eksiksiz ayakta.','Antalya’dan 1–1,5 saat.'),
'alanya':('Alanya','Antalya','akd',36.5438,31.9998,'kaleli yarımada','Selçukluların kışlık limanı. Kızılkule ve tersane 800 yıllık. Çevresi bugün **muz ve avokado** bahçesi.','Antalya’dan 2–2,5 saat; Gazipaşa’da ayrı havalimanı var.'),
'isparta':('Isparta','Isparta','akd',37.7648,30.5566,'gül bahçeleri','Mayısta gül toplanır, **gül yağı** çıkarılır. Yanında Eğirdir Gölü. Denize kıyısı yok ama Akdeniz Bölgesi’nde.','Antalya’dan 2 saat.'),
'burdur':('Burdur','Burdur','akd',37.7203,30.2908,'göller yöresi','**Salda Gölü** bu ilde: beyaz kıyısı, turkuaz suyu. Sagalassos antik kenti de burada.','Antalya’dan 1,5–2 saat.'),
'mersin':('Mersin','Mersin','akd',36.8121,34.6415,'liman ve narenciye','Türkiye’nin en büyük limanlarından. **Tantuni**, limon, cezerye. İlçesi Tarsus çok daha eski bir şehir.','Çukurova Havalimanı’ndan 1 saat. Kıbrıs feribotu Taşucu’ndan kalkar.'),
'kizkalesi':('Kızkalesi','Mersin','akd',36.4570,34.1450,'denizin ortasında kale','Kıyıdan yarım kilometre kadar açıkta küçük bir kale. Yakınında **Cennet ve Cehennem** obrukları.','Mersin’den 1 saat.'),
'adana':('Adana','Adana','akd',36.9914,35.3308,'kebap ve pamuk','Çukurova’nın merkezi: sıcak, verimli ova. **Taşköprü** Roma’dan kalma. Kebabı, şalgamı, bici bicisi.','2024’te açılan **Çukurova Havalimanı**, Tarsus yakınında. Ankara’dan arabayla 5 saat.'),
'osmaniye':('Osmaniye','Osmaniye','akd',37.0742,36.2478,'yer fıstığı','1996’da il oldu, plakası **80**. Yer fıstığı tarlaları. Karatepe’de Geç Hitit kabartmalarının açık hava müzesi.','Adana’dan 1 saat.'),
'hatay':('Antakya (Hatay)','Hatay','akd',36.2021,36.1603,'mutfağı ve inançları','İlin adı Hatay, merkezi **Antakya**. Künefenin, humusun şehri. 6 Şubat 2023 depremlerinde çok ağır yıkıldı, yeniden kuruluyor.','Adana’dan 2,5 saat. Gitmeden önce müze ve çarşının açık olup olmadığına bak.'),
'iskenderun':('İskenderun','Hatay','akd',36.5870,36.1735,'demir çelik limanı','Akdeniz’in kuzeydoğu köşesindeki liman. **Demir çelik** fabrikası ve sahiliyle bilinir.','Adana’dan 1,5 saat.'),
'maras':('Kahramanmaraş','Kahramanmaraş','akd',37.5858,36.9371,'dövme dondurma','Keçi sütü ve salepten yapılan, çatal bıçakla yenen **dondurma**. Kırmızı biber, tarhana. 2023 depremlerinin merkez üssü bu ildeydi.','Gaziantep’ten 1,5 saat.'),
# ── İç Anadolu
'ankara':('Ankara','Ankara','ica',39.9199,32.8543,'başkent','13 Ekim 1923’te başkent oldu. **Anıtkabir**, Meclis, bakanlıklar, üniversiteler. İkinci kalabalık şehir.','Hızlı tren ve otoyolların göbeği. İstanbul’dan arabayla 5 saat.'),
'eskisehir':('Eskişehir','Eskişehir','ica',39.7767,30.5206,'öğrenci şehri','Porsuk Çayı üstünde köprüler, tramvay, büyük üniversiteler. **Çibörek** ve lületaşı.','Ankara’dan hızlı trenle 1,5 saat, İstanbul’dan 3 saat kadar.'),
'konya':('Konya','Konya','ica',37.8667,32.4833,'Mevlana’nın şehri','Selçuklu başkenti. Her aralıkta **Mevlana** anılır. Yüzölçümü en büyük il; tahıl ambarı. Yemeği etli ekmek ve fırın kebabı.','Ankara’dan hızlı trenle 1 saat 45 dakika.'),
'catalhoyuk':('Çatalhöyük','Konya','ica',37.6680,32.8280,'9 bin yıllık yerleşim','Sokağı olmayan bir yerleşim: evler bitişikti, içeri **damdan** girilirdi.','Konya’dan 1 saat, Çumra yakını.'),
'tuzgolu':('Tuz Gölü','Ankara, Konya, Aksaray','ica',38.8000,33.4000,'yazın bembeyaz','İkinci büyük göl. Yazın suyu çekilir, geriye tuz kalır. Türkiye’nin tuzunun **büyük bölümü** buradan.','Ankara–Aksaray yolu kıyısından geçer; Şereflikoçhisar yakınında durulur.'),
'kayseri':('Kayseri','Kayseri','ica',38.7348,35.4676,'Erciyes’in şehri','**Erciyes** 3.917 metrelik sönmüş yanardağ, kayak merkezi. Mantı, pastırma, sucuk; mobilya fabrikaları.','İstanbul’dan uçakla 1,5 saat. Kapadokya’ya 1 saat.'),
'kapadokya':('Kapadokya (Göreme)','Nevşehir','ica',38.6431,34.8289,'peribacaları ve balonlar','Bir şehir değil, bir **yörenin** adı. Merkezi Nevşehir ilinin Göreme, Ürgüp, Avanos ve Uçhisar çevresi.','Nevşehir ya da Kayseri havalimanı. Ankara’dan arabayla 3,5–4 saat.'),
'gordion':('Gordion','Ankara','ica',39.6500,31.9800,'kör düğüm','Frig kralı **Midas’ın** başkenti. İskender’in kılıçla kestiği “Gordion düğümü” burada anlatılır.','Ankara’dan 1,5 saat, Polatlı yakını.'),
'sivas':('Sivas','Sivas','ica',39.7477,37.0179,'kongre ve medreseler','1919 Kongresi burada toplandı. Selçuklu taş kapıları, **Kangal** köpeği. İlçesi Divriği’nin Ulu Camii ve şifahanesi dünya mirası.','Ankara’dan hızlı trenle 2,5–3 saat.'),
'nigde':('Niğde','Niğde','ica',37.9667,34.6833,'elma ve patates','Aladağlar’ın batı eteği. Türkiye’nin **patates ve elma** depolarından.','Ankara’dan O-21 otoyoluyla 3,5 saat.'),
'ihlara':('Ihlara Vadisi','Aksaray','ica',38.2470,34.3020,'kanyondaki kiliseler','14 kilometrelik kanyon. İçinden dere akar, duvarlarına **kiliseler** oyulmuş.','Aksaray’dan 45 dakika, Göreme’den 1,5 saat.'),
# ── Karadeniz
'hattusa':('Hattuşa','Çorum','kar',40.0190,34.6150,'Hititlerin başkenti','3.300 yıl kadar önce Mısır’la barış yapan devletin başkenti. **Aslanlı Kapı** hâlâ yerinde. Bugünkü ilçenin adı Boğazkale.','Ankara’dan 2,5–3 saat.'),
'bolu':('Bolu','Bolu','kar',40.7360,31.6060,'göller ve aşçılar','İstanbul ile Ankara’nın arasında. **Abant** ve Yedigöller. İlçesi Mengen aşçılarıyla ünlü.','İkisinden de O-4 otoyoluyla 2–3 saat.'),
'zonguldak':('Zonguldak','Zonguldak','kar',41.4564,31.7987,'kömür','**Taş kömürü** havzası; şehir ocakların çevresinde büyüdü. İlçesi Ereğli’de demir çelik.','Ankara’dan 3,5 saat.'),
'safranbolu':('Safranbolu','Karabük','kar',41.2470,32.6880,'Osmanlı evleri','Ahşap konaklarıyla dünya mirası. Adını **safrandan** alır; lokumu da safranlı.','Ankara’dan 2,5–3 saat.'),
'amasra':('Amasra','Bartın','kar',41.7480,32.3860,'iki koylu kasaba','Küçük bir yarımada, iki koy, Ceneviz kalesi. Fatih’in tepeden bakıp “**Çeşm-i cihan** bu mu ola?” dediği anlatılır: dünyanın gözbebeği.','Safranbolu’dan 1,5 saat.'),
'kastamonu':('Kastamonu','Kastamonu','kar',41.3766,33.7765,'konaklar ve kanyonlar','Atatürk 1925’te şapkayı burada tanıttı. **Sarımsağı** Taşköprü’den. Valla ve Horma kanyonları.','Ankara’dan 3,5 saat, Ilgaz tünelinden.'),
'sinop':('Sinop','Sinop','kar',42.0268,35.1625,'en kuzeydeki şehir','Doğal limanı ve eski cezaevi. Türkiye’nin en kuzey ucu, **İnceburun**, bu ilde. Mantısı cevizli.','Samsun’dan 2,5 saat.'),
'samsun':('Samsun','Samsun','kar',41.2867,36.3300,'19 Mayıs’ın şehri','Karadeniz’in en büyük şehri. Mustafa Kemal 1919’da **Bandırma vapuruyla** buraya geldi. Pidesi kapalı.','İstanbul’dan uçakla 1,5 saat. Ankara’dan arabayla 5 saat.'),
'amasya':('Amasya','Amasya','kar',40.6533,35.8331,'nehir kıyısı konakları','Yeşilırmak kıyısında konaklar, üstlerinde kayaya oyulmuş **kral mezarları**. Elması ünlü.','Samsun’dan 1,5–2 saat.'),
'ordu':('Ordu','Ordu','kar',40.9862,37.8797,'fındık ve teleferik','Dünya **fındığının** yarıdan fazlası Türkiye’den, onun da en çoğu Ordu ve Giresun çevresinden. Boztepe’ye teleferik çıkar.','Denize kurulmuş **Ordu–Giresun Havalimanı**.'),
'giresun':('Giresun','Giresun','kar',40.9128,38.3895,'kirazın adı','Kirazın Avrupa’ya buradan yayıldığı anlatılır; antik adı **Kerasus**. Kıyının açığında küçük Giresun Adası.','Ordu–Giresun Havalimanı.'),
'trabzon':('Trabzon','Trabzon','kar',41.0050,39.7269,'Doğu Karadeniz’in merkezi','İran’dan gelen kervanların denize indiği liman. Akçaabat köftesi, **Trabzonspor**, Uzungöl.','İstanbul’dan uçakla 1 saat 45 dakika.'),
'sumela':('Sümela Manastırı','Trabzon','kar',40.6900,39.6580,'kayaya asılı manastır','Maçka’da, vadinin yaklaşık 300 metre üstünde, **uçurumun yüzüne** kurulmuş.','Trabzon’dan 1 saat.'),
'rize':('Rize','Rize','kar',41.0201,40.5234,'çay','Türkiye’nin **en çok yağmur alan** ili; çayın çoğu burada yetişir. Muhlama ve laz böreği.','Denize kurulmuş **Rize–Artvin Havalimanı**, 2022.'),
'ayder':('Ayder ve Kaçkarlar','Rize','kar',40.9530,41.0990,'yayla','Kaçkar Dağları’nın eteğinde, 1.350 metrede yayla. Yolu üstündeki **Fırtına Deresi’nde** rafting ve taş köprüler.','Rize’den 1,5–2 saat.'),
'artvin':('Artvin','Artvin','kar',41.1828,41.8183,'yamaca kurulmuş il','Gürcistan sınırı: **Sarp** kapısı. Macahel, Karagöl, boğa güreşleri. Çoruh üstünde dev barajlar.','Hopa’dan 1–1,5 saat.'),
# ── Doğu Anadolu
'erzurum':('Erzurum','Erzurum','dog',39.9055,41.2658,'yüksek ve soğuk şehir','Denizden **1.900 metre** yukarıda. Palandöken’de kayak, Çifte Minareli Medrese, cağ kebabı, oltu taşı.','İstanbul’dan uçakla 2 saat. Ankara’dan Doğu Ekspresi.'),
'kars':('Kars','Kars','dog',40.6013,43.0975,'son durak','Rus döneminden kalma taş binalar, kaz eti, **gravyer**. Kuzeyindeki Çıldır Gölü kışın donar, üstünde atlı kızak gezer.','Doğu Ekspresi’nin son durağı. Uçakla 2 saat.'),
'ani':('Ani','Kars','dog',40.5075,43.5725,'terk edilmiş başkent','Bin yıl önce kalabalık bir **Ermeni krallığının** başkentiydi. Bugün Ermenistan sınırında, boş bir düzlükte surlar ve kiliseler.','Kars’tan 45 dakika.'),
'agri_dagi':('Ağrı Dağı','Ağrı ve Iğdır','dog',39.7020,44.2980,'en yüksek nokta','**5.137 metre**. Tepesi hep karlı bir yanardağ. Eteğindeki ilçe Doğubayazıt; Nuh’un gemisi efsanesi burada anlatılır.','Iğdır ya da Ağrı havalimanı.'),
'ishakpasa':('İshak Paşa Sarayı','Ağrı','dog',39.5205,44.1290,'sınırdaki saray','Doğubayazıt’ın üstünde, 1784’te biten saray. Avludan **avluya** geçilir; arkası sarp kaya.','Doğubayazıt’tan 15 dakika.'),
'van':('Van','Van','dog',38.4942,43.3800,'göl ve kahvaltı','En büyük gölün kıyısı. Urartu başkenti **Tuşpa** burada. Uzun kahvaltı sofraları, iki gözü ayrı renk olabilen kedileri.','İstanbul’dan uçakla 2 saat.'),
'akdamar':('Akdamar Adası','Van','dog',38.3400,43.0360,'gölde bir kilise','Van Gölü’nde ada. Üstünde 921’de biten **Ermeni kilisesi**, dış duvarı kabartmalı.','Gevaş’tan motorla 20 dakika.'),
'nemrut_krater':('Nemrut Krateri','Bitlis','dog',38.6300,42.2300,'yanardağın içindeki göl','Van Gölü’nü bu dağın lavı kapattı. Tepesindeki dev çukurda biri ılık iki göl var. Heykelli Nemrut **başka dağ**.','Tatvan’dan 45 dakika, yazın.'),
'malatya':('Malatya','Malatya','dog',38.3552,38.3095,'kayısı','Dünyada satılan **kuru kayısının** yarıdan fazlası. Arslantepe Höyüğü bilinen en eski saraylardan. 2023 depremlerinde ağır hasar gördü.','Uçakla 1,5 saat.'),
'elazig':('Elazığ ve Harput','Elazığ','dog',38.6748,39.2225,'eski kale, yeni şehir','Tepedeki eski şehrin adı **Harput**; Elazığ onun ovaya inmiş hâli. Çevresi Keban Barajı gölü.','Uçakla 1,5 saat.'),
'erzincan':('Erzincan ve Kemaliye','Erzincan','dog',39.7500,39.5000,'taş yol','Fırat’ın dar vadisi. Kemaliye’de halkın yüz yılı aşkın sürede kayayı oyarak açtığı **Taş Yol**. Tulum peyniri, bakır.','Doğu Ekspresi burada durur.'),
'tunceli':('Tunceli','Tunceli','dog',39.1079,39.5401,'Munzur','**Munzur Vadisi** millî parkı, kayadan fışkıran kaynaklar. Nüfusu en az illerden.','Elazığ’dan 2 saat.'),
'hakkari':('Hakkâri','Hakkâri','dog',37.5744,43.7408,'güneydoğu köşesi','İran ve Irak sınırı. **Cilo Dağları’nda** buzullar var; Türkiye’nin ikinci yüksek doruğu Uludoruk burada.','Yüksekova’daki havalimanı.'),
# ── Güneydoğu
'gaziantep':('Gaziantep','Gaziantep','gun',37.0662,37.3833,'mutfak ve sanayi','**Baklava**, katmer, beyran, fıstık. Güneydoğu’nun en kalabalık şehirlerinden. Zeugma mozaiklerinin müzesi burada.','Uçakla 1 saat 45 dakika. Adana’dan O-52 otoyoluyla 2,5 saat.'),
'urfa':('Şanlıurfa','Şanlıurfa','gun',37.1591,38.7969,'balıklı göl','**Balıklıgöl**, çarşılar, sıra gecesi, isot. Yazın Türkiye’nin en sıcak şehirlerinden.','Gaziantep’ten O-52 otoyoluyla 1,5–2 saat ya da uçak.'),
'gobeklitepe':('Göbeklitepe','Şanlıurfa','gun',37.2232,38.9225,'11 bin yıllık anıt','Bilinen **en eski** anıtsal yapılardan. Çiftçilik yerleşmeden önce T biçimli dev taşlar dikildi.','Urfa’dan yarım saat.'),
'harran':('Harran','Şanlıurfa','gun',36.8640,39.0310,'arı kovanı evler','Ağacı az olan ovada, kerpiç ve tuğladan **konik kubbeli** evler. Yanında çok eski bir ulu caminin kalıntısı.','Urfa’dan 45 dakika.'),
'nemrut':('Nemrut Dağı','Adıyaman','gun',37.9808,38.7408,'tepedeki heykeller','Kommagene kralı **Antiokhos’un** mezar tepesi; çevresinde dev taş başlar. Gün doğumu için çıkılır.','Adıyaman ya da Kâhta’dan 1,5–2 saat.'),
'diyarbakir':('Diyarbakır','Diyarbakır','gun',37.9144,40.2306,'kara surlar','Siyah bazalttan 5 kilometreyi aşan **surlar** ve Dicle kıyısında Hevsel Bahçeleri: ikisi birlikte dünya mirası. Karpuzu dev.','Uçakla 1 saat 45 dakika.'),
'mardin':('Mardin','Mardin','gun',37.3212,40.7245,'taş şehir','Sarı kireçtaşından evler yamaçtan **Mezopotamya Ovası’na** bakar. Camiler ve Süryani kiliseleri yan yana.','Uçakla 2 saat ya da Diyarbakır’dan 1,5 saat.'),
'midyat':('Midyat','Mardin','gun',37.4170,41.3700,'telkâri','İnce gümüş telden takı: **telkâri**. Yakınında 1.600 yıllık Mor Gabriel Manastırı.','Mardin’den 1 saat.'),
'hasankeyf':('Hasankeyf','Batman','gun',37.7140,41.4130,'sular altındaki kasaba','Dicle kıyısındaki eski kasaba 2020’de **Ilısu Barajı’nın** suyu altında kaldı. Bazı yapılar yukarı taşındı.','Batman’dan 45 dakika.'),
'batman':('Batman','Batman','gun',37.8874,41.1322,'petrol','Türkiye’nin petrolünün uzun yıllar çıktığı yer; **rafinerisi** 1955’te açıldı.','Uçak ya da Diyarbakır’dan 1,5 saat.'),
}
if __name__=='__main__':
  import sys,math
  def d(a,b,c,e): return math.hypot((a-c)*111,(b-e)*87)
  G=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8')]
  T=str.maketrans('ıİşŞğĞçÇöÖüÜâ','iissggccoouua');n=lambda s:s.translate(T).lower()
  for k,v in Y.items():
    a=n(v[0].split(' (')[0].split(' ve ')[0]);E=[(d(v[3],v[4],float(q[4]),float(q[5])),q[1],q[7]) for q in G if a in n(q[1]) or a in n(q[3])]
    e=min(E) if E else None
    if not e or e[0]>5: print(k,v[0],v[3:5],'→',e)
  for k in set(IL): assert sum(k in b['il'].split() for b in BOLGE.values())==1,k
  assert all(b['ad'] for b in BOLGE.values()) and all(v[2] in BOLGE for v in Y.values())
  print(len(Y),'yer')
