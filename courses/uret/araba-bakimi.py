from kur import *
import bakim_ek as EK
K='#c0392b';Y='#2f7d43';OR='#b85a00';M='#2f6fa3'
ID='araba-bakimi'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Arabanı tanı, bakımını yap',sub='',cat='kultur',icon='🔧',theme='turuncu',hero='bakim',flag=True,review=[],units=[]),ensure_ascii=False))
def kap(**k): return dict(dict(k='kaput',x=240,y=150),**k)
def pan(**k): return dict(dict(k='panel',x=240,y=150),**k)
def lam(x,y,t,ad=None,**k): return dict(dict(k='lamba',x=x,y=y,tip=t,**({'t':ad} if ad else {})),**k)
def tek(**k): return dict(dict(k='teker',x=240,y=170),**k)
USTA=dict(c='#3b5a7a',sapka='kasket',sc='#22384f')
DUR='Hemen güvenli yerde dur';SERVIS='Sakin sür, servise git';BAK='Bugün kendin bak'

kaput=D('kaput','Kaputun altında ne var?',8,
 A('Beş dakikalık bakış',
  T('Motorların çoğu bir anda ölmez. Önce yağı ya da suyu azalır, kimse bakmaz, sonra motor kendini yakar.',zem=ZEMIN,a=ob('araba',240,236,s=1.0),d=ob('daire',142,138,w=18,c='#9aa0a8',o=0.7),d2=ob('daire',122,108,w=26,c='#9aa0a8',o=0.5)),
  T('Bakmak için usta olmak gerekmez. Ayda bir, beş dakika. Bu kurs kaputu açmaktan yolda lastik değiştirmeye kadar **senin** yapabileceklerini anlatıyor.',d=None,d2=None,a=dict(x=160),k=kisi(360,c='#8a5a4a',t='sen'),t=ob('tik',360,70,w=16)),
  T('Bir uyarı: tam elektrikli arabada motor yağı yoktur, turuncu kablolar **yüksek gerilim** taşır. Onlara dokunma. Lastik, fren ve cam suyu bölümleri ise herkes için.',yeni=1,zem=ZEMIN,a=ob('araba',200,236,c='#5f9f68'),o=ob('cizgi',300,90,x2=440,y2=90,c='#ff7a00',w=12),y=yazi(370,70,'turuncu kablo: dokunma',16,OR))),
 A('Kapağı kaldır, tanışalım',
  T('Yukarıdan bakıyorsun; ön cam üst tarafta. Ortadaki büyük parça **motor**. Yerler arabadan arabaya değişir ama parçalar aynıdır.',k=kap(sec='motor')),
  T('**Sarı yağ kapağı.** Motor yağı buradan konur. Üstünde yağdanlık resmi vardır.',k=dict(sec='kapak')),
  T('**Sarı halka**, yağ çubuğunun sapıdır. Yağın yeterli mi diye bununla bakılır. Bir araba için en değerli iki dakika.',k=dict(sec='cubuk')),
  T('**Soğutma suyu kabı.** İçindeki pembe, yeşil ya da mavi sıvı motoru soğutur. Kabın yanında MIN ve MAX çizgisi vardır. Sıcakken **asla açılmaz**.',k=dict(sec='su')),
  T('**Mavi kapak: cam suyu.** Sileceklerin fışkırttığı su. Yanlış sıvıyı yanlış kaba koymak pahalıya patlar; kapaktaki resme bak.',k=dict(sec='cam')),
  T('**Fren hidroliği.** Pedala bastığında gücü tekerleklere taşıyan sıvı. Düzeyi durup dururken düşüyorsa ya balata incelmiş ya da **kaçak** vardır.',k=dict(sec='fren')),
  T('**Akü** marş basarken elektriği verir. Kırmızı uç artı, siyah uç eksi. **Hava filtresi** ise motorun soluduğu havayı süzer.',k=dict(sec='aku')),
  G('Gerçeği de böyle: 1992 model bir Mini. Yerler farklı, kapak burada turuncu; ama aynı parçaları bulabiliyorsun.','aba-motor',[0.45,0.4,1.25],[0.53,0.38,'yağ kapağı'],[0.235,0.45,'fren hidroliği'],[0.51,0.2,'hava filtresi'])),
 dokun('Hangisine bakarsın?',dict(k=kap()),dict(kapak=[202,78,'yağ kapağı',26],cubuk=[136,134,'yağ çubuğu',26],aku=[384,85,'akü',38],su=[389,194,'soğutma suyu kabı',36],cam=[75,213,'cam suyu',34],fren=[72,72,'fren hidroliği',28],filtre=[276,239,'hava filtresi',30]),
  dict(b='Uzun yola çıkmadan önce motorda **yeterince yağ var mı** diye bakacaksın.',hedef='cubuk',son=dict(k=dict(sec='cubuk')),ok='Çubuk düzeyi gösterir. Kapak yalnız yağ koymak içindir.',yan=dict(kapak='Kapağı açınca içeride düzey görünmez.')),
  dict(b='Çamurlu yolda önünü göremez oldun, silecek kuru kuru gidip geliyor.',a=dict(k=dict(sec='')),hedef='cam',son=dict(k=dict(sec='cam')),ok='Mavi kapak. Kışın içine **antifrizli** cam suyu konur, yoksa donar.',yan=dict(su='Orası motorun soğutma suyu; cama gitmez.')),
  dict(b='Sıcaklık ibresi son günlerde hep biraz yüksek. Araba sabahtan beri duruyor, motor buz gibi.',a=dict(k=dict(sec='')),hedef='su',son=dict(k=dict(sec='su',su=0.15)),ok='Düzey MIN’in altında. Motor soğuk olduğu için güvenle bakabildin. Eksilen su bir yerden kaçıyor; servis görmeli.',yan=dict(cubuk='Yağ da soğutur ama ibre önce soğutma suyunu anlatır.')),
  dict(b='Fren pedalı her hafta biraz daha **derine** iniyor.',a=dict(k=dict(sec='',su=0.6)),hedef='fren',son=dict(k=dict(sec='fren')),ok='Hidrolik azalmışsa ekleyip geçme; kaçak olabilir. Bu araba **servise çekiciyle** gider.',yan=dict(aku='Fren pedalı elektrikle değil, sıvıyla çalışır.')),
  ex='Ayda bir dört şey: yağ, soğutma suyu, cam suyu, fren hidroliği.'),
 S('Benzinlikte dalgınlıkla cam suyunu **fren hidroliği** kabına döktün. Arabayı henüz çalıştırmadın. Ne yaparsın?'.replace('**',''),['Çalıştırmadan çekici çağırırım','Üstüne fren hidroliği ekleyip seyreltirim','Yavaş sürüp en yakın servise giderim'],'Fren sıvısına su karışırsa ısınınca kaynar ve pedal boşa düşer. Pedala basılmadan sistem boşaltılırsa iş ucuza kapanır.'),tag='Yap')

yag=D('yag','Yağ: motorun kanı',8,
 A('Yağ ne işe yarar?',
  T('Motorun içinde metal, metalin yanından saniyede onlarca kez geçer. Araya giren incecik yağ tabakası olmasa parçalar birbirini **yer**.',a=ob('kutu',240,110,w=300,h=50,t='metal',c='#b9bfc7'),b=ob('kutu',240,190,w=300,h=50,t='metal',c='#b9bfc7'),y=ob('kutu',240,150,w=300,h=26,c='#d99a2b',cc='#b5751c',t='yağ'),o=ok(410,190,450,190,c=K,iki=1)),
  T('Yağ aynı zamanda ısıyı ve kiri taşır. Zamanla kararır ve görevini yapamaz olur. O yüzden belli aralıkla **değiştirilir**: genelde 10–15 bin kilometrede ya da yılda bir.',y=dict(c='#4a3215',tc='#ffffff'),o=None,t=yazi(240,250,'siyahlaşması normal, eksilmesi değil',16)),
  T('Doğru yağ, kullanma kitapçığında yazar. **5W-30** gibi bir kod görürsün: soldaki sayı soğukta, sağdaki sıcakta ne kadar akıcı olduğunu anlatır. Küçük sayı daha akıcı.',yeni=1,k=ob('kutu',240,130,w=200,h=130,t='5W-30',z1=36,c='#e8b92c'),o1=ok(120,250,186,166,c=M),y1=yazi(104,270,'soğukta',17,M),o2=ok(370,250,296,166,c=K),y2=yazi(384,270,'sıcakta',17,K))),
 A('Çubuk nasıl okunur?',
  T('Arabayı **düz yere** çek, motoru durdur, birkaç dakika bekle. Yağ aşağı süzülsün.',zem=ZEMIN,a=ob('araba',200,236),s=ob('saat',400,110,s=1.1)),
  T('Çubuğu ilk çektiğinde bulaşıktır; yağ, motor çalışırken her yere sıçramıştır. Bezle **sil**.',yeni=1,c=ob('yagcubugu',240,140,kir=1,t='ilk çekiş: okunmaz')),
  T('Geri sok, bir daha çek. Şimdi yağın bittiği yere bak: **MIN ile MAX arasında** olmalı.',c=dict(kir=0,v=0.6,t='ikinci çekiş')),
  T('İki çizginin arası çoğu arabada yaklaşık **1 litredir**. Az az eklenir, çünkü fazlası da zararlıdır.',c=dict(v=0.95,t='üst sınıra yakın: yeter'))),
 dict(t='abcubuk',h='Yağı ölç, gerekiyorsa ekle',b='Şehirler arası yola çıkacaksın. Düzeyi iki çizginin **üst yarısına** getir, sonra kaputu kapat.',bas=-0.12,litre=1,ex='Yağ eksiliyorsa not al: her bin kilometrede bir litreye yaklaşan tüketim normal değildir.'),
 dict(t='tani',h='Yağ sana ne söylüyor?',tur=[
  dict(z='Kapağın altı',b='Yağ kapağını açtın. İçi **sütlü kahve** renginde, köpüklü bir maddeyle kaplı. Çubuktaki yağ da öyle.',a=dict(k=ob('daire',240,140,w=80,c='#1d1d22'),m=ob('daire',240,140,w=62,c='#d9c3a0'),n=ob('daire',215,125,w=14,c='#eadcc4'),n2=ob('daire',262,160,w=18,c='#eadcc4')),o=['Yağa soğutma suyu karışıyor','Yağ yeni değişmiş, rengi bu','Yanlış marka yağ konmuş'],ex='Yağla su çırpılınca böyle köpürür. En kötü ihtimal silindir kapak contası. Araba çalıştırılmadan servise gider.',no=['','Yeni yağ bal rengidir ve berraktır.','Markalar farklı da olsa yağ sütlenmez.']),
  dict(z='Park yeri',b='Sabah arabanın altında avuç içi kadar **berrak, kokusuz** bir ıslaklık. Dün hava çok sıcaktı, klima açıktı.',a=dict(zem=ZEMIN,a=ob('araba',240,232),d=ob('kutu',170,254,w=76,h=14,c='#8cc3ea',cc='#5f9fd0')),o=['Klimanın suyu, sorun değil','Soğutma suyu kaçırıyor','Fren hidroliği akıtıyor'],ex='Klima havanın nemini suya çevirir ve yere damlatır. Soğutma suyu renkli ve tatlı kokuludur, hidrolik ise yağlı hissedilir.',no=['','O sıvı renkli olur ve tatlı kokar.','Hidrolik kaygan ve yağlıdır.']),
  dict(z='Çubuk',b='Yağ koyu kahverengi, neredeyse siyah. Düzey tam ortada. Son değişimden bu yana **3 bin** kilometre geçmiş.',a=dict(c=ob('yagcubugu',240,140,v=0.55,renk='#33220f')),o=['Normal, yola devam','Yağ hemen değişmeli','Motor yanmaya başlamış'],ex='Yağ kiri üstünde topladığı için kararır; dizellerde ilk bin kilometrede bile siyahtır. Karar renge değil, **kilometreye ve düzeye** göre verilir.',no=['','Renk tek başına değişim nedeni değildir.','Kararma yağın işini yaptığını gösterir.'])]),tag='Yap')

isik=D('isik','Işıklar konuşuyor',8,
 A('Önce renge bak',
  T('Kontağı açınca bütün ikaz ışıkları yanar, motor çalışınca söner. Bu bir **lamba sınavıdır**. Sönmeyen ya da yolda yanan ışık bir şey söylüyordur.',p=pan(lam='yag motor')),
  T('**Kırmızı**: dur. Sürmeye devam edersen araba ya da sen zarar görürsün.',yeni=1,a=lam(110,130,'yag','yağ basıncı'),b=lam(240,130,'hararet','motor çok sıcak'),c=lam(370,130,'fren','fren')),
  T('**Sarı**: araba yürür ama bir şey bozuk. Birkaç gün içinde baktır.',yeni=1,a=lam(110,130,'motor','motor arızası'),b=lam(240,130,'abs','ABS'),c=lam(370,130,'lastik','lastik basıncı')),
  T('Bir istisna: sarı motor ışığı **yanıp sönüyorsa** motor ateşlemeyi kaçırıyor demektir. Gazı bırak, çok yavaş git ya da dur; yoksa pahalı egzoz parçası yanar.',yeni=1,a=lam(240,130,'motor','yanıp sönüyor',yan=1,s=1.5))),
 A('En çok yanlış anlaşılan ikisi',
  T('**Yağdanlık** “yağ azaldı” demek değildir. “Yağ **basıncı yok**” demektir. Motor o anda yağsız dönüyor olabilir; dakikalar içinde kilitlenir.',a=lam(130,120,'yag',s=1.4),o=ok(210,120,290,120),y=yazi(380,126,'hemen durdur',18,K)),
  T('**Akü** işareti çoğu zaman “akü bitti” değil, “**şarj olmuyor**” demektir. Araba aküdeki elektrikle yürür, bitince durur. Klima ve radyoyu kapat, en yakın servise git.',yeni=1,a=lam(130,120,'aku',s=1.4),o=ok(210,120,290,120),y=yazi(382,126,'yolun kısa',18,OR))),
 dict(t='tani',h='Işık yandı. Ne yaparsın?',sabit=1,tur=[
  dict(z='Otoyol, 110 km/sa',b='Kırmızı yağdanlık yandı. Motorun sesi normal.',a=dict(p=pan(hiz=110,lam='yag')),o=[DUR,SERVIS,BAK],d=0,ex='Sesin normal olması aldatır. Emniyet şeridine çek, motoru **kapat**, yağa bak. Düzey normalse bile çalıştırma; pompa bozulmuş olabilir.'),
  dict(z='Soğuk sabah',b='Hava bir gecede 15 derece düştü. Sarı lastik ışığı yandı, lastikler gözle normal.',a=dict(p=pan(hiz=30,lam='lastik',isi=0.2)),o=[DUR,SERVIS,BAK],d=2,ex='Soğukta hava büzülür, basınç düşer. İlk benzinlikte dört lastiği de ölç ve kapıdaki etikete göre tamamla.'),
  dict(z='Şehir içi',b='Sarı motor ışığı sabit yanıyor. Araba normal çekiyor, ses yok.',a=dict(p=pan(hiz=50,lam='motor')),o=[DUR,SERVIS,BAK],d=1,ex='Yüzlerce nedeni olabilir, gevşek yakıt kapağı bile. Servisteki cihaz arızanın kodunu okur. Acil değil ama unutma.'),
  dict(z='Yokuş aşağı',b='Kırmızı fren ışığı yanıyor. El freni inik. Pedal yumuşak.',a=dict(p=pan(hiz=60,lam='fren')),o=[DUR,SERVIS,BAK],d=0,ex='El freni inikse bu ışık hidrolik kaçağı demek olabilir. Vites küçülterek yavaşla, dur ve çekici çağır.'),
  dict(z='Gece, eve 8 km',b='Kırmızı akü ışığı yandı. Motor çalışıyor, farlar açık.',a=dict(p=pan(hiz=70,lam='aku')),o=[DUR,SERVIS,BAK],d=1,ex='Araba artık yalnız aküdeki elektrikle gidiyor. Klimayı, radyoyu, cam ısıtmasını kapat; motoru **stop ettirme**, bir daha çalışmayabilir.')],ex='Kırmızı dur, sarı baktır. Akü ışığı kırmızı olsa da sana kısa bir süre tanır.'),
 karar('Hararet',
  dict(z='Ağustos, uzun rampa',b='İbre kırmızıya dayandı, kaputun kenarından buhar çıkıyor. Klima açık, arkada trafik var.',a=dict(p=pan(hiz=40,isi=1,lam='hararet',yan=1)),
   o=[['Klimayı kapat, sağa çek, motoru durdur','Doğru. Sıcak motoru zorlamak silindir kapağını eğer. Kaputu buhar kesilince aç.'],['Tepeye kadar dayansın, 2 kilometre kaldı','İki kilometre, eğilen bir silindir kapağına yeter. Araba tepeye varmadan kendiliğinden durdu.']]),
  dict(z='Emniyet şeridi',b='Bagajda su var. Soğutma suyu kabı bomboş görünüyor. Kapağı elinle tuttun; sıcak.',a=dict(p=None,k=kap(sec='su',su=0.05,buhar=1)),
   o=[['Kapağı aç, suyu doldur','Sistem basınçlı: kapak gevşer gevşemez **100 dereceyi aşan** su fışkırır. En sık el ve yüz yanığı böyle olur.'],['En az yarım saat bekle','Doğru. Kap elini yakmayacak hâle gelince, bezle tutup yavaşça çeyrek tur çevirirsin. Tıslama bitince açarsın.']]),
  dict(z='45 dakika sonra',b='Motor soğudu, kapağı açtın, su koydun. İbre normale döndü.',a=dict(k=dict(buhar=0,su=0.6)),
   o=[['Düzeldi, tatile devam','Su bir yerden kaçmıştı, yine kaçar. Kırk kilometre sonra aynı yerdeydin, bu kez köy yolunda.','son','Aynı film'],['En yakın servise kadar sakin git','Doğru. Koyduğun su bir çözüm değil, servise ulaşma süresidir. İbreyi izle, yükselirse yine dur.','son','Yolculuk kurtuldu']]),
  ex='Sıcak kapağı açma. Koyduğun su onarım değildir.'),tag='Yap')

aku=D('aku','Marş basmıyor',8,
 A('Tık, tık, sonra sessizlik',
  T('Anahtarı çevirdin ya da düğmeye bastın. Yalnız **tık tık** sesi geliyor, gösterge ışıkları sönükleşiyor. Akü boşalmış.',p=pan(lam='aku',yan=1),b=ob('balon',240,40,t='tık… tık… tık…',z=3)),
  T('Akü soğukta zayıflar, dört beş yılda yaşlanır. Açık unutulmuş bir far ya da haftalarca kıpırdamayan bir araba da onu bitirir.',yeni=1,a=ob('kutu',100,130,w=140,h=80,t='soğuk'),b=ob('kutu',240,130,w=120,h=80,t='yaş:\n4–5 yıl'),c=ob('kutu',385,130,w=150,h=80,t='açık kalan\nfar')),
  T('Işıklar **parlak** yanıyor ama marş hiç dönmüyorsa sorun büyük ihtimalle akü değildir. O zaman takviye işe yaramaz.',yeni=1,p=pan(lam='yag motor'),t=yazi(240,30,'ışıklar güçlü: aküye takılma',17,OR))),
 A('Komşudan elektrik almak',
  T('Dolu aküyü boş aküye iki kalın kabloyla bağlarız: **kırmızı artıya, siyah eksiye**. İki araba birbirine değmez, ikisi de kapalıdır.',t=ob('takviye',240,140)),
  T('Son siyah maşa boş akünün eksisine değil, uzaktaki **boyasız metale** takılır. Son bağlantıda küçük bir kıvılcım çıkar; akü ise yanıcı gaz salmış olabilir.',t=dict(kab=4),h=ob('halka',130,232,w=30,c=Y)),
  T('Bazı arabalarda akü bagajdadır ve kaputun altında takviye için ayrı uçlar bulunur. Hibrit ve elektrikliler **başkasına takviye vermemelidir**. Önce kitapçığa bak.',h=None,t=dict(kab=0),y=yazi(240,30,'arabanın kitapçığı son sözü söyler',16))),
 dokun('Kabloları bağla',dict(t=ob('takviye',240,140)),dict(ba=[56,98,'boş akünün artısı',26],be=[168,98,'boş akünün eksisi',26],da=[312,98,'dolu akünün artısı',26],de=[424,98,'dolu akünün eksisi',26],me=[84,246,'motorun metali',40]),
  dict(b='İki araba da kapalı. Elinde **kırmızı** kablonun bir ucu var. Boş arabadan başla.',hedef='ba',son=dict(t=dict(kab=1)),ok='Kırmızı, boş akünün artısında. Öbür ucu hiçbir metale değdirme.',yan=dict(be='Orası eksi. Kırmızıyı eksiye takmak ters bağlamaktır; elektronik yanar.',da='Dolu akü elektrikli; öbür ucun elinde sallanırken kıvılcım çıkarabilir. Önce boş taraf.')),
  dict(b='Kırmızı kablonun öbür ucu elinde.',hedef='da',son=dict(t=dict(kab=2)),ok='İki artı birbirine bağlandı.',yan=dict(de='Artıdan eksiye bağlarsan dolu aküyü kısa devre yaparsın.')),
  dict(b='Şimdi **siyah** kablo. İlk ucu dolu tarafta.',hedef='de',son=dict(t=dict(kab=3)),ok='Siyah, dolu akünün eksisinde.',yan=dict(da='İki kablo aynı uçta buluşursa kısa devre olur.')),
  dict(b='Son uç elinde. Bu bağlantıda **kıvılcım** çıkacak.',hedef='me',son=dict(t=dict(kab=4)),ok='Kıvılcım aküden uzakta çıktı. Şimdi dolu arabayı çalıştır, birkaç dakika bekle, sonra seninkine marş bas.',yan=dict(be='Kıvılcım tam akünün üstünde çıkar. Yayılan gaz tutuşabilir.')),
  ex='Çalışınca kablolar **ters sırayla** sökülür: önce metaldeki siyah. Sonra motoru durdurmadan en az yarım saat sür.'),
 dict(t='tani',h='Ertesi sabah',tur=[
  dict(b='Takviyeyle çalıştı, bir saat yol yaptın. Ertesi sabah yine **tık tık**. Akü 6 yaşında.',a=dict(a=ob('kutu',240,130,w=200,h=100,t='akü\n6 yaşında',z1=22)),o=['Akü ömrünü doldurmuş','Yeterince sürmemişim','Marş motoru bozulmuş'],ex='Bir saat yol sağlam bir aküyü marş basacak kadar doldurur. Dolmayan akü değiştirilir. Çoğu yerde akü testi ücretsizdir.',no=['','Bir saat yeterli olmalıydı.','Tık tık ve sönük ışık elektriğin az olduğunu gösterir; takviyeyle marş da dönmüştü.']),
  dict(b='Akü **yeni**. Takviyeyle çalıştı ama yolda kırmızı akü ışığı yandı, farlar yavaş yavaş sönükleşti.',a=dict(p=pan(hiz=50,lam='aku')),o=['Araba aküyü şarj etmiyor','Yeni akü arızalı çıkmış','Kablolar ters bağlanmıştı'],ex='Motor çalışırken elektriği **alternatör** üretir ve aküyü doldurur. O durunca araba aküyü yer bitirir. Yeni akü almak bunu çözmez.',no=['','Işık “şarj yok” diyor; suçlu aküyü dolduran parça.','Ters bağlansaydı sigortalar hemen atardı.']),
  dict(b='Işıklar pırıl pırıl, korna güçlü. Anahtarı çeviriyorsun: tek bir **tak** ve hiçbir şey. Takviye de işe yaramadı.',a=dict(p=pan(lam='yag motor')),o=['Marş motoru ya da bağlantısı','Akü tamamen boş','Yakıt bitmiş'],ex='Elektrik var ama motoru çeviren parça dönmüyor. Bu iş çekici ve servis ister.',no=['','Boş akü kornayı güçlü çaldıramaz.','Yakıt bitse marş yine döner, yalnız motor ateşlemez.'])]),tag='Yap')

teker=D('teker','Lastik: yere değen tek yer',9,
 A('Dört avuç içi',
  T('Koca arabayı yola bağlayan şey, her lastiğin yere değen **avuç içi kadar** kısmı. Fren de direksiyon da oradan geçer.',zem=ZEMIN,a=ob('araba',240,236,s=1.2),h1=ob('halka',148,219,w=24,c=OR),h2=ob('halka',333,219,w=24,c=OR)),
  T('Basıncı ayda bir, lastik **soğukken** ölç. Doğru değer sürücü kapısının kenarındaki ya da yakıt kapağının içindeki etikette yazar. Lastiğin yanındaki en yüksek değer değil.',yeni=1,b=ob('belge',240,140,w=220,h=170,t='kapıdaki etiket',z1=17),y=ob('kutu',240,130,w=190,h=36,t='ön 2,3   arka 2,1',cc='#fffdf6',z1=18),y2=ob('kutu',240,176,w=190,h=36,t='yüklü: 2,4   2,8',cc='#fffdf6',z1=18)),
  T('Dişler suyu dışarı atar. Yasal alt sınır **1,6 mm**. Oyukların dibindeki küçük çıkıntılar tam bu yüksekliktedir: diş onlarla aynı hizaya indiyse lastik bitmiştir.',yeni=1,d=ob('disizi',240,120,sol=0.9,orta=0.9,sag=0.9),o=ok(120,250,148,138,'aşınma göstergesi',c=OR,ty=70,tx=20)),
  T('Pratikte 3 milimetrenin altında ıslak yolda fren mesafesi belirgin uzar. Kış lastiğinde ise 4 milimetrenin altına düşmemek önerilir.',o=None,d=dict(sol=0.25,orta=0.25,sag=0.25))),
 dict(t='tani',h='Lastik neden böyle aşınmış?',tur=[
  dict(z='Kesit 1',b='Dişlerin **ortası** bitmiş, kenarlar dolu.',a=dict(d=ob('disizi',240,130,sol=0.9,orta=0.08,sag=0.9)),o=['Basınç hep fazlaymış','Basınç hep azmış','Tekerlek eğri duruyormuş'],ex='Fazla şişen lastik balon gibi ortasından basar.',no=['','Az basınçta lastik yayılır, kenarlar biter.','Eğri tekerlek tek kenarı yer.']),
  dict(z='Kesit 2',b='**İki kenar** da bitmiş, orta dolu.',a=dict(d=ob('disizi',240,130,sol=0.08,orta=0.9,sag=0.08)),o=['Basınç hep azmış','Basınç hep fazlaymış','Çok sert fren yapılmış'],ex='İnik lastik iki kenarına yüklenir, ısınır ve yakıtı da artırır.',no=['','Fazla basınçta orta biterdi.','Sert fren bir noktayı düzleştirir, iki kenarı değil.']),
  dict(z='Kesit 3',b='Yalnız **iç kenar** bitmiş. Araba düz yolda hafifçe sağa çekiyor.',a=dict(d=ob('disizi',240,130,sol=0.08,orta=0.75,sag=0.95)),o=['Rot ayarı bozulmuş','Basınç hep azmış','Lastik ters takılmış'],ex='**Rot ayarı** tekerleklerin yola paralel durmasıdır. Sert bir çukur bozabilir. Ayar yapılmadan takılan yeni lastik de aynı yerden yenir.',no=['','Az basınç iki kenarı birden bitirirdi.','Ters takmak tek kenarı eritmez, arabayı da çekmez.'])]),
 A('Yolda patladı',
  T('Önce kendin güvende ol: düz ve sert bir yer, dörtlüler yanık, herkes bariyerin arkasında. Otoyolda şeridin dibindeysen lastiği **değiştirme**, yol yardımını çağır.',zem=dict(ZEMIN,c='#8a8f96'),a=ob('araba',210,226,c='#b5483a'),b=ob('cizgi',30,200,x2=450,y2=200,w=8,c='#c9ced6',z=-1),k=kisi(400,196,s=0.7,c='#e2b93b',z=-2)),
  T('Her arabada **iki reflektör** bulunmalı: biri önde, biri arkada, arabadan en az **30’ar metre** uzağa ve 150 metreden görülecek yere.',yeni=1,zem=dict(ZEMIN,c='#8a8f96'),a=ob('araba',240,232,s=0.7),r1=yazi(50,232,'▲',30,K),r2=yazi(430,232,'▲',30,K),o1=ok(150,150,60,150,'en az 30 m',iki=1),o2=ok(330,150,420,150,'en az 30 m',iki=1)),
  T('Bagajda stepne, kriko ve bijon anahtarı var mı, **bugün** bak. Birçok yeni arabada stepne yoktur, yerine tamir köpüğü ve küçük pompa gelir. Köpük yalnız tabandaki küçük delikte işe yarar.',yeni=1,k1=ob('kutu',100,130,w=130,h=80,t='stepne'),k2=ob('kutu',240,130,w=130,h=80,t='kriko'),k3=ob('kutu',380,130,w=130,h=80,t='bijon\nanahtarı'))),
 dict(t='isle',h='Lastiği değiştir',b='Boş bir cepte, düz ve sert zemindesin. İşleri **doğru sırayla** yap.',a=dict(w=tek()),**{'is':[
  dict(t='Dörtlüleri yak, el frenini çek',ok='Araba artık kendiliğinden kaymaz.',a=dict(w=dict(t='el freni çekili'))),
  dict(t='Reflektörleri yerleştir',ok='Öndeki ve arkadaki sürücüler seni görüyor.',er='Araba henüz sabit değil; önce el freni.',a=dict(w=dict(t='reflektörler kondu'))),
  dict(t='Bijonları yarım tur gevşet',ok='Teker yerdeyken dönmediği için gevşetmek kolay. Tamamen sökme.',er='Önce kendini görünür yap ve arabayı sabitle.',a=dict(w=dict(bij=1,t='bijonlar gevşek'))),
  dict(t='Krikoyla arabayı kaldır',ok='Kriko, kitapçıkta gösterilen noktaya kondu. Artık arabanın altına **hiçbir yerini** sokma.',er='Teker havadayken bijona asılırsan teker döner ya da araba krikodan düşer. Önce yerde gevşet.',a=dict(w=dict(kri=1,yuk=1,t='kriko'))),
  dict(t='Bijonları sök, tekeri çıkar',ok='Bijonları cebine koy; çimde kaybolan bijon geri gelmez.',er='Teker hâlâ arabanın yükünü taşıyor. Önce kaldır.',a=dict(w=dict(bij=2,lst='yok',t='teker çıktı'))),
  dict(t='Stepneyi tak, bijonları elle sık',ok='Elle takmak, dişlerin çapraz girmesini önler.',er='Eski teker hâlâ yerinde.',a=dict(w=dict(lst='yedek',bij=1,t='stepne takıldı'))),
  dict(t='Arabayı indir',ok='Teker yere bastı, dönemez.',er='Teker takılmadan inersen araba göbeğinin üstüne oturur.',a=dict(w=dict(yuk=0,kri=0,t='yerde'))),
  dict(t='Bijonları çapraz sırayla iyice sık',ok='Karşılıklı sıkmak tekeri düzgün oturtur.',er='Havadaki tekere kuvvet uygularsan araba krikodan kayar. Önce indir.',a=dict(w=dict(bij=0,t='sıkıldı')))]},
  ex='Elli kilometre sonra bijonları yeniden kontrol et. İnce, geçici stepnede sınır çoğunlukla **80 km/sa**’dir; üstünde yazar.'),tag='Yap')

ses=D('ses','Kulakla arıza bulmak',8,
 A('Ses ne zaman çıkıyor?',
  T('Ustaya “bir ses var” demek, doktora “bir yerim ağrıyor” demek gibidir. Asıl ipucu sesin kendisi değil, **ne zaman** çıktığıdır.',zem=ZEMIN,k=kisi(130,c='#8a5a4a',t='sen'),b=ob('balon',150,84,t='Bir ses var…'),u=kisi(340,t='usta',**USTA),b2=ob('balon',340,84,t='Ne zaman?')),
  T('Araba **dururken** çıkıyorsa motordan ya da ona bağlı kayışlardan gelir. Yalnız **yürürken** çıkıyorsa tekerlek tarafından.',yeni=1,a=ob('kutu',125,120,w=190,h=90,t='dururken\n→ motor, kayış',c='#fdf0d5',z1=18),b=ob('kutu',355,120,w=190,h=90,t='yürürken\n→ tekerlek, aks',c='#e3eef7',z1=18)),
  T('Yürürken çıkıyorsa üç şeyi dene: **hız**la mı artıyor, **dönerken** mi çıkıyor, **frende** mi? Her biri başka bir parçayı gösterir.',c=ob('kutu',90,230,w=130,h=50,t='hız'),d=ob('kutu',240,230,w=130,h=50,t='dönüş'),e=ob('kutu',390,230,w=130,h=50,t='fren')),
  T('Şimdi sürücü koltuğundasın. Dört durumda sesi dinle, suçluyu bul. Sesin kapalıysa altındaki yazı da ne duyduğunu anlatır.',yeni=1,p=pan(hiz=60))),
 dict(t='abses',h='1. müşteri',b='“Bir ciyaklama var ama sürerken geçiyor gibi.” Farklı durumları dene, sonra seç.',ar='balata',o=['Fren balataları incelmiş','Motor kayışı eskimiş','Teker bilyası dağılıyor'],no=['Kayış, araba dururken de ses çıkarır. Boşta dinledin mi?','Bilya hızlanınca uğuldar, frende değil.'],ex='Çoğu balatada incelince diske sürtüp **ciyaklayan** küçük bir metal vardır: bilerek konmuş bir alarm. Ciyaklama hırıltıya dönerse metal metale sürtüyordur, hemen dur.'),
 dict(t='abses',h='2. müşteri',b='“Otoparktan çıkarken takırdıyor, yolda bir şeyi yok.”',ar='aks',o=['Aks kafası aşınmış','Fren balataları incelmiş','Egzoz borusu gevşemiş'],no=['Frene basınca ses değişti mi?','Gevşek egzoz araba dururken de titrer.'],ex='**Aks** motorun gücünü tekerleğe taşır, ucundaki mafsal dönüşte zorlanır. Genelde önce toz lastiği yırtılır, içine kum girer. Yırtığı erken gören ucuza kurtulur.'),
 dict(t='abses',h='3. müşteri',b='“Lastikleri değiştirdim, yine de uçak gibi ses yapıyor.”',ar='bilya',o=['Teker bilyası bozulmuş','Motor kayışı eskimiş','Aks kafası aşınmış'],no=['Araba dururken ses var mıydı?','Aks tam kırarken takırdar. Dönüşü dinledin mi?'],ex='**Bilya** tekerleği döndüren yataktır. Uğultu hızla artar. Uzun süre sürülürse teker boşluk yapar; ertelenecek arıza değildir.'),
 dict(t='abses',h='4. müşteri',b='“Sabahları komşular uyanıyor.”',ar='kayis',o=['Motor kayışı eskimiş','Fren balataları incelmiş','Marş motoru bozulmuş'],no=['Ses yalnız frende mi çıkıyor?','Marş motoru yalnız çalıştırırken döner; ses gaza basınca da var.'],ex='Bu **kayış** alternatörü, klimayı ve çoğu arabada su pompasını çevirir. Islak ve soğukta kayıp öter. Koparsa akü ışığı yanar, motor ısınır.'),tag='Yap')

usta=D('usta','Ustayla konuşmak',8,
 A('Ne zaman, ne değişir?',
  T('Son sözü kullanma kitapçığı söyler. Genel bir fikir: **yağ ve filtresi** 10–15 bin kilometrede ya da yılda bir.',z=ob('cizgi',30,200,x2=450,y2=200),a=ob('cubuk',90,200,h=30,w=60,c='#d99a2b',d='yağ',t='1 yıl')),
  T('**Fren hidroliği** iki yılda bir; havadan nem çeker ve zayıflar. **Soğutma suyu** çoğu arabada dört beş yılda bir.',b=ob('cubuk',200,200,h=60,w=60,c='#8a919e',d='hidrolik',t='2 yıl'),c=ob('cubuk',310,200,h=130,w=60,c='#e58aa4',d='soğutma',t='4–5 yıl')),
  T('En pahalı unutkanlık **triger kayışı**. Motorun içindeki parçaları aynı anda döndürür. Koparsa parçalar birbirine çarpar, motor dağılır. Süresi modele göre değişir; kiminde zincir vardır, kayış yoktur.',yeni=1,a=ob('daire',170,140,w=50,c='#8a919e',t='üst',z1=16),b=ob('daire',310,140,w=34,c='#8a919e',t='alt',z1=16),l1=ob('cizgi',170,88,x2=310,y2=104,w=8,c='#1d1d22'),l2=ob('cizgi',170,192,x2=310,y2=176,w=8,c='#1d1d22'),x=ob('carpi',240,96,w=18)),
  T('İkinci el arabada “triger ne zaman değişti?” diye sor, **faturasını** iste. Fatura yoksa değişmemiş say.',yeni=1,zem=ZEMIN,k=kisi(130,c='#8a5a4a',t='sen'),b=ob('balon',150,84,t='Faturası var mı?'),s=kisi(340,c='#5a6a4a',yuz='saskin',t='satıcı'))),
 karar('Sanayide bir sabah',
  dict(z='09.15',b='Yalnız yağ değişimi için geldin. On dakika sonra usta: “Balatalar bitmiş, diskler gitmiş, **hepsi** değişecek.”',a=dict(zem=ZEMIN,a=ob('araba',120,236,s=0.8),u=kisi(300,t='usta',**USTA),b=ob('balon',300,84,t='Hepsi değişecek!'),k=kisi(410,c='#8a5a4a',t='sen')),
   o=[['Gösterir misiniz, birlikte bakalım','İyi usta sevinir. Tekerleği söktü: balata gerçekten 2 milimetre kalmış, ama disk düzgün.'],['Usta bilir, yapın gitsin','Belki haklıdır, belki değil. Görmediğin parçanın parasını ödedin.']]),
  dict(z='09.30',b='Balata değişecek. Usta iki fiyat söylüyor: **orijinal** ve onun yarısı fiyatına **yan sanayi**.',a=dict(b=dict(t='Hangisi olsun?')),
   o=[['Yan sanayinin markasını sorarım','Yan sanayi kötü demek değildir; arabaya parça veren markalar da kutusunu ayrıca satar. Markasız olan fren için risktir.'],['En ucuzu neyse o','Markasız balata toz yaptı, ötmeye başladı, altı ay sonra bitti.']]),
  dict(z='09.40',b='İşe başlamak üzere. Elini cebine atıyorsun: toplam ne tutacak?',a=dict(b=dict(t='Hallederiz abi.')),
   o=[['Parça ve işçiliği yazılı isterim','Kâğıda yazdı. Yeni bir şey çıkarsa **seni arayacak**. Bu tek cümle kavgaların çoğunu önler.'],['Çıkışta konuşuruz','Çıkışta hesap tahminin iki katıydı ve parçalar çoktan takılmıştı.']]),
  dict(z='12.00',b='İş bitti. Anahtarı uzatıyor.',a=dict(b=dict(t='Hayırlı olsun.')),
   o=[['Eski parçaları ve faturayı isterim','Eski balatayı eline aldı: incecik. Fatura hem **garantin** hem de arabayı satarken geçmişin.','son','Bilinçli müşteri'],['Teşekkür edip çıkarım','Üç ay sonra ses geri geldi. Fatura olmadığı için garanti de yoktu.','son','Bir dahaki sefere']]),
  ex='Dört cümle yeter: Gösterir misiniz? Markası ne? Yazar mısınız? Eski parçayı alabilir miyim?'),
 A('Muayene günü',
  T('Yeni özel otomobil ilk muayeneye **üç yıl** sonra, ardından **iki yılda bir** gider. Tarih ruhsatta yazar; geciken her ay için ek ücret alınır.',z=ob('cizgi',40,170,x2=440,y2=170,w=5),a=ob('daire',70,170,w=16,c=Y),a1=yazi(70,216,'yeni',16),b=ob('daire',250,170,w=16,c=OR),b1=yazi(250,216,'3. yıl',16),c=ob('daire',370,170,w=16,c=OR),c1=yazi(370,216,'5. yıl',16)),
  T('Kalanların çoğu küçük şeylerden kalır: yanmayan bir **ampul**, bitmiş lastik, geçmiş egzoz ölçümü, eksik reflektör. Hepsini evde görebilirsin.',yeni=1,zem=ZEMIN,a=ob('araba',240,236,s=1.1),h=ob('halka',362,214,w=20,c=K),y=yazi(380,176,'ampul',17,K)),
  T('Gece bir duvara yanaş: kısa far, uzun far, sinyaller, fren lambası. Duvardaki yansıma tek başına bakmana yeter.',yeni=1,g=ob('fon',240,145,z=-9,c='#2c3346'),zem=dict(ZEMIN,c='#444c60'),d=ob('kutu',430,150,w=60,h=180,c='#6d7486',cc='#6d7486',t='duvar',tc='#ffffff'),a=ob('araba',200,236,ters=1),l1=ob('daire',392,204,w=22,c='#fff2b0',o=0.7))),
 S('120 bin kilometrede bir araba. Satıcı “triger kayışı geçen yıl değişti” diyor. Hangisi seni ikna eder?',['Plaka, kilometre ve “triger seti” yazan fatura','“Genel bakım” yazan bir kredi kartı fişi','Ustanın telefonda “ben değiştirdim” demesi'],'Belgesi olmayan bakım, yapılmamış bakımdır: pazarlıkta triger parasını **düş**. Motorda kayış değil zincir varsa bunu da önce öğren.'),tag='Yap')

yaz(ID,[
 ('Bölüm 1: Tanış','Kaputun altı, yağ, gösterge ışıkları, bakım takvimi.',[kaput,yag,isik,EK.takvim]),
 ('Bölüm 2: Dur, soğu, gör','Fren, soğutma suyu, farlar.',[EK.fren,EK.sogutma,EK.far]),
 ('Bölüm 3: Yolda kaldın','Boş akü, patlak lastik, kış ve zincir.',[aku,teker,EK.kis]),
 ('Bölüm 4: Sorunu bul','Sesler, vites, sigorta kutusu, boya.',[ses,EK.vites,EK.sigorta,EK.kaporta]),
 ('Bölüm 5: Para ve pazarlık','Usta, ikinci el, bir arabanın gerçek fiyatı, sınav.',[usta,EK.ikinciel,EK.masraf,EK.sinav])],
 sub='Kaputu aç, yağı ölç, ışıkları oku. Dağdan frenleri yakmadan in, antifrizi hesapla, farları duvarda ayarla, mikronmetreyle ikinci el arabanın geçmişini ortaya çıkar.',
 review=EK.REV+[dict(k='Yağ düzeyi nasıl ölçülür?',v='Düz yerde, motor durduktan birkaç dakika sonra. Çubuğu çek, sil, geri sok, yeniden çek; MIN ile MAX arasında olmalı.'),dict(k='Kırmızı yağdanlık yandı',v='Yağ basıncı yok. Güvenli yerde dur, motoru hemen kapat.'),dict(k='Akü ışığı yolda yandı',v='Araba şarj olmuyor. Elektrik yiyenleri kapat, motoru durdurmadan servise git.'),dict(k='Takviyede son siyah maşa nereye?',v='Boş akünün eksisine değil, uzaktaki boyasız metale.'),dict(k='Bijonlar ne zaman gevşetilir?',v='Araba krikoya kalkmadan önce, teker yerdeyken.'),dict(k='Motor hararet yaptı',v='Dur, motoru kapat, en az yarım saat bekle. Sıcakken kapağı açma.'),dict(k='Dönerken tak tak sesi',v='Aks kafası. Frende ciyaklama balata, hızla artan uğultu bilya, dururken ciyaklama kayıştır.')])
