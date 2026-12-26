from kur import *
ID='yunan-oku'
TR='#b85a00';YS='#2f7d43';GR='#6b645c'
def Y(x,y,t,z=19,c=TR,**k): return yazi(x,y,t,z,c,**k)
def TB(x,y,t,stil='mavi',**k): return ob('tabela',x,y,t=t,stil=stil,**k)
def H(x,y,t,a=None,b=None,**k):
  r=ob('harf',x,y,t=t,**k)
  if a:r['a']=a
  if b:r['b']=b
  return r
def harfler(L,y=130,**k):
  n=len(L);return {f'h{i}':H(240+(i-(n-1)/2)*(400/n if n>1 else 0),y,q[0],q[1],q[2] if len(q)>2 else None,z1=min(74,330/n),z2=min(26,120/n+4),**k) for i,q in enumerate(L)}
def W(w,y,x,m,ex='',stil='mavi',**k): return dict(w=w,y=y,x=x,m=m,ex=ex,stil=stil,**k)
def oku_(h,b,*t,**k): return dict(t='yuoku',h=h,b=b,tur=list(t),**k)
def yer(h,b,a,*l,**k): return dict(t='yusec',h=h,b=b,a=a,lev=[dict(w=w,stil=s,m=m) for w,s,m in l],**k)
def kel(w,m,q,ex='',**k): return dict(t='cyr',sc='gr',w=w,m=m,q=q,ex=ex,**k)

hava=D('tanidik','Havaalanı',7,
 A('Yarısını zaten okuyorsun',
  T('Çeşme’den Sakız’a feribot yarım saat kadar sürer. İniyorsun, bütün tabelalar **başka bir alfabeyle**. Telefon çeker, çeviri var ama duraktaki otobüs **seni beklemez**.',k=TB(240,130,'ΣΤΑΣΗ','mavi',z1=54)),
  T('İyi haber: Yunan harflerinin **dokuzu** bizimkiyle aynı görünür ve aynı okunur: Α, Ε, Ζ, Ι, Κ, Μ, Ν, Ο, Τ.',yeni=1,k=Y(240,150,'Α Ε Ζ Ι Κ Μ Ν Ο Τ',44,'#1c4f9c'))),
 A('Öküzün başı',
  T('Üç bin yıl önce Lübnan kıyısında **Fenikeli** tüccarlar “öküz” yazmak için bir öküz başı çizerdi. Öküzün adı **alef**ti; işaret de “a” sesini aldı.',k=ob('okuz',240,130,u=0,t='alef: öküz')),
  T('Yunanlar harfi aldı, zamanla **ters çevirdi**, adına **alfa** dedi. İkinci harf **beta** idi, “ev” demekti. Alfa, beta: **alfabe**.',k=dict(u=1,t='alfa',ty=98)),
  T('Oradan Etrüskler, Romalılar ve sonunda **biz**. Klavyendeki A, baş aşağı duran o öküz. Harfler tanıdık, çünkü **akraba**.',y=Y(240,30,'aynı ailenin uzak kuzenleri',18))),
 oku_('İlk tabelalar','Hepsi tanıdık harflerden. Anlamı bilmene gerek yok, **sesini** bul; söyleyince çoğunu tanıyacaksın.',
  W('ΑΤΟΜΟ','atomo',['otomo','atono','atoma'],'atom; kişi','“Bölünemez” demek: a-tomo. Bir insan da bir **atomo**dur.','beyaz'),
  W('ΚΙΝΟ','kino',['hino','kano','kimo'],'bir şans oyunu','','kirmizi'),
  W('ΚΟΜΜΑ','koma',['kom','romma','kommea'],'virgül; siyasi parti','Çift harf **tek** okunur.','beyaz')),tag='Yap')

metro=D('sahte','Metro: sahte dostlar',9,
 A('Göründüğü gibi değil',
  T('Beş harf seni kandıracak. Biçimleri tanıdık, sesleri **başka**. Bunları bilmeyen, “ΝΕΡΟ” yazan şişeye “nepo” der. Oysa su istemişti: **nero**.',k=TB(240,120,'ΝΕΡΟ','mavi',z1=60)),
  T('**Ρ** p değil, **r**. **Η** h değil, **i**.',yeni=1,**harfler([('Ρ','r','p değil'),('Η','i','h değil')])),
  T('**Β** b değil, **v**. **Χ** x değil, **h**. **Υ** y değil, **i**.',yeni=1,**harfler([('Β','v','b değil'),('Χ','h','x değil'),('Υ','i','y değil')])),
  T('Β eskiden gerçekten **b** idi. Yüzyıllar içinde yumuşadı, v oldu. Bu yüzden Yunanlar bugün Bizans’a **Vizantio** der; alfabeye de “alfavito”.',yeni=1,k=TB(240,120,'ΒΥΖΑΝΤΙΟ','mermer',z1=40))),
 kel('ΜΕΤΡΟ','metro','Yer altı','Ρ = r. Bu kelimeyi Fransızca “métro” da Yunanca “meter” (ana) kökünden almış.'),
 oku_('Metro haritası','İstasyonlar geçiyor. Gözün **Latince** okumak isteyecek; bırakma.',
  W('ΤΑΒΕΡΝΑ','taverna',['tabepna','tavepna','taberna'],'meyhane','Β = v, Ρ = r.','kahve'),
  W('ΚΡΗΤΗ','kriti',['kpnth','krhth','kirit'],'Girit','İki Η, iki **i**.'),
  W('ΧΑΝΙΑ','hania',['ksania','çania','xaniya'],'Hanya','Türküdeki **Hanya** ile Konya’nın Hanya’sı.'),
  W('ΝΗΜΑ','nima',['nhma','nema','numa'],'iplik','','beyaz'),
  W('ΧΑΡΤΗΣ','hartis',['xaptns','çapti','harths'],'harita','Türkçe “**harita**” da bu kelimeden geliyor.','beyaz')),
 dict(t='cyr',sc='gr',mode='drill',L='ΗΡΧΥΒΑΕΟΚΤΝ',n=14,need=0.8,q='Reflekse çevir',b='On dört harf. Karar verme, **tepki ver**.',ex='Bu beşi oturunca tabelaların yarısı çözülür.'),tag='Yap')

atina=D('yeni','Atina: yeni harfler',10,
 A('Matematikten tanıdıkların',
  T('Bu harfler Latin’de yok ama okulda gördün. **Π** pi: p. **Σ** toplam işareti: s. **Δ** fark: d. **Λ** l. **Φ** f.',**harfler([('Π','p'),('Σ','s'),('Δ','d'),('Λ','l'),('Φ','f')])),
  T('**Ω** ohm: o. **Θ** th. **Ξ** ks. **Ψ** ps. Son ikisi tek harfte **iki ses** taşır.',yeni=1,**harfler([('Ω','o'),('Θ','th'),('Ξ','ks'),('Ψ','ps')])),
  T('Yunancada iki **o** var. Adları bunu söyler: **o-mikron** küçük o, **o-mega** büyük o. Bugün ikisi de aynı okunur.',yeni=1,**harfler([('Ο','o','mikron: küçük'),('Ω','o','mega: büyük')]))),
 A('Türkçen işe yarıyor',
  T('**Γ** için yabancılar çok uğraşır. Sen uğraşma: o, bizim **yumuşak ğ**’nin boğazdan geleni. ΓΑΛΑ, “ğala”: süt. İnce ünlüden önce ise düpedüz **y**.',**harfler([('Γ','ğ','kalın ünlüden önce'),('Γ','y','ince ünlüden önce')])),
  T('**Θ**: dilini dişlerinin arasına al, s de. **Δ** aynı yerde ama **sesli**: d ile z arası. “d” dersen de anlarlar.',yeni=1,**harfler([('Θ','th','peltek s'),('Δ','d','peltek z')]))),
 oku_('Şehirde','Tanıdık yerler çıkacak. Önce **sesi** bul, anlam arkasından gelir.',
  W('ΤΑΞΙ','taksi',['tasi','tazi','taei'],'taksi','Ξ üç çizgi, iki ses.','otobus'),
  W('ΑΘΗΝΑ','athina',['aohna','athna','adina'],'Atina','Şehrin tanrıçası **Athena**.'),
  W('ΡΟΔΟΣ','rodos',['poaoe','podos','rolos'],'Rodos'),
  W('ΓΑΛΑ','ğala',['tala','gala','rala'],'süt','Süt yolu: **galaksi** bu kelimeden.','beyaz'),
  W('ΛΙΜΑΝΙ','limani',['aimani','dimani','limaui'],'liman','Liman bize **buradan** geldi.'),
  W('ΠΑΡΑΛΙΑ','paralia',['napaala','paralla','taralia'],'plaj'),
  W('ΨΑΡΙ','psari',['yari','fari','psapi'],'balık','','kahve')),
 dict(t='cyr',sc='gr',mode='drill',L='ΓΔΘΛΞΠΣΦΨΩΗΡΧΥΒ',n=16,need=0.8,q='Bütün tuzaklar',b='Yeniler ve sahte dostlar **karışık**.'),
 yer('Hangi kapı?','Yangın alarmı çaldı. Dışarı çıkman gerek.',0,('ΕΞΟΔΟΣ','yesil','çıkış'),('ΕΙΣΟΔΟΣ','yesil','giriş'),('ΤΑΜΕΙΟ','mavi','kasa, gişe'),ex='Yol **odos**, dışarı **eks**: eksodos. Araba yolunu ölçen “odometre” de aynı yoldan.'),tag='Yap')

ikili=D('ikili','İki harf, tek ses',9,
 A('Neden beş tane i var?',
  T('Eski Yunancada η, ι, υ, ει, οι **ayrı ayrı** seslerdi. İki bin yılda hepsi aynı yere kaydı: bugün **beşi de “i”**. Yazı ise eski hâlinde kaldı.',**harfler([('Η','i'),('Ι','i'),('Υ','i'),('ΕΙ','i'),('ΟΙ','i')])),
  T('Türkçedeki “ğ” gibi: sesi eridi, harfi duruyor. Okurken sorun yok, **yazarken** Yunan çocuklar da zorlanır.'),
  T('İki tane daha: **ΟΥ** u, **ΑΙ** e.',yeni=1,**harfler([('ΟΥ','u'),('ΑΙ','e')]))),
 A('Kaybolan b ve d',
  T('Β “v” olunca, Δ peltekleşince dilde **b ve d harfi kalmadı**. Yabancı kelimeler gelince ne yaptılar? İki harfi **çarpıştırdılar**.',**harfler([('Β','v','artık b değil'),('Δ','peltek','artık d değil')])),
  T('**ΜΠ** b, **ΝΤ** d, **ΓΚ** g. “mp, mp, mp” diye hızla söyle; dudakların kendiliğinden **b**’ye varır.',yeni=1,**harfler([('ΜΠ','b'),('ΝΤ','d'),('ΓΚ','g')])),
  T('Üç çift daha: **ΤΣ** ts, **ΤΖ** dz, **ΓΓ** ng. Menüde çay “tsai”, cacık “dzadziki” diye okunur; Angela’nın ortasında ΓΓ vardır.',yeni=1,**harfler([('ΤΣ','ts'),('ΤΖ','dz'),('ΓΓ','ng')])),
  T('Son çift **oyuncudur**: **ΑΥ** ve **ΕΥ**’nin ikinci harfi v ya da f olur. ΕΥΡΩ: **evro**. ΑΥΤΟ: **afto**.',yeni=1,a=TB(130,120,'ΕΥΡΩ','mavi',okn='evro'),b=TB(350,120,'ΑΥΤΟ','mavi',okn='afto'))),
 oku_('Çifti sen yakala','Harfler ayrı ayrı duruyor. **Hangileri birlikte** okunuyor, sen bul.',
  W('ΣΟΥΒΛΑΚΙ','suvlaki',['soiblaki','soyvlaki','souvlaki'],'şiş','ΟΥ = u.','kahve'),
  W('ΜΠΥΡΑ','bira',['mpira','mpyra','birpa'],'bira','ΜΠ = b, Υ = i.','kahve'),
  W('ΝΤΟΜΑΤΑ','domata',['ntomata','tomata','dimata'],'domates','','beyaz'),
  W('ΦΑΡΜΑΚΕΙΟ','farmakio',['farmakeio','oapmakeio','farmakeo'],'eczane','ΕΙ = i. Yeşil haçın altında hep bu yazar.','yesil'),
  W('ΓΚΑΡΑΖ','garaz',['gkaraz','ğkaraz','tkapaz'],'garaj','Yunancada **j** yok, en yakını z.'),
  W('ΜΠΑΚΛΑΒΑΣ','baklavas',['mpaklabas','baklabas','mbaklavas'],'baklava','Sonundaki **s** Yunancanın erkek eki.','kahve'),
  W('ΑΥΤΟΚΙΝΗΤΟ','aftokinito',['autokinhto','avtokinito','aytokinito'],'otomobil','Kendi kendine **hareket eden**: aynı kök “sinema”da da var, hareketli resim.')),
 yer('Başın çatlıyor','Bir ağrı kesici alacaksın.',1,('ΤΑΒΕΡΝΑ','kahve','meyhane'),('ΦΑΡΜΑΚΕΙΟ','yesil','eczane'),('ΤΑΧΥΔΡΟΜΕΙΟ','mavi','postane'),('ΜΟΥΣΕΙΟ','mermer','müze'),ex='**Muse**io: ilham perileri Musaların evi.'),tag='Yap')

kucuk=D('kucuk','Küçük harfler',10,
 A('İkinci tuzak takımı',
  T('Tabelalar büyük harfledir. Menü, bilet ve ilaç kutusu **küçük**. Çoğu büyüğün kısılmışı; sorun olan **dört** tanesi.',a=TB(130,120,'ΚΑΦΕΣ','kahve'),b=TB(350,120,'καφές','beyaz')),
  T('**ν** v değil, **n**. **ρ** p değil, **r**. **η** n değil, **i**. **υ** u değil, **i**.',yeni=1,**harfler([('ν','n','v değil'),('ρ','r','p değil'),('η','i','n değil'),('υ','i','u değil')])),
  T('s’nin iki küçüğü var: kelime **içinde** σ, kelime **sonunda** ς. Kuyruklu olanı görünce kelime bitti demektir.',yeni=1,k=TB(240,120,'σεισμός','beyaz',okn='sizmos: deprem',z1=44))),
 dict(t='match',q='Büyüğü küçüğüyle eşle.',pairs=[['Ν','ν'],['Ρ','ρ'],['Η','η'],['Γ','γ'],['Λ','λ'],['Ω','ω']],ex='γ’nin kuyruğu, λ’nın sırtı, ω’nın iki kamburu: bunları **şeklinden** tanı.'),
 A('Küçük çizgi, büyük fark',
  T('Küçük harfli her kelimede bir **vurgu çizgisi** var. O heceye **bas**. Yunanca bu konuda yabancıya acır; vurguyu hep yazar.',k=TB(240,120,'καφές','beyaz',okn='kaFES',z1=54)),
  T('Atlarsan anlam değişir. **πότε**: ne zaman? **ποτέ**: asla. “Ne zaman buluşuruz?” diye sorup “asla” demiş olursun.',yeni=1,a=TB(130,120,'πότε','beyaz',okn='POte: ne zaman?'),b=TB(350,120,'ποτέ','beyaz',okn='poTE: asla'))),
 oku_('Menünün küçük yazıları','Garson bekliyor. Satır satır oku.',
  W('νερό','nero',['vepo','vero','nepo'],'su','Baştaki ν seni yine denedi.','beyaz'),
  W('ψωμί','psomi',['ywmi','fomi','psoni'],'ekmek','','beyaz'),
  W('τυρί','tiri',['tupi','turi','tipi'],'peynir','υ = i, ρ = r.','beyaz'),
  W('χυμός','himos',['xumos','çumos','hımoz'],'meyve suyu','','beyaz'),
  W('τσάι','tsai',['toai','çari','tsan'],'çay','Çin’den karadan yürüyen kelime çay, **tsai**, chai oldu; gemiyle giden ise tea, tee.','beyaz'),
  W('παγωτό','pağoto',['naywto','payoto','pagouto'],'dondurma','γ burada kalın: **ğ**.','beyaz'),
  W('γιαούρτι','yaurti',['giaourti','ğiaurti','yiaoupti'],'yoğurt','Kelime Türkçe. γι, ünlüden önce tek başına **y**.','beyaz'),
  W('πορτοκάλι','portokali',['noptokani','portokadi','porkotali'],'portakal','İki dil de meyveyi onu getiren **Portekizlilerin** adıyla anıyor.','beyaz')),tag='Yap')

taverna=D('sokak','Taverna ve iskele',10,
 dict(t='cyr',sc='gr',mode='menu',q='Sıcak bir şey',b='Hava serin. Süt sevmiyorsun, alkol almıyorsun.',items=[['ΓΑΛΑ','süt','2 €'],['ΝΕΡΟ','su','1 €'],['ΚΑΦΕΣ','kahve','3 €'],['ΜΠΥΡΑ','bira','5 €']],a=2,ex='**Kafes**: kahve. Tanıdık bir şey istersen “eliniko” de: cezvede, köpüklü, telveli.'),
 karar('Hesap 20 avro',
  dict(z='Taverna',b='Cebinde **20 €** var, iki kişisiniz, **et yemiyorsunuz**. Garson elinde kalemle bekliyor.',a=dict(m=TB(240,140,'ψάρι   14 €\nκρέας   12 €\nσαλάτα   6 €\nτυρί   5 €','beyaz',z1=26,w=300)),o=[
   ['psari ve salata','Balık ve salata: tam **20 €**. Ekmek ve su çoğu yerde masaya ayrıca yazılır; sormak ayıp değil.'],
   ['kreas ve salata','Garson **et** getirdi. κρέας et demek; pankreastaki “kreas” ile aynı kelime.'],
   ['psari ve kreas','26 € tuttu, üstelik biri **et**. Hesabı ödeyemediniz.']]),
  dict(z='Hesap',b='Masaya bir kâğıt geldi. Üstünde kocaman bir kelime. Ne yazıyor?',a=dict(m=TB(240,130,'ΣΥΝΟΛΟ   20 €','beyaz',z1=34)),o=[
   ['Sinolo: toplam','Evet. “sin” **birlikte** demek; senkron, sentez, sempati hep aynı ekle başlar.'],
   ['Sunolo: servis ücreti','Υ bu dilde hiç “u” olmaz. **Sinolo**, yani **toplam**.']]),ex='Menü okumak kelime bilmek değil, **sesi çıkarabilmektir**: çıkan sesin yarısını zaten tanıyorsun.'),
 yer('Sakız feribotu','Saat 10:15’te kalkıyor. Hangi peron?',2,('ΣΑΜΟΣ','otobus','Sisam'),('ΠΕΙΡΑΙΑΣ','otobus','Pire'),('ΧΙΟΣ','otobus','Sakız'),('ΡΟΔΟΣ','otobus','Rodos'),ex='**Hios**. Bizim “Sakız” adası; Yunanca adı başka, sakız ağacı aynı.'),
 oku_('Kaçan otobüs','Otobüs durakta **birkaç saniye** duruyor. Oku, sonra gidecek.',
  W('ΛΙΜΑΝΙ','limani',['limari','dimani','limati'],'liman','','otobus',sn=5),
  W('ΚΕΝΤΡΟ','kedro',['kentpo','kedra','kentio'],'merkez','ΝΤ = d. “Merkez” diye bindiğin yer.','otobus',sn=4),
  W('ΠΑΡΑΛΙΑ','paralia',['parania','taralia','paradia'],'plaj','','otobus',sn=3.5),
  W('ΝΟΣΟΚΟΜΕΙΟ','nosokomio',['nosokomeno','nozokimio','nosokomia'],'hastane','','otobus',sn=3.5),
  W('ΘΕΣΣΑΛΟΝΙΚΗ','thesaloniki',['thesalonika','desaloniki','ohesalonikh'],'Selanik','Uzundu ama başını yakalayınca gerisi **kendiliğinden** geldi. Usta okuyucular da harf harf değil, böyle okur.','otobus',sn=3.5)),
 yer('Gece, küçük bir ada','Yatacak yer arıyorsun.',3,('ΑΡΤΟΠΟΙΕΙΟ','kahve','fırın'),('ΤΡΑΠΕΖΑ','mavi','banka'),('ΕΚΚΛΗΣΙΑ','mermer','kilise'),('ΞΕΝΟΔΟΧΕΙΟ','mavi','otel'),ex='**Ksenos** yabancı, **dohio** kap: “yabancıları alan yer”. Yunancada yabancı ile misafir aynı kelimedir. ΤΡΑΠΕΖΑ ise hem masa hem banka; ilk bankacılar bir **masa** kurardı.'),tag='Yap')

kopru=D('sinav','Komşudan ödünç',8,
 A('Kim kimden aldı?',
  T('Dört yüz yıl aynı sokakta yaşayan iki dil birbirinin mutfağına, limanına, evine girdi. Bazı kelimeler **gitti**, bazıları **geldi**, bazıları gidip **geri döndü**.',a=TB(110,125,'τζατζίκι','beyaz',z1=24),o=ob('ok',200,125,x2=280,y2=125,iki=1),b=TB(370,125,'cacık','kirmizi',z1=28)),
  T('Bizden onlara: **κεφτές** köfte, **ντουλάπι** dolap, **τζάκι** ocak. Yemek, eşya, ev.',yeni=1,a=TB(130,90,'κεφτές','beyaz',okn='keftes',z1=28),b=TB(350,90,'ντουλάπι','beyaz',okn='dulapi',z1=28),c=TB(240,205,'τζάκι','beyaz',okn='dzaki',z1=28)),
  T('Onlardan bize: **liman**, **fener**, **kiraz**, **anahtar**, **efendi**. Deniz, bahçe, ev.',yeni=1,a=TB(130,90,'φανάρι','beyaz',okn='fanari',z1=28),b=TB(350,90,'κεράσι','beyaz',okn='kerasi',z1=28),c=TB(240,205,'αφέντης','beyaz',okn='afendis',z1=28))),
 oku_('Tanıyacak mısın?','Bu kelimeleri **biliyorsun**, yalnız kılık değiştirmişler. Oku ve duy.',
  W('φασόλια','fasolia',['pasolia','fasodia','qasolia'],'fasulye','Yunancadan bize.','beyaz'),
  W('τζατζίκι','dzadziki',['tzatziki','tsatsiki','dzadzini'],'cacık','Türkçeden onlara.','beyaz'),
  W('καρπούζι','karpuzi',['kaprousi','karpouzi','kapnuzi'],'karpuz','Farsçadan bize, bizden onlara.','beyaz'),
  W('μουσακάς','musakas',['mousakas','mouoakas','nusakas'],'musakka','Arapçadan bize, bizden onlara.','beyaz'),
  W('κάστανο','kastano',['kaotavo','kastavo','kaslano'],'kestane','Yunancadan bize.','beyaz')),
 A('Cebindeki Yunanca',
  T('Bu harfleri zaten her gün kullanıyorsun. Vitamin kutusundaki **μ**: “mikro”, milyonda bir. 1 mg, 1.000 μg eder; karıştırmak dozu **bin kat** değiştirir.',k=TB(240,125,'500 μg = 0,5 mg','ilac',z1=32)),
  T('Direncin birimi neden **Ω**? Birimin adı ohm, O ile başlıyor. Ama O, **sıfıra** benziyor: 100O kaç olurdu? Yunancanın öteki o’sunu seçtiler.',yeni=1,k=TB(240,125,'100 Ω','ilac',z1=54)),
  T('Fırtınalara, virüs türlerine sıra vermek için de Yunan harfleri kullanıldı: alfa, beta, delta, **omikron**. Artık listenin hepsini okuyabilirsin.',yeni=1,k=Y(240,150,'α β γ δ … ω',50,'#1c4f9c'))),
 oku_('Son durak','Büyük küçük, çiftli tekli, hepsi karışık.',
  W('Καλημέρα','kalimera',['kanhmepa','kalimepa','kalhmera'],'günaydın','**Kali** iyi, **mera** gün.','beyaz'),
  W('ΑΝΑΧΩΡΗΣΕΙΣ','anahorisis',['anaxophseis','anahorizis','anasorisis'],'kalkışlar','','otobus'),
  W('ευχαριστώ','efharisto',['euxapisto','evharisto','efharipso'],'teşekkür ederim','ευ, χ’den önce **ef**. İçinde “haris” var: lütuf, zarafet. “Karizma” da oradan.','beyaz'),
  W('ΦΙΛΟΣΟΦΙΑ','filosofia',['oilosofia','filozofia','philosopia'],'felsefe','**Filo** sevgi, **sofia** bilgelik.','mermer'),
  W('Κωνσταντινούπολη','konstadinupoli',['konstantinoupolh','konstadinopoli','kovotadinupoli'],'İstanbul','On altı harf, iki çift. Bunu okuduysan önüne ne gelirse okursun.','mermer')),tag='Yap')

yaz(ID,[('Varış','Tanıdık harfler ve sahte dostlar',[hava,metro]),('Şehir','Yeni harfler, iki harfli sesler',[atina,ikili]),('Masa','Küçük harf, vurgu, menü ve iskele',[kucuk,taverna]),('Köprü','Ortak kelimeler ve cebindeki Yunanca',[kopru])],
 sub='Bir ada gezisi: havaalanı, metro, taverna, iskele. Sahte dostlara kanmadan tabelaları, sonra küçük harfli menüyü oku; otobüs kalkmadan nereye gittiğini bil.',
 review=[dict(k='Sahte dostlar',v='Ρ = r, Η = i, Β = v, Χ = h, Υ = i.'),dict(k='Küçük harf tuzakları',v='ν = n, ρ = r, η = i, υ = i. Kelime sonundaki s: ς.'),dict(k='Çiftler',v='ΟΥ u, ΑΙ e, ΕΙ ve ΟΙ i, ΜΠ b, ΝΤ d, ΓΚ g, ΑΥ av/af, ΕΥ ev/ef.'),dict(k='Γ',v='Kalın ünlüden önce ğ, ince ünlüden önce y.'),dict(k='Vurgu',v='Küçük harfte çizgili hece vurgulanır: πότε ne zaman, ποτέ asla.'),dict(k='Tabelalar',v='ΕΞΟΔΟΣ çıkış, ΕΙΣΟΔΟΣ giriş, ΦΑΡΜΑΚΕΙΟ eczane, ΞΕΝΟΔΟΧΕΙΟ otel, ΣΤΑΣΗ durak.')])
