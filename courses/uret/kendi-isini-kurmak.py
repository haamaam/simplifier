"""Kendi işini kurmak: küçük dükkân ya da internet satışı.
Hayatta kalma oranları: TÜİK Girişimcilik ve İş Demografisi 2025 (Aralık 2026), basından. Vergi sınırları kaynaklarda çeliştiği için kursta rakam verilmez, nereden bakılacağı yazılır.
Fiyatlar uydurma örnektir. Vergi ve hukuk öğüdü değildir."""
from ortak import *
DUK=dict(zf=ob('fon',240,145,z=-9,c='#ece3d3'),zz=ob('zemin',240,240,z=-8,c='#b89a72'))
SOK=dict(zf=ob('fon',240,145,z=-9,c='#d5e3ea'),zz=ob('zemin',240,240,z=-8,c='#a9aca6'))
KGT=dict(zf=ob('fon',240,145,z=-9,c='#f1efe6'))
def krt(b,l,x=240,y=145,/,**k): return ob('ekskart',x,y,b=b,l=l,**dict(dict(s=round(min(1.4,440/k.get('w',300)),2) if x==240 else 1.12),**k))
def ks(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(c='#2f6b8a'),**k)))
def duk(ad,x=240,/,**k): return ob('dukkan',x,238,ad=ad,**k)

# ───────── 1
gercek=D('gercek','Önce gerçek',8,
 A('Yüz iş açılır',
  T('TÜİK sayıyor: 2024’te kurulan işlerin **yüzde 74’ü** bir yıl sonra ayaktaydı. 2020’de kurulanların beş yıl sonra ayakta kalanı ise **yüzde 39**.',**KGT,a=cb(110,150,'kuruluş','100',c='#8a9aba'),b=cb(240,111,'1. yıl','74',c='#c8a05a'),c=cb(370,59,'5. yıl','39',c='#c8573a')),
  T('Kapanan her iş batmış değildir; kimi emekli olur, kimi daha iyisini bulur. Ama çoğunun derdi aynı üç şeydir: isteyen **yok**, hesap **yanlış**, para **zamanında gelmiyor**.',yeni=1,**KGT,a=krt('Kapanma nedenleri','-İsteyen yok\n-Fiyat maliyeti karşılamıyor\n-Kasa boşaldı',w=290)),
  T('Bu kursta küçük bir iş kuracak olan **sensin**: bir dükkân ya da internetten satış. Üç derdi sırayla, para harcamadan önce sınayacağız. Sonunda kendi rakamlarını telefonuna yazacaksın.',yeni=1,**SOK,a=ks(120,t='sen'),b=duk('SENİN DÜKKÂN',320))),
 B('kartlar','Neden istiyorsun?',
  ZZ('Bağımsızlık','Patronun gider, yerine **müşteri, vergi takvimi ve kira günü** gelir. İlk yıllar maaşlı işten uzun çalışılır.',i='özgürlük mü?',**DUK,a=ks(240,t='saat 21.40',yuz='uzgun')),
  ZZ('Daha çok para','Olabilir, ama önce **daha az**. İlk ayların maaşı çoğu zaman sıfırdır; evin geçimi başka yerden gelmeli.',i='ne zaman?',**KGT,a=cb(100,20,'1. ay','',c='#c8573a'),b=cb(200,45,'6. ay','',c='#c8a05a'),c=cb(300,90,'1. yıl','',c='#6a9a6a'),d=cb(400,135,'2. yıl','',c='#2f7d43')),
  ZZ('Sevdiğin iş','Kek yapmayı seviyorsun. Pastacılıkta günün yarısı temizlik, satın alma ve hesaptır. **Gerisini** de yapabilir misin?',i='hangi yarısı?',**DUK,a=yazi(150,185,'🍰',80),b=yazi(340,185,'🧾',80))),
 tani('Kendine sor',
  q3('Maaşlı işin var, bir fikrin var. İstifa için **en sağlam** zaman?',dict(**DUK,a=ks(240,t='sen')),['İlk düzenli satışlar gelince','Fikir aklına gelir gelmez, hız kesmeden','Kredi çıkınca'],'Akşam ve hafta sonu küçük başla. Maaş, en ucuz **yatırımcıdır**: hesap sormaz, hisse istemez.',['','Heves kirayı ödemez.','Borç, müşteri değildir.']),
  q3('Evin aylık gideri 60 bin, işin ilk aylarda **para bırakmayacak**. Kenarda ne olmalı?',dict(**KGT,a=yazi(240,150,'60 bin × ? ay',30)),['En az altı aylık ev gideri','Yalnız dükkânın ilk kirası, gerisini kazanırım','Hiçbir şey'],'İşin parası ile evin parası **ayrı** cüzdandır. Ev sıkışınca kasaya el atılır; batan işlerin çoğunda ilk çatlak budur.',['','İlk ay kazanç hayali.','İlk aksilikte ikisi birden durur.'])))

# ───────── 2
musteri=D('musteri','Bunu kim, neden alsın?',9,
 A('Fikir değil, dert ara',
  T('“Harika bir ürünüm var” ile başlayan işler satıcısını sever. “Şu insanların şöyle bir **derdi** var” ile başlayanlar müşterisini. İkisi arasındaki fark, ilk ay belli olur.',**SOK,a=ks(130,t='fikri olan'),b=ks(330,c='#b5643a',kad=1,t='derdi olan',yuz='uzgun')),
  T('Bir cümle kur: **kim**, **ne zaman**, **ne yüzünden** zorlanıyor, bugün **nasıl** idare ediyor? “Herkes” yazdıysan henüz kimse yok.',yeni=1,**KGT,a=krt('Cümle','+Bebekli anneler\n+Akşam yemeğinde\n+Vakit bulamıyor\n?Şimdi: makarna',w=250))),
 soh('Bir müşteri adayıyla','Derya','İki çocuklu, çalışıyor. Sen haftalık **ev yemeği** satmayı düşünüyorsun. Fikrini övdürme; hayatını öğren.'.replace('**',''),
  (['Merhaba, bir şey soracakmışsınız.'],['Dün akşam yemeği nasıl hallettiniz?','Yedide eve geldim, makarna yaptım. Çocuklar yine yemedi.',1,'Geçmişte **olmuş** bir şeyi sordun: gerçek cevap geldi.'],['Haftalık ev yemeği servisi olsa alır mısınız?','Tabii, çok güzel olur!',0,'Nezaket cevabı. “Alırım” diyenlerin çoğu **almaz**.']),
  (['Yani her akşam aynı telaş.'],['Bunu çözmek için hiç para harcadınız mı?','Geçen ay iki kez dışarıdan söyledik. Yedi yüz lira tuttu.',1,'Para harcanan dert **gerçek** derttir. Rakibini de öğrendin: dışarıdan yemek.'],['Peki benimki daha ucuz olsa?','O zaman olur belki…',0,'Henüz fiyat konuşacak bir şey yok; derdini ölç.']),
  (['Aslında en zoru çarşamba. Kurs var.'],['Çarşamba için üç aileye deneme yapıyorum; parasını şimdi verirseniz sizi de yazayım.','Tamam, gelecek çarşamba deneyelim.',1,'En iyi kanıt **ödeme**. Bir kişinin parası, yüz kişinin beğenisinden değerli.'],['Bitirince size haber veririm.','Olur, başarılar!',0,'Kapı kapandı. İlgi varken küçük bir **adım** iste.'])),
 fms('Bu söz kanıt mı?','Duyduklarını tart.',[('k','Kanıt'),('n','Nezaket')],
  ('👏','“Süper fikir, mutlaka yapmalısın!”','n','Hiçbir bedeli yok.','Bunu söylemek ona neye mal oldu?'),
  ('💳','“Şimdi ödeyeyim, haftaya gelsin.”','k','**Para** en açık sözdür.','Cebinden ne çıktı?'),
  ('📱','“Annem de arıyor, numaranı vereyim mi?”','k','Kendi **itibarını** ortaya koyuyor.','Bir şey riske attı mı?'),
  ('🙂','“Açılınca kesin uğrarım.”','n','Tarih yok, para yok.','Ne zaman, kaç kişi?')),
 tani('Kaç kişi yeter?',
  q3('On kişiyle konuştun; sekizi “**güzel**” dedi, hiçbiri çözüm için para harcamamış.',dict(**KGT,a=krt('10 görüşme','?“Güzel”: 8\n-Para harcayan: 0')),['Dert yeterince büyük değil','Yüzde seksen beğendi, hemen başla','İki kişi hatalı'],'İyi haber: bunu **on sohbetle** öğrendin, on aylık kirayla değil. Derdi ya da müşteriyi değiştir.',['','Beğeni kasaya girmez.','Çoğunluk değil, davranış önemli.']),
  q3('Akrabaların ilk yirmi siparişi verdi. Ne biliyorsun?',dict(**DUK,a=ks(130,t='teyzen'),b=ks(240,c='#7a5a3a',t='dayın'),c=ks(350,c='#5a7a4a',t='kuzenin')),['Seni sevdiklerini','İşin tuttuğunu, büyütme zamanının geldiğini','Fiyatın doğru olduğunu'],'Asıl sınav **seni tanımayan** ilk on kişi ve onların ikinci siparişi.',['','Kuzenler biter.','Sevgi fiyata bakmaz.'])))

# ───────── 3
deneme=D('deneme','Küçük, ucuz, hızlı deneme',8,
 A('Dükkândan önce tezgâh',
  T('Amaç satmak değil **öğrenmek**: en pahalı varsayımın hangisi, onu en ucuza nasıl sınarsın? Kafe açmadan hafta sonu standı, marka kurmadan otuz tişört.',**SOK,a=yazi(150,190,'🧺',90),b=ob('ok',215,170,x2=265,y2=170,w=5),c=duk('KAFE',360,s=.8)),
  T('Denemeden önce **sınırı yaz**: “İki hafta sonunda otuz kişi alırsa sürdürürüm.” Sonradan yazılan sınır, hep tutan sınırdır.',yeni=1,**KGT,a=krt('Deneme kartı','?Varsayım: işe giderken kahvaltı alırlar\n?Süre: 10 sabah\n+Sınır: günde 25 satış',w=370))),
 B('kartlar','Dört ucuz deneme',
  ZZ('Ön sipariş','Ürünü yapmadan anlat, **parasını al**, söz verdiğin günde teslim et. Olmazsa iade et ve söyle.',i='internet',**KGT,a=krt('Ön sipariş','+12 kişi ödedi\n?Teslim: 20 gün')),
  ZZ('Kiralık tezgâh','Pazar, fuar, bir kafenin köşesi. **Yüzleri** görürsün: neye bakıp bıraktılar?',i='dükkân',**SOK,a=ks(150,t='sen'),b=yazi(330,190,'🎪',90)),
  ZZ('Elle hizmet','Uygulama yazmadan, siteyi kurmadan, işi telefonla ve **elinle** yap. Yirmi müşteriden sonra neyi makineye vereceğini bilirsin.',i='hizmet',**DUK,a=ks(240,t='sen, telefonla')),
  ZZ('Az çeşit','On kek değil, **iki** kek. Hangisinin sattığını ancak azı görürsen anlarsın.',i='ürün',**DUK,a=yazi(170,190,'🍪',80),b=yazi(310,190,'🍰',80))),
 kk('Kahvaltı satacaksın','On sabahlık deneme',
  dict(z='Metro çıkışı, 7. sabah',b='Sınırın günde **25** satıştı. Ortalama 14. Ama öğrenciler “poğaça var mı?” diye soruyor; sen granola kâsesi satıyorsun.',a=dict(**SOK,a=ks(130,t='sen'),b=ks(270,c='#5a7a4a',s=.9),c=ks(370,c='#7a5a8a',s=.9)),
   o=[['Üç gün poğaça da koyarım','Poğaça günde **31** sattı. Dert doğruymuş, ürün yanlış.'],['Granola daha sağlıklı, anlatırım','Üç gün daha 14. İnsanları **değiştirmek** pahalı iştir.']]),
  dict(z='10. sabahın akşamı',b='Poğaça satıyor ama bir poğaçadan sana kalan **6 lira**. Ayda en iyi 4.800 lira eder.',a=dict(),
   o=[['Yanına çay ekler, ikili satarım','İkiliden **19 lira** kaldı. Deneme kârlı bir şekle girdi.','son','Şekil değişti'],['Çok satarsam kurtarır, dükkân tutarım','Kira 40 bin; bunun için ayda **6.700** poğaça gerekir. Ağustosta kapandı.','son','Az kalan, çok satınca da az']]),
  ex='Deneme iki soruyu cevaplar: **isteyen var mı**, ve satınca **geriye kalıyor mu**. İkisi de evet olmadan kira imzalanmaz.'),tag='Yap')

# ───────── 4
maliyet=D('maliyet','Paranın iki çeşidi',7,
 A('Satsan da satmasan da',
  T('**Sabit gider**: hiç satmasan da ödenir. Kira, sigorta primin, muhasebeci, internet. **Değişken gider**: her satışla artar. Un, kargo, paket, komisyon.',**KGT,a=krt('Sabit (ayda)','-Kira\n-Prim\n-Muhasebeci',125,140,w=190),b=krt('Değişken (satışta)','?Malzeme\n?Paket\n?Komisyon',355,140,w=200)),
  T('Fiyattan değişken gideri çıkar: kalana **katkı** denir. Her satış, sabit giderin duvarından bir tuğla söker. Duvar bitince kâr başlar.',yeni=1,**KGT,a=ob('iskdal',240,140,l='malzeme:55:#8a6a4a|paket:10:#4a7fb5|KDV:20:#c8573a|katkı:65:#2f7d43',t='150 liralık bir satış'))),
 B('kartlar','Unutulan giderler',
  ZZ('Senin emeğin','“Kendim yapıyorum, bedava.” Değil. Aynı işi başkasına yaptırsan ne ödersin? Fiyatta **yeri** olmalı; yoksa büyüyünce eleman tutamazsın.',i='saat',**DUK,a=ks(240,t='günde 10 saat')),
  ZZ('Fire','Bozulan, kırılan, iade gelen, çalınan. Yiyecekte yüzde **5–15** olağan. Yüz al, doksan sat diye hesapla.',i='kayıp',**KGT,a=krt('100 poğaça','+91 satıldı\n-9 kaldı')),
  ZZ('Kart ve komisyon','Ödeme kuruluşu, pazaryeri, yemek uygulaması: her satıştan pay. Oranı **KDV’siyle** birlikte sor.',i='her satışta',**KGT,a=krt('Sor','?Oran\n?Üstüne KDV var mı?\n?Para ne zaman yatar?')),
  ZZ('Bozulan makine','Fırın üç yılda eskir. Her ay fiyatının **otuz altıda birini** kenara koy.',i='yenileme',**DUK,a=yazi(240,185,'🔧',100))),
 fms('Sabit mi, değişken mi?','Bu ay hiç satış yapmasan öder misin?',[('s','Sabit'),('d','Değişken')],
  ('🏠','Dükkân kirası','s','Kapı kapalıyken de işler.','Müşteri gelmese?'),
  ('📦','Kargo kutusu','d','Satış yoksa kutu yok.','Neyle birlikte artar?'),
  ('🧾','Muhasebecinin aylığı','s','Fatura kesmesen de defter tutulur.','Aylık mı, adet mi?'),
  ('🛵','Yemek uygulamasının komisyonu','d','Siparişten **yüzde** alınır.','Sipariş gelmezse?')),
 tani('Katkıyı bul',
  q3('Kek 200 liraya satılıyor. Malzeme 70, paket 12, KDV 18, komisyon 30. **Katkı** kaç?',dict(**KGT,a=yazi(240,150,'200 − 70 − 12 − 18 − 30',26)),['70 lira','130 lira, çünkü malzemesi yetmiş','200 lira'],'130 lira **gider**, 70 lira katkı. Kiranı bu 70’ler öder.',['','Öbür üç kesinti unutuldu.','Hepsi sana kalmıyor.']),
  q3('Rakip aynı keki 150’ye satıyor. Sen de inersen katkın?',dict(**KGT,a=yazi(240,150,'KDV ve komisyon da azalır',22)),['30 lira dolayı','Yine yetmiş lira kalır, yalnızca satış artar','Sıfır'],'KDV ve komisyon biraz düşer (yaklaşık 14 ve 23), malzeme aynı kalır. Yüzde 25 indirim, kazancının **yarıdan fazlasını** götürdü.',['','Fiyat düştü, malzeme düşmedi.','Bir şey kalıyor ama az.'])),tag='Yap')

# ───────── 5
fiyat=D('fiyat','Fiyat koymak',9,
 A('Maliyetin üstüne biraz koymak',
  T('En sık hata: “120’ye mal ettim, 200’e satarım, **80 kazanırım**.” KDV ve komisyon maliyetten değil **satış fiyatından** kesilir. Hesap sondan başa kurulur.',**KGT,a=ob('iskdal',240,140,l='ürün:120:#8a6a4a|kargo:70:#4a7fb5|komisyon:36:#7a5a9a|KDV:18:#c8573a',t='200 liralık satışta kesintiler: 244 lira')),
  T('**KDV** (katma değer vergisi): müşteriden devlet adına aldığın pay. Fiyatın içindedir ve senin değildir. Giyimde yüzde 10, çoğu üründe yüzde 20. Mal alırken ödediğin KDV’yi bundan düşersin.',yeni=1,**KGT,a=krt('Fiş','?Fiyat 220\n-İçinde KDV 20\n+Senin tutarın 200'))),
 dict(t='iskfiyat',h='Fiyatı sondan kur',tur=[
  dict(mal=120,kargo=70,kom=18,kdv=10,reklam=0,en=60,cok=90,b='Tişört; maliyetler KDV’siz. Pazaryeri **%18** komisyon alıyor, KDV %10, kargo senden. Her satıştan 60–90 lira kalsın.',ex='350–380 lira. İlk akla gelen 200’de her satış **zarardı**. Kaynak: komisyon ve KDV fiyatla birlikte büyüyor.'),
  dict(mal=140,kargo=80,kom=21,kdv=20,reklam=60,en=80,cok=120,b='El yapımı lamba. Komisyon %21, KDV %20 ve bir satış için ortalama **60 lira reklam** gidiyor. 80–120 lira kalsın.',ex='580–640 lira: maliyetin dört katından fazla. Müşteri bunu ödemezse sorun fiyat değil **satış yeri** olabilir; kendi siten, daha hafif kargo, ikili paket.')]),
 B('kartlar','Fiyat ne söyler?',
  ZZ('En ucuz olma','En ucuz, ancak en **büyüğün** oynayabileceği oyundur. Küçük olan hızlı, özel ve tanıdık olur.',i='tuzak',**SOK,a=duk('ZİNCİR',140,s=.9),b=duk('SEN',360,s=.7,c='#2f6b8a')),
  ZZ('Üç seçenek','Küçük, orta, büyük. Çoğu kişi **ortayı** seçer; büyük, ortayı makul gösterir.',i='seçim',**KGT,a=cb(110,60,'küçük','90 TL',c='#8a9aba'),b=cb(240,95,'orta','140 TL',c='#2f7d43'),c=cb(370,135,'büyük','230 TL',c='#8a9aba')),
  ZZ('Zam yapmak','Haber ver, nedenini söyle, eski siparişi eski fiyattan bitir. Enflasyonda fiyatı **üç ayda bir** gözden geçir; altı ay beklersen zararına satarsın.',i='zor konuşma',**DUK,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a',t='müşteri')),
  ZZ('İndirim','Yüzde 20 indirim, katkın yüzde 40 ise kazancını **yarıya** indirir; aynı parayı kazanmak için iki kat satman gerekir.',i='hesapla',**KGT,a=cb(150,80,'önce','40 katkı',c='#2f7d43'),b=cb(330,40,'%20 indirim','20 katkı',c='#c8573a'))),
 tani('Fiyat baskısı',
  q3('Bir müşteri “**internette** 250’ye var” diyor. Seninki 340, kalan 65.',dict(**DUK,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a',t='müşteri')),['Farkı anlatır, küçük boy öneririm','Hemen 250 yapar, müşteriyi elde tutarım','Tartışırım'],'250’de her satış **zarar**. Aynı gün teslim, tamir, ölçü alma: farkın adı neyse onu söyle.',['','Zararına satılan müşteri yine gelir, yine zararla.','Müşteri düşman değil.']),
  q3('Çok satıyorsun, yetişemiyorsun, kasada para **yok**. İlk şüphen?',dict(**DUK,a=ks(240,yuz='uzgun',t='sen')),['Fiyatım düşük','Daha çok satmam gerekiyor','Müşteri nankör'],'Yetişememek, fiyatın **ucuz** kaldığının işaretidir. Yüzde on beş zam: birkaç müşteri gider, iş hafifler, para kalır.',['','Az kalanı çoğaltmak yorgunluğu çoğaltır.','Onlar fiyatı seven kişiler.'])),tag='Yap')

# ───────── 6
yer=D('yer','Dükkân yeri: saymadan tutma',9,
 A('Kalabalık mı, müşteri mi?',
  T('Önünden günde dört bin kişi geçen dükkân **boş** kalabilir: hepsi otobüse koşuyordur. Üç şey birden: kaç kişi geçiyor, kaçı senin müşterin, kaçı **durabiliyor**?',**SOK,a=duk('DÜKKÂN',330),b=ks(80,s=.8),c=ks(150,s=.8,c='#7a5a3a'),d=ks(220,s=.8,c='#5a7a4a')),
  T('Yöntem basit: kapının karşısında dur, **say**. Hafta içi, hafta sonu, sabah, akşam: en az dört ayrı saat. Sonra yandaki esnafa sor: “En kötü ayınız hangisi?”',yeni=1,**SOK,a=ks(120,t='sen, sayıyorsun'),b=duk('DÜKKÂN',340))),
 dict(t='iskyer',h='Hangisini tutarsın?',b='**Okul önlüğü ve kırtasiye** satacaksın. Üç dükkân, altı saatin var. Bir dükkânın önünde durdukça daha çok şey öğrenirsin.',yer=[['Meydan',95,420,12,6],['Okul yolu',55,190,45,7],['Ara sokak',22,40,40,8]],sepet=180,marj=62,sabit=45,saat=10,dogru=1,ex='Meydandan iki kat insan geçiyor ama çoğu **başka** şey için orada; kirası kazancını yiyor. Ara sokak ucuz ama müşterisi az. Doğru yer, senin müşterinin **zaten** geçtiği yer.'),
 B('kartlar','İmzadan önce',
  ZZ('Ruhsat çıkar mı?','Her dükkânda her iş yapılamaz. Belediyeye **önce** sor: bu adreste bu işe ruhsat verir misiniz? Baca, yangın çıkışı, tuvalet, apartman izni.',i='ilk telefon',**KGT,a=krt('Belediye','?Bu adres\n?Bu iş\n+Ruhsat verilir mi?')),
  ZZ('Devir parası','“Müşterisi hazır” diye istenen para. Kira sözleşmesinin **senin adına** yapılacağını ve eşyanın listesini yazılı gör. Önceki işletmenin borçlarını sor.',i='hava parası',**KGT,a=krt('Devir','?Eşya listesi\n?Yeni kira sözleşmesi\n-Eski borçlar')),
  ZZ('Gerçek kira','Ev sahibi şahıssa kiradan **stopaj** (onun vergisini sen kesip yatırırsın) çıkar. Aidat, depozito, tadilat. “Elime net şu kadar” ne demek, sor.',i='net mi, brüt mü?',**KGT,a=krt('Kira','?Net 40.000\n-Stopaj\n-Aidat')),
  ZZ('Tadilat','Bütçenin en az **beşte birini** kenarda tut: duvarın içinden mutlaka bir şey çıkar. Kira işlemeye bugünden başlar; ücretsiz tadilat ayı iste.',i='gizli gider',**DUK,a=yazi(240,185,'🧱',100))),
 tani('Kira günü',
  q3('Harika bir dükkân; ev sahibi “**bugün** kapora, ruhsata sonra bakarsın” diyor. Yemek satacaksın.',dict(**SOK,a=ks(110,t='sen'),b=duk('KİRALIK',330)),['Önce belediyeye sorarım','Kaporayı verir, ruhsatı sonra hallederim','Pazarlık ederim'],'Baca yoksa ruhsat da yok; dükkân güzel bir **depo** olur. Bu soru bir telefon.',['','Ruhsatsız açılan yer kapatılır.','Yanlış yerin ucuzu da yanlış.']),
  q3('Pazartesi 11’de saydın: saatte **30** kişi. Vazgeçer misin?',dict(**SOK,a=ks(120,t='sen'),b=duk('?',340)),['Başka gün ve saatlerde de sayarım','Vazgeçerim, bir saat bile yeterli bilgidir','Tutarım'],'Okul yolu 11’de boş, 15.30’da doludur. Tek ölçüm, bir **an**dır.',['','Bir saat haftayı anlatmaz.','Tek ölçümle tutmak da kumar.'])),tag='Yap')

# ───────── 7
basabas=D('basabas','Günde kaç satış?',7,
 A('Tek bölme',
  T('Sabit gideri katkıya böl. Sabit gider ayda **90 bin**, bir satıştan kalan **60 lira** ise: 90.000 ÷ 60 = ayda 1.500, günde **58** satış. Buna **başa baş** denir.',**KGT,a=yazi(240,120,'90.000 ÷ 60 = 1.500 satış',26),b=yazi(240,175,'÷ 26 gün = günde 58',26)),
  T('Şimdi gözünü kapat ve dükkânı düşün: günde 58 kişi **sığar mı**, yetişir misin, o kadar kişi geçiyor mu? Hayal, bu bölmede ya güçlenir ya biter.',yeni=1,**DUK,a=ks(100,t='sen'),b=ks(200,s=.8,c='#7a5a3a'),c=ks(260,s=.8,c='#5a7a4a'),d=ks(320,s=.8,c='#7a5a8a'),e=ks(380,s=.8,c='#b5643a')),
  T('Kendi aylığını da sabit gidere **ekle**. Yoksa bulduğun sayı işin değil, senin bedava çalışmanın başa başıdır.',yeni=1,**KGT,a=cb(150,85,'aylıksız','günde 58',c='#8a9aba'),b=cb(330,130,'50 bin aylıkla','günde 90',c='#c8573a'))),
 tani('Kolu çevir',
  q3('Sabit gider 90 bin, katkı 60 lira. Hangisi başa başı **en çok** düşürür?',dict(**KGT,a=yazi(240,150,'sabit ÷ katkı',30)),['Katkıyı 60’tan 80’e çıkarmak','Sabit gideri 90’dan 85 bine indirmek','Haftada bir saat fazla açık kalmak'],'90.000 ÷ 80 = **1.125**. Öteki 1.417. Küçük bir fiyat ayarı ya da ucuz paket, çoğu tasarruftan güçlüdür.',['','Yararı var ama küçük.','Saat, bölmenin içinde yok.']),
  q3('Hesap günde **90** satış istiyor, denemede en iyi gün 40’tı.',dict(**KGT,a=cb(150,60,'en iyi gün','40',c='#2f7d43'),b=cb(330,135,'gereken','90',c='#c8573a')),['Bu hâliyle açmam','Açılınca nasıl olsa satış artar, başlarım','Daha büyük dükkân tutarım'],'Katkıyı artır, sabiti küçült ya da **şekli** değiştir. Kâğıtta tutmayan, sokakta hiç tutmaz.',['','“Nasıl olsa” bir plan değil.','Sabit gider büyür, sayı da.'])),tag='Yap')

# ───────── 8
nakit=D('nakit','Kârlı iken batmak',10,
 A('Kâr kâğıtta, para kasada',
  T('Yüz tişörtü 35 bine sattın, 15 bine mal etmiştin: **20 bin kâr**. Ama alıcı iki ay sonra ödeyecek. Bu ayın kirası bugün. Kâr var, para yok.',**KGT,a=krt('Bugün','+Kâr: 20.000\n-Kasa: 0\n-Kira: bugün')),
  T('Para bir yolculuk yapar: önce **mala** girer, sonra rafta bekler, sonra **alacak** olur, en son kasaya döner. Yol uzadıkça daha çok para yolda kalır; büyüyen iş daha çok susar.',yeni=1,**KGT,a=kt(70,130,'kasa',90,54,'#dcebd6'),b=kt(185,130,'mal',90,54,'#ecd9bf'),c=kt(300,130,'alacak',100,54,'#f6d9d0'),d=kt(415,130,'kasa',90,54,'#dcebd6'))),
 dict(t='isknakit',h='Altı ay ayakta kal',b='Tişört baskı atölyen var. Adedi 150 liraya mal olup 350’ye satılıyor; sabit gider ayda 30 bin. Dükkânlara **vadeli** satarsan para iki ay sonra gelir.',hedef=114,ex='İlk aylar **peşin**, kasa güçlenince **vadeli**. Hep vadeli satan daha ikinci ya da üçüncü ayda, kârlıyken durdu; hep peşin satan yaşadı ama kârının bir bölümünü indirime verdi.'),
 B('kartlar','Kasayı koruyan alışkanlıklar',
  ZZ('Kapora','Özel siparişte **yarısını** baştan al. Vermek istemeyen, ödemekte de zorlanır.',i='önce',**KGT,a=krt('Sipariş','+%50 peşin\n?%50 teslimde')),
  ZZ('Vade tersine','Tedarikçiye otuz günde öde, müşteriden **bugün** al. Bu fark, bedava kredidir.',i='iki uç',**KGT,a=krt('Fark','+Müşteri: bugün\n?Tedarikçi: 30 gün')),
  ZZ('Ayrı hesap','İşin banka hesabı ayrı. Kendine her ay **belli** bir maaş yatır; kasadan “bakkala gidiyorum” parası alma.',i='iki cüzdan',**KGT,a=krt('İş hesabı','-Bakkal\n+Aylık: ayın 1’i')),
  ZZ('Vergiyi kenara','Müşteriden aldığın KDV senin değil. Geldiği gün **ayrı** hesaba at; beyan günü şaşırma.',i='her satışta',**KGT,a=krt('Ayrı hesap','+KDV\n+Prim')),
  ZZ('On üç hafta','Önündeki üç ayın her haftasına **girecek** ve **çıkacak** parayı yaz. Eksiye düşen haftayı bugün görürsen çözersin.',i='tablo',**KGT,a=cb(80,70,'1','',c='#2f7d43'),b=cb(170,45,'2','',c='#2f7d43'),c=cb(260,14,'3','dikkat',c='#c8573a'),d=cb(350,60,'4','',c='#2f7d43'))),
 tani('Büyük sipariş',
  q3('Büyük bir zincir **on kat** sipariş verdi, 90 gün vadeli. Kasanda bir aylık gider var.',dict(**DUK,a=ks(150,t='sen'),b=ks(330,c='#4a4a5a',t='zincir mağaza')),['Önce kapora ve kısa vade isterim','Kabul ederim, kaçırılmayacak fırsat','Kredi kartıyla malı alırım'],'Bu sipariş seni **batırabilir**: malı bugün alacaksın, para üç ay sonra. Parti parti teslim, peşin pay ya da küçük başlangıç iste.',['','Fırsat, onu taşıyacak kasa varsa fırsattır.','En pahalı borçla en geç ödeyene mal.']),
  q3('Depoda 200 bin liralık mal var, kira ödenemiyor.',dict(**DUK,a=yazi(240,190,'📦',110)),['Yavaş malı indirimle nakde çeviririm','Mal değerleniyor, biraz daha beklerim','Yeni mal alırım'],'Rafta duran mal **donmuş** paradır. Yüzde otuz eksiğine satılan, kapanmaktan ucuzdur; sonra o maldan az al.',['','Moda geçer, tarih dolar.','Donan parayı büyütür.'])),tag='Yap')

# ───────── 9
kurmak=D('kurmak','Kâğıt işi: hangi şekil?',9,
 A('Kapı kolundan başla',
  T('Düzenli satış yapıyorsan vergiye kayıt gerekir. Kurallar ve sınırlar **her yıl** değişir; burada yolu öğreneceksin, rakamı değil. Son sözü Gelir İdaresi ve bir **mali müşavir** söyler.',**DUK,a=ks(150,t='sen'),b=ks(330,c='#4a5a7a',t='mali müşavir'))),
 B('kartlar','Üç kapı',
  ZZ('Esnaf vergi muaflığı','Evde, kendi emeğiyle, belli ürünleri yapıp satan için: vergi dairesinden **belge**, bankada tek hesap. Yıllık satış sınırı ve yapılabilecek işler dar. Denemek için iyi.',i='en küçük',**KGT,a=krt('Muaflık','+Belge ve tek hesap\n?Satış sınırı var\n-Her iş giremez')),
  ZZ('Şahıs işletmesi','Kurması bir iki gün, internetten. Kazanç vergisi **artan oranlı**: yüzde 15’ten başlar. İşin borcundan **bütün malvarlığınla** sorumlusun.',i='en yaygın',**KGT,a=krt('Şahıs','+Hızlı, ucuz\n+Kapatması kolay\n-Borç: evine kadar')),
  ZZ('Limited şirket','Ayrı bir **kişi** gibidir; sermayesi, ortaklık sözleşmesi, daha pahalı muhasebesi var. Ortağın riski sınırlıdır, ama vergi ve prim borcu ortağa da gelir.',i='ortak ve büyüme',**KGT,a=krt('Limited','+Ortaklığa uygun\n-Masraf fazla\n?Kapatması uzun'))),
 B('adim','Şahıs işletmesi açmak',
  T('Sıra çoğu iş için aynıdır.',**DUK,a=ks(240,t='sen')),
  ZZ('Müşavirle konuş','Faaliyet kodu, KDV oranı, teşvik var mı? İlk görüşmeyi **üç** kişiyle yap; aylık ücrete neyin dahil olduğunu yazdır.',**DUK,a=ks(150,t='sen'),b=ks(330,c='#4a5a7a',t='mali müşavir')),
  ZZ('Vergi kaydı','Dijital Vergi Dairesi’nden başvuru, iş yeri adresinin görülmesi (**yoklama**), vergi levhası.',**KGT,a=krt('Vergi levhası','+Ad, faaliyet\n+Vergi numarası')),
  ZZ('Bağ-Kur','Kendi adına çalışanın sigortası. Kazansan da kazanmasan da **her ay** ödenir; 2026’da en az 10–12 bin lira dolayı. Sabit gidere ilk yazılacak satır.',**KGT,a=krt('Her ay','-Bağ-Kur primi\n-Muhasebeci')),
  ZZ('Oda ve ruhsat','Esnaf odası ya da ticaret odası kaydı; dükkânın varsa belediyeden **iş yeri açma ruhsatı**.',**SOK,a=duk('RUHSAT',240)),
  ZZ('Fatura','Her satışa belge. Elektronik fatura kuralları genişliyor: müşavirine “**hangi tarihten** itibaren zorundayım?” diye sor.',**KGT,a=krt('e-Arşiv fatura','+Tarih, no\n+Tutar, KDV')),giris=1),
 tani('Hangi kapı?',
  q3('Evde takı yapıyorsun, ayda beş on tane satıyorsun, **denemek** istiyorsun.',dict(**DUK,a=ks(240,kad=1,c='#7a5a8a',t='sen')),['Önce muaflık şartlarına bakarım','Hemen limited şirket kurarım, ciddi görünür','Belgesiz sürdürürüm'],'Sınırın içindeysen en hafif yol. Aşınca **şahıs** işletmesine geçilir; o gün, işin tuttuğu gündür.',['','Masrafı kazancından büyük.','Yakalanınca vergi ve ceza birlikte gelir.']),
  q3('İki ortak, büyük borçlanma, riskli bir iş. Neden limited **düşünülür**?',dict(**DUK,a=ks(170,t='ortak'),b=ks(310,c='#7a5a3a',t='ortak')),['Kişisel malı işten ayırmak için','Limited şirket hiç vergi ödemediği için','Muhasebesi olmadığı için'],'Yine de sınırsız bir kalkan değil: **banka kefaleti**, vergi ve prim borcu kişiye kadar gelir.',['','Öder; oranı ve usulü farklıdır.','Tersine, daha ayrıntılıdır.'])))

# ───────── 10
internet=D('internet','İnternetten satmak',9,
 B('kartlar','Üç vitrin',
  ZZ('Pazaryeri','Müşteri hazır, güven hazır. Karşılığında **komisyon**, sıkı kurallar ve yanı başında rakip. Müşteri senin değil, pazaryerinindir.',i='kalabalık',**KGT,a=krt('Pazaryeri','+Hazır trafik\n-Komisyon\n-Fiyat yarışı')),
  ZZ('Kendi siten','Komisyon az, müşteri senin. Ama kimse kendiliğinden gelmez: **reklamı** sen ödersin.',i='senin',**KGT,a=krt('Site','+Müşteri senin\n-Trafiği sen getirirsin')),
  ZZ('Sosyal medya','Yüz yüze gibi, samimi, bedava başlar. Sipariş, ödeme ve kargo elle yürüyünce **karışır**. Fatura zorunluluğu burada da aynı.',i='sohbet',**KGT,a=krt('Mesajla satış','+Kolay başlangıç\n-Takip zor\n?Belge yine şart'))),
 B('adim','Kural kitabı',
  T('İnternetten satış, kanunda **mesafeli satış**tır; dükkândan sıkıdır.',**KGT,a=krt('Mesafeli satış','?Alıcı ürünü görmeden alır')),
  ZZ('14 gün cayma','Alıcı sebep göstermeden **on dört gün** içinde vazgeçebilir. Kişiye özel yapılan, çabuk bozulan, açılmış hijyen ürünü gibi istisnalar var. Bunu sayfanda açıkça yaz.',**KGT,a=yazi(240,165,'14 gün',46)),
  ZZ('Baştan söyle','Toplam fiyat, kargo, teslim süresi, iade adresi, senin açık adın: **ödemeden önce**.',**KGT,a=krt('Ürün sayfası','+Toplam fiyat\n+Kargo dahil mi?\n+İade nasıl?')),
  ZZ('Kayıt','Kendi siten varsa Ticaret Bakanlığı’nın **ETBİS** kaydı. Müşteri verisi için kişisel veri (KVKK) metni.',**KGT,a=krt('Kayıtlar','+ETBİS\n+KVKK metni')),
  ZZ('Yorum satın alma','Sahte yorum yasak ve **anlaşılır**. On gerçek yorum, bin sahteden iyi çalışır.',**KGT,a=krt('Yorumlar','+“Kumaşı kalın, bir beden büyük alın”\n-“Süper süper süper”',w=340)),giris=1),
 A('İade, giderdir',
  T('Ayakkabıda her **dört beş** satıştan biri geri dönebilir. Gidiş kargosu, dönüş kargosu, yeniden paketleme. İadeyi fiyata kat; sonra azalt: ölçü tablosu, gerçek fotoğraf, video.',**KGT,a=krt('Bir iade','-Gidiş kargo 70\n-Dönüş kargo 70\n-Yeni paket 15')),
  T('Fotoğraf dükkânın **kapısıdır**. Pencere ışığı, düz zemin, elde ya da üstte tutulmuş bir kare, bir de kusurun yakından fotoğrafı. Dürüst fotoğraf iadeyi düşürür.',yeni=1,**DUK,a=yazi(240,185,'📷',100))),
 tani('Kargo günü',
  q3('Müşteri 9. gün “**sevmedim**, geri veriyorum” dedi. Ürün standart, kullanılmamış.',dict(**KGT,a=krt('Sipariş','?Teslim: 9 gün önce\n+Kullanılmamış')),['Geri alır, parasını iade ederim','Sevmemek geçerli bir neden değil, reddederim','Değişim zorunlu derim'],'On dört gün içinde **neden gerekmez**. Hızlı iade eden mağaza ikinci siparişi alır.',['','Uzaktan satışta gerekçe aranmaz.','Seçim müşterinin.']),
  q3('Aynı ürün pazaryerinde ve kendi sitende. Nasıl **paylaştırırsın**?',dict(**KGT,a=krt('İki vitrin','?Pazaryeri: tanınmak\n?Site: kalmak')),['Pazaryeri tanıtır, site ikinci siparişi alır','Yalnızca pazaryerinde satarım, çünkü bütün müşteriler zaten orada','Yalnızca site'],'Paketin içine teşekkür kartı: “**Doğrudan** alana küçük hediye.” Pazaryerinin kurallarını oku; bazıları bunu sınırlar.',['','Kural değişince işin durur.','İlk müşteriyi bulmak çok pahalı olur.'])))

# ───────── 11
ilk=D('ilk','İlk on müşteri',8,
 A('Reklam değil, el',
  T('İlk on müşteri reklamla gelmez; **tek tek** bulunur. Kim olduklarını biliyorsun: ikinci derste konuştukların. Onlara git, ürünü ellerine ver, kullanırken izle.',**SOK,a=ks(130,t='sen'),b=ks(330,kad=1,c='#b5643a',t='müşteri no 1')),
  T('Her birine üç soru: neyi **sevdin**, az kalsın neden **almıyordun**, kime söylersin? İkinci sorunun cevabı, yarının satış cümlesidir.',yeni=1,**KGT,a=krt('Üç soru','+Neyi sevdin?\n-Neden almıyordun az kalsın?\n?Kime söylersin?',w=300))),
 B('kartlar','Bedava başlayan yollar',
  ZZ('Haritadaki kaydın','İşletme profili: doğru adres, saat, on fotoğraf. “Yakınımdaki” diye arayan, **bugün** alacak kişidir.',i='bir saat',**KGT,a=krt('Harita kaydı','+Çalışma saati\n+Fotoğraf\n+Yorumlara cevap')),
  ZZ('Komşu işler','Düğün fotoğrafçısı ile çiçekçi aynı müşteriye bakar. Karşılıklı **kart** bırakın.',i='ortak müşteri',**SOK,a=duk('ÇİÇEK',140,s=.8,c='#5a7a4a'),b=duk('FOTO',350,s=.8)),
  ZZ('Bir yerde tanınmak','Üç mahallede bilinmemektense **birinde** ünlü ol. Okul, spor salonu, apartman grubu.',i='küçük göl',**SOK,a=ks(100,s=.8),b=ks(170,s=.8,c='#7a5a3a'),c=ks(240,t='sen'),d=ks(310,s=.8,c='#5a7a4a'),e=ks(380,s=.8,c='#7a5a8a')),
  ZZ('Yapılışını göster','Hamuru yoğururken, etiketi dikerken. İnsanlar bitmiş ürünü beğenir, **yapanı** hatırlar.',i='video',**DUK,a=ks(170,t='sen'),b=yazi(330,185,'📹',80))),
 tani('Kapı açıldı, kimse yok',
  q3('İlk hafta dükkâna **on iki** kişi girdi. Elinde 30 bin lira var.',dict(**SOK,a=duk('YENİ',330),b=ks(120,yuz='uzgun',t='sen')),['Yüz kişiyle tek tek tanışırım','Hepsini hemen bir reklam kampanyasına harcarım','Beklerim'],'Neyin sattığını bilmeden reklam, **yanlış cümleyi** çok kişiye söylemektir. Önce hangi sözün işlediğini yüz yüze öğren.',['','Cümle hazır değilken bağırmak.','Kira beklemiyor.']),
  q3('Müşterin memnun. Ondan **ne zaman** yorum istersin?',dict(**DUK,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a',yuz='mutlu',t='müşteri')),['“Çok güzel olmuş” dediği anda','Üç ay sonra gönderilen toplu bir mesajla','Hiç istemem, ayıp olur'],'O cümleyi zaten söyledi; “**bunu** haritaya yazar mısınız?” demek on saniye.',['','Duygu üç ayda soğur.','İstemezsen çoğu aklına getirmez.'])))

# ───────── 12
reklam=D('reklam','Reklam: delikli kova',9,
 A('Bir müşteri kaça geliyor?',
  T('2.000 liralık reklam, 2 satış: **müşteri başına 1.000 lira**. Bir satıştan 260 kalıyorsa her müşteri 740 lira zarar ettirir. Beğeni, izlenme, takipçi bu hesapta yok.',**KGT,a=krt('Reklam','-Harcama 2.000\n?Satış 2\n-Müşteri başı 1.000')),
  T('Yolda insanlar basamak basamak **dökülür**: gören, tıklayan, sepete atan, alan. Buna huni denir. Reklamı artırmadan önce en çok döküleni bul.',yeni=1,**KGT,a=cb(90,150,'gören','10.000',c='#5f7fae'),b=cb(200,90,'tıklayan','180',c='#4a9a9a'),c=cb(310,45,'sepet','9',c='#c8963a'),d=cb(420,18,'alan','2',c='#2f7d43')),
  T('Dökülmenin **nedeni** basamağa göre değişir. Tıklamıyor: görsel ya da söz yanlış. Sepete atmıyor: ürün sayfası soru işareti dolu. Ödemiyor: son anda çıkan **kargo**, güvensizlik.',yeni=1,**KGT,a=krt('Nerede, neden?','?Tıklama: görsel, söz\n?Sepet: ürün bilgisi\n?Ödeme: kargo, güven',w=280))),
 dict(t='iskhuni',h='İki işle düzelt',b='Bir satıştan **260 lira** kalıyor ama bir müşteri 1.010 liraya geliyor. Yalnız **iki** işe vaktin var. Müşteri maliyetini 260’ın altına indir.',kar=260,ex='Sepette ve ürün sayfasında kaçanları tutmak, aynı reklam parasıyla satışı **dörde** katladı. Daha çok reklam ise maliyeti hiç düşürmedi. Oranlar örnektir; kendi huninde sayılar başka, sıra aynıdır.'),
 tani('Reklamcı arıyor',
  q3('“Ayda **100 bin görüntülenme** garanti, 15 bin lira.”',dict(**DUK,a=ks(150,t='sen'),b=ks(330,c='#5a4a7a',t='reklamcı')),['Bir satış kaça gelecek, onu sorarım','Yüz bin kişi görürse mutlaka satış patlar','Hemen imzalarım'],'Görüntülenme **kasaya** girmez. Küçük bir deneme bütçesi ve satış sayısı üzerinden konuş.',['','Yanlış yüz bin kişi, sıfır satış.','Ölçüsüz ödeme.']),
  q3('Bir müşteri 300 liraya geliyor, ilk satıştan 200 kalıyor. Müşterilerin yarısı **üç kez** daha alıyor.',dict(**KGT,a=yazi(240,120,'200 + (yarısı × 3 × 200)',24),b=yazi(240,175,'= ortalama 500',26)),['Kârlı, ama kasaya dikkat','Zararlı, reklam hemen kesilmeli','Hesaplanamaz'],'Müşterinin **ömrü boyunca** bıraktığı 500. Ama 300’ü bugün, 500’ü aylara yayılmış ödeniyor: nakit dersini unutma.',['','İkinci siparişler unutuldu.','İki sayı yetti.'])),tag='Yap')

# ───────── 13
hizmet=D('hizmet','Kızgın müşteri, hediye',8,
 soh('Kargo kırık geldi','Mert Bey','Doğum günü için sipariş ettiği vazo kırık çıktı. Hediye yarın.',
  (['Vazo PARAMPARÇA geldi! Yarın vereceğim bunu, rezalet!'],['Haklısınız, böyle gelmemeliydi. Yarına yetiştirmeyi deneyeyim; hangi semttesiniz?','…Kadıköy.',1,'Önce **duyuldu**, sonra çözüm sorusu geldi. Suç ararken zaman kaybetmedin.'],['Kargo firmasının hatası, bizlik bir şey yok.','Ben size para verdim, kargoya değil!',0,'Doğru olabilir ama müşterinin sözleşmesi **seninle**.']),
  (['Yarın yetişmezse işime yaramaz.'],['Yenisini bu akşam moto kuryeyle yolluyorum. Kırığı atabilirsiniz.','Gerçekten mi? Tamam… sağ olun.',1,'Kurye 250 lira. Kötü bir yorumun bedeli **bundan fazla**.'],['Kırığı yollayın, inceleyelim, on gün sürer.','İptal ediyorum.',0,'Kural doğru, **an** yanlış.']),
  (['Bu arada kâğıdı da çok güzelmiş.'],['Paketlemeyi değiştiriyorum, köşeye dolgu koyacağım. Söylemeniz iyi oldu.','Kolay gelsin, eşime de sizi söyledim.',1,'Bir şikâyet, bütün sonraki kargoları **düzeltti**.'],['Beş yıldız verirseniz sevinirim.','Hımm, bakarız.',0,'Daha vazo gitmeden erken. Önce sözünü **tut**.'])),
 B('kartlar','Kural koy, uygula',
  ZZ('Kayıt tut','Her şikâyet bir satır: ne, neden, kaça mal oldu. Aynı satır **üç kez** gelirse sorun müşteri değildir.',i='defter',**KGT,a=krt('Aralık','-Kırık: 3\n?Geç: 1\n?Beden: 2')),
  ZZ('Yetki ver','Çalışanın 300 liraya kadar olan sorunu **sormadan** çözebilsin. Beklemek, şikâyeti büyütür.',i='hız',**DUK,a=ks(150,t='sen'),b=ks(330,c='#5a7a4a',t='çalışan')),
  ZZ('Hayır demek','Kötü davranan, sürekli zararına isteyen müşteri de var. Kibarca **bitir**: “Size uygun olmadığımızı düşünüyorum.”',i='sınır',**DUK,a=ks(240,t='sen')),
  ZZ('Geri gelen','Eski müşteriye satmak, yenisini bulmaktan çok daha **ucuzdur**. Doğum günü, dolum zamanı, yeni ürün: önce ona yaz (izniyle).',i='altın',**DUK,a=ks(150,t='sen'),b=ks(330,c='#7a5a3a',yuz='mutlu',t='yine o'))),
 tani('Yorumlara cevap',
  q3('Haritada tek yıldız: “Beklettiler, bir daha **gelmem**.” O gün gerçekten kalabalıktı.',dict(**KGT,a=krt('Yorum','-★ “Beklettiler”')),['Özür dilerim, ne değiştirdiğimi yazarım','Kalabalık olduğunu, beklemesi gerektiğini anlatırım','Yorumu sildirmeye uğraşırım'],'Cevabı o kişi için değil, okuyacak **yüz kişi** için yazarsın.',['','Haklı çıkar, müşteri kaybedersin.','Cevap kalır, uğraş kalmaz.']),
  q3('Ayda üç kargo **kırık** gidiyor. En ucuz çözüm?',dict(**KGT,a=krt('Defter','-Kırık: ekim 3\n-Kırık: kasım 3')),['Paketi değiştirmek','Her seferinde yenisini ücretsiz yollamak','Kargoya kızmak'],'Kökü bir kutu dolgu: adet başı **8 lira**. Yenisini yollamak iyi hizmet, ama hastalığı iyileştirmez.',['','Aynı parayı her ay ödersin.','Rahatlatır, düzeltmez.'])))

# ───────── 14
insan=D('insan','Ortak ve çalışan',8,
 A('Ortak, evlilik gibidir',
  T('Ortak arkadaş olduğu için değil, **sende olmayanı** getirdiği için alınır: beceri, para, çevre. Birbirinin aynı iki kişi, bir kişilik iş yapar.',**DUK,a=ks(150,t='üreten'),b=ks(330,c='#7a5a3a',t='satan')),
  T('Güzel günde, **yazılı** konuşun: kim ne kadar koyuyor, kim çalışıyor, maaş var mı, biri ayrılırsa payı nasıl alınır? Bu kâğıt güvensizlik değil, dostluğun sigortasıdır.',yeni=1,**KGT,a=krt('Ortaklık kâğıdı','?Kim ne koydu?\n?Kim çalışıyor?\n?Kararı kim verir?\n-Ayrılınca ne olur?',w=280))),
 kk('Yarı yarıya ortaksın','Altıncı ay',
  dict(z='Haziran',b='Ortağın işe **haftada iki gün** geliyor, sen her gün. Kâr yarı yarıya. İçinde bir şey birikiyor.',a=dict(**DUK,a=ks(150,t='sen',yuz='uzgun'),b=ks(330,c='#7a5a3a',t='ortağın')),
   o=[['Bu hafta oturup konuşuruz','Çalışana **maaş**, sonra kâr yarıya: ikiniz de rahatladı.'],['Şimdilik susarım','Kasımda müşterinin önünde kavga ettiniz. Konu para **değildi** artık.']]),
  dict(z='Aralık',b='Ortağın **ayrılmak** istiyor. Yazılı kural yok. “Payım yarım milyon eder” diyor; kasada 90 bin var.',a=dict(),
   o=[['Bağımsız birine değer biçtiririz, taksitle öderim','Üç ayda anlaştınız. İş **yaşadı**.','son','Zor ama sürdü'],['Bütün parayı şimdi veririm','Ocakta mal alacak para kalmadı. İki dost, bir **kapalı** dükkân.','son','Boşalan kasa']]),
  ex='Ortaklıkların çoğu kötü niyetten değil, **konuşulmamış** beklentiden biter.'),
 B('adim','İlk çalışan',
  T('Önce şunu sor: hangi işi **bırakırsam** daha çok kazandırırım? Onun için birini al.',**DUK,a=ks(240,t='sen')),
  ZZ('Gerçek maliyet','Net maaş değil, **toplam**: sigorta ve vergiyle birlikte netin epey üstüne çıkar; yemek, yol, izin, kıdem birikir. Müşavirinden rakam al.',**KGT,a=cb(150,95,'eline geçen','',c='#2f7d43'),b=cb(330,145,'sana maliyeti','',c='#c8573a')),
  ZZ('Bir gün önce','Sigorta girişi, işe başlamadan **en geç bir gün önce** bildirilir. “Bir hafta denesin” diye sigortasız çalıştırmak yok; kaza ilk gün de olur.',**KGT,a=krt('Bildirim','+Başlamadan 1 gün önce\n-“Deneme süresi” bahanesi',w=280)),
  ZZ('Yazılı iş','Kısa sözleşme, görev, saat, ücret günü. Yanlış yapınca **ne** yanlış, nasıl doğru: göster.',**KGT,a=krt('İş tanımı','+Görev\n+Saat\n+Ücret günü')),
  ZZ('Yarı zaman','Tam bir kişi yükse **yoğun saatlere** birini al ya da işi dışarıya yaptır: paketleme, muhasebe, fotoğraf.',**DUK,a=ks(150,t='sen'),b=ks(330,c='#5a7a4a',t='cumartesi')),giris=1),
 tani('Kimi almalı?',
  q3('Yetişemiyorsun. Günün yarısı **paketleme**, satışa vaktin yok.',dict(**DUK,a=ks(150,t='sen',yuz='uzgun'),b=yazi(340,190,'📦',100)),['Paketleme için yarı zamanlı biri','Benim yerime satış yapacak pahalı bir müdür','Kimse, gece çalışırım'],'En **kolay** öğretileni ver, en değerliyi sen yap. Satışı bu aşamada kimse senin kadar iyi yapmaz.',['','En zor işi, işi en az bilene.','Bir ay olur, bir yıl olmaz.']),
  q3('En yakın arkadaşın “**ortak olalım**, ben de severim bu işi” diyor. Senin yaptığının aynısını yapıyor, parası yok.',dict(**DUK,a=ks(170,t='sen'),b=ks(310,c='#7a5a3a',t='arkadaşın')),['Önce belli bir işte birlikte denerim','Arkadaşımı kıramam, yarısını veririm','Hiç konuşmam'],'Üç aylık bir **proje** birlikte: hisse yok, süre belli. Sonra konuşmak kolaydır.',['','Verilen pay geri alınmaz.','Susmak da bir cevaptır, kötüsü.'])))

# ───────── 15
karar=D('karar','Büyütmek mi, bırakmak mı?',8,
 A('Üç aylık bakış',
  T('Her üç ayda bir, bir sayfa: satış, katkı, sabit gider, kasa, **senin aylığın**. Duygu değil eğilim: üç çeyrek üst üste nereye gidiyor?',**KGT,a=krt('Aylık sonuç, çeyrek çeyrek','-1. çeyrek: 20 bin zarar\n-2. çeyrek: 8 bin zarar\n+3. çeyrek: 6 bin kâr\n+4. çeyrek: 25 bin kâr',w=290)),
  T('Başlamadan önce bir **dur çizgisi** yazmıştın ya da şimdi yaz: “Şu tarihe kadar şu satış olmazsa bırakırım; cebimden en çok şu kadar koyarım.” Çizgi, yorgun olmayan senin yorgun sana mektubudur.',yeni=1,**KGT,a=krt('Dur çizgisi','?Tarih: 30 Eylül\n?Satış: günde 40\n-En çok: 300 bin',w=260))),
 B('soru','Zor sorular',
  ZZ('Verdiğim parayı kurtarmak için sürdürmeli miyim?','Harcanan para **geri gelmez**, devam etsen de etmesen de. Tek soru: bugün, bu bilgiyle, bu işe **yeniden** para koyar mıydın?',**DUK,a=ks(240,t='sen',yuz='duz')),
  ZZ('Ne zaman büyürüm?','İş sen **yokken** bir hafta yürüyorsa, katkı sağlamsa, kasada üç aylık gider varsa. İkinci dükkân, birincinin dertlerini ikiye katlar.',**SOK,a=duk('1',140,s=.8),b=duk('2',350,s=.8,c='#2f6b8a')),
  ZZ('Nasıl düzgün kapatılır?','Erken. Çalışana, tedarikçiye, ev sahibine **önce** söyle; malı sat, borcu sırala, kaydı kapat. Kapatılmayan vergi kaydı ve prim her ay yazmaya devam eder.',**KGT,a=krt('Kapanış','+Çalışan alacağı\n+Vergi, prim kaydı\n+Kira bildirimi')),
  ZZ('Başarısız mı oldum?','Müşterin, bilgin, tanıdıkların kaldı. İkinci işini kuranlar, ilkinin **hatasını** ucuza bilir. Borcu taşınabilir tutmak bu yüzden önemli.',**SOK,a=ks(240,t='sen'))),
 tani('Eylül sonu',
  q3('Çizgin “günde 40”tı. Eylülde ortalama **22**, üç aydır aynı. Komşun “bir kış daha dene” diyor.',dict(**KGT,a=cb(110,60,'temmuz','21',c='#c8573a'),b=cb(240,63,'ağustos','23',c='#c8573a'),c=cb(370,62,'eylül','22',c='#c8573a')),['Çizgiye uyar, kapatmayı planlarım','Bir kış daha, bu kez kredi çekerek denerim','Çizgiyi 20 yaparım'],'Eğilim **düz**. Değişen bir şey yoksa sonuç da değişmez. Şekli değiştirecek yeni bir kanıtın varsa, yeni bir çizgiyle küçük dene.',['','Borç, düz çizgiyi yukarı kıvırmaz.','Sonradan oynatılan çizgi, çizgi değildir.']),
  q3('İş iyi gidiyor, kasada bir aylık gider var. Yan dükkân **boşaldı**, herkes “büyü” diyor.',dict(**SOK,a=duk('SEN',140,s=.9),b=duk('BOŞ',350,s=.9,c='#8a8a8a')),['Önce kasayı üç aya çıkarırım','Fırsat bir kez gelir, hemen tutarım','İkisini de kapatırım'],'Büyüme önce **para yer**. Bir aylık kasayla iki kira, tek kötü ayda ikisini birden götürür.',['','Boş dükkân yine çıkar.','İyi giden işi bitirmek niye?'])))

# ───────── 16
plan=D('plan','Kendi hesabın',6,
 A('Bu ders bir alet',
  T('Sıradaki sayfaya kendi işinin **sekiz** sayısını yaz. Bilmiyorsan tahmin et, sonra düzelt. Sana üç şey söyler: bir satıştan kalan, günde kaç satış gerektiği, kenarda ne olması gerektiği.',**KGT,a=krt('Hesap','+Bir satıştan kalan\n?Günde kaç satış\n-Üç aylık yedek',w=260)),
  T('Yazdıkların yalnız **bu telefonda** kalır. Her yeni fikirde, her zamda aç, sayıyı değiştir. Çıkan sayıyı bir kâğıda yazıp ikinci dersteki kişilere bakarak sor: **mümkün mü?**',yeni=1,**DUK,a=ks(240,t='sen'))),
 dict(t='iskplan',h='Bir sayfalık plan',b='Sayıları yaz; sonuç altta kendiliğinden çıkar.',ex='Günlük satış sayısı gözüne büyük geldiyse iyi: **para harcamadan** öğrendin. Fiyatı, maliyeti ya da kirayı değiştirip yeniden bak.'),
 tani('Yola çıkarken',
  q3('Yarın sabah **ilk** ne yaparsın?',dict(**SOK,a=ks(240,t='sen')),['Üç müşteri adayıyla konuşurum','Logo, kartvizit ve internet sitesi yaptırırım','Dükkân bakarım'],'Logo işi **başlamış gibi** hissettirir. Konuşmak ise başlatır; bedava ve bugün yapılabilir.',['','Güzel ama henüz kimse görmeyecek.','Sayıdan önce kira gelmez.']),
  q3('Kursun üç derdi neydi? Hangisi **hep ilk** sınanır?',dict(**KGT,a=krt('Üç dert','?İsteyen var mı?\n?Hesap tutuyor mu?\n?Para zamanında mı?',w=280)),['İsteyen var mı','Para zamanında geliyor mu','Üçü birden, büyük bir açılışla'],'İsteyen yoksa öbür ikisinin **cevabı** önemsiz. Varsa fiyatı ayarlanır, vadesi konuşulur.',['','Önemli, ama satış yoksa vade de yok.','Hangisinin bozulduğunu anlayamazsın.'])),tag='Yap')

ID='kendi-isini-kurmak'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Kendi işini kurmak',sub='',cat='kultur',icon='🏪',theme='turuncu',hero='isyeri',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Para harcamadan','Gerçek sayılar, müşteri adayları, ucuz deneme.',[gercek,musteri,deneme]),
 ('Bölüm 2: Hesap','Gider, fiyat, yer, başa baş, nakit.',[maliyet,fiyat,yer,basabas,nakit]),
 ('Bölüm 3: Kurmak','Şirket türü ve internetten satışın kuralları.',[kurmak,internet]),
 ('Bölüm 4: Satmak','İlk on müşteri, reklam, şikâyet.',[ilk,reklam,hizmet]),
 ('Bölüm 5: Sürdürmek','Ortak, çalışan, büyüme ya da kapanış; kendi hesabın.',[insan,karar,plan])],
 sub='Küçük dükkân ya da internet satışı. Müşteriyle konuş, fiyatı sondan kur, dükkânın önünde say, kasayı altı ay ayakta tut, reklamın delik kovasını onar. Sonunda kendi işinin hesabı telefonunda.',
 review=[dict(k='Sabit gider',v='Hiç satmasan da ödenen: kira, prim, muhasebe.'),dict(k='Katkı',v='Fiyattan, o satışla gelen giderler çıkınca kalan.'),dict(k='Başa baş',v='Sabit gider ÷ katkı = gereken satış sayısı.'),dict(k='KDV',v='Fiyatın içindeki vergi; senin paran değil.'),dict(k='Nakit açığı',v='Kâr varken kasanın boşalması: para malda ya da alacakta.'),dict(k='Kanıt',v='Övgü değil, ödeme.'),dict(k='Şahıs işletmesi',v='Kurması kolay; borcundan bütün malvarlığınla sorumlusun.'),dict(k='Bağ-Kur',v='Kendi adına çalışanın her ay ödenen sigortası.'),dict(k='14 gün',v='İnternetten alanın sebepsiz cayma süresi.'),dict(k='Huni',v='Gören, tıklayan, sepete atan, alan: en çok döküleni onar.'),dict(k='Dur çizgisi',v='Baştan yazılan bırakma koşulu: tarih, satış, en çok para.')])
