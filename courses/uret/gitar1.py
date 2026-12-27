"""Gitar, birinci yarı (gitar.py kullanır)."""
from ortak import *
F=FF('git-')
def gt(vur=None,tip='akustik',**k): return dict(g=ob('gtgitar',240,140,tip=tip,**(dict(vur=vur) if vur else {}),**k))
def sm(sekil,par='',x=240,y=140,**k): return ob('gtsema',x,y,sekil=sekil,**(dict(par=par) if par else {}),**k)
def sap(v,son=5,**k): return dict(s=ob('gtsap',240,140,v=v,son=son,**k))
def tb(v,**k): return ob('gttabc',240,130,v=v,**k)
AK=dict(Em=('022000','023000'),E=('022100','023100'),Am=('x02210','002310'),C=('x32010','032010'),G=('320003','210003'),D=('xx0232','000132'),Dm=('xx0231','000231'),A=('x02220','001230'),E7=('020100','020100'),A7=('x02020','002030'),B7=('x21202','021304'),F=('133211','134211'),Bm=('x24432','013421'),Fmaj7=('xx3210','003210'))
AD=dict(Em='Mi minör (Em)',E='Mi majör (E)',Am='La minör (Am)',C='Do majör (C)',G='Sol majör (G)',D='Re majör (D)',Dm='Re minör (Dm)',A='La majör (A)',E7='Mi yedili (E7)',A7='La yedili (A7)',B7='Si yedili (B7)',F='Fa majör (F)',Bm='Si minör (Bm)',Fmaj7='Kolay Fa (Fmaj7)')
def ak(k,b,ex): return dict(ad=AD[k],sekil=AK[k][0],par=AK[k][1],b=b,ex=ex)
def sar(h,b,bpm,*L,kal='D-DU-UDU',soz=''): return dict(t='gtsarki',h=h,b=b,bpm=bpm,kal=kal,soz=soz,akor=[[k,AK[k][0],n,AK[k][1]] for k,n in L])
def duy(h,*t): return dict(t='gtduy',h=h,tur=list(t))
def dy(b,cal,o,ex,no=('','','')): return dict(b=b,cal=cal if isinstance(cal,list) else [cal],o=o,ex=ex,no=list(no))

# ───────── 1
sec=D('sec','Hangi gitar?',9,
 B('kartlar','Üç aile',
  F('**Naylon tel**, geniş sap, yumuşak ses. Parmak acıtmaz; ilk hafta için en merhametlisi. Sapı geniş olduğu için küçük ellerde uzanmak zor gelebilir. Flamenko ve klasik müzik bunun evi.','klasik','Klasik','naylon tel'),
  F('**Çelik tel**, dar sap, gür ses. Kamp ateşi ve şarkı eşliği. İlk iki hafta parmak uçları sızlar, sonra nasırlaşır. Penayla çalmaya en uygunu.','akustik','Akustik','çelik tel'),
  F('Teli ince, sapı dar: basması **en kolay** olan. Kendi sesi fısıltı gibidir; asıl ses amfiden ya da kulaklıktan gelir. Gece çalabilirsin. Bedeli: bir de amfi ya da ses kartı gerekir.','elektro','Elektro','amfi ister'),
  ZZ('Ukulele değil mi?','Dört telli küçük kuzen. Kolaydır, neşelidir, ama akorları **farklıdır**: öğrendiğini gitara doğrudan taşıyamazsın. Gitar istiyorsan gitarla başla.',i='küçük kuzen',a=kt(125,130,'gitar\n6 tel',170,90,'#fff1cc',z1=26),b=kt(355,130,'ukulele\n4 tel',170,90,'#dfe6f2',z1=26))),
 A('Hangi müziği dinliyorsan',
  T('Kural basit: **çalmak istediğin** müziğin gitarını al. Metal seven birine klasik gitar almak, basketbol sevene tenis raketi almaktır. Sevmediğin sesi günde yarım saat çalamazsın.',a=yazi(240,130,'ne dinliyorsun?',34,OR)),
  T('**Boy** önemli: 4/4 yetişkin, 3/4 yaklaşık 9–12 yaş, 1/2 daha küçük. **Solaksan** önce normal gitarı dene: iki el de zor iş yapıyor. Rahat edemezsen solak gitar al; ters çevirip çalmak ayrı bir hayattır.',yeni=1,a=cb(120,170,'4/4','yetişkin'),b=cb(240,140,'3/4','9–12 yaş'),c=cb(360,112,'1/2','6–9 yaş'))),
 fms('İkinci el pazarında','İlandaki gitara bakıyorsun. Hangisi seni kaçırmalı?',[('k','Kaçır'),('p','Pazarlık sebebi')],
  ('🪵','Sapı yandan bakınca yay gibi, teller on ikinci perdede bir santim yukarıda','k','Basmak için **iki kat** güç ister. Çoğu acemi “yeteneğim yok” deyip bırakır; suç gitarın.','Tel perdeye ne kadar uzak?'),
  ('🧵','Teller kararmış, paslı','p','Yeni takım tel ucuzdur, on beş dakikalık iş. Kararan tel **ölü** duyulur.','Değiştirilebilir mi?'),
  ('🔩','Köprü gövdeden kalkmaya başlamış, altına kâğıt giriyor','k','Tellerin toplam çekişi **70 kilo**. Kalkan köprü bir gün fırlar.','Hangi parça yükü taşıyor?'),
  ('🩹','Gövdesinde çizikler, küçük vuruklar','p','Ses değişmez. Çizik, fiyatı düşüren **bedava** indirimdir.','Ses neyden gelir?')),
 tani('Dükkânda',
  q3('Satıcı: “Öğrenci gitarı bu, nasılsa bırakırsın, **en ucuzunu** al.” Teller yüksek, akort tutmuyor.',dict(**gt('esik')),['Kolay basılanı alırım','En ucuzunu alırım, nasılsa acemiyim','En pahalısını alırım, teşvik olur'],'Kötü gitarla başlamak **ağır çekimde** vazgeçmektir. Ortası yeter; ayarını (tel yüksekliği) ustaya yaptır.',['','Acemi, kötü gitarı ustadan daha zor çalar.','Pahalı gitar çalışmaz, sen çalışırsın.']),
  q3('Apartmanda oturuyorsun, akşam 11’den sonra vaktin oluyor. Rock seviyorsun.',dict(a=yazi(240,130,'23.00',44,G1)),['Elektro ve kulaklık','Akustik, yavaş çalarım','Bateri'],'Elektro gitarın kendi sesi bir **fısıltı**. Küçük kulaklık amfisi ya da telefon uygulaması gecelerini açar.',['','Akustik fısıldamaz; duvar komşun uyanır.','Komşunla tanışırsın.'])),tag='Öğren')

# ───────── 2
parca=D('parca','Kucağına al',9,
 B('adim','Gitarın haritası',
  dict(b='Parçaların adını bilmek, tarifleri okuyabilmektir. Hepsi **insan bedeninden**: kafa, boyun, gövde.',a=gt()),
  dict(t='Kafa ve burgular',b='Her telin bir burgusu var. Teli **gerersen** ses incelir (tizleşir), gevşetirsen kalınlaşır (pesleşir).',a=dict(g=dict(vur='burgu'))),
  dict(t='Üst eşik',b='Kafayla sapın arasındaki beyaz çubuk. Tel oradan başlar: **boş tel** dediğimiz, eşikten köprüye kadar serbest titreyen teldir.',a=dict(g=dict(vur='esik'))),
  dict(t='Perdeler',b='Sap boyunca metal çubuklar. İki çubuk arasındaki aralığın adı da **perde**: “ikinci perde”, eşikten sonraki ikinci aralıktır.',a=dict(g=dict(vur='perde'))),
  dict(t='Gövde ve delik',b='Telin sesi tek başına cılızdır. Kapak tahtası titrer, içerideki hava **pompalanır**, ses delikten çıkar.',a=dict(g=dict(vur='delik'))),
  dict(t='Köprü',b='Tellerin öbür ucu. Titreşimi kapağa buradan geçirir; bütün çekişi de o taşır.',a=dict(g=dict(vur='kopru'))),giris=1),
 A('Oturuş',
  T('Gövdenin beli **sağ bacağının** üstünde (sağ elini kullanıyorsan), sap hafif yukarı bakar. Sırtın dik, omuzların düşük. Gitarı **elinle değil kolunun ağırlığıyla** tutarsın: sol elin sapı taşımaz, serbesttir.',**gt(t='sap hafif yukarı')),
  T('Sol başparmak sapın **arkasında**, orta parmağının karşısında. Bilek dışarı kırılmaz. Ellerini sıkıyorsan üç dakikada yorulursun: gereken güç, bir **mandalı** açacak kadardır.',yeni=1,a=kt(125,130,'başparmak\narkada',180,90,'#dcefdf',z1=22),b=kt(355,130,'bilek kırık',180,90,'#f6d9cf',z1=22))),
 A('Pena mı, parmak mı?',
  F('**Pena** ucu parlak, gür ve nettir; şarkı eşliğinde kolaydır. Kalınlığı milimetreyle yazar: 0,60 esnek, yeni başlayana; 1,0 sert, solo için. Üç tane al: ikisi kaybolacak.','pena'),
  T('Penayı işaret parmağının **yan yüzü** ile başparmağın arasında tut; ucu yalnız **yarım santim** çıksın. Kuş tutar gibi: uçmasın ama ölmesin. Parmakla çalmaya on dördüncü derste geleceğiz.',yeni=1,a=yazi(240,130,'yarım santim',34,OR))),
 tani('Aynaya bak',
  q3('On dakika çaldın, sol **bileğin** ağrıyor. Parmak uçlarının sızlaması normal; bilek ağrısı?',dict(a=kt(125,130,'parmak ucu\nnormal',180,90,'#dcefdf',z1=22),b=kt(355,130,'bilek\ndeğil',180,90,'#f6d9cf',z1=22)),['Durup duruşu düzeltmelisin','Normal, bir haftada kendi geçer','Daha çok sıkmalıyım'],'Bilek ağrısı **duruş** hatasıdır: sap aşağıda ya da başparmak yanda. Ağrıyla çalmak tendonu iltihaplandırır, haftalar kaybettirir.',['','Geçmez, büyür.','Ağrıyı yapan zaten sıkmak.']),
  q3('Arkadaşın gitarı **düz yatırıp** perdeleri görerek çalıyor. Kısa vadede kolay. Uzun vadede?',dict(**gt()),['Bileği fazla bükülür','Parmaklarını görür, daha iyi çalar','Ses güzelleşir'],'Yan çizgideki noktalara bak: 3, 5, 7, 9, 12. Onlar **senin** için konmuştur.',['','Sahnedeki kimse sapına bakmaz.','Ses değişmez.'])),tag='Öğren')

# ───────── 3
akort=D('akort','Altı tel, tek kulak',12,
 A('Tellerin adı',
  T('En kalından en inceye: **Mi, La, Re, Sol, Si, Mi**. Kitaplarda harfle yazar: E A D G B E. Sayıyla söylerken **inceden** sayılır: birinci tel en ince, altıncı en kalın.',s=ob('gtsap',240,130,v='6,0,6|5,0,5|4,0,4|3,0,3|2,0,2|1,0,1')),
  T('Aklında tut: **Mi**nik **La**le **Re**nkli **Sol**ar, **Si**nirli **Mi**? Saçma olması iyi; saçma şey unutulmaz.',a=yazi(240,30,'Mi La Re Sol Si Mi',26,OR)),
  T('Her tel bir öncekinden **beş perde** tizdir. Yani kalın Mi’nin beşinci perdesi, boş La ile **aynı** ses. Yalnız Sol’den Si’ye **dört** perde. Akordu bu eşitliklerle kurarsın.',s=dict(v='6,5,La|5,0,La|5,5,Re|4,0,Re|4,5,Sol|3,0,Sol|3,4,Si|2,0,Si|2,5,Mi|1,0,Mi'))),
 A('Dalga: iki sesin kavgası',
  T('Neredeyse aynı iki sesi birlikte çalarsan ses **vuu-vuu** diye dalgalanır. Saniyede üç dalga, üç hertz fark demektir. Yaklaştıkça dalga yavaşlar; tam oturunca **durur**. Kulağının kesin bir aleti var.',a=yazi(240,130,'vuu… vuu… vuu',38,OR))),
 dict(t='gtayar',h='Dalgayı durdur',tur=[
  dict(b='La teli **gevşemiş**. İkisini birlikte çal, dalgayı dinle, burguyu çevir, yeniden çal. Dalga durana kadar.',tel=5,sap=-38,ex='Teli hep **aşağıdan yukarı** gererek bitir: fazla gerdiysen biraz gevşet, yeniden çık. Yoksa burgudaki boşluk telin akordunu bozar.'),
  dict(b='Sol teli. Bu kez **fazla gergin** ve çok yakın: yavaş bir dalga.',tel=3,sap=17,ex='Sol, akordu en çabuk bozulan teldir. Çalmaya başlamadan her gün **bir dakika** akort: bozuk gitarla çalışmak kulağını yanlış eğitir.')]),
 A('Alet de var',
  F('Akort aleti ya da telefon uygulaması: teli çalarsın, iğne **ortaya** gelene kadar çevirirsin. Sahnede kafaya takılan mandal tipi, gürültüde bile titreşimi okur. Şimdi bu telefonu öyle kullanalım.','tuner')),
 dict(t='gttuner',h='Kendi gitarını akort et',b='Gitarın yanındaysa mikrofonu aç, telleri **kalından inceye** tek tek çal. Yanında değilse geçebilirsin; istediğin zaman dönersin.'),
 tani('Bir şey yanlış',
  q3('Akort ettin, çaldın, **iki dakikada** bozuldu. Tellerin **dün** takıldı.',dict(**gt('tel')),['Yeni tel esner, normal','Gitar bozuk','Burgular yanlış yöne sarılmış'],'Yeni teli takınca parmağınla hafifçe **çekiştir**, akort et, yine çekiştir. Üç turda oturur.',['','Her yeni telde olur.','O zaman hiç akort olmazdı.']),
  q3('Uygulama ince Mi teline “Mi” diyor ama tel **çok gergin**, kopacak gibi. Ne olmuş olabilir?',dict(a=yazi(240,130,'Mi, ama hangi Mi?',30,K)),['Bir oktav yukarıdasın','Uygulama bozuk, silip yenisini kurarım','Tel ters takılı'],'Nota adları on iki basamakta bir **tekrar eder**. Doğru ince Mi: 330 hertz. Emin değilsen beşinci perdedeki Si ile karşılaştır.',['','Adı doğru, yeri yanlış.','Ters takılsa da ses verir.'])),tag='Yap')

# ───────── 4
ilkses=D('ilkses','İlk temiz ses',9,
 A('Nereye basmalı?',
  F('Parmak ucunla, **dik** bas; tırnağın kısa olsun. Yer: perde aralığının ortası değil, metal çubuğun **hemen arkası**. Üstüne değil, dibine.','perde'),
  T('Çubuğun dibinde **az güç** yeter, ses temizdir.',yeni=1,p=ob('gtparmak',240,130,yer=0.05,ses='♪',c='#2f7d43',t='çubuğun dibi: temiz')),
  T('Geride kaldıkça telin çubuğa değmesi için daha çok bastırman gerekir. Bastıramayınca tel çubuğun üstünde **cızırdar**.',p=dict(yer=0.9,ses='bzz',c='#c8372d',t='geride: cızırtı'))),
 duy('Neyi duydun?',
  dy('Bir akorun altı teli tek tek çalındı. Hepsi temiz mi?','h:022000',['Hepsi temiz','Biri boğuk','İkisi boğuk'],'Altı telin altısı da **çınladı**. Akor çalışırken her gün bir kez böyle tek tek dinle.',['','Kesik bir “tık” duydun mu? Duymadın.','']),
  dy('Aynı akor, bu kez bir parmak yanlış duruyor.','h:022z00',['Dördüncü çalınan boğuk','İlk çalınan boğuk','Hepsi temiz'],'Sol teli sustu: yandaki parmağın **karnı** ona değiyor. Parmağını dikleştir.',['','Kalın tel çınladı.','Bir yerde ses birden kesildi.'])),
 B('kartlar','Dört parmağın adı',
  ZZ('Sol el: sayı','İşaret **1**, orta **2**, yüzük **3**, serçe **4**. Akor resimlerindeki sayılar bunlar. Başparmak sayılmaz.',i='1 2 3 4',a=yazi(240,140,'1  2  3  4',54,OR)),
  ZZ('Sağ el: harf','Başparmak **p**, işaret **i**, orta **m**, yüzük **a**. İspanyolcadan: pulgar, índice, medio, anular.',i='p i m a',a=yazi(240,140,'p  i  m  a',54,MV)),
  ZZ('Örümcek','Günlük ısınma: 1., 2., 3., 4. perdeye sırayla 1-2-3-4 parmakla bas; altı telde gez. Yavaş, **sessiz** ve parmakları kaldırmadan. Üç dakika.',i='ısınma',s=ob('gtsap',240,140,v='6,1,1|6,2,2|6,3,3|6,4,4|5,1,1|5,2,2|5,3,3|5,4,4'))),
 dict(t='gttab',h='Örümcek',tur=[dict(b='Üstteki altı çizgi altı tel; **en üstteki** çizgi en ince tel. Sayı, perde. Sarı olana aşağıdaki sapta dokun.',tab='6,1 6,2 6,3 6,4 5,1 5,2 5,3 5,4',bpm=110,son=5,ex='Gerçek gitarda: her parmak kendi perdesinin **dibine**. Hız değil, eşit ses. Haftaya metronomla.')]),
 tani('Cızırtı dedektifi',
  q3('**Tek bir** perdede, hangi parmakla bassan cızırdıyor. Öteki perdeler temiz.',dict(p=ob('gtparmak',240,130,yer=0.05,ses='bzz',c='#c8372d')),['Orada bir çubuk yüksek','Parmağın zayıf, daha çok sıkmalısın','Tel ince'],'Perde tesviyesi: yarım saatlik, ucuz bir iş. Her yerde cızırdıyorsa **teller fazla alçak**; yalnız sende cızırdıyorsa teknik.',['','Öyle olsa her yerde olurdu.','Her telde olmazdı.']),
  q3('Parmak uçların yanıyor, ikinci hafta. Arkadaşın “kanayana kadar çal” diyor.',dict(a=cb(150,60,'günde 15 dk','7 gün',c='#5fb36a'),b=cb(330,60,'haftada 2 saat','1 gün',c='#c8553d')),['Az ama her gün çalarım','Hafta sonu iki saat çalarım','Nasır olana dek hiç çalmam'],'Nasır, **sık ve kısa** baskıyla oluşur; su toplarsa başa dönersin. On beş dakika, her gün. Üç dört haftada acı biter.',['','Biri deriyi soyar, sonra bir hafta çalamazsın.','Çalmadan nasır olmaz.'])),tag='Yap')

# ───────── 5
tab=D('tab','Nota bilmeden okumak',9,
 A('Tab: parmak haritası',
  T('Tab, “hangi nota?” demez; “**nereye** bas?” der. Altı çizgi altı tel. **En üstteki** çizgi en ince Mi: gitarı kucağına alıp aşağı baktığın gibi. Sayı perde, 0 boş tel.',t=tb('1,0 1,1 1,3 2,1 2,3',t='soldan sağa oku')),
  T('Alt alta sayılar **birlikte** çalınır: akor. Tabın zayıf yanı süreyi çoğu kez yazmaması: şarkıyı **bilmen** gerekir. İnternetteki tabların bir kısmı da yanlıştır; kulağın hakem.',t=dict(t='sağdaki sütun: aynı anda',dik='320003'))),
 A('Akor resmi',
  T('Akor resmi ise gitarı **karşına** koyar: dik çizgiler teller, solda en kalın Mi. Yatay çizgiler perdeler. Nokta parmağın yeri, içindeki sayı **hangi** parmak.',s=sm(*AK['C'],t='Do majör')),
  T('Üstteki **○** boş çal, **✕** çalma demek. Do majörde kalın Mi susar. Resmi okuyabiliyorsan dünyadaki bütün akorları basabilirsin; kaslar sonra gelir.',s=dict(yan=0))),
 dict(t='gttab',h='İlk ezgin',tur=[
  dict(b='**Neşeye Övgü**, Beethoven, 1824. İki tel, beş ses. Tabı izleyip saptan çal.',tab='1,0 1,0 1,1 1,3 1,3 1,1 1,0 2,3 2,1 2,1 2,3 1,0 1,0,1.5 2,3,0.5 2,3,2',bpm=120,son=5,ex='Avrupa’nın marşını çaldın. Beethoven bestelediğinde **sağırdı**; ilk seslendirilişte arkasını dönüp alkışı görmesi için onu çevirdiler.'),
  dict(b='Bunu adını söylemeden veriyorum. Çal, **tanı**.',tab='3,0,0.75 3,0,0.25 2,0 3,0 1,0 2,4,2 3,0,0.75 3,0,0.25 2,0 3,0 2,3 1,0,2',bpm=110,son=5,ex='Neredeyse “**İyi ki doğdun**”. Bir iki sesi bilerek değiştirdim: kulağın “yok, öyle değil” dediyse tab okumayı aştın. (Doğrusu 1,0 yerine 2,1 ve 2,0; 2,3 ve 2,1.)')]),
 tani('Hangi yazı?',
  q3('Tabda tek bir sütunda aşağıdan yukarı **3-2-0-0-0-3** yazıyor. Ne demek?',dict(s=sm(*AK['G'])),['Altı teli birlikte çal: Sol majör','Altı notayı yukarıdan aşağı sırayla çal','Üçüncü perdede altı kez çal'],'Akor resminin yan yatmışı. İki yazı aynı şeyi söyler; hangisi hoşuna giderse.',['','Sırayla olsa yan yana yazılırdı.','Her sayı ayrı telde.']),
  q3('İnternette buldun: tab doğru görünüyor, ama çalınca şarkı **başka tonda**, solistle uyuşmuyor.',dict(a=yazi(240,130,'kayıt ≠ tab ?',34,K)),['Kapo takılı olabilir','Gitarın o şarkıya uygun değil','Solist yanlış'],'Sayfanın başındaki notu oku: “**Capo 2**”, “half-step down”. Hendrix ve birçok rock grubu yarım ses aşağı akort eder.',['','Kendi içinde uyumluysa gitar tamam.','Olabilir ama önce kapoya bak.'])),tag='Yap')
tab['steps'][2]['tur'][1].update(b='Bunun adını söylemiyorum. Çal, **tanı**.',tab='3,0,0.75 3,0,0.25 3,2 3,0 2,1 2,0,2 3,0,0.75 3,0,0.25 3,2 3,0 2,3 2,1,2',ex='**İyi ki doğdun**. 1893’te iki kız kardeşin yazdığı bir “günaydın” şarkısı. Bir şirket yıllarca telif topladı; mahkeme 2015’te “hakkı yok” dedi. Artık herkesin.')

# ───────── 6
minor=D('minor','İki parmak, bir akor',10,
 A('Akor nedir?',
  T('Aynı anda çınlayan, birbirine **yakışan** en az üç nota. Şarkıların çoğu üç dört akordan ibaret. İlk akorun iki parmaklık: **Mi minör**.',s=sm(*AK['Em'],t='Em')),
  T('Tek parmak ekle, işaret parmağı Sol telinin birinci perdesine: **Mi majör**. Yalnız bir ses yarım basamak yükseldi, hava **aydınlandı**. Majörle minörün bütün farkı o tek ses.',s=dict(sekil=AK['E'][0],par=AK['E'][1],yan=3,t='E'))),
 duy('Aydınlık mı, gölgeli mi?',
  dy('Bir akor. Hangi hava?','a:022000',['Minör: gölgeli','Majör: aydınlık'],'**Mi minör**. “Hüzünlü” derler ama her minör şarkı ağlatmaz; çok oynak halay da minördür.'),
  dy('Şimdi bu.','a:022100',['Majör: aydınlık','Minör: gölgeli'],'**Mi majör**. Sol telindeki tek parmak bütün havayı değiştirdi.'),
  dy('Başka bir akor, başka bir yer.','a:x02210',['Minör: gölgeli','Majör: aydınlık'],'**La minör**. Köke değil, içindeki üçlüye kulak ver.'),
  dy('İki akor arka arkaya. Hangi **sırayla**?',['a:x32010','a:x02210'],['Önce majör, sonra minör','Önce minör, sonra majör','İkisi de majör'],'**Do majör**, ardından La minör. İkisi iki notayı paylaşır, o yüzden kardeş gibi duyulurlar.',['','Tersine.','İkincisi karardı.'])),
 dict(t='gtakort',h='Parmakları yerleştir',tur=[
  ak('Em','İki parmak yan yana, ikinci perde: La ve Re telleri. Ötekiler **boş**.','Altı telin altısı da çınlar: hangi teli çalsan doğru. O yüzden ilk akor bu.'),
  ak('E','Em’den bir parmak fazla. Sol teli, **birinci** perde.','Bu şekli unutma: ileride bütün sap boyunca **kaydıracağız**.'),
  ak('Am','Mi majörün aynı şekli, bütün parmaklar **bir tel aşağı** (ince tele doğru) kaymış. Kalın Mi susar.','E ile Am arasında elin **şekli değişmez**, yalnız yer değiştirir. İlk geçişin bu olacak.')]),
 tani('Bir tel sustu',
  q3('Am basıyorsun, **ince Mi** boğuk.',dict(s=sm(AK['Am'][0],AK['Am'][1],yan=5)),['Parmağının ucu ona değiyor','Tel kopmuş','Penayı yanlış açıyla tutuyorsun'],'Parmağı **dikleştir**, avucunu saptan biraz uzaklaştır. Susan tel çoğu kez basılan değil, **komşusudur**.',['','Boş çalınca çınlıyorsa sağlam.','Ötekiler çınladı.']),
  q3('Mi minör, Mi majör, La minör. Şu şarkıda üçü de var ama **sıkılıyorsun**: hep aynı üç akor.',dict(a=yazi(240,130,'Em  E  Am',40,OR)),['Doğal, ritim değişmeli','Daha çok akor ezberlemeliyim','Gitar bana göre değil'],'On akorla tek ritim çalan sıkıcıdır; iki akorla **on ritim** çalan grup kurar.',['','Gelecek, ama sorun akor sayısı değil.','Üçüncü haftadasın.'])),tag='Yap')

# ───────── 7
acik=D('acik','Beş altın akor',10,
 A('Kamp ateşinin beşlisi',
  T('**Do, La, Sol, Mi, Re**: C A G E D. Boş telleri çınlatan, sapın başındaki beş majör. İngilizcede bu harfler “caged”, yani kafes yazar. Binlerce şarkı bu kafesin içinde.',a=yazi(240,130,'C  A  G  E  D',50,OR)),
  T('Üçü kolay, ikisi inatçı: **Sol** elini açtırır, **Do** ise üç parmağı merdiven yapar. İlk hafta çirkin duyulmaları normaldir; tel tel çalıp dinle, bozuk olanı düzelt.',yeni=1,a=sm(*AK['G'],x=125,y=130,o=0.62,t='G'),b=sm(*AK['C'],x=355,y=130,o=0.62,t='C'))),
 dict(t='gtakort',h='Beşliyi kur',tur=[
  ak('G','Üç köşe: **kalın Mi 3**, La 2, ince Mi 3. Aradakiler boş.','Dolgun ve geniş: altı telin hepsi çalınır.'),
  ak('C','Merdiven: La 3, Re 2, Si 1. Sol ve ince Mi boş. Kalın Mi **susar**.','Yüzük parmağının ucu kalın Mi’ye hafifçe değsin: hem basar hem **susturur**.'),
  ak('D','Yalnız dört tel. Küçük bir **üçgen**: Sol 2, Si 3, ince Mi 2. Re boş; La ve kalın Mi susar.','En parlak akor. Kalın tele vurursan çamurlaşır; penayı Re’den başlat.'),
  ak('A','İkinci perdede üç parmak **yan yana**: Re, Sol, Si. Kalın Mi susar.','Sıkışıyorsa tek parmağı yatırıp üç teli birden basan da var; ince Mi susarsa dert etme.')]),
 B('kartlar','Akor değil, sayfa',
  ZZ('Yedili','A yerine **A7**, E yerine **E7**: bir parmak kaldır. Ses “sonra?” diye sorar, bir yere gitmek ister. Blues’un tuzu.',i='bir parmak eksik',a=sm(*AK['E7'],x=125,y=130,o=0.62,t='E7'),b=sm(*AK['A7'],x=355,y=130,o=0.62,t='A7')),
  ZZ('Harfler','C Do, D Re, E Mi, F Fa, G Sol, A La, B Si. Küçük **m** minör: Am, La minör. “Bm7” gördüğünde korkma; önce **Bm** çal, yedilisini sonra eklersin.',i='sözlük',a=kt(240,140,'C Do · D Re · E Mi\nF Fa · G Sol · A La · B Si',400,110,'#fffdf6',z1=22)),
  ZZ('Re minör','D’nin üçgeni, bir köşesi **bir perde** içeri. Halk türkülerinin ve filmlerin karanlık kapısı.',i='Dm',a=sm(*AK['D'],x=125,y=130,o=0.62,t='D'),b=sm(*AK['Dm'],x=355,y=130,o=0.62,t='Dm'))),
 tani('Kulak ve göz',
  q3('Do basıyorsun; altı teli de çaldın ve alttan **uğultulu**, çamurlu bir ses geldi.',dict(s=sm(AK['C'][0],AK['C'][1],yan=0)),['Kalın Mi’yi de çalmışım','Akoru yanlış biliyorum galiba','Gitar akortsuz'],'O tel akorda yok değil; ama en altta olunca Do’nun **zeminini** değiştirir. ✕ işareti boşuna konmaz.',['','Parmaklar doğru.','Öteki akorlar temizdi.']),
  q3('Şarkı sayfasında **Cadd9** yazıyor, bilmiyorsun. Grup iki dakika sonra çalacak.',dict(a=yazi(240,130,'Cadd9',52,K)),['Düz C çalarım','O bölümde susarım','Başka şarkı isterim'],'Akorun **soyadı** renktir, adı temel. C çalarsan şarkı yürür; kimse durmaz.',['','İki ölçülük delik herkesin duyduğu tek şey olur.','Bir harf yüzünden mi?'])),tag='Yap')

# ───────── 8
gecis=D('gecis','Akorlar arası yolculuk',10,
 A('Zor olan akor değil, geçiş',
  T('Akoru durarak basmak kolay. Şarkı ise **beklemez**: bir vuruşta öteki akorda olmalısın. Çalışmanın çoğu bu bir saniyeye gider.',a=sm(*AK['Am'],x=125,y=130,o=0.62,t='Am'),b=ok(205,130,275,130),c=sm(*AK['C'],x=355,y=130,o=0.62,t='C')),
  T('İlk numara: **çıpa**. Am’den C’ye geçerken iki parmak **hiç kalkmaz**: Si 1 ve Re 2. Yalnız yüzük parmağı zıplar. Her geçişte önce “kim kalıyor?” diye bak.',a=dict(yan=4),c=dict(yan=1)),
  T('İkinci numara: **birlikte kalk, birlikte in**. Parmakları tek tek dizmek alışkanlık olursa hızlanamazsın. Havada şekli kur, bütün olarak bırak. Üçüncüsü: elin geç kalsa bile sağ elin **durmasın**.',yeni=1,a=kt(125,130,'tek tek\nyavaş',180,90,'#f6d9cf',z1=22),b=kt(355,130,'hep birlikte\nhızlı',180,90,'#dcefdf',z1=22))),
 fms('Çıpa var mı?','Geçişte yerinde kalan bir parmak var mı?',[('v','Çıpa var'),('y','Yok, hepsi kalkar')],
  ('🎸','Am → C','v','İki çıpa: işaret (Si 1) ve orta (Re 2).','Si telinin birinci perdesine ikisinde de bakıyor musun?'),
  ('🎸','E → Am','y','Kalan yok ama **şekil aynı**: el bir tel kayar. O da bir tür çıpa.','Aynı telde aynı perde var mı?'),
  ('🎸','D → Dm','v','Sol 2 yerinde. Değişen yalnız ince Mi.','Üçgenin hangi köşesi kıpırdadı?'),
  ('🎸','G → D','y','En zor yaygın geçiş. Yüzük parmağı ince Mi 3’ten **Si 3’e**, yandaki tele iner: onu kılavuz yap.','Aynı telde aynı perde var mı?')),
 dict(t='gtsayac',h='Bir dakikada kaç geçiş?',b='Gitarını al. Am bas, C’ye geç, bir kez çal: **bir**. Geri dön: **iki**. Her geçişte aşağıdaki düğmeye ayağınla ya da sağ elinle dokun; ya da yanındaki saysın.',a=['Am',*AK['Am']],c=['C',*AK['C']]),
 dict(t='gtsayac',h='İnatçı ikili',b='Bu kez **G ile D**. İlk gün on geçiş iyidir. Otuza varınca bu ikiliyle yüzlerce şarkı açılır.',a=['G',*AK['G']],c=['D',*AK['D']]),
 tani('Takıldığın yer',
  q3('Şarkının bütününü çalıyorsun, hep **G’den D’ye** geçerken duruyorsun. Yarım saatin var.',dict(a=cb(150,20,'baştan sona','6 geçiş'),b=cb(330,170,'yalnız G–D','300 geçiş',c='#5fb36a')),['G–D’yi on dakika döndürürüm','Şarkıyı baştan sona on kez çalarım','O yeri atlarım'],'Baştan sona çalmak **bildiğini** çalışmaktır. Zor iki akoru ayır, yavaşlat, döndür; sonra şarkıya geri koy.',['','Bir saatte altı kez zorlanırsın.','Yarın yine orada.']),
  q3('Sahnede geçişi kaçırdın: sol elin geç kaldı.',dict(a=yazi(240,130,'el havada!',34,K)),['Sağ elim vurmaya devam eder','Durur, akoru bulur, devam ederim','Baştan alırım'],'Boş tellere bir vuruş **fark edilmez**; duran ritmi herkes duyar. Dansçı ayağını şaşırınca müziği durdurmaz.',['','Bir saniyelik sessizlik uçurumdur.','Grup çoktan ilerledi.'])),tag='Yap')

# ───────── 9
vurus=D('vurus','Sağ el: motor',11,
 A('Kol hiç durmaz',
  T('İyi ritmin sırrı: kolun bir **sarkaç** gibi sürekli aşağı yukarı sallanır. Bazen tellere değer, bazen boşa geçer. “1 ve 2 ve 3 ve 4 ve”: sayılar **aşağı**, “ve”ler **yukarı**.',a=yazi(240,120,'1 ve 2 ve 3 ve 4 ve',32,G1),b=yazi(240,180,'↓ ↑ ↓ ↑ ↓ ↑ ↓ ↑',36,OR)),
  T('Bilekten, sanki elinden **su silkeler** gibi. Dirsekten vurursan yarım saatte omzun tutulur. Yukarı vuruşta üç dört ince tel yeter; hepsini tırmalamana gerek yok.',yeni=1,a=kt(125,130,'dirsek\nyorar',180,90,'#f6d9cf',z1=24),b=kt(355,130,'bilek\nakar',180,90,'#dcefdf',z1=24))),
 dict(t='gtvurus',h='Deseni çal',tur=[
  dict(b='Dört vuruş, hep aşağı. Önce **Dinle**, sonra dört tıktan sonra **↓** düğmesine zamanında vur.',kal='D-D-D-D-',bpm=70,akor=AK['Em'][0],ex='Punk’ın ve kamp ateşinin ortak temeli. Yukarı ok yok ama kolun yine de boşa **yukarı** kalktı.'),
  dict(b='Araya yukarılar giriyor: aşağı, aşağı-yukarı, aşağı, aşağı-yukarı.',kal='D-DUD-DU',bpm=65,akor=AK['G'][0],ex='“1, 2-ve, 3, 4-ve”. Ayağınla sayılara vur; yukarılar ayağın **havadayken** gelir.'),
  dict(b='**Evrensel desen**. Üçüncü vuruş boş geçer: kol iner ama tele değmez. aşağı, aşağı-yukarı, … yukarı-aşağı-yukarı.',kal='D-DU-UDU',bpm=60,akor=AK['C'][0],ex='Dünyadaki şarkıların şaşırtıcı bir kısmı bu desenle çalınır. O **boşluk**, deseni dans ettiren şeydir.')]),
 A('Aynı akor, üç şarkı',
  T('**Vurgu** her şeyi değiştirir. Ağırlığı 2 ve 4’e koy: rock, pop. Her “ve”ye kısa ve kesik koy: reggae. 1’e koy, gerisini fısılda: marş.',a=cb(80,50,'1',''),b=cb(180,150,'2','vurgu',c='#c8553d'),c=cb(280,50,'3',''),d=cb(380,150,'4','vurgu',c='#c8553d')),
  T('**9/8** bizim topraklardan: 2+2+2+3. “Bir-iki, bir-iki, bir-iki, bir-iki-üç.” Roman havası, zeybek. Batılı gitarcı sayarken kaybolur, sen dinleyerek büyüdün. Kolun sarkaç kalır, son grup bir adım uzar.',yeni=1,a=yazi(240,130,'2 + 2 + 2 + 3',44,OR))),
 tani('Ritim doktoru',
  q3('Metronomla çalınca **hep önde** gidiyorsun, tek başına fark etmiyorsun. En iyi ilaç?',dict(a=yazi(240,130,'tık … tık … tık',34,G1)),['Metronomu yavaşlatırım','Metronomu kapatır, içimden sayarım','Daha hızlı çalarım'],'Tam üstüne vurursan tıkın sesini **duymazsın**. 60’ta silebilen, 120’de de siler.',['','Aynayı örtmek yüzünü güzelleştirmez.','Hatanı hızlandırırsın.']),
  q3('Yukarı vuruşlarda penan tellere **takılıyor**.',dict(**gt('tel')),['Penayı gevşek tutarım','Penayı sıkar, bastırırım','Yukarı vurmam'],'Penanın ucu **yarım santimden** çok çıkmış ya da fazla dik. Yukarıda üç tel yeter.',['','Sıktıkça takılır.','O zaman desenin yarısı gider.'])),tag='Yap')

# ───────── 10
sarki=D('sarki','İlk şarkıların',11,
 A('Şarkı sayfası nasıl okunur?',
  T('Sözün **üstünde** duran harf, o hecede geçilen akordur. Harf yoksa aynı akor sürer. Çoğu şarkı iki parçadır: kıta ve nakarat; her birinin akor dizisi baştan sona **döner**.',a=kt(240,140,'Am                E\n… kâtibim …',380,110,'#fffdf6',z1=26)),
  T('Çalışma sırası: 1) yalnız akor değişimleri, vuruş başına **tek** aşağı. 2) desen. 3) mırıldan. 4) söyle. Söylerken elin şaşarsa üçüncü adıma dön; iki işi birden yapmak ayrı bir **kastır**.',yeni=1,a=cb(90,45,'1','geçiş'),b=cb(190,85,'2','desen'),c=cb(290,125,'3','mırıldan'),d=cb(390,165,'4','söyle',c='#5fb36a'))),
 sar('İki akorla başla','Yalnız **Em** ve **D**. Gitarın varsa birlikte çal, yoksa ellerinle taklit et: ne zaman değişeceğini hisset.',70,('Em',8),('D',8),kal='D-D-D-D-',soz='Büyük resim şimdiki akor, sağdaki **sıradaki**. Noktalar vuruş sayısı.'),
 sar('Üsküdar’a gider iken','Kâtibim: İstanbul’un türküsü. Balkanlardan Bengal’e **on ülke** kendi türküsü sanır. Üç akor: Am, E, Dm.',76,('Am',8),('E',4),('Am',4),('Dm',4),('Am',4),('E',4),('Am',4),kal='D-DUD-DU',soz='Önce mırıldan, akorların söze nasıl **oturduğunu** duy. Sonra “Gitar sende” yap.'),
 sar('Dört akorlu makine','**G – D – Em – C**. Son elli yılın yüzlerce pop şarkısı bu dört akorun üstünde yürür. Çalarken aklına gelen bir şarkıyı söyle; büyük ihtimalle uyar.',84,('G',4),('D',4),('Em',4),('C',4),soz='Bu dizinin neden bu kadar sevildiğini on ikinci derste açacağız.'),
 tani('Çalarken',
  q3('Şarkıyı çalabiliyorsun ama **söylemeye** başlayınca elin duruyor.',dict(a=yazi(240,130,'el + ses',40,OR)),['Sözü önce ritimle konuşurum','Daha yüksek söylerim','İkisini birden baştan sona denerim'],'Önce eli **uykuda** çalacak hâle getir, sonra sözü konuş, sonra ezgiye çık. Bob Dylan da böyle başladı.',['','Sorun ses değil, dikkat.','Her defasında aynı yerde durursun.']),
  q3('Şarkı sana **tiz** geliyor, nakaratta sesin çatlıyor.',dict(a=ob('resim',240,140,n='git-kapo',w=210,cer=1)),['Şarkının tonunu değiştiririm','Bağırırım','O şarkıyı bırakır, başkasını seçerim'],'Şarkının tonu kutsal değildir; **sana** göre ayarlanır. Bu aletin adı kapo; az sonra.',['','Ertesi gün sesin kısılır.','Yarım saat sonra söylüyor olacaksın.'])),tag='Yap')
