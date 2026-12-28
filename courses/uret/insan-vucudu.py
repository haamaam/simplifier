"""İnsan vücudu: organların yeri, kalp, tansiyon, nefes, kan, sindirim, bağışıklık, sinir, duyular, kemik, uyku, tahlil okumak.
Öğretici modeller; tanı koymaz. Sayılar yetişkin ortalamasıdır, yuvarlak."""
from ortak import *
import math
F=FF('vuc-')
def rs(n,w=380,**k): return dict(k='resim',x=240,y=145,n='vuc-'+n,w=w,cer=1,**k)
def bd(org,vur='',x=240,y=145,/,**k): return ob('vubeden',x,y,org=org,vur=vur,**k)
ET=dict(zf=ob('fon',240,145,z=-9,c='#fbeee6'))
HAS=dict(zf=ob('fon',240,145,z=-9,c='#e6eef0'),zz=ob('zemin',240,240,z=-8,c='#b8c4c6'))
def dr(x,y=240,/,**k): return dict(kisi(x,y,**dict(dict(c='#eef2f2',ceket=0,yuz='duz'),**k)))

# ───────── 1
harita=D('harita','İçindekiler',9,
 A('Kendi haritan yok',
  T('Telefonunun içini, arabanın motorunu merak ettin. Peki **karaciğerin** nerede? Bu kursta kendi makineni geziyorsun: ne işe yarar, nerede durur, ne zaman ses çıkarır.',**ET,a=kisi(240,240,s=1.5)),
  T('Hekim gibi bakacağız: karşımızda **bize bakan** biri var. Onun sağ eli bizim solumuzda. Kitaplarda “sağ akciğer” hep hastanın sağıdır.',yeni=1,**ET,a=bd('akciger karaciger kalp','',240,145,b=.82),b=yazi(60,60,'onun\nsağı',16,K),c=yazi(420,60,'onun\nsolu',16,K)),
  T('Bu kurs **tanı koymaz**. Amacı, doktorla konuşurken ne dendiğini anlaman ve hangi işareti ciddiye alacağını bilmen.',yeni=1,**HAS,a=dr(150),b=kisi(320,240),c=ob('balon',150,110,t='ne zamandır?'))),
 dict(t='vuyer',h='Nerede?',tur=[
  dict(yer='kalp',b='**Kalbin** nerede? Karşındaki kişinin göğsünde yerini bul.',ex='Çoğu kişi elini sol memeye koyar. Oysa kalp göğsün **ortasındadır**, yalnız ucu sola kayar. Kalp masajı bu yüzden ortadan yapılır.'),
  dict(yer='karaciger',b='**Karaciğer**: en büyük iç organ, bir buçuk kilo.',ex='Kaburgaların altında, **sağda**. Sağlıklıyken elle duyulmaz.'),
  dict(yer='mide',b='**Mide**. “Midem ağrıyor” derken elin nereye gidiyor?',ex='Göbeğin çevresi değil: kaburgaların altında, **ortadan sola**. Göbekteki ağrı çoğunlukla bağırsaktan gelir.'),
  dict(yer='bobrek',b='**Böbrekler**. İki tane ve düşündüğünden yukarıda.',ex='Sırtta, son kaburgaların hizasında; belin üstü. “Böbreğim ağrıyor” denen bel ağrılarının çoğu aslında **kastır**.'),
  dict(yer='apandis',b='Şu ünlü **apandis**, parmak kadar bir çıkıntı.',ex='Karnın **sağ alt** köşesi. Ağrı çoğu kez göbekte başlar, saatler içinde oraya yerleşir: o zaman bekleme, hastaneye git.'),
  dict(yer='tiroid',b='Kelebek biçimli **tiroit** bezi.',ex='Boynun önünde, âdemelmasının hemen altında. Vücudun **hız ayarı**: 17. derste.')]),
 tani('İşine yarayan yer bilgisi',
  q3('Biri göğsünün ortasını tutuyor: “Üstümde **fil oturuyor** gibi, sol koluma vuruyor.” Ne yaparsın?',dict(**ET,a=bd('kalp','kalp',240,145,b=.82)),['Hemen 112’yi ararım','Midesi için çay yaparım','Yatırıp sabahı beklerim'],'Kalp ağrısı parmakla gösterilmez, **yumrukla** tarif edilir. Terleme, bulantı, çeneye yayılma da olur. Dakikalar kas demektir.',['','Kalp krizi mideyle çok karıştırılır; elemesi hekimin işi.','En pahalı bekleyiş.']),
  q3('Röntgen filminde kalp **sola** değil sağa kaymış görünüyor. İlk şüphen?',dict(**ET,a=ob('vubeden',240,145,org='akciger kalp',vur='kalp',b=.82,ad=0,ters=1)),['Film ters asılmış','Kalbi yer değiştirmiş','Akciğeri yok'],'On bin kişide bir organlar gerçekten **aynadaki gibi** ters doğar. Ama önce filme bakılır.',['','Olabilir ama çok seyrek; önce kolay açıklama.','O başka görünürdü.'])),tag='Öğren')

# ───────── 2
hucre=D('hucre','Otuz trilyon ev',8,
 A('En küçük canlı parça',
  T('Bedenin **hücrelerden** yapılmış. Çoğu, bir saç telinin kalınlığına beş tane sığacak kadar küçük. İçinde tarif kitabı, enerji santrali ve kapılı bir duvar var.',**ET,a=ob('vuhucre',240,150)),
  F('Gerçek bir hücre, elektron mikroskobunda. Laboratuvarda çoğalan bu soyun adı **HeLa**; 1951’de Henrietta Lacks’ten **izni sorulmadan** alındı. Pek çok aşı ve ilaç bu hücrelerle geliştirildi.','hela'),
  T('Sayın yaklaşık **30 trilyon**. Yüzde seksenden çoğu alyuvar: küçük, çok ve çekirdeksiz. Yanında bir o kadar da **bakteri** taşıyorsun; ama hepsi 200 gram.',yeni=1,**ET,a=cb(130,150,'senin hücren','30 trilyon',c='#d9704a',w=100),b=cb(330,180,'bakteri','38 trilyon',c='#8a6ab0',w=100))),
 B('kartlar','Kim ne kadar yaşar?',
  ZZ('Bağırsak duvarı','**3–5 gün**. Asit ve sürtünmeyle en çabuk yıpranan yer; sürekli yenilenir.',i='günler',a=ob('vuvillus',240,145)),
  F('**İki-üç hafta** içinde alttan yukarı itilir, ölür, dökülür. Evdeki tozun bir bölümü sensin.','deri','Derinin üstü','haftalar'),
  F('**120 gün**. Çekirdeği olmadığı için kendini onaramaz; dalakta ayıklanır. Yerine kemik iliği saniyede iki milyon yenisini yapar.','kan','Alyuvar','aylar'),
  ZZ('Kemik','İskeletin yavaş yavaş sökülüp yeniden örülmesi yaklaşık **on yıl** sürer.',i='yıllar',**ET,a=yazi(240,170,'🦴',100)),
  ZZ('Beyin kabuğu','Doğduğun hücrelerin çoğu **seninle yaşlanır**. Yeni bağlantı kurar, ama yenisi pek gelmez.',i='ömür boyu',**ET,a=ob('vunoron',240,145,ad=0))),
 dict(t='order',q='Küçükten büyüğe diz.',items=['Grip virüsü','Bakteri','Alyuvar','Yumurta hücresi','Bir saç telinin boyu'],ex='Virüs 0,1; bakteri 1–2; alyuvar 7–8; yumurta 100 **mikron** (binde bir milimetre). Yumurta hücresi, gözle görülebilen tek hücrendir.'),
 tani('Yenilenen beden',
  q3('Kemoterapi **hızlı bölünen** hücreleri vurur. Neden saç dökülür, mide bulanır, ağız yara olur?',dict(a=ob('vuvillus',240,145)),['Oralar da hızlı bölünen hücrelerdir','İlaç özellikle saçı hedefler','Hastalar az yemek yediği için'],'İlaç tümörü **adından** değil, hızından tanır. Saç kökü, bağırsak, ağız içi de hızlıdır; tedavi bitince çoğu geri gelir.',['','Hedefi saç değil.','İştahsızlık sonuçtur.']),
  q3('Güneş yanığından üç gün sonra derin **soyuluyor**. Ne oluyor?',dict(a=rs('deri',380)),['Hasarlı hücreler topluca atılıyor','Deri kuruduğu için çatlıyor','Güneş kremi kalıntısı çıkıyor'],'DNA’sı bozulan hücre **kendini öldürür**. Atlayanlar olursa yıllar sonra kansere dönebilir. Ben değişirse (biçim, renk, büyüme) göster.',['','Nem kremi rahatlatır, nedeni değildir.','Keşke yalnız o olsa.'])),tag='Öğren')

# ───────── 3
kalp=D('kalp','Yan yana iki pompa',10,
 A('Yumruk büyüklüğünde',
  T('Kalbin yumruğun kadar. Günde **100 bin** kez kasılır, dakikada beş litre basar: bütün kanın dakikada bir **tur** atar.',a=ob('vukalpc',240,145,ad=0)),
  T('Aslında tek pompa değil, **iki** pompa: sağ yarı kirli kanı akciğere, sol yarı temiz kanı bedene basar. Aralarında geçiş yok. Sol duvar daha kalın: yolu daha uzun.',a=ob('vukalpc',240,145,ad=1)),
  F('Londralı hekim William **Harvey** 1628’de hesapladı: kalp yarım saatte bedendeki kandan fazlasını basıyor. Bu kadar kan her an yapılamaz; demek ki **dönüyor**. O güne dek tükendiği sanılıyordu.','harvey'),
  F('Kanın sağdan sola **akciğerden** geçtiğini Şamlı hekim **İbnü’n-Nefîs** 1242’de yazmıştı. Notları yüzyıllarca unutuldu; 1924’te Berlin’de bir öğrenci buldu.','nefis')),
 dict(t='vukalp',h='Bir damla kanın turu',b='Bacaktan dönen, oksijeni bitmiş bir damla kansın. Sırayla **yedi durağa** dokun. Kapakçıklar tek yönlüdür.',ex='Lüp-düp sesi kapakçıkların **kapanışıdır**: önce iki oda arasındakiler, sonra damar çıkışındakiler. Doktor o sesi dinler: sızıntı varsa hışırtı duyulur.'),
 B('soru','Kalp hakkında dört soru',
  F('Kalp, içinden geçen kanı kullanamaz; kendi **ince damarları** vardır. Bunlardan biri yağ ve pıhtıyla tıkanınca, arkasındaki kas oksijensiz kalır. Damar iki saatte açılırsa kasın çoğu kurtulur.','stent','Kalp krizi nedir?'),
  ZZ('Çarpıntı ne zaman önemli?','Heyecan, kahve, ateş: olağan. **Bayılma**, göğüs ağrısı, nefes darlığı eşlik ediyorsa ya da nabız tamamen **düzensizse** beklemeden göster.',**HAS,a=ob('nabizcizgi',240,150,w=400,sn=4,gen=1)),
  ZZ('Elektriği nereden?','Sağ kulakçıkta küçük bir düğüm kendi kendine **ateşler**. Kalp bu yüzden bedenden çıkarılsa da bir süre atar. Pil, bu düğüm yavaşlayınca takılır.',a=ob('vukalpc',240,145,ad=0,akis=0),b=ob('daire',150,100,w=9,c='#ffd23a')),
  ZZ('Spor yapanın nabzı neden düşük?','Her atışta **daha çok** basar, daha az atması yeter. Dinlenirken maratoncuda 40, ortalama insanda 60–80.',a=cb(140,70,'sporcu','45',c='#2f8f6a',w=90),b=cb(330,115,'ortalama','72',c='#cf7a52',w=90))),tag='Öğren')

# ───────── 4
nabiz=D('nabiz','Kendi nabzın',8,
 B('adim','Nabzı bul',
  T('Şimdi kitap değil, **senin** bedenin. İki parmağınla, başparmağını kullanmadan.',**ET,a=kisi(240,240,s=1.3)),
  ZZ('Bilek','Başparmağının altındaki çukura **iki parmak** koy, hafif bastır. Çok bastırırsan damarı kapatırsın.',**ET,a=ob('cizgi',90,170,x2=390,y2=170,c='#eec3a2',w=62),b=ob('cizgi',240,150,x2=300,y2=60,c='#dba888',w=22),c=ob('cizgi',270,156,x2=330,y2=66,c='#dba888',w=22)),
  ZZ('Boyun','Bulamadıysan çene köşesinin altı. **Tek yana** dokun; iki yana birden bastırılmaz, beyne giden kan azalır.',**ET,a=bd('','',240,150,b=.82),b=ob('daire',232,64,w=7,c=K)),
  ZZ('Neden başparmak değil?','Başparmağın kendi nabzı da güçlüdür: **kendininkini** sayarsın.',**ET,a=yazi(240,150,'👍',90),b=ob('carpi',330,100,w=18)),giris=1),
 dict(t='vunabiz',asama='dinlen',h='Dinlenirken',b='Bir dakika sakin otur. Nabzını bul, her vuruşta aşağıdaki **büyük düğmeye** dokun.',ex='Yetişkinde dinlenirken 60–100 olağan kabul edilir; formda olanlarda 50’ler de olur. Bu sayıyı **sabah yataktan kalkmadan** ölçersen en doğrusu.'),
 A('Şimdi motoru zorla',
  T('Yirmi kez çömel kalk ya da merdiveni iki kat çık. Kasların oksijen ister; kalp hem **sıklaşır** hem her atışta daha çok basar. Beş litre, dakikada on beşe çıkar.',**ET,a=kisi(150,240,adim=1),b=cb(300,50,'otururken','5 L',c='#8a9aba'),c=cb(400,150,'koşarken','15–20 L',c=K)),
  T('Göğüs ağrısı, tanılı kalp hastalığı ya da bugün bir rahatsızlığın varsa bunu **atla**; yalnız oku.',yeni=1,**ET,a=yazi(240,165,'✋',90))),
 dict(t='vunabiz',asama='sonra',h='Hareketten hemen sonra',b='Beklemeden ölç: nabzı bul, her vuruşta dokun.',ex='Asıl bilgi şimdi geliyor: **bir dakika** sonra yeniden ölç. İlk dakikada 12’den çok düşüyorsa kalbin iyi toparlıyor. Düzenli yürüyüş bu sayıyı birkaç haftada iyileştirir.'),
 tani('Sayıyı oku',
  q3('Aynı kişi: bir ay önce merdiven sonunda nabzı **140**, şimdi 120. İlacı, kilosu aynı. Ne değişti?',dict(**ET,a=cb(150,130,'bir ay önce','140',c='#cf7a52',w=90),b=cb(330,110,'bugün','120',c='#2f8f6a',w=90)),['Kalbi her atışta daha çok basıyor','Kalbi yoruldu, yavaşladı','Merdiven kısaldı'],'Aynı işi **daha az atışla** yapıyor: kondisyonun evde ölçülen hâli. Tartıdan önce bu değişir.',['','Yorgun kalp hızlanır.','Binayı söktüler mi?']),
  q3('Ateşin 39. Otururken nabzın 105. Telaşlanmalı mısın?',dict(**HAS,a=kisi(240,240,yuz='uzgun'),b=yazi(360,110,'39 °C',34,K)),['Hayır, ateş nabzı yükseltir','Evet, bu kalp krizidir','Ateşle nabız ilgisizdir'],'Ateşte her derece nabzı yaklaşık **on atış** artırır. Ateş düşünce iner; inmiyorsa ya da nefes darlığı varsa ara.',['','Kriz ağrı ve terlemeyle gelir.','Metabolizma hızlanır.'])),tag='Yap')

# ───────── 5
tansiyon=D('tansiyon','İki sayının anlamı',10,
 A('Hortumdaki basınç',
  T('Kalp kasılınca damar duvarına vuran basınç: **büyük** tansiyon. İki atış arasında, kalp gevşerken kalan basınç: **küçük** tansiyon. 120/80, “on ikiye sekiz” demek.',a=ob('vudamar',240,140),b=yazi(240,270,'kasılırken 120, gevşerken 80',18)),
  T('Duvar sertleşir ya da daralırsa aynı kanı geçirmek için basınç **yükselir**. Ağrımaz, belli olmaz; yıllar içinde kalbi, böbreği, gözü, beyni yıpratır. Adı bu yüzden **sessiz**.',a=ob('vudamar',240,140,daral=1),b=yazi(240,270,'dar damar, yüksek basınç',18,K))),
 dict(t='vutans',h='Kulakla ölç',tur=[
  dict(sis=122,dia=78,b='Manşeti şişir: damar kapanır, ses yok. Hava inerken ilk “**tık**” büyük tansiyon, sesin **kesildiği** an küçük. Sesin kapalıysa ibrenin titremesini izle.',ex='Rus hekim Korotkov 1905’te buldu. “Tık”, kapalı damarın her atışta **bir an açılmasıdır**. Damar hiç sıkışmayınca kan sessiz akar.'),
  dict(sis=148,dia=94,b='Başka bir kişi. Aynı yöntem.',ex='Tek ölçümle hastalık denmez. Muayenede **140/90**, evde **135/85** ve üstü, **başka günlerde** de sürüyorsa yüksek tansiyon düşünülür.')]),
 B('kartlar','Doğru ölçmenin kuralı',
  ZZ('Beş dakika otur','Merdivenden sonra, konuşurken, idrar sıkışıkken ölçme: **10–20** fazla çıkar.',i='1',**HAS,a=ob('vuotur',190,242),b=ob('saat',400,80,w=30,n=.4)),
  ZZ('Kol kalp hizasında','Masaya koy. Kol aşağı sarkarsa yüksek, yukarıdaysa **düşük** çıkar.',i='2',**ET,a=bd('kalp','kalp',240,145,b=.82,ad=0),b=ob('cizgi',60,111,x2=420,y2=111,c=OR,w=2,dash=1)),
  ZZ('Ayaklar yerde','Bacak bacak üstüne atma, sırtını yasla. Manşet **çıplak kola**, dirseğin iki parmak üstüne.',i='3',**HAS,a=ob('vuotur',220,242)),
  ZZ('Bir hafta','Sabah ve akşam **ikişer** kez, yedi gün. İlk günü at, ortalamasını al. Doktora götürülecek şey bu listedir, tek sayı değil.',i='4',a=ob('belge',240,145,w=170,h=200,t='7 gün\nsabah–akşam',z1=18))),
 tani('Sayı ne diyor?',
  q3('Annen eczanede 158/92 ölçtürdü, evde bir hafta ortalaması **124/78**. En olası açıklama?',dict(**HAS,a=kisi(150,240,kad=1,c='#6a5a8a'),b=yazi(340,110,'eczane 158/92',22,K),c=yazi(340,160,'ev 124/78',22,Yy)),['Eczanede gerildi, acele etti','Evdeki alet mutlaka bozuk','Tansiyonu bir haftada iyileşti'],'Buna **beyaz önlük** etkisi denir. Tersi de var: muayenede normal, evde yüksek. İkisini de ancak ev ölçümü yakalar.',['','Şüphen varsa aleti muayeneye götürüp karşılaştır.','Bu kadar çabuk olmaz.']),
  q3('Tuzu azaltmak tansiyonu neden düşürür?',dict(a=ob('vudamar',240,140),b=yazi(240,270,'tuz suyu tutar',18)),['Tuz suyu tutar, damardaki hacim artar','Tuz damarı içeriden çizer','Tuz kalbi yavaşlatır'],'Türkiye’de kişi başı günlük tuz önerilen **5 gramın** yaklaşık iki katı. Çoğu tuzluktan değil: ekmek, peynir, zeytin, turşu, salça.',['','Kristal hâlde dolaşmaz.','Doğrudan yavaşlatmaz.'])),tag='Yap')

# ───────── 6
nefes=D('nefes','Hava nereye gidiyor?',9,
 A('Üzüm salkımı',
  T('Akciğer balon değil **süngerdir**. İçinde yarım milyara yakın hava keseciği var; açıp yaysan yaklaşık 70 metrekare: bir **daire** kadar.',**ET,a=ob('vualveol',240,150,ad=0)),
  T('Kesecik ile kılcal damarın arası saç telinin yüzde biri. Oksijen kana, karbondioksit havaya **kendiliğinden** geçer: çok olan yerden az olan yere.',a=ob('vualveol',240,150,ad=1)),
  T('Akciğerin kası yoktur. Altındaki kubbe biçimli **diyafram** aşağı inince göğüs genişler, hava içeri dolar. Hıçkırık, bu kasın ani kasılmasıdır.',yeni=1,**ET,a=ob('ciger',240,200,s=1.1))),
 dict(t='vunefes',h='Kaçı gerçekten yarıyor?',tur=[
  dict(olu=150,hedef=5,en=7.5,b='Her nefesin 150 mililitresi **borularda** kalır, işe yaramaz. Keseciklere dakikada 5 litre ulaştır, toplam 7,5 litreyi geçme.',ex='Dakikada 12–16 nefes, yarım litre: tam da **şu an yaptığın**. Bedenin en az yorulan çözümü kendi buluyor.'),
  dict(olu=350,hedef=5,en=9,b='Şimdi ağzında uzun bir **şnorkel** var: boşa giden bölüm 350 mililitre oldu.',ex='Sık ve küçük nefes alan dalgıç, borudaki **kendi havasını** solur. Bu yüzden şnorkeller kısadır; bir metrelik boruyla nefes alınmaz.'),
  dict(olu=150,hedef=30,en=36,b='**Koşuyorsun**: altı kat hava gerek. Toplam 36 litreyi geçme.',ex='Koşarken önce nefes **derinleşir**, sonra sıklaşır. Panikte tersi olur: hızlı ve sığ. Yavaşlatmanın yolu, verişi uzatmaktır.')]),
 tani('Nefes darlığı',
  q3('Yüksek bir dağdasın, hava **ince**. Oksijen yüzdesi aynı (yüzde 21), ama nefes nefesesin. Neden?',dict(zf=ob('fon',240,145,z=-9,c='#cfe0ee'),a=yazi(240,150,'🏔️',96)),['Basınç düşük, kana az oksijen geçiyor','Dağda oksijen yüzdesi yarıya iner','Soğuk hava akciğeri dondurur'],'Geçişi iten şey **basınçtır**. Beden birkaç günde daha çok nefes alır, haftalar içinde daha çok alyuvar yapar.',['','Yüzde değişmez, miktar azalır.','Hava burunda ısınır.']),
  q3('Kırk yıl sigara içmiş birinde keseciklerin duvarları yıkılıp **birleşmiş**: aynı hacim, az duvar. Ne kaybeder?',dict(**ET,a=ob('vualveol',240,150,ad=0)),['Oksijenin geçeceği yüzeyi','Nefes borusunun genişliğini','Yalnızca sesini'],'Bir büyük oda, yüz küçük odadan az **duvarlıdır**. Bu hasar geri dönmez; bırakmak ilerlemesini durdurur. Alo 171 ücretsiz.',['','Boru yerinde durur.','Ses telleri daha yukarıda.'])),tag='Yap')

# ───────── 7
kan=D('kan','Beş litre kargo',10,
 A('Kırmızı olan yalnız yarısı',
  F('Mikroskopta kan: yuvarlaklar **alyuvar**, aradaki minik mor noktalar **trombosit** (pıhtı yapan parçalar). Bin alyuvara bir **akyuvar** düşer.','plaket'),
  T('Tüpte bekletilirse ayrışır: altta alyuvar, ince bir akyuvar şeridi, üstte saman renkli **plazma**: su, tuz, şeker, protein.',yeni=1,**HAS,a=kt(240,90,'plazma %55',110,100,'#f2dc9a',z1=16),b=kt(240,144,'',110,8,'#fff'),c=kt(240,196,'hücreler %45',110,96,'#b5302a',z1=16,tc='#fff')),
  T('Alyuvarın içinde demirli bir protein var: **hemoglobin**. Akciğerde oksijeni tutar, dokuda bırakır. Demir yoksa hemoglobin az, soluk ve yorgunsun: **kansızlık**.',yeni=1,**ET,a=rs('kan',300))),
 B('zaman','Parmağını kestin',
  ZZ('0–30 saniye','Damar kendini **büzer**. Bu yüzden ilk an az kanar.',a=ob('vudamar',240,160,daral=.8,kesik=1)),
  ZZ('1 dakika','Trombositler yırtığa **yapışır**, birbirini çağırır: geçici tıkaç.',a=ob('vudamar',240,160,kesik=1,tikac=1)),
  ZZ('5 dakika','Kandaki proteinler zincirleme çalışır, **ağ** örer. Alyuvarlar ağa takılır: pıhtı. Bu yüzden yaraya beş dakika **bakmadan** bastır; her kaldırışta ağı yırtarsın.',a=ob('vudamar',240,160,kesik=1,tikac=1,ag=1)),
  ZZ('Günler','Kabuk altında yeni deri. İş bitince beden pıhtıyı **eritir**. Pıhtı yanlış yerde (bacakta, kalpte) oluşursa hastalık olur.',a=ob('vudamar',240,140))),
 dict(t='vukan',h='Kimin kanı kime?',tur=[
  dict(al='A+',b='Hastanın grubu **A Rh(+)**. Alyuvarında olmayan bir işaret **görmemeli**. Uyan bütün torbaları seç.',ex='A+ hasta dört gruptan alabilir. Yine de mümkünse **aynı** grup verilir ve önce ikisi tüpte karıştırılıp denenir.'),
  dict(al='0−',b='Hastanın grubu **0 Rh(−)**: üstünde hiçbir işaret yok.',ex='0 negatif herkese **verebilir**, yalnız kendi grubundan **alabilir**. Türkiye’de yirmi beş kişiden biri. Acilde ilk çıkan torba o olduğu için hep aranır.'),
  dict(al='B−',b='Kazadan gelen hasta **B Rh(−)**. Dolapta sekiz grup da var.',ex='İşareti aşan torba yok sayılır: B− ve 0−. Yanlış kan, dakikalar içinde alyuvarları **parçalatır**; bileklikteki isim bu yüzden üç kez okunur.')]),
 tani('Kan bilgisi iş başında',
  q3('Anne **A**, baba **B** grubu; çocuk **0** çıktı. Komşu fısıldıyor. Ne dersin?',dict(**ET,a=kisi(130,240,kad=1,c='#2f76a8',t='A'),b=kisi(230,240,c='#c88a20',t='B'),c=kisi(340,240,boy='cocuk',c='#8a9a8a',t='0')),['Olur: ikisi de gizli 0 taşıyabilir','Olamaz, test tekrarlanmalı','Çocuğun grubu sonra değişir'],'Her insan iki harf taşır: A0 olan **A görünür**. İkisi de 0’ını verirse çocuk 00 olur. Olasılık dörtte bir.',['','Kan grubu babalığı kanıtlamaz.','Grup ömür boyu aynıdır.']),
  q3('Kan bağışında yarım litre verdin. Hangisi en **geç** yerine gelir?',dict(**HAS,a=kisi(150,240),b=kt(340,120,'450 ml',90,110,'#b5302a',tc='#fff')),['Demir deposu, iki üç ay','Su bölümü, bir gün','Trombositler, birkaç gün'],'Suyu aynı gün, alyuvarı bir ayda. **Demir** yavaş dolar: erkekler 90, kadınlar 120 günde bir bağışlayabilir.',['','Suyu ilk o tamamlar.','Kısa ömürlü ve çabuktur.'])),tag='Yap')

# ───────── 8
sindirim=D('sindirim','Bir lokmanın üç günü',9,
 B('adim','Ağızdan sona',
  T('Yediğin tost önce **parçalanır**, sonra emilir, artanı atılır. Yaklaşık dokuz metrelik bir boru.',**ET,a=bd('mide bagirsak karaciger pankreas','',240,145,b=.82)),
  ZZ('Ağız: yirmi saniye','Diş yüzeyi çoğaltır, tükürük **nişastayı** kesmeye başlar. Ekmeği uzun çiğne: tatlılaşır.',**ET,a=yazi(240,160,'🥪',90)),
  ZZ('Mide: iki dört saat','Asit mikrobu öldürür, **proteini** çözer. Yağlı yemek geç boşalır. Mide kendini üç günde bir yenilenen bir sümükle korur.',**ET,a=bd('mide','mide',240,145,b=.82)),
  ZZ('İnce bağırsak: üç beş saat','Asıl iş burada. **Safra** (karaciğerden) yağı sabun gibi dağıtır, pankreasın suyu her şeyi keser; duvar parmak parmak emer.',a=ob('vuvillus',240,145)),
  ZZ('Kalın bağırsak: bir iki gün','Suyu geri alır. Trilyonlarca **bakteri** senin sindiremediğin lifi yer, karşılığında hücrelerini besleyen asitler ve gaz üretir.',**ET,a=ob('vubag',150,140,cubuk=1,c='#6a9a4a'),b=ob('vubag',250,170,c='#8a4a9a'),c=ob('vubag',350,130,cubuk=1,c='#c85a7a')),giris=1),
 A('Tenis kortu değil',
  F('İnce bağırsağın gerçek kesiti. Bu **parmaklar** ve üstlerindeki minik fırçalar yüzeyi altmış kattan fazla büyütür. Kitaplarda “tenis kortu” yazar; 2014’te yeniden ölçüldü: **30 metrekare**, iki odalık halı.','bagirsak'),
  F('Bir de ünlü bir deney. Ülserin nedeni stres sanılıyordu. Avustralyalı hekim **Barry Marshall** 1984’te bu bakteriyi (Helicobacter) **içti**, midesi iltihaplandı, antibiyotikle iyileşti. 2005’te Nobel aldı.','tukuruk')),
 fms('Kim, neyi, nerede?','Besinin en çok işlendiği yeri bul.',[('a','Ağız ve mide'),('i','İnce bağırsak'),('k','Kalın bağırsak')],
  ('🥩','Etin proteinini asitte çözmeye başlamak','a','Mide asidi limon suyundan **daha ekşidir**.','Asit nerede?'),
  ('🧈','Tereyağını safrayla dağıtıp emmek','i','Safra kesesi alınanlar yaşar; safra **sürekli damlar**, çok yağlıda zorlanırlar.','Safra nereye akar?'),
  ('🥬','Senin parçalayamadığın lifi bakterilere yedirmek','k','Gaz bunun **işaretidir**. Lifi birden değil, yavaş yavaş artır.','Bakteriler nerede çok?'),
  ('🍚','Pirincin şekerini kana geçirmek','i','Tokken gözün kapanır: kan bir süre **bağırsakta** meşgul.','Parmaklar nerede?'),
  ('💧','Artıktan suyu geri almak','k','Hızlı geçerse ishal, yavaş kalırsa **kabızlık**.','Son istasyon.')),
 tani('Karnın konuşuyor',
  q3('Hangisi “bekle geçer” **değil**, hekim ister?',dict(**ET,a=bd('mide bagirsak','bagirsak',240,145,b=.82)),['Siyah, katran gibi dışkı','Baklagil sonrası gaz','Sınav sabahı ishal'],'Siyah ve yapışkan dışkı, yukarıda **sindirilmiş kan** olabilir. Kırmızı kan, açıklanamayan kilo kaybı, altı haftayı geçen değişim de gösterilir. (Demir hapı da siyahlatır.)',['','Bakterilerin iyi çalışıyor.','Bağırsağın kendi sinir ağı var, strese karışır.']),
  q3('Yoğurdun içindeki **canlı** bakteriler midedeki asitten nasıl geçer?',dict(**ET,a=ob('vubag',240,150,cubuk=1,c='#6a9a4a',w=30)),['Çoğu ölür, bir bölümü geçer','Asit bakterilere etki etmez','Hepsi bağırsağa ulaşıp yerleşir'],'Geçenler genellikle **misafirdir**, birkaç günde gider. Yerleşik olanları asıl besleyen, yediğin lifin çeşididir.',['','Asidin asıl işi mikrop öldürmek.','Yerleşmek zordur.'])),tag='Öğren')

# ───────── 9
seker=D('seker','Kandaki şeker',9,
 A('Bir çay kaşığı',
  T('Bütün kanında dolaşan şeker yalnız **bir çay kaşığı** kadar. Azalırsa beyin sersemler, çoğalırsa damar yıpranır. Beden bu çizgiyi gün boyu tutar.',**ET,a=yazi(240,150,'🥄',100)),
  T('Yemekten sonra şeker yükselir. Pankreas **insülin** salar: hücrelerin kapısını açan anahtar. Şeker içeri girer, fazlası karaciğerde ve kasta depolanır.',yeni=1,**ET,a=ob('vuhucre',330,150,w=74,ad=0),b=yazi(110,90,'🔑',44),c=ob('ok',140,110,x2=230,y2=140,w=5,t='insülin'),d=yazi(110,200,'🍬',40)),
  T('**Tip 1** diyabette anahtar yapılamaz; insülin iğneyle verilir. **Tip 2**’de anahtar var, kilit paslanmıştır: hücre dinlemez. Tip 2, on hastanın dokuzu.',yeni=1,**ET,a=kt(130,140,'Tip 1\nanahtar yok',180,90,'#f2ddd0',z1=20),b=kt(345,140,'Tip 2\nkilit paslı',180,90,'#dfe6f2',z1=20))),
 dict(t='vuseker',h='Kahvaltını kur',b='Sofradan seç, eğriyi izle. Tepe **140’ı** aşmasın, seni öğlene dek tok tutsun, enerjisi yetsin. (Sağlıklı bir yetişkin için basit model.)',ex='Yasak yiyecek yok, **eşlik** var: simit tek başına bir sivri tepe, peynir ve yürüyüşle bir tepecik. Herkesin eğrisi biraz farklıdır.'),
 B('kartlar','Eğriyi yassılatan dört şey',
  ZZ('Sıra','Aynı tabak: önce **sebze ve protein**, sonra ekmek. Mide yavaş boşalır.',i='sofra',**ET,a=yazi(110,160,'🥗',60),b=yazi(240,160,'🥚',60),c=yazi(370,160,'🍞',60),d=ob('ok',150,140,x2=200,y2=140,w=4),e=ob('ok',280,140,x2=330,y2=140,w=4)),
  ZZ('Yürüyüş','Yemekten sonra 10–15 dakika. Çalışan kas şekeri **insülinsiz** de çeker.',i='hareket',**ET,a=kisi(240,240,adim=1,s=1.2)),
  ZZ('Kas','Şekerin en büyük deposu kastır. Kas azalınca depo **küçülür**; kırk yaşından sonra direnç egzersizi bunun için.',i='depo',**ET,a=yazi(240,160,'💪',90)),
  ZZ('Uyku','Birkaç gece dört beş saat uyku, sağlıklı gençlerde bile hücreleri insüline **sağırlaştırır**.',i='gece',a=ob('vuuyku',240,145))),
 tani('Belirti ve sayı',
  q3('Çok su içiyor, sık idrara çıkıyor, zayıflıyor, hep yorgun. 12 yaşında. Ne yaparsın?',dict(**ET,a=kisi(200,240,boy='cocuk',yuz='uzgun',s=1.5),b=yazi(340,150,'💧',60)),['Bugün şekerine baktırırım','Yaz sıcağına veririm','Vitamin başlarım'],'Bu dörtlü **tip 1 diyabetin** klasik tablosudur; günler içinde ağırlaşabilir. Parmak ucundan bir damla kan yeter.',['','Sıcakta idrar azalır, artmaz.','Zaman kaybettirir.']),
  q3('**HbA1c** denen test, açlık şekerinden neyi fazla söyler?',dict(**ET,a=rs('kan',300)),['Son üç ayın ortalamasını','O sabahki şekeri','Yediğin son yemeği'],'Şeker, alyuvardaki hemoglobine yapışır ve hücre ölene dek kalır: 120 günlük bir **kara kutu**. 5,7 altı olağan, 6,5 ve üstü diyabet düşündürür.',['','Onu açlık şekeri söyler.','Bir öğün onu kıpırdatmaz.'])),tag='Yap')

# ───────── 10
arit=D('arit','Karaciğer ve böbrek',9,
 A('Kimya fabrikası',
  T('**Karaciğer** bağırsaktan gelen kanı ilk karşılayan gümrüktür: zehri etkisizleştirir, şekeri depolar, protein, pıhtı faktörü ve safra üretir. Üçte ikisi alınsa aylar içinde **eski boyuna** döner.',**ET,a=bd('karaciger','karaciger',240,145,b=.82)),
  T('Ama işi sırayla yapar. Bir kadeh içkiyi yaklaşık **bir saatte** temizler; kahve, soğuk duş, kusmak hızlandırmaz. Fazlası beklerken beyni ve karaciğeri yakar.',yeni=1,**ET,a=yazi(115,150,'🍷🍷🍷',44),b=ob('ok',232,140,x2=290,y2=140,w=5),c=yazi(385,150,'3 saat +',34,K)),
  T('Ağrı kesici **parasetamol** da burada temizlenir. Yetişkin için günde en çok 4 gram; soğuk algınlığı tozları, haplar, şuruplar aynı maddeyi taşır, farkında olmadan **üst üste** biner.',yeni=1,**HAS,a=kt(120,130,'hap\nparasetamol',130,80,z1=16),b=yazi(210,140,'+',36),c=kt(300,130,'toz\nparasetamol',130,80,z1=16),d=yazi(240,220,'kutuların arkasını oku',18,K))),
 B('adim','Böbrek: at, sonra geri al',
  T('Her böbrekte bir milyon minik süzgeç var. Akılları tersinden çalışır: önce **her şeyi** dışarı at, sonra lazım olanı geri al.',**ET,a=bd('bobrek mesane','bobrek',240,145,b=.82)),
  ZZ('Süz','Günde **180 litre** sıvı süzülür: kanın suyu günde altmış kez geçer.',a=cb(240,190,'süzülen','180 L',c='#e0c06a',w=110)),
  ZZ('Geri al','Suyun yüzde 99’u, şekerin tümü, tuzun gerektiği kadarı **geri** emilir.',a=cb(160,190,'süzülen','180 L',c='#e0c06a',w=100),b=cb(330,186,'geri alınan','178,5 L',c='#8fb8c8',w=100)),
  ZZ('Kalan','Bir buçuk litre idrar: üre, fazla tuz, ilaç artıkları. **Rengi** su durumunu söyler: açık saman rengi iyi, koyu sarı “iç”.',**{f'k{i}':kt(90+i*75,140,'',64,100,c) for i,c in enumerate(['#fbf6d8','#f4e59a','#e8c74a','#d29a24','#a8641a'])},t=yazi(130,225,'yeterli',17,Yy),u=yazi(370,225,'su iç',17,K)),giris=1),
 tani('Temizlik ekibinden haber',
  q3('“Karaciğer **detoksu**” yazan bir çay satılıyor. Ne sorarsın?',dict(**ET,a=bd('karaciger bobrek','karaciger',240,145,b=.82)),['Hangi zehri, ne kadar attığı ölçülmüş mü?','Kaç günde etkisini gösterir?','Aç karnına mı içilir?'],'Karaciğer ve böbrek zaten bu işi yapıyor. Bazı bitkisel ürünler ise karaciğeri **bozabilir**; ilaç kullanıyorsan mutlaka söyle.',['','Bu, işe yaradığını varsayar.','Bu da öyle.']),
  q3('Tansiyonu ve şekeri olan babanın hiçbir şikâyeti yok. Böbreğine neden **yılda bir** baktırmalı?',dict(**ET,a=bd('bobrek','bobrek',240,145,b=.82)),['Böbrek yüzde sekseni gidene dek susar','Böbrek hastalığı hep ağrıyla başlar','Taş düşürmesi kolaylaşsın diye'],'Kanda **kreatinin**, idrarda **protein**: iki ucuz test. Erken yakalanırsa yıllarca yavaşlatılır; geç kalırsa diyaliz.',['','Tam tersine, çoğu sessizdir.','Test taş düşürmez.'])),tag='Öğren')

# ───────── 11
savun=D('savun','Sur, nöbetçi, sel',9,
 A('Savaş her gün',
  F('Bağırsağında yaşayan **bakteri**. Çoğu dost; yanlış yere (idrar yoluna, kana) geçerse düşman. Bedeninin işi mikrobu yok etmek değil, **yerinde tutmak**.','ekoli'),
  T('İlk savunma **duvardır**: deri, mide asidi, burun kılı, sümük, gözyaşı. Mikropların neredeyse tamamı burada durur. Kesik, bu duvardaki deliktir.',yeni=1,**ET,a=kt(240,190,'deri',420,70,'#eec3a2',z1=22),b=ob('vubag',110,100),c=ob('vubag',240,90,cubuk=1,c='#6a9a4a'),d=ob('vubag',370,104,c='#c85a7a')),
  F('Duvar aşılırsa **nöbetçiler** gelir. Bu bir nötrofil: çok parçalı çekirdekli akyuvar. Kandan dışarı sızar, mikrobu **yutar**, birkaç günde ölür. İrin dediğin şey onların cesetleridir.','beyaz')),
 B('zaman','Parmağına kıymık battı',
  ZZ('Dakikalar','Dokudaki nöbetçi **makrofaj** yabancıyı tanır, alarm kimyasalları salar.',**ET,a=ob('vubag',200,150,cubuk=1,c='#6a9a4a'),b=ob('daire',320,150,w=46,c='#e8dcc0')),
  ZZ('Saatler','Damarlar **genişler** ve sızdırır: kızarıklık, sıcaklık, şişlik, ağrı. Adı **iltihap**. Rahatsız eder ama askerin geçeceği yolu açan odur.',a=ob('vudamar',240,140),b=yazi(240,266,'kırmızı · sıcak · şiş · ağrılı',18,K)),
  ZZ('Bir iki gün','Nötrofiller toplanır. İltihap küçülüyorsa **kazanıyorsun**.',a=rs('beyaz',230)),
  ZZ('Alarm','Kızarıklık her gün **genişliyor**, çizgi gibi kola yayılıyor, ateş çıkıyorsa kaybediyor: hekime git. Kenarını kalemle çiz, büyüyüp büyümediğini gör.',**ET,a=ob('cizgi',60,170,x2=420,y2=170,c='#eec3a2',w=70),b=ob('daire',130,170,w=30,c='#d9604a'),c=ob('cizgi',160,170,x2=350,y2=164,c='#d9604a',w=7),d=ob('halka',130,170,w=34,h=3,c='#2f5a8a'))),
 fms('Virüs mü, bakteri mi?','Antibiyotik yalnız bakteriye etki eder. İşe yarar mı?',[('e','Antibiyotik işe yarar'),('h','Yaramaz')],
  ('🤧','Nezle: burun akıntısı, hapşırık','h','Virüs. **Zaman**, sıvı, dinlenme. Akıntının yeşile dönmesi tek başına bakteri demek değildir.','200’den çok virüs yapar.'),
  ('🚽','Yanarak, sık sık idrara çıkma','e','Çoğu kez bağırsaktan gelen **bakteri**. İdrar tahliliyle doğrulanır.','İlk resimdeki dost.'),
  ('🤒','Grip: birden yüksek ateş, kırgınlık','h','Virüs. Risk grubunda ilk iki günde **virüs ilacı** verilebilir; o antibiyotik değildir.','Aşısı her yıl değişen.'),
  ('😖','Hızlı testle doğrulanmış beta mikroplu boğaz','e','Test şart: boğaz ağrılarının çoğu **virüstür**.','“Beta” bir bakteri adı.'),
  ('💊','Komşunun kalan yarım kutusu “iyi geldi”','h','Yarım kür, dayanıklı bakterileri **seçer**. Kalan ilaç eczaneye.','Kimin için yazılmış?')),
 tani('Direnç',
  q3('Doktor yedi günlük antibiyotik verdi, **üçüncü gün** iyileştin. Ne yaparsın?',dict(**HAS,a=kt(240,140,'7 gün',150,90,z1=30)),['Kesmeden önce hekime sorarım','Hemen bırakır, kalanı saklarım','İyi geldi, iki katına çıkarım'],'Bazı hastalıklarda kısa kür de yeter, bazılarında **yetmez**; kararı sen değil hekim verir. Saklanan yarım kutu, bir sonraki yanlış kullanımdır.',['','Saklamak direncin en kolay yolu.','Doz, etkiyi değil yan etkiyi artırır.']),
  q3('Bakteri antibiyotiğe “**alışır**” mı?',dict(**ET,**{f'b{i}':ob('vubag',80+i*65,150,cubuk=1,c='#c8372d' if i==4 else '#6a9a4a',w=15) for i in range(6)}),['Hayır: dayanıklı olan sağ kalıp çoğalır','Evet, her bakteri zamanla öğrenir','Evet, insan bedeni alışır'],'Milyonda bir dayanıklı zaten vardır. İlaç ötekileri öldürünce **meydan ona kalır**. Doğal seçilim, bir haftada.',['','Tek bir bakteri öğrenmez, ölür.','Direnen sen değilsin, bakteri.'])),tag='Öğren')

# ───────── 12
hafiza=D('hafiza','Bir kez gördüğünü unutmayan',9,
 A('Özel birlikler',
  T('Nöbetçiler herkese aynı saldırır. Bir de **uzmanlar** var: lenfositler. Her biri doğuştan **tek bir şekli** tanır. Milyarlarca farklı şekil hazır bekler.',**ET,**{f'a{i}':ob('daire',90+(i%6)*60,100+(i//6)*70,w=22,c=c) for i,c in enumerate(['#c8574a','#3f7fa8','#6a9a4a','#c88a20','#8a6ab0','#4a9a9a','#a85a7a','#7a8a3a','#5a6ab0','#b06a3a','#3a8a6a','#9a5a5a'])}),
  T('Mikrop gelince ona uyan lenfosit **çoğalır**: günde birkaç kat. Bir haftada milyonlarcası, mikroba yapışan **antikorlar** döker. İlk hastalıkta yatakta geçirdiğin hafta, bu arama ve çoğalma süresidir.',yeni=1,**ET,**{f'a{i}':ob('daire',240+round(70*((i%5)-2)*.9),80+(i//5)*50,w=16,c='#3f7fa8') for i in range(15)}),
  T('Savaş bitince çoğu ölür, birkaçı **yıllarca** kalır: hafıza. Aynı mikrop yeniden gelirse cevap iki günde hazırdır; sen fark etmezsin bile.')),
 dict(t='vuantikor',h='Anahtarı bul',tur=[
  dict(anti=[2,0,3,1,2],sec=[[2,0,3,1,2],[2,1,3,0,2],[0,2,1,3,1],[2,0,1,3,2],[1,0,3,1,3],[3,0,2,1,2]],b='Üstte mikrobun yüzeyi. Hangi antikorun dişleri bu çıkıntılara **tam oturur**?',ex='Bedenin bu aramayı **deneyerek** yapar: her lenfosit düğümde mikroba gösterilir, uyan çoğaltılır. İlk seferinde bir hafta sürer.'),
  dict(anti=[1,3,0,2,3],sec=[[1,3,0,2,3],[1,3,2,0,3],[3,1,0,2,1],[1,2,0,3,3],[0,3,0,2,2]],b='Başka bir mikrop, başka bir yüzey.',ex='Kızamık geçiren ömür boyu korunur, çünkü kızamığın yüzeyi neredeyse **hiç değişmez**. Aşısı da bu yüzden iki dozda biter.'),
  dict(anti=[1,3,1,2,0],eski=1,sec=[[1,3,1,2,0],[1,3,0,2,3],[1,0,1,2,3],[3,1,1,0,2],[0,3,1,1,0]],b='**Aynı** mikrop bir yıl sonra yüzeyinin iki dişini değiştirdi. Geçen yılın antikoru (1‑3‑0‑2‑3) artık gevşek.',ex='Grip her yıl böyle **kılık değiştirir**; aşısı da bu yüzden her sonbahar yenilenir. Eski antikor tam tutmaz ama hastalığı **hafifletir**.')]),
 A('Aşı: provası yapılmış savaş',
  T('Aşı, mikrobun **zararsız bir parçasını** ya da tarifini gösterir. Lenfosit çoğalır, hafıza kalır; hastalığı geçirmeden. Koldaki ağrı ve bir günlük kırgınlık, provanın sesidir.',**HAS,a=dr(140),b=kisi(310,240),c=yazi(225,130,'💉',44)),
  T('Hafıza bazı aşılarda **solar**. Yetişkin için: tetanos–difteri **on yılda bir**. Grip her yıl; zatürre aşısı 65 yaş üstüne ve süreğen hastalara. Aile hekimin listene bakar.',yeni=1,a=ob('belge',240,145,w=200,h=210,t='aşı kartı\ntetanos: 10 yıl\ngrip: her yıl',z1=18))),
 tani('Uygula',
  q3('Bahçede paslı çivi battı. Son tetanos aşın **on iki** yıl önce. Yarayı yıkadın. Sonra?',dict(**ET,a=yazi(150,160,'🔩',70),b=yazi(330,140,'12 yıl',40,K)),['Aynı gün sağlık ocağına giderim','Pas değil toprak bulaştırır, geçerim','Yara morarırsa giderim'],'Tetanos mikrobu **toprakta** yaşar, pasta değil; ama paslı çivi toprakta durur. Zehri antikorla durur, o da ancak **önceden** varsa.',['','Tam da toprak yüzünden tehlikeli.','Tetanos yaradan değil, çene kilitlenmesinden anlaşılır; geç olur.']),
  q3('Alerjide polen **zararsız** olduğu hâlde burnun akar. Ne oluyor?',dict(**ET,a=yazi(150,160,'🌼',70),b=kisi(320,240,yuz='uzgun')),['Savunma yanlış hedefi tanıdı','Polen bir tür mikroptur','Bağışıklık zayıfladı'],'Zayıflık değil, **yersiz güç**. Aynı hatayı kendi dokusuna yaparsa tip 1 diyabet, Haşimoto gibi hastalıklar olur. “Bağışıklık güçlendirici” sözüne bu gözle bak.',['','Bitki tozudur.','Tam tersi, fazla çalışıyor.'])),tag='Yap')

# ───────── 13
ates=D('ates','Ateş kötü mü?',7,
 A('Termostat',
  T('Beyninin altında bir **termostat** var; ayarı 36,5–37,5. Üşürsen titretir, ısınırsan terletir. Mikrop alarmı gelince ayarı **bilerek** yükseltir: 39.',**ET,a=bd('beyin','beyin',150,145,b=.82,ad=0),b=yazi(360,120,'37 → 39',38,K)),
  T('Ayar 39’a çekilince sen 37’desindir: **üşürsün**, titrersin, yorgana girersin. Ayar düşünce tersi olur: terlersin. Ateşin seyri budur.',yeni=1,**ET,a=kisi(140,240,yuz='uzgun',salla=1),b=yazi(140,80,'üşüme: yükseliyor',18,MV),c=kisi(340,240),d=yazi(340,80,'terleme: düşüyor',18,OR)),
  T('Biraz ateş savunmaya **yardım eder**: çoğu mikrop sıcağı sevmez, akyuvar hızlanır. İlaç sayıyı değil, **seni** rahatlatmak için verilir.')),
 fms('Bekle mi, git mi?','Ateşli biri için beş durum. Hangisi hekim ister?',[('b','Evde izle'),('h','Bugün hekim'),('a','112 / acil')],
  ('👶','İki aylık bebek, 38,2','a','Üç aydan küçükte 38 ve üstü **her zaman** acildir; savunması henüz kurulmadı.','Yaşına bak.'),
  ('🧒','Beş yaşında, 38,7, oynuyor, su içiyor','b','Sayıdan çok **hâline** bak. Sıvı ver, ince giydir.','Oynuyor mu?'),
  ('🧑','Ateş üçüncü günü geçti, öksürük koyulaştı','h','Zatürre araştırılır.','Günler uzuyor.'),
  ('🥶','Ateş, ense sertliği, basınca solmayan mor döküntü','a','**Menenjit** şüphesi: dakika sayılır.','Üçü bir arada.'),
  ('👵','Seksen yaşında, 37,9, birden kafası karıştı','a','Yaşlıda ağır enfeksiyon **az ateşle**, bilinç bulanıklığıyla gelir.','Ateş düşük, asıl belirti ne?')),
 tani('Eski usuller',
  q3('Ateşli çocuğu **sirkeli suyla** ovalıyorlar. Neden vazgeçmeli?',dict(**ET,a=kisi(150,240,boy='cocuk',yuz='uzgun',s=1.5),b=yazi(320,160,'🧴',70)),['Deriden emilir, titretip ateşi yükseltir','Kokusu rahatsız eder','Sirke pahalıdır'],'Alkol ve sirke **zehirleyebilir**; soğuk su da titremeyi başlatır, termostat inat eder. Ilık su, ince giysi, bol sıvı.',['','Asıl sorun koku değil.','Ucuz olması güvenli yapmaz.']),
  q3('Havale geçiren (ateşten kasılan) çocuğa ilk ne yapılır?',dict(**HAS,a=kisi(240,240,boy='cocuk',yuz='saskin',s=1.5)),['Yan yatırır, saate bakarım','Ağzına kaşık sokarım','Kollarından sıkıca tutarım'],'Dili yutulmaz. Çevresini boşalt, **yan çevir**; beş dakikayı geçerse ya da ilk kezse 112. Çoğu kalıcı iz bırakmaz.',['','Diş kırar, soluğunu tıkar.','Kasılma tutularak durmaz.'])),tag='Yap')

# ───────── 14
sinir=D('sinir','Saniyede yüz metre',9,
 A('Kablo ve kıvılcım',
  T('Sinir hücresi: dinleyen dallar, bir gövde, uzun bir **kablo**. En uzunu belinden ayak parmağına bir metre. Üzerindeki yağlı kılıf sayesinde haber saniyede **yüz metre** gider.',**ET,a=ob('vunoron',240,145)),
  T('Haber elektrikle gelir, boşluğu **kimyayla** geçer. İlaçların, kahvenin, sigaranın beyne etki ettiği yer bu minik aralıktır.'),
  T('Sıcağa değen el, sen “sıcak!” demeden çekilir: karar **omurilikte** verilir. Buna **refleks** denir. Beyne haber sonra gider; acı bir an geç gelir, çünkü onun kablosu yavaştır.',yeni=1,**ET,a=bd('beyin','',150,145,b=.82,ad=0),b=ob('cizgi',150,64,x2=150,y2=190,c='#e0a030',w=6),c=yazi(340,130,'kısa yol:\nomurilik',20,OR),d=ob('ok',284,130,x2=170,y2=140,w=4))),
 dict(t='vutepki',h='Tepki süren',b='İki bölüm. Önce kutu **yeşil** olunca dokun. Sonra ok hangi yönü gösterirse o düğmeye. En kötü deneme sayılmaz.',ex='Basit tepki 200–300 milisaniye. **Seçmek** genellikle 50–150 milisaniye ekler: beynin düşünme süresini az önce ölçtün. Uykusuzluk ve alkol ikisini de uzatır.'),
 B('kartlar','Üç ayrı sinir takımı',
  ZZ('İstemli','Kolunu kaldır. Beyin kabuğu, omurilik, kas: **sen** karar verdin.',i='sen',**ET,a=kisi(240,240,el=1,s=1.3)),
  ZZ('Kaç ya da savaş','Kalp hızlanır, göz bebeği açılır, sindirim durur. Bir köpek kovalarken iyi; bir **e-posta** için gereksiz.',i='gaz',**ET,a=kisi(150,240,adim=1,yuz='saskin'),b=yazi(340,170,'🐕',66)),
  ZZ('Dinlen ve sindir','Tersini yapan fren. En kolay düğmesi **uzun nefes verişi**: kalp o sırada yavaşlar. Nefes kursunda denemesi var.',i='fren',**ET,a=ob('ciger',240,200,s=1.1))),
 tani('Uyuşan bacak',
  q3('Bacak bacak üstüne oturdun, ayağın **uyuştu**. Ne sıkıştı?',dict(**ET,a=ob('vunoron',240,145,ad=0)),['Dizin yanından geçen sinir','Ayağın toplardamarı','Baldır kası'],'Kablonun beslenmesi kesildi, haber gitmedi. Açılınca önce karışık sinyaller gelir: **karıncalanma**.',['','Kan da azalır, ama uyuşma sinirin işi.','Kas uyuşmaz, yorulur.']),
  q3('Birinin yüzünün yarısı düştü, kolu kalkmıyor, konuşması bozuldu; **on dakikada geçti**. Ne yaparsın?',dict(**HAS,a=kisi(240,240,yuz='uzgun')),['Yine de 112’yi ararım','Geçtiyse dinlendiririm','Tansiyon ilacını artırırım'],'Geçici inme, büyüğünün **habercisidir**; riski ilk iki günde en yüksek. Saatini not et: pıhtı çözen ilaç **dört buçuk saat** içinde verilir.',['','Asıl fırsat şimdi.','Kendi başına düşürmek zarar verebilir.'])),tag='Yap')

# ───────── 15
beyin=D('beyin','Bir buçuk kiloluk oda',9,
 A('Az yer, çok fatura',
  F('Canlı bir beynin **emar** kesiti. Dıştaki kıvrımlar düşünen kabuk, içteki beyaz bölüm kablolar, ortadaki siyahlık beyin suyu. Ağırlığın yüzde ikisi, enerjinin **yüzde yirmisi**.','mri'),
  T('86 milyar sinir hücresi, her biri binlerce komşuya bağlı. Kafatası karanlıktır; beyin ışığı görmez, sesi duymaz. Yalnız kablolardan gelen işaretlere bakıp dünyayı **tahmin** eder.',yeni=1,**GECE,a=ob('vubeyin',240,140,s=.72),**{f'k{i}':ob('cizgi',240+round(110*math.cos(i*.785)),140+round(100*math.sin(i*.785)),x2=240+round(165*math.cos(i*.785)),y2=140+round(128*math.sin(i*.785)),c='#e0a030',w=3) for i in (0,1,3,4,5,6,7)})),
 B('kartlar','Mahalleler',
  ZZ('Alın','Plan, karar, **kendini tutma**. En geç olgunlaşan yer: yirmili yaşların ortası.',i='önde',**ET,a=ob('vubeyin',210,140,vur='alin'),b=yazi(400,150,'🧭',60)),
  ZZ('Ense','**Görme**. Kafanı arkaya vurunca yıldız görmenin nedeni.',i='arkada',**ET,a=ob('vubeyin',210,140,vur='ense'),b=yazi(400,150,'👁️',60)),
  ZZ('Şakak','Ses, dil, **anı**. Denizatı biçimli küçük bir parça, bugünü yarına taşır; Alzheimer’da ilk o yıpranır.',i='yanda',**ET,a=ob('vubeyin',210,140,vur='sakak'),b=yazi(400,150,'📖',60)),
  ZZ('Beyincik','Denge ve **ustalık**: bisiklet, piyano, klavye. Alkol önce burayı bozar; polis bu yüzden çizgide yürütür.',i='altta',**ET,a=ob('vubeyin',210,140,vur='beyincik'),b=yazi(400,150,'🚲',60)),
  ZZ('Beyin sapı','Nefes, kalp, uyanıklık. Kapanırsa hayat biter: **beyin ölümü** budur, koma değildir.',i='dipte',**ET,a=ob('vubeyin',210,140,vur='sap'),b=yazi(400,150,'🔌',60))),
 fms('Beyin efsaneleri','Doğru mu?',[('d','Doğru'),('e','Efsane')],
  ('🔟','Beynimizin yalnız yüzde onunu kullanırız','e','Bir gecede bile **hepsi** çalışır. Yüzde onu zedelense fark ederdin.','Bu kadar pahalı bir organ boş durur mu?'),
  ('↔️','Sağ beyinliler sanatçı, sol beyinliler mantıkçı olur','e','İki yarı arasında 200 milyon kablo var; her işte **birlikte** çalışır.','Emar taramalarında böyle insan bulunmadı.'),
  ('🔁','Yetişkin beyni yeni bağlantı kurabilir','d','Londra taksicilerinin yol ezberlerken **anı bölgesi** büyüdü.','Yeni bir şey öğrendin mi bugün?'),
  ('📱','Aynı anda iki işe tam dikkat verilebilir','e','Beyin hızla **geçiş** yapar; her geçişte hata ve zaman kaybı.','Mesaj yazarken yürüyen birini izle.'),
  ('😴','Uykuda anılar pekişir','d','Gündüz öğrenilen, gece **yeniden oynatılır**.','On dokuzuncu derste.')),
 tani('Kafanı koru',
  q3('Maçta kafasını çarptı; bayılmadı ama **aynı soruyu** soruyor. “İyiyim, oynarım” diyor.',dict(**KIR,a=kisi(240,240,yuz='saskin')),['Oyundan alırım, yalnız bırakmam','Bayılmadıysa oynar','Uyutmadan sabaha dek beklerim'],'Bu bir **sarsıntıdır**. İyileşmeden ikinci darbe çok tehlikelidir. Kusma, artan baş ağrısı, uyku hâli, güçsüzlük olursa acil.',['','Sarsıntıların çoğunda bayılma olmaz.','Uyumak yasak değil; kötüleşme izlenir.']),
  q3('Yetmişinde birinin **unutkanlığı** ne zaman kaygı verir?',dict(**ET,a=kisi(150,240,sac='#d8d8dc'),b=yazi(340,150,'🔑',60)),['Bildiği yolda kaybolursa','Gözlüğünü arıyorsa','Bir ismi sonradan hatırlıyorsa'],'Anahtarın yerini unutmak yaştır; anahtarın **neye yaradığını** unutmak başka. İşitme kaybını düzeltmek, yürümek, insan içinde olmak riski azaltır.',['','Hepimiz ararız.','Geri geliyorsa depo sağlam.'])),tag='Öğren')

# ───────── 16
goz=D('goz','Göz ile kulak',10,
 A('Kamera değil, tahminci',
  F('Göz doktorunun gördüğü: gözünün **arkası**. Işığa duyarlı bu tabaka retina. Sağdaki parlak daire, bütün kabloların çıktığı kapı; orada **ışık hücresi yok**. Demek her gözünde bir delik var.','goz'),
  T('Fark etmezsin: öteki göz tamamlar, tamamlayamazsa beynin **uydurur**. Şimdi kendi deliğini bul.',yeni=1,**ET,a=ob('daire',240,140,w=80,c='#c86a3a'),b=ob('daire',300,130,w=15,c='#ffe9b0'),c=ob('halka',300,130,w=22,h=3,c='#fff'),d=yazi(385,96,'kablo çıkışı',16),e=ob('cizgi',318,120,x2=345,y2=100,c=G1,w=2))),
 dict(t='vukor',h='Kör noktan',tur=[
  dict(tip='nokta',b='**Sol** gözünü kapat. Sağ gözünle yalnız **artıya** bak. Telefonu 15–20 santime getir, noktayı yavaşça sağa kaydır. Bir an yok olacak.',ex='Işık tam kablo çıkışına düştü. Orada bir şey olmadığını değil, orada bir **eksik** olduğunu bile görmedin.'),
  dict(tip='cizgi',b='Aynı şey, bu kez nokta mavi bir **çizginin** ortasında. Kaybolunca çizgiye ne oluyor?',ex='Çizgi **kesiksiz** görünür. Beynin boşluğu çevresine bakarak doldurdu. Gördüğün dünyanın küçük bir bölümü her an böyle uydurulur.')]),
 A('Kulak: titreşen kıllar',
  T('Ses zarı titretir; bedenin en küçük üç kemiği titreşimi büyütür. İçteki **salyangozda** 15 bin kadar kıllı hücre, her biri kendi notasını dinler. Girişteki ince, sondaki kalın sesi.',**ET,a=yazi(130,160,'👂',90),**{f'k{i}':ob('cizgi',260+i*22,190,x2=260+i*22,y2=190-16-i*7,c='#8a6ab0',w=5) for i in range(8)},t=yazi(335,225,'ince → kalın',16)),
  T('Bu hücreler **yenilenmez**. 85 desibel (gürültülü trafik) sekiz saat, her 3 desibel fazlasında süre **yarıya** iner. Kulaklıkta tam ses, 100 desibel: on beş dakika.',yeni=1,a=cb(100,170,'85 dB','8 saat',c='#2f8f6a'),b=cb(200,120,'88 dB','4 saat',c='#8fa84a'),c=cb(300,75,'94 dB','1 saat',c='#d9a030'),d=cb(400,34,'100 dB','15 dk',c=K))),
 dict(t='vuduy',h='Kaç hertze kadar?',b='Telefonun sesini **orta** ayarda tut. Çal, duyarsan işaretle, daha ince sese geç. En son duyduğunu bul.',ex='Telefon hoparlörü 16 binden sonra zayıftır; bu bir **oyun**, işitme testi değil. Yaşla ince uç kapanır. Konuşmayı anlamakta zorlanan ise gerçek teste gitsin.'),
 tani('Duyuların bakımı',
  q3('Hangisi **aynı gün** göz doktoru ister?',dict(a=rs('goz',240)),['Birden başlayan ışık çakması ve perde','Akşamları göz kuruluğu','Kırkından sonra yakını görememek'],'Çakma, uçuşan noktalar, bir kenardan inen **perde**: retina yırtılıyor olabilir. Saatler içinde dikilirse görme kurtulur.',['','Göz kırpmayı ve ekran molasını dene.','Mercek sertleşir; gözlük yeter.']),
  q3('Uçak inerken kulağın **tıkanıyor**. Yutkunmak neden açar?',dict(**ET,a=yazi(150,160,'✈️',70),b=yazi(330,160,'👂',70)),['Kulağı genze bağlayan boru açılır','Kulak kiri yumuşar','Zar deliniyor'],'Zarın iki yanındaki **basınç** eşitlenir. Bebeğe inerken emzik ya da biberon ver; nezleyken uçmak ağrıtır.',['','Kir başka bir tıkanma.','Tam tersine, delinmesini önler.'])),tag='Yap')

# ───────── 17
iskelet=D('iskelet','Kemik, kas, kaldıraç',9,
 A('İskelet ölü değil',
  F('Aralık 1895: Wilhelm **Röntgen** eşinin elini çekti; ilk kez canlı birinin kemiği görüldü. Parmaktaki koyu halka alyansı. Bu kemik ölü bir iskelet değil, **canlı** bir organ.','hertha'),
  T('Kemik betona benzer: mineral sertlik, protein **esneklik** verir. İçinde hücreler sürekli söker ve örer. **Yük** gören yer kalınlaşır, yatan insanda ve astronotta erir.',a=cb(140,120,'yürüyen','kalın',c='#d8cba8',w=90),b=cb(330,70,'yatan','ince',c='#d8cba8',w=90)),
  T('Bebekte 300’e yakın kemik vardır, yetişkinde **206**: bazıları kaynar. En sağlam oldukları yaş otuz civarı; sonrası, o güne dek **biriktirdiğini** korumaktır: güneş (D vitamini), kalsiyum, yük.',yeni=1,**ET,a=kisi(110,240,boy='cocuk'),b=kisi(230,240),c=kisi(350,240,sac='#d8d8dc')),
  T('Kas yalnız **çeker**, itemez. Bu yüzden çift çalışır: pazı büker, arkadaki açar. Kemikler kaldıraç, eklem destek noktası.',yeni=1,**ET,a=yazi(240,160,'💪',100))),
 dict(t='vubel',h='Beline kaç kilo?',tur=[
  dict(kg=15,en=25,b='**15 kiloluk** bir kutu. İki sürgüyle duruşunu düzelt; en alttaki diske binen yük sınırı aşmasın.',ex='Belin arkasındaki kasın kolu yalnız **beş santim**. Kutu yarım metre uzaktaysa kas on kat çekmek zorunda. Yakın tut, dizden kalk.'),
  dict(kg=20,en=45,bol=1,b='Bu kez kutu derin bir **bagajın** dibinde: 45 santimden fazla yaklaşamıyorsun. Yükü de bölebilirsin.',ex='Ağırlığı değiştiremiyorsan mesafeyi, mesafeyi değiştiremiyorsan **ağırlığı** değiştir. Önce kendine kaydır, sonra kaldır; dönerken belini değil **ayağını** çevir.')]),
 B('kartlar','Bel, diz, boyun',
  ZZ('Bel ağrısı','Yüz kişiden doksanında **birkaç haftada** geçer. Yatmak uzatır; yürümek iyileştirir. Emar çoğu kez gerekmez: ağrısı olmayanların da yarısında “fıtık” görünür.',i='en sık',**ET,a=kisi(240,240,yuz='uzgun')),
  ZZ('Ne zaman acil?','Bacakta **güçsüzlük**, idrarı tutamama ya da yapamama, makat çevresinde uyuşma. Aynı gün.',i='alarm',a=yazi(240,150,'!',150,K)),
  ZZ('Burkulma','Buz **sarılı** olarak 15 dakika, sargı, yukarıda tut; iki üç gün sonra yavaş yavaş kullan. Dört adım basamıyorsan ya da kemiğin üstü ağrıyorsa film.',i='bilek',**ET,a=yazi(240,160,'🧊',90)),
  ZZ('Kas yapmak','Yük, protein ve **uyku**. İlk haftaların gücü kastan değil, sinirin kası daha iyi çağırmasındandır.',i='büyüme',**ET,a=yazi(240,160,'🏋️',90))),
 tani('Kırılmadan önce',
  q3('Altmış beş yaşında kadın, basit bir düşmeyle bileğini kırdı. Alçıdan sonra **asıl** soru nedir?',dict(**ET,a=kisi(240,240,kad=1,sac='#d8d8dc')),['Kemik erimesi var mı?','Alçı kaç gün kalacak?','Hangi elini kullanıyor?'],'Ayakta dururken düşüp kırılan kemik **ince** demektir. Kemik ölçümü, ilaç, evde kilim ve ışık düzeni: sıradaki kırık **kalça** olmasın.',['','O zaten söylenir.','Önemli ama asıl soru değil.']),
  q3('Ertesi gün gelen **kas tutulması** nedendir?',dict(**ET,a=yazi(240,160,'🏃',90)),['Küçük kas hasarı ve onarımı','Kasta kalan laktik asit','Terlerken üşütme'],'Laktik asit bir saatte **temizlenir**. Ağrı en çok yokuş inmek gibi “frenleyen” harekette olur; ikinci seferde azalır, çünkü beden uyarlanır.',['','Eski ve yaygın bir yanlış.','Üşütmekle ilgisi yok.'])),tag='Yap')

# ───────── 18
hormon=D('hormon','Kana atılan mektuplar',8,
 A('Yavaş posta',
  T('Sinir telefondur: hızlı, tek adrese. **Hormon** mektuptur: kana bırakılır, bütün bedeni dolaşır, yalnız **adresi olan** hücre açar. Etkisi dakikalar ya da yıllar sürer.',**ET,a=bd('tiroid pankreas bobrek beyin','',240,145,b=.82)),
  T('Birkaç gramlık bezler, damla damla. Tiroit hormonunun bir yıllık ihtiyacın **bir çay kaşığından** azdır.')),
 B('kartlar','Beş mektup',
  ZZ('Tiroit','Bütün hücrelerin **rölantisi**. Az: üşüme, kabızlık, kilo, uyku hâli. Çok: çarpıntı, zayıflama, terleme. Test: TSH.',i='hız',**ET,a=bd('tiroid','tiroid',240,145,b=.82)),
  ZZ('Adrenalin','Böbreğin tepesinden saniyeler içinde. Alerji şokunda uyluğa vurulan **iğne** de budur.',i='alarm',**ET,a=yazi(240,160,'⚡',90)),
  ZZ('Kortizol','Sabah **uyandırır**, stresle artar. Aylarca yüksek kalırsa tansiyon, şeker, uyku bozulur.',i='gün düzeni',**ET,a=yazi(240,160,'🌅',90)),
  ZZ('Melatonin','Karanlıkta salınır: “gece oldu” haberi. Uyku ilacı değil **saat ayarıdır**; ekranın ışığı geciktirir.',i='gece',**GECE,a=yazi(240,150,'🌙',90)),
  ZZ('Östrojen ve testosteron','Ergenliği başlatır, kemiği ve kası korur. Kadında **elli** dolayında birden azalır: menopoz; ateş basması, kemik kaybı.',i='ömür',**ET,a=kisi(170,240,kad=1),b=kisi(310,240))),
 fms('Hangi mektup?','Belirtiden hormonu tahmin et.',[('t','Tiroit'),('i','İnsülin'),('m','Melatonin'),('a','Adrenalin')],
  ('🥶','Yazın bile üşüyor, saçı dökülüyor, ağırlaştı','t','Yavaşlamış rölanti. Tek bir **kan testi** söyler.','Kim hız ayarıydı?'),
  ('✈️','Tokyo’dan döndü, gece üçte dimdik','m','Saati hâlâ orada. Sabah **ışığı** ayarı çevirir.','Kim gece haberini verir?'),
  ('😨','Arabayla kayınca eli titredi, ağzı kurudu','a','Tehlike geçse de on beş dakika **kanda** kalır.','Saniyeler içinde kim gelir?'),
  ('🥤','Çok susuyor, tatlıdan sonra uyku basıyor','i','Dokuzuncu dersteki kilit ve anahtar.','Şekerin kapısını kim açar?')),
 tani('Doğru soru',
  q3('Yorgunsun; internette “**hormon dengeleyici**” satılıyor. En sağlam adım?',dict(**ET,a=kisi(150,240,yuz='uzgun'),b=kt(340,150,'denge\nkapsülü',110,110,'#dfe8cf',z1=18)),['Kan sayımı ve TSH istetirim','Kapsülü bir ay denerim','Tuzu keserim'],'Yorgunluğun en sık bulunan nedenleri: uyku, **demir**, tiroit, depresyon. Üçü ölçülür. “Denge” diye bir hormon yok.',['','Neyi dengelediğini soran olmadı.','İyi alışkanlık, ama nedeni aramaz.']),
  q3('Alerji şoku (arı, fıstık): dil şişiyor, ses kısılıyor. Çantada **adrenalin kalemi** var, sen kararsızsın.',dict(**HAS,a=kisi(240,240,yuz='saskin')),['Uyluğa vurur, 112’yi ararım','Önce alerji hapı verip beklerim','Su içiririm'],'Hap yarım saatte etki eder, soluk yolu **dakikada** kapanır. Gecikmenin zararı, gereksiz vurmanın zararından çok büyüktür.',['','Hap yardımcıdır, kurtarıcı değil.','Yutamayabilir.'])),tag='Öğren')

# ───────── 19
uyku=D('uyku','Gece vardiyası',10,
 B('adim','Bir gecenin çizimi',
  T('Uyku kapanmak değildir; beynin **vardiya** değiştirmesidir. Uyku laboratuvarında geceni şöyle çizerlerdi.',a=ob('vuuyku',240,145,ilk=0)),
  ZZ('İlk saat','Hafiften **derine** iner. Büyüme hormonu salınır, onarım yapılır. Bu saatte uyandırılan nerede olduğunu bilmez.',a=ob('vuuyku',240,145,ilk=1.6)),
  ZZ('Doksan dakikalık tur','Derin, hafif, **rüya**. Bir tur yaklaşık doksan dakika; gecede dört beş kez.',a=ob('vuuyku',240,145,ilk=3.4)),
  ZZ('Sabaha doğru','Derin uyku biter, rüya **uzar**. Rüyada kasların kilitlidir. Altı saatte kalkarsan kaybın çoğu rüyadandır.',a=ob('vuuyku',240,145,ilk=8)),giris=1),
 A('İki sarkaç',
  T('Uyanık kaldıkça beyinde **adenozin** birikir: uyku baskısı. Uyku onu temizler. İkinci sarkaç, ışıkla ayarlanan **iç saat**. İkisi buluşunca gözün kapanır.',a=cb(130,40,'08.00','',c='#8a6ab0'),b=cb(240,110,'16.00','',c='#8a6ab0'),c=cb(350,180,'23.00','',c='#8a6ab0'),d=yazi(120,70,'biriken\nadenozin',18)),
  T('**Kafein** adenozinin oturacağı koltuğa oturur. Yorgunluk gitmez, **haberi** gelmez. Yarısı beş saatte temizlenir. Bir deneyde yatmadan altı saat önceki yüksek doz uykudan **bir saat** çaldı; kimse fark etmedi.',yeni=1,**ET,a=kt(130,170,'koltuk',110,60,'#cbb5e4'),b=yazi(130,120,'☕',52),c=kt(340,170,'boşta',110,60,'#f2ddd0'),d=yazi(340,120,'😴',52))),
 dict(t='vukahve',h='Günün kahveleri',b='07 ile 22 arası bir saate dokun, içeceğini koy. Dört hedefi birden tuttur. (Bir fincan için ortalama kafein.)',ex='Sabah büyük, öğle yanına küçük, **öğleden sonra ikiden** sonra hiç. Bazı insanlar kafeini iki kat yavaş yıkar: hamilelikte ve bazı ilaçlarla da öyle.'),
 tani('İyi uyumak',
  q3('Yirmi dakikadır yatakta dönüyorsun. En iyi hamle?',dict(**GECE,a=yazi(240,150,'🛏️',90)),['Kalkar, loş ışıkta sıkıcı bir şey yaparım','Saate bakıp kaç saat kaldığını hesaplarım','Telefonda bir bölüm izlerim'],'Beyin yatağı “**dönüp durulan yer**” diye öğrenmesin. Uykun gelince geri yat; sabah yine aynı saatte kalk.',['','Hesap, alarm hormonunu çağırır.','Işık saati geri alır, dizi merakı uzatır.']),
  q3('Eşi söylüyor: “Çok **horluyor**, bazen nefesi duruyor.” Gündüz direksiyonda uyukluyor.',dict(**GECE,a=ob('ciger',240,200,s=1.1)),['Uyku testine girmeli','Yan yatsa yeter','Akşam bir kadeh rahatlatır'],'**Uyku apnesi**: boğaz gecede yüzlerce kez kapanır. Tansiyonu, kalbi ve trafiği bozar; maske ve kilo ile düzelir.',['','Hafifte yardım eder; duraklama varsa ölçülmeli.','Boğaz kaslarını daha da gevşetir.'])),tag='Yap')

# ───────── 20
tahlil=D('tahlil','Tahlil kâğıdını okumak',11,
 A('Aralık ne demek?',
  T('Kâğıtta üç şey yazar: senin sonucun, **birim** ve “referans aralığı”. O aralık, sağlıklı insanların **yüzde 95’ini** içine alır. Demek sağlıklıların yirmide biri dışarıda kalır.',a=ob('belge',150,145,w=150,h=210,t='Hemoglobin\n13,4 g/dL\n12–16',z1=16),b=yazi(350,120,'%95 içeride',22,Yy),c=yazi(350,165,'%5 dışarıda, sağlıklı',18,OR)),
  T('Yirmi ayrı test yaptırırsan, tamamen sağlıklı olsan bile **en az birinin** dışarı taşma olasılığı yüzde 64. Bir yıldız işareti hastalık değildir; **desen** ve gidişat önemlidir.',yeni=1,**{f'k{i}':ob('daire',90+(i%10)*33,120+(i//10)*44,w=12,c=K if i==13 else '#8fb87a') for i in range(20)}),
  T('Aralık laboratuvara, yaşa, cinsiyete göre **değişir**. Kendi kâğıdındaki sayıyı, kendi kâğıdındaki aralıkla karşılaştır; internetteki tabloyla değil.')),
 dict(t='vutahlil',h='Üç kâğıt',tur=[
  dict(b='Otuz yaşında kadın, aylardır **yorgun**, merdivende nefesi kesiliyor. Önce aralık dışındaki satırlara dokun.',sat=[['Hemoglobin',10.8,12,16,'g/dL'],['Alyuvar boyu (MCV)',72,80,100,'fL'],['Ferritin (demir deposu)',6,15,150,'ng/mL'],['Akyuvar',6.5,4,10,'bin/µL'],['Trombosit',310,150,400,'bin/µL']],soru='Üçü birden düşük: kan az, alyuvarlar **küçük**, depo boş. En uygun okuma?',o=['Demir eksikliği kansızlığı','Mikrobik bir enfeksiyon','Pıhtılaşma bozukluğu'],no=['','Enfeksiyonda **akyuvar** kıpırdardı; o olağan.','Trombosit aralığın içinde.'],ex='İş burada bitmez: demir **neden** eksik? Yoğun âdet, yetersiz alım, midede gizli kanama. Hapı, çayla değil **C vitaminiyle** al; çay emilimi keser.'),
  dict(b='Kırk yaşında erkek, iki gündür **39 ateş**, yan ağrısı, titreme.',sat=[['Akyuvar',15.2,4,10,'bin/µL'],['Nötrofil oranı',86,40,75,'%'],['CRP (iltihap)',96,0,5,'mg/L'],['Hemoglobin',14.6,13,17,'g/dL'],['ALT (karaciğer)',24,0,40,'U/L']],soru='Nöbetçiler çoğalmış, iltihap göstergesi **yirmi kat**. Hangisi?',o=['Bakteri enfeksiyonu','Demir eksikliği','Karaciğer yağlanması'],no=['','Hemoglobin olağan.','ALT aralığın içinde.'],ex='CRP “iltihap var” der, **nerede** olduğunu söylemez. Yan ağrısı böbreği düşündürür; idrar tahlili ve kültürü yönü gösterir. On birinci ders.'),
  dict(b='Elli beş yaşında, şikâyeti yok; **yıllık kontrol**.',sat=[['Açlık şekeri',131,70,100,'mg/dL'],['HbA1c (3 aylık)',6.8,4,5.7,'%'],['Kreatinin (böbrek)',0.9,0.6,1.2,'mg/dL'],['TSH (tiroit)',2.1,0.4,4.2,'mIU/L'],['Sodyum',140,136,145,'mmol/L']],soru='İki ayrı şeker ölçüsü birden yüksek. Doktora ne diyerek gidersin?',o=['Diyabet olabilir, doğrulayalım','Böbreğim bozulmuş','Dün tatlı yedim, sayılmaz'],no=['','Kreatinin olağan. Ama şeker yıllar içinde böbreği yorar.','Açlık şekerini oynatabilir; **üç aylık** ortalamayı değil.'],ex='Belirti yokken yakalamanın değeri bu: göz, böbrek, ayak henüz sağlam. Ölçüm **başka bir gün** yinelenir, sonra plan yapılır.')]),
 B('kartlar','Doktora hazırlan',
  ZZ('Üç cümle','**Ne** var, **ne zamandır**, neyle artıp azalıyor? İlk otuz saniyede bunu söyle.',i='1',**HAS,a=dr(150),b=kisi(320,240)),
  ZZ('Liste','İlaçların, takviyelerin, alerjin, ailedeki hastalıklar. Telefonunda **hazır** dursun. e-Nabız eski sonuçlarını saklar.',i='2',a=ob('belge',240,145,w=170,h=210,t='ilaçlar\nalerji\naile',z1=20)),
  ZZ('Üç soru','“Bu **ne** olabilir? Ne yapmalıyım? **Hangi durumda** geri geleyim?”',i='3',**HAS,a=kisi(150,240),b=ob('balon',260,110,t='ne zaman geri geleyim?')),
  ZZ('Check-up tuzağı','Her şeye baktırmak daha güvenli değil: gereksiz test, gereksiz bulgu, gereksiz **ameliyat** doğurur. Yaşına uygun olan yeter.',i='4',**{f'k{i}':ob('daire',90+(i%10)*33,120+(i//10)*44,w=12,c=K if i in(4,13,17) else '#8fb87a') for i in range(20)})),tag='Yap')

# ───────── 21
bakim=D('bakim','Bakım takvimi',9,
 A('Işık yanmadan',
  T('Arabada ışık yanınca servise gidersin. Bedende çoğu şey **ışık yakmadan** ilerler: tansiyon, şeker, bazı kanserler. Tarama, belirtiyi beklemeden bakmaktır.',**HAS,a=kisi(150,240),b=dr(320)),
  T('Türkiye’de üç kanser için **ücretsiz** tarama var: aile hekimi, KETEM ve gezici araçlarda. Yaşı gelene SMS de gönderiliyor. (Aralık 2026 bilgisi.)',yeni=1,a=kt(90,140,'meme',120,80,'#f2ddd0',z1=20),b=kt(240,140,'rahim\nağzı',120,80,'#e6ddf2',z1=20),c=kt(390,140,'kalın\nbağırsak',120,80,'#dfe8cf',z1=20))),
 B('zaman','Yaşa göre',
  ZZ('20’ler, 30’lar','Tansiyon yılda bir. Tetanos on yılda bir. Kadında **30’dan** 65’e: rahim ağzı için HPV testi, **beş yılda bir**.',**ET,a=kisi(170,240,kad=1),b=kisi(310,240)),
  ZZ('40’lar','Kadında 40–69: **iki yılda bir** mamografi. Kan şekeri ve kolesterol; fazla kilo ya da ailede varsa daha erken.',**ET,a=kisi(170,240,kad=1,c='#7a5a7a'),b=kisi(310,240,c='#5a6a4a')),
  ZZ('50’ler, 60’lar','50–70, kadın erkek: **iki yılda bir** dışkıda gizli kan, on yılda bir kolonoskopi. Polip, kansere dönmeden alınır.',**ET,a=kisi(170,240,kad=1,sac='#b8b8bc'),b=kisi(310,240,sac='#b8b8bc')),
  ZZ('65 sonrası','Grip her yıl, zatürre aşısı. **Kemik**, işitme, görme. Evde kilim, basamak, gece lambası. İlaç listesi yılda bir **sadeleştirilir**.',**ET,a=kisi(170,240,kad=1,sac='#e0e0e4'),b=kisi(310,240,sac='#e0e0e4'))),
 fms('En çok yıl kazandıran','Büyük araştırmalarda ömre etkisi: büyük mü, küçük mü?',[('b','Büyük'),('k','Küçük ya da belirsiz')],
  ('🚭','Sigarayı bırakmak','b','Kırkından önce bırakan, kaybın **onda dokuzunu** geri alır. Yaklaşık on yıl.','En güçlü tek adım.'),
  ('🚶','Haftada 150 dakika tempolu yürüyüş','b','Günde yirmi dakika. Kazancın çoğu **sıfırdan aza** geçişte.','Kalp dersini hatırla.'),
  ('💊','Eksiği olmayanda multivitamin','k','Eksikte ilaç, fazlada **pahalı idrar**. A ve D’nin fazlası zararlı.','Böbrek fazlasını ne yapar?'),
  ('🧂','Tansiyonu düşürmek','b','Her 10 birim düşüş, inme riskini **dörtte bir** azaltır.','Sessiz olan.'),
  ('🥤','“Detoks” kürü','k','Karaciğer ve böbrek **ücretsiz** yapıyor.','Onuncu ders.'),
  ('👭','Yalnız yaşamamak, dostlarla görüşmek','b','Uzun süreli yalnızlığın etkisi, bazı araştırmalarda **fazla kiloyla** aynı boyda.','Beyin dersinin sonu.')),
 tani('Karar',
  q3('Taramada dışkıda **gizli kan** çıktı. Ne anlama gelir?',dict(**ET,a=bd('bagirsak','bagirsak',240,145,b=.82)),['Kolonoskopi gerekir','Kanser olduğum anlamına gelir','Test bozuktur, yok sayarım'],'On kişinin çoğunda **basur** ya da polip çıkar. Polip o sırada alınır. Tarama testi “hasta” demez, “**bakılsın**” der.',['','Çoğu kez değil. Ama baktırmadan bilinmez.','Yok saymak testin bütün faydasını siler.']),
  q3('Hiçbir şikâyeti olmayan otuz yaşındaki arkadaşın “**bütün vücut emarı**” çektirmek istiyor.',dict(a=rs('mri',210)),['Yararı gösterilmedi, zararsız leke bulur','Mutlaka çektirsin','Radyasyonu çok, ondan sakıncalı'],'On kişiden dokuzunda **bir şey** görünür; çoğu önemsiz. Ardından kaygı, iğne, ameliyat gelir. Emarda radyasyon yoktur; sorun **bilginin fazlası**.',['','Sağlıklı insanda yaşamı uzattığı gösterilmedi.','Radyasyon tomografide var.'])),tag='Öğren')

# ───────── 22
sinav=D('sinav','Kendi kullanma kılavuzun',9,
 dict(t='vuyer',h='Yazısız harita',tur=[
  dict(yer='pankreas',b='**İnsülini** yapan organ.',ex='Pankreas: midenin arkasında saklanır.'),
  dict(yer='dalak',b='Yaşlı **alyuvarları** ayıklayan süzgeç; karna sert darbede en çok yırtılan organ.',ex='Dalak: solda, kaburgaların altında.'),
  dict(yer='bagirsak',b='Yemeğin asıl **emildiği** yer.',ex='İnce bağırsak: 30 metrekarelik parmaklar.'),
  dict(yer='mesane',b='Böbreklerin süzdüğünü **bekleten** torba.',ex='Mesane: yarım litreye kadar esner.')]),
 fms('Oyunların dersi','Hangi alıştırma öğretti?',[('n','Nefes'),('b','Bel'),('a','Antikor'),('t','Tahlil')],
  ('📏','Yükü değiştiremiyorsan mesafeyi değiştir','b','Kasın kolu beş santim.','Kutu nerede duruyordu?'),
  ('🌬️','Sık ve sığ yerine seyrek ve derin','n','İlk 150 mililitre hep boruda kalır.','Şnorkel.'),
  ('🧩','Düşman kılık değiştirirse eski anahtar gevşer','a','Grip aşısı bu yüzden her yıl.','Beş diş.'),
  ('📄','Tek yıldıza değil, desene bak','t','Yirmi testte bir taşma olağan.','Üç kâğıt.')),
 kk('Evin sağlık nöbetçisi, bir cumartesi','Beden konuşuyor',
  dict(z='Sabah',b='Baban 62 yaşında, “kolum uyuşuyor, göğsüm **sıkışıyor**, üşüttüm herhâlde” diyor. Terli ve soluk.',a=dict(**ODA,a=kisi(140,240,t='sen'),b=kisi(330,240,sac='#b8b8bc',yuz='uzgun',t='baban')),
   o=[['112’yi arar, oturturum','Doğru. Yürütme, araba kullandırma. Alerjisi yoksa 112 aspirin çiğnetmeni söyleyebilir.'],['Arabayla ben yetiştiririm','Yolda kalbi durursa yapabileceğin bir şey yok. Ambulans, içinde **şok cihazı** olan odadır.']]),
  dict(z='Öğle',b='Yeğenin 38,6; oynuyor, su içiyor. Annesi **antibiyotik** soruyor.',a=dict(b=kisi(330,240,boy='cocuk',s=1.4,sac='#3a2416',yuz='mutlu',t='yeğenin')),
   o=[['Bugün izleyelim, hâli bozulursa hekim','Oynayan, içen çocukta sayı ikinci sıradadır.'],['Evde kalan yarım şişeyi verelim','Virüse işlemez, dirence yarar.']]),
  dict(z='Akşam',b='Kendi tahlilin geldi: yirmi satır, **bir** yıldız. Sodyum 146 (136–145).',a=dict(b=ob('belge',330,140,w=130,h=170,t='1 yıldız',z1=18)),
   o=[['Not eder, kontrolde sorarım','Yirmi testte bir küçük taşma beklenen şey.','son','Sakin ve hazır'],['Geceyi arama motorunda geçiririm','Sabaha karşı altı ölümcül hastalığın olur; sodyumun hâlâ 146.','son','Uykusuz bir gece']]),
  ex='Üç durum, üç hız: **dakikalar**, saatler, haftalar. Bedeni bilmek, hangisinde olduğunu anlamaktır.'),
 tani('Son bakış',
  q3('Bu kurstan tek bir **sayı** yazacaksın buzdolabına. Hangisi en çok işine yarar?',dict(a=ob('belge',240,145,w=170,h=200)),['112 ve kendi tansiyonum','30 trilyon hücre','206 kemik'],'Bir de liste ekle: ilaçların, alerjin, kan grubun. Acil anda **aklın değil** kâğıdın konuşur.',['','Güzel bir bilgi, acilde işe yaramaz.','Hepsi yerinde olduğu sürece sorun yok.'])
  ,q3('Yarın bedenin için **ne** yaparsın?',dict(**ET,a=kisi(240,240,adim=1,s=1.2)),['Yemekten sonra yürürüm','Bütün tahlilleri yaptırırım','Özel bir arınma kürü alırım'],'Kalp, şeker, bağırsak, uyku, ruh hâli: beş derse birden dokunan tek ilaç. **Ücretsiz**, yan etkisi az.',['','Yaşına uygun olan yeter.','Karaciğerin ve böbreğin mesaide.'])),tag='Yap')

ID='insan-vucudu'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='İnsan vücudu',sub='',cat='saglik',icon='🫀',theme='kirmizi',hero='vucut',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Harita ve hücre','Neredeler, neden yapılmışlar?',[harita,hucre]),
 ('Bölüm 2: Pompa ve hava','Kalp, nabız, tansiyon, nefes, kan.',[kalp,nabiz,tansiyon,nefes,kan]),
 ('Bölüm 3: Yakıt ve arıtma','Sindirim, şeker, karaciğer, böbrek.',[sindirim,seker,arit]),
 ('Bölüm 4: Savunma','Mikrop, antikor, aşı, ateş.',[savun,hafiza,ates]),
 ('Bölüm 5: Komuta','Sinir, beyin, göz, kulak, hormon.',[sinir,beyin,goz,hormon]),
 ('Bölüm 6: Hareket ve gece','Kemik, kas, uyku.',[iskelet,uyku]),
 ('Bölüm 7: Kullanma kılavuzu','Tahlil okumak, bakım takvimi, bir cumartesi.',[tahlil,bakim,sinav])],
 sub='Karaciğerin nerede, tansiyonun iki sayısı ne diyor, tahlil kâğıdı nasıl okunur? Nabzını ölç, kör noktanı bul, kahvaltının şeker eğrisini çiz, beline kaç kilo bindiğini gör. Tanı koymaz; anlamanı sağlar.',
 review=[dict(k='Kalbin yeri',v='Göğsün ortası; yalnız ucu sola kayar.'),dict(k='İki pompa',v='Sağ yarı akciğere, sol yarı bedene basar.'),dict(k='Büyük ve küçük tansiyon',v='Kalp kasılırken ve gevşerken damardaki basınç.'),dict(k='Ölü boşluk',v='Her nefesin borularda kalan 150 mililitresi; sığ nefes bu yüzden yetmez.'),dict(k='0 Rh(−)',v='Herkese verir, yalnız kendinden alır.'),dict(k='İnsülin',v='Şekere hücre kapısını açan anahtar. Tip 1’de yok, tip 2’de kilit paslı.'),dict(k='Antibiyotik',v='Bakteriye işler, virüse işlemez.'),dict(k='Antikor hafızası',v='İlk karşılaşmada bir hafta, ikincide iki gün.'),dict(k='Kör nokta',v='Kabloların gözden çıktığı, ışık hücresi olmayan yer.'),dict(k='Bel ve mesafe',v='Kutuyu yakın tut: arkadaki kasın kolu beş santim.'),dict(k='Kafein',v='Yarısı beş saatte gider; öğleden sonra ikiden sonra uykudan çalar.'),dict(k='Referans aralığı',v='Sağlıklıların yüzde 95’i. Yirmi testte bir taşma olağandır.'),dict(k='Ücretsiz taramalar',v='Meme 40–69, rahim ağzı 30–65, kalın bağırsak 50–70.'),dict(k='İnme',v='Yüz, kol, konuşma. Geçse bile 112.')])
