"""Arabanı tanı, bakımını yap: derinleştirme (27 Aralık 2026). araba-bakimi.py bunu içeri alır.
Yakıt fiyatları İstanbul, 26 Aralık 2026: benzin 77, motorin 89, LPG 46 TL (yuvarlak). Güvenli ödeme: 27 Ağustos 2024 yönetmeliği."""
from ortak import *
F=FF('aba-')
YOL=dict(zf=ob('fon',240,145,z=-9,c='#dfe8ee'),zz=ob('zemin',240,240,z=-8,c='#8a919e'))
GAR=dict(zf=ob('fon',240,145,z=-9,c='#e6e3dc'),zz=ob('zemin',240,240,z=-8,c='#9a958c'))
US=dict(c='#3b5a7a',sapka='kasket',sc='#22384f')
def ar(x=240,s=1.3,**k): return ob('araba',x,236,s=s,**k)

# ───────── takvim
takvim=D('takvim','Bakım takvimi',9,
 A('İki saat birden işler',
  T('Her parçanın iki saati var: **kilometre** ve **zaman**. Hangisi önce dolarsa. Yağ, hiç gitmeyen arabada da yaşlanır; lastik, garajda duran arabada da çatlar.',a=kt(130,140,'km\n15.000',160,100,'#fff1cc',z1=26),b=yazi(240,150,'ya da',22,OR),c=kt(350,140,'zaman\n1 yıl',160,100,'#dfe6f2',z1=26)),
  T('Süreleri **kullanma kitapçığı** belirler; buradakiler sık görülen değerler. Kısa mesafe, sıcak, toz, dur kalk: kitapçık buna “ağır kullanım” der ve süreyi **yarıya** indirir. İstanbul trafiği tam olarak budur.',yeni=1,**YOL,a=ar(130,1),b=ar(300,1),c=ar(440,1))),
 dict(t='abtakvim',h='Bugün hangisi?',tur=[
  dict(b='Altı yaşında, şehir arabası. Zamanı **gelmiş** olanların hepsini seç, gelmeyeni seçme.',km=62000,**{'is':[['Yağ ve filtresi',15000,12,9000,14],['Hava filtresi',30000,24,12000,14],['Fren hidroliği',60000,24,22000,30],['Triger seti',120000,72,62000,71],['Polen filtresi',15000,12,16000,10]]},ex='Yağ **zamandan**, fren sıvısı zamandan, polen filtresi kilometreden. Triger için bir ay kaldı: şimdiden para ayır.'),
  dict(b='Uzun yol arabası, dört yaşında. Kilometre hızlı akıyor.',km=128000,**{'is':[['Yağ ve filtresi',15000,12,15500,5],['Triger seti',120000,72,128000,48],['Soğutma suyu',150000,60,128000,48],['Buji',60000,48,8000,3],['Fren balatası (kontrol)',30000,24,31000,12]]},ex='Yaşı genç ama **triger** 8 bin kilometredir ödünç zamanla dönüyor. Listenin en pahalı unutkanlığı o.')]),
 B('kartlar','Üç küçük filtre',
  ZZ('Hava filtresi','Motorun burnu. Kutuyu tutan iki mandal, filtre çıkar, ışığa tut: ışık geçmiyorsa değiştir. **On dakikalık** iş; takarken kenar lastiği otursun.',i='motor',**GAR,a=kt(240,140,'mandal ×2',200,90,'#3a3f49',tc='#fff',z1=26)),
  F('**Polen filtresi**: senin burnun. Çoğu arabada torpidonun arkasında, alet istemez. Tıkanınca cam buğulanır, klima cılız üfler, içeri koku siner. Üstündeki ok **hava yönü**.','polen','Polen filtresi','sen'),
  F('**Buji**: benzini ateşleyen kıvılcım. Ucu yıpranınca sabah zor çalışır, rölantide titrer, yakıt artar. Dizelde buji yok; onun yerine **ısıtma bujisi** vardır.','buji','Buji','kıvılcım')),
 tani('Takvim tutmak',
  q3('Araban yılda yalnız **4 bin** kilometre yapıyor. Yağı ne zaman değişir?',dict(a=cb(150,60,'km','4.000'),b=cb(330,160,'süre','12 ay',c='#c8553d')),['Yılda bir','15 bini doldurunca, yani dört yılda','Rengi kararınca'],'Kısa mesafede motor **ısınmaz**, yağın içindeki su buharlaşmaz. Az giden araba yağı daha çok yorar.',['','Dört yıllık yağ, çamura döner.','Dizelin yağı ilk gün kararır.']),
  q3('Bakım kaydını **nerede** tutarsın?',dict(a=ob('belge',240,140,w=170,h=160,t='fatura',z1=28)),['Fatura fotoğrafı, tarih ve kilometreyle','Aklımda, zaten bir araba','Ustanın defterinde'],'Satarken o klasör **para** eder: “bakımlı” demek herkesin sözü, faturası senin kanıtın.',['','Üç yıl sonra kaç bindeydi?','Usta taşınır, defter kaybolur.'])),tag='Yap')

# ───────── fren
fren=D('fren','Fren: ısıya çevrilen hız',9,
 A('Hız nereye gidiyor?',
  F('Tekerlekle dönen **disk**, onu iki yandan sıkan **kaliper** (kırmızı parça). Hareket yok olmaz, **ısıya** döner. 100’den ani durmak, diski yaklaşık 150 derece ısıtır.','disk'),
  F('Sıkan parça **balata**. Üstündeki sürtünme katmanı yeniyken 10–12 mm, **3 milimetrede** değişir. Jantın arasından fenerle bakılır. İnce metal çığlığı, uyarı dilidir: “bu hafta değiştir”.','balata')),
 dict(t='abfren',h='Dağdan in',b='Bolu Dağı gibi uzun bir iniş, **5 kilometre**. Fren **420 dereceyi**, hız **88’i** geçmesin. Vites senin, pedal senin.',km=5,ex='Doğrusu: inişe girmeden küçük vites, motor tutsun; hızlanınca **kısa ve kararlı** fren, sonra bırak soğusun. Otomatikte de aynı: M, L ya da B konumu.'),
 A('Pedal ne söylüyor?',
  T('**Sünger gibi, dibe gidiyor**: hidrolikte hava ya da su var. **Direksiyon titriyor**: disk eğilmiş. **Araba bir yana çekiyor**: bir kaliper sıkışmış. **Pedal sert, araba durmuyor**: servo çalışmıyor, dur ve çektir.',a=kt(120,90,'sünger → sıvı',210,60,'#dfe6f2',z1=18),b=kt(360,90,'titreme → disk',210,60,'#fff1cc',z1=18),c=kt(120,190,'çekme → kaliper',210,60,'#dcefdf',z1=18),d=kt(360,190,'sert → dur!',210,60,'#f6d9cf',z1=18)),
  T('**Fren hidroliği** havadan nem çeker. İçine su karışınca kaynama noktası düşer: uzun inişte kaynar, baloncuk yapar, pedal **boşa** gider. İki yılda bir değişmesinin nedeni bu; kilometreyle ilgisi yok.',yeni=1,a=cb(150,170,'yeni','230°',c='#5fb36a'),b=cb(330,105,'3 yıllık','150°',c='#c8553d')),
  T('El frenini kışın çekili bırakma: ıslakken **donup** yapışır. Düz yerde vitese tak. Uzun park için de aynısı: balata diske paslanır, ilk harekette “tak” der.',yeni=1,**dict(YOL,zf=ob('fon',240,145,z=-9,c='#dfeaf2')),a=ar(),b=yazi(240,60,'−8°',40,MV))),
 tani('Frenin sesi',
  q3('Sabah ilk frende **gıcırtı**, iki üç frenden sonra kayboluyor.',dict(**YOL,a=ar()),['Gece nemi diski paslandırmış, olağan','Balata bitmiş, bugün hemen değişmesi gerekir','Fren yağı eksik'],'Tozlu ya da yağmurlu geceden sonra herkesin arabası yapar. **Sürüyorsa** ya da metal metale ses varsa baktır.',['','Biten balata sabah geçmez.','Eksik yağ ses yapmaz, ışık yakar.']),
  q3('Usta “balatayı değiştirdim, **diskler de** gitmiş” diyor. Nasıl anlarsın?',dict(a=ob('resim',240,140,n='aba-disk',w=230,cer=1)),['Kalınlığını kumpasla ölçtürürüm','Parlıyorsa sağlamdır, değiştirmem','Usta bilir'],'Diskin kenarında **alt sınır** yazar (min. th.). Kumpasla ölçmek on saniye. Genel fikir: iki balataya bir disk.',['','Aşınan disk de parlar.','Bilir; sen de görmek istersin.'])),tag='Yap')

# ───────── soğutma
sogutma=D('sogutma','Soğutma suyu ve kış',9,
 A('Motorun teri',
  F('Yakıtın enerjisinin yalnız üçte biri tekerleğe gider; üçte biri egzozdan, üçte biri **suya**. Su motordan ısıyı alır, bu ince petekten geçerken havaya verir. Tıkanan ya da delinen radyatör: hararet.','radyator'),
  T('İçindeki su değil, **antifrizli** karışım. Üç işi var: kışın donmaz, yazın geç kaynar, içini **paslandırmaz**. Yalnız su koymak yazın da zarar: pas ve kireç yapar.',yeni=1,a=kt(95,140,'donmaz\n−37°',130,90,'#dfe6f2',z1=22),b=kt(240,140,'kaynamaz\n+108°',130,90,'#f6d9cf',z1=22),c=kt(385,140,'paslanmaz',130,90,'#dcefdf',z1=22)),
  T('Hedef **yarı yarıya**. Bitince suyla tamamladıysan oran bozuldu. Renk marka değildir: pembe, yeşil, mavi yalnız boya; **etiketteki** tip (G12, G13…) önemli, farklı tipleri karıştırma.',yeni=1,a=cb(120,60,'%20','−9°',c='#c8553d'),b=cb(240,170,'%50','−37°',c='#5fb36a'),c=cb(360,110,'%80','azalır',c='#e0a030'))),
 dict(t='abantifriz',h='Kışa hazırla',tur=[
  dict(b='Yaz boyu suyla tamamlandı: karışım **%20**’ye düşmüş, sistem 6 litre. Biraz boşaltıp yerine **saf** antifriz koyacaksın. Kaç litre?',L=6,c0=20,ar=[45,58],ex='(50 − 20) ÷ (100 − 20) × 6 = **2,25 litre**. Motor **soğukken**, zehirlidir: kedi ve çocuk tadını sever, yere dökme.'),
  dict(b='Yaşlı bir minibüs: 10 litre, ölçü aleti **%35** diyor. Yayla gecesi −25 derece.',L=10,c0=35,ar=[46,58],ex='(50 − 35) ÷ 65 × 10 = **2,3 litre**. Oran, benzinlikteki birkaç liralık **ölçerle** görülür.')]),
 A('Su nereye gidiyor?',
  T('Kabın düzeyi yılda bir parmak düşebilir. Ayda bir tamamlıyorsan **kaçak** var: yerde renkli leke, tatlı koku, yaş döşeme (kalorifer peteği) ya da egzozdan kesilmeyen **beyaz duman** (conta).',a=kt(120,90,'yerde leke',180,60,'#dfe6f2',z1=20),b=kt(360,90,'tatlı koku',180,60,'#fff1cc',z1=20),c=kt(120,190,'yaş döşeme',180,60,'#dcefdf',z1=20),d=kt(360,190,'beyaz duman',180,60,'#f6d9cf',z1=20)),
  T('Fan çalışmıyorsa araba yolda serin, **trafikte** hararet yapar. Klimayı aç: fan dönmeli. Yolda kaldıysan kaloriferi sonuna aç: motorun ısısı içeri gelir, seni pişirir ama motoru kurtarır.',yeni=1,**YOL,a=ar(),b=yazi(240,60,'trafikte hararet → fan',22,OR))),
 tani('Kış sabahı',
  q3('−12 gece. Kalorifer yalnız **soğuk** üflüyor, ibre ise yükseliyor.',dict(m=ob('panel',240,150,lam='hararet',isi=0.92,hiz=0)),['Su donmuş ya da azalmış: durdururum','Kaloriferi kapatır devam ederim','Gaza basar ısıtırım'],'Sıcak su dolaşmıyor. Donan su bloğu **çatlatır**. Çözülene kadar ılık yerde beklet, sonra oranı ölç.',['','Asıl bilgi oydu: su gelmiyor.','Kuru dönen motor dakikalar içinde biter.']),
  q3('Yolda kaldın, su kabı boş. Yanında yalnız **içme suyu** var, motor soğudu.',dict(**YOL,a=ar(),b=kt(400,150,'su',60,80,'#8cc8ea',z1=20)),['Koyar, serviste antifrizle değiştirtirim','Antifriz yoksa hiç koymam, çektiririm','Meyve suyu da olur'],'Yolda su, susuzluktan **iyidir**. Ama kışa kalmadan karışımı düzelt.',['','Temiz su kısa yolda zarar vermez.','Şeker motoru yapıştırır.'])),tag='Yap')

# ───────── far
far=D('far','Farlar: görmek ve görünmek',8,
 A('Karşıdakini kör etme',
  T('Bagaja dört kişi yük koyunca burun kalkar, kısa far **uzun fara** döner. Direksiyonun solundaki küçük tekerlek (0–3) bunun için: yük arttıkça sayıyı büyüt. Otomatik olmayan her arabada var.',**dict(YOL,zf=ob('fon',240,145,z=-9,c='#2c3346')),a=ar(150,ters=1),b=kt(380,110,'0 1 2 3',130,60,'#3a4058',tc='#fff',z1=26)),
  T('Duvar testi: düz yerde duvara **5 metre** yanaş. Işığın üst kenarı, farın yüksekliğinden **5 santim** aşağıda olmalı; kırıldığı köşe kendi farının karşısında. Ayar vidaları farın arkasında.',yeni=1,**dict(YOL,zf=ob('fon',240,145,z=-9,c='#2c3346')),a=ar(130,1.1,ters=1),b=ob('cizgi',430,40,x2=430,y2=236,c='#6d7486',w=12),c=ob('cizgi',200,196,x2=424,y2=206,c='#fff2b0',w=4),d=yazi(300,120,'5 m',26,'#fff2b0'))),
 dict(t='abfar',h='Duvarda ayarla',tur=[
  dict(b='Ampul değişti, **sol** far gökyüzüne bakıyor.',so=[0,-3],sa=[0,0],ex='Yarım santim gibi görünen kayma, elli metre ötede **karşı sürücünün gözü**.'),
  dict(b='Hafif bir çarpmadan sonra iki far da kaçık.',so=[-2,1],sa=[1,-2],ex='Muayenede en sık takılan kalemlerden biri. Evde duvarla, sonra **istasyonda** cihazla.')]),
 B('kartlar','Ampul ve cam',
  ZZ('Ampulü kendin değiştir','Halojen: arkadan soketi çek, yay telini aç, eskisini al. Yeni ampulün **camına dokunma**: parmak yağı yakar; dokunduysan alkolle sil. İkisini birden değiştir, renkleri aynı olsun.',i='halojen',a=kt(240,140,'cama dokunma',240,90,'#fff1cc',z1=26)),
  ZZ('Sararmış far','Güneş plastiği sarartır, ışık **yarıya** iner. Diş macunu bir hafta sürer; ince zımpara seti ve **UV cilası** iki yıl.',i='sarı cam',a=cb(150,70,'sarı','yarım'),b=cb(330,150,'zımparalı','tam',c='#5fb36a')),
  ZZ('LED ampul takmak','Halojen için yapılmış fara LED takınca ışık dağılır, herkesi kör eder; muayenede **kalır**. Fabrikadan LED olan başka.',i='yasak bölge',a=ob('carpi',240,140,w=46)),
  F('**Silecek**: lastiği altı ayda sertleşir. İz bırakıyorsa önce sil: çoğu yalnız kirli. Buz tutmuş cama çalıştırma, lastiği yırtılır; gece kolunu kaldır ya da araya karton koy.','silecek','Silecek','altı ay')),
 tani('Gece yolu',
  q3('Sinyali verince **iki kat hızlı** tıklıyor.',dict(m=ob('panel',240,150,lam='',isi=0.5,hiz=50)),['O taraftaki bir ampul yanmış','Aküm çok güçlü','Elektrik sistemi arızalı, çektiririm'],'Araba böyle haber verir. İn, dörtlüleri yak, **çevresini dolaş**.',['','Güç hızı değiştirmez.','İki dakikalık ampul.']),
  q3('Cam içeriden **buğulanıyor**, silsen de geri geliyor.',dict(**YOL,a=ar(),b=yazi(240,60,'~ ~ ~',34,MV)),['Klimayı açar, sıcak üfletir, dış havaya alırım','İç havaya alır, camı kapatırım','Bezle silerim, sürerken'],'Klima yalnız soğutmaz, **kurutur**. Kışın da çalıştır. Sürekli oluyorsa polen filtresi ya da ıslak paspas.',['','Nefesin içeride döner.','Tek elle, yağlı iz kalır.'])),tag='Yap')

# ───────── vites
vites=D('vites','Vites ve debriyaj',8,
 A('Kavrayan disk',
  F('Motor hep döner, teker bazen durur. Arada **debriyaj** diski var: pedala basınca ayrılır, bırakınca kavrar. Bu disk balata gibi aşınır; ömrünü kilometre değil **ayağın** belirler.','debriyaj'),
  T('Onu bitiren üç alışkanlık: ayağı pedalda **dinlendirmek**, yokuşta gazla **tutmak**, ışıkta birinci viteste basılı beklemek. Işıkta boşa al, ayağını çek; yokuşta el freni.',yeni=1,a=kt(90,140,'dinlenen\nayak',130,90,'#f6d9cf',z1=22),b=kt(240,140,'yokuşta\ngazla tutma',150,90,'#f6d9cf',z1=20),c=kt(390,140,'ışıkta\nbasılı',130,90,'#f6d9cf',z1=22))),
 B('kartlar','Dört tür otomatik',
  ZZ('Tork konvertörlü','Klasik otomatik: arada disk yerine **sıvı**. Yumuşak, dayanıklı. Yağı 60–80 bin kilometrede değişmeli; “ömürlük” yazsa da.',i='sıvıyla',a=kt(240,140,'yağ',160,90,'#dfe6f2',z1=30)),
  ZZ('Çift kavramalı','İki debriyaj, iki grup vites: biri sürerken öteki hazır bekler. Hızlı. Zayıf yeri **dur kalk**: kuru tip olanı trafikte ısınır; ayağını frenden azıcık çekip sürünme.',i='DSG, EDC, DCT',a=kt(150,140,'1 3 5',130,80,'#dcefdf',z1=28),b=kt(330,140,'2 4 6',130,80,'#fff1cc',z1=28)),
  ZZ('CVT','Basamak yok: iki koni, bir kayış. Gazda motor aynı sesi çıkarır, araba hızlanır. Kaygan tırmanış ve **çekme** sevmez.',i='kayışlı',a=ob('daire',160,140,w=40,c='#8a919e'),b=ob('daire',320,140,w=26,c='#8a919e'),c=ob('cizgi',160,100,x2=320,y2=114,c='#3a3f49',w=7),d=ob('cizgi',160,180,x2=320,y2=166,c='#3a3f49',w=7)),
  ZZ('Yarı otomatik','Bildiğin düz vites; debriyaja **robot** basar. Ucuz, sarsar. Yokuşta geri kayabilir: el freni.',i='robotlu',a=kt(240,140,'robot + debriyaj',260,80,'#efe8da',z1=26))),
 dict(t='isle',h='Debriyaj kaçırıyor mu?',b='Satın alacağın düz vites arabada test ediyorsun. Boş ve düz bir yer, el freni sağlam. **Sırayla**.',a=dict(**YOL,a=ar(),y=yazi(240,60,'motor çalışıyor',22,G1)),**{'is':[
  dict(t='El frenini sonuna kadar çek',ok='Araba kıpırdamayacak.',a=dict(y=dict(t='el freni çekili'))),
  dict(t='Debriyaja bas, üçüncü vitese tak',er='Önce arabayı sabitle.',ok='Bilerek büyük vites: motor zorlansın.',a=dict(y=dict(t='3. vites'))),
  dict(t='Debriyajı yavaşça bırak, biraz gaz ver',er='Vites takmadan bir şey ölçemezsin.',ok='Şimdi kulağın motorda.',a=dict(y=dict(t='debriyaj kalkıyor'))),
  dict(t='Motor stop etti mi, dönmeye devam mı etti?',er='Pedalı bırakmadan sonuç çıkmaz.',ok='**Stop ettiyse** disk sağlam: kavradı. Dönmeye devam ediyorsa kayıyor: birkaç bin kilometresi kalmış.',a=dict(y=dict(t='stop etti: sağlam',c=Yy)))]},ex='Bu testi arka arkaya yapma; diski ısıtır. Sürerken belirtisi: devir yükselir, araba **hızlanmaz**.'),
 tani('Şanzıman konuşuyor',
  q3('Yokuşta gaza bastın: devir fırladı, araba **aynı hızda**. Hafif yanık kokusu.',dict(m=ob('panel',240,150,lam='',isi=0.55,hiz=60)),['Debriyaj kayıyor','Vites kutusu dağılmış','Benzin bitiyor'],'Devir var, itiş yok: aradaki disk **tutmuyor**. Düz yolda idare eder, yokuşta bırakır.',['','O zaman ses ve takılma olurdu.','Bitseydi devir düşerdi.']),
  q3('Otomatik arabayı yokuşa park ediyorsun. Sıra?',dict(**YOL,a=ar()),['El freni, freni bırak, sonra P','P’ye al, bırak, istersem el freni','N’de bırak, el freni yeter'],'Yoksa bütün ağırlık P’nin küçük **çelik diline** biner; sabah “gank” diye çıkar.',['','Yanlış değil ama dili yorar.','Unutulursa araba gider.'])),tag='Yap')

# ───────── elektrik
sigorta=D('sigorta','Sigorta kutusu ve gizemli arızalar',8,
 A('Yarısı çalışmıyor',
  T('Çakmaklık ölü, ama radyo çalışıyor. Cam inmiyor, ama kilit çalışıyor. Bir işlev **tek başına** öldüyse ilk şüpheli usta değil, küçük renkli bir **sigorta**. Kapağın içindeki şemada hangisi olduğu yazar.',**GAR,a=kt(130,140,'10',60,70,'#d8362c',tc='#fff',z1=24),b=kt(210,140,'15',60,70,'#3f8fd8',tc='#fff',z1=24),c=kt(290,140,'20',60,70,'#f2c230',z1=24),d=kt(370,140,'30',60,70,'#3f9a4a',tc='#fff',z1=24)),
  T('Çek, ışığa tut: ortasındaki ince tel **kopuk** mu? Aynı renk ve sayıyla değiştir. Daha büyüğünü takma: tel yanmazsa **kablo** yanar. Yenisi de hemen attıysa bir yerde kısa devre var; işte o zaman usta.',yeni=1,a=ob('kutu',150,140,w=90,h=110,t='',c='#f6b0a8'),b=ob('cizgi',120,150,x2=180,y2=150,c='#4a4f59',w=6),c=ob('kutu',340,140,w=90,h=110,t='',c='#f6b0a8'),d=ob('cizgi',310,150,x2=332,y2=144,c='#4a4f59',w=6),e=ob('cizgi',350,156,x2=370,y2=150,c='#4a4f59',w=6),f=yazi(150,226,'sağlam',18,Yy),g=yazi(340,226,'atmış',18,K))),
 dict(t='isle',h='Çakmaklık ölü',b='Yolda telefon bitiyor, çakmaklık elektrik vermiyor. Torpidoda sigorta kutusu. **Sırayla**.',a=dict(**GAR,k=kt(240,140,'sigorta kutusu',260,100,'#23262d',tc='#fff',z1=22),y=yazi(240,240,'çakmaklık: 0 V',18,K)),**{'is':[
  dict(t='Kontağı kapat',ok='Açıkken çekip takmak yenisini de attırabilir.',a=dict(y=dict(t='kontak kapalı',c=G1))),
  dict(t='Kapaktaki şemadan “12 V / çakmaklık” satırını bul',er='Rastgele çekersen saat, radyo, cam ayarı sıfırlanır.',ok='23 numara, 20 amper, sarı.',a=dict(y=dict(t='23 · 20 A · sarı'))),
  dict(t='Plastik cımbızla çek, telini kontrol et',er='Hangisi olduğunu bilmeden çekme.',ok='Ortası kopuk. Cımbız kutunun içinde takılı durur.',a=dict(y=dict(t='tel kopuk',c=K))),
  dict(t='Yedek 20 amperi tak',er='Eskisini görmeden yenisini takma.',ok='Yedekler genelde aynı kapakta. Yoksa **arka cam** ısıtıcısı gibi şimdi gereksiz birinden ödünç al.',a=dict(y=dict(t='yeni 20 A'))),
  dict(t='Kontağı aç, dene; şarj aletini de değiştir',er='Önce sigorta yerinde olsun.',ok='Çoğu zaman suçlu, içi bozuk **ucuz şarj aleti**.',a=dict(y=dict(t='12 V geldi',c=Yy)))]},ex='Torpidoya bir karışık sigorta paketi koy: bir kahve parası.'),
 A('Akü neden boşalıyor?',
  F('Araba kapalıyken de uyumaz: alarm, saat, kilit. Olağanı **50 miliamperin** altı. Takılı unutulan kamera, OBD cihazı, bagaj lambası bunu ona katlar; üç gecede akü biter.','obd'),
  T('Bu soket, direksiyonun altında: ustanın bilgisayarını taktığı yer. **OBD**. Ucuz bir okuyucuyla motor ışığının kodunu kendin görürsün. Kod “şu parçayı değiştir” demez, “**şurada** bir gariplik var” der.',yeni=1,a=yazi(240,120,'P0301',56,K),b=yazi(240,180,'1. silindirde ateşleme kaçağı',20,G1))),
 tani('Gizemli olaylar',
  q3('Usta kodu okudu: “**Oksijen sensörü** yazıyor, değiştirelim.” Ne sorarsın?',dict(a=ob('resim',240,140,n='aba-obd',w=250,cer=1)),['Sensör mü bozuk, yoksa doğru mu söylüyor?','Kaç liraya takarsınız?','Işığı silseniz yetmez mi?'],'Termometre yüksek gösteriyorsa **ateşin** olabilir. Delik bir hortum da aynı kodu yakar; önce ölçüm.',['','Doğru soru, yanlış sırada.','Işık söner, neden kalır.']),
  q3('Yağmurlu günlerde araba zor çalışıyor, kuru günde **hiç** sorun yok.',dict(**YOL,a=ar(),b=yazi(240,60,'💧 💧 💧',30,MV)),['Buji kablosu ya da kapağında çatlak','Araba yağmurdan korkuyor, normaldir','Benzine su karışmış'],'Nem, çatlaktan elektriği **kaçırır**. Gece kaputu aç, su püskürt: mavi kıvılcım görürsün.',['','Yeni arabada olmaz.','Kuruyunca geçmezdi.'])),tag='Yap')

# ───────── kaporta
kaporta=D('kaporta','Boya, çizik ve pas',8,
 A('Dört kat ince deri',
  T('Sac, **astar**, renk, en üstte şeffaf **vernik**. Hepsi birden 100 mikron: bir kâğıt kadar. Çiziğin ne kadar derine indiği, tedaviyi belirler.',a=kt(240,70,'vernik',300,36,'#dfe9f2',z1=18),b=kt(240,112,'renk',300,36,'#d2532f',tc='#fff',z1=18),c=kt(240,154,'astar',300,36,'#c9c3b6',z1=18),d=kt(240,204,'sac',300,54,'#8a919e',tc='#fff',z1=20)),
  T('**Tırnak testi**: tırnağın takılmıyorsa vernikte kalmış; pasta cila siler. Takılıyorsa renk katı; rötuş kalemi. Altından **gri** ya da metal görünüyorsa bu hafta kapat: pas bir kışta yayılır.',yeni=1,a=kt(100,140,'takılmıyor\npasta',130,90,'#dcefdf',z1=20),b=kt(240,140,'takılıyor\nrötuş',130,90,'#fff1cc',z1=20),c=kt(380,140,'metal\nbu hafta!',130,90,'#f6d9cf',z1=20))),
 dict(t='isle',h='Çizmeden yıka',b='İki kova, sünger değil **mikrofiber** eldiven, araba şampuanı. Gölgede, kaput soğuk. **Sırayla**.',a=dict(**YOL,a=ar(),y=yazi(240,60,'tozlu',22,G1)),**{'is':[
  dict(t='Bol suyla ön durulama',ok='Kum gitti. Kumu bezle silmek, **zımparalamaktır**.',a=dict(y=dict(t='kum aktı'))),
  dict(t='Önce jantları yıka',er='Kuru tozu ovalama.',ok='En kirli yer. Ayrı bez: fren tozu metaldir.',a=dict(y=dict(t='jantlar'))),
  dict(t='Tavandan aşağı, tek yönde şampuanla',er='Kirli jant suyu temiz kaportaya sıçrar.',ok='Eldiveni her panelde ikinci kovada **çalkala**.',a=dict(y=dict(t='yukarıdan aşağı'))),
  dict(t='Durula ve havluyla kurut',er='Şampuan kurursa leke yapar.',ok='Güneşte kuruyan damla, **kireç** halkası bırakır.',a=dict(y=dict(t='kuru'))),
  dict(t='Cila ya da seramik sprey',er='Islak boyaya cila tutmaz.',ok='Su boncuk boncuk akıyor: üç ay koruma.',a=dict(y=dict(t='parlıyor',c=Yy)))]},ex='**Kuş pisliği** ve ağaç reçinesini bekletme: asit, sıcak günde bir saatte verniğe iz yapar. Islak mendille yumuşat, **silme, kaldır**.'),
 A('Tuzlu kış',
  F('Kışın yola atılan **tuz**, saca en çok alttan saldırır. Kar mevsiminde ayda bir **alt yıkama**. Basınçlı suyu lastiğin yanağına ve boya çatlağına yakından tutma: yarım metre.','yikama'),
  T('Pas kabarcığı buzdağıdır: üstte bezelye, altta ceviz. Zımparala, **pas dönüştürücü**, astar, boya. Taşıyıcı yerde (marşpiyel, şasi) delinme varsa boya değil **kaynak** ve muayene işi.',yeni=1,a=ob('daire',240,110,w=14,c='#a9562a'),b=ob('cizgi',90,124,x2=390,y2=124,c='#8a919e',w=5),c=ob('daire',240,176,w=48,c='#a9562a'),d=yazi(370,180,'altı',20,OR))),
 tani('Otoparkta',
  q3('Kapı kapıya çarpmış: **göçük** var ama boya sağlam.',dict(**YOL,a=ar(),b=ob('halka',250,196,w=18,c=K)),['Boyasız göçük düzeltme yaptırırım','Macun çekip boyatırım','Sıcak su döküp vakumla çekerim'],'İçeriden kollarla itilir, **orijinal boya** kalır. Boyanan her panel, ikinci elde değerini düşürür.',['','Yarım santimlik iş, bütün kapı boya.','İnternette güzel; çelikte nadiren.']),
  q3('Arabanı çarpıp kaçmışlar, **not yok**.',dict(**YOL,a=ar(),b=kt(400,70,'kamera?',110,50,'#fff1cc',z1=20)),['Fotoğraf çeker, kamera kaydı ve polis isterim','Söylenir, tamir ettiririm','Yanındaki arabaya not bırakırım'],'Otopark kaydı çoğu yerde **birkaç günde** silinir. Kaskoda tutanak istenir.',['','Hakkını bilmeden vazgeçme.','O da mağdur olabilir.'])),tag='Yap')

# ───────── kış
kis=D('kis','Kışa hazırlık',8,
 A('Yedi dereceden sonrası',
  T('Yaz lastiğinin hamuru **7 derecenin** altında sertleşir, plastik gibi olur: kar olmasa da fren uzar. Kış lastiği yumuşak kalır, ince kesikleri karı ısırır. Dört teker **aynı** olsun; ikisi farklıysa araba döner.',a=cb(140,150,'yaz lastiği','uzun',c='#c8553d'),b=cb(330,90,'kış lastiği','kısa',c='#5fb36a'),c=yazi(240,270,'5 derecede ıslak fren',16,G1)),
  T('Kontrol listesi: akü ölçümü, **antifriz**, donmaz cam suyu, silecek, lastik dişi 4 mm. Bagajda: zincir ya da çorap, fırça, kürek, battaniye, takviye kablosu, bir şişe su.',yeni=1,**dict(YOL,zf=ob('fon',240,145,z=-9,c='#dfeaf2')),a=ar(150),b=kt(370,130,'zincir\nkürek\nbattaniye',150,120,'#fff1cc',z1=20))),
 dict(t='isle',h='Zincir tak',b='Dağ yolunda jandarma “zincirsiz geçiş yok” dedi. Araba **önden** çekişli. Düz bir cebe çektin. **Sırayla**.',a=dict(**dict(YOL,zf=ob('fon',240,145,z=-9,c='#dfeaf2'),zz=ob('zemin',240,240,z=-8,c='#eef3f6')),a=ar(),y=yazi(240,60,'çekiş: ön',22,G1)),**{'is':[
  dict(t='Dörtlüleri yak, el frenini çek, yelek giy',ok='Kayan araba seni görmez; kendini göster.',a=dict(y=dict(t='güvenli'))),
  dict(t='Zinciri düz yere ser, dolaşığını aç',er='Önce güvenlik.',ok='Bunu evde, **kuru havada** bir kez dene; burada elin donuyor.',a=dict(y=dict(t='serildi'))),
  dict(t='Çeken tekerin arkasından geçir, üstte kancala',er='Dolaşık zincir takılmaz.',ok='**Ön** tekerler: motorun çevirdiği. Arkadan itişlide arka.',a=dict(y=dict(t='üst kanca'))),
  dict(t='Ön yüzünü birleştir, gerdir',er='Arkası takılmadan önü birleşmez.',ok='Tamburu sık, boşluğu al.',a=dict(y=dict(t='gerildi'))),
  dict(t='Elli metre git, dur, yeniden sık',er='Önce gerdir.',ok='Zincir oturunca **gevşer**. Bu durak atlanırsa çamurluğu döver.',a=dict(y=dict(t='yeniden sıkıldı',c=Yy)))]},ex='En çok **50 km/sa**. Asfalt görününce hemen sök: kuru yolda zincir kopar, lastiği keser.'),
 A('Sabah',
  F('Zincir yalnız **çeken** tekerlere. Ama fren ve direksiyon ön tekerlerde: arkadan itişlide zincirle çıkarsın, dönmek yine zor. Yavaş git.','zincir'),
  T('Cama **sıcak su dökme**: çatlar. Kazıyıcı ya da yarı alkollü su. Motoru dururken yarım saat ısıtma; otuz saniye bekle, ilk beş kilometre **sakin** sür: hem yağ hem şanzıman öyle ısınır.',yeni=1,**dict(YOL,zf=ob('fon',240,145,z=-9,c='#dfeaf2')),a=ar(),b=ob('carpi',400,80,w=22),c=yazi(300,70,'sıcak su',22,K))),
 tani('Buzda',
  q3('Kapı **donmuş**, açılmıyor.',dict(**dict(YOL,zf=ob('fon',240,145,z=-9,c='#dfeaf2')),a=ar()),['Önce omzumla içeri iterim','Kolu bütün gücümle dışarı çekerim','Kaynar su dökerim'],'Çekersen conta **yırtılır**, kol kırılır. Kışa girerken lastik contaya silikon sprey: bir daha donmaz.',['','Kol plastiktir.','Beş dakikaya yine donar, cam çatlar.']),
  q3('Yokuş yukarı karda **patinaj** çekiyorsun.',dict(**dict(YOL,zf=ob('fon',240,145,z=-9,c='#dfeaf2')),a=ar()),['İkinci vites, az gaz, durmadan','Birinci vites, tam gaz','Durup yeniden denerim'],'Dönen teker karı **buza** çevirir. Altına paspas ya da kum koymak da işe yarar.',['','Daha derine gömülürsün.','Yokuşta kalkmak, gitmekten zor.'])),tag='Yap')

# ───────── ikinci el
ikinciel=D('ikinciel','İkinci el araba almak',11,
 A('Boya makineden okunur',
  T('Fabrika boyası **80–150 mikron**. Yeniden boyanan panel 200’ü geçer. 600’ün üstü: altında **macun**, yani düzeltilmiş göçük. Çok düşük bir sayı ise parça plastik ya da fazla cilalanmış demektir.',a=cb(80,40,'orijinal','110',c='#5fb36a'),b=cb(200,80,'boyalı','260',c='#e0a030'),c=cb(330,180,'macunlu','900',c='#c8553d')),
  T('Boya **suç değildir**: çizik için boyanan çamurluk önemsiz. Önemli olan **yer**: direkler, tavan, podye. Tavanı boyalı araba takla atmış olabilir. Bir yan boydan boya boyalıysa yandan darbe.',yeni=1,**YOL,a=ar(),b=yazi(240,50,'hangi parça?',26,OR))),
 dict(t='abboya',h='Mikronmetre sende',tur=[
  dict(b='“Tek çizik, sağ kapı boyalı” diyor satıcı. Ölç, doğru mu?',enaz=5,p=dict(kaput=108,tavan=112,bagaj=105,soncam=110,soncap=115,sarkap=109,sarcam=111,saoncam=114,saoncap=245,saarkap=112,saarcam=107),o=['Doğru söylüyor, yalnız o kapı','Bütün sağ yan boyanmış','Araba baştan boyanmış'],ex='Dürüst satıcı, küçük kusur. Pazarlıkta **küçük** bir indirim sebebi, vazgeçme sebebi değil.',no=['','Sağın öteki parçaları 110 dolayında.','Sekiz parça fabrika çıkışı.']),
  dict(b='“Hatasız, boyasız” ilanı. Parlak, yeni yıkanmış.',enaz=6,p=dict(kaput=310,tavan=106,bagaj=110,soncam=780,soncap=290,sarkap=108,sarcam=112,saoncam=295,saoncap=109,saarkap=111,saarcam=105),o=['Sol önden darbe almış, düzeltilmiş','Yalnız kaput taş yemiş','Arkadan vurmuşlar'],ex='Kaput, iki ön çamurluk, sol kapı; sol çamurlukta **780**: macun. Şimdi asıl soru: podye ve şasi uçları düzgün mü? Kaldırıcıda bakılır.',no=['','Kapı ve çamurluklar da boyalı.','Bagaj fabrika çıkışı.']),
  dict(b='Ucuz, temiz görünüyor. Satıcı acele ediyor.',enaz=7,p=dict(kaput=240,tavan=640,bagaj=260,soncam=235,soncap=520,sarkap=480,sarcam=250,saoncam=228,saoncap=244,saarkap=251,saarcam=239),o=['Takla atmış olabilir: vazgeçerim','Yaşlanan boyayı yeniletmiş, iyi','Güneşten kabarmış'],ex='Her parça boyalı, **tavan macunlu**. Tavana araba nasıl çarpar? Yuvarlanarak. Fiyatı ne olursa olsun yürü.',no=['','Yalnız boya olsaydı tavan 640 olmazdı.','Güneş mikronu artırmaz.'])]),
 B('kartlar','Kâğıtlar ve deneme',
  ZZ('Hasar kaydı','Plakayla SMS ya da e-Devlet’ten **TRAMER** sorgusu: sigortaya yansıyan kazalar. Temiz çıkması kaza yok demek değil, **bildirilmemiş** demek olabilir.',i='TRAMER',a=ob('belge',240,140,w=170,h=170,t='kayıt',z1=28)),
  ZZ('Kilometre doğru mu?','Muayene geçmişindeki kilometreleri sırala: hiç azalmamalı. 60 bin yazan arabada pedal lastiği, direksiyon ve koltuk kenarı **parlamışsa** 160 bin düşün.',i='düşürülmüş km',a=cb(110,60,'2020','48 bin'),b=cb(240,120,'2022','96 bin'),c=cb(370,70,'2024','58 bin?!',c='#c8553d')),
  ZZ('Soğuk çalıştır','“Motoru önceden ısıtmayın” de. Sorunlar **soğukta** konuşur: duman, takırtı, zor çalışma. Mavi duman yağ, sürekli beyaz duman conta, siyah duman yakıt.',i='soğuk motor',**YOL,a=ar(ters=1),b=ob('daire',70,206,w=18,c='#c9d2da'),c=ob('daire',42,188,w=26,c='#dbe2e8')),
  ZZ('Ekspertiz ve ödeme','Ekspertizi **sen** seç, satıcı değil. Para noterde **güvenli ödeme** sistemiyle geçer: tutar havuzda bekler, devir olunca satıcıya aktarılır. Kapora verdiysen kâğıda yaz.',i='noter',a=kt(120,140,'sen',100,70,'#fff1cc',z1=24),b=kt(245,140,'havuz',110,70,'#dcefdf',z1=24),c=kt(375,140,'satıcı',110,70,'#dfe6f2',z1=24))),
 karar('Pazar sabahı pazarlık',
  dict(z='Galerinin önünde',b='On yaşında, 140 binde bir araba. Satıcı: “Başka **iki kişi** daha geliyor, kapora bırakırsan tutarım.”',a=dict(**YOL,a=ar(330),k=kisi(100,c='#5b6b8c',t='sen'),b=kisi(190,c='#6b3a4a',t='satıcı')),
   o=[['Önce ekspertiz, sonra konuşuruz','“Tabii abi.” İki kişi gelmedi.'],['Kaporayı veririm, kaçmasın','Ekspertizde macun çıktı; kapora “**yandı**”. Kâğıt da yoktu.']]),
  dict(z='Ekspertizden sonra',b='Sonuç: motor iyi, ön lastikler bitmiş, **triger** faturası yok, bir kapı boyalı. Fiyat hâlâ aynı.',a=dict(b=dict(yuz='uzgun')),
   o=[['Kalem kalem yazar, toplamını düşerim','Lastik + triger = net bir sayı. Satıcı üçte ikisini kabul etti.'],['“Çok pahalı, son kaça olur?” derim','“Sana özel” beş kuruş indi. Triger üç ay sonra senden çıktı.']]),
  dict(z='Noterde',b='Satıcı fısıldıyor: “Noterde **düşük gösterelim**, masraf az olsun, gerisini elden ver.”',a=dict(b=dict(yuz=None)),
   o=[['Gerçek tutar, güvenli ödeme','Bir ay sonra gizli bir ayıp çıktı; elinde **gerçek bedelli** belge vardı.','son','Belgeli'],['Olur, ucuza gelsin','Ayıp çıkınca geri isteyebildiğin yalnız **kâğıttaki** tutar kaldı.','son','Kâğıttaki kadar']]),
  ex='Duyguyu değil **listeyi** pazarlık et. Ve yürüyüp gitmeye hazır ol: şehirde o arabadan yüz tane daha var.'),tag='Yap')

# ───────── masraf
masraf=D('masraf','Bir arabanın gerçek fiyatı',9,
 A('Kapıdaki fiyat yalnız başlangıç',
  T('Beş gider: **değer kaybı**, yakıt, sigorta ve vergi, bakım, park ve ceza. Çoğu kişi yalnız yakıtı sayar. Yeni arabada en büyük kalem çoğu zaman görünmeyendir: değer kaybı.',a=cb(70,150,'değer kaybı','',c='#c8553d',w=56),b=cb(160,120,'yakıt','',w=56),c=cb(250,70,'sigorta, vergi','',w=56),d=cb(340,45,'bakım','',w=56),e=cb(425,25,'park','',w=56)),
  T('MTV (motorlu taşıtlar vergisi) motor hacmi, yaş ve değere göre; **ocak ve temmuzda** iki taksit. Trafik sigortası zorunlu, karşı tarafı korur; **kasko** isteğe bağlı, seni korur.',yeni=1,a=kt(120,140,'trafik sig.\nkarşı taraf',180,90,'#dfe6f2',z1=20),b=kt(350,140,'kasko\nsen',180,90,'#fff1cc',z1=22))),
 A('Benzin mi, dizel mi, LPG mi?',
  F('Aralık 2026’da İstanbul’da litre: benzin **77**, motorin **89**, LPG **46** lira. LPG litre başına daha az enerji taşır, yüzde yirmi kadar fazla yakar; yine de en ucuzu. Fiyat değişir, **hesap** değişmez.','lpg'),
  T('Hesap: yıllık km ÷ 100 × tüketim × litre fiyatı. Pahalı ama az yakan araba, farkı **kaç yılda** çıkarır? Az gidiyorsan hiç çıkarmaz.',yeni=1,a=yazi(240,120,'km ÷ 100 × litre × fiyat',30,OR),b=yazi(240,180,'15.000 ÷ 100 × 7 × 77 = 80.850 TL',21,G1))),
 dict(t='abmasraf',h='Hangisi sana ucuz?',ar=[dict(ad='Benzinli',kisa='benz.',fiy=0,tuk=6.8,f=77,bak=9000),dict(ad='Dizel',kisa='dizel',fiy=160000,tuk=4.9,f=89,bak=13000),dict(ad='Benzinli + LPG',kisa='LPG',fiy=45000,tuk=8.4,f=46,bak=12000)],tur=[
  dict(b='Emekli bir öğretmen: yılda **4 bin** kilometre, üç yıl kullanacak.',km=4000,yil=3,ex='Yakıt farkı, montaj parasını üç yılda **çıkaramadı**. Az gidene en ucuzu, en ucuza alınan.'),
  dict(b='Her gün Gebze–İstanbul: yılda **30 bin** kilometre, beş yıl.',km=30000,yil=5,ex='LPG dönüşümü bir yıla varmadan kendini ödedi. Bedeli: küçülen bagaj, bazı **kapalı otoparklara** girememek, düzenli sızdırmazlık kontrolü.')]),
 B('kartlar','Bedava yakıt',
  ZZ('Hava','Lastik 0,5 bar eksikse yakıt yüzde **2–3** artar, lastik erken biter. Ayda bir, soğukken.',i='basınç',a=ob('teker',240,170)),
  ZZ('Ayak','90’dan 130’a çıkmak rüzgârı iki katına çıkarır: tüketim yüzde **40** artar. İstanbul–Ankara’da kazandığın 50 dakika, bir depo yarısı.',i='hız',a=cb(150,90,'90','5,5 L',c='#5fb36a'),b=cb(330,150,'130','7,8 L',c='#c8553d')),
  ZZ('Yük','Tavanda unutulan bagaj, şehirlerarası yüzde **10–15**. Bagajdaki elli kilo gereksiz eşya: yüzde 2.',i='tavan bagajı',**YOL,a=ar(),b=kt(230,140,'',110,20,'#6b4a2a')),
  ZZ('Rölanti','On dakika bekleme, yaklaşık **150 mililitre**. Bir dakikadan uzunsa kapat.',i='bekleme',a=yazi(240,140,'10 dk = 1 bardak',36,OR))),
 tani('Kasada',
  q3('“Bu araba **yüz kilometrede 4 litre** yakıyor” yazıyor katalogda. Şehirde sen 7 yakıyorsun.',dict(a=cb(150,75,'katalog','4'),b=cb(330,130,'sen','7',c='#c8553d')),['Olağan, şehir dur kalk','Araba bozuk çıkmış, geri veririm','Benzinci hile yapıyor'],'Kendi değerini ölç: depoyu doldur, kilometreyi sıfırla, tekrar dolduğunda **litre ÷ km × 100**.',['','Önce kendi ölçümün.','Fark her istasyonda varsa değil.']),
  q3('15 yaşında, 350 bin liralık araba. Kasko yılda **40 bin** istiyor.',dict(**YOL,a=ar()),['Yalnız trafik sigortası yaparım','Kaskosuz araba olmaz, yine yaptırırım','İkisini de yaptırmam'],'Dokuz yılda arabanın kendisi. Ama trafik sigortasında **limiti yükselt** (İMM): asıl büyük zarar karşı tarafa verilendir.',['','Kural değil, hesap.','Trafik sigortası zorunlu.'])),tag='Yap')

# ───────── sınav
sinav=D('sinav','Bir yıl, bir araba',11,
 karar('Uzun yol sabahı',
  dict(z='Cuma, 18.00',b='Yarın 700 kilometre yol. Araba on gündür duruyor. **Yarım saatin** var.',a=dict(**YOL,a=ar(),k=kisi(70,c='#5b6b8c',t='sen')),
   o=[['Yağ, su, lastik (stepne dahil), farlar, cam suyu','Stepne **inikmiş**. Benzinlikte iki dakika.'],['İçini süpürür, müzik listesi yaparım','Yolda patladı; stepnede hava yoktu.']]),
  dict(z='Cumartesi, dağ inişi',b='Önünde kamyon, 8 kilometre iniş. Burnuna hafif **yanık balata** kokusu geliyor.',a=dict(k=None),
   o=[['Vites küçültür, ilk cepte durup soğuturum','On dakika. Jantlara su **dökmedin**: disk çatlardı.'],['Az kaldı, frene basa basa inerim','Son virajda pedal yumuşadı. El freniyle durdun.']]),
  dict(z='Pazar, dönüş',b='Göstergede **sarı motor ışığı**, sabit. Araba normal. En yakın servis 300 km ötede, yarın iş var.',a=dict(p=ob('panel',240,150,lam='motor',isi=0.5,hiz=0,z=5)),
   o=[['Sakin sürer, yarın kodu okuturum','Gevşek yakıt kapağıymış; ışık iki gün sonra söndü.','son','Rengi okudun'],['Hemen çekici çağırırım','300 kilometre çekici parası. Sarı ve **sabit** ışık “yakında” demek.','son','Pahalı panik']]),
  ex='Üç durak, üç kural: **önce bak**, vitesle in, ışığın rengini oku.'),
 dict(t='abtakvim',h='Servis listesi',tur=[dict(b='Beş yaşında, 74 bin kilometrede. Bu yıl hangileri?',km=74000,**{'is':[['Yağ ve filtresi',15000,12,14000,12],['Fren hidroliği',60000,24,14000,12],['Akü (ölçüm)',80000,48,74000,60],['Buji',60000,48,74000,60],['Triger seti',120000,72,74000,60],['Polen filtresi',15000,12,3000,2]]},ex='Yağ tam gününde. Buji kilometreyi geçmiş, akü **yaşını** doldurmuş. Triger’e bir yıl var.')]),
 fms('Kendin mi, usta mı?','Yanlış yaparsan ne olur?',[('s','Kendim'),('u','Usta')],
  ('🌬️','Polen ve hava filtresi','s','Alet bile istemez.','Yanlış takarsan ne olur?'),('🛑','Balata değişimi','u','Yanlışı ilk frende öğrenirsin.','Hayatın buna bağlı mı?'),('💡','Stop lambası ampulü','s','Bagajın içinden, iki kelebek.','En kötü ihtimal?'),('⛓️','Triger seti','u','Bir diş kayarsa motor **dağılır**.','Özel ayar ister mi?'),('🔋','Akü değişimi (12 V)','s','Önce eksi, sonra artı sök; takarken tersi. Bazı yeni arabalar **kodlama** ister.','Sıra neden önemli?'),('🟠','Hibritin turuncu kablosu','u','Yüzlerce volt.','Renk ne diyordu?')),
 tani('Son iki',
  q3('Usta: “**Amortisörler** gitmiş.” Kendin nasıl bakarsın?',dict(a=ob('resim',240,140,n='aba-amortisor',w=240,cer=1)),['Köşeye bastırıp bırakırım: kaç kez sallanıyor?','Altına bakarım, parlaksa sağlam','Hızlı virajda denerim'],'Bir kez inip çıkıp duruyorsa iyi; üç dört kez yaylanıyorsa bitmiş. Gövdesinde **yağ sızıntısı** da işaret.',['','Parlaklık bir şey söylemez.','Biten amortisörle denenecek son yer.']),
  q3('Bakımı servis kaydına işlenmiş ama faturada yalnız “**genel bakım 8.500**” yazıyor.',dict(a=ob('belge',240,140,w=180,h=170,t='genel bakım',z1=22)),['Kalem kalem yazdırırım','Kaydı var, yeter','Fatura istemem, ucuz olsun'],'Hangi yağ, kaç litre, hangi filtre? Garantinin ve ikinci elin **dili** kalemdir.',['','Kayıt neyin yapıldığını söylemiyor.','Garantini de satıyorsun.'])),tag='Yap')

REV=[dict(k='Bakım ne zaman?',v='Kilometre ya da süre: hangisi önce dolarsa. Şehir trafiği “ağır kullanım”dır.'),dict(k='Uzun inişte',v='Girmeden küçük vites; kısa ve kararlı fren. Balata kokusu gelirse dur, soğut, su dökme.'),dict(k='Antifriz oranı',v='Yarı yarıya: yaklaşık −37 ve altı. %60’ın üstü korumayı azaltır.'),dict(k='Far ayarı',v='5 metrede, far yüksekliğinin 5 cm altı.'),dict(k='Devir artıyor, araba hızlanmıyor',v='Debriyaj kayıyor.'),dict(k='Tek bir şey çalışmıyor',v='Önce sigorta: aynı renk, aynı sayı.'),dict(k='Mikronmetre',v='80–150 orijinal, 200+ boyalı, 600+ macunlu. Tavan boyalıysa takla olabilir.'),dict(k='Yakıt hesabı',v='km ÷ 100 × tüketim × litre fiyatı.'),dict(k='Zincir hangi tekere?',v='Çeken tekerlere; en çok 50 km/sa, elli metre sonra yeniden sık.')]
