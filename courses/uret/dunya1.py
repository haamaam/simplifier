"""Dünya haritası, birinci yarı: harita, yerler, okuma dersleri, Avrupa ve Asya. dunyayi-tani.py kullanır.
Nüfuslar BM/ülke istatistikleri, 2024–2026 dolayı, yuvarlak."""
from ortak import *
F=FF('dun-')
KAY=json.load(open(f'{KOK}/gorsel/kaynak.json',encoding='utf-8'))
H=json.load(open(f'{KOK}/uret/veri/dunya-harita.json',encoding='utf-8'));H.pop('alan',0)
AV='ISL NOR SWE FIN DNK GBR IRL FRA BEL NLD LUX DEU CHE AUT LIE ESP PRT AND ITA SMR VAT MLT MCO POL CZE SVK HUN SVN HRV BIH SRB MNE KOS MKD ALB GRC BGR ROU MDA UKR BLR LTU LVA EST ALD FRO JEY GGY IMN GIB'
AS='GEO ARM AZE CYP CYN SYR LBN ISR PSX JOR IRQ IRN SAU YEM OMN ARE QAT BHR KWT KAZ KAB UZB TKM KGZ TJK AFG PAK IND KAS NPL BTN BGD LKA MDV MMR THA LAO VNM KHM MYS SGP IDN BRN PHL TLS CHN HKG MAC TWN MNG PRK KOR JPN'
AF='MAR SAH DZA TUN LBY EGY BRT SDN SDS ETH ERI DJI SOM SOL KEN UGA RWA BDI TZA MOZ MWI ZMB ZWE BWA NAM ZAF LSO SWZ AGO COD COG GAB GNQ CMR CAF TCD NER NGA BEN TGO GHA CIV BFA MLI SEN GMB GNB GIN SLE LBR MRT MDG COM MUS SYC CPV STP SHN'
KA='CAN USA MEX GRL GTM BLZ HND SLV NIC CRI PAN CUB JAM HTI DOM PRI BHS TTO BRB GRD VCT LCA DMA ATG KNA BMU TCA CYM USG SPM CUW ABW VIR VGB AIA MSR MAF SXM BLM'
GA='COL VEN GUY SUR BRA BRI ECU PER BOL PRY URY ARG CHL FLK SPI'
OK_='AUS NZL PNG FJI SLB VUT NCL WSM TON KIR TUV NRU MHL FSM PLW GUM MNP ASM COK NIU PYF WLF NFK PCN'
H['bolge']=dict(avrupa=dict(ad='Avrupa',renk='#8fa8cf',il=AV,x=15,y=50),asya=dict(ad='Asya',renk='#e3b36a',il=AS,x=88,y=38),iki=dict(ad='Rusya',lej='İki kıtada: Rusya, Türkiye',renk='#c9a7a0',il='RUS TUR',x=95,y=62),
 afrika=dict(ad='Afrika',renk='#c8b85a',il=AF,x=20,y=5),kamerika=dict(ad='Kuzey\nAmerika',lej='Kuzey Amerika',renk='#92b98a',il=KA,x=-100,y=45),gamerika=dict(ad='Güney\nAmerika',lej='Güney Amerika',renk='#b48fc0',il=GA,x=-59,y=-13),okyanus=dict(ad='Okyanusya',renk='#d98f86',il=OK_,x=134,y=-24))
KITA='avrupa asya iki afrika kamerika gamerika okyanus'
H['yazi']=[['Atlas\nOkyanusu',-35,30,3500,40000,0,13,'su'],['Büyük\nOkyanus',-140,8,9000,40000,0,13,'su'],['Büyük\nOkyanus',165,15,6000,20000,0,13,'su'],['Hint\nOkyanusu',76,-22,5000,40000,0,13,'su'],['Kuzey Buz Denizi',10,78.5,6000,40000,0,11.5,'su'],['Akdeniz',18.5,34.2,1200,7000,0,12,'su'],['Karadeniz',34.2,43.3,600,5000,0,12,'su'],['Kuzey\nDenizi',3.2,56.2,900,4000,0,12,'su'],['Baltık',19.4,57.4,700,3500,0,11.5,'su'],['Hazar',51.2,41.8,900,5000,0,11.5,'su'],['Kızıldeniz',38,20.8,900,5000,55,11.5,'su'],['Basra\nKörfezi',50.6,27.8,600,3000,0,11,'su'],['Umman\nDenizi',63,18,1500,6500,0,12,'su'],['Bengal\nKörfezi',88.4,15,1500,6000,0,12,'su'],['Güney Çin\nDenizi',114.4,14.5,1500,6500,0,12,'su'],['Japon\nDenizi',134.5,40,900,4500,0,12,'su'],['Karayip\nDenizi',-75.5,15,1200,5500,0,12,'su'],['Meksika\nKörfezi',-90.5,25,1200,5500,0,12,'su'],['Hudson\nKörfezi',-85.5,59.5,1500,8000,0,12,'su'],['Tasman\nDenizi',160,-38,1500,7000,0,12,'su']]
H['kay']='Natural Earth · kabartma: Terrain Tiles';H['kabart']='dunya-kabartma';H['karada']=1
P=lambda la,lo:(round((lo-H['b0'])*H['kx']),round((H['e0']-la)*H['ky']))
YER={
# Avrupa
'londra':('Londra','Birleşik Krallık',51.507,-0.128,'finans ve saat','Dünyanın saatleri buradan başlar: sıfırıncı boylam **Greenwich’ten** geçer. 9 milyon kişi. Ada ülkesi; Fransa’ya deniz altından tren gider.'),
'paris':('Paris','Fransa',48.857,2.352,'en çok gezilen ülke','Fransa her yıl yaklaşık 100 milyon turistle dünya birincisi. Eyfel Kulesi 1889’da yirmi yıllığına dikilmişti.'),
'amsterdam':('Amsterdam','Hollanda',52.37,4.90,'deniz seviyesinin altında','Ülkenin dörtte biri deniz seviyesinden **alçak**. Setler ve pompalar bir gün dursa, Schiphol Havalimanı göl olur.'),
'bruksel':('Brüksel','Belçika',50.85,4.35,'AB’nin merkezi','Avrupa Birliği ve NATO’nun merkezi. Ülkenin kuzeyi Hollandaca, güneyi Fransızca konuşur.'),
'berlin':('Berlin','Almanya',52.52,13.405,'en kalabalık AB ülkesi','Almanya 84 milyon; 3 milyona yakın Türkiye kökenli kişi yaşıyor. Şehir 1961–1989 arasında duvarla ikiydi.'),
'bern':('Bern','İsviçre',46.948,7.447,'dört dil, bir ülke','İsviçre’nin merkezi. Almanca, Fransızca, İtalyanca, Romanşça. En büyük şehir ise **Zürih**.'),
'viyana':('Viyana','Avusturya',48.208,16.37,'müzik şehri','Eski bir imparatorluğun büyük kalmış başkenti. Mozart, Beethoven, Freud burada yaşadı.'),
'madrid':('Madrid','İspanya',40.417,-3.703,'yarımadanın ortası','Avrupa’nın denizden en yüksek büyük başkentlerinden, 650 metre. Barselona ise Akdeniz kıyısında, Katalonya’nın merkezi.'),
'lizbon':('Lizbon','Portekiz',38.722,-9.139,'kıtanın batı ucu','Vasco da Gama Hindistan’a buradan yola çıktı. Yakınındaki **Cabo da Roca**, Avrupa anakarasının en batısı.'),
'roma':('Roma','İtalya',41.903,12.496,'şehrin içinde ülke','Dünyanın en küçük ülkesi **Vatikan** bu şehrin içinde: 0,44 kilometrekare, 44 futbol sahası kadar.'),
'reykjavik':('Reykjavik','İzlanda',64.147,-21.94,'buz ve ateş adası','En kuzeydeki başkent. Ada iki levhanın birbirinden **ayrıldığı** çizgide; evler yerin sıcağıyla ısınır.'),
'oslo':('Oslo','Norveç',59.913,10.752,'fiyortlar ülkesi','Buzulların oyduğu vadilere deniz dolmuş: **fiyort**. Kıyı düz çizgiyle 2.500, kıvrımlarıyla 25 bin kilometreden uzun.'),
'stockholm':('Stockholm','İsveç',59.329,18.069,'on dört ada','Nobel ödülleri burada verilir. İsveç ile **İsviçre** yalnız Türkçede ve birkaç dilde karışır.'),
'helsinki':('Helsinki','Finlandiya',60.17,24.94,'göller ülkesi','188 bin göl. Fince, komşularının diline hiç benzemez; uzaktan Macarcayla akrabadır.'),
'kopenhag':('Kopenhag','Danimarka',55.676,12.568,'bisiklet ve köprü','İsveç’e 16 kilometrelik köprü ve tünelle bağlı. **Grönland** da Danimarka Krallığı’nın parçası.'),
'tallinn':('Tallinn','Estonya',59.437,24.754,'üç Baltık','Kuzeyden güneye alfabe sırası: **E**stonya, **L**etonya, **L**itvanya.'),
'varsova':('Varşova','Polonya',52.23,21.012,'küllerinden kurulan','1944’te yüzde seksen beşi yıkıldı. Eski meydan, eski tablolara bakılarak taş taş yeniden yapıldı.'),
'prag':('Prag','Çekya',50.075,14.437,'yıkılmayan şehir','Savaşı neredeyse sağlam atlattı. 1993’te Çekoslovakya kavgasız ikiye ayrıldı: Çekya ve Slovakya.'),
'budapeste':('Budapeşte','Macaristan',47.498,19.04,'iki yaka','**Buda** ile **Peşte** Tuna’nın iki yanıydı, 1873’te birleşti. Hamamlarının bir bölümü Osmanlı’dan.'),
'bukres':('Bükreş','Romanya',44.427,26.102,'Latin dilli komşu','Romence Fransızca ve İtalyancayla akraba. **Bükreş–Budapeşte** karışır: şarkıcılar bile sahnede şaşırdı.'),
'sofya':('Sofya','Bulgaristan',42.698,23.322,'karayolunun ilk başkenti','Edirne’den dört saat. Kiril alfabesi ilk bu topraklarda yayıldı.'),
'belgrad':('Belgrad','Sırbistan',44.787,20.457,'iki ırmağın kavşağı','Sava ile Tuna birleşir. Tarihte kırktan çok kez el değiştirdi.'),
'saraybosna':('Saraybosna','Bosna-Hersek',43.856,18.413,'dört ibadethane, bir sokak','Cami, iki kilise ve sinagog birkaç dakikalık yürüyüşte. Mostar’daki köprü 1566’dan; 1993’te yıkıldı, 2004’te yeniden kuruldu.','mostar'),
'atina':('Atina','Yunanistan',37.984,23.728,'demokrasinin eski adresi','Ülkenin 6 bin adası var, 200 kadarında insan yaşar.'),
'kiev':('Kiev','Ukrayna',50.45,30.523,'kara toprak','Dünyanın en verimli toprak kuşaklarından birinin üstünde; tahılı Karadeniz’den dünyaya çıkar.'),
'moskova':('Moskova','Rusya',55.756,37.617,'en geniş ülke','Rusya’da **on bir** saat dilimi var: Moskova’da akşam yemeği yenirken Kamçatka’da güneş doğar.'),
# Orta Doğu ve Kafkasya
'tiflis':('Tiflis','Gürcistan',41.716,44.783,'kendi alfabesi','Otuz üç harfli Gürcü alfabesi başka hiçbir dilde kullanılmaz. Kimlikle gidilen komşu.'),
'erivan':('Erivan','Ermenistan',40.18,44.51,'Ağrı’nın öbür yüzü','Şehirden Ağrı Dağı görünür. Denize kıyısı yok.'),
'baku':('Bakü','Azerbaycan',40.409,49.867,'Hazar’ın petrol şehri','Deniz seviyesinin **28 metre altında** bir başkent: Hazar aslında dünyanın en büyük gölü.'),
'tahran':('Tahran','İran',35.689,51.389,'dağın eteğinde','90 milyonluk ülke, Farsça konuşur; Arapça değil. Takvimi güneşe göredir, yıl 21 Mart’ta başlar.'),
'bagdat':('Bağdat','Irak',33.315,44.366,'Dicle kıyısı','Fırat ve Dicle arası: Mezopotamya, “ırmaklar arası”. Yazı burada icat edildi.'),
'sam':('Şam','Suriye',33.513,36.29,'en eski şehirlerden','Kesintisiz yaşanan dünyanın en eski şehirlerinden biri sayılır.'),
'petra':('Petra','Ürdün',30.329,35.444,'kayaya oyulmuş kent','İki bin yıl önce Nebatiler kum taşına oydu. Ülkenin başkenti **Amman**.'),
'riyad':('Riyad','Suudi Arabistan',24.713,46.675,'ırmaksız büyük ülke','Dünyanın kalıcı ırmağı olmayan en geniş ülkesi. Mekke ve Medine batıda, Kızıldeniz’e yakın.'),
'dubai':('Dubai','Birleşik Arap Emirlikleri',25.205,55.27,'bir kuşakta gökdelen','828 metrelik Burç Halife. Ama başkent o değil: **Abu Dabi**.'),
'hurmuz':('Hürmüz Boğazı','İran ile Umman arası',26.57,56.25,'petrolün kapısı','Dünyada tüketilen petrolün beşte bir kadarı 33 kilometrelik bu geçitten çıkar.'),
# Orta Asya
'semerkant':('Semerkant','Özbekistan',39.655,66.975,'İpek Yolu’nun ortası','Uluğ Bey 1420’lerde burada bir yılın uzunluğunu bir dakikadan az hatayla ölçtü.'),
'astana':('Astana','Kazakistan',51.169,71.449,'yeni başkent','1997’de bozkırın ortasında başkent oldu; adı 2019–2022 arasında Nursultan’dı. Kışın eksi 40 görülür.'),
'biskek':('Bişkek','Kırgızistan',42.875,74.57,'dağların ülkesi','Yüzde doksanı 1.500 metrenin üstünde. **Issık Göl** kışın bile donmaz.'),
'askabat':('Aşkabat','Türkmenistan',37.96,58.326,'beyaz mermer şehir','Ülkenin beşte dördü Karakum Çölü. Türkçeye çok yakın bir dil.'),
'aral':('Aral Gölü','Kazakistan ve Özbekistan',45.0,59.6,'kaybolan göl','1960’ta dünyanın dördüncü büyük gölüydü. Pamuk için ırmakları çevrildi; bugün onda biri kaldı, eski limanlar **çölde**.'),
'ulanbatur':('Ulan Batur','Moğolistan',47.886,106.906,'en seyrek ülke','Fransa’nın iki buçuk katı toprakta 3,5 milyon kişi. En soğuk başkent.'),
# Güney Asya
'delhi':('Yeni Delhi','Hindistan',28.614,77.209,'en kalabalık ülke','Hindistan 2023’te Çin’i geçti: 1,45 milyar. Anayasasında **yirmi iki** dil sayılır.'),
'agra':('Agra','Hindistan',27.175,78.042,'Tac Mahal','Şah Cihan’ın eşi için yaptırdığı mezar; yirmi yıl, yirmi bin işçi.'),
'mumbai':('Mumbai','Hindistan',19.076,72.878,'film ve para','Bollywood burada: yılda Hollywood’dan çok film. Her gün 7 milyon kişi banliyö trenine biner.'),
'karaci':('Karaçi','Pakistan',24.861,67.01,'başkent olmayan dev','20 milyon kişi. Başkent ise planla kurulan **İslamabad**.'),
'dakka':('Dakka','Bangladeş',23.81,90.412,'delta ülkesi','Türkiye’nin beşte biri kadar yerde 170 milyon kişi. Güneydeki mangrovlarda kaplan yaşar. Tişörtünün etiketine bak.'),
'everest':('Everest','Nepal–Çin sınırı',27.988,86.925,'8.849 metre','Hint levhası Asya’ya çarptıkça Himalaya yılda birkaç milimetre **yükselir**.'),
'kolombo':('Kolombo','Sri Lanka',6.927,79.861,'çay adası','Hindistan’ın güneyindeki ada; dünyanın en büyük çay satıcılarından.'),
# Güneydoğu Asya
'bangkok':('Bangkok','Tayland',13.756,100.502,'sömürge olmamış ülke','Bölgede Avrupa’nın sömürgesi olmayan tek ülke. Törensel adı 168 harf.'),
'angkor':('Angkor','Kamboçya',13.412,103.867,'ormandaki tapınak','12. yüzyıldan, dünyanın en geniş dinî yapısı. Ülkenin bayrağında onun resmi var.'),
'halong':('Ha Long Körfezi','Vietnam',20.91,107.18,'iki bin ada','Başkent **Hanoi** kuzeyde; en büyük şehir güneydeki Ho Şi Minh. Dünyanın ikinci kahve üreticisi.'),
'singapur':('Singapur','Singapur',1.352,103.82,'bir şehirlik ülke','728 kilometrekare, 6 milyon kişi. Malakka Boğazı’nın ağzı: dünya deniz ticaretinin dörtte biri önünden geçer.'),
'kuala':('Kuala Lumpur','Malezya',3.139,101.687,'iki parçalı ülke','Bir yarısı anakarada, öteki yarısı Borneo adasında.'),
'cakarta':('Cakarta','Endonezya',-6.2,106.85,'batan başkent','17 bin adalı, 280 milyonluk ülke. Şehir yer yer yılda 10 santim **çöküyor**; yeni başkent Nusantara, Borneo’da kuruluyor.'),
'bali':('Bali','Endonezya',-8.41,115.19,'pirinç basamakları','Endonezya dünyanın en kalabalık Müslüman ülkesi; Bali’nin çoğunluğu ise Hindu.'),
'manila':('Manila','Filipinler',14.6,120.98,'7.600 ada','Katolik ve Müslüman, Tagalogca ve İngilizce. Her yıl yirmi kadar tayfun.'),
# Doğu Asya
'pekin':('Pekin','Çin',39.904,116.407,'tek saatli dev','Beş saat dilimine yayılan ülke **tek saat** kullanır: batısında güneş saat onda doğar. Çin Seddi kuzeyinde.','set'),
'sanghay':('Şanghay','Çin',31.23,121.474,'dünyanın limanı','Dünyanın en çok konteyner elleçleyen limanı. 25 milyon kişi.'),
'hongkong':('Hong Kong','Çin',22.319,114.169,'özel yönetimli şehir','1997’ye kadar İngiliz yönetimindeydi; kendi parası ve gümrüğü sürüyor.'),
'seul':('Seul','Güney Kore',37.566,126.978,'sınıra 50 kilometre','Nüfusun yarısı bu şehrin çevresinde. Kuzey Kore sınırı bir saatlik yol.'),
'tokyo':('Tokyo','Japonya',35.677,139.65,'en kalabalık yerlerden','Çevresiyle 37 milyon kişi: Avustralya’dan kalabalık. Japonya 14 binden çok ada.'),
'fuji':('Fuji Dağı','Japonya',35.361,138.727,'3.776 metre','Uyuyan bir yanardağ; son patlaması 1707. Açık havada Tokyo’dan görünür.'),
# Afrika
'kahire':('Kahire','Mısır',30.044,31.236,'Nil’in kenarı','110 milyon Mısırlının neredeyse hepsi ülkenin **yüzde beşinde**, Nil boyunca yaşar. Piramitler şehrin bitişiğinde.','gize'),
'suveys':('Süveyş Kanalı','Mısır',30.5,32.34,'193 kilometrelik kestirme','1869’da açıldı. Asya’dan Avrupa’ya gemiyi Afrika’yı dolaşmaktan kurtarır.'),
'cezayir':('Cezayir','Cezayir',36.754,3.059,'kıtanın en genişi','Yüzde sekseni Sahra. Afrika’nın en geniş ülkesi.'),
'marakes':('Marakeş','Fas',31.63,-7.989,'kızıl şehir','Başkent **Rabat**, en büyük şehir Kazablanka, en ünlüsü Marakeş. İspanya’ya 14 kilometre.'),
'hartum':('Hartum','Sudan',15.5,32.56,'iki Nil’in buluşması','Uganda yönünden gelen Beyaz Nil ile Etiyopya’dan gelen Mavi Nil burada birleşir.'),
'addis':('Addis Ababa','Etiyopya',9.03,38.74,'kahvenin yurdu','Afrika Birliği’nin merkezi. Kendi alfabesi ve **on üç aylı** takvimi var.'),
'nairobi':('Nairobi','Kenya',-1.286,36.817,'şehrin yanında aslan','Ulusal park kent sınırında: gökdelenin önünde zürafa fotoğrafı buradan.'),
'kilimanjaro':('Kilimanjaro','Tanzanya',-3.067,37.356,'ekvatorda kar','5.895 metre, Afrika’nın çatısı. Tepesindeki buz yüzyılda onda birine indi.'),
'lagos':('Lagos','Nijerya',6.524,3.379,'genç dev','Nijerya 230 milyon, kıtanın en kalabalığı; ortanca yaş 18. Başkent ise **Abuja**.'),
'dakar':('Dakar','Senegal',14.717,-17.467,'kıtanın batı ucu','Dakar Rallisi adını buradan alır; güvenlik yüzünden bugün başka kıtada koşuluyor.'),
'kinsasa':('Kinşasa','Kongo DC',-4.322,15.307,'karşılıklı iki başkent','Irmağın öbür yakasında başka bir ülkenin başkenti: **Brazzaville**. Telefon pillerindeki kobaltın çoğu bu ülkeden.'),
'viktorya':('Victoria Şelalesi','Zambiya–Zimbabve sınırı',-17.924,25.856,'gürleyen duman','1.700 metre genişlikte tek perde su. Buğusu 20 kilometreden görünür.'),
'kap':('Cape Town','Güney Afrika',-33.925,18.424,'masa gibi dağ','Ülkenin üç başkenti var: yönetim Pretoria, meclis Cape Town, yargı Bloemfontein.','capetown'),
'antan':('Antananarivo','Madagaskar',-18.879,47.508,'ayrı kalmış ada','Hayvan ve bitkilerinin onda dokuzu **başka hiçbir yerde** yok. İlk yerleşenler Endonezya’dan geldi.'),
# Amerika
'newyork':('New York','ABD',40.713,-74.006,'başkent olmayan ünlü','Birleşmiş Milletler burada. Ama başkent güneyindeki **Washington**.'),
'washington':('Washington','ABD',38.907,-77.037,'hiçbir eyalette değil','Başkent, elli eyaletin dışında ayrı bir bölge.'),
'losangeles':('Los Angeles','ABD',34.052,-118.244,'film ve fay','Hollywood ve San Andreas Fayı aynı şehirde. New York’tan uçakla altı saat.'),
'kanyon':('Büyük Kanyon','ABD',36.107,-112.113,'iki milyar yıllık kesit','Colorado Irmağı’nın oyduğu 1.600 metre derinlik. Dipteki taşlar iki milyar yaşında.'),
'ottawa':('Ottawa','Kanada',45.421,-75.697,'arada kalan başkent','Fransızca Québec ile İngilizce Ontario’nun sınırında seçildi. En büyük şehir **Toronto**; Niagara oraya yakın.','toronto'),
'vankuver':('Vancouver','Kanada',49.283,-123.121,'ılık Kanada','Kanada’nın geri kalanı donarken burada yağmur yağar.'),
'meksiko':('Meksiko','Meksika',19.433,-99.133,'gölün üstünde','Aztek başkenti Tenochtitlan’ın yerinde, kurutulmuş göl tabanında; şehir yavaşça **batıyor**. Dünyanın en kalabalık İspanyolca ülkesi.'),
'chichen':('Chichén Itzá','Meksika',20.684,-88.568,'gölgeden yılan','Maya piramidi; mart ve eylülde basamaklara yılan gibi inen bir gölge düşer.'),
'havana':('Havana','Küba',23.113,-82.366,'eski arabalar','ABD ambargosu yüzünden 1950’lerin arabaları hâlâ yolda.'),
'panama':('Panama Kanalı','Panama',9.08,-79.68,'iki okyanus arası','Gemiler havuzlarla 26 metre yukarı çıkarılır, geçirilir, indirilir. 82 kilometre.'),
'bogota':('Bogota','Kolombiya',4.711,-74.072,'2.600 metrede','Hem Büyük Okyanus’a hem Karayip’e kıyısı olan tek Güney Amerika ülkesi.'),
'kito':('Kito','Ekvador',-0.18,-78.467,'ekvatorun üstünde','Ülkenin adı “ekvator”. Yılın her günü 12 saat gündüz. Galapagos adaları da onun.'),
'machu':('Machu Picchu','Peru',-13.163,-72.545,'bulutların şehri','İnka kenti, 2.430 metrede; taşlar harçsız, arasına bıçak girmez. Başkent **Lima** kıyıda.'),
'lapaz':('La Paz','Bolivya',-16.49,-68.119,'3.650 metre','En yüksek yönetim merkezi; toplu taşıma **teleferik**. Uçaktan inen ilk gün nefes nefese kalır.'),
'rio':('Rio de Janeiro','Brezilya',-22.907,-43.173,'eski başkent','Başkent 1960’tan beri içerideki **Brasília**. Brezilya İspanyolca değil **Portekizce** konuşur.'),
'manaus':('Manaus','Brezilya, Amazon',-3.119,-60.022,'ormanın içinde liman','Amazon ormanının ortasında 2 milyonluk şehir; karayoluyla ulaşmak zor. Okyanus gemisi 1.500 kilometre içeri girer.','amazon'),
'iguazu':('Iguazú Şelalesi','Brezilya–Arjantin sınırı',-25.695,-54.437,'275 şelale','İki ülkenin sınırında 2,7 kilometrelik basamaklı şelaleler.'),
'buenos':('Buenos Aires','Arjantin',-34.604,-58.382,'tango','Nüfusun çoğu İtalyan ve İspanyol göçmenlerin torunu. Bizde yazken orada kış.'),
'santiago':('Santiago','Şili',-33.449,-70.669,'ip gibi ülke','4.300 kilometre uzun, ortalama 180 kilometre geniş. Kuzeyi en kuru çöl, güneyi buzul.'),
'usuaya':('Ushuaia','Arjantin',-54.802,-68.303,'güneyin son şehri','“Dünyanın sonu.” Antarktika gemileri buradan kalkar.','buzul'),
# Okyanusya
'sidney':('Sidney','Avustralya',-33.869,151.209,'en büyük ama başkent değil','Sidney ile Melbourne başkentliği paylaşamadı; ikisinin arasına **Canberra** kuruldu.'),
'uluru':('Uluru','Avustralya',-25.344,131.036,'çöldeki kızıl kaya','Yerli halk için kutsal; 2019’dan beri tırmanmak yasak. Ülkenin içi neredeyse boş: 27 milyonun çoğu kıyıda.'),
'okland':('Auckland','Yeni Zelanda',-36.85,174.764,'elli yanardağın üstünde','İnsandan çok koyun: 5 milyona 23 milyon. Başkent **Wellington**. Kadınlara ilk oy hakkı burada, 1893.','milford'),
'fiji':('Suva','Fiji',-18.141,178.442,'günün başladığı yer','Gün değişim çizgisinin yanında. Yılbaşına dünyadan önce girilen adalar bu bölgede.'),
}
SOL=set('madrid lizbon reykjavik dakar marakes losangeles vankuver santiago bogota kito havana meksiko sam riyad semerkant bangkok kinsasa cezayir'.split())
yerler={}
for k,q in YER.items():
  a,c=P(q[2],q[3]);r=dict(a=q[0],i=q[1],k='s',x=a,y=c,n=q[4],d=q[5]);g='dun-'+(q[6] if len(q)>6 else k)
  if k in SOL:r['et']='sol'
  if g in KAY:r['g']=g
  yerler[k]=r
def M(b,en=20,boy=15,km=30000,t=None,i=None,yeni=0,**o):
  a=dict(k='ghharita',x=240,y=145,en=en,boy=boy,km=km,goster='',sec='',bolge='',boya='',il='',yaz='',cizgi='',oklar='',lej='',lejek='',lejyer='sol',boladi=1);a.update(o);r=dict(b=b,a=dict(m=a))
  if t:r['t']=t
  if i:r['i']=i
  if yeni:r['yeni']=1
  return r
def KR(b,boy,en,il='',t=None,i=None,**k):
  r=dict(b=b,yeni=1,a=dict(m=ob('dhkure',240,142,w=k.pop('w',128),boy=boy,en=en,il=il,**k)))
  if t:r['t']=t
  if i:r['i']=i
  return r
def gez(h,b,en,boy,km,yer,av=None,**k):
  r=dict(t='isgez',h=h,b=b,en=en,boy=boy,km=km,yer=yer.split(),**k)
  if av:r['av']=[dict(b=q[0],yer=q[1],ex=q[2],**(dict(ip=q[3]) if len(q)>3 else {})) for q in av]
  return r
def koy(h,en,boy,km,tol,*t,**k): return dict(t='iskoy',h=h,en=en,boy=boy,km=km,tol=tol,tur=[dict(yer=q) if isinstance(q,str) else dict(yer=q[0],b=q[1],**(dict(ex=q[2]) if len(q)>2 else {})) for q in t],**k)
def ilk(h,en,boy,km,*t,**k): return dict(t='ghil',h=h,en=en,boy=boy,km=km,tur=[dict(zip(('il','b','ex'),q)) for q in t],**k)

# ───────── 1
kita=D('kita','Yedi kıta, beş okyanus',9,
 A('Önce büyük parçalar',
  M('Yedi kıta: Asya, Afrika, Kuzey ve Güney Amerika, Antarktika, Avrupa, Okyanusya. Büyükten küçüğe. İnsanların **yüzde altmışı** Asya’da yaşar.',20,10,36000,bolge=KITA,lej='asya avrupa iki afrika kamerika gamerika okyanus'),
  M('Avrupa ile Asya aslında tek kara. Sınır bir **anlaşma**: Ural Dağları, Ural Irmağı, Hazar, Kafkaslar, Karadeniz ve bizim iki boğaz. Bu yüzden Rusya da Türkiye de iki kıtada.',48,45,6500,bolge='avrupa asya iki',boladi=0,cizgi='66,68 60,62 59,55 58.5,51 51.5,47 48,43.5 41.5,42.5 36,43.8 31,42.2 29.1,41.2 26.3,40 25.6,38.6:#c8372d:5:1',yaz='Ural Dağları@66,58.5|Hazar@51.5,41.5|Boğazlar@27,43.4'),
  KR('Küreyi Büyük Okyanus’tan tut: bir yüzü neredeyse **tamamen su**. Bütün karalar toplansa bu tek okyanusa sığar, üstelik yer kalır.',-165,0,yaz='Büyük Okyanus@-160,5|Hawaii@-157,24'),
  KR('Güney Kutbu’ndan bak: **Antarktika**. Avrupa’dan büyük, iki kilometre kalınlığında buz, tek bir ülkeye ait değil. Aşağıdaki haritamız onu göstermiyor; sığmadığı için.',30,-90,yaz='Antarktika@0,-84')),
 gez('On iki şehirle dünya','İlk iskeletin bu on iki nokta olsun; ötekiler bunların çevresine dizilecek. Haritayı kaydır, yakınlaştır, noktalara dokun.',18,20,30000,'londra moskova kahire nairobi kap delhi pekin tokyo sidney newyork meksiko rio',
  [('Kış tatilinde **denize** gireceksin: aralıkta yazın yaşandığı bir şehir.','sidney kap rio'.split(),'Güney yarımküre: ekvatorun altında mevsimler ters.','Ekvatorun altındakilerden biri.'),
   ('Bu şehirde saat, İstanbul’dan **altı saat ileri**. Güneş orada önce doğar.','tokyo','Doğu ne kadar uzaksa gün o kadar erken başlar.','Haritanın sağ ucu.'),
   ('Boylamların **sıfırı** buradan geçer.','londra','Saatler ve haritalar burayı başlangıç sayar. 1884’te oylamayla seçildi.','Avrupa’nın kuzeybatısında bir ada.')]),
 koy('Yazısız dünya',18,20,30000,1600,('kahire','**Kahire** nerede? Nil’in denize yaklaştığı yer.'),('delhi','**Yeni Delhi** nerede?'),('meksiko','**Meksiko** nerede?'),('nairobi','**Nairobi** nerede? Ekvator üstünde, doğu kıyısına yakın.')),tag='Yap')

# ───────── 2
boyut=D('boyut','Yalan söyleyen harita',10,
 A('Portakalın kabuğu',
  KR('Küreyi soy, düz masaya ser. Kabuk **yırtılır** ya da esner. Yırtmadan düz harita yapmanın yolu yoktur; her harita bir şeyi bozar: ya alanı, ya açıyı, ya uzaklığı.',20,25),
  dict(b='**Mercator**, 1569. Denizci için yapıldı: pusulayla çizdiğin yön düz çizgi kalır. Bedeli: kutba yaklaştıkça her şey **şişer**. Telefon haritaları da uzaktan bakınca çoğu kez budur.',yeni=1,a=dict(m=ob('dhmerc',240,145,izg=1))),
  dict(b='Ekvatorda doğru, 60 derecede kenarlar iki, alan **dört kat** büyük. Grönland, Afrika kadar görünür. Aslında kaç katı? Tut ve kendin indir.',yeni=1,a=dict(m=ob('dhmerc',240,145,il='GRL:#c8372d '+' '.join(k+':#2f7d43' for k in AF.split()),yaz='Grönland@-41,74|Afrika@20,5')))),
 dict(t='dhboy',h='Tut ve ekvatora indir',tur=[
  dict(b='**Grönland**. Afrika’nın ortasındaki daireye taşı.',kim='GRL',hedef=[22,4],hedefad='Afrika',o=['Afrika 14 kat büyük','İkisi aşağı yukarı eşit','Grönland daha büyük'],ex='Grönland 2,2 milyon, Afrika **30 milyon** kilometrekare.'),
  dict(b='**Türkiye**. Kuzey Avrupa’ya, İskandinavya’nın üstüne taşı: bu kez büyüyecek.',kim='TUR',hedef=[15,63],hedefad='İskandinavya',o=['Norveç’in iki katı','Norveç’in yarısı','İsveç’in üç katı'],ex='Türkiye 783 bin, Norveç 385 bin kilometrekare. Batı ucumuz Oslo’ya konsa doğu ucumuz Finlandiya’yı geçerdi.'),
  dict(b='**Kongo DC**, ekvatorda, küçük görünen bir ülke. Avrupa’nın ortasına taşı.',kim='COD',hedef=[14,50],hedefad='Orta Avrupa',o=['Batı Avrupa’nın çoğunu örter','Yalnız Almanya kadar','İsviçre kadar'],ex='2,3 milyon kilometrekare: Fransa, Almanya, İspanya, İtalya ve Polonya’nın toplamı kadar.')]),
 B('kartlar','Aynı küre, başka düz',
  ZZ('Alanı doğru','Gall-Peters: ülkelerin **alanı** gerçek oranında, ama şekiller uzamış. Kıta büyüklüğü karşılaştırmak için.',i='alan',a=kt(240,140,'alan ✓\nşekil ✗',220,110,'#dcefdf',z1=30)),
  ZZ('Yönü doğru','Mercator: açı doğru, alan yanlış. Denizci ve sokak haritası için.',i='yön',a=kt(240,140,'yön ✓\nalan ✗',220,110,'#dfe6f2',z1=30)),
  ZZ('Uzlaşma','Winkel, Robinson: her şey **biraz** yanlış, hiçbir şey çok yanlış değil. Duvar haritaları çoğunlukla böyle.',i='biraz biraz',a=kt(240,140,'hepsi ≈',220,110,'#fff1cc',z1=34)),
  ZZ('Bizimki','Bu kurstaki harita 40. enlemde doğru; kuzeyde ülkeler yanlara doğru geniş. Uzaklıkları ise hep **küre üstünden** ölçüyoruz.',i='bu kursta',a=ob('ghharita',240,145,en=20,boy=15,km=36000,bolge=KITA,boladi=0))),
 tani('Haritaya sor',
  q3('Bir haber sitesi: “**Rusya, Afrika kadar büyük**.” Haritada da öyle görünüyor. Kontrol?',dict(m=ob('dhmerc',240,145,il='RUS:#c8372d '+' '.join(k+':#2f7d43' for k in AF.split()))),['Afrika neredeyse iki katı','Doğru, haritada görünüyor','Rusya daha da büyük'],'Rusya 17, Afrika 30 milyon kilometrekare. Kuzeydeki ülkenin büyüklüğünü haritadan değil **sayıdan** oku.',['','Mercator kuzeyi şişirir.','En geniş ülke o, ama kıta değil.']),
  q3('Yürüyerek gezeceğin bir şehrin haritasında bu bozulma **sorun mu**?',dict(a=yazi(240,140,'5 km',60,OR)),['Hayır, küçük alanda fark sıfır','Evet, sokaklar yarı yarıya kısalır','Yalnız kışın sorun'],'Beş kilometrede yeryüzü düz sayılır. Bozulma, **uzaktan** bakınca başlar.',['','Aynı şehirde her yer aynı oranda büyür.','Mevsimle ilgisi yok.'])),tag='Yap')

# ───────── 3
saat=D('saat','Dünya saati',9,
 A('Işık gezer, biz bekleriz',
  KR('Dünya 24 saatte bir döner: saatte **15 derece**. Doğudaki kent güneşi önce görür. Kabaca her 15 boylam bir saat.',35,25,'TUR',yaz='İstanbul@29,41|Delhi@77,28|Londra@0,51.5'),
  M('Enlem (yatay) **iklimi** söyler: ekvator sıcak, kutup soğuk. Boylam (dikey) **saati** söyler. İkisi birlikte adresindir: İstanbul 41 kuzey, 29 doğu.',30,30,20000,cizgi='-60,41 0,41 60,41 110,41:#2f76a8:3:1|29,75 29,40 29,0 29,-35:#c8372d:3:1',yaz='41° kuzey@-25,45|29° doğu@43,8|İstanbul@38,46')),
 B('kartlar','Kuralın bozulduğu yerler',
  M('Çin beş dilim genişliğinde ama **tek saat**. Batısında kışın güneş saat onda doğar.',36,102,7500,t='Çin',i='bir ülke, bir saat',il='CHN'),
  M('Hindistan’da fark **buçuklu**: Türkiye’den iki buçuk saat ileri. Nepal ise üç saate çeyrek kala: 2 saat 45 dakika.',24,82,5200,t='Buçuklu saat',i='yarım saat',il='IND:#e0662c NPL'.replace(':#e0662c','')),
  M('Fransa haritada tek dilim; deniz aşırı topraklarıyla **on iki** saat dilimi: dünya birincisi. Rusya on bir, ABD de on bir.',20,-10,36000,t='Rekor',i='on iki dilim',il='FRA PYF NCL ATF WLF SPM'),
  KR('180. boylamda gün değişir. Batıya geçen bir gün **ileri**, doğuya geçen bir gün **geri** gider. Çizgi, adaları bölmesin diye zikzak yapar.',-178,-8,'FJI KIR WSM TON',t='Gün çizgisi',i='bugün ile yarın',yaz='bugün@-160,18|yarın@166,18',rota='180,60 180,-50')),
 dict(t='dhsaat',h='Herkes uyanıkken ara',tur=[
  dict(b='Tokyo’daki fabrika ile **iş saatinde** (09–18) konuşacaksın; sen de iş saatindesin.',kent=['ist','tok'],ar=[9,18],ex='İstanbul’da 09–12 arası. Öğleden sonra ararsan orada herkes **eve gitmiştir**.'),
  dict(b='New York’taki kuzeninle görüntülü. İkiniz de **uyanık** olun: 09–23 arası.',kent=['ist','nyc'],ar=[9,23],ex='İstanbul’da 17’den sonra. Batıdakini **akşam**, doğudakini **sabah** ara.'),
  dict(b='Üç kişilik toplantı: Londra, İstanbul, Sidney. Kimse 07’den önce, 23’ten sonra olmasın. (Ocak ayı)',kent=['lon','ist','sid'],ar=[7,23],ex='İstanbul’da 10 ile 15 arası. Üç kıta olunca aralık daralır; Los Angeles da katılsa **hiç kalmaz**.')]),
 tani('Uçuş ve saat',
  q3('İstanbul’dan 13.00’te kalktın, New York’a **on saatlik** uçuş, fark sekiz saat. Orada saat kaçta inersin?',dict(a=ob('ucak',240,120,s=1.6)),['15.00: güneşle yarıştın','23.00: on saat geçti','07.00: ertesi sabah'],'13 + 10 = 23, eksi 8 = **15.00**. Gün uzadı; dönüşte o saatler gece olarak geri alınır.',['','İstanbul’da öyle.','Fark ters yönde.']),
  q3('Uçak biletinde “varış **+1**” yazıyor.',dict(a=ob('belge',240,140,w=180,h=150,t='+1',z1=40)),['Ertesi gün varıyorsun','Bir saat rötar var demektir','Bir aktarma var'],'Biletteki saatler hep **o şehrin** saatidir. Otelini yanlış güne ayırma.',['','Rötar biletin üstünde yazmaz.','Aktarma ayrı satırda yazar.'])),tag='Yap')

# ───────── 4
bati=D('bati','Batı ve Güney Avrupa',10,
 A('Avrupa’nın iskeleti',
  M('Küçük kıta, çok kıyı: hiçbir yer denizden çok uzak değil. Üç büyük yarımada güneye sarkar: **İber**, **İtalya**, **Balkan**. Bir çizme, bir yumruk, bir el.',47,10,4200,il='ESP PRT ITA GRC ALB BGR MKD SRB BIH HRV MNE KOS',yaz='İber@-4,40|İtalya@12.8,43|Balkan@22,42.5'),
  F('Ortada **Alpler**: Fransa, İsviçre, İtalya, Avusturya. Ren, Rhône, Po ve Tuna’ya karışan sular buradan iner. Kuzeyi serin ve yağmurlu, güneyi zeytinlik.','alpler')),
 gez('Batı ve güney','On başkent. **Başkent hangisi, en büyük şehir hangisi?** Her zaman aynı değil.',46.5,4,3900,'londra paris amsterdam bruksel berlin bern viyana madrid lizbon roma',
  [('Trafik levhaları iki dilde, sokakta **AB çalışanları**, akşam patates kızartması ve waffle.','bruksel','Belçika: Hollandaca ve Fransızca.','Fransa ile Hollanda arasında.'),
   ('Havalimanında inerken deniz seviyesinin **altına** indin.','amsterdam','Schiphol −3 metre.','Kuzey Denizi kıyısı.'),
   ('Şehrin ortasında bir çizgi geçtin, **başka ülkedesin**; pasaport soran yok.','roma','Vatikan, 0,44 kilometrekare.','Çizmenin ortası.'),
   ('Tramvay yokuşta, gökte martı, akşam güneşi **okyanusa** batıyor.','lizbon','Avrupa’nın batı ucu.','Yarımadanın en solu.')]),
 ilk('Hangi ülke?',46,6,3600,('CHE','Denize kıyısı yok, dört resmî dil, Alpler’in ortası.','İsviçre. Kuzeyde benzer adlı başka bir ülke daha var; dikkat.'),('PRT','Avrupa’nın batı ucundaki dikdörtgen.','Portekiz: Brezilya’nın diline adını veren küçük ülke.'),('AUT','Viyana’nın ülkesi; Avustralya **değil**.','Avusturya. Kangurusu olmayan.'),('NLD','Laleler, setler, bisiklet.','Hollanda.'),('IRL','Büyük adanın batısındaki öteki ada; yeşil.','İrlanda. Adanın kuzeydoğusu Birleşik Krallık’ın.')),tag='Yap')

# ───────── 5
kuzey=D('kuzey','Kuzey: fiyort, göl, ada',8,
 A('Işığın ülkeleri',
  F('**İskandinavya**: Norveç, İsveç, Danimarka. Finlandiya ve İzlanda da katılınca “Nordik”. Yazın gece olmayan, kışın gündüz olmayan kentler. Buzullar vadileri oydu, deniz doldurdu: fiyort.','fiyort'),
  M('Oslo ile Roma aynı boylamda, ama enlem farkı on sekiz derece. Norveç’in güneyini tutup çevirirsen kuzey ucu **Roma’ya** değer: kuzey–güney 1.750 kilometre.',56.5,14,6000,cizgi='7,58 10.75,59.9 14,65 20,69.5 27,71:#c8372d:5|7,58 9,52 11,46 12.5,41.9:#2f76a8:5:1',yaz='Norveç@11,63|Roma@15,41.9'),
  F('Sıcak su kuzeye akar: Meksika Körfezi’nden gelen akıntı yüzünden Norveç limanları **donmaz**; aynı enlemdeki Grönland buzun altında. İzlanda ise yerden ısınır.','izlanda')),
 gez('Kuzeyin başkentleri','Altı başkent. Beşinin bayrağında aynı desen var: yan yatmış **haç**.',61,10,3700,'reykjavik oslo stockholm kopenhag helsinki tallinn',
  [('Diz boyu kar, saunadan göle atlıyorlar, dilde tek tanıdık sözcük yok.','helsinki','Finlandiya.','Göllerle delik deşik olan ülke.'),
   ('Köprüyle denizin ortasına gittin, yol **suyun altına** girdi, başka ülkede çıktın.','kopenhag','Öresund: yarısı köprü, yarısı tünel.','İskandinavya’nın en güneyi.'),
   ('Evin musluğundan kükürt kokulu sıcak su akıyor.','reykjavik','Isınma yerin altından.','Atlas Okyanusu’nun ortasında bir ada.')]),
 ilk('Kuzey bilmecesi',61,18,3600,('SWE','Nobel’in ve mobilya mağazasının ülkesi; İsviçre **değil**.','İsveç.'),('FIN','Rusya’yla 1.340 kilometre sınırı var.','Finlandiya.'),('LVA','Üç Baltık’ın **ortancası**.','Letonya: Estonya, Letonya, Litvanya.'),('DNK','Almanya’nın üstündeki küçük yarımada.','Danimarka; Grönland’la birlikte sayılırsa dev bir krallık.')),
 tani('Kuzey mantığı',
  q3('Haziranda Oslo’da saat 23.00, dışarıda **kitap okuyabiliyorsun**. Aralıkta aynı saatte?',dict(a=ob('daire',240,150,w=44,c='#f2b83a'),b=ob('cizgi',40,170,x2=440,y2=170,c='#5f8aa0',w=5)),['Öğleden sonra 15.30’dan beri karanlık','Yine aydınlık','Kar yüzünden aydınlık'],'Eksen eğik: yazın kuzey güneşe **yatar**, kışın sırtını döner.',['','Kışın gündüz altı saat.','Kar ışığı yansıtır, üretmez.']),
  q3('İzlanda’da patates seralarda, muz bile yetişiyor. **Nasıl**?',dict(a=ob('resim',240,140,n='dun-izlanda',w=260,cer=1)),['Sera yerin sıcağıyla ısınıyor','Hava aslında tropik kadar sıcak','Uçakla getirip dikiyorlar'],'Yılda birkaç ton, daha çok deneme. Ama domatesin çoğu gerçekten yerel.',['','Yaz ortalaması on derece.','Isı yerden geliyor.'])),tag='Yap')

# ───────── 6
dogu=D('dogu','Orta Avrupa, Balkanlar, doğu',10,
 A('Tuna boyunca',
  M('**Tuna**, Almanya’da doğar, on ülkeden geçer, Karadeniz’e dökülür. Kıyısında **dört başkent**: Viyana, Bratislava, Budapeşte, Belgrad. Dünyada başka böyle ırmak yok.',46.5,19,2300,cizgi='8.2,48 10,48.4 13.4,48.6 16.4,48.2 17.1,48.1 18.8,47.8 19,47.5 18.9,46 20.4,44.8 22.5,44.4 25.5,43.7 28,44.3 28.2,45.3 29.6,45.2:#2f76a8:6',yaz='Viyana@14.6,47.6|Bratislava@17.6,49|Budapeşte@21,47.6|Belgrad@21.8,45.4'),
  M('1991’den önce burada **iki** ülke azdı: Yugoslavya ve Çekoslovakya. İlki savaşlarla **yediye**, ikincisi bir imzayla ikiye ayrıldı. Yedincisi Kosova’yı bugün yüzden çok ülke tanıyor, tanımayan da var.',44.5,18.5,1700,il='SVN HRV BIH SRB MNE MKD KOS',yaz='Slovenya@14.6,46.2|Hırvatistan@16.6,45.5|Bosna@17.8,44.2|Sırbistan@20.9,44.2|K. Makedonya@21.7,41.5|Kosova@22.4,42.8|Karadağ@17.6,42.2')),
 gez('On başkent','Komşularımız ve onların komşuları. Çoğu İstanbul’dan **iki saat** uçuş.',48,22,3300,'varsova prag budapeste bukres sofya belgrad saraybosna atina kiev moskova',
  [('İki yaka, ortada Tuna, yakanın birinde **Osmanlı hamamı**.','budapeste','Buda ve Peşte.','Macaristan.'),
   ('Konuşulan dil Latince kokuyor, ama komşular **Slav**. Şehir adı Macar başkentiyle karışır.','bukres','Romanya, Slav denizinde Latin adası.','Karadeniz’in batısı.'),
   ('Eski köprüden gençler ırmağa atlıyor; başkent iki saat uzakta. **Başkent** hangisi?','saraybosna','Köprü Mostar’da; ülke Bosna-Hersek.','Adriyatik’in doğusundaki dağlar.')]),
 ilk('Haritada bul',46,22,2900,('POL','Almanya ile Beyaz Rusya arası; Varşova.','Polonya.'),('HRV','Adriyatik kıyısında **bumerang** biçimli ülke; Dubrovnik.','Hırvatistan.'),('MDA','Romanya ile Ukrayna arasına sıkışmış, denize birkaç yüz metre kala biten ülke.','Moldova.'),('ALB','Adriyatik’in ağzında, İtalya’nın topuğunun karşısı.','Arnavutluk.'),('SVK','Çekya’nın 1993’te ayrıldığı kardeşi.','Slovakya; Slovenya ile karışır.')),tag='Yap')

# ───────── 7
ortadogu=D('ortadogu','Orta Doğu ve Kafkasya',9,
 A('Beş denizin arası',
  M('Karadeniz, Hazar, Akdeniz, Kızıldeniz, Basra Körfezi. Bu beş suyun arasında üç büyük dil: **Türkçe**, **Farsça**, **Arapça**. Birbirinin akrabası değiller; İranlıya Arapça konuşma.',32,43,4300,boya='TUR:#e08a5a AZE:#e08a5a IRN:#6fa36a '+' '.join(k+':#c9b45a' for k in 'SYR IRQ LBN JOR SAU YEM OMN ARE QAT BHR KWT EGY PSX'.split()),lejek='#e08a5a=Türkçe ailesi|#c9b45a=Arapça|#6fa36a=Farsça',lejyer='sag'),
  M('Üçte ikisi çöl. Su nerede ise insan orada: **Nil**, **Fırat**, **Dicle**. Körfez ülkeleri içme suyunu denizden arıtır; içindeki tuzu ayırmak petrol ister.',30,42,3800,cizgi='39,39.6 38.2,37 40,35 42.5,33.8 44.5,32.2 47.4,31:#2f76a8:5|40.4,38.4 42,37.2 43.3,35.8 44.4,33.3 46.5,32 47.4,31:#2f76a8:5|32.5,23 32.7,26 31,29 31.2,31.4:#2f76a8:5',yaz='Fırat@38.6,35.6|Dicle@45.3,35.2|Nil@30,27')),
 gez('Komşular ve ötesi','On yer. **Kaç saat, hangi dil, neyiyle ünlü?**',33,46,4000,'tiflis erivan baku tahran bagdat sam petra riyad dubai hurmuz',
  [('Türkçe konuştun, cevap **Türkçe’ye çok yakın** geldi. Rüzgâr denizden, petrol kokuyor.','baku','Azerbaycan.','Hazar’ın batı kıyısı.'),
   ('Daracık bir kanyondan yürüdün, birden pembe kayaya oyulmuş **bir tapınak**.','petra','Ürdün.','Kızıldeniz’in kuzey ucuna yakın.'),
   ('Tankerler sıra bekliyor. Buranın kapanması **benzin fiyatını** bir gecede oynatır.','hurmuz','Körfez petrolünün tek deniz çıkışı.','Körfezin ağzındaki dar yer.')]),
 ilk('Kim kim?',30,46,3700,('OMN','Yarımadanın güneydoğu köşesi, Hürmüz’ün bir yakası.','Umman.'),('YEM','Arap Yarımadası’nın güneybatısı; Bab el-Mendeb’in kıyısı.','Yemen: kahveye adını veren Moka limanı burada.'),('JOR','Petra’nın ülkesi; denize kıyısı **26 kilometre**.','Ürdün.'),('QAT','Körfeze uzanan başparmak.','Katar.'),('GEO','Karadeniz’in doğu ucu, Kafkaslar’ın güneyi.','Gürcistan.')),
 tani('Doğru bilinen yanlış',
  q3('Bir arkadaşın “İranlılar **Arap**” dedi. En kısa düzeltme?',dict(**ODA,a=kisi(150,c='#6fa36a'),b=ob('balon',330,100,t='Salam!')),['Dilleri Farsça, Avrupa dillerinin uzak akrabası','Evet, alfabeleri aynı olduğu için Arap sayılırlar','Türkçe konuşurlar'],'Alfabe **giysidir**, dil gövde. Farsça “birader”, İngilizce “brother”.',['','Osmanlıca da aynı harflerle yazılırdı.','Bir bölümü evdeki dili olarak konuşur, resmî dil Farsça.']),
  q3('Dubai’ye uçuyorsun. Formda “ülkenin **başkenti**” soruluyor.',dict(a=ob('resim',240,140,n='dun-dubai',w=190,cer=1)),['Abu Dabi','Dubai','Doha'],'Birleşik Arap Emirlikleri yedi emirliğin birliği. En ünlü şehir başkent **olmayabilir**.',['','En ünlüsü.','O Katar’ın.'])),tag='Yap')

# ───────── 8
ortaasya=D('ortaasya','Orta Asya: bozkır ve İpek Yolu',8,
 A('Beş ülke, bir sonek',
  M('**-stan** Farsça “ülke, yer” demek. Kazakistan, Özbekistan, Türkmenistan, Kırgızistan Türk dilleri konuşur; **Tacikistan** Farsça. Hepsi 1991’de Sovyetler Birliği’nden ayrıldı.',44,66,4300,boya='KAZ:#e0a05a KAB:#e0a05a UZB:#e8b98a TKM:#d98f6a KGZ:#e6c07a TJK:#6fa36a',yaz='Kazakistan@67,48.5|Özbekistan@63,42.2|Türkmenistan@59,39.3|Kırgızistan@75,41.6|Tacikistan@71.2,38.6'),
  F('İki bin yıl boyunca ipek, kâğıt, barut, biber bu yoldan geçti. Deve günde 30 kilometre; Çin’den Akdeniz’e **bir yıl**. Kervanlar Semerkant’ta mal değiştirirdi.','semerkant'),
  M('Aral: 1960’ta Ege Bölgesi kadar bir göl. İki ırmak pamuk tarlalarına çevrildi. Su çekildi, **tuz fırtınası** kaldı. Kuzeydeki küçük parça bir setle geri kazanılıyor: balıkçılar döndü.',44.5,61,1500,goster='aral',yaz='1960 kıyısı@58,46.6',cizgi='58.4,45 58.6,46.4 60.6,46.8 61.8,46.2 61.6,44.6 60.6,43.6 59,43.6 58.4,45:#2f76a8:4:1')),
 gez('Bozkırın durakları','Altı yer. Adların sonundaki **-kent**, bizim kent.',44,76,5600,'semerkant astana biskek askabat aral ulanbatur',
  [('Gemi iskeleti gördün. Ama **deniz yok**, her yer kum.','aral','Eski liman Moynak’ta gemi mezarlığı.','Kazakistan–Özbekistan sınırı.'),
   ('Eksi otuz beş, dümdüz bozkır, ortasında **cam kuleler**.','astana','1997’de kuzeye taşınan başkent.','Kazakistan’ın kuzeyi.'),
   ('Bir çadırda kısrak sütü. En yakın komşu **40 kilometre**. Ülke iki dev arasında.','ulanbatur','Moğolistan: Rusya ile Çin arası.','Bozkırın doğusu.')]),
 ilk('Hangi -stan?',42,68,4200,('KAZ','Denize kıyısı olmayan **en geniş** ülke.','Kazakistan: Türkiye’nin üç buçuk katı.'),('UZB','Komşularının da hepsi denizsiz: denize ulaşmak için **iki sınır** geçmen gerek.','Özbekistan. Dünyada böyle iki ülke var; öteki Lihtenştayn.'),('TJK','Dili Farsça, yarısı 3.000 metrenin üstünde.','Tacikistan.'),('AFG','Eski Sovyet ülkesi değil; Hindukuş dağları, Kabil.','Afganistan.'),('PAK','İndus Irmağı boyunca; Urduca.','Pakistan.')),tag='Yap')

# ───────── 9
guneyasya=D('guneyasya','Güney Asya: çarpışan levha',9,
 A('Dağı kaldıran ülke',
  M('Hindistan bir zamanlar **adaydı**. Yılda 15 santim kuzeye kaydı, 50 milyon yıl önce Asya’ya çarptı. Arada kalan deniz tabanı kırıştı: Himalaya. Everest’in tepesinde deniz kabuğu fosili var.',18,78,6800,oklar='74,-8 76,2 78,16:#c8372d:8',yaz='Himalaya@86,30.5|Hindistan@78.5,22'),
  F('Everest 8.849 metre. Sınır tam zirveden geçer: güneyi Nepal, kuzeyi Çin. En yüksek **on dağın dokuzu** bu sıradadır; ikinci yükseklikteki K2 biraz batıda.','everest'),
  M('**Muson**: yazın kara ısınır, denizden nemli rüzgâr çeker; haziranda dört ay sürecek yağmur başlar. Pirinç, seçim, düğün, borsa: her şey yağmurun **gününe** bakar.',18,80,4600,oklar='62,6 68,10 73,16:#2f76a8:8|82,6 86,12 88,20:#2f76a8:8',yaz='haziran rüzgârı@68,3')),
 gez('Bir buçuk milyarın yanı','Yedi yer. Dünyada **dört kişiden biri** burada yaşıyor.',21,79,4300,'delhi agra mumbai karaci dakka everest kolombo',
  [('Tişörtünün etiketinde bu ülkenin adı var. Şehirde her yer ırmak, **sel** olağan.','dakka','Bangladeş: Ganj ile Brahmaputra’nın deltası.','Hindistan’ın doğusuna sarılı küçük ülke.'),
   ('Mermer kubbe, sabah pembe, öğlen beyaz, akşam altın.','agra','Tac Mahal: bir mezar.','Başkentin güneyinde.'),
   ('Ülkenin en büyük şehri, liman, 20 milyon; ama elçilikler **başka şehirde**.','karaci','Pakistan’ın başkenti İslamabad.','Umman Denizi kıyısı.')]),
 tani('Kalabalığı okumak',
  q3('Hindistan’da **yirmi iki** resmî dil var. Bir Tamil ile bir Pencaplı iş toplantısında hangi dili konuşur?',dict(**ODA,a=kisi(150,c='#b5483a'),b=kisi(330,c='#2f6a8a')),['Çoğu kez İngilizce','İkisi de kendi dilini konuşur, anlaşırlar','Sanskritçe'],'Hintçe kuzeyin dili; Tamilce onunla **akraba bile değil**. İki tarafa da eşit uzak dil köprü oldu.',['','Türkçe ile Fince kadar farklılar.','Sanskritçe bizim için Latince neyse o.']),
  q3('Haber: “Muson **on gün** gecikti.” İstanbul’daki pirinç ithalatçısı neden arıyor?',dict(m=ob('ghharita',240,145,en=20,boy=80,km=4600,il='IND')),['Hindistan en büyük pirinç satıcısı','Yağmur İstanbul’a da gelecek','Gemiler yağmurda gidemez'],'2023’te zayıf muson korkusuyla Hindistan bazı pirinçlerin satışını **yasakladı**; dünya fiyatı on beş yılın zirvesine çıktı.',['','Yerel bir rüzgâr.','Gemi yağmurdan korkmaz.'])),tag='Öğren')

# ───────── 10
gdasya=D('gdasya','Güneydoğu Asya: ada ülkeleri',9,
 A('Yirmi beş bin ada',
  M('İki parça: anakara (Tayland, Vietnam, Kamboçya, Laos, Myanmar) ve **adalar** (Endonezya, Filipinler, Malezya, Singapur, Brunei, Doğu Timor). Hepsi ekvatora yakın: yaz kış 30 derece.',7,112,5800,boya=' '.join(k+':#e0a05a' for k in 'THA VNM KHM LAO MMR'.split())+' '+' '.join(k+':#c98fae' for k in 'IDN PHL MYS SGP BRN TLS'.split()),lejek='#e0a05a=anakara|#c98fae=ada ülkeleri',lejyer='sag'),
  M('**Ateş Çemberi**: Büyük Okyanus’un kıyısı boyunca yanardağ ve deprem. Endonezya’da 130 etkin yanardağ var. 2004 depremi 14 ülkede 230 bin kişiyi öldüren dalgayı doğurdu.',10,140,17000,cizgi='176,-38 178,-18 160,-9 145,-5 125,-8 105,-7 95,3:#c8372d:6|121,13 128,27 140,36 150,46 160,54 180,52:#c8372d:6',yaz='Ateş Çemberi@150,15'),
  M('Bir boğaz herkesin boğazı: **Malakka**. En dar yerinde 2,7 kilometre. Çin’in petrolünün çoğu, Japonya’nın arabaları buradan geçer. Singapur bu yüzden zengin.',3,103,2200,oklar='96,6.5 100,3.8 103,1.2 105,2.5 108,6:#c8372d:6',yaz='Malakka@99.4,2|Singapur@106.4,0.6')),
 gez('Sıcak ve ıslak','Sekiz durak.',8,111,4800,'bangkok angkor halong singapur kuala cakarta bali manila',
  [('Pirinç basamakları, tapınakta çiçek sunusu; ülkenin geri kalanının dini **farklı**.','bali','Endonezya Müslüman çoğunluklu, Bali Hindu.','Java’nın doğusundaki küçük ada.'),
   ('Ülkeyi baştan başa **bir saatte** geçtin. Yere çöp atmanın cezası ağır.','singapur','Bir şehir, bir ülke.','Yarımadanın ucu.'),
   ('Caddeler suyun altında, belediye **başkenti taşıyoruz** diyor.','cakarta','Yeraltı suyu çekildikçe zemin çöküyor.','Java adası.')]),
 ilk('Ada mı, anakara mı?',8,112,5200,('VNM','S biçimli ülke; iki ucu iki dev deltada.','Vietnam.'),('PHL','7.600 ada; adı bir İspanyol kralından.','Filipinler: II. Felipe.'),('MMR','Hindistan ile Tayland arası; eski adı Burma.','Myanmar.'),('LAO','Bölgede denize kıyısı **olmayan** tek ülke.','Laos.'),('MYS','Yarısı yarımadada, yarısı Borneo’da.','Malezya.')),tag='Yap')

# ───────── 11
doguasya=D('doguasya','Doğu Asya: Çin, Kore, Japonya',9,
 A('Doğuda kalabalık, batıda boş',
  M('Çin’i kuzeydoğudan güneybatıya bir çizgiyle böl: **Heihe–Tengchong**. Doğusu toprağın %43’ü, nüfusun **%94’ü**. Batısı çöl ve yayla. 1935’te bir coğrafyacı çizdi, bugün de değişmedi.',36,103,6000,il='CHN',cizgi='127.5,50.2 118,42 108,33 98.5,25:#c8372d:6:1',yaz='100 kişiden 6’sı@92,36|94’ü@114,32'),
  F('**Çin Seddi** tek duvar değil, iki bin yılda örülen parçalar; toplamı 21 bin kilometre. Uzaydan **görünmez**: çok uzun ama yol kadar ince. İlk Çinli astronot da baktı, göremedi.','set'),
  M('Japonya levhaların kavşağında: dünyadaki büyük depremlerin beşte biri. Binalar sallanmak için yapılır. 2011’de dalga 40 metreye çıktı.',37.5,138,2900,yaz='11 Mart 2011@146.4,38.4|Tokyo@142,35.2',cizgi='141,31 142.5,35 144,39 147,42.5:#c8372d:5')),
 gez('Altı dev şehir','Altı yer.',34.5,125,3600,'pekin sanghay hongkong seul tokyo fuji',
  [('Bavulun geldi, telefonun fabrikadan çıktı, konteyner dağları. **En büyük liman**.','sanghay','Yangtze Irmağı’nın ağzı.','Doğu kıyısının ortası.'),
   ('Metro haritasında “Kuzey’e 50 km” yazıyor; gençler askerlikten dönüyor.','seul','Dünyanın en sıkı sınırı bir saat ötede.','Yarımadanın güneyi.'),
   ('Şafakta 3.776 metre, tepede kuyruk; aşağıda bulut denizi.','fuji','Japonların bir kez çıkılır dediği dağ.','Tokyo’nun batısı.')]),
 koy('Yazısız Doğu Asya',34.5,122,4200,450,('pekin','**Pekin** nerede? Kıyıdan biraz içeride, kuzeyde.'),('seul','**Seul** nerede?'),('tokyo','**Tokyo** nerede?'),('hongkong','**Hong Kong** nerede? Güney kıyısı.')),
 tani('Alışveriş haritası',
  q3('Etikette “**Shenzhen**” yazıyor. Hong Kong’un hemen kuzeyindeki bu şehir 1980’de balıkçı kasabasıydı, bugün 17 milyon. Ne oldu?',dict(m=ob('ghharita',240,145,en=23,boy=113,km=1500,yaz='Shenzhen@113.6,23.2|Hong Kong@115,21.8')),['Yabancı fabrikaya açılan ilk bölge oldu','Büyük bir altın madeni bulundu','Başkent oraya taşındı'],'Limanın yanında, vergisi düşük bir **deneme alanı**. Kırk yılda dünyanın elektronik atölyesi.',['','Madeni yok.','Başkent Pekin.']),
  q3('Japonya’da trenler **bir dakika** gecikince özür diliyor, ama ülkede deprem bol. Hızlı tren depremde ne yapar?',dict(m=ob('ghharita',240,145,en=36,boy=138,km=1800)),['Sarsıntı gelmeden kendi durur','Hızlanıp bölgeden çıkar','Hiçbir şey, sürücü karar verir'],'Kıyıdaki algılayıcılar ilk zayıf dalgayı duyar; yıkıcı dalga gelene kadar **saniyeler** vardır, elektrik kesilir.',['','300 kilometre hızla en kötü fikir.','İnsan bu kadar hızlı değil.'])),tag='Yap')
