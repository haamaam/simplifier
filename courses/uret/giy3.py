"""İyi giyinmek, ayırt edici parçalar (1): fark, köken, zincir, uç, boyunluk, yüzük, taş, saat, bilek. iyi-giyinmek.py kullanır.
Fotoğraflar: courses/gorsel/gy-*, uzun olanlar kenarlarından bulanık zeminle genişletildi. PAY = asıl fotoğrafın genişlik payı; M() işaret yerini buna göre çevirir.
Kaynaklar: Bellezza, Gino, Keinan 2014 (kırmızı spor ayakkabı etkisi); zincirler Brilliant Earth, Jewelers of America; zihgir İdil dergisi ve KÜRE; künye Military.com, USAMM;
saat ölçüsü Teddy Baldassarre, dalgıç bileziği ISO 6425; turkuaz GIA, Oltu taşı Ankara Üniversitesi ders notu; bandana The Manual; serçe parmak Gentleman's Gazette."""
from giy2 import *
PAY={'agir':.95,'bolo':.826,'bolocu':.882,'boncuk':.958,'brando':.826,'breton':.826,'casio':.826,'cekic':.868,'cizgiatki':.826,'dean':.826,'depp':.828,'dugme':.95,'fitilceket':.826,'hakim':.826,'hirka':.826,'igne':.95,'incekolye':.826,'isci':.826,'jobs':.826,'joel':.826,'kaban':.828,'kaban2':.826,'kasgoz':.826,'kasket':.914,'katkat':.95,'kotkot':.826,'kravatli':.95,'krono':.826,'m65':.826,'mavimendil':.826,'mcqueen':.826,'momoa':.826,'nato':.826,'okcu':.826,'pilotgoz':.826,'pounamu':.827,'richards':.826,'sekstant':.826,'selim':.826,'tarla':.878,'yelek':.826,'zincirli':.826}
def X(g,x): return round(.5+(x-.5)*PAY.get(g,1),3)
def P(b,g,t=None,i=None,z=None,m=()):   # photo beat; z and m are read off the photo itself
  r=F(b,g,t,i,[X(g,z[0]),z[1],z[2]] if z else None)
  if m:r['m']=[[X(g,q[0]),q[1],q[2]] for q in m]
  return r
def bak(h,*t): return dict(tani(h,*t),kis=1)   # photo questions: smaller picture so every answer is on screen
def f3(b,g,o,ex,no=('','','')): return dict(b=b,g='gy-'+g,o=o,ex=ex,no=list(no))   # a tani round on a photo
def bul(h,*tur): return dict(t='gybul',h=h,tur=[dict(g='gy-'+q[0],b=q[1],p=[[X(q[0],p[0]),*p[1:]] for p in q[2]],y=[[X(q[0],p[0]),*p[1:]] for p in q[3]],ip=q[4],ex=q[5]) for q in tur])

# ───────── göz nereye gider
fark=D('fark','Göz nereye gider?',9,
 A('Aynı kıyafet, tek fark',
  P('Siyah kazak, siyah hırka. Buraya kadar akılda kalacak bir şey yok. Şimdi boynuna bak.','siyahzincir'),
  P('Kalın gümüş bir zincir, **kumaşın üstünde**. Siyah zemin onu parlattı. Göz önce buraya, sonra yüze gidiyor.','siyahzincir',z=[.55,.8,1.9],m=[[.588,.76,'zincir']]),
  P('Kulakta küçük bir halka daha var. Zincirle aynı metal ve çok küçük: **yarışmıyor**, eşlik ediyor.','siyahzincir',z=[.62,.62,1.9],m=[[.647,.5,'küpe']]),
  P('Bir de şuna bak: siyah tişört, kalın zincir, dev bir uç. Bu artık fısıltı değil, **afiş**. Sahnede doğru, ofiste değil. İkisi de siyah üstüne gümüş; aradaki fark boy ve parça sayısı.','agir',m=[[.57,.52,'uç'],[.74,.71,'saat']])),
 B('kartlar','Gözü çeken üç şey',
  P('Açık zeminde koyu, koyu zeminde açık. Gömlek açık renkse incecik zincir **kaybolur**. Bu fotoğrafta kolyeyi bulmak için aramak gerekiyor; bu da bir tercih.','incekolye','Zıtlık',m=[[.48,.72,'']]),
  P('Yüze yakın olan önce görülür: gözlük, küpe, yaka, kolye. Turkuaz taş burada yüzün **tam altında** duruyor.','momoa','Yüze yakınlık',m=[[.45,.86,'turkuaz']]),
  P('Konuşurken el oynar, göz **oynayanı izler**. Saatle yüzük bu yüzden sandığından çok görünür.','kravatli','Hareket',m=[[.41,.89,'saat']])),
 A('Kuralı bozan ne zaman havalı olur?',
  T('2014’te Harvard’dan araştırmacılar sordu: herkesin resmî giyindiği yerde kurala uymayan nasıl görünür? Denemelerden birinde hoca, yöneticilere **kırmızı spor ayakkabıyla** ders verdi.',a=kt(130,145,'koyu takım',180,90,'#dfe6f2',z1=21),b=yazi(240,145,'+',34),c=kt(350,145,'kırmızı\nspor ayakkabı',180,90,'#f6d9cf',z1=21)),
  T('Kurala uymayanı daha **başarılı ve yetkin** buldular. “Bunu göze alabiliyor” diye düşündüler.',yeni=1,a=cb(150,90,'herkes gibi','','#8a9aba',y=236),b=cb(330,150,'bilerek farklı','','#2f7d43',y=236)),
  T('Bir şartı vardı: **bilerek yapıldığı** belli olacak. Bilmeden yapmış gibi görünen adam puan kazanmadı.',yeni=1,a=kt(125,145,'karar gibi\ngerisi düzgün\ntek ayrıntı farklı',205,130,'#dcefdf',z1=18),b=kt(355,145,'kaza gibi\nher şey dağınık\nbiri de farklı',205,130,'#f6d9cf',z1=18))),
 bul('Ayrı duranı bul',
  ('fitil','Sakin bir kıyafet: kadife ceket, krem kazak. Küçük ama **gözü yakalayan** bir ayrıntı var. Dokun.',[[.56,.73,.07]],[[.43,.34,.09,'Gözlük yüzün parçası, her gün orada. Daha küçük ve **parlak** bir şey ara.'],[.42,.62,.08,'Kazak zemin görevinde. Onun yanında **parlayan** ne var?']],'Ceketin yakasına bak.','Yakadaki altın renkli iğne. Kıyafetin **tek parlak noktası**, o yüzden bir santim bile yetiyor.'),
  ('mcqueen','Steve McQueen, 1968. Kareli takım, kravat, yelek. Çoğu insanın taktığı şeyler. Takımı **farklı kılan** parçaya dokun.',[[.5,.6,.12]],[[.48,.37,.07,'Kravat o yıllarda herkesteydi. Biraz **aşağı** in.'],[.61,.44,.06,'Cep mendili de güzel ama dikkatini çeken **metal** bir şey var.']],'Yeleğin ön yüzüne bak.','Yelekten sarkan **köstek**: cep saatinin zinciri. 1968’de herkes kol saati takarken o, bir kuşak önceki parçayı seçti.'),
  ('zincirli','Beyaz atlet, kot. En ucuz kıyafet. Belin **altında** onu farklılaştıran parçaya dokun.',[[.35,.88,.1]],[[.47,.79,.08,'Toka da iddialı. Onun **solundan** sarkana bak.'],[.42,.14,.14,'Şapka sahnenin parçası. Soru **belden aşağısı**.']],'Kotun cebine bak.','**Cüzdan zinciri**. Motosikletçiler cüzdanı düşürmemek için taktı, sonra kendisi parça oldu.')))

# ───────── işten gelen parçalar
koken=D('koken','İşten gelen parçalar',8,
 B('kartlar','Süs değil, alet',
  P('Uçakta cam gökyüzünü kısmalı, göz altını da örtmeli. Damla biçimi **pilotun** işine yaradığı için var.','pilotgoz','Pilot gözlüğü','gökyüzü',m=[[.36,.36,'']]),
  P('Soğuk güvertede eldivenle ilikleyebilmek için düğme yerine **tahta çubuk** ve ilmek. Subayın sırtındaki duffle kaban.','sekstant','Çubuk düğme','deniz',m=[[.507,.615,'']]),
  P('Motorda rüzgâr önden gelir. Fermuar yana kaydı, üstüne binen kumaş rüzgârı **kesti**.','joel','Çapraz fermuar','motosiklet',m=[[.52,.66,'']]),
  P('Kapağı camı koruyor, telden kulakları kayış takmak için. Cep saati, siperde **bileğe çıktı**.','siper','Kol saati','siper',m=[[.68,.78,'kulak']]),
  P('Alet, kalem, metre: her cebin bir işi vardı. Fransa’da **işçi mavisi** diye bir renk doğdu.','isci','İşçi ceketi','atölye'),
  P('Metale basılmış ad, numara, kan grubu. Takı olsun diye değil, askerin **kimliği** belli olsun diye yapıldı.','usdog','Künye','ordu')),
 A('Neden iş görür?',
  P('Bu parçalar farklıdır ama **tuhaf değildir**. Her ayrıntının bir nedeni var, göz de bunu sezer. Süs olsun diye konmuş fermuar öyle durmaz.','biker'),
  T('Alırken kendine sor: bu cep, bu toka, bu düğme **çalışıyor mu**? Sahte cep, dikili fermuar, yapıştırma toka gördüysen bırak.',yeni=1,a=kt(125,145,'gerçek\ncep açılıyor\nfermuar çalışıyor',205,130,'#dcefdf',z1=18),b=kt(355,145,'taklit\ndikili cep\nsüs toka',205,130,'#f6d9cf',z1=18))),
 bak('Bu ayrıntı ne işe yarıyordu?',
  f3('Kolun üstünde fermuarlı küçük bir cep. MA-1 bomber ceket, savaş uçağı pilotları için.','bomber',['Kalem koymaya','Eldiven asmaya','Rütbe saklamaya'],'Dar kokpitte öndeki ceplere ulaşılmıyordu, **kol cebi** her zaman elinin altındaydı.',['','Eldiven o cebe sığmaz.','Rütbe görünmek için takılır.']),
  f3('Kâğıt gibi sade bir saat ama üstünde **küçük bir ok** var. 1940’lardan.','tarla',['Devlet malı işareti','Kuzeyi gösterir','Pil bitti uyarısı'],'İngiliz ordusu kendi malına bu oku basardı. Bugün koleksiyoncular **o oku** arıyor.',['','Pusula değil, saat yerinde sabit.','Kurmalı saatte pil yok.']),
  f3('Ceketin astarı parlak turuncu değil, bu kez kırmızı **ekose**. Golfçüler için tasarlanan kısa ceket.','harrington',['Belde bitmesi vuruşu rahatlatır','Ekose sıcak tutar','Uzaktan görülür'],'Kısa boy, lastikli bel: kollar **serbest döner**. Ekose astar ise yalnız sana ait bir ayrıntı.',['','Desen ısıtmaz.','Astar içeride, uzaktan görünmez.'])))

# ───────── zincirler
zincir=D('zincir','Zinciri adıyla iste',11,
 B('kartlar','Dokuz zincir',
  P('Düz oval halkalar birbirine dik. En eski ve en sade. **Uç taşımak** için ilk seçenek.','forsa','Forsa','sade'),
  P('Halkalar yuvarlak ve eş. Forsadan **tok** durur, uçsuz da takılır.','rolo','Rolo','tok'),
  P('Üç kısa, bir uzun halka. Halkalar bükülüp **yassılmış**, boyuna yatar. İtalyan işi, erkekte çok yaygın.','figaro','Figaro','ritimli'),
  P('Halkalar sarmal döner, ışığı **her açıdan** kırar. Uzaktan ip gibi görünür.','burgu','Halat (burgu)','parlak'),
  P('Halka değil, minik **küpler**. İnce olanı bile kolay kıvrılıp kalmaz.','venedik','Venedik (kutu)','köşeli'),
  P('Dört yandan örülen sık bir **ip**. Yumuşak akar, dolaşmaz.','basak','Başak','akıcı'),
  P('Yan yana V’ler. Sık ve ağır; ağır uç taşır, **kıvrılıp kırılmaz**.','franco','Franco','ağır'),
  P('Halkalar birbirinin içinden geçerek kabartma yapar. Kalını **tek başına** takılır.','kral','Kral','başrol'),
  P('Bilyalar, aralarında kısa çubuklar. Künye zinciri budur; küçük kilidi zorlanınca **açılır**.','top','Top (bilyalı)','asker')),
 A('Sağlam olan hangisi?',
  P('Tek bir “en sağlam” zincir yok. Aynı modelin **kalını** incesinden, **içi dolusu** boş olanından sağlamdır. Adından önce gramını sor.','franco'),
  P('Gurmet: halkaları bükülüp yassılmış düz zincir. Figaro onun ritimli kardeşi. Kopsa bile kuyumcu **kolayca** onarır. Halatı onarmak zordur, sarmal bozulur.','figaro',z=[.35,.4,2.2]),
  T('Dükkânda kur: **model, kalınlık, boy, ayar**. “Gurmet, dört milim, elli beş santim, 925 gümüş.” Satıcı ne istediğini tek cümlede anlar.',yeni=1,a=kt(75,145,'gurmet',112,70,'#dfe6f2',z1=18),b=kt(190,145,'4 mm',100,70,'#fff1cc',z1=18),c=kt(300,145,'55 cm',100,70,'#dcefdf',z1=18),d=kt(410,145,'925',100,70,'#f6d9cf',z1=18))),
 bak('Zinciri tanı',
  f3('Halkalara bak: hepsi aynı mı?','figaro',['Figaro','Rolo','Venedik'],'Üç kısa, bir **uzun**. Bu ritim yalnız figaroda var.',['','Rolonun halkaları eş ve yuvarlak.','Venediğin halkası küp.']),
  f3('Halka yok gibi, köşeli.','venedik',['Venedik','Halat','Forsa'],'Minik **küpler**: Venedik, öteki adıyla kutu zincir.',['','Halat sarmal döner.','Forsa oval halkalı.']),
  f3('Işık her yönden kırılıyor, ip gibi dönüyor.','burgu',['Halat','Başak','Kral'],'Sarmal dönen, **halat**. Parlaktır; mat isteyen gurmete dönsün.',['','Başak yuvarlak örülür ama dönmez.','Kralın kabartması iridir.']),
  f3('Bir tişörtün üstüne **tek başına** takılacak, ağır bir şey istiyorsun. Bu olur mu?','kral',['Olur, uç takmam','Olur, uç da takarım','Yalnız gömlek altına'],'Kral örgü zaten başrol. Uç takarsan **iki başrol** olur.',['','Örgü ile uç birbirini örter.','Bu kalınlık saklanmaz.'])),
 fms('Hangi işe hangi zincir?','Kuyumcudasın. Her istek için rafı seç.',[('u','Uç taşır'),('t','Tek başına')],
  ('🧿','Küçük nazarlık asacağım','u','İnce forsa ya da venedik. Zincir **görünmesin**, uç görünsün.','Küçük uç neyin arkasında kaybolur?'),
  ('👕','Siyah tişörtün üstüne, uçsuz','t','Dört beş milim gurmet ya da figaro **yeter**.','Uç yok, zincir konuşacak.'),
  ('🪖','Babamın künyesini takacağım','u','Top zincir ya da sağlam bir **forsa**.','Künye bir uç mu, zincir mi?'),
  ('🖤','Balıkçı kazağın üstünde kalın bir kral','t','Tek başına, **tok** durur.','Kabartmalı zincire uç gider mi?')))

# ───────── uçlar
uc=D('uc','Zincirin ucundaki hikâye',10,
 B('kartlar','Altı uç, altı anlam',
  P('Askerin kimliği. İki taneydi: biri bedende kalır, öteki **kayda** giderdi. Kenarındaki çentik basma makinesi içindi; dişe takılır hikâyesi uydurma.','kunye','Künye','ordu',m=[[.5,.84,'çentik']]),
  P('Kem gözden koruduğuna inanılan mavi cam. Bizde herkes anlar, açıklama istemez. **Küçüğünü** ve gümüş çerçevelisini ara, büyüğü anahtarlık gibi durur.','nazar','Nazar','Anadolu'),
  P('Thor’un çekici, Viking döneminden gümüş bir uç. Bugün çoğu kişi için film kahramanı; bazıları için **inanç**. Bazı aşırı gruplar da kullanır, bilerek tak.','cekic','Mjölnir','kuzey'),
  P('Yeni Zelanda’da Maorilerin yeşim uçları. Olta biçimi güvenli deniz yolculuğu dilemektir. **Hediye edilmesi** âdettir.','pounamu','Pounamu','deniz'),
  P('Gümüş çerçevede turkuaz ve boncuk dizisi. **Uzun** takılır, açık yaka ister. Üstündeki kumaş düz, mat, tek renk.','momoa','Taşlı uç','sıcak',m=[[.45,.86,'']]),
  P('Papyonun altında uçlu kolye, yakada iğne, cepte mendil. Ödül gecesinde olur. Günlükte **ikisini çıkar**, birini bırak.','katkat','Gece uçları','kutlama',m=[[.54,.87,'kolye'],[.34,.76,'iğne']])),
 A('Uç nasıl seçilir?',
  T('İlk soru: **bana ait mi**? Dedenin künyesi, doğduğun yılın parası, bir seyahatten taş. “Vitrinde güzeldi” cevabı bir ay sonra sıkar.',a=kt(125,145,'benim\ndedemin parası\naskerlik künyem',205,130,'#dcefdf',z1=18),b=kt(355,145,'vitrinin\nanlamını\nbilmediğim',205,130,'#f6d9cf',z1=18)),
  P('İkinci soru: **boyu**. Uç, başparmak tırnağın kadarsa her yere gider. Serçe parmağın boyunu geçerse düz ve koyu kumaş ister.','cekic'),
  T('Üçüncü soru: **halkası**. Ucun üstündeki halkadan zincirin kilidi geçmeli. Geçmiyorsa zinciri çıkarmadan ucu değiştiremezsin.',yeni=1,**goz(yaka='gomlek2',L=55,mm=2,up='madalyon',isaret='140,-30,halka,14,30'))),
 bul('Uçları bul',
  ('bolocu','Bu adamın boynunda **iki ayrı** şey asılı. Aşağıda sallanan, tahta renkli uca dokun.',[[.36,.79,.1]],[[.37,.61,.07,'Turkuaz taş ipin **tokası**. Asıl uç daha aşağıda.'],[.3,.9,.05,'O, ipin metal ucu. Biraz **yukarı ve sağa**.']],'Gömleğin ortasına, taşın altına bak.','İki parça ama aynı aile: **deri ip, doğal malzeme**. Bu yüzden çarpışmıyorlar.'),
  ('incekolye','Çizgili gömleğin içinde neredeyse **görünmeyen** bir kolye ucu var. Bul.',[[.48,.72,.08]],[[.5,.35,.12,'Gözlük değil. Açık **yakanın** içine bak.']],'İki yakanın arasındaki boşlukta.','Desen gömlekte olduğu için uç **küçük** tutulmuş. Desenle takı aynı anda bağırmaz.')),
 bak('Takmadan önce',
  f3('Turistik bir dükkânda gördün, güzel. Ne olduğunu bilmiyorsun.','cekic',['Anlamını öğrenmeden takmam','Takarım, süs sonuçta','Adını sormak ayıp'],'Biri sorduğunda **söyleyecek bir cümlen** olsun. Yoksa parça seni taşır, sen onu değil.',['','Karşındaki için süs olmayabilir.','Satıcı anlatmaya bayılır.']),
  f3('Bu künyeden bir tane yaptıracaksın. Üstüne ne yazılır?','usdog',['Benim için anlamlı bir şey','TC kimlik numaram','Marka adı'],'Bir tarih, bir ad, bir koordinat. **Kimlik numaranı** boynunda gezdirme.',['','Bulan herkes okur.','O zaman reklam olur.'])))

# ───────── boyunluk
boyunluk=D('boyunluk','Bandana, fular, bolo, tork',9,
 A('Zincir değil, kumaş',
  P('Bandana: elli beş santim kadar kare pamuk. Kovboyun toz maskesi, işçinin ter bezi. **En ucuz** ayırt edici parça.','bandana'),
  P('Denizcilerin boynundaki siyah fular da aynı kare kumaş. Katlanıp dolanınca **üniformanın** parçası olmuş.','denizci',m=[[.72,.55,'']]),
  P('Keith Richards onu alnına bağlıyor. Fotoğrafta 78 yaşında. **Yakışıyor**, çünkü yıllardır onun parçası.','richards',m=[[.5,.17,'']]),
  P('Boyunda en kolay hâli: düz ceket, bandananın siyah beyazı. Bu fotoğrafta şapka, gözlük, küpe, kolye de var. **Sen yalnız bandanayı al.**','depp',m=[[.55,.82,'bandana']])),
 B('adim','Bandana bağla',
  T('Bir bandanan ya da kare mendilin varsa **şimdi yap**. Düz ser, bir köşesi yukarı baksın. Boyu 55 santimden küçükse boynunu dönmez.',a=ob('gybandana',240,145,ad=0)),
  ZZ('Üçgen katla','Çaprazlama katla, **üçgen** olsun. Desenli yüzü dışarıda.',a=ob('gybandana',240,145,ad=1)),
  ZZ('Rulo yap','Uzun kenardan değil, **tepeden** başla. Üç parmak eninde yassı bir şerit kalsın.',a=ob('gybandana',240,145,ad=2)),
  ZZ('Boynuna dola','Uçlar önde. Tek, **gevşek** bir düğüm. Boynunla arasına iki parmak girsin.',a=ob('gybandana',240,145,ad=3)),
  ZZ('Yana kaydır','Düğümü tam ortadan **biraz yana** al. Tam ortada izci fuları gibi durur.',a=ob('gybandana',240,145,ad=4)),
  ZZ('Yakanın içine sakla','Gömleğin iki düğmesi açık, bandana **içeride**. Yalnız iki santimi görünsün. En kolay hâli bu.',a=ob('gybandana',240,145,ad=5)),giris=1),
 B('kartlar','İki az bilinen parça',
  P('Örgü deri ip, ortasında kayan taşlı toka. Amerika’nın güneybatısında **kravat yerine** geçer. Düz beyaz ya da kot gömlekle dene.','bolo','Bolo','kravat yerine'),
  P('Yaşlı adam bolosunu gevşek bırakmış, yakası açık. Sıkarsan resmî, **gevşetirsen** rahat olur.','bolocu','Bolo nasıl durur?','gevşek',m=[[.37,.61,'']]),
  P('Tork: sert boyun halkası, ucu açık. Kelt savaşçılarının takısı. Bugün **bilek için** küçüğü bulunur; boyundakini ancak düz siyahın üstünde dene.','tork','Tork','iki bin yıllık'),
  P('Altını da var, kalınlığı bir parmak. Müzede. Bu ağırlıkta bir parça **gün boyu** takılmaz.','altintork','Altın tork','gösteri')),
 bak('Boynuna ne gitsin?',
  f3('Yaz, düz lacivert gömlek, iki düğme açık. Çok ucuz bir parça istiyorsun.','bandana',['Bordo bandana, yakanın içine','Bandanayı alna bağla','Üç bandana üst üste'],'Düz gömlek, iki santim desen. **Az görünen** desen merak uyandırır.',['','Sahnede güzel, bakkalda değil.','Biri yeter.']),
  f3('Kuzeninin düğününe kravat takmak istemiyorsun. Bolo olur mu?','bolo',['Olur, gerisini düz tutarım','Olur, yanına kalın zincir de','Olmaz, yasak'],'Bolo kravatın **yerine** geçer. Yanına başka boyun takısı koyma.',['','İkisi aynı yerde çarpışır.','Kimse yasaklamadı; davetiye “koyu takım” diyorsa kravat tak.'])),tag='Yap')

# ───────── yüzükler
yuzuk=D('yuzuk','Yüzüğün dili',9,
 B('kartlar','Beş erkek yüzüğü',
  P('Üstünde arma kazılı. Mumun üstüne bastırınca **imza** olurdu. İngiliz âdetinde sol serçe parmağa takılır. Kendi harfini kazıtabilirsin.','arma','Mühür','imza'),
  P('Okçunun başparmağını kirişten korurdu. Osmanlı’da **itibar** işareti oldu, padişahlar da taktı. Fotoğraftaki Hindistan’dan, mors dişinden, 17. yüzyıl.','zihgir','Zihgir','okçu'),
  P('Gümüş önce karartılır, sonra üstü silinir; oyuklar **koyu kalır**. Desen ancak böyle okunur. Bu yüzüğü parlatma.','oksit','Karartılmış gümüş','desenli'),
  P('Üst üste kaynatılan metaller bükülüp zımparalanınca ağaç damarı çıkar. Mokume, **Japon kılıç süsü** tekniği. Her biri tek.','mokume','Mokume','tek parça'),
  P('İngiltere’de topraktan çıktı, Orta Çağ’dan: taçlı bir **D** kazılı. Zengin işi değil, bakır alaşımı. Biçimi bugün vitrindekilerle aynı.','eskiyuz','Çok eski mühür','harf')),
 A('Elde nasıl durur?',
  P('Barış Manço gitarının başında. Göz iki yere gidiyor: iri **yüzük** ve siyah kayışlı büyük saat. Gerisi koyu, sade.','manco2',m=[[.47,.73,'yüzük'],[.735,.83,'saat']]),
  P('Yaklaş: yüzük tek parmakta, iri. Öteki parmaklar **boş**. Onu büyük gösteren biraz da bu boşluk.','manco2',z=[.5,.72,2.6]),
  P('Keith Richards 1978’den beri aynı **kurukafa yüzüğünü** takıyor. Anlamını şöyle anlattı: **derinin altında hepimiz aynıyız**. İmza böyle olur: tek parça, bir cümle.','richards'),
  T('İri yüzüğün **ağırlığını** dene. On beş gramdan ağırı ilk hafta elini yorar. Taşı yüksekse cebe ve eldivene takılır: alçak kaşlı olanı seç.',yeni=1,**el(yuzuk='5,muhur,gumus',isaret='57,90,alçak kaş'))),
 bak('Hangi yüzük?',
  f3('Desenli gümüş yüzüğün oyukları simsiyah. Annen “kirlenmiş, parlatayım” diyor.','oksit',['Bırak, desen onunla görünür','Diş macunuyla ovala','Karbonatlı suya at'],'Karartma **bilerek** yapıldı. Yalnız kabartının üstünü bezle sil.',['','Hem çizer hem deseni siler.','Bütün karartmayı söker, yüzük düzleşir.']),
  f3('İlk yüzüğün olacak. Masa başında çalışıyorsun, klavye kullanıyorsun.','arma',['Alçak, düz yüzeyli mühür','Yüksek kaşlı iri taş','Dört parmağa birer halka'],'Alçak yüzey hiçbir yere **takılmaz**. Bir ay sonra parmağında olduğunu unutursun.',['','Her tuşta sana çarpar.','Bir tanesine alış önce.'])))

# ───────── taşlar
tas=D('tas','Taşlar: hangisi dayanır?',8,
 B('kartlar','Beş erkek taşı',
  P('Erzurum’un Oltu ilçesinden. Siyah, hafif, ele **ılık** gelir. Ağaç gibi yumuşaktır, sertliği 3 kadar: çakıyla çizilir. Tespihte harika, yüzükte dikkat.','oltu','Oltu taşı','yumuşak'),
  P('Sertliği 5–6. Gözeneklidir; parfüm, krem, deterjan **rengini bozar**. Ilık sabunlu suyla sil, çözücü değdirme.','turkuaz','Turkuaz','hassas'),
  P('Halkalı kuvars, sertliği 7. Bıçak çizmez. Kahve, kızıl, bal rengi. **Her gün takılacak** taş budur.','akik','Akik','dayanıklı'),
  P('Akiğin siyah beyaz bantlı kardeşi. Vitrindeki düz siyahların çoğu **boyanmış** akiktir; ayıp değil, bil yeter.','oniks','Oniks','dayanıklı'),
  P('İçinde ipek gibi bir ışık çizgisi gezer. Ucuz ve serttir. Kahve deri ve kahve botla **aynı aileden**.','kaplan','Kaplan gözü','dayanıklı')),
 A('Sertlik ne demek?',
  T('Taşlar 1’den 10’a dizilir. Sert olan yumuşağı **çizer**. Çelik bıçak yaklaşık 5,5, kum tanesi 7’dir: tozlu bir masa bile Oltu taşını çizer.',a=cb(80,54,'Oltu','3','#3a3a3a',y=236,w=60),b=cb(180,99,'turkuaz','5–6','#1ba7a4',y=236,w=60),c=cb(280,99,'bıçak','5,5','#8a9aba',y=236,w=60),d=cb(390,126,'akik','7','#a5522d',y=236,w=60)),
  P('Bir yüzük günde yüzlerce kez bir yere değer. O yüzden **yüzüğe sert taş**, kolyeye ya da tespihe yumuşak taş.','akik'),
  T('Sahte mi? Aynı “taştan” üç tanesi **birebir aynı** desendeyse plastik ya da camdır. Gerçek taş dudağına değince serindir; plastik ve Oltu ılıktır.',yeni=1,a=kt(125,145,'gerçek\ndesenler farklı\nserin',205,130,'#dcefdf',z1=18),b=kt(355,145,'kuşkulu\nhepsi aynı\nılık ve hafif',205,130,'#f6d9cf',z1=18))),
 fms('Yüzüğe mi, kolyeye mi?','Ustaya taşı veriyorsun. Nereye taktırırsın?',[('y','Yüzük olur'),('k','Kolye ya da tespih')],
  ('🟤','Akik','y','Sertliği 7. **Günlük** yüzük.','Bıçak çiziyor muydu?'),
  ('⚫','Oltu taşı','k','Sertliği 3; yüzükte bir ayda **matlaşır**.','Çakı onu ne yapıyordu?'),
  ('🟡','Kaplan gözü','y','Sert ve ucuz. Çizilirse de **üzülmezsin**.','Kuvars ailesinden.'),
  ('🔵','Turkuaz, bulaşığı sen yıkıyorsun','k','Deterjan ve su onu **soldurur**. Göğsünde güvende.','Gözenekli taş neyi içer?')))

# ───────── saat
saat=D('saat','Saati okumak',12,
 B('kartlar','Beş saat, beş karakter',
  P('Sade kadran, iri rakam. Asker karanlıkta okusun diye yapıldı. Kot, bot, gömlek: **hepsiyle** gider. İlk saatin bu olabilir.','tarla','Tarla saati','asker'),
  P('Çevresindeki halka döner. Dalmadan önce üçgeni yelkovana getirirsin, geçen süreyi **halkadan** okursun. Makarna için de olur.','dalgic','Dalgıç saati','deniz',m=[[.3,.66,'halka']]),
  P('Kronometreli. Yandaki düğme başlatır, küçük kadranlar biriken dakikayı sayar. Bu model **Ay’a** gitti.','krono','Kronograf','pist, uzay',m=[[.88,.33,'düğme'],[.32,.48,'sayaç']]),
  P('Köşeli, ince, deri kayışlı. Gömlek manşetinin altına **kayar**. Takımla en doğal duran biçim.','tank','Dikdörtgen','şık'),
  P('1989’dan beri neredeyse aynı. Çok ucuz, hafif, pili yıllarca gider. Sade giyinen birinde **bilerek seçilmiş** durur.','casio','Dijital plastik','alaycı')),
 A('Sayıyı değil, kulağı ölç',
  P('Dükkânda çapı söylerler: 38, 42, 45 milim. Bileğe oturmayı ise **kulaklar** belirler: kayışın takıldığı çıkıntılar.','nato',m=[[.2,.14,'kulak'],[.2,.9,'kulak'],[.93,.5,'kurma']]),
  T('Üst kulaktan alt kulağa kadar olan boya **kulaktan kulağa** denir. Bu boy, bileğinin üst yüzünün genişliğini geçmesin.',yeni=1,**el(saat='celik',cap=40,dx=60,isaret='-120,-52,kulaktan kulağa')),
  T('Çap yanıltır: 45 milimlik bir dalgıç saati kulaktan kulağa **47,7** ölçülebilir, 38 milimlik ince bir saat **47**. Biri kâğıtta dev, kolda aynı.',yeni=1,a=cb(120,135,'çap','45','#8a9aba',y=236,w=60),b=cb(190,143,'kulak','47,7','#2f5a8a',y=236,w=60),c=cb(310,114,'çap','38','#8a9aba',y=236,w=60),d=cb(380,141,'kulak','47','#2f5a8a',y=236,w=60)),
  P('Manşetten çıkmış, bileğin ortasında. Kulakların iki yanında **deri görünüyor**: doğru boy bu.','bilekte',z=[.5,.5,1.7])),
 B('kartlar','Kayış, saati değiştirir',
  P('Kumaş kayış kasanın **altından** tek parça geçer. Pimlerden biri kırılsa bile saat düşmez. Ucuzdur, yıkanır, rengi değiştirilir.','natokayis','NATO','rahat'),
  P('Köpekbalığı hasırı: kalın telden örgü. **Terletmez**, tüy çekmesi ince hasırdan azdır.','hasir','Hasır çelik','ağır'),
  P('Takım, beyaz manşet, ince saat. Deri kayış **ayakkabıyla** aynı aileden. Suya sokma.','manset','Deri','şık',m=[[.62,.47,'saat'],[.72,.61,'kol düğmesi']])),
 bak('Bileğine göre',
  q3('Bileğinin üstü düz ölçünce **50 milim**. Hangisi oturur?',dict(a=kt(130,145,'A\nçap 42\nkulak 48',180,140,'#fff',z1=22),b=kt(350,145,'B\nçap 40\nkulak 52',180,140,'#fff',z1=22)),['A','B','İkisi de olmaz'],'48 bileğin içinde kalıyor. B’nin çapı küçük ama kulakları **taşıyor**.',['','Çapına aldandın, kulaklara bak.','A’nın kulakları sığıyor.']),
  f3('Makarna 9 dakika. Dalgıç saatinde ne yaparsın?','dalgic',['Üçgeni yelkovana çeviririm','Yandaki düğmeye basarım','Saati sıfıra kurarım'],'Yelkovan üçgenden uzaklaştıkça **geçen dakika** halkadan okunur.',['','O, kurma kolu; kronograf değil.','Saatin kaç olduğunu kaybedersin.']),
  f3('Takım giydin, bileğinde yalnız bu var. Ne düşünürsün?','casio',['Bilerek seçildiyse güler yüzlü','Her takıma uyar','Hiçbir yere takılmaz'],'Gerisi kusursuzsa **küçük bir şaka** gibi durur. Gerisi özensizse unutulmuş gibi.',['','Cenazede denemezdim.','Kotla, tişörtle tam yerinde.'])))

# ───────── bilek
bilek=D('bilek','Bileklik: az, ince, senin',7,
 B('kartlar','Beş bileklik',
  P('Kaplan gözü boncuklar, sekiz milim. Tek sıra, **kahve kayışlı** saatin öteki bileğine.','boncuk','Taş boncuk','sıcak'),
  P('Çivili geniş deri. Motosiklet ve rock. Bu, bileğin **başrolü**: yanında saat bile fazla.','derib','Geniş deri','sert'),
  P('Kral örgü zincirin bilek boyu. Kolyenle **aynı metal** olsun, aynı model olmasın.','kral','Zincir bileklik','ağır'),
  P('Düz çelik halka. Çok güzel, ama bu Sihlerin **inanç işareti**, adı kara. Yalnız süs diye takma; düz açık uçlu bir bilezik aynı işi görür.','kara','Kara','anlamı var'),
  P('Akik ve mercan; Sultan Reşad’ın hediyesi. Elde gezen tespih bizde **en doğal** erkek parçası. Göstermek için değil, çektiğin için taşı.','tespih','Tespih','bizden')),
 A('Üç kural',
  T('**Ölçü**: bileğinin çevresine 1,5–2 santim ekle. Parmağın altına girsin ama avucuna kaymasın.',**el(bilek='boncuk',dx=20)),
  T('**Taraf**: saat bir bilekte, bileklik ötekinde. Aynı bileğe takacaksan yalnız **deri ya da ip**; metal saatini çizer.',yeni=1,**el(saat='celik',bilek='deri',dx=60)),
  T('**Sayı**: birden üçe kadar. Üç takacaksan üçü de ince ve **farklı dokuda**: ip, deri, boncuk.',yeni=1,**el(bilek='deri|boncuk|zincir',dx=20))),
 sec('Bileğine bak',
  ('Çelik saatin var. Yanına ne takarsın?','İnce deri metalle **çarpışmaz**, saati çizmez.',g('Saat ve ince deri',ak='gyel',saat='celik',bilek='deri',dx=60),g('Saat ve zincir','İki metal gün boyu birbirine sürter; üçüncü haftada kasada **çizik** görürsün.',ak='gyel',saat='celik',bilek='zincir',dx=60)),
  ('Elinde iri bir mühür yüzük var.','Yüzük konuşuyor, bilek **susuyor**.',g('Yalnız yüzük',ak='gyel',yuzuk='5,muhur,gumus',dx=20),g('Yüzük ve üç bileklik','El bir vitrin oldu. Yüzüğe **yer** kalmadı.',ak='gyel',yuzuk='5,muhur,gumus',bilek='deri|boncuk|zincir',dx=20))))
