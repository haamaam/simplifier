"""Balık tutmak, ikinci yarı."""
from balik1 import *

# ───────── Yöntemler
capari=D('capari','Çapari: iskelenin okulu',9,
 B('adim','İndir, ara, çek',
  dict(b='Çapari iskelede, köprüde, sandalda aynı kullanılır. Yem yok; hareketi **sen** verirsin. Altı iğneyle başla, on beş yasal sınır ama dolaşırsa saç baş yoldurur.',a=tak('capari')),
  dict(t='İndir',b='Misinayı serbest bırak, kurşun dibe **tık** deyince dur. Kol sayısını say: kaç metre?',a=tak('capari',sade=1)),
  dict(t='Bir tur kaldır',b='Dipten yarım metre kalk. Yosuna takılmaz, dip balığı da görür.',a=tak('capari',sade=1,yk=14)),
  dict(t='Kaldır, süz, bekle',b='Kamışı yavaşça bir metre kaldır, inerken **süzülsün**. Tüyler inerken yemin canlısı gibi açılır. Vuruş çoğu kez inişte gelir.',a=tak('capari',sade=1,yk=26,gen=14)),
  dict(t='Yukarı doğru tara',b='Beş altı denemede vuruş yoksa iki tur sar, yine dene. Sürü bazen dipte, bazen **üç metrede**.',a=tak('capari',sade=1,yk=56,gen=5)),
  dict(t='Derinliği bul, orada kal',b='Vuruş geldiği an kaç tur sardığını aklında tut. Sonraki indirişte doğruca **oraya**. Yan yana on kişiden kovası dolan, derinliği bulandır.',a=tak('capari',sade=1,yk=56,gen=5,bal=4)),giris=1),
 A('Dolaşıksız iskele',
  T('Kalabalıkta kural basittir: dikine indir, **yana atma**. Akıntı misinayı yana götürüyorsa kurşunu ağırlaştır. Büyük balık bağlayan “geliyor!” der, yandakiler takımını toplar.',**DZ,a=kisi(80,238,c='#4a6a8a'),b=kisi(200,238,c='#8a5a4a'),c=kisi(320,238,c='#5a7a4a'),d=ob('balon',300,60,t='Geliyor!')),
  T('Çapariyi toplarken iğneler rüzgârda **uçar**. Önce kurşunu yakala, sonra iğneleri birer birer mantara ya da makarasına tak. Kıyafete takılan iğneyi çekiştirme, kumaşı kes.',yeni=1,**tak('capari'))),
 karar('Köprüde bir sabah',
  dict(z='07.40, kasım',b='Kurşunun 60 gram. Akıntı kuvvetli: takımın **kırk beş derece** yana yatıyor, dibi bulamıyorsun, komşuya dolaştın.',a=dict(**su(80),k=ob('cizgi',120,60,x2=330,y2=230,c='#fdfdf5',w=3),o=ok(250,150,400,150,'akıntı',c='#fff',tc='#fff')),
   o=[['120 gramlık kurşun takarım','İp dikleşti, dibi buldun. Kural: ip suya **dike yakın** girecek kadar ağırlık.'],['Daha fazla misina bırakırım','Kurşun daha da uzağa sürüklendi. Üç kişinin takımı yumak oldu.']]),
  dict(z='08.15',b='Altı istavrit birden geldi! Üçü 14, üçü 10 santim. Yanındaki “at kovaya, kim ölçecek” diyor.',a=dict(k=None,o=None,**{f'b{i}':bal(80+i*64,150+(i%2)*30,64 if i<3 else 44) for i in range(6)}),
   o=[['Kısa üçünü ıslak elle bırakırım','Kamışının sapına **12 santim** için bir çizgi çek. Ölçmek iki saniye sürer.','son','Üç balık, üç söz'],['Hepsi gelsin, zaten yaralandılar','Tek iğneden çıkan istavritin çoğu **yaşar**. Ölse bile denizde kalan, denizin yemeğidir.','son','Kovadaki üçü yasaktı']]),
  ex='Tüylerin rengi mi? Önce **derinlik**, sonra hareket, en son renk. Bulanıkta beyaz ve fosforlu, berrakta mavi, yeşil.'),
 tani('Ne oldu?',
  q3('Hep **en alttaki** iki iğnede balık var, üsttekiler boş. Bu ne söylüyor?',dict(**tak('capari')),['Sürü dipte, orada kal','Üstteki iğneler zamanla körelmiş','Üstteki tüyler ıslanmış'],'Takım sana **derinlik haritası** çiziyor. Hep üst iğnelerdeyse tersine, yukarıda ara.',['','Aynı takımda hepsi yeni.','Hepsi suyun içinde.']),
  q3('Vuruş var ama takım yukarı gelince boş. Beş kez oldu. İlk neyi değiştirirsin?',dict(**DZ,a=kisi(150,238,c='#4a6a8a',yuz='uzgun')),['Yavaş ve kesintisiz sararım','Vuruş gelince daha sert asılırım','Yerimi değiştiririm'],'İstavritin ağzı **kâğıt** gibidir. Sert vuruş yırtar; duraklayınca da iğne düşer. Tek hız, düz çekiş.',['','Zaten yırtıldığı için kaçıyor.','Balık orada; sorun elde.'])),tag='Yap')

surf=D('surf','Kumsaldan dip avı',10,
 A('Beklemenin sanatı',
  F('Uzun kamış, dalganın gerisine atılan yem, kuma saplı bir sehpa. **Surf** denen bu iş, akşamı ve sabrı sevene göredir. Hedef: çipura, mırmır, levrek, güneyde lagos.','surf'),
  T('Takım: 3,90–4,20 m kamış, 100 g dolayında **tırnaklı** kurşun (kuma tutunur), 0,30 ana misina, ucunda bir metre fluorokarbon, tek iğne, boru kurdu ya da yengeç.',yeni=1,**tak('dip'))),
 B('adim','Güvenli atış',
  dict(b='100 gram kurşun, uçtaki hızıyla **camı kırar**. Önce arkana bak: kimse yok mu, tel yok mu?',a=dict(**KS,a=kisi(270,238,c='#4a6a8a',t='sen'),b=kt(100,150,'arkan boş mu?',150,60,'#f6d9cf'))),
  ZZ('Duruş','Sol omuz denize, ayaklar omuz genişliğinde. Kamış arkada, kurşun yere değmeden sarkar: uçtan **bir metre** pay.',**KS,a=kisi(240,238,c='#4a6a8a'),k=ob('cizgi',250,150,x2=110,y2=70,c='#3a4a5a',w=5)),
  ZZ('Hızlan','Ağırlık arka ayaktan öne geçer. Sağ el iter, sol el **çeker**: kamış kol gücüyle değil, bu kaldıraçla bükülür.',**KS,a=kisi(240,238,c='#4a6a8a'),k=ob('cizgi',250,150,x2=240,y2=30,c='#3a4a5a',w=5)),
  ZZ('Bırak','Kamış saatin **on biri** gibiyken parmağını misinadan çek. Erken bırakırsan havaya, geç bırakırsan ayağının önüne gider.',**KS,a=kisi(200,238,c='#4a6a8a'),k=ob('cizgi',210,150,x2=300,y2=40,c='#3a4a5a',w=5),o=ok(310,40,450,70,c=K)),
  ZZ('Yatır ve ger','Kurşun düşünce misinayı gerdir, kamışı sehpaya koy, freni **gevşet**. Yoksa çipura kamışı suya çeker; her yaz birkaç kamış böyle gider.',**KS,k=ob('cizgi',200,236,x2=300,y2=60,c='#3a4a5a',w=5),s=ob('cizgi',215,238,x2=215,y2=180,c='#8a6a45',w=6)),giris=1),
 A('Uçta konuşan balık',
  T('**Tık… tık… sonra sert çekiş**: çipura. İlk tıkta vurma, çekişi bekle. **Hızlı titreme**: küçük balık, yem bitiyor. **Kamış doğruldu, misina gevşedi**: balık yemi alıp **sana doğru** geldi; hemen sar.',a=kt(240,75,'tık… tık… ÇEKİŞ',340,56,'#dcefdf'),b=kt(240,145,'dır dır dır dır',340,56,'#fff1cc'),c=kt(240,215,'gevşedi, uç doğruldu',340,56,'#dfe6f2')),
  T('Yemi her **yirmi dakikada** bir çek, bak. Yengeç yemiş olabilir; boş iğneyle bir saat beklemek en sık yapılan hatadır. Gelen yemin izine bak: dişle kesik mi, emilmiş mi?',yeni=1,b=ob('blyem',240,130,tip='solucan'))),
 tani('Kumsalda bir gece',
  q3('Kurşun yerinde durmuyor, misina hep yana kayıyor, uçta sürekli yalancı titreme var. Rüzgâr yandan. Ne yaparsın?',dict(**su(110),k=ob('cizgi',60,40,x2=380,y2=220,c='#fdfdf5',w=3)),['Tırnaklı kurşun takar, kamışı dik tutarım','Daha hafif kurşun takarım','Misinayı boş bırakırım'],'Kamış dik durunca misina ilk dalgaların **üstünden** geçer, dalga onu itemez. Tırnak kuma tutunur.',['','Daha çok sürüklenir.','Bol misina dalgada yelken olur.']),
  q3('Suda hızla koyulaşan, **köpüksüz ve denize doğru akan** bir şerit gördün. Balık için iyi yer olabilir. Senin için?',dict(k=ob('blkiyi',240,145)),['Oraya girilmez: çeken akıntı','Yüzmek için en sakin yer','Tekne yolu, tehlikesiz'],'**Çeken akıntı** insanı dakikada yüz metre açığa götürür. Yakalanırsan kıyıya değil, **kıyıya paralel** yüz; akıntıdan çıkınca dön.',['','Sakin görünmesi, suyun dışarı akmasından.','Kıyıdaki en tehlikeli yerlerden.'])),tag='Yap')

spin=D('spin','Spin: durmadan arayan',10,
 A('Balığı beklemezsin, ararsın',
  F('**Levrek**. Kayalıkta, dere ağzında, dalgalı ve hafif bulanık suda avlanır. Tek başına gezer, tembeldir: yakınından geçen yaralı balığı kaçırmaz.','levrek'),
  T('Yöntem: bir noktadan **yelpaze** gibi beş altı atış, sonra yirmi adım yürü. Bir saatte beş yeri tarayan, bir yerde beş saat bekleyenden çok tutar.',yeni=1,**su(170),a=kisi(240,176,s=0.75,c='#4a6a8a'),**{f'o{i}':ok(240,180,60+i*90,270,c='#fff',w=3) for i in range(5)}),
  F('**Lüfer**: küçüğü çinekop, ortası sarıkanat, büyüğü kofana. Üçü aynı balıktır ve hepsi için sınır **18 santim**. Sürüyle saldırır, denizi kaynatır. Eliyle ağzına dokunan pişman olur.','lufer')),
 B('kartlar','Dört çekiş',
  ZZ('Düz','Tek hızda sar. Dönen kaşık ve palamut için. Hızı bul: kaşığın **titreşimini** kamışta duyduğun en yavaş hız.',i='kaşık, palamut',**su(90),o=ok(420,190,70,190,c='#fff',w=5)),
  ZZ('Çek ve dur','İki tur sar, **iki saniye dur**. Sahte balık asılı kalır. Levrek o duruşta vurur. Soğuk suda duruşu dört saniyeye çıkar.',i='levrek, turna',**su(90),o1=ok(420,190,320,190,c='#fff',w=5),o2=ok(270,190,170,190,c='#fff',w=5),y=yazi(295,160,'dur',17,'#ffe08a')),
  ZZ('Bilek','Kamış ucunu aşağıda tut, kısa kısa **salla**: sahte sağa sola kaçar. Yüzeyde olursa yılan gibi zikzak çizer; buna “köpeği gezdirmek” derler.',i='yüzey, yaz şafağı',**su(120),**{f'o{i}':ok(410-i*80,150+(i%2)*40,335-i*80,190-(i%2)*40,c='#fff',w=4) for i in range(4)}),
  ZZ('Zıplat','Kurşun başlı silikon yemi dibe indir, kamışla kaldır, **ipi gergin tutarak** indir. Vuruş inişte küçük bir “tık” ya da ani gevşeme olur. Sudak böyle tutulur.',i='sudak, dipte',**su(70),**{f'o{i}':ok(400-i*110,240,350-i*110,150,c='#fff',w=4) for i in range(3)})),
 karar('Dere ağzında yarım saat',
  dict(z='Ekim, gün batımına 40 dakika',b='Hafif dalga, su biraz bulanık. **Levrek havası**. Elinde iki sahte: 9 santim yüzen balık ve ağır metal kaşık. Dibin iki metre, taşlı.',a=dict(**su(120),**YAKA,a=bal(330,210,130,'#8fa3b0'),b=kisi(80,126,s=0.75,c='#4a6a8a')),
   o=[['Yüzen balık, çek ve dur','Durduğunda taşa **batmaz**, asılı kalır. Üçüncü duruşta kamış eğildi.'],['Metal kaşık, hızlı','İki metre suda durunca dibe indi, ikinci atışta **taşa takıldı**. Kaşık derin ve uzak yerler için.']]),
  dict(z='Balık kaçtı',b='Kısa bir çekiş, sonra boşluk. Kalbin ağzında. Ne yaparsın?',a=dict(a=None),
   o=[['Aynı yere, aynı hızla bir daha atarım','Levrek yaralı sandığı avın **peşinden döner**. Vurulan yere iki üç atış daha her zaman yapılır.','son','İkinci şans'],['Kaçtı, yer değiştiririm','Belki de hâlâ oradaydı. Isırıp bırakan balık **aç** balıktır.','son','Aceleci']]),
  ex='Defterine yaz: ay, saat, su, rüzgâr, sahte, derinlik. On satır sonra **desen** çıkar.'),
 tani('Kamışta ne hissettin?',
  q3('Sahteyi çekerken kamış **ağırlaştı**, ama çırpınma yok; çektikçe yavaşça geliyor.',dict(**tak('spin')),['Yosun ya da poşet: çek, temizle','Dev bir balık: freni sık','Dibe takıldı: misinayı kes'],'Balık **kafa atar**; yosun ise düz bir ağırlıktır. Dip hiç gelmez. İğnedeki tek yosun parçası bile bütün hareketi bozar; her atışta bak.',['','Freni sıkmak balıkta da yanlış.','Geliyorsa takılmamıştır.']),
  q3('Lüfer sürüsü önünde. Her atışta sahteler **kesilip gidiyor**. Çantanda ne eksikti?',dict(**tak('zoka')),['Yirmi santim çelik tel','Daha uzun bir kamış','Daha parlak sahteler'],'Bir atış, bir sahte balık ve denizde kalan çelik iğne. **On liralık tel** hepsini önler.',['','Uzunluk dişe engel olmaz.','Parlaklık ısırığı artırır, kesilmeyi önlemez.'])),tag='Yap')

tatli=D('tatli','Göl, baraj, ırmak',10,
 B('kartlar','Tatlı suyun beş yüzü',
  F('Güçlü, kurnaz, dipte. Yemi önce **bırakır**, güvenirse geri gelir. Bıyıklı ağzı aşağı bakar. En az 40 santim, günde beş tane.','sazan','Sazan','mısır, hamur, solucan'),
  F('Sazlıkta pusu. Ağzında yedi yüzü bulan diş: **tel** şart. Kısa ve çok hızlı fırlar, çabuk yorulur. En az 40 santim.','turna','Turna','kaşık, sahte balık'),
  F('Gece ve alacakaranlık balığı; gözü karanlıkta parlar. Dipte, taşın yanında **küçük yem** ister. Eti Türkiye’nin en beğenilen tatlı su balıklarından.','sudak','Sudak','silikon, dipte'),
  F('Avrupa’nın en büyük tatlı su balığı: iki metreyi geçer. Gündüz çukurda uyur, yaz gecesi gezer. En az **90 santim** ve yalnız **bir** tane.','yayin','Yayın','gece, ırmak çukuru'),
  dict(t='Tatlı su kefali',i='her derede var',b='Akarsuyun her şeyi yiyen balığı: çekirge, dut, ekmek, küçük sahte balık. Göz görmez sanma; en **ürkek** balıklardandır. İlk tatlı su balığın büyük olasılıkla bu.',yeni=1,a=dict(**su(110),a=bal(240,200,150,'#8f9f86')))),
 A('Sazan akşamı',
  T('Önce **yemle**: iki avuç haşlanmış mısırı hep aynı noktaya at. Yirmi dakika sus. Kabarcık zinciri ya da kıpırdayan bir çamur bulutu görürsen geldiler.',**su(110),a=bal(190,220,110,'#a08a4a'),b=bal(320,232,90,'#a08a4a'),**{f'k{i}':ob('daire',240+i*6,200-i*20,w=4,c='#e9f3fa') for i in range(5)}),
  T('Mısırı iğneye değil, iğnenin altındaki ince ipe dizersen (**saç takımı**) sazan yemi emerken iğnenin ucu açıkta kalır, üfleyince dudağına oturur. Balık kendini yakalar; sert vuruş gerekmez.',yeni=1,b=ob('blyem',200,120,tip=''),m=ob('cizgi',196,190,x2=196,y2=236,c='#5f9fc0',w=2),d1=ob('daire',196,214,w=9,c='#f2c53c'),d2=ob('daire',196,234,w=9,c='#f2c53c'),y=yazi(340,215,'mısır, iğnenin altında',17,G1)),
  T('Kamışı yalnız bırakma. Sazan kaçınca **makine öter**; ötmeyen, freni sıkı makine suya gider. Sehpaya zil tak, freni gevşet, balık koşunca eline al ve yavaşça sık.',yeni=1,**DZ,k=ob('cizgi',150,236,x2=330,y2=90,c='#3a4a5a',w=5),b=ob('balon',330,70,t='Zırrr!'))),
 karar('Ödünç göl',
  dict(z='Haziran, bir gölet',b='Tabela: “**İçme suyu rezervuarı**. Motorlu tekne yasak. Su alma yapısına 300 metreden yakın avlanılmaz.” En güzel sazlık, su kulesinin elli metre yanında.',a=dict(**su(120),**YAKA,a=kt(370,80,'su kulesi',110,120,'#c9ced6'),b=kisi(90,126,s=0.75,c='#4a6a8a')),
   o=[['Karşı kıyıya geçerim','Yarım saat yürüyüş. Orada da sazlık vardı, üstelik **kimse atmamıştı**.'],['Bir saatten bir şey olmaz','Görevli geldi. Ceza ve takıma **el koyma**; üstelik o suyu şehir içiyor.']]),
  dict(z='Dönüş',b='Kovandaki dört küçük havuz balığını “köyün göletine atayım, çoğalsın” diye düşünüyorsun. İyi niyetli.',a=dict(a=ob('cuval',30,126,c='#5a8ab0')),
   o=[['Atmam: başka suya canlı balık taşınmaz','Havuz balığı sazanla çiftleşir, **kısır** yavru verir; birkaç yılda göleti ele geçirir. Taşımak yasak.','son','Gölet kurtuldu'],['Atarım, balık balıktır','Türkiye’de onlarca göl böyle bozuldu. Temizlemek **neredeyse olanaksız**.','son','Geri dönüşü yok']]),
  ex='Tatlı suda her göl **ayrı bir dünyadır**. Çizmeni, kovanı, ağını başka suya girmeden önce kurut: görünmeyen canlı da taşınır.'),
 tani('Barajda',
  q3('Barajın suyu iki haftadır **alçalıyor**. Geçen ay balık tuttuğun kıyı artık diz boyu. Balık nereye gitti?',dict(g=ob('blgol',240,145,yaz=0)),['En yakın dik yamaca','Barajın öteki ucuna','Hâlâ orada, çamurun içinde'],'Su çekilirken balık sığda kalmaktan korkar; ama uzağa da gitmez: **en yakın derin kenara** iner. Kuruyan kıyının fotoğrafını çek: su yükselince yamaç nerede, bileceksin.',['','Gerek yok, sofrası yakında.','Kuruyan yerde kalmaz.']),
  q3('Sazan uçta **iki kez** hafifçe dokundu, sonra durdu. Kamışın sehpada.',dict(**tak('dip')),['Koşmasını beklerim','Kaçmadan hemen sertçe vururum','Yemi çeker bakarım'],'Erken vuruş, sazanda en sık yapılan hata. Misina **koşmaya** başlayınca al.',['','Yem daha dudağında.','Tam karar verirken sofrayı kaldırmış olursun.'])),tag='Öğren')

alabalik=D('alabalik','Soğuk derede alabalık',9,
 A('Kırmızı benekli balık',
  F('**Doğal alabalık** soğuk, temiz, taşlı suda yaşar. Bazı türleri yalnız **tek bir vadide** var. O yüzden kuralı sıkı: en az 25 santim, en çok **üç** balık, 1 Ekim–28 Şubat yasak.','alabalik'),
  T('Bir kural daha: akarsuda **yalnız yapay yem**. Solucan yasak, çünkü balık onu yutar ve iğne midesine iner; bıraksan da ölür. Kaşık ve sinek dudağa oturur.',yeni=1,a=ob('blyem',140,130,tip='solucan'),x=ob('carpi',140,140,w=44),b=kt(350,120,'kaşık, sinek',180,80,'#dcefdf',z1=24))),
 dict(t='dokun',h='Dereyi oku',a=dict(**{'zf':ob('fon',240,145,z=-9,c='#6fa0ae'),'k1':ob('daire',150,150,w=34,c='#7d776d'),'k2':ob('daire',330,90,w=26,c='#8a847a'),'k3':ob('daire',360,220,w=20,c='#7d776d'),'o1':ok(20,60,110,60,'akıntı',c='#fff',tc='#fff'),'kp':ob('kutu',400,150,w=110,h=70,t='',c='#4d7f8f',cc='#4d7f8f'),'ag':ob('agac',250,290,s=1.6)}),
  yer=dict(arka=[212,152,'taşın arkası'],on=[104,152,'taşın önü'],hizli=[230,50,'hızlı su'],cukur=[400,150,'derin çukur'],golge=[252,240,'ağaç gölgesi']),d=[
  dict(b='Su hızla akıyor. Alabalık yemeği **akıntının getirmesini** bekler ama yorulmak istemez. Büyük taşın neresinde durur?',hedef='arka',ok='Taşın arkası: su **durgun**, yemek iki yandan geçiyor. Sahteyi yukarıdan bırak, o kıvrımın içinden geçir.',yan=dict(hizli='Orada durmak, koşu bandında yemek yemek gibi.',on='Önünde de küçük bir yastık vardır, ama asıl yer arkası.')),
  dict(b='Temmuz, öğle, su 19 dereceye çıktı. Alabalık bunaldı: **serin ve derin** arıyor.',hedef='cukur',ok='Çukurun dibi birkaç derece serin. Bu sıcakta tuttuğunu bırakırsan **yaşama şansı** azalır; 20 derecenin üstünde en iyisi hiç avlanmamak.',yan=dict(arka='Su sığ ve ılık.',hizli='Oksijen var ama güneş altında ve yorucu.')),
  dict(b='Dalların altına tırtıl ve karınca düşüyor. Yüzeyde küçük **halkalar** beliriyor.',hedef='golge',ok='Halka, yüzeyden yemek alan balıktır. Yukarı doğru üç adım git, sahteyi halkanın **bir metre üstüne** bırak.',yan=dict(cukur='Orada sofra kurulmadı.'))],
  ex='Aynı dereyi hep **aşağıdan yukarı** yürü: balığın arkasından gelirsin, bulandırdığın su da geriye akar.'),
 B('soru','Sinekle balık nasıl tutulur?',
  F('Olta sineği **bir gram** bile değildir; kurşun gibi atılamaz. Atılan şey kalın, ağır **iptir**. İp havada ileri geri açılır, en sonunda sinek yumuşakça konar.','sinek','Sineği nasıl atıyorlar?'),
  ZZ('Hangi sinek?','Taşı kaldır, altına bak. Ne yaşıyorsa balık onu yiyordur. Kutuda üç tane yeter: yüzeyde yüzen (**kuru**), suya batan (**nimf**), küçük balığa benzeyen (**streamer**).',**su(130),a=ob('daire',150,128,w=6,c='#5a4a38'),b=ob('daire',240,190,w=6,c='#5a4a38'),c=bal(350,200,60),t1=yazi(150,100,'kuru',16,G1),t2=yazi(240,225,'nimf',16,'#ffffff'),t3=yazi(350,235,'streamer',16,'#ffffff')),
  ZZ('Pahalı mı?','İlk takım spin setinden pahalı. Ama kaşıkla başlayıp dereyi öğrenmek daha iyi bir yatırım: sinek avı, **okumayı** bildikten sonra güzelleşir.',**DZ,a=kisi(240,238,c='#4a6a4a'))),
 tani('Bırakmak mı, almak mı?',
  q3('26 santimlik bir alabalık tuttun: yasal. Kaşığın üçlü iğnesi **solungacına** girmiş, kanıyor. Bıraksan?',dict(a=bal(240,140,260,'#a88a5a',benek=1)),['Alırım: solungaçtan kanayan çoğunlukla ölür','Mutlaka bırakırım, kural bu','Kovada bir saat dinlendiririm'],'Boyu yasal, sayın dolmamışsa **alıp yemek** en saygılısı. Sonraki sefere tırnağı ezilmiş **tek iğne** kullan: solungaca daha az girer, çabuk çıkar.',['','Bırakmak iyi bir alışkanlık, ama ölecek balığı israf etmek değil.','Kova oksijensiz ve ılık; ölümü uzatır.']),
  q3('Ekim başı, hava harika, dere pırıl pırıl. Büyük alabalıklar çakıllıkta çift çift. Neden **yasak**?',dict(**su(100),a=bal(180,220,120,'#a88a5a',benek=1),b=bal(320,225,110,'#a88a5a',benek=1)),['Çakıla yumurta bırakıyorlar','Su çok soğuduğu için hasta olurlar','Turistler rahatsız olmasın diye'],'Üstüne **basılan** yuva da gider. O aylarda dereye girilmez bile; yamaçtan izlemek bedava.',['','Soğuk su alabalığın evidir.','Neden balığın kendisi.'])),tag='Yap')

tekne=D('tekne','Sandala binmeden önce',8,
 A('Üç yüz metre açıkta',
  T('Sandal, kıyıdan ulaşamadığın yamaca götürür. Ama kıyıda hata **ıslak ayakkabıdır**, açıkta hata başka şeydir. Balık kursunun bu dersi balıkla ilgili değil.',**su(170),a=ob('blsandal',240,180,s=1)),
  T('**Can yeleği** giyilir, oturağın altına konmaz. İyi yüzmek yetmez: kasımda 14 derecelik suda kollar **on beş yirmi dakikada** tutmaz olur, giysiler de ağırlaşır.',yeni=1,a=cb(130,150,'yüzebilirim','sanırsın',c='#8a9aba'),b=cb(330,45,'14 derecede','15–20 dk',c='#c8553d'))),
 fms('Çantada olmalı mı?','İki kişilik küçük sandal, sabah 6, dönüş öğlen.',[('s','Şart'),('g','Güzel olur')],
  ('🦺','Üstünde duran can yeleği','s','İlk o. Düşen kişi onu suda **giyemez**.','Suda aranacak ilk şey?'),
  ('📱','Su geçirmez kılıfta dolu telefon, kıyıda bir kişiye bilgi','s','“Şuradayım, 12’de dönerim.” Dönmezsen aranır. Denizde acil: **158** Sahil Güvenlik.','Motor durursa kim bilecek?'),
  ('🎵','Hoparlör','g','Balık umursamayabilir, komşu sandal umursar.','Onsuz dönebilir misin?'),
  ('⚓','Çapa ve uzun halat','s','Motor susunca seni **rüzgâra** bırakmayan tek şey.','Sürüklenmeyi ne durdurur?'),
  ('🥤','Su, şapka, bıçak','s','Bıçak dolanan halat içindir. Su, güneş için.','Altı saat güneş altında?')),
 karar('Hava dönüyor',
  dict(z='09.20',b='Balık çok iyi vuruyor. Batıda ufuk **koyulaştı**, rüzgâr yön değiştirdi, dalgaların tepesi beyazladı. Kıyı yirmi dakika.',a=dict(zf=ob('fon',240,145,z=-9,c='#8fa3b0'),zz=ob('kutu',240,240,z=-8,w=500,h=140,t='',c='#3f6f88',cc='#dfe9ee'),g=ob('blsandal',240,184,s=1,dalga=0.12)),
   o=[['Hemen toplar, dönerim','Kıyıya beş dakika kala yağmur bastı. **Beyaz köpük** görünce sandalın günü bitmiştir.'],['Bir on dakika daha','On dakika sonra dalga bir metreydi. Dönüş kırk dakika sürdü, tekneye su girdi.']]),
  dict(z='Dönüşte',b='Yandan gelen dalga sandalı **yatırıyor**. Kıyı tam yan tarafta.',a=dict(o=ok(60,90,170,150,'dalga',c='#fff',tc='#fff',tx=30,ty=-16)),
   o=[['Dalgaya çapraz gider, sonra dönerim','Burnunu dalgaya **kırk beş derece** ver: yalpalamaz, yol da alırsın. Ağırlığı alçakta ve ortada tut.','son','İçeride'],['En kısa yol: dalgayı yandan alırım','Küçük sandallar en çok **böyle** devrilir.','son','Tehlikeli']]),
  ex='Kural: hava tahminine akşam **ve** sabah bak. Kuvvet 4’ün üstünde küçük sandalla çıkılmaz.'),
 tani('Kural mı, akıl mı?',
  q3('Sandalın motoru sustu, rüzgâr açığa itiyor. **İlk** iş?',dict(**su(170),g=ob('blsandal',240,180,s=1),o=ok(300,110,430,110,'rüzgâr',c=G1)),['Çapayı atarım','Kıyıya doğru yüzerim','Motoru söküp bakarım'],'Önce **durdur**, sonra düşün. Çapa tutunca zaman kazanırsın: ararsın, onarırsın, kürek çekersin. Sandal devrilse bile yanından **ayrılma**: seni o görünür kılar.',['','Rüzgâr seni de sandalı da götürür.','Onarırken bir kilometre açılırsın.'])
  ,q3('İstanbul Boğazı’nda küçük sandalla balıktasın; önünden dev gemiler geçiyor. En bol yer, şamandıraların arasındaki **gemi yolu**. Gidilir mi?',dict(**su(150),a=ob('kzvapur',200,190,s=1.4),b=ob('blsandal',400,220,s=0.5)),['Hayır: gemi seni görmez, duramaz ve yasak','Evet: gemi yol verir','Yalnız gece, gemi azken'],'Üç yüz metrelik gemi durmak için **birkaç kilometre** ister. Boğazlarda geçen gemilerin yolunu kapatarak avlanmak yasaktır.',['','Kaptanın önünde yüz metrelik kör alan var.','Gece daha da görünmezsin.'])),tag='Öğren')

# ───────── Mücadele
mucadele=D('mucadele','Balık oltada!',10,
 A('Kopmayan misina',
  T('6 kiloluk misinayla 10 kiloluk balık tutulur mu? Evet; çünkü balığı **çekmezsin**, yorarsın. Sırrı fren: balık belli bir güçten fazla çekince makine misina verir.',a=cb(140,90,'misina','6 kg',c='#5f9fc0'),b=cb(330,150,'balık','10 kg',c=BM)),
  T('Freni, misinanın dayanımının **dörtte biri ile üçte biri** arasına ayarla: 6 kiloluk misinada 2 kilo kadar. Evde dene: ucuna iki şişe su bağla, kamışla kaldır; tam o sırada makine kaymaya başlamalı.',yeni=1,**ol('fren')),
  T('Balık **kaçarken sarma**: makine zaten veriyor, sen kolu çevirdikçe misina burulur. Balık durunca kamışı kaldır, **indirirken sar**. Sana doğru dönerse hızlı sar: gevşeyen misinadan iğne düşer.',yeni=1,a=kt(240,75,'kaçıyor → bekle',330,56,'#f6d9cf'),b=kt(240,145,'durdu → kaldır, indirirken sar',330,56,'#dcefdf'),c=kt(240,215,'dönüyor → hızlı sar',330,56,'#fff1cc'))),
 dict(t='blmuc',h='Kepçeye kadar',tur=[
  dict(b='**1,5 kiloluk levrek**, misinan 5 kilo. Önce freni ayarla, sonra başla. Basılı tutunca sararsın; kaçarken **bırak**.',balik='Levrek',kg=1.5,misina=5,renk='#8fa3b0',ex='Fren doğruysa misina hiç zorlanmaz. Suyun yüzeyinde son bir hamle daha yapar: kepçeyi görünce. O anda freni **elleme**.'),
  dict(b='Şimdi **3,5 kiloluk sazan**, aynı 5 kiloluk misina. Sayılara bakarsan kaybedersin; sabırla kazanırsın.',balik='Sazan',kg=3.5,misina=5,renk='#b09a5a',ex='Balığı yoran, onun kendi **kaçışlarıdır**. Bir iki dakika uzun gelir ama fazla uzatmak da balığı öldürür: bırakacaksan daha kalın misina kullan.')]),
 A('Kepçe',
  T('Balık yüzeye yan yattığında hazırdır. Kepçeyi **önce suya sok**, sonra balığı üstüne getir ve kaldır. Kepçeyle balığı kovalarsan son gücüyle kaçar.',**su(120),a=bal(280,170,150,'#8fa3b0'),k=ob('halka',280,205,w=60,c='#c8372d'),y=yazi(390,215,'kepçe',17,'#ffffff')),
  T('Kıyıda kepçen yoksa ıslak kuma **dalgayla birlikte** çek: dalga taşır, çekilince balık kumda kalır. Misinadan tutup havaya kaldırma; beş kiloluk misina, çırpınan iki kiloyu taşımaz.',yeni=1,**DZ,a=bal(240,215,160,'#8fa3b0'))),
 tani('Nerede hata yaptı?',
  q3('Video: adam freni sonuna kadar sıkmış, “kaçırmam” diyor. Balık fırladı ve **çat**. Freni neye ayarlamalıydı? Misinası 9 kiloluk.',dict(**ol('fren')),['Yaklaşık 2,5–3 kiloya','9 kiloya, tam dayanımına','Yarım kiloya'],'Ani çekişte yük bir anda **iki üç katına** çıkar, düğüm de misinadan zayıftır. Üçte bir bu payı bırakır.',['','İlk hamlede kopar; gördün.','Balık hiç yorulmaz, bütün misinayı alır.']),
  q3('Balık iskele ayağına doğru koşuyor; dolanırsa **biter**. Fren doğru ayarda. Ne yaparsın?',dict(k=ob('blkiyi',240,145)),['Kamışı yana yatırıp yönünü çeviririm','Freni sonuna kadar sıkarım','Misinayı tamamen boşaltırım'],'Kafasının **yönünü** değiştirmek, gücünü yenmekten kolaydır: yandan çekiş balığı döndürür. Son çare, elinle makaraya hafifçe **dokunup** freni bir an artırmaktır.',['','Bir anlık panik, bir kopuk misina.','Bazen durur, ama iskeleye girerse geç kalırsın.'])),tag='Yap')

birak=D('birak','Bırak ya da doğru öldür',9,
 A('Suya geri dönecekse',
  T('Bırakılan balığın çoğu yaşar, **doğru** bırakılırsa. Üç düşmanı var: havada geçen süre, kuru el, derine inmiş iğne. Nefesini tut: sen zorlanınca o da zorlanıyor demektir.',a=kt(90,130,'süre',130,90,'#f6d9cf',z1=24),b=kt(240,130,'kuru el',130,90,'#f6d9cf',z1=24),c=kt(390,130,'derin iğne',130,90,'#f6d9cf',z1=24)),
  T('**Islak elle**, karnının altından tut; solungacına parmak sokma. İğneyi girdiği yoldan geri it, pense ile çevir. Mümkünse balık **sudan hiç çıkmasın**.',yeni=1,**su(100),a=bal(240,180,190,'#8fa3b0')),
  T('Yorgun balığı fırlatma. Suda, başı **akıntıya** dönük, elinde tut: solungacından su geçsin. Kuyruğunu kendi sallayınca bırak. Bazen bir dakika sürer; günün en güzel dakikası olur.',yeni=1,**su(100),a=bal(240,180,190,'#8fa3b0',yuz2=1),o=ok(60,150,130,165,'akıntı',c='#fff',tc='#fff'))),
 B('adim','Alacaksan: çabuk ve temiz',
  dict(b='Kovada çırpınarak ölen balık hem acı çeker hem **kötü** olur: kaslarında asit birikir, eti yumuşar. Doğrusu iki dakika sürer.',a=dict(**DZ,a=ob('cuval',240,238,s=1.6,c='#5a8ab0'),x=ob('carpi',240,150,w=34))),
  dict(t='Sersemlet',b='Başının üstüne, gözlerin hemen arkasına, kısa bir sopayla **tek sert** vuruş. Balık anında bilincini yitirir.',a=dict(x=None,a=bal(240,130,260,'#8fa3b0'),h=ob('halka',168,118,w=20,c='#c8372d'))),
  dict(t='Kanını akıt',b='Solungaç yayını kes, bir kova **deniz suyunda** üç beş dakika beklet. Eti beyaz kalır, kokusu azalır.',a=dict(a=bal(240,130,260,'#8fa3b0'),h=ob('halka',184,130,w=20,c='#c8372d'))),
  dict(t='Soğut',b='Buz ve deniz suyu karışımı, tek başına buzdan **çabuk** soğutur, balığı da ezmez. Kovada güneşte durmak en kötüsü.',a=dict(h=None,a=kt(240,130,'buz + deniz suyu',300,110,'#cfe6ee',z1=26))),giris=1),
 A('Neden bu kadar acele?',
  F('**Palamut**, istavrit, uskumru, kolyoz: koyu etli balıklar ılıkta bekleyince etlerinde **histamin** oluşur. Pişirmek onu yok etmez. Yiyende yüz kızarır, baş ağrır: alerjiye benzer. Çaresi önceden: **buz**.','palamut')),
 tani('Kova başında',
  q3('Ağustos, 12.00. Sabah altıda tuttuğun on istavrit, **buzsuz kovada**, ılık suda. “Akşama kızartırız.” Ne dersin?',dict(**DZ,a=ob('cuval',240,238,s=1.6,c='#5a8ab0'),s=ob('daire',400,60,w=26,c='#f2b13c')),['Yemem, pişirmek kurtarmaz','İyice kızartılırsa sorun kalmaz','Limon sıkınca zararı gider'],'Koku her zaman uyarmaz. Bundan sonra: kovanda **donmuş iki su şişesi** bile yeter.',['','Histamin ısıya dayanır.','Limon kokuyu örter, histamini değil.']),
  q3('İğne balığın **boğazının derininde**, görünmüyor. Balık yasak boyda, bırakacaksın. En iyi yol?',dict(a=bal(240,140,260,'#8fa3b0'),y=yazi(240,240,'iğne içeride',17,G1)),['Misinayı kesip bırakırım','Çekip çıkarırım','Penseyle içeride arar, söker çıkarırım'],'Bekleyen iğneyle yaşayabilir; çoğu zamanla paslanıp düşer. Zorla çıkarmak **kesin** öldürür. Sıkça oluyorsa daha erken vur ya da daire iğne kullan.',['','İç organıyla birlikte gelir.','Aynı sonuç, daha uzun acı.'])),tag='Öğren')

mutfak=D('mutfak','Kovadan tabağa',8,
 B('adim','İlk ayıklama',
  dict(b='İskelede öğrenirsen mutfak batmaz. Keskin bıçak, bir kap su, eski gazete. Artıkları **poşetle**: iskelede bırakılan iç organ, yarın herkesin yasağı olur.',a=dict(a=bal(240,140,300,'#8fa3b0'))),
  dict(t='Pul',b='Kuyruktan başa doğru, **bıçağın sırtıyla**. Balık suyun içindeyken yaparsan pul sıçramaz. İstavrit pulsuza yakındır; yan çizgisindeki sert kısmı kes.',a=dict(a=bal(240,140,300,'#8fa3b0'),o=ok(360,90,170,90,'kuyruktan başa',c=K,ty=-8))),
  dict(t='Karın',b='Arka delikten başa doğru, bıçağın ucu **sığ**: safrayı delersen eti acılaşır.',a=dict(a=bal(240,140,300,'#8fa3b0'),o=None,o2=ok(300,196,170,186,c=K))),
  dict(t='Solungaç ve kan',b='Solungaçları kopar, omurganın altındaki **koyu kan** çizgisini tırnağınla sıyır. Balık kokusunun yarısı oradadır.',a=dict(a=bal(240,140,300,'#8fa3b0'),o2=None,h=ob('halka',160,140,w=22,c='#c8372d'))),
  dict(t='Kurula',b='Soğuk suyla çabuk yıka, **iyice kurula**. Islak balık kızarmaz, haşlanır; üstelik yapışır.',a=dict(h=None,a=kt(240,140,'kuru balık = çıtır balık',330,90,'#fff1cc',z1=22))),giris=1),
 fms('Hangi balık, hangi ateş?','Yağ oranı ve boy karar verir.',[('t','Tava'),('i','Izgara'),('b','Buğulama')],
  ('🐟','Parmak boyu istavrit, on beş tane','t','Mısır ununa bula, **kızgın** yağ, az az. Kılçığı bile çıtırdar.','Izgaranın telinden düşmez mi?'),
  ('🔥','Ekim lüferi, yağlı, 700 gram','i','Yağlı balık kendi yağında pişer. Üstüne sos değil, **limon ve tuz**.','Kendi yağı bolken ne eklersin?'),
  ('🍲','Yazın yağsız kalmış bir levrek','b','Domates, biber, zeytinyağı, kapak kapalı on beş dakika. Kuru eti **buhar** kurtarır.','Yağsız balık közde ne olur?'),
  ('🥄','Kılçığı bol tatlı su kefali','t','Sırtına iki milimetre arayla **çentik** at: ince kılçıklar kızarırken erir.','Kılçığı ne yok eder?')),
 A('Pişti mi?',
  T('En kalın yerine çatal sok, hafifçe çevir. Et **matlaşmış ve yaprak yaprak** ayrılıyorsa tamam. Saydam ve yapışıksa bir dakika daha. Kabaca: her iki santim kalınlığa on dakika.',a=kt(125,130,'saydam\nbekle',180,100,'#dfe6f2',z1=24),b=kt(355,130,'mat, yaprak\nhazır',180,100,'#dcefdf',z1=24)),
  T('Bir uyarı: **balon balığı** ne kadar pişerse pişsin zehirlidir, pişirmek çözmez. Tanımadığın balığı yeme; bir fotoğraf ve bir usta yeter. Bunu ayrı derste ele alacağız.',yeni=1,a=bal(240,140,200,'#9aa58a',benek=1,h=0.42),x=ob('carpi',240,140,w=60))),
 tani('Tezgâhta',
  q3('Balıkçıda iki levrek. **A**: gözü parlak ve dışa bombeli, solungacı kırmızı. **B**: gözü çökük, solungacı kahverengi, ucuz.',dict(a=kt(125,130,'A\nparlak göz',180,100,'#fff',z1=24),b=kt(355,130,'B\nçökük göz',180,100,'#fff',z1=24)),['A taze; B günlerce beklemiş','B taze; koyu renk doğal','Fark yalnız cinsten'],'Bastır: et **geri geliyorsa** taze. Taze balık denizin kokar, “balık” gibi değil. Artık iki taraftan da biliyorsun: hem tutan hem seçen.',['','Kan bekledikçe kararır.','İkisi de levrek.']),
  q3('Yarım kiloluk balığı ızgaraya koyar koymaz çevirmeye çalıştın; derisi **yapıştı ve yırtıldı**.',dict(a=bal(240,130,220,'#a0705a'),b=ob('cizgi',100,190,x2=380,y2=190,c='#5b6270',w=5)),['Izgara soğuktu ya da balık ıslaktı','Balık çok tazeydi','Izgara fazla kızgındı'],'Önce ızgarayı kızdır ve yağla, balığı kurula. Deri pişince **kendiliğinden bırakır**; bırakmıyorsa daha erkendir.',['','Tazelik yapıştırmaz.','Kızgın ızgara yapışmayı azaltır.'])),tag='Öğren')

# ───────── Kurallar
KART=[['istavrit','12 cm','toplam 5 kg','yok'],['lüfer','18 cm','toplam 5 kg','yok'],['levrek','25 cm','toplam 5 kg','yok'],['çipura','20 cm','toplam 5 kg','yok'],['palamut','25 cm','toplam 5 kg','1 Nis–14 Ağu'],['kalkan','45 cm','1 adet','15 Nis–15 Haz'],['orfoz','—','tümüyle yasak','her zaman'],['sazan','40 cm','5 adet','bölgeye göre bahar'],['turna','40 cm','5 adet','15 Ara–31 Mar'],['doğal alabalık','25 cm','3 adet','1 Eki–28 Şub']]
kural=D('kural','Cetvel, takvim, kova',10,
 A('Kuralın mantığı',
  T('Bir balığın yasal en küçük boyu, çoğunun **en az bir kez** yumurta bıraktığı boydur. Ondan küçüğünü almak, tarladan tohumu toplamak gibidir.',a=bal(120,140,60,BM),b=bal(320,140,190,BM),t1=yazi(120,200,'daha hiç\nyumurtlamadı',16,K),t2=yazi(320,220,'en az bir kez',16,Yy)),
  T('Boy, ağzı kapalı balığın **burnundan kuyruk ucuna** kadar ölçülür. Kamışına çizgi çek: 12, 18, 20, 25. Tebliğ küçük bir pay (yüzde 5) tanır; sen payı değil, **sınırı** hedefle.',yeni=1,a=bal(240,120,300,BM),b=ob('cizgi',90,190,x2=390,y2=190,c='#1d1d22',w=3),c=ob('cizgi',90,180,x2=90,y2=200,c='#1d1d22',w=3),d=ob('cizgi',390,180,x2=390,y2=200,c='#1d1d22',w=3)),
  T('Kilo sınırı olan balıklarda toplam **5 kilo**: bütün türler, bütün günler birlikte. Adetle sınırlı olanlarda sayı geçerlidir. Tek bir balık 5 kiloyu aşıyorsa o balık sayılır, atılmaz.',yeni=1,a=ob('cuval',150,236,s=1.8,c='#5a8ab0'),b=yazi(330,150,'5 kg',54,G1))),
 dict(t='blboy',h='Alıkoy mu, bırak mı?',kart=KART,tur=[
  dict(ad='istavrit',cm=11,al=0,b='**Eylül**, iskele. İstavrit, **11 santim**.',ex='Sınır 12 santim. (Eylül 2026’da 13’ten 12’ye indirildi; internetteki eski listeler hâlâ 13 yazar.)'),
  dict(ad='levrek',cm=31,al=1,renk='#8fa3b0',b='**Kasım**, kayalık. Levrek, **31 santim**. Kovanda iki kilo balık var.',ex='25’in üstünde, kilo sınırın dolmadı. Yine de levrek ilk yumurtasını çoğu yerde **30 dolayında** bırakır; 31 iyi bir seçim.'),
  dict(ad='palamut',cm=34,al=0,cizgi=1,renk='#6f8fa8',b='**Temmuz ortası**, tekne. Palamut, **34 santim**; kocaman!',ex='Boyu yeter ama **1 Nisan–14 Ağustos** arası kapalı. Bir ay sonra aynı balık yarım kilo daha ağır olacak.'),
  dict(ad='turna',cm=46,al=0,benek=1,renk='#7f8f5a',boy=0.2,b='**Ocak**, göl. Turna, **46 santim**.',ex='Turna erken yumurtlar: **15 Aralık–31 Mart** yasak. Aynı gün aynı gölde sudak serbest olabilir; o da 15 Mart’ta kapanır.'),
  dict(ad='sazan',cm=52,al=0,renk='#b09a5a',boy=0.36,b='**Ekim**, baraj. Sazan, **52 santim**. Kovanda sabahtan beri tuttuğun **beş** sazan var.',ex='Boy tamam, dönem tamam, **sayı doldu**. Altıncıyı fotoğrafla ve bırak.'),
  dict(ad='orfoz',cm=58,al=0,renk='#8a6a5a',boy=0.42,b='**Ağustos**, Kaş. Zıpkıncı arkadaşın orfoz gösteriyor, **58 santim**. “Kimse görmeden pişirelim.”',ex='Orfoz tümüyle yasak: **on yılda** büyür, önce dişi yaşar sonra erkek olur. Büyüğünü almak, o kayalığın bütün erkeklerini almak demek.')]),
 B('kartlar','Bir de bunlar',
  ZZ('Işıkla avlanmak','Lüks lambası, su altı ışığı: amatöre **yasak**. Güvenlik için 50 watt’a kadar aydınlatma serbest.',i='yasak',**GECE,a=ob('daire',240,120,w=30,c='#ffe08a'),x=ob('carpi',240,120,w=40)),
  ZZ('Tırıvırı','Oltayla atılan küçük misina ağ. Kopunca yıllarca suda kalıp **kendi kendine** avlanmayı sürdürür: hayalet ağ. Satması da kullanması da yasak.',i='yasak',a=kt(240,140,'# # # #\n# # # #',220,110,'#e6eef2',z1=34),x=ob('carpi',240,140,w=52)),
  ZZ('Yüzme alanı','1 Nisan–15 Kasım arası, şamandırayla çevrili yüzme alanında avlanılmaz. İğne, balıktan önce **çocuğun ayağını** bulur.',i='mevsimlik',**su(120),a=ob('daire',120,126,w=10,c='#f2b13c'),b=ob('daire',240,126,w=10,c='#f2b13c'),c=ob('daire',360,126,w=10,c='#f2b13c')),
  ZZ('Balık çiftliği','Kafeslere 100 metreden yakın avlanmak yasak. Çevresinde balık çoktur, çünkü yem dökülür; halatlar da **pervaneye** dolanır.',i='100 metre',**su(110),a=ob('halka',180,150,w=40,c='#33353d'),b=ob('halka',300,150,w=40,c='#33353d')),b='Dört yasak ve nedeni. Kurallar 2028’e kadar geçerli olan tebliğden; yola çıkmadan **il müdürlüğünün** duyurusuna bak, yer yasakları değişir.'),tag='Yap')

guvenlik=D('guvenlik','İğne, diken, zehir',9,
 B('kartlar','Dokunma, tanı',
  F('Kuma gömülür; yalnız gözü ve sırtındaki **siyah diken** görünür. Hem çıplak ayağa hem ağdan çıkaran ele batar. Acısı çok şiddetlidir. Mırmır tutarken iğneden çıkar.','trakonya','Trakonya','kumda, dikenli'),
  F('Kaya gibi durur. Sırt ve solungaç dikenleri zehirlidir. Eti çok lezzetlidir: çorbası ünlü. Tutarken **alt dudağından** pense ile tut, dikenleri makasla kes.','iskorpit','İskorpit','kayada, dikenli'),
  F('Akdeniz’e **Kızıldeniz’den** gelen aslan balığı. Tüy gibi yüzgeçlerin içinde **on sekiz diken**. Yerli balıkları yediği için avlanması isteniyor; dikeni temizlenince yenir.','aslan','Aslan balığı','güneyde, istilacı'),
  F('Şişen, dişleri gaga gibi balık. Karaciğerinde, yumurtasında, derisinde **tetrodotoksin** var: panzehiri yok, pişirmek yok etmez. **Hiçbir parçası yenmez**, kediye de verilmez. Dişi parmak koparır.','balon','Balon balığı','asla yenmez'),
  F('Kuyruğunun üstünde testere gibi bir iğne. Kumda gömülü yatar; üstüne basarsan kuyruğunu kaldırır. Sığda ayağını **sürüyerek** yürü: kaçar.','vatoz','Vatoz','kuyruğu iğneli')),
 B('adim','Diken battıysa',
  dict(b='Trakonya, iskorpit, aslan balığı, vatoz: zehirleri aynı zayıflığa sahip. **Isı** bozar onları.',a=dict(a=yazi(240,140,'zehir ısıya dayanmaz',28,K))),
  ZZ('Sudan çık','Bayılma ihtimaline karşı kıyıya, yanında biriyle. **158**, **112** aklında olsun.',**DZ,a=kisi(180,238,c='#4a6a8a',yuz='uzgun'),b=kisi(280,238,c='#8a5a4a')),
  ZZ('Dikeni al, yıka','Görünen parçayı cımbızla çıkar, bol suyla yıka. Kesme, emme, bağlama: **hiçbiri** yapılmaz.',a=kt(125,130,'yıka',180,90,'#dcefdf',z1=26),b=kt(355,130,'emme, kesme',180,90,'#f6d9cf',z1=26)),
  ZZ('Sıcak su','Dayanabildiğin kadar sıcak (**en çok 45 derece**) suya yarım saat ile bir buçuk saat sok. Sağlam elinle dene: uyuşan el haşlandığını fark etmez.',a=kt(240,140,'40–45 °C\n30–90 dakika',280,120,'#f6d9cf',z1=30)),
  ZZ('Hastane','Şişlik ilerliyorsa, nefes daralıyorsa, diken eklemde ya da içeride kaldıysa **hemen**. Tetanos aşın on yılı geçtiyse her durumda.',a=ob('halka',240,140,w=70,c='#c8372d'),b=yazi(240,162,'112',44,'#c8372d')),giris=1),
 A('İğne eline battıysa',
  T('Tırnağı (ters dikeni) derinin **dışında** ise geri çek, yıka, temiz bez. İçerideyse çekme: et yırtılır. Misinayı kes, iğneyi oynamayacak biçimde sabitle, acile git; beş dakikalık iş.',a=ob('blyem',240,130,tip='',s=1.3)),
  T('Göz, yüz, boyun, eklem: **asla** kendin çıkarma. Ve en iyi ilk yardım önceden yapılan: gözlük, şapka, tırnağı penseyle **ezilmiş** iğne. Tırnaksız iğne balığı kaçırmaz (misina gerginse), senden de çabuk çıkar.',yeni=1,**DZ,a=kisi(240,238,c='#4a6a8a',gozluk=1))),
 tani('Kimin eline ne battı?',
  q3('Arkadaşın kumsalda çıplak ayakla yürürken bağırdı. Topuğunda tek küçük delik, acı dakikalar içinde **bacağına** yayılıyor. Suda sırtı siyah dikenli küçük bir balık. İlk yardım?',dict(**DZ,a=kisi(180,238,c='#8a5a4a',yuz='uzgun'),b=ob('balon',300,90,t='Yanıyor!')),['Dayanılır sıcak suya sokmak','Buz koyup üstünden sıkıca bağlamak','Kesip kanatmak'],'Trakonya. Su **en çok 45 derece**; kıyıda **termosun** varsa sıcak suyu ılıtarak başla, sahildeki kafeden iste. Buz acıyı bir an alır, zehri olduğu gibi bırakır.',['','Soğuk zehri bozmaz, bağlamak dokuya zarar verir.','Yarayı büyütür, zehri çıkarmaz.']),
  q3('Antalya’da oltana **balon balığı** geldi, misinayı da kesti. Yanındaki “kuyruk eti temizdir, ben yedim” diyor.',dict(a=bal(240,140,220,'#9aa58a',benek=1,h=0.42)),['Yemem, hiçbir yerini','Yalnız kuyruk etini yerim','İki saat haşlar, suyunu dökerim'],'Zehir balıktan balığa, **mevsimden mevsime** değişir. Türkiye’de her yıl zehirlenen oluyor; satışı ve yenmesi yasak. Bakanlığın toplayıp ödeme yaptığı dönemler olur: il müdürlüğüne sor.',['','Zehir ette de bulunabilir.','Isı onu bozmaz.'])),tag='Öğren')

# ───────── Harita
H=json.load(open(f'{KOK}/uret/veri/turkiye-harita.json',encoding='utf-8'))
for k in('il','ilad','bolge'):H.pop(k,0)
H['bolge']={};H['yol']={};H.setdefault('hat',{})
P=lambda la,lo:(round((lo-H['b0'])*H['kx']),round((H['e0']-la)*H['ky']))
Y={}
for k,(a,i,la,lo,n,d,u,g) in {
'galata':('Galata Köprüsü','İstanbul',41.0200,28.9731,'istavrit, zargana','Yirmi dört saat, omuz omuza. Çapari ve sabır. Akıntı kuvvetli: **100 gramın** üstünde kurşun. Sonbaharda lüfer de geçer.','Tramvayla Karaköy. İlk gün için en öğretici yer.','galata'),
'bogaz':('Sarıyer kıyıları','İstanbul Boğazı',41.1690,29.0570,'lüfer, palamut','Ekim ve kasımda balık Karadeniz’den Marmara’ya **iner**. Kıyıda kaşık, sandalda zoka. Gemi yoluna girilmez.','Sahil yolu boyunca.',None),
'canakkale':('Çanakkale Boğazı','Çanakkale',40.1530,26.4020,'lüfer, levrek, karagöz','İki deniz arasındaki boğaz: akıntı yemi taşır, balık kenarda bekler. Eylül–kasım **en iyi** aylar.','Kepez, Kilitbahir kıyıları.',None),
'saroz':('Saroz Körfezi','Edirne',40.6180,26.7200,'çipura, mırmır, sinarit','Kendini temizleyen, berrak, derin körfez. Kumsal avı için **ilkbahar ve sonbahar** akşamları.','Mecidiye, Erikli, Yayla sahilleri.',None),
'sapanca':('Sapanca Gölü','Sakarya',40.7170,30.2600,'turna, sazan, sudak','İstanbul’a en yakın büyük tatlı su. İçme suyu gölü: **motor yasak**, belirli yerlerde avlanılır.','Otoyolla İstanbul’dan 1,5 saat.','sapanca'),
'egirdir':('Eğirdir Gölü','Isparta',37.9500,30.8600,'sudak, sazan','Rengi gün içinde değişen dev göl. Sudak buraya 1955’te **sonradan** bırakıldı ve yerli balıkların çoğunu bitirdi: iyi niyetin faturası.','Isparta’dan 40 dakika.','egirdir'),
'keban':('Keban Baraj Gölü','Elazığ',38.7500,39.0500,'sazan, karabalık, turna','Fırat’ın dağlar arasına yayılmış gölü. Yüzlerce koy, her biri ayrı. Yaz geceleri **yayın**.','Elazığ’dan 45 dakika.','keban'),
'akyatan':('Seyhan ve Ceyhan ağzı','Adana',36.7300,34.9100,'levrek, kefal, mavi yengeç','Irmakların denize karıştığı yer: tatlı su, tuzlu su, bol yem. Dere ağzı kuralının **en büyük** örneği.','Karataş yönü.',None),
'kas':('Kaş ve Kekova','Antalya',36.2000,29.6400,'sinarit, lagos, lambuka','Kıyıdan on metrede yirmi metre derinlik. Korunan alanlar çok: **haritaya bakmadan** oltanı atma.','Fethiye ya da Antalya’dan 2–3 saat.',None),
'samsun':('Kızılırmak ağzı','Samsun',41.7200,35.9500,'kefal, levrek, kalkan','Karadeniz’in en büyük deltası. Kalkanın yumurtladığı kum: 15 Nisan–15 Haziran **yasak**.','Bafra’dan 30 dakika.',None),
'van':('Van Gölü','Van',38.6300,43.1500,'inci kefali','Tuzlu, sodalı suda yaşayan **tek** balık. İlkbaharda derelere, akıntıya karşı zıplayarak göçer. O göç sırasında avlanmak yasaktır; izlemek serbest ve unutulmaz.','Erciş, mayıs–haziran.',None),
'firtina':('Fırtına Deresi','Rize',41.0800,40.9500,'doğal alabalık','Soğuk, köpüklü, yeşil. Bazı kolları tümüyle **kapalı**: il müdürlüğünün listesine bak. Yalnız yapay yem.','Ardeşen’den Çamlıhemşin’e.',None)}.items():
  X,Yy2=P(la,lo);r=dict(a=a,i=i,k='s',x=X,y=Yy2,n=n,d=d,u=u)
  if g:r['g']='blk-'+g
  if k in('canakkale','saroz','kas','galata'):r['et']='sol'
  Y[k]=r
harita=D('harita','Türkiye’de nerede ne vurur?',10,
 dict(t='isgez',h='On iki su',b='Bir noktaya dokun: **hangi balık, hangi mevsim, ne yapmalı?** Sonra aralarından sen seçeceksin.',en=39.0,boy=35.0,km=1800,yer=list(Y),av=[
  dict(b='Kasım sabahı, yüzeyde kaynayan **lüfer** peşindesin; Ege ile Marmara’yı bağlayan su.',yer='canakkale',ex='Boğaz akıntısı ve sonbahar göçü birleşiyor. Çelik teli unutma.',ip='Kuzeybatıda.'),
  dict(b='Balık tutmayacaksın, **izleyeceksin**: mayısta derede akıntıya karşı zıplayan binlerce balık.',yer='van',ex='İnci kefali. Erciş’teki dere kenarı, o günlerde bir festival gibidir.',ip='Doğuda, büyük göl.'),
  dict(b='Bir daha tekrar etmemesi gereken deney: 1955’te bırakılan bir balık, gölün **yerlilerini** yok etti.',yer='egirdir',ex='Sudak. Bu yüzden canlı balık taşımak yasak.',ip='Göller yöresinde.'),
  dict(b='İlk kez olta tutacak bir arkadaşın var; arabasız, bir cumartesin, **İstanbul**.',yer='galata',ex='Malzeme satan da akıl veren de orada. Kamış bile kiralanır.',ip='Tramvay duruyor.')]),
 A('Balık yolda',
  dict(b='**Lüfer ve palamut** yazı Karadeniz’de geçirir. Eylülde su soğumaya başlayınca sürüler Boğaz’dan **Marmara’ya**, oradan Ege’ye iner.',a=dict(m=dict(k='ghharita',x=240,y=145,en=41.0,boy=29.2,km=760,goster='bogaz canakkale',oklar='31.4,42.1 30.0,41.7 29.15,41.32:#1f7ea6:7|29.0,40.95 28.0,40.75 27.0,40.48:#1f7ea6:7',yaz='sonbahar@30.9,42.3'))),
  dict(b='Baharda tersine döner: Karadeniz’e **çıkarlar**, yumurtlamaya. Bu iki geçiş, İstanbul’un kıyı balıkçılığının takvimidir. Boğaz bir huni gibidir: bütün sürü birkaç yüz metreden geçer.',a=dict(m=dict(oklar='26.4,40.05 27.2,40.55 28.4,40.85:#c8553d:7|29.05,41.05 29.4,41.6 31.0,42.0:#c8553d:7',yaz='ilkbahar@30.9,42.4'))),
  dict(b='Deniz ısındıkça Süveyş Kanalı’ndan gelen türler **kuzeye** yürüyor: aslan balığı, balon balığı, mavi yengeç. On yıl önceki “burada ne çıkar?” cevabı bugün eskidi.',a=dict(m=dict(en=37.2,boy=30.5,km=1500,goster='kas',oklar='33.6,35.4 30.5,35.75 28.0,36.3 26.6,37.6:#8a4fb0:7',yaz='güneyden gelenler@30.6,34.55')))),
 dict(t='issuz',h='Hafta sonunu seç',en=39.0,boy=35.0,km=1800,istek=[['deniz','Deniz'],['tatli','Tatlı su'],['bahar','İlkbaharda iyi'],['guz','Sonbaharda iyi'],['kolay','Acemiye uygun'],['levrek','Levrek var']],
  semt=[dict(yer='galata',e='deniz guz kolay bahar',b=''),dict(yer='canakkale',e='deniz guz levrek kolay',b=''),dict(yer='saroz',e='deniz guz bahar',b=''),dict(yer='sapanca',e='tatli guz kolay',b=''),dict(yer='egirdir',e='tatli guz',b=''),dict(yer='akyatan',e='deniz guz levrek bahar',b=''),dict(yer='samsun',e='deniz levrek guz',b=''),dict(yer='firtina',e='tatli bahar',b=''),dict(yer='kas',e='deniz bahar guz',b='')],tur=[
  dict(b='Çocuğunla ilk kez balığa gideceksin: **tatlı su**, **sonbahar**, **acemiye uygun**.',ist=['tatli','guz','kolay'],uy=['sapanca'],ex='Kıyısı düz, ulaşımı kolay. Çocuğa şamandıra ve mısır: batan şamandırayı görmek, titreşimi hissetmekten kolaydır.'),
  dict(b='Bu bahar levrek denemek istiyorsun: **deniz**, **ilkbaharda iyi**, **levrek**.',ist=['deniz','bahar','levrek'],uy=['akyatan'],ex='Irmak ağzı, bulanık su, kefal sürüleri: levreğin sofrası. Dere ağızlarında av yasağı olan bölümler var; önce **il müdürlüğüne** sor.')]),tag='Yap')
for q in harita['steps'][1]['beats']: q['a']['m']=dict(q['a']['m'])
harita['steps'][1]['beats'][0]['a']['m'].update(kabart=1)

sinav=D('sinav','Defterin ilk sayfası',9,
 dict(t='bltakim',h='İki su, iki takım',tur=[
  dict(b='**Alabalık deresi**, haziran. Su berrak, dar, hızlı. Kurala uyan takım?',kat=[dict(ad='Yem',o=[['Küçük döner kaşık',1,''],['Solucan',0,'Akarsuda alabalığa **doğal yem yasak**.']]),dict(ad='Misina',o=[['0,18 mm',1,''],['0,40 mm',0,'Berrak suda görünür, kaşığı da atamazsın.']]),dict(ad='Yürüyüş',o=[['Akıntıya karşı, aşağıdan yukarı',1,''],['Yukarıdan aşağı',0,'Balık başı yukarıda: seni **önünden** görür, bulanıklık da önünden gider.']])],ex='Tek iğne ve ezilmiş tırnak da ekle: bırakacağın küçükler yaşasın.'),
  dict(b='**Kumsal**, eylül akşamı, hafif dalga. Hedef çipura.',kat=[dict(ad='Yem',o=[['Boru kurdu ya da küçük yengeç',1,''],['Tüylü çapari',0,'Çipura dipte arar; dikine çekilen tüy ona göre değil.']]),dict(ad='Nereye',o=[['Setin gerisindeki kanala',1,''],['Olabildiğince uzağa',0,'Sofranın üstünden aşırdın; kanal **yakında**.']]),dict(ad='Fren (sehpada beklerken)',o=[['Gevşek',1,''],['Sonuna kadar sıkı',0,'İlk çekişte kamış **denize gider**.']])],ex='Tık tık… bekle… çekiş. Şimdi freni sık ve kaldır.')]),
 fms('Doğru mu, iskele efsanesi mi?','Duyduğun sekiz cümleden altısı.',[('d','Doğru'),('e','Efsane')],
  ('🔢','İğnenin numarası büyüdükçe iğne küçülür','d','1’e kadar; sonra 1/0, 2/0 diye **büyür**.','İğne kartına dön.'),
  ('💪','Freni sıkı tutan balık kaçırmaz','e','Sıkı fren **koparır**. Üçte bir.','Kaç kiloluk misina neyi taşıdı?'),
  ('🌅','En iyi saatler şafak ve gün batımıdır','d','Işık azalırken avcı avını daha iyi görür.','Yazın öğlen ne oluyordu?'),
  ('🍳','Balon balığı iyi pişerse yenir','e','Zehri ısıya dayanır. **Hiçbir zaman**.','Panzehiri var mıydı?'),
  ('📏','12 santimlik istavrit alınabilir','d','Sınır Eylül 2026’dan beri 12 santim.','Cep kartına bak.'),
  ('🌙','Ay takvimi olmadan balığa çıkılmaz','e','Türkiye’de gelgit küçük, kanıt zayıf. **Su sıcaklığı** çok daha önemli.','Kanıtı güçlü olan hangisiydi?')),
 karar('Senin sabahın',
  dict(z='05.50, bilmediğin bir kıyı',b='Hava alacakaranlık, hafif esinti. Kamış hazır. Önünde kumsal, ileride kayalık ve iskele. Solda, çizimin dışında, küçük bir **dere ağzı**.',a=dict(k=ob('blkiyi',240,145)),
   o=[['On dakika bakar, sonra derenin karıştığı yere giderim','Su orada iki renk. İlk çek-durda kamış eğildi: **levrek**.'],['Hemen önüme atarım','Yarım saat boş. Sonra dere ağzında martıları fark ettin.']]),
  dict(z='06.25',b='Levrek kıyıda. Cetvel: **24 santim**. İlk levreğin. Kimse bakmıyor.',a=dict(k=None,a=bal(240,140,240,'#8fa3b0'),b=yazi(240,230,'24 cm',30,G1)),
   o=[['Suda fotoğraf çeker, bırakırım','Kuyruğunu bir kez salladı ve gitti. Deftere: “24 santim, dere ağzı, 05.58, bıraktım.”','son','Balıkçı oldun'],['Bir santimden bir şey olmaz, alırım','Tebliğdeki küçük pay seni belki **cezadan** kurtarır. Ama o levrek daha hiç yumurta bırakmamıştı.','son','Defterde boş satır']]),
  ex='İyi balıkçı çok tutan değil, **bir daha** tutabilecek kadar bırakandır. Defterine tarihi yaz.'),tag='Yap')
