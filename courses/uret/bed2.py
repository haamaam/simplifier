"""Beden dili, ikinci yarı: duruş, göz, eller, tokalaşma, ses, ağır durmak, mesafe, kültür, ilgi, grup, görüşme, davet.
Kaynaklar: Körner ve ark. 2022 (güç duruşu), Binetti 2016 (3,3 saniye), Chaplin 2000 (tokalaşma, 112 kişi), Sorokowska 2017 (42 ülkede mesafe), Hall 2014 (flört, 52 çift), Savitsky ve Gilovich 2003 (gerginlik göründüğünden az belli), Daily Sabah ve Cultural Atlas (Türkiye'de jestler)."""
from bed1 import *

# ───────── 7
durus=D('durus','Durmayı öğrenmek',8,
 A('Süper kahraman pozu',
  T('Bundan sonra **senin** bedenin. 2010’da bir araştırma dedi ki: iki dakika eller belde dur, hormonların değişir, cesur olursun. Milyonlar tuvalette poz verdi.',**bir(**SEN,kol='bel',ayak='genis',ifade='gulumse')),
  T('Sonra deneyler tekrarlandı. **Hormon** etkisi çıkmadı. Kalan şu: dik duran kendini biraz daha **güçlü hissettiğini** söylüyor.',yeni=1,**STU,a=ob('kutu',130,130,w=200,h=90,t='hormon: yok',c='#f3d9d2',z1=20),b=ob('kutu',350,130,w=200,h=90,t='his: küçük, var',c='#d8ead9',z1=20)),
  T('Çalışmaların çoğu dik duranı **çökük duranla** karşılaştırdı. Yani kazanç kahraman pozunda değil, belki yalnızca **çökmemekte**.',yeni=1,**iki(dict(SEN,omuz=-1,one=1,kol='onde',ayak='dar',ifade='yorgun',t='çökük'),dict(SEN,kol='yan',ifade='gulumse',t='kendi hâlinde')))),
 B('adim','Aynanın karşısında',
  T('**Şimdi ayağa kalk**, aynanın karşısına geç. Beş hareket, yirmi saniye. Acele etme, her birinde bir nefes al.',**bir(**SEN,omuz=-.8,one=.8,kol='yan',ayak='dar')),
  ZZ('Ayaklar','Kalçanın **altına** getir. Ağırlık iki tabanda eşit. Bir öne bir arkaya sallan, ortada dur.',**bir(**SEN,omuz=-.8,one=.8,ayak='acik')),
  ZZ('Tepe','Başının tepesinden bir **ip** çekiyor say. Boyun uzar, göğüs kendiliğinden açılır.',**bir(**SEN,omuz=-.4,one=.2)),
  ZZ('Omuz','Kulağına kadar **çek**, bir an tut, nefes verip bırak. Düştüğü yer doğru yerdir.',**bir(**SEN,omuz=1,one=0)),
  ZZ('Çene','Yere **paralel**. Telefon boynunu bükmüştür; ensen duvara değsin ister gibi geri al.',**bir(**SEN,omuz=0,one=0)),
  ZZ('Eller','Yanda, gevşek. Fazla uzun gelir; o his yalnız **sende**. On saniye hiç kıpırdamadan dur.',**bir(**SEN,ifade='gulumse')),giris=1),
 dict(t='bdedur',h='Kapıdan girmeden',b='Duruşunu kur',tur=[
  dict(b='Otobüste bir saat **telefona** eğildin. Dört ayarı düzelt, içeri öyle gir.',f=[2,2,2,7],hed=[10,10,10,12],ex='Kimse fark etmez, ama **sen** rahat nefes alırsın; ses de oradan çıkar.'),
  dict(b='Bu kez gerginlikten **asker** gibi kasıldın: omuz kulakta, çene havada.',f=[18,18,18,18],hed=[10,10,10,12],ceket='#25334f',ust='#f3f1ea',elx='Eller belde bu kapıda **meydan okuma** gibi durur. Yana bırak.',ex='Dik durmak **kasılmak** değildir. Fazlası da çökmek kadar göze batar.')]),
 sec('Hangisi rahat ve dik?',
  ('Üçü de kahve sırasında. Hangisi **kendi yerinde** duruyor?','Ayak kalça altında, omuz serbest, eller **işsiz**. Dikkat çekmiyor, zaten istenen de bu.',g('Ortada',ifade='gulumse'),g('Kapanmış','Baş önde, omuz düşük: **telefon boynu**.',omuz=-1,one=1,kol='onde',ayak='dar'),g('Şişinmiş','Geniş bacak, belde eller: sıradakinin **yerini** de almış.',kol='bel',ayak='genis',omuz=.8,by=.6))))

# ───────── 8
goz=D('goz','Üç saniyelik bakış',7,
 A('Bir müzede ölçtüler',
  T('Londra Bilim Müzesi’nde 498 ziyaretçiye, gözlerinin içine bakan insan **videoları** izlettiler. “Rahatsız olunca düğmeye bas” dediler.',**yuz(ifade='notr',sakal=1)),
  T('Rahat bulunan süre ortalama **3,3 saniye** çıktı. Çoğu kişi iki ile beş saniye arasını seçti. Kimse bir saniyeden kısasını istemedi.',yeni=1,**STU,a=cb(110,20,'çok kısa','1 sn'),b=cb(240,130,'rahat','2–5 sn',c='#2f7d43'),c=cb(370,34,'uzun','9 sn')),
  T('Günlük kural: gözüne bak, bir cümlenin sonuna kadar **kal**, sonra yana ya da eline kay, geri dön. Dinlerken daha çok, konuşurken daha az bakılır.',yeni=1,**iki(dict(SEN,bx=.9,t='sen'),dict(DEF,kol='anlat',bx=-.9)))),
 dict(t='bdegoz',h='Dinlerken bak',b='Yarım dakikalık sohbet',tur=[dict(b='Defne sana gününü anlatıyor. **Üç dört saniye** bak, bir iki saniye bırak, geri dön. Sayacı sesli sayabilirsin.',sure=30,kad=1,ex='Gerçek sohbette saymazsın: **cümle sonları** sayacın olur. O bir cümle bitirir, sen kayar ve dönersin.')]),
 B('kartlar','Zor geliyorsa',
  ZZ('Kaşların arası','Gözüne bakmak ağırsa **iki kaşının arasına** bak. Bir metreden kimse farkı anlayamaz.',**yuz(ifade='gulumse',isaret='120,-104,buraya,2,-18')),
  ZZ('Yana, aşağı değil','Kayarken **yana** kay. Hep yere inen göz çekingen, saate inen göz sıkılmış görünür.',**yuz(ifade='gulumse',bx=.9)),
  ZZ('Yan yana dur','Yürürken ya da araba sürerken bakış yükü **kalkar**. Zor konuşmalar bu yüzden yolda daha kolaydır.',**iki(dict(SEN,kol='cep',bx=.7),dict(KER,kol='cep',bx=.4))),
  ZZ('Herkes istemez','Bazı insanlara göz teması **ağır** gelir, dinlemediklerini göstermez. Otizmli kişilerin çoğu böyle anlatır. Zorlama.',**iki(dict(SEN,kol='acik'),dict(YAS,bx=.9,by=.6)))),
 tani('Masada',
  q3('Üç kişilik masadasın. Hep **Kerem’e** bakarak anlatıyorsun. Üçüncü kişi ne yapar?',uc(dict(KER,ifade='gulumse',t='Kerem'),dict(SEN,kol='anlat',bx=-.9,t='sen'),dict(DEF,ifade='notr',kol='onde',t='üçüncü')),['Sohbetten kopar','Daha çok ilgilenir','Bir şey fark etmez'],'Bakış, **söz hakkı** dağıtır. Her cümleyi başka birine bitir.',['','Bakılmayan kişi kendini konuk sayar.','Fark eder; telefonuna uzandığında görürsün.']),
  q3('Karşındaki sana bakıp susuyor, gözü bir yukarı bir sana gidiyor. En olası?',yuz(ifade='dusun',kad=1),['Cevabı düşünüyor','Bir yalan uyduruyor','Senden sıkıldı'],'Zor soruda göz **boş bir yere** kaçar, yüz insanın dikkatini çeler. “Yukarı bakan yalan söyler” kuralı deneylerde tutmadı.',['','Bu inanış sınandı, **tutmadı**.','Sıkılan sana dönüp durmaz.'])))

# ───────── 9
eller=D('el','Ellerini ne yapacaksın?',7,
 A('Boş duran iki el',
  T('Konuşurken herkes elini kullanır; doğuştan görmeyenler bile. El, sözü **kolaylaştırır**. Cebe hapsedersen anlatman da ağırlaşır.',**iki(dict(SEN,kol='cep',ifade='sikik',t='hapis'),dict(SEN,kol='anlat',ifade='gulumse',t='serbest'))),
  T('Güzel jest **bir şey çizer**: büyüklük, yön, sıra, iki seçenek. Bel ile omuz arasında kalır, işi bitince durur.',yeni=1,**bir(**SEN,kol='acik',ifade='gulumse',t='bel ile omuz arası')),
  T('Göze batan, sözle ilgisi olmayan harekettir: kalem tıklatmak, yüzük çevirmek, kolyeyi **çekiştirmek**. Taktığın takıyı takıldığı yerde bırak.',yeni=1,**bir(**SEN,kol='kravat',elT=1,ifade='sikik'))),
 sec('Hangi el uyar?',
  ('Evine gelen konuğa içeriyi **gösteriyorsun**. Hangi el?','Açık avuç **sunar**: “buyurun”.',g('Açık avuç',kol='acik',ifade='gulumse'),g('Uzanan parmak','Parmak yüze doğru gidince **suçlama** gibi okunur.',kol='isaret'),g('Cepte eller','Yolu kimse **göremez**.',kol='cep')),
  ('Müdürü dinliyorsun, sıra sana gelecek. Ellerin **nerede** beklesin?','Parmak uçları değer, arası boş: **toparlanmış** ama sakin.',g('Göbek üstünde',kol='cati'),g('Yakasında','Çekiştirdikçe herkes **yakana** bakar.',kol='kravat',elT=1,ifade='sikik'),g('Ensesinde','Bir şey unutmuş gibi duruyor.',kol='ense',ifade='sikik')),
  ('Ayakta sohbet, elinde **bardak**. Hangisi rahat?','Bardak bel ile göğüs arasında, öbür el **boş**: tokalaşmaya hazır.',g('Bir elde',kol='bardak',ifade='gulumse'),g('Göğse kilitli','Bardağı kalkan gibi tutmuş, öbür el de **dolu**.',kol='bardak',sol='kalp',omuz=.8,ifade='sikik'))),
 B('adim','Bir dakikalık prova',
  T('**Şimdi yap:** dün başına gelen bir şeyi aynaya anlat. Üç kez, her seferinde ellerin başka bir işi var.',**bir(**SEN,kol='yan',t='sen')),
  ZZ('Eller arkada','Baştan sona **hiç** kullanma. Sesin düzleşir, sözcük aradığını fark edersin.',**bir(**SEN,kol='arka',ifade='sikik')),
  ZZ('Eller serbest','Düşünme, bırak. **Neyi çizdiklerine** bak: yön mü, büyüklük mü, sıra mı?',**bir(**SEN,kol='anlat',ifade='gulumse')),
  ZZ('Eller yarıda','Yalnız **üç** cümlede kullan, kalanında göbeğinin üstünde dursunlar. En sakin görünen bu.',**bir(**SEN,kol='cati',ifade='gulumse')),giris=1))

# ───────── 10
tok=D('tokalas','Tokalaşmak',7,
 A('İki saniyelik tanışma',
  T('Tokalaşma bedenin **dokunarak** konuştuğu tek resmî an. 112 kişilik bir araştırmada eli dolgun kavrayanlar daha dışa dönük çıktı, ilk izlenimleri de **daha iyiydi**.',**tk('iyi')),
  F('Güç yarışı değil. Dört şey yeter: avuç avuca **tam** otursun, bilek dik dursun, iki üç kez salla, bırak.','tokala'),
  T('Eller buluşurken **gözüne** bak ve adını söyle. Çoğu kişi eline bakar; aradaki fark hemen hissedilir.',yeni=1,**iki(dict(SEN,sag='acik',bx=.9,ifade='gulumse'),dict(YAS,sol='acik',bx=-.9,ifade='gulumse')))),
 sec('Üç el',
  ('Hangisi **iyi** bir tokalaşma?','Avuç avuca oturmuş, parmaklar **sarmış**, bilek dik.',g('Tam oturmuş',ak='bdetok',ad='iyi'),g('Parmak ucu','Avuç hiç değmiyor: “**ölü balık**”.',ak='bdetok',ad='gevsek'),g('Mengene','Karşındaki yüzünü buruşturdu. Güç değil, **kabalık**.',ak='bdetok',ad='ezen')),
  ('Biri elini **üstten** bastırarak uzattı. Hangisi o?','Avuç yere bakıyor. Bilerek de olabilir, alışkanlık da. Sen bileğini **dik** tut, geç.',g('Avuç aşağı',ak='bdetok',ad='ust'),g('Avuçlar dik','Bunda iki el **eşit**.',ak='bdetok',ad='iyi'))),
 B('soru','Peki ya şöyle olursa?',
  T('Kerem’in davetinde on kişiyle tanışacaksın. Dört **ters durum**; dokun, çıkışını gör.',**uc(dict(KER,ifade='gulumse'),dict(SEN,kol='onde',t='sen'),dict(DEF,ifade='gulumse'))),
  ZZ('Elini uzatmadı?','Kimi dini sebeple, kimi hastalıktan çekinir. Israr etme: elini **kalbine** götür, hafifçe eğil. Türkiye’de herkes anlar.',**iki(dict(SEN,kol='kalp',ifade='gulumse',t='sen'),dict(DEF,ifade='gulumse'))),
  ZZ('Elin terliyse?','Kapıda soğuk bardağı **sol** elinde tut, sağ kuru kalsın. Son anda pantolonunun yanına bir kez sür, fazlası görünür.',**bir(**SEN,kol='bardak',ifade='sikik')),
  ZZ('Elin havada kaldıysa?','Görmedi, bu kadar. Gülümse, elini **yumuşakça** indir, “merhaba” de. Hızla geri çekmek daha çok göze batar.',**iki(dict(SEN,sag='acik',ifade='gulumse',t='sen'),dict(KER,bx=.9))),
  ZZ('Büyük biriyse?','Çoğu ailede **o** uzatır, sen karşılık verirsin. El öpmek evden eve değişir; öndekine bak.',**iki(dict(SEN,ifade='gulumse',t='sen'),dict(YAS,sol='acik',ifade='gulumse'))),giris=1),
 dict(t='order',q='Tanışmayı sırala',items=['Göz göze gel, gülümse','Elini uzat','Avucunu tam oturt','Adını söyle, iki kez salla','Bırak, bir adım geri dur'],ex='Hepsi **üç saniye**. Son adımı unutma: elini bırakmadan konuşan, karşısındakini rehin alır.'))

# ───────── 11
ses=D('ses','Ses ve sessizlik',8,
 A('Konuşan bir bedendir',
  T('Ses de bedenden çıkar. Gerginken **nefes** yukarı kaçar: ses incelir, hız artar, cümle sonları yutulur.',**bir(**SEN,omuz=1,ifade='sikik',kol='onde',t='nefes göğüste')),
  T('Sesini zorla kalınlaştırma, hemen anlaşılır. Omzunu bırak, **karnına** nefes al. Ses kendi yerine iner.',yeni=1,**bir(**SEN,kol='kalp',ifade='gulumse',t='nefes karında')),
  T('En ucuz araç **durak**. Önemli sözden sonra bir nefes sus. Sana bir ömür gelir, dinleyene bir virgül.',yeni=1,**iki(dict(SEN,ifade='sikik',kol='cati',t='1 saniye'),dict(DEF,ifade='gulumse',kol='cene')))),
 dict(t='bdeses',h='Nerede susarsın?',b='Durakları koy',tur=[
  dict(b='Kendini tanıtıyorsun. **İki** yerde dur: selamdan sonra ve kaç yıl olduğunu söyleyince.',soz=['Merhaba','ben bu işi','on yıldır yapıyorum','çünkü seviyorum'],es=[0,2],ip='Dur dediğimiz yer **düşüncenin bittiği** yer: “Merhaba” ve “on yıldır yapıyorum”.',ex='İlk durak insanların sana **dönmesi** için, ikincisi “on yıl” duyulsun diye.'),
  dict(b='Cumartesi için **kadeh** provası. Bir cümle bitiyor, bir de **şakadan önce** nefes gerekiyor.',soz=['Kerem’i','sekiz yıldır tanırım','bir kez bile','geç kalmadı','bu akşam hariç'],es=[1,3],ip='Şaka son parçada. Onun **hemen öncesinde** ve ilk cümlenin sonunda dur.',ex='Durak **bekletir**, son söz güldürür. Arkasından gülmeyi de bekle, üstüne konuşma.'),
  dict(b='Bir iş için **fiyat** söylüyorsun. Çoğu kişi rakamı söyler, korkup hemen açıklamaya geçer.',soz=['Bu işin fiyatı','kırk bin lira','montaj buna dahil','siz ne dersiniz'],es=[1,2],ip='Rakamdan sonra **sus**. Bir de sorudan önce.',ex='Rakamdan sonra konuşan, kendi fiyatını **indirmeye** başlar. Söyle ve sus.')]),
 A('Sandığın kadar görünmüyor',
  T('Kalbin gümbür gümbür, elin buz. “Herkes görüyor” diye düşünürsün. Deneyde konuşmacılar gerginliğine yüksek not verdi, **dinleyenler daha düşük**.',**STU,a=cb(150,130,'sen','çok gergin',c='#b85a00'),b=cb(330,82,'dinleyen','biraz')),
  T('Dahası var: bunu **önceden bilenler** daha iyi konuştu. Yani az önce okuduğun cümle bile perşembe işine yarar.',yeni=1,**bir(**SEN,kol='anlat',ifade='gulumse'))),
 tani('Konuşurken',
  q3('Sunumda ne diyeceğini **unuttun**. En iyisi?',bir(**SEN,ifade='dusun',kol='cati',t='sen'),['Susup notuma bakarım','“Eee” ile doldururum','Çok gergin olduğumu söylerim'],'Üç saniyelik sessizlik dışarıdan **düşünceli** görünür. Sen dışında kimse unuttuğunu bilmiyor.',['','Dolgu sesi unuttuğunu **duyurur**.','Dinleyen fark etmemişti, artık arar.']),
  q3('Cümlelerinin sonu **yutuluyor**, “efendim?” diyorlar. Neyi değiştirirsin?',iki(dict(SEN,omuz=.8,ifade='sikik',t='sen'),dict(DEF,bas=10,ifade='saskin')),['Önce nefes alırım','Baştan sona bağırırım','Daha hızlı konuşurum'],'Nefes cümlenin **sonuna** yetmiyordu. Kısa cümle, sonra nefes.',['','Bağıran da nefessiz kalır.','Hız nefesi daha da **erken** bitirir.'])))

# ───────── 12
agir=D('agir','Ağır durmak',8,
 A('Az hareket, tam hareket',
  T('Bazıları odaya girer, bağırmaz, şişinmez ama **yeri** vardır. Defne’nin açıklaması: “Hareketleri az ve **tam**. Yarım bırakmıyor, acele etmiyor.”',**bir(sakal=1,ceket='#25334f',ust='#f3f1ea',ifade='gulumse',kol='tekcep')),
  T('Aynı kişi, aynı ceket. Solda her saniye bir şey oluyor: ayak, yaka, saat. Sağda hiçbir şey. **Göz sağda dinlenir.**',yeni=1,**iki(dict(sakal=1,ceket='#25334f',ust='#f3f1ea',kol='kravat',elT=1,ayakT=1,sal=1,bx=.8,ifade='sikik',t='kıpır kıpır'),dict(sakal=1,ceket='#25334f',ust='#f3f1ea',kol='tekcep',ifade='gulumse',t='sakin'))),
  T('Erkeksi duruş diye satılan geniş bacak, şişik göğüs, sıkılı çene ters teper: **kendini kanıtlamaya** çalışan biri görünür. Sakinlik kanıt istemez.',yeni=1,**iki(dict(sakal=1,kol='bel',ayak='genis',omuz=1,by=.6,ifade='kizgin',t='kanıtlıyor'),dict(sakal=1,kol='yan',ifade='gulumse',t='duruyor')))),
 B('kartlar','Beş alışkanlık',
  ZZ('Yavaşla','Yürürken, otururken, bardağa uzanırken **beşte bir** yavaş ol. Fazlası tiyatro gibi durur.',i='1',**bir(sakal=1,ceket='#25334f',ust='#f3f1ea',kol='bardak')),
  ZZ('Önce dön, sonra konuş','Seslenene yalnız kafanı değil, **omuzlarını** da çevir. Karşındaki tüm ilgini aldığını hisseder.',i='2',**iki(dict(SEN,ifade='gulumse',bx=.8),dict(KER,kol='acik',ifade='gulumse'))),
  ZZ('Sözü bitirt','Cümlesi bitsin, **bir nefes** bekle, sonra gir. Söz kesmeyen kişi sessizken de duyulur.',i='3',**iki(dict(SEN,kol='cene',ifade='gulumse'),dict(DEF,kol='anlat'))),
  ZZ('Eşyayla oynama','Kolye, yüzük, saat **durdukça** güzeldir. Çevirdikçe huzursuzluk olur.',i='4',**bir(sakal=1,kol='bilek',elT=1,ifade='sikik')),
  ZZ('Yerin kadar','Kolun koltuğun kendi yarısında, dizin **kendi hizanda**. Rahatlık başkasının yerinden çalınmaz.',i='5',**bir(sakal=1,ifade='gulumse',kol='tekcep'))),
 kk2('Defne’nin konuğu','Fuayeye giriş',
  dict(z='Salı, 22.10',b='Defne’nin oyunu bitti. Fuayede otuz kişi, müzik, herkes ikili üçlü. Kapıdasın.',a=dict(**STU,g1=P(100,**SEN,kol='cep',t='sen'),g2=P(270,**KER,kol='anlat'),g3=P(390,**YAS,kol='bardak')),o=[['Eşikte durur, içeri bakarım','İki saniye durdun, **kimin nerede** olduğunu gördün. Dışarıdan sakin görünüyorsun; içeride yolunu seçtin.'],['Başım önde, köşeye yürürüm','Kimseyi görmedin, bir sehpaya çarptın. Köşede telefon seni **bekliyordu**.']]),
  dict(z='22.12',b='Defne uzaktan el salladı ama birine laf anlatıyor.',a=dict(**STU,h1=P(100,**SEN,ifade='gulumse',t='sen'),h2=P(360,**DEF,kol='dur',ifade='gulumse',t='Defne')),o=[['Selam verir, yavaşça yanına giderim','Yaklaşırken sözünü **bitirdi**. Seni yanındakine tanıttı; ilk kapı açıldı.'],['Uzaktan bağırırım','Fuaye sana döndü, Defne’nin lafı **yarım** kaldı. Kötü değil, ama telaşlı bir giriş.']]),
  dict(z='22.15',b='Defne kulise gitti. Elin boş, tanıdık yok. Kolun kendiliğinden kolyene, saatine gidiyor.',a=dict(**STU,i1=P(240,**SEN,kol='kravat',elT=1,ifade='sikik',t='sen')),o=[['Bir bardak alır, pencereye geçerim','Elinin **işi** var, sırtın duvara dönük, herkesi görüyorsun. Beş dakika sonra yanına biri geldi.','son','Yerini buldun'],['Telefonumu çıkarırım','Telefon “**meşgulüm**” der. Yarım saat kimse gelmedi; suç kimsede değil.','son','Ekranın arkasında']]),
  ex='Ağır durmak, **acele etmemektir**: eşikte iki saniye, yürüyüşte bir nefes, elde tek bir iş.'))
