from kur import *
import film_ek as EK
K='#b5302a';Y='#2f7d43';OR='#b85a00';M='#2f5a8a';G1='#4a463e'
ID='film-cek'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Film nasıl çekilir?',sub='',cat='kultur',icon='🎬',theme='lacivert',hero='film',flag=True,review=[],units=[]),ensure_ascii=False))
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def P(**k): return dict(dict(k='kisi',s=1),**k)            # people inside framed shots keep their own size
def kare(x,y,a,kam,t='',w=190): return dict(k='flkare',x=x,y=y,a=a,kam=kam,w=w,**({'t':t} if t else {}))
ODA=dict(zf=ob('fon',240,145,z=-9,c='#d9cdb8'),zz=ob('zemin',240,226,z=-8,c='#9a7a52'))
GECE=dict(zf=ob('fon',240,145,z=-9,c='#232c44'),zz=ob('zemin',240,226,z=-8,c='#3a4058'))
# the letter scene: one room, everything the first lesson needs
MEKTUP=dict(**ODA,p=ob('kutu',70,86,w=70,h=80,c='#a9cfe6',cc='#7a5a3a'),s=ob('saat',300,56,s=0.7),d=ob('kutu',420,150,w=76,h=152,c='#7a5236',cc='#4a3220'),ac=ob('kutu',392,150,w=18,h=150,c='#1d1d22',cc='#1d1d22'),
  k=P(x=150,y=240,s=1.25,c='#5b6b8c',yuz='uzgun',z=2),m=ob('kutu',250,206,w=130,h=14,c='#6b4a2a',cc='#4a3220',z=3),m2=ob('cizgi',200,212,x2=200,y2=250,w=7,c='#4a3220',z=2),m3=ob('cizgi',300,212,x2=300,y2=250,w=7,c='#4a3220',z=2),b=ob('kutu',262,186,w=52,h=28,t='KOVULDUN',c='#fffdf6',cc='#b8a88a',z1=9,z=4,r=-4))

plan=D('plan','Kamera neye bakar?',10,
 A('İnsanların kaçtığı tren',
  T('1896’da Paris’te bir perdeye yaklaşan bir tren gösterildi. Salondakilerin korkup kaçtığı anlatılır; büyük olasılıkla **abartı**. Ama bir gerçeği söylüyor: hareketli resim insanı içine çeker.',**GECE,p=ob('kutu',240,110,w=300,h=150,c='#e9e6da',cc='#111'),t=ob('tren',240,170,s=1.3,f=dict(x=330)),k=ob('kalabalik',240,268,n=12,w=30,z=3)),
  G('Altı yıl sonra **Georges Méliès**, bir roketi Ay’ın gözüne sapladı. Kamerayı durdurup sahneyi değiştirerek hile yaptı. Sinema, gözün gördüğünü değil **kurduğunu** gösterir.','fil-ay'),
  T('Bu kursta film izlemeyi değil, **çekmeyi** öğreneceksin: neyi çerçeveye alırsın, planları nasıl dizersin, ışık ve ses ne söyler. Kameran telefon olabilir.',yeni=1,**ODA,c=ob('flkam',130,240,kay=1,s=1.2),t=ob('fltahta',330,150,s=1.2))),
 A('Plan: iki kesme arası',
  T('Kameranın çalışıp durduğu tek parçaya **plan** denir. Film, yan yana dizilmiş planlardır. İlk karar: konuya ne kadar **yakınız**?',a=kare(240,120,MEKTUP,[240,135,1],w=300)),
  T('**Genel plan**: nerede olduğumuzu söyler. İnsan küçüktür, mekân konuşur.',a=dict(t='genel plan')),
  T('**Bel plan**: ne yaptığını gösterir. Eller, duruş, karşısındaki kişi.',yeni=1,a=kare(240,120,MEKTUP,[185,165,2.2],'bel plan',w=300)),
  T('**Yakın plan**: ne hissettiğini gösterir. Yüz perdeyi doldurunca seyirci düşünceyi okumaya başlar.',yeni=1,a=kare(240,120,MEKTUP,[150,128,5],'yakın plan',w=300)),
  T('**Ayrıntı planı**: “buna bak” der. Bir mektup, bir düğme, titreyen bir el. Az kullanılırsa güçlüdür.',yeni=1,a=kare(240,120,MEKTUP,[262,186,6],'ayrıntı',w=300))),
 dict(t='flkadraj',h='Dört planda bir sahne',a=MEKTUP,tur=[
  dict(b='Film başlıyor. Seyirci **nerede olduğumuzu** ve odada kimin olduğunu anlasın. Alttaki küçük resimde kamerayı sürükle.',x=240,y=140,r=90,z=[1,1.4],ex='Oda, adam, kapı ve masa tek bakışta. Sahneler çoğu zaman böyle açılır.',no='Odanın bütünü görünmeli; ortaya gel.'),
  dict(b='Masadaki kâğıtta **ne yazdığını** seyirci okuyabilsin.',x=262,y=186,r=20,z=[4,6],ex='Kimse “kovuldum” demedi. **Ayrıntı planı** diyalogdan tasarruf eder.',no='Kâğıt masanın üstünde.'),
  dict(b='Şimdi haberin adama **ne yaptığını** göster.',x=150,y=126,r=22,z=[3.4,6],ex='Kâğıttan yüze geçince seyirci ikisini birbirine bağlar. Bu bağı kurgu dersinde kullanacağız.',no='Duygu yüzde okunur.'),
  dict(b='Arkadaki kapı aralık. Adam henüz **fark etmedi**. İkisini aynı planda göster ki seyirci ondan önce görsün.',x=275,y=140,r=48,z=[1.15,1.8],ex='Adam ile kapı arasındaki **boşluk** gerilimin kendisidir. Yakın planda bu bilgi yok olurdu.',no='Hem adam hem kapı çerçevede kalmalı.')],
  ex='Planın büyüklüğü bir süs değil, **bilgi** kararıdır: seyirci şu an neyi bilmeli?'),
 A('Yukarıdan, aşağıdan, boşluktan',
  T('Kamera yukarıdan bakarsa kişi **küçülür**, aşağıdan bakarsa **büyür**. Göz hizası eşitliktir. Açı, kimin güçlü olduğunu sözsüz söyler.',yeni=1,a=kare(125,120,dict(**ODA,k=P(x=240,y=200,s=0.8,c='#5b6b8c',yuz='uzgun')),[240,150,1.2],'yukarıdan bakış'),b=kare(355,120,dict(f=ob('fon',240,145,z=-9,c='#a9cfe6'),k=P(x=240,y=330,s=2.6,c='#33415c',ceket=1)),[240,140,1],'aşağıdan bakış')),
  G('1922, **Nosferatu**. Kamera yerde, vampir tepende. Aynı oyuncu göz hizasından çekilseydi yalnız zayıf bir adam olacaktı.','fil-nosferatu'),
  G('1923, **Harold Lloyd**. Gerçekten sarkıyor, ama altında birkaç metre ötede bir platform vardı; kamera onu **çerçevenin dışında** bıraktı. Göstermediğin şey de bir karardır.','fil-saat'),
  T('Çerçeveyi dikey ve yatay **üçe** böl. Kişiyi ortaya değil bir çizgiye koy ve baktığı yönde **boşluk** bırak. Dar kalan boşluk seyirciyi huzursuz eder.',yeni=1,a=kare(125,120,dict(**ODA,k=P(x=150,y=250,s=1.5,c='#5b6b8c')),[240,140,1],'bakışın önünde yer var'),b=kare(355,120,dict(**ODA,k=P(x=420,y=250,s=1.5,c='#5b6b8c')),[240,140,1],'duvara sıkışmış'))),
 dict(t='anlat',h='Kamera kıpırdarsa',bicim='kartlar',b='Plan kesilmeden kamera hareket edebilir. Dört hareketin dört ayrı işi var; nedeni yoksa kamerayı **sabit** bırak.',beats=[
  dict(t='Çevirme',i='başını çevirir gibi',b='Kamera yerinde durur, yalnız **döner**. Sağa sola: **pan**. Yukarı aşağı: **tilt**. Birinin baktığı şeyi göstermenin en doğal yolu.',yeni=1,a=dict(a=kare(125,120,MEKTUP,[150,135,2.4],'önce adam'),o=ok(228,120,252,120),b=kare(355,120,MEKTUP,[375,150,2.2],'dönünce kapı'))),
  dict(t='Kaydırma',i='kamera yürür',b='Kamera tekerlek ya da ray üstünde **yer değiştirir**: yaklaşır, uzaklaşır, kişinin yanında gider. Yavaş yaklaşma “burada bir şey oldu” der.',yeni=1,a=dict(a=kare(125,120,MEKTUP,[240,140,1.1],'uzaktan'),o=ok(228,120,252,120),b=kare(355,120,MEKTUP,[165,132,2.8],'yaklaştı'))),
  dict(t='Zoom',i='mercek yürür',b='Kamera yerinde, yalnız **mercek** büyütür. Gözümüz bunu yapamadığı için yapay durur; telefonda görüntüyü de bozar. Yapabiliyorsan yürü.',yeni=1,a=dict(c=ob('flkam',130,240,s=1.2),b=kare(345,120,MEKTUP,[150,128,3.6],'yer aynı, görüntü büyük'))),
  dict(t='Elde',i='titreyen kamera',b='Omuzda ya da elde çekim hafifçe **titrer**; seyirci olayın içindeymiş gibi olur. Kavga ve kaçış için iyi, sakin konuşma için yorucu.',yeni=1,a=dict(a=kare(240,120,MEKTUP,[170,140,2.2],'biraz eğik, biraz titrek',w=280)|dict(r=-4)))]),
 dict(t='tani',h='Hangi açı?',tur=[
  dict(b='Küçük kardeş, kırdığı vazoyu annesine anlatıyor. **Çocuğun gözünden** korkuyu göstermek istiyorsun.',a=dict(**ODA,a=kisi(150,240,s=0.6,c='#d98a4a',yuz='uzgun'),b=kisi(330,240,s=1.2,c='#7a4a7a',kad=1,uzun=1)),o=['Anneyi alttan çekerim','Çocuğu tam karşıdan çekerim','İkisini uzaktan yan çekerim'],ex='Kamera çocuğun **boyuna** iner ve yukarı bakar; anne dev gibi olur. Seyirci bir an çocuk olur.',no=['','Çocuğu görürüz ama onun gördüğünü görmeyiz.','Dışarıdan bakan biri oluruz, korkuyu yaşamayız.']),
  dict(b='Kahraman kalabalık bir şehirde kimseyi tanımıyor. **Yalnızlığını** tek planda anlat.',a=dict(f=ob('fon',240,145,z=-9,c='#cfd9e2'),z=ob('zemin',240,240,z=-8,c='#8a8f96'),b1=ob('bina',90,242,h=190,w=80),b2=ob('bina',390,242,h=210,w=90),k=kisi(240,246,s=0.4,c='#b5483a')),o=['Çok uzaktan, küçücük','Yüzü bütün çerçevede','Bel plan, ortada'],ex='**Uzak plan** insanı mekânın içinde ezer. Yakın plan da hüzün verir ama şehri dışarıda bırakır.',no=['','Yüzü görürüz; şehir ve kalabalık kaybolur.','Bilgi verir, duygu vermez.'])]),tag='Yap')

kurgu=D('kurgu','Kesmek: asıl yazı masası',11,
 A('Aynı yüz, üç duygu',
  T('1920’lerde Moskova. Hoca **Lev Kuleşov** bir oyuncunun **ifadesiz** yüzünü aldı, arkasına sırayla üç farklı görüntü ekledi ve seyirciye sordu: bu adam ne hissediyor?',a=kare(240,120,dict(**ODA,k=P(x=240,y=260,s=1.9,c='#4a4f59')),[240,90,2],'hep aynı yüz',w=260)),
  T('Kendi filminden günümüze o deney kalmadı; anlatılanı biliyoruz. Şimdi sen seyirci ol.',yeni=1,k=ob('flkam',240,230,s=1.4))),
 dict(t='tani',h='Seyirci ne der?',tur=[
  dict(b='Önce yüz, sonra **bir tabak çorba**.',a=dict(a=kare(125,130,dict(**ODA,k=P(x=240,y=260,s=1.9,c='#4a4f59')),[240,90,2]),b=kare(355,130,dict(f=ob('fon',240,145,c='#e9dfcc'),t=ob('daire',240,140,w=70,c='#ffffff'),c=ob('daire',240,140,w=52,c='#d9822b')),[240,140,1.4])),o=['Karnı aç','Yas tutuyor','Torununu özlemiş'],ex='Yüz hiçbir şey söylemiyordu. **Sen** ikisini birleştirdin.'),
  dict(b='Aynı yüz, sonra **bir tabut**.',a=dict(a=kare(125,130,dict(**ODA,k=P(x=240,y=260,s=1.9,c='#4a4f59')),[240,90,2]),b=kare(355,130,dict(**GECE,t=ob('kutu',240,170,w=190,h=54,c='#5a3a24',cc='#2a1a10'),m=ob('cizgi',150,150,x2=150,y2=110,c='#f4efe2',w=6),m2=ob('daire',150,102,w=7,c='#ffb23a')),[240,140,1.2])),o=['Yas tutuyor','Karnı aç','Sıkılmış'],ex='Aynı kare. Seyirciler oyuncunun **ustalığını** övdüler.'),
  dict(b='Aynı yüz, sonra **oynayan bir çocuk**.',a=dict(a=kare(125,130,dict(**ODA,k=P(x=240,y=260,s=1.9,c='#4a4f59')),[240,90,2]),b=kare(355,130,dict(f=ob('fon',240,145,z=-9,c='#cfe4f0'),z=ob('zemin',240,220,z=-8,c='#8fae6a'),k=P(x=220,y=236,s=0.9,c='#d98a4a',an='zipla'),t=ob('daire',290,226,w=14,c='#c8372d')),[240,160,1.6])),o=['Şefkat duyuyor','Yas tutuyor','Karnı aç'],ex='Üç anlam, tek yüz. **Anlam planda değil, iki planın arasında doğar.** Buna Kuleşov etkisi denir.')]),
 A('Neden keseriz?',
  T('Kesme bir göz kırpma gibidir. İyi kesmeyi kimse fark etmez. Kural basit: yeni plan **yeni bir bilgi** getirmiyorsa kesme.',a=kare(125,120,MEKTUP,[262,186,6],'ne oldu?'),b=kare(355,120,MEKTUP,[150,128,5],'ne hissetti?')),
  G('**Büyük Tren Soygunu**, 1903. On iki dakikada soygun, kovalamaca ve dans salonu arasında gidip gelir. Seyirci “aynı anda, başka yerde” fikrini böyle öğrendi.','fil-tren'),
  G('Yüz yıla yakın süre kurgu gerçekten **kesmekti**: film şeridi böyle bir masada makasla kesilip bantla yapıştırılırdı. Telefondaki kurgu uygulamasının “kes” düğmesi oradan kalma.','fil-masa'),
  T('**Hareket üstüne kes.** Adam kapıyı açarken uzak plandan yakına geçersen göz hareketi izler, kesmeyi görmez.',yeni=1,a=kare(125,120,dict(**ODA,d=ob('kutu',330,150,w=80,h=160,c='#7a5236'),k=P(x=260,y=240,s=1.2,c='#5b6b8c',el=1)),[270,150,1.2],'el uzanır…'),b=kare(355,120,dict(**ODA,d=ob('kutu',330,150,w=80,h=160,c='#7a5236'),t=ob('daire',306,150,w=6,c='#e0b52c'),e=ob('daire',296,152,w=9,c='#e2ad88')),[306,150,5],'…kolu tutar'))),
 dict(t='flkurgu',h='Masanın altındaki bomba',b='Hitchcock’un örneği: iki kişi sohbet ediyor, masanın altında bomba var. **Patlama** iki saniye şaşırtır; **gerilim** için seyirci bombayı onlardan önce bilmeli. Dört planı diz.',n=4,
  klip=dict(
   genel=dict(ad='İki kişi masada',kam=[240,135,1],sn=1.5,a=dict(**ODA,a=P(x=130,y=240,s=1.2,c='#b5483a'),b=P(x=350,y=240,s=1.2,c='#3f6fa8'),m=ob('kutu',240,196,w=190,h=14,c='#6b4a2a',z=3),x=ob('balon',180,70,t='Çay nasıl?'))),
   bomba=dict(ad='Masanın altı',kam=[240,215,3],sn=1.5,a=dict(**ODA,m=ob('kutu',240,176,w=190,h=14,c='#6b4a2a',z=3),b=ob('daire',240,222,w=18,c='#1d1d22'),f=ob('cizgi',250,208,x2=266,y2=194,c='#d98a4a',w=4),k=ob('daire',267,193,w=5,c='#ffb23a',an='nabiz'))),
   yuz=dict(ad='Gülen yüz',kam=[240,90,2.6],sn=1.4,a=dict(**ODA,k=P(x=240,y=240,s=1.7,c='#b5483a'))),
   saat=dict(ad='Saat: 1 dakika',kam=[240,140,1.1],sn=1.4,a=dict(f=ob('fon',240,145,c='#d9cdb8'),s=ob('saat',240,115,s=1.9),y=yazi(240,234,'1 dakika kaldı',26,K))),
   pat=dict(ad='Patlama',kam=[240,135,1],sn=1,a=dict(f=ob('fon',240,145,c='#ffb23a'),d=ob('daire',240,140,w=110,c='#ffe9a0'),e=ob('daire',240,140,w=60,c='#ffffff')))),
  dogru=[['genel','bomba','yuz','saat'],['genel','bomba','saat','yuz'],['bomba','genel','yuz','saat'],['bomba','genel','saat','yuz']],tamam='Seyirci koltuğa yapıştı',
  ipucu=dict(pat='Patlayınca gerilim biter. Bekletmek için onu bu sahneye hiç koyma.',yuz='Seyirci bombayı henüz bilmiyorsa bu gülüş yalnız bir gülüş.',saat='Saat, neyin saati? Önce bombayı göster.'),genel='Önce tehlikeyi bildir, sonra bilmeyenleri göster, sonra zamanı.',
  ex='Sohbet aynı sohbet. Değişen tek şey, seyircinin **bildiği**. Hitchcock buna on beş saniye yerine on beş dakika gerilim derdi.'),
 dict(t='flkurgu',h='Tek söz yok',b='Kadın treni **kaçırıyor**. Konuşma yok, yazı yok. Dört plan seç, sırala.',n=4,
  klip=dict(
   saat=dict(ad='Peron saati',kam=[240,140,1.5],sn=1.2,a=dict(f=ob('fon',240,145,c='#cfd9e2'),s=ob('saat',240,130,s=2.1))),
   kos=dict(ad='Koşan kadın',kam=[240,140,1.3],sn=1.6,a=dict(f=ob('fon',240,145,z=-9,c='#cfd9e2'),z=ob('zemin',240,226,z=-8,c='#8a8f96'),k=P(x=240,y=240,s=1.3,c='#c8773a',adim=1,uzun=1,yuz='saskin'),b=ob('cuval',282,214,s=0.6))),
   tren=dict(ad='Kalkan tren',kam=[240,140,1],sn=1.5,a=dict(f=ob('fon',240,145,z=-9,c='#cfd9e2'),z=ob('zemin',240,226,z=-8,c='#8a8f96'),t=ob('tren',330,228,s=1.9,an='salla'))),
   bos=dict(ad='Boş peronda kadın',kam=[240,140,1],sn=1.6,a=dict(f=ob('fon',240,145,z=-9,c='#cfd9e2'),z=ob('zemin',240,226,z=-8,c='#8a8f96'),k=P(x=330,y=236,s=0.7,c='#c8773a',uzun=1,yuz='uzgun'))),
   otur=dict(ad='Trende oturan kadın',kam=[240,140,1.4],sn=1.4,a=dict(f=ob('fon',240,145,z=-9,c='#7a5a4a'),p=ob('kutu',330,110,w=120,h=90,c='#a9cfe6'),k=P(x=200,y=250,s=1.4,c='#c8773a',uzun=1)))),
  dogru=[['saat','kos','tren','bos'],['kos','saat','tren','bos']],tamam='Hikâye anlaşıldı',
  ipucu=dict(otur='Trene bindiyse kaçırmamış demektir.',bos='Boş peron **sonuçtur**; sona sakla.',tren='Tren kalkmadan önce geç kaldığını bilmeliyiz.'),genel='Zaman daralıyor, koşuyor, tren gidiyor, geriye kalan.',
  ex='**Sorun, çaba, sonuç, tepki.** Üç dakikalık filmin de iki saatlik filmin de iskeleti budur.'),tag='Yap')

aks=D('aks','Görünmez çizgi',9,
 A('İki kişi konuşuyor',
  T('Ayşe solda, Can sağda. Aralarından geçen hayali bir çizgi düşün: **aks**. Kamera bu çizginin **hep aynı yanında** kalır.',yeni=1,a=kare(240,120,dict(**ODA,a=P(x=130,y=240,s=1.3,c='#b5483a',kad=1,uzun=1),b=P(x=350,y=240,s=1.3,c='#3f6fa8')),[240,145,1],'Ayşe hep solda, Can hep sağda',w=300)),
  T('Öteki yana geçersen Ayşe birden **sağda** belirir. Seyirci yer değiştirdiklerini ya da aynı yöne baktıklarını sanır.',a=kare(240,120,dict(**ODA,a=P(x=350,y=240,s=1.3,c='#b5483a',kad=1,uzun=1),b=P(x=130,y=240,s=1.3,c='#3f6fa8')),[240,145,1],'kim nereye gitti?',w=300)),
  T('İki küçük tuzak daha. Eşya plandan plana **yer değiştirmemeli**: bardak, saat, saç. Aynı kişiyi iki kez üst üste göstereceksen de iki kare **belirgin** farklı olmalı; az fark hata gibi durur.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='bardak dolu…\nbardak yarım?',c='#f8ded8',z1=17),k2=ob('kutu',355,120,w=205,h=88,t='aynı yüz,\nneredeyse aynı kare',c='#f8ded8',z1=17)),
  T('Maç yayınında da böyledir: kameralar sahanın bir yanındadır. Yoksa takımların hangi kaleye oynadığı **karışırdı**.',yeni=1,f=ob('kutu',240,130,w=300,h=150,c='#5f9f68',cc='#fff'),o=ob('cizgi',240,56,x2=240,y2=204,c='#fff',w=3),c1=ob('daire',150,240,w=12,c='#33353d',t='1',z1=14),c2=ob('daire',240,240,w=12,c='#33353d',t='2',z1=14),c3=ob('daire',330,240,w=12,c='#33353d',t='3',z1=14),y=yazi(240,275,'hepsi aynı yanda',16,Y))),
 dict(t='flaks',h='İkinci kamerayı koy',tur=[
  dict(b='1. kamera ikisini birlikte çekti. Şimdi **Ayşe’nin yüzünü** (kırmızı, A) göster. 2. kamerayı sürükle; alttaki iki görüntü birbirini tutsun.',kim='A',ad='Ayşe',bas=90,ex='Can’ın omzunun üstünden Ayşe. Buna **omuz planı** denir. Ayşe hâlâ solda, hâlâ sağa bakıyor.'),
  dict(b='Karşılık planı: şimdi **Can’ın yüzü** (mavi, B).',kim='B',ad='Can',bas=60,ex='İki omuz planı yan yana dizilince konuşma kurulur: o söyler, öteki **dinler**. Çoğu zaman dinleyenin yüzü daha ilginçtir.')],
  ex='Bir yüz için **iki kamera** gerekmez. Aynı sahneyi iki kez oynatır, kamerayı arada taşırsın.'),
 dict(t='tani',h='Devamlılık polisi',tur=[
  dict(b='Uzak planda kahve bardağı **dolu**. Yakın plana kestin: bardak **yarım**. Uzağa döndün: yine dolu.',a=dict(a=kare(125,130,dict(**ODA,m=ob('kutu',240,210,w=200,h=16,c='#6b4a2a'),b=ob('beher',240,204,dol=0.9,c='#6b3a1a')),[240,170,2.2],'uzak'),b=kare(355,130,dict(**ODA,m=ob('kutu',240,210,w=200,h=16,c='#6b4a2a'),b=ob('beher',240,204,dol=0.4,c='#6b3a1a')),[240,170,2.2],'yakın')),o=['Her tekrar önce fotoğraf çekerim','Yakın planı filmden atarım','Seyirci bunu fark etmez'],ex='Setlerde bu işin sorumlusu **devamlılık sorumlusudur**. Telefonla her planın başını ve sonunu çekmek, sonradan saatler kurtarır.',no=['','Yakın plana ihtiyacın vardı; sorun bardakta.','Fark eder; adını koyamasa da rahatsız olur.']),
  dict(b='İki plan aynı adamı, aynı uzaklıktan, neredeyse aynı açıdan gösteriyor. Kesince adam **zıplıyor** gibi.',a=dict(a=kare(125,130,dict(**ODA,k=P(x=225,y=240,s=1.4,c='#5b6b8c')),[240,140,1.3]),b=kare(355,130,dict(**ODA,k=P(x=262,y=240,s=1.4,c='#5b6b8c')),[240,140,1.3])),o=['Açı ya da boyut belirgin değişmeli','İkinci plan daha uzun olmalı','Araya siyah ekran koyulmalı'],ex='Pratik kural: kamera en az **30 derece** dönsün ya da plan boyu bir basamak değişsin. Zıplama bilerek de yapılır; o zaman da **belli** olsun.',no=['','Uzunluk zıplamayı saklamaz.','Siyah ekran “zaman geçti” der.'])]),
 S('Kovalamacada hırsız çerçeveden **sağdan** çıktı. Peşindeki polis bir sonraki planda nereden girmeli?'.replace('**',''),['Soldan','Sağdan','Yukarıdan'],'Hareket yönü de bir akstır. Sağdan çıkan, bir sonraki planda **soldan** girer; ikisi de sağa koşmayı sürdürür. Tersi yapılırsa birbirlerine koşuyor sanılır.'),tag='Yap')

isik=D('isik','Işık da rol yapar',10,
 A('Üç lamba',
  T('**Ana ışık**: en güçlüsü. Nereden geldiğini seyirci bilmez ama yüzdeki gölgeyi okur.',yeni=1,a=dict(k='flyuz',x=240,y=125,w=190,h=210,az=45,el=40,dol=0.05,ark=0)),
  T('**Dolgu ışığı**: karşı yandan gelen zayıf ışık. Gölgeyi silmez, **yumuşatır**. Evde beyaz bir karton da aynı işi görür.',a=dict(dol=0.6)),
  T('**Arka ışık**: başın kenarına ince bir çizgi çizer, kişiyi arkadaki karanlıktan **ayırır**.',a=dict(ark=1,dol=0.3))),
 dict(t='flisik',h='Aynı yüz, dört film',tur=[
  dict(b='**Dram.** Yüzün bir yanı gölgede, ama gölgedeki yanakta gözün altında küçük bir **ışık üçgeni** kalsın.',ana=[35,60],yuk=[30,60],dol=[0,0.35],t='Rembrandt ışığı',ex='Ressam Rembrandt’ın portrelerinden adını alır. Burnun gölgesi yanağınkiyle birleşir, arada **üçgen** kalır.'),
  dict(b='**Diş macunu reklamı.** Gölge yok, her şey aydınlık ve neşeli.',ana=[0,30],yuk=[10,50],dol=[0.6,1],t='Yüksek anahtar',ex='Bol dolgu, yumuşak ışık. Komedi, reklam ve sabah programları böyledir; seyirci **güvende** hisseder.'),
  dict(b='**Korku.** Kamp ateşinin başında hikâye anlatan biri. Işık doğada hiç gelmediği yerden gelsin.',ana=[0,25],yuk=[-40,-15],dol=[0,0.25],t='Alttan ışık',ex='Güneş hep yukarıda olduğu için **alttan** aydınlanan yüz bize yanlış gelir. Çocuklar bunu el feneriyle keşfeder.'),
  dict(b='**Kara film.** Yüzün yarısı karanlıkta kaybolsun, ama baş arkadaki karanlıktan **ayrılsın**.',ana=[75,110],yuk=[0,50],dol=[0,0.15],ark=1,t='Kara film',ex='1940’ların suç filmleri: adamın hangi yanı doğru, bilinmez. Az ışık, ucuz dekoru da **saklıyordu**.')],
  ex='Işık bir şeyi aydınlatmak için değil, bir şeyi **saklamak** için de kullanılır.'),
 A('Lamban yoksa',
  T('**Pencere** en iyi lambadır. Kişiyi yanına, yüzünü yarı pencereye doğru koy. Öteki yana beyaz bir çarşaf as: dolgu hazır.',**ODA,p=ob('kutu',70,110,w=90,h=130,c='#e6f2fa',cc='#7a5a3a'),k=kisi(230,240,c='#5b6b8c'),b=ob('kutu',390,150,w=70,h=170,c='#ffffff',t='beyaz\nçarşaf',z1=15),o=ok(125,120,196,130,c=OR,w=5),o2=ok(350,150,268,150,c='#8a8f96',w=3)),
  T('Kişiyi pencerenin **önüne** koyma: telefon parlaklığa göre ayarlanır, yüz simsiyah kalır. Ekranda yüze **basılı tut**, ışığı oraya kilitle.',yeni=1,f=ob('fon',240,145,z=-9,c='#d9cdb8'),p=ob('kutu',240,120,w=200,h=200,c='#fbfdff',cc='#7a5a3a'),k=kisi(240,250,c='#1d1d22',ten='c',s=1.2),x=ob('carpi',400,80,w=18)),
  G('Rembrandt’ın 1600’lerde yaptığı bir yaşlı adam. Tek pencere, bir yandan. Sinemanın ışık dersi üç yüz yıl önce **resimde** verilmişti.','fil-rembrandt')),
 S('Dışarıda, öğlen güneşinde röportaj çekiyorsun. Göz çukurları kapkara. En ucuz çözüm?',['Ağaç gölgesine geçmek','Kişiyi güneşe döndürmek','Akşam rengini telefonda düzeltmek'],'Gölgede ışık **yumuşak** ve her yandan gelir. Gölge yoksa göğüs hizasında tutulan beyaz karton göz çukurunu doldurur. Güneşe dönen kişi gözünü kısar.'),tag='Yap')

ses=D('ses','Yarısı kulakta',9,
 A('Seyirci kötü resmi affeder',
  T('Titrek görüntüye beş dakika dayanırsın; **anlaşılmayan sese** beş saniye. Amatör filmi ele veren hemen her zaman sestir.',a=kt(130,130,'görüntü\nbiraz titrek',180,90,'#d9f0dd'),b=kt(350,130,'ses\nuzak, yankılı',180,90,'#f8ded8')),
  T('Mikrofon konuşana **yakın** olmalı. Uzaktan çeken telefonun sesi yankı dolar. İkinci bir telefonu cebe ya da masaya, bir karış öteye koy ve kaydettir.',yeni=1,**ODA,a=ob('flkam',90,240),k=kisi(330,240,c='#5b6b8c'),m=ob('kutu',330,190,w=16,h=26,c='#23262d',z=4),o=ok(120,120,310,120,'görüntü uzaktan',c=M),o2=ok(400,190,344,190,'ses yakından',c=Y,tx=44,ty=-10)),
  T('Çekimin başında bir kez **el çırp**. Görüntüde ellerin birleştiği kare ile sesteki tepeyi üst üste koyarsan iki kayıt eşlenir. Sinema tahtası da bunun içindir.',yeni=1,t=ob('fltahta',240,185,s=1.4,ac=0.5)),
  T('Filmde duyduğun seslerin çoğu sette kaydedilmez, sonradan **elle** yapılır. Buna foley denir. Kulak kaynağı değil **dokuyu** tanır: çıtırtı, hışırtı, cızırtı.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='görüntü: at',c='#d9f0dd',z1=17),k2=ob('kutu',355,120,w=205,h=88,t='ses: iki hindistan\ncevizi kabuğu',c='#f2d9a8',z1=17)),
  G('Tahtanın üstünde sahne, plan ve tekrar numarası yazar. Çırpılınca çıkan **tak** sesi eşleme noktasıdır.','fil-tahta')),
 dict(t='tani',h='Aynı görüntü, farklı ses',tur=[
  dict(b='Kadın gece evin kapısını açıyor. **Dinle**: sence birazdan ne olacak?',ses='flgergin',a=dict(a=kare(240,130,dict(**GECE,d=ob('kutu',330,150,w=80,h=160,c='#5a3a24'),k=P(x=240,y=240,s=1.3,c='#7a4a7a',kad=1,uzun=1)),[260,150,1.2],w=300)),o=['İçeride biri var','Sürpriz doğum günü','Eski mektubu bulacak'],ex='Birbirine çok yakın iki kalın ses ve sıklaşan vuruşlar: beden bunu **tehlike** diye duyar.'),
  dict(b='**Aynı** görüntü. Yeni müzik.',ses='flneseli',a=dict(a=kare(240,130,dict(**GECE,d=ob('kutu',330,150,w=80,h=160,c='#5a3a24'),k=P(x=240,y=240,s=1.3,c='#7a4a7a',kad=1,uzun=1)),[260,150,1.2],w=300)),o=['Sürpriz doğum günü','İçeride biri var','Eski mektubu bulacak'],ex='Hızlı, tiz ve **büyük üçlü** aralıklar. Kadın aynı kadın, kapı aynı kapı.'),
  dict(b='Bir kez daha, **aynı** görüntü.',ses='flhuzun',a=dict(a=kare(240,130,dict(**GECE,d=ob('kutu',330,150,w=80,h=160,c='#5a3a24'),k=P(x=240,y=240,s=1.3,c='#7a4a7a',kad=1,uzun=1)),[260,150,1.2],w=300)),o=['Eski mektubu bulacak','Sürpriz doğum günü','İçeride biri var'],ex='Müzik seyirciye **ne hissedeceğini** söyler. Bu yüzden tehlikelidir: sahne kendi başına işlemiyorsa müzik onu kurtarmaz, yalnız örter.')]),
 dict(t='tani',h='Bu ses nasıl yapıldı?',tur=[
  dict(b='Dinle. Filmde kahramanın **kemiği kırılıyor**. Ses ekibi ne kullanmış olabilir?',ses='flkemik',a=dict(y=ob('daire',240,130,w=60,c='#33353d',t='kırt!',z1=24)),o=['Kereviz sapı','Cam bardak','Islak süngeri'],ex='Filmde duyduğun seslerin çoğu sonradan, elle yapılır; adı **foley**. Kereviz ve kuru makarna kemik için klasiktir.',no=['','Cam daha uzun ve tiz çınlar.','Sünger kırılmaz, şapırdar.']),
  dict(b='Bir **yağmur** sahnesi. Ses için dışarıda yağmur beklemeye vaktin yok.',ses='flyagmur',a=dict(f=ob('fon',240,145,z=-9,c='#4a5568'),y=yazi(240,150,'🌧️',70)),o=['Tavada kızaran yağ','Buruşturulan kâğıt','Üflenen şişe'],ex='Kızaran yağ yağmura şaşırtıcı ölçüde benzer. **Kulak kaynağı değil dokuyu tanır**; görüntü gerisini tamamlar.',no=['','Kâğıt kesik kesik çıtırdar; ateşe yakışır.','Şişe tek nota verir; rüzgâra yakışır.'])]),
 A('Sesi görüntüden önce getir',
  T('Kesmeden bir saniye **önce** yeni sahnenin sesi başlasın. Seyirci farkına varmadan oraya geçer. Tersi de olur: eski ses yeni görüntünün altında sürer.',a=ob('cubuk',150,110,h=36,w=200,c='#7a9ad0'),b=ob('cubuk',350,110,h=36,w=200,c='#d98a5a'),y1=yazi(150,98,'sahne 1 görüntü',15,'#fff'),y2=yazi(350,98,'sahne 2 görüntü',15,'#fff'),c=ob('cubuk',115,180,h=36,w=130,c='#4a6aa0'),d=ob('cubuk',315,180,h=36,w=270,c='#a8602c'),y3=yazi(115,168,'ses 1',15,'#fff'),y4=yazi(315,168,'ses 2 önden girer',15,'#fff')),
  T('Her mekânda, kimse konuşmazken **30 saniye** boş ses kaydet. Kurguda konuşmaların arasına bunu koyarsın; mutlak sessizlik kulağa hata gibi gelir.',yeni=1,y=kt(240,120,'“Herkes sussun, oda sesi alıyoruz.”',360,70,'#fff1cc',z1=17)),
  T('Ve bazen **hiç ses koyma**. Gürültülü bir filmde ani sessizlik, en yüksek patlamadan daha çok duyulur.',yeni=1,y=yazi(240,150,'…',90,'#8a8f96'))),tag='Yap')

yazi_=D('senaryo','Kâğıttan sete',10,
 A('İsteyen biri, engelleyen bir şey',
  T('Her sahnede biri bir şey **ister**, bir şey ona **engel olur**. İkisinden biri yoksa sahne değil, görüntü vardır.',**ODA,k=kisi(110,240,c='#d98a4a',t='ister'),e=ob('duvar',250,240,w=60,h=130),y=yazi(400,170,'🎂',50)),
  T('Üç dakikalık film için bir kişi, bir istek, bir engel ve bir **karar** yeter. Fikrin tek cümleye sığmıyorsa üç dakikaya da sığmaz.',yeni=1,a=kt(240,110,'“Kızının doğum günü pastasını,\nelektrik kesilmiş bir şehirde\npişirmek isteyen baba.”',400,120,'#fff1cc',z1=19)),
  T('Her sahnenin başlığı yalnız **çekim ekibine** seslenir. Üç şey söyler: iç mi dış mı, neresi, gece mi gündüz mü. Duygu ve olay başlığa yazılmaz.',yeni=1,k1=ob('kutu',90,120,w=130,h=64,t='iç / dış',c='#cfe6f5',z1=18),k2=ob('kutu',240,120,w=130,h=64,t='neresi',c='#fdf0cf',z1=18),k3=ob('kutu',390,120,w=130,h=64,t='ne zaman',c='#d9f0dd',z1=18)),
  T('Senaryoda yalnız **görülen ve duyulan** yazılır. “Üzgündür” yazamazsın; kamera onu çekemez. “Pastayı çöpe atar, sonra geri alır” yazarsın.',yeni=1,a=kt(240,60,'Baba çok üzgündür.',300,50,'#f8ded8'),x=ob('carpi',420,60,w=14),b=kt(240,150,'Baba mumu yanık pastanın\nüstüne diker. Eli titrer.',330,80,'#d9f0dd'),c=ob('tik',430,150,w=16))),
 dict(t='tani',h='Hangisi çekilebilir?',tur=[
  dict(b='“Zeynep babasını **affetmiştir** ama söyleyemez.” Bunu nasıl yazarsın?',a=dict(**ODA,a=kisi(150,240,c='#7a4a7a',kad=1,uzun=1),b=kisi(330,240,c='#4a5a4a',sakal=1)),o=['İki bardak çay getirir, birini onun önüne koyar','İçinden “seni affettim baba” der','Yılların kırgınlığı bir anda silinir'],ex='**Eylem** yaz. Oyuncu da kamera da onunla ne yapacağını bilir. Seyirci affı kendi bulur ve bulduğuna daha çok inanır.',no=['','İç ses kolaya kaçar; seyirciye iş bırakmaz.','Bunu hangi kamera çeker?']),
  dict(b='Sahne başlığında ne yazmalı? Olay: gece, apartman mutfağı.',a=dict(k=kt(240,130,'?',260,80,'#fffdf6',z1=40)),o=['İÇ. MUTFAK – GECE','Sahne 4: Kavga','Karanlık ve kasvetli bir mutfak'],ex='**İç ya da dış, neresi, ne zaman.** Bu üç bilgi çekim planını yapar: bütün mutfak sahneleri aynı gün çekilir.',no=['','Mekân ve zaman yok; ekip nereye gideceğini bilemez.','Edebiyat güzel ama sahne başlığı değil.'])]),
 A('Çekim listesi',
  G('**Resimli taslak**: her planı bir kutuya karala. Çizgi adam yeter. Amaç güzel resim değil, sette “şimdi nereden çekiyorduk?” sorusunu öldürmek.','fil-taslak'),
  T('Film **sırayla çekilmez**. Aynı mekân ve aynı ışıktaki planlar art arda çekilir. Filmin ilk ve son sahnesi aynı sabah çekilmiş olabilir.',yeni=1,a=kt(90,80,'1 mutfak',130,44,'#cfe6f5'),b=kt(240,80,'2 sokak',130,44,'#f2d9a8'),c=kt(390,80,'3 mutfak',130,44,'#cfe6f5'),o1=ok(90,110,120,180,c=M),o2=ok(390,110,170,180,c=M),d=kt(140,205,'sabah: 1 ve 3',190,48,'#cfe6f5'),e=kt(360,205,'öğlen: 2',150,48,'#f2d9a8'),o3=ok(250,110,350,178,c=OR)),
  T('Her sahnede önce **geneli** çek. Güneş kaçarsa, oyuncu giderse elinde en azından sahnenin tamamı olur. Yakınlar sonra.',yeni=1,a=kare(125,120,MEKTUP,[240,135,1],'1. önce genel'),b=kare(355,120,MEKTUP,[150,128,5],'2. sonra yakın'))),
 dict(t='isle',h='Çekim günü',b='Üç kişilik ekip, bir mutfak, dört saat. **Doğru sırayla** yürüt.',a=dict(**ODA,c=ob('flkam',110,240),k=kisi(330,240,c='#5b6b8c',t='oyuncu')),**{'is':[
  dict(t='Telefonu şarja tak, belleği boşalt',ok='Çekimlerin en sık durma nedeni: dolu bellek.',a=dict(y=yazi(240,40,'%100 · 40 GB boş',18,Y))),
  dict(t='Oyuncuyla kamerasız prova yap',ok='Nerede duracağı, ne zaman kalkacağı belli oldu. Işık buna göre kurulacak.',er='Önce ekipmanın çekebilecek durumda olduğundan emin ol.',a=dict(y=dict(t='prova'),k=dict(x=280))),
  dict(t='Işığı ve mikrofonu yerleştir',ok='Oyuncunun duracağı yer bilindiği için bir kez kuruldu.',er='Oyuncu nerede duracak? Bilmeden kurulan ışık yeniden kurulur.',a=dict(y=dict(t='ışık · ses'),l=ob('daire',430,60,w=18,c='#ffc93c'))),
  dict(t='Genel planı çek',ok='Sahnenin sigortası cebinde.',er='Işık ve ses kurulmadan çekilen plan çöpe gider.',a=dict(y=dict(t='1. plan ✓'),c=dict(kay=1))),
  dict(t='Yakın planları çek',ok='Işık yalnız yüz için biraz düzeltildi.',er='Zaman biterse elinde yalnız burunlar kalır. Önce genel.',a=dict(y=dict(t='2. ve 3. plan ✓'),c=dict(x=200))),
  dict(t='Oda sesini kaydet, çekimleri yedekle',ok='İki kopya olmayan görüntü **yok** sayılır.',er='Daha çekilecek plan var.',a=dict(y=dict(t='yedeklendi ✓'),c=dict(kay=0)))]},ex='Hollywood’da da sıra aynı; yalnız ekip iki yüz kişi.'),tag='Yap')

BK=dict(zf=ob('fon',240,145,z=-9,c='#cfd9b8'),zz=ob('zemin',240,226,z=-8,c='#8a7a4a'))
final=D('final','Kendi sahnen',11,
 A('Bir banka, bir fark etme',
  G('1925, **Potemkin Zırhlısı**: Odessa merdivenleri. Eisenstein birkaç dakikalık yürüyüşü yüzden fazla planla uzattı; asker, anne, bebek arabası. **Zaman kurguda uzar ve kısalır.**','fil-odessa'),
  T('Şimdi senin sahnen. Parkta bir adam bankta **cüzdan** bulur. İçinde para var. Az ötede yaşlı bir kadın bir şey arıyor. Söz yok.',yeni=1,**BK,b=ob('kutu',170,216,w=110,h=12,c='#7a5236'),k=kisi(150,236,c='#5b6b8c'),c=ob('kutu',200,206,w=22,h=14,c='#5a2a1a'),y=kisi(400,236,c='#8a6a8a',kad=1,sac='#d9d9d9',s=0.8))),
 dict(t='flkurgu',h='Cüzdan',b='Beş plan seç ve diz. Seyirci **ne bulduğunu**, **kimin olduğunu**, adamın **tereddüdünü** ve **kararını** sözsüz anlasın.',n=5,
  klip=dict(
   genel=dict(ad='Park, banktaki adam',kam=[240,135,1],sn=1.4,a=dict(**BK,b=ob('kutu',170,216,w=110,h=12,c='#7a5236'),k=P(x=150,y=240,s=1.1,c='#5b6b8c'),c=ob('kutu',206,206,w=20,h=12,c='#5a2a1a'),t=ob('agac',360,232,s=1.4))),
   cuz=dict(ad='Cüzdan ve para',kam=[240,140,2.2],sn=1.3,a=dict(f=ob('fon',240,145,c='#7a5236'),c=ob('kutu',240,150,w=120,h=70,c='#5a2a1a',cc='#3a1a10'),p=ob('banknot',240,112,t='200'))),
   kadin=dict(ad='Yerde arayan yaşlı kadın',kam=[240,140,1.2],sn=1.5,a=dict(**BK,k=P(x=250,y=240,s=1.1,c='#8a6a8a',kad=1,sac='#d9d9d9',yuz='uzgun',an='salla'),o=ok(300,150,280,220,c='#6b645c'))),
   yuz=dict(ad='Adamın yüzü',kam=[240,90,2.6],sn=1.6,a=dict(**BK,k=P(x=240,y=240,s=1.7,c='#5b6b8c',yuz='saskin'))),
   ver=dict(ad='Cüzdanı uzatır',kam=[240,140,1.2],sn=1.6,a=dict(**BK,a=P(x=180,y=240,s=1.2,c='#5b6b8c',el=1),b=P(x=310,y=240,s=1.1,c='#8a6a8a',kad=1,sac='#d9d9d9'),c=ob('kutu',222,118,w=22,h=14,c='#5a2a1a',z=4))),
   kedi=dict(ad='Ağaçtaki kuş',kam=[240,140,1.4],sn=1.2,a=dict(f=ob('fon',240,145,z=-9,c='#cfe4f0'),t=ob('agac',240,260,s=2),k=yazi(240,110,'🐦',40))),
   duvar=dict(ad='Saat',kam=[240,140,1.5],sn=1.2,a=dict(f=ob('fon',240,145,c='#cfd9e2'),s=ob('saat',240,130,s=2)))),
  dogru=[['genel','cuz','kadin','yuz','ver'],['genel','cuz','yuz','kadin','ver'],['genel','kadin','cuz','yuz','ver']],tamam='Kestik. Bitti!',
  ipucu=dict(kedi='Güzel bir plan, ama bu hikâyeye hiçbir bilgi getirmiyor. En zor iş sevdiğin planı atmaktır.',duvar='Bu sahnede zaman baskısı yok; saat yanlış bir söz verir.',ver='Karar **sonuçtur**. Önce tereddüdü görelim.',yuz='Neye bakıyor? Yüzden önce ya da sonra nesneyi görmeliyiz.',cuz='Önce neredeyiz, onu söyle.',kadin='Kadının önemi, cüzdanı ya da parkı gördükten sonra anlaşılır.'),genel='Yer, nesne, sahip, tereddüt, karar.',
  ex='Yüzü kadından **önce** koyarsan adam açgözlülükle, **sonra** koyarsan vicdanıyla boğuşur. Aynı beş plan, iki ayrı adam.'),
 dict(t='tani',h='Kurgucu gibi izle',tur=[
  dict(b='Bir sahne uzun geliyor ama **neresini keseceğini** bilmiyorsun.',a=dict(a=kare(125,130,MEKTUP,[240,135,1]),b=kare(355,130,MEKTUP,[150,128,5])),o=['Girişi ve çıkışı kısaltırım','Müziği hızlandırırım','Hepsini biraz hızlandırırım'],ex='Sahneye **olabildiğince geç gir, erken çık**. Kapıyı açma, merhabalaşma ve oturma çoğu zaman gereksizdir.',no=['','Müzik uzunluğu saklar, çözmez.','Hızlandırılmış görüntü komik olur.']),
  dict(b='Arkadaşların filmi izledi: “Güzel olmuş.” İşe yarar bir yorum almak istiyorsun.',a=dict(**ODA,a=kisi(120,240,c='#5b6b8c',t='sen'),b=ob('kalabalik',340,240,n=5,w=26),c=ob('balon',340,100,t='Güzel olmuş.')),o=['“Hikâyeyi bana anlatır mısın?”','“En çok hangi planı sevdin?”','“Kaç puan verirsin?”'],ex='Anlattıkları hikâye senin çektiğin değilse **eksik plan** oradadır. Bir de sıkıldıkları anda yüzlerine bak; sormana gerek kalmaz.',no=['','Beğeni öğrenirsin, anlaşılıp anlaşılmadığını değil.','Sayı neyi düzelteceğini söylemez.'])]),
 A('İlk filmin',
  T('Bir oda, bir oyuncu, bir nesne, **on plan**, üç dakika. Söz yok. Önce kâğıda on kutu çiz; çekim ondan sonra bir öğleden sonra sürer.',a=kt(100,120,'1 oda',110,60,'#cfe6f5'),b=kt(225,120,'1 oyuncu',120,60,'#d9f0dd'),c=kt(355,120,'10 plan',120,60,'#f2d9a8')),
  T('Yarım kalmış uzun bir filmden, bitmiş **bir dakikalık** film yeğdir. Bitirmek ayrı bir beceridir ve yalnız bitirerek öğrenilir.',y=yazi(240,220,'bitmiş 1 dakika > yarım 90 dakika',18,Y))),tag='Yap')

yaz(ID,[('Bölüm 1: Göz','Plan, mercek ve yürüyen kamera.',[plan,EK.mercek,EK.hareket]),('Bölüm 2: Makas','Kurgu, görünmez çizgi, dikiş yeri ve hile.',[kurgu,aks,EK.kesme,EK.hile]),('Bölüm 3: Duygu','Işık, renk, ses ve eşya.',[isik,EK.renk,ses,EK.mekan]),
 ('Bölüm 4: Kâğıttan sete','Hikâye, senaryo, oyuncu ve ekip.',[EK.hikaye,yazi_,EK.oyuncu,EK.ekip]),('Bölüm 5: Kendi filmin','Belgesel, Yeşilçam, son sahne ve seyirci.',[EK.belgesel,EK.yesilcam,final,EK.sunum])],
 sub='Neyi çerçeveye alırsın, planları nasıl dizersin, ışık ve ses ne söyler? Kadrajı sen kur, kurgu masasında sahneyi oynat, bir yüzü dört ayrı filme çevir, topa kare kare ağırlık ver, oyuncunu konuştur. Kameran telefon olabilir.',
 review=EK.REV+[dict(k='Genel, bel, yakın, ayrıntı planı',v='Nerede, ne yapıyor, ne hissediyor, neye bak.'),dict(k='Kuleşov etkisi',v='Anlam tek planda değil, iki planın yan yana gelişinde doğar.'),dict(k='Gerilim ile şaşırtma',v='Gerilimde seyirci tehlikeyi kahramandan önce bilir.'),dict(k='Aks kuralı',v='Kamera iki kişiyi birleştiren çizginin hep aynı yanında kalır.'),dict(k='Ana, dolgu, arka ışık',v='Gölgeyi çizer, gölgeyi yumuşatır, kişiyi arkadan ayırır.'),dict(k='Oda sesi',v='Her mekânda 30 saniye boş ses kaydet; kurguda araları doldurur.'),dict(k='Senaryoda ne yazılmaz?',v='Kameranın çekemediği şey: iç duygu, düşünce. Eylem yaz.'),dict(k='Neden önce genel plan?',v='Zaman biterse sahnenin tamamı elinde olur.')])
