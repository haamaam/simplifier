"""Balık tutmak: ırmakta elle balık. Kaynaklar: Görele (elavı) ve Denizli (el-parmak) anlatıları, 6/2 tebliğ çizelge 5 ve 6 (RG 11.8.2024)."""
from balik2 import *
SRZ='#a08f5c'; BYK='#b09a62'; KFL='#93a08c'
def tas(**k): return dict(t=ob('elbtas',240,145,**k))
def irm(**k): return dict(t=ob('elbirmak',240,145,**k))
def ayak(m): return dict(t=ob('elbayak',240,145,mod=m))
def tut(m): return dict(t=ob('elbtut',240,145,mod=m))

# ───────── 1
elavi=D('elavi','Taşın altındaki balık',9,
 A('Olta yok, ağ yok',
  F('Ağustos, köyün çayı. Su dizde. Yanında bu işi yıllardır yapan **Hasan amca** var; sen ilk kez geldin. Eğildi, kolunu omzuna kadar bir kayanın altına soktu ve durdu.','dere'),
  T('Yarım dakika hiç kıpırdamadı. Sonra kolu gerildi, iki eliyle bir **siraz** çıkardı. Sepete attı, yandaki taşa geçti. Bir saatte on balık. Telaş yok, acele yok.',yeni=1,**tas(gen=70,bw=96,bc=SRZ,el=0.86)),
  T('Bunun adı Görele’de **elavı**, Denizli’de **el parmak**. Eskiden köylü yazın, su azalınca toplanıp çaya girer, kökleri ve taşları eliyle yoklayarak ilerlermiş.',yeni=1,**DZ,a=kisi(110,238,c='#5a7a4a',sapka='kasket',t='Hasan amca'),b=kisi(240,238,c='#4a6a8a',t='sen'),c=ob('cuval',360,238,c='#8a6a3a')),
  T('Sır el çabukluğu değil. Üç şey: **doğru taşı** seçmek, balığı **ürkütmeden** dokunmak, **doğru yerinden** kavramak. Bu bölümde üçünü de deneyeceksin.',yeni=1,a=kt(90,130,'doğru taş',130,80,'#dcefdf',z1=19),b=kt(240,130,'sakin el',130,80,'#fff1cc',z1=19),c=kt(390,130,'doğru yer',130,80,'#dfe6f2',z1=19))),
 B('kartlar','Taşın altından kim çıkar?',
  F('En sık çıkan bu. Dipte gezer, **dört bıyığıyla** yemini arar. Gövdesi yuvarlak, kolay kavranır. Tebliğde ayrı boy sınırı yok; toplam 5 kiloya girer.','biyikli','Bıyıklı balık','taşlı, akıntılı her çay'),
  F('Taşın üstündeki yosunu kazıyarak yer; dişsiz ağzı alttadır. En az **20 santim**. Karadeniz’de buna da “karabalık” diyen çok; ad köyden köye değişir.','siraz','Siraz','Karadeniz, Kızılırmak, Sakarya'),
  F('Aslında suyun ortasında gezer. Kalabalık ve gürültü onu taşın altına **kaçırır**. Çok ürkek, çok hızlı. En az **20 santim**.','dkefal','Tatlı su kefali','hemen her ırmak'),
  dict(t='Karabalık',i='Fırat, Dicle, Asi',b='Doğunun siraz akrabası; sırtı benekli. En az **22 santim**, en çok **on** tane. Aynı sularda **şabut** da var: 45 santim ve yalnız bir tane.',yeni=1,a=dict(**su(110),a=bal(240,205,230,'#77705a',benek=1))),
  F('Derin çukurun, batık kökün sahibi. En az **90 santim**, bir tane. İri yayın kolunu içeri çekecek kadar güçlüdür: ilk günün işi **değil**.','yayin','Yayın','derin, ağır akan yerler')),
 fms('Sepete mi, suya mı?','Ağustos, avın serbest olduğu bir çay. Elinde duran balık ne olacak?',[('s','Sepete girebilir'),('b','Suya')],
  ('🐟','Siraz, 24 santim','s','Sınır 20. Toplamın **5 kiloyu** geçmediği sürece senin.','Sirazın sınırı kaçtı?'),
  ('🐟','Tatlı su kefali, 16 santim','b','Sınır 20 santim. Bu balık daha büyüyecek.','Kefalin sınırı da sirazla aynı.'),
  ('🐟','Yayın, 60 santim','b','Kocaman görünür ama yayın için sınır **90**.','Yayının sınırı kaçtı?'),
  ('🐟','Bıyıklı balık, 25 santim','s','Boy sınırı yazmıyor; yine de avuçtan küçüğünü bırakmak iyi alışkanlıktır.','Bıyıklının sınırı var mıydı?'),
  ('🐟','Karabalık, on birinci','b','Boyu uygun olsa da karabalıkta sayı sınırı **on**.','Kaçıncı balık?')),
 B('soru','Suya girmeden akla gelenler',
  ZZ('Bu yasak mı?','Amatör tebliğinde elle tutmanın adı geçmiyor: **ne serbest ne yasak** yazıyor. Boy, sayı ve dönem kuralları yine geçerli. Gideceğin çay için ilçe tarım müdürlüğüne bir telefon et.',b=ob('belge',240,140,w=170,h=170,t='Tebliğ\n6/2',z1=22)),
  ZZ('Ne zaman?','Baharda yumurta dönemi yasaktır: güneyde ve Ege’de mayıs sonuna, İç Anadolu ve Marmara’da haziran ortasına, Karadeniz’in doğusunda **haziran sonuna** kadar. Zamanı temmuz ve ağustos.',a=kt(130,130,'bahar\nyasak',170,100,'#f6d9cf',z1=22),b=kt(350,130,'temmuz\nağustos',170,100,'#dcefdf',z1=22)),
  ZZ('Alabalık da tutulur mu?','Hayır, onu rahat bırak. Dağ deresindeki **doğal alabalık** korunuyor: akarsuda yalnız yapay yemli oltayla avlanır. Elin ona değerse geri çek.',**su(110),a=bal(240,205,210,'#a88a5a',benek=1),x=ob('carpi',240,200,w=44))))

# ───────── 2
elirmak=D('elirmak','Doğru taşı bul',10,
 A('Balık neden taşın altında?',
  T('Akıntıda durmak koşmak gibidir: balık yorulur. Bir taşın altına girince su onu itmez, güneş vurmaz, balıkçıl göremez. Ama yemi akıntı getirir; o yüzden çok uzağa da gitmez.',**irm()),
  T('Yani aradığın yer **akan suyun içindeki sığınak**. Durgun göletteki taşın altı çoğunlukla boştur. Yılan da akıntıda duramadığı için, akan yerdeki taş senin için daha güvenlidir.',yeni=1,**irm(isaret='34,-62,akan su|-30,-34,|96,72,sığınak'))),
 dict(t='dokun',h='Çaya yukarıdan bak',a=irm(),yer=dict(kiyi=[90,125,'kıyıdaki taş'],kucuk=[148,189,'küçük taş'],hizli=[336,119,'gölgedeki büyük taş'],kum=[250,245,'kıyı kumu'],orta=[274,175,'güneşteki taş']),d=[
  dict(b='Öğle, hava 33 derece. Su sağdan sola akıyor. İlk hangi taşın altını yoklarsın?',hedef='hizli',ok='Ağacın **gölgesinde**, akıntının içinde, büyük. Üçü bir arada.',yan=dict(kucuk='Altına sığan balık parmak kadar olur.',orta='Akıntı iyi ama öğle güneşi tam üstünde. Akşamüstü dene.',kiyi='Olabilir ama gölgesi yok, suyu da sığ.')),
  dict(b='Çayda ilerleyeceksin. Bulandırdığın su aşağı akar, balıklar da çoğunlukla başları akıntıya dönük durur. Hangi yandan başlarsın?',hedef='kiyi',ok='**Aşağıdan yukarı**. Balığa arkasından, kuyruğundan yaklaşırsın; bulanıklık da geride kalır.',yan=dict(hizli='Oradan başlarsan sonraki taşlara bulanık su yollarsın.',kum='Kuma basmak serbest, ama yön soruluyor: aşağı uç nerede?'))],
  ex='Köyün kalabalık avında tersi yapılır: herkes yan yana girer, gürültüyle balığı taşlara **kaçırır**. Tek başınaysan sessiz olan kazanır.'),
 B('adim','Taşın dört işareti',
  dict(b='Hasan amca her taşa elini sokmaz. Önce bakar. Resim, taşın yandan **kesilmiş** hâli: altındaki oyuk koyu renkte.',a=tas(gen=70,ne='bos')),
  dict(t='Tek ağız',b='Oyuğun iki ağzı varsa içinden su geçer, cereyan yapar; balık orada dinlenemez. **Tek ağızlı** oyuk sakindir.',a=tas(gen=70,iki=1,ne='bos',isaret='30,34,su içinden geçiyor')),
  dict(t='Ağzı dar, içi geniş',b='İçerisi ne kadar genişse balık o kadar çok ya da o kadar iri olur. Ağzın dar olması senin işine yarar: kaçış yolunu **kolun kapatır**.',a=tas(gen=88,ne='balik',bw=110,bc=SRZ,isaret='-150,30,dar|48,20,geniş')),
  dict(t='Gölge ve akıntı',b='Üstünden su akan, güneş vurmayan taş. Yosunu kazınmış, üstü **temiz** taş da iyi haberdir: siraz orada yemek yiyor.',a=tas(gen=70,akis=1.6,ne='balik',bw=96,bc=SRZ)),
  dict(t='Kımıldamayan taş',b='Taşı elinle yokla. **Oynuyorsa** altına kol sokulmaz: kaya kayarsa kolun kalır. Taşı kaldırıp bakmak da olmaz; altındaki yumurta ve böcek ölür.',a=tas(gen=70,ne='bos',isaret='20,-70,oynuyor mu?')),giris=1),
 dict(t='elbsec',h='Hangisine el sokarsın?',b='Üç taş, üç oyuk.',tur=[
  dict(b='Kızılırmak’a inen bir çay, öğleden sonra. Üçü de iyi yerde; farkı **oyukta** ara.',d=0,ex='Tek ağız, geniş iç, gölge. Üstelik su **üstünden** akıyor, içinden değil.',o=[
   dict(gen=80,akis=1.4,t='Akıntıda, gölgede'),dict(gen=80,iki=1,akis=1.4,no='İki ağzı var: içinden su geçiyor. Balık orada yorulur.',t='Akıntıda, gölgede'),dict(gen=34,akis=1.4,no='Oyuk avuç kadar. Sığan balığı zaten bırakacaksın.',t='Akıntıda, gölgede')]),
  dict(b='Üç oyuk da aynı. Fark **suda ve ışıkta**. Saat 13.00.',d=1,ex='Akıyor ve gölgede. Aynı oyuk, yanlış yerde **boş** durur.',o=[
   dict(gen=74,akis=0.1,no='Su durgun ve ılık. Balık az, su yılanı ihtimali çok.',t='Durgun, gölgede'),dict(gen=74,akis=1.4,t='Akıntıda, gölgede'),dict(gen=74,akis=1.4,gunes=1,no='Öğle güneşi üstünde. Akşam gölge düşünce yeniden bak.',t='Akıntıda, güneşte')]),
  dict(b='Oyuklardan en genişi solda ya da sağda olabilir. **Kolunu** da düşün.',d=2,ex='İçi biraz daha dar ama taş yerinden oynamıyor. Kol girecek yerde ilk şart **güvenlik**.',o=[
   dict(gen=92,akis=1.2,no='En geniş oyuk, ama taş **oynuyor**. Kolunun üstüne oturabilir.',t='Elinle itince oynuyor'),dict(gen=80,iki=1,akis=1.2,no='İki ağızlı; üstelik öbür ağızdan balık kaçar.',t='Sağlam, gölgede'),dict(gen=62,akis=1.2,t='Sağlam, gölgede')])]))

# ───────── 3
elsok=D('elsok','Elini sok, bekle, dokun',11,
 B('adim','Kol taşın altına nasıl girer?',
  dict(b='Önce yüzük ve saati çıkar: ikisi de **takılır**. Taşın aşağı yanına, oyuğun ağzına çömel.',a=tas(gen=74,ne='balik',bw=96,bc=SRZ)),
  dict(t='Elini suda beklet',b='Yarım dakika. Sıcak el balığa **ateş** gibi gelir; elin çayın sıcaklığına insin.',a=tas(gen=74,ne='balik',bw=96,bc=SRZ,el=0.2)),
  dict(t='Avuç yukarı, dipten',b='Elini kumun üstünden, **avuç içi yukarı** kaydır. Üstten gelen gölge balıkçıldır; alttan gelen dal parçası olabilir.',a=tas(gen=74,ne='balik',bw=96,bc=SRZ,el=0.42)),
  dict(t='Değince dur',b='Kaygan bir şey değdi. **Çekme, sıkma.** Üç nefes bekle. Kaçmıyorsa seni taşın parçası sanıyor.',a=tas(gen=74,ne='balik',bw=96,bc=SRZ,el=0.5)),
  dict(t='Karnından ileri',b='Parmak uçlarıyla karnının altından, **başa doğru** milim milim git. Kıpırdarsa dur, sakinleşince sürdür.',a=tas(gen=74,ne='balik',bw=96,bc=SRZ,el=0.68)),
  dict(t='Kapağı bul, kavra',b='Sert, açılıp kapanan bir kapak: **solungaç**. Tam arkasından tut ve taşın tavanına doğru hafifçe bastır. Artık kayacak yeri yok.',a=tas(gen=74,ne='balik',bw=96,bc=SRZ,el=0.86)),giris=1),
 A('Evde çalış',
  T('Banyoda küvete ya da leğene su doldur, içine **ıslak sabun** at, gözünü kapat. Sabunu ortasından sıkarsan fırlar. İki elle, uçlardan ve yavaşça kaldırırsan durur.',a=ob('kutu',240,190,w=300,h=90,t='',c='#7fb3c4',cc='#5a8fa0'),b=ob('kutu',240,170,w=90,h=36,t='sabun',c='#f6e3b0',z1=18)),
  T('İkinci alıştırma: leğene birkaç taş, bir havuç, bir ıslak ip koy. Gözün kapalı, hangisi hangisi? Suda gözün **parmak ucundur**. Şimdi aynısını ekranda dene.',yeni=1,a=kt(100,130,'taş',110,70,'#d9d5cc'),b=kt(240,130,'havuç',110,70,'#f3cfa4'),c=kt(380,130,'ip',110,70,'#e6dcc0'))),
 dict(t='elbyok',h='Taşın altı',b='El alıştırması',tur=[
  dict(b='Bu kez taşın içini **görüyorsun**. Düğmeyi basılı tut: elin ilerler. Balık gerilince **bırak**. Solungaca gelince kavra.',ne='balik',ad='Siraz',cm=24,gen=78,bw=104,bc=SRZ,his='Kaygan, ince ve sert bir şey. Hafifçe sallanıyor.',ex='Kuyruktan başladın, karnından geçtin, **solungaçta** kavradın. Yirmi dört santim: sepete girebilir.'),
  dict(b='Aynı taş, ama su bulandı: artık içini **görmüyorsun**. Yalnız yazıya, yani parmak ucuna güven.',ne='balik',ad='Bıyıklı balık',cm=26,gen=78,bw=108,bc=BYK,kor=1,his='Kaygan, yuvarlak bir gövde. Ucu ince, oynuyor.',ex='Görmeden buldun. Gerçekte hep böyle olur; usta, çoğu zaman **başka yere bakar**.')]))

# ───────── 4
elhis=D('elhis','Balık mı, başka bir şey mi?',9,
 B('kartlar','Parmağına değen kim?',
  dict(t='Balık',i='kaygan, dolu, kasılıyor',b='Sümüğü kaygan ama altı **sıkı ettir**. Dokununca bir an gerilir, sonra durur. Gövde bir yöne doğru kalınlaşır.',a=tas(gen=78,ne='balik',bw=104,bc=SRZ,el=0.5)),
  F('İp gibi ince, bir yerde bitmiyor, eline **dolanıyor**, pulları pürüzlü. Türkiye’nin su yılanları zehirsizdir; sıkışırsa ısırır, pis kokar. Yavaşça çek.','suyilani','Su yılanı','uzun, dolanan'),
  F('Sert kabuk, sonra kıskaç. **Tatlı su yengeci** parmağı sıkar, kanatabilir. Çekiştirme: elini suda açık tut, kendi bırakır.','yengec','Yengeç','sert, köşeli, sonra acı'),
  dict(t='Hiçbir şey',i='kum, kök, taş',b='En sık çıkan sonuç. On taştan **ikisi üçü** dolu çıkarsa iyi bir gündür. Boş oyuğun yerini aklında tut: yarın dolu olabilir.',yeni=1,a=tas(gen=70,ne='bos',el=0.7))),
 dict(t='elbyok',h='Dört taş, kör el',b='Karışık',tur=[
  dict(b='Gölgeli, akan su. Elini sok; içeride biri var. Dokununca **ne olduğuna** sen karar ver.',ne='yilan',ad='Su yılanı',gen=74,kor=1,his='Parmak kalınlığında, hafif pürüzlü. İki parmağının arasından **kayarak geçiyor**, sonu gelmiyor.',ex='İnce, uzun, dolanan: **su yılanı**. Yavaşça çekince o da öbür yana gitti.'),
  dict(b='Bir sonraki taş. Oyuk geniş.',ne='balik',ad='Siraz',cm=27,gen=84,bw=112,bc=SRZ,kor=1,his='Kaygan ve dolgun. Değince bir an **kasıldı**, sonra durdu.',ex='Sakin gittin, doğru yerden tuttun. 27 santimlik bir siraz.'),
  dict(b='Kıyıya yakın, ağır akan yer.',ne='yengec',ad='Yengeç',gen=66,kor=1,his='Taş gibi sert ama **kıpırdadı**. Kenarı tırtıklı.',ex='Sert ve kıpırdıyorsa kabukludur. Birazdan kıskacı bulacaktın.'),
  dict(b='Akıntının ortasında büyük bir taş.',ne='balik',ad='Tatlı su kefali',cm=23,gen=80,bw=96,bc=KFL,kor=1,his='Kaygan, iri pullu. Durmadan **ufak ufak** oynuyor.',ex='Kefal en ürkeğidir; onu tutan elini sabırlı say. 23 santim, sınır 20.')]),
 tani('Ne yaparsın?',
  q3('Oyukta parmağın **dişe benzer**, törpü gibi bir şeride değdi. Geniş bir ağız elini yokladı. Su derin, gövdenin kalınlığı bacağın kadar.',tas(gen=92,ne='bos',el=0.6),['Elimi yavaşça geri çekerim','İki elle içeri dalar, sarılırım','Ayağımı oyuğa sokup bakarım'],'İri **yayın**. Ağzı törpü gibidir, gücü seni suyun altında tutabilir. Yalnız ve ilk gün, bırakılacak balıktır.',['','Derin suda nefesini balık belirler.','Ayak sıkışırsa kendin çıkamazsın.']),
  q3('Yengeç parmağını yakaladı, canın çok yandı. En çabuk nasıl bırakır?',tas(gen=70,ne='yengec',el=0.5),['Elimi suda oynatmam','Var gücümle çekip kurtulurum','Taşa vurup kabuğunu kırarım'],'Çektikçe sıkar. Suda serbest bırakılınca kaçmayı seçer. Sonra yarayı **temiz suyla** yıka; o gün o eli suya sokma.',['','Deriyi yırtan, senin çekişin.','Öfkeyle iki canlı yaralanır.'])),tag='Yap')

# ───────── 5
elcik=D('elcik','Çıkar, ama önce kendin çık',11,
 B('adim','Oyuktan sepete',
  dict(b='Balığı oyukta tutmak işin yarısı. Kaçanların çoğu **çıkarırken** kaçar.',a=tut('solungac')),
  dict(t='Kuyruktan tutma',b='Kuyruk balığın **motorudur**. Tek elle orayı tutarsan bir vuruşta avucundan çıkar.',a=tut('kuyruk')),
  dict(t='Ortadan sıkma',b='Karın yumuşak ve kaygandır; sıktıkça sabun gibi fırlar. Bırakacağın balığın içini de ezersin.',a=tut('govde')),
  dict(t='İki yerden tut',b='Bir el **solungacın arkası**, öbür el **kuyruk sapı**. Parmaklar halka gibi, sıkmadan. Oyuğun ağzı darsa önce başını çevir, sonra çek.',a=tut('solungac')),
  dict(t='Karnına bastır, yürü',b='Balığı göğsüne ya da karnına yasla, kıyıya öyle git. Suyun üstünde havaya kaldırırsan **düşürürsün**.',a=dict(t=None,**DZ,a=kisi(240,238,c='#4a6a8a'),b=bal(246,176,90,SRZ))),giris=1),
 A('Balık değil, su öldürür',
  T('Bu işte boğulanlar var. Çoğu derinde değil, **diz boyu akan suda**: ayak iki taşın arasına girer, su sırttan iter, insan öne düşer ve kalkamaz.',**ayak('sikis')),
  T('Çayı geçerken yüzün **akıntıya dönük**, elinde sağlam bir sopa. Adımı küçük at, ikisi yerde olmadan üçüncüyü kaldırma. Su dizini geçiyor ve hızlıysa geçme.',yeni=1,**ayak('yan')),
  T('Düştüysen **hemen ayağa kalkmaya çalışma**. Sırtüstü yat, ayakların önde ve suyun yüzünde olsun; kollarınla kıyıya yanaş. Su durgunlaşınca kalk.',yeni=1,**ayak('yuz')),
  T('Çayın yukarısında **baraj ya da HES** varsa su yağmursuz da yükselir: kapak açılır. Türkiye’de her yaz insanlar böyle mahsur kalıyor. Su bulanır, sesi değişir ya da siren çalarsa çık.',yeni=1,a=kt(240,70,'su bulandı',330,52,'#f6d9cf'),b=kt(240,135,'sesi büyüdü',330,52,'#f6d9cf'),c=kt(240,200,'dal, yaprak geliyor',330,52,'#f6d9cf'))),
 fms('Girilir mi?','Altı durum. Sen ve bir arkadaşın çayın başındasınız.',[('e','Girerim'),('h','Girmem')],
  ('👥','Biri suda, öbürü kıyıda onu izliyor','e','Köyde buna **sepetçi** denirdi: balığı alır, suda olandan gözünü ayırmaz.','İkinci kişinin işi ne?'),
  ('🌧️','Hava açık ama dağda gök gürlüyor','h','Sel dağdan gelir; sen güneşteyken **ulaşır**.','Su nereden geliyor?'),
  ('👟','Eski spor ayakkabı, uzun kollu dar tişört','e','Yalınayak taş kesip kayar. Bol giysi ise köke **takılır**.','Ayağını ne korur?'),
  ('🩹','Elinde dünden açık bir kesik','h','Dere suyunda hayvan idrarı bulunur; açık yaradan **ateşli hastalık** bulaşabilir. İyileşsin.','Mikrop nereden girer?'),
  ('🤿','Oyuk derinde: başını taşın altına sokman gerekiyor','h','Kol girer, **baş girmez**. Sınır budur.','Takılırsan nefesin ne kadar?'),
  ('🥶','Yarım saattir sudasın, dudakların mor','h','Üşüyen el hissetmez. Çık, kuru giyin, güneşte **on beş dakika**.','Titreyen el balığı bulur mu?')),
 tani('Bir saniyen var',
  q3('Taşların arasında ayağın **sıkıştı**, su arkandan itiyor. Arkadaşın kıyıda.',ayak('sikis'),['Dik durur, geriye doğru çıkarırım','Öne eğilip ellerimle taşı iterim','Var gücümle ileri doğru çekerim'],'Dik durduğun sürece nefes alırsın; bir yandan da seslen. Ayak **girdiği yönden** çıkar: geriye, topuktan. Ayakkabıyı çözmek de işe yarar.',['','Öne eğilince su seni yatırır.','İleri çektikçe daha çok kamalanır.']),
  q3('Çay iki dakikada bulandı, bileğindeki su dizine çıktı. Sepetin **karşı kıyıda**.',irm(),['Bulunduğum yandan yukarı çıkarım','Koşup sepeti alır, dönerim','Suyun ortasındaki kayaya çıkarım'],'Kayaya çıkanı saatler sonra itfaiye alıyor; bazen alamıyor. Sepet yenisiyle değişir. **112**.',['','Dönüşte su belinde olur.','Su yükselince kaya ada olur, sonra kaybolur.'])),tag='Yap')

# ───────── 6
elgun=D('elgun','Çayda bir öğleden sonra',11,
 A('Payı nasıl böldüler?',
  T('Balıklar sepete ya da **diziye** girer: ince bir söğüt dalı solungaçtan geçirilir, ucundaki çatal balığı tutar. Dizi suda durursa balık akşama kadar taze kalır.',a=ob('cizgi',70,120,x2=410,y2=120,c='#7a5a34',w=6),**{f'b{i}':ob('blbalik',130+i*85,165,w=78,c=SRZ) for i in range(4)},**{f'c{i}':ob('cizgi',104+i*85,120,x2=104+i*85,y2=163,c='#7a5a34',w=3) for i in range(4)}),
  T('Denizli’de pay şöyle bölünürmüş: balıklar eşit yığınlara ayrılır, biri **arkasını döner**. Öteki bir yığını gösterip sorar: “Bu kimin?” Görmeden ad söyler. Kimse itiraz edemez.',yeni=1,**DZ,a=kisi(90,238,c='#5a7a4a',t='“Bu kimin?”'),b=ob('cuval',210,238,c='#8a6a3a'),c=ob('cuval',290,238,c='#8a6a3a'),d=kisi(400,238,c='#4a6a8a',t='arkası dönük')),
  T('Mutfakta bir uyarı: **bıyıklı balığın yumurtası zehirlidir**, kusturur; pişirmeye güvenme. Yumurtayı ve bütün iç organları at. Eti güzeldir, kılçığı çoktur: çıtır kızart.',yeni=1,**su(90),a=bal(240,190,230,BYK),b=kt(240,60,'yumurtası atılır',240,54,'#f6d9cf',z1=20))),
 dict(t='elbgun',h='Yedi taş, bir öğleden sonra',b='Karadeniz’e inen bir çay, 9 Ağustos. Arkadaşın kıyıda, sepet onda. Yukarıda **küçük bir baraj** var. Bir taşa dokun, oku, karar ver.',sure=90,taslar=[
  dict(x=-172,y=30,r=20,ad='Kıyıdaki taş',b='Aşağı uçta, su neredeyse **durgun**. Güneş vuruyor.',gir=0,neden='durgun ve güneşli yerde balık durmaz.',son='Boş. Elinin altından ince bir **su yılanı** geçip gitti.'),
  dict(x=-118,y=-34,r=25,ad='Yosunu kazınmış taş',b='Akıntının içinde. Üstündeki yosun **çizik çizik** yenmiş. Oyuğun tek ağzı var, gölgede.',gir=1,ne='Siraz',cm=25,al=1,kural='sınır 20, sepete girer.',son='Karnından solungaca kadar kaydın, kavradın. Dolgun bir siraz.'),
  dict(x=-52,y=34,r=22,ad='İki ağızlı taş',b='Güzel görünüyor ama öbür yanından su **fışkırarak** çıkıyor.',gir=0,neden='içinden su geçen oyukta balık dinlenemez.',son='Boş. Soğuk su parmaklarının arasından akıp gitti.'),
  dict(x=6,y=-30,r=28,ad='Söğüdün altındaki kaya',b='Kökler kayanın altına inmiş. Derin gölge, akan su, **sağlam** duruyor.',gir=1,ne='Tatlı su kefali',cm=17,al=0,kural='sınır 20, suya döner.',son='Ürkekti, iki kez bekledin. Çıkardın: parlak, ince bir balık.'),
  dict(x=66,y=40,r=24,ad='Oynak kaya',b='Oyuğu kocaman. Elini dayayınca kaya **tık** diye oynadı.',gir=0,neden='oynayan kayanın altına kol sokulmaz.',son='Kolun içerideyken kaya kaydı. Bileğin **çizildi**, şansın varmış.'),
  dict(x=122,y=-32,r=27,ad='Dar ağızlı taş',b='Ağzı kolun kadar, içi **geniş**. Üstünden hızlı su geçiyor, gölgede.',gir=1,ne='Bıyıklı balık',cm=29,al=1,kural='boy sınırı yok, toplam 5 kiloya girer.',son='İçeride iki balık vardı. Biri kaçtı, bu kaldı.'),
  dict(x=184,y=28,r=22,ad='Yukarıdaki taş',b='Akan suda, gölgede, tek ağızlı. Ama saat ilerledi, parmakların **uyuşuyor**.',gir=1,ne='Siraz',cm=21,al=1,kural='sınır 20, sepete girer.',son='Uyuşuk parmakla zor buldun; küçük ama boyu uygun.')],
  olay=dict(dk=50,b='Arkadaşın bağırdı: “Su **bulandı!**” Yukarıdan dal ve yaprak geliyor, çayın sesi kalınlaştı. Yağmur yok.',iyi='Su bulanınca **hemen** çıktın: baraj su bırakmıştı.',kotu='Bulanan suda bir taş daha yokladın; dizindeki su beline çıktı.'),
  ex='Az balık, sağlam dönüş, yerinde bırakılmış taşlar: elavı budur.'),
 tani('Kendi çayında',
  q3('Köye gittin, çayı ilk kez göreceksin. Suya girmeden önce **ilk** iş?',irm(sen='-150,104'),['Orayı bilen biriyle gezerim','En derin yere atlayıp bakarım','Çıkan ilk taşa kolumu sokarım'],'Nerede çukur, nerede baraj, nerede hangi balık: bunu en iyi **oranın insanı** bilir. İlk gün onu izle, ikinci gün elini sok.',['','Suyun altını görmeden atlanmaz.','Önce bakmak: dört işaret neydi?']),
  q3('Akşam yemeğine yetecek balık sepette. Ama çay bereketli: her taştan bir tane daha çıkıyor. Ne yaparsın?',tas(gen=84,ne='balik',bw=104,bc=SRZ),['Burada durur, eve dönerim','Hazır bulmuşken hepsini toplarım','Çayın önünü taşla kesip suyu boşaltırım'],'Bir çayın balığı sayılıdır; boşalan oyuğa yenisi **gelecek yaz** yerleşir. Suyun önünü kesip kurutarak avlanmak da açıkça **yasak**.',['','Beş kilo üst sınırdır, hedef değil.','Tebliğ bunu adıyla yasaklıyor.'])),tag='Yap')
