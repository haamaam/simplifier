from kur import *
ID='hafiza'
_E=os.path.dirname(os.path.abspath(__file__))+f'/{ID}.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku(ID)).items() for i,s in enumerate(ss) if s['t'] in('mlist','mdigits','palace','faces','spaced')},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
KR='#b5483a';YS='#2f7d43';TR='#b85a00';GR='#6b645c';MV='#2f76a8'
def eski(k,**q): return dict(E[k],**q)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def Y(x,y,t,z=19,c=TR,**k): return yazi(x,y,t,z,c,**k)
def em(x,y,e,z=54,**k): return yazi(x,y,e,z,**k)

olc=D('olc','Önce ölçelim',7,
 A('Kötü hafıza yoktur, boş el vardır',
  T('2017’de bilim insanları sıradan insanlara 72 kelime gösterdi. Ortalama **26** tanesini hatırladılar. Altı hafta, günde yarım saat bir yöntem çalıştılar: **62**.',a=ob('cubuk',160,225,h=70,w=90,c='#c9d3dc',t='önce',d='26'),b=ob('cubuk',320,225,h=168,w=90,c='#7ab08a',t='altı hafta sonra',d='62')),
  T('Beyinleri değişmedi mi? Değişti: şampiyonların beynine **benzer** bağlantılar kurdu. O yöntemi bu kursta öğreneceksin. Adı **hafıza sarayı**, yaşı 2.500.',y=Y(120,60,'yetenek değil,\nyöntem',19,YS)),
  T('Önce bugünkü halini ölç ki farkı **gör**. Ezberlemek için özel bir şey yapma, her zamanki gibi bak.',yeni=1,k=ob('saat',240,130,w=56,n=3,t='12 eşya, üçer saniye'))),
 dict(t='hatirla',h='Başlangıç ölçümü',b='On iki eşya, her biri **üç saniye**. Sonra ekran boşalacak ve aklında kalanları **yazacaksın**. Seçenek yok.',n=12,sec=3,bench='start',need=1,ex='Bu sayı kötü ya da iyi değil, yalnız **başlangıç**. Çoğu insan 5–7 arasında kalır. Sonda aynısını yeniden yapacağız.'),
 A('Hangileri kaldı?',
  T('Listenin **başı** ve **sonu** çoğu zaman kalır, ortası silinir. Baştakileri tekrar edecek vaktin oldu, sondakiler hâlâ kulağında.',**{f'c{i}':ob('cubuk',62+i*32,220,h=[120,95,70,45,35,30,28,30,38,60,95,125][i],w=24,c='#7db4d6' if 2<i<9 else '#e0b060') for i in range(12)},t=Y(240,30,'baş           orta           son',18)),
  T('Bir sınırın daha var: akılda **aynı anda** yaklaşık **dört** parça tutabilirsin. Beşincisi gelince biri düşer. Teknikler bu sınırı kaldırmaz, **etrafından dolanır**.',yeni=1,**{f'k{i}':kt(75+i*110,130,'parça',96,60,'#fff1cc') for i in range(4)},x=kt(240,225,'5. parça?',120,44,'#ffd9cf'))),tag='Yap')

parca=D('parca','Parçala',7,
 A('Dört kutu, istediğin kadar dolu',
  T('Sınır dört **parça** ama parçanın içinde ne olduğu sana kalmış. “T-B-M-M” dört harf, dört parça. “**TBMM**” ise **tek** parça.',k=kt(240,130,'T   B   M   M',300,70,'#fff',z1=30)),
  T('Telefon numarasını bu yüzden grupla söyleriz: 0532 · 418 · 27 · 63. On bir rakam değil, **dört kutu**.',k=dict(t='0532 · 418 · 27 · 63',c='#d9f0dd'))),
 eski('parca1',h='Önce bölmeden',b='On bir haneli bir numara, yan yana. Yedi saniye bak, sonra yaz.'),
 eski('parca2',h='Şimdi dört kutuda',b='Aynı uzunluk, aynı süre. Bu kez gruplara **ad ver**: “iki on sekiz” gibi tek nefeste söyle.'),
 S('Telefonda 26 karakterlik IBAN’ını okuyacaksın. En az hatayla nasıl gider?',['Dörder dörder okur, karşı taraf tekrar edince sürdürürüm','Baştan sona hızlıca okur, sonra bir daha okurum','Tek tek, her rakamdan sonra bir saniye beklerim','Önce sonunu, sonra başını okurum'],'IBAN kâğıtta da **dörderli** yazılır; nedeni budur. Tekrar ettirmek ise yanlış duyulan grubu o anda yakalar.'),tag='Yap')

saray=D('saray','Hafıza sarayı',11,
 A('Çöken salon',
  T('Efsaneye göre şair **Simonides**, bir ziyafetten dışarı çağrılır. O çıkınca salonun tavanı çöker. Kimse tanınacak halde değildir.',b=ob('banka',240,220,ad='ZİYAFET',s=1.4),k=kisi(400,235,c='#e8e0d0',sakal=1)),
  T('Ama Simonides gözünü kapatır ve **kim nerede oturuyordu** görür. Hepsini adıyla sayar. Fark eder ki: insan **yeri** hiç zorlanmadan hatırlar.',b=None,m=kt(240,150,'masa',220,70,'#c9a07a'),a=kisi(120,140,s=0.7),c=kisi(200,105,s=0.7,c='#7a4a5a'),d=kisi(290,105,s=0.7,c='#5a7a4a'),e=kisi(360,140,s=0.7,c='#8a6a3a'),k=None),
  T('Yöntem bu: tanıdığın bir yolda yürü, hatırlamak istediklerini yolun **duraklarına bırak**. Geri yürüyünce hepsi yerinde durur.',yeni=1,a=em(80,140,'🚪'),o1=ok(120,125,160,125),b=em(200,140,'👟'),o2=ok(240,125,280,125),c=em(320,140,'🛋️'),o3=ok(360,125,395,125),d=em(430,140,'🛏️'))),
 A('Sahneyi nasıl kurarsın?',
  T('“Ayakkabılıkta karpuz var” **unutulur**. Karpuz ayakkabılıktan **fışkırıyor**, çekirdekler duvara çarpıyor, ayakkabının içi cıvık: bu **kalır**.',a=em(150,150,'👟',70),b=em(320,150,'🍉',90,an='titre')),
  T('Kural 2.000 yıllık bir Roma kitabından: resim **büyük**, **hareketli**, **tuhaf** olsun. Güzel olması gerekmez; utandırıcı olması daha iyi.',yeni=1,k1=kt(90,130,'büyük',130,64,'#fff1cc',z1=22),k2=kt(240,130,'hareketli',140,64,'#d9f0dd',z1=22),k3=kt(392,130,'tuhaf',130,64,'#f5d6e0',z1=22)),
  T('Bir de ses ve koku ekle. Her durakta **iki üç saniye** gerçekten bak. Acele edilen sahne silinir.',y=Y(240,220,'gör, duy, kokla',22,YS))),
 eski('saray1',h='Örnek evde altı durak',b='Hazır bir evde yürüyorsun. Eşyayı durağa **bırak**, sahneyi gözünde canlandır, ilerle. Süre yok.'),
 dict(t='sarayim',h='Şimdi kendi evin',b='Gözünü kapat, kapından gir ve yürü. **Geçtiğin sırayla** on durağa dokun. Birbirine benzemeyen yerler seç: iki dolap kapağı karışır.',ex='Aynı sarayı yıllarca kullanabilirsin. Eski sahneler birkaç günde kendiliğinden silinir.'),
 dict(t='yuru',h='Kendi sarayında on eşya',b='Eşyaları kendi duraklarına yerleştir. Her birinde sahneyi **gerçekten gör**, sonra yürü.',n=10,need=8,ex='On eşya, hem de **sırasıyla**. Yedinci neydi diye sorsam, yedinci durağa bakar söylersin.'),tag='Yap')

market=D('market','Listeyi evde bırak',8,
 A('Sarayı işe koş',
  T('Market listesi, sunum başlıkları, yapılacaklar: hepsi aynı. Yalnız **soyut** şeyleri önce resme çevirmen gerekir.',a=kt(110,130,'“elektrik\nfaturası”',150,76,'#fff',z1=18),o=ok(190,130,250,130),b=em(330,155,'💡',80,an='nabiz')),
  T('Sunumda başlıkları salonun **duraklarına** koy: kapıda giriş, pencerede birinci konu, projeksiyonda sonuç. Kâğıda bakmadan, sırayı şaşırmadan konuşursun.',yeni=1,k=kisi(110,235,ceket=1,c='#33415c'),a=em(230,130,'🚪'),b=em(330,130,'🪟'),c=em(430,130,'📽️'))),
 dict(t='yuru',h='Bugünkü alışveriş',b='On parça, kendi evinde. Sıradan eşyalar daha zordur: süt masum durursa unutulur. Buzdolabında süt **şelalesi** kur.',n=10,need=8,pool='market',ex='Listeyi yine cebine koy; kasaya gelince **bir kez** bakıp denetle.'),
 dict(t='anlat',h='Saraydan başka yollar',bicim='kartlar',b='Saray uzun listelerin aletidir. Kısa şeyler için daha çabuk üç yol var.',beats=[
  dict(t='Hikâye zinciri',i='4–6 parça',b='Parçaları birbirine çarptır: **yumurta** kırılır, içinden **diş macunu** akar, macun **ekmeğe** sürülür. Kolay kurulur; ama bir halka koparsa **arkası** da gider.',yeni=1,a=dict(a=yazi(90,150,'🥚',50),o1=ok(130,140,180,140),b=yazi(225,150,'🪥',50),o2=ok(270,140,320,140),c=yazi(380,150,'🍞',50))),
  dict(t='Baş harfler',i='sabit sıra',b='İlk harflerden bir kelime ya da cümle kur. İlk yardımdaki **ABC** böyledir: hava yolu, solunum, dolaşım (İngilizce adlarının baş harfleri).',yeni=1,a=dict(a=kt(240,130,'A · B · C',220,80))),
  dict(t='Ezgi ve uyak',i='kelimesi kelimesine',b='Alfabeyi şarkıyla öğrendin; hâlâ şarkıyla sayıyorsun. Metni **aynen** söylemen gerekiyorsa bir ezgiye oturt.',yeni=1,a=dict(a=yazi(240,150,'🎵 a b c ç d…',38)))]),
 S('Sarayında yürüdün, altıncı durakta hiçbir şey görmüyorsun. Yedinci ve sekizinci ise yerinde. Bundan ne öğrenirsin?',['O sahne zayıftı; öteki duraklar etkilenmez','Saray bozuldu, baştan ezberlemeliyim','Altıdan sonrasına güvenemem','Çok durak seçmişim, beşe indirmeliyim'],'Sarayın hikâye zincirinden üstünlüğü bu: bir halka kopunca **gerisi durur**. Boş durakta yalnız o sahneyi büyütürsün.'),
 S('Sabah market listesini evindeki duraklara koydun. Öğleden sonra bir sunumun var, on başlık daha gerekiyor. En iyisi?',['Başka bir yol kullanırım: iş yerim, okul yolum','Aynı duraklara üst üste koyarım','Sunumu ezberlemem, okurum','Evi iki kez dolaşırım'],'Aynı gün iki liste aynı durakta **karışır**. Ustaların onlarca sarayı vardır: ev, iş yeri, anneannenin evi, otobüs yolu. Bir gün sonra eski saray yeniden boştur.'),tag='Yap')

sayi=D('sayi','Rakamların yüzü',10,
 A('Rakamlar neye benzer?',
  T('Rakam hiçbir şey **göstermez**, o yüzden kayar gider. Çözüm: her rakama ona **benzeyen** bir resim ver. Bir kez öğren, ömür boyu kullan.',a=yazi(150,165,'2',110,TR),o=ok(210,130,270,130),b=em(345,160,'🦢',90)),
  T('0 **yumurta**, 1 **mum**, 2 **kuğu**, 3 **dudak**, 4 **yelken**. Şekline bak, kendiliğinden görünür.',yeni=1,**{f'n{i}':yazi(60+i*90,90,str(i),40,TR) for i in range(5)},**{f'e{i}':em(60+i*90,180,'🥚🕯️🦢👄⛵'.replace('️','')[i],50) for i in range(5)}),
  T('5 **kanca**, 6 **salyangoz**, 7 **bumerang**, 8 **kardan adam**, 9 ipli **balon**.',yeni=1,**{f'n{i}':yazi(60+i*90,90,str(i+5),40,TR) for i in range(5)},**{f'e{i}':em(60+i*90,180,'🪝🐌🪃⛄🎈'[i],50) for i in range(5)}),
  T('27’yi ezberlemezsin; **kuğu bumerang fırlatır**. Sıra önemli: **ilk** rakam işi yapan, ikincisi yapılandır. 72 olsaydı bumerang kuğuya çarpardı.',yeni=1,a=em(140,150,'🦢',90),o=ok(210,110,290,80,c=TR),b=em(350,110,'🪃',64,an='don',hiz=200))),
 eski('sayi5',h='Yeni kartının şifresi',b='Dört rakam, altında resimleri. İkişer ikişer iki küçük sahne kur, **banka kapısında** oynat.'),
 eski('sayi20',h='Telefon numarası',b='Bu kez on bir rakam. Baştaki 05’i zaten biliyorsun. Her grup için **bir** sahne yeter.'),
 S('Arkadaşın 18 Mart’ta doğmuş. Sistemle nasıl bağlarsın?',['Mumlu bir kardan adam, arkadaşına öpücük gönderiyor','Üç kez “on sekiz Mart” derim','18 ile 3’ü toplarım: 21','Mart ayını kışla ilişkilendiririm'],'Mum 1, kardan adam 8; Mart üçüncü ay, 3 ise **dudak**. Sahnenin içinde **arkadaşının yüzü** de olsun ki kime ait olduğunu bilesin.'),
 eski('sayi22',h='Resimsiz',b='Resimler artık ekranda yok, kafanda. Sekiz rakam, iki sahne.'),
 A('Şampiyonlar ne yapıyor?',
  T('Bir deste kartı, 52 kartı, **13 saniyenin** altında ezberleyen var. Yaptığı aynı: her karta bir kişi, her üç karta bir sahne, her sahneye bir durak.',a=ob('kartlar',240,120,n='SK HQ D7 C2 SA',w=66,ara=60,yel=1.2,tc='#1d1d22'),y=Y(240,230,'resim + saray',24,YS)),
  T('Senin için sıradaki adım: her **iki rakama** hazır bir resim (00–99). Birkaç haftalık iş, sonra telefon numarası üç dört resme iner.',y=dict(t='27 → tek resim'))),tag='Yap')

isim=D('isim','İsimleri tutmak',9,
 A('Fırıncı deneyi',
  T('İki gruba aynı yüz gösterilir. Birine “**adı** Fırıncı”, ötekine “**mesleği** fırıncı” denir. Günler sonra mesleği duyanlar çok daha iyi hatırlar.',a=kisi(120,220,t='adı Fırıncı',tc=GR),b=kisi(340,220,sapka='asci',onluk=1,t='mesleği fırıncı')),
  T('Çünkü meslek **resimdir**: un, sıcak ekmek kokusu, beyaz şapka. İsim ise yalnız bir **ses**. O sesi resme çevireceksin.',c=ob('ekmek',420,150,an='zipla'))),
 eski('isim1',h='Önce her zamanki gibi',b='Bir davettesin, beş kişiyle tanışıyorsun. Yöntem yok; bakalım kaçı kalacak.'),
 A('Üç hareket',
  T('**Bir: gerçekten duy.** İsimlerin çoğu unutulmaz, hiç **dinlenmez**. O an ne diyeceğini düşünüyordun. Adını hemen söyle: “Memnun oldum Deniz.”',k1=kt(90,130,'duy',120,64,'#cfe6f5',z1=24)),
  T('**İki: resme çevir.** Deniz: dalga. Kaya: kaya. Anlamı yoksa **sese** bak: Berk → **bere**, Selin → **sel**.',k2=kt(240,130,'çevir',120,64,'#fff1cc',z1=24)),
  T('**Üç: yüze as.** Yüzünde ilk gözüne çarpan yeri seç ve resmi **oraya** koy: Deniz’in kıvırcık saçından dalga dökülüyor. Söylemezsin, yalnız görürsün.',k3=kt(390,130,'yüze as',120,64,'#d9f0dd',z1=22))),
 eski('isim3',h='Şimdi üç hareketle',b='Altı yeni kişi. Resim yardımı var; yüzde bir **yer** seç ve oraya as.'),
 S('Tanıştırıldığın kişinin adını iki dakika sonra unuttun. Konuşma sürüyor. En iyisi?',['“Adını kaçırdım, bir daha söyler misin?” derim','Gece boyu adını söylemeden idare ederim','Tahmin ederim, yanlışsa gülerim','Ayrılırken başkasına sorarım'],'İki dakikada sormak **ilgi**, iki ay sonra sormak ayıptır. İkinci kez duyduğunda bu kez hemen resme çevir ve ayrılırken adıyla vedalaş.'),tag='Yap')

kalici=D('kalici','Silinmesin diye',9,
 A('Unutmak normaldir',
  T('Ebbinghaus 1885’te kendi üstünde ölçtü: anlamsız heceler **bir günde** büyük ölçüde siliniyor. Anlamlı şeyler daha yavaş gider ama onlar da gider.',**{f'c{i}':ob('cubuk',70+i*68,225,h=[170,100,75,58,48,42][i],w=48,c='#d98a5a') for i in range(6)},t=Y(300,60,'tekrarsız',19,KR)),
  T('Her **hatırlayış** eğriyi yatıklaştırır: bir dahaki sefer daha yavaş unutursun. O yüzden aralar **açılır**: 1 gün, 3 gün, 1 hafta, 2 hafta.',yeni=1,l=ob('cizgi',40,150,x2=440,y2=150,c='#a89a86',w=4),**{f'd{i}':ob('daire',[60,95,150,250,420][i],150,w=15,c='#2f7d43',t=['0','1','3','7','15'][i],z1=14) for i in range(5)},t=Y(240,80,'gün'))),
 eski('aralik1',h='Tekrar planı',b='Sınavın 30 gün sonra, en çok **beş** tekrarın var. Günlere dokun; eğri nasıl değişiyor izle. Sınav günü en az **%80**, bir ay sonra en az **%50** kalsın.'),
 A('Bakmak mı, çekmek mi?',
  T('Notu **yeniden okumak** iyi hissettirir ama az kalır: tanıdık gelmesi bilmek değildir. Kapağı kapatıp **aklından çekmek** zorlar, o zorlanma öğretir.',k1=kt(130,120,'yeniden oku\nkolay, az kalır',190,84,'#f0ece4',z1=18),k2=kt(350,120,'kapat, hatırla\nzor, çok kalır',190,84,'#d9f0dd',z1=18)),
  T('Sarayda bu çok kolay: yatmadan önce evinde **bir kez** yürü. Bir dakika sürer. Uyku gerisini yerleştirir.',yeni=1,a=em(130,150,'🌙',70),b=em(240,150,'🏠',80),c=em(350,150,'🚶',70))),
 S('İki öğrenci aynı metni 40 dakika çalıştı. Biri dört kez okudu. Öteki bir kez okuyup üç kez **kitabı kapatarak** hatırladıklarını yazdı. Bir hafta sonra?'.replace('**',''),['Yazan daha çok hatırlar, okuyan daha emin görünür','Okuyan daha çok hatırlar: dört kez gördü','Eşittir: süre aynı','Yazan daha az hatırlar: zorlandığı için yanlış öğrendi'],'Bu deney gerçekten yapıldı. Okuyanlar **kendilerine** daha çok güveniyordu ama bir hafta sonra belirgin biçimde geride kaldılar. Zorlanmak kötü işaret değildir.'),
 A('Son ölçüm',
  T('Başlangıçtaki testin aynısı: on iki eşya, üçer saniye. Bu kez **elin boş değil**. Eşyaları kendi evine bırakarak yürü.',a=em(90,150,'🚪',60),b=em(190,150,'👟',60),c=em(290,150,'🛋️',60),d=em(390,150,'🛏️',60)),
  T('Üç saniye kısa; sahne kusursuz olmasın, **ilk gelen saçmalığı** kabul et. On durak dolunca on birinciyi ilk durağa ekle.',y=Y(240,235,'ilk saçma fikir en iyisi',19,YS))),
 dict(t='hatirla',h='Son ölçüm',b='On iki eşya, üçer saniye, sonra yaz. Durakların her eşyada altta görünecek.',n=12,sec=3,bench='end',need=8,saray=1,ex='Yarın sabah, bakmadan bir kez daha yürü: kaçı hâlâ yerinde?'),tag='Yap')

yaz(ID,[('Bölüm 1: Bugünkü halin','Ölç ve parçala',[olc,parca]),('Bölüm 2: Saray','Kendi evinde yürü',[saray,market]),('Bölüm 3: Rakamlar ve yüzler','Sayıyı resme, ismi yüze',[sayi,isim]),('Bölüm 4: Kalsın','Tekrar ve son ölçüm',[kalici])],
 sub='Önce aklında kaç eşya kaldığını ölç. Sonra kendi evini hafıza sarayına çevir; listeleri, numaraları, isimleri duraklara bırak. Sonda aynı ölçüm, bu kez yöntemle.',
 review=[dict(k='Dört parça',v='Akıl aynı anda yaklaşık dört parça tutar; parçaları büyüt.'),dict(k='Hafıza sarayı',v='Tanıdık yolun duraklarına bırak, geri yürü.'),dict(k='İyi sahne',v='Büyük, hareketli, tuhaf; sesi ve kokusu olsun.'),dict(k='Boş durak',v='Yalnız o sahne zayıftır, gerisi durur.'),dict(k='İki liste, bir gün',v='Ayrı saray kullan, yoksa karışır.'),dict(k='Rakam resimleri',v='0 yumurta, 1 mum, 2 kuğu, 3 dudak, 4 yelken, 5 kanca, 6 salyangoz, 7 bumerang, 8 kardan adam, 9 balon.'),dict(k='İsim',v='Duy, resme çevir, yüzde bir yere as.'),dict(k='Tekrar aralığı',v='1, 3, 7, 15 gün. Aralar açılır.'),dict(k='Yeniden okuma',v='Tanıdık gelir ama kalmaz. Kapat ve aklından çek.')])
