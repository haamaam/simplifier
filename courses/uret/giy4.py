"""İyi giyinmek, ayırt edici parçalar (2): atkı, şapka ve gözlük, küçük ayrıntılar, giysi kataloğu, arama, fotoğraf çözümlemesi. iyi-giyinmek.py kullanır.
Kaynaklar: işçi ceketi Analog:Shift, asker kökenliler Gentleman's Gazette, çizgili kazak Royal Museums Greenwich, Aran PieceWork; arama kelimeleri Gear Patrol, Heddels; arama işaretleri Google;
Wayfarer ve pilot gözlüğü Wikipedia; tek dokulu ayrıntı Taylor Stitch; tek satıcı ya da marka önerilmez."""
from giy3 import *

# ───────── atkı
atki=D('atki','Atkı: kışın başrolü',8,
 A('Renk nerede dursun?',
  P('Koyu lacivert kazak, dümdüz. Bütün renk **atkıda**: turuncu, krem, kahve çizgiler. Kazak desenli olsaydı bu atkı kaybolurdu.','cizgiatki',m=[[.5,.6,'']]),
  P('Gri kaban, beyaz saç, gri taşlar. Boynundaki **yeşil** onu yirmi metreden seçtiriyor.','yesilatki',m=[[.715,.6,'yeşil atkı']]),
  F('Marlon Brando, 1961. Siyah gömlek, boynunda desenli ince bir atkı. Takım yok, takı yok; **tek kumaş parçası** bütün işi görüyor.','brando'),
  T('Kural: kaban sakinse atkı konuşsun, kaban renkliyse atkı sussun. Atkının renklerinden **biri** kıyafetinde de olsun.',yeni=1,**iki('atkı konuşuyor',dict(ust='balikci',uc=GRI,dis='palto',dc='#2f3138',alt=SYH,ayak=SYH,atki='#7d2f35'),'ikisi birden',dict(ust='balikci',uc=GRI,dis='palto',dc='#c08a2a',alt=SYH,ayak=SYH,atki='#c8372d')))),
 B('adim','İlmekli bağ',
  dict(b='En sıcak ve en toplu bağ. Bir atkı al, aynanın karşısına geç, **benimle yap**. Boyu 170–180 santim olsun, kısası yetmez.',a=dict(a=ob('gyatki',240,145,ad=0))),
  dict(t='İkiye katla, as',b='Atkıyı uzunlamasına **ikiye katla**. Boynuna as: bir yanda ilmek, öbür yanda iki uç.',a=dict(a=ob('gyatki',240,145,ad=1))),
  dict(t='Uçları geçir',b='İki ucu birden tut, **ilmeğin içinden** geçir.',a=dict(a=ob('gyatki',240,145,ad=2))),
  dict(t='Yukarı çek',b='Uçları aşağı çekerken ilmeği çenene doğru it. **İki parmak** girecek kadar boşluk bırak.',a=dict(a=ob('gyatki',240,145,ad=3))),
  dict(t='Acelen varsa',b='Katlamadan as, uzun ucu boynundan **bir tur** dola. Daha dağınık, daha rahat. Deri cekete bu yakışır.',a=dict(a=ob('gyatki',240,145,ad=4))),giris=1),
 B('soru','Atkı alırken',
  ZZ('Ne yazıyor etikette?','Yün, kaşmir ya da ikisinin karışımı ara. Yalnız akrilikse tüylenir ve **elektriklenir**. Bileğinin içine sür: kaşındırıyorsa boynun hiç dayanmaz.',**kum('yun')),
  ZZ('Desen mi, düz mü?','Kabanın düzse desen, balıksırtı ya da ekose ise **düz**. İlk atkın için bordo ya da koyu yeşil düz bir atkı her kabana gider.',**tek('',ust='balikci',uc=GRI,dis='palto',dc='#3a3430',alt=SYH,ayak=SYH,atki='#2f5a3a')),
  ZZ('Yazın olur mu?','Olur: **keten ya da ince pamuk**, bağlamadan bırakılmış. Deri ceketin altında akşam serinliğinde.',**kum('keten'))),
 sec('Kış günü',
  ('Sıfır derece, akşam yemeğine yürüyorsun.','Kaban sakin, atkı tek renk. **Bir** başrol.',g('Koyu kaban, bordo atkı',ust='balikci',uc=GRI,dis='palto',dc='#2f3138',alt=SYH,ayak=SYH,at='bot',atki='#7d2f35'),g('Kaban, kasket, gözlük, atkı','Dördü birden seni **kılık değiştirmiş** gösteriyor.',ust='balikci',uc=GRI,dis='palto',dc='#c08a2a',alt=BEJ,ayak=KHV,atki='#c8372d',sapka='#6b7350',gozluk=1),g('Yalnız ceket','Şık ama üşüyen adam. Omuzlar yarım saat sonra kulakta.',**CKT)),
  ('Kabanın zaten desenli. Atkı?','Desen kabanda, atkı **düz**. Göz tek yere gidiyor.',g('Düz koyu atkı',ust='balikci',uc=GRI,dis='palto',dc='#7a6248',alt=SYH,ayak=KHV,at='bot',atki='#2b2d33'),g('Canlı sarı atkı','Kaban da atkı da konuşuyor. İkisi de **yarım** duyuluyor.',ust='balikci',uc=GRI,dis='palto',dc='#a5522d',alt=SYH,ayak=KHV,at='bot',atki='#f0bd23'))))

# ───────── baş ve göz
bas=D('bas','Şapka ve gözlük',10,
 B('kartlar','Beş şapka',
  P('Kısa siperli, yassı. Balıksırtı yün. Kaban, tüvit, kalın kazakla doğal durur. En **kolay alışılan** erkek şapkası.','kasket','Kasket','kış'),
  P('Kasketin eski hâli iş başında: değirmenci, un, tozlu ceket. Bu şapka **çalışan adamdan** geliyor; o yüzden kasıntı durmaz.','degirmenci','Kökeni','iş',m=[[.468,.27,'']]),
  P('Kalın burgu örgü. Kulağın üstünde ya da **yarısında** bitsin. Tepesinde boş torba kalmasın. Lacivert ya da koyu yeşil.','bere','Örgü bere','her gün'),
  P('Geniş kenar, keçe. Gömlek ve yelek düz; şapka tek başına konuşuyor. Kenarı omuzlarından **dar** olsun.','fotr','Fötr','iddialı'),
  P('Hasır, açık renk, yazlık. Adı Panama, kendi **Ekvador** işidir. Ketenle giy, kot ceketle değil.','panama','Panama','yaz')),
 A('Gözlük yüzün mobilyası',
  P('Pilot gözlüğü: ince metal, geniş cam. Yüzü dar olanda cam yanaklara iner. Yüzünden **geniş olmasın**.','pilotgoz',z=[.4,.38,1.8]),
  P('Üstü kalın, altı ince çerçeve: 1940’ların sonundan. Kaşı güçlendirir, yüze **ciddiyet** verir. Malcolm X’in imzasıydı.','kasgoz',z=[.45,.33,1.9]),
  P('Yuvarlak ince metal. Yumuşak, biraz entelektüel. Saçı ve sakalı **düzgün** olana yakışır.','yuvarlak'),
  P('Kalın siyah çerçeve. Burada gömlek ve ceket koyu olduğu için gözlük **başrol** oldu; altında başka iri parça istemez.','katkat',z=[.5,.3,2.2])),
 B('soru','Denerken',
  ZZ('Bana hangisi yakışır?','Yüz biçimi tabloları kaba bir öneri. Şunu yap: **on çerçeve dene**, önden fotoğraf çek, yarın yeniden bak. Kaşın çerçevenin üstünde görünsün.',**iki('',dict(ust='kazak',uc=LAC,alt=GRI,gozluk=1),'',dict(ust='kazak',uc=LAC,alt=GRI,sapka='#5b6068'))),
  ZZ('Güneş gözlüğünde ne ararım?','**UV400** yazısı. Koyu cam koruma demek değildir: korumasız koyu camın arkasında gözbebeğin açılır, daha çok ışın girer.',**tek('',ust='tisort',uc=BYZ,alt=BEJ,ayak=BYZ,at='spor',gozluk=1)),
  ZZ('Şapkanın bedeni?','Alnının ortasından, kulaklarının üstünden mezurayla ölç. **58 santim** ise 58 beden. Bir parmak girsin; iz bırakıyorsa küçük.',**tek('',ust='balikci',uc=GRI,dis='ceket',dc='#7a6248',alt=KOT,ayak=KHV,at='bot',sapka='#5b6068')),
  ZZ('İçeride çıkarır mıyım?','Fötr ve kasket içeride çıkar, bere de sofrada. Güneş gözlüğü konuşurken **mutlaka**: karşındaki gözünü görmek ister.',**STU,a=yan(240,'dik'))),
 bak('Baştan aşağı',
  f3('Elinde bu şapka var, ilk kez takacaksın. Üstüne ne giyersin?','fotr',['Düz gömlek, düz kot','Desenli gömlek, kolye','Eşofman'],'Şapka tek başına yeter. **Gerisi sessiz** kalınca kostüm gibi durmaz.',['','Üç başrol birden.','Şapkayla kıyafet ayrı günden.']),
  f3('Kışın her gün takacağın tek bir şey seç. Hangisi?','bere',['Lacivert örgü bere','Fötr','Hasır'],'Isıtır, cebe girer, **kimse garipsemez**. Alışkanlık böyle başlar.',['','Rüzgârda peşinden koşarsın.','O, temmuz şapkası.'])))

# ───────── ayrıntılar
ayrinti=D('ayrinti','Bir santimlik farklar',8,
 B('kartlar','Beş küçük parça',
  P('Cebinde kabaran mavi. Kravatla **aynı renk ailesinden** ama aynı kumaş değil. Takım hâlinde satılan kravat ve mendili birlikte takma.','mavimendil','Cep mendili','ceket',m=[[.81,.86,'']]),
  P('Yakada küçük yuvarlak bir iğne, cepte beyaz mendil. İkisi de küçük, **ikisi de sakin**.','igne','Yaka iğnesi','ceket',m=[[.66,.59,'iğne'],[.63,.75,'mendil']]),
  P('Kolun ucunda iki santimlik metal. Bunun için gömleğin manşeti **çift delikli** olmalı; düğmeli manşete takılmaz.','dugme','Kol düğmesi','gömlek'),
  P('Düz deri, düz toka, logo yok. Kemer ne kadar **sıradansa** o kadar iyi. Tokayı büyütmek istiyorsan başka başrol takma.','toka','Kemer','her gün'),
  P('Cep saatinin zinciri. Yelek düğmesinden cebe iner. Dede saati varsa **en havalı** kullanım yeri burası.','mcqueen','Köstek','yelek',z=[.5,.58,2.1],m=[[.46,.6,'']])),
 B('adim','Mendili cebe koy',
  T('Beyaz pamuk ya da keten bir mendil al, bir ceketin cebine **şimdi dene**. İki dakika.',a=ob('gymendil',240,145,ad=0)),
  ZZ('Ortasından tut','Mendili düz ser, **tam ortasından** iki parmakla kaldır. Uçlar aşağı sarksın.',a=ob('gymendil',240,145,ad=1)),
  ZZ('Alttan katla','Sarkan uçları geriye, **yarısına kadar** katla. Boyu cebin derinliği kadar olsun.',a=ob('gymendil',240,145,ad=2)),
  ZZ('Yerleştir','Katlı yer dipte, kabarık yer **iki santim** dışarıda. Parmağınla biraz boz: ütülü üçgen gibi durmasın.',a=ob('gymendil',240,145,ad=3)),giris=1),
 bul('Ayrıntı avı',
  ('igne','Ceketli genç. Cep mendiline **dokun**.',[[.63,.75,.07]],[[.66,.59,.06,'O, yaka iğnesi. Mendil **cebin** içinde.']],'Ceketin göğüs cebine bak.','Beyaz, küçük, sakin. Kareli lacivertte **tek açık nokta**.'),
  ('manset','Kolda üç ayrı metal var. **Kol düğmesini** bul.',[[.72,.61,.06]],[[.62,.45,.09,'O, saat. Düğme beyaz manşetin **ucunda**.'],[.34,.5,.07,'O, yüzük. Düğme **kumaşın** üstünde.']],'Beyaz manşete bak.','Üçü de elde, üçü de küçük. Saat ve yüzük **sarı metal**; düğme koyu, araya girmiyor.'),
  ('katkat','Bu fotoğrafta **yaka iğnesini** bul.',[[.34,.76,.07]],[[.54,.87,.09,'O, kolyenin ucu.'],[.77,.89,.1,'O, cep mendili. İğne **öteki** yakada.'],[.52,.61,.08,'O, papyon.']],'Ceketin yakasında, mendilin karşı tarafında.','Gözlük, papyon, kolye, iğne, mendil: **beş** ayrıntı. Tören gecesi için tamam, iş günü için üç fazla.')))

# ───────── katalog
def u_(t,g_,z,b,tr,en,k,yok=()):
  r=dict(t=t,g='gy-'+g_,z=z,b=b,tr=list(tr),en=list(en),k=k)
  if yok:r['yok']=[list(q) for q in yok]
  return r
UST=[
 u_('Hakim yaka','hakim',0,'Yakası katlanmaz, boynun çevresinde **dik durur**. Kravatı da kolyeyi de istemez. Gömlekte de olur, burada daha kalın bir üstte.',['hakim yaka gömlek erkek','hakim yaka keten gömlek erkek'],['band collar shirt men','grandad collar shirt'],'Yaka boynuna değsin ama **sıkmasın**. Üst düğmeyi açınca iki yana düşmemeli.',[('klasik yaka','katlanan yaka gelir')]),
 u_('Yarım balıkçı','jobs',0,'Boynun yarısına kadar çıkar, **kıvrılmaz**. Ceketin altında gömleğin yerini alır. Kalın kazak kadar terletmez.',['yarım balıkçı yaka kazak erkek','yarım balıkçı sweatshirt erkek siyah'],['mock neck sweater men'],'Yakanın kenarı **sıkı örülmüş** olsun, yoksa üç yıkamada dalgalanır.'),
 u_('Balıkçı yaka','kazayagi',0,'Krem balıkçı yaka, üstünde desenli ceket. Boynu tamamen kaplar, yüzü **çerçeveler**. Kolye takacaksan kumaşın üstüne.',['balıkçı yaka kazak erkek yün','ince merinos balıkçı yaka erkek'],['roll neck sweater men','merino turtleneck men'],'İncesi ceket altına, kalını tek başına. **Merinos** yazıyorsa kaşındırmaz.'),
 u_('Denizci çizgili','breton',0,'1858’de Fransız donanmasının kıyafeti oldu: lacivert beyaz, **eşit aralıklı** çizgi. Yakası düz ve geniş.',['denizci çizgili tişört erkek','lacivert beyaz çizgili uzun kollu erkek'],['breton stripe shirt men'],'Çizgiler yan dikişte **buluşsun**. Kaymışsa ucuz dikilmiştir.',[('çizgili tişört','ince iş çizgilileri gelir')]),
 u_('Burgulu kalın örgü','aran',0,'İrlanda’nın Aran adalarından. Kabartma desen, krem renk. “Her ailenin deseni ayrıydı” hikâyesi **uydurma**, kazak gerçek.',['saç örgülü kazak erkek','aran kazak erkek yün','burgulu kalın örgü hırka erkek'],['cable knit sweater men','aran sweater men'],'Elinde tart: iyi yün **ağırdır**. Asma, katla.'),
 u_('Şal yaka hırka','hirka',0,'Yakası boyundan göğse tek parça döner. Fotoğraf 1947’den; aynı hırka bugün de satılıyor. **Ceket yerine** geçer.',['şal yaka hırka erkek','kalın örgü hırka erkek düğmeli'],['shawl collar cardigan men'],'Düğmeler ağır ve **sıkı dikili** olsun. Cepleri torbalanmış ikinci eli alma.'),
 u_('Apaş yaka gömlek','hawaii',0,'Yakası **yassı ve açık** durur, kravat düğmesi yoktur. Yazın kısa kollu. Desenlisi tatil, düz renklisi şehir.',['apaş yaka gömlek erkek','apaş yaka keten gömlek erkek düz'],['camp collar shirt men','cuban collar shirt'],'Bol kesimdir, bir beden küçültme. İlk alacağın **düz renk** olsun.',[('hawaii gömlek','kostüm gibi parlak kumaşlar gelir')]),
 u_('Yün yelek','yelek',0,'Tek başına gömleğin üstüne, kollar sıvalı. Bordo ya da gri. Takımdan kopmuş gibi durmaması için pantolonun **başka kumaştan** olsun.',['yün yelek erkek düğmeli','tüvit yelek erkek'],['wool waistcoat men','tweed vest men'],'Boyu kemeri **örtsün**. Arkasındaki kemerle belini topla.'),
 u_('Beyaz kenarlı kot','kenar',2,'Paçayı kıvırınca içeride temiz, renkli dikişli bir kenar görünür: kumaş dar ve **eski tezgâhta** dokunmuş. Bilen bilir.',['selvedge kot erkek','japon selvedge jean','ham denim erkek düz kesim'],['selvedge denim men','raw selvedge jeans'],'Serttir, giydikçe sana göre solar. Kumaşın ağırlığı **13–14 oz** civarı ilk kot için rahat.',[('slim yırtık kot','tam tersini getirir')]),
 u_('Süet çöl botu','cukka',2,'Bilekte biter, iki üç delikli, taban ince. Kotla da kumaş pantolonla da gider. Taba rengi en **çok yönlüsü**.',['süet çöl botu erkek','süet chukka bot erkek taba'],['suede desert boots men','chukka boots suede'],'Gerçek süetin yüzeyi elinle **renk değiştirir**, geri sıvazlayınca döner. Yağmurdan önce sprey.'),
 u_('Lastikli bot','chelsea',2,'Bağcık yok, yanında lastik. Düz ve ince. Siyahı akşam, kahvesi gündüz. Pantolonu **uzun ve temiz** gösterir.',['chelsea bot erkek deri'],['chelsea boots men leather'],'Lastiği çek bırak: **hemen toplanmalı**. Burnu ne sivri ne küt.'),
 u_('Tüvit','tuvit',2,'Bir giysi değil, kumaş: kalın, tüylü, yakından bakınca içinde **beş altı renk** var. Ceket, yelek, kasket olarak ara.',['tüvit ceket erkek','balıksırtı yün ceket erkek'],['tweed jacket men','harris tweed'],'Harris Tweed yazıyorsa içinde numaralı **küre etiketi** arar bulursun.')]
CEK=[
 u_('İşçi ceketi','isci',0,'Mavi, düz, astarsız. Fransa’da atölyelerde giyilirdi. Gömleğin üstüne **ceket yerine**; ikinci elde ucuz ve soluğu güzel.',['işçi ceketi erkek','fransız işçi ceketi','iş ceketi erkek pamuk lacivert'],['chore coat men','french work jacket','bleu de travail'],'Pamuk ve **kalın** olsun. Cebi dikişten sökülmemişse yıllar gider.',[('iş elbisesi','fosforlu yelek ve tulum gelir')]),
 u_('Harrington','harrington',0,'Bele kadar, fermuarlı, dik küçük yaka, ekose astar. 1930’larda **golf** için yapıldı. İlkbaharın en kolay ceketi.',['harrington ceket erkek','ekose astarlı kısa mont erkek'],['harrington jacket men'],'Belindeki lastik kalçana değil **beline** otursun.'),
 u_('Bomber','bomber',1,'Uçuş ceketi. Parlak naylon, lastikli yaka, kol cebi. Turuncu astar kurtarma için: ters giyip **görünmek**.',['ma-1 bomber ceket erkek','pilot ceket erkek haki'],['ma-1 bomber jacket men'],'Omuz dikişi hafif düşük olur, normal. Logosuz ve **haki ya da siyah**.',[('bomber mont','her kısa montu getirir')]),
 u_('Saha ceketi','m65',1,'1965 model Amerikan asker ceketi. Dört cep, dik yaka, belde ip. Kazağın **üstüne**, kışa kadar.',['m65 ceket erkek','m-65 saha ceketi haki','asker ceketi erkek dört cepli'],['m-65 field jacket men'],'İkinci elde üstündeki isim ve armaları **sök** ya da sökülmüşünü ara.'),
 u_('Safari ceketi','safari',1,'Dört cep, kemer, ince pamuk. Yazın **ceket yerine**. Keteni de olur.',['safari ceket erkek','keten safari ceket erkek'],['safari jacket men'],'Kemeri tokadan geçirme, **düğümle** ya da çıkar.'),
 u_('Denizci kabanı','kaban2',1,'Kısa, kruvaze, geniş yakalı, kalın yün. Kotla da kumaş pantolonla da gider. **Bir kere** alınır.',['denizci kaban erkek','kruvaze kaşe kaban erkek lacivert','peacoat erkek'],['pea coat men wool'],'Etikette yün **yüzde 70’in üstü**. Kalçanın ortasında bitsin.',[('kaşe mont','tek sıra düğmeliler gelir')]),
 u_('Çubuk düğmeli kaban','sekstant',1,'Kapüşonlu, tahta ya da boynuz çubuk düğmeli. İngiliz donanmasından. **Bol durması** doğaldır.',['duffle coat erkek','çoban düğmeli kaban erkek','kapüşonlu kaşe kaban erkek'],['duffle coat men toggle'],'Çubuklar gerçek tahta, ilmekler **ip ya da deri** olsun.'),
 u_('Çapraz fermuarlı deri','joel',1,'Billy Joel, 1978. Siyah, kısa, geniş yakalı. Zaten **başrol**: altına düz tişört.',['deri biker ceket erkek','çapraz fermuarlı deri ceket erkek'],['perfecto leather jacket men','biker jacket men'],'Kolunu öne uzat: sırtı **çekmiyorsa** olmuş. Etikette “hakiki deri” yazsın.',[('suni deri','birkaç yılda pul pul dökülür')]),
 u_('Fitilli kadife ceket','fitilceket',0,'Boydan boya yollu pamuk. Kahve, haki, koyu yeşil. Ceket gibi görünür, **hırka gibi** rahat.',['fitilli kadife ceket erkek','kadife blazer erkek kahverengi'],['corduroy blazer men','corduroy jacket men'],'Dirsekte ve oturulan yerde fitil **ezilmişse** geri gelmez.',[('kadife ceket','parlak, düz sahne kadifesi gelir')]),
 u_('Kazayağı ceket','kazayagi',0,'Siyah beyaz küçük dişli desen. Altı düz ve tek renk olunca **şık**, desenli olunca kalabalık.',['kazayağı ceket erkek','kazayağı blazer erkek yün'],['houndstooth blazer men'],'Desen ceplerde ve yakada **kesilmeden** devam etsin.'),
 u_('Kot ceket','kotkot',0,'Kota kot giyilir mi? Fotoğraftaki genç giymiş. İki ton **farklı** olursa olur: açık ceket, koyu kot.',['kot ceket erkek düz mavi','vintage kot ceket erkek'],['denim trucker jacket men'],'Belde bitsin, uzunu alma. Yırtıksız ve **yazısız**.')]

katalog=D('katalog','Katalog: gömlek, kazak, ayak',12,
 A('Sade ama aynı değil',
  P('Koyu kadife, krem kazak, yuvarlağa yakın gözlük. Logo yok, canlı renk yok. Yine de gözün üstünde kalıyor. Neden? **Kumaş**. Fitilli, örgülü, mat.','fitil'),
  T('Sade ama farklı giysi, renkle değil **üç şeyle** ayrılır: dokusu, yakası, kökeni. Düz tişörtün bunlardan hiçbiri yok, o yüzden yok gibi.',yeni=1,a=kt(90,145,'doku\nfitil, örgü',138,90,'#dfe6f2',z1=18),b=kt(240,145,'yaka\nhakim, şal',138,90,'#fff1cc',z1=18),c=kt(390,145,'köken\ndeniz, atölye',138,90,'#dcefdf',z1=18)),
  T('Kıyafette bunlardan **bir tane** olsun, gerisi düz. Hakim yaka gömlek varsa ceket düz; burgulu kazak varsa pantolon düz.',yeni=1,**iki('bir doku',dict(ust='balikci',uc=BYZ,alt=KOT,ayak=KHV,at='bot'),'düz',dict(ust='tisort',uc='#8b9097',alt=GRI,ayak='#8b9097',at='spor')))),
 dict(t='gykat',h='Üst, kot ve ayak',b='Her parçanın yanında **arama kelimeleri** var. Dokun, kopyala, dükkânın arama kutusuna yapıştır. Beğendiğini listene ekle.',gr=['Gömlek','Kazak','Kot ve ayak'],en=4,u=[dict(u,z=2 if u['z']==2 else 0 if u['t'] in('Hakim yaka','Apaş yaka gömlek','Denizci çizgili','Yün yelek') else 1) for u in UST]),
 bak('Adını bildin mi?',
  f3('Bu yakanın adı ne?','hakim',['Hakim yaka','Apaş yaka','Balıkçı yaka'],'Dik duran, **katlanmayan** yaka. İngilizcesi band collar.',['','Apaş yassı ve açık durur.','Balıkçı örgüdür, boynu kaplar.']),
  f3('Yaka boyundan göğse kadar tek parça dönüyor. Ne ararsın?','hirka',['Şal yaka hırka erkek','Retro kazak','Kalın giysi erkek'],'Yakanın adı **şal**. “Retro” dersen her şey gelir.',['','Zevk belirtir, parçayı değil.','İçinde yorgan bile çıkar.']),
  f3('Kotun paçasındaki temiz kenar. Bu kota ne denir?','kenar',['Selvedge','Slim','Taşlanmış'],'Kenarı **kendi kendine biten** kumaş: selvedge. Kalıbı değil kumaşı anlatır.',['','Slim dar kesim demek.','Taşlanmış, yıkamanın adı.'])))

katalog2=D('katalog2','Katalog: ceket ve kaban',11,
 A('Tek parçada en büyük fark',
  P('Beyaz tişört, kot, kısa bir ceket. James Dean’in 1955’te giydiği bu üçlü hâlâ çalışıyor, çünkü **ceketin biçimi** gerisini taşıyor.','dean'),
  P('Ceketi ayıran şey dört yerde: **yaka, cep, düğme, boy**. Bir ceketi tarif ederken bu dördünü söyle, adını bilmesen de bulursun.','m65',m=[[.5,.17,'yaka'],[.3,.42,'cep']])),
 dict(t='gykat',h='Ceket ve kaban',b='Beğendiğine dokun. Altında neyi **yazman**, neyi yazmaman ve alırken neye bakman gerektiği var.',gr=['Gündelik','Dayanıklı'],en=4,u=CEK),
 fms('Hangi mevsimin ceketi?','Dolabında üçü de olabilir. Ne zaman giyersin?',[('b','Bahar'),('k','Kış')],
  ('🟦','İşçi ceketi','b','Astarsız pamuk. Kışın altına kazak girer ama **rüzgârı** kesmez.','Astarı var mıydı?'),
  ('⚓','Denizci kabanı','k','Kalın yün, **çift** düğme sırası göğsü iki kat örter.','Güverte sıcak mıdır?'),
  ('⛳','Harrington','b','İnce ve fermuarlı. **Nisan ve ekim**.','Golf ne zaman oynanır?'),
  ('🪵','Çubuk düğmeli kaban','k','Kapüşonlu kalın yün. **Kar** için.','Kapüşon neden var?')))

# ───────── arama
arama=D('arama','Nasıl arar, nasıl bulursun?',12,
 A('Arama kutusu göz değildir',
  T('“Havalı erkek ceket” yazdın. Binlerce sonuç, hepsi aynı mont. Dükkânın arama kutusu **zevkten anlamaz**; yalnız satıcının başlığa yazdığı kelimeyi bilir.',a=kt(240,90,'havalı erkek ceket',330,56,'#fff',z1=22),b=yazi(240,175,'binlerce sonuç',28),c=yazi(240,220,'hepsi aynı mont',20)),
  T('Satıcı başlığa ne yazar? Parçanın adını, yakasını, kumaşını, rengini. Sen de **onun dilinde** yaz: retro, cool, tarz, farklı kelimelerini bırak.',yeni=1,a=kt(125,145,'işe yaramaz\nhavalı\nretro\nfarklı',205,150,'#f6d9cf',z1=19),b=kt(355,145,'işe yarar\nfitilli\nhakim yaka\nyün',205,150,'#dcefdf',z1=19)),
  T('Tarif: **parça + ayrıntı + kumaş + renk + erkek**. Hepsini birden yazma; önce ikisi, sonuç çoksa birini ekle.',yeni=1,a=kt(66,120,'ceket',100,60,'#dfe6f2',z1=17),b=kt(175,120,'dört cepli',104,60,'#fff1cc',z1=17),c=kt(284,120,'pamuk',100,60,'#dcefdf',z1=17),d=kt(393,120,'haki',100,60,'#eee6f6',z1=17),e=kt(240,200,'erkek',120,56,'#f6d9cf',z1=18))),
 dict(t='gyara',h='Fotoğraftan aramaya',b='Ara',tur=[
  dict(g='gy-kaban2',b='Sokakta gördün, çok beğendin. Adını bilmiyorsun. Bu kabanı bulduracak kelimeleri seç.',ip='Kabanı ötekilerden ayıran iki şey: **düğmelerin dizilişi** ve kumaşı.',ex='“Kruvaze yün kaban erkek”. **Kruvaze**, iki sıra düğme demek. Adı da denizci kabanı.',k=[['kruvaze','e'],['yün','e'],['kaban','e'],['erkek','e'],['havalı','y','Satıcı başlığa **havalı** yazmaz. Yazdıysa da her şeye yazmıştır.'],['kapüşonlu','y','Fotoğrafta kapüşon **yok**. Bambaşka kabanlar gelir.'],['deri','y','Kumaş **yün**. Deri yazarsan motor montları dolar.']]),
  dict(g='gy-fitilceket',b='İkinci el uygulamasında bunun benzerini arıyorsun.',ip='Kumaşın yüzündeki **çizgilere** bak. Onun bir adı var.',ex='“Fitilli kadife ceket erkek”. **Fitilli** kelimesi bütün işi yaptı; o olmazsa parlak sahne kadifesi gelir.',k=[['fitilli','e'],['kadife','e'],['ceket','e'],['erkek','e'],['retro','y','Herkes eski şeyine **retro** yazar: radyo da çıkar, elbise de.'],['fermuarlı','y','Önü **düğmeli**. Fermuarlı dersen mont gelir.'],['parlak','y','Bu kumaş **mat**. Parlak dersen sahne ceketi gelir.']]),
  dict(g='gy-isci',b='Düz, mavi, astarsız. Yurt dışı sitelerinde arayacaksın.',ip='Fransa’da **ne için** giyilirdi? İngilizcesini kataloktan hatırla.',ex='“French chore coat men” ya da “work jacket”. Yabancı sitede **men** yazmazsan yarısı kadın bedeni çıkar.',k=[['french','e'],['chore coat','e'],['men','e'],['vintage look','y','“Eski görünümlü” yenileri getirir. Sen **gerçek** olanı arıyorsun.'],['oversize','y','Beden tarifi değil, **moda** kelimesi. Bugünün bol montları gelir.'],['blazer','y','Blazer **takım ceketi** kesimidir. Bunun klapası yok.']]),
  dict(g='gy-siyahzincir',b='Bu kolyenin benzerini arıyorsun. Kazağın üstüne, uçsuz takacaksın.',ip='**Metali** ve **kalınlığı** da yaz.',ex='“Gümüş zincir kolye erkek 5 mm”. Milim yazmak sonuçları çok **azaltır**.',k=[['gümüş','e'],['zincir kolye','e'],['5 mm','e'],['erkek','e'],['bileklik','y','Boyuna takacaksın; bileklik **yirmi santim** gelir.'],['kaplama','y','Kaplama **soyulur**. Bunu yazarsan en ucuz pirinçler gelir.'],['ünlü modeli','y','Reklam cümlesi. Aynı kolye, daha **pahalı** etiket.']])]),
 B('kartlar','Beş arama hilesi',
  ZZ('Tırnak','Tırnak içindeki kelimeler **yan yana** aranır. Google’da "hakim yaka" yazınca hakim ile ilgili haberler gider.',i='Google',a=kt(240,145,'"hakim yaka" gömlek erkek',380,70,'#fff',z1=20)),
  ZZ('Eksi','İstemediğin kelimenin başına **eksi** koy, araya boşluk bırakma. Kadın bedenlerini böyle ele.',i='Google',a=kt(240,145,'denizci kaban -kadın -çocuk',400,70,'#fff',z1=20)),
  ZZ('Tek sitede ara','**site:** yazıp dükkânın adresini ekle. Sitenin kendi araması kötüyse Google onun yerine arar.',i='Google',a=kt(240,145,'şal yaka hırka site:ornek.com',400,70,'#fff',z1=20)),
  ZZ('Fotoğrafla ara','Google uygulamasında kamera simgesi, yani **Lens**. Yalnız ceketi çerçeve içine al, altına “erkek” ya da “yün” ekle. Sana parçanın **adını** da söyler.',i='adını bilmiyorsan',**STU,a=ob('kutu',240,140,w=120,h=170,t='',c='#2b2d33'),b=ob('gyadam',240,214,boy=140,sakal=1,ust='tisort',uc=BYZ,dis='ceket',dc=LAC,alt=KOT,ayak=KHV)),
  ZZ('İngilizcesini de dene','Türkçede satıcılar aynı şeye **üç ayrı ad** verir. “Çoban düğmeli”, “çubuk düğmeli”, “duffle”. Üçünü de dene, sonra kaydet.',i='yurt dışı',a=kt(240,90,'çoban düğmeli kaban',320,50,'#fff1cc',z1=19),b=kt(240,150,'çubuk düğmeli kaban',320,50,'#fff1cc',z1=19),c=kt(240,210,'duffle coat erkek',320,50,'#dfe6f2',z1=19))),
 B('adim','Beden tutar mı? Kendi giysinle ölç',
  T('Ekranda M yazar, eline çuval gelir. Çaresi: üstüne **en iyi oturan** ceketini yatağa ser, mezurayı al.',**STU,a=ad(240,**CKT)),
  ZZ('Koltuk altından koltuk altına','Düğmeleri kapat, düz ser. İki koltuk altı arasını ölç. Diyelim **54 santim**. Bu sayı bedenden önemli.',**STU,a=ad(240,**CKT),b=ob('ok',204,112,x2=277,y2=112,iki=1,c=K,z=5)),
  ZZ('Satıcının tablosuna bak','“Göğüs 54” yarım ölçüdür, 108 yazıyorsa **tam tur**. İkiye böl, karşılaştır. Bir iki santim fark olur.',a=ob('belge',240,145,w=230,h=220,t='M  göğüs 52\nL  göğüs 55\nXL göğüs 58',z1=22)),
  ZZ('Tablo yoksa sor','İkinci elde satıcıya yaz: “Koltuk altı kaç santim, düz sererek ölçer misiniz?” **Cevap vermeyenden** alma.',a=ob('balon',240,130,t='Koltuk altı kaç santim?',z1=19)),giris=1),
 B('soru','Nerede ararım?',
  ZZ('Yeni mi, ikinci el mi?','Doku ve köken isteyen parçalar **ikinci elde** daha iyi: yün kaban, deri, kadife, işçi ceketi. Dolap ve Gardrops gibi uygulamalarda yukarıdaki kelimeleri yaz, aramayı kaydet.',**tek('',**JEAN)),
  ZZ('Dükkân gezmek istersem?','İstanbul’da Kadıköy, Beyoğlu pasajları ve Galata’da ikinci el giyim dükkânları var. Gitmeden önce haritada **açık mı** diye bak; sık yer değiştirirler.',**iki('denedi',JEAN,'buldu',dict(ust='balikci',uc=BYZ,dis='palto',dc='#25334f',alt=KOT,ayak=KHV,at='bot'))),
  ZZ('Beğendiğim adamın giydiğini nasıl bulurum?','Fotoğrafı büyüt, ceketin **dört yerini** adlandır: yaka, cep, düğme, boy. Sonra tarife göre yaz. Marka aramak yerine parçayı ararsan çoğu zaman çok daha **ucuza** bulursun.',**tek('',ust='tisort',uc=BYZ,alt=KOT,dis='ceket',dc='#6b7350',ayak=KHV,at='bot'))),
 dict(t='gyliste',h='Senin listen',b='Katalogda işaretlediklerin, arama kelimeleriyle. **Kopyala** ve bugün birini ara. Bir parça yeter.',bos='Henüz bir şey işaretlemedin. Katalogda beğendiğinin altındaki **kalbe** dokunursan burada toplanır. Şimdilik üç örnek:',u=UST+CEK),tag='Yap')

# ───────── çözümleme
analiz=D('analiz','Fotoğrafı çöz',11,
 A('Bir kıyafeti nasıl okursun?',
  T('Beğendiğin bir fotoğrafta üç şey sor: **zemin** ne, **başrol** ne, başrolü destekleyen **ikinci ses** ne? Üçünü bulursan aynısını kendi dolabından kurarsın.',a=kt(90,145,'zemin\nsessiz parçalar',138,90,'#dfe6f2',z1=17),b=kt(240,145,'başrol\ntek parça',138,90,'#fff1cc',z1=17),c=kt(390,145,'ikinci ses\nküçük, uyumlu',138,90,'#dcefdf',z1=17)),
  P('Dene. **Zemin**: açık gri kareli takım, beyaz gömlek. Hepsi aynı kumaştan, tek ses.','mcqueen'),
  P('**Başrol**: köstek zinciri. Takımın tam ortasında, tek metal parça.','mcqueen',z=[.5,.6,2],m=[[.47,.6,'köstek']]),
  P('**İkinci ses**: göğüs cebindeki mendil. Küçük, takımın renginde. Zinciri bastırmıyor.','mcqueen',z=[.6,.44,2],m=[[.61,.44,'mendil']])),
 B('kartlar','Dört adam, dört çözüm',
  P('**Zemin** siyah yelek, düz ve sessiz. **Başrol** geniş kenarlı şapka. **İkinci ses** kot gömleğin mavisi. Senin için: düz kot gömlek, bir şapka.','fotr','Şapka'),
  P('**Zemin** mor-gri bol gömlek, desensiz. **Başrol** turkuaz uçlu kolye. **İkinci ses** aynı dizideki koyu boncuklar. Senin için: düz V yaka, tek taş uç.','momoa','Taş',m=[[.45,.86,'']]),
  P('**Zemin** krem balıkçı yaka. **Başrol** kazayağı ceket. **İkinci ses** yok, gerek de yok: desen yetiyor. Senin için: tek desenli ceket, altı düz.','kazayagi','Desen'),
  P('**Zemin** beyaz atlet, kot. **Başrol** şapka, **ikinci ses** toka ve zincir. Sahne kıyafeti. Senin için: şapkayı bırak, tokayla zincirden **birini** al.','zincirli','Batı',m=[[.47,.79,'toka'],[.35,.88,'zincir']])),
 bak('Sen çöz',
  f3('Başrol hangisi?','cizgiatki',['Çizgili atkı','Lacivert kazak','Gömlek yakası'],'Bütün renk orada. Kazak onu **taşıyan** zemin.',['','O, zemin.','Neredeyse görünmüyor.']),
  f3('Bunu günlük hayata uyarlayacaksın. Şapka, gözlük, bandana, küpe, kolye. Ne yaparsın?','depp',['Bandana ve ceket kalır','Hepsini aynen takarım','Bir de yüzük eklerim'],'Birini seç, gerisini fotoğrafta bırak. **Ünlünün işi** görünmek; seninki yaşamak.',['','Pazarda film seti gibi olursun.','Eksiltmek gerekiyordu.']),
  f3('Bu adamı “özenli” gösteren ama bağırmayan üçlü hangisi?','fitil',['Kadife, balıkçı yaka, iğne','Boyun askısı, bayraklar, saç','Logo, renk, marka'],'Doku, yaka, tek parlak nokta. **Hiçbiri** pahalı olmak zorunda değil.',['','Bayraklar arkadaki salonun.','Fotoğrafta logo yok.']),
  f3('Aynısını kurmak için hangi üç kelimeyi ararsın?','fitil',['fitilli kadife ceket','entelektüel erkek stili','kışlık şık kombin'],'Parçanın **adı**. Gerisini sen tamamlarsın.',['','Zevk kelimesi, parça değil.','Kombin yazınca reklam gelir.'])),tag='Yap')
