"""Türk İşaret Dili (TİD), birinci yarı: ilk işaretler, seslenme, selam, harfler, ad. tid-isaret-dili.py kullanır.
İşaretlerin tamamı MEB Türk İşaret Dili Sözlüğü'nden (tarif ve resim birlikte okundu; TDK'nin eski sitesindeki harf dosyaları, arşiv kopyası 2019). Çizimler kendi çizimimiz.
Dil bilgisi: Makaroğlu 2012 (kaş hareketleri), Gökgöz 2009 ve 2011, Dikyuva ve ark. 2015'ten aktarılanlar: özne nesne yüklem, olumsuz sonda, evet/hayır sorusunda kaş kalkar, ne sorusunda iner.
Kaynaksız, genel bilgi: soru sözcüğünün sonda durması, dudak okumanın eksikliği, çevirmen varken kişiye bakmak."""
from ortak import *
def tk(*c,**k): return dict(zf=ob('tidk',240,145,**dict(dict(c=list(c),t='',yaw=0,ayna=0,kisi='',yz=''),**k)))
def iki(a,b):
  f=lambda x,q: ob('tidk',x,145,gen=236,**dict(dict(c=[],t='',yaw=0,ayna=0,kisi='',yz='',fon='#d8e2ea'),**q))
  return dict(zz=ob('fon',240,145,z=-9,c='#f3f1ea'),b1=f(120,a),b2=f(360,b))
def deste(*l,**k): return dict(t='tiddeste',l=[dict(ad=a,b=b) for a,b in l],**k)
def oku(h,*t): return dict(t='tidtani',h=h,tur=[dict(dict(b=b,c=c,o=o,ex=ex),**(x[0] if x else {})) for b,c,o,ex,*x in t])
def harf(h,*t): return dict(t='tidharf',h=h,tur=[dict(b=b,s=s,faz=f,ex=ex) for b,s,f,ex in t])
def yap(h,*t): return dict(t='tidkur',h=h,tur=list(t))
def cumle(h,*t): return dict(t='tidcumle',h=h,tur=[dict(dict(b=b,kel=k.split(),yz=y,ex=ex),**(x[0] if x else {})) for b,k,y,ex,*x in t])
def ayna(b,*l): return dict(t='tidayna',h='Aynada dene',b=b,l=list(l))
SEN=dict(t='sen');EL=dict(kisi='elif',t='Elif')

# ───────── 1
ilk=D('ilk','Pazartesi gelen arkadaş',7,
 A('Elif sağır',
  T('Pazartesi yanındaki masaya **Elif** oturacak. Elif sağır; Türk İşaret Dili konuşuyor. Kısaca **TİD**. İki haftan var: selam verecek, adını soracak, çay ısmarlayacak kadar öğreneceksin.',**tk('merhaba',kisi='elif',t='Elif')),
  T('TİD, Türkçenin ele dökülmüşü değil. **Kendi söz dizimi** olan ayrı bir dil. Dünyada tek bir işaret dili de yok; Alman ya da Amerikalı bir sağır başka işaretler kullanır.',yeni=1,**iki(dict(c=['ev'],t='ev'),dict(c=['su'],t='su'))),
  T('Nasıl anmalı? Birçok kişi kendine doğrudan **sağır** der ve bunu bir topluluğun adı sayar. Resmî yazılarda “işitme engelli” geçer. Emin değilsen kişinin kendi sözünü kullan.',yeni=1,**tk('sagir',kisi='elif',t='sağır: ağız, sonra kulak'))),
 B('adim','Bir işaretin dört parçası',
  T('“Su” işaretini parçalayalım. Bundan sonra her işarete **bu dört gözle** bakacaksın.',**tk('su',t='su')),
  ZZ('Elin şekli','Yumruk, yalnız **başparmak** açık. Öbür parmakları açarsan başka bir şey olur.',**tk('su',yol=0)),
  ZZ('Yeri','Başparmağın ucu **ağızda**. On santim aşağısı çene, orası başka bir kelimenin yeri.',**tk('su',yol=0,yaw=45)),
  ZZ('Hareketi','Dışarıdan **ağza doğru** gelir. Kırmızı nokta nokta çizgi elin yolunu gösterir.',**tk('su',yaw=45)),
  ZZ('Yüz','Soruda, olumsuzda, üzüntüde **yüz** de konuşur. Eller aynı kalsa bile anlam değişir.',**tk('uzgun',t='üzülmek')),giris=1),
 oku('Yer değişince kelime değişir',
  ('Aynı el şekli, iki ayrı yer. Başparmak **ağza** değince “su”, **çeneye** değince “erkek”. Şimdi hangisi?','erkek',['erkek','su','uzgun'],'Çenede durdu: erkek. **Yer** değişince, “kaş”ı “taş” yapan harf gibi, kelime de değişir.')),
 yap('Suyu sen iste',
  dict(ad='su',b='Susadın, Elif’ten **su** isteyeceksin. Üç parçayı sen seç, ekrandaki el dediğini yapsın.',sek=['bas','isa','duz'],yer=[['Ağız',0,0],['Çene',0,-17],['Göğüs',0,-66]],har=[['Ağza doğru','tam'],['Ağızdan uzağa','ters']],es={'0,1,0':'erkek'},ip=['Yumruktan ayrılan **tek parmağı** düşün.','Su nereden içilir? Başparmak **oraya** değer.','El içecekle birlikte **sana** gelir, senden gitmez.'],ex='Şekil, yer, hareket. Üçü birden tutunca **kelime** oldu.')))

# ───────── 2
sesle=D('seslen','Elif’e nasıl seslenirsin?',6,
 A('Arkadan “Elif!” demek işe yaramaz',
  T('Pazartesi sabahı. Elif başka yöne bakıyor, dosyalarını yerleştiriyor. Bağırsan duymaz. Dikkatini **gözle ya da dokunarak** çekersin.',**tk(kisi='elif',yaw=48,t='Elif'))),
 B('kartlar','Dört yol',
  ZZ('El salla','Görüş alanının **içinde**, sakin bir sallama. Yüzünün dibinde sallamak kabadır.',**tk('5',t='sakin, uzaktan')),
  ZZ('Omzuna dokun','Omuza ya da kolun üstüne **iki hafif** dokunuş. Dürtmek de, belli belirsiz değmek de rahatsız eder.',**tk(kisi='elif',t='Elif',isaret='-150,-96,iki hafif dokunuş,-60,-14')),
  ZZ('Işığı yak söndür','Oda kalabalıksa işe yarar. **Yavaş** yap; hızlı yanıp sönme acil durum gibi anlaşılabilir.',**tk(fon='#8d99a3',t='bir kez, yavaşça')),
  ZZ('Yardım iste','Uzaktaysa yanındakine göster: “Elif’e **dokunur musun**?” Sağır topluluğunda bu olağandır.',**iki(dict(c=['sen'],yol=0,**SEN),dict(kisi='can',t='Can')))),
 B('kartlar','Konuşurken',
  ZZ('Önce göz','Bakmıyorsa **başlama**. Gözünü ayırırsan sözün yarıda kesilmiş olur.',**iki(dict(c=['sen'],**SEN),dict(kisi='elif',t='Elif'))),
  ZZ('Işık yüzünde olsun','Arkanda pencere varsa yüzün **karanlıkta** kalır. Yer değiştirin.',**tk(fon='#f4e3b0',t='pencere arkanda: kötü')),
  ZZ('Dudağa güvenme','Dudaktan okumak **eksik** kalır; “baba” ile “mama” dudakta aynıdır. Bağırmak ve heceyi uzatmak dudağı bozar.',**tk(yuz=dict(ag=.8),t='baba mı, mama mı?')),
  ZZ('Çevirmene değil, ona bak','Yanında çevirmen varsa **Elif’e** bakıp konuş: “Sen ne dersin?” de, “ne diyor?” deme.',**iki(dict(c=['nasilsin'],kisi='elif',t='Elif'),dict(kisi='can',t='çevirmen')))),
 kk('Elif’in masa arkadaşı','Elif’in ilk günü',
  dict(z='09.05',b='Toplantı başlıyor. Elif perdeye bakıyor, **seni görmüyor**.',a=tk(kisi='elif',yaw=48,t='Elif'),o=[['Omzuna iki kez hafifçe dokunurum','Döndü, gülümsedi, **sana baktı**. Söze şimdi başlayabilirsin.'],['Masaya sertçe vururum','Titreşimi hissetti ama irkildi. Bazı evlerde olur; ilk gün, tanımadığın birine **fazla**.']]),
  dict(z='09.10',b='Toplantıda herkes sırayla konuşuyor. Elif kimin konuştuğunu yakalayamıyor.',a=tk('kim',kisi='elif',t='Elif',yz='ne'),o=[['Konuşanı elimle gösteririm','Göz hemen **doğru yere** gitti. İki dakika sonra herkes el kaldırıp konuşuyordu.'],['Sonra özetlerim derim','“Sonra” gelene kadar **karar** çıkmıştı. Elif’e fikri sorulmamış oldu.']]),
  dict(z='09.40',b='Elif bir şey işaret etti, anlamadın.',a=tk('nerede',kisi='elif',t='Elif',yz='ne'),o=[['Anlamadım derim, yazarız','Telefona yazdı: “**Yazıcı nerede?**” Gösterdin. Anlamamak ayıp değil.','son','İlk gün iyi geçti'],['Gülümseyip başımı sallarım','Bekledi, sonra **gidip kendisi** aradı. Anlamış gibi yapmak en kötüsü.','son','Yazıcıyı kendi buldu']]),
  ex='Göz, ışık ve dürüst bir **“anlamadım”**: işaret bilmeden önce de iş görür.'))

# ───────── 3
selam=D('selam','Merhaba, nasılsın?',7,
 deste(('merhaba','Düz el **alnının sağına** değer, öne ve dışa açılır. Asker selamının yumuşağı.'),
  ('gunaydin','Kapalı elin göğsünden **öne** giderken başparmağın ve işaret parmağın açılır. Güneş açılır gibi.'),
  ('nasilsin','Avucun yere bakarken elini ortaya getir ve **yukarı çevir**. Yüzün de sorsun.'),
  ('iyi','Beş parmağının ucu birleşik, yukarı bakar; el **iki kez** iner kalkar.'),
  ('tesekkur','Başparmağın ve işaret parmağın **halka**; halkayı boğazına götür. Sözlükte “rica ederim” de böyledir.'),
  ('ozur','İki avucunu göğsünün önünde **birleştir**.'),
  ('memnun','İki elin orta parmağı karnının iki yanına **iki kez** dokunur.')),
 oku('Koridorda Elif',
  ('Asansörden çıktı, sana döndü.','merhaba',['merhaba','gunaydin','ozur'],'El **alından** açıldı: merhaba.'),
  ('Kapıyı ona tuttun.','tesekkur',['tesekkur','iyi','memnun'],'Halka **boğazda**: teşekkür. Aynı halka ağza giderse “ilaç” olur, sonra göreceksin.'),
  ('Sana çarptı, dosyalar düştü.','ozur',['ozur','merhaba','tesekkur'],'İki avuç **birleşti**: özür dilerim.'),
  ('Sana bir şey sordu, cevap bekliyor.','nasilsin',['nasilsin','iyi','gunaydin'],'Avuç **yukarı döndü**, kaşlar da soruyor.')),
 yap('Sıra sende',
  dict(ad='tesekkur',b='Elif sana kahve getirdi. **Teşekkür** et.',sek=['o','duz','top'],yer=[['Boğaz',0,0],['Ağız',0,35],['Alın',0,82]],har=[['Dokunur','tam'],['Uzaklaşır','ters']],es={'0,1,0':'ilac'},ip=['Başparmak ve işaret parmağı bir **halka** kurar, öbür üç parmak açık kalır.','Teşekkürün yeri çenenin **altı**.','Halka boğaza **gelir**, orada durur.'],ex='Yanlışlıkla ağza götürseydin “**ilaç**” demiş olacaktın. Elif yine anlar, güler geçerdi.')),
 ayna('Yedi selamı aynanın karşısında yap. Ekrandaki kişi **ayna gibi** çizildi: o hangi taraftaysa sen de o taraftasın. Solaksan sol elinle yap, yanlış sayılmaz.','merhaba','gunaydin','nasilsin','iyi','tesekkur','ozur','memnun'))

# ───────── 4
harf1=D('harf1','Tek elle yedi harf',6,
 A('Harfler ne işe yarar?',
  T('Her kelimeyi harfle yazmazsın; çok yavaş olur. Harfler, işareti olmayan ya da senin bilmediğin şeyler içindir: **ad, sokak, marka**.',**tk('E','L','İ','F',kisi='elif',t='E, L, İ, F')),
  T('Buna **parmak alfabesi** denir. TİD’in alfabesinde harflerin çoğu **iki elle** kurulur ve çoğu yazıdaki harfe benzer. Yedisi tek elle olur; onlarla başla.',yeni=1,**iki(dict(c=['V'],t='V: tek el'),dict(c=['M'],t='M: iki el')))),
 deste(('C','İşaret ve başparmağın kıvrık, öbürleri kapalı. **C’yi** havada tutuyorsun.'),
  ('I','Yalnız işaret parmağın dik; el biraz **öne** itilir.'),
  ('L','Başparmak ve işaret parmağın **köşe** yapar, avucun karşıya bakar.'),
  ('O','İki parmak **halka**, üç parmak açık.'),
  ('P','İşaret parmağın aşağı uzanır, orta parmağın **kıvrılıp** ona yaslanır: P’nin göbeği.'),
  ('U','İki parmağın uçları **yukarı** bakar, arası boş.'),
  ('V','İki parmak **ayrık**, avuç karşıya.')),
 oku('Hangi harf?',
  ('Karıştırılan ikiliden başla.','U',['U','C','L'],'Uçlar **yukarı** bakıyor: U. C’nin ağzı yana açılır.'),
  ('Bir daha.','P',['P','V','I'],'Orta parmak **kıvrık**: P. İkisi de düz olsa V olurdu.'),
  ('Son bir tane.','O',['O','C','U'],'Halka **kapandı**: O.')),
 harf('İlk kelimelerin',
  ('Elif tek tek yazıyor. Harfleri aşağıdan **sırayla** seç.','PUL','CIOV','Üç harf, üç el. Elif yavaş yazdı; gerçekte harfler **akar**.'),
  ('Bir kelime daha.','COP','ULIV','C ile O’yu ayıran tek şey: halka **kapalı mı**?')))

# ───────── 5
harf2=D('harf2','İki elle: A’dan K’ye',7,
 A('Bir el kâğıt, bir el kalem',
  T('İki elli harflerde bir elin **gövdeyi** kurar, öbür elin **çizgiyi** ekler. Her birinde yazıdaki harfi ara.',**tk('A',t='A: iki bacak, bir kuşak'))),
 deste(('A','V elin aşağı bakar: iki bacak. Öbür işaret parmağın araya girer: **kuşak**.'),
  ('B','İki halka **yan yana**: B’nin iki göbeği.'),
  ('D','Bir parmak dik; öbür elin C’si uçlarıyla ona **değer**.'),
  ('E','Üç parmak yatay, bir parmak **dik**: E’nin dişleri ve sırtı.'),
  ('F','Köşe yapan elin aşağı bakar; öbür parmağın **ortadaki** çizgidir.'),
  ('G','İki elin kıvrık parmakları **birbirine geçer**.'),
  ('H','İşaret ve serçe parmağın aşağı: iki direk. Öbür parmağın **aradaki** çizgi.'),
  ('K','İki parmak dik; öbür elin iki parmağı **ortasına** yaslanır.')),
 oku('Benzeyenler',
  ('İki direk ve bir çizgi.','H',['H','A','F'],'Direkler **paralel**: H. A’nın bacakları açılır.'),
  ('Dikkat, C’ye benziyor.','D',['D','G','B'],'C’nin ağzını bir **parmak** kapattı: D.'),
  ('Dişleri say.','E',['E','F','K'],'**Üç** yatay parmak: E. F’de iki çizgi vardır.')),
 harf('Kısa kelimeler',
  ('Can seni bir yere çağırıyor. **Nereye?**','KAFE','DBHI','Dört harfin **üçü** iki elli. Eller arada açılıp yeniden kuruluyor.'),
  ('Elif’in kedisinin adı.','LEO','FDUA','E’den O’ya: ikinci el **bırakır**, tek el kalır.')))

# ───────── 6
harf3=D('harf3','M’den Z’ye',7,
 deste(('M','İki V el aşağı bakar, işaret parmakları **birleşir**: dört bacak.'),
  ('N','Bir V ve bir tek parmak, uçlar **birleşik**: üç bacak.'),
  ('R','İki parmağın P gibi durur; öbür parmağın alttaki **bacağı** ekler.'),
  ('S','Bir C yukarıda, ters C aşağıda; **ortada** buluşurlar.'),
  ('T','Bir parmak dik, öbürü **üstüne** yatar.'),
  ('Y','V elinin altına bir parmak **sap** olur.'),
  ('Z','İki yatay çizgi, aradaki parmak **çapraz**.'),
  ('J','Bir el köşe kurar; öbür parmağın işaretten başparmağa **kayar**, J’yi çizer.')),
 oku('Bacakları say',
  ('Aşağı bakan parmakları say.','N',['N','M','A'],'**Üç** bacak: N. M’de dört olur.'),
  ('Çizgi nerede?','T',['T','F','Y'],'Yatay parmak **en üstte**: T.'),
  ('El kayıyor.','J',['J','L','C'],'L’nin üstünde bir parmak **kaydı**: J.')),
 harf('Yakalık kartları',
  ('Yeni çalışanların kartı dağıtılıyor. Elif bir **ad** yazdı.','MERT','NAS','M ile başlayınca kaç ad kaldığını düşün. Okurken **tahmin** de çalışır.'),
  ('Bir ad daha.','ZEYNEP','MTRA','Aynı E **iki kez** geçti. İki harf arasında el bir an boşalır.')))

# ───────── 7
harf4=D('harf4','Noktalı harfler',6,
 A('Nokta: parmak şıklatmak',
  T('Ö, Ü, İ ve Ş, bildiğin harflerin üstüne ya da altına bir **şıklatma** eklenerek yapılır. Şıklayan el, noktanın durduğu yerdedir.',**iki(dict(c=['U'],t='U'),dict(c=['Ü'],t='Ü: üstte şık')))),
 deste(('İ','Dik parmağın **üstünde** şıklat: noktası.'),
  ('Ö','O’nun üstünde şıklat, **iki nokta**.'),
  ('Ü','U’nun **üstünde** şıklat.'),
  ('Ş','S’yi kur, birleşen elini **şıklat**.'),
  ('Ç','C’nin altına bir parmak **koy**: kuyruğu.'),
  ('Ğ','G’yi kur, iki elini birlikte **sağa sola** salla.')),
 oku('Noktalı mı, noktasız mı?',
  ('Üste bak.','Ü',['Ü','U','Ö'],'Uçlar yukarıda, üstünde **şık**: Ü.'),
  ('Altta ne var?','Ç',['Ç','C','Ş'],'Alttan bir parmak **değdi**: Ç.'),
  ('Eller sallanıyor.','Ğ',['Ğ','G','B'],'Sallanan G: **Ğ**.')),
 harf('Adlar',
  ('Muhasebedeki kişinin adı.','AYŞE','SEMİ','Ş’de şıklatma **kısa** sürer, kaçırması kolaydır.'),
  ('Kargoyu alacak kişi.','GÜLİZ','UISÇ','İki noktalı harf birden. **Yavaş** düğmesi ayıp değil; Elif’e de “yavaş” diyebilirsin.')))

# ───────── 8
ad=D('ad','Benim adım',6,
 A('Kendini tanıtmak',
  T('“Ben, isim” dersin, sonra adını **harf harf** yazarsın. Türkçedeki “benim adım … -dır” ekleri yoktur; TİD’de ekleri yer, sıra ve yüz karşılar.',**tk('ben','isim','E','L','İ','F',kisi='elif',t='Ben, isim: E L İ F')),
  T('Harfleri yazarken elini **aynı yerde** tut, harften harfe zıplatma. Yanlış yaptıysan dur, baştan yaz. Çift harfte eli bir an aç, yeniden kur.',yeni=1,**tk('C','A','N',kisi='can',t='C A N')),
  T('Sağır arkadaşların bir süre sonra sana bir **işaret adı** takabilir: bir huyundan ya da görünüşünden. Kendi kendine seçmezsin, sana **verilir**.',yeni=1,**tk('isim',kisi='elif',t='isim'))),
 deste(('ben','Düz elin **göğsüne** değer.'),('isim','Kıvrık işaret parmağın öbür avucuna **iki kez** dokunur.'),('tanismak','Ellerin birbirini tutar, **iki kez** sallanır: tokalaşma.')),
 harf('Tanışma sırası',
  ('Can’ın arkadaşı kendini tanıtıyor. Bu kez harfler **ardı ardına**.','DENİZ','İRMA','Harfleri tek tek değil, **bütün** olarak gör. Adın yarısında gerisi gelir.'),
  ('Elif’in kardeşi.','ONUR','ÖÜMA','O mu Ö mü? **Şıklatma** yoksa noktasızdır.')),
 ayna('Önce “ben” ve “isim”, sonra kendi adını harf harf yaz. Bilmediğin harfte 4., 5., 6. ve 7. derslere dön. Adını **duraksamadan** üç kez yazana kadar tekrarla.','ben','isim','tanismak'))
