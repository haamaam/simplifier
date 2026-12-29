"""Ev kiralamak ve almak, ikinci yarı: fiyat, bina, tapu, kredi, masraf, imza, projeden almak, son sınav, kontrol listesi.
Kredi sınırı: BDDK 29.01.2026 / 11364 ve 19.11.2026 / 11604 (iki konut kuralı), basından. Ön ödemeli satış: 6502 sayılı Kanun md. 40-46.
Güvenli ödeme tarihi: Taşınmaz Ticareti Yönetmeliği değişikliği, 01.10.2026 (1/12/2026)."""
from ev1 import *

# ───────── 10
fiyat=D('fiyat','Bu ev kaç eder?',9,
 A('Sahibinin istediği, evin değeri değil',
  T('İlandaki sayı bir **istek**tir. Değeri bulmanın yolu: aynı mahallede, benzer yaşta, benzer katta **satılmış** evler. Emlakçıya “kaça ilanda” değil “kaça **kapandı**” diye sor.',**KGT,a=krt('Aynı sokak, net 85 m²','?İlan: 5.400.000\n?İlan: 5.250.000\n+Satılan: 4.850.000',w=290)),
  T('Hepsini **net metrekareye** böl, ortasını al. Sonra düzelt: asansör yok, en üst kat, kuzey cephe… Her biri aşağı çeker; balkon, manzara, otopark yukarı.',yeni=1,**KGT,a=yazi(240,130,'4.850.000 ÷ 85',26),b=yazi(240,180,'≈ 57.000 TL / m²',26)),
  T('İkinci terazi **kira**: evin fiyatını yıllık kirasına böl. Çıkan sayı, evin kaç yılda kendini ödediğidir. Mahallenin ortalamasından çok yüksekse fiyat şişkindir.',yeni=1,**KGT,a=yazi(240,130,'4.850.000 ÷ (12 × 27.000)',24),b=yazi(240,180,'≈ 15 yıl',28))),
 B('kartlar','Fiyatı kıran, fiyatı tutan',
  ZZ('Satıcı neden satıyor?','Tayin, miras, yeni ev almış… **Acelesi** olan için kesin alıcı, yüksek fiyattan değerlidir.',i='sor',**EVI,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a',t='satıcı')),
  ZZ('İlan kaç gündür duruyor?','İki ay duran ev, piyasanın “**pahalı**” demesidir. Fiyat geçmişine bak.',i='süre',**KGT,a=krt('Fiyat geçmişi','?Eylül: 5.600.000\n?Kasım: 5.400.000\n+Aralık: 5.250.000')),
  ZZ('Belgeli eksik','“Pahalı” deme. “Doğrama değişecek, iki teklif aldım: 180 bin” de. Rakam **kaynağıyla** konuşur.',i='pazarlık',**KGT,a=krt('Yapılacaklar','?Doğrama: 180 bin\n?Tesisat: 90 bin')),
  ZZ('Hazır olmak','Kredi ön onayı ve peşinatı hazır olan alıcı **bugün** alır. Bu, indirimin en güçlü sebebidir.',i='koz',**KGT,a=krt('Cebinde','+Kredi ön onayı\n+Peşinat hazır'))),
 soh('Masada','Satıcı','85 m², 5.250.000 istiyor. Satılan benzerler 4,85 milyon dolayında; doğrama ve tesisat 270 bin tutacak.',
  (['Beğendiniz mi? Fiyat son.'],['Beğendim. Aynı sokakta geçen ay kapanan iki satışı getirdim, bakalım mı?','Hangileriymiş?',1,'Evi övdün, sonra **emsali** koydun. Kavga değil, hesap.'],['Bu eve dört buçuk bile çok.','O zaman almayın.',0,'Dayanaksız kırdın; listeyi gösterme şansın da gitti.']),
  (['Onlar eskiydi, benimki bakımlı.'],['Doğrama ve tesisat için iki teklif aldım: 270 bin.','Pencereler… doğru, eskidi.',1,'Eksiği **belgeyle** söyleyince itiraz kısalır.'],['Bakımlı dediğiniz bu mu?','Ne demek istiyorsunuz?',0,'Alay, satıcıyı savunmaya geçirir.']),
  (['Beş yüz bin aşağı inemem ama.'],['4.900.000 olursa kredim hazır, bu hafta tapuya gidelim.','4.950. Tamam.',1,'Net rakam ve **tarih**. Belirsizliğin bitmesi satıcı için de değerli.'],['Bir düşüneyim, haber veririm.','Siz bilirsiniz.',0,'Düşünmek serbest; ama anlaşma sıcakken **bir sonraki adım** söylenir.'])),
 tani('Terazi',
  q3('6 milyonluk ev, aylık kirası **20 bin**. Aynı mahallede benzerleri 15–16 yılda kendini ödüyor.',dict(**KGT,a=yazi(240,150,'6.000.000 ÷ 240.000',28)),['Pahalı: 25 yıl ediyor','Ucuz, çünkü kirası da düşükmüş','Uygun: 15 yıl'],'Kira, evin **gerçek kullanım** değerini gösterir. Fark varsa nedenini sor: imar beklentisi mi, yalnız istek mi?',['','Düşük kira fiyatı ucuz yapmaz.','Bölmeyi yeniden yap.']),
  q3('Komşu ev “7 milyona **ilanda**” diye seninkine 6,8 istiyorlar.',dict(**KGT,a=krt('Kanıt','?Komşu ilan: 7 milyon\n?Satış: yok')),['Satılmış örnek isterim','Yedi istenen yerde 6,8 indirimli sayılır','İlanı ucuz bulurum'],'Satılmayan ilan, **istek**tir. Yüz kişi yüksek istese de değer, birinin ödediğidir.',['','Yüksek istekten indirim, indirim değildir.','Karşılaştıracak satış yok.'])))

# ───────── 11
yapi=D('yapi','Binanın iskeleti',10,
 A('Yıl bir ipucu, garanti değil',
  T('Türkiye’de deprem kuralları 1998’de sıkılaştı; 1999 depreminden sonra bağımsız **yapı denetimi** başladı (2001’de bazı illerde, 2011’de her yerde). 2019’da yeni yönetmelik geldi.',**KGT,a=cb(90,45,'1998 öncesi','incele',c='#c8573a'),b=cb(200,80,'1998–2010','sor',c='#c8a05a'),c=cb(310,115,'2011 sonrası','denetimli',c='#6a9a6a'),d=cb(420,140,'2019 sonrası','yeni kural',c='#2f7d43')),
  T('Ama 2015 binasında duvar yıkılmış, 1985 binası güçlendirilmiş olabilir. Üç şey birlikte bakılır: **zemin, tasarım, sonradan ne yapıldığı**.',yeni=1,**SOK,a=bina(130,kat=5),b=krt('Üç soru','?Zemin ne?\n?Kim denetledi?\n?Sonra ne değişti?',350,130,w=200))),
 B('kartlar','Sokaktan görülenler',
  ZZ('Dükkânlı zemin','Alt kat camlı ve yüksek, üst katlar duvar dolu. Depremde yük o **yumuşak kata** biner. Tek başına “alma” demez; projeyi mühendise sordur.',i='yumuşak kat',**SOK,a=bina(kat=5,dukkan=1)),
  ZZ('Eksilen kolon','Dükkân genişlesin diye kolon kesilmiş ya da inceltilmiş. En **ağır** kusur. Zemin kattaki kolonları üst katla karşılaştır, projeyle doğrulat.',i='vazgeçme sebebi',**SOK,a=bina(kat=5,dukkan=1,kolon=1)),
  ZZ('Çıkma','Birinci kattan sonra bina dışarı taşıyor. Yükü taşıyan kirişler kesintiye uğramış olabilir; eski yapıda **soru işareti**.',i='sor',**SOK,a=bina(kat=5,cikma=1)),
  ZZ('Bodrumda','İn ve bak: su, pas kusan beton, açığa çıkmış **demir**. Binanın en dürüst odası burasıdır.',i='mutlaka in',**KGT,a=krt('Bodrum','-Paslı demir\n-Dökülen beton\n?Rutubet'))),
 B('adim','Belgeyle doğrula',
  T('Göz eler, **mühendis** karar verir.',**SOK,a=bina(kat=5)),
  ZZ('Yerini sor','AFAD’ın deprem tehlike haritasına e-Devlet’le girilir; adresinin **sarsıntı** beklentisini gösterir. Zemin etüdü belediyede, proje dosyasındadır.',**KGT,a=krt('AFAD haritası','?Yer ivmesi\n?Zemin sınıfı')),
  ZZ('Riskli yapı kaydı','Tapudaki **beyanlar** bölümünde yazar. Kaydın **olmaması**, binanın sağlam olduğunu göstermez: çoğu bina hiç incelenmemiştir.',**KGT,a=krt('Tapu, beyanlar','-Riskli yapı\n?Boşsa: incelenmemiş olabilir',w=280)),
  ZZ('Proje ve iskân','Belediyede ya da yönetimde proje. Evin **bugünkü hâli** projeyle aynı mı? Kapatılmış balkon, eklenmiş kat sorun olur.',**EVI,a=plan('balkon')),
  ZZ('Karot ve rapor','Karot: kolondan alınan beton parçası. Tek başına yetmez; demir, zemin ve projeyle birlikte **deprem performansı** hesaplanır. Bütün bina için kat maliklerinin kararı gerekir.',**KGT,a=krt('İnşaat mühendisi','+Beton\n+Demir\n+Zemin\n+Hesap')),giris=1),
 fms('Sokaktan bir bakış','Gördüğün şeye ne dersin?',[('m','Mühendise sor'),('v','Vazgeç'),('g','Önemsiz')],
  ('🏪','Zemin kat kuyumcu, camlı, tavanı yüksek','m','Yumuşak kat olabilir; **proje** söyler.','Alt kat üsttekilere benziyor mu?'),
  ('🪚','Market açılırken iki kolon “inceltilmiş”','v','Taşıyıcı **azaltılmış**. Tadilatın izni ve hesabı yoksa oturulmaz da.','Yükü ne taşıyor?'),
  ('🖌️','Dış boyası solmuş','g','Boya taşımaz. Yalnız pazarlık.','İskelet mi, giysi mi?'),
  ('🧱','Bodrumda kolonun demiri görünüyor, pas kusuyor','m','Paslanan demir şişer, betonu **patlatır**. Ne kadar ilerlediği ölçülür.','Demiri ne korurdu?')),
 tani('Kayıt temiz',
  q3('Satıcı: “Riskli yapı kaydı **yok**, bina sağlam.” Yapı 1987.',dict(**SOK,a=bina(kat=5,dukkan=1)),['Kayıt yok, inceleme de yok olabilir','Devlet kaydında yoksa bina sağlamdır','Yıla bakmak yersiz'],'Riskli yapı kaydı **başvuru** olursa düşer. Sorulacak soru: bu bina hiç incelendi mi, raporu nerede?',['','Kayıt, incelenenleri listeler.','Yıl tek başına yetmez ama ilk ipucudur.']),
  q3('2014 binası, yapı denetimli. Altındaki kafe geçen yıl **duvarı ve bir kolonu** kaldırmış.',dict(**SOK,a=bina(kat=5,dukkan=1,kolon=1)),['Denetim, sonradan yapılanı bilmez','2014 olduğu için sorun olmaz','Kafe kapanırsa düzelir'],'Bina, bugün ayakta duran **hâliyle** sağlamdır ya da değildir. Belediyeye bildirilecek bir durum.',['','Kural, kolon varken geçerliydi.','Kesilen kolon geri gelmez.'])),tag='Yap')

# ───────── 12
tapu=D('tapu','Tapuyu okumak',10,
 A('Kâğıtta yazan, aldığın şeydir',
  T('Gezdiğin ev üç oda olabilir; tapuda “**depo**” yazıyorsa depo almış olursun. Güncel tapu kaydını satıcı e-Devlet’teki **Web Tapu**’dan çıkarır. Eski fotokopiye bakma.',**KGT,a=krt('Tapu kaydı','?Ada 214, parsel 9\n?Bağımsız bölüm: 7\n?Nitelik: mesken')),
  T('Dört yere bak: **sahip**, **nitelik**, **mülkiyet türü**, **kısıtlamalar**. Satıştan önceki gün bir daha çıkart: ipotek bir günde konur.',yeni=1,**KGT,a=krt('Dört bakış','?Kimin?\n?Ne?\n?Hangi tür?\n?Üstünde ne var?'))),
 B('kartlar','Sözlük',
  ZZ('Kat mülkiyeti','Bina bitmiş, **iskân** (yapı kullanma izni) alınmış, daire resmen “ev”. Aradığın bu.',i='tamam',**KGT,a=krt('Tür','+Kat mülkiyeti')),
  ZZ('Kat irtifakı','Arsa payına bağlı, inşaat **bitmemiş** sayılır. Yeni binada olağan; on yıllık binada “iskân neden alınmamış?” diye sor. Fazla kat, borç ya da proje aykırılığı olabilir.',i='neden?',**KGT,a=krt('Tür','?Kat irtifakı')),
  ZZ('Hisseli arsa tapusu','Dairen değil, **arsadan bir pay**. “Şu kat senin” sözü tapuda yok. Kredi çoğu kez çıkmaz.',i='dikkat',**KGT,a=krt('Tür','-Arsa, 1/12 hisse')),
  ZZ('İpotek','Satıcının krediyle borcu var. Satılabilir; ama borç kapatılıp kaldırma yazısı **tapuyla aynı anda** alınmalı.',i='çözülür',**KGT,a=krt('Kısıtlama','?İpotek: X Bankası')),
  ZZ('Haciz ve tedbir','Alacaklı ya da mahkeme araya girmiş. **Kalkmadan** alma: satıcının borcu eve yapışıktır.',i='dur',**KGT,a=krt('Kısıtlama','-Haciz\n-İhtiyati tedbir')),
  ZZ('Aile konutu, kiracı','Aile konutu şerhi varsa eşin **onayı** gerekir; şerh yoksa da sor. İçinde kiracı varsa sözleşmesiyle birlikte gelir.',i='içindekiler',**EVI,a=ks(150,c='#7a5a3a',t='satıcı'),b=ks(330,kad=1,c='#b5643a',t='eşi'))),
 dict(t='eksobd',h='Tapu kaydında av',tur=[
  dict(b='12 yıllık binada daire. **Soru sorman gereken** satırlara dokun.',sat=[['Nitelik','Mesken','mesken',0],['Mülkiyet türü','Kat irtifakı','kat mülkiyeti',1],['Malik','Satıcı, tam','satan kişi',0],['İpotek','Yok','yok',0],['Beyanlar','Riskli yapı','boş',1]],ex='Kat irtifakı: iskân on iki yıldır neden yok? “Riskli yapı” beyanı: bina için **yıkım** süreci başlamış olabilir. Oturmak için alınmaz; dönüşüm hesabı uzman ister.'),
  dict(b='Başka daire, 6 yıllık. Satıcı “tertemiz” diyor.',sat=[['Nitelik','Mesken','mesken',0],['Mülkiyet türü','Kat mülkiyeti','kat mülkiyeti',0],['Malik','Satıcı 1/2, kardeşi 1/2','satan kişi, tam',1],['İpotek','Var, 1.200.000','yok',1,'İpotek tek başına engel değil; ama **sormadan** geçilmez.'],['Haciz','Yok','yok',0]],ex='Kardeşinin imzası olmadan yalnız **yarısını** alırsın. İpotek borcu, senin ödediğin paradan bankaya kapatılır ve kalkar; kalanı satıcıya.')]),
 tani('Son bakış',
  q3('Satıcı pazartesi temiz tapu gösterdi. Satış **perşembe**. Çarşamba ne yaparsın?',dict(**KGT,a=krt('Pazartesi','+Kısıtlama yok')),['Kaydı yeniden isterim','Pazartesi baktım, bir haftada bir şey değişmez','Parayı şimdi yollarım'],'Haciz bir **günde** konur. Kayıt, baktığın anın fotoğrafıdır.',['','Bir günde değişebilir.','Devir olmadan para gitmez.']),
  q3('“Daireyi al, tapuyu **sonra** veririm; aramızda noterli kâğıt yaparız.”',dict(**EVI,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a',t='satıcı')),['Tapu müdürlüğü dışında ev alınmaz','Noter onaylıysa ev artık benimdir','Elden kâğıt da olur'],'Mülkiyet yalnız **tapu siciline** yazılınca geçer. Noterdeki satış vaadi, devri istemeye yarar; evi senin yapmaz.',['','Vaat ile satış ayrı şeyler.','Adi yazılı ev satışı geçersizdir.'])),tag='Yap')

# ───────── 13
kredi=D('kredi','Krediyi kendin hesapla',11,
 A('Banka evin tamamını vermez',
  T('Üst sınırı devlet koyar; evin **ekspertiz değerine** ve **enerji sınıfına** bağlıdır. Ekspertiz: bankanın gönderdiği bağımsız uzmanın biçtiği değer. Satış fiyatından düşük çıkabilir.',**KGT,a=krt('5 milyona kadar olan ev','+A, B sınıfı: %90\n?C sınıfı: %80\n-Diğer: %70',w=280)),
  T('Değer yükseldikçe pay azalır: 5–7 milyonda %80, 70, 60; 7–10 milyonda %70, 60, 50. Ailenin adına zaten **iki konut** varsa bu oranlar dörtte bire iner. (Aralık 2026.)',yeni=1,**KGT,a=cb(100,135,'5 mn’a kadar','%90',c='#2f7d43'),b=cb(200,120,'5–7','%80',c='#6a9a6a'),c=cb(300,105,'7–10','%70',c='#c8a05a'),d=cb(400,75,'10–20','%50',c='#c8573a'))),
 A('Taksidi ne belirler?',
  T('Üç kol: **kredi tutarı, aylık faiz, vade** (ay sayısı; konutta en çok 120). Vadeyi uzatınca taksit düşer, toplam faiz büyür. Bir yerden sonra uzatmak taksidi pek düşürmez.',**KGT,a=cb(100,150,'36 ay','88 bin',c='#c8573a'),b=cb(210,116,'60 ay','68 bin',c='#c8a05a'),c=cb(320,96,'120 ay','56 bin',c='#2f7d43')),
  T('Çubuklar 2 milyon lira ve ayda **%2,7** içindi. 120 ayda bankaya toplam 6,8 milyon ödersin. İleride faiz düşerse krediyi yenileme (**yeniden finansman**) hakkını sor; erken kapatma tazminatını da.',yeni=1,**KGT,a=cb(150,44,'2 mn','aldığın',c='#2f7d43',w=90),b=cb(320,150,'6,8 mn','ödediğin',c='#c8573a',w=90))),
 A('Üç sınır, birden',
  T('Bir: banka payı aşılmasın. İki: taksit **gelirin yüzde 40’ını** geçmesin. Üç: peşinatı verince elinde harç, masraf ve en az **iki aylık gelir** kalsın. Boş cüzdanla taşınan, ilk arızada borca girer.',**KGT,a=krt('Önce kontrol','+Banka payı\n+Taksit ≤ gelirin %40’ı\n+Elde iki aylık gelir',w=290))),
 dict(t='evkkredi',h='Peşinatı ve vadeyi ayarla',tur=[
  dict(gelir=110,birikim=2300,fiy=3000,sin=2,faiz=2.8,b='Aile geliri ayda **110 bin**, birikim **2,3 milyon**. Üç sınırı birden tuttur.',ex='Burada banka değil **gelir** sıkıştırdı: banka %70 verirdi, taksit izin vermedi. Ucuz görünen ev, faiz yüksekken büyük peşinat ister.'),
  dict(gelir=160,birikim=3900,fiy=4800,sin=0,faiz=2.7,b='Gelir **160 bin**, birikim **3,9 milyon**. Ev A sınıfı; banka çoğunu verebilir. Vermesi, alman gerektiği anlamına gelir mi?',ex='Banka 4,3 milyona kadar “olur” diyebilirdi. Doğru soru “ne kadar verir” değil, “**rahat** ne kadar öderim”.'),
  dict(gelir=180,birikim=4700,fiy=6000,sin=2,faiz=2.7,b='Gelir **180 bin**, birikim **4,7 milyon**, ev 6 milyon. Peşinatı sonuna kadar zorlarsan ne olur?',ex='Hepsini yatırınca elde para kalmadı, azını yatırınca taksit büyüdü. Aradaki **dar aralık** senin evin. Yoksa ev pahalıdır.')]),
 tani('Bankada',
  q3('Ev 5 milyona anlaştınız, ekspertiz **4,5 milyon** çıktı. Banka payı neyin üzerinden?',dict(**KGT,a=krt('İki sayı','?Satış: 5.000.000\n?Ekspertiz: 4.500.000')),['4,5 milyonun','5 milyonun, çünkü gerçekten ödeyeceğim o','İkisinin ortasının'],'Aradaki yarım milyon da peşinata eklenir. Ayrıca bir **pazarlık** haberidir: bağımsız biri evi daha ucuz buldu.',['','Banka kendi uzmanına bakar.','Ortalama alınmaz.']),
  q3('İki teklif: aylık **2,65** ama sigorta ve dosya 90 bin; aylık **2,75**, masraf 15 bin. Neyi karşılaştırırsın?',dict(**KGT,a=krt('A','?%2,65\n-Masraf 90 bin',125,140,w=190),b=krt('B','?%2,75\n+Masraf 15 bin',355,140,w=190)),['Masraflar dahil toplam ödemeyi','Yalnız faizi, düşük olan her zaman kazanır','Bankanın büyüklüğünü'],'İki bankadan da yazılı **ödeme planı** iste; toplamı ve yıllık maliyet oranını yan yana koy. Küçük kredide masraf, büyükte faiz ağır basar.',['','Masraf, faizin görünmeyen parçası.','Taksidi ismin ödemez.'])),tag='Yap')

# ───────── 14
masraf=D('masraf','Fiyatın üstüne ne biner?',7,
 B('kartlar','Alıcının faturası',
  ZZ('Tapu harcı','Satış bedelinin **yüzde 4’ü**; kanunda yarısı alıcının, yarısı satıcının. Uygulamada çoğu satıcı hepsini alıcıdan ister: **pazarlıkta** konuş.',i='%2 + %2',**KGT,a=krt('5 milyonluk ev','?Senin payın 100.000\n?Satıcının payı 100.000')),
  ZZ('Döner sermaye','Tapunun işlem ücreti; ile göre değişir. İstanbul’da 2026’da **6–7 bin** lira dolayı.',i='küçük',**KGT,a=krt('Tapu','?Döner sermaye')),
  ZZ('Emlakçı','Satışta toplam ücret yüzde 4 + KDV’yi geçemez; aksi yazılmadıysa **iki taraf paylaşır**. Yer gösterme kâğıdını okumadan imzalama.',i='en çok %4 + KDV',**KGT,a=krt('Hizmet bedeli','?Senin payın %2 + KDV')),
  ZZ('Kredi masrafları','Ekspertiz, ipotek işlemi, dosya, hayat ve konut sigortası. Hayat sigortasını **başka şirketten** almayı sorabilirsin.',i='sor',**KGT,a=krt('Banka','?Ekspertiz\n?Dosya\n?Sigorta')),
  ZZ('Her yıl','**DASK** (zorunlu deprem sigortası), konut sigortası, emlak vergisi, aidat, büyük onarım payı. DASK yalnız binayı, belli bir **üst sınıra** kadar öder; eşyayı ödemez.',i='bitmeyen',**SOK,a=bina(150,kat=4),b=krt('Yıllık','?DASK\n?Emlak vergisi\n?Aidat',350,130,w=180))),
 tani('Hesabı kapat',
  q3('Ev 5 milyon. Emlakçı var, kredi yok. Harç ve komisyon payın kabaca kaç? (KDV %20)',dict(**KGT,a=yazi(240,120,'harç %2 + komisyon %2 + KDV',22),b=yazi(240,170,'5.000.000 üzerinden',22)),['220 bin','20 bin, çünkü yüzdeler küçük','1 milyon'],'100 bin harç, 100 bin komisyon, 20 bin KDV. Nakliye ve boya **hariç**. Peşinatını hesaplarken bunu önce ayır.',['','Yüzdesi küçük, evi büyük.','Yüzde yirmi değil.']),
  q3('Satıcı: “Tapuda **üç milyon** gösterelim, harç az çıksın.” Gerçek fiyat beş.',dict(**EVI,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a',t='satıcı')),['Gerçek bedel yazılsın','Kabul ederim, kırk bin lira cebimde kalır','Dört milyonda anlaşırız'],'Sorun çıkarsa elinde yalnız üç milyonun kanıtı olur; satarken kazancın da **büyük** görünür. Eksik harç cezasıyla geri istenir.',['','Kırk bin için iki milyonun kanıtını yakarsın.','Yarım yanlış da yanlış.'])))

# ───────── 15
imza=D('imza','Tapu günü',8,
 B('adim','Para ve ev aynı anda',
  T('En tehlikeli an: paran gitti, ev henüz senin değil. Ya da tersi. Sıra bunun için var.',**EVI,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a',t='satıcı')),
  ZZ('Kapora kâğıdı','Evin ada, parsel, bölüm numarası; tutar; tarih; **kredi çıkmazsa** iade. Para, tapudaki sahibin hesabına.',**KGT,a=krt('Kapora','+Ada, parsel, bölüm\n+Kredi çıkmazsa iade\n+İki imza')),
  ZZ('Randevu','Web Tapu’dan başvurulur, belgeler yüklenir. **DASK** poliçesi, kimlik, harçların ödenmesi.',**KGT,a=krt('Başvuru','+Kimlik\n+DASK\n+Harç ödendi')),
  ZZ('Son kontrol','Sabah kaydı yeniden gör: yeni ipotek, haciz var mı? Eve **bir daha** uğra: boşaltılmış mı, sayaç borcu var mı?',**KGT,a=krt('O sabah','+Kayıt temiz\n+Ev boş')),
  ZZ('Güvenli ödeme','Para emanette bekler, tapu geçince satıcıya aktarılır. Yönetmelikteki zorunluluk tarihi **1 Aralık 2026**; uygulamanın durumunu tapu müdürlüğüne sor. Zorunlu olmasa da iste.',**KGT,a=krt('Sıra','?1. Para emanete\n?2. Tapu devri\n+3. Para satıcıya')),
  ZZ('Tapu elinde','Adını, bölüm numarasını oku. Anahtarları ve **sayaçları** tutanakla al. Aboneliği üstüne geçir; belediyeye emlak vergisi bildirimi yap.',**EVI,a=ks(240,t='yeni sahip',yuz='mutlu')),giris=1),
 kk('Ev alan','Son yarım saat',
  dict(z='Tapu müdürlüğü, 14.00',b='Satıcı: “Bankada işim var, parayı **şimdi** yolla, imzaya yarım saat var.”',a=dict(**EVI,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a',t='satıcı')),
   o=[['Yollarım, zaten imzaya geldik','Yarım saat sonra satıcı **telefonu açmadı**. Paran gitti, ev onun.'],['Para emanete, imzayla geçer','Biraz homurdandı, kabul etti. Risk **ikinizden** de kalktı.']]),
  dict(z='Saat 14.20',b='Memur kaydı okurken: “Dün **haciz** gelmiş.” Satıcı: “Küçük borç, haftaya kaldırırım; siz imzalayın.”',a=dict(),
   o=[['Kalkana kadar imzalamam','Satıcı borcu o gün kapattı, yazı ertesi gün geldi. **İki gün** gecikme.','son','İki gün, bir ömür'],['Küçükmüş, imzalarım','Haciz evle birlikte **sana** geçti; borç büyüyünce ev satışa çıktı.','son','Başkasının borcu']]),
  ex='Tapu günü acele eden taraf, çoğu zaman bir şey bilen taraftır. **Durdurmak** hakkındır.'),tag='Yap')

# ───────── 16
proje=D('proje','Projeden ev almak',8,
 A('Henüz olmayan bir eve para vermek',
  T('Topraktan ya da maketten satışta ucuzluğun karşılığı **risk**tir: bitmeyebilir, gecikebilir, küçülebilir. Kanun bu yüzden özel kurallar koyuyor.',**SOK,a=yazi(150,185,'🏗️',110),b=krt('Risk','?Biter mi?\n?Ne zaman?\n?Çizildiği gibi mi?',340,130,w=210)),
  T('Firmaya değil, **bitirdiklerine** bak: önceki iki projesine git, asansörde bir sakine sor. “Söz verilen günde mi teslim ettiler?”',yeni=1,**SOK,a=bina(150,kat=5),b=ks(330,t='sakin'))),
 B('kartlar','Kanunun verdiği kalkan',
  ZZ('Ruhsat yoksa satış yok','Yapı ruhsatı alınmadan tüketiciye ön ödemeli konut **satılamaz**. Ruhsatın kopyasını belediyeden doğrula.',i='ilk soru',**KGT,a=krt('Belge','+Yapı ruhsatı')),
  ZZ('Sözleşmenin yeri','Tapuya tescil ya da **noterde** satış vaadi. Geçerli sözleşme yapılmadan senden para ya da senet istenemez.',i='tapu ya da noter',**KGT,a=krt('Geçersiz','-Ofiste imzalı form')),
  ZZ('14 gün','Sebep göstermeden, ceza ödemeden **cayma**. Yazılı bildirim yeter.',i='cayma',**KGT,a=yazi(240,165,'14 gün',46)),
  ZZ('24 ay','İki yıl içinde yine sebepsiz **dönebilirsin**; ama satıcı masraf ve süreye göre %2–8 arası bedel isteyebilir. Paranı 180 gün içinde geri vermeli.',i='dönme',**KGT,a=cb(90,35,'0–3 ay','%2',c='#6a9a6a'),b=cb(200,65,'3–6','%4',c='#c8a05a'),c=cb(310,95,'6–12','%6',c='#c8854a'),d=cb(420,125,'12–24','%8',c='#c8573a')),
  ZZ('48 ay','Teslim, sözleşmeden sonra **kırk sekiz ayı** geçemez. Büyük projelerde bina tamamlama sigortası ya da başka teminat gerekir: poliçeyi gör.',i='en geç teslim',**KGT,a=krt('Sor','?Teslim tarihi\n+Tamamlama teminatı'))),
 tani('Satış ofisinde',
  q3('“Bugün 200 bin verirseniz bu fiyat, **sözleşme** haftaya.”',dict(**EVI,a=ks(150,t='sen'),b=ks(330,c='#5a7a4a',t='satış görevlisi')),['Sözleşmesiz para vermem','Fiyatı kaçırmamak için küçük bir ön ödeme yaparım','Senet imzalarım'],'Geçerli sözleşme olmadan istenen ödeme kanuna aykırı. “**Bugüne özel**” sözü, düşünmeni istemeyenin sözüdür.',['','Küçük ön ödeme de ödemedir.','Senet, paradan da tehlikelidir.']),
  q3('Sözleşmeyi imzaladın, on gün sonra **pişman** oldun.',dict(**KGT,a=yazi(240,150,'10. gün',40)),['Cezasız cayarım','Yüzde sekiz öder, ancak öyle çıkarım','Çıkamam'],'On dört gün dolmadı. Noterden ya da kayıtlı e-postayla **yazılı** bildir; tarihi kanıtlanabilsin.',['','O oran ikinci yıl içindi.','İki yıl boyunca bir yolu var.'])))

# ───────── 17
son=D('son','Son sınav: üç ev, bir akşam',10,
 dict(t='eksmuayene',h='Hangisi olur?',tur=[
  dict(b='**1. Kiralık.** 2+1, 74 net, 26 bin. Benzerleri 25–28. Akşam yedi, vaktin **25 dakika**.',dk=25,kar='al',ex='Kusurlar küçük ve sözleşmeye yazılacak türden. Sıradan, iyi bir ev böyledir: seni şaşırtacak **bir şeyi yok**.',kon=[['Su basıncı ve gider',4,'İki musluk açıkken duş iyi akıyor.',0,1],['Köşeler ve dolap arkası',6,'Kuru, tek renk boya.',0,1],['Bir dakika sessizlik',2,'Uzaktan yol sesi, üst kat sakin.',0,1],['Ev sahibi ve tapu adı',4,'Aynı kişi, kimliği yanında.',0,1],['Mutfak dolapları',5,'Bir menteşe gevşek.',1,0],['Balkon ve manzara',5,'Karşı bina yakın.',1,0],['Kiler ölçüsü',4,'Dar.',1,0]]),
  dict(b='**2. Satılık.** 3+1, 90 net, 5,2 milyon; satılan benzerler 5 dolayında. 2013 binası. Vaktin **40 dakika**.',dk=40,kar='paz',ex='Doğrama ve tesisatın **fiyatı belli**, ipotek çözülebilir. Belgeli listeyle 5 milyonun altını konuş; tam fiyata pahalı.',kon=[['Güncel tapu kaydı',8,'Kat mülkiyeti. İpotek var: 600 bin.',1,1],['Bodrum ve zemin kolonları',10,'Kuru, kolonlar üst katla aynı.',0,1],['Doğrama ve tesisat',9,'Pencereler hava alıyor, tesisat eski: teklifler **270 bin**.',1,1],['Yönetici: borç, karar',6,'Mantolama kararı yok, aidat borcu yok.',0,0],['Komşuya soru',7,'Sakin bina.',0,0],['Enerji belgesi',5,'C sınıfı.',0,0],['Site bahçesi',6,'Bakımlı.',0,0]]),
  dict(b='**3. Satılık.** 3+1, 100 net, benzerleri 5,5; bu **4,3 milyon**, “acil”. 1991 binası, altı market. Vaktin **35 dakika**.',dk=35,kar='kac',ex='Kesilmiş kolon ve belgesi olmayan tadilat: riski **ölçülmemiş**. Ucuzluğun nedeni bulundu. Hangi indirim onu karşılar? Hiçbiri.',kon=[['Marketin kolonları',9,'Projedeki iki kolon **yerinde yok**. Tadilat izni gösterilemedi.',2,1],['Güncel tapu kaydı',8,'Kat mülkiyeti, kısıtlama yok.',0,1],['Yönetici: rapor var mı?',6,'“Bakılmadı, **bakılmasın** da” diyor.',2,1],['Salonun ışığı',4,'Güneş alıyor.',0,0],['Banyo',7,'Yenilenmiş, çok şık.',0,0],['Pazarlık',10,'50 bin daha düşer.',0,0]])]),
 tani('Cebine koy',
  q3('Her şey tamam ama satıcı “başka alıcı var, **bu gece** karar ver” diyor.',dict(**EVI,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a')),['Kontrollerim bitince karar veririm','Kaçırmamak için hemen kapora yollarım','Fiyatı artırırım'],'Kaçan ev, evlerden **biridir**. Yanlış alınan ev, on yıldır.',['','Acele, kontrolü atlatmanın en eski yolu.','Rakibi görmeden kendinle yarışma.']),
  q3('Bu kurstan **tek** alışkanlık alacaksan hangisi?',dict(**KGT,a=krt('?','?Yazı\n?Kayıt\n?İkinci ziyaret')),['Önemli olanı yazıya dökmek','İlk gördüğüm evi hızla tutmak','Emlakçıya güvenmek'],'Kira, depozito, onarım, kapora, tapu: anlaşmazlıkların çoğunu **yazılı satır** çözer. İkinci sıra: evi iki ayrı saatte görmek.',['','Hız, satıcının işine yarar.','Güven de belgeyle büyür.'])),tag='Yap')

# ───────── 18
liste=D('liste','Ev gezerken: kontrol listen',5,
 A('Bu ders bir alet',
  T('Sıradaki sayfa evde **kullanılır**. Kiralık mı satılık mı, seç; üç eve kadar A, B, C diye işaretle. Fiyatı ve net alanı yazarsan **metrekare fiyatını** yan yana gösterir.',**EVI,a=ks(130,t='sen'),b=krt('Karşılaştır','+A evi\n?B evi\n-C evi',330,130,w=200)),
  T('Yazdıkların yalnız **bu telefonda** kalır. İnternet gerekmez; bu derse istediğin zaman dönebilirsin.',yeni=1,**KGT,a=yazi(240,185,'📋',100))),
 dict(t='evklis',h='Kontrol listesi',b='**✓** iyi, **✗** kusurlu.',ex='Ağır kusur sayılanlar: sahibin doğrulanamaması, taşıyıcıya dokunulmuş bina, haciz, su alan duvar, sözleşmesiz istenen para. Gerisi **pazarlık**.',
  ortak=[['Net alan ölçüldü ya da belgede görüldü',1],['İki musluk açıkken basınç yeterli, gider hızlı',2],['Köşe, dolap arkası, tavan: nem ve küf yok',3],['Mutfak ve banyoda **topraklı** priz',2],['Bir dakika sessizlikte rahatsız eden ses yok',1],['Pencere yönü pusulayla bakıldı',1],['Gündüz ve akşam, **iki kez** görüldü',1],['Aidat, ısınma ve geçen kışın faturası soruldu',1],['Sahibin adı tapu ve kimlikle aynı',3]],
  kira=[['Önceki kiracı neden çıktı, soruldu',1],['Depozito üç kirayı aşmıyor, makbuzlu',2],['Kira bankadan ödenecek',2],['Boş tarihli kâğıt istenmedi',3],['Onarılacaklar tarihle yazıldı',1],['Boş evin videosu ve sayaç fotoğrafları çekildi',1]],
  satin=[['Satılmış üç benzerle karşılaştırıldı',1],['Kat mülkiyeti var; irtifaksa nedeni belli',2],['Haciz, tedbir yok; ipotek devirle kapanacak',3],['Zemin kat kolonları tam, bodrum kuru',3],['Bina hiç incelenmiş mi, rapor soruldu',2],['Bugünkü hâli projeyle aynı',2],['Ekspertiz ve kredi ön onayı alındı',1],['Harç, komisyon, onarım payı ayrıldı',1],['Para emanetten, devirle birlikte geçecek',3]]),tag='Yap')
