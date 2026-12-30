"""Ata binmek, birinci yarı: atın dünyası, beden dili, yedekleme, tımar, eyerleme, binme, oturuş, yardımlar, manej. ata-binmek.py kullanır.
Kaynaklar: extension.org ve IFCE (görüş), RSPCA ve Equus (beden dili); düğüm, tımar, eyerleme ve binme sırası binicilik okullarının ortak öğretisi. Mesafeler yaklaşık."""
from ortak import *
F=FF('at-')
def sh(**k): return dict(a=ob('atbsah',240,145,**k))
def dg(n): return dict(a=ob('atbdugum',240,145,ad=n))
def ust(**k): return dict(zf=ob('fon',240,145,z=-9,c='#cfdcae'),a=ob('atbust',240,145,**k))
def toy(**k): return dict(zf=ob('fon',240,145,z=-9,c='#e9e3d8'),a=ob('atbtoy',240,148,s=1.7,**k))
def ksk(n,t=''): return dict(a=ob('atbkask',240,145,ad=n,t=t))
def pst(**k): return dict(zf=ob('fon',240,145,z=-9,c='#cfdcae'),a=ob('atbpist',240,145,**k))
def tek(n,t=''): return dict(a=ob('atbtek',240,145,ad=n,t=t))
def sec(h,*tur): return dict(t='gysec',h=h,tur=[dict(b=q[0],d=0,ex=q[1],yat=1,o=list(q[2:])) for q in tur])
def g(t,no=None,ak='atbsah',**k): return dict(dict(ak=ak,t=t,sus=1,**({'no':no} if no else {})),**k)
HOCA=dict(sac='#5a3a28',kad=1,c='#7a3b2e',t='Ayla Hoca')
AH=dict(yer='ahir',yular=1)

# ───────── 1
goz=D('goz','Atın gözünden dünya',9,
 A('Beş yüz kiloluk ürkek bir hayvan',
  T('Şehrin dışında bir binicilik kulübü, pazar sabahı. **Sen** hiç ata binmedin. Hocan Ayla, elinde yular ipi, sana bir at gösteriyor.',**ODA,a=kisi(130,246,t='sen'),b=kisi(340,246,**HOCA)),
  T('Atın adı **Duman**. Kır, yani açık renkli; on altı yaşında, yüzlerce acemi taşımış bir okul atı. Kurs boyunca onunlasın.',yeni=1,**sh(t='Duman',**AH)),
  T('“Beş yüz kilo ama senden korkar,” dedi hoca. “Çünkü at **avdır**. Milyonlarca yıl kurttan kaçarak yaşadı. Önce kaçar, sonra düşünür.”',yeni=1,**sh(yer='kir',bas=1.8,goz='ak',kuyruk='yukari')),
  T('Atın her “huysuzluğu” bu cümleden çıkar. Uçan poşet, açılan şemsiye, arkadan gelen sessiz adım: hepsi **kurt olabilir**. Senin işin ona “ben kurt değilim” demek.',**sh(yer='kir',bas=1.8,goz='ak',kulak='don',kuyruk='yukari'))),
 B('kartlar','Nereyi görür, nereyi görmez?',
  F('Gözleri başının **iki yanında**. Çevresinin neredeyse tamamını görür: 340 derece kadar. Sen 180 civarı görürsün.','goz','Yandan göz','340 derece'),
  ZZ('Kuyruğun arkası','Tam arkasını **göremez**. Orada bir şey hissederse dönüp bakmaz; ayağıyla savunur. Gri dilim kör yeri, kırmızı alan tekmenin ulaştığı yeri gösterir.',**ust(bolge=1)),
  ZZ('Alnının önü','Burnunun hemen önü ve alnının dibi de kör. Yüzüne ani uzanan el **birden** ortaya çıkar. At başını kaldırıp geri çekilir.',**ust(bolge=1)),
  ZZ('Omuz','En rahat gördüğü ve en az tehlikeli yer **omzunun yanı**. Yeşil alan. Ata oradan yaklaşırsın, onunla orada durursun.',**ust(bolge=1))),
 dict(t='atyak',h='Duman’ın omzuna git',b='Yaklaş',tur=[
  dict(b='Duman uyanık, sen **sağ önündesin**. Yürüyeceğin yere dokun, omzunun yanına var.',x=3,y=-2.2,ex='Eğik bir çizgiyle, göreceği yerden geldin. Elini önce **boynuna** koy; yüzüne değil.'),
  dict(b='Bu kez **arkasındasın** ve Duman uyukluyor. Önce ne yapmalısın?',x=-3.6,y=1.6,uyuk=1,ex='Ses verdin, kulağı döndü, sonra **açıktan** dolandın. Ahırda herkes atın arkasından konuşarak geçer.'),
  dict(b='Dar bir yer, önü duvar. **Neredeyse tam arkasındasın**. Omza köşeli bir yolla git.',x=-3.9,y=.9,uyuk=1,duvar=1,ex='Tekme alanının dışından geçtin. Yaklaşık **üç metre** açıkta ayağı sana yetişmez.')]),
 tani('Kurt musun, dost mu?',
  q3('Duman otluyor, sırtı sana dönük. Onu almaya geldin. **İlk** ne yaparsın?',sh(yer='kir',bas=0,t='seni görmüyor'),['Uzaktan adını söylerim','Sessizce yaklaşırım','Elimi sağrısına koyarım'],'Kulağı dönünce seni duydu demektir. **Sonra** yürürsün.',['','Sessizlik yırtıcının işidir. At irkilir.','Görmediği yerden gelen dokunuş, tekme sebebidir.']),
  q3('Yolda bir çöp poşeti hışırdadı, Duman **donup** baktı. Neden?',sh(yer='kir',bas=1.9,goz='ak',kuyruk='yukari'),['Tehlikeyi tartıyor','Poşeti yemek istiyor','Seni kızdırmak istiyor'],'Bakmasına izin ver, sakin konuş. Çekiştirirsen “demek ki **gerçekten** tehlike” der.',['','Merak sonra gelir. Önce kaçış hesabı.','At inat planı yapmaz; korkar, yorulur ya da anlamaz.'])))

# ───────── 2
dil=D('dil','Kulak, kuyruk, ağız',9,
 A('Konuşmuyor ama susmuyor da',
  T('Duman ses çıkarmadan durmadan konuşur. Önce **kulağına** bak: kulak nereye dönükse aklı oradadır.',**sh(isaret='-60,-100,kulak,86,-66',**AH)),
  T('Tek işarete bakıp karar verme. Kulak, göz, ağız, kuyruk ve arka ayak **birlikte** okunur. Kulağı geriye dönük bir at öfkeli de olabilir, arkasındaki sesi de dinliyor olabilir.',**sh(kulak='arka',isaret='-60,-100,arkayı dinliyor,82,-66',**AH))),
 B('kartlar','Beş hâl',
  ZZ('Merak','Kulaklar **önde**, boyun uzamış, göz yumuşak. İlgilendiği şey tam karşısında. Elinin tersini uzat, koklasın.',i='kulak önde',**sh(kulak='ileri',**AH)),
  ZZ('Dinleniyor','Baş alçak, kulaklar yana düşük, bir arka ayak **ucunda**. Uyukluyor. Güzel hâl; ama seslenmeden dokunma.',i='arka ayak uçta',**sh(kulak='yan',bas=0,arka='dinlen',goz='',**AH)),
  ZZ('Korku','Baş **yukarıda**, gözün akı görünür, kuyruk kalkık ya da sıkışık. Burun delikleri açık. Birazdan sıçrayabilir. Yer aç, yavaşla.',i='gözün akı',**sh(bas=2,goz='ak',kuyruk='yukari',**AH)),
  ZZ('Rahatsız','Kuyruğu sinek yokken **kırbaç** gibi savuruyor, kulaklar geride. Bir yeri acıyor ya da senden bıktı. Yaptığın şeyi dur, düşün.',i='kuyruk savruluyor',**sh(kulak='arka',kuyruk='kirbac',**AH)),
  ZZ('Tehdit','Kulaklar enseye **yapışık**, arka ayak kalkık. Bu son uyarı; ardından ısırık ya da tekme gelir. Bağırma, vurma. Yana açıl ve uzaklaş.',i='kulak yapışık',**sh(kulak='yatik',kuyruk='kirbac',arka='tehdit',goz='ak',**AH))),
 sec('Hangisi hangisi?',
  ('Hangisinin yanına **şimdi** gidebilirsin?','Kulak önde, baş rahat. Yine de adını söyleyerek git.',g('Kestane',renk='#8a5a34',koyu='#6d4527',**AH),g('Yağız','Kulak yapışık, ayak havada. Bu son uyarı.',kulak='yatik',arka='tehdit',kuyruk='kirbac',goz='ak',renk='#3a2c26',koyu='#2a1f1a',yele='#15100d',**AH)),
  ('Hangisi **uyukluyor**?','Baş alçak, arka ayağın ucu yerde. Uyuyan ata önce ses verilir.',g('Duman',kulak='yan',bas=0,arka='dinlen',goz='',**AH),g('Kestane','Baş göğe dikilmiş, gözün akı açıkta. Bu korku.',bas=2,goz='ak',kuyruk='yukari',renk='#8a5a34',koyu='#6d4527',**AH)),
  ('İkisinin de kulağı geride. Hangisi yalnız **arkasını dinliyor**?','Ayakları yerde, kuyruğu sakin, kulak yalnız dönük. Öfkede kulak **enseye yapışır**.',g('Duman',kulak='arka',**AH),g('Yağız','Kuyruk savruluyor, kulak yapışık, gözün akı görünüyor.',kulak='yatik',kuyruk='kirbac',goz='ak',renk='#3a2c26',koyu='#2a1f1a',yele='#15100d',**AH))),
 tani('Ağız ve dudak',
  q3('Hoca dizgini gevşetti. Duman çiğner gibi yaptı, dudağını yaladı, başını **indirdi**. Ne diyor?',sh(kulak='yan',bas=.3,**AH),['Gerginliğim geçti','Karnım çok acıktı','Birazdan ısıracağım'],'Baskı kalkınca gelen bu **çözülme** genelde rahatlama işaretidir.',['','Yem görünce kulak öne dikilir.','Isıracak atın kulağı yapışıktır.']),
  q3('Eyeri koyarken Duman kuyruğunu savurdu, **karnına** dönüp baktı. İlk şüphen?',sh(kulak='arka',kuyruk='kirbac',eyer=1,yer='ahir'),['Bir yeri acıyor','İnatçılık ediyor','Oyun istiyor'],'Eyer altında diken, yara, çok sıkı kolan ya da sırt ağrısı olabilir. **Önce** orayı yokla.',['','“İnat” demek, ağrıyı kaçırmanın en kolay yolu.','Oyun isteyen at dikleşir, burnuyla iter.'])))

# ───────── 3
yular=D('yular','Yedekte yürütmek ve bağlamak',9,
 B('adim','İpin ucunda beş yüz kilo',
  T('Atın başındaki kayış takımına **yular** denir. Altındaki halkaya ip takılır. Atı elinde yürütmeye “yedeğe almak” derler. Çekerek götüremezsin: o senden yedi kat ağır.',**sh(pz='bekle',**AH)),
  ZZ('Sol yanına geç','Omzu ile başı **arasında** dur, onunla aynı yöne bak. Sağ elin ipi çeneden bir karış aşağıda tutar.',**sh(pz='bekle',isaret='-120,-110,sağ el ipte,91,13',**AH)),
  ZZ('Ucunu katla','İpin kalanını sol elinde **katla**. Eline ya da bileğine **dolama**. At fırlarsa dolanmış ip parmağını koparır.',**sh(pz='yedek',isaret='110,-110,katlı,133,24',**AH)),
  ZZ('Yürü','“Haydi” de, **ileri bak** ve yürü. Dönüp yüzüne bakarsan durur. Gelmiyorsa asılma; yana bir adım attır, ayağı çözülsün.',**sh(pz='yedek',yur='adeta',yavas=.6,**AH)),
  ZZ('Dur ve dön','Durmak için kendin dur, ipi kısa bir kez geri al ve **bırak**. Dönerken atı kendinden **uzağa** it, sağa dön; ayağın altında kalmaz.',**sh(pz='yedek',**AH)),giris=1),
 B('adim','Çözülen düğüm',
  T('At korkup geriye asılırsa kör düğüm çözülmez; at düşer, ip kopar. Bu yüzden tek çekişte açılan düğüm atılır. **Bir ip al**, sandalyenin ayağında sen de yap.',**dg(1)),
  ZZ('Halkadan geçir','İpin boş ucunu halkadan geçir, aşağı sarkıt. Halka **göz hizasında** olsun; alçakta bağlanan at ayağını ipe takar.',**dg(1)),
  ZZ('Halka yap','Boş uçla küçük bir **ilmek** kur: ucu kendi üstünden geçir.',**dg(2)),
  ZZ('Katlayıp sok','Boş ucu **ikiye katla**, katlı yeri ilmeğin içinden geçir. Ucun kendisini değil, katını.',**dg(3)),
  ZZ('Sık ve dene','At tarafından çek, düğüm oturur. Boş ucu çek: **tık diye** açılır. Açılmıyorsa ucun tamamını geçirmişsindir.',**dg(4)),giris=1),
 dict(t='order',q='Düğümü sırala',items=['Boş ucu halkadan geçir','Boş uçla bir ilmek kur','Boş ucu ikiye katla','Katı ilmekten geçir','At tarafından sıkıştır'],ex='Arada **iki karış** ip bırak: başını oynatsın ama ayağını ipe takmasın.'),
 kk('Yedekte bir at','Ahırdan maneje yüz metre',
  dict(z='Ahır kapısı',b='Duman ipin ucunda. Kapı **dar**. İkiniz yan yana sığmıyorsunuz.',a=sh(pz='yedek',**AH),
   o=[['Önden ben geçerim, o arkadan gelir','Başını eğip sakince geldi. Sen kapının **yanında** değil, önündeydin; kalçası sana sürtmedi.'],['Yan yana sıkışarak geçeriz','Kalçası pervaza değdi, irkilip **fırladı**. Omzun duvarda ezildi. Hoca atı tuttu; bir daha denediniz.']]),
  dict(z='Avlu',b='Bir motosiklet patladı. Duman geriye **asıldı**, ip elinde geriliyor.',a=sh(pz='yedek',bas=2,goz='ak',yer='kir',yular=1),
   o=[['Var gücümle asılırım','Asıldıkça baskı arttı, o daha çok kaçtı. Avucun yandı. **Beş yüz kilo** kazandı.','son','Yanan avuç'],['Onunla iki adım gider, konuşurum','İp gevşeyince baskı bitti. Durdu, baktı, **nefes verdi**. Sen sakinsen o da sakinleşir.','son','Sakin yedekçi']]),
  ex='Tek kural seç diyen olursa: ip **asla** ele dolanmaz.'))

# ───────── 4
timar=D('timar','Tımar ve toynak',10,
 A('Fırça, bir muayenedir',
  F('Binmeden önce at fırçalanır. Buna **tımar** denir. Eyerin altında kalan bir diken ya da çamur, yarım saatte **yara** açar.','timar'),
  T('Üstelik elini bütün bedeninde gezdirirsin: sıcak bir bacak, şiş bir yer, yeni bir çizik varsa **sen** bulursun.',yeni=1,**sh(pz='fircala',**AH))),
 B('kartlar','Üç alet, bir sıra',
  ZZ('Kaşağı','Dişli lastik. Boyun, sırt ve sağrıda küçük **daireler** çiz; kabarmış çamur ve ölü tüy kalkar. Kemikli yerde kullanma.',i='1. etli yerler',**sh(pz='kasagi',**AH)),
  ZZ('Fırça','Baştan kuyruğa, **tüyün yönünde** uzun hareketler. Kaşağının kaldırdığını süpürür. Yüzü yumuşak fırçayla, nazikçe.',i='2. her yer',**sh(pz='fircala',**AH)),
  ZZ('Toynak kancası','Toynağın altındaki **taş ve çamuru** çıkarır. En çok atlanan, en çok işe yarayan alet budur.',i='3. dört ayak',**toy(tas=1))),
 dokun('Kaşağı nereye değmez?',sh(o=1.15,**AH),dict(boyun=[312,120,'boyun'],sirt=[238,122,'sırt'],sagri=[178,130,'sağrı'],onbacak=[292,226,'ön bacak'],yuz=[362,115,'yüz'],karin=[238,178,'karın']),
  dict(b='Kuru çamur **sağrıda**, yani kuyruğa yakın o yuvarlak kasta. Kaşağıyı oraya koy.',hedef='sagri',ok='Kalın kas; bastırarak daire çizebilirsin. Arkasında değil, **yanında** dur.',yan=dict(boyun='Orası önde. Sağrı kuyruğun hemen önündeki yuvarlak yer.',sirt='Biraz daha geride.',onbacak='Orası kemik.',yuz='Yüze kaşağı değmez.',karin='Karın gıdıklanır.')),
  dict(b='Kaşağının **hiç değmemesi** gereken, derinin hemen altı kemik ve kiriş olan yer?',hedef='onbacak',ok='Dizden aşağıda **kas yok**. Orayı elinle ya da yumuşak fırçayla temizle.',yan=dict(boyun='Boyun etlidir, sever bile.',sirt='Omurgaya bastırma ama iki yanı etlidir.',sagri='En kalın kas orada.',yuz='Doğru, yüze de değmez; ama soru kirişleri soruyor.',karin='Burada kiriş yok.')),
  dict(b='Eyer nereye konacak? En **titiz** temizlenecek yer orası.',hedef='sirt',ok='Avucunu tüyün yönünde gezdir. Batan bir şey varsa eyer onu **deriye gömer**.',yan=dict(boyun='Eyer daha geride durur.',sagri='Eyer daha önde durur.',onbacak='Eyer sırta konur.',yuz='Eyer sırta konur.',karin='Karından kolan geçer; orası da temiz olmalı, ama eyer sırtta.'))),
 B('adim','Ayağını iste',
  T('Atın ayağını sen kaldırmazsın; o **verir**. Aceleye gelmez. Sırtın ata dayalı, yüzün kuyruğa dönük.',**sh(pz='omuz',**AH)),
  ZZ('Yanında dur','Omzunun yanında, **kuyruğa bakarak** dur. Kendi ayakların onunkinin altında olmasın.',**sh(pz='omuz',**AH)),
  ZZ('Elini kaydır','Elini omuzdan aşağı, bacağın arkasından **kaydırarak** indir. Birden bileğini yakalama.',**sh(pz='kay',**AH)),
  ZZ('Sık ve bekle','Bileğin üstünü hafifçe sık, “ayak” de. Kaldırınca **toynağın ucundan** tut; dizini yana çekme.',**sh(pz='toynak',**AH)),
  ZZ('Topuktan uca','Kancayı topuktan **uca doğru** çek, kendine doğru değil. Ortadaki üçgen, **çatal**, canlı ve yumuşaktır; onun üstünü kazıma, iki yanındaki oluğu temizle.',**toy(tas=1,ok=1)),
  ZZ('Bak ve kokla','Batan taş, çatlak, oynayan nal var mı? Keskin **çürük kokusu** ve siyah akıntı, ıslak altlıkta başlayan bir hastalıktır. Hocaya söyle.',**toy(ok=0)),giris=1),
 tani('Toynağın içi',
  q3('Toynağın altında **V biçimli** yumuşak bölüme kanca değdi, Duman ayağını çekti. Neden?',toy(ok=0),['Orası canlı','Kanca çok soğuktu','Ayağı uyuşmuştu'],'**Çatal** her basışta esner, darbeyi yumuşatır. Tırnak gibi duyarsız değildir.',['','Soğuk rahatsız etmez, batma eder.','Uyuşan ayak çekilmez, sallanır.']),
  q3('Fırçalarken bir bacağın diğerinden belirgin **sıcak** olduğunu fark ettin. Ne yaparsın?',sh(pz='kay',**AH),['Binmem, hocaya söylerim','Yürüyünce geçer','Soğuk suyla ıslatıp binerim'],'Sıcaklık, **iltihap** işareti. Üstünde bir insanla yürümek işi büyütür.',['','Yürüyünce geçen, belirtidir; sorun değil.','Su ağrıyı örter, bozulan kiriş durur.'])))

# ───────── 5
eyer=D('eyer','Eyer, kolan, üzengi',9,
 A('Sırtında bir köprü',
  F('Eyer, ağırlığını omurganın **iki yanına** dağıtan bir köprüdür. Omurganın üstü boydan boya boş kalır. Bu süslü eyer 17. yüzyıldan; iskeleti bugünküyle aynı fikir.','eyer'),
  T('Üç parçayı bil: karnın altından geçen kayış **kolan**, ayağını koyduğun demir **üzengi**, eyerin altındaki örtü **belleme**.',yeni=1,zf=ob('fon',240,145,z=-9,c='#e9e3d8'),a=ob('atbeyer',170,130),b=kt(385,95,'üzengi kayışı',150,38,'#fff'),c=kt(385,205,'kolan',150,38,'#fff'),d=kt(70,250,'üzengi',110,38,'#fff'),e=ok(308,205,224,215,c=K),f=ok(128,250,158,250,c=K),h=ok(308,97,194,150,c=K))),
 B('adim','Duman’ı eyerle',
  T('At bağlı, sırtı temiz. Eyeri **sol yanından** koyacaksın. Gelenek: kılıç solda taşındığı için ata hep soldan binilirdi.',**sh(yer='ahir',yon='sol',yular=1)),
  ZZ('Önden arkaya kaydır','Bellemeyi biraz **öne** koy, geriye kaydır. Tersini yaparsan tüyler ters döner, saatlerce batar.',**sh(yer='ahir',eyer=1,yon='sol',isaret='-110,-100,öne koy,-26,-24')),
  ZZ('Omzu serbest bırak','Eyerin önü kürek kemiğinin **arkasında** dursun. Omuza binen eyer her adımda ona çarpar.',**sh(yer='ahir',eyer=1,yon='sol',isaret='-130,-110,omuz,-52,0')),
  ZZ('Kolanı bağla','Karnın altından geçir, **birkaç delik** sık. Birden sonuna kadar çekme; at bunu unutmaz, bir dahakine ısırır.',**sh(yer='ahir',eyer=1,yon='sol',pz='kolan')),
  ZZ('Yürüt, yeniden sık','Atlar kolan bağlanırken karnını **şişirir**. Beş adım yürüt, bir daha bak. Kolanla karın arasına **iki parmak** zor girsin.',**sh(yer='manej',eyer=1,yon='sol',pz='kolan')),giris=1),
 A('Üzengi boyu: kolun kadar',
  T('Parmak uçlarını eyerdeki kayış tokasına koy, üzengiyi **koltuk altına** uzat. Üzengi tam oraya değiyorsa boy aşağı yukarı doğru.',**sh(yer='manej',eyer=1,yon='sol',pz='kol',isaret='130,-100,kol boyu,30,-8')),
  T('Eyere oturunca bir daha bak: bacağını sarkıt, demirin altı **ayak bileğine** değsin. Kısa üzengi dizini yorar; uzun üzengide ayağın üzengiyi arar.',yeni=1,**sh(yer='manej',eyer=1,bin=1,topuk=6,isaret='-130,40,ayak bileği,-4,46'))),
 dict(t='order',q='Baştan sona',items=['Sırtı fırçala ve yokla','Bellemeyi öne koy, geri kaydır','Eyeri kürek kemiğinin arkasına koy','Kolanı gevşek bağla','Birkaç adım yürüt','Kolanı yeniden sık'],ex='Son sıkma **binmeden hemen önce**. Çok eyer, bu adım atlandığı için yana döner.'),
 tani('Nerede yanlış gitti?',
  q3('Ayağını üzengiye koydun, ağırlık verince eyer **sana doğru** kaydı. Sebep?',sh(yer='manej',eyer=1,yon='sol',pz='bin2'),['Kolan gevşek kalmış','Üzengi uzun kalmış','Belleme kalın gelmiş'],'Hemen in ve **yeniden sık**. At nefesini şimdi bırakmıştır.',['','Uzun üzengi eyeri döndürmez, seni uzatır.','Kalınlık tek başına döndürmez.']),
  q3('Üzengiyi kolunla ölçtün, demir **dirseğinde** kaldı. Kayışı ne yaparsın?',sh(yer='manej',eyer=1,yon='sol',pz='kol'),['Uzatırım','Kısaltırım','Böyle bırakırım'],'Demir koltuk altına kadar gelmeli. Dirsekte kalan üzengi **kısa**; dizin karnına çıkar.',['','Zaten kısa. Daha da kısalır.','Yarım saat sonra dizlerin yanar.'])))

# ───────── 6
binis=D('binis','Binmek ve inmek',8,
 A('Yerden bir buçuk metre',
  T('Eyere oturunca gözün iki buçuk metre yukarıda olacak. İlk binişte herkesin içi **hoplar**. Olağan. Hoca Duman’ı başından tutuyor.',**sh(yer='manej',eyer=1,bin=1,topuk=6,t='yükseklik şaşırtır')),
  T('Varsa **binek taşına** çık: iki üç basamaklı bir kütük ya da merdiven. Yerden asılmak eyeri çeker, atın sırtını burar. Taş kullanmak acemilik değil, nezakettir.',yeni=1,**sh(yer='manej',eyer=1,yon='sol',pz='bin0'))),
 B('adim','Dört harekette yukarı',
  T('Kolanı bir daha yokla. Atın **sol** yanındasın. Başlamadan önce derin bir nefes ver.',**sh(yer='manej',eyer=1,yon='sol',pz='kolan')),
  ZZ('Dizgin ve yele','Sol elinle dizginleri topla ve **yeleden** bir tutam al. Yele çekilince atın canı neredeyse yanmaz; dizgine asılırsan ağzı yanar.',**sh(yer='manej',eyer=1,yon='sol',pz='bin1')),
  ZZ('Sol ayak üzengide','Üzengiyi sağ elinle çevir, sol ayağının **ucunu** geçir. Ayak ucun atın karnına batmasın; batarsa yürür.',**sh(yer='manej',eyer=1,yon='sol',pz='bin2')),
  ZZ('Yaylan ve aş','Sağ ayağınla sıçra, sol üzengide **dikil**. Sağ bacağını sağrının üstünden, değdirmeden aşır.',**sh(yer='manej',eyer=1,yon='sol',pz='bin3')),
  ZZ('Yumuşak otur','Kendini **bırakma**, yavaşça in. Sırtına çuval gibi düşen biniciyi hiçbir at sevmez. Sağ üzengiyi bul, dizginleri iki ele al.',**sh(yer='manej',eyer=1,bin=1,topuk=6,yon='sol')),giris=1),
 B('adim','İnmek',
  T('İnerken en sık kaza: bir ayak **üzengide kalır**, at yürür. Bunu önleyen tek alışkanlık var.',**sh(yer='manej',eyer=1,bin=1,topuk=6,yon='sol')),
  ZZ('İki ayağını da çıkar','Önce **iki üzengiyi birden** bırak. Birini bile bırakmadan başlama.',**sh(yer='manej',eyer=1,bin=1,topuk=0,yon='sol',isaret='-120,-110,iki üzengi boş,-2,52')),
  ZZ('Öne eğil, bacağını aşır','Eller boynun dibinde. Sağ bacağını geriden, sağrının üstünden geçir. Karnın eyerde.',**sh(yer='manej',eyer=1,yon='sol',pz='bin3')),
  ZZ('Kay ve dizini kır','Eyer boyunca aşağı **kay**. Yere değerken dizlerin bükük olsun; bacakların uyuşmuş olabilir. Dizgini elinden bırakma.',**sh(yer='manej',eyer=1,yon='sol',pz='in3')),giris=1),
 dict(t='order',q='İnişi sırala',items=['İki ayağı üzengiden çıkar','Elleri boynun dibine koy','Sağ bacağı sağrıdan aşır','Karnın üstünde kay','Dizleri bükerek yere bas'],ex='Attan inince **boynunu okşa** ve kolanı bir iki delik gevşet. İş bitti demektir.'),
 tani('Kaza nasıl olur?',
  q3('Binici inerken sol ayağı üzengide **takılı** kaldı, at yürüdü. Hangi alışkanlık bunu önlerdi?',sh(yer='manej',eyer=1,yon='sol',pz='bin2'),['İki üzengiyi boşaltmak','Dizgini iyice kısaltmak','Daha hızlı inmek'],'Topuklu, düz tabanlı bot da bu yüzden giyilir: ayak üzengiden **içeri kaymaz**.',['','Dizgin çekilen at geri gider, ayak yine takılıdır.','Hız, takılmayı sertleştirir.']),
  q3('Yerden binerken Duman her seferinde **yürümeye** başlıyor. Ayağına bak: ne yapıyor olabilir?',sh(yer='manej',eyer=1,yon='sol',pz='bin2',yular=0),['Ucu karnına batıyor','Üzengiye sığmıyor','Çok yukarıda duruyor'],'Ayak ucu, **bacak yardımı** gibi dürter: “git” demiş oluyorsun. Ucunu öne çevir.',['','Sığmayan ayak atı yürütmez.','Yükseklik değil, dokunuş yürütür.'])))

# ───────── 7
oturus=D('oturus','Oturuş: dört nokta bir çizgi',9,
 A('At altından çekilse',
  T('Hoca yandan baktı: “Duman bir anda yok olsa, **ayaklarının üstüne** mi düşerdin, popona mı?” Doğru oturuşun sınavı bu.',**sh(yer='manej',eyer=1,bin=1,topuk=6)),
  T('Kulak, omuz, kalça, topuk **tek dik çizgide**. Sandalyede oturmuyorsun; dizleri hafif bükük, ayakta duruyorsun, arada bir at var.',**sh(yer='manej',eyer=1,bin=1,topuk=6,cizgi=1)),
  F('Gerçek bir derste aynı çizgiyi ara: kulaktan topuğa **in**. Bacağı altında mı, elleri nerede, topuğu ayak ucundan aşağıda mı?','ders'),
  T('İkinci çizgi: **dirsek, el, atın ağzı**. Eller eyerin önünde, bir yumruk yukarıda, başparmak üstte. Dizgini bir kuş tutar gibi tut: kaçmasın, ezilmesin.',**sh(yer='manej',eyer=1,bin=1,topuk=6,isaret='-120,-110,dirsekten ağza düz,38,-28'))),
 B('kartlar','Üç klasik yanlış',
  ZZ('Koltuk oturuşu','Bacak **önde**, gövde geride. At hızlanınca geride kalır, dizgine asılırsın.',i='topuk önde',**sh(yer='manej',eyer=1,bin=1,omuz=-16,bacak=16,cizgi=1)),
  ZZ('Çatal oturuşu','Bacak geride, gövde **önde**, topuk kalkık. At aniden durursa boynundan aşağı gidersin.',i='gövde önde',**sh(yer='manej',eyer=1,bin=1,omuz=16,bacak=-16,topuk=-14,cizgi=1)),
  ZZ('Havada eller','El kalkınca demir atın **ağzını yukarı** çeker. At başını kaldırır, sırtını çukurlaştırır, sarsıntı artar.',i='el yukarıda',**sh(yer='manej',eyer=1,bin=1,topuk=6,el=18,bas=1.7,cizgi=1))),
 dict(t='atdurus',h='Biniciyi düzelt',b='Oturuş',tur=[
  dict(b='Bu binici **sandalyede** gibi. Dört yeri ayarla, dört noktayı dik çizgiye getir.',f=[-14,14,-8,0],g='Duman’ın kulağı geride: her adımda sırtına vuruluyor.',ex='Bacağı altına alınca omuz **kendiliğinden** geldi. Çoğu hata aşağıda başlar.'),
  dict(b='Bu da korkmuş, **öne kapanmış**. Elleri de çenesinde.',f=[16,-12,-14,14],g='Duman başını dikmiş, ağzı çekiliyor.',ex='Korkunca insan top gibi kapanır. Çare: **nefes ver**, uzağa bak, topuğunu indir.')]),
 B('soru','İlk gün sorulanlar',
  ZZ('Neden bu kadar sarsılıyorum?','At yürürken sırtı dalgalanır. Belini **kilitlersen** dalga başına vurur. Belini yumuşat; kalçan atla birlikte öne arkaya gitsin.',**sh(yer='manej',eyer=1,bin=1,topuk=6,yur='adeta',yavas=.7)),
  ZZ('Bacağımla sıkmalı mıyım?','Hayır. Dizle sıkmak seni **yukarı fırlatır**, atı da hızlandırır. Dengeyi sıkarak değil, ağırlığını topuğa indirerek bulursun.',**sh(yer='manej',eyer=1,bin=1,topuk=10,isaret='-130,20,ağırlık buraya,-4,48')),
  ZZ('Ertesi gün nerem ağrır?','Bacak **içi**, karın, kalça. Günlük hayatta çalışmayan kaslar bunlar. İki üç günde geçer.',**sh(yer='manej',eyer=1,bin=1,topuk=6))))

# ───────── 8
yardim=D('yardim','Git, dur, dön',10,
 A('Ata nasıl söylenir?',
  T('Biniciliğin sözlüğüne göre atla **yardımlar** aracılığıyla konuşursun: bacak, oturuş, dizgin, ses. Tekme, kırbaç ve çekiştirme bu listede yok.',**sh(yer='manej',eyer=1,bin=1,topuk=6)),
  T('Hepsinin tek kuralı var: **bas, cevap gelince bırak**. At baskıyı değil, baskının **kalktığı anı** öğrenir. Ödül, bırakmaktır.',yeni=1,**ODA,a=kt(100,130,'hafif\nistek',120,76,'#fff1cc',z1=19),o=ok(166,130,196,130,c=G1),b=kt(256,130,'at cevap\nverir',116,76,'#d5e6f2',z1=19),o2=ok(318,130,346,130,c=G1),c=kt(406,130,'hemen\nbırak',112,76,'#dcefdf',z1=19))),
 B('kartlar','Üç cümle',
  ZZ('Git','Bak, dik otur, **baldırlarınla** iki yandan hafifçe dokun. Cevap yoksa biraz daha belirgin yap. Yürüyünce bacağını sal.',i='bacak',**sh(yer='manej',eyer=1,bin=1,topuk=6,yur='adeta',isaret='-140,20,baldır,-12,30')),
  ZZ('Dur','Nefes ver, eyere **ağırlaş**, dizgini yumrukla sünger sıkar gibi kapat. Durduğu an elini aç. Sürekli asılırsan at da sana asılır.',i='oturuş ve dizgin',**sh(yer='manej',eyer=1,bin=1,topuk=6,omuz=-3,el=-3)),
  ZZ('Dön','Gideceğin yere **bak**. Bakınca omuzların ve kalçan döner. İç dizgini hafifçe aç, dış bacağın kaymasını önlesin. Direksiyon çevirir gibi çekme.',i='bakış',**tek(2))),
 dict(t='atkomut',h='Duman’la ilk sürüş',b='Sürüş',tur=[
  dict(b='**Adeta**, atın yürüyüş hızı. Bacakla dokun, yürüsün. İkinci konide **dur**: dizgini tut, durunca bırak.',h=[[6,1],[20,0]],ex='Cevap yarım saniye sonra gelir. Bu yüzden koniden **önce** istersin.'),
  dict(b='Şimdi **süratli**, bir üst yürüyüş: tırıs da denir. Adetada bir dokunuş daha yeter.',h=[[6,1],[18,2],[42,1]],ex='Yukarı çıkarken bacak, aşağı inerken dizgin. **İkisi birden** olmaz.'),
  dict(b='Hepsi bir arada. Süratliden durmak için **iki kez** iste: önce adeta, sonra dur.',h=[[6,1],[16,2],[42,1],[56,0],[62,1]],ex='İki küçük istek, tek büyük asılmadan **daha çabuk** sonuç verir.')]),
 tani('Neyi yanlış söyledin?',
  q3('Duman yürüsün diye bacak veriyorsun ama o **geri geri** gidiyor. Ellerine bak: ne yapıyor olabilirsin?',sh(yer='manej',eyer=1,bin=1,topuk=6,el=8,bas=1.7,kulak='arka'),['Dizgini de çekiyorum','Yeterince sert vurmuyorum','Eyere hafif oturuyorum'],'Gazla frene **birlikte** bastın. Ellerini öne ver, sonra bacak iste.',['','Sertlik karışık cümleyi düzeltmez.','Oturuş atı geri götürmez.']),
  q3('Arkadaşının atı dizginden hiç anlamıyor, o da **durmadan** çekiyor. At neden duyarsızlaştı?',sh(yer='manej',eyer=1,bin=1,topuk=6,omuz=-10,bas=1.6,kulak='arka'),['Baskı hiç kalkmadığı için','Atın yaşı ilerlediği için','Dizgini kısa kaldığı için'],'Hiç bitmeyen baskı **anlamını** yitirir. Sürekli çalan alarm gibi.',['','Yaşlı okul atları en ince komutu duyar.','Kısa dizgin gerer; sorun bırakılmaması.'])))

# ───────── 9
manej=D('manej','Manejin harfleri',9,
 A('Kumda bir satranç tahtası',
  F('**Manej**, zemini kum olan binicilik alanı. Kapalısı da açığı da olur. En yaygın ölçü 20 × 40 metre.','manej'),
  T('Kenarında harfler asılıdır: **A K E H C M B F**. Ortası X. Hoca bağırmaz: “C’de adeta, B’de dur.” Harfin sırası neden böyle, kimse kesin bilmez.',yeni=1,**pst()),
  T('Duvarın dibindeki yola **iz** denir. Sol elin manejin ortasına dönükse **sol eldesin**; sola dönüp durursun. Sağ elin içeride ise sağ eldesin.',yeni=1,**pst(yol='A F B M C'))),
 dict(t='atpist',h='Harflerden sür',b='Yol',tur=[
  dict(b='A’dan gir, **sol elde** yarım tur at, C’de bitir. Sol elde köşeleri sola dönersin.',yol='A F B M C',yon='sol',ip='Atın üstünde A’dan içeri bakıyorsun. Sola döne döne gideceksen önce **sağındaki** duvara gidersin: F.',ex='F, B, M, C. Manejin ortası hep **solunda** kaldı.'),
  dict(b='Şimdi **el değiştir**: A’dan K’ye, oradan X’in üstünden çapraz geç, M’ye. Sonra C.',yol='A K X M C',yon='sag',ip='Çapraz yol K’den başlar, **ortadan** (X) geçer, karşı köşedeki M’ye varır.',ex='Çaprazdan önce sağ eldeydin, sonra **sol eldesin**. At iki yanını eşit çalıştırır.'),
  dict(b='**Orta çizgi**: A’dan dosdoğru C’ye. C’de sola dön ve izden E’ye in.',yol='A X C H E',yon='sol',ip='Orta çizgi A, X, C. C’ye bakarken solunda **H** var.',ex='Duvarsız düz gitmek en zorudur. Sırrı uzaktaki **C harfine** bakmak.')]),
 A('Trafik kuralları',
  T('Manejde yalnız değilsin. İki binici karşılaşınca **sol omuz sol omza** geçer; yolda sağdan gitmek gibi. Gidilen el değiştikçe bu, birinin içeri kaçması demektir.',**pst(iki=1,harf=0)),
  T('Hızlı olan izi alır, yavaşlayan **içeri** çekilir. Durup kolan sıkacaksan ortaya gel. Öndeki atla arana bir at boyu bırak: tekme mesafesi.',**pst(iki=1,harf=0)),
  T('İçeri girerken ya da çıkarken “**Kapı!**” diye seslen, cevabı bekle. Kapı önünden süratliyle geçen biri olabilir.',yeni=1,**sh(yer='manej',eyer=1,bin=1,topuk=6,t='“Kapı!”'))),
 tani('Manejde',
  q3('Karşıdan bir binici geliyor, ikiniz de izdesiniz. Sen **sağ eldesin**, duvar solunda. Ne olur?',pst(iki=1,harf=0),['Ben içeri alırım','O içeri çekilir','İkimiz de dururuz'],'Sol omuzlar karşılaşacak: o duvarda kalır, sen **sağa**, içeri alırsın.',['','O zaman sağ omuzlar karşılaşırdı.','Durmak arkadakileri de sıkıştırır.']),
  q3('Üzengin çözüldü, durman gerek. **Nerede** durursun?',pst(yol='A X C'),['Manejin ortasında','Olduğum yerde, izde','Kapının önünde'],'Orta, trafiğin olmadığı yer. Orada istediğin kadar **oyalanabilirsin**.',['','Arkandan süratliyle gelen var.','Giren çıkan sana çarpar.'])))
