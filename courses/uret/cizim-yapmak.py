"""Çizim yapmak: görmeyi, ölçmeyi, hacmi, ışığı ve canlıları çizmeyi parmakla ölçülen alıştırmalarla öğretir; her ders kâğıtta biter."""
from ortak import *
F=FF('ciz-')
def fig(ad,x=240,y=145,/,**k): return ob('rzfig',x,y,ad=ad,**k)
def rs(n,w=380,**k): return dict(k='resim',x=240,y=145,n='ciz-'+n,w=w,cer=1,**k)
def kagit(*b): return A('Kâğıtta',*b)
KG=dict(zf=ob('fon',240,145,z=-9,c='#fffaf0'))

# ───────── 1
basla=D('basla','“Ben çizemem”',9,
 A('El değil, göz',
  T('Çoğu insan on yaşında çizmeyi bırakır: “**Ben çizemem**.” Oysa adını yazabilen herkesin eli çizmeye yeter. Eksik olan elde değil, **bakışta**.',a=kisi(120,240,yuz='uzgun'),b=ob('belge',330,140,w=150,h=130)),
  T('Soldaki gözü herkes çizer: bir badem, bir yuvarlak, beş kirpik. Bu bir göz değil, göz **sembolü**. Beynin “göz” sözcüğünü resme çevirmiş, bakmaya gerek duymamış.',yeni=1,**KG,a=fig('gozs',130,140,b=170,vur=0),b=yazi(130,250,'sembol',17)),
  T('Sağdaki, bakarak çizilmiş göz. Göz kapağı irisin tepesini **örter**, köşeler aynı hizada değildir, kirpikler tek tek görünmez. Bu kursta sembolü bırakıp gördüğünü çizmeyi öğreneceksin.',b=yazi(130,250,'sembol',17),c=fig('goz',350,140,b=180,vur=0),d=yazi(350,250,'görülen',17))),
 dict(t='rzdefter',h='İlk çizimin',b='Hiçbir yere bakmadan, ezberden bir **kahve fincanı** çiz. Güzel olması gerekmiyor; bunu saklayıp son derste karşına çıkaracağım.',en=3,sakla='ilk',ex='Beğenmesen de silme. İlerlemeyi görmenin tek yolu, başladığın yeri **bilmek**.'),
 A('Fincanın sırrı',
  T('Büyük olasılıkla böyle bir şey çizdin: üstü düz, altı düz bir kutu, yanında bir “D”. Hiç kimse fincanı böyle **görmez**; bu, fincan hakkında **bildiklerimiz**.',**KG,a=fig('ezber',240,140,b=220,vur=0)),
  F('Gerçeği bu: ağız **yayvan bir elips**, taban düz değil **kavisli**, kulp gövdeye eğik giriyor. Bilgi “yuvarlak ağız, düz masa” der; göz başka bir şey görür.','fincan')),
 B('kartlar','Üç bahane',
  F('“Yeteneğim yok.” 17 bin yıl önce mağarada, yağ lambasının ışığında böyle çizenler okula gitmedi. **Baktılar**, defalarca çizdiler.','magara','Yetenek','bahane 1'),
  ZZ('Düz çizgi','“Düz çizgi bile çekemem.” Ustalar da cetvelsiz dümdüz çekmez. İyi çizgi **kararlı** çizgidir, düz çizgi değil.',i='bahane 2',**KG,a=ob('rzfig',240,140,ad='ev',b=210,vur=0)),
  F('“Hayalimden çizemiyorum.” Dürer bu tavşanı 1502’de **karşısına koyup** çizdi. Hayalden çizmek, binlerce kez bakarak çizenlerin hafızasıdır.','tavsan','Hayal','bahane 3')),
 tani('Bilmek mi, görmek mi?',
  q3('Arkadaşın yandan görünen bir masayı çizdi: üstü tam **dikdörtgen**, dört bacağı aynı hizada. Ne olmuş?',dict(**KG,a=kt(240,110,'',220,70,'#e2c99a'),b=ob('cizgi',140,145,x2=140,y2=235,c='#5a3d26',w=6),c=ob('cizgi',200,145,x2=200,y2=235,c='#5a3d26',w=6),d=ob('cizgi',280,145,x2=280,y2=235,c='#5a3d26',w=6),e=ob('cizgi',340,145,x2=340,y2=235,c='#5a3d26',w=6)),['Masayı bildiği gibi çizmiş','Cetvel kullanmamış','Kalemi çok sert tutmuş'],'“Masa dikdörtgendir, dört bacağı vardır” doğru bir **bilgi**. Ama oturduğun yerden o dikdörtgen yassılır, arka bacaklar daha yukarıda durur.',['','Düzgünlük sorun değil.','Çizgi kalitesi de sorun değil.']),
  q3('Hangisi seni bir haftada en çok geliştirir?',dict(**KG,a=kisi(150,240),b=ob('belge',330,140,w=130,h=120)),['Her gün bir eşyaya bakıp çizmek','Bir haftalık kurs videosu izlemek','Yalnız güzel çıkanları saklamak'],'Çizim, **bakma alışkanlığıdır**. On dakikalık bakış, bir saatlik videodan çok şey öğretir.',['','İzleyerek yüzme de öğrenilmez.','Kötü çizim en iyi öğretmendir.'])),tag='Öğren')

# ───────── 2
alet=D('alet','Masanda ne olsun?',8,
 B('kartlar','Dört eşya yeter',
  F('Üstünde **HB** yazar. H sert (hard), B koyu (black) demek. Sert uç ince ve **açık**, yumuşak uç kalın ve **koyu** iz bırakır. Başlamak için HB, 2B ve 6B yeter.','kalem','Kalem','iz'),
  ZZ('Kâğıt','Fotokopi kâğıdı alıştırma için kusursuz: ucuz olduğu için **korkmazsın**. Defter alacaksan çok pürüzsüz olmasın; kalem dişe tutunur.',i='yüzey',a=ob('belge',180,150,w=120,h=150),b=ob('belge',220,140,w=120,h=150),c=ob('belge',260,130,w=120,h=150)),
  F('**Hamur silgi** sürtmez, bastırınca tozu üstüne alır. Bununla silinmez, **açılır**: gölgenin içinden ışık çekersin.','silgi','Silgi','ışık'),
  F('Yanmış asma dalı: **kömür**. Büyük, hızlı, koyu. Ayrıntıya izin vermediği için bütünü görmeyi öğretir. İkinci ayın alışverişi.','komur','Kömür','ileride')),
 B('adim','Eline kalem al, dene',
  T('Bir kâğıt ve bir kalem al. Üç adımda **iki ayrı tutuşu** deneyeceksin. Yazı tutuşu harf için iyidir, uzun çizgi için değil.',a=dict(k='rztutus',x=250,y=150,mod='yaz')),
  ZZ('Yazar gibi tut','Parmakların uca çok yakın: **3 santim** kadar. Kâğıda soldan sağa, sayfa boyu bir çizgi çek.',a=dict(k='rztutus',x=250,y=150,mod='yaz')),
  ZZ('Geriye kay','Parmaklarını uçtan **8 santim** geriye al. Kalemi kâğıda doğru yatır. Sıkma: biri çekse elinden kaysın.',a=dict(k='rztutus',x=250,y=150,mod='ciz')),
  ZZ('Aynı çizgiyi yine çek','Bu kez parmaklarını **oynatma**; kolunu kaydır. İki çizgini karşılaştır: ilki kesik kesik yaydır, ikincisi daha açık renkli ama tek hareket.',a=dict(k='rzcizgi2',x=240,y=145)),giris=1),
 dict(t='rzkol',h='Çizgiyi hangi eklem çeker?',b='Kendi koluna **yukarıdan** bakıyorsun. Dört ekleme sırayla dokun: hangisi ne kadar uzun çizgi çekiyor?',tur=[
  dict(b='Bir portrede **göz kapağının** ince kıvrımı. Hangi eklem?',e=['parmak'],ex='Küçük ve dikkatli iş **parmağındır**. Yazı tutuşuna da yalnız burada dönersin.'),
  dict(b='Büyük bir kâğıtta, boydan boya **ufuk çizgisi**. Hangi eklem?',e=['omuz'],ex='**Omuzdan** çek: parmak ve bilek kilitli, bütün kol birlikte. Elini masadan hafifçe kaldır.'),
  dict(b='Portrenin **baş yuvarlağı**, bir tabak kadar. Hangi eklem?',e=['dirsek','omuz'],ex='**Dirsek** ya da omuz. Bilekle denersen yuvarlak küçülür ve yamulur.')]),
 A('Kâğıt nasıl dursun?',
  T('Kâğıt masada yatıksa üst kenarı gözünden uzaktadır ve sana **kısa** görünür. Farkında olmadan uzatırsın: çizdiğin daire, kâğıdı kaldırınca **yumurta** çıkar.',a=dict(k='rzegim',x=230,y=145,mod='yatik')),
  T('Çaresi: altına kalın bir kitap koy. Kâğıt gözüne dik bakınca iki ucu eşit uzakta olur, daire **daire** kalır. Şimdi yap: bir daire çiz, kâğıdı kaldır, karşıdan bak.',yeni=1,a=dict(k='rzegim',x=230,y=145,mod='dik'))),
 fms('Hangi kalem?','Elinde üç kalem var. İşi doğru kaleme ver.',[('h','2H: sert, açık'),('m','HB: orta'),('b','6B: yumuşak, koyu')],
  ('📐','Sonradan silinecek ilk yardım çizgileri','h','İz açık kalır. **Bastırma**: sert uç kâğıdı çizer, silsen de oluk kalır.','Hangisi en az görünür?'),
  ('🌑','Masanın altındaki en karanlık köşe','b','Sert kalemle ne kadar bassan da siyah olmaz, yalnız **parlar**.','Hangisi en koyu?'),
  ('✍️','Defterde günlük eskiz','m','İkisine de yeter. Tek kalem taşıyacaksan bu.','Her işe orta.'),
  ('🧶','Yünlü kazağın kalın, yumuşak gölgesi','b','Kalemi yan yatırınca uç **fırça** olur.','Kalın iz kimden?')),
 kagit(T('**Ton merdiveni.** Beş kutu çiz. İlkini boş bırak, sonuncuyu kalemin en koyusuyla doldur, aradaki üçünü eşit adımlarla koyult. Tarama dersinde lazım olacak; sakla.',**{f'k{i}':kt(100+i*70,140,'',64,90,c,cc='#8a7a62') for i,c in enumerate(['#f4f0e8','#cfcac0','#98938a','#5f5b55','#2a2826'])})),tag='Öğren')

# ───────── 3
cizgi=D('cizgi','Kararlı çizgi',10,
 A('Havada prova',
  T('Acemi çizgi tüylüdür: korkuyla atılmış yirmi küçük çizik. Usta çizgi **tek**: başlar, gider, biter.',a=ob('cizgi',70,90,x2=400,y2=84,c='#8a7a62',w=2),b=ob('cizgi',80,94,x2=250,y2=82,c='#8a7a62',w=2),c=ob('cizgi',210,82,x2=410,y2=92,c='#8a7a62',w=2),d=ob('cizgi',150,96,x2=330,y2=80,c='#8a7a62',w=2),e=ob('cizgi',70,200,x2=410,y2=200,c='#2a2826',w=5),f=yazi(240,122,'korkak',17,K),g=yazi(240,236,'kararlı',17,Yy)),
  T('Sırrı üç adım. Bir: iki nokta koy. İki: kalemi **değdirmeden** arada iki kez gidip gel. Üç: gözünü kaleme değil, **varacağın noktaya** dik ve bir seferde çek.',yeni=1,a=ob('daire',80,180,w=8,c=OR),b=ob('daire',400,110,w=8,c=OR),c=ob('cizgi',80,168,x2=400,y2=98,c='#c8b89a',w=3,dash=1),d=yazi(240,215,'önce havada, sonra kâğıtta',18)),
  T('Yavaşlık titretir, hız düzeltir. Bisiklet gibi: **durunca** düşersin. Biraz yamuk ama tek çizgi, dümdüz ama kırk parçalı çizgiden iyidir.',yeni=1,a=ob('rzfig',240,90,ad='titrek',b=380,vur=0),b=yazi(240,130,'yavaş',17,K),c=ob('cizgi',60,190,x2=420,y2=184,c='#2a2826',w=5),d=yazi(240,222,'hızlı',17,Yy))),
 dict(t='rzcizgi',h='El ısıtma',tur=[
  dict(b='Turuncu noktaları **tek çizgide** birleştir. Beş çizgi. Ekranda parmağın, kâğıtta kolun: aynı prova.',tip='duz',esik=5,is_=['L 15,20 180,20','L 20,50 185,72','L 180,95 20,110','L 25,185 80,130','L 120,185 180,125'],ex='Yeşil çizgi hedefti. Kâğıtta aynısını her gün **yirmi kez** yap: bir hafta sonra elin noktaya kendisi gider.'),
  dict(b='Şimdi **kavis**: dört noktadan tek seferde, akarak geç. Köşe yapma.',tip='egri',esik=7,is_=['15,60 70,20 130,20 185,60','15,120 70,90 130,130 185,100','20,185 60,140 140,140 180,185'],ex='Kavis bir **yön değiştirme** değil, sürekli dönüştür. Önce havada dön, el ritmi bulunca indir.'),
  dict(b='**Elips**: kesik kutunun dört kenarına değen, uçları yuvarlak bir halka. Bir tur, istersen iki tur dön.',tip='elips',esik=8,is_=['E 50 50 38 36','E 145 50 45 18','E 50 145 18 42','E 145 145 42 30'],ex='Fincan ağzı, tekerlek, tabak, göz bebeği: çizimin yarısı elipstir. **Sekizinci** derste geri gelecek.')]),
 B('kartlar','Çizginin sesi',
  ZZ('Kalın ve ince','Yakındaki, ağır olan, gölgede kalan kenar **kalın**; uzaktaki ve ışığa bakan **ince**. Tek kalemle derinlik.',i='ağırlık',a=ob('cizgi',70,100,x2=410,y2=100,c='#2a2826',w=10),b=ob('cizgi',70,180,x2=410,y2=180,c='#2a2826',w=2)),
  ZZ('Kaybolan çizgi','Işık vuran kenarı **çizme**. Göz boşluğu tamamlar; çizilmeyen çizgi en çok ışık veren çizgidir.',i='susmak',**KG,a=ob('halka',240,140,w=70,h=4,c='#2a2826'),b=ob('daire',190,92,w=36,c='#fffaf0')),
  F('Rembrandt’ın birkaç dakikalık mürekkep eskizi. Kalın, ince, kuru, yarım… Hiçbir figür **tamamlanmamış**, hepsi orada.','eskiz','Hepsi bir arada','usta')),
 kagit(T('Bir sayfayı doldur: yirmi düz, yirmi kavis, yirmi elips. Güzel değil, **kararlı** olsun. Çizime oturduğun her gün ilk iki dakika bunu yap: sporcunun ısınması gibi.',a=ob('rzsayfa',225,145,ad='isinma'))),tag='Yap')

# ───────── 4
YUZ=['120,10 85,25 72,50 70,72 64,82 50,104 46,112 58,118 60,124 50,132 52,140 60,144 54,152 58,162 70,172 90,174 112,168','120,10 155,20 172,60 165,110 150,140 148,184','L 78,84 96,80','80,91 88,87 95,91','126,84 138,78 146,90 140,108 128,112']
ters=D('ters','Ters çevir, gör',9,
 A('İçindeki sesi susturmak',
  T('Bir yüze bakarken içinden bir ses konuşur: “burun, göz, ağız”. Ve elin **sembolleri** çizer. O sesi susturmanın en kolay yolu: resmi **ters çevirmek**.',**KG,a=fig('goz',130,140,b=160,vur=0),b=fig('goz',350,140,b=160,vur=0,r=180)),
  T('Baş aşağı bir burun, burun değildir; bir kavis, bir çıkıntı, bir boşluktur. Çizim öğretmeni **Betty Edwards** 1979’da bunu derse çevirdi: öğrencileri bir öğleden sonrada yıllarını atladı.',yeni=1,**KG,a=yazi(240,90,'burun? ağız?',26,K),b=yazi(240,150,'→ kavis, çıkıntı, boşluk',24,Yy)),
  T('Çizerken içinden şunu söyle: “Bu çizgi **nereye** eğiliyor? Yanındaki çizgiye ne kadar **uzak**? Nerede dönüyor?” Ne çizdiğini tahmin etmeye çalışma.')),
 dict(t='rzkopya',h='Baş aşağı',tur=[
  dict(b='Örneğe bak, alttaki kâğıda **aynısını** çiz. Yeri ve büyüklüğü önemsiz, oranı önemli.',ters=1,esik=76,yol=['E 88 55 55 14','L 33,56 42,150','L 143,56 134,150','42,150 60,160 88,164 116,160 134,150','141,76 164,72 178,92 170,116 138,126'],ex='Telefonu çevir: bir **fincan**. Bildiğin fincanı değil, gördüğün çizgileri çizdin; ilk dersteki kutudan çok daha doğru.'),
  dict(b='Bu daha uzun. Nereden başlarsan başla, **komşu çizgiye** bakarak ilerle.',ters=1,esik=77,yol=YUZ,ex='Çevir: bir **profil**. Yüzünü düz çizmeye kalksan burnu, dudağı ayrı ayrı “yazacaktın”. Ters olunca yalnız eğrileri izledin.')]),
 tani('Ses susunca',
  q3('Ters çizerken bir an “ha, bu bir **kulak**” dedin. Ne olur?',dict(**KG,a=fig('goz',240,140,b=190,vur=0,r=180)),['Kulak sembolünü çizmeye başlarsın','Daha doğru çizersin','Hiçbir şey değişmez'],'Adını koyduğun anda gözün **işi bırakır**. Yeniden “eğri, köşe, aralık” diye konuş.',['','Çoğu kez tam orada bozulur.','Çizimin o parçasına bir daha bak.']),
  q3('Bu numarayı karşındaki **gerçek** bir sandalyede nasıl kullanırsın? Onu ters çeviremezsin.',dict(a=rs('sandalye',370)),['Aradaki boşlukları çizerim','Gözümü kapatıp hayalimden çizerim','Önce kâğıda adını yazarım'],'Boşluğun **adı yoktur**; beyin ona sembol uyduramaz. Altıncı dersin tamamı bu.',['','Bakmadan olmaz.','Ad koymak tam tersini yapar.'])),
 kagit(T('Telefonundan bir çizgi resim ya da bir karikatür aç, ekranı **ters** tut, yirmi dakika ayır, kopyala. Bitmeden çevirme. Çevirdiğin an, bu kursun ilk ödülü.',a=ob('rzsayfa',225,145,ad='fincan',r2=180))),tag='Yap')

# ───────── 5
olcme=D('olcme','Kalemle ölçmek',11,
 B('adim','Kolunu uzat, bir gözünü kapat',
  T('Ressamların kalemi yüzlerine tutup tek gözle bakması poz değil, **cetveldir**. Ölçülen şey santim değil: bir şeyin ötekine **oranı**.',a=kisi(120,240,el=1),b=ob('cizgi',152,86,x2=152,y2=130,c='#e0a030',w=6),c=fig('fincan',370,170,b=150,vur=0)),
  ZZ('Kol dümdüz','Dirsek kilitli olsun. Kol bükülürse kalem göze yaklaşır, ölçü **değişir**. Her ölçümde aynı uzaklık.',a=kisi(120,240,el=1),b=ob('cizgi',152,86,x2=152,y2=130,c='#e0a030',w=6),c=ob('cizgi',152,100,x2=360,y2=100,c=OR,w=2,dash=1)),
  ZZ('En kısa kenarı al','Kalemin ucunu nesnenin sol kenarına, başparmağını sağ kenarına getir: bu **bir birim**.',**KG,a=fig('fincan',240,140,b=210,vur=0),b=ob('cizgi',173,250,x2=297,y2=250,c=OR,w=6),c=yazi(235,275,'1',20,OR)),
  ZZ('Boya kaç kez sığar?','Birimi dik çevir, say: “Boyu, eninin **bir katı**, biraz da fazlası.” İşte kâğıda geçireceğin tek bilgi. Kâğıtta hangi boyda çizersen çiz, bu değişmez.',**KG,a=fig('fincan',240,140,b=210,vur=0),b=ob('cizgi',330,82,x2=330,y2=206,c=OR,w=6),c=yazi(352,150,'1',20,OR)),
  ZZ('Açıyı saat gibi oku','Eğik bir kenarın üstüne kalemi yatır: yelkovan **kaçı** gösteriyor? “Kulp, bir buçukta.” Aynı açıyı kâğıda taşı.',**KG,a=ob('saat',240,140,w=90,n=1.5)),giris=1),
 dict(t='rzgoz',h='Göz ayarı',tur=[
  dict(tip='bol',b='Önce **bölmek**. Kırmızı uçtan başlayıp istenen yeri bul; dokun ve sürükle.',esik=4,ex='Göz “tam ortasını” değil, **iki yanın eşitliğini** görür. Yüzde 4’ün altı, bir karış çizgide yarım santim demek.'),
  dict(tip='aci',b='Şimdi **açı**. Sağdaki çizgiyi soldakiyle aynı eğime getir.',esik=5,ex='Beş derece, saatte **bir dakikadan** az. Eğik çizgileri doğru koyan, çizimin yarısını bitirmiştir.'),
  dict(tip='oran',b='Son olarak **oran**. Turuncu kutunun boyunu öyle çek ki soldakiyle aynı oranda olsun.',esik=8,ex='Yan yana iki şeyin **en–boy oranı** tutuyorsa, içindeki hatalar affedilir. Tutmuyorsa hiçbir ayrıntı kurtarmaz.')]),
 A('Izgara',
  F('Leonardo’nun 1480 dolayı çizimi: ressam bir **camın** arkasından bakıp gördüğünün üstünden geçiyor. Dürer aynı işi iplerden bir ızgarayla yaptı. Hile değil, **göz eğitimi**.','cihaz'),
  T('Fotoğrafın üstüne kareler çiz, kâğıda aynı sayıda kare. Artık koca bir kediyi değil, **tek karenin** içindeki bir kavisi çiziyorsun.',yeni=1,**KG,a=fig('kedi',240,140,b=220,vur=0),**{f'd{i}':ob('cizgi',130+i*55,30,x2=130+i*55,y2=250,c='#d59a5a',w=1.5) for i in range(5)},**{f'y{i}':ob('cizgi',130,30+i*55,x2=350,y2=30+i*55,c='#d59a5a',w=1.5) for i in range(5)})),
 dict(t='rzkopya',h='Kareden kareye',tur=[dict(b='Çizginin her kareye **nereden girip nereden çıktığına** bak. Önce büyük gövde.',izgara=1,esik=80,yol=['E 122 128 58 40','E 52 110 30 26','L 30,94 28,68 46,86','L 58,86 74,70 78,96','178,118 192,140 170,168 120,172 78,164 70,150'],ex='Bir **kedi**, dört elips ve iki üçgen. Izgarayı bir ay kullan, sonra çıkar: gözün kareleri kendisi görmeye başlar.')]),
 kagit(T('Bir su şişesi al, iki metre öteye koy. Kalemle ölç: eni boyuna **kaç kez** sığıyor? Kâğıda önce yalnız bu dikdörtgeni çiz, sonra şişeyi içine **yerleştir**.',a=kt(240,145,'',80,220,'#fffdf6'),b=yazi(240,275,'önce kutu, sonra şişe',17))),tag='Yap')

# ───────── 6
bosluk=D('bosluk','Olmayanı çizmek',8,
 A('Sandalyenin arasındaki şekiller',
  F('Şu sandalyelere bak. Bacakları, çubukları sayarsan başın döner. Şimdi **çubukların arasına** bak: her aralık, kenarları belli bir şekil. Hiçbirinin adı yok.','sandalye'),
  T('Buna **negatif boşluk** denir. Boşluğu doğru çizersen, çevresindeki sandalye kendiliğinden **doğru çıkar**. Hem de beynin araya girip “sandalye bacağı” sembolünü çizemez.',yeni=1,a=kt(240,140,'',200,200,'#4a4038'),b=kt(240,95,'',150,50,'#e08a3a'),c=kt(240,180,'',150,70,'#e08a3a'))),
 dict(t='rzkopya',h='Yalnız boşluklar',tur=[dict(b='Koyu olan sandalye. Sen yalnız **turuncu boşlukların** kenarını çiz; sandalyeye elleme.',dolu=1,esik=80,yol=['L 60,26 86,22 88,78 62,82 z','L 96,20 122,18 124,74 98,77 z','L 62,120 128,112 132,186 58,190 z','L 138,112 160,102 172,170 142,184 z'],sus=['L 50,14 52,192','L 52,14 132,8 136,190','L 50,100 134,92 168,82 172,178','L 50,112 136,104 170,92','L 90,14 94,96'],ex='Dört şekil çizdin, ortaya bir **sandalye** çıktı. Karmaşık şeylerde (bisiklet, ağaç dalı, kolunu beline koymuş biri) önce boşluğu ara.')]),
 B('kartlar','Boşluğun başka işleri',
  ZZ('Kolun arası','Elini beline koyan birinde kol ile gövde arasında bir **üçgen** oluşur. O üçgen doğruysa kol doğrudur.',i='beden',**KG,a=fig('bel',240,145,b=230,vur=0),b=ob('ok',400,90,x2=296,y2=122,w=4,t='boşluk')),
  ZZ('Harflerin arası','Tabelacılar harfi değil **aralarını** dengeler. İyi yazıda boşluklar aynı ağırlıktadır.',i='yazı',a=yazi(240,170,'AVLU',92)),
  F('Hokusai’nin dalgası: dalganın altındaki **boş gökyüzü** neredeyse ikinci bir dalga. Küçücük Fuji o boşluğun içine oturuyor.','dalga','Büyük dalga','resim')),
 tani('Boşluğa bak',
  q3('Bir bisikletin tekerlekleri çiziminde birbirine **fazla yakın** görünüyor. En hızlı kontrol hangisi?',dict(**KG,a=ob('halka',150,170,w=56,h=5,c='#2a2826'),b=ob('halka',300,170,w=56,h=5,c='#2a2826')),['Tekerlekler arasındaki boşluğa bakmak','Jant tellerini saymak','Renk vermek'],'O boşluğa bir tekerlek daha sığıyor mu? Gerçekte neredeyse **sığar**. Tek bakışta anlarsın.',['','Teller, yanlış yerdeki tekerleği düzeltmez.','Renk hatayı süsler.'])  ,
  q3('Çizdiğin fincanın **kulpu** bir türlü oturmuyor. Neresine bakarsın?',dict(a=rs('fincan',360)),['Kulpun içindeki deliğe','Fincanın içindeki kahveye','Masanın desenine'],'Deliğin şekli **ne**: yarım ay mı, damla mı, üst köşesi alt köşesinden geniş mi? Onu çiz, kulp çevresine kendisi yerleşir.',['','Kahve ağzın elipsini gösterir.','O arka plan.'])),
 kagit(T('Mutfaktan bir sandalye çek. Çevresine hayalî bir çerçeve çiz ve on dakika boyunca **yalnız boşlukları** boya. Sandalyeyi hiç çizme. Sayfaya uzaktan bak.',a=ob('rzsayfa',225,145,ad='sandbos'))),tag='Yap')

# ───────── 7
hacim=D('hacim','Dört cisim, bütün dünya',9,
 A('Kâğıt düz, dünya değil',
  T('Buraya kadar kenarları çizdin. Ama nesnenin **arkası** da var. Ressam Cézanne bir mektubunda yazdı: doğayı **silindir, küre, koni** olarak gör. Biz bir de kutu ekleyelim.',**KG,a=fig('cisimler',240,130,b=400,vur=0)),
  F('Yumurta: biraz uzamış bir **küre**. Kenarına değil, ışığın yüzeyde nasıl **döndüğüne** bak. Yirmisi de aynı cisim, yalnız açıları farklı.','yumurta')),
 B('soru','Bu nesne neyden yapılmış?',
  ZZ('Şişe','Kalın bir silindir, üstünde kısa bir **koni**, en üstte ince bir silindir. Üç cisim, bir eksen: hepsinin ortasından aynı dik çizgi geçer.',**KG,a=kt(240,200,'silindir',90,110,'#dfe8cf'),b=kt(240,120,'koni',60,44,'#f2ddd0'),c=kt(240,74,'',34,46,'#dcdfe6'),d=ob('cizgi',240,24,x2=240,y2=275,c=OR,w=2,dash=1)),
  ZZ('Araba','Büyük bir kutunun üstünde küçük bir **kutu**. Önce iki kutuyu çiz, köşeleri sonra yuvarla. Farla başlayan yamuk araba çizer.',**KG,a=kt(240,190,'kutu',300,70,'#dcdfe6'),b=kt(230,125,'kutu',160,60,'#f2ddd0'),c=ob('daire',140,228,w=26,c='#4a4038'),d=ob('daire',340,228,w=26,c='#4a4038')),
  ZZ('İnsan','Kafa bir yumurta, göğüs kafesi büyük bir **yumurta**, kalça bir kutu, kollar ve bacaklar ikişer silindir. On sekizinci derste.',**KG,a=fig('govde',240,145,b=240,vur=0)),
  ZZ('Ağaç','Gövde silindir, yaprak kümesi birkaç **küre**. “Yaprak” sözcüğünü unut: tek tek yaprak çizen, bütün ağacı kaçırır.',**KG,a=ob('agac',240,250,s=2))),
 fms('Hangi cisimle başlarsın?','Ayrıntıyı at, en büyük kütleyi bul.',[('k','Küre'),('s','Silindir'),('b','Kutu')],
  ('🍎','Elma','k','Tepesinde ve altında birer **çukur** olan küre.','Her yönden aynı.'),
  ('🥤','Karton bardak','s','Altı dar, kesik bir **koni** de denebilir.','Ağzı yuvarlak, yanı düz.'),
  ('📚','Üst üste kitaplar','b','Her kitap yassı bir **kutu**; hepsi ayrı yöne bakabilir.','Köşeleri var.'),
  ('🪵','Kütük','s','Kesik yüzü **elips** görünür.','Tekerlek gibi yuvarlanır.'),
  ('🏠','Ev','b','Çatısı, üstüne yatırılmış **üçgen** bir kutu.','Köşeleri var.'),
  ('🐻','Ayıcığın kafası','k','Burnu, üstüne konmuş **ikinci** küre.','Büyük kütle ne?')),
 kagit(T('Buzdolabını aç, beş şey seç. Her birini yalnız **kutu, küre, silindir** olarak, birer dakikada çiz. Etiket yok, yazı yok, gölge yok.',a=ob('rzsayfa',225,145,ad='cisimler'))),tag='Öğren')

# ───────── 8
elips=D('elips','Yatan daire',9,
 A('Bardağın ağzı ne şekil?',
  F('Tepeden bakarsan daire. Masadan bakarsan **elips**. Göz hizana kaldırırsan: düz bir **çizgi**. Bardak değişmedi, sen yer değiştirdin.','cam'),
  T('Kural: daire göz hizana yaklaştıkça **yassılır**, uzaklaştıkça açılır. Aynı bardakta taban, ağızdan daha aşağıdadır; o yüzden tabanın elipsi ağzınkinden **daha dolgundur**.',yeni=1,**KG,a=ob('cizgi',30,46,x2=450,y2=46,c='#7a94a6',w=2),b=yazi(400,36,'göz hizası',15,'#3f5a6a'),c=dict(k='rzfig',x=240,y=150,ad='bardak',b=230,vur=0)),
  T('En sık hata: ağız elips, **taban düz çizgi**. “Masa düz” dedi beyin. Taban da daire; o da elips görünür.',c=dict(k='rzfig',x=240,y=165,ad='duztaban',b=210,vur=0),d=ob('cizgi',165,232,x2=290,y2=232,c=K,w=6),e=ob('carpi',400,190,w=16))),
 dict(t='rzcizgi',h='Halka halka',tur=[
  dict(b='Dört **yatan** elips: raftaki kâseler. Yukarıdaki göz hizasına yakın: yassı; aşağı indikçe dolgun.',tip='elips',esik=8,is_=['E 100 20 60 5','E 100 58 60 11','E 100 108 60 18','E 100 168 60 25'],ex='Hepsi **aynı** tabak. Boyu değişmedi, yalnız gözden uzaklığı değişti. Rafı böyle çizince oda kendiliğinden derinleşir.'),
  dict(b='Tekerlekler: **dik** duran elipsler. Araba sana dönükse dar, yandansa geniş.',tip='elips',esik=8,is_=['E 30 50 10 40','E 90 50 24 40','E 160 50 38 40','E 60 150 16 40','E 140 150 30 40'],ex='Elipsin **uçları sivri değildir**. Badem çıkıyorsa yavaşla ve köşede dönmeye devam et.')]),
 B('adim','Bardağı kur',
  T('Bardak iki elips ve iki çizgiden ibaret. Sırası önemli.',**KG,a=fig('bardak',240,145,b=230,vur=0)),
  ZZ('Eksen','Ortadan dik bir çizgi. Sağ ve sol yarı buna göre **eş** olacak; kâğıdı ters çevirip kontrol et.',**KG,a=fig('bardak',240,145,b=230,adim=1)),
  ZZ('İki elips','Üstteki yassı, alttaki **biraz daha dolgun**. Arkada kalan yarıyı da çiz; cammış gibi.',**KG,a=fig('bardak',240,145,b=230,adim=2)),
  ZZ('Yanlar','Elipslerin **en geniş** yerlerinden iki çizgi in.',**KG,a=fig('bardak',240,145,b=230,adim=3)),
  ZZ('Sil','Tabanın arka yarısını hamur silgiyle **aç**. Ağzın kalınlığı için içine ince ikinci bir elips.',**KG,a=fig('bardak',240,145,b=230,adim=4)),giris=1),
 tani('Hangisi yanlış?',
  q3('Bir rafta üst üste üç kavanoz. Göz hizan **ortadakinin** hizasında. Üst rafta duranın **tabanı** nasıl görünür?',dict(**KG,a=ob('cizgi',40,145,x2=440,y2=145,c='#7a94a6',w=2),b=kt(240,70,'?',80,70,'#dcdfe6',z1=26),c=kt(240,145,'',80,50,'#dfe8cf'),d=kt(240,215,'',80,70,'#f2ddd0')),['Yukarı bombeli','Aşağı bombeli, alttaki kavanoz gibi','Her zaman dümdüz bir çizgi'],'Göz hizasının **üstünde** her şeyin altını görürsün: avize, üst dolap, minare şerefesi. Kavis ters döner.',['','Aşağıdaki kavanoz öyle.','Yalnız tam göz hizasında düzdür.']),
  q3('Çiziminde bardağın ağzı ile tabanı **aynı** elips. Göze neden yanlış geliyor?',dict(**KG,a=fig('bardak',240,145,b=220,vur=0)),['Taban daha dolgun olmalı','Taban ağızdan daha yassı olmalı','İkisi de tam daire olmalı'],'Fark küçüktür, ama göz onu **hisseder**: “bu bardak kayacak”.',['','Tam tersi.','Daire yalnız tam tepeden bakınca.'])),
 kagit(T('Bir bardağı yere, masaya ve raftaki göz hizana koy. Üçünü de aynı sayfada, alt alta çiz. **Tek bardak, üç elips**: perspektifi bir daha unutmazsın.',a=ob('rzsayfa',225,145,ad='raf'))),tag='Yap')

# ───────── 9
ufuk=D('ufuk','Ufuk senin gözündür',9,
 A('Nerede oturduğunu söyleyen çizgi',
  F('Raylar uzakta **birleşir**, yer ile gök bir çizgide buluşur: **ufuk**. O çizgi sabit değildir; senin **göz yüksekliğindir**. Çömelsen seninle iner, merdivene çıksan seninle çıkar.','ray'),
  T('Ayaktaki biri için ufuk 1,6 metrede. Yani düz bir yerde duran, **senin boyundaki herkesin** gözü ufuk çizgisindedir. Yakında olsun, yüz metre ötede olsun.',yeni=1,zf=ob('fon',240,145,z=-9,c='#cfe2ee'),zz=ob('zemin',240,150,z=-8,h=150,c='#c9bd9a'),u=ob('cizgi',0,150,x2=480,y2=150,c='#c8372d',w=2.5),a=ob('kisi',90,258,s=1.14,c='#3f6fa8',yuz='duz'),b=ob('kisi',240,212,s=.65,c='#a34a3a',yuz='duz'),c=ob('kisi',350,180,s=.32,c='#4f7a4a',yuz='duz')),
  T('Ayaklar yukarı çıkar, başlar **aynı hizada kalır**. Kalabalık çizen acemi, uzaktakileri küçültür ama başlarını da aşağı indirir: ortaya **cüceler** çıkar.')),
 dict(t='rzufuk',h='Aynı boyda üç kişi',tur=[
  dict(b='Üçü de ilk kişiyle **aynı boyda**. Ufuk onun neresinden geçiyor? Ötekilerin boyunu ona göre ayarla.',H=100,x0=70,y0=250,h0=170,ki=[[250,190],[350,140],[430,220]],ex='Ufuk ilk kişiyi **gözünden** kesiyorsa herkesi gözünden keser. Cetvele gerek yok, tek çizgi yeter.'),
  dict(b='Bu kez **çömelmiş** çiziyorsun: ufuk ilk kişinin dizinden geçiyor. Kural değişmedi.',H=200,x0=80,y0=250,h0=190,ki=[[240,225],[340,212],[430,238]],ex='Alçaktan bakınca herkes **anıt** gibi yükselir. Film afişlerinin kahramanı hep bu açıdan çekilir.')]),
 tani('Ufku oku',
  q3('Bir fotoğrafta ufuk, oradaki **üçüncü kat penceresinin** hizasında. Fotoğrafçı nerede?',dict(zf=ob('fon',240,145,z=-9,c='#cfe2ee'),a=ob('bina',240,270,w=150,h=230),u=ob('cizgi',0,140,x2=480,y2=140,c='#c8372d',w=2.5)),['Yerden üç kat yüksekte','Tam binanın dibinde','Çok uzakta'],'Ufuk, çekenin **göz yüksekliğidir**. Bir tabloda da ressamın oturduğu yeri böyle bulursun.',['','Dipte olsa ufuk kapı hizasında olurdu.','Uzaklık ufku değiştirmez.']),
  q3('Yetişkinlerin arasında bir **çocuk** çiziyorsun, uzakta. Ufuk yetişkinlerin gözünde. Çocuğun başı nerede olur?',dict(zf=ob('fon',240,145,z=-9,c='#cfe2ee'),zz=ob('zemin',240,150,z=-8,h=150,c='#c9bd9a'),u=ob('cizgi',0,150,x2=480,y2=150,c='#c8372d',w=2.5),a=ob('kisi',120,250,s=1.08,c='#3f6fa8',yuz='duz')),['Ufkun altında','Tam ufukta','Ufkun üstünde'],'Çocuk 1,1 metreyse, nerede durursa dursun ufuk onu başının **üstünden** geçer: gözünden değil.',['','O, senin boyundakilerin yeri.','Dev bir çocuk olurdu.'])),
 kagit(T('Pencereden ya da parktan bak. Kâğıda önce yalnız **ufku** çiz. Sonra gördüğün üç kişiyi, başları o çizgide, ayakları farklı yükseklikte **çöp adam** olarak koy.',a=ob('rzsayfa',225,145,ad='ufukc'))),tag='Yap')

# ───────── 10
kacis=D('kacis','Hepsi tek noktaya',9,
 A('Kaçış noktası',
  F('Koridorda dur. Tavan çizgileri aşağı, yer çizgileri yukarı, iki duvar birbirine doğru… Hepsi **tek noktada** buluşur. O nokta tam gözünün karşısında, ufkun üstündedir: **kaçış noktası**.','koridor'),
  T('Kural: gerçekte birbirine **paralel** olan ve senden uzaklaşan bütün çizgiler aynı noktaya gider. Sana paralel olanlar (dikler, yataylar) olduğu gibi kalır.',yeni=1,a=ob('rzkacis',240,145,tip='yol',uf=-30,n=1)),
  F('Floransalı mimar **Brunelleschi** bunu 1420 dolayında ayna ve delikli bir panoyla gösterdi. Doksan yıl sonra Raffaello’nun bu duvarında bütün taş çizgiler iki filozofun **arasındaki** noktaya koşar.','atina')),
 B('adim','Beş çizgide bir yol',
  T('Ağaçlı ya da direkli bir yolu kurmanın sırası.',a=ob('rzkacis',240,145,tip='yol',uf=-30,n=0)),
  ZZ('Ufuk ve nokta','Ufku çiz, üstüne bir nokta koy. Yol nereye **gidiyorsa** oraya.',a=ob('cizgi',20,115,x2=460,y2=115,c='#7a94a6',w=3),b=ob('daire',240,115,w=7,c=OR)),
  ZZ('Yolun iki kenarı','Noktadan aşağı iki çizgi. **Geniş** açarsan yere yakınsın, dar açarsan yüksektesin.',a=ob('cizgi',20,115,x2=460,y2=115,c='#7a94a6',w=3),b=ob('daire',240,115,w=7,c=OR),c=ob('cizgi',240,115,x2=90,y2=280,c='#2a2826',w=4),d=ob('cizgi',240,115,x2=390,y2=280,c='#2a2826',w=4)),
  ZZ('İlk direk','En yakın direği dik çiz. Tepesinden ve dibinden noktaya iki **yardımcı** çizgi çek.',a=ob('cizgi',20,115,x2=460,y2=115,c='#7a94a6',w=3),b=ob('daire',240,115,w=7,c=OR),c=ob('cizgi',60,270,x2=60,y2=30,c='#5a4630',w=8),d=ob('cizgi',60,30,x2=240,y2=115,c=OR,w=2,dash=1),e=ob('cizgi',60,270,x2=240,y2=115,c=OR,w=2,dash=1)),
  ZZ('Ötekiler arada','Bütün direkler bu iki çizginin **arasına** sığar. Aralıklar da gittikçe daralır: ilk aralık uzun, sonrakiler sıkışık.',a=ob('rzkacis',240,145,tip='yol',uf=-30,n=1)),giris=1),
 tani('Nokta nerede?',
  q3('Bu ağaçlı yolda kaçış noktasını parmağınla ara. Onu bulunca başka **neyi** bulmuş olursun?',dict(a=rs('yol',250)),['Fotoğrafçının göz yüksekliğini','Yolun kaç metre olduğunu','Günün hangi saati olduğunu'],'Nokta hep **ufkun** üstündedir; ufuk da çekenin gözüdür. Üç bilgi, tek nokta.',['','Uzunluk için bir ölçü gerekir.','Onu gölgeler söyler.']),
  q3('Çizdiğin odada döşeme tahtaları noktaya gidiyor ama **masanın kenarı** başka bir yere. Masa odaya paralel duruyor. Ne yaparsın?',dict(a=ob('rzkacis',240,145,tip='yol',uf=-30,n=1)),['Masanın kenarını o noktaya çeviririm','Döşemeyi masaya uydururum','İkinci bir ufuk çizerim'],'Paralel olan **aynı** noktayı paylaşır. Masa çapraz duruyorsa kendi noktası olur, ama yine **aynı ufukta**.',['','Döşemeyle duvar da bozulur.','Bir resimde tek göz, tek ufuk vardır.'])),
 kagit(T('Evinin koridorunda yere otur ve çiz. Önce yalnız ufuk ile nokta, sonra dört köşe çizgisi. Kapılar o çizgilerin **arasına** girsin. On beş dakika.',a=ob('rzsayfa',225,145,ad='koridorc'))),tag='Öğren')

# ───────── 11
kutu=D('kutu','Köşeden bakınca',10,
 A('İki kaçış noktası',
  F('Küpe **köşesinden** bakıyorsun: hiçbir yüzü sana paralel değil. Kırmızı yüzün çizgileri sola, mavi yüzünkiler sağa **kaçar**. Demek iki nokta var.','kub'),
  T('İki nokta da **aynı ufuktadır**, çoğu kez kâğıdın dışındadır. Dik kenarlar dik kalır. Kutu ufkun altındaysa üstünü görürsün; üst kenarlar ufka doğru **çıkar**.',yeni=1,a=ob('rzkacis',240,145,tip='kutu',uf=-70,fark=0)),
  T('Ufkun **üstünde** duran kutuda ise kenarlar ufka doğru **iner**, altını görürsün. Yüksek bir binanın çatısı neden aşağı eğik görünür? İşte bu yüzden.',a=ob('rzkacis',240,145,tip='kutu',uf=100,fark=-190))),
 dict(t='rzkutu',h='Üst kenarı bul',tur=[
  dict(b='Alt kenarlar doğru. Turuncu köşeleri sürükle: üst kenarlar da **aynı noktalara** gitsin. Kesik çizgi yol gösteriyor.',H=60,on=[240,130,250],sol=[110,196],sag=[380,188],goster=1,ex='Her yan yüzde dört çizgi yok, **iki çizgi ve bir nokta** var. Ufka yakın kenar daha az, uzak kenar daha çok eğilir.'),
  dict(b='Noktalar gizli. Alt kenarı gözünle ufka kadar uzat, noktayı **hayal et**, sonra üst kenarı çevir.',H=80,on=[210,140,240],sol=[90,186],sag=[360,190],goster=0,ex='Şimdi yaptığını ressamlar **her çizgide** yapar: kalemi havada uzatıp nereye gittiğine bakarlar.'),
  dict(b='Yüksek bir bina: ufuk ortasından geçiyor. Üst kenarlar bu kez **aşağı** mı, yukarı mı gider?',H=210,on=[230,40,262],sol=[90,247],sag=[390,245],goster=0,ex='Ufkun **üstünde** kalan iner, altında kalan çıkar, ufuktaki dümdüz durur. Bütün şehir bu üç cümleyle çizilir.')]),
 A('Kuralı bilip bozmak',
  F('Van Gogh’un odası, 1888. Yatak öne taşıyor, duvarlar birbirini tutmuyor, zemin eğik. Kardeşine yazdı: oda “**dinlenmeyi**” anlatsın. Kural bilenin elinde bozulunca **ifade** olur.','oda'),
  F('Matrakçı Nasuh, 1537 dolayı: Sultaniye şehri. Hiç kaçış noktası yok; her yapı **en tanınan yüzüyle** durur. Amaç bir gözün gördüğü değil, şehrin **bilgisi**. Perspektif, resmin tek yolu değildir.','matrakci')),
 tani('Bina ve kaldırım',
  q3('Sokağın karşısından köşedeki apartmanı çiziyorsun. **Beşinci kat** pencerelerinin çizgisi nereye doğru gitmeli?',dict(zf=ob('fon',240,145,z=-9,c='#cfe2ee'),a=ob('rzkacis',240,145,tip='kutu',uf=100,fark=-190)),['İki yana doğru aşağı','İki yana doğru yukarı','Dümdüz'],'Gözün sokakta, ufuk **birinci katın** kapısı hizasında. Üstündeki her yatay çizgi ona doğru iner.',['','Yukarı giden, ufkun altındakiler: kaldırım kenarı.','Yalnız göz hizasındaki çizgi düzdür.']),
  q3('Çizdiğin kutu “**patlıyor**”, köşesi fazla sivri. Sebep çoğu kez nedir?',dict(a=ob('rzkacis',240,145,tip='kutu',uf=-70,fark=0)),['Kaçış noktaları birbirine çok yakın','Kalem çok sert','Kutu çok küçük'],'Gerçekte noktalar **çok uzaktadır**. Kâğıdın iki ucuna sığdırırsan kutu balık gözünden görünmüş gibi olur. Yanlara ek kâğıt koy.',['','Kalem şekli değiştirmez.','Büyüğü de patlardı.'])),
 kagit(T('Bir kibrit kutusunu köşesi sana dönük koy, çiz. Sonra ayağa kalkıp bir daha, yere oturup bir daha çiz. **Üç kutu**, üç ufuk. Altına ufkun yerini işaretle.',a=ob('rzsayfa',225,145,ad='kutular'))),tag='Yap')

# ───────── 12
ton=D('ton','Gözünü kıs',9,
 A('Renk kandırır, ton taşır',
  T('Bir nesnenin ne kadar açık ya da koyu olduğuna **ton** denir. Siyah beyaz bir fotoğrafta her şeyi tanırsın; demek ki şekli taşıyan renk değil, **ton**.',a=rs('yumurta',360)),
  T('Acemi çizim gridir: korkudan her şey **orta tonda** kalır. İyi çizimde bir yer kâğıdın beyazı, bir yer kalemin en siyahı; aradakiler sıraya girer.',yeni=1,**{f'a{i}':kt(70+i*36,110,'',34,70,c,cc='#8a7a62') for i,c in enumerate(['#b8b2a6','#a8a296','#98938a','#a29c92'])},ay=yazi(124,180,'gri çizim',17,K),**{f'b{i}':kt(290+i*36,110,'',34,70,c,cc='#8a7a62') for i,c in enumerate(['#f8f4ec','#b0aa9e','#6a655e','#1e1c1a'])},by=yazi(344,180,'dört ton',17,Yy)),
  T('Tonu görmenin yolu: gözlerini **kıs**. Kirpiklerin ayrıntıyı ve rengi siler, geriye iki üç büyük leke kalır. Önce o lekeleri çiz.',yeni=1,a=fig('goz',240,140,b=200,adim=2,vur=0))),
 dict(t='rzton',h='Gri avı',b='Soldaki küçük karenin grisini sağda **aynen** üret. Dikkat: büyük çevre seni kandırmak için orada. Gözünü kıs.',esik=8,en=[[30,90],[70,12],[50,85],[45,8],[62,30]],ex='Koyu çevredeki gri **açık**, açık çevredeki gri **koyu** görünür. Çizerken tonu tek başına değil, hep **komşusuyla** yargıla.'),
 B('kartlar','Üç büyük leke',
  ZZ('Işık','Doğrudan ışık alan yüzler. Çoğu kez **kâğıdı boş bırakırsın**.',i='1',**KG,a=ob('daire',240,140,w=74,c='#ffffff'),b=ob('halka',240,140,w=74,h=2,c='#8a7a62')),
  ZZ('Gölge','Işığın değmediği yüzler. İçinde ayrıntı az, sınırı **nettir**.',i='2',a=ob('daire',240,140,w=74,c='#6a655e')),
  ZZ('Vurgu','En karanlık çatlaklar: nesnenin masaya değdiği çizgi, burun deliği, kapı aralığı. **Az** ve en sona.',i='3',a=ob('daire',240,140,w=74,c='#6a655e'),b=ob('cizgi',180,216,x2=300,y2=216,c='#141312',w=9))),
 tani('Ton gözü',
  q3('Beyaz bir gömlek **gölgede**, siyah bir ayakkabı **güneşte**. Hangisi daha koyu tonda çizilir?',dict(a=kt(140,140,'gömlek\ngölgede',150,110,'#6f6a62',z1=18,tc='#fff'),b=kt(340,140,'ayakkabı\ngüneşte',150,110,'#6a655d',z1=18,tc='#fff')),['İkisi aynı tonda olabilir','Mutlaka ayakkabı','Mutlaka gömlek'],'Beyaz olduğunu **bildiğin** için gömleği açık çizersin; sahne ışığını kaybeder. Kısık gözle bak: neredeyse eşittirler.',['','“Siyah” bir bilgi, ton bir ölçüm.','Işığa bağlı.']),
  q3('Çizimin bitti ama **cansız**. Ton merdivenine tuttun: en açık yeri 2. basamak, en koyusu 3.',dict(**{f'k{i}':kt(100+i*70,140,str(i+1),64,90,c,cc='#8a7a62',tc='#fff' if i>2 else '#1d1d22',z1=22) for i,c in enumerate(['#f4f0e8','#cfcac0','#98938a','#5f5b55','#2a2826'])}),['İki uca birer adım atarım','Her yeri biraz daha koyulturum','Konturu kalınlaştırırım'],'Bir yer **boş kâğıt**, bir yer **en siyah** olsun. Çizim o anda uyanır.',['','Gri kalır, yalnız daha kirli.','Çizgi tonun yerini tutmaz.'])),
 kagit(T('Beyaz bir kupayı pencerenin yanına koy. Gözünü kıs, yalnız **üç ton** kullan: boş kâğıt, orta, koyu. Çizgi çekmeden, leke leke.',a=ob('rzsayfa',225,145,ad='fincan'))),tag='Yap')

# ───────── 13
isik=D('isik','Bir küreyi yuvarlamak',10,
 B('adim','Beş bölge',
  T('Kâğıda bir daire çizdin: düz bir para. Onu **topa** çeviren yalnız tondur. Işık sol üstten geliyor.',**KG,a=ob('rzkure',230,130,w=74,kat=0)),
  ZZ('Yarı ton','Işıktan uzaklaştıkça yüzey yavaşça koyulur. Geçiş **yumuşaktır**: yuvarlak olduğunu bu söyler.',**KG,a=ob('rzkure',230,130,w=74,kat=1,isaret='yari')),
  ZZ('Koyu çekirdek','En koyu yer kenar **değil**, kenardan biraz içeridedir.',**KG,a=ob('rzkure',230,130,w=74,kat=2,isaret='cekirdek')),
  ZZ('Yansıyan ışık','Masa ışığı geri yollar; topun alt kenarı hafifçe **açılır**. Topu kâğıttan ayıran budur. Ama hiçbir zaman ışıklı taraf kadar açık olmaz.',**KG,a=ob('rzkure',230,130,w=74,kat=3,isaret='yansi')),
  ZZ('Düşen gölge','Işığın **tam ters** yönünde, topa değdiği yerde en koyu, uzaklaştıkça yumuşak. O olmazsa top havada durur.',**KG,a=ob('rzkure',210,120,w=66,kat=5,adlar=1)),giris=1),
 dict(t='rzisik',h='Işığı yerleştir',tur=[
  dict(b='**Kutu**. Güneş solda. Yüzeye dokun, beş kalem tonundan birini ver. Hangi yüz ışığa en dik?',cisim='kup',yon=-1,ex='Köşeli cisimde ton her yüzde **tek ve düz**, köşede birden değişir. Üç yüze üç ton: kutu bitti.'),
  dict(b='**Silindir**. Işık yine solda. Tonlar dik şeritler hâlinde döner; en koyu şerit **kenarda değil**.',cisim='silindir',yon=-1,ex='Bardak, kol, ağaç gövdesi, parmak: hepsi bu beş şerit. Yansıyan ışık **sağ kenarda**.'),
  dict(b='**Küre**, bu kez ışık **sağda**. Altı bölgeyi sıraya koy.',cisim='kure',yon=1,ex='Aynı sıra her yuvarlakta çalışır: elma, burun ucu, yanak. Işığın yerini değiştir, sıra **onunla döner**.')]),
 A('Kenarın iki türü',
  T('**Sert kenar**: ton birden değişir. Kutu köşesi, masaya düşen gölgenin nesneye yakın ucu. **Yumuşak kenar**: ton yavaşça geçer. Yuvarlak yüzey, uzağa düşen gölge.',**KG,a=kt(120,140,'',70,120,'#e8e2d4'),b=kt(190,140,'',70,120,'#4a453e'),c=yazi(155,230,'sert',17),**{f'y{i}':kt(300+i*16,140,'',18,120,c,cc=c) for i,c in enumerate(['#e8e2d4','#d2ccbe','#b4aea2','#958f84','#777168','#5e5951','#4a453e'])},d=yazi(348,230,'yumuşak',17)),
  T('Çoğu acemi her yere **çizgi** çeker. Doğada çizgi yoktur; ton değişimi vardır. Işık ile gölge arasındaki sınır, çoğu kez konturdan **daha önemlidir**.')),
 tani('Işık nereden?',
  q3('Yumurtaların hepsinde parlak nokta üstte, koyuluk altta. Birini kâğıtta çizdin, gölgesini **ışığın olduğu yana** düşürdün. Ne olur?',dict(a=rs('yumurta',360)),['Göz iki ayrı güneş sanır, sahne dağılır','Kimse fark etmez','Yumurta parlak görünür'],'Tek ışık, tek yön. Çizmeye başlamadan köşeye küçük bir **ok** koy: “ışık buradan”.',['','Adını koyamaz, ama rahatsız olur.','Parlaklık başka bir şey.']),
  q3('Topun gölge tarafındaki kenarını **simsiyah** konturla çevreledin. Neyi öldürdün?',dict(**KG,a=ob('rzkure',240,130,w=74,kat=5),b=ob('halka',240,130,w=74,h=7,c='#141312')),['Yansıyan ışığı','Parlak noktayı','Düşen gölgeyi'],'Kontur topu **kâğıda çiviler**. Kenarı açık bırak, arkasındaki zemini koyult: aynı sınır, ama derin.',['','O öbür yanda.','O masada duruyor.'])),
 kagit(T('Bir yumurta, bir masa lambası, karanlık oda. Lambayı yana koy. Beş bölgeyi önce **parmağınla göster**, sonra çiz. Yarım saat ayır: ressamlık okullarının ilk ayı budur.',a=ob('rzkure',240,130,w=60,kat=5))),tag='Yap')

# ───────── 14
tarama=D('tarama','Çizgiyle boyamak',9,
 A('Kalem fırça değil',
  F('Dürer’in bir bakır baskısından ayrıntı. Burada **gri yok**: yalnız siyah çizgi ve beyaz kâğıt. Sık çizgi koyu, seyrek çizgi açık okunur. Buna **tarama** denir.','tarama'),
  T('Dört yolu var: tek yönde **paralel**; üstüne ikinci kat **çapraz**; yüzeyin yuvarlağını izleyen **kavisli**; bir de nokta nokta. Hızlı olan paralel, hacimli olan kavisli.',yeni=1,**KG,**{f'p{i}':ob('cizgi',40+i*11,180,x2=60+i*11,y2=90,c='#2a2826',w=2) for i in range(8)},**{f'c{i}':ob('cizgi',160+i*11,180,x2=180+i*11,y2=90,c='#2a2826',w=2) for i in range(8)},**{f'd{i}':ob('cizgi',160+i*11,90,x2=180+i*11,y2=180,c='#2a2826',w=2) for i in range(8)},s=ob('rzfig',330,135,ad='kavis',b=110,vur=0),n=yazi(85,215,'paralel',16),m=yazi(205,215,'çapraz',16),k=yazi(330,215,'kavisli',16),**{f'n{i}':ob('daire',405+(i*i*7+i*5)%57,95+(i*i*11+i*13)%83,w=2.4,c='#2a2826') for i in range(34)},z=yazi(434,215,'nokta',16)),
  T('İyi taramanın sırrı koyuluk değil **düzendir**: çizgiler aynı yönde, aralar eşit, uçlar kalkarken incelir. Karalama ile taramayı ayıran bu.')),
 dict(t='rztara',h='Üç kutu, üç ton',b='Üstteki tonları çizgiyle tuttur. İlk kutuya seyrek, ikinciye sık, üçüncüye **çapraz** ikinci kat. “Gözünü kıs” düğmesi çizgini tona çevirir.',hedef=[.2,.42,.66],esik=.08,ex='Göz, uzaktan bakınca çizgileri **karıştırıp gri** görür: gazete fotoğrafı da, ekranın noktaları da böyle çalışır.'),
 B('kartlar','Hangi yöne?',
  ZZ('Yüzeyi izle','Silindirde çizgiler **kavisli**, düz duvarda düz. Yanlış yönde tarama kolu tahtaya çevirir.',i='yön',**KG,a=fig('kavis',240,140,b=200,vur=0)),
  ZZ('Işığa göre','Bütün sayfayı **tek yönde**, sağ üstten sol alta taramak da olur. Leonardo solak olduğu için onun çizgileri **tersine** eğiktir; sahtesi bundan yakalanır.',i='imza',**KG,**{f'c{i}':ob('cizgi',110+i*22,220,x2=60+i*22,y2=70,c='#2a2826',w=2.5) for i in range(15)}),
  ZZ('Parmakla dağıtma','Gölgeyi parmakla ovmak hızlı ama **kirli** bir griyle biter; cilt yağı kâğıdı kapatır. Önce tarayarak öğren, yumuşatmayı sonra kâğıt kalemle yap.',i='tuzak',a=ob('daire',240,140,w=80,c='#a8a296'))),
 tani('Tarama gözü',
  q3('Kolun gölgesini **boyuna**, uzun düz çizgilerle taradın. Kol neden tahta gibi?',dict(**KG,a=kt(240,140,'',240,80,'#f1d3b8'),**{f'c{i}':ob('cizgi',130,150+i*6,x2=350,y2=150+i*6,c='#2a2826',w=2) for i in range(5)}),['Çizgiler yuvarlaklığı izlemiyor','Çizgiler fazla ince','Kalem yeterince koyu değil'],'Kolun **çevresini saran** kısa kavisler çiz; bilezik gibi. Hacim bir anda gelir.',['','İnce çizgi de hacim verir.','Açık tonda da yuvarlak olur.']),
  q3('En koyu yere geldin; çizgileri iyice bastırıyorsun, kâğıt **parlıyor**. Ne yaparsın?',dict(a=kt(240,140,'',200,130,'#3a3733')),['Başka yönde bir kat daha atarım','Daha çok bastırırım','Silip baştan başlarım'],'Üç dört **hafif** kat, tek bir ağır kattan koyudur. Ya da 6B’ye geç. Bastırmak kâğıdın dişini ezer, sonrası tutmaz.',['','Parlar ama koyulmaz.','Ezilen kâğıt temizlenmez.'])),
 kagit(T('2. derste yaptığın beş kutuluk **ton merdivenini** bu kez yalnız taramayla yap. Sonra gerçek bir elmaya aynı beş tonu, **kavisli** çizgilerle sar.',a=ob('rzsayfa',225,145,ad='kavis'))),tag='Yap')

# ───────── 15
doku=D('doku','Cam, metal, tüy',9,
 B('kartlar','Aynı ışık, başka yüzey',
  F('Camı değil, camın **arkasını** ve kenarlarını çizersin. Kenarda koyu ince şeritler, ağızda keskin beyaz. Ortası neredeyse boş kâğıt.','cam','Cam','saydam'),
  F('Metal, çevresinin aynasıdır. Tonlar **sıraya girmez**: en açığın hemen yanında en koyu durur, sınırları serttir.','kasik','Metal','parlak'),
  F('Tek tek kıl çizmek yok. Önce tavşanın **kütlesini** tonla; sonra yalnız ışık ile gölgenin sınırına, tüyün **yatış yönünde** birkaç yüz çizgi.','tavsan','Tüy','yumuşak'),
  F('Kabuk, taş, sıva: ton yumuşak, **kenar kırık**. Kalemi yana yatır, kâğıdın dişi dokuyu senin yerine yapsın.','agac','Kabuk','pürüzlü')),
 A('Dokuyu nereye koymalı?',
  T('Bir duvarın bütün tuğlalarını çizersen göz **yorulur**. Üç beş tuğla ışığın bittiği yerde, gerisi boş: beyin duvarı tamamlar.',**KG,a=kt(240,140,'',340,170,'#f1e4d2'),**{f't{i}':kt(200+(i%3)*52+(i//3%2)*24,110+(i//3)*28,'',48,24,'#dba488',cc='#8a4a32') for i in range(8)}),
  T('Doku en çok **yarı tonda** görünür. Tam ışıkta yanar, koyu gölgede kaybolur. Portakalın gözenekleri, eski yüzün kırışıkları: hep o sınır şeridinde.',yeni=1,**KG,a=ob('rzkure',240,130,w=74,kat=5),**{f'n{i}':ob('daire',222+(i*13)%48,88+(i*19)%80,w=2.2,c='#4a453e') for i in range(16)})),
 fms('Sınırı nasıl çizersin?','Kenar sert mi, yumuşak mı, yoksa hiç mi yok?',[('s','Sert, net'),('y','Yumuşak geçiş'),('k','Kayıp: çizme')],
  ('🥄','Kaşığın üstündeki beyaz parıltının kenarı','s','Metalde açık ile koyu **yan yana**.','Metalin kuralı.'),
  ('🍑','Yanakta ışıktan gölgeye geçiş','y','Yuvarlak yüzey **yavaş** döner.','Küreyi hatırla.'),
  ('🌫️','Sisli tarlada uzak ağacın dibi','k','Yer ile ağaç aynı tonda. **Göz tamamlar**.','İki komşu ton eşitse?'),
  ('📦','Kutunun köşesi','s','Yüz değişir, ton **birden** değişir.','Kutunun kuralı.'),
  ('🕯️','Bir metre öteye düşen gölgenin ucu','y','Gölge, nesneden **uzaklaştıkça** yumuşar.','Dibi netti.'),
  ('🖤','Siyah saçın gece karanlığına değdiği yer','k','İki siyahın arasına çizgi çeken, saçı **peruğa** çevirir.','Fark var mı?')),
 tani('Dürer’in tavşanı',
  q3('Dürer binlerce tüy çizmiş gibi. Yakından bakınca gölgeli karında **tek kıl yok**. Neden?',dict(a=rs('tavsan',220)),['Koyu gölgede doku görünmez','Sabrı tükenmiş','Tavşanın karnı tüysüz'],'Dokuyu **ışık sınırına** toplamış. Az çizgiyle çok tüy: ustalık, neyi çizmeyeceğini bilmektir.',['','Sırttaki sabra bak.','Tavşan karnı çok tüylüdür.']),
  q3('Su bardağını çizdin ama **sis** gibi oldu. En olası eksik?',dict(a=rs('cam',170)),['En koyu ile en açığı yan yana koymak','Bardağı maviye boyamak','Daha kalın kontur çekmek'],'Camın kenarında **siyah ince şerit**, hemen yanında kâğıdın beyazı. Orta tonla cam olmaz.',['','Cam mavi değildir.','Kontur her yerde aynı kalınlıktaysa cam değil, tel olur.'])),
 kagit(T('Çatal, elma, yün çorap. Üçünü **aynı lambanın** altına koy, yan yana üç küçük kare çiz, her kareye yalnız **yüzeyi** çiz: metal, kabuk, yün. Biçimleri görünmesin, dokudan anlaşılsın.',a=kt(110,140,'metal',100,100,'#dcdfe6'),b=kt(240,140,'kabuk',100,100,'#f2ddd0'),c=kt(370,140,'yün',100,100,'#dfe8cf'))),tag='Öğren')

# ───────── 16
yuz=D('yuz','Yüzün haritası',10,
 A('Gözler nerede?',
  T('Birinden yüz çizmesini iste: gözleri hep **alnın olduğu yere** koyar. Çünkü bize bakan şey gözdür; saç ve kafatası “önemsiz”dir. Ölçü ise başka söyler.',**KG,a=ob('rzbas',190,145,kat=0)),
  T('Tepeden çeneye ölç: gözler **tam ortadadır**. Bir aynanın önüne geç, kalemle dene.',a=ob('rzbas',190,145,kat=1)),
  T('Kaş ile çenenin ortasında **burun ucu**. Burun ucundan çeneye üç parça; ağız **ilk parçanın** sonunda. Kulaklar kaş ile burun ucu arasında.',a=ob('rzbas',190,145,kat=3)),
  T('Enine ölçü birimi **göz**: yüzün eni beş göz. İki gözün arası bir göz, burun kanatları iç köşelerin altında.',a=ob('rzbas',190,145,kat=0,bes=1))),
 dict(t='rzyuz',h='Yerine koy',tur=[
  dict(tip='yatay',b='Bu yüzü sembolle çizmişler. Dört turuncu çizgiyi **doğru yüksekliğe** sürükle.',ex='Şimdi alnı ve kafatası olan bir insan. Bu oranlar **ortalamadır**: birine benzetmek, onun ortalamadan **nerede ayrıldığını** bulmaktır.'),
  dict(tip='dikey',b='Şimdi genişlikler. Birimin bir **göz eni**. Üç sürgüyü ayarla.',ex='Yakın gözler bakışı keskin, uzak gözler çocuksu gösterir. Karikatürcü bu ölçüleri bilir ve **birini** abartır.')]),
 B('kartlar','Kural kime göre?',
  ZZ('Bebek','Kafatası büyük, çene küçük: gözler **ortanın altındadır**. Yetişkin oranıyla çizilen bebek, küçük bir adama benzer.',i='yaş',**KG,a=ob('daire',240,140,w=84,c='#f1d3b8'),b=ob('daire',212,164,w=8,c='#4a3426'),c=ob('daire',268,164,w=8,c='#4a3426'),d=ob('cizgi',140,164,x2=340,y2=164,c=OR,w=2,dash=1)),
  ZZ('Yukarı bakan','Baş arkaya yatınca bütün çizgiler **kavislenip** yukarı kayar, kulaklar aşağıda kalır. Başı bir yumurta, çizgileri üstüne geçirilmiş lastik gibi düşün.',i='açı',**KG,a=fig('yumurtabas',240,140,b=220,vur=0)),
  F('Aynı defterden beş baş. Kimi profilden, kimi arkadan. Gözleri olmayanlar bile **tanınıyor**: benzerliğin yarısı başın biçimi ve duruşudur.','kafalar','Benzerlik','portre')),
 tani('Portre hatası',
  q3('Arkadaşının portresi **başkasına** benzedi. Ayrıntılar güzel. İlk neyi ölçersin?',dict(**KG,a=ob('rzbas',190,145,kat=3)),['Gözden tepeye ve çeneye','Kirpiklerin sayısını ve boyunu','Gözlerin rengini ve parlaklığını'],'Benzerlik ayrıntıda değil **aralıklardadır**. Kirpiği kusursuz ama aralığı yanlış yüz, bir başkasıdır.',['','Kirpik kimseyi tanıtmaz.','Kalemle zaten renk yok.']),
  q3('Çizdiğin kişi **çok kısa alınlı** çıktı. Sembol nerede çalışmış?',dict(**KG,a=fig('gozs',240,140,b=180,vur=0)),['Kafatasını unuttum','Saçı fazla koyu yaptım','Kalemi ters tutmuşum'],'Beyin “yüz” deyince **kaştan çeneye** bakar. Üst yarı saçla birlikte, neredeyse aynı büyüklüktedir.',['','Ton boyu değiştirmez.','Keşke bu kadar kolay olsa.'])),
 kagit(T('Aynanın karşısına geç, bir kuru sabun ya da silinir kalemle **camın üstüne** kendi yüzünün çizgilerini çiz: tepe, göz, burun, ağız, çene. Geri çekil, aralıkları say. En hızlı anatomi dersi.',a=kt(240,145,'',150,200,'#dfeaf0',cc='#8a5a36'),b=ob('cizgi',180,145,x2=300,y2=145,c=OR,w=3))),tag='Yap')

# ───────── 17
def basamak(ad,giris,*q): return B('adim',giris[0],T(giris[1],**KG,a=fig(ad,b=230,vur=0)),*[ZZ(t,m,**KG,a=fig(ad,b=230,adim=i+1)) for i,(t,m) in enumerate(q)],giris=1)
parca=D('parca','Göz, burun, ağız',10,
 basamak('goz',('Göz bir toptur','Gözü badem diye çizme. Çukurda duran bir **küre**, üstüne örtülmüş iki kapak.'),
  ('Küre','Hafifçe bir top çiz. Kapaklar bunun **üstüne** oturacak.'),
  ('Kapaklar','Üst kapağın tepesi içe, alt kapağın dibi **dışa** yakındır; simetrik değildir. İç köşe biraz aşağıda.'),
  ('İris','Üst kapak irisin tepesini **örter**. Hepsi görünürse göz şaşkın bakar.'),
  ('Kat ve kaş','Kapağın üstünde ikinci bir çizgi: kapağın **kalınlığı**. Kaş, kemiğin üstünde.'),
  ('Işık','Tek parıltı, ışığın geldiği yanda. Üst kapağın altına ince bir **gölge**. Kirpikleri en son, dışa doğru birkaç tane.')),
 basamak('burun',('Burunda çizgi yok','Önden bakınca burnun yanlarında çizgi yoktur; yalnız **ton** vardır. Altını çiz, üstünü ima et.'),
  ('Top','Burun ucu bir küre.'),('Kanatlar','İki yanında iki küçük küre.'),
  ('Köprü','Yanlarda çok **hafif** iki iz; bastırma, sonra gölgeye karışacak.'),
  ('Alt çizgi','Kanat, delik, uç, delik, kanat. En koyu yer **delikler**, ama siyah değil.')),
 basamak('agiz',('Ağız, ortadaki çizgidir','Dudakların dışını konturlama: ruj sürülmüş gibi olur. Asıl çizgi **iki dudağın arasıdır**.'),
  ('Ara çizgi','Düz değil: ortada küçük bir **çıkıntı**, köşelere doğru iniş. Bütün ifade burada.'),
  ('Üst dudak','Işığa göre **koyu**; çünkü aşağı bakar.'),
  ('Alt dudak','Yukarı bakar, **açık** kalır. Çoğu kez hiç çizilmez.'),
  ('Alt gölge','Alt dudağı gösteren, altındaki küçük gölgedir.')),
 dict(t='rzkopya',h='Bakarak bir göz',tur=[dict(b='Örneğe bak, çiz. Köşelerin **aynı hizada olmadığına** ve kapağın irisi kestiğine dikkat.',esik=78,yol=['26,112 48,84 92,70 138,78 172,106','26,112 50,126 96,138 142,130 172,106','E 98 102 28 30','30,98 54,70 96,56 144,64 178,94','20,64 60,34 112,26 170,44'],ex='Şimdi ilk dersteki **sembol göze** bak. Aradaki fark el değil: bu kez karşında duran şeye baktın.')]),
 tani('İfade nerede?',
  q3('Aynı yüz, aynı gözler. Yalnız **bir çizgiyi** değiştirerek üzgünü güldüreceksin. Hangisini?',dict(**KG,a=fig('agiz',240,140,b=230,adim=1)),['Ağzın köşelerini','Burun kanatlarını','Kulak memelerini'],'Köşeler bir milim kalksın, yüz **gülümser**. Alt kapak da hafifçe yükselirse gülüş gerçek olur.',['','İğrenmede kalkar.','Onlar ifadeye karışmaz.'])  ,
  q3('Portrede dişleri **tek tek** çizdin, yüz yaşlandı. Neden?',dict(**KG,a=ob('rzbas',190,145,kat=0)),['Koyu aralar kırışık gibi okunur','Portrede diş çizmek zaten yasaktır','Dişler dudağa göre çok beyaz kaldı'],'Dişleri **tek açık leke** yap, yalnız köşelerde hafif bir gölge. Araları göz tamamlar.',['','Yasak yok, yalnız az çizgi var.','Beyazlık yaşlandırmaz.'])),
 kagit(T('Bir sayfa dolusu göz: aynadan kendi gözün, bir dergiden, bir fotoğraftan. **On iki göz**, her biri beş dakika. Sonuncusunu ilkinin yanına koy.',**{f'g{i}':fig('goz',100+(i%4)*92,90+(i//4)*100,b=80,vur=0) for i in range(8)})),tag='Yap')

# ───────── 18
P1=['E 118 24 13 16','112,42 104,70 92,98','110,54 138,72 156,56','108,56 82,74 64,98','92,98 124,118 118,158 134,162','92,98 78,132 46,150 34,142']
P2=['E 88 36 13 16','92,56 96,84 104,114','96,62 122,38 140,8','96,62 74,86 68,114','104,114 98,150 94,188','104,114 128,146 144,186']
P3=['E 84 34 13 16','84,52 78,84 86,116','86,116 130,112 134,160 152,164','82,62 104,90 130,100','86,116 122,124 120,168 138,172']
beden=D('beden','Otuz saniyede insan',10,
 A('Yedi buçuk kafa',
  T('Beden için birim **kafadır**. Ortalama yetişkin yedi buçuk kafa boyundadır. Tam ortası göbek değil, **kasık** hizasıdır: bacaklar sandığından uzundur.',**KG,a=fig('govde',190,145,b=250,vur=0),b=ob('cizgi',100,145,x2=300,y2=145,c=OR,w=2,dash=1),c=yazi(360,150,'tam ortası',17,OR)),
  T('Kollar serbestken bilek kasık hizasına, parmak ucu uyluğun **ortasına** gelir. Dört yaşındaki çocuk ise beş kafadır.',a=fig('govde',190,145,b=250,vur=0)),
  F('Topkapı’daki albümlerden, imzasız ustasına “**Siyah Kalem**” deniyor, 15. yüzyıl dolayı. Oranlar hiç doğru değil; ama şu dansa bak: **ağırlık** ve hareket kusursuz.','siyah')),
 B('adim','Önce hareket',
  T('Bedeni parmaktan başlayıp çizen, bitince **mankene** benzetir. Hareket çizimi (gesture) tersinden gider: önce bütün.',**KG,a=fig('kosu',240,145,b=230,vur=0)),
  ZZ('Tek kavis','Başın tepesinden yere basan ayağa, bedenin **akışını** izleyen bir kavis. “S” ya da “C” olur; dimdik neredeyse hiç olmaz.',**KG,a=fig('kosu',240,145,b=230,adim=1)),
  ZZ('İki eğim','Omuz çizgisi ile kalça çizgisi. Ağırlık bir ayaktaysa ikisi **ters** yönlere yatar.',**KG,a=fig('kosu',240,145,b=230,adim=2)),
  ZZ('Kollar, bacaklar','Uzun, hızlı çizgiler. El ve ayak yok; yalnız **nereye gittikleri**.',**KG,a=fig('kosu',240,145,b=230,adim=3)),
  ZZ('Baş','En son. Boynun **eğimiyle** birlikte.',**KG,a=fig('kosu',240,145,b=230,adim=4)),giris=1),
 dict(t='rzkopya',h='Otuz saniye',tur=[
  dict(b='İlk çizgiyle süre başlar. Bütün pozu yakala: **önce gövde kavisi**, sonra kollar ve bacaklar.',sure=30,esik=70,yol=P1,ex='Süre bitince elin “ama parmaklar…” demeye vakit bulamadı. İşte istenen buydu: **bütün**.'),
  dict(b='Uzanan biri. Kavis nerede **geriliyor**?',sure=30,esik=70,yol=P2,ex='Yukarı kalkan kol gövdeyi de **çeker**: bir yan uzar, öbür yan katlanır.'),
  dict(b='Oturan biri. Kalça ile diz arasındaki uzunluğu **kaçırma**.',sure=30,esik=70,yol=P3,ex='Oturan insanı çizenler uyluğu hep **kısa** yapar; çünkü sana doğru gelir. Ölç, sonra inan.')]),
 tani('Denge',
  q3('Ayakta duran birini çizdin, sayfada **devriliyor**. Neyi kontrol edersin?',dict(**KG,a=fig('govde',240,140,b=230,vur=0,r=9)),['Boyundan inen dik çizgiyi','Parmaklarının beş tane olduğunu','Yüzündeki ifadenin gülüp gülmediğini'],'Kalemi boyun çukurunun önüne **dik** tut: çizgi, ağırlığı taşıyan ayağın topuğuna yakın iner. İnmiyorsa düşüyor ya da yürüyordur.',['','Beş parmakla da devrilir.','Belki de düştüğü için gülüyordur.']),
  q3('Degas dans derslerinde yüzlerce eskiz yaptı. Kafede, otobüste **kıpırdayan** insanı nasıl çizersin?',dict(a=rs('dans',240)),['Çok sayıda kısa eskizle','Durup poz vermesini rica ederek','Ayakkabısından başlayıp yukarı çıkarak'],'Bir sayfaya **on** küçük figür. Yarım kalanlar da sayılır; insanlar aynı poza **geri döner**.',['','Poz veren insan, artık o insan değildir.','Kalktığında elinde bir ayakkabı kalır.'])),
 kagit(T('Televizyonu ya da bir dans videosunu durdur, otuz saniyeye kur, çiz, **devam ettir**. On poz, beş dakika. Bunu her gün yapan, bir ayda insan çizer.',**{f'p{i}':fig('kosu',90+i*100,140,b=100,vur=0,r=(i%2)*12-6) for i in range(4)})),tag='Yap')

# ───────── 19
el=D('el','En çok korkulan şey: el',9,
 A('Neden zor?',
  T('El beş ayrı parmak değildir; **bir kütledir**. Herkes parmakları tek tek çizdiği için sosis demeti çıkar.',**KG,a=fig('el',240,145,b=240,adim=5,vur=0)),
  T('Ölçüsü: bilekten orta parmağın ucuna, çeneden **saç çizgisine** kadar. Elini yüzüne koy, dene. Çoğu kişi eli **yarısı** kadar çizer.',yeni=1,**KG,a=ob('rzbas',190,145,kat=0),b=ob('cizgi',350,40,x2=350,y2=265,c=OR,w=5),c=yazi(395,155,'bir el',18,OR))),
 basamak('el',('Eldivenden ele','Beş adım; parmaklar en sonda.'),
  ('Avuç','Yassı bir **kutu**. Parmak tarafı biraz geniş ve kavisli.'),
  ('Eldiven','Dört parmağı **tek parça** çiz: mutfak eldiveni. Orta parmak en uzun; uçlar düz değil, **yay** üstünde.'),
  ('Başparmak','Avucun yanından, **bilekten** başlar; öbürlerine göre yan durur. Kendi başına çalışan bir kol gibi.'),
  ('Böl','Eldiveni dörde ayır. Aralar eşit **değil**; parmaklar kökte bitişiktir.'),
  ('Boğumlar','Boğumlar da bir **yay** çizer. Her parmak üç silindir; en uzunu dipte.')),
 dict(t='rzdefter',h='Bir el çiz',b='Fotoğrafa bak, alttaki kâğıda çiz: önce **avuç**, sonra eldiven, en son parmaklar.',g='ciz-el',kut=[.09,.1,.76,.88],en=6,mad=['Avuç ile orta parmak yaklaşık **aynı boyda**','Parmak uçları bir yay üstünde','Başparmak bilekten çıkıyor','Aradaki boşluklara baktım'],ex='Karşılaştırma görüntüsünde nerede kaydın? Orayı bir sonraki elde **ilk** çiz.'),
 A('Ellerin dili',
  F('Dürer, 1508, mavi kâğıtta: bir altar resmi için hazırlık. Tablo yangında yok oldu, **eskiz** beş yüz yıldır duruyor. Koyu mürekkep, bir de ışığı veren **beyaz** çizgiler.','eller'),
  T('Koyu ya da renkli kâğıt orta tonu **hazır verir**. Sana yalnız gölge ile ışık kalır: iki kalem, yarı emek.',yeni=1,zf=ob('fon',240,145,z=-9,c='#7f9db5'),a=ob('cizgi',120,200,x2=360,y2=90,c='#1f2c38',w=7),b=ob('cizgi',130,180,x2=350,y2=78,c='#ffffff',w=4),c=yazi(150,110,'ışık',17,'#fff'),d=yazi(330,190,'gölge',17,'#1f2c38'))),
 tani('El kontrolü',
  q3('Çizdiğin el **küçük** duruyor. Hangi kontrol yeter?',dict(**KG,a=ob('rzbas',190,145,kat=0)),['Elimi yüzüme kapatıp bakmak','Parmakları saymak','Daha koyu çizmek'],'Avuç çenede, parmak ucu **alında**. Çizimdeki el de çizimdeki yüzü böyle örtebilmeli.',['','Beş parmaklı küçük el, hâlâ küçüktür.','Koyuluk büyütmez.']),
  q3('El bir **bardağı** tutuyor. Neyle başlarsın?',dict(**KG,a=fig('fincan',240,140,b=200,vur=0)),['Önce bardağın bütününü çizerim','Tırnaklardan başlar, bileğe inerim','Parmakları çizer, bardağı araya sığdırırım'],'Nesne, parmakların **nereye saracağını** söyler. Görünmeyecek yerini de çiz, sonra sil.',['','En son iş.','Bardak hep eğri büğrü kalır.'])),
 kagit(T('Boşta kalan elin her zaman hazır bir **modeldir**: bekleme salonunda, telefonda konuşurken. Bu hafta yirmi el çiz: yumruk, işaret, bardak tutan, açık.',**KG,a=fig('el',150,145,b=170,vur=0),b=fig('el',330,145,b=170,vur=0,r=20))),tag='Yap')

# ───────── 20
canli=D('canli','Kedi ve ağaç',9,
 basamak('kedi',('Uyuyan bir kedi','İyi model: kıpırdamaz, şikâyet etmez. Her hayvan iki üç **yumurtadan** başlar.'),
  ('Gövde','Yatık büyük bir elips: ağırlığın olduğu yer.'),
  ('Baş','Küçük elips, gövdenin **önünde ve altında**. Boyun neredeyse yoktur.'),
  ('Kulaklar','İki üçgen. Aralarındaki uzaklık bir **kulak eni**; uzaklaştırırsan ayıya, yaklaştırırsan tilkiye döner.'),
  ('Kuyruk','Omurganın **devamıdır**, arkaya yapıştırılmış ip değil. Sırtın kavisini sürdür.'),
  ('Yüz','Gözler kısık birer kavis, burun küçük bir üçgen. Bıyıkları **çok az** çiz.')),
 basamak('agac',('Ağaç nasıl dallanır?','Yaprakla değil **iskeletle** başla. Kışın çıplak bir ağaç bul.'),
  ('Gövde','Dipte **genişler**: kökler oradan çıkar. Lolipop çubuğu değil.'),
  ('Ana dallar','Gövde bölünür; bölünen her dal **daha incedir**. Dallar yanlara değil, **sana doğru** da gelir.'),
  ('Orta dallar','Her çatal bir “Y”. Açılar türün imzasıdır: kavak dik, meşe yayvan.'),
  ('İnce dallar','Leonardo not almış: dalların toplam kalınlığı gövdeninkine **eşittir**. Birkaçını yarıda bırak, göz tamamlar.')),
 dict(t='rzdefter',h='Canlı modelin',b='Kediyi çiz: iki elips, sonra kulaklar, en son **sırtın kavisi**. Tüylere girme.',g='ciz-kedi',kut=[.2,.3,.68,.42],en=6,mad=['Önce iki büyük kütleyi koydum','Başın büyüklüğünü gövdeye göre ölçtüm','Kuyruk omurganın devamı','Taşa değdiği yer en koyu'],ex='Kedi uyanırsa çizim biter; sorun değil. **Yarım** kalan on eskiz, bitmiş bir eskizden çok öğretir.'),
 B('kartlar','Hayvanat bahçesi kuralları',
  ZZ('Diz nerede?','Köpeğin, atın arka bacağında ters dönen eklem diz değil, **topuktur**. Parmak ucunda yürürler. Diz yukarıda, karnın yanında.',i='iskelet',a=ob('at',240,240,s=1.7)),
  ZZ('Göz nerede?','Avcının (kedi, baykuş) gözleri **öne** bakar; avın (tavşan, geyik) **yana**. Gözün yeri hayvanın mesleğidir.',i='yüz',a=ob('geyik',240,240,s=1.2)),
  ZZ('Kuş','Bir yumurta, bir küçük küre ve **yön**. Gaganın çizgisi, gözün içinden geçer.',i='üç şekil',**KG,a=ob('daire',230,150,w=54,c='#c9b38a'),b=ob('daire',296,96,w=26,c='#c9b38a'),c=ob('cizgi',318,96,x2=352,y2=104,c=OR,w=8),d=ob('daire',302,92,w=4,c='#1d1d22'))),
 kagit(T('Pencerenden görünen bir ağacı seç. Onu **dört mevsim** aynı yerden çiz; tarihi köşeye yaz. Bir yıl sonra elinde bir film ve gözle görülür bir ilerleme olacak.',a=ob('rzsayfa',225,145,ad='agac'))),tag='Yap')

# ───────── 21
def cer(*k,**o): return dict(KG,c=ob('kutu',240,145,w=300,h=210,t='',c='#fffdf6',cc='#5a5046'),**o)
komp=D('komp','Kâğıda ne koymalı?',9,
 A('Çizmeden önce karar',
  T('Boş kâğıtta en büyük kusur, konuyu **tam ortaya, küçük** koymaktır: çevresi amaçsız kalır. Çizmeden önce kibrit kutusu kadar üç dört **küçük taslak** yap; en iyisini büyüt.',**{f'k{i}':kt(80+i*106,145,'',92,66,'#fffdf6',cc='#5a5046') for i in range(4)},a=ob('daire',80,145,w=7,c='#5a7a9a'),b=ob('daire',160,152,w=20,c='#5a7a9a'),c=ob('daire',314,134,w=20,c='#5a7a9a'),d=ob('daire',388,146,w=29,c='#5a7a9a')),
  F('Hokusai, 1831 dolayı. **Büyük** dalga, **orta** dalga, **küçük** dağ. Üç boy, üç ağırlık. Dağın ne kadar uzak olduğunu yalnız bu fark söylüyor.','dalga'),
  F('Osman Hamdi, 1906. Adam sağda; bakışı, eğilişi ve ışık gözünü yerdeki **kaplumbağalara** indiriyor. Resimde bir yol var: sen onu yürüyorsun.','hamdi')),
 B('kartlar','Dört araç',
  ZZ('Kırp','Fincanı kenardan **kes**. Bütünü göstermek zorunda değilsin; kesilen şekil büyür ve yaklaşır.',i='çerçeve',**cer(),a=ob('daire',330,170,w=60,c='#c9b38a')),
  ZZ('Bir odak','En sert kenarı, en koyu ile en açığı **aynı yere** topla: göz oraya gider. Her yer bağırırsa hiçbir yer duyulmaz.',i='odak',**cer(),a=ob('daire',190,150,w=34,c='#1e1c1a'),b=ob('daire',290,130,w=30,c='#d8d0c0'),d=ob('daire',340,190,w=24,c='#e0d8c8')),
  ZZ('Üst üste','Nesneler birbirine **değip geçmesin**: ya aralarında boşluk olsun ya biri ötekini örtsün. Teğet duran iki kenar gözü takılı bırakır.',i='bindirme',**cer(),a=ob('daire',200,150,w=42,c='#c9b38a'),b=ob('daire',250,160,w=36,c='#8fa07a')),
  ZZ('Boşluk','Konunun baktığı yöne **yer bırak**. Koşan adamın önü kapalıysa duvara çarpar.',i='nefes',**cer(),a=ob('kisi',165,235,s=1,adim=1,yuz='duz'),b=ob('ok',210,150,x2=350,y2=150,w=4))),
 tani('Hangi taslak?',
  q3('Masada bir elma ve bir sürahi. İkisini de aynı boyda, **yan yana, ortaya** çizdin. Sayfa neden sıkıcı?',dict(**cer(),a=ob('daire',190,150,w=34,c='#c8574a'),b=ob('daire',290,150,w=34,c='#8a9aba')),['Hiçbiri baş rolde değil','Elma kırmızı olduğu için','Kâğıt yatay durduğu için'],'Birini öne al, **büyüt**, ötekini arkada yarım bırak. Büyük, orta, küçük.',['','Kalemle renk yok.','Yatay da olur.']),
  q3('Resmi bitirdin, bir şey **rahatsız** ediyor ama ne olduğunu bulamıyorsun.',dict(a=rs('hamdi',190)),['Aynada ya da ters çevirip bakarım','Her yere biraz daha gölge atarım','Çerçeveletirim'],'Ters bakınca konu susar, **denge** konuşur. 4. dersteki numara burada da iş görür; ressamlar bunun için ayna asar.',['','Sorunu bulmadan boyamak.','Cam yalnız parlatır.'])),
 kagit(T('Telefonla masanın bir fotoğrafını çek. **Kırpma** aracıyla dört ayrı çerçeve dene, her birini kibrit kutusu boyunda çiz. En iyisini tam sayfaya büyüt.',**{f'k{i}':kt(80+i*106,145,str(i+1),92,66,'#fffdf6',cc='#5a5046',z1=22) for i in range(4)})),tag='Öğren')

# ───────── 22
defter=D('defter','Defter tutmak',8,
 A('Yetmiş üç yaşında bir başlangıç',
  F('Hokusai 70’lerinde yazdı: “**Yetmiş yaşından önce** çizdiklerimin kayda değeri yok. 73’ümde hayvanların, otların yapısını biraz anladım. 90’ımda sırrına ereceğim; 110’umda her nokta **canlı** olacak.”','fuji'),
  F('Bu ise ünlü olmayan birinin, Mary King Longfellow’un defteri: gazete okuyan biri, bir akşam. **Sergi için değil**, bakmak için. Defterin işi budur.','yatan')),
 B('kartlar','Defterin beş kuralı',
  ZZ('Yırtma','Kötü sayfa da kalır. Üç ay sonra ilerlemenin **kanıtı** o sayfadır.',i='1',a=ob('rzsayfa',225,145,ad='ezber')),
  ZZ('Tarih yaz','Köşeye gün, yer, süre: “**12 dk**, vapur”. Bir yıl sonra fotoğraftan çok şey hatırlatır.',i='2',a=ob('belge',240,145,w=150,h=190,t='vapur\n12 dk',z1=20)),
  ZZ('Küçük taşı','Cebe giren defter **kullanılır**; büyük defter evde bekler.',i='3',a=kt(240,150,'cep',90,120,'#c9a46a',z1=22)),
  ZZ('On dakika','Her gün on dakika, pazar günü iki saatten iyidir. Yerini sabitle: **kahve soğurken**.',i='4',**KG,a=fig('fincan',240,145,b=210,vur=0)),
  ZZ('Kopya serbest','Ustaların eskizini kopyala, altına “**…’den**” yaz. Herkes böyle öğrendi. Kendininmiş gibi paylaşmak ise başka şey.',i='5',a=rs('eskiz',340))),
 B('zaman','Dört haftalık yol',
  ZZ('1. hafta','**Çizgi ve ölçü.** Her gün iki dakika ısınma, sonra tek nesne: önce kutusu, sonra kendisi. Ters bir kopya.',**KG,a=fig('bardak',240,145,b=220,vur=0)),
  ZZ('2. hafta','**Hacim ve ufuk.** Kibrit kutusu, raftaki bardaklar, koridor. Her sayfada önce ufuk.',a=ob('rzkacis',240,145,tip='kutu',uf=-70,fark=0)),
  ZZ('3. hafta','**Işık.** Bir lamba, bir yumurta, bir elma. Yalnız üç ton. Sonra tarama.',**KG,a=ob('rzkure',240,130,w=70,kat=5)),
  ZZ('4. hafta','**İnsan.** Otuz saniyelik figürler, kendi elin, aynadaki yüzün. Ayın son günü ilk günkü nesneyi **bir daha** çiz.',**KG,a=fig('kosu',240,145,b=220,vur=0))),
 tani('Tıkandığında',
  q3('On gündür çiziyorsun, **her şey kötüleşti** gibi. Ne oluyor?',dict(**ODA,a=kisi(140,240,yuz='uzgun'),b=ob('belge',330,140,w=140,h=150)),['Gözüm elimden hızlı gelişti','Yeteneğim bitti','Kalemim eskidi'],'Hatayı artık **görüyorsun**; bu bir ilerleme. El bir iki hafta sonra yetişir. İlk sayfaya bakıp devam et.',['','Tükenen bir şey değil.','Suçu kaleme atmak eski bir gelenektir.']),
  q3('Bir çizime iki saat verdin, **oranı** yanlış. Gölgelere başlamak üzeresin.',dict(**KG,a=ob('rzbas',190,145,kat=0)),['Durur, oranı düzeltirim','Gölge hatayı örter','Çok emek var, dokunmam'],'Yanlış temele güzel duvar örülmez. Önce **büyük**, sonra küçük; her aşamada geri dönmek serbest.',['','Tam tersine, hatayı aydınlatır.','Emek, çizimin doğruluğunu değiştirmez.'])),tag='Öğren')

# ───────── 23
son=D('son','Aynı fincan, başka göz',9,
 A('Başladığın yere dön',
  F('İlk derste bir fincanı **ezberden** çizmiştin. Şimdi karşında duruyor. Acele etme; önce yalnız bak. Ağzın elipsi ne kadar yassı? Taban nasıl? Kulpun **deliği** ne şekil?','fincan'),
  T('Sıra: dış **kutu** (en–boy), eksen, iki elips, yanlar, kulpun boşluğu. En son gölge: ışık nereden geliyor?',yeni=1,**KG,a=fig('fincan',240,145,b=230,adim=5,vur=0))),
 dict(t='rzdefter',h='Son fincan',b='Fotoğrafa bakarak çiz. Bitirince ilk derstekiyle **yan yana** koyacağım.',g='ciz-fincan',kut=[.37,.12,.5,.68],en=6,sakla='son',mad=['En ile boyu önce ölçtüm','Ağız elips, uçları yuvarlak','Taban da kavisli','Kulpu boşluğundan çizdim','Işığın yönünü seçtim'],ex='Eldeki parmak aynı, aradaki tek fark **bakmak**. Bu sayfanın ekran görüntüsünü al, defterinin ilk sayfasına yapıştır.'),
 fms('Bir aksaklık, bir ders','Çiziminde şunu gördün. Hangi araca uzanırsın?',[('o','Kalemle ölçmek'),('b','Boşluğa bakmak'),('t','Üç ton'),('u','Ufuk çizgisi')],
  ('🪑','Sandalyenin bacakları birbirine girdi','b','Aradaki şekillerin **adı yok**: beyin karışamaz.','Bacakları değil, neyi çizersin?'),
  ('🧍','Uzaktaki adamlar cüce gibi','u','Aynı boydaki başlar aynı çizgide.','Başlar nerede olmalı?'),
  ('🌫️','Her şey aynı grilikte','t','Bir yer boş kâğıt, bir yer **en siyah**.','Gözünü kıs.'),
  ('🍾','Şişe tombul çıktı','o','En boya **kaç kez** sığıyor?','Kolunu uzat.'),
  ('🏢','Binanın çatısı yukarı kaçıyor','u','Ufkun üstündeki çizgiler ona doğru **iner**.','Göz hizan nerede?'),
  ('🙂','Portre güzel ama başkası','o','Benzerlik **aralıklardadır**.','Gözden çeneye?')),
 tani('Yola çıkarken',
  q3('Yarın sabah on dakikan var. Bu kurstan sonra **ilk** ne yaparsın?',dict(**KG,a=fig('fincan',240,140,b=200,vur=0)),['Kahvaltı masasından bir şey çizerim','Pahalı bir kalem seti araştırırım','Daha iyi bir konu beklerim'],'Konu önündedir: fincan, anahtar, zeytin tabağı. Bakılınca **hiçbir şey sıradan değildir**.',['','HB kalem ve fatura arkası yeter.','İyi konu, bakılan konudur.']),
  q3('Biri defterine bakıp “**vay, yeteneklisin**” dedi. Dürüst cevap?',dict(**ODA,a=kisi(140,240),b=ob('balon',300,120,t='yeteneklisin!')),['“Bakmayı öğrendim”','“Evet, doğuştan”','“Yok, çok kötü”'],'Sen de on yaşında bırakmıştın. Ona bir kalem uzat; **ters bir fincanla** başlasın.',['','İlk fincanını göster.','Kendine haksızlık. Son sayfaya bak.'])),tag='Yap')

ID='cizim-yapmak'
U=[('Bölüm 1: Görmek','Sembolü bırak, gördüğünü çiz.',[basla,alet,cizgi,ters,olcme,bosluk]),
 ('Bölüm 2: Hacim ve uzaklık','Cisimler, elipsler, ufuk, kaçış noktaları.',[hacim,elips,ufuk,kacis,kutu]),
 ('Bölüm 3: Işık','Ton, gölge, tarama, yüzey.',[ton,isik,tarama,doku]),
 ('Bölüm 4: Canlılar','Yüz, beden, el, hayvan, ağaç.',[yuz,parca,beden,el,canli]),
 ('Bölüm 5: Kendi sayfan','Düzen, defter ve ilk fincanın dönüşü.',[komp,defter,son])]
for u in U:
  for l in u[2]:
    for s in l['steps']:
      for t in s.get('tur',[]):
        if 'is_' in t: t['is']=t.pop('is_')
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Çizim yapmak',sub='',cat='hobi',icon='✏️',theme='mor',hero='cizim',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,U,
 sub='“Ben çizemem” diyenler için. Parmağınla çiz, sayfa ölçsün: ters kopya, gözle oran, kaçış noktası, beş ton ışık, otuz saniyede insan. İlk derste çizdiğin fincan son derste karşına çıkar.',
 review=[dict(k='Sembol',v='Beynin “göz” sözcüğünden uydurduğu hazır şekil; bakmadan çizilir.'),dict(k='Negatif boşluk',v='Nesnenin çubukları arasındaki şekiller. Adı olmadığı için doğru görülür.'),dict(k='Oran ölçmek',v='Kol dümdüz, tek göz kapalı: en, boya kaç kez sığıyor?'),dict(k='Elips kuralı',v='Daire göz hizasına yaklaştıkça yassılır; taban ağızdan dolgundur.'),dict(k='Ufuk',v='Çizenin göz yüksekliği. Aynı boydaki herkesi aynı yerden keser.'),dict(k='Kaçış noktası',v='Paralel ve uzaklaşan çizgilerin ufukta buluştuğu yer.'),dict(k='Ton',v='Açıklık koyuluk. Görmek için gözünü kıs.'),dict(k='Koyu çekirdek',v='Kürede en koyu bölge; kenarda değil, biraz içeridedir.'),dict(k='Tarama',v='Çizgi sıklığıyla ton vermek; yüzeyin kavisini izler.'),dict(k='Yüzün yarısı',v='Gözler, tepe ile çenenin tam ortasındadır.'),dict(k='Hareket çizimi',v='Önce bütün bedenin tek kavisi, en son baş ve eller.'),dict(k='El ölçüsü',v='Bilekten parmak ucuna, çeneden saç çizgisine kadar.')])
