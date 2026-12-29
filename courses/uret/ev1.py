"""Ev kiralamak ve almak, birinci yarı: karar, bütçe, arama, gezi, sözleşme, oturmak, çıkmak.
Kira kuralları: 6098 sayılı Türk Borçlar Kanunu md. 301-356 (mevzuat.gov.tr metni, Aralık 2026). Artış sınırı: Aralık 2026 için %31,13.
Hukuk öğüdü değildir; kursta da böyle yazar. Fiyatlar uydurma örnektir."""
from ortak import *
EVI=dict(zf=ob('fon',240,145,z=-9,c='#ece3d3'),zz=ob('zemin',240,240,z=-8,c='#b89a72'))
SOK=dict(zf=ob('fon',240,145,z=-9,c='#d5e3ea'),zz=ob('zemin',240,240,z=-8,c='#9aa39a'))
KGT=dict(zf=ob('fon',240,145,z=-9,c='#f1efe6'))
def krt(b,l,x=240,y=145,/,**k): return ob('ekskart',x,y,b=b,l=l,**k)
def ks(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(c='#2f6b8a'),**k)))
def plan(sec='',**k): return ob('evkplan',240,140,sec=sec,**k)
def bina(x=240,**k): return ob('evkbina',x,238,**k)

# ───────── 1
karar1=D('karar','Kira mı, satın almak mı?',10,
 A('“Kira çöpe giden para” mı?',
  T('Bu kursta ev arayan **sensin**. İlk soru hangi ev değil, hangi yol. Kirada para gider; ama satın alanın da geri gelmeyen parası var: **faiz, harç, tamir**, bir de peşinatın başka yerde kazanacağı.',**KGT,a=krt('Kiracı','-Kira\n+Peşinat bankada',125,140,w=200),b=krt('Ev alan','-Faiz, harç, tamir\n+Evin değeri',355,140,w=210)),
  T('O yüzden karşılaştırma “kira mı taksit mi” değildir. Şudur: **on yıl sonra** kimin elinde ne kalır? Kiracı, taksitle kiranın farkını biriktirirse yarış başlar; harcarsa yarış yoktur.',yeni=1,**EVI,a=ks(130,t='kiracı',c='#c8573a'),b=ks(340,t='ev alan',c='#2f7d43'))),
 A('Sonucu üç şey belirler',
  T('**Oturacağın süre.** Alırken ve satarken harç, komisyon, taşınma ödenir. Bu masraf iki yıla bölünürse ağır, on yıla bölünürse hafiftir.',**KGT,a=cb(150,140,'2 yıl','yıllık masraf',c='#c8573a'),b=cb(330,34,'10 yıl','yıllık masraf',c='#2f7d43')),
  T('**Kredi faizi.** Faiz aylık söylenir ama her ay birikir. Ayda yüzde 2,7, yılda yaklaşık **yüzde 38** eder.',yeni=1,**KGT,a=yazi(240,130,'1,027 × 1,027 × … 12 kez',24),b=yazi(240,180,'yılda yaklaşık %38',26)),
  T('**Evin ve paranın artış hızı.** Kimse geleceği bilmez. Ama “ev yılda en az şu kadar artarsa kârlıyım” diye bir **sınır** hesaplanabilir. Şimdi onu bulacaksın.',yeni=1,**SOK,a=bina(kat=5))),
 dict(t='evkkira',h='Başa baş noktasını bul',tur=[
  dict(P=5000,R=27,D=2000,faiz=2.7,gek=25,get=28,g=None,ara='g',ar=[23,26],b='Kredili alım, 10 yıl. Kira yılda %25, birikim yılda %28 artıyor. Ev yılda **en az** ne kadar değerlenirse alan öne geçer?',ex='Yüzde 24–25 dolayı. Ev bundan **yavaş** artarsa kiracı önde. Faiz inerse bu sınır da iner. Sayılar örnektir; kararın, senin rakamlarınla çıkar.'),
  dict(P=5000,R=27,D=2000,faiz=2.7,gek=25,get=28,g=26,ara='yil',ar=[5,7],b='Şimdi ev yılda %26 artsın. **Kaç yıl** oturursan almak kirada kalmayı yakalar?',ex='Altıncı yıl. İki yıl sonra başka şehre gidebilecek biri için aynı ev **yanlış** seçimdir. Süreni bilmiyorsan kirala.')]),
 tani('Kime ne önerirsin?',
  q3('Yeni işe başladı, iki yıl içinde **tayin** olabilir. Peşinatı hazır.',dict(**EVI,a=ks(240,t='öğretmen')),['Şimdilik kirala','Hemen al, kiradan kurtul','Al, gidince boş kalsın'],'Harç, komisyon ve taşınma iki yılda kendini **ödeyemez**. Peşinat bu arada çalışabilir.',['','İki yılda alım satım masrafı kârı yer.','Boş ev aidat, vergi ve bakım ister.']),
  q3('Üç çocuklu aile, okul değişsin istemiyor, en az **on yıl** kalacak. Taksit kiradan biraz fazla.',dict(**EVI,a=ks(150),b=ks(260,kad=1,c='#b5643a'),c=dict(ob('kisi',350,238,s=1.4,boy='cocuk',c='#c88a20'))),['Almak onlar için mantıklı olabilir','Kirada kalmak her durumda daha kârlıdır, beklesinler','İkisi aynı şey'],'Uzun süre masrafı eritir; taşınmamanın **parayla ölçülmeyen** değeri de var. Yine de taksit gelirin rahat bir payı olmalı.',['','“Her durumda” diye bir cevap yok.','Süre her şeyi değiştirir.'])))

# ───────── 2
butce=D('butce','Gerçek aylık bedel',8,
 A('Kira, kiranın hepsi değil',
  T('İlanda 27 bin yazar. Eve her ay çıkacak para başka: **aidat** (binanın ortak gideri), ısınma, elektrik, su, internet, yol. Aynı kiradaki iki ev arasında ayda binlerce lira fark olur.',**KGT,a=krt('Aylık bedel','?Kira 27.000\n-Aidat 3.500\n-Isınma (kış) 4.000\n-Yol 3.000')),
  T('Sık kullanılan sınır: konuta giden **toplam** para, eline geçen gelirin üçte birini geçmesin. Büyük şehirde zor; yarıyı geçince ilk beklenmedik masraf borç olur.',yeni=1,**KGT,a=cb(130,50,'üçte bir','rahat',c='#2f7d43'),b=cb(240,75,'yarı','dar',c='#c8a05a'),c=cb(350,105,'üçte iki','tehlikeli',c='#c8573a'))),
 B('kartlar','Taşınma günü çıkan para',
  ZZ('Depozito','Zarar için güvence. Kanuna göre **en çok üç aylık kira**. İki taraf onay vermeden çekilemeyen bir vadeli hesaba yatırılması gerekir; uygulamada çoğu kişi elden ister.',i='en çok 3 kira',**KGT,a=krt('Güvence','+En çok 3 aylık kira\n+Vadeli hesapta\n-Elden, makbuzsuz')),
  ZZ('Emlakçı','Kiralamada toplam ücret **bir aylık kira ve KDV’sini** geçemez. Aksi yazılmadıysa ev sahibi ile kiracı yarı yarıya öder. Yetki belgesini sor.',i='tavanı var',**KGT,a=krt('Hizmet bedeli','?En çok 1 kira + KDV\n+Yarısı ev sahibinden')),
  ZZ('Abonelik ve sigorta','Elektrik, su, gaz güvence bedelleri. Yeni abonelikte **DASK** (zorunlu deprem sigortası) poliçesi istenir; onu ev sahibi yaptırır.',i='ilk hafta',**KGT,a=krt('Abonelik','?Kira sözleşmesi\n?DASK poliçesi\n?Sayaç numarası')),
  ZZ('Nakliye ve ilk alışveriş','Kat, asansör, mesafe fiyatı belirler. Perde ölçüsü, avize, küçük tamir… **Bir kira** kadar pay ayır.',i='unutulan',**SOK,a=yazi(240,185,'🚚',100))),
 tani('Hangi ev ucuz?',
  q3('**A:** kira 25 bin, aidat 6 bin, işe iki vasıta. **B:** kira 29 bin, aidat 1.500, işe yürüyerek.',dict(**KGT,a=krt('A evi','?Kira 25.000\n?Aidat 6.000\n?Yol 3.500',125,140,w=190),b=krt('B evi','?Kira 29.000\n?Aidat 1.500\n?Yol 0',355,140,w=190)),['B evi','A evi, çünkü kirası dört bin lira daha az','İkisi eşit'],'A **34.500**, B **30.500**. Üstelik yolda geçen saatler hesapta yok.',['','Kira tek satır; altındakileri de topla.','Dört bin lira fark var.']),
  q3('Ev sahibi **beş kira** depozito istiyor: “Benim kuralım böyle.”',dict(**EVI,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a',t='ev sahibi')),['Üç kirayla sınırlı, onu söylerim','Evi kaçırmamak için kabul eder, sonra geri isterim','Kapora veririm'],'Konutta güvence üç aylık kirayı **aşamaz**. Kanunu baştan bilmeyen ya da takmayan biriyle yıllarca oturacağını da düşün.',['','Geri istemek, vermemekten zordur.','Sorunu yalnız erteler.'])))

# ───────── 3
ilan=D('ilan','İlan okumak ve elemek',8,
 B('soru','İlandaki sayılar',
  ZZ('Brüt mü, net mi?','**Net**: üstünde yürüdüğün alan. **Brüt**: duvarlar, balkon, bazen merdiven payı da içinde. 110 brüt bir ev 85 net çıkabilir. Hep neti sor, fiyatı ona böl.',**EVI,a=plan()),
  ZZ('“2+1” ne söylemez?','Oda sayısını söyler, **biçimini** söylemez. Yatağın sığmadığı dar uzun oda da “bir”dir. Planı ya da ölçüyü iste.',**EVI,a=plan('yatak')),
  ZZ('“Yüksek giriş”, “bahçe katı”?','Çoğu kez **zemin** ya da yarı bodrum. Nem, ışık ve güvenlik sorusu demek. Kötü olmak zorunda değil; fiyatı buna göre olmalı.',**SOK,a=bina(kat=5,isik=1)),
  ZZ('Fotoğrafta ne yok?','Mutfak dolabının içi, banyonun tavanı, pencerenin **karşısı**. Olmayan fotoğraf, sorulacak ilk sorudur.',**KGT,a=krt('İlan','+Salon, 9 fotoğraf\n-Banyo: yok\n-Manzara: yok'))),
 A('Sahte ilan nasıl görünür?',
  T('Fiyat benzerlerinden çok düşük. Satıcı “şehir dışındayım, anahtarı kargoyla yollarım” der, **kapora** ister. Fotoğrafı görsel aramada başka şehirde çıkar.',**KGT,a=krt('Mesaj','-“Yurt dışındayım”\n-“5 bin kapora yolla”\n-“Çok arayan var”')),
  T('Kural: evi **görmeden**, sahibini tapudan ya da yetki belgesinden doğrulamadan para yok. Kapora verirsen kâğıda yaz: hangi ev, ne kadar, vazgeçilirse ne olacak.',yeni=1,**KGT,a=krt('Kapora kâğıdı','+Adres, tutar, tarih\n+İade koşulu\n+Ad, kimlik, imza'))),
 soh('Telefonda beş dakika','Emlakçı','İlan: 95 m², 27 bin, “masrafsız, merkezî”.',
  (['Buyurun, daire hâlâ boş. Bugün görmezseniz gider.'],['Net alan kaç, aidat ne kadar, ısınma nasıl?','Net 76. Aidat 4 bin, kombi var.',1,'Üç soru, üç gerçek: 95 değil **76** metrekare, kira değil 31 bin.'],['Hemen geliyorum!','Tamam, bekliyorum.',0,'Yolda bir saat; öğrenebileceğin şey telefondaydı.']),
  (['Önceki kiracı iki yıl oturdu.'],['Neden çıktı?','Şey… üst kattan ses geliyordu biraz.',1,'En değerli soru. Şimdi eve **akşam** gitmen gerektiğini biliyorsun.'],['Peki, ev sahibi nasıl biri?','Çok iyi insandır.',0,'Kimse “kötüdür” demez. Olayı sor, sıfatı değil.']),
  (['Yarın öğlen gösterelim mi?'],['Öğlen geleyim, akşam sekizde bir daha uğrayacağım.','Olur, kapıcıya söylerim.',1,'Gündüz **ışığı**, akşam **sesi** ve otoparkı görürsün.'],['Akşam işten sonra on dakika bakarım.','Olur.',0,'Karanlıkta nem, ışık ve manzara görünmez.'])),
 tani('Gidilir mi?',
  q3('90 brüt, 2+1, 24 bin. 80 net, 2+1, 26 bin. Birincinin neti **66**. Metrekaresi hangisinin ucuz?',dict(**KGT,a=krt('1','?66 net\n?24.000 TL',125,140,w=180),b=krt('2','?80 net\n?26.000 TL',355,140,w=180)),['İkinci','Birinci, çünkü toplam kirası daha düşük','Aynı'],'24.000 ÷ 66 = **364**, 26.000 ÷ 80 = **325** lira. Kira düşük, metrekare pahalı.',['','Toplam kira az ama aldığın yer de az.','Arada kırk lira var.']),
  q3('Güzel ev, uygun fiyat. Sahibi yurt dışında; “kapora yatır, **sözleşmeyi** e-postayla atarım” diyor.',dict(**KGT,a=krt('Teklif','?Güzel ev\n?Uygun fiyat\n?Kapora')),['Para yollamam','Küçük bir kapora yollar, evi ayırtırım','Pazarlık ederim'],'Gerçek ev sahibinin **vekili** vardır: evi açar, kimliğini gösterir. Bunlar yoksa ev de yok say.',['','Küçük kapora, dolandırıcının asıl işidir.','Olmayan evin indirimi olmaz.'])))

# ───────── 4
gezi=D('gezi','Evi muayene etmek',11,
 A('On beş dakikalık fark',
  T('Çoğu kişi eve beş dakika bakar, salonu beğenir, çıkar. Pahalı kusurlar **suda, duvarda, prizde ve seste** saklanır. Yanına telefonunun feneri, bir priz ölçer ve bir bardak yeter.',**EVI,a=plan())),
 B('adim','Dört aletle dolaş',
  T('Alet dediğin: **elin, gözün, küçük bir ölçer ve sessizlik**.',**EVI,a=plan()),
  ZZ('Musluğu aç','Mutfak ve banyo aynı anda. **Basınç** düşüyor mu? Sıcak su kaç saniyede geldi? Lavabo boşalırken guruldama, gider sorunudur. Sifonu da çek.',**EVI,a=plan('banyo')),
  ZZ('Yakından bak','Köşeler, dolabın arkası, pencere altı, banyonun tavanı. **Yeni boyanmış tek köşe** nemi saklayabilir; elle dokun, soğuk ve yumuşaksa ıslaktır.',**EVI,a=plan('yatak')),
  ZZ('Prizi ölç','Ucuz priz ölçer ışıkla söyler: **toprak** var mı? Toprak hattı, kaçağı yere akıtan güvenlik telidir. Mutfak ve banyoda yoksa ciddidir.',**EVI,a=plan('mutfak')),
  ZZ('Sus ve dinle','Pencere kapalı, bir dakika konuşma. Yol, asansör, üst kat, kalorifer borusu. **Çift cam** yolu keser ama üst katı kesmez.',**EVI,a=plan('salon')),giris=1),
 dict(t='evkgez',h='Sen bak: altı kusur',b='Aleti seç, yere dokun. **14 hamlen** var, altı kusur saklı. Her yere her aletle bakacak vaktin yok.',hamle=14,yer=[
  ['Pencere','salon',{'kulak':['Cadde sesi kapalı camda da duyuluyor; fitil sertleşmiş.',1],'goz':['Çift cam, buğu yok.',0]}],
  ['Dolap arkası','yatak',{'goz':['Dış duvarın köşesinde siyah **küf**, üstü yeni boyanmış.',1],'kulak':['Sessiz.',0]}],
  ['Lavabo','mutfak',{'su':['Basınç iyi, gider hızlı.',0],'goz':['Dolabın tabanı temiz.',0]}],
  ['Priz','mutfak',{'priz':['**Toprak yok**.',1],'goz':['Priz sağlam görünüyor.',0]}],
  ['Duş','banyo',{'su':['Lavabo açılınca duş **ip gibi** akıyor.',1],'goz':['Fayans araları temiz.',0]}],
  ['Tavan','banyo',{'goz':['Sarı, halka halka leke: üst kattan **su** inmiş.',1],'kulak':['Üst katın suyu duyuluyor.',0]}],
  ['Kombi','antre',{'su':['Sıcak su on saniyede geldi.',0],'goz':['Son bakım etiketi **dört yıllık**.',1]}]],
  ex='Kusurların hiçbiri tek başına “tutma” demez. Küf ve su lekesi **önce onarılsın**; priz ve kombi sözleşmeye yazılsın. Listeni ev sahibine göster, fiyatı konuş.'),
 tani('Gördün, ne yaparsın?',
  q3('Yatak odasında tek köşe **taze boyalı**, duvar soğuk ve yumuşak. Emlakçı “yeni boyadık” diyor.',dict(**EVI,a=plan('yatak')),['Nemin nedenini sorar, onarım isterim','Boyalı olması iyi, evin bakımlı olduğunu gösterir','Üstüne dolap koyarım'],'Boya nemi **üç ay** saklar. Dışarıdan su mu geliyor, içeride yoğuşma mı? Cevabı yoksa kışın küfle oturacaksın.',['','Bakım yapan bütün odayı boyar.','Dolabın arkası daha çok küflenir.']),
  q3('Ev güzel, yalnız mutfakta priz **topraksız**. Ne istersin?',dict(**EVI,a=plan('mutfak')),['Taşınmadan elektrikçi onarsın','Çoklu priz kullanırım, sorun çözülür','Vazgeçerim'],'Onarımı belli bir iş; sözleşmeye tarihle yazılır. Su ile elektrik aynı yerdeyken **ertelenmez**.',['','Çoklu priz toprak üretmez.','Belli ve ucuz kusur için evi eleme.'])),tag='Yap')

# ───────── 5
gunes=D('gunes','Güneş hangi odaya girer?',9,
 A('Pusula, avizeden önemli',
  T('Güneş doğudan doğar, öğlen **güneyde** olur, batıdan batar. Kuzey cephe kışın hiç doğrudan güneş görmez. Telefonunun pusulasını pencereden dışarı tut: evin faturasını okuyorsun.',**KGT,a=ob('evkpus',240,125,yon=180,t='turuncu taraf: ön cephe, güneye bakıyor')),
  T('Kışın öğle güneşi alçaktır (İstanbul’da **26 derece**): odanın dibine kadar girer, ısıtır. Yazın tepededir (72 derece): güney penceresinin üstündeki küçük bir çıkıntı onu keser.',yeni=1,**KGT,a=cb(150,48,'26°','aralık öğle',c='#4a7fb5'),b=cb(330,132,'72°','haziran öğle',c='#e0662c')),
  T('Yazın asıl yakan **batı**: akşamüstü güneş alçalır, pencereden dümdüz girer, akşam yatana kadar duvar sıcak kalır.',yeni=1,**KGT,a=ob('evkpus',240,125,yon=270,t='ön cephe batıya bakıyor'))),
 dict(t='evkgunes',h='Daireyi seç',tur=[
  dict(b='Aynı plan, farklı yönlerde bloklar. İstenen: **kışın** 10–15 arası salona güneş girsin, **yazın** 14–19 arası yatak odası gölgede kalsın.',sart=[['on',12,10,15,'var'],['arka',6,14,19,'yok']],ex='Ön cephe güney ile güneybatı arası. Türkiye’de “**güney cephe**” ilanının pahalı olması bundan.'),
  dict(b='Erken kalkan biri: **haziranda** 6–10 arası yatak odası (arka) aydınlansın, 15–19 arası salon güneş alsın.',sart=[['arka',6,6,10,'var'],['on',6,15,19,'var']],ex='Arka doğuya, ön batıya. Bedeli: yazın akşamüstü salon **ısınır**; dış panjur ya da tente sor.')]),
 A('Kat da bir yön',
  T('**En üst kat**: yazın çatıdan ısınır, kışın oradan kaybeder; çatı akıtırsa ilk sen bilirsin. **Zemin**: nem, ışık, güvenlik. **Ara kat**: altı üstü ısıtılan ev, en düşük fatura.',**SOK,a=bina(kat=5,isik=3)),
  T('Isı yalıtımı (**mantolama**) ve enerji sınıfını sor. Enerji kimlik belgesi A’dan G’ye gider; satarken ve kiralarken bulunması gerekir. Satın alırken krediyi de etkileyecek.',yeni=1,**KGT,a=krt('Enerji kimlik belgesi','+A, B: iyi\n?C, D: orta\n-E, F, G: fatura kabarır'))),
 tani('Faturayı oku',
  q3('Aynı bina, aynı kira. Biri **ara kat güney**, öbürü **en üst kat kuzey**. Kışın faturası hangisinde yüksek?',dict(**SOK,a=bina(kat=5)),['En üst kat kuzey','Ara kat güney, çünkü pencerelerinden ısı kaçar','Fark olmaz'],'Güneşten yardım yok, tavandan kayıp var. Geçen ocak **faturasını** iste: tahminin yerine belge.',['','Kış güneşi ona bedava ısı verir.','Aynı binada fark ikiye katlanabilir.']),
  q3('Evi temmuzda öğlen geziyorsun, salon serin ve hoş. Hangi soruyu **unutmamalısın**?',dict(**EVI,a=plan('salon')),['Akşam altıda güneş nerede?','Salonun boyası kaç yılda bir yenileniyor?','Klima hangi marka?'],'Öğlen serin olan batı salonu, akşamüstü **fırındır**. Pusulaya bak, cevabı gezmeden bilirsin.',['','Boya serinliği açıklamaz.','Marka, güneşi kesmez.'])),tag='Yap')

# ───────── 6
sozlesme=D('sozlesme','Kira sözleşmesi: imzadan önce',10,
 A('Kanun senin yanında duruyor',
  T('Konut kirasında kanun kiracıyı korur: bazı maddeler sözleşmeye yazılsa bile **geçersizdir**. Yine de baştan doğru yazmak, sonradan haklı çıkmaktan ucuzdur.',**EVI,a=ks(130,t='sen'),b=ob('belge',330,150,w=120,h=150,t='sözleşme',z1=18)),
  T('Bu bölüm genel bilgidir, avukat yerine geçmez. Kurallar Aralık 2026’daki **Borçlar Kanunu**’ndan. Dava açmadan önce kira anlaşmazlıklarında **arabulucuya** gitmek zorunludur.',yeni=1,**KGT,a=krt('Sıra','+Konuş\n+Yazılı bildir\n?Arabulucu\n-Dava'))),
 B('kartlar','Sözleşmenin omurgası',
  ZZ('Karşındaki kim?','İmzalayan, **tapudaki sahip** ya da vekâleti olan kişi mi? Tapu kaydının güncel örneğini iste.',i='ilk bakış',**KGT,a=krt('Tapu ve kimlik','+Ad aynı\n+Vekâlet varsa noterden')),
  ZZ('Artış','Yenilenen dönemde artış, tüketici fiyat endeksinin **on iki aylık ortalamasını** geçemez. Aralık 2026’da bu sınır %31,13. Beş yıl dolunca iki taraf da mahkemeden yeni bedel isteyebilir.',i='tavanı var',**KGT,a=krt('Aralık 2026','?Kira 27.000\n+En çok 35.405')),
  ZZ('Ödeme','Bankadan, **açıklamasında ay ve adres** yazarak. Elden ödediğin kiranın kanıtı yoktur.',i='kanıt bırak',**KGT,a=krt('Havale açıklaması','+Aralık 2026 kirası\n+Çınar Sk. 4/7')),
  ZZ('Ekler','Teslim tutanağı, demirbaş listesi, onarılacakların **tarihi**. “Sonra hallederiz” sözleşmede yoktur.',i='söz değil yazı',**KGT,a=krt('Ek 1','+Mutfak prizi: 10 Ocak\n+Kombi bakımı: 10 Ocak'))),
 fms('Bu madde geçer mi?','Konut kira sözleşmesinden cümleler. Kanuna göre ne olur?',[('g','Geçerli'),('z','Geçersiz')],
  ('⏰','“Kira bir gün gecikirse iki kira ceza ödenir.”','z','Gecikme için **ceza koşulu** konutta geçersizdir. Yasal faiz istenebilir.','Kira dışında ek ödeme yüklenebilir mi?'),
  ('📈','“Kira her yıl %50 artar.”','z','Sınırı aşan bölüm işlemez; artış **endeks ortalamasıyla** kalır.','Artışın tavanı neydi?'),
  ('🐈','“Evde sigara içilmez, kiracı kabul eder.”','g','Kullanımla ilgili, makul bir koşul. **İmzalamadan** önce düşün.','Ek para ya da artışla ilgisi var mı?'),
  ('💰','“Bir ay ödenmezse yılın bütün kirası istenir.”','z','Sonraki kiraları **birden** istenir yapan madde konutta geçersizdir.','İleriki aylar şimdiden borç olur mu?'),
  ('🔧','“Musluk contası, ampul gibi küçük bakım kiracıya aittir.”','g','Kanun da **olağan bakım** ve temizliği kiracıya yükler.','Küçük mü, büyük mü bir iş?')),
 A('Boş tarihli kâğıt',
  T('**Tahliye taahhütnamesi**: “şu gün çıkacağım” diyen imzalı kâğıt. O gün çıkmazsan ev sahibi bir ay içinde icraya ya da mahkemeye gidebilir. Çoğu kez sözleşmeyle birlikte, **tarihsiz** istenir.',**KGT,a=krt('Taahhütname','-Tahliye tarihi: ______\n-Düzenleme tarihi: ______')),
  T('Kanun, bu sözün evin **tesliminden sonra** verilmiş olmasını arar. Boş tarihli kâğıt sonradan doldurulursa bunu kanıtlamak sana düşer. İmzalamamak en kolayı; istiyorlarsa nedenini konuş.',yeni=1,**EVI,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a',t='ev sahibi'))),
 tani('Kalem elinde',
  q3('Ev sahibi: “Kirayı **elden** ver, uğraşmayalım.”',dict(**EVI,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a')),['Bankadan yatırırım','Elden veririm, imzalı makbuz istemek ayıp olur','Altı ayda bir toplu veririm'],'Bir gün “kira ödenmedi” denirse banka kaydı **tek satırda** biter. Konutta belli tutarın üstündeki kiranın bankadan ödenmesi vergi kuralıdır da.',['','Kanıt istemek ayıp değil.','Hem kanıtsız hem risk büyük.']),
  q3('Her şey güzel; imza sırasında “şu **boş kâğıdı** da imzala, usulen” dendi.',dict(**KGT,a=krt('Usulen','-Tarih: ______\n-Tarih: ______')),['Boş tarihe imza atmam','Usulense imzalarım, herkes imzalıyor','Tarihsiz imzalar, sonra unuturum'],'Usulen imzalanan kâğıt, usulen **doldurulur**. Ev sahibinin gerçek kaygısını sor: belki kefil ya da güvence yeter.',['','Herkesin imzalaması seni korumaz.','Unutan sen olursun, o değil.'])))

# ───────── 7
teslim=D('teslim','Anahtar günü',7,
 B('adim','Eşya girmeden bir saat',
  T('Çıkarken “bunu sen kırdın” sözünü bugün önlersin. Ev **boşken** yap.',**EVI,a=plan()),
  ZZ('Video çek','Kapıdan başla, tek çekimde bütün odalar. Çizikleri, lekeleri **sesli** say. Aynı gün kendine e-postayla yolla: tarihi kalır.',**EVI,a=plan('antre')),
  ZZ('Sayaçları yaz','Elektrik, su, gaz: sayaç numarası ve son sayı, **fotoğrafıyla**. Eski borç sana kalmasın.',**KGT,a=krt('Sayaçlar','+Elektrik 48.211\n+Su 1.093\n+Gaz 7.540')),
  ZZ('Tutanağı imzala','Demirbaşlar, kusurlar, anahtar sayısı. İki kopya, iki imza. **Kombi, ocak, klima** çalışıyor mu, yaz.',**KGT,a=krt('Teslim tutanağı','+3 anahtar, 1 kumanda\n?Parkede 2 çizik\n?Banyo tavanı lekeli')),
  ZZ('Kilidi değiştir','Eski kiracılarda kaç kopya var bilinmez. **Silindir** değiştirmek beş dakika; eskisini sakla, çıkarken geri tak.',**EVI,a=ks(240,t='sen')),
  ZZ('Adresini taşı','Taşındıktan sonra **yirmi iş günü** içinde adres bildirimi: nüfus müdürlüğü ya da e-Devlet.',**KGT,a=krt('İlk ay','+Adres bildirimi\n+Abonelikler\n?DASK poliçesi')),giris=1),
 tani('Yıllar sonra',
  q3('Çıkarken ev sahibi salondaki parke çiziği için depozitodan kesmek istiyor. Elinde **giriş videosu** var.',dict(**EVI,a=plan('salon')),['Videodaki çiziği gösteririm','Yarısını ödeyip kavgayı bitirmek isterim','Videoyu silerim'],'Evi **aldığın gibi** geri verirsin; ilk günün kaydı bu cümlenin kanıtıdır.',['','Ödemen gerekmeyeni ödeme.','En iyi kanıtın o.']),
  q3('Dört yıl oturdun, duvarlar **soldu**, kapı kolu gevşedi. Bedeli kimin?',dict(**EVI,a=plan()),['Ev sahibinin','Tümü kiracının, çünkü evi o kullandı','Yarı yarıya'],'Kiracı, olağan kullanmanın yaptığı **eskimeden** sorumlu değildir. Duvara açtığın kocaman delik başka.',['','Normal yaşamanın bedelini kira ödüyor.','Kanunda böyle bir bölüşme yok.'])),tag='Yap')

# ───────── 8
otur=D('otur','İçinde yaşarken',8,
 A('Bozuldu: kim yaptırır?',
  T('Basit sınır: **küçük ve gündelik** olan kiracının, evin kendisi ve büyük tesisat ev sahibinin. Ampul sende; su borusu, kombi arızası, çatı onda.',**KGT,a=krt('Kiracı','+Ampul, conta\n+Temizlik\n+Kendi kırdığı',125,140,w=200),b=krt('Ev sahibi','+Boru, çatı\n+Kombi arızası\n+Dış cephe',355,140,w=200)),
  T('Büyük arızayı **gecikmeden, yazılı** bildir. Bildirmezsen büyüyen zarardan sen sorumlu olabilirsin. Makul bir süre ver.',yeni=1,**KGT,a=krt('Mesaj','+Tarih, fotoğraf\n+“Boru sızdırıyor”\n+“10 gün içinde lütfen”')),
  T('Süre geçti, onarılmadı: kanun, işi **onun hesabına** yaptırıp kiradan düşmeye izin verir. Fatura ve yazışma olmadan bunu yapma; ağır durumda sözleşmeyi de bitirebilirsin.',yeni=1,**EVI,a=ks(150,t='sen'),b=ob('belge',330,150,w=110,h=140,t='fatura',z1=18))),
 kk('Kiracı','Kombi sustu',
  dict(z='Ocak, dışarısı 2 derece',b='Kombi arıza verdi, ev **soğuk**. Ev sahibi telefonu açmadı.',a=dict(**EVI,a=ks(240,t='sen',yuz='uzgun')),
   o=[['Arıza kodunu ve fotoğrafı yazılı yollarım','Akşam cevap geldi: “Bakacağım.” Elinde tarihli bir **bildirim** var.'],['Kızar, kirayı keserim','Kira **ödenmemiş** sayıldı; haklıyken borçlu duruma düştün.']]),
  dict(z='Üç gün sonra',b='Hâlâ gelen yok. Servis “parça **3.800 lira**, bugün takarım” diyor.',a=dict(),
   o=[['Yazıyla son kez sorar, faturayı alıp yaptırırım','Fatura ve yazışmayla kiradan **düştün**. Ev sahibi itiraz edemedi.','son','Kâğıtlı çözüm'],['Yaptırırım, faturasız, sonra söylerim','“Kim dedi yaptır diye?” Ortada **kâğıt** yok, para sende kaldı.','son','Söz uçtu']]),
  ex='Isınma gibi temel bir şeyde “makul süre” günlerle ölçülür, haftalarla değil. Sırayı bozma: **bildir, süre ver, belgele**.'),
 fms('Kimin cebinden?','Evde bir şey bozuldu. Masraf kimin?',[('k','Kiracı'),('e','Ev sahibi')],
  ('💡','Koridorun ampulü patladı','k','Gündelik bakım.','Büyük mü, küçük mü?'),
  ('🚿','Duvarın içindeki boru sızdırıyor','e','Tesisat evin **parçasıdır**.','Evle birlikte mi geldi?'),
  ('🌧️','Çatı akıtıyor','e','Önce ev sahibi, sonra bina yönetimi: çatı **ortak** alandır.','Kaç dairenin üstünü örtüyor?'),
  ('🍳','Misafirin çocuğu ocağın camını kırdı','k','Olağan eskime değil, **kaza**; senin konuğun.','Kendiliğinden mi oldu?')),
 tani('Ocak ayında zam',
  q3('Kira 27.000. Yenileme Aralık 2026. Ev sahibi **40.000** istiyor.',dict(**KGT,a=krt('Hesap','?27.000 × 1,3113\n?= 35.405')),['35.405’ten fazlasını ödemek zorunda değilim','40.000, çünkü çevredeki kiralar o kadar oldu','Hiç artış olmaz'],'Beş yıl dolmadıysa sınır **endekstir**; çevredeki kira o hesaba girmez. Beş yıldan sonra emsale bakılabilir.',['','Emsal, beşinci yıldan sonra devreye girer.','Sözleşmede artış varsa sınır kadar istenir.']),
  q3('İki kez üst üste kirayı geç yatırdın, ikisinde de **yazılı ihtar** geldi. Neden ciddi?',dict(**KGT,a=krt('Aynı kira yılı','-1. ihtar: mart\n-2. ihtar: ağustos')),['Çıkarılma sebebi olabilir','Yalnızca gecikme faizi ödersin, başka sonucu olmaz','Kira iki katına çıkar'],'Aynı kira yılında **iki haklı ihtar**, yıl sonunda dava hakkı verir. Otomatik ödeme talimatı bu derdi bitirir.',['','Faizden ötesi var.','Ceza koşulu konutta geçersizdi.'])),tag='Yap')

# ───────── 9
cikis=D('cikis','Çıkmak ve çıkarılmak',9,
 B('kartlar','Sözleşme nasıl biter?',
  ZZ('Sen çıkmak istersen','Süre bitmeden **en az 15 gün** önce yazılı bildir. Bildirmezsen aynı koşullarla bir yıl uzar.',i='15 gün',**KGT,a=krt('Bildirim','+Yazılı\n+Bitişten 15 gün önce')),
  ZZ('Süre ortasında çıkarsan','Borcun hemen bitmez: ev **makul bir sürede** yeniden kiralanana kadar sürer. Yerine kabul edilebilir bir kiracı bulursan kurtulursun.',i='erken çıkış',**EVI,a=ks(150,t='sen'),b=ks(330,c='#5a7a4a',t='yeni kiracı')),
  ZZ('“Süren doldu, çık”','Yetmez. Ev sahibi yalnız **süre bitti** diye çıkaramaz. On yıllık uzama dolduktan sonra, üç ay önceden bildirerek sebepsiz bitirebilir.',i='sık yanılgı',**KGT,a=krt('Süre bitti','-Tek başına sebep değil\n?10 yıl uzama sonrası: evet')),
  ZZ('Gerçekten ihtiyacı varsa','Kendisi, eşi, çocuğu, anne babası için **zorunlu** ihtiyaç; büyük onarım. Dava ister. Çıkardıktan sonra evi üç yıl başkasına kiralayamaz; kiralarsa en az bir yıllık kira tazminat.',i='ihtiyaç',**KGT,a=krt('İhtiyaç davası','?Gerçek ve zorunlu\n+3 yıl başkasına yok')),
  ZZ('Ev satılırsa','Sözleşmen yeni sahiple **sürer**. Onun ihtiyacı varsa bir ayda yazılı bildirir, dava için altı ay bekler.',i='yeni sahip',**SOK,a=bina(150,kat=4),b=krt('Satıldı','+Sözleşme sürer',350,130,w=190))),
 A('Depozitonun dönüşü',
  T('Çıkışta evi birlikte gez, eksikleri **o gün** yazdır. Ev sahibi eksiği hemen yazılı bildirmezse, ilk bakışta görülebilecek şeyler için sonradan senden isteyemez.',**EVI,a=plan()),
  T('Depozito bankadaysa ve ev sahibi **üç ay** içinde dava ya da takip açtığını bildirmezse banka, istersen parayı sana verir. Kanunun istediği hesabın değeri burada.',yeni=1,**KGT,a=krt('Çıkıştan sonra','+Son sayaçlar\n+Anahtar tutanağı\n+3 ay: güvence serbest'))),
 tani('Kapıda bir kâğıt',
  q3('Ev sahibi: “Sözleşme bir yıllıktı, **doldu**. Ay sonunda çıkıyorsun.” İkinci yıldasın.',dict(**EVI,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a')),['Süre dolması yetmez; otururum','Ay sonuna kadar çıkmak zorundayım','Yeni ve iki katı bir sözleşme imzalarım'],'Bildirim yapmadığın için sözleşme **uzadı**. Kibarca yaz: “Kanuni bir sebep varsa bildirin.” Kiranı aksatma.',['','Süre bitimi kiracının hakkıdır, ev sahibinin değil.','Korkuyla imza atma.']),
  q3('“Oğlum evleniyor” diye çıkardı. Dört ay sonra ev ilanda, **iki katı kirayla**.',dict(**KGT,a=krt('İlan','?Aynı ev\n?Kira iki katı')),['Tazminat isteyebilirim','Artık çıktığım için hiçbir hakkım kalmadı','Eve geri girerim'],'İhtiyaçla boşaltılan ev haklı bir neden olmadan **üç yıl** başkasına kiralanamaz. Tazminat en az son yılın kirası kadar. İlanın görüntüsünü sakla.',['','Hak, çıkışla bitmiyor.','Kendi başına girmek suç olur.'])))
