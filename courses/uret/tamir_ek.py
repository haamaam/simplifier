"""Evde tamirat: derinleştirme (27 Aralık 2026). ev-tamiri.py bunu içeri alır.
Kira: 6098 sayılı Türk Borçlar Kanunu m. 301, 305, 317. Kombi basıncı 1–1,5 bar: üretici kılavuzlarının ortak aralığı."""
from ortak import *
F=FF('tmr-')
EVD=dict(zf=ob('fon',240,145,z=-9,c='#efe6d6'),zz=ob('zemin',240,240,z=-8,c='#b89a72'))
def vb(x,tur,t,w=50,y=130): return ob('tmvidabas',x,y,tur=tur,w=w,t=t)

# ───────── alet
alet=D('alet','Çekmecede ne olsun?',9,
 A('On alet, işlerin çoğu',
  T('Yüz parçalık set alma: içinden on tanesini kullanırsın, gerisi yumuşak metal. Şunlar yeter: iki yıldız, bir düz tornavida, **alyan takımı**, pense, ayarlı anahtar, çekiç, metre, terazi, maket bıçağı, fener.',**EVD,a=kt(110,90,'10 alet',130,70,'#dcefdf',z1=26),b=kt(350,90,'100 parça',130,70,'#f6d9cf',z1=24)),
  F('**Ayarlı anahtar** (kurbağacık) tek başına bir takım. Kural: ağzı somuna **boşluksuz** kapat ve gücü sabit çeneye ver. Boşlukla çevirirsen köşeleri yersin, sonra usta bile sökemez.','anahtar'),
  F('**Alyan**: altıgen çubuk. Dolap, bisiklet, sandalye; paketin içinden hep bir tane çıkar. Kısa ucuyla sık, uzun ucuyla hızlı çevir.','alyan')),
 A('Yıldız sandığın iki ayrı şey',
  F('Vidanın yalama olmasının bir numaralı nedeni güç değil, **yanlış uç**. “Yıldız” dediğimiz en az üç ayrı baş var.','yildiz'),
  T('**PH**: düz bir artı. **PZ**: artının arasında dört **ince çizgi** daha. Mobilya vidalarının çoğu PZ’dir. PH uçla çevirirsen tutar gibi yapar, tam sıkarken dışarı atar.',yeni=1,a=vb(130,'ph','PH: çizgisiz',58),b=vb(350,'pz','PZ: çizgili',58)),
  T('Bir de **Torx**: altı köşeli yıldız; elektronik, araba, yeni mobilya. Doğru uç başın içinde **kendi durur**: vidayı ucuna takıp ters çevir, düşmüyorsa doğru.',yeni=1,a=vb(130,'torx','Torx',58),b=vb(350,'alyan','Alyan',58))),
 dict(t='tmvida',h='Hangi uç?',tur=[
  dict(b='Yeni aldığın dolabın kapak vidası. Artının arasında **ince çizgiler** görüyorsun.',bas='pz',ex='**PZ2**: mobilyada en sık görülen. Çekmecende tek uç duracaksa bu olsun.'),
  dict(b='Prizin kapağındaki vida. Düz bir artı, çizgi yok.',bas='ph',ex='**PH2**. Prizde önce **sigorta**, sonra tornavida.'),
  dict(b='Gözlük değil ama küçük: oyuncağın pil kapağı. Artı, ama **minik**.',bas='phk',ex='**PH1**. Biçim doğru, boy da doğru olmalı: büyük uç kanala girmez, küçük uç köşeleri yer.'),
  dict(b='Kahve makinesinin arkası. Altı kollu bir çiçek gibi.',bas='torx',ex='**Torx**. Bazılarının ortasında bir de çıkıntı olur: “burayı açma” demektir.')]),
 tani('Vida inat ediyor',
  q3('Vidanın başı **yalama** olmuş, uç boşa dönüyor.',dict(a=vb(240,'ph','',62)),['Araya lastik koyar, bastırıp yavaş çeviririm','Daha hızlı ve güçlü çeviririm','Çekiçle vururum'],'Kalın bir paket lastiğini başın üstüne ser, ucu bastır. Lastik boşluğu doldurur. Olmazsa **pense** ile başından tut.',['','Kalan köşeyi de yersin.','Vidayı değil duvarı söker.']),
  q3('Paslı somun kıpırdamıyor. Elinde ayarlı anahtar var.',dict(a=ob('resim',240,140,n='tmr-anahtar',w=170,cer=1)),['Pas sökücü sıkar, on dakika beklerim','Anahtarın sapına boru takıp yüklenirim','Isıtırım, çakmakla'],'Sıvı dişe **sızsın** diye bekle. Sonra önce azıcık sık, sonra gevşet: pas kırılır.',['','Cıvata başından kopar.','Yanında conta, gaz, boya olabilir.'])),tag='Yap')

# ───────── tablo
tablo=D('tablo','Ölç, işaretle, as',9,
 A('Bir kez ölç, iki kez pişman ol',
  F('**Su terazisi**: sıvının içindeki kabarcık hep en yukarı kaçar. İki çizginin ortasındaysa düz. Terazinin kendisi bozuk olabilir: aynı yerde **ters çevirip** bak; kabarcık aynı yerdeyse güven.','terazi'),
  T('Evin zemini, tavanı, kapısı genelde düz **değildir**. Rafı teraziye göre asarsan tavana göre eğri görünebilir. Yakında uzun bir çizgi varsa (kapı üstü, süpürgelik) göz **ona** bakar.',yeni=1,**EVD,a=ob('cizgi',60,60,x2=420,y2=74,c='#8a8172',w=5),b=ob('cizgi',140,150,x2=340,y2=150,c='#8a6a42',w=9),c=yazi(240,190,'terazide düz, göze eğri',18,G1))),
 A('Göz hizası sayısı',
  T('Müzelerin sırrı: resmin **ortası** yerden yaklaşık **145 cm**. Herkes fazla yükseğe asar. Koltuğun üstündeyse alt kenar, sırttan bir karış yukarıda dursun.',**EVD,a=kisi(120,c='#6b7f9a'),b=ob('cizgi',150,150,x2=430,y2=150,c=Yy,w=3,dash=1),c=kt(330,150,'',110,80,'#9ac0d8'),d=yazi(210,142,'145',18,Yy)),
  T('Çivinin yeri çerçevenin üstü **değil**. Arkadaki tel, asılınca gerilip yukarı çıkar: teli parmağınla yukarı çek, tepeden kaç santim aşağıda? Bu **kanca payı**.',yeni=1,a=kt(240,150,'',200,150,'#e6d3b0'),b=ob('cizgi',160,130,x2=240,y2=100,c='#6b6054',w=3),c=ob('cizgi',240,100,x2=320,y2=130,c='#6b6054',w=3),d=ob('daire',240,100,w=5,c=K),e=yazi(300,94,'↕ pay',18,OR)),
  T('Hesap: göz hizası + çerçevenin **yarı boyu** − kanca payı. 145 + 30 − 8 = 167. Kâğıda bir kez yaz, bütün eve yeter.',yeni=1,a=yazi(240,140,'145 + yarı boy − pay',36,OR))),
 dict(t='tmtablo',h='Çiviyi nereye?',tur=[
  dict(b='Kanepenin **ortasına** tek tablo: 80 × 60 cm. Tel, tepeden 8 cm aşağıda duruyor.',dv=360,en=80,boy=60,ip=8,n=1,ar=0,mer=145,kol=[60,260],ex='(60 + 260) ÷ 2 = **160**; 145 + 30 − 8 = **167**.'),
  dict(b='Boş duvara **üç** çerçeve, her biri 40 × 50. Araları 10 cm, hepsi duvarda ortalı. Pay 5 cm.',dv=300,en=40,boy=50,ip=5,n=3,ar=10,mer=145,ex='Toplam 140. (300 − 140) ÷ 2 = 80, ilk çerçevenin ortası **100**. 145 + 25 − 5 = **165**.')]),
 tani('Son dokunuş',
  q3('Tablo her kapı çarpınca **eğriliyor**.',dict(**EVD,a=kt(240,140,'',150,100,'#9ac0d8')),['Alt köşelere hamur yapıştırıcı','Daha kalın ve uzun bir çivi çakarım','Her hafta düzeltirim'],'İki çivi de çözer: tel iki noktaya oturur, dönemez.',['','Tek nokta yine döner.','Ömür boyu iş.']),
  q3('Çivi yok, **kiradasın**, delik istemiyorsun. Çerçeve 1 kilo.',dict(**EVD,a=kt(240,140,'1 kg',150,100,'#e0b070',z1=26)),['Sökülebilen yapışkan şerit','Çift taraflı bant, bol bol','Sıcak silikonla duvara'],'Paketteki **kiloya** bak, yarısını say. Duvarı alkolle sil, bir saat bekle. Sökerken şeridi **aşağı** çek.',['','Boyayı sıvayla birlikte söker.','İkisi de kopar.'])),tag='Yap')

# ───────── kapak
kapak=D('kapak','Yamuk dolap kapağı',8,
 A('Üç vida, üç yön',
  T('Mutfak kapağı sarkınca çoğu kişi “eskidi” der. Oysa her menteşede **ayar vidaları** var; iki dakikalık iş. Kapağı aç, menteşeye bak: önde bir, arkada bir, bazen üstte bir vida.',**EVD,a=kt(150,140,'',120,190,'#f4efe4'),b=kt(300,150,'',120,190,'#fbf7ee')),
  T('**Yan vida** (öndeki) kapağı sağa sola iter. Yalnız üsttekini çevirirsen kapak **döner**; ikisini birden çevirirsen **kayar**. **Yükseklik** vidası kaldırır indirir. Arkadaki vida dolaptan uzaklığını ayarlar.',yeni=1,a=kt(90,140,'yan\n← →',120,80,'#dfe6f2',z1=22),b=kt(240,140,'yükseklik\n↑ ↓',130,80,'#fff1cc',z1=22),c=kt(395,140,'derinlik\nileri geri',130,80,'#dcefdf',z1=20))),
 dict(t='tmmentese',h='Kapağı düzelt',tur=[
  dict(b='Sağdaki kapağın **üstü** ortaya yaslanmış, altı iyi. Hangi vida?',u=-2,a=0,y=0,ex='Yalnız **üst** menteşenin yan vidası. Çeyrek turla başla, bak, sonra bir çeyrek daha.'),
  dict(b='Kapak düz duruyor ama iki kapağın **arası açık**; bir de biraz alçak.',u=2,a=2,y=-1,ex='İki yan vida aynı yöne, sonra yükseklik. **Önce düzlük, sonra yer.**'),
  dict(b='Sarkmış kapak: üstü dışa, altı içe kaçmış, alçak.',u=2,a=-1,y=-2,ex='Üç ayar birden. Kapağın ağırlığı üst menteşeyi çeker; en çok **üst** vida gevşer.')]),
 B('kartlar','Kapının ve çekmecenin dili',
  ZZ('Vida yuvası boşaldı','Menteşe vidası dönüyor ama tutmuyor. Deliğe tutkallı **kürdan** ya da kibrit çöpü doldur, kuruyunca kes, yeniden vidala.',i='dönüyor, tutmuyor',**EVD,a=vb(150,'pz','',44),b=yazi(320,140,'+ kürdan',28,OR)),
  ZZ('Çekmece takılıyor','Rayı sil, kırıntıyı al, kuru **mum** ya da silikon sprey sür. Yağ sürme: toz toplar, bir ayda macun olur.',i='ray',a=kt(240,130,'ray',260,40,'#c9ced6',z1=20),b=kt(240,180,'mum ✓   yağ ✗',240,50,'#fff1cc',z1=20)),
  ZZ('Kapı sürtüyor','Nerede sürttüğünü bul: araya **kâğıt** gezdir, sıkıştığı yeri işaretle. Menteşeyi sıkmak çoğu zaman yeter. Yazın sürtüp kışın rahatlayan kapı **nemden** şişiyordur; sonbaharı bekle.',i='kâğıt testi',**EVD,a=kt(240,130,'',110,200,'#b98b4a')),
  ZZ('Kilit zor dönüyor','Anahtara **kurşun kalem** sür, sok çıkar: grafit kuru yağdır. Sıvı yağ kilidi bir yıl sonra kilitler.',i='kurşun kalem',a=yazi(240,130,'grafit',44,G1))),
 tani('Elinle yokla',
  q3('Kapı **kendi kendine kapanıyor**. Kilit, menteşe sağlam.',dict(**EVD,a=kt(240,130,'',110,200,'#b98b4a')),['Menteşe pimine hafif eğim veririm','Alışırım, kapının altına terlik koyarım','Kapıyı rendelerim'],'Üst menteşenin pimini çıkar, sert zeminde çekiçle **azıcık** eğ, geri tak: sürtünme kapıyı tutar.',['','Yer çekimi var.','Aralık büyür, sorun kalır.']),
  q3('Kapağın üç menteşesi var; **ortadaki** kırıldı. Kapak hâlâ duruyor.',dict(**EVD,a=kt(240,140,'',130,200,'#fbf7ee')),['Aynısını alır, onu değiştiririm','Bütün dolabı yenilerim','Öyle bırakırım, kalan iki tanesi yeter'],'Eski menteşeyi yanında götür: yuva çapı genelde **35 mm**. Yük kalan ikisine binince onlar da gider.',['','Bir parça ucuz, dolap değil.','Bir yıl sonra kapak kucağında.'])),tag='Yap')

# ───────── silikon
silikon=D('silikon','Silikon ve derz',9,
 A('Siyahlaşan çizgi',
  F('Duş teknesinin, lavabonun, tezgâhın kenarındaki esnek beyaz çizgi: **silikon**. Su geçirmez, esner. Üç beş yılda ömrü biter: siyahlaşır, kenarından kalkar. Alt komşunun tavanı onunla başlar.','silikon'),
  T('Üstüne yenisini **çekme**. Silikon hiçbir şeye, en çok da eski silikona yapışmaz. İşin yüzde sekseni sökmek, silmek, **kurutmak**; çekmek beş dakika.',yeni=1,a=cb(130,150,'sök, sil, kurut','%80',c='#c98a3a'),b=cb(330,40,'çek','%20',c='#5fb36a')),
  T('Banyo için “**sıhhi tesisat**” ya da “küf önleyici” yazanı, mutfak tezgâhı için “gıda” yazanı al. Boyanacak yere silikon değil **akrilik mastik**: silikonun üstü boya tutmaz.',yeni=1,a=kt(120,140,'banyo\nsilikon',150,90,'#dfe6f2',z1=24),b=kt(350,140,'boyanacak\nakrilik',160,90,'#fff1cc',z1=24))),
 dict(t='isle',h='Eskisini sök, hazırla',b='Duş teknesinin kenarı siyah. Maket bıçağı, plastik kazıyıcı, alkol, bant. **Sırayla**.',a=dict(**EVD,y=yazi(240,130,'eski, siyah silikon',26,K)),**{'is':[
  dict(t='İki kenarından bıçakla kes, şerit hâlinde çek',ok='Uzun şeritler geldi.',a=dict(y=dict(t='şeritler çıktı',c=G1))),
  dict(t='Kalan artığı plastik kazıyıcıyla al',er='Önce büyük parça.',ok='Metal kazıyıcı akrilik tekneyi **çizerdi**.',a=dict(y=dict(t='artık yok'))),
  dict(t='Alkolle sil, bir gece kuru bırak',er='Artığın üstünden silmek boşuna.',ok='Bu gece kimse duş almasın. Islak yere silikon **tutmaz**.',a=dict(y=dict(t='kuru ve yağsız',c=Yy))),
  dict(t='İki yanına kâğıt bant çek, 6 mm aralık bırak',er='Islak yüzeyde bant da tutmaz.',ok='Kenarlar cetvel gibi olacak.',a=dict(y=dict(t='bant çekildi',c=Yy))),
  dict(t='Tekneyi suyla doldur, sonra çek',er='Önce hazırlığı bitir.',ok='Su dolunca tekne bir iki milimetre **çöker**. Boşken çekilen silikon, ilk banyoda yırtılır.',a=dict(y=dict(t='dolu tekne',c=MV)))]},ex='Tekneyi doldurmayı çoğu usta bile atlar. Silikon kuruyana kadar, **24 saat**, su içinde kalsın.'),
 dict(t='tmsilikon',h='Çizgiyi çek',b='Sabit hız her şeydir. Baştan sona yaklaşık **altı saniye**.',ex='Şimdi parmağını sabunlu suya batırıp tek seferde düzle, bandı silikon **ıslakken** çek, 24 saat suya değdirme.'),
 A('Fayansın arası',
  F('Fayansların arasındaki çizgi **derz**: çimento. Kirlenir, dökülür. Dökülen yeri kazı, derz dolguyu yoğurt kıvamında yedir, lastik malayla **çapraz** sıyır, yirmi dakika sonra nemli süngerle sil.','derz'),
  T('Yalnız kirliyse dökme: **karbonat hamuru** ve diş fırçası. Köşelerde (duvar–duvar, duvar–tekne) derz değil **silikon** olur: orası oynar, çimento çatlar.',yeni=1,a=kt(120,140,'düz yüzey\nderz',150,90,'#efe8da',z1=24),b=kt(350,140,'köşe\nsilikon',150,90,'#dfe6f2',z1=24))),
 tani('Küf ve kaçak',
  q3('Üç ay önce yenilenen silikon yine **siyah nokta** yaptı.',dict(a=ob('tmcatlak',240,145,tur='nem')),['Banyo kurumuyor: fan ve kapı','Silikon sahteydi, daha pahalısını çekerim','Üstüne beyaz boya sürerim'],'Küf suya değil **neme** yerleşir. Duştan sonra camı sil, fanı yarım saat çalıştır, kapıyı aralık bırak.',['','Hangisini çeksen aynı.','Boya silikonda durmaz.']),
  q3('Fayansa vurunca biri **boş ses** veriyor ama çatlak yok.',dict(**EVD,a=kt(180,140,'',90,90,'#eaf2f5'),b=kt(280,140,'tok tok',90,90,'#eaf2f5',z1=20)),['Yapışkanı bırakmış: izlerim, oynarsa sökerim','Hemen kırarım','Arkasında gizli bölme var'],'Tek boş fayans yıllarca durabilir. Yanındakiler de boşsa ya da **kabarıyorsa** dökülecek demektir.',['','Yerine aynısını bulman zor.','Yalnız hava.'])),tag='Yap')

# ───────── delik
delik=D('delik','Duvardaki delik',8,
 B('kartlar','Büyüklüğe göre',
  ZZ('Çivi deliği','Hazır macun, parmağın ya da ıspatulayla bas, fazlasını sıyır. Kuruyunca hafif zımpara. Beş dakika.',i='0–5 mm',a=ob('daire',240,140,w=8,c='#4a4038')),
  F('Dübel deliği: dübeli **çekip çıkar** (vidayı yarım sok, penseyle çek). Derinse iki kat macun: ilki kururken çöker, ikincisi düzler.','macun','Dübel deliği','6–12 mm'),
  ZZ('Yumruk kadar','Alçıpanda kapı kolunun açtığı delik. Arkası boş, macun içeri düşer. **Yama filesi** ya da küçük bir alçıpan parçası gerekir.',i='5–15 cm',a=ob('daire',240,140,w=52,c='#4a4038')),
  ZZ('Kapıdan büyük','Levha değişir. Köşesi ıslaksa ya da yumuşaksa delik sonuç, neden **su**; önce kaçağı bul.',i='dur',a=ob('carpi',240,140,w=50))),
 dict(t='isle',h='Kapı kolunun deliği',b='Alçıpan duvarda avuç içi kadar delik. Elinde yapışkanlı yama filesi, macun, ıspatula, zımpara, boya. **Sırayla**.',a=dict(**EVD,d=ob('daire',240,140,w=46,c='#3a332a'),y=yazi(240,225,'delik',18,G1)),**{'is':[
  dict(t='Kenardaki kopuk kâğıdı kes, tozu sil',ok='Kabarık kâğıt macunun altından yine çıkardı.',a=dict(y=dict(t='temiz kenar'))),
  dict(t='Yama filesini ortalayıp yapıştır',er='Tozlu yere file de yapışmaz.',ok='File, macunun **iskeleti**.',a=dict(d=dict(c='#cfc8b8'),y=dict(t='file'))),
  dict(t='İnce bir kat macun, filenin dışına taşır',er='File yokken macun içeri düşer.',ok='Kalın sürseydin çatlardı. İnce kat, geniş alan.',a=dict(d=dict(c='#e6e0d2',w=62),y=dict(t='1. kat'))),
  dict(t='Kuruyunca ikinci kat, daha geniş',er='İlk kat ıslakken kazınır.',ok='Kenarı **sıfıra** indir: tepsi değil, tepecik gibi.',a=dict(d=dict(c='#efeae0',w=80),y=dict(t='2. kat'))),
  dict(t='Zımpara, astar, boya',er='Boya her izi gösterir; önce düzle.',ok='Feneri duvara **yandan** tut: gölge varsa bir tur daha zımpara.',a=dict(d=dict(c='#f2ede2',w=80),y=dict(t='kayboldu',c=Yy)))]},ex='Aynı delik bir daha açılmasın: kapının arkasına beş liralık bir **tampon**.'),
 A('Boya neden belli oluyor?',
  T('Aynı renkle dokundun, yine de leke. Üç neden: eski boya **solmuş**, macunlu yer fazla emmiş, rulo yerine fırça kullanmışsın. Çare: astar, aynı rulo, ve gerekirse duvarı **köşeden köşeye** boyamak.',**EVD,a=kt(240,130,'',300,140,'#e8dfc8'),b=kt(250,130,'',70,50,'#f0e8d2')),
  T('Boya kutusunun dibinden bir kavanoz ayır; üstüne oda, tarih, **renk kodu** yaz. Beş yıl sonra kendine teşekkür edersin.',yeni=1,a=kt(240,140,'Salon\nN 402 · 2026',200,110,'#fff1cc',z1=24))),
 tani('Duvar okuması',
  q3('Ev sahibi çıkarken “bütün **çivi delikleri** için boya parası” istiyor. Üç yıl oturdun.',dict(**EVD,a=kisi(150,c='#6b7f9a',t='sen'),b=kisi(330,c='#8a5a3a',t='ev sahibi')),['Delikleri kapatır, gerisini ödemem','Boyayı komple yaptırırım, sorun çıkmasın','Depozitoyu hiç istemem'],'Kanun: kiracı **olağan kullanımdan** doğan eskimeden sorumlu değil. Girişteki fotoğraflar işini görür. Kiranın kimin cebinden çıktığını ileride ayrıca göreceğiz.',['','Üç yıllık boya zaten eskir.','Senin paran.']),
  q3('Macunu sürdün, ertesi gün **çatladı**.',dict(a=ob('tmcatlak',240,145,tur='kil')),['İnce katlarla yeniden sürerim','Macun bozuk çıkmış, yenisini alırım','Üstünü bantla kapatırım'],'Macun kururken küçülür; kalın olan **kendini yırtar**. Bir kerede 3 milimetreyi geçme.',['','Büyük olasılıkla değil.','Bandın gölgesi görünür.'])),tag='Yap')

# ───────── petek
petek=D('petek','Kalorifer ve soğuk oda',9,
 A('Peteğe elini gezdir',
  F('Petek, içinden sıcak su geçen metal bir kutu. Derdini **nerede soğuk olduğuyla** söyler. Elini üstten alta, girişten uca gezdir.','petek'),
  T('**Üst soğuk, alt sıcak**: hava var, su oraya çıkamıyor. **Alt soğuk, üst sıcak**: dipte çamur birikmiş. **Hepsi soğuk**, ötekiler sıcak: vana kapalı ya da sıkışmış. **Bütün ev soğuk**: sorun kombide.',yeni=1,a=kt(75,120,'üst\nsoğuk',100,80,'#a9cfe0',z1=20),b=kt(185,120,'alt\nsoğuk',100,80,'#c9b48e',z1=20),c=kt(295,120,'hepsi\nsoğuk',100,80,'#c9ced6',z1=20),d=kt(405,120,'bütün\nev',100,80,'#f6d9cf',z1=20),e=yazi(75,190,'hava',18,OR),f=yazi(185,190,'çamur',18,OR),g=yazi(295,190,'vana',18,OR),h=yazi(405,190,'kombi',18,OR)),
  F('**Termostatik vana**: sayılar sıcaklık değil, hedef: 3 yaklaşık 20 derece. Oda ısınınca kendini kısar. 5’e getirmek odayı **daha hızlı** ısıtmaz, yalnız daha çok ısıtır. Yazın 5’te bırak, iğnesi sıkışmasın.','termostat')),
 dict(t='tmkombi',h='Hava al, basınç ver',b='Peteğin üstü soğuk, kombinin göstergesi düşük. Önce petekteki **havayı** al, sonra kombiyi **1,2–1,5 bar** arasına doldur. Kombi kapalı, su ılık.',bas=1.0,ex='Sıra önemli: hava çıkınca basınç **düşer**, o yüzden doldurma sonda. Gösterge birkaç haftada bir düşüyorsa bir yerde **kaçak** var; doldurup durma.'),
 A('Isı nereden kaçıyor?',
  T('Bir evin ısısı duvardan, pencereden, tavandan ve **aralıklardan** kaçar. En ucuzu aralıklar: mum alevini pencere kenarında gezdir; titrediği yere yapışkanlı **fitil**. On dakika, birkaç yüz lira.',a=cb(90,120,'duvar',''),b=cb(200,100,'pencere',''),c=cb(310,70,'tavan',''),d=cb(410,80,'aralık','ucuz!',c='#5fb36a')),
  T('Plastik pencerenin kanadında yaz–kış ayarı vardır: kenarındaki **yuvarlak pimleri** alyanla çevir, kanat contaya daha sıkı basar. Kışın sık, yazın gevşet; conta ömrü uzar.',yeni=1,**EVD,a=kt(240,130,'',170,190,'#dfe9ee'),b=ob('daire',326,80,w=9,c='#8a919e'),c=ob('daire',326,130,w=9,c='#8a919e'),d=ob('daire',326,180,w=9,c='#8a919e')),
  T('Peteğin önüne koltuk, üstüne uzun perde koyma: odayı değil **camı** ısıtırsın. Peteğin arkasındaki dış duvara parlak yüzlü bir levha, soğuk evde işe yarar.',yeni=1,**EVD,a=kt(330,170,'',90,110,'#f4f1ea'),b=kt(220,190,'koltuk',90,70,'#7f9bb8',z1=18),c=ob('carpi',240,80,w=20))),
 tani('Oda ısınmıyor',
  q3('Bir petek buz, ötekiler sıcak. Termostatik vana **3’te**, hava da yok.',dict(a=ob('resim',240,140,n='tmr-termostat',w=250,cer=1)),['Başlığı söker, iğneyi oynatırım','Kombinin sıcaklığını en yükseğe alırım','Peteği değiştiririm'],'Yazın aynı yerde duran iğne **yapışır**. Başlık elle sökülür; altındaki pim basınca inip kalkmalı. Pense ile çekme, su fışkırır.',['','Öteki odalar hamam olur.','Beş dakikalık iş için.']),
  q3('Kombi basıncı her **üç günde** 0,8’e düşüyor.',dict(a=cb(130,150,'pazartesi','1,4'),b=cb(330,84,'perşembe','0,8',c='#c8553d')),['Kuru peçeteyle kaçağı ararım','Üç günde bir doldururum','2,5’e kadar doldururum, uzun süre gider'],'Peçete ıslanan yeri gösterir. Bulamazsan **genleşme tankı** ya da kombi içi: servis.',['','Her yeni su, yeni kireç ve pas.','Isınınca 3’ü aşar, yere akar.'])),tag='Yap')

# ───────── kombi / gaz
gaz=D('gaz','Görünmeyen tehlike',8,
 A('Gazın kokusu var, zehrin yok',
  T('Doğalgaz kokusuzdur; koku **bilerek** eklenir. Duyarsan: elektrik düğmesine **dokunma** (açma da kapatma da kıvılcım yapar), telefon kullanma, vanayı kapat, pencereyi aç, çık, **187’yi dışarıdan** ara.',**EVD,a=kt(110,90,'düğme ✗',140,60,'#f6d9cf',z1=20),b=kt(270,90,'vana ✓',140,60,'#dcefdf',z1=20),c=kt(400,90,'cam ✓',110,60,'#dcefdf',z1=20),d=kt(240,180,'dışarıdan 187',240,64,'#fff1cc',z1=26)),
  F('**Karbonmonoksit** ise kokmaz, görünmez. Kötü yanan soba, tıkalı baca, kapalı yerde mangal üretir. Baş ağrısı, bulantı, uyku; “hepimiz üşüttük” sanılır. Dedektörü **yatak odasının yakınına** koy.','karbon')),
 karar('Kış gecesi',
  dict(z='Saat 23.00',b='Yayladaki evdesiniz. Lodos esiyor, soba yanıyor. Eşin “**başım çatlıyor**” diyor, çocuk da halsiz. Senin de miden bulanıyor.',a=dict(**dict(GECE,zz=ob('zemin',240,240,z=-8,c='#8a93b0')),a=kisi(120,c='#6b7f9a',yuz='uzgun',t='sen'),b=kisi(230,c='#8a5a6a',kad=1,uzun=1,yuz='uzgun',t='eşin'),c=ob('kutu',390,180,w=80,h=110,t='soba',c='#4a4038',tc='#fff',z1=18)),
   o=[['Pencereleri açar, herkesi dışarı çıkarırım','Üçü birden hasta olunca akla **CO** gelir. Lodos bacayı tersine çevirmiş.'],['Ağrı kesici verip yatırırım','Uyku, bu zehrin **istediği** şey. Şans eseri dedektör çaldı; hemen çıktınız.']]),
  dict(z='Dışarıda',b='Temiz havada biraz açıldınız. Çocuk hâlâ uykulu.',a=dict(c=None,d=ob('ev',390,240,s=1.2)),
   o=[['112’yi ararım, “CO olabilir” derim','Ekip parmaktan ölçtü, hastanede **oksijen** verildi. “Açık hava yeter” demek yanıltır.','son','Doğru cümle'],['Geçti, içeri dönelim','Baca aynı baca. Geri dönen, ikinci kez **daha çabuk** etkilenir.','son','Aynı oda']]),
  ex='Yılda bir **baca temizliği**, lodosta soba söndürmek, uyumadan ateşi bitirmek. Mangal, küçük jeneratör ve tüplü ısıtıcı kapalı yerde **asla**.'),
 fms('Sen mi, servis mi?','Kombi ve ocakta sınır çizgisi. Kural: gaz ve baca **yetkilinin**.',[('s','Kendim'),('u','Yetkili')],
  ('🎚️','Basınç göstergesine bakıp su eklemek','s','Doldurma vanasını **kapatmayı** unutma.','Gaza dokunuyor musun?'),
  ('🔥','Kombinin alevi sarı ve titrek yanıyor','u','Temiz yanma **mavidir**. Sarı alev CO demek; kapat, servis çağır.','Alevin rengi ne söyler?'),
  ('🌬️','Peteklerin havasını almak','s','Altına bardak, eline bez.','İçinden ne çıkar?'),
  ('🧰','Ocağı taşırken gaz hortumunu değiştirmek','u','Sızdırmazlık testi yetkilinin işi; sigorta da onu sorar.','Yanlış yaparsan ne olur?'),
  ('🧽','Ocak gözünün tıkanan deliklerini iğneyle açmak','s','Soğukken, kürdanla değil **iğneyle**; kürdan kırılıp kalır.','Gaz kapalı mı?')),
 tani('Sessiz işaretler',
  q3('Kombinin durduğu mutfakta pencereyi **bantla** kapattın, ısı kaçmasın diye. Bir de menfez vardı.',dict(**EVD,a=kt(240,120,'menfez',150,80,'#c9ced6',z1=24)),['Menfezi açık bırakırım: ateş hava ister','Onu da kapatırım, soğuk geliyor','Yarısını kapatırım, orta yol'],'Hava bulamayan alev **CO** üretir. O delik yanlışlıkla yapılmadı.',['','En sık ölüm nedeni.','Yarım hava, yarım yanma.']),
  q3('Dedektör gece yarısı **bir kez** bip dedi, sustu. On dakika sonra yine.',dict(a=ob('resim',240,140,n='tmr-karbon',w=260,cer=1)),['Pili bitiyor: değiştiririm','Tehlike var, evden kaçarım','Bozuk, fişten çekerim'],'Tek ve aralıklı bip **pil**, art arda dört bip **tehlike**. Kılavuzdaki iki sesi bir kez dinle.',['','Kaçmak zarar vermez ama sesin dilini öğren.','Susturulan bekçi.'])),tag='Yap')

# ───────── makine
makine=D('makine','Beyaz eşya servisten önce',9,
 A('Beş dakikalık bakışlar',
  F('Servis çağrılarının önemli bölümü beş dakikalık işlerden: tıkalı **filtre**, kıvrılmış hortum, kapanmayan kapak, çocuk kilidi. Önce **fişi çek**, sonra şu sırayla bak: elektrik, su, yol, kapak.','makine'),
  T('Çamaşır makinesi titreyip **yürüyorsa** ayakları teraziye al: köşesine bastır, oynayan ayağı çevir, kilit somununu sık. Yeni alındıysa: arkadaki **nakliye cıvataları** söküldü mü?',yeni=1,**EVD,a=kt(240,150,'',130,160,'#f4f1ea'),b=ob('daire',240,155,w=42,c='#8fb8cf'),c=ob('daire',185,234,w=7,c=K),d=ob('daire',295,234,w=7,c=K)),
  T('Buzdolabının kapağına bir **kâğıt para** sıkıştır, çek: kolayca çıkıyorsa conta tutmuyor, motor durmadan çalışır. Contayı ılık sabunlu suyla sil; çoğu yalnız kirli.',yeni=1,**EVD,a=kt(200,140,'',130,200,'#e8edf2'),b=kt(320,140,'₺',70,40,'#a9cf9a',z1=24))),
 dict(t='isle',h='Makine suyu boşaltmıyor',b='Çamaşırlar suyun içinde, kapak kilitli. Alt köşede küçük bir kapak var: **pompa filtresi**. Tepsi, havlu, fener.',a=dict(**EVD,m=kt(240,140,'',140,170,'#f4f1ea'),c=ob('daire',240,140,w=46,c='#5f9ec4'),y=yazi(240,250,'içi su dolu',18,G1)),**{'is':[
  dict(t='Fişi çek, su vanasını kapat',ok='Su ile elektrik yan yana: ilk iş hep bu.',a=dict(y=dict(t='fiş çekildi'))),
  dict(t='Alt kapağı aç, tepsiyi ve havluyu koy',er='Fiş takılıyken elini içeri sokma.',ok='Suyun **on litreye** yakını gelecek.',a=dict(y=dict(t='tepsi hazır'))),
  dict(t='Yanındaki ince hortumu tepsiye boşalt',er='Tepsi olmadan açarsan mutfak göl olur.',ok='Bazılarında bu hortum yok; o zaman filtreyi **azar azar** gevşet.',a=dict(c=dict(c='#c9ced6'),y=dict(t='su boşaldı'))),
  dict(t='Filtreyi sola çevirip çıkar, temizle',er='İçi doluyken açma.',ok='Bir bozuk para, iki toka, bir de çorap. **Suçlular**.',a=dict(y=dict(t='toka, para, tüy'))),
  dict(t='Yuvaya fenerle bak, pervaneyi parmağınla çevir',er='Filtre çıkmadan yuva görünmez.',ok='Dönüyor. Dönmese arada bir şey sıkışmıştı.',a=dict(y=dict(t='pervane dönüyor'))),
  dict(t='Filtreyi tam sık, boş programda dene',er='Önce yuvayı temizle.',ok='Yarım sıkılan filtre **damlatır**: ilk beş dakika başında dur.',a=dict(c=dict(c='#8fb8cf'),y=dict(t='çalışıyor',c=Yy)))]},ex='Bu filtreyi üç ayda bir temizle. Bulaşık makinesininki **ayda bir**: dibindeki süzgeç yağ tutar, bardaklar kumlu çıkar.'),
 B('kartlar','Ses ve kodun anlamı',
  ZZ('Bulaşıkta kireç','Bardaklar **beyaz tozlu**: tuz bitmiş ya da su sertliği ayarı düşük. Sirkeyle silince çıkıyorsa kireç, çıkmıyorsa cam **aşınmış** (sıcak ve fazla deterjan).',i='beyaz bardak',a=kt(240,140,'tuz + ayar',220,90,'#dfe6f2',z1=28)),
  ZZ('Kurutma uzun sürüyor','Tüy filtresi her seferde, **yoğuşturucu** ayda bir. Dolu tüy, hem para hem yangın riski.',i='tüy',a=kt(240,140,'tüy = yangın',220,90,'#f6d9cf',z1=26)),
  ZZ('Buzdolabı terliyor','Arkadaki delik tıkalı: erimiş buzun suyu dışarı değil **içeri** akar. İnce bir çubuk ve ılık su açar.',i='içeride su',a=kt(240,140,'arka delik',220,90,'#dfe6f2',z1=28)),
  ZZ('Ekrandaki harf','“E18”, “F05”… Kılavuz ya da marka + kod diye arama: çoğu “su almıyor” ya da “boşaltmıyor”. Servise kodu **söyle**; parçayla gelsinler.',i='hata kodu',a=yazi(240,150,'E 18',64,K))),
 tani('Servis geldi',
  q3('Servis: “**Kart yanmış**, yeni makinenin yarı fiyatı.” Makine sekiz yaşında.',dict(**EVD,a=kisi(150,c='#6b7f9a',t='sen'),b=kisi(330,c='#3b5a7a',sapka='kasket',t='servis')),['İkinci bir fiyat almak isterim','Hemen yaptırırım, vakit kaybetmem','Makineyi atarım'],'Değişen parçayı **isteme hakkın** var. Kural: yarı fiyatı geçen ve ömrünün yarısını bitirmiş alet için yenisini düşün.',['','Beş dakikalık telefon.','Belki de sigortası atmış bir karttır.']),
  q3('Çamaşır makinesi **kokuyor**, çamaşır da.',dict(a=ob('resim',240,140,n='tmr-makine',w=160,cer=1)),['90 derecede boş çalıştırırım','Her yıkamada daha çok yumuşatıcı koyarım','Parfümlü deterjana geçerim'],'Hep 30 derecede yıkanan makinede **bakteri tabakası** oluşur. Yumuşatıcı onu besler.',['','Yemeği vermiş olursun.','Kokuyu örter.'])),tag='Yap')

# ───────── deprem
deprem=D('deprem','Evi sarsıntıya hazırla',10,
 A('Bina ayakta, eşya devrilir',
  T('Orta şiddette bir depremde yaralanmaların çoğu yıkılan binadan değil, **devrilen eşyadan** olur. Bina için mühendis gerekir; dolap için bir matkap, dört vida, yarım saat.',**EVD,a=kt(130,130,'dolap',70,200,'#c98a5a',z1=18),b=ob('kutu',330,205,w=150,h=50,t='yatak',c='#7f9bb8',z1=18)),
  T('Devrilir mi? **Derinliğini boyuna böl.** Kitaplık 30 ÷ 200 = 0,15: ufak sarsıntıda gider. Komodin 40 ÷ 50 = 0,8: kalır. Kabaca **0,5’in altı** şüpheli.',yeni=1,a=cb(130,190,'kitaplık','0,15',c='#c8553d',w=36),b=cb(330,56,'komodin','0,8',c='#5fb36a',w=66)),
  T('Bağlarken: **L demiri** ya da kayış, dolabın üstünden duvara. Vida dolabın **iskeletine** girsin, arkasındaki ince levhaya değil. Televizyona kayış, tabloya kapalı kanca; üst raflara ağır koyma.',yeni=1,**EVD,a=kt(160,140,'',80,190,'#c98a5a'),b=ob('cizgi',120,46,x2=120,y2=240,c='#8a8172',w=6),c=ob('cizgi',120,60,x2=170,y2=46,c=Yy,w=6),d=yazi(330,80,'L demiri',24,Yy))),
 dict(t='tmdevril',h='Üç bağlantı, altı eşya',b='Yatak odası. Elinde yalnız **üç** bağlantı takımı var. Yatağın üstüne ve kapının önüne hiçbir şey düşmesin.',n=3,g=0.5,es=[
   dict(ad='Kitaplık',w=30,h=190,x=196,yer='yatak',c='#c98a5a'),dict(ad='Gardırop',w=58,h=205,x=366,yer='yatak',c='#a9794a',yon=-1),dict(ad='Ayakkabılık',kisa='ayakkabılık',w=20,h=110,x=104,yer='kapi',c='#d8b98a',yon=-1),
   dict(ad='Komodin',w=42,h=52,x=162,yer='yatak',c='#8a6a42'),dict(ad='Şifonyer',w=48,h=86,x=412,yer='bos',c='#b98b5a'),dict(ad='Boy aynası',kisa='ayna',w=8,h=150,x=450,yer='bos',c='#a9cfe6')],
  ex='Kitaplık, gardırop, ayakkabılık. Ayna da devrilir ama **boş köşeye**; yine de camı koridorda kırılmasın, yarın onu da bağla. En ucuz önlem bedava olanı: yatağı dolabın **düşeceği yerden** çek.'),
 B('kartlar','Çantada, duvarda, aklında',
  ZZ('Yatağın altı','Bir poşette **ayakkabı, fener, düdük**. Depremde gece kesiklerinin çoğu yerdeki camdan.',i='poşet',a=kt(240,140,'ayakkabı + fener + düdük',360,80,'#fff1cc',z1=22)),
  ZZ('Üç vana','Gaz, su, elektrik: kapatılacak üç yer, evdeki **herkes** bilsin. Ama gaz kokusu yoksa ve hat sağlamsa kapatmak şart değil; açmayı yetkili yapar.',i='gaz su elektrik',a=kt(110,140,'gaz',110,70,'#f6d9cf',z1=26),b=kt(240,140,'su',110,70,'#dfe6f2',z1=26),c=kt(370,140,'elektrik',120,70,'#fff1cc',z1=24)),
  ZZ('Çanta','Kişi başı günde 3 litre su, ilaç, belge fotokopisi, nakit, powerbank, radyo. Yılda iki kez, **saat başı** yenile: 1 Mart ve 1 Eylül gibi.',i='72 saat',a=yazi(240,140,'72 saat',56,OR)),
  ZZ('Buluşma yeri','Telefon hatları kilitlenir; **mesaj** ve internet geçer. Şehir dışından bir akraba “santral” olsun: herkes ona yazar.',i='kime yazacağız?',**EVD,a=ob('kalabalik',240,240,n=4))),
 tani('Sarsıntı başladı',
  q3('Üçüncü kattasın, oda sallanıyor. Yanında **sağlam bir masa** var, kapı beş adım.',dict(**EVD,a=kt(330,190,'masa',150,70,'#a9794a',z1=20),b=kisi(120,yuz='saskin',c='#6b7f9a',t='sen')),['Çöker, masanın altına girerim','Koşarak merdivenden inerim, dışarı çıkarım','Kapının kirişinde dururum'],'Merdiven binanın **en zayıf** yeridir, kapı kasası bugünkü evlerde korumaz. Yürüyebildiğin sarsıntıda bile yere düşen cam seni bekler.',['','En çok yaralanan yer.','Eski kerpiç evlerden kalma öğüt.']),
  q3('Sarsıntı bitti. Duvarda **kolondan** geçen eğik bir çatlak var, sıva dökülmüş.',dict(a=ob('tmcatlak',240,145,tur='kose')),['Çıkar, hasar tespitini beklerim','Sıvayı kapatır, dikkatli otururum','Yalnız o odayı kullanmam'],'Artçı, zayıflamış binayı ikinci kez dener. e-Devlet’ten **hasar tespit** başvurusu yapılır.',['','Bakamadığın şey düzelmez.','Kolon bütün katların.'])),tag='Yap')

# ───────── misafir
misafir=D('misafir','Davetsiz misafirler',8,
 A('Kim, nereden, neden?',
  T('Böcek ilacı en son iş. Önce üç soru: **ne yiyor, nereden içiyor, nereden giriyor?** Yemek, su, delik. Üçünden ikisini kapatırsan çoğu gider.',a=kt(100,140,'yemek',120,80,'#f6d9cf',z1=26),b=kt(240,140,'su',120,80,'#dfe6f2',z1=26),c=kt(380,140,'delik',120,80,'#c9b48e',z1=26))),
 B('kartlar','Dört yüz',
  F('**Alman hamamböceği**: açık kahve, 1,5 santim, mutfakta. Gündüz görüyorsan kalabalık. Sprey yayar; **jel yem** yuvaya taşınır. Apartmanda tek daire yetmez, bütün kolon.','hamam','Hamamböceği','mutfak'),
  F('**Karınca**: iz bırakarak yürür. Sirkeli bezle **izi sil**, deliğe jel yem koy. Yürüyenleri öldürmek yuvaya dokunmaz.','karinca','Karınca','sıra'),
  F('**Un güvesi**: mutfakta uçan küçük kelebek. Unu, bulguru, kuruyemişi aç: ağ gibi iplik varsa at. Dolabı süpür, sirkeyle sil, kalanı **kavanoza** al, bir hafta dondur.','guve','Güve','kavanoz'),
  ZZ('Fare','Kalem sığan delikten geçer. Deliği **çelik tel ve alçıyla** kapat; köpüğü kemirir. Dışkıyı süpürme: ıslat, sil, eldiven tak.',i='kalem kadar delik',**EVD,a=ob('sican',240,236,s=1.4))),
 tani('Hangisi, ne yapmalı?',
  q3('Gece mutfağın ışığını yaktın, tezgâhta **iki üç böcek** kaçıştı. Dairen temiz.',dict(a=ob('resim',240,140,n='tmr-hamam',w=260,cer=1)),['Jel yem ve yönetime haber: bütün kolon','Sprey sıkıp kapıyı kapatırım','Temizim, bizden değildir, boş veririm'],'Borular boyunca katlar arası gezerler. Spreyle dağılan, **komşuya** gidip döner.',['','Kaçan kurtulur.','Kimden olduğu önemli değil.']),
  q3('Yatakta sabah **sıra hâlinde** kızarıklık, çarşafta küçük koyu noktalar.',dict(**EVD,a=ob('kutu',240,190,w=260,h=70,t='yatak',c='#f4efe4',z1=20)),['Tahtakurusu: 60 derece yıkar, uzman çağırırım','Sivrisinektir, kovucu sürerim','Yatağı sokağa atarım'],'Dikişlere fenerle bak: elma çekirdeği kadar. Sokağa atılan yatak onları **mahalleye** dağıtır.',['','Sivrisinek sıra yapmaz, leke bırakmaz.','Çoğu komodinde ve duvar aralığında.']),
  q3('Yazın sivrisinek. Balkonda **saksı altlıkları** var.',dict(**EVD,a=kt(240,180,'altlık: su',200,50,'#8cc8ea',z1=20)),['Haftada bir suları dökerim','Her gece spreyle uyurum','Pencereyi hiç açmam'],'Sivrisinek yumurtadan **bir haftada** çıkar. Bir bardak durgun su yeter. Sonra sineklik.',['','İlacı sen de solursun.','Temmuzda zor.'])),tag='Yap')

# ───────── kira
kira=D('kira','Kim öder: kiracı mı, ev sahibi mi?',8,
 A('Kanunun kısa cevabı',
  T('Borçlar Kanunu’nun mantığı basit: evi **oturulabilir** tutmak ev sahibinin işi. Günlük temizlik ve **ufak bakım** kiracının. Bozan sensen, sen ödersin.',a=kt(125,130,'ev sahibi\nkombi, tesisat,\nçatı, eskiyen',200,130,'#dfe6f2',z1=19),b=kt(355,130,'kiracı\nampul, conta,\nfiltre, kırdığı',200,130,'#fff1cc',z1=19)),
  T('Arızayı **hemen ve yazılı** bildir: mesaj yeter. Bildirmezsen büyüyen zarardan sorumlu olursun. Makul sürede yapmazsa yaptırıp kiradan düşme hakkın doğabilir; büyük işte önce bir **avukata** sor.',yeni=1,**EVD,a=ob('balon',150,110,t='Kombi arızalı,\nfotoğraf ekte.'),b=ob('balon',340,190,t='Gördüm.'))),
 fms('Fatura kime?','Sözleşmede özel bir madde yok, bozan da yok.',[('e','Ev sahibi'),('k','Kiracı')],
  ('🔥','On iki yıllık kombinin anakartı bitti','e','Eskime, evin kendi derdi.','Günlük bakım mı bu?'),
  ('💡','Ampul yandı, musluk contası eskidi','k','Ufak bakım.','Kaç liralık iş?'),
  ('🪟','Çocuğun topu camı kırdı','k','Bozan öder.','Kim yaptı?'),
  ('💧','Duvarın içindeki boru patladı','e','Ana tesisat. Ama suyu **kapatmak** ve haber vermek senin görevin.','Oturulabilirlik kimin işi?'),
  ('🧹','Kombinin yıllık bakımı','k','Olağan kullanımın bakımı genelde kiracıya düşer; yetkili fişini sakla.','Her yıl yapılan şey?'),
  ('🎨','Beş yıl sonra solmuş duvar boyası','e','Olağan eskime. “Boyalı teslim” maddesi tartışmalıdır, sözleşmeye bak.','Eskiten kullanım mı, zaman mı?')),
 soh('Ev sahibiyle mesaj','Nermin','ev sahibi; iyi niyetli ama “bakarız” demeyi sever',
  ['Merhaba, nasılsın? Aylar oldu görüşmedik :)',('İyiyim. Kombi dünden beri çalışmıyor, videosu ekte','“Eyvah, bu soğukta. Hangi marka? Servisi arayayım.”'),('Bu nasıl ev, donuyoruz!','“Önce bir sakin… Ne oldu?” Yarım saat gönül almakla geçti.')],
  ['Servis “kart değişecek” demiş. Yarısını sen versen?',('Kombi 12 yıllık; eskime bakımdan sayılmıyor','“Haklısın, ben sorayım dedim.”'),('Olur, yarısı benden','Ödedin. Altı ay sonra aynı kart yine gitti, yine yarısı senden.')],
  ['Ustayı **sen** çağırır mısın, ben şehir dışındayım. Parayı sonra hallederiz.',('Çağırırım; tutarı ve “kiradan düşülecek”i buraya yazar mısın?','“5.400 TL, ocak kirasından düş.” Ekran görüntüsünü sakladın.'),('Tamam, hallederiz','Ocakta kira tam istendi. “Hangi para?”')]),
 tani('Girerken, çıkarken',
  q3('Yeni eve giriyorsun, anahtar elinde, ev **boş**. İlk on dakika?',dict(**EVD,a=ob('ev',240,240,s=1.8)),['Her odanın videosunu çeker, ev sahibine yollarım','Perde ölçüsü alırım','Hemen eşyaları taşırım'],'Çizik, leke, çalışmayan priz: tarihli video, **depozitonun** sigortasıdır. Sayaçları da çek.',['','O da olur, videodan sonra.','Eşyanın arkası artık görünmez.']),
  q3('Çıkıyorsun; duvara astığın **raflar** var.',dict(**EVD,a=ob('cizgi',140,110,x2=340,y2=110,c='#8a6a42',w=10)),['Söker, delikleri kapatırım','Bırakırım, hediye olsun','Söker, delikleri bırakırım'],'Ya aldığın hâle getir ya da **yazılı** onay al. Macun yirmi dakika, depozito bir aylık kira.',['','Ev sahibi istemeyebilir.','Kesintinin bahanesi hazır.'])),tag='Öğren')

# ───────── sınav
sinav=D('sinav','Bir cumartesi, dokuz arıza',11,
 karar('Yazlık açılıyor',
  dict(z='09.00',b='Altı aydır kapalı yazlık. Kapıyı açtın: **kanalizasyon** kokusu. İçerisi karanlık, sigorta kapalı.',a=dict(**EVD,a=kisi(120,c='#6b7f9a',t='sen'),b=ob('ev',350,240,s=1.6)),
   o=[['Bütün giderlere birer bardak su, camlar açık','Sifonlar kurumuştu. On dakikada koku kesildi.'],['Hemen gaz kaçağı diye 187’yi ararım','Ekip geldi, güldü: “Sifon.” Yine de aramakla **yanlış** yapmadın; emin değilsen ara.']]),
  dict(z='10.00',b='Suyu açtın. Banyodan **şırıl şırıl** ses geliyor. Mutfak musluğundan kahverengi su.',a=dict(b=ob('tmrez',350,150,s=0.7,h=0.9,kac=1)),
   o=[['Önce sese bakar, suyu akmaya bırakırım','Rezervuarın klapesi kurumuş, kaçırıyor. Kahverengi su üç dakikada duruldu, süzgeci temizledin.'],['Kahverengi suyla bardak yıkarım','Pas ve kum perlatörü tıkadı; şimdi iki işin var.']]),
  dict(z='14.00',b='Komşu yardım istiyor: “Dolabım **sallanıyor**, bir vida atıver.” Duvar vurunca boş ötüyor, torun dolabın dibinde oynuyor.',a=dict(b=kt(350,140,'dolap',80,200,'#c98a5a',z1=18)),
   o=[['Alçıpan dübeli ve L demiri alır, öyle bağlarım','Kelebek dübel, üstten iki nokta. Çekiştirdin, oynamadı.','son','Usta eli'],['Elimdeki plastik dübelle bir vida','Akşam torun tutundu, vida **çıktı**. Dolap yavaş devrildi, kimse altında değildi.','son','Bir vida']]),
  ex='Üç işte de aynı alışkanlık: **önce arızayı bul**, sonra doğru parçayı seç, sonra dene.'),
 fms('Hangi malzeme?','Çekmeceyi aç.',[('s','Silikon'),('d','Derz dolgu'),('m','Macun'),('k','Kürdan ve tutkal')],
  ('🚿','Tekne ile duvarın köşesi','s','Oynayan yer **esnek** ister.','Orası kıpırdar mı?'),('🧱','İki fayansın arası','d','Sabit yüzey, çimento.','Kıpırdar mı?'),('🖼️','Eski dübel deliği','m','İki ince kat.','Boyanacak mı?'),('🚪','Dönen menteşe vidası','k','Deliği **daralt**.','Vida neden tutmuyor?'),('🍽️','Tezgâh ile eviye arası','s','Gıdaya uygun olanı.','Su değer mi?')),
 dict(t='tmtablo',h='Son çivi',tur=[dict(b='Yemek masası duvardan **80 ile 240 cm** arasında. Üstüne iki çerçeve: 50 × 70, araları 10 cm. Pay 10 cm.',dv=340,en=50,boy=70,ip=10,n=2,ar=10,mer=145,kol=[80,240],ex='Orta 160, toplam 110, ilk çerçevenin ortası **130**. 145 + 35 − 10 = **170**.')]),
 tani('Usta kafası',
  q3('Bir tamire başladın, yarısında **anlamadığın** bir parça çıktı.',dict(**EVD,a=kisi(240,yuz='saskin',c='#6b7f9a')),['Durur, fotoğrafını çeker, sorarım','Zorlarım, bir yere oturur','Toplar, çöpe atarım'],'Her adımda **fotoğraf**: geri toplamanın haritası. Sökmeye başlamadan önce ilk kareyi çek.',['','Kırılan parça hep zorlanan parça.','Yarısı iyiydi.']),
  q3('Üç arıza aynı gün: **damlayan musluk**, sallanan priz (hafif ısınıyor), gıcırdayan kapı. Sıra?',dict(a=kt(100,140,'damla',120,70,'#dfe6f2',z1=24),b=kt(240,140,'ısınan priz',140,70,'#f6d9cf',z1=20),c=kt(385,140,'gıcırtı',120,70,'#fff1cc',z1=24)),['Priz, musluk, kapı','Musluk, kapı, priz','Kapı, musluk, priz: kolaydan zora'],'**Can, su, konfor.** Isınan prizin sigortasını kapat, elektrikçi çağır; sonra damla; en son ses.',['','Yangın beklemez.','Moral için iyi, ev için kötü.'])),tag='Yap')

REV=[dict(k='PH mi, PZ mi?',v='Artının arasında ince çizgi varsa PZ (mobilya). Yoksa PH.'),dict(k='Çivinin yüksekliği',v='145 + çerçevenin yarı boyu − kanca payı.'),dict(k='Kapak yamuk',v='Yan vidalardan yalnız birini çevir; ikisi birden kaydırır.'),dict(k='Silikonun sırrı',v='Eskisini tamamen sök, kurut, tekneyi suyla doldurup çek.'),dict(k='Petek üstü soğuk',v='Hava var: anahtarla al, sonra kombiyi 1,2–1,5 bara doldur.'),dict(k='Hepimizin başı ağrıyor',v='Karbonmonoksit olabilir: cam, dışarı, 112.'),dict(k='Devrilir mi?',v='Derinlik ÷ boy 0,5’in altındaysa duvara bağla.'),dict(k='Makine su boşaltmıyor',v='Fişi çek, alt köşedeki pompa filtresini temizle.'),dict(k='Kombi eskidi, kim öder?',v='Ev sahibi. Ufak bakım ve kırdığın senden. Hemen, yazılı bildir.')]
