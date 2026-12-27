"""Dünya haritası, ikinci yarı: Afrika, Amerika, Okyanusya ve dünyanın nasıl işlediği."""
from dunya1 import *

# ───────── 12
kafrika=D('kafrika','Kuzey Afrika ve Sahra',8,
 A('Dünyanın en büyük sıcak çölü',
  F('**Sahra**: ABD ya da Çin kadar geniş, on bir ülkeye yayılır. Yalnız beşte biri kum; gerisi taş, çakıl, dağ. Fotoğraf uzaydan: kızıl leke kum, sağ üstteki yarık Kızıldeniz.','sahra'),
  M('Altı bin yıl önce burada **göller ve suaygırları** vardı; kaya resimlerinde yüzen insanlar çizili. Dünya’nın eğimi yavaşça değişti, muson güneye kaydı.',22,10,6200,yaz='Sahra@8,24|Sahel@8,14.5',cizgi='-16,17 0,16 15,15.5 30,15 38,17:#6f9a55:5:1'),
  M('Çölün güney kıyısı **Sahel**, “kıyı” demek. Yeşil ile kumun sınırı. Yağmur bir yıl gelmezse 100 milyonu aşkın insan göçer. Haberlerde bu adı duyunca haritada bu şeride bak.',14,8,5600,il='SEN MRT MLI BFA NER TCD SDN',yaz='Senegal@-14.5,14.6|Mali@-3,18|Nijer@9,18|Çad@18.6,16|Sudan@30,16')),
 gez('Nil’den Atlas’a','Altı yer. Afrika’nın kuzeyi Arapça ve **Berberice** konuşur.',24,14,6200,'kahire suveys cezayir marakes hartum dakar',
  [('İki ırmak birleşiyor: biri çamurlu mavi, biri açık. Bir süre **karışmadan** yan yana akıyorlar.','hartum','Beyaz Nil ve Mavi Nil.','Mısır’ın güneyindeki ülke.'),
   ('Kahverengi suyun iki yanında yeşil şerit, sonra birden **çöl**. Piramit pencereden görünüyor.','kahire','Nüfus Nil’in kenarında.','Kıtanın kuzeydoğusu.'),
   ('Ülkenin en ünlü şehrindesin; ama ne başkent ne de en büyük şehir.','marakes','Rabat başkent, Kazablanka en büyük.','Atlas Dağları’nın eteği.')]),
 ilk('Hangi ülke?',24,14,6000,('DZA','Afrika’nın **en geniş** ülkesi.','Cezayir: Türkiye’nin üç katı.'),('LBY','Mısır’ın batısı; nüfusu İstanbul’un yarısı bile değil, petrolü kıtanın en çoğu.','Libya.'),('TUN','Kuzeyin küçük ülkesi; antik **Kartaca** burada.','Tunus.'),('NER','Sahel’de, denize kıyısı yok. Güneyindeki kalabalık komşusuyla adı karışır.','Nijer; komşusu Nijerya.')),tag='Yap')

# ───────── 13
afrika=D('afrika','Sahra’nın güneyi',10,
 A('Cetvelle çizilen kıta',
  M('1884–85, Berlin. On dört ülke masaya oturdu, Afrika’yı **aralarında** paylaştı; odada tek Afrikalı yoktu. Sınırların yarıya yakını düz çizgi ya da enlem boylam: halkları ortadan böldü.',1,18,13300,boya=' '.join(k+':#d99a9a' for k in 'EGY SDN SDS KEN UGA ZMB ZWE BWA ZAF GHA NGA SLE GMB SOL MWI TZA'.split())+' '+' '.join(k+':#9ab0d9' for k in 'DZA TUN MAR MRT SEN MLI NER TCD CAF COG GAB GIN CIV BFA BEN MDG'.split())+' '+' '.join(k+':#a9cf9a' for k in 'AGO MOZ GNB'.split())+' COD:#e0c060 LBY:#c9a0c9 ERI:#c9a0c9 SOM:#c9a0c9 CMR:#9ab0d9 TGO:#9ab0d9 NAM:#d99a9a',lejek='#d99a9a=İngiliz|#9ab0d9=Fransız|#a9cf9a=Portekiz|#e0c060=Belçika|#c9a0c9=İtalyan'),
  T('İki ülke bu paylaşımın dışında kaldı: **Etiyopya** (1896’da İtalya’yı yendi) ve **Liberya** (Amerika’dan dönen eski köleler kurdu). Bugün Afrika’da 54 ülke var; 2 binden çok dil.',yeni=1,a=ob('ghharita',240,145,en=1,boy=18,km=13000,il='ETH LBR',boladi=0,bolge='',yaz='Etiyopya@40,9|Liberya@-9.5,3.4'))),
 gez('Ekvatorun iki yanı','Sekiz yer. Afrika’nın yaş ortancası **19**: dünyanın en genç kıtası.',-6,24,8800,'addis nairobi kilimanjaro lagos kinsasa viktorya kap antan',
  [('Takvimde **on üç** ay var, kahve seremonisi bir saat sürüyor.','addis','Etiyopya: beş altı günlük on üçüncü ay.','Kıtanın boynuzu.'),
   ('Ekvatora çok yakınsın ama tepede **buz** görüyorsun.','kilimanjaro','Her 1.000 metrede hava altı derece soğur.','Kenya’nın güneyindeki ülke.'),
   ('Trafik dört saat, film sektörü Hollywood’dan kalabalık, her yer **genç**.','lagos','Nollywood: Nijerya.','Gine Körfezi kıyısı.'),
   ('Hayvanların onda dokuzu yalnız burada. İlk yerleşenler okyanusun **öbür ucundan** gelmiş.','antan','Madagaskar; dili Endonezya dilleriyle akraba.','Kıtanın doğusundaki büyük ada.')]),
 ilk('Kıtada bul',0,20,8600,('ETH','Hiç sömürge olmamış, denize kıyısız dağ ülkesi.','Etiyopya. 1993’te Eritre ayrılınca kıyısını yitirdi.'),('NGA','Kıtanın en kalabalığı.','Nijerya.'),('COD','Ekvatorda dev ülke; kobalt.','Kongo Demokratik Cumhuriyeti.'),('KEN','Koşucular, safari, çay.','Kenya.'),('LSO','Başka bir ülkenin **tamamen içinde** kalan dağ ülkesi.','Lesotho; Güney Afrika’nın ortasında.')),
 tani('Kıtaya “ülke” demek',
  q3('Haber: “**Afrika’da** salgın var, tatilini iptal et.” Biletin **Fas’a**, salgın Kongo’da.',dict(m=ob('ghharita',240,145,en=12,boy=10,km=9500,il='MAR COD',boladi=0)),['Uzaklığa bakarım: 5 bin kilometre','İptal ederim, aynı kıta sonuçta','Haber yalandır'],'İstanbul–Londra’nın iki katı. “Afrika” demek, “Avrasya’da yağmur var” demek gibi.',['','Kıta 30 milyon kilometrekare.','Haber doğru, yeri başka.']),
  q3('Neden birçok Afrika sınırında aynı dili konuşan köyler **iki ülkede**?',dict(m=ob('ghharita',240,145,en=2,boy=20,km=9000,sinir=1)),['Sınırı orada yaşamayanlar çizdi','Köyler sonradan taşındı','Irmaklar yer değiştirdi'],'Bağımsızlık gelince ülkeler çizgilere dokunmamaya **söz verdi**: değiştirmek daha çok savaş demekti.',['','Köyler yerinde, çizgi geldi.','Çoğu çizgi ırmak bile değil.'])),tag='Yap')

# ───────── 14
kamerika=D('kamerika','Kuzey Amerika',9,
 A('Üç ülke, tek kıta',
  M('Kanada, ABD, Meksika. Batıda **Kayalık Dağlar**, ortada dümdüz tahıl ovası, doğuda eski, alçak dağlar. Kuzeyden güneye duvar yok: kutup havası bir gecede Teksas’a iner.',45,-98,7600,cizgi='-128,58 -116,50 -110,42 -106,36:#8a5a30:7|-85,34 -79,39 -72,44:#8a5a30:5',yaz='Kayalık Dağlar@-122,45|Büyük Ova@-97,42|Appalaş@-76,36.5',oklar='-105,60 -101,48 -98,34:#2f76a8:7'),
  F('Bu yüzden dünyadaki hortumların çoğu burada: kuzeyin soğuk kuru havası, Meksika Körfezi’nin sıcak nemlisiyle ovada **çarpışır**. Arizona’da ise ırmak tabakaları iki milyar yıl geriye kesmiş.','kanyon')),
 gez('Kıyıdan kıyıya','Yedi yer. ABD’de saat farkı üç: New York’ta öğle, Los Angeles’ta **sabah dokuz**.',41,-98,6800,'newyork washington losangeles kanyon ottawa vankuver meksiko',
  [('Meclis burada, ama şehir **hiçbir eyalette** değil.','washington','Columbia Bölgesi.','New York’un güneyi.'),
   ('Levhalar **Fransızca ve İngilizce**. Şehir ülkenin en büyüğü değil.','ottawa','Kanada iki resmî dilli.','Büyük Göller’in doğusu.'),
   ('Şehir merkezi eğri büğrü çöküyor; altında **kurutulmuş göl** var.','meksiko','Aztek başkenti adadaydı.','Kıtanın güneyi, 2.240 metre yüksekte.')]),
 koy('Yazısız kıta',42,-98,6800,650,('newyork','**New York** nerede?'),('losangeles','**Los Angeles** nerede?'),('vankuver','**Vancouver** nerede?'),('washington','**Washington** nerede? Dikkat: kuzeybatıda aynı adlı bir **eyalet** var, onu sormuyorum.')),
 tani('Büyüklüğü hissetmek',
  q3('New York’tan Los Angeles’a **arabayla** gideceksin, günde 8 saat sürerek.',dict(m=ob('ghharita',240,145,en=39,boy=-96,km=5400,cizgi='-74,40.7 -90,41.5 -105,39.7 -118,34:#c8372d:5',yaz='New York@-74,43|Los Angeles@-114,31.6')),['Beş altı gün','Bir gün, sabah çıkıp gece varırım','Üç hafta'],'4.500 kilometre: İstanbul’dan **Lizbon’a** kadar.',['','Uçakla altı saat.','O bisikletle bile az değil.']),
  q3('Kanada dünyanın ikinci geniş ülkesi ama nüfusu **Polonya kadar**. İnsanlar nerede?',dict(m=ob('ghharita',240,145,en=58,boy=-95,km=8000,il='CAN',boladi=0)),['Onda dokuzu ABD sınırına yakın','Eşit dağılmış','Kuzey kıyısında balıkçılıkla geçinir'],'Sınıra 160 kilometreden yakın bir şeritte. Gerisi orman, göl, **tundra**.',['','Kuzeyde yüzlerce kilometre kimse yok.','Orası on ay buz.'])),tag='Yap')

# ───────── 15
oamerika=D('oamerika','Orta Amerika ve Karayip',8,
 A('İnce köprü',
  M('İki kıtayı bağlayan yedi küçük ülke: Guatemala, Belize, Honduras, El Salvador, Nikaragua, Kosta Rika, Panama. En dar yer **Panama**: iki okyanus arası 60 kilometre.',12.5,-84,2400,il='GTM BLZ HND SLV NIC CRI PAN',yaz='Guatemala@-90.4,15.6|Honduras@-86.4,15|Nikaragua@-85,12.9|Kosta Rika@-84.6,9.2|Panama@-80,7.4|El Salvador@-90,12.7|Belize@-87.4,17.4'),
  T('**Panama Kanalı** çukur değil, **merdiven**: gemi havuza girer, su dolar, gemi yükselir. 26 metre çıkıp göle ulaşır, öbür yandan iner. Her geçiş 200 milyon litre tatlı su harcar; kuraklıkta sıra uzar.',yeni=1,zf=ob('fon',240,145,z=-9,c='#cfe0e8'),a=ob('kutu',70,220,w=120,h=70,t='',c='#5f9ec4'),b=ob('kutu',160,200,w=60,h=110,t='',c='#5f9ec4'),c=ob('kutu',240,180,w=100,h=150,t='göl',c='#6fb0d4',tc='#fff',z1=22),d=ob('kutu',320,200,w=60,h=110,t='',c='#5f9ec4'),e=ob('kutu',410,220,w=120,h=70,t='',c='#5f9ec4'),g=ob('gemi',240,108,s=0.9),o1=ok(96,150,190,96),o2=ok(290,96,384,150)),
  M('**Karayip**: 7 binden çok ada; 13 bağımsız ülke, bir o kadarı ABD, Fransa, Hollanda, İngiltere toprağı. Haziran–kasım kasırga mevsimi: sıcak denizden enerji çeker, batıya yürür.',18.5,-72,3600,il='CUB JAM HTI DOM PRI BHS TTO',yaz='Küba@-79.5,23.4|Jamaika@-77.6,17|Haiti@-73.6,20.6|Dominik Cum.@-68.6,19.6|Porto Riko@-66.2,17.2',oklar='-50,13 -62,17 -74,21 -82,26:#c8372d:6')),
 gez('Tropik duraklar','Dört yer.',15,-85,4000,'chichen havana panama meksiko',
  [('Mart ekinoksu, öğleden sonra: merdivende gölgeden bir **yılan** iniyor.','chichen','Maya gökbilimi.','Meksika’nın doğuya çıkan yarımadası.'),
   ('Gemin yukarı çıkarılıyor, bir okyanustan **ötekine** geçiyorsun.','panama','82 kilometre, sekiz on saat.','İki kıtanın birleştiği yer.')],enaz=4),
 ilk('Karıştırmadan bul',15.5,-80,3800,('DOM','Aynı adanın **doğu** yarısı, İspanyolca.','Dominik Cumhuriyeti; ayrıca Dominika adlı küçücük bir ada ülkesi var.'),('HTI','Aynı adanın batısı; 1804’te **köleler** ayaklanıp kendi ülkesini kurdu.','Haiti: dünyanın ilk siyah cumhuriyeti.'),('CRI','1948’de **ordusunu kaldırdı**, parasını okula verdi.','Kosta Rika.'),('JAM','Reggae ve dünyanın en hızlı koşucusu.','Jamaika.')),tag='Yap')

# ───────── 16
gamerika=D('gamerika','Güney Amerika',9,
 A('Bir dağ, bir orman, bir dil çizgisi',
  M('Batı kıyısı boyunca **And Dağları**: 7 bin kilometre, dünyanın en uzunu. Doğusunda Amazon havzası. 1494’te İspanya ile Portekiz dünyayı bir çizgiyle paylaştı; doğusu Portekiz’e düştü. Brezilya bu yüzden **Portekizce** konuşur.',-20,-62,12000,cizgi='-73,10 -77,2 -78,-6 -72,-15 -68,-22 -70,-35 -72,-48 -69,-54:#8a5a30:8|-46.5,8 -46.5,-30:#c8372d:4:1',yaz='And@-81,-16|Amazon@-61,-4|1494 çizgisi@-41,3'),
  F('**Amazon**: ikinci en uzun, ama taşıdığı su sonraki yedi ırmağın toplamı kadar. Ağzı uzaydan: çamurlu su okyanusa yüz kilometrelerce karışır. Üstünde bir tek karayolu **köprüsü yok**.','amazon'),
  F('Güneyde kıta buza döner. Patagonya’da **Perito Moreno** buzulu günde iki metre ilerler, göle devrilir. Antarktika’ya bin kilometre.','buzul')),
 gez('On durak','Haritada soldan sağa değil, **yüksekten alçağa** düşün: And, orman, kıyı.',-18,-62,8600,'bogota kito machu lapaz santiago usuaya buenos iguazu rio manaus',
  [('Uçaktan indin, on adımda **nefesin** kesildi. Toplu taşıma havada, telin ucunda.','lapaz','3.650 metre.','Denize kıyısız dağ ülkesi.'),
   ('Ayaklarının biri kuzey, biri **güney** yarımkürede.','kito','Ekvador: ekvator.','Kıtanın kuzeybatısı.'),
   ('Aralıkta mangal, 32 derece, sokakta **tango**.','buenos','Güneyde aralık yazdır.','Atlas kıyısı, geniş bir ırmak ağzı.'),
   ('Şehre yol yok gibi; **okyanus gemisi** ormanın ortasına yanaşmış.','manaus','Atlas’tan 1.500 kilometre içeride.','Amazon’un ortası.')]),
 ilk('Kıtayı doldur',-20,-60,8200,('CHL','İp gibi: 4.300 kilometre uzun.','Şili.'),('BRA','Kıtanın yarısı; şili dışında… hayır, **ikisi hariç** herkesle komşu.','Brezilya: yalnız Şili ve Ekvador’la komşu değil.'),('BOL','Denizini 1880’lerde savaşta yitirdi; donanması **gölde**.','Bolivya, Titikaka Gölü.'),('URY','İki devin arasında küçük; ilk Dünya Kupası.','Uruguay, 1930.'),('SUR','Kıtanın küçüklerinden, **Hollandaca** konuşur.','Surinam.')),
 tani('Ters düz',
  q3('Ağustosta **kayak** yapmak istiyorsun, kuzeyde her yer yaz. Nereye?',dict(a=ob('dag',240,230,s=1.7)),['Şili ya da Arjantin And’ları','Kanada’nın Kayalık Dağları','Brezilya kıyısı'],'Millî takımlar yazın burada çalışır.',['','Orada da ağustos yaz.','Orası plaj.']),
  q3('Brezilya’da turist, garsona **İspanyolca** teşekkür etti.',dict(**ODA,a=kisi(150,c='#2f7d43'),b=ob('balon',330,100,t='Gracias!')),['Obrigado: Portekizce','Doğru, hepsi İspanyolca konuşur','Grazie'],'Kıtanın nüfusunun **yarısı** Portekizce konuşuyor.',['','Kıtanın öteki yarısı öyle.','İtalyanca.'])),tag='Yap')
gamerika['steps'][2]['tur'][1]['b']='Kıtanın yarısı. On iki ülkeden **ikisi hariç** hepsiyle komşu.'

# ───────── 17
okyanusya=D('okyanusya','Okyanusya ve kutuplar',8,
 A('Su kıtası',
  M('Avustralya, Yeni Zelanda, Papua Yeni Gine ve Büyük Okyanus’a serpilmiş on iki ada ülkesi. Hepsinin toplam nüfusu **46 milyon**: bir İspanya.',-20,155,10500,il='AUS NZL PNG FJI SLB VUT WSM TON KIR TUV NRU',yaz='Avustralya@134,-25|Yeni Zelanda@172,-46|Papua Yeni Gine@144,-3.5|Fiji@178,-21.5'),
  F('Avustralya hem ülke hem kıta. Ortası kızıl çöl; on kişiden dokuzu **kıyıda**. Yerli halkın kesintisiz kültürü 60 bin yıl: piramitlerden on üç kat eski.','uluru'),
  KR('Polinezyalılar pusulasız, yıldız ve dalgaya bakarak **bu boşluğu** geçti: Hawaii, Yeni Zelanda ve Paskalya Adası’nın üçgeni, Avrupa’nın üç katı.',-160,-10,yaz='Hawaii@-157,24|Paskalya@-109,-24|Yeni Zelanda@172,-42|Tahiti@-149,-14',rota='-157,21 -109,-27 172,-41 -157,21')),
 gez('Uzak güney','Dört yer.',-26,152,7600,'sidney uluru okland fiji',
  [('Herkes “başkent” sanıyor; opera binası **yelken** gibi.','sidney','Başkent Canberra.','Güneydoğu kıyısı.'),
   ('Yeni yıla dünyanın çoğundan **önce** girdin.','fiji','Gün çizgisinin batısı.','Haritanın sağ ucundaki adalar.'),
   ('İnsandan çok koyun, elli küçük yanardağ, iki **okyanus** arası şehir.','okland','Başkent Wellington.','Avustralya’nın güneydoğusundaki iki ada.')],enaz=4),
 A('İki kutup, iki ayrı şey',
  KR('**Kuzey Kutbu**: kara yok, donmuş **deniz**. Çevresinde ülkeler var. Buz inceldikçe yazın gemi yolu açılıyor: Asya–Avrupa arası üçte bir kısalır.',20,88,'GRL RUS CAN NOR',yaz='Kuzey Kutbu@178,83|Grönland@-41,69|Rusya@100,66'),
  KR('**Güney Kutbu**: kıta. Üstünde 2 kilometre buz, dünyanın tatlı suyunun yüzde yetmişi. Ordusuz, ülkesiz: 1959 anlaşmasıyla yalnız **bilime** ayrıldı. Türkiye’nin de burada geçici bir üssü var.',0,-88,yaz='Antarktika@0,-82')),
 tani('Kutup ayısı nerede?',
  q3('Bir çizgi filmde kutup ayısı **penguen** kovalıyor.',dict(a=kt(130,140,'ayı\nkuzey',150,90,'#dfe6f2',z1=26),b=kt(350,140,'penguen\ngüney',150,90,'#fff1cc',z1=26)),['Hiç karşılaşmazlar','Yalnız kışın karşılaşırlar','Grönland’da birlikte yaşarlar'],'Aralarında 20 bin kilometre var. Ekvatora yakın penguen de var: **Galapagos**.',['','Mevsim bu uzaklığı kapatmaz.','Orada yalnız ayı var.']),
  q3('Kuzey Kutbu’nun yüzen buzu erirse deniz neredeyse yükselmez; **Antarktika’nınki** erirse yükselir. Neden?',dict(a=ob('kutu',130,150,w=120,h=140,t='bardakta\nbuz',c='#dfeef6',z1=20),b=ob('kutu',350,150,w=120,h=140,t='tezgâhta\nbuz',c='#fff1cc',z1=20)),['Biri suda yüzüyor, öteki karada','Güneyin buzu daha soğuk','Kuzeyde buz tatlı değil'],'Bardağındaki buz eriyince su taşmaz. Tezgâhtaki buz bardağa **eklenirse** taşar.',['','Soğukluğu değil, yeri önemli.','İkisi de çoğunlukla tatlı.'])),tag='Yap')

# ───────── 18
bogaz=D('bogaz','Dünyanın düğüm noktaları',10,
 A('Her şey gemiyle gelir',
  T('Evindeki şeylerin **onda dokuzu** bir gemide yolculuk etti. Kamyondan yirmi kat ucuz. Ama okyanus geniş, geçitler dar: dünyanın ticareti birkaç kapıdan geçer.',**dict(zf=ob('fon',240,145,z=-9,c='#cfe0e8'),zz=ob('zemin',240,240,z=-8,c='#5f8aa0')),a=ob('gemi',240,250,s=1.9,an='salla')),
  F('23 Mart 2021. 400 metrelik **Ever Given** Süveyş’te rüzgârla yan döndü, kanalı tıkadı. Altı gün. Her gün 9 milyar dolarlık mal bekledi; kahveden mobilyaya raflar boşaldı.','evergiven')),
 dict(t='dhgemi',h='Kaptan sensin',tur=[
  dict(b='**Şanghay’dan Rotterdam’a** 20 bin kutu. En kısa yolu dokunarak kur.',bas='sha',son='rot',kapali=[],gor=[55,10,2.9],ex='Malakka, Bab el-Mendeb, Süveyş, Cebelitarık: dört dar kapı, **26 gün**.'),
  dict(b='Haber geldi: **Süveyş kapalı**. Aynı yük, yeni yol.',bas='sha',son='rot',kapali=['suv','pan'],gor=[55,8,2.75],ex='**Ümit Burnu**: on gün fazla. (Bu boyda gemi Panama havuzlarına sığmaz.) 2024’te Kızıldeniz’deki saldırılar yüzünden gemilerin çoğu aylarca Afrika’yı dolaştı.'),
  dict(b='**Los Angeles’tan New York’a**. Kara üstünden 4 bin kilometre, denizden?',bas='lax',son='nyc',kapali=[],gor=[-70,-4,2.5],ex='**Panama** ile 13 gün; Güney Amerika’yı dolaşan eski yol 34 gün.')]),
 B('kartlar','Altı kapı',
  M('Asya’nın kapısı. En dar yeri 2,7 kilometre. Dünya ticaretinin dörtte biri.',2.6,101.5,1700,t='Malakka',i='2,7 km',yaz='Malezya@102.6,4.4|Sumatra@99.5,0.2'),
  M('Körfez petrolünün tek deniz çıkışı. Yedek yolu, **boru hattı**, ancak bir bölümünü taşır.',26.6,56.2,900,t='Hürmüz',i='33 km',yaz='İran@56.6,28.4|Umman@57.2,24.2'),
  M('Kızıldeniz’in güney kapısı; adı Arapça “gözyaşı kapısı”.',12.6,43.4,900,t='Bab el-Mendeb',i='29 km',yaz='Yemen@44.6,14.4|Cibuti@42.4,11.4'),
  M('Akdeniz’in Atlas’a açıldığı yer: iki kıta arası **14 kilometre**.',36,-5.5,700,t='Cebelitarık',i='14 km',yaz='İspanya@-5.2,37.2|Fas@-5.2,34.8'),
  M('Karadeniz’in tek kapısı. 1936 **Montrö Sözleşmesi**: ticaret gemisine açık, savaş gemisine sınırlı. En dar yeri 700 metre.',40.9,28.6,800,t='Türk Boğazları',i='700 m',yaz='İstanbul Boğazı@30.6,41.4|Çanakkale@27.4,39.7'),
  M('İki okyanusun merdiveni. Kuraklıkta günlük geçiş **yarıya** iner.',9,-80,900,t='Panama',i='havuzlu',yaz='Atlas@-79.6,10.4|Büyük Okyanus@-79.4,7.8')),
 tani('Fiyatın yolu',
  q3('Hürmüz’de gerginlik haberi çıktı, ama Türkiye petrolünün çoğunu **başka yerden** alıyor. Benzin neden yine artar?',dict(m=ob('ghharita',240,145,en=27,boy=54,km=2600)),['Petrolün fiyatı dünyada tek','Türkiye gizlice oradan alıyor','İstasyonlar fırsatçı, o yüzden'],'Oradan alan ülkeler başka satıcıya koşar, **herkesin** fiyatı artar. Tek bir dünya kazanı.',['','Kimden aldığımız belli.','Marj küçük bir pay.']),
  q3('Kargo sitesi: “Çin’den **gemiyle 45 gün**, uçakla 7 gün, 12 kat pahalı.” Bir klima şirketi yaz için ne yapar?',dict(a=ob('gemi',130,240,s=1.2),b=ob('ucak',350,110)),['Şubatta gemiyle sipariş verir','Haziranda gemiyle sipariş verir','Hepsini uçakla getirir'],'45 gün + gümrük + dağıtım. **Kış indiriminde** klima satılmasının nedeni.',['','Ağustosun sonunda gelir.','Kâr yakıta gider.'])),tag='Yap')

# ───────── 19
ucus=D('ucus','Uçak neden kuzeye sapıyor?',9,
 A('En kısa yol eğri görünür',
  dict(b='Uçuş ekranında çizgi hep **kavisli**. Pilot dolaşıyor mu? Hayır: küre üstünde en kısa yol, düz haritaya çizilince eğrilir. Adı **büyük daire**.',yeni=1,a=dict(m=ob('dhmerc',240,145,yaz='İstanbul@35,36|San Francisco@-112,32'))),
  KR('Aynı yol küre üstünde: **dümdüz**. Lastik bir ipi iki noktaya gersen buradan geçerdi.',-35,62,yaz='İstanbul@29,37|San Francisco@-122,34|Grönland@-41,74',rota='29,41 -122.4,37.8')),
 dict(t='dhucus',h='Pencereden ne görürsün?',tur=[
  dict(b='**İstanbul–San Francisco**, 13 saat. Yarı yolda hangisinin yakınından geçersin?',bas=['İstanbul',29,41],son=['San Francisco',-122.4,37.8],o=[['Grönland',-40,68],['Azor Adaları',-28,38.5],['Kanarya',-16,28]],ex='Norveç, Grönland, Kanada’nın kuzeyi. Pencere kenarında **sağ taraf** buzulları görür.'),
  dict(b='**İstanbul–Tokyo**.',bas=['İstanbul',29,41],son=['Tokyo',139.7,35.7],o=[['Sibirya',100,54],['Hindistan',78,24],['Tayland',101,16]],ex='Kazakistan’ın kuzeyi, Moğolistan. Rusya hava sahası kapalı olan şirketler güneyden dolanır: **iki üç saat** fazla.'),
  dict(b='**Dubai–Los Angeles**, 16 saat.',bas=['Dubai',55.3,25.2],son=['Los Angeles',-118.2,34],o=[['Kuzey Kutbu yakını',10,80],['Atlas ortası',-35,30],['Hawaii',-157,21]],ex='Neredeyse **kutbun üstünden**. Haritada iki kent yan yana duran iki uç; kürede arkadan komşu.')]),
 A('Giderken 11, dönerken 9',
  M('Yaklaşık 10 kilometre yukarıda batıdan doğuya esen bir hava ırmağı var: **jet akımı**, saatte 200 kilometre. New York’a giderken karşıdan, dönerken arkadan.',46,-20,8500,oklar='-75,44 -45,50 -15,53 15,49:#2f76a8:9',yaz='jet akımı@-30,56'),
  T('Uzaklığı kafadan bul: jet yolcu uçağı saatte yaklaşık **900 kilometre** gider. İstanbul–Londra 2.500 km, üç saat; İstanbul–Tokyo 9 bin, on saatten çok. Kalkış ve iniş için yarım saat ekle.',yeni=1,a=cb(110,50,'Londra','~3,5 sa'),b=cb(240,110,'Delhi','~6 sa'),c=cb(370,180,'Tokyo','~10,5 sa',c='#c8553d'))),
 tani('Bilet alırken',
  q3('İstanbul–New York bileti: gidiş **11 saat**, dönüş **9,5 saat**. Hata mı?',dict(m=ob('ghharita',240,145,en=46,boy=-20,km=8500,oklar='-75,44 -45,50 -15,53 15,49:#2f76a8:9')),['Hayır, dönüşte rüzgâr arkadan','Evet, aynı yol aynı sürer','Dönüşte daha hızlı bir uçak kullanılıyor'],'Doğuya uçmak kısa, ama **gece** kaybettirir. Batıya uçmak uzun, gün kazandırır.',['','Hava da hareket ediyor.','Uçak aynı.']),
  q3('Avustralya–Şili arası uçuş, haritada iki uçta. Dünya **yuvarlak** olmasaydı ne olurdu?',dict(a=yazi(240,140,'12,5 saat',52,OR)),['Bu uçuş 25 saat sürerdi','Aynı sürerdi','Uçak düşerdi'],'11 bin kilometre, güneyden. Düz haritada 25 bin görünür. Her hafta kalkan bu uçuş, **küreliğin** kanıtı.',['','Harita kenarını dolaşamazdı.','Düşmek için bir neden yok.'])),tag='Yap')

# ───────── 20
nufus=D('nufus','Sekiz milyar nerede?',9,
 A('Çemberin içi',
  M('Bu çemberin **içinde**, dışında kalan bütün dünyadan daha çok insan yaşıyor. Üstelik çoğu deniz. Muson yağmuru ve pirinç: bir tarladan yılda iki üç ürün.',22,105,12500,cizgi='105,57 128,52 142,38 146,20 140,2 125,-9 105,-13 85,-9 70,2 64,20 68,38 82,52 105,57:#c8372d:6'),
  M('Boş yerler: kuzeyin donu, çöller, dağlar, ormanlar. İnsanların yarısı toprağın **yüzde birinde**: şehirlerde. 2007’den beri kentliler köylülerden çok.',20,15,30000,yaz='Sibirya@100,64|Sahra@12,24|Kanada kuzeyi@-98,64|Avustralya içi@133,-24|Amazon@-62,-5')),
 fms('Hangisi daha kalabalık?','İki ülkeden kalabalığını seç. Haritadaki büyüklüğe **kanma**.',[('a','Birincisi'),('b','İkincisi')],
  ('👥','Bangladeş mi, Rusya mı?','a','170 milyona karşı 145. Bangladeş, Rusya’nın yüz on beşte biri kadar yerde.','Tişörtünün etiketi.'),
  ('👥','Kanada mı, Türkiye mi?','b','41 milyona karşı 86.','İnsanların onda dokuzu sınır şeridinde.'),
  ('👥','Nijerya mı, Almanya mı?','a','230 milyona karşı 84. 2050’de ABD’yi de geçmesi bekleniyor.','Genç kıta.'),
  ('👥','Avustralya mı, Tayvan’dan küçük Hollanda ile Belçika’nın toplamı mı?','b','27 milyona karşı 30.','İçi çöl.'),
  ('👥','Japonya mı, Meksika mı?','b','123 milyona karşı 131. Japonya her yıl **bir şehir kadar** azalıyor.','Yaşlanan ülke hangisi?')),
 B('kartlar','Sayıların anlattığı',
  ZZ('Ortanca yaş','Nijer 15, Türkiye 34, Japonya 49. Ülkenin yarısı bu yaşın altında. **Okul mu, bakımevi mi** yapacağını bu söyler.',i='15 – 49',a=cb(110,58,'Nijer','15'),b=cb(240,130,'Türkiye','34'),c=cb(370,186,'Japonya','49',c='#c8553d')),
  ZZ('Yoğunluk','Türkiye’de kilometrekareye 110 kişi. Moğolistan 2, Bangladeş 1.300, Singapur 8 bin.',i='kişi / km²',a=cb(110,10,'Moğolistan','2'),b=cb(240,40,'Türkiye','110'),c=cb(370,180,'Bangladeş','1.300',c='#c8553d')),
  ZZ('En kalabalık on','Hindistan, Çin, ABD, Endonezya, Pakistan, Nijerya, Brezilya, Bangladeş, Rusya, Etiyopya. İlk ikisi dünyanın **üçte biri**.',i='sıra',a=yazi(240,120,'Hindistan 1,45 mr',30,OR),b=yazi(240,170,'Çin 1,41 mr',28,G1)),
  ZZ('Tepe noktası','Birleşmiş Milletler’e göre nüfus 2080’lerde 10 milyar dolayında durup **azalmaya** başlayacak. Şimdiden dünyanın üçte ikisinde doğum, yenilenme sınırının altında.',i='~10 milyar',a=cb(100,110,'1987','5 mr'),b=cb(200,160,'2022','8 mr'),c=cb(300,190,'2080’ler','~10',c='#c8553d'),d=cb(400,184,'2100','~10'))),
 tani('Sayıyı oku',
  q3('Bir şirket “**Kanada büyük ülke**, oraya bin mağaza açalım” diyor. Sen?',dict(m=ob('ghharita',240,145,en=58,boy=-95,km=8000,il='CAN',boladi=0)),['Haritaya değil nüfusa bakalım','Harika, alan çok büyük','Kanada küçüktür'],'41 milyon ve dar bir şerit. Müşteri **kilometrekare** değil.',['','Ren geyikleri alışveriş yapmaz.','İkinci en geniş ülke.']),
  q3('Ortanca yaşı 15 olan bir ülkenin hükümeti önümüzdeki on yılda en çok neyi **düşünmeli**?',dict(a=ob('kalabalik',240,240,n=16)),['Okul ve ilk iş','Emekli maaşlarını nasıl ödeyeceğini','Boş kalan konutları'],'Japonya’nın sorunu öteki ikisi. Aynı dünya, **zıt** dertler.',['','Orada yaşlı az.','Orada ev yetmiyor.'])),tag='Öğren')
nufus['steps'][1]['items'][3]['t']='Avustralya mı, Belçika ile Hollanda’nın toplamı mı?'

# ───────── 21
sinir=D('sinir','Tuhaf sınırlar',9,
 A('Çizgi neden orada?',
  M('Sınırların bir bölümü ırmak, bir bölümü dağ sırtı. Bir bölümü ise **cetvel**: ABD–Kanada, 2 bin kilometre boyunca 49. enlem. Dünyanın en uzun sınırı, ortasında çit yok.',49,-104,3600,cizgi='-123,49 -95.2,49:#c8372d:6',yaz='49. enlem@-108,50.6'),
  M('**Baarle**: Belçika’nın Hollanda içindeki yirmi iki parçası. Çizgi evlerin, kafelerin ortasından geçer. Evin hangi ülkede olduğunu **ön kapı** belirler; vergisi iyi olsun diye kapısını taşıyanlar olmuş.',51.45,4.95,320,yaz='Baarle@4.93,51.62|Hollanda@5.4,51.95|Belçika@4.8,51.0'),
  M('Ülkenin içinde **ülke**: Lesotho, Vatikan, San Marino. Ülkenin ayrı düşen parçası: Kaliningrad (Rusya), Alaska (ABD), **Nahçıvan** (Azerbaycan; Türkiye’yle 17 kilometrelik sınırı var).',54.5,21,1500,cizgi='19.7,54.45 22.7,54.35 22.6,55.1 21.2,55.3 19.9,54.9 19.7,54.45:#c8372d:4',yaz='Kaliningrad@21.2,54.75|Polonya@20,52.9|Litvanya@24,55.6')),
 dict(t='dhkomsu',h='En az damgayla karadan',tur=[
  dict(b='**Norveç’ten Kuzey Kore’ye**. İnanılmaz ama iki sınır yeter.',bas='NOR',son='PRK',en=52,boy=70,km=12000,ex='Arada tek ülke var: **Rusya**. On dört komşusuyla en çok komşulu iki ülkeden biri; öteki Çin.'),
  dict(b='**Portekiz’den Vietnam’a**. Doğuya doğru.',bas='PRT',son='VNM',en=42,boy=48,km=12500,ex='İspanya, Fransa, Almanya, Polonya, **Rusya** (Kaliningrad da olur), Çin. Yedi sınır, 13 bin kilometre.'),
  dict(b='**Mısır’dan Güney Afrika’ya**, kıta boyunca.',bas='EGY',son='ZAF',en=-2,boy=26,km=11400,ex='Altı sınır. Kahire–Cape Town yolunu 1890’larda demiryoluyla yapmak istediler; **hiç** tamamlanmadı.')]),
 tani('Pasaport zekâsı',
  q3('Dünyada iki ülke **iki kat** denizsiz: kendisi de, bütün komşuları da kıyısız. Biri Özbekistan, öteki?',dict(m=ob('ghharita',240,145,en=47.2,boy=9.6,km=700,yaz='Alpler@9.6,46.4')),['Lihtenştayn','Lüksemburg, çok küçük olduğu için','Moğolistan'],'İsviçre ile Avusturya arasında, 25 kilometre uzunluğunda.',['','Komşuları Fransa, Belçika, Almanya kıyılı.','Rusya ve Çin kıyılı.']),
  q3('Fransa’nın **en uzun** kara sınırı hangi ülkeyle?',dict(a=yazi(240,140,'Fransa ↔ ?',44,MV)),['Brezilya','İspanya','Belçika'],'730 kilometre: **Fransız Guyanası** Güney Amerika’da ama Fransa’nın bir ili; parası euro. Avrupa’nın uzay roketleri oradan kalkar.',['','623 kilometre: ikinci.','Üçüncü.'])),tag='Yap')

# ───────── 22
karis=D('karis','Karıştırılan ülkeler',8,
 soh('Havalimanı danışması','Selin','yer görevlisi; sırada şaşkın yolcular var',
  ['Bu yolcu **Budapeşte** diyor ama bileti Bükreş’e. Aceleyle soruyor: “Hangi ülke?”',('Bükreş Romanya, Budapeşte Macaristan','“Tamam, bileti Romanya’ya.” Yolcu derin bir nefes aldı.'),('İkisi de Macaristan','Yolcu yanlış kapıya koştu; uçak gitti.')],
  ['Sıradaki: “**Austria**’ya kangurulu tişört var mı?”',('Orası Avusturya: Viyana, Alpler','Selin gülümsedi: “Kanguru **Australia**’da. On iki bin kilometre fark.”'),('Var, dükkân solda','Yolcu Viyana’da bütün gün kanguru aradı.')],
  ['Bir iş insanı Niamey’e gidiyor: “Ülke **Nijerya**, değil mi?”',('Nijer; Nijerya onun güneyindeki','Vize türü başkaymış. “Beni kurtardın.”'),('Evet','Sınırda vize yok. Üç gün otelde bekledi.')],
  ['Son yolcu: “**Dominika**’ya gidiyorum, Punta Cana’ya.”',('Punta Cana Dominik Cumhuriyeti’nde','Dominika, 70 bin kişilik başka bir ada. Bilet doğru, konuşma yanlışmış.'),('Dominika, doğru','Bavulu öteki adaya gitti.')]),
 ilk('Hangisi hangisi?',30,12,14000,('SWE','**İsveç** (Stockholm).','İsveç kuzeyde.'),('CHE','**İsviçre** (Bern).','İsviçre Alpler’de.'),('SVN','**Slovenya** (Lübliyana).','Slovenya İtalya’nın komşusu.'),('SVK','**Slovakya** (Bratislava).','Slovakya Çekya’nın kardeşi.'),('NGA','**Nijerya** (Abuja).','Nijerya kıyıda, Nijer çölde.'),('MRT','**Moritanya**; Mauritius değil.','Moritanya Sahra’nın batısı; Mauritius Hint Okyanusu’nda bir ada.')),
 B('kartlar','Üç Gine, iki Kongo, iki Kore',
  M('Gine, **Gine-Bissau**, Ekvator Ginesi. Üçü de Afrika’da ve üç ayrı sömürgeciden: Fransız, Portekiz, İspanyol. Bir de okyanusun öbür ucunda Papua **Yeni** Gine.',7,0,4200,t='Dört Gine',i='üçü Afrika’da',il='GIN GNB GNQ',yaz='Gine@-10.5,12.2|Gine-Bissau@-17.6,11|Ekvator Ginesi@7,-0.6'),
  M('Irmağın iki yakası iki Kongo. Büyüğü **Kinşasa**, küçüğü **Brazzaville**; karşıdan karşıya dört kilometre.',-2.5,18.5,3400,t='İki Kongo',i='karşı karşıya',il='COD COG',yaz='Kongo DC@23.5,-3|Kongo@15.2,0.4'),
  M('1945’te Amerikalı iki subay bir gece dergi haritasına bakarak **38. enlemi** seçti. 1953’ten beri barış değil, ateşkes.',38,127.5,1300,t='İki Kore',i='bir gecede çizilen',il='PRK KOR',yaz='Kuzey Kore@127,40.4|Güney Kore@128,36.2')),
 fms('Başkent hangisi?','Ünlü şehir mi, başkent mi?',[('d','Başkent'),('y','Başkent değil')],
  ('🏛️','Sidney','y','**Canberra**.','İki şehir paylaşamamıştı.'),('🏛️','Brasília','d','1960’ta 41 ayda sıfırdan yapıldı.','Rio eskisiydi.'),('🏛️','Toronto','y','**Ottawa**.','Fransızca–İngilizce sınırı.'),('🏛️','Rabat','d','Kazablanka değil.','En ünlüsü değil.'),('🏛️','Zürih','y','**Bern**.','Ayının şehri.'),('🏛️','Wellington','d','Auckland değil.','İki adanın arasındaki boğazda.')),tag='Yap')

# ───────── 23
bir=D('bir','Bir fincan kahvenin yolculuğu',9,
 A('Masandaki dünya',
  M('Çekirdek Etiyopya’nın dağından çıktı, Yemen’in **Moka** limanından gemiye bindi, 1550’lerde İstanbul’da kahvehane oldu, Viyana’ya, Londra’ya geçti. Bugün üçte biri **Brezilya’dan**.',18,5,17000,oklar='38,8 43,13 40,24 31,38 17,48 0,51:#8a5a30:6|-46,-20 -30,5 -14,30 0,36 20,36 28,40:#2f7d43:6',yaz='Etiyopya@42,5|Brezilya@-52,-12'),
  M('Kahve, muz, kakao yalnız iki dönence arasındaki **sıcak kuşakta** yetişir. Çikolata yiyen ülkelerin hiçbiri kakao yetiştiremez; yetiştirenlerin çoğu çikolata yiyemez.',3,10,24000,cizgi='-170,23.4 170,23.4:#c8372d:3:1|-170,-23.4 170,-23.4:#c8372d:3:1',il='BRA COL VNM ETH IDN HND CIV GHA CMR ECU',yaz='Yengeç Dönencesi@-105,28|Oğlak Dönencesi@-105,-29')),
 ilk('Nereden geldi?',12,20,26000,('CIV','Dolabındaki **çikolatanın** kakaosu: dünyanın üçte birinden çoğu tek ülkeden.','Fildişi Sahili; Gana ile birlikte yarısı.'),('CHL','Kablodaki **bakır**: birinci.','Şili.'),('COD','Telefonun **pilindeki** kobalt.','Kongo Demokratik Cumhuriyeti: dörtte üçü.'),('BGD','**Tişört** dikişi: Çin’den sonra ikinci.','Bangladeş.'),('TUR','Fındık ezmesindeki **fındık**.','Türkiye: dünyanın üçte ikisi.'),('ECU','**Muz** satışında birinci.','Ekvador.')),
 B('zaman','Kot pantolonun pasaportu',
  M('Pamuk **Hindistan’da** toplandı.',22,79,4200,t='Pamuk',il='IND'),
  M('Kumaş **Türkiye’de** dokundu; boyası Almanya’dan.',44,24,3600,t='Kumaş',il='TUR DEU',oklar='75,24 60,30 45,36 36,39:#c8372d:5|11,50 20,46 30,40.5:#2f76a8:5'),
  M('Dikiş **Bangladeş’te**; fermuarı Japon, düğmesi Çin malı.',30,85,8200,t='Dikiş',il='BGD JPN CHN',oklar='35,38 55,30 75,22 89,23.5:#c8372d:5|138,36 120,28 92,24:#2f76a8:5'),
  M('Etikette yalnız son durak yazar: “Made in Bangladesh”. Mağazaya gelene kadar **40 bin kilometre**: Dünya’nın çevresi kadar.',25,45,14000,t='Etiket',oklar='90,22 80,6 58,12 43,12 34,27 30,36:#c8372d:6')),
 tani('Etiketi oku',
  q3('“**Yerli ayakkabı**” yazıyor: derisi Etiyopya’dan, tabanı Çin’den, dikişi İzmir’de. Yanlış mı?',dict(a=yazi(240,140,'%100 yerli?',44,OR)),['Kısmen: dikiş yeri menşe sayılabilir','Tamamen yerli, dikiş yeri her şeydir','Tamamen yabancı'],'Kuralı **son esaslı işlem** belirler. Dünyada tek ülkeden çıkan eşya çok az.',['','Değerin bir kısmı dışarıda kaldı.','Emeğin çoğu burada.']),
  q3('Fildişi Sahili’nde iki yıl kötü hasat oldu. Hangi **raf** değişir?',dict(m=ob('ghharita',240,145,en=7,boy=-5,km=2600,il='CIV GHA')),['Çikolata: pahalanır, küçülür','Kahve, çünkü aynı ülkeden gelir','Ekmek'],'2024’te kakao **dört katına** çıktı; paketler aynı fiyata inceldi.',['','Oradan az kahve gelir.','Buğday başka iklimde.'])),tag='Yap')

# ───────── 24
sinav=D('sinav','Boş dünya',12,
 koy('On iğne',18,20,30000,1300,('londra','**Londra**'),('kahire','**Kahire**'),('kap','**Cape Town**'),('delhi','**Yeni Delhi**'),('singapur','**Singapur**: ekvatorun hemen üstü'),('tokyo','**Tokyo**'),('sidney','**Sidney**'),('newyork','**New York**'),('panama','**Panama Kanalı**'),('buenos','**Buenos Aires**')),
 ilk('Kıta kıta',18,20,28000,('KAZ','Denizsiz ülkelerin en genişi.','Kazakistan.'),('DZA','Afrika’nın en genişi.','Cezayir.'),('ARG','Güney Amerika’nın ikincisi; tango.','Arjantin.'),('MNG','Rusya ile Çin arasında, en seyrek ülke.','Moğolistan.'),('PNG','Okyanusya’da 840 dil konuşulan ülke: **dünya rekoru**.','Papua Yeni Gine.'),('GRL','Haritada dev, gerçekte Afrika’nın on dörtte biri.','Grönland.')),
 dict(t='dhsaat',h='Atlas’ın iki yakası',tur=[dict(b='New York, Londra, İstanbul. Herkes **08–23** arasında olsun.',kent=['nyc','lon','ist'],ar=[8,23],ex='İstanbul’da 16’dan sonra. Avrupa–Amerika toplantıları bu yüzden hep **akşamüstü**.')]),
 tani('Haberleri haritayla oku',
  q3('“**Malakka’da korsanlık arttı**, sigorta pahalandı.” Türkiye’deki hangi alışveriş etkilenir?',dict(m=ob('ghharita',240,145,en=3,boy=103,km=2600)),['Uzak Doğu’dan gelen elektronik','Rusya’dan gelen doğalgaz','Brezilya’dan gelen kahve'],'Şanghay’dan çıkan gemi o kapıdan geçiyor.',['','O boruyla ve kuzeyden gelir.','O Atlas’tan gelir.']),
  q3('Harita üstünde iki ülke yan yana duruyor, biri **kuzeyde ve dev**, öteki ekvatorda ve küçük görünüyor. İlk tepkin?',dict(m=ob('dhmerc',240,145)),['Alan sayılarına bakarım','Kuzeydeki kesin büyüktür','Harita yanlış, atarım'],'Harita **bilerek** bozulmuş bir gerçektir. Neyi bozduğunu sorarsan işe yarar.',['','Mercator’u unutma.','Her haritanın bir işi var.']),
  q3('Bir arkadaşın dünya turuna çıkıyor; “hep **batıya** gideceğim” diyor. Döndüğünde günlüğünde bir gün…',dict(m=ob('dhkure',240,142,w=125,boy=-175,en=10,rota='180,60 180,-50')),['Eksik olur','Fazla olur','Aynı olur'],'Güneşin peşinden gidince bir gün doğuşu az görürsün. Macellan’ın tayfası 1522’de döndüğünde takvimleri **bir gün geri** kalmıştı.',['','Doğuya gidende fazla olur: Phileas Fogg’un kurtulduğu gün.','Dünya bir tur eksik döndü.'])),tag='Yap')

REV=[dict(k='Mercator neyi bozar?',v='Alanı: kutuplara doğru şişirir. 60° enlemde dört kat. Yönü korur.'),dict(k='Grönland mı, Afrika mı?',v='Afrika 14 kat büyük.'),dict(k='15 boylam',v='Bir saat. Doğudaki kentte gün önce başlar.'),dict(k='Tuna’nın dört başkenti',v='Viyana, Bratislava, Budapeşte, Belgrad.'),dict(k='Başkent, en ünlü şehir değil',v='Canberra, Ottawa, Bern, Brasília, Rabat, Abu Dabi, Wellington, Abuja.'),dict(k='Beş dar kapı',v='Malakka, Hürmüz, Bab el-Mendeb, Süveyş, Panama.'),dict(k='Uçak neden kavis çizer?',v='Küre üstünde en kısa yol büyük dairedir; düz haritada eğri görünür.'),dict(k='Nijer / Nijerya',v='Nijer çölde, kıyısız. Nijerya kıyıda, Afrika’nın en kalabalığı.'),dict(k='Norveç–Kuzey Kore',v='Arada tek ülke: Rusya.'),dict(k='Brezilya’nın dili',v='Portekizce; 1494’teki paylaşım çizgisi yüzünden.')]
