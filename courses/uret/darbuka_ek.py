"""Darbuka: derinleştirme dersleri (darbuka-ritim.py kullanır)."""
from ortak import *
F=FF('drb-')
def Z(d,bpm=90,sub=2,n=2,ad=None,**k):
  q=dict(d=d,bpm=bpm,sub=sub,n=n,**k)
  if ad:q['ad']=ad
  return q
def V(bpm,sub,n,ad=None,**v):
  q=dict(v=v,bpm=bpm,sub=sub,n=n)
  if ad:q['ad']=ad
  return q
def KU(d,sub=2,x=240,y=130,**k): return ob('kutular',x,y,d=d,sub=sub,**k)
def DR(x=240,y=130,**k): return ob('darbuka',x,y,**k)
def cal(h,b,d,bpm,**k): return dict(t='mzvur',h=h,b=b,d=d,bpm=bpm,**k)
def diz(h,b,p,bpm=84,**k): return dict(t='darb',mode='build',q=h,b=b,p=p,bpm=bpm,**k)
def sec(h,*t): return dict(t='mzsec',h=h,tur=list(t))
def dn(q,ses,o,ex): return dict(q=q,ses=ses,o=o,ex=ex)
MAK='DT.TD.T.';BAL='DD.TD.T.';SAI='DT.DD.T.';MAL='D..T..T.';ROM='D.T.D.TTT'
HIC='A4:1 A#4:1 C#5:1 D5:1 E5:1 D5:0.5 C#5:0.5 A#4:1 A4:1 A4:1 C#5:1 D5:1 C#5:1 A#4:1 C#5:0.5 A#4:0.5 A4:2'
YEDI='D.T.T..';BES='D.T.T';SAMAI='D..T.DDT..'
SARI=dict(zf=ob('fon',240,145,z=-9,c='#efe2c8'),zz=ob('zemin',240,240,z=-8,c='#b48a5a'))

# ───────── gövde ve akort
govde=D('govde','Kadeh, deri, vida',9,
 A('Neden bu biçim?',
  F('Kadeh biçimli davul binlerce yıllık: Mezopotamya’da ve Mısır’da **topraktan** yapıldı. Geniş ağız derinin sesini toplar, dar bel sıkıştırır, açık dip dışarı yollar. Düm’ün derinliği o **borudan** gelir.','darbuka'),
  T('Kanıtı kolay: çalarken avucunla **alt deliği** kapat. Düm bir anda boğulur, tek hiç değişmez. Tek deriden, düm gövdeden konuşur.',yeni=1,**SARI,a=ob('darbuka',150,130,yan=1),b=ob('darbuka',340,130,yan=1),c=ob('kutu',340,212,w=90,h=18,t='',c='#dba47c'),d=yazi(150,240,'düm uzun',18,Yy),e=yazi(340,240,'düm boğuk',18,K))),
 B('kartlar','Üç darbuka, üç ses',
  ZZ('Döküm','Alüminyum döküm gövde, plastik deri. Parlak, yüksek, her havada akortlu. Bugün düğünlerde duyduğun ses çoğu kez bu. **İlk çalgı** için de en rahatı.',i='metal',a=ob('darbuka',240,130,yan=1,s=1.1)),
  ZZ('Toprak','Pişmiş kil gövde, balık ya da keçi derisi. Yumuşak, yuvarlak, sıcak düm. Akordu vidayla değil **ısıyla** yapılır: güneşe ya da ampule tut, deri gerilir. Nemli havada sesi düşer.',i='kil ve deri',**SARI,a=ob('darbuka',200,130,yan=1),b=ob('daire',360,80,w=26,c='#ffd257')),
  ZZ('Bakır','Dövme bakır gövde: Güneydoğu’nun sesi. Hafif, çınlayan. Çekiç izleri süs değil; sacı **sertleştirir**, sesi parlatır.',i='çekiç',a=ob('darbuka',240,130,yan=1,s=1.1))),
 A('Akort: altı vida, tek ses',
  T('Deriyi bir kasnak ve **altı vida** gerer. Kenarda dolaşarak vur: her vidanın yanı **aynı** sesi vermeli. Bir yer pes, bir yer tizse tek’lerin dalgalanır, düm’ün titrer.',k=DR(el='T')),
  T('Vidayı saat yönünde çevir: gerilir, ses **tizleşir**. Hep azar azar, hep **karşılıklı** vidaları sırayla. Bir vidayı sonuna kadar sıkarsan deri yırtılır.',yeni=1,a=kt(130,130,'sık\ntiz',150,90,'#fff1cc',z1=26),b=kt(350,130,'gevşet\npes',150,90,'#dfe6f2',z1=26))),
 dict(t='dbakort',h='Altı yer, tek ses',b='Vidanın yanına dokun, **dinle**; gevşet ya da sık. Altısı da aynı sesi verince akort tamam.',bas=[0,3,0,-2,0,1],ex='Az önce kulağının en değerli işini yaptın: iki sesi **karşılaştırmak**. Hangi nota olduğunu bilmen gerekmedi.'),
 tani('Atölyede',
  q3('Yağmurlu gün, açık hava düğünü. Toprak darbukan **boğuk** çalıyor. En uygun hareket?',dict(**SARI,a=ob('darbuka',240,130,yan=1)),['Derisini ılık ışığa tutmak','Daha sert vurmak','Vidalarını sıkmak'],'Doğal deri nemi içer, **gevşer**. Ustalar kucaklarında ısı pediyle ya da içinde küçük ampulle gezer. Ateşe tutmak deriyi çatlatır.',['','Elin acır, ses açılmaz.','Toprak darbukada vida yoktur.']),
  q3('Yeni darbukada düm vurunca ses **iki tonda** dalgalanıyor. İlk nereye bakarsın?',dict(k=DR(el='D')),['Vidaların eşitliğine','Gövdenin rengine','Elinin büyüklüğüne'],'Deri bir yanda gergin, bir yanda gevşekse **iki ayrı davul** gibi titrer. Kenarda dolaş, farklı yeri kulağınla bul.',['','Boya sesi az değiştirir.','Çocuk eli de düzgün düm çıkarır.'])),tag='Yap')

# ───────── tutuş
tutus=D('tutus','Oturuş ve sekme',8,
 B('adim','Yerleş',
  T('Kötü tutuş bir saat sonra bileğinde, bir yıl sonra **sesinde** çıkar. Üç adımda yerleş.',**SARI,a=dict(k='kisi',x=240,y=244,s=1.3,c='#7a5a3a')),
  ZZ('Kucak','Sandalyenin ucuna otur, sırtın dik. Darbuka sol bacağının üstünde **yatay**, ağzı sağ dizinin önünde. (Solaksan tersi.) Boynu kolunla sıkma; rahat dursun.',**SARI,a=ob('darbuka',240,150,yan=1,r=90)),
  ZZ('Sağ el','Bilek düz, dirsek gövdeden biraz uzak. El deriye **önkolun ağırlığıyla** düşer, kasla itilmez. Parmaklar bitişik, başparmak dışarıda.',k=DR(el='D')),
  ZZ('Sol el','Bilek kasnağın üstünde **dinlenir**, parmaklar derinin üstünden sarkar. İşi hafif: ka’lar, süsler. Yorulunca ilk kasılan odur; ara ara salla.',k=DR(el='k')),giris=1),
 A('Sekme',
  T('Kızgın tavaya değer gibi: el deriye değdiği an **kalkar**. Deri elini zaten geri iter; sen yalnız engel olmayacaksın. Yapışan el sesi yer.',k=DR(el='D'),ses=[Z('D...D...',80,n=1,ad='seken düm')]),
  T('Güç, hızdan gelir: elini yukarı kaldır, **bırak**. Omuzdan bastırırsan ses büyümez, kırılır. Aynı hareketin küçüğü hafif, büyüğü kuvvetli vuruştur.',yeni=1,a=ob('cubuk',130,200,h=40,w=60,t='hafif'),b=ob('cubuk',240,200,h=90,w=60,t='orta'),c=ob('cubuk',350,200,h=150,w=60,t='kuvvetli',c='#b85a00'))),
 cal('Yalnız düm','Dört ölçü, yalnız düm. Elin her seferinde deriden **sekerek** kalksın; aradaki boşluğu da say.','D...D...',84,n=4,guide=1),
 cal('Düm ve tek, ağır','Aynı el iki yer arasında gidip geliyor. Acele yok: **yolun ortasında** durma.','D.T.D.T.',76,n=4,guide=1),
 B('kartlar','Elini koru',
  ZZ('Isın','Beş dakika: parmakları aç kapa, bileği iki yana çevir, masaya hafif hafif **ka ka ka**. Soğuk elle hızlı çalmak tendonu zorlar.',i='5 dakika',k=DR(el='k')),
  ZZ('Ağrı','Kızarma ve hafif sızı normal; **keskin** ağrı, uyuşma, karıncalanma değil. Dur, dinlen. Geçmiyorsa hekime sor; “alışırım” deme.',i='dur işareti',a=ob('srlevha',240,120,tip='dur',bo=60)),
  ZZ('Kulak','Metal darbuka yakından yüksek sestir. Uzun provalarda **kulak tıpası** tak; komşu için derinin üstüne ince bir bez ört.',i='tıpa',a=kt(240,130,'prova = tıpa',260,80,'#dcefdf',z1=28))),
 tani('Kendine bak',
  q3('Kendini telefonla çektin: düm’den sonra elin derinin üstünde **bekliyor**. Ses nasıl çıkar?',dict(k=DR(el='D')),['Kısa ve boğuk','Uzun ve dolgun','Tiz ve kuru'],'Duran el **susturucudur**. Ustalar bunu bilerek de yapar: kapalı düm. Ama bilerek.',['','O, seken elin sesi.','O, kenarın sesi.']),
  q3('Hızlanınca omzun kalkıyor, ön kolun taş gibi. Ne yaparsın?',dict(**SARI,a=dict(k='kisi',x=240,y=244,s=1.3,c='#7a5a3a',yuz='uzgun')),['Hızı düşürür, gevşek başlarım','Dişimi sıkıp sürdürürüm','Daha hafif darbuka alırım'],'Kasılan kas **yavaştır**. Rahat çalabildiğin en yüksek hızı bul; yarın iki BPM artır.',['','Kas yorgunluğu alışkanlık olur.','Dert çalgıda değil.'])),tag='Yap')

# ───────── şak
sak=D('sak','Şak ve kapalı vuruş',8,
 A('Üçüncü renk',
  T('Avucunu hafifçe **çukurlaştır**, parmaklarını birleştir, derinin ortasıyla kenarı arasına çarp ve bir an **bırakma**. Tokat gibi patlar: **şak**.',k=DR(el='D'),ses=Z('S...S...',76,n=1,ad='şak')),
  T('Düm derin, tek tiz, şak **patlak**. Aynı kalıpta tek bir tek’i şak yap: cümlenin ortasına ünlem koymuş olursun.',yeni=1,k=KU('DT.TD.S.'),ses=[Z(MAK,96,n=3,ad='düz'),Z('DT.TD.S.',96,n=3,ad='şaklı')]),
  T('Şak **tuzdur**: her ölçüye koyarsan kimse duymaz. Dört ölçüde bir, cümlenin sonunda.',yeni=1,a=KU(MAK,y=80,w=48,t='üç ölçü böyle'),b=KU('DT.TD.S.',y=200,w=48,t='dördüncüsü'),ses=Z('DT.TD.T.DT.TD.T.DT.TD.T.DT.TD.S.',100,n=1,ad='dördüncü ölçüde'))),
 sec('Kaç renk duydun?',
  dn('Bu kalıpta şak **var mı**?',Z('DT.TD.S.',92,n=3),['Var, sonda','Yok','Var, başta'],'Son vuruş kuru değil, **patlaktı**.'),
  dn('Ya burada?',Z('DT.TD.T.',92,n=3),['Yok','Var, sonda','Var, ortada'],'Hepsi düm ve tek. Şak beklerken kulağın uydurmuş olabilir.'),
  dn('Hızlandı. Şak kaçıncı **ölçüde**?',Z('DT.TD.T.DT.TD.S.',112,n=2),['İkinci ölçünün sonunda','Her ölçünün sonunda','Birinci ölçünün başında'],'İki ölçülük cümle: soru, sonra **ünlem**.')),
 cal('Ünlem ritimden','Şak’ı ritim vuracak, düm ve tek **senin**. Şak’ın geldiği kutuda elin havada beklesin.','DT.TD.S.',88,n=6),
 A('Susturmak da vuruştur',
  T('Bir eli derinin üstüne koy, ötekiyle vur: ses anında **kesilir**. Dansçı durduğunda, şarkıcı nefes aldığında, son vuruşta işe yarar.',k=DR(el='D')),
  T('Son vuruş çoğu kez **boşluktur**: düm tek · tek **düm** · · ·  Sonra sessizlik. Seyirci o boşlukta alkışlar.',yeni=1,k=KU('DT.TD...'),ses=Z('DT.TD.T.DT.TD.T.DT.TD.T.DT.TD...',100,n=1,ad='bitiriş'))),
 diz('Ünlemi kaldır, boşluk koy','Dinle: ölçünün sonundaki iki kutu **boş** kalıyor. Kulağından diz.','DT.TD...',84,ex='Bitirişte çalmadığın vuruş, çaldığından daha **yüksek** duyulur.'),tag='Yap')

# ───────── yuvarlama
yuvar=D('yuvar','Parmak yağmuru',8,
 A('Hız nereden gelir?',
  T('Solo başında duyduğun **kesintisiz** tek sesi iki elin sırayla vuruşudur: sağ, sol, sağ, sol. Saniyede on, on iki vuruş. Tek elle kimse o hıza çıkamaz.',k=KU('TkTkTkTk',sub=4),ses=[Z('TkTkTkTk',60,sub=4,n=2,ad='ağır'),Z('TkTkTkTk',130,sub=4,n=4,ad='yuvarlama')]),
  F('Bazı ustalar elini böler, her **parmağa** ayrı vuruş verir: iki elden on vuruş yeri. **Mısırlı Ahmet** bu tekniği dünyaya duyurdu; kucağındaki darbukanın içinde yanan ampul deriyi ısıtıyor.','misirli'),
  T('Sır hız değil **eşitlik**. Zayıf elin geç kalırsa “ta-tam ta-tam” diye topallar. Yavaşta düzgün çalamadığın şey, hızlıda da topal kalır; yalnız daha gürültülü olur.',yeni=1,ses=[Z('T.kT.kT.k',150,sub=3,n=3,ad='topal'),Z('TkTkTkTk',100,sub=4,n=3,ad='eşit')],a=kt(130,130,'topal\n‖  | ‖  | ‖',180,90,'#f2ddd8',z1=24),b=kt(350,130,'eşit\n| | | | | |',180,90,'#dcefdf',z1=24))),
 dict(t='dbyuvar',h='İki el, tek yağmur',tur=[
  dict(b='**Yavaş ve düz.** Üç saniye boyunca sol–sağ sırayla vur. Hedef saniyede **4** vuruş, araları eşit. (İki başparmağınla.)',hiz=4,ex='Şeridin düzenli bir çit gibi görünüyorsa oldu. Gözün, kulağının **öğretmeni**.'),
  dict(b='Biraz daha: saniyede **6**. Bileğin gevşek; kasıldığını duyarsan yavaşla.',hiz=6,ex='Darbukada bu, orta hızda **on altılık** demek: 90 BPM’de dört vuruş. Artık boşluk doldurabilirsin.'),
  dict(b='Yağmur: saniyede **7,5**.',hiz=7.5,ex='Telefonda sınır parmaklar; gerçek deride el seker, **daha kolaydır**. Her gün iki dakika, iki ay sonra on ikiye varır.')]),
 cal('Yağmurlu Maksum','Ölçünün sonunda dört hızlı vuruş: tek ka tek ka. Kalıp başa **tam vaktinde** dönsün.','D.T...T.D.T.TkTk',66,sub=4,ben=['D','T','k'],n=4,need=0.62),
 sec('Topal mı, eşit mi?',
  dn('Yalnız **aralıkları** dinle.',Z('TkTkTkTk',84,sub=4,n=4),['Eşit','Topal'],'Tespih gibi: tane tane, **aynı** boşluk.'),
  dn('Bu?',Z('T.kT.kT.k',160,sub=3,n=4),['Topal','Eşit'],'Uzun kısa, uzun kısa. Buna caz müziği **swing** der ve sever; yuvarlamada istemeyiz.'),
  dn('Hızlı. Karar ver.',Z('TkTkTkTk',124,sub=4,n=6),['Eşit','Topal'],'Hız kulağı kandırır; **iki eli** ayrı ayrı duyamıyorsan eşittir.')),
 tani('Çalışma masası',
  q3('Sağ elin saniyede altı, sol elin dört vuruş çıkarıyor. Yuvarlaman kaça **oturur**?',dict(a=cb(150,140,'sağ','6'),b=cb(330,94,'sol','4',c='#c8553d')),['Zayıf elin hızına','Güçlü elin hızına','Ortalamasına'],'İki el sırayla vurduğu için hızlı olan **bekler**. Günde iki dakika yalnız sol elle çal.',['','O zaman sıra bozulur.','Sırayla vurunca ortalama olmaz.']),
  q3('Yarın sahne var, yuvarlaman bir gecede hızlanmaz. Ne yaparsın?',dict(k=KU('TkTkTkTk',sub=4)),['Daha yavaş ama düzgün çalarım','Gece boyunca çalışırım','Yuvarlamayı hızlandırılmış kayıttan veririm'],'Dinleyen hızı değil **pürüzsüzlüğü** hatırlar. Gece boyu çalışmak yarına yorgun el bırakır.',['','Elin yarın tutmaz.','Seyirci elini görüyor.'])),tag='Yap')

# ───────── kudüm ve usul
usul=D('usul','Osmanlı’da ritmin adı: usul',10,
 A('Ezber dizde başlar',
  F('Klasik müzikte ritmin adı **usul**. Öğrenci çalgıya dokunmadan önce ezgiyi iki eliyle **dizine vura vura** öğrenirdi: sağ el sağ dize düm, sol el sol dize tek. Buna **meşk** denir; nota yoktu.','kudum'),
  F('**Sema**: dönenlerin ayağını kudüm tutar. Selamlar arasında usul değişir; dönüşün hızı da onunla değişir. Ezgi neyden, **zaman** kudümden gelir.','sema'),
  T('Kudüm: iki küçük bakır davul, biri **pes**, biri **tiz**. Mevlevî ayinini o yürütür; çalanın adı kudümzen, topluluğun başı kudümzenbaşı.',yeni=1,a=ob('daire',170,150,w=56,c='#b87642',t='düm',z1=26),b=ob('daire',310,150,w=46,c='#c98a4a',t='tek',z1=24),ses=V(84,2,4,'kudümle Sofyan',k1='x...',k2='..xx'))),
 B('kartlar','Dört küçük usul',
  ZZ('Semai','Üç vuruş: **düm tek tek**. Vals gibi döner ama daha ağırbaşlı. En küçük usullerden.',i='3',k=KU('DTT',sub=1,grp='3',w=70),ses=Z('DTT',120,sub=1,n=6,grp='3')),
  ZZ('Sofyan','Dört: **düm · te ke**. İlahilerin, pek çok türkünün usulü. “Te-ke” iki hafif, çabuk tek demektir.',i='4',k=KU('D.Tk',sub=2,w=60),ses=Z('D.Tk',84,n=6)),
  ZZ('Türk aksağı','Beş: iki + üç. **düm · tek · tek**. Bir adım kısa, bir adım uzun; yürürken dizin hafifçe kırılır.',i='5 = 2 + 3',k=KU(BES,sub=1,grp='23',w=60),ses=Z(BES,190,sub=1,n=6,grp='23')),
  ZZ('Yürük semai','Altı, ama hızlı: **düm tek tek düm · tek**. “Yürük” yürüyen demek. Faslın sonunda herkesi ayağa kaldırır.',i='6',k=KU('DTTD.T',sub=1,grp='33',w=56),ses=Z('DTTD.T',260,sub=1,n=6,grp='33')),b='Sayıyı ezberleme, **ağzınla söyle**: düm, tek, te-ke. Kulağın gerisini tutar.'),
 sec('Usulü tanı',
  dn('Say: düm’den düm’e kaç vuruş?',Z('DTT',126,sub=1,n=6,grp='3'),['Üç: Semai','Dört: Sofyan','Beş: Türk aksağı'],'Düm **tek tek**.'),
  dn('Bu bir yerde tökezliyor.',Z(BES,200,sub=1,n=6,grp='23'),['Beş: Türk aksağı','Dört: Sofyan','Üç: Semai'],'Kısa adım, **uzun** adım.'),
  dn('Bu?',Z('D.Tk',92,n=6),['Dört: Sofyan','Beş: Türk aksağı','Altı: Yürük semai'],'Düm, sonra çabuk **te-ke**.'),
  dn('Hızlı ve ikiye bölünüyor: üç, üç.',Z('DTTD.T',270,sub=1,n=6,grp='33'),['Altı: Yürük semai','Üç: Semai','Beş: Türk aksağı'],'Her turda **iki** düm var: 3 + 3.')),
 diz('Türk aksağını diz','Beş kutu. Gruplar 2 ve 3. Kulağından yerleştir.',BES,170,sub=1,grp='23',ex='**Düm · tek · tek**: üçüncü sesten sonra hemen yeni düm gelir.'),
 cal('Beşle yürü','“**Kı-sa u-zu-n**” de ve çal.',BES,150,sub=1,grp='23',n=6,guide=1,need=0.7),
 A('Yüz yirmi vuruş',
  T('Büyük usuller vardır: **Zencir** yüz yirmi vuruşta bir döner. Besteci ezgiyi o uzun nefese göre kurar; usul bittiğinde şarkı da bir cümle söylemiş olur.',a=yazi(240,140,'120 vuruş',52,K)),
  T('Aradaki boşlukları doldurarak süslemeye **velvele** denir: iskelet aynı, içi kalabalık. Dolu Maksum’da yaptığın da buydu; saraydaki adı başka.',yeni=1,a=KU('D.T.',y=80,w=60),b=KU('DkTk',y=190,w=60),ses=[Z('D.T.',76,n=4,ad='yalın'),Z('DkTk',76,n=4,ad='velveleli')])),tag='Yap')

# ───────── yedi, on
yedi=D('yedi','Yedi, on ve horon',9,
 A('Dizde kırılan adım',
  F('Karadeniz **horonu**: omuzlar titrer, ayaklar yere yapışır. Kemençe öyle hızlıdır ki yediyi sayamazsın: **iki + iki + üç**, saniyede bir tur. Beden sayıyı ayakta tutar.','horon'),
  T('Yedi de dokuz gibi bir uzun adım taşır, ama yalnız **iki** kısa adımdan sonra: kısa, kısa, uuuzun. Daha aceleci, daha tetikte.',yeni=1,k=KU(YEDI,sub=1,grp='223',w=56),ses=[Z(YEDI,170,sub=1,n=4,grp='223',ad='ağır'),Z(YEDI,330,sub=1,n=8,grp='223',ad='horon hızı')]),
  T('Uzun adımın yeri değişebilir: **üç** başta olursa 3 + 2 + 2. Klasik müzikteki adı **Devr-i hindî**. Aynı yedi, başka bir yürüyüş.',yeni=1,k=KU('DTTD.T.',sub=1,grp='322',w=56),ses=[Z(YEDI,200,sub=1,n=4,grp='223',ad='2+2+3'),Z('DTTD.T.',200,sub=1,n=4,grp='322',ad='3+2+2')])),
 sec('Uzun adım nerede?',
  dn('Yedi sayılıyor. Uzun adım…',Z(YEDI,210,sub=1,n=5,grp='223'),['Sonda: 2 + 2 + 3','Başta: 3 + 2 + 2'],'Kısa, kısa, **uzun**.'),
  dn('Bu?',Z('DTTD.T.',210,sub=1,n=5,grp='322'),['Başta: 3 + 2 + 2','Sonda: 2 + 2 + 3'],'Başta sıkışık üç vuruş, sonra iki **rahat** adım.'),
  dn('Hızlı. Yedi mi, sekiz mi?',Z(YEDI,320,sub=1,n=8,grp='223'),['Yedi','Sekiz'],'Ayağınla vur: her turda bir **eksik** kalıyor.'),
  dn('Ya bu?',Z(MAL,110,sub=4,n=8),['Sekiz: Malfuf','Yedi: 2 + 2 + 3'],'3 + 3 + 2 de aksar ama toplamı **sekizdir**; ayağın şaşmaz.')),
 cal('Yediyi yürüt','Kısa, kısa, **uzun**. Uzun adımda bekle, düm’e koşma.',YEDI,160,sub=1,grp='223',n=6,guide=1,need=0.7),
 cal('Horona yaklaş','Hızlandı. Saymayı bırak, salın.',YEDI,220,sub=1,grp='223',n=8,need=0.65,ex='Gerçek horon bunun bir buçuk katı hızda. Önce **omuzların** öğrenir, sonra ellerin.'),
 A('On: iki yarım',
  T('Arap ve Türk klasik müziğinde ağır bir on: **düm · · tek · düm düm tek · ·** Adı Samai. Saz semaileri bununla yürür; ortadaki çift düm’de dinleyici başını sallar.',k=KU(SAMAI,sub=1,grp='3223',w=42),ses=Z(SAMAI,176,sub=1,n=3,grp='3223')),
  T('Hızlı on ise **Curcuna**: Diyarbakır’ın, Urfa’nın türkülerinde. Üç, iki, iki, üç: uzun, kısa, kısa, uzun. İki ucu ağır bir tahterevalli.',yeni=1,k=KU('D..T.D.T..',sub=1,grp='3223',w=42),ses=Z('D..T.D.T..',320,sub=1,n=6,grp='3223',ad='iskelet'))),
 diz('Samai’yi diz','On kutu, gruplar 3 + 2 + 2 + 3. Önce **düm’leri** bul: üç tane.',SAMAI,176,sub=1,grp='3223',ex='**Düm · · tek · düm düm tek · ·** Boşluklar da kalıbın parçası.'),tag='Yap')

# ───────── vurmalı ailesi
aile=D('aile','Ritmin akrabaları',9,
 B('kartlar','Beş çalgı, beş iş',
  F('**Davul**: kalın tokmak bir yanda, ince çubuk öbür yanda. Tokmak yolu gösterir, çubuk **dans ettirir**. Zurnayla birlikte bir köyü uyandırır; açık havanın çalgısıdır.','davul','Davul','açık hava'),
  F('**Bendir**: geniş bir kasnak, içine gerili bir ip. Vurunca deri uğuldar, ip **cızırdar**. Tekkede, zikirde; nefesle birlikte ağır ağır.','bendir','Bendir','nefes gibi'),
  F('**Def** ve **erbane**: kasnakta küçük ziller ya da resimdeki gibi içeride **halkalar**. Hem ritim hem parıltı. Fasılda def çalan çoğu kez aynı zamanda söyler, zamanı o tutardı.','erbane','Def','zilli, halkalı'),
  F('**Kaşık**: iki tahta kaşık, sırt sırta. Konya’dan Silifke’ye oynayan **kendisi çalar**. Fikir her yerde var: resimdeki, Amerikalı bir rock grubunun kaşıkçısı.','kasik','Kaşık','oynayan çalar'),
  F('**Parmak zili**: başparmak ve orta parmağa takılı iki küçük tunç. Dansçının kendi vurmalısı: darbukayla **konuşur**.','zil','Zil','dansçının eli')),
 sec('Kim çalıyor?',
  dn('Dinle: derin bir **güm** ve arada çıtlayan ince bir ses.',V(96,2,3,None,da='x...x...',cu='.x.x.xxx'),['Davul: tokmak ve çubuk','Bendir','Kaşık'],'İki el iki **ayrı** çalgı gibi. Davulcunun sol eli dinlenmez.'),
  dn('Uğultulu, cızırtılı, ağır.',V(66,2,3,None,be='x..xx...'),['Bendir','Darbuka','Parmak zili'],'O cızırtı derinin altındaki **ipten** gelir.'),
  dn('Kuru, tahta gibi, hızlı.',V(112,2,4,None,sp='x.xxx.x.'),['Kaşık','Def','Davul'],'Tahta tahtaya: hiç **uzamaz**.'),
  dn('Çınlıyor, uzuyor.',V(100,2,4,None,zi='x.xxx.x.'),['Parmak zili','Kaşık','Bendir'],'Tunç, tahtanın tersine **uzun** çınlar.')),
 A('Birlikte çalmak',
  T('İki vurmalı aynı şeyi çalarsa **kalabalık** olur. Biri iskeleti tutar, öteki boşlukta konuşur. Darbuka Maksum’da kalsın, def yalnız aralara girsin: birden **orkestra**.',ses=[V(100,2,4,'yalnız darbuka',D='x...x...',T='.x.x..x.'),V(100,2,4,'def ile',D='x...x...',T='.x.x..x.',zl='..x..x.x')],a=KU(MAK,y=90,w=48),b=KU('..T..T.T',y=190,w=48,t='defin yeri')),
  T('Bas davul varsa düm’leri **ona bırak**; ikiniz de vurursanız çamur olur. Sen tek’lerle, ka’larla üst katta dolaş.',yeni=1,ses=[V(100,2,4,'çamur',D='xx..x.x.',da='x...x...',T='.x.x..x.'),V(100,2,4,'paylaşılmış',da='x...x...',T='.x.x..x.',k='..x..x.x')],a=kt(130,140,'davul:\ndüm',170,90,'#f2d9a8',z1=24),b=kt(350,140,'darbuka:\ntek, ka',170,90,'#dcefdf',z1=24))),
 cal('Zillerle birlikte','Zili ritim çalıyor; sen Maksum’u tut. Boşluğa **girme**, orada zil var.','DT.TD.T.',96,n=8,sus=[5,6],need=0.7),
 tani('Kim nereye?',
  q3('Üç kişi çalacaksınız: davul, darbuka, def. Herkes aynı anda **her şeyi** çalıyor. İlk düzenleme?',dict(a=kt(80,140,'davul',120,70,'#f2ddd8'),b=kt(240,140,'darbuka',130,70,'#f2ddd8'),c=kt(400,140,'def',120,70,'#f2ddd8')),['Her birine ayrı bir kutu ver','Hepsi daha hafif çalsın','En iyisi çalsın, ötekiler dursun'],'Ses kısmak yetmez; **zaman** paylaşılır. Birinin sustuğu yerde öteki duyulur.',['','Kalabalık aynı kalır, yalnız kısık olur.','Üç kişisiniz; üçüncü renk gider.'])  ,
  q3('Dansçı parmak ziliyle sana bir soru sordu: “**çın çın çın-çın**”. En güzel cevap?',dict(k=DR(el='T')),['Aynısını deride tekrarlamak','Daha hızlı bir solo atmak','Duymazdan gelip kalıbı sürdürmek'],'Önce tekrarla: “seni **duydum**.” Sonra ufak bir şey ekle. Sıradaki ders tam bunun üstüne.',['','Onun sırasıydı.','Soru havada kalır.'])),tag='Yap')
aile['steps'][3]['v']=dict(D='x...x...',T='.x.x..x.',zi='..x....x');aile['steps'][3].pop('d');aile['steps'][3]['ben']=['D','T']

# ───────── soru cevap
cevap=D('cevap','Soru ve cevap',10,
 A('Usta söyler, çırak tekrar eder',
  T('Ritim kâğıttan değil **ağızdan** öğrenilir. Usta bir ölçü çalar, çırak aynısını çalar. Batı Afrika’da, Hindistan’da, Tophane’de: aynı ders.',**SARI,a=dict(k='kisi',x=150,y=244,s=1.3,c='#7a5a3a',sac='#c9c9c9',t='usta'),b=dict(k='kisi',x=330,y=244,s=1.1,c='#4a7a8a',t='sen')),
  T('Sır şu: **önce ağzınla** söyle. “Düm tek tek düm tek.” Ağzının söyleyemediğini elin çalamaz. Usta çalarken içinden değil, **fısıltıyla** söyle.',yeni=1,a=ob('balon',240,110,t='düm tek · tek düm',z1=22),ses=Z('DT.TD...',84,n=1))),
 dict(t='dbcevap',h='Dinle, sen çal',tur=[
  dict(b='Kısa bir cümle. Önce iki kez dinle, sonra **ara vermeden** iki kez sen çal.',d='D.T.D...',bpm=84,ex='Bir ölçüyü bir duyuşta aldın. Sohbet böyle başlar.'),
  dict(b='Çift tek geliyor.',d='D.TTD.T.',bpm=84,ex='“Düm · tek-tek düm · tek”: bunu söyleyince elin **kendi** buldu.'),
  dict(b='Bu tanıdık gelecek.',d='DD.TD.T.',bpm=88,ex='**Baladi** idi. Adını bildiğin kalıbı tekrarlamak, tek tek vuruş saymaktan kolay.'),
  dict(b='Boşlukla başlıyor: ilk düm’den sonra **bekle**.',d='D..TT.T.',bpm=84,ex='Boşluğu da duydun. Acemi sesleri, usta **aralarını** dinler.'),
  dict(b='Son: dokuz sekizlik bir cümle.',d='D.T.D.TTT',sub=1,grp='2223',bpm=170,ex='Aksak bir soruyu aksak cevapladın. Saymadın, **söyledin**.')]),
 B('kartlar','Cevap vermenin üç yolu',
  ZZ('Tekrar','Aynısını çal. “Seni duydum.” En güvenli ve çoğu zaman en **güzel** cevap.',i='ayna',a=KU('D.TTD.T.',y=80,w=48),b=KU('D.TTD.T.',y=190,w=48),ses=Z('D.TTD.T.D.TTD.T.',88,n=2)),
  ZZ('Kuyruğunu değiştir','Başı aynı, **sonu** başka. Dinleyen önce tanır, sonra şaşırır. Müziğin yarısı bu numaradır.',i='başı aynı',a=KU('D.TTD.T.',y=80,w=48),b=KU('D.TTDDT.',y=190,w=48,hl='5'),ses=Z('D.TTD.T.D.TTDDT.',88,n=2)),
  ZZ('Karşıtını söyle','Soru kalabalıksa cevap **seyrek**; soru sertse cevap yumuşak. İki kişi aynı anda bağırırsa konuşma biter.',i='zıt',a=KU('DTkTDTkT',y=80,w=48),b=KU('D...T...',y=190,w=48),ses=Z('DTkTDTkTD...T...',88,n=2))),
 sec('Cevap ne yaptı?',
  dn('İki ölçü: soru, cevap. İkincisi…',Z('D.TTD.T.D.TTD.T.',90,n=2),['Tekrar etti','Sonunu değiştirdi','Seyreltti'],'Aynası.'),
  dn('Bu?',Z('D.TTD.T.D.TTDTTT',90,n=2),['Sonunu değiştirdi','Tekrar etti','Seyreltti'],'Başı tanıdık, **kuyruğu** yeni.'),
  dn('Son.',Z('DTTTDTTTD.....T.',90,n=2),['Seyreltti','Tekrar etti','Sonunu değiştirdi'],'Kalabalığa karşı **iki** vuruş. Oda birden genişledi.')),
 A('Evde tek başına',
  T('Telefonla bir ölçü kaydet, bir ölçü **boşluk** bırak, döngüye al. O sorar, sen cevap verirsin. Yarın soruyu değiştir. On dakika, bir ders demek.',a=kt(130,140,'kayıt\nsoru',160,90,'#fff1cc',z1=26),b=ok(222,140,258,140,iki=1),c=kt(350,140,'boşluk\nsen',160,90,'#dcefdf',z1=26))),tag='Yap')

# ───────── geçiş ve bitiş
gecis=D('gecis','Geçişler ve bitiriş',9,
 A('Noktalama işaretleri',
  T('Aynı kalıbı üç dakika çalarsan dinleyen uyur. Dört ölçü bir **cümledir**; sonuna bir virgül koy: kısa bir dolgu. “Dikkat, yeni cümle geliyor.”',a=KU(MAK,y=80,w=48,t='üç ölçü'),c=KU('DTkTTkTk',y=200,w=48,t='virgül'),ses=[Z(MAK*4,100,n=1,ad='virgülsüz'),Z(MAK*3+'DTkTTkTk',100,n=1,ad='virgüllü')]),
  T('Dolgu başa **tam vaktinde** dönmeli. Güzel bir dolgu geç kalırsa bütün oyun sendeler. Emin değilsen boşluk bırak: o da bir virgüldür.',yeni=1,ses=[Z(MAK*3+'DT.TT...',100,n=1,ad='boşluklu virgül')],k=KU('DT.TT...',t='son ölçü')),
  T('Hiç düşünmeden işleyen üç kuyruk: **tek tek tek**, **düm düm tek**, **boşluk**. Üçünü öğren, sırayla kullan.',yeni=1,a=KU('DT.TDTTT',y=58,w=44,hl='5 6 7'),b=KU('DT.TDDT.',y=148,w=44,hl='4 5 6'),c=KU('DT.TD...',y=238,w=44,hl='5 6 7'))),
 sec('Virgül nerede?',
  dn('Dört ölçü. Dolgu **kaçıncı** ölçüde?',Z(MAK*3+'DTTTDTTT',104,n=1),['Dördüncü','İkinci','Hiç yok'],'Üç düz, bir dolgulu: **3 + 1**. Popun, halayın, her şeyin cümlesi.'),
  dn('Ya burada?',Z(MAK+'DT.TDTTT'+MAK+'DT.TDTTT',104,n=1),['Her iki ölçüde bir','Dördüncüde','Hiç yok'],'Çok sık: her cümlede ünlem. Bir süre sonra **duyulmaz** olur.'),
  dn('Son ölçüyü dinle.',Z(MAK*3+'DT.TD...',104,n=1),['Boşlukla bitti','Yuvarlamayla bitti','Dolgusuz sürdü'],'Üç kutuluk **sessizlik**: en ucuz ve en güçlü virgül.')),
 cal('Üç düz, bir virgül','Dört ölçülük cümle, kutular kapalı. Son ölçünün kuyruğu: **düm tek tek tek**.',MAK*3+'DT.TDTTT',92,n=2,gizli=1,need=0.65,ex='Artık yalnız ritim tutmuyorsun, **cümle kuruyorsun**.'),
 A('Ritim değiştirmek',
  T('Şarkı Maksum’dan Said’e geçecek. Haberi **bir ölçü önce** ver: dolgu, sonra yeni kalıbın ilk düm’ü **sağlam**. İlk vuruş doğruysa gerisi toparlanır.',ses=Z(MAK*2+'DT.TDTTT'+SAI,100,n=1,ad='Maksum → Said'),a=kt(110,140,'Maksum',150,70,'#f2d9a8',z1=22),b=kt(240,140,'dolgu',90,70,'#fff1cc',z1=20),c=kt(370,140,'Said',150,70,'#dcefdf',z1=22)),
  T('**Hız** değişecekse gözünle konuş: solistin nefesine, davulcunun omzuna bak. Kimse kâğıda bakarak hızlanmaz.',yeni=1,**SARI,a=dict(k='kisi',x=130,y=244,s=1.2,c='#b5483a'),b=dict(k='kisi',x=240,y=244,s=1.2,c='#7a5a3a'),c=dict(k='kisi',x=350,y=244,s=1.2,c='#4a7a8a'))),
 cal('Maksum’dan Said’e','İki ölçü Maksum, bir ölçü **dolgu**, bir ölçü Said. Kulağınla ezberle: önce dinle.',MAK*2+'DT.TDTTT'+SAI,88,n=2,gizli=1,need=0.6),
 tani('Bitiriş',
  q3('Şarkı bitiyor. Solist sana baktı, **başını indirdi**. Ne yaparsın?',dict(**SARI,a=dict(k='kisi',x=170,y=244,s=1.3,c='#b5483a',kad=1),b=dict(k='kisi',x=320,y=244,s=1.3,c='#7a5a3a')),['Onunla vurur, susarım','Kısa bir solo daha atarım','Yavaşça sesi kısarak biterim'],'Son vuruş **birlikte**; sonra elin deride: sessizlik. Birinin geç kalan tek’i bütün şarkının son cümlesi olur.',['','Alkış başlamıştı.','Kayıtta olur, sahnede kimse bitişi anlamaz.']),
  q3('Dolguya girdin, ortasında şaştın. Yarım ölçü kaldı. **En iyi** kurtarış?',dict(k=KU('DT.TTT..')),['Susup sonraki düm’ü vurmak','Dolguyu baştan, tam çalmak','Hızlanıp yetişmeye çalışmak'],'Kimse susan darbukacıyı fark etmez; **bir’i kaçıranı** herkes fark eder.',['','Ölçü uzar, dansçı düşer.','Herkes seninle hızlanır.'])),tag='Yap')

# ───────── düğün gecesi
dugun=D('dugun','Bir düğün gecesi',9,
 A('Gecenin eğrisi',
  T('Düğünde altı saat çalınır, kol ise iki saatlik. Usta **eğriyi** bilir: karşılamada orta, yemekte hafif, oyunda yüksek, gelin çıkarken ağır. Hepsini sonuna kadar çalan gece yarısı **biter**.',a=cb(70,70,'karşılama',w=58),b=cb(155,35,'yemek',w=58),c=cb(240,110,'ilk oyun',w=58,c='#e0a030'),d=cb(325,160,'halay',w=58,c='#c8553d'),e=cb(410,60,'veda',w=58)),
  T('Trakya’da ve İstanbul’da bu işin en eski ustaları **Roman** müzisyenlerdir: meslek babadan çocuğa, elden ele geçer. Dokuz sekizliğin bugünkü oyun havası onların ellerinde biçimlendi.',yeni=1,k=KU(ROM,sub=1,grp='2223',w=46),ses=Z(ROM,230,sub=1,n=4,grp='2223'))),
 fms('Hangi an, hangi ritim?','Gecede beş an var. Elindeki dört ritimden birini seç.',[('m','Maksum'),('l','Malfuf'),('d','Dokuz sekizlik'),('c','Çiftetelli, ağır')],
  ('🚪','Dansçı salona giriyor, dolaşacak','l','Malfuf hızlı ve hafif: 3 + 3 + 2 yürütür.','Girişte, çıkışta ne çalınıyordu?'),
  ('💃','“Roman havası isteriz!”','d','Kısa kısa kısa uzun. İlk düm’ü sağlam vur, gerisini salon yapar.','Kaç sayılıyordu?'),
  ('🎤','Bir oryantal pop şarkısı başlıyor','m','Yerinde bir Maksum her şeye uyar.','En yaygın kalıp?'),
  ('🎻','Kemancı uzun bir taksime girdi','c','Ağır, bol boşluklu bir zemin. Ezgi konuşurken **az** çal.','Hangisi on altı kutuydu?'),
  ('👋','Dansçı selam verip çıkıyor','l','Girişteki ritimle çıkar: kapı **aynı** kapı.','Nasıl girmişti?')),
 kk('Selim, on dokuz yaşında darbukacı','İlk düğünün',
  dict(z='20.00',b='Yemek servisi. Heyecanlısın; en iyi solonu **şimdi** göstermek istiyorsun.',a=dict(**SARI,a=dict(k='kisi',x=150,y=244,s=1.3,c='#7a5a3a',t='sen'),b=ob('kalabalik',340,240,n=8)),
   o=[['Hafif Çiftetelli, tabakların altından','İnsanlar sohbet etti. Org çalan ağabey göz kırptı: “Bu çocuk **biliyor**.”'],['Solo patlatırım','Masalar dönüp baktı, sonra sesini yükseltti. Yarım saat **kimse** duymadı.']]),
  dict(z='22.30',b='Halay başladı. Davulcu tempoyu gittikçe **hızlandırıyor**; ayaklar yetişemiyor.',a=dict(b=ob('kalabalik',340,240,n=14,w=15)),
   o=[['Düm’leri sağlam tutar, gözünü ararım','Baktı, anladı, yarım adım geri geldi. Halay **toparlandı**.'],['Ben de hızlanırım','Üç dakikada halay koptu, yaşlılar oturdu.']]),
  dict(z='00.40',b='Bileğin sızlıyor. Bir saat daha var. Damat “dokuz sekizlik, **en hızlısından**!” diye bağırdı.',a=dict(b=dict(k='kisi',x=340,y=244,s=1.3,c='#33353d',ceket=1,t='damat')),
   o=[['Orta hızda başlar, seyirciye el çırptırırım','El çırpma yarı yükünü aldı. Son dört ölçüde açtın: **patladı**.','son','Kolun yarın da çalışıyor'],['Baştan tam hız','İkinci dakikada ritim topalladı. Buz torbasıyla eve döndün.','son','Üç gün ara']]),
  ex='Ustaların tavsiyesi hep aynı: “Kolunla değil, **salonla** çal.”'),
 cal('Salonu dolaştır','Dansçı girdi. Malfuf, sekiz ölçü, **hafif**. İki ölçü sen tek başınasın.',MAL,76,sub=4,grp='332',n=8,sus=[4,6],need=0.7),
 cal('Oyun havası, canlı','Son istek. Dokuz sekizlik; yarısında ritim **susacak**, sen sürdüreceksin.',ROM,205,sub=1,grp='2223',n=8,sus=[5,7],need=0.62,ex='Sahne ışığı söndü. Herkesin aklında ezgi kaldı; ayaklarında **sen**.'),tag='Yap')

# ───────── çalışma + sınav
basla=D('basla','Eve bir darbuka',8,
 B('soru','Alırken',
  ZZ('Hangi boy?','Ağız çapı **22 cm** dolayı standart boydur. Çocuk ve yolculuk için 18–20. Büyük ağız derin, küçük ağız tiz konuşur.',a=ob('darbuka',150,140,yan=1,s=0.8),b=ob('darbuka',330,130,yan=1,s=1.1)),
  ZZ('Dükkânda nasıl denerim?','Üç şey: düm **uzuyor** mu, kenarın her yerinde tek **aynı** mı, vidalar rahat dönüyor mu? Kasnağın kenarına parmağını sür; keskinse elini keser.',k=DR(el='T')),
  ZZ('İkinci el olur mu?','Döküm gövde ölmez; plastik deri **değişir**, ucuzdur. Çatlak gövde ve sıyrılmış vida yuvası alma.',a=kt(130,130,'deri\ndeğişir',160,90,'#dcefdf',z1=22),b=kt(350,130,'gövde\nçatlaksa alma',180,90,'#f2ddd8',z1=22)),
  ZZ('Paramı biriktirene kadar?','Ters çevrilmiş plastik kova, tencere, masa. Düm avuç, tek parmak ucu. Bu kurstaki **her** alıştırma masada çalışır.',**SARI,a=ob('kutu',240,170,w=130,h=90,t='',c='#5b7f9a'))),
 B('adim','Günde yirmi dakika',
  T('Haftada bir üç saat yerine **her gün** yirmi dakika. El, uykuda öğrenir.',a=yazi(240,140,'20 dk × 7',50,OR)),
  ZZ('5 dk: ısın','Yalnız düm, yalnız tek, yavaş yuvarlama. Metronom **60**.',k=KU('D...T...')),
  ZZ('8 dk: tek kalıp','Bugünün ritmi. Yavaş başla; üç kez üst üste **hatasız** çalınca iki BPM artır.',k=KU(MAK)),
  ZZ('5 dk: soru–cevap','Kendi kaydına cevap ver ya da sevdiğin bir şarkıya **eşlik** et.',a=kt(240,130,'şarkı aç, eşlik et',300,80,'#dcefdf',z1=24)),
  ZZ('2 dk: kaydet','Son iki dakikayı telefona çek. Bir ay sonra dinle: ilerlemeyi **ancak** orada duyarsın.',a=ob('kutu',240,130,w=90,h=150,t='● KAYIT',c='#23262d',tc='#ff8a7a',z1=17)),giris=1),
 fms('Duyduğunu adlandır','Kursun kalıplarını **tarifinden** tanı.',[('k','Maksum ailesi'),('a','Aksaklar'),('s','3 + 3 + 2')],
  ('🥁','Başta çift düm, sekiz kutu','k','**Baladi**: Maksum’un köylü kardeşi.','Hangi kutuyu değiştirmiştik?'),
  ('🦵','Kısa kısa kısa uzun','a','**Dokuz sekizlik**.','Kaç adım, hangisi uzun?'),
  ('🌀','Bir düm, iki tek; sarma gibi döner','s','**Malfuf**.','Bir iki üç, bir iki üç, bir iki.'),
  ('⚔️','Ortada çift düm, sopa dansı','k','**Said**.','Yukarı Mısır.'),
  ('🌊','Kısa kısa uzun, kemençeyle','a','**Yedi sekizlik**: horon.','Omuzlar titrerdi.'),
  ('🎵','Düyek, sarayda','k','Maksum’la **aynı** kalıp, ağır hâli.','Kahire’den İstanbul’a.')),
 cal('Kendi imzan','Son çalış: ezgi var, kutular yok. Maksum’u tut, dördüncü ölçülerde **ritim seninle** dolgu yapacak.',MAK*3+'DTkTTkTk',90,ben=['D','T','k'],n=2,mel=HIC,tik=0,gizli=1,need=0.55,ex='Çizimdeki deri burada bitiyor. Gerisi gerçek bir derinin, bir masanın, bir düğünün işi.'),tag='Yap')

REV=[dict(k='Akort',v='Kenarda dolaş, her vidanın yanı aynı sesi versin; azar azar, karşılıklı.'),dict(k='Şak',v='Çukur avuçla patlak vuruş. Tuz gibi: dört ölçüde bir.'),dict(k='Yuvarlamanın sırrı',v='Hız değil eşitlik; hızı zayıf elin belirler.'),dict(k='Usul',v='Klasik müzikte ritim kalıbı: Semai 3, Sofyan 4, Türk aksağı 5, Yürük semai 6, Devr-i hindî 7.'),dict(k='Yedi sekizlik',v='2 + 2 + 3: horon. Uzun adım başta olursa 3 + 2 + 2.'),dict(k='Samai',v='On: düm · · tek · düm düm tek · ·'),dict(k='Cevap vermenin üç yolu',v='Tekrar et, kuyruğunu değiştir, karşıtını söyle.'),dict(k='Virgül',v='Dört ölçünün sonuna kısa bir dolgu ya da boşluk.')]
