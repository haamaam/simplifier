from kur import *
import darbuka_ek as EK
ID='darbuka-ritim'
TR='#b85a00';YS='#2f7d43';GR='#6b645c'
def Y(x,y,t,z=19,c=TR,**k): return yazi(x,y,t,z,c,**k)
def Z(d,bpm=90,sub=2,n=2,ad=None,**k):
  q=dict(d=d,bpm=bpm,sub=sub,n=n,**k)
  if ad:q['ad']=ad
  return q
def KU(d,sub=2,x=240,y=130,**k): return ob('kutular',x,y,d=d,sub=sub,**k)
def DR(x=240,y=130,**k): return ob('darbuka',x,y,**k)
def cal(h,b,d,bpm,**k): return dict(t='mzvur',h=h,b=b,d=d,bpm=bpm,**k)
def diz(h,b,p,bpm=84,**k): return dict(t='darb',mode='build',q=h,b=b,p=p,bpm=bpm,**k)
MAK='DT.TD.T.';BAL='DD.TD.T.';SAI='DT.DD.T.';MAL='D..T..T.';ROM='D.T.D.TTT';AKS='D.TkD.T.T'
SMAK='DkTkDkTk';CIF='D..T..T.D.D.T...';AYB='D..kD.T.'
HIC='A4:1 A#4:1 C#5:1 D5:1 E5:1 D5:0.5 C#5:0.5 A#4:1 A4:1 A4:1 C#5:1 D5:1 C#5:1 A#4:1 C#5:0.5 A#4:0.5 A4:2'

ses=D('ses','İki ses, iki yer',8,
 A('Bir çanak ve bir deri',
  T('Darbuka tek parça bir **kadeh**: üstünde gergin deri, altı açık boru. Sadece iki yerine vurulur ama bir düğünü tek başına ayağa kaldırır.',k=ob('darbuka',240,130,yan=1,s=1.25)),
  T('Derinin **ortasına** düz parmaklarla vur ve elini **hemen çek**: pes, dolgun, uzayan ses. Adı **düm**.',yeni=1,k=DR(el='D'),ses=Z('D.D.D.D.',70,n=1)),
  T('**Kenara**, derinin kasnağa değdiği yere parmak uçlarınla vur: tiz, kuru, çıtlayan ses. Adı **tek**.',k=dict(el='T'),ses=Z('T.T.T.T.',70,n=1)),
  T('Neden iki ses? Ortaya vurunca derinin **tamamı** sallanır, kenara vurunca yalnız **ince titreşimler** kalır. Aynı deri, iki ayrı çalgı.',k=dict(el=''),ses=Z('D.T.D.T.',70,n=2))),
 S('Düm’ün “puf” diye sönük çıkıyor, uzamıyor. En olası neden?',['Elini deride bırakıyorsun, titreşim boğuluyor','Derinin tam ortasına vuruyorsun, kenara yaklaş','Çok hafif vuruyorsun, daha sert vur','Darbukan fazla gergin, deriyi gevşetmelisin'],'Deride duran el, zile dokunan parmak gibidir: sesi **susturur**. Vurmak değil, elinin deriden **sekmesi** gerekir.'),
 cal('Düm, tek','Çizimdeki deriye dokun: **orta** düm, **kenar** tek. Üçüncü ölçüde yardım susacak.','D.T.D.T.',76,n=4,sus=[2,3],ex='Yeşil bant tam zaman demek. Hızlı olmak kolay, **düzenli** olmak zor.'),
 cal('İki tek','Düm tek, tek, düm… Dört vuruş ama biri kaymış. Önce dinle.','D.TTD.T.',80,n=4),tag='Yap')

maksum=D('maksum','Maksum',9,
 A('Kahire’den İstanbul’a',
  T('Bir oryantal parçanın ya da Arap popunun davuluna kulak ver: büyük ihtimalle duyduğun şey **Maksum**. **Düm tek · tek düm · tek ·**',k=KU(MAK),ses=Z(MAK,96,n=4)),
  T('Dördüncü kutuya bak: ortadaki **tek** vuruşun üstünde değil, **arasında**. Ritmi yürütmeyip **dans ettiren** o küçük kayma.',k=dict(hl='3'),ses=[Z('DT..D.T.',96,n=3,ad='onsuz'),Z(MAK,96,n=3,ad='onunla')]),
  T('Osmanlı saray müziğinde de aynı kalıp var; orada adı **Düyek**. Aynı ritim bir yerde sema törenine, bir yerde düğüne gitmiş. Ruhunu **hız** değiştiriyor.',yeni=1,k=KU(MAK),ses=[Z(MAK,60,n=2,ad='Düyek, ağır'),Z(MAK,120,n=4,ad='Maksum, hızlı')])),
 diz('Kulaktan diz','Kapalı kutulara duyduğunu yerleştir. Kendi dizdiğini de çalıp karşılaştır.',MAK,80,ex='Düm tek · tek düm · tek ·'),
 cal('Maksum, yavaş','Birinci ölçüde ritim seninle hafifçe çalacak.',MAK,78,n=4,guide=1),
 cal('Maksum, düğün hızı','Kutular kapalı. Ritim artık **elinde**, ekranda değil.',MAK,104,n=6,gizli=1,sus=[3,4],need=0.7,ex='Bir sazcı bu ritmin üstüne istediğini çalabilir.'),tag='Yap')

uclu=D('kulak','Üç kardeş',9,
 A('Bir kutu, başka memleket',
  T('Maksum’un **ikinci** kutusundaki tek’i düm yap. Başta **çift düm**: ritim ağırlaşır, yere basar. Adı **Baladi**, “memleketten” demek.',k=KU(BAL,hl='1'),ses=[Z(MAK,92,n=3,ad='Maksum'),Z(BAL,92,n=3,ad='Baladi')]),
  T('Bu kez **ortadaki** tek’i düm yap: **Said**. Yukarı Mısır’ın adı. Orada erkekler bu ritimle, uzun sopalarla dövüşür gibi dans eder: **tahtib**.',k=KU(SAI,hl='3'),ses=[Z(MAK,92,n=3,ad='Maksum'),Z(SAI,92,n=3,ad='Said')]),
  T('Üçünün tek’leri neredeyse aynı. Ayırmak için **düm’leri dinle**: ortada tek düm Maksum, **başta** çift Baladi, **ortada** çift Said.',yeni=1,a=KU(MAK,x=280,y=70,w=44),b=KU(BAL,x=280,y=155,w=44),c=KU(SAI,x=280,y=240,w=44),y1=Y(52,76,'Maksum',17),y2=Y(52,161,'Baladi',17),y3=Y(52,246,'Said',17))),
 dict(t='darb',mode='build',q='Maksum’u Baladi’ye çevir',b='Kutularda Maksum duruyor. **Tek dokunuşla** Baladi yap; dinleyip karar ver.',p=BAL,ilk=MAK,bpm=84,ex='Tek kutu değişti, ritmin **ağırlığı** başa geçti.'),
 dict(t='mzsec',h='Hangi kardeş?',tur=[
  dict(q='Düm’leri dinle.',ses=Z(BAL,92,n=3),o=['Baladi','Maksum','Said'],ex='Çift düm **başta**.'),
  dict(q='Bu?',ses=Z(SAI,92,n=3),o=['Said','Baladi','Maksum'],ex='Çift düm **ortada**.'),
  dict(q='Hızlandı.',ses=Z(MAK,116,n=4),o=['Maksum','Said','Baladi'],ex='Hiç çift düm yoktu.'),
  dict(q='Sürekli döndüğü için baş ile orta karışabilir. Önce **sayımı** dinle, sonra karar ver.',ses=Z(SAI,112,n=4),o=['Said','Baladi','Maksum'],ex='Çift düm’den sonra **bir** tek gelip ölçü kapanıyorsa Said. Baladi’de çift düm’den sonra üç vuruş daha var.')]),
 cal('Baladi çal','Başta iki düm. Ağır, yere basarak.',BAL,84,n=4),
 cal('Said çal','Ortada iki düm. İlk ölçüde yardım var.',SAI,88,n=4,guide=1),tag='Yap')

ka=D('ka','Öbür el',9,
 A('Boşlukları dolduran fısıltı',
  T('Şimdiye kadar **tek elle** çaldın. Öbür el darbukanın **karşı kenarında** bekler ve hafif bir tek vurur: **ka**.',k=DR(el='k'),ses=Z('k.k.k.k.',76,n=1)),
  T('İki el **nöbetleşe** vurur: sağ, sol, sağ, sol. Tek elle koşamazsın; iki elle **yürür gibi** hızlanırsın.',k=dict(el=''),ses=[Z('T.T.T.T.',90,n=2,ad='tek el'),Z('TkTkTkTk',90,n=2,ad='iki el')]),
  T('Maksum’un boş kutularına ka koy. İskelet değişmez, ritim **dolar**. Usta ile acemi arasında duyduğun fark çoğunlukla budur.',yeni=1,k=KU('DTkTDkTk'),ses=[Z(MAK,92,n=3,ad='iskelet'),Z('DTkTDkTk',92,n=3,ad='dolu')])),
 cal('Sağ, sol','Derinin **sağ** kenarı tek, **sol** kenarı ka. İki başparmağın nöbetleşsin.','TkTkTkTk',80,ben=['T','k'],n=4,need=0.7),
 cal('Dolu Maksum','Üç yer, sekiz vuruş, hiç boşluk yok. **Yavaşlat** düğmesi utanılacak bir şey değil.','DTkTDkTk',72,ben=['D','T','k'],n=4,need=0.65,ex='Ka’lar hafif olmalı; ekranda da öyle çalıyor. Gerçek darbukada bunu **sen** ayarlarsın.'),
 dict(t='mzsec',h='Süsün altında ne var?',tur=[
  dict(q='Kulağını ka’lara kapat. İskelet hangisi?',ses=Z('DDkTDkTk',92,n=3),o=['Baladi','Maksum','Said'],ex='Çift düm **başta**.'),
  dict(q='Bu daha kalabalık ve hızlı.',ses=Z('DTkDDkTk',108,n=4),o=['Said','Maksum','Baladi'],ex='Süs ne kadar çok olursa olsun ritmin adını **düm’ler** koyar.'),
  dict(q='Son.',ses=Z('DTkTDkTk',116,n=4),o=['Maksum','Said','Baladi'],ex='Hiç çift düm yok.')]),tag='Yap')

malfuf=D('malfuf','3 + 3 + 2',7,
 A('Dünyayı dolaşan sayı',
  T('Sekiz küçük kutu var. Eşit bölmek yerine **3 + 3 + 2** böl. Bir düm, iki tek: **Malfuf**, “sarılı” demek. Lahana sarması gibi döner durur.',k=KU(MAL,sub=4,grp='332'),ses=Z(MAL,72,sub=4,n=6)),
  T('Aynı 3 + 3 + 2, Küba’da **tresillo** adıyla yaşar. Reggaeton’un, pek çok pop şarkısının altında da o var. Akraba değiller; insan bu **aksamayı** seviyor.',ses=[Z(MAL,84,sub=4,n=6,ad='Malfuf'),dict(v=dict(kk='x...x...x...x...',sn='...x..x....x..x.',hh='x.x.x.x.x.x.x.x.'),sub=4,bpm=92,n=3,ad='reggaeton')]),
  T('Malfuf hızlı ve hafiftir: sahneye **girişte**, çıkışta, iki bölüm arasında çalınır. Dansçı salonu onunla dolaşır.',y=Y(240,240,'say: BİR iki üç  BİR iki üç  BİR iki',18))),
 diz('Malfuf’u diz','Üç ses, sekiz kutu. Aralarındaki **boşlukları** say: iki boş, iki boş, bir boş.',MAL,70,sub=4,grp='332',ex='D · · T · · T ·'),
 cal('Döndür','Sekiz ölçü, hiç durmadan. Boşluklar eşit **değil**; son ikisi yakın.',MAL,72,sub=4,grp='332',n=8,sus=[5,6],need=0.7),
 dict(t='anlat',h='Adını duyacağın iki ritim, iki ses',bicim='kartlar',b='Bölüşmeyi tanıdın. Aynı mantıkla şunları da duyunca ayırırsın.',beats=[
  dict(t='Çiftetelli',i='ağır, on altı kutu',b='Başı bildiğin **3 + 3 + 2**, sonu iki düm ve bir tek: düm · · tek · · tek · düm · düm · tek. Uzun taksimlerin altında ağır ağır döner. Resimde **D** düm, **T** tek.',yeni=1,a=dict(k=KU(CIF,sub=4,w=29)),ses=Z(CIF,72,sub=2,n=2)),
  dict(t='Ayyub',i='kısa, dönen',b='Yalnız **iki vuruş**, durmadan döner: düm · · ka düm · tek. Zikirde ağırdan başlar, hızlanır; sahnede baş döndürür.',yeni=1,a=dict(k=KU(AYB,sub=4)),ses=[Z(AYB,72,sub=4,n=4,ad='ağır'),Z(AYB,116,sub=4,n=8,ad='hızlı')]),
  dict(t='Şak',i='tokat',b='Avucunu hafif çukurlaştırıp derinin ortasına **tokat** gibi vurursan kısa, patlayan bir ses çıkar. Düm’ün yerine değil, vurguya konur.',yeni=1,a=dict(k=DR(el='D'))),
  dict(t='Yuvarlama',i='parmak yağmuru',b='İki elin parmakları kenarda hızla sıralanınca ses **kesintisiz** gelir. Solo başlangıçlarında ve bölüm geçişlerinde duyduğun yağmur budur.',yeni=1,a=dict(k=KU('TkTkTkTk',sub=4)),ses=Z('TkTkTkTk',120,sub=4,n=4))]),
 dict(t='mzsec',h='3 + 3 + 2 var mı?',tur=[
  dict(q='Bu ritimde o aksama var mı?',ses=Z(MAL,96,sub=4,n=6),o=['Var: Malfuf','Yok: eşit bölünmüş'],ex='Hızlansa da son iki ses hep **yakın** gelir.'),
  dict(q='Peki bu?',ses=Z('D.T.T.T.',84,sub=4,n=6),o=['Yok: eşit bölünmüş','Var: Malfuf'],ex='Dört ses, araları eşit.'),
  dict(q='Bu davul setiyle.',ses=dict(v=dict(kk='x...x...x...x...',sn='...x..x....x..x.'),sub=4,bpm=94,n=3),o=['Var: 3 + 3 + 2','Yok: eşit bölünmüş'],ex='Güm’ler düz yürüyor, trampet **3 + 3 + 2**. Reggaeton’un sırrı bu çarpışma.')]),tag='Yap')

dokuz=D('roman','Dokuz sekizlik',10,
 A('Neden aksak?',
  T('Batı dans müziği çoğunlukla ikişer ikişer yürür. Trakya’da ise dokuz sayılır: **2 + 2 + 2 + 3**. Üç kısa adım, bir **uzun** adım.',k=KU(ROM,sub=1,grp='2223',w=46),ses=Z(ROM,190,sub=1,n=4,grp='2223')),
  T('Son adım yarım adım **fazla**. Beden tam düzene girecekken bir an havada kalır, sonra başa düşer. Adı bu yüzden **aksak**.',k=dict(hl='6 7 8'),y=Y(240,30,'kısa   kısa   kısa   uuuzun',20)),
  T('Roman havası, karşılama, zeybek: hepsi dokuzlu. Hızlısı **oynatır**, ağırı (zeybek) diz **çöktürür**.',yeni=1,k=KU(ROM,sub=1,grp='2223',w=46),ses=[Z(ROM,240,sub=1,n=4,grp='2223',ad='Roman, hızlı'),Z(ROM,84,sub=1,n=2,grp='2223',ad='zeybek, ağır')])),
 dict(t='mzsec',h='Kaça sayılıyor?',tur=[
  dict(q='Ayağınla eşit yürümeyi dene. Oluyor mu?',ses=Z(ROM,200,sub=1,n=4,grp='2223'),o=['Dokuz: sonda bir uzun adım var','Sekiz: adımlar eşit'],ex='Yürüyüşün her turda **tökezledi**; dokuzun imzası.'),
  dict(q='Bu?',ses=Z(MAK,104,n=4),o=['Sekiz: adımlar eşit','Dokuz: sonda bir uzun adım var'],ex='Maksum; ayağın hiç şaşırmadı.'),
  dict(q='Bir başkası, daha kısa: iki kısa, bir uzun.',ses=Z('D.T.T..',190,sub=1,n=5,grp='223'),o=['Yedi: 2 + 2 + 3','Sekiz: adımlar eşit','Dokuz: 2 + 2 + 2 + 3'],ex='**Yedi sekizlik**. Trakya’nın mandıra havaları böyle gider.')]),
 diz('Dokuzu diz','Grup başları yazılı: 1, 2, 3, 4. Sondaki grup **üç** kutu.',ROM,180,sub=1,grp='2223',ex='Düm tek düm **tek tek tek**: son üçü ölçüyü başa fırlatır.'),
 cal('Dokuz, yavaş','Sayım da dokuzlu gelecek: kısa kısa kısa uzun.',ROM,150,sub=1,grp='2223',n=4,guide=1,need=0.7),
 cal('Oyun havası','Hızlandı. Saymayı bırak, **uzun adımı** hisset.',ROM,200,sub=1,grp='2223',n=6,need=0.65,ex='Sahnede kimse dokuza kadar saymaz. Kısa kısa kısa uzun; beden bilir.'),
 A('Bir de böylesi',
  T('Klasik müzikteki **Aksak** usulü de dokuz ama içi başka dizilmiş: düm, te-ke, düm, tek, tek. Grup aynı, **süs** farklı.',k=KU(AKS,sub=1,grp='2223',w=46),ses=[Z(ROM,150,sub=1,n=3,grp='2223',ad='Roman'),Z(AKS,150,sub=1,n=3,grp='2223',ad='Aksak')]),
  T('Dokuzun başka bölünüşleri de var. İster kısa kısa uzun kısa, ister uzun başta. Yeni bir aksak duyunca tek soru: **uzun adım nerede?**',yeni=1,k=KU('D.T.D..T.',sub=1,grp='2232',w=46),ses=Z('D.T.D..T.',170,sub=1,n=4,grp='2232'))),tag='Yap')

sahne=D('sahne','Bir şarkıya eşlik et',9,
 A('Darbukacının işi ne?',
  T('Eşlik etmek kalıp ezberlemek değildir. Önce **dinle**: ezgi kaça sayılıyor? İkişer mi yürüyor, aksıyor mu?',k=DR(),ses=dict(mel=HIC,bpm=92,d='........',sub=2,n=4)),
  T('Sonra **uyanı seç**. Yerinde bir Maksum her şeye uyar; ağır ve köylü istiyorsan Baladi, sert istiyorsan Said.',ses=[dict(mel=HIC,bpm=92,d=MAK,sub=2,n=4,ad='Maksum ile'),dict(mel=HIC,bpm=92,d=BAL,sub=2,n=4,ad='Baladi ile')]),
  T('Bölüm sonunu **haber ver**: son ölçüde boşlukları doldur. Ve hep aynı kural: ezgi konuşurken **az** çal, ezgi susunca **sen** konuş.',yeni=1,a=KU(MAK,y=90,w=48),b=KU('DTkTTkTk',y=190,w=48,t='bölüm sonu'),ses=Z(MAK+MAK+MAK+'DTkTTkTk',100,n=1))),
 dict(t='mzsec',h='Hangi ritim bu ezgiye uyar?',tur=[
  dict(q='Aynı ezgi, iki ayrı darbukacı. Hangisi **oturuyor**?',iki=[dict(mel=HIC,bpm=96,d=MAK,sub=2,n=4,ad='birinci'),dict(mel=HIC,bpm=96,d='D.T.D.TTTD.T.D.TTTD.T.D.TTTD.TT.'[:32],sub=2,n=1,ad='ikinci')],o=['Birinci','İkinci'],ex='Ezgi dörder yürüyordu, ikinci darbukacı **dokuz** saydı. Birkaç ölçüde birbirlerinden koptular.'),
  dict(q='Bu ezgi hangi ritmi istiyor?',ses=dict(mel='A4:2 C5:2 B4:2 A4:3 G4:2 B4:2 A4:2 E4:3 A4:2 C5:2 B4:2 A4:3',bpm=200,d='.........',sub=1,grp='2223',n=3),o=['Dokuz sekizlik','Maksum','Malfuf'],ex='Notalar kısa, kısa, kısa, **uzun** gidiyordu.')]),
 cal('Eşlik: Maksum','Ezgi başlıyor, zemin **sensin**. Ezgi seni acele ettirmesin.',MAK,92,n=8,mel=HIC,tik=0,need=0.7),
 cal('Eşlik: Said','Aynı ezgi, başka bir hava. Ortadaki çift düm’ü **göstere göstere** vur.',SAI,96,n=8,mel=HIC,tik=0,sus=[5,6],need=0.7),
 cal('Final: dolu Maksum','İki el, üç yer, sekiz ölçü. Kutular kapalı.','DTkTDkTk',84,ben=['D','T','k'],n=8,mel=HIC,tik=0,gizli=1,need=0.6,ex='Artık bir masada, bir tencerede, bir darbukada: bildiğin her ezgiye **zemin** olabilirsin.'),tag='Yap')

yaz(ID,[('İlk vuruş','Çalgı, tutuş, düm, tek ve Maksum',[ses,EK.govde,EK.tutus,maksum]),('Kulak ve el','Üç kardeş, öbür el, şak ve yuvarlama',[uclu,ka,EK.sak,EK.yuvar]),('Tuhaf sayılar','3 + 3 + 2, dokuz, usuller ve yedi',[malfuf,dokuz,EK.usul,EK.yedi]),
 ('Birlikte','Akraba çalgılar, soru–cevap ve geçişler',[EK.aile,EK.cevap,EK.gecis]),('Sahne','Eşlik, bir düğün gecesi ve ev',[sahne,EK.dugun,EK.basla])],
 sub='Çizimdeki deriye vur: orta düm, kenar tek. Deriyi kulakla akort et, Maksum’dan dokuz sekizliğe ritimleri tanı, ustaya aynı cümleyle cevap ver, bir düğün gecesini baştan sona çal.',
 review=EK.REV+[dict(k='Düm ve tek',v='Orta, düz parmak, elini hemen çek: düm. Kenar, parmak ucu: tek. Öbür elin hafif teki: ka.'),dict(k='Maksum',v='Düm tek · tek düm · tek · (Osmanlı müziğinde adı Düyek.)'),dict(k='Baladi ve Said',v='Baladi’de çift düm başta, Said’de ortada.'),dict(k='Malfuf',v='3 + 3 + 2: bir düm, iki tek. Küba’da tresillo.'),dict(k='Dokuz sekizlik',v='2 + 2 + 2 + 3: kısa kısa kısa uzun.'),dict(k='Eşlik',v='Önce ezginin kaça sayıldığını dinle. Ezgi konuşurken az çal, susunca sen konuş.')])
