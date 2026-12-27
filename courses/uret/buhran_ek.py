"""1929 Büyük Buhran: derinleştirme (27 Aralık 2026). buyuk-buhran.py bunu içeri alır.
TMSF sınırı 2027 için 1.600.000 TL (Fon Kurulu, 3.12.2026). Dünya ticareti rakamları Kindleberger/Milletler Cemiyeti."""
from ortak import *
F=FF('buh-')
SOK=dict(zf=ob('fon',240,145,z=-9,c='#dfe3e6'),zz=ob('zemin',240,240,z=-8,c='#9a958a'))
TAHTA=dict(t0=ob('kutu',240,145,w=230,h=230,t='',c='#cfe6d2',z=-2),t1=ob('kutu',240,145,w=150,h=150,t='kira',c='#e6f3e6',z1=26),**{f't{i+2}':ob('kutu',x,y,w=26,h=14,t='',c=c) for i,(x,y,c) in enumerate([(170,48,'#7a4a2a'),(230,48,'#8fc7e6'),(300,48,'#c0567a'),(170,242,'#2f5a8a'),(235,242,'#2f7d43'),(300,242,'#f2c53c')])})
def zn(kim,**k): return dict(z=ob('bhzincir',240,140,kim=kim,**k))

# ───────── 1920'ler
yirmiler=D('yirmiler','Gürleyen yıllar',9,
 A('Bir işçi araba aldı',
  F('1908’de bir otomobil işçinin bir buçuk yıllığıydı: 850 dolar. Ford yürüyen bantla **260 dolara** indirdi: üç aylık. Yol, benzinci, motel, lastik: hepsi yeni iş demekti.','modelt'),
  T('Radyo, buzdolabı, çamaşır makinesi, sinema. Şehirlerde evlerin üçte ikisine elektrik geldi. Birinci Dünya Savaşı bitmiş, borçlu Avrupa Amerika’ya ödeme yapıyor. Gazeteler “**yeni çağ**” yazdı: bunalımlar bitti.',yeni=1,**ODA,a=kt(120,150,'radyo',110,90,'#c98a4a',z1=20),b=kt(250,140,'buzdolabı',110,120,'#eef2f5',z1=18),c=kt(380,150,'telefon',110,90,'#33353d',tc='#fff',z1=18))),
 A('Taksit: yarını bugünden harcamak',
  T('Yeni icat: “**Şimdi al, sonra öde**.” 1929’da arabaların beşte üçü, radyoların beşte dördü taksitle satılıyordu. Fabrika bugünkü satışa bakıp büyüdü; oysa o satış, **gelecek yılın** parasıydı.',a=cb(130,120,'peşin','%40'),b=cb(300,170,'taksitle','%60',c='#c8553d')),
  T('Bir ailenin taksitleri maaşının onda birini geçince yeni bir şey alamaz. Herkes aynı yıl arabasını, radyosunu almışsa, ertesi yıl **kimse almaz**. 1929 baharında araba satışları düşmeye başladı bile.',yeni=1,**zn('fabrika|bayi|aile',g=120)),
  T('Refah herkese gitmedi. Nüfusun yüzde biri gelirin **beşte birini** alıyordu. Çiftçiler için bunalım on yıl önce başlamıştı: savaş bitince buğday fiyatı çökmüş, köy bankaları her yıl beş yüzer beş yüzer batıyordu.',yeni=1,a=cb(150,40,'nüfusun','%1’i'),b=cb(330,130,'gelirin','%20’sini',c='#e0a030'))),
 B('zaman','Florida’da prova',
  F('1925. “Okyanus kenarı arsa, 745 dolardan, kolay ödeme.” New York’ta oturanlar hiç görmedikleri arsaları kapora verip alıyor, bir hafta sonra kâğıdı daha pahalıya satıyordu. Bazıları **bataklıktı**.','florida','1925'),
  ZZ('Kâğıdın kâğıdı','Kapora makbuzuna “bağlayıcı” denirdi. Miami’de aynı makbuz günde **sekiz kez** el değiştirdi. Kimse ev yapmıyor, herkes satıyordu.',a=ob('belge',160,140,w=130,h=120,t='kapora',z1=20),b=ok(235,140,300,140),c=kt(370,140,'× 8',110,80,'#fff1cc',z1=34)),
  ZZ('1926','İki kasırga. Alıcılar kesildi, zincir **sondan başa** koptu: ödeyemeyen, kendine satana; o da ondan öncekine. 1928’de Florida’nın bankaları batıyordu.',**SOK,a=ob('ev',240,240,s=1.4),b=ob('carpi',240,170,w=46)),
  ZZ('Ders','Kimse almadı. “Orası **arsaydı**, bu hisse” dediler. Her balonun cümlesi aynıdır: bu kez farklı.',a=kt(240,140,'“bu kez farklı”',300,90,'#f6d9cf',z1=30))),
 tani('Balonu tanı',
  q3('Komşun hiç görmediği bir ülkede “proje” halindeki daireye kapora verdi. “Oturmayacağım, teslimden önce **devredeceğim**” diyor. Hangi soruyu sorarsın?',dict(a=ob('belge',240,140,w=180,h=150,t='kapora',z1=26)),['Son alan kim olacak?','Balkon hangi yöne bakıyor?','Ödeme dövizle mi?'],'Herkes **bir sonrakine** satmayı planlıyorsa, sonuncu ya gerçekten oturacak ya da elinde kalacak. Bulamıyorsan o sensin.',['','Oturmayacak ki.','Önemli ama asıl risk bu değil.']),
  q3('1929 yazında fabrikaların depoları **doluyor**, araba satışı düşüyor, borsa rekor kırıyor. Üçü bir arada ne söyler?',dict(a=cb(110,60,'satış','↓',c='#c8553d'),b=cb(240,120,'depo','↑',c='#e0a030'),c=cb(370,170,'borsa','↑↑',c='#5fb36a')),['Fiyatlar işten koptu','Ekonomi çok sağlam','Depolar iyi yönetiliyor'],'Hisse, şirketin **gelecekteki kazancının** fiyatıdır. Kazanç azalırken fiyat artıyorsa insanlar kazancı değil birbirini satın alıyor.',['','Sağlam olsaydı mal satılırdı.','Dolu depo, yarın kapanacak fabrikadır.'])),tag='Öğren')

# ───────── zincir
zincir=D('zincir','Kısılan yüz dolar',10,
 A('Kasabada bir gün',
  T('Terzi gazeteyi okudu, korktu, bu ay fırıncıdan **100 dolarlık** az alışveriş yaptı. Mantıklı. Ama terzinin gideri, fırıncının **geliri**ydi. Fırıncının cebine 100 dolar az girdi.',**zn('terzi|fırıncı|kasap|çiftçi')),
  T('Fırıncı da kaybettiğinin bir kısmını kısacak: kasaptan. Kasap çiftçiden. Her halka biraz daha küçük; ama **toplam**, ilk 100 dolardan çok daha büyük.',z=dict(kim='fırıncı|kasap|çiftçi|marangoz')),
  T('Buna **çarpan** denir: ekonominin bir yerine dokunan el, her yerde hissedilir. Aşağı da çalışır, yukarı da. Devletlerin buhranda ne yapacağını tartışırken aslında bu sayıyı tartıştılar.',yeni=1,a=yazi(240,120,'bir kişinin gideri',26,G1),b=yazi(240,170,'= başkasının geliri',30,OR))),
 dict(t='bhhalka',h='Kaç dolar buharlaşır?',tur=[
  dict(b='Kasabalı, kaybettiği gelirin **yarısını** kısıyor, yarısını birikimden karşılıyor. Terzinin 100 dolarlık kesintisi toplam kaça mal olur?',pay=0.5,**{'is':'tahmin'},ex='100 + 50 + 25 + 12,5 + … = **200**. Birikimi olan toplum darbeyi yarıda emer.'),
  dict(b='Birikimler bitti. Artık herkes kaybettiğinin **beşte dördünü** kısmak zorunda.',pay=0.8,**{'is':'tahmin'},ex='**500 dolar**. Aynı korku, iki buçuk kat yıkım. Yoksullaşan ekonomi daha kırılgandır.'),
  dict(b='Devlet, işini kaybedene gelirinin bir kısmını ödeyebiliyor. Toplam kayıp **250 doların** altında kalsın, ama en **az** destekle.',pay=0.8,hedef=250,**{'is':'destek'},ex='Dörtte bir destek, kaybı yarıya indirdi. İşsizlik maaşı yalnız işsize değil, **fırıncıya** da yarar.')]),
 A('Tasarrufun tuzağı',
  T('Kötü günde biriktirmek bir aile için doğrudur. **Herkes aynı anda** yaparsa herkesin geliri düşer, sonunda kimse biriktiremez. Stadyumda ayağa kalkmak gibi: bir kişi kalkarsa daha iyi görür, herkes kalkarsa kimse.',a=kt(125,130,'bir kişi\nakıllıca',180,90,'#dcefdf',z1=24),b=kt(355,130,'herkes\nfelaket',180,90,'#f6d9cf',z1=24)),
  T('1932’de Amerika’da üretim, 1929’un **dörtte üçüne** inmişti. Fabrikalar, işçiler, tarlalar yerindeydi. Hiçbir şey yıkılmamıştı. Eksik olan tek şey, birbirinden alma **cesaretiydi**.',yeni=1,a=cb(110,170,'1929','100'),b=cb(200,155,'1930','91'),c=cb(290,142,'1931','84'),d=cb(380,124,'1932','74',c='#c8553d'))),
 tani('Kimin gideri, kimin geliri?',
  q3('Bir kafe zinciri “tasarruf için” bütün personelinin maaşını kesti. Rakipleri de yaptı. Altı ay sonra kafeler **boş**. Ne oldu?',dict(**zn('patron|garson|berber|manav')),['Garsonlar birbirlerinin müşterisiydi','Kahve kötüleşti','Garsonlar grevdeydi'],'Bir işveren için ücret **maliyettir**; hepsi için aynı zamanda **müşteridir**. Ford 1914’te ücretleri bu yüzden iki katına çıkardı demek tam doğru değil, ama işçileri araba aldı.',['','Aynı çekirdek.','İşlerindeydiler, cepleri boştu.']),
  q3('Deprem bölgesine devlet 100 liralık iş verdi. Orada oturanlar kazandıklarının **çoğunu** o ilçede harcıyor. Öteki ilçede ise herkes internetten alışveriş yapıyor. Hangisinde 100 lira daha çok iş yaratır?',dict(a=kt(125,130,'yerelde\nharcayan',180,90,'#dcefdf',z1=22),b=kt(355,130,'internetten\nalan',180,90,'#dfe6f2',z1=22)),['İlkinde: para daha çok el değiştirir','İkincisinde: internet hızlıdır','İkisinde aynı'],'Zincir **dışarı sızdığı** yerde kısalır. Çarpan her yerde aynı değildir; iktisatçılar onu hâlâ tartışır.',['','Para ilçeden çıkıp gitti.','İkincide ilk halkada bitiyor.'])),tag='Yap')

# ───────── evde
evde=D('evde','Hoover battaniyesi',9,
 B('kartlar','Bir başkanın adı',
  F('Seattle, 1933. Şehrin göbeğinde teneke ve sandıktan bin kulübe, iki bin insan. Kendi **muhtarlarını** seçmişlerdi. Amerika’da böyle yüzlerce mahalle vardı; hepsine başkanın adını taktılar: **Hooverville**.','hoover','Hooverville','teneke mahalle'),
  ZZ('Hoover battaniyesi','Üstüne örttüğün **gazete**. Hoover bayrağı: dışarı çevrilmiş boş cep. Hoover arabası: benzin alamadığın için atın çektiği otomobil. İnsanlar öfkesini dile böyle döktü.',i='gazete',**GECE,a=ob('gazete',240,170,s=1.8)),
  ZZ('Ketçap çorbası','Akşam yemeği: ketçapla yapılmış çorba, elma yerine **krakerle** yapılmış elmalı turta, haşlanmış makarna. Okullarda öğretmenler maaşlarından öğle yemeği verdi.',i='mutfak',**ODA,a=kt(150,170,'ketçap\nçorbası',130,80,'#d9604a',tc='#fff',z1=18),b=kt(330,170,'krakerli\nturta',130,80,'#e6cfa4',z1=18)),
  ZZ('Un çuvalı elbise','Un fabrikaları annelerin çuvallardan elbise diktiğini fark edince çuvalları **çiçekli** bastı; markayı da suda çıkan boyayla yazdı. Küçük bir incelik, milyonlarca okul elbisesi.',i='moda',a=ob('cuval',240,220,s=2,c='#e8d5da'),**{f'c{i}':ob('daire',212+i%3*28,170+i//3*30,w=6,c='#c0567a') for i in range(6)})),
 A('Rayların üstünde',
  F('Çeyrek milyon **ergen** yük trenlerine atlayıp yollara düştü: evde bir boğaz eksilsin diye. Yetişkinlerle birlikte iki milyon kişi böyle dolaştı. Adları **hobo**: iş arayarak gezen.','hobo'),
  T('Birbirlerine kapı direklerine tebeşirle işaret bıraktıkları anlatılır: kedi, “burada **iyi kalpli** bir kadın var”; çift çizgi, “polis”. Ne kadar yaygın olduğu bilinmiyor; işaretleri en çok gazeteler yazdı.',yeni=1,a=kt(125,130,'🐈',130,100,'#f4efe4',z1=50),b=kt(355,130,'=',130,100,'#f4efe4',z1=60),c=yazi(125,215,'iyi kalpli ev',17,G1),d=yazi(355,215,'dikkat, polis',17,G1))),
 kk('Nebraska’da bir çiftçi','On sentlik ihale',
  dict(z='1931, çiftliğin avlusu',b='Komşun borcunu ödeyemedi; banka traktörünü, ineklerini **açık artırmaya** çıkardı. Alıcılar geldi. Elli çiftçi de geldi, elleri ceplerinde. Mezatçı: “Traktör, kim ne verir?”',a=dict(**SOK,k=ob('kalabalik',330,238,n=9,w=18),m=kisi(110,238,c='#33353d',ceket=1,t='mezatçı')),
   o=[['“On sent!” derim','Kimse artırmadı. Yabancı bir alıcının yanına iri bir çiftçi dikildi, kulağına bir şey söyledi. **Satıldı: 10 sent.**'],['Gerçek değerini veririm','Banka alacağını aldı. Komşun kışı kasabada, bir barakada geçirdi.']]),
  dict(z='Akşam',b='Bütün çiftlik toplam **5 dolar 35 sente** satıldı. Alanlar hepsini geri verdi. Banka öfkeli, şerif bakıyor. Bu yaptığınız?',a=dict(k=dict(x=240)),
   o=[['Dayanışma: borç zaten haksızca büyümüştü','Fiyatlar yarıya inince borç iki katına çıkmış gibiydi. Yirmi beş eyalet sonunda **haczi durduran** yasa çıkardı.','son','Yasa peşinden geldi'],['Zorbalık: bankanın da mudileri var','Doğru: o banka da batarsa kasabanın birikimi gider. İki taraf da **haklı** bir şey söylüyordu.','son','İki doğru']]),
  ex='Bu sahne yüzlerce kez yaşandı; adına “**kuruşluk ihale**” dendi. Fiyat düşüşünün, borçluyla alacaklıyı nasıl birbirine düşürdüğünün resmi.'),
 tani('Sayının arkası',
  q3('İşsizlik “yüzde 25”. Bir de haftada **iki gün** çalıştırılanlar vardı. Onlar nerede sayılır?',dict(a=cb(130,85,'işsiz','%25',c='#c8553d'),b=cb(300,170,'işsiz + yarım gün','%50’ye yakın',c='#e0a030')),['Çalışan sayılır','İşsiz sayılır, çünkü yoksuldur','Hiç sayılmaz'],'Yıkım sayıdan büyüktü. Bugün de böyle: haberdeki oran “dar tanım”. İş aramaktan vazgeçen ve yarım gün çalışanla birlikte bakılan orana **atıl iş gücü** denir; iki üç katı çıkar.',['','Haftada bir saat çalışan bile çalışandır.','Nüfusta var.']),
  q3('Yıkıma rağmen Amerika’da **ortalama ömür** 1930’ların başında düşmedi, biraz uzadı. En makul açıklama?',dict(a=yazi(240,130,'ömür ↑ ?',40,OR)),['Kazalar azaldı','Açlık uzun vadede sağlıklıdır','Sayılar uydurma'],'Yol boştu, madenler durmuştu, sigara ve içki azaldı. **İntiharlar** ise arttı. Ortalama, içindeki acıyı göstermez.',['','Çocuklarda beslenme bozukluğu yayıldı.','Birkaç bağımsız çalışma aynı sonucu buldu.'])),tag='Öğren')

# ───────── gümrük
gumruk=D('gumruk','Duvarlar',9,
 A('Komşuyu yoksullaştır',
  T('1930. İşler kötü. Kongre’nin çözümü: yabancı mala **vergi** koy, halk yerli alsın. Smoot–Hawley yasası 20 bin malın gümrüğünü artırdı. 1.028 iktisatçı imza topladı: “Yapmayın.” Başkan imzaladı.',a=ob('kutu',240,150,w=60,h=170,t='',c='#a8604a'),b=kt(100,150,'Amerika',130,70,'#dfe6f2'),c=kt(385,150,'dünya',130,70,'#fff1cc')),
  T('Kanada, Fransa, İtalya, İspanya karşılık verdi. İtalya Amerikan arabasına iki katı vergi koydu. Amerikan çiftçisi malını **dışarı** satamadı; korunacak denilen kişi en çok vuruldu.',yeni=1,a=cb(150,170,'1929 ihracat','5,2 milyar $'),b=cb(330,53,'1932','1,6 milyar $',c='#c8553d')),
  T('Dünya ticareti dört yılda **üçte bire** indi. Bunun çoğu fiyatların ve talebin düşmesindendi, vergi yangını körükledi. Asıl zararı güvendi: herkes herkese **kapıyı** kapattı.',yeni=1,a=ob('bhkule',240,150,v='1929:100|1930:91|1931:61|1932:40|1933:33'))),
 dict(t='bhgumruk',h='Komşunla sekiz yıl',b='Her yıl gümrüğünü seç. Komşun ertesi yıl **senin vergini** aynen koyuyor. Sekiz yılda en az **72** kazan.',hedef=72,ex='Tek yıllık oyunda duvar kazandırır; **sekiz yıllık** oyunda açık kapı. Kural: önce sen indir, kazık atana bir kez karşılık ver, sonra affet. 1947’de kurulan ticaret düzeninin mantığı budur.'),
 fms('Kim kazanır, kim kaybeder?','Türkiye yarın yabancı ayakkabıya yüzde 40 vergi koysun.',[('k','Kısa vadede kazanır'),('z','Kaybeder')],
  ('👞','Gaziantep’te ayakkabı ustası','k','Rakip pahalandı, siparişi arttı. **Görünen** kazanan odur; televizyonda o konuşur.','Rakibine ne oldu?'),
  ('🧑‍🎓','Öğrenci, ayda bir çift ayakkabı değil ama yılda bir alan','z','Her çift pahalandı. Milyonlarca kişi, kişi başı **azar azar**: kimse eylem yapmaz.','Fiyat ne oldu?'),
  ('🍒','Afyon’da kiraz ihraç eden çiftçi','z','Karşı ülke misilleme yaparsa **ilk** onun kirazı vergilenir.','Karşı ülke ne vergiler?'),
  ('🛍️','İthal ayakkabı satan mağazada tezgâhtar','z','Satış düştü, işi tehlikede. Koruma, bir işi kurtarırken **ötekini** götürebilir.','Satış düşerse?')),
 tani('Duvarın hesabı',
  q3('Bir ülke “bebek sanayisini” korumak için gümrük koyuyor. Güney Kore’de işe yaradı, birçok ülkede yaramadı. **Ayıran** neydi?',dict(a=kt(125,130,'süreli,\nihracat şartlı',200,90,'#dcefdf',z1=20),b=kt(355,130,'sonsuz,\nşartsız',200,90,'#f6d9cf',z1=20)),['Süre ve başarı şartı vardı','Kore’de gümrük yoktu','Şans'],'Koruma, **sıkıştırıldığında** okul; sıkıştırılmadığında emeklilik olur. Tarih iki örnekle de dolu.',['','Çok yüksekti.','Taiwan ve Japonya da benzerini yaptı.']),
  q3('1931’de Britanya parasını yüzde 25 **ucuzlattı**. İngiliz kumaşı yurt dışında ne oldu? Komşuları ne hissetti?',dict(a=yazi(240,130,'£ ↓ %25',44,OR)),['Ucuzladı; komşuları satamaz oldu','Pahalandı; komşuları sevindi','Hiçbir şey değişmedi'],'Para ucuzlatmak da görünmez bir gümrüktür. Sırayla herkes yaptı; sonuncu olan **en çok** acı çekti.',['','Dış alıcı için ucuzladı.','Fransa 1936’ya kadar sıkıştı.'])),tag='Yap')

# ───────── Avrupa
avrupa=D('avrupa','Viyana’da bir banka',9,
 B('zaman','1931: kıvılcım okyanusu geçiyor',
  F('11 Mayıs 1931. Avusturya’nın en büyük bankası **Creditanstalt** zararını açıkladı. Ülke sanayisinin üçte ikisi ona borçluydu. Kuyruklar Viyana’dan Budapeşte’ye, oradan Berlin’e.','kredit','Mayıs'),
  ZZ('Haziran','Amerikan başkanı savaş borçlarını bir yıl **erteledi**. Fransa üç hafta pazarlık etti; o üç haftada Alman bankalarından altın aktı.',a=kt(125,130,'erteleyelim',170,80,'#dcefdf',z1=22),b=kt(355,130,'düşünelim',170,80,'#f6d9cf',z1=22)),
  ZZ('Temmuz','Almanya’nın dev bankası Danatbank battı. Bütün bankalar iki gün kapatıldı. Faiz bir gecede **yüzde 15**.',**SOK,b=ob('banka',240,238),x=ob('carpi',240,170,w=46)),
  ZZ('Eylül','Sıra Londra’da. Donanmada erler maaş kesintisine karşı **grev** yaptı; bunu duyan yatırımcı sterlini sattı. 21 Eylül: Britanya altını bıraktı. Yüz yıllık çıpa koptu.',a=ob('halka',240,120,w=44,c='#d4a017'),b=ob('cizgi',240,164,x2=240,y2=230,c='#5b6270',w=5),x=ob('carpi',240,195,w=22))),
 A('Kemer sıkmak: Almanya',
  F('Başbakan **Brüning**, “açlık şansölyesi”. 1923’te fiyatların trilyonla çarpıldığını gören Almanlar para basmaktan ölesiye korkuyordu. O yüzden ters yöne gitti: maaşları, emeklileri, işsizlik parasını **kesti**.','brun'),
  T('Kısılan her maaş, vergi veren bir müşteriydi. İşsizlik iki yılda 3 milyondan **6 milyona** çıktı. Sık karıştırılır: Hitler’i getiren, 1923’ün enflasyonu değil, 1932’nin **işsizliğiydi**.',yeni=1,a=cb(90,40,'1928','1,4 mn'),b=cb(190,88,'1930','3,1 mn'),c=cb(290,130,'1931','4,5 mn'),d=cb(390,170,'1932','5,6 mn',c='#c8553d'))),
 B('kartlar','Aynı fırtına, dört dümen',
  F('Maliye bakanı **Takahashi**, 77 yaşında. 1931’de altını bıraktı, yeni ucuza sattı, devlet harcadı. Japonya iki yılda toparlandı. 1936’da harcamayı, bu kez orduyu, kısmak isteyince subaylar onu **yatağında** öldürdü.','takahashi','Japonya','erken davranan'),
  ZZ('İsveç','Hükümet kötü yılda bilerek **açık** verdi, iyi yılda kapattı. İşsizler belediyede normal ücretle çalıştı. Bugünkü sosyal devletin taslağı.',i='planlı açık',a=cb(150,60,'iyi yıl','biriktir',c='#5fb36a'),b=cb(330,150,'kötü yıl','harca',c='#e0a030')),
  F('Kuzeydoğu kıyısındaki tersane kapandı, kasabanın onda yedisi işsiz. 200 adam Londra’ya 450 kilometre yürüdü: **Jarrow** yürüyüşü. Başbakan onları kabul etmedi. Dönüşte işsizlik paraları kesilmişti: “iş aramamışlar”.','jarrow','Britanya','yürüyenler'),
  ZZ('Brezilya','Dünyanın kahvesi. Fiyat üçte bire inince hükümet fazlayı **yaktı**, lokomotif kazanına attı: on üç yılda 78 milyon çuval, dünyanın üç yıllık kahvesi. İnsanlar açken yanan yiyecek, buhranın en acı resmiydi.',i='yanan kahve',**SOK,a=ob('cuval',170,240,s=1.4,c='#8a6a45'),b=ob('cuval',250,240,s=1.4,c='#8a6a45'),c=ob('daire',330,214,w=26,c='#e2703a'),d=ob('daire',345,196,w=16,c='#f2c53c'))),
 tani('Hangisi hangi yıldı?',
  q3('Bir Alman dedesi: “Ekmek için el arabasıyla para taşırdık.” Torunu: “Hitler bu yüzden kazandı.” Kronolojide sorun ne?',dict(a=kt(110,130,'1923\nenflasyon',150,90,'#fff1cc',z1=20),b=kt(270,130,'1924–29\nsakin',130,90,'#dcefdf',z1=20),c=kt(410,130,'1932\nişsizlik',110,90,'#f6d9cf',z1=18)),['Arada sakin yıllar var; sıçrama işsizlikle geldi','Dede yanlış hatırlıyor','Hitler 1923’te kazandı'],'1928’de Nazilerin oyu **%2,6**. Dört yıl sonra %37. Arada olan şey para bolluğu değil, para **kıtlığıydı**.',['','El arabası gerçek; yılı farklı.','1923’teki darbe girişimi başarısız oldu.']),
  q3('Hastaya iki doktor: biri “dinlensin, yesin”, öteki “zayıflamış, **az** yesin” diyor. Brüning hangisiydi, neden kötü niyetli değildi?',dict(a=kt(125,130,'ye',150,80,'#dcefdf',z1=30),b=kt(355,130,'az ye',150,80,'#f6d9cf',z1=30)),['İkincisi; geçen hastalıktan korkuyordu','Birincisi; çok harcadı','İkincisi; ülkeyi batırmak istedi'],'Generaller **son savaşa**, maliyeciler son krize hazırlanır. Doğru ilaç, hastalığın hangisi olduğuna bağlı.',['','Tersine, her şeyi kıstı.','Belgeleri iyi niyetini gösteriyor; sonucu değil.'])),tag='Öğren')

# ───────── New Deal
newdeal=D('newdeal','Yüz günde on beş yasa',10,
 A('Dene, olmazsa başkasını dene',
  T('Roosevelt’in bir planı yoktu, bir **tavrı** vardı: “Bir yöntem seçip deneyin. Olmazsa açıkça kabul edip başka birini deneyin. Ama ne olursa olsun, **bir şey** deneyin.” İlk yüz günde on beş büyük yasa.',**ODA,a=kisi(150,240,c='#33353d',ceket=1),b=ob('belge',330,140,w=140,h=150,t='15',z1=44)),
  F('Çalışma bakanı **Frances Perkins**: Amerika’nın ilk kadın bakanı. Göreve şartla geldi: kırk saatlik hafta, asgari ücret, çocuk işçiliği yasağı, **emeklilik**. Hemen hepsini aldı.','perkins')),
 B('kartlar','Harfler çorbası',
  F('18–25 yaş, 30 dolar maaş; 25’i **eve** gidecek. Üç milyon genç, üç milyar ağaç dikti, 800 park açtı. Çoğu ilk kez dişçiye orada gitti, 40 bini orada okuma öğrendi.','kamp','CCC','ağaç ordusu'),
  ZZ('WPA','Sekiz buçuk milyon işçi: 1 milyon kilometre yol; 40 bin okul yaptı ya da onardı. Ressama **duvar**, müzisyene konser, yazara eyalet rehberi yazdırdı. “Onların da karnı acıkıyor” dedi yöneticisi.',i='yol, okul ve resim',**SOK,a=ob('bina',150,240,s=1.2),b=kisi(330,240,c='#4a6a8a')),
  ZZ('TVA','Yedi eyaletten geçen Tennessee Irmağı’na barajlar. Vadide on evden birinde elektrik vardı; yirmi yılda **neredeyse hepsine** geldi. Özel elektrik şirketleri mahkemeye gitti, kaybetti.',i='barajlar',**derin(150),a=ob('kutu',240,170,w=300,h=80,t='baraj',c='#c9ced6',z1=22)),
  ZZ('SEC ve sigorta','Borsaya **hakem**, bankaya sigorta. Hakemin başına kimi koydu? Eski borsa kurdu Joseph Kennedy’yi: boyacıyı hatırla. “Hırsızı yakalamak için hırsız gerekir.”',i='kurallar',a=kt(240,140,'şirketler hesap verecek',330,80,'#dcefdf',z1=24)),
  F('Emeklilik ve işsizlik sigortası, 1935. Ama **ev işçileri** ve tarım işçileri dışarıda bırakıldı: güneyli siyahların çoğu. İyi yasanın da kimi dışarıda bıraktığına bakmak gerekir.','anne','Sosyal güvenlik','kim dışarıda kaldı?')),
 A('İşe yaradı mı?',
  T('İşsizlik dört yılda **%25’ten %14’e** indi. Sonra 1937’de Roosevelt “bitti” sandı: bütçeyi kıstı, merkez bankası parayı sıktı. Bir yılda işsizlik yeniden **%19**. Bunalım içinde bunalım.',a=cb(70,150,'1933','%25',c='#c8553d',w=56),b=cb(160,120,'1935','%20',w=56),c=cb(250,84,'1937','%14',c='#5fb36a',w=56),d=cb(340,114,'1938','%19',c='#c8553d',w=56),e=cb(430,36,'1942','%5',c='#5fb36a',w=56)),
  T('Bitiren ne oldu, hâlâ **tartışılır**: savaş siparişleri mi, altından çıkıp paranın bollaşması mı, New Deal mi? Kimi de “karışmasalar daha çabuk biterdi” der.',yeni=1,a=kt(125,95,'savaş',170,60,'#dfe6f2'),b=kt(355,95,'para',170,60,'#dcefdf'),c=kt(125,185,'New Deal',170,60,'#fff1cc'),d=kt(355,185,'karışmasalardı',170,60,'#f6d9cf'))),
 dict(t='bhyonet',h='1930: dümen sende',b='Yedi yıl. Her yıl üç karar. 1936’da işsizlik **%10** ya da altı olsun, borç 95’i geçmesin. Gri çizgi gerçekte olan.',ex='Kolay görünüyor, çünkü sonucu biliyorsun. 1931’de altını bırakmak, kaptanın **gemiyi terk etmesi** gibi görünüyordu. (Model çok basit: gerçekte etkiler gecikir, kimse sayıyı bilmez.)'),
 tani('Kim haklı?',
  q3('Bir çukuru sabah kazdırıp akşam doldurtmak **boşa** iş midir? Keynes “hiç yoktan iyidir” demişti. Neden?',dict(**zn('işçi|bakkal|kasap|terzi')),['Ücret harcanır, zincir başlar','Çukurdan altın çıkabilir','İşçiler spor yapar'],'Ama ekledi: “**Ev yapmak** elbette daha akla yatkın.” Para nasılsa dönecekse geriye bir köprü kalsın.',['','Altın madenini de aynı mantıkla alaya almıştı.','Şakası bu değildi.']),
  q3('1937’de doktor, hastanın ateşi düşünce antibiyotiği **yarıda** kesti. Bu hangi kararın benzetmesi?',dict(a=cb(150,84,'1937','%14',c='#5fb36a'),b=cb(330,114,'1938','%19',c='#c8553d')),['Harcamayı ve parayı erken kısmak','Altını bırakmak','Bankaları kapatmak'],'2009’dan sonra birçok ülke aynı tartışmayı yaşadı. “Ne zaman bırakmalı?” sorusu, “ne yapmalı?”dan **zordur**.',['','O 1933’teydi ve işe yaradı.','Dört yıl önceydi.'])),tag='Yap')

# ───────── ölçmek
olcmek=D('olcmek','Karanlıkta sayı aramak',9,
 A('Kimse bilmiyordu',
  T('1931’de başkan danışmanlarına sordu: ekonomi ne kadar küçüldü? Cevap: tren vagonu sayısı, çelik üretimi, bir de borsa. **Toplamı bilen yoktu.** Tansiyon aleti icat edilmeden ameliyat yapıyorlardı.',a=kt(240,130,'??? milyar $',300,90,'#33353d',tc='#fff',z1=36)),
  F('Göçmen iktisatçı **Simon Kuznets** defterleri topladı, 1934’te Kongre’ye tek bir sayı getirdi: millî gelir **yarıya** inmiş. Uyardı da: “Bir ulusun iyiliği bu sayıdan **pek** anlaşılmaz.”','kuznets'),
  T('**GSYH**: bir yılda üretilen her şeyin fiyatı. Deprem enkazını kaldırmak onu artırır, annenin ev işi artırmaz. İyi bir **hız göstergesi**, kötü bir pusula.',yeni=1,a=kt(125,130,'sayılır:\nenkaz, reklam',190,90,'#fff1cc',z1=20),b=kt(355,130,'sayılmaz:\nev işi, temiz hava',190,90,'#dfe6f2',z1=20))),
 A('Fiyat sepeti',
  T('Enflasyonu ölçmek için bir ailenin **alışveriş sepetini** doldurursun: şu kadar ekmek, şu kadar kira. Aynı sepeti bir yıl sonra yeniden alırsın. Kasa fişleri arasındaki yüzde farkı, enflasyondur.',a=ob('cuval',150,232,s=1.6,c='#c9a86a'),b=kt(340,140,'aynı sepet,\niki fiş',190,90,'#fffdf6',z1=22))),
 dict(t='bhsepet',h='Kasaya at, yüzdeyi bul',tur=[
  dict(b='Ohio’da bir ailenin **aylık** sepeti. Malları tek tek kasaya at, iki fişi karşılaştır.',y0='1929',y1='1933',mal=[['Kira',1,28,20],['Ekmek',40,0.09,0.07],['Süt',60,0.14,0.1],['Et',20,0.35,0.2],['Kömür',2,8.2,7]],ex='Fiyatlar düştü ama bu aile **sevinmedi**: babanın haftalığı da 25 dolardan 17’ye inmişti; radyonun taksiti ise aynı.'),
  dict(b='Bugün, Türkiye’de iki öğrencinin evi. Aylık sepet.',y0='geçen yıl',y1='bu yıl',bi='₺',mal=[['Kira',1,18000,24000],['Market',1,9000,11700],['Fatura',1,3000,3600],['Ulaşım',1,2000,2700]],ex='Resmî oran **ortalama** ailenindir. Kiracıysan senin enflasyonun ayrıdır: kendi sepetini üç ayda bir tart. (Rakamlar örnek.)')]),
 tani('Sayıyı sorgula',
  q3('Maaşına yüzde 30 zam yapıldı. Kendi sepetin yüzde 40 **pahalandı**. Zam mı aldın, kesinti mi?',dict(a=cb(150,120,'maaş','+%30',c='#5fb36a'),b=cb(330,160,'sepet','+%40',c='#c8553d')),['Yüzde 7 kesinti','Yüzde 30 gerçek zam','Yüzde 10 kesinti'],'1,30 ÷ 1,40 = 0,93. Cebindeki sayı büyüdü, alabildiğin azaldı. Buna **para yanılsaması** denir. 1930’da tersi oldu: maaşı kesilmeyen postacı zenginleşti ama fark etmedi.',['','Aynı sepeti alamıyorsun.','Yönü doğru; ama çıkarma değil, bölme.']),
  q3('Bir ülkede fiyatlar **düşüyor**. Market sahibi, borçlu ve maaşlı arasında kim “ne güzel” der, en geç hangi gün susar?',dict(**zn('maaşlı|market|borçlu')),['Maaşlı, işi gidince','Borçlu, bir yıl sonra','Market sahibi, hiç susmaz'],'Deflasyon önce **hediye** gibi gelir. Dükkân bekleyen müşteri yüzünden satamaz, sıra maaşlıya gelir.',['','Borcu her ay ağırlaşır.','Aldığı mal rafta ucuzluyor.'])),tag='Yap')

# ───────── kültür
kultur=D('kultur','Kaçış yılları',8,
 B('kartlar','Buhranın çocukları',
  F('Mart 1931: 410 günde 102 kat, kentin en yükseği. Ama kiracı yok; New Yorklular “**Empty** State” dedi, boş devlet. Zararı gezi terasının bileti kapattı. 1950’ye kadar kâra geçmedi.','empire','Empire State','boş gökdelen'),
  ZZ('Monopoly','İşsiz bir satıcı 1935’te onu sattığında milyoner oldu. Ama oyunun ilk hâlini 1904’te **Elizabeth Magie** yapmıştı, tam tersi amaçla: kiranın insanı nasıl yoksullaştırdığını göstermek için. Kendisine 500 dolar verildi.',i='kimin fikri?',**TAHTA),
  F('Klarnetçi **Benny Goodman**. Herkes yoksulken herkes **dans etti**: swing. Orkestrası, siyah ve beyaz müzisyenleri aynı sahneye çıkaran ilk ünlülerdendi. Radyo bedavaydı, dans salonu 25 sent.','swing','Swing','25 sentlik gece'),
  F('Sis, akıntı, rüzgâr: “yapılamaz” denmişti. 1933–37. Altına **güvenlik ağı** gerildi, 19 işçiyi kurtardı; kurtulanlar “Cehennemin Yarı Yolu Kulübü”nü kurdu. İş arayanlar kapıda bekliyordu.','golden','Golden Gate','ağa düşenler'),
  ZZ('Süper kahraman','1938. İki yoksul genç, güçsüzleri koruyan pelerinli bir adam çizdi. İlk sayısında soyguncularla değil **rüşvetçi senatörle** ve karısını döven kocayla uğraşır. Haklarını 130 dolara sattılar.',i='130 dolar',**GECE,a=ob('bina',120,240,s=1.2),b=ob('bina',220,240,s=1.5),c=ob('cizgi',300,140,x2=420,y2=70,c='#c8372d',w=8)),
  ZZ('Sinema','Haftada 60–80 milyon bilet: nüfusun yarısından çoğu. Salon ısıtılıyordu, iki film birden, yanında **çekilişle** tabak. Perdede smokin, dışarıda kuyruk.',i='ısınmak için',**GECE,a=ob('kutu',240,120,w=280,h=140,t='',c='#eef2f5'),**{f'k{i}':ob('daire',90+i*50,238,w=14,c='#66718f') for i in range(7)})),
 A('Neden müzikaller?',
  T('En karanlık yıllarda en **parlak** filmler. Kaçış yalnız budalalık değildir: iki saat sıcakta oturup gülmek, ertesi gün iş kuyruğuna girebilmektir. 1930’ların güldürüleri zenginlerle açıkça dalga geçer.',**GECE,a=yazi(240,110,'♪ ♫ ♪',60,'#ffd98a')),
  T('Her kriz eşyasını bırakır. 1970’lerin petrol krizi küçük arabayı, 2008 paylaşımlı evi, 2020 evden çalışmayı büyüttü. Buhranın mirası: **bitir tabağını**, kavanozu atma, ışığı söndür. Büyükannen belki hâlâ yapıyor.',yeni=1,**ODA,a=kt(120,160,'kavanoz',100,90,'#dcefdf'),b=kt(240,160,'ip',100,90,'#fff1cc'),c=kt(360,160,'düğme',100,90,'#dfe6f2'))),
 tani('Eşyanın hikâyesi',
  q3('Monopoly’nin ilk hâlinde iki kural seti vardı: birinde **tek kişi** kazanır, ötekinde kira ortak kasaya gider, **herkes** kazanır. Neden yalnız birincisi yaşadı?',dict(**TAHTA),['Yarış daha eğlenceliydi','İkincisi mahkemeyle yasaklandı','İkincisi çok pahalıydı'],'Oyun, eleştirdiği şeyin **reklamına** dönüştü. Fikirler sahibinin niyetiyle değil, oynandığı biçimle yaşar.',['','Hayır, basıldı ama az satıldı.','Aynı tahta, başka kural.']),
  q3('Krizde ruj ve çikolata satışı **artar**, araba satışı düşer. Buna “ruj etkisi” denir. Mantığı?',dict(a=cb(150,160,'ruj','↑',c='#c0567a'),b=cb(330,50,'araba','↓',c='#8a9aba')),['Büyük yerine küçük keyif','Krizde kozmetik hep ucuzlar','Araba satışı yasaklanır'],'Veri her krizde aynı çıkmıyor, ama küçük keyiflerin **dayanıklı** olduğu gerçek. Sinema da böyleydi.',['','Fiyatı pek değişmez.','Yalnız ertelenir.'])),tag='Öğren')

# ───────── Türkiye derin
turk2=D('turk2','Yerli malı haftası',10,
 A('Kara Perşembe Ankara’da',
  T('1929 güzü İstanbul. Yeni gümrük yasası gelmeden tüccar depolara **mal doldurdu**, döviz bitti. Aynı günlerde dünya fiyatları çöktü. Lira değer kaybetti: sterlin yıl sonunda **11 liraya** dayandı.',a=cb(130,120,'dünya fiyatı','↓',c='#8a9aba'),b=cb(300,165,'sterlin','↑ 11 ₺',c='#c8553d')),
  T('Aralık 1929: **Millî İktisat ve Tasarruf Cemiyeti**. Kumbara dağıttı, afiş bastı, “yerli malı, yurdun malı” dedi. Okullardaki **Yerli Malı Haftası** o yılların mirası: incirini, üzümünü, fındığını alır gelirsin.',yeni=1,**ODA,a=kisi(120,240,boy='cocuk',c='#33353d'),b=kisi(210,240,boy='cocuk',c='#33353d',cins='k'),c=kt(350,170,'incir, üzüm,\nfındık',170,80,'#fff1cc',z1=20)),
  F('1933: **Sümerbank**. Beş yıllık sanayi planı, Sovyetlerden faizsiz kredi ve makine. Kayseri, Nazilli, Bursa. Fabrikanın yanında okul, sinema, yüzme havuzu: yalnız kumaş değil, bir **hayat** dokunuyordu.','sumer')),
 B('soru','Parasız ticaret',
  ZZ('Döviz yoksa nasıl alırsın?','**Kliring**: iki ülke defter tutar. Sen Almanya’ya tütün yollarsın, o sana makine; yıl sonu fark kapanır. Kimse para görmez. 1930’ların sonunda Türkiye’nin ticaretinin beşte dördü böyleydi.',a=kt(110,130,'tütün',130,70,'#dcefdf',z1=20),b=ok(186,130,294,130,iki=1),c=kt(370,130,'makine',130,70,'#dfe6f2',z1=20)),
  ZZ('Güzel, sorunu ne?','Defterin öbür ucunda **kim** varsa ona bağlanırsın. 1936’da ihracatın yarısı Almanya’yaydı. Savaş yaklaşırken bu, dış siyaseti de ilgilendiren bir sayıydı.',a=cb(150,60,'öteki ülkeler','%49'),b=cb(330,62,'Almanya','%51',c='#c8553d')),
  ZZ('Şeker neden devletin işi oldu?','1920’lerde şeker ithaldi, köylü çayı kuru üzümle içerdi. Alpullu, Uşak, Eskişehir, Turhal: sekiz yılda **ithalat bitti**. Pancar köylüye nakit, posası hayvana yem demekti.',a=ob('cuval',160,232,s=1.7,c='#cfc7b4'),b=cb(340,160,'yerli şeker, 1934','%100',c='#5fb36a')),
  ZZ('Köylü ne yaşadı?','Buğday 1929’da 12 kuruş, 1931’de **4 kuruş**. Vergi aynıydı. Çoğu kibrit ve gazyağından vazgeçti. Devlet 1932’de Ziraat Bankası eliyle buğday almaya başladı; Toprak Mahsulleri Ofisi’nin başlangıcı.',a=cb(150,150,'1929','12 kuruş'),b=cb(330,50,'1931','4 kuruş',c='#c8553d'))),
 kk('İktisat Vekili','Tek dolar kaldı',
  dict(z='Ankara, 1931',b='Kasada az döviz var. Masanda iki istek: **ilaç ve yedek parça** ithalatı, ya da bir şeker fabrikasının makineleri. İkisine yetmez.',a=dict(**ODA,a=kisi(130,240,c='#33353d',ceket=1,t='sen'),b=kt(330,95,'ilaç, parça',170,60,'#f6d9cf'),c=kt(330,180,'şeker makinesi',170,60,'#dcefdf')),
   o=[['Bu yıl ilaç; fabrika gelecek yıl','Kimse ölmedi, trenler yürüdü. Ama şekere yine döviz gitti; gelecek yıl **aynı** masadaydın.'],['Fabrika; ilaç için takas ararım','Üç yıl sonra şeker içeride. Bu arada bazı ilaçlar **bulunmadı**. Kararın adı: bugünden ödenen yarın.']]),
  dict(z='Aynı hafta',b='İzmirli tüccarlar geldi: “Üzümümüz limanda çürüyor. Devlet fabrika kuracağına **bize** yol açsın.” Haklı bir yanları var.',a=dict(b=None,c=None,k=ob('kalabalik',340,240,n=5,w=26)),
   o=[['Özel sektöre kredi ve ihracat standardı veririm','İş Bankası ve İhracat Ofisi bunu denedi; sermaye **küçüktü**, büyük fabrikaya yetmedi.','son','Bir ayak'],['Önce devlet kurar, sonra bakarız','Kuruldu, çalıştı, işçi yetiştirdi. Zamanla zarar edenler de **kapatılamaz** oldu.','son','Öteki ayak']]),
  ex='Devletçilik bir inançtan çok bir **çare**ydi: dünya fiyatı, döviz ve sermaye aynı anda çökmüştü. İyi ve kötü yanları bugün de tartışılır.'),
 tani('Bugüne uzanan ip',
  q3('Bir ülkenin ihracatının **yarısı tek ülkeye**. 1936 Türkiye’si ya da bugünün bir başka ülkesi. En büyük risk?',dict(a=cb(150,60,'ötekiler','%49'),b=cb(330,62,'tek ülke','%51',c='#c8553d')),['O ülke seni sıkıştırabilir','Taşıma her yıl pahalılaşır','Mal yolda bozulur'],'Aile bütçesi gibi: tek işveren rahat eder, **iki** gelir güvenlidir.',['','Yakın bile olabilir.','Depo sorunu değil.']),
  q3('“1930’larda Türkiye **her şeyi** kendi yapıyordu” sözü ne kadar doğru?',dict(a=kt(125,130,'bez, şeker, kâğıt',190,70,'#dcefdf',z1=18),b=kt(355,130,'makine, petrol, lastik',190,70,'#f6d9cf',z1=18)),['Yarı yarıya','Tamamen doğru, hepsini','Yanlış, hiç fabrika yoktu'],'Un, şeker, bez: “**üç beyaz**”. Fabrikanın kendisi Sovyet ve İngiliz makinesiyle kuruldu. Bağımsızlık bir düğme değil, **basamak**.',['','Petrol ve makine hep ithaldi.','Nazilli’yi gördün.'])),tag='Öğren')

# ───────── tartışma
neden=D('neden','Kim yaptı?',9,
 B('kartlar','Beş şüpheli, beş savcı',
  F('**Keynes**, 1936: insanlar harcamayı kesince ekonomi kendi kendine düzelmez, dipte **kalabilir**. O zaman devlet harcamalı. “Uzun vadede hepimiz ölüyüz.”','keynes','Talep çöktü','Keynesçiler'),
  F('**Friedman ve Schwartz**, 1963: para miktarı üçte bir azaldı, merkez bankası **seyretti**. Sıradan bir durgunluğu buhran yapan budur. Bernanke’nin özür dilediği kişi.','friedman','Para öldürüldü','Parasalcılar'),
  ZZ('Altın yaydı','**Eichengreen, Temin**: kriz altın bağıyla bulaştı. Hangi ülke ne kadar geç bıraktıysa o kadar çok acı çekti. Bugün en çok destek gören açıklamalardan.',i='altın zinciri',a=ob('halka',160,140,w=36,c='#d4a017'),b=ob('halka',220,140,w=36,c='#d4a017'),c=ob('halka',280,140,w=36,c='#d4a017')),
  ZZ('Balon şişti','**Hayek ve Avusturya okulu**: asıl hata 1920’lerdeki ucuz para. Yanlış yatırımlar temizlenmeli, kurtarma iyileşmeyi geciktirir. Eleştirenler: “temizlik” dört kişiden birini işsiz bıraktı.',i='ucuz para',a=ob('daire',240,130,w=56,c='#d9604a'),b=ob('cizgi',240,186,x2=240,y2=236,c='#6b645c',w=3)),
  ZZ('Borç ağırlaştı','**Irving Fisher**: borsada her şeyini kaybeden iktisatçı. Çöküşten bir hafta önce “hisseler kalıcı yüksek bir platoya ulaştı” demişti. 1933’te **borç–deflasyon** sarmalını yazdı; ölünce değeri anlaşıldı.',i='yanılıp öğrenen',a=cb(150,80,'fiyat','↓',c='#8a9aba'),b=cb(330,160,'borcun ağırlığı','↑',c='#c8553d')),b='Hepsi aynı cesede bakıyor. Çoğu bugün **birkaçını birden** kabul ediyor.'),
 fms('Bu cümleyi kim söylerdi?','Bugünkü bir krizde televizyonda konuşan üç iktisatçı.',[('k','Harcayın (Keynesçi)'),('p','Parayı bollaştırın (parasalcı)'),('h','Karışmayın (Avusturya)')],
  ('🏗️','“Köprü yapın, okul onarın, işçi parasını harcasın.”','k','Zincirin **başına** dokunmak istiyor.','Kim müşteri olacak?'),
  ('🏦','“Faizi indirin, bankalara sınırsız nakit verin; bütçeye dokunmayın.”','p','Damardaki **kanı** artırmak istiyor.','Hangi kurumu çağırıyor?'),
  ('✂️','“Batan batsın; kurtarırsanız bir sonrakini büyütürsünüz.”','h','**Ahlaki tehlike**: kurtarılacağını bilen, daha çok risk alır.','Neden korkuyor?'),
  ('📻','“Halk fiyatların düşeceğini sanıyor; önce bu beklentiyi kırın.”','p','Fisher de imzalardı. Roosevelt’in radyosu biraz da buydu.','Beklenti neyle değişir?')),
 A('Neden önemli?',
  T('2008’de merkez bankasının başında Buhran’ı **araştırmış** biri vardı: Bernanke. 2020’de hükümetler işsize doğrudan para yolladı. Buhran olmadı; ama 2021’de **enflasyon** geldi. Her ilacın yan etkisi var.',a=cb(130,170,'1933','%25',c='#c8553d'),b=cb(240,70,'2009','%10',c='#e0a030'),c=cb(350,100,'nisan 2020','%15 → 1 yılda %6',c='#8a9aba'))),
 tani('Savcı sensin',
  q3('Aynı veriye bakan iki iktisatçı zıt şey söylüyor. En **dürüst** cümle hangisi?',dict(**ODA,a=kisi(150,240,c='#33353d'),b=kisi(330,240,c='#5a4a6a')),['“Şunu açıklar, bunu açıklamaz.”','“Tarih beni tümüyle haklı çıkardı.”','“Öteki satın alınmış.”'],'Buhran bir kez yaşandı; **deney** tekrarlanamaz. O yüzden ülkeleri karşılaştırırlar: kim ne zaman altını bıraktı?',['','Seksen yıldır herkes öyle diyor.','Bu, tartışmayı bitirir ama soruyu değil.']),
  q3('Fisher çöküşten önce yanıldı, servetini kaybetti; sonra en iyi açıklamalardan birini yazdı. Bundan ne öğrenilir?',dict(a=kt(125,130,'1929: “plato”',180,80,'#f6d9cf',z1=20),b=kt(355,130,'1933: sarmal',180,80,'#dcefdf',z1=20)),['Uzman da yanılır','İktisat hiçbir işe yaramaz','Borsa aslında kolaydır'],'Tahmin ile **açıklama** ayrı işlerdir. Doktor ne zaman hasta olacağını bilemez, ama neden olduğunu anlatır.',['','Mevduat sigortası onlardan çıktı.','Yale profesörünü batırdı.'])),tag='Öğren')

# ───────── bugün
bugun=D('bugun','Telefonda banka kuyruğu',9,
 B('zaman','Kuyruk hızlandı',
  F('15 Eylül 2008. 158 yıllık **Lehman Brothers** battı. Kuyruk kapıda değildi: bankalar **birbirine** borç vermeyi kesti. Görünmez koşu, 1931’den hızlı yayıldı.','lehman','2008'),
  F('9 Mart 2023, Kaliforniya. Silicon Valley Bank zarar açıkladı. Girişimciler sohbet gruplarında yazdı: “Paranızı çekin.” **Bir günde 42 milyar dolar**, telefondan. 1930’da haftalar süren koşu, on saat.','svb','2023'),
  ZZ('Neden battı?','Parayı uzun vadeli devlet tahviline yatırmıştı. Faizler artınca tahviller **ucuzladı**; satınca zarar yazdı. Ve mevduatın onda dokuzu sigorta sınırının **üstündeydi**: herkesin koşmak için nedeni vardı.',a=cb(150,17,'sigortalı','%10',c='#5fb36a'),b=cb(330,160,'sınır üstü','%90',c='#c8553d')),
  ZZ('Pazar gecesi','Devlet üç gün sonra **bütün** mevduatı güvenceye aldığını duyurdu. Koşu durdu. Banka kurtarılmadı, ortakları her şeyi kaybetti; mudiler kurtarıldı.',a=kt(125,130,'mudi ✓',170,80,'#dcefdf',z1=26),b=kt(355,130,'ortak ✗',170,80,'#f6d9cf',z1=26))),
 A('Senin güvencen',
  T('Türkiye’de 1 Ocak 2027’den itibaren kişi ve banka başına **1.600.000 lira** TMSF güvencesinde. Aynı bankadaki hesapların **toplanır**; eşinin hesabı ayrıdır. Faiz dahil hesaplanır.',a=cb(150,120,'güvence','1,6 mn ₺',c='#5fb36a'),b=cb(330,165,'2,2 mn yatıran','0,6 mn açıkta',c='#c8553d')),
  T('Güvence dışında: hisse, fon, kripto, altın **sertifikası**, “yüksek kâr payı” veren şirketler. Bunlar batınca devlet ödemez. Kötüdür demek değil; **başka** bir şeydir demek.',yeni=1,a=kt(125,130,'vadeli, vadesiz,\nkatılma hesabı',200,90,'#dcefdf',z1=18),b=kt(355,130,'hisse, kripto,\nşirkete borç',200,90,'#f6d9cf',z1=18))),
 fms('Güvencede mi?','Banka ya da kurum yarın batsa, 1,6 milyona kadar TMSF öder mi?',[('e','Öder'),('h','Ödemez')],
  ('💵','Bankadaki dolar hesabım','e','Döviz mevduatı da kapsamda; ödeme **lira** olarak, o günkü kurdan yapılır.','Mevduat mı, değil mi?'),
  ('🪙','Kripto borsasındaki param','h','Banka değil. Borsa batarsa alacaklılar sırasına girersin.','Kim lisansladı?'),
  ('📈','Bankadan aldığım yatırım fonu','h','Fon sana aittir, bankanın batması onu **yok etmez**; ama değeri düşerse kimse tamamlamaz.','Düşerse fark kimin?'),
  ('🏠','Yüzde 60 kâr payı veren inşaat şirketine “emanetim”','h','Buna mevduat toplama bile denemez. 1930’un ve 1982’nin **banker** hikâyesi.','İzni var mı?')),
 karar('Cuma akşamı mesaj',
  dict(z='21.40, aile grubu',b='“Çok acil!! X Bankası pazartesi kapanıyormuş, **herkes çeksin**, bakanlıktan arkadaş söyledi.” 400 bin liran orada.',a=dict(**ODA,a=kisi(130,240,c='#4a6a8a',yuz='saskin',t='sen'),b=ob('balon',320,110,t='Herkes çeksin!!')),
   o=[['Tutar sınırın altında; kaynağı sorarım','Kaynak “teyzemin komşusu” çıktı. Sen 1,6 milyonun altındasın: **koşmak için nedenin yok**. 1934’ten beri işin sırrı bu.'],['Hemen EFT yapar, mesajı iletirim','Üç yüz kişi seni gördü. Yalan haber yaymak suç; doğru bankayı bile **sen** batırabilirdin.']]),
  dict(z='Aynı mesaj, başka cüzdan',b='Bu kez evini sattın: aynı bankada **3 milyon** var. Söylenti yok, her şey sakin.',a=dict(b=kt(330,130,'3.000.000 ₺',180,80,'#fff1cc',z1=24)),
   o=[['Sakin günde iki bankaya bölerim','Panikte değil, **çay içerken**. İki banka, her biri 1,5: tamamı güvencede.','son','Kuyruk yok'],['Banka büyük, bir şey olmaz','Muhtemelen olmaz. Lehman için de öyle denmişti; 158 yaşındaydı.','son','Muhtemelen']]),
  ex='Buhranın bir cümlelik özeti: iyi düzen, insanın **korkaklığını** yok etmez; korkaklığı **gereksiz** kılar.'),tag='Yap')

sinav=D('sinav','Bir yıl, bir kasaba',9,
 dict(t='bhhalka',h='Belediye başkanısın',tur=[dict(b='Fabrika kapandı. İnsanlar kaybettikleri gelirin **üçte ikisini** kısıyor. İlk kesinti 100. Toplam kayıp **180’i** geçmesin; en az kaç destek gerekir?',pay=0.6667,hedef=180,**{'is':'destek'},ex='Erken gelen az destek, geç gelen çok destekten **ucuzdur**: zincir uzamadan kesersin.')]),
 fms('Doğru mu, efsane mi?','Altı cümle, bütün kurs.',[('d','Doğru'),('e','Efsane')],
  ('🪟','Borsacılar pencerelerden yağmur gibi atladı','e','O haftalarda intihar **artmadı**. Asıl artış işsizliğin dibinde, 1932’de.','Gazete fıkralarını hatırla.'),
  ('🏦','Sağlam bir banka da batabilir','d','Herkes aynı gün gelirse evet: para **borçta**.','Kasada ne kadar vardı?'),
  ('📉','Fiyat düşüşü herkesin işine yarar','e','Borçlunun borcu ağırlaşır, müşteri bekler, fabrika kapanır.','Çiftçi kaç kile satacaktı?'),
  ('🥇','Altını erken bırakan ülkeler erken toparlandı','d','Britanya, Japonya, İskandinavya. Fransa **1936’yı** bekledi.','Kim ne zaman çıktı?'),
  ('🇩🇪','Hitler’i 1923 enflasyonu iktidara getirdi','e','1928’de oyu %2,6. Sıçrama **1930–32 işsizliğinde**.','Arada kaç sakin yıl vardı?'),
  ('🎲','Monopoly’yi bir kadın, rantı eleştirmek için tasarladı','d','Elizabeth Magie, 1904.','500 doları kim almıştı?')),
 dict(t='bhsepet',h='Son hesap',tur=[dict(b='1932. Maaşın 100 dolardan **85’e** indi. Sepetine bak: gerçekte yoksullaştın mı?',y0='1929',y1='1932',mal=[['Kira',1,30,24],['Gıda',1,36,25],['Kömür, gaz',1,14,12],['Giyim',1,20,15]],ex='Sepet **%24** ucuzladı, maaş %15 düştü: çalışabildiğin sürece biraz **zenginleştin**. Buhran, işi olanla olmayanı iki ayrı ülkeye ayırdı.')]),
 karar('Kendi buhranın',
  dict(z='Bugün, evinde',b='Elinde 120 bin lira var. Kredi kartı borcun 40 bin. İşin güvenli **görünüyor**. Arkadaşın: “Kaldıraçlı işlem aç, ikiye katla.”',a=dict(**ODA,a=kisi(130,240,c='#4a6a8a',t='sen'),b=kisi(330,240,c='#5a4a6a',yuz='mutlu'),c=ob('balon',330,80,t='İkiye katla!')),
   o=[['Borcu kapatır, kalanı kenara koyarım','Yıllık faizi yüksek borcu kapatmak, **garantili** en iyi yatırımdır. Kalan 80 bin: iki üç aylık gider.'],['Dener, sonra kapatırım','%8 ters gitti, kapandı. Borç duruyor, 120 bin yok. 1929’un telefonu artık **bildirim** olarak geliyor.']]),
  dict(z='Altı ay sonra',b='İş yerin küçülüyor, üç ay maaşsızsın. Borsa da yüzde otuz düşmüş.',a=dict(b=None,c=None),
   o=[['Kenardaki parayla beklerim','Dipte **satmak** zorunda kalmadın. Buhranda ayakta kalanların ortak yanı: sabır değil, **üç aylık gider**.','son','Yıkılmadın'],['Hisselerimi dipte satarım','Bir yıl sonra eski yerine döndü; sen yoktun.','son','Zorunlu satış']]),
  ex='1929’un dersi “borsadan uzak dur” değil: **zorunda kalma**. Zorunda kalmayanı hiçbir kriz dipte yakalamaz.'),tag='Yap')
REV=[dict(k='Çarpan',v='Bir kişinin gideri ötekinin geliridir: 100’lük kesinti kasabada katlanarak büyür.'),dict(k='Tasarruf tuzağı',v='Herkes aynı anda kısarsa herkesin geliri düşer.'),dict(k='Smoot–Hawley',v='1930 gümrük yasası; misilleme geldi, dünya ticareti üçte bire indi.'),dict(k='Creditanstalt, 1931',v='Viyana’da batan banka krizi Avrupa’ya yaydı.'),dict(k='1937 hatası',v='Destek erken kesildi, işsizlik yeniden arttı.'),dict(k='Enflasyon nasıl ölçülür?',v='Aynı sepetin iki yıldaki fişini karşılaştırarak.'),dict(k='TMSF sınırı, 2027',v='Kişi ve banka başına 1.600.000 TL; aynı bankadaki hesaplar toplanır.'),dict(k='Kliring',v='İki ülkenin parasız, defterle ticareti; Türkiye 1930’larda çok kullandı.')]
