"""İyi giyinmek, birinci yarı: ilk izlenim, duruş, kalıp, renk, kumaş, gömlek, ayakkabı, dolap. iyi-giyinmek.py kullanır.
Kaynaklar: Howlett ve ark. 2013 (274 kişi, yüzü kapalı model), giyimin giyene etkisi: 2012 deneyi, 2019 tekrarı, 2023 toplu inceleme; kalıp ölçüleri: Suitsupply, TM Lewin, John Lewis rehberleri."""
from ortak import *
F=FF('gy-')
STU=dict(zf=ob('fon',240,145,z=-9,c='#e9e3d8'),zz=ob('zemin',240,258,z=-8,c='#c9bca4'))
def ad(x,**k): return ob('gyadam',x,270,**dict(dict(boy=228,sakal=1),**k))
def yan(x,durus,**k): return ob('gyyan',x,262,**dict(dict(boy=222,durus=durus),**k))
def tek(t,**k): return dict(**STU,a=ad(240,ad=t,**k))
def iki(t1,p1,t2,p2): return dict(**STU,a=ad(135,ad=t1,**p1),b=ad(345,ad=t2,**p2))
def goz(**k): return dict(a=ob('gyboyun',240,145,**k))
def el(**k): return dict(a=ob('gyel',240,145,**k))
def kol(n): return dict(a=ob('gykolsiva',240,145,ad=n))
def isi(tip): return dict(a=ob('gyis',240,145,tip=tip))
def kum(tip,**k): return dict(zf=ob('fon',240,145,z=-9,c='#e9e3d8'),a=ob('gykumas',240,145,tip=tip,w=380,h=230,**k))
def sec(h,*tur): return dict(t='gysec',h=h,tur=[dict(b=q[0],d=0,ex=q[1],o=list(q[2:]),**({'yat':1} if q[2].get('ak') in('gyboyun','gyel') else {})) for q in tur])
def g(t,no=None,ak='gyadam',**k): return dict(dict(ak=ak,t=t,**({'no':no} if no else {})),**(dict(dict(sakal=1),**k) if ak=='gyadam' else k))
KOT='#2b3a55';GRI='#7f858d';LAC='#25334f';BYZ='#f3f1ea';SYH='#22242a';BEJ='#cdb48c';KHV='#6b452b';BRD='#6d2430'
JEAN=dict(ust='tisort',uc=BYZ,alt=KOT,dis='deri',dc='#4a2a24',ayak=KHV,at='bot')
CKT=dict(ust='gomlek',uc=BYZ,ac=1,ic=1,dis='ceket',dc=LAC,alt=GRI,ayak=KHV,at='klasik')
BOL=dict(ust='gomlek',uc=BYZ,ac=0,ic=1,dis='ceket',dc=LAC,alt=GRI,ayak=KHV,at='klasik',om=9,be=12,ko=16,bo=16,pg=3,pb=14)

# ───────── 1
ilk=D('ilk','Aynı adam, iki ceket',8,
 A('Kapıdan girdin',
  T('Bir odaya giriyorsun. Daha ağzını açmadın ama içeridekiler bir şey düşündü bile. O ilk fikri **kumaş, omuz çizgisi ve duruş** kuruyor.',**STU,a=ad(240,**CKT)),
  T('2013’te bir deneyde 274 kişiye aynı adamın fotoğrafları gösterildi. **Yüzü kapalıydı**. Bir karede hazır takım, bir karede ona dikilmiş takım vardı. Renk ve kumaş neredeyse aynıydı.',yeni=1,**iki('hazır',dict(BOL,om=4,be=6,ko=7,bo=6,pb=8,pg=1),'dikilmiş',CKT)),
  T('Üstüne oturan takımla adam **daha kendinden emin, daha başarılı** bulundu. Aynı adam, birkaç santimlik fark. Güvenilirlik puanı ise değişmedi: ceket seni dürüst göstermiyor.',yeni=1,**STU,a=cb(110,150,'özgüven','↑','#2f7d43',y=236),b=cb(240,140,'başarı','↑','#2f7d43',y=236),c=cb(370,70,'güven','aynı','#8a9aba',y=236)),
  T('Bu kurs marka öğretmeyecek. Sırayla: önce **kalıp**, sonra renk ve kumaş, sonra seni herkesten ayıran **tek parça**: kolye, yüzük, atkı. En son onu rahat taşımak.',yeni=1,a=kt(90,145,'kalıp',130,90,'#dfe6f2',z1=21),b=kt(240,145,'renk\nkumaş',130,90,'#fff1cc',z1=21),c=kt(390,145,'senin\nparçan',130,90,'#dcefdf',z1=21))),
 B('kartlar','Erkeksi görünüş neyden gelir?',
  ZZ('Omuz çizgisi','Göz önce omuza bakar. Dikişi kemiğe oturan bir ceket ya da kalın bir gömlek üst bedeni **toparlar**. Kas şart değil, çizgi şart.',**tek('',**CKT)),
  ZZ('Ağır kumaş','Deri, kot, yün, kalın triko. Bunlar **kendi biçimini korur**, vücuda yapışmaz. İnce ve parlak kumaş her kırışığı gösterir.',**tek('',**JEAN)),
  ZZ('Az parça','Bir zincir ya da bir yüzük akılda kalır. Beşi birden dükkân olur. **Eksiltmek**, eklemekten daha çok iş görür.',**tek('',ust='tisort',uc=SYH,alt=KOT,ayak=KHV,at='bot',kolye='gumus',km=1.8,kd=16)),
  ZZ('Rahatlık','Takıyla oynamayan, ceketi çekiştirmeyen adam. Tek bir erkeksi kalıp yok; **kendini unutabildiğin** kıyafet en iyi duranıdır.',**STU,a=yan(240,'dik'))),
 B('soru','Aklına takılanlar',
  ZZ('Giyinince gerçekten değişiyor muyum?','2012’de ünlü bir deney “önlük giyen daha dikkatli olur” dedi. 2019’daki büyük tekrar bunu **bulamadı**; sonraki çalışmalar daha umutlu. Kesin olan, başkalarının seni farklı gördüğü.',**tek('',**CKT)),
  ZZ('Çok para gerekir mi?','Omuzu oturan ikinci el ceket ve terziye verilen küçük bir ücret, oturmayan pahalı ceketi **yener**. Para önce ayakkabıya ve terziye.',**iki('ucuz, oturmuş',CKT,'pahalı, oturmamış',BOL))),
 sec('Hangisi daha iyi duruyor?',
  ('Aynı renk, aynı parçalar. Yalnız **kalıp** farklı.','Omuz dikişi kemikte, kol bilekte, paça ayakkabının üstünde bitiyor.',g('Ceket',**CKT),g('Ceket','Omuz kola sarkıyor, kol eli örtüyor. Ceket büyük bir kardeşten kalmış gibi.',**BOL)),
  ('Üç adam, akşam buluşması. Hangisinde göz **tek bir yere** gidiyor?','Sade üst, bir zincir. Göz nereye bakacağını biliyor.',g('Zincir',ust='tisort',uc=SYH,alt=KOT,ayak=KHV,at='bot',kolye='gumus',km=1.9,kd=16),g('Hepsi','Desen, şapka, gözlük, kolye. Dördü de “bana bak” diyor.',ust='gomlek',uc='#d0572d',desen=1,ac=2,alt='#c8372d',ayak=SYH,sapka='#3a2a22',gozluk=1,kolye='altin',km=2.6),g('Hiçbiri','Kusur yok ama akılda kalacak bir şey de yok.',ust='tisort',uc='#8b9097',alt=GRI,ayak='#8b9097',at='spor'))))

# ───────── 2
ayna=D('ayna','Önce duruş, sonra mezura',9,
 B('adim','Duvar sınaması',
  T('Ayakkabını çıkar, sırtını duvara ver. **Şimdi yap**, okurken değil. En güzel ceket bile düşük omuzda düşük durur.',**STU,a=yan(240,'kambur',ip=1)),
  ZZ('Topuk, kalça, sırt','Topukların duvardan bir karış önde. Kalça ve kürek kemiklerin duvara değsin.',**STU,a=yan(240,'dik',ip=1)),
  ZZ('Başın arkası','Çeneni **yere paralel** tut, başını geriye kaydır. Kırmızı çizgiye bak: kulak, omuz, kalça ve bilek **üst üste** gelsin. Başın değmiyorsa zorlama.',**STU,a=yan(240,'dik',ip=1)),
  ZZ('Omuzu bırak','Omuzlarını kulağına çek, nefes ver ve **bırak**. Göğsünü şişirme: şişirince bel çukurlaşır, ceketin arkası havalanır.',**STU,a=yan(140,'dik',ad='bırakılmış'),b=yan(350,'sis',ad='şişirilmiş')),
  ZZ('Öne bir adım','Duvardan ayrıl, aynı hâlde yürü. Yirmi saniye sonra bozulur; olağan. Günde birkaç kez hatırla, **kapıdan girerken** mutlaka.',**STU,a=yan(240,'dik')),giris=1),
 A('Mezurayla on dakika',
  T('Beden numarası markadan markaya değişir; senin ölçün değişmez. Bir terzi mezurası al, telefonuna **beş sayı** yaz. İnce bir tişörtle, dik dururken ölç.',a=kt(240,60,'boyun  38',300,40,'#fff'),b=kt(240,104,'omuz  46',300,40,'#fff'),c=kt(240,148,'göğüs  100',300,40,'#fff'),d=kt(240,192,'bel  84',300,40,'#fff'),e=kt(240,236,'kol  63',300,40,'#fff')),
  T('**Boyun**: âdemelmasının altından, araya iki parmak. Gömlek yakası ve kolye boyu bundan çıkar.',yeni=1,**goz(yaka='gomlek2',isaret='0,-104,boyun')),
  T('**Omuz**: arkadan, bir omuz kemiğinin çıkıntısından ötekine. Bunu tek başına ölçemezsin; oturan bir gömleğinin iki omuz dikişi arasını ölç, aynı sayıdır.',yeni=1,**STU,a=ad(240,ust='gomlek',uc='#a9c3dc',alt=KOT),b=ob('ok',206,84,x2=275,y2=84,iki=1,c=K,z=5)),
  T('**Göğüs** koltuk altının hizasından en geniş yer. **Bel** göbek hizası. **Kol** omuz kemiğinden bilek kemiğine. Göğsün yarısı ceket bedenindir: 100 santim, 50 beden.',yeni=1,**STU,a=ad(150,ust='tisort',uc=BYZ,alt=KOT),b=kt(350,95,'göğüs 100 cm',190,46,'#fff',z1=18),c=ok(350,122,350,168),d=kt(350,195,'50 beden',190,46,'#dcefdf',z1=18))),
 tani('Ölçü ne diyor?',
  q3('Göğsün 104, belin 88 santim. Ceket denemeye hangi bedenden başlarsın?',dict(a=kt(240,145,'göğüs 104',240,90,'#fff',z1=26)),['52','44','104'],'Göğsün yarısı: **52**. Oradan omuza bakıp bir aşağı bir yukarı denersin.',['','44 belin yarısı. Ceket göğüsten seçilir.','O, göğsünün tam çevresi.']),
  q3('Boyun çevren 40 santim. Yakası 38 yazan gömleği iliklersen ne olur?',goz(yaka='gomlek1',boyun=40),['Yaka boynu sıkar','Omuzdan düşer','Kol uzun gelir'],'Yaka boyundan bir iki santim **bol** olmalı: iki parmak girsin. Hep açık giyeceksen bu kadar önemli değil.',['','Omuz ayrı ölçü.','Kol da ayrı ölçü.'])))

# ───────── 3
kalip=D('kalip','Omuzdan al, gerisini terziye ver',10,
 A('Terzi Nuri’nin dükkânı',
  T('Çarşıda küçük bir terzi. Elinde sekiz yıl önce alınmış bir ceket. **Terzi Nuri** gözlüğünü indirdi: “Omuzuna bakayım. Omuz olduysa gerisi kolay.”',**STU,a=ad(150,**CKT),b=kisi(350,262,c='#5a5046',sac='#b8b4ac',biyik=1,t='Terzi Nuri')),
  T('Bir ceketin omzu **ayrı bir iskelettir**: vatka, astar, kol oyuğu. Onu söküp daraltmak ceketi yeniden dikmek demek. Çoğu ceket için parası da zahmeti de değmez.',yeni=1,**STU,a=ad(240,**CKT),b=ok(150,60,205,82,'burası',c=K)),
  T('Bel, kol boyu ve paça ise terzinin günlük işidir. Alırken sıra hep aynı: **önce omuz**, sonra boy, gerisini terziye bırak.',yeni=1,a=kt(125,145,'terzi yapmaz\nomuz\nceketin boyu',200,130,'#f6d9cf',z1=19),b=kt(355,145,'terzi yapar\nbel\nkol boyu\npaça',200,150,'#dcefdf',z1=19))),
 B('kartlar','Beş kontrol noktası',
  ZZ('Omuz','Dikiş, omuz kemiğinin **bittiği** yerde. Aşağı sarkıyorsa büyük, kemiğin içinde kalıyorsa küçük.',**iki('oturmuş',CKT,'büyük',dict(CKT,om=9))),
  ZZ('Bel','Tek düğmeyi ilikle. Düğmenin çevresinde **X** biçiminde kırışık çıkıyorsa dar. Yumruğun rahat giriyorsa bol.',**iki('oturmuş',dict(CKT,kapali=1),'dar',dict(CKT,kapali=1,be=-7))),
  ZZ('Kol','Ceketin kolu bilek kemiğinde biter. Altından **bir santim** kadar gömlek görünür.',**iki('oturmuş',CKT,'uzun',dict(CKT,ko=18))),
  ZZ('Boy','Kollarını sal. Ceket kalçanı **örtsün**, daha aşağı inmesin. Kısa ceket modası gelir geçer, bu ölçü kalır.',**iki('oturmuş',CKT,'uzun',dict(CKT,bo=26))),
  ZZ('Paça','Kumaş ayakkabının üstüne değip **bir kez** hafifçe kırılsın. Üç kat yığılıyorsa bacağın kısalır.',**iki('oturmuş',CKT,'yığılmış',dict(CKT,pb=15,pg=2)))),
 dict(t='gykalip',h='Ceketi sen seç',b='Askıda aynı ceket',tur=[
  dict(b='Omuzun 46, belin 84, kolun 62 santim. Bedeni **omuza** göre seç, sonra Nuri Usta’ya bel ve kol için santim söyle.',om=46,bel=84,kol=62,ex='Omuz 52’de oturdu, bel **daraldı**, kol **kısaldı**. Üçüncü bir ceket aramana gerek kalmadı.'),
  dict(b='Bu kez kardeşin: dar omuz, ince bel, kısa kol. Omuz 44, bel 78, kol 60.',om=44,bel=78,kol=60,ex='Aynı askı, başka beden, başka santimler. Yöntem **aynı**: omuz, bel, kol.')]),
 fms('Terzi mi, vazgeç mi?','Kabindesin. Her kusur için kararını ver.',[('t','Terziye gider'),('b','Askıya geri')],
  ('👖','Pantolonun paçası yerde','t','En ucuz ve en sık iş. Ayakkabını da götür, boy **onunla** ölçülür.','Kısaltmak kolay mı?'),
  ('🧥','Omuz dikişi iki parmak aşağıda','b','Omuz sökülmez. Bir beden küçüğünü dene.','Ceketin iskeleti neresiydi?'),
  ('🧥','Bel çuval gibi, omuz tam','t','Arka dikişten alınır. Birkaç santim **sorun olmaz**.','Omuz tamamsa?'),
  ('👔','Gömleğin yakası boynuna dar','b','Yaka genişletilmez; düğme bir santim kaydırılabilir, o kadar.','Kumaş nereden gelecek?'),
  ('🧥','Kolu üç santim uzun','t','Kısaltılır. Kol ağzında çalışan düğme varsa iş **zorlaşır**, önce sor.','Bilek kemiğini hatırla.')),tag='Yap')

# ───────── 4
renk=D('renk','Üç renk yeter',8,
 A('Sakin zemin, tek ses',
  T('Dolabının büyük bölümü birbirine karışmayan **sakin** renklerden olsun: lacivert, gri, beyaz, bej, haki, kahve. Bunlar her sabah birbirleriyle anlaşır.',**{f'k{i}':ob('kutu',60+i*72,145,w=64,h=110,t='',c=c) for i,c in enumerate([LAC,GRI,BYZ,BEJ,'#6b7350',KHV])}),
  T('Canlı renk yasak değil; **bir parçada** kullan. Kırmızı kazak giydiysen pantolon sussun. İki canlı renk yan yana gelince ikisi de zayıflar.',yeni=1,**iki('bir ses',dict(ust='kazak',uc='#d0312d',alt=KOT,ayak=KHV),'iki ses',dict(ust='kazak',uc='#d0312d',alt='#f0bd23',ayak=KHV))),
  T('İkinci kural **koyuluk farkı**: üst ile alt birbirinden açıkça ayrılsın. Siyah kazak, lacivert pantolon loş ışıkta tek leke olur. Beyaz üst, koyu alt hiç yanılmaz.',yeni=1,**iki('ayrılıyor',dict(ust='kazak',uc=BYZ,alt=LAC,ayak=KHV),'karışıyor',dict(ust='kazak',uc=SYH,alt=LAC,ayak=KHV))),
  T('Üçüncüsü: **deri deriyle** konuşur. Kahve ayakkabıya kahve kemer, siyaha siyah. Saat kayışın da deriyse o da katılır. Tonların aynı olması gerekmez, ailesi aynı olsun.',yeni=1,**iki('aynı aile',dict(ust='gomlek',uc=BYZ,ic=1,alt=GRI,ayak=KHV,kemer='#7a5232'),'ayrı',dict(ust='gomlek',uc=BYZ,ic=1,alt=GRI,ayak=KHV,kemer=SYH)))),
 dict(t='gyrenk',h='Elindekine göre seç',b='Renk',tur=[
  dict(b='Doğum gününde sana **kırmızı kazak** aldılar, bu akşam giyeceksin. Pantolon ve ayakkabıyı seç.',sabit=dict(ust='kirmizi'),ex='Kazak konuştu, gerisi dinledi. Hediye de **görünmüş** oldu.'),
  dict(b='Bej bir chino’n var. Üstüne ve ayağına ne gelsin?',sabit=dict(alt='bej'),ust='tisort',ex='Bej orta açıktır: üstün ya **çok açık** ya da **koyu** olması gerekiyordu.'),
  dict(b='Ayağında **kahve bot**. İş çıkışı doğruca konsere gideceksin.',sabit=dict(ayak='kahve'),ust='gomlek',ex='Kahve bot kot, gri ve bejle barışır. **Siyah** pantolonun altında ise kopuk durur.')]),
 B('soru','Renk üstüne söylenenler',
  ZZ('Tenime göre renk var mı?','“Sen kış tipisin” gibi sınıfların sağlam bir dayanağı yok. Kendi sınaman daha iyi: iki tişörtü sırayla yüzüne tut, pencere önünde fotoğraf çek. Hangisinde **yüzün** görünüyor?',**iki('',dict(ust='kazak',uc=BRD,alt=KOT),'',dict(ust='kazak',uc=BEJ,alt=KOT))),
  ZZ('Siyah herkese yakışır mı?','Siyah şık ve kolaydır ama gündüz güneşinde **toz ve solgunluk** gösterir. Gündüz için lacivert, akşam için siyah iyi bir alışkanlık.',**iki('gündüz',dict(ust='gomlek',uc=LAC,alt=BEJ,ayak=KHV),'akşam',dict(ust='gomlek',uc=SYH,ac=2,alt=GRI,ayak=SYH,kolye='gumus',km=1.2)))))

# ───────── 5
kumas=D('kumas','Parmak ucunla alışveriş',8,
 B('kartlar','Altı kumaşı tanı',
  ZZ('Pamuk','Nefes alır, yıkanır, her mevsim. Tişörtü **ışığa tut**: arkası görünüyorsa iki yıkamada yamulur.',i='tişört, gömlek',**kum('pamuk')),
  ZZ('Keten','Kalınlı inceli iplik, hava geçirir. **Kırışır**, kırışması ayıp değil. Yaz akşamının kumaşı.',i='yaz gömleği',**kum('keten')),
  ZZ('Yün','Sıcak tutar, koku tutmaz, buruşuğu askıda **kendi açılır**. Kaliteli takımın ve kabanın kumaşı. Kışlık sanılır, incesi yazın da giyilir.',i='takım, kaban',**kum('yun')),
  ZZ('Kot','Pamuğun çapraz ve sık dokunmuşu. Koyu, yırtıksız ve düz kot **ceketin altına** bile gider.',i='pantolon, ceket',**kum('kot')),
  ZZ('Deri','Yıllarca kullanılır, bedenine göre yumuşar. Ucuz “suni deri” birkaç yılda **pul pul** dökülür. Emin değilsen ikinci el gerçek deri ara.',i='ceket, bot, kemer',**kum('deri')),
  ZZ('Triko','Kalın örgü omuza ağırlık verir. **Katla**, asma: askı omuzda iki tümsek bırakır.',i='kazak',**kum('triko'))),
 B('adim','Kabine girmeden dört hareket',
  T('Elini bir gömleğin üstüne koydun. Etiketi okumadan önce **dört şey** yap. Bir dakika sürer.',**kum('pamuk')),
  ZZ('Buruştur','Kumaşı avucunda beş saniye sık, bırak. Keten dışında, kâğıt gibi buruşuk **kalıyorsa** bütün gün öyle gezersin.',**kum('pamuk',el='sik')),
  ZZ('Işığa tut','Beyaz tişörtte elini arkasından görüyorsan çok ince. Koyu renkte **dikiş yerlerine** bak: iplik geriliyor mu?',**kum('pamuk',el='isik')),
  ZZ('İçini çevir','Dikişin düzgünlüğü içeride belli olur. Sarkan iplik, yarım kalmış dikiş, eğri desen: **geri as**.',**kum('kot',el='ic')),
  ZZ('Etiketi oku','İçerik yüzdesine bak. Bir iki parça **elastan** rahatlık verir. Yalnız polyester gömlek terletir ve kokuyu tutar.',a=ob('belge',240,145,w=230,h=220,t='%98 pamuk\n%2 elastan\n30 °C',z1=24)),giris=1),
 tani('Hangi kumaş?',
  q3('Ağustos, sahilde düğün. Terlemeden şık durmak istiyorsun.',dict(a=ob('gykumas',130,145,tip='keten',w=190,h=170,ad='1'),b=ob('gykumas',350,145,tip='yun',w=190,h=170,ad='2')),['Keten gömlek','Polyester gömlek','Kalın yün ceket'],'Keten **hava geçirir**. Kırışacak, bırak kırışsın; yazın dili o.',['','Yıkaması kolaydır ama içinde sera olur.','İnce yün olurdu, kalını olmaz.']),
  q3('Yün kabanın dolapta buruştu, bir saat sonra çıkacaksın.',kum('yun'),['Buharlı banyoda askıya asarım','Çamaşır makinesinde yıkarım','Kuru kuruya en sıcak ütü'],'Yün lifi buharda **gevşer** ve kendi hâline döner. Makine onu keçeleştirir.',['','Bir beden küçük çıkar, geri dönüşü yok.','Parlak ütü izi kalır.'])))
