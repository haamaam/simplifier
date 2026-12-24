from kur import *
K='#b5302a';Y='#2f7d43';OR='#b85a00';M='#2f6fa3';TOG='#f1ece0'
ID='roma-hayat'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Roma’da bir hayat',sub='',cat='tarih',icon='🏛️',theme='mavi',hero='roma',flag=True,review=[],units=[]),ensure_ascii=False))
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',17),**k)
SOK=dict(zf=ob('fon',240,145,z=-9,c='#dcebf5'),zz=ob('zemin',240,238,z=-8,c='#b8a888'))
ICE=dict(zf=ob('fon',240,145,z=-9,c='#ecd9bd'),zz=ob('zemin',240,238,z=-8,c='#a8714f'))
KIR=dict(zf=ob('fon',240,145,z=-9,c='#dde8ee'),zz=ob('zemin',240,238,z=-8,c='#8fa06a'))
KUM=dict(zf=ob('fon',240,145,z=-9,c='#f1e0bd'),zz=ob('zemin',240,238,z=-8,c='#e0c48a'))
def sen(x=120,**k): return kisi(x,238,**dict(dict(c='#c8773a',t='sen'),**k))
def ask(x,**k): return kisi(x,238,**dict(dict(c='#a8281e',sapka='migfer'),**k))

ev=D('ev','Altı katlı ev',9,
 A('Bir milyonluk şehir',
  T('Yıl **120** dolayları. Efes’ten gemiye bindin, Roma’ya indin. Karşında bir milyona yakın insan var. Avrupa’da bir şehir yeniden bu kadar kalabalık olmak için **1800’leri** bekleyecek.',**SOK,s=sen(110),e=ob('rminsula',340,238,s=0.95)),
  T('Filmlerde Roma mermerdir. Senin Roma’n tuğla, ahşap, duman ve gürültü. Nüfusun çok küçük bir parçası bahçeli evde oturur; geri kalanı **kirada**.',s=dict(yuz='saskin')),
  G('Kira evinin adı **insula**, yani “ada”. Bu, Roma’nın limanı Ostia’da ayakta kalan biri: altta dükkân kapıları, üstte daire pencereleri.','rom-insula'),
  T('Alt katlar tuğla, üst katlar çoğu zaman **ahşaptır**. Su yukarı çıkmaz, ısınma mangalladır. İmparatorlar yüksekliğe yirmi metre dolayında sınır koydu; uymayan çoktu.',yeni=1,**SOK,e=ob('rminsula',160,238),a=kt(370,80,'çatı altı: en ucuz',190,48,'#fdf0cf',z1=16),b=kt(370,150,'1. kat: en pahalı',190,48,'#d7e6f3',z1=16),c=kt(370,212,'zemin: dükkân',190,48,'#f0dcc8',z1=16))),
 A('Katın fiyatı',
  T('Kira **sesters** denen parayla ödenir. Liman işçisi iyi bir günde dört sesters kazanır. Kira yıllık konuşulur: 300 sesters, yetmiş beş iyi günün parasıdır.',**SOK,s=sen(110),p=ob('para',320,238,n=4,t='bir gün: 4 sesters')),
  T('Alçak kat değerlidir: su ve odun sırtta çıkar, yangında tek kaçış **merdivendir**. Herkes parasının yettiği en alçak katı ister.',yeni=1,**SOK,e=ob('rminsula',170,238),o=ok(300,60,300,220,'pahalanır',c=OR,tx=56)),
  T('Zemin katın derdi başka. Gündüz sokağa yük arabası sokmak yasak olduğu için arabalar **gece** girer. Demir tekerlek, taş yol, sabaha kadar.',yeni=1,zf=ob('fon',240,145,z=-9,c='#8b93b0'),zz=ob('zemin',240,238,z=-8,c='#6b6050'),e=ob('rminsula',150,238),a=kt(360,205,'yük arabası',150,54,'#e6cfa0'))),
 dict(t='rmev',h='Kim hangi kata?',tur=[
  dict(b='**Hamal**. Kazancı günü gününe. Kiraya bir yılda en çok **250** sesters ayırabiliyor.',para=250,ex='Bugünün tersine, çatı katı en **ucuz** yerdi: yüz basamak, akan dam, güvercinler.'),
  dict(b='**Fırıncı**. Ekmeği fırından yeni çıkmış satacak. Kesesinde **1500** var.',para=1500,sokak=1,ex='Aile dükkânın arkasında ya da üstündeki asma katta yatardı.'),
  dict(b='**Zengin dul**. **3000** sesters verebilir. Uykusu hafif, dizleri ağrıyor.',para=3000,sessiz=1,ex='Zemine de parası yeterdi ama uyuyamazdı. Yük arabalarını gündüz yasaklayan **Julius Caesar’dı**.'),
  dict(b='**Terzi**, iki çocuklu. Kiraya **600** ayırabiliyor.',para=600,ex='Üçüncü kat: su kovası altmış basamak, ama kaçacak vakit var.')],
  ex='Yangın hep aşağıdan başlar. Şair Juvenalis yazmıştı: en son yanan, tepesinde yalnız **kiremit** olandır. Kaçacak yeri de yoktur. Kiraları öğretmek için yuvarladık.'),
 kk('Efes’ten gelmiş kiracı','Gece yarısı duman',
  dict(z='Üçüncü kat',b='Uyandın. Alt kattan duman geliyor. İçeride bir yıllık birikimin duran **sandık** var.',a=dict(**ICE,s=sen(150,yuz='saskin'),d=ob('kutu',340,203,w=80,h=70,c='#8a5a3a',t='sandık',tc='#fff',z1=15)),
   o=[['Bağırır, herkesi merdivene sürerim','Komşu çocukları kucağında, aşağı indin. Merdiven iki dakika sonra çöktü.'],['Önce sandığı indirmeye çalışırım','Sandık merdivende sıkıştı. Arkandakiler üstünden atladı; zor kurtuldun.']]),
  dict(z='Sokakta',b='**Vigiles** geldi: yedi bin kişilik gece bekçileri. Ellerinde kova, kanca ve balta. Yan evi yıkmaya başladılar.',a=dict(**SOK,d=None,e=ob('rminsula',345,238,s=0.95,ates=0.6),v=kisi(200,238,c='#7a2f22',sapka='migfer',t='vigiles'),s=dict(x=80)),
   o=[['Kancaya ben de asılırım','Yanacak bir şey kalmayınca ateş durdu. Hortum yoksa yangın **boşlukla** söndürülür.'],['Yan evi yıkmayın diye bağırırım','Yan evin sahibi sana sarıldı. Yarım saat sonra o ev de, arkasındaki de yandı.']]),
  dict(z='Sabah',b='Ev sahibi enkazın başında. Aynı arsaya **bir kat fazlasını** yapacak. Kiracı arıyor.',a=dict(v=None,e=None,en=ob('kutu',350,220,w=170,h=36,c='#5a4a40',t='enkaz',tc='#fff',z1=16),h=kisi(200,238,c=TOG,t='ev sahibi')),
   o=[['Yine tutarım; işim bu sokakta','Yeni ev eskisinin aynısı oldu. Roma’da herkes en az bir yangın gördü.','son','Aynı sokak'],['Şehrin kenarına taşınırım','Ucuz ve sakin. Her sabah şafaktan önce bir saat yürüyorsun.','son','Uzak ama sağlam']])),
 S('Bugün manzaralı üst kat pahalıdır. Roma’da neden ucuzdu?',['Suyu ve kendini sırtında çıkarırdın','Romalılar yüksekten korkardı, inmek isterdi','Üst katlarda yalnız köleler otururdu'],'Pahalılığı tersine çeviren iki şey var: suyu iten **pompa** ve insanı taşıyan **asansör**. İkisi de 1800’lerde yaygınlaştı.'),tag='Yap')

su=D('su','Su şehre yürüyor',9,
 A('Pompa yok, eğim var',
  T('Mahallenin çeşmesi gece gündüz akıyor. Su dağlardan geliyor ve onu iten tek şey **yokuş aşağı** olması.',**SOK,k=ob('rmkemerli',310,238,n=6,w=50,h=120),s=sen(70)),
  G('İspanya’da **Segovia**. Bu taşların arasında **harç yok**; onları kendi ağırlıkları tutuyor. Tepesindeki oluk yirminci yüzyıla kadar şehre su taşıdı.','rom-segovia'),
  T('Asıl yol kemer değildir. Roma’ya gelen su yollarının **büyük kısmı yerin altındaydı**: serin, temiz, düşmanın gözünden uzak. Kemer yalnız çukuru geçmek için.',yeni=1,**KIR,a=ob('kutu',240,262,w=440,h=14,c='#6fb6e6',cc='#4a6a86'),o=ok(150,170,150,250,'su burada',c=M,tx=54),m=ob('agac',330,238),m2=ob('agac',390,238))),
 dict(t='rmkemer',h='Suyu şehre indir',tur=[
  dict(b='Düz ova. Kaynak **30 km** uzakta ve depodan yalnız **10 metre** yüksek. Eğimi ayarla.',H=10,L=30,V=0,ex='On metreyi otuz kilometreye yaydın. Ustalar bu inceliği **chorobates** denen, üstünde su oluğu bulunan altı metrelik bir masayla ölçtü.'),
  dict(b='Kaynak **20 km** ötede, 17 metre yukarıda; arada derin bir **vadi** var. Düz gidersen köprü çok yüksek.',H=17,L=20,V=-80,ex='Nîmes’te tam bunu yaptılar: kuş uçuşu yirmi kilometre için **elli kilometre** dolaştılar.')],
  ex='Mühendislik burada taş taşımak değil, **nereden geçeceğini** bilmektir.'),
 A('Vadinin üstündeki sonuç',
  G('**Pont du Gard**, 49 metre. O elli kilometrelik yolun vadiyi geçtiği yer. Kanal kilometrede ortalama **25 santim** kadar iner.','rom-gard'),
  T('Su şehirde depoya girer, oradan bölünür: **çeşmeler**, **hamamlar** ve parası olanın evi. Çoğunluk kovayla taşır.',**SOK,d=kt(240,60,'depo',120,50,'#cfe6f5'),a=kt(90,180,'çeşme',120,50,'#d9f0dd'),b=kt(240,180,'hamam',120,50,'#fdf0cf'),c=kt(390,180,'zengin evi',130,50,'#f0dcc8'),o1=ok(200,88,110,150,c=M),o2=ok(240,88,240,150,c=M),o3=ok(280,88,370,150,c=M)),
  G('Artan su tuvaletleri yıkardı. Ostia’daki bu tuvalette bölme **yok**: yan yana oturulur, konuşulurdu. Mermerin altındaki oluktan su geçerdi.','rom-tuvalet')),
 dict(t='tani',h='Hamamda bir öğleden sonra',tur=[
  dict(b='Zemin o kadar sıcak ki herkes **tahta nalın** giyiyor. Duvarlar da ılık. Odada ateş de duman da yok; bitişik bölmede köleler durmadan odun atıyor. Isı nereden geliyor?',a=dict(**ICE,s=sen(120),b=ob('kutu',330,205,w=200,h=60,c='#8cc8ea',t='sıcak havuz',z1=16)),o=['Zeminin altında ateş dolaşıyor','Havuzun dibinde kaynar kaynak var','Duvar diplerinde mangallar yanıyor'],ex='Adı **hypocaustum**: döşeme tuğla ayaklar üstünde durur; odun ateşinin sıcak havası altından ve duvarların içinden geçer. Yerden ısıtmanın atası.',no=['','Kaynak olsa yalnız havuz ısınırdı.','İçeride duman yok.']),
  dict(b='Giriş, bir ekmeğin **sekizde biri**. Kapıda kocaman harflerle eski imparator **Traianus’un** adı yazıyor. Bu dev binayı neden yaptırdı?',a=dict(**ICE,s=sen(120),b=ob('banka',330,238,s=1.4,ad='HAMAM'),p=yazi(330,60,'giriş: neredeyse bedava',18,OR)),o=['Halkın gönlünü kazanmak için','Biletten para kazanmak için','Yalnız senatörler yıkansın diye'],ex='Her giren o adı görür. Yoksul da senatör de **aynı suya** girer; Roma’da sınıfların karşılaştığı ender yerdir.',no=['','Bu fiyatla kâr çıkmaz.','Senatör için olsa giriş bu kadar ucuz olur muydu?']),
  dict(b='Bir hasta da aynı havuzda. Su ılık, yüzünde yağ var, günlerdir değişmemiş. Hamam seni **temiz** mi tutar?',a=dict(**ICE,s=sen(120),h=kisi(230,238,c='#8a919e',yuz='uzgun',t='hasta'),b=ob('kutu',380,205,w=160,h=60,c='#8cc8ea',t='aynı su',z1=16)),o=['Rahatlatır ama hastalık da yayar','Evet, sıcak su bütün mikropları öldürür','Hayır, çünkü kimse yıkanmazdı'],ex='Mikrop bilinmiyordu, havuz suyu seyrek değişirdi. Kazılarda çıkan izler, **bağırsak kurtlarının** hamamlara rağmen yaygın olduğunu gösteriyor.',no=['','Havuz suyu kaynar değil, ılık.','Her gün giden çoktu.'])]),
 S('Yüz yıllık bir su yolunda su azaldı, çatlak yok. İçine giren usta, duvarda çaydanlığın dibindeki gibi beyaz, sert bir kabuk gördü. Ne olmuş?',['Biriken kireç kanalı daraltmış','Yokuş zamanla düzleşmiş','Taşlar suyu içine çekmiş'],'Nîmes kanalının duvarında yer yer yarım metreye yaklaşan **kireç** katmanı var. Ağaç halkası gibi okunur; bakımın ne zaman bırakıldığını söyler.'),tag='Yap')

para=D('para','Bir günlük para',8,
 A('Dört sesters',
  T('Limanda çuval taşıdın. Akşam avucuna **dört sesters**, yani bir gümüş **denarius** koydular. İyi bir gün.',**SOK,s=sen(110),p=ob('rmsikke',330,110,saf=93,w=46,d='1 denarius',t='= 4 sesters = 16 as')),
  T('Bir as’a kaba bir şarap, iki as’a bir ekmek. Kira, zeytinyağı, odun derken bir aile günde **üç sesters** kadar harcar. İş ise her gün yok.',yeni=1,a=kt(90,120,'şarap\n1 as',130,80,'#ead3dc'),b=kt(240,120,'ekmek\n2 as',130,80,'#f0dcc8'),c=kt(395,120,'aile, bir gün\n12 as',140,80,'#fdf0cf')),
  G('Evde ocak yoksa yemek sokaktadır. Bu, bir **thermopolium**: tezgâha gömülü küplerden yemek ve kuru yiyecek satılırdı. Roma’nın hazır yemeği.','rom-lokanta'),
  T('Bir de **annona**: kayıtlı iki yüz bin kadar erkek yurttaş her ay otuz kilodan fazla **bedava buğday** alır. Kadın, köle ve yabancı listede yoktur.',yeni=1,**SOK,a=kisi(80,238,c='#8a6a4a',t='yurttaş'),t1=ob('tik',80,60,w=16),b=kisi(190,238,c='#7a5a7a',kad=1,t='kadın'),x1=ob('carpi',190,60,w=13),c=kisi(300,238,c='#6a6a5a',t='köle'),x2=ob('carpi',300,60,w=13),d=kisi(410,238,c='#c8773a',t='sen'),x3=ob('carpi',410,60,w=13))),
 kk('Efes’ten gelmiş hamal','Üç gün iş yok',
  dict(z='Sabah',b='Kesende **altı sesters** var. Üç gün iş çıkmadı.',a=dict(**SOK,s=sen(110,yuz='uzgun'),p=ob('para',330,238,n=6,t='6 sesters')),
   o=[['Zengin bir evin kapısında sıraya girerim','**Salutatio**: patron sabah kapısındakileri kabul eder. Selam verdin; küçük bir sepet yemek ve biraz para aldın.'],['Tefeciden borç alırım','Yirmi sesters verdi, ay sonunda daha fazlasını isteyecek. Komşun seni bir **patronla** tanıştırdı.']]),
  dict(z='Forum',b='Patronun, şehrin ana meydanı **forumda** davası var. “Yarın orada **benim için alkışlayacaksın**.”',a=dict(p=None,h=kisi(330,238,c=TOG,t='patron'),b=ob('balon',330,78,t='Yarın forumdasın.')),
   o=[['Giderim; bu ilişki karşılıklı','Sen ona kalabalık oldun, senin başın derde girince o **avukat** bulacak. Roma’nın gizli düzeni budur.'],['Gitmem; ben kimsenin alkışçısı değilim','Patron bir şey demedi. Ertesi sabah kapıda adın okunmadı.']]),
  dict(z='Akşam',b='Fırıncı sana ortaklık öneriyor: **bütün birikimin** karşılığı kârın yarısı.',a=dict(h=dict(c='#e6dcc8',t='fırıncı',sapka='asci'),b=dict(t='Yarı yarıya!')),
   o=[['Önce tahılı nereden aldığını sorarım','Tahıl Mısır’dan geliyormuş; kışın gemi yok, fiyat artıyor. Payını kış **stokuna** göre pazarlık ettin.','son','Dikkatli ortak'],['Hemen kabul ederim','İlk kış tahıl gemileri gelmedi. Fırın iki ay soğuk kaldı.','son','Aceleci ortak']]),
  ex='Emeklilik, işsizlik parası, banka hesabı yok. Güvence, **tanıdığın insanlardır**.'),
 dict(t='tani',h='Duvardan okunan hayat',tur=[
  dict(b='Pompeii’de bir duvara kazınmış gerçek bir şiir böyle başlıyor. Bu bize en çok neyi gösterir?',a=dict(g=ob('kutu',240,130,w=400,h=150,c='#e3c9a0',t='“Ah, keşke kollarını\nboynuma dolasaydın…”',z1=23)),o=['Sokakta okuyup yazabilenler vardı','Duvara yazı yazmak yasaktı','Pompeii bir şairler şehriydi'],ex='Pompeii duvarlarında **on bin** kadar yazı bulundu: aşk, seçim reklamı, hesap, küfür. Herkes okumazdı ama okuyan yalnız zengin değildi.',no=['','Yasak olsa on bin yazı olmazdı.','Aynı duvarlarda alışveriş hesapları da var.']),
  dict(b='Bir meyhanenin duvarı. Bu yazı **ne**?',a=dict(g=ob('kutu',240,130,w=400,h=150,c='#e3c9a0',t='1 as: içersin\n2 as: iyisini içersin\n4 as: Falernum içersin',z1=23)),o=['Fiyat listesi','Vergi tarifesi','İlaç reçetesi'],ex='Falernum en ünlü şaraptı. Roma’da da **marka** vardı; sahtesi de.',no=['','Vergi memuru içkinin iyisini ayırmaz.','İçilen ilaç değil, şarap.'])]),
 S('Kıtlık yılı. İmparator Claudius forumda yürürken kalabalık üstüne ekmek kabuğu yağdırıyor, saraya zor kaçıyor. Bedava buğday en çok neye yarıyor?',['Kalabalığı sakin tutmaya','Çiftçiyi zengin etmeye','Orduya asker bulmaya'],'Aç kalabalık imparatoru devirebilirdi. İmparatorlar Mısır’ı bu yüzden **kendi mülkleri** gibi tuttu: ekmeği tutan Roma’yı tutar.'),tag='Yap')

kole=D('kole','Zincir ve özgürlük',9,
 A('Şehri taşıyan insanlar',
  T('Tahminlere göre İtalya’da her beş altı kişiden biri **köleydi**: savaş esiri, korsan kurbanı, terk edilmiş bebek ya da köle anneden doğan. Deri rengine göre değildi.',**SOK,a=kisi(90,238,c='#6a6a5a'),b=kisi(170,238,c='#7a6a4a',ten='b'),c=kisi(250,238,c='#5a6a5a',kad=1,ten='d'),d=kisi(330,238,c='#6a5a5a',ten='c'),e=kisi(410,238,c='#6a6a6a',kad=1)),
  T('Hukukta kişi değil **maldı**. Satılır, dövülür, ailesinden ayrılabilirdi. Romalıların çoğu bunu doğal bulurdu; düzeni toptan kaldırmayı öneren pek ses kalmadı.',b=None,d=None),
  T('İşe bakarak ayıramazdın: tarlada, madende, mutfakta da köle vardı; **okulda, muayenehanede, kasanın başında** da. Kapalı olan, yurttaşlık isteyen yerlerdi: oy, mahkeme, ordu, yönetim.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='her iş açık\nen ağırından en incesine',c='#d9f0dd',z1=16),k2=ob('kutu',355,120,w=205,h=88,t='kapalı\noy, ordu, yönetim',c='#f8ded8',z1=16)),
  T('Bulunmuş bir demir tasmanın üstünde şu yazar: “**Kaçtım, yakala beni.** Beni efendim Zoninus’a geri götürürsen bir altın alırsın.” Benzeri kırk beş kadar tasma biliniyor.',yeni=1,h=ob('halka',240,100,w=62,h=9,c='#6b6054'),y=kt(240,215,'“kaçtım, yakala beni”',300,54,'#c9b18a'))),
 dict(t='fmsort',q='Köle olabilir miydi?',b='Bu işi yapan biri Roma’da köle olabilir miydi, yoksa hukuken olamaz mıydı?',bins=[dict(k='e',n='Olabilir'),dict(k='h',n='Olamaz')],items=[
  dict(i='📜',t='Zengin çocuklara Yunanca öğreten hoca.',a='e',ex='Eğitimli Yunan esirler pahalıydı; öğrencisi efendisinin oğluydu.',no='Bilgili olmak özgür yapar mıydı?'),
  dict(i='⛏️',t='İspanya’daki gümüş madeninde çalışan işçi.',a='e',ex='En ağır yazgılardan biri buydu; madende ömür kısaydı.',no='Bu işe kim kendi isteğiyle girerdi?'),
  dict(i='🏛️',t='Senatoda oturan üye.',a='h',ex='Senatör özgür doğmuş ve çok varlıklı olmalıydı.',no='Mal sayılan biri yasa oylayabilir mi?'),
  dict(i='💰',t='Bir bankerin hesaplarını yöneten muhasebeci.',a='e',ex='Bazı köleler efendileri adına servet yönetti, hatta **kendi köleleri** oldu.',no='Güvenilen kişi mutlaka özgür müdür?'),
  dict(i='🛡️',t='Lejyondaki asker.',a='h',ex='Lejyona yalnız **yurttaş** girerdi. Köle olduğunu gizleyen ağır cezalandırılırdı.',no='Lejyona girmenin ilk koşulu neydi?'),
  dict(i='🩺',t='Aile hekimi.',a='e',ex='Roma’daki hekimlerin çoğu Yunandı; birçoğu köle ya da azatlıydı.',no='Hocalık yapan köle varsa hekimlik neden olmasın?')]),
 kk('köle Hermes','Hermes’in on yılı',
  dict(z='Birinci yıl',b='Bu kez sen **Hermes’sin**: bir kumaşçının kölesi. Efendin dükkândan küçük bir pay biriktirmene izin veriyor: **peculium**.',a=dict(**ICE,s=kisi(110,238,c='#6a6a5a',t='Hermes'),h=kisi(370,238,c=TOG,t='efendi'),p=ob('para',240,238,n=3)),
   o=[['Biriktiririm; bedelimi ödeyebilirim','Kendi fiyatın iki bin sesters. Yılda iki üç yüz biriktirebiliyorsun.'],['Kaçarım','Üç gün sonra bir kaçak avcısı seni buldu. Alnına damga vurdular, baştan başladın.']]),
  dict(z='Altıncı yıl',b='Sevdiğin kadın da aynı evde köle. Çocuğunuz olursa **o da köle doğar**. Birikimin bir kişiye yetiyor.',a=dict(k=kisi(240,238,c='#8a6a7a',kad=1,uzun=1,t='Prima'),p=None),
   o=[['Önce onu özgür kılarım','Artık çocuğunuz **özgür doğacak**: çocuk annenin durumunu alır.'],['Önce kendimi özgür kılarım','Dışarıda daha çok kazandın. Ama bir yıl sonra doğan oğlun efendinin malı oldu.']]),
  dict(z='Onuncu yıl',b='Yargıcın önünde değneğin ucu omzuna değdi: artık **azatlısın**. Eski efendin “patronun” oldu, ona iş borcun var.',a=dict(s=dict(yuz='mutlu',c='#c8773a')),
   o=[['Yanında ortak kalırım','Kumaşçı Hermes: tabelada senin adın var. Bundan sonra doğan çocukların **özgür doğmuş** sayılacak.','son','Tabeladaki ad'],['Uzaklaşır, kendi yolumu çizerim','Ostia’da küçük bir dükkân. Eski efendin bayramlarda selam bekliyor.','son','Kendi kapın']]),
  ex='Roma’yı komşularının çoğundan ayıran buydu: azat edilen **yurttaş olabiliyordu**. Bu, köleliği yumuşatmaz; umut, düzenin en güçlü zinciriydi.'),
 S('Zoninus’un tasmasını okuyan bir tarihçi hangi sonucu güvenle çıkarabilir?',['Bazı köleler kaçıyordu','Bütün köleler tasma takardı','Köleler genelde iyi bakılırdı'],'Tek nesne herkesi anlatmaz; ama böyle bir tasmanın **yapılmış olması** kaçışın gerçek bir dert olduğunu gösterir. Kanıt neye izin veriyorsa o kadar söyle.'),tag='Yap')

lejyon=D('lejyon','Yirmi beş yıl',9,
 A('Kardeşin yazıldı',
  G('Kardeşin **lejyona**, beş bin kişilik bir birliğe girdi: yirmi yaşında, yurttaş. Fotoğraftakiler bugünün canlandırmacıları; kalkan, miğfer ve plakalı zırh **buluntulara göre** yapılmış.','rom-asker'),
  T('Yılda **300 denarius** alıyor; yemek, çizme ve çadır parası ondan kesiliyor. Süre yirmi beş yıl. Asker resmen evlenemez; çoğunun yine de bir ailesi olur.',**KIR,a=ask(120,t='kardeşin'),k=ob('rmkalkan',175,238),p=ob('rmsikke',350,110,saf=89,w=42,d='300 / yıl')),
  T('Günde otuz kilometreye yakın yürür, sırtında otuz kilo dolayında yük. Sonra oturmaz: her akşam **kazma kürek** çıkar.',yeni=1,**KIR,a=ask(90,adim=1),b=ask(170,adim=1),c=ask(250,adim=1),o=ok(300,150,430,150,'30 km',c=OR))),
 dict(t='isle',h='Akşam kampı',b='Düşman topraklarındasın, hava kararmadan **üç saat** var. Beş bin kişilik kampı kur.',a=dict(z=ob('rmkamp',240,140,e=0)),**{'is':[
  dict(t='Öncü ekip suya yakın bir yamaç seçsin',ok='Su yakın, görüş açık, orman uzakta.',a=dict(z=dict(e=1))),
  dict(t='Ölçücü merkeze bayrak dikip yolları çizsin',ok='Her kamp **aynı plan**. Karanlıkta bile herkes çadırını bulur.',er='Daha yer belli değil.',a=dict(z=dict(e=2))),
  dict(t='Yarısı nöbette, yarısı hendek kazsın',ok='Çıkan toprak içeriye yığıldı: hendek ile duvar aynı kürekten.',er='Nereye kazılacağını çizgi söyler.',a=dict(z=dict(e=3))),
  dict(t='Taşınan kazıkları duvarın üstüne dik',ok='Askerler kazıkları sırtlarında taşımıştı. Çit bitti.',er='Dikilecek toprak duvar daha yok.',a=dict(z=dict(e=4))),
  dict(t='Çadırları kur, parolayı dağıt',ok='Sekiz kişilik çadırlar. Parola her gece değişir, **tahtaya yazılıp** elden ele döner.',er='Duvarsız uyunmaz.',a=dict(z=dict(e=5)))]},ex='Sabah söküp yine yürüdüler. Roma savaşları cesaretten çok **düzenle** kazandı. Avrupa’daki birçok şehir böyle bir kampın üstünde büyüdü.'),
 A('Dünyanın kenarı',
  G('Britanya’da **Hadrian Duvarı**: denizden denize 117 kilometre, 122’de başladı, üç lejyon yaptı. İşi yalnız savaş değil; geçeni saymak ve denetlemekti.','rom-duvar'),
  T('Duvarın yakınındaki **Vindolanda** kalesinin çamurunda mektuplar bozulmadan kaldı. Biri askere gelen bir koliyi anlatıyor: çorap, iki çift sandalet ve **iki don**.',**KIR,a=ask(110,t='nöbetçi'),m=kt(320,120,'çorap,\niki çift sandalet,\niki don',240,110,'#c9a878')),
  T('Bir başkasında komutanın karısı Claudia Severa arkadaşını **doğum gününe** çağırıyor. Son satırlar kendi elinden: Latincede bir kadının bilinen en eski el yazılarından.',a=None,m=dict(t='“Doğum günüme gel;\nseni bekliyorum,\nkardeşim.”'),k=kisi(110,238,c='#8a4a6a',kad=1,uzun=1,t='Severa'))),
 kk('sınırda bir lejyoner','Sınırda bir gece',
  dict(z='Nöbet',b='Bu kez nöbetçi sensin. Kar yağıyor. Kapıda bir yerli aile **içeri** geçmek istiyor. Emir: gece kapı açılmaz.',a=dict(**KIR,s=ask(120,t='sen'),a=kisi(330,238,c='#6a7a4a',sakal=1,t='çoban'),b=kisi(410,238,c='#8a6a4a',kad=1)),
   o=[['Subayı uyandırır, kararı ona bırakırım','Subay silah aradı, aileyi avluda ateş başında tuttu. Emir de korundu, aile de.'],['Kapıyı kendim açarım','Sabah sayım tutmadı. Nöbette emre uymamanın cezası **dayak**, bazen ölümdü. Bu kez sopayla kurtuldun.']]),
  dict(z='Yirmi beş yıl sonra',b='Terhis. Önünde iki yol: **toprak** ya da **para**.',a=dict(s=dict(sakal=1,sac='#b8b2a8'),a=None,b=None,t=kt(330,100,'toprak',150,60,'#cfe0b8'),p=kt(330,180,'3000 denarius',170,60,'#fdf0cf')),
   o=[['Toprağı alır, sınırda yerleşirim','Eski askerler köy kurdu, köyler şehir oldu. Torunların Latince konuşuyor.','son','Sınır köyü'],['Parayı alır, Roma’ya dönerim','On yıllık maaş bir kerede. Çatı altından birinci kata taşındın.','son','Birinci kat']])),
 S('Yurttaş olmayan lejyona giremez; yardımcı birlikte aynı 25 yılı daha az maaşla yapar, savaşta öne sürülür. Neden razı olsun?',['Terhiste yurttaşlık alıyorlardı','Lejyondan daha çok kazanıyorlardı','Hiç savaşa gönderilmiyorlardı'],'Terhiste verilen bronz belge şunu derdi: artık **Romalısın**. Roma, yendiği halkları böyle kendi ordusuna kattı.'),tag='Yap')

oyun=D('oyun','Arenada bir gün',8,
 A('Elli bin kişi, bedava',
  G('**Colosseum**, 80 yılında açıldı, elli bin dolayında kişi alıyordu. Giriş parasızdı ama yerini **sınıfın** belirlerdi: önde senatörler, en tepede kadınlar ve köleler.','rom-arena'),
  T('Günün programı bellidir. **Sabah** hayvanlar, **öğle** idamlar, **öğleden sonra** gladyatörler. Filozof Seneca öğle arasından “daha acımasız” döndüğünü yazdı.',a=kt(90,120,'sabah\nhayvanlar',130,84,'#d9e6c8'),b=kt(240,120,'öğle\nidamlar',130,84,'#f0cfc8'),c=kt(390,120,'öğleden sonra\ngladyatörler',140,84,'#fdf0cf')),
  T('Gladyatör pahalı bir yatırımdır: yıllarca eğitilir, hekimi vardır, arpa ve baklayla beslenir. Çoğu köleydi; bazıları borçtan ya da ün için **gönüllü** yazıldı.',yeni=1,**KUM,a=kisi(150,238,c='#8a6a4a',sapka='migfer',sc='#c9a24a',t='kalkanlı'),k=ob('rmkalkan',200,238),b=kisi(330,238,c='#5a7a8a',t='ağcı'),u=ob('cizgi',352,130,x2=352,y2=236,c='#6b5232',w=5),u2=yazi(352,136,'Ψ',34,'#6b7380'))),
 dict(t='tani',h='Film mi, kanıt mı?',tur=[
  dict(z='Film: “Ya zafer ya ölüm.”',b='Kanıt: bir mezar taşında “34 dövüş, 21 zafer, 9 beraberlik, **4 yenilgi**” yazıyor. Bundan ne çıkar?',a=dict(g=kt(240,130,'34 dövüş · 21 zafer\n9 beraberlik · 4 yenilgi',360,110,'#e6dcc8',z1=22)),o=['Yenilen her zaman ölmüyordu','Her dövüş ölümle bitiyordu','Dövüşler tamamen gösteriydi'],ex='Suriyeli gladyatör **Flamma**. Dört kez yenildi, dört kez bağışlandı. Eğitimli dövüşçü pahalıydı; her maçta birini kaybetmek kimsenin işine gelmezdi.',no=['','O zaman dört yenilgi nasıl yazılabilirdi?','Taş 30 yaşında ölen birinin; tehlike gerçekti.']),
  dict(z='Film: “Ölecekler seni selamlar!”',b='Kanıt: söz, antik metinlerde **tek bir gün** için geçiyor: 52 yılında gölde yapılan bir deniz savaşı. Söyleyenler idam mahkûmu.',a=dict(g=kt(240,130,'yalnız 52 yılı\nsöyleyen: mahkûmlar',340,110,'#e6dcc8',z1=22)),o=['Gladyatörlerin âdeti olduğuna kanıt yok','Her dövüşten önce söylenirdi','Sözü bir film senaristi uydurdu'],ex='Bir kez olmuş bir şeyi “hep böyleydi” diye anlatmak, tarihin en sık yapılan hatalarındandır.',no=['','Tek bir günden “her gün” çıkar mı?','Söz gerçekten antik bir metinde var.']),
  dict(z='Film: başparmak aşağı, ölüm.',b='Kanıt: Latince metin yalnız “**çevrilmiş** başparmak” diyor. Hangi yöne çevrildiği yazmıyor.',a=dict(g=kt(240,130,'👍  ?  👎',320,110,'#e6dcc8',z1=50)),o=['Yönünü kesin bilmiyoruz','Aşağı çevrilirdi','Yukarı çevrilirdi'],ex='Bildiğimiz hareketi 1872’de Fransız ressam **Gérôme’un** tablosu yaydı; filmler de tablodan aldı.',no=['','Metinde yön yok.','Bunu savunanlar da var, ama metinde yön yok.']),
  dict(z='Söylenti: vomitorium, kusma odası.',b='Kanıt: Latince fiil “**dışarı püskürtmek**” demek. Kelimeyi kullanan yazar, tiyatroda yerine koşan kalabalıktan söz ediyor.',a=dict(g=kt(240,130,'vomere = püskürtmek\nyer: tiyatro',350,110,'#e6dcc8',z1=22)),o=['Tribünün geçidi: insan püskürtür','Yemekte kusulan özel oda','Oyuncuların hazırlık odası'],ex='Colosseum’un geçitleri binlerce kişiyi dakikalar içinde sokağa boşaltırdı. Bugünün stadyumları aynı çözümü kullanıyor.',no=['','Kazılan villaların hiçbirinde böyle bir oda bulunmadı.','Yazar oyuncudan değil, kalabalıktan söz ediyor.'])]),
 kk('Efes’ten gelmiş seyirci','Tribünde',
  dict(z='Öğleden sonra',b='Yenilen dövüşçü elini kaldırdı: **af diliyor**. İyi dövüştü. Gösteriyi düzenleyen, kalabalığa bakıyor.',a=dict(**KUM,h=ob('kalabalik',240,100,n=22),a=kisi(190,238,c='#5a7a8a',el=1),b=kisi(300,238,c='#8a6a4a',sapka='migfer',sc='#c9a24a')),
   o=[['“Bırak!” diye bağırırım','“Mitte!” sesleri çoğaldı. Düzenleyen kalabalığa uydu; dövüşçü yürüyerek çıktı.'],['Susar, izlerim','Yanındakiler senin yerine bağırdı. Karar yine **kalabalığın** oldu.']]),
  dict(z='Çıkışta',b='Bütün gün yiyecek dağıtıldı, vergi zammı **hiç konuşulmadı**. Komşun: “İmparatorumuz cömert.”',a=dict(**SOK,h=None,a=None,b=None,s=sen(150),n=kisi(320,238,c='#7a6a4a',t='komşu'),bl=ob('balon',320,78,t='Ne cömert!')),
   o=[['Parayı kimin ödediğini sorarım','“Eyaletler,” dedi komşun, omuz silkerek. Cömertlik, başkasının vergisiyle.','son','Soran'],['“Öyle,” derim','Juvenalis bunu iki kelimeyle yazmıştı: **ekmek ve sirk**.','son','Memnun']])),
 S('Colosseum’un kemerlerinde hâlâ sayılar okunuyor: LII, LIII, LIIII. Seyircinin elinde de sayılı bir işaret vardı. Bu neye yarardı?',['Herkesin kendi kapısından girmesine','Gladyatörlerin sırasını belirlemeye','Kemerin yapıldığı yılı yazmaya'],'Kapı ayrı bir **merdivene**, merdiven doğruca senin sırana çıkar. Elli bin kişi böyle karışmadan yerleşirdi. Bugünkü maç biletinde de kapı numarası yazar.'),tag='Yap')

imp=D('imp','Tahtın bedeli',10,
 A('Kral olmayan kral',
  G('**Augustus**. İç savaşı kazandı ama “kral” demedi; Romalılar kralı sevmezdi. Kendine “birinci yurttaş” dedi, senatoyu yerinde bıraktı, **orduyu** kendinde tuttu.','rom-augustus'),
  T('Böylece iki yüz yıllık görece barış başladı. Zayıf yanı şuydu: yeni imparatorun nasıl seçileceğine dair **kural yoktu**. Kararı çoğu zaman kılıç verdi.',**ICE,a=kisi(150,238,c=TOG,t='senato'),b=ask(310,t='ordu'),k=ob('rmkalkan',365,238),y=yazi(240,50,'Kim seçecek?',24,K)),
  T('Torununun torunları zor bir yüzyıla doğdu. **235–284** arasında yirmiden fazla imparator geldi, çoğu öldürüldü. Salgın vardı, sınırlarda savaş vardı, para yetmiyordu.',yeni=1,**ICE,a=kisi(80,238,c='#7a3a8a',sapka='tac'),x1=ob('carpi',80,56,w=16),b=kisi(185,238,c='#7a3a8a',sapka='tac'),x2=ob('carpi',185,56,w=16),c=kisi(290,238,c='#7a3a8a',sapka='tac'),x3=ob('carpi',290,56,w=16),d=kisi(395,238,c='#7a3a8a',sapka='tac',yuz='saskin'),y=yazi(395,64,'?',34,K))),
 A('Hazine boş',
  T('Bu kez imparator sensin ve para yetmiyor. **Vergiyi artırırsan** eyaletler, yani İtalya dışındaki topraklar kızar. **Maaşı kısarsan** ordu kızar.',**ICE,s=kisi(110,238,c='#7a3a8a',sapka='tac',t='sen'),a=kt(320,90,'vergi: eyaletler kızar',240,54,'#f8ded8',z1=16),b=kt(320,170,'maaş: ordu kızar',240,54,'#f8ded8',z1=16)),
  T('Üçüncü yol: paraya daha az gümüş koy, aynı gümüşten **daha çok para** bas. Bugün kimse kızmaz. Satıcı fark edince her şeye zam yapar; maaş daha az ekmek alır.',yeni=1,a=ob('rmsikke',120,110,saf=90,w=44,d='gümüş %90'),b=ob('rmsikke',350,110,saf=45,w=44,d='gümüş %45'),o=ok(180,110,290,110,c=OR))),
 dict(t='rmpara',h='Sekiz yıl tahtta kal',b='Her yıl para eksik. Ordu ve eyalet sayısı **hoşnutluktur**; sıfıra inerse düşersin. Fiyatlar %100’den başlar, sonunda **%200’ü** geçmesin.',ex='Tek bir yola yüklenen devrildi. Gerçekte imparatorlar en çok **gümüşü** seçti, çünkü bedeli bir sonraki yıla kalıyordu. Kuralları öğretmek için yalınlaştırdık.'),
 A('Aynı para, daha az gümüş',
  G('Üçüncü yüzyılın paraları. Üst sıradakiler hâlâ gümüş rengi, alttakiler neredeyse **bakır**. Hepsinin üstünde yine imparatorun başı var.','rom-paralar'),
  T('Gümüş payı Augustus’ta yüzde doksan beş dolayındaydı. 200 yılında Severus’ta yarıya, 268’de Gallienus’ta **birkaç puana** indi. Oranlar kaynağa göre biraz değişir.',a=ob('rmsikke',90,110,saf=95,w=44,d='%95 dolayı',t='Augustus'),b=ob('rmsikke',240,110,saf=52,w=44,d='%50 dolayı',t='Severus'),c=ob('rmsikke',390,110,saf=5,w=44,d='birkaç puan',t='Gallienus')),
  T('Diocletianus 301’de her malın **en yüksek fiyatını** taşa yazdırdı; aşana ölüm. Bir çağdaşı, malların tezgâhtan çekildiğini yazar. Yasa tutmadı.',yeni=1,**SOK,t=kt(130,110,'EN YÜKSEK FİYAT\nbuğday · et · ücret',220,100,'#d8d2c4',z1=16),b=kisi(300,238,c='#e6dcc8',yuz='uzgun',t='satıcı'),d=kt(405,205,'boş tezgâh',120,50,'#c9a878',z1=15))),
 A('Ne zaman bitti?',
  G('Yüzyıllarca yeni sura gerek duymayan Roma’yı 270’lerde **Aurelianus Surları** çevirdi. Başkent kendine duvar örüyorsa, sınırdaki orduya artık güvenmiyordur.','rom-sur'),
  T('**476**’da batıdaki son imparator, çocuk yaştaki Romulus’u komutan **Odoacer** tahttan indirdi. Sokaktakiler için o gün büyük ihtimalle sıradan bir gündü.',**ICE,a=kisi(150,238,c='#7a3a8a',t='Romulus'),b=kisi(330,238,c='#6a5a3a',sakal=1,t='Odoacer'),o=ok(190,56,290,56,'taç',c=OR)),
  G('Doğu ise yaşadı. Bu, senin geldiğin **Efes**; Celsus Kütüphanesi. Doğudaki devletin insanları kendilerine 1453’e kadar **Romalı** dedi. O son günler İstanbul 1453 kursunda.','rom-efes')),
 A('Bize ne kaldı?',
  T('Roma’nın mirası daha çok **düzenle** ilgilidir: yılın ayları, mahkemenin kuralları, sayfası çevrilen kitap. Bunları alıp bütün Avrupa’ya yaydılar.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='takvim, hukuk',c='#d9f0dd',z1=20),k2=ob('kutu',355,120,w=205,h=88,t='yol, kitap',c='#f2d9a8',z1=20)),
  T('Her eski şey Roma’dan değildir. Hesabı kolaylaştıran **rakamlar** Hindistan’dan yola çıktı, binicinin ayağını bastığı demir ise Asya bozkırından. Roma düşerken onlar daha yeni geliyordu.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='Hindistan: rakamlar',c='#f2d9a8',z1=18),k2=ob('kutu',355,120,w=205,h=88,t='Asya: üzengi',c='#f2d9a8',z1=18))),
 dict(t='fmsort',q='Roma’dan mı kaldı?',b='Bugün kullandığın bu şey bize Roma’dan mı geliyor?',bins=[dict(k='e',n='Roma’dan'),dict(k='h',n='Değil')],items=[
  dict(i='📅',t='Temmuz ve ağustosun İngilizce adları: July, August.',a='e',ex='Julius Caesar ve Augustus. İki ay da yöneticinin adını taşıyor.',no='July’ı yüksek sesle söyle.'),
  dict(i='0️⃣',t='Sıfır rakamı.',a='h',ex='**Hindistan’dan**, İslam dünyası üzerinden geldi. Roma rakamlarında sıfır yoktur.',no='Romalılar sıfırı nasıl yazardı?'),
  dict(i='⚖️',t='“İddia eden ispatlamak zorundadır.”',a='e',ex='Roma hukukunun kuralı. Bugünkü medeni hukukun birçok kavramı da oradan.',no='Hukuk terimlerinin çoğu hangi dilden?'),
  dict(i='📖',t='Rulo yerine sayfa çevrilen kitap.',a='e',ex='**Codex**: sayfalı kitap Roma döneminde yayıldı.',no='Ruloda aradığın sayfayı nasıl bulursun?'),
  dict(i='🐴',t='At üstünde ayağını bastığın üzengi.',a='h',ex='Asya’dan geldi; Romalı süvari **üzengisiz** binerdi.',no='Roma’nın atlı heykellerinde ayaklar nereye basıyor?')]),
 S('Batı Roma’nın çöküşünü en dürüst anlatan cümle hangisi?',['Para, sınır ve taht krizleri birbirini besledi','Romalılar tembelleşti, savaşmayı ve çalışmayı unuttu','Tek bir barbar saldırısı bütün imparatorluğu bir günde yıktı'],'Savaş para istedi, para bozuldu, bozuk para askeri kızdırdı, asker imparatoru devirdi, sınır boş kaldı. Bu **döngüyü** az önce kendin yaşadın.'),tag='Yap')

yaz(ID,[('Bölüm 1: Şehir','Ev, su, ekmek parası.',[ev,su,para]),('Bölüm 2: İnsanlar','Köle, asker, seyirci.',[kole,lejyon,oyun]),('Bölüm 3: İmparatorluk','Tahtta sekiz yıl ve geriye kalan.',[imp])],
 sub='Yıl 120. Efes’ten geldin, altı katlı bir evde oda tutacaksın. Suyu şehre indir, köle Hermes’in on yılını yaşa, sınırda nöbet tut, sonra tahta çık ve sekiz yıl kalmayı dene.',
 review=[dict(k='İnsula',v='Çok katlı kira evi. En üst kat en ucuzu.'),dict(k='Su yolu suyu nasıl iter?',v='İtmez; kilometrede 20–30 santimlik eğimle akar.'),dict(k='Hypocaustum',v='Döşemenin altından geçen sıcak havayla ısıtma.'),dict(k='1 denarius',v='4 sesters, 16 as. İyi bir gündelik.'),dict(k='Peculium',v='Kölenin biriktirebildiği para. Özgürlüğünü satın alabilirdi.'),dict(k='Yardımcı birlikte 25 yılın ödülü',v='Roma yurttaşlığı.'),dict(k='Vomitorium',v='Tribünden sokağa çıkış geçidi.'),dict(k='Gümüşü azaltmanın bedeli',v='Bir sonraki yıl gelir: fiyatlar yükselir.'),dict(k='476',v='Batıdaki son imparator indirildi. Doğu 1453’e kadar sürdü.')])
