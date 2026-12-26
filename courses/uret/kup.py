from kur import *
ID='kup'
TR='#b85a00';YS='#2f7d43';GR='#6b645c'
def K(x=240,y=138,**k): return ob('kup',x,y,**dict(dict(w=36),**k))
def ks(t,a,**k): return json.dumps(dict(tohum=t,asama=a,**k),separators=(',',':'))
def Y(x,y,t,z=19,c=TR,**k): return yazi(x,y,t,z,c,**k)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def coz(h,b,**k): return dict(t='kpcoz',h=h,b=b,**k)
KAR="R B2 L' F2 U F2 B' R L F L' R'"
KOSE="R U R' U'";ARTI="F R U R' U' F'";KENAR="R U R' U R U2 R' U";YER="U R U' L' U R' U' L";YON="R' D' R D"
SAG="U R U' R' U' F' U F";SOL="U' L' U L U F U' F'"

tani=D('tani','Yirmi altı parça',8,
 A('Çözülmez sanılan oyuncak',
  T('Budapeşte, 1974. Mimarlık hocası **Ernő Rubik**, öğrencilerine uzayı anlatmak için dönen bir küp yapar. Karıştırır. Kendi icadını çözmesi **bir aydan** uzun sürer.',k=K(300,140,oy=KAR,w=34),a=kisi(90,235,c='#5a4a3a',ceket=1)),
  T('Tam **43.252.003.274.489.856.000** farklı hâli var. Her saniye birini denesen evrenin yaşı yetmez. Rastgele çevirerek kimse çözemez.',a=None,k=K(240,150,n=KAR,oy='',sal=16),y=Y(240,28,'43 kentilyon',24)),
  T('Ama doğru sırayla herkes çözer. Bu kursun sonunda **karışık bir küpü baştan sona** çözeceksin; elinde gerçek bir küp varsa onu da.',k=K(240,140,n='',oy='',sal=16),y=None)),
 A('Renk değil, parça',
  T('Herkes küpü 54 renkli kare sanır. Aslında **26 parçadır** ve parçalar üç çeşittir. Küpü çözmek, kareleri boyamak değil, **parçaları evine götürmektir**.',k=K(240,138,n=KAR,sal=10)),
  T('**Merkez**: tek renk, altı tane. İçerideki çekirdeğe vidalıdır, komşuluğu hiç değişmez. Bu yüzden yüzün rengini **merkez söyler**.',k=dict(gri='merkez')),
  T('**Kenar**: iki renk, on iki tane. Hep iki merkezin arasında durur.',k=dict(gri='kenar')),
  T('**Köşe**: üç renk, sekiz tane. Kenar asla köşe olmaz, köşe asla kenar olmaz.',k=dict(gri='kose')),
  T('Her parçanın **tek bir evi** var: renklerinin merkezlerinin buluştuğu yer. Beyaz-yeşil kenar, beyaz ile yeşil merkezin arasına aittir.',yeni=1,k=K(240,138,n="",pit=-27,hl='WG'))),
 dict(t='kpev',h='Evini bul',b='Karışık küp. Parça **yanlış yerde**, ama merkezler sana evini söyler. Oraya dokun; görünmüyorsa arkasına bak.',tur=[dict(tohum=3,p='YG'),dict(tohum=8,p='YGO'),dict(tohum=12,p='BO'),dict(tohum=21,p='WGR')],ex='Karışık bir küpe bakınca artık renk yığını değil, **evinden uzakta parçalar** görüyorsun. Bütün yöntem bunun üzerine kurulu.'),
 coz('Çevir bakalım','Bir **kareyi** parmağınla sürükle, dilimi döner. Küpün **dışından** sürüklersen bakış açın değişir. Tek hamleyle bozuldu: düzelt.',kur="R'",koc=0,ex='Gerçek küpte olduğu gibi: tut ve çevir.'),tag='Yap')

hamle=D('hamle','Hamlelerin alfabesi',8,
 A('Altı harf yeter',
  T('Bütün dünya hamleleri aynı harflerle yazar. **R** (right) sağ yüz demek: o yüze karşıdan bakıyormuş gibi **saat yönünde** çeyrek tur.',k=K(240,150,oy='R',harf=1,hx=0,hy=-118)),
  T('Kesme işareti **ters yön**: R’. İki ise **yarım tur**: R2.',yeni=1,a=K(130,150,oy="R'",harf=1,w=28,hy=-96),b=K(350,150,oy='R2',harf=1,w=28,hy=-96)),
  T('**U** üst, **F** ön. Karşılarındakiler: **D** alt, **B** arka, **L** sol. Harfler merkezlerin üstünde yazılı duracak.',yeni=1,a=K(130,150,oy='U',harf=1,w=28,hy=-96),b=K(350,150,oy='F',harf=1,w=28,hy=-96)),
  T('**y** bir hamle değil: bütün küpü elinde döndürürsün, hiçbir şey bozulmaz. Yalnız **önündeki yüz** değişir.',yeni=1,k=K(240,150,oy='y',harf=1,hy=-118))),
 coz('Üç adım geri','Küp şu sırayla bozuldu: **F, R, U’**. Geri sar.',kur="F R U'",koc=0,ex='**U, R’, F’**. Çorap ve ayakkabı gibi: son giydiğin ilk çıkar, her biri ters yönde.'),
 A('Dört hamlelik sihir',
  T('Şu dört hamleyi izle: **R U R’ U’**. Küp dağılmış gibi durur.',k=K(240,150,oy=KOSE,hy=-118)),
  T('Bir daha, bir daha… **Altıncı** kez yapınca küp kendiliğinden çözülür. Hiçbir hamle kaybolmaz; hepsi bir döngünün parçasıdır.',k=dict(oy=' '.join([KOSE]*6),hiz1=0.3)),
  T('Her turda küpün **çok azı** değişir: birkaç köşe ve kenar. Kalanı yerinde. İşte böyle kısa dizilere **algoritma** denir: şunu oynat, gerisine dokunma.',yeni=1,k=K(240,150,n=KOSE,sal=10),y=Y(240,30,'bozulan yer az',18))),
 dict(t='kpkarar',h='Hangisi geri alır?',tur=[
  dict(kur="R U",hedef='solved',q='Küpe önce **R**, sonra **U** yapıldı. Hangisi çözer?',o=[['U’ R’',"U' R'",'Son yapılan önce geri alındı.'],['R’ U’',"R' U'",'Sıra yanlış: üst katman hâlâ dönükken sağ yüzü çevirdin, başka parçalar gitti.'],['U R','U R','Sıra doğru ama yön yanlış: aynı yöne devam ettin.']]),
  dict(kur="F2 R'",hedef='solved',q='Bu kez **F2**, sonra **R’**.',o=[['R F2','R F2','Yarım turun tersi yine yarım turdur; yönü yoktur.'],['R’ F2',"R' F2",'R’ iki kez yapılmış oldu: sağ yüz yarım tur döndü.'],['F2 R','F2 R','Önce son yapılanı geri almalıydın.']])],ex='Bu düşünce bir güvence: ne yaparsan yap, **tersini ters sırayla** yapınca geri dönersin.'),
 coz('Elin alışsın','Çözük küpte **R U R’ U’** dizisini altı kez yap. Dördüncüden sonra düğmelere bakmamayı dene.',kur='',koc=0,min=24,cip=KOSE,hedef='solved',ex='Kursta en çok bu diziyi kullanacaksın. Yarışçılar bunu bir saniyenin altında yapar.'),tag='Yap')

papatya=D('papatya','Papatya',9,
 A('Nereden başlanır?',
  T('Bir yüzü bitirip ötekine geçmek işe **yaramaz**: ikinciyi yaparken birinci bozulur. Küp yüz yüz değil, **kat kat** çözülür. Alttan başlarız.',k=K(150,140,oy='',sf=ks(9,3),w=30,gri='alt',t='1. kat'),b=K(350,140,sf=ks(9,4),w=30,gri='iki',t='1 ve 2. kat')),
  T('Tutuş hep aynı: **sarı merkez yukarıda**, beyaz merkez altta. Beyazı alta kuracağız.',yeni=1,k=K(240,138,gri='merkez')),
  T('Acemiler beyaz kenarları doğrudan alta koymaya çalışır ve kaybolur. Hile: önce onları **sarının çevresine** topla. Ortası sarı, yaprakları beyaz: **papatya**.',yeni=1,k=K(240,150,sf=ks(9,1),pit=48,gri='arti'))),
 A('Beyaz yukarı baksın',
  T('Kenar **ortadaki katta** ise tek hamle yeter. İki yüze birden değer; beyazın **olmadığı** yüzü çevir, beyaz yukarı bakarak çıkar.',k=K(240,150,sf=ks(9,1),n="R'",oy='R',hy=-118,gri='arti')),
  T('Altta ve beyazı **aşağı** bakıyorsa o yüzü **iki kez** çevir.',yeni=1,k=K(240,150,sf=ks(9,1),n='F2',oy='F2',hy=-118,gri='arti',pit=20)),
  T('Beyazı **yana** bakıyorsa doğrudan çıkmaz, ters oturur. Önce yüzü bir kez çevirip orta kata al, sonra yan yüzle çıkar.',yeni=1,k=K(240,150,sf=ks(9,1),n="R' F'",oy='F R',hy=-118,gri='arti')),
  T('Yukarıdaki yer **doluysa** önce **U** ile üstü çevirip boş yaprağı oraya getir. Yoksa bir beyazı koyarken ötekini düşürürsün.',yeni=1,k=K(240,150,sf=ks(9,1),n="R' U",oy="U' R",hy=-118,gri='arti',pit=40))),
 coz('Son yaprak','Üç yaprak tamam, biri altta kaldı. Çıkarmadan önce sor: üstünde **yer var mı**?',kur='F2 D',tohum=9,asama=1,hedef='papatya',ex='Boş yaprağı önce onun üstüne getirdin ya da onu boş yaprağın altına. İkisi de olur.'),
 coz('Gerçek karışıklık','Bu küp 22 hamleyle karıştırıldı. Papatyayı baştan sen topla. Takılırsan ipucu iste: parçayı ve **nedenini** söyler.',tohum=5,hedef='papatya',ex='Papatyanın tek yolu yok; koç en kısasını söyler ama seninki de doğru.'),tag='Yap')

arti=D('arti','Beyaz artı',7,
 A('Yaprakları indir',
  T('Kenarın iki rengi var. Beyazı yukarıda; **yan rengine** bak. O renk hangi merkezin üstündeyse evi orasıdır.',k=K(240,150,sf=ks(5,1),gri='arti',pit=22)),
  T('**U** ile üstü çevir, yan renk **kendi merkeziyle** alt alta gelsin. Sonra o yüzü iki kez çevir: beyaz tam yerine, aşağı iner.',k=dict(n="F2",oy='F2',hy=-118,sf='{"kur":""}')),
  T('Dördü inince altta **beyaz artı** olur ve her kolunun yan rengi merkeziyle aynıdır. Yan renkler tutmuyorsa artı değil, **süs**tür: üst katlar oturmaz.',yeni=1,k=K(240,130,sf=ks(5,2),gri='arti',pit=-27))),
 dict(t='kpkarar',h='İnsin mi, dönsün mü?',tur=[
  dict(tohum=1,asama=1,hedef='piece:BW',q='Öndeki yaprağın yan rengine ve ön merkeze bak. Ne yaparsın?',o=[['Hemen indiririm: F2','F2','Yan renk merkezle aynıydı.'],['Önce U, sonra F2','U F2','Eşleşme hazırdı; çevirince öne başka bir yaprak geldi ve yanlış yere indi.']]),
  dict(tohum=6,asama=1,hedef='piece:BW',q='Burada ön merkezin rengini taşıyan yaprak nerede?',o=[['Sağda: önce U, sonra F2','U F2','U üstü saat yönünde çevirir: sağdaki yaprak öne gelir.'],['Önde: hemen F2','F2','Öndeki yaprağın yan rengi başkaydı. Beyaz aşağı indi ama yanlış yere oturdu.'],['Sağda: önce U’, sonra F2',"U' F2",'U’ sağdakini arkaya götürdü; öne soldaki geldi.']])],ex='Üst katı çevirmek alttakilere dokunmaz: hizalamak **bedava**.'),
 coz('Artıyı kur','Papatya hazır. Dört yaprağı evlerine indir. Başka bir yüzü öne almak için **y** var.',tohum=5,asama=1,hedef='cross',ex='Altına bakıp denetle: beyaz artı, her kolunun yanı kendi merkeziyle aynı renk.'),
 coz('Hepsi birden','Yeni bir küp, hiç yardım almadan karıştırıldı. Papatya, sonra artı.',tohum=11,hedef='cross',ex='Ustalar papatyayı atlar, artıyı doğrudan altta **en çok 8 hamlede** kurar; bunu da çözmeye başlamadan kafalarında planlarlar.'),tag='Yap')

kose=D('kose','Alt kat',9,
 A('Köşeyi asansöre bindir',
  T('Dört beyaz köşe kaldı. Üst katta **beyazlı** bir köşe bul. Öteki iki rengi evini söyler: o iki merkezin arası.',k=K(240,140,sf='{"kur":"U R U\' R\'"}',hl='GOW')),
  T('Evi **sağ önde altta** olacak biçimde küpü tut, köşeyi de **U** ile tam üstüne getir. Sonra tanıdığın dizi: **R U R’ U’**.',k=dict(oy=KOSE,hy=-112)),
  T('Bir kez yetmezse köşe yerine **ters** oturmuştur. Aynı diziyi sürdür: köşe her turda biraz döner. En çok **beş** tur.',yeni=1,k=K(240,150,sf='{"kur":"U R U\' R\' U R U\' R\' U R U\' R\'"}',oy=' '.join([KOSE]*3),hiz1=0.45,hl='',hy=-118)),
  T('Üstte beyaz köşe kalmadı ama kat bitmedi mi? Biri altta **yanlış yuvada** saklanıyor. Diziyi bir kez yap, yukarı çıksın; sonra evine götür.',yeni=1,k=K(240,150,sf='{"kur":"R U R\' U\' R U R\' U\'"}',oy=KOSE,hy=-118,pit=12))),
 coz('Bir köşe','Köşenin evi sağ önde, tam altında.',tohum=37,asama=2,hedef='piece:GOW',cip=KOSE,koc=0),
 coz('Dört köşe','Beyaz artı hazır. Sırayla: köşeyi **bul**, **üstüne getir**, dizi oturana kadar **tekrarla**.',tohum=5,asama=2,hedef='f1',cip=KOSE,ex='Dizinin ortasında artı dağılmış gibi görünür; turu **tamamlayınca** geri gelir. Yarıda bırakmamak bütün işin sırrı.'),
 dict(t='mcq',q='Köşeyi yerleştirirken R U yaptın, telefon çaldı. Döndüğünde beyaz artının bozulduğunu gördün. En kısa kurtuluş?',o=['R’ U’ ile turu tamamlarım','Beyaz artıyı baştan kurarım','R U R’ U’ dizisine baştan başlarım','Küpü çevirip başka köşeye geçerim'],a=0,sh=1,ex='Artı bozulmadı, **yolda**. R yukarı kaldırdı, R’ geri indirecek. Nerede kaldığını bilmiyorsan son yaptıklarını tersinden geri al.'),tag='Yap')

orta=D('orta','Orta kat',9,
 A('Kenarı yana sok',
  T('Alt kat bitti. Ortada dört kenar eksik. Üst katta **sarısı olmayan** bir kenar ara: sarılılar üst kata ait, onlara dokunma.',k=K(240,140,sf=ks(1,3),hl='GO')),
  T('**U** ile çevir, kenarın **yan rengi** ön merkezle birleşsin. Kenarın **üst rengi** nereye gideceğini söyler: sağdaki merkezle mi aynı, soldakiyle mi?',k=dict(yaw=20)),
  T('Sağa gidecekse önce **kaçır**: U ile soldan uzaklaşır. Sonra sağ köşeyi yukarı al, kenarla **buluştur**, ikisini birlikte yerine indir.',yeni=1,k=K(240,150,sf=ks(1,3),oy=SAG,hl='GO',hy=-118,hiz1=0.9)),
  T('Sola gidiş bunun **aynadaki** hâli. Ezberlemen gereken iki dizi değil, tek hareket: kaçır, köşeyi kaldır, buluştur, indir.',yeni=1,k=K(240,150,sf=ks(4,3),oy=SOL,hl='BR',hy=-118,hiz1=0.9))),
 dict(t='kpkarar',h='Sağa mı, sola mı?',tur=[
  dict(tohum=23,asama=3,hl='BO',hedef='piece:BO',q='İşaretli kenarın yan rengi ön merkezle aynı. **Üst rengine** bak.',o=[['Sağa giden dizi',SAG,'Üst rengi sağdaki merkezle aynıydı.'],['Sola giden dizi',SOL,'Kenar yanlış yuvaya oturdu; üst rengi soldaki merkezle aynı değildi.']]),
  dict(tohum=15,asama=3,hl='GR',hedef='piece:GR',q='Şimdi?',o=[['Sola giden dizi',SOL,'Doğru yuva.'],['Sağa giden dizi',SAG,'Kenar sağa gitti ama evi soldaydı.']]),
  dict(tohum=20,asama=3,hl='GR',hedef='piece:GR',q='Bir de bu.',o=[['Sağa giden dizi',SAG,'Evet.'],['Sola giden dizi',SOL,'Üst rengi sağdaki merkezle aynıydı.'],['Önce U ile çevirir, sonra sağa','U '+SAG,'Yan renk zaten ön merkezdeydi. Çevirince eşleşme bozuldu.']])]),
 coz('Dört kenar','Alt kat tamam. Kenarı **eşle**, yönünü **oku**, diziyi yap. Dizileri ezberlemeye çalışma; ipucu düğmesi ne zaman istersen yazar.',tohum=8,asama=3,hedef='f2',ex='Üstteki kenarların hepsi sarılıysa aranan kenar ortada **ters** oturmuştur: herhangi bir dizi onu yukarı çıkarır.'),tag='Yap')

sari=D('sari','Sarı artı',7,
 A('Üç şekil, bir dizi',
  T('İki kat bitti. Üst yüze yukarıdan bak, **yalnız kenarlara**. Köşelerdeki sarıları görmezden gel.',k=K(240,150,sf=ks(7,4),pit=62,gri='ust')),
  T('Üç şekilden biri çıkar: **nokta**, **L** ya da **çizgi**. Şanslıysan artı hazırdır.',yeni=1,a=K(90,140,sf=ks(33,4),pit=62,yaw=0,w=24,gri='ust',t='nokta',ty=70),b=K(240,140,sf=ks(1,4),pit=62,yaw=0,w=24,gri='ust',t='L',ty=70),c=K(390,140,sf=ks(3,4),pit=62,yaw=0,w=24,gri='ust',t='çizgi',ty=70)),
  T('Üçüne de aynı dizi: **F, R U R’ U’, F’**. Ortadaki dört hamleyi tanıdın mı? Öndeki yüz bir kapı: aç, bildiğin işi yap, kapat.',yeni=1,k=K(240,150,sf=ks(3,4),oy=ARTI,hy=-118,pit=40,gri='ust')),
  T('Tutuş önemli. **Çizgi** soldan sağa yatsın: bir kez. **L**’nin kolları **arkaya ve sola** baksın: iki kez.',yeni=1,b=K(130,140,sf=ks(1,4),pit=62,yaw=0,w=30,gri='ust',t='kollar arka ve sol',ty=86),c=K(350,140,sf=ks(3,4),pit=62,yaw=0,w=30,gri='ust',t='yatık çizgi',ty=86))),
 dict(t='kpkarar',h='Şekli oku, tut, yap',tur=[
  dict(tohum=7,asama=4,hedef='ycross',q='Üst yüzde hangi şekil var, dizi nasıl uygulanır?',o=[['Çizgi, ama dik: önce U, sonra bir kez','U '+ARTI,'Yatırdın, sonra tek seferde artı oldu.'],['Çizgi: hemen bir kez',ARTI,'Çizgi önden arkaya uzanıyordu. Dizi onu artı yapmadı.'],['L: iki kez',f'{ARTI} {ARTI}','L değil, düz bir çizgiydi.']]),
  dict(tohum=4,asama=4,hedef='ycross',q='Ya bunda?',o=[['L ters duruyor: önce U2, sonra iki kez',f'U2 {ARTI} {ARTI}','Kollar arkaya ve sola geldi: L, çizgi, artı.'],['L: hemen iki kez',f'{ARTI} {ARTI}','Kollar öne ve sağa bakıyordu; dizi başka bir şekle götürdü.'],['L: önce U2, sonra bir kez',f'U2 {ARTI}','Bir kez L’yi **çizgi** yapar. Bir tur daha gerekiyordu.']])]),
 coz('Noktadan artıya','En uzun hâli: üstte yalnız merkez sarı. Şekil her turda değişecek, **her seferinde yeniden bak**.',tohum=33,asama=4,hedef='ycross',cip=ARTI),tag='Yap')

kenar=D('kenar','Sarı kenarlar',7,
 A('Artının yan renkleri',
  T('Sarı artı tamam ama kollarının **yan renkleri** merkezlerle tutmuyor olabilir. Beyaz artıdaki aynı mesele.',k=K(240,140,sf=ks(3,5),pit=22)),
  T('**U** ile çevirirken say: her duruşta kaç kenar kendi merkezine uyuyor? En iyi duruşta ya **ikisi** uyar ya **dördü**.',k=dict(oy='U U U U',hiz1=1.4,hy=-112)),
  T('Uyan ikisini **arkaya ve sağa** al. Dizi öndekiyle soldakini değiştirir: **R U R’ U R U2 R’ U**.',yeni=1,k=K(240,150,sf=ks(3,5),n="U' y'",oy=KENAR,hy=-118,hiz1=0.7)),
  T('Uyan ikisi **karşılıklıysa** nasıl tutarsan tut: bir kez yap, sonra uyanlar yan yana gelir.',yeni=1,k=K(240,150,sf=ks(4,5),oy=KENAR,hy=-118,hiz1=0.7))),
 dict(t='kpkarar',h='Uyanlar nerede?',tur=[
  dict(tohum=9,asama=5,kur="U'",hedef='yedges',q='Üst kat çevrildi, iki kenar merkezine uyuyor. **Arkasına da bak.** Diziden önce ne yaparsın?',o=[['Küpü y’ ile döndürürüm: uyanlar arkaya ve sağa gelsin',f"y' {KENAR}",'Uyanlar korundu, öteki ikisi yer değiştirdi.'],['Hiçbir şey, tutuş uygun',KENAR,'Uyanlardan biri öndeydi ya da soldaydı; dizi onu yerinden etti.'],['Küpü y2 ile döndürürüm',f'y2 {KENAR}','Uyanlar arka ve sağda değildi.']])]),
 coz('Dört yan renk','Uyanları **bul**, arkaya ve sağa **al**, diziyi yap.',tohum=6,asama=5,hedef='yedges',cip=KENAR),
 coz('Karşılıklı durum','Bu kez uyan iki kenar karşı karşıya.',tohum=2,asama=5,hedef='yedges',cip=KENAR),tag='Yap')

koseyer=D('koseyer','Köşe yerleri',7,
 A('Önce yer, sonra yön',
  T('Geriye dört köşe kaldı. İki ayrı iş var: önce **yerine** götür, sonra **yönünü** düzelt. İkisini karıştırmak acemilerin en sık hatası.',k=K(240,140,sf=ks(4,6),gri='',w=36)),
  T('Bu köşe **doğru yerde** mi? Renklerin **nereye baktığına** değil, **hangi renkler** olduğuna bak: üç rengi de çevresindeki üç merkezde varsa yerindedir.',yeni=1,k=K(240,140,sf=ks(4,6),n='',hl='GOY')),
  T('Yerinde olanı **sağ öne** al. Dizi ona dokunmaz, öteki **üçünü** sırayla kaydırır: **U R U’ L’, U R’ U’ L**. İki el nöbetleşe çalışır.',yeni=1,k=K(240,150,sf=ks(4,6),n="y'",oy=YER,hy=-118,hiz1=0.75)),
  T('Hepsi yerine gelmediyse bir kez daha. **Hiçbiri** yerinde değilse de aynı dizi: bir turdan sonra biri mutlaka oturur.',k=dict(oy='',n=''))),
 coz('Üç köşe','Yerinde olan köşeyi bul, sağ öne al.',tohum=4,asama=6,hedef='ycornpos',cip=YER),
 coz('Hiçbiri yerinde değil','Dört köşe de yabancı.',tohum=1,asama=6,hedef='ycornpos',cip=YER,ex='Tek bir köşenin yanlış yerde olduğunu görürsen sayımda hata var: köşeler hep **üçerli** ya da dörtlü yer değiştirir.'),tag='Yap')

cevir=D('cevir','Son köşeler',8,
 A('Küp dağılacak, korkma',
  T('Her parça evinde, yalnız bazı köşeler **dönük**. Son dizi dört hamle: **R’ D’ R D**.',k=K(240,150,sf=ks(4,7),n='U',oy=YON,hy=-118)),
  T('Dönük köşeyi sağ öne al, sarısı **yukarı** bakana kadar tekrarla: **iki** ya da **dört** tur. Bu sırada alt kat dağılır.',k=dict(oy=' '.join([YON]*2),hiz1=0.6)),
  T('Şimdi can alıcı yer: küpü **döndürme**. Yalnız **U** ile sıradaki dönük köşeyi sağ öne getir ve aynısını yap. Son köşede her şey yerine **oturur**.',yeni=1,k=K(240,150,sf=ks(4,7),n='U '+' '.join([YON]*2),oy="U "+' '.join([YON]*4)+' U2',hiz1=0.38,hy=-118)),
  T('Neden? Altı tur başa döndürüyordu. Köşelerin turları toplamı hep **altının katı** çıkar; alt kat da o an geri gelir.',yeni=1,k=kt(240,120,'2 tur + 4 tur = 6 tur',300,76,'#d9f0dd',z1=26),y=Y(240,215,'alt kat geri geldi',20,YS))),
 S('İlk köşenin sarısı yukarı baktı ama alt kat darmadağın. Sırada ne var?',['U ile öteki dönük köşeyi sağ öne getiririm','Alt katı düzeltir, sonra devam ederim','Küpü döndürüp öteki köşeyi sağ öne alırım','Sarı yine de aynı köşede diziyi altıya tamamlarım'],'Kursu bırakanların çoğu **burada** bırakır: alt kat bozuldu sanıp düzeltmeye kalkarlar. Küpü döndürmek de olmaz; dizi bu kez başka bir alt köşeyi bozar.'),
 coz('Bitir şunu','Her parça evinde. Dönük köşeleri düzelt.',tohum=4,asama=7,cip=YON,ex='Bir küp çözdün.'),
 coz('Dört köşe de dönük','Aynı iş, daha uzun yol. Sabırla say.',tohum=5,asama=7,cip=YON),tag='Yap')

son=D('son','Baştan sona',15,
 A('Sekiz durak',
  T('Papatya, beyaz artı, alt kat, orta kat, sarı artı, sarı kenarlar, köşe yerleri, köşe yönleri. Her durak bir öncekini **korur**.',**{f'k{i}':K(68+(i%4)*115,80+(i//4)*130,sf=ks(5,i+1) if i<7 else '{"kur":""}',w=17,pit=[40,-27,-20,20,35,27,27,27][i],t=['papatya','beyaz artı','alt kat','orta kat','sarı artı','sarı kenarlar','köşe yerleri','bitti'][i],ty=56) for i in range(8)}),
  T('Takılırsan tek soru sor: **hangi duraktayım?** Küpe bak, bitmiş katları say; sıradaki iş kendiliğinden belli olur.',yeni=1,k=K(240,140,sf=ks(5,4),sal=14))),
 coz('Karışık küp','22 hamleyle karıştırılmış, hiçbir hazırlık yok. Üstteki çubuk hangi durakta olduğunu gösterir. İlk çözüm uzun sürer; **acelen yok**.',tohum=77,sure=1,ex='Karışık bir küpü baştan sona çözdün. Dünyada küpü olanların çoğu bunu hiç yapamadı.'),
 dict(t='kpcoz',h='Kendi küpün',b='Koç şimdi **senin** küpünü biliyor. İpucu iste, hamleyi elindeki küpte yap, ekranda da **Göster**e bas.',serbest=1,ex='Evde çözülmemiş duran her küp için geri dönebilirsin.'),tag='Yap')

neden=D('neden','Merak edilenler',7,
 A('Sökülüp takılan küp',
  T('Bir küpü söküp parçaları **rastgele** taksan, çözülebilme ihtimali **12’de 1**. Tek bir köşeyi elle çevirsen bile bir daha hiçbir hamle onu düzeltemez.',**{f'k{i}':K(75+(i%6)*66,95+(i//6)*85,n=KAR if i else '',w=11) for i in range(12)}),
  T('Bu yüzden iki tane küp aldıysan ve biri bir türlü bitmiyorsa suç sende olmayabilir. **Bir köşesi dönük** kalıyorsa sökülüp yanlış takılmıştır.',yeni=1,k=K(240,140,n='',sal=14),y=Y(240,268,'son köşede tek dönük = takma hatası',17))),
 A('En fazla kaç hamle?',
  T('En berbat karışıklık bile **20 hamlede** çözülür. Buna “Tanrı’nın sayısı” denir. 2010’da bilgisayarlarla, bütün hâller taranarak kanıtlandı.',k=yazi(240,170,'20',120,TR)),
  T('Bizim yöntemimiz yaklaşık **170** hamle sürer. Daha uzun ama akılda **yedi kısa dizi** yetiyor. Kısa çözüm bulmak için insan beyni değil, işlemci gerekir.',k=None,a=ob('cubuk',160,225,h=20,w=80,c='#7ab08a',d='20',t='bilgisayar'),b=ob('cubuk',320,225,h=165,w=80,c='#e0b060',d='~170',t='bizim yöntem')),
  T('Yarışçılar ortada durur: köşe ile kenarı **birlikte** yerleştirir, son kat için onlarca dizi ezberler. Yaklaşık **55** hamle. En iyiler dört saniyenin altına indi.',b=dict(d='~170',x=390),c=ob('cubuk',275,225,h=54,w=80,c='#7db4d6',d='~55',t='yarışçı'),a=dict(x=110))),
 A('Hızlanmak istersen',
  T('İlk hızlanma parmakta değil **gözde**. Eller bir diziyi yaparken göz sıradaki parçayı arar. Yavaş ama **durmadan** çevirmek, hızlı çevirip durmaktan çabuktur.',k=K(240,140,oy=KOSE+" y "+KOSE,hiz1=0.5,hy=-112)),
  T('Sonra orta kat: köşeyle kenarı üstte **eşleştirip** birlikte sokmak. Bu, iki kat işini teke indirir. Adı **F2L**; ezber değil, bildiğin “buluştur ve indir” fikri.',yeni=1,k=K(240,150,n="R U' R'",oy="R U R'",hy=-118,hl='GO GOW')),
  T('Başka küpler de aynı düşünceyle çözülür. **2 × 2** yalnız köşelerden oluşur: köşe derslerin yeter. **4 × 4**’te merkezler sabit değildir; önce onları toplar, kenarları eşler, sonra bildiğin gibi bitirirsin.')),
 coz('Saatle yarış','Yeni bir karışık küp. İpucu istemeden dene, süren sonda yazacak. Kendi süreni geçmek için bu adıma istediğin zaman dön.',tohum=2026,sure=1,ex='İlk çözümler 5–15 dakika sürer. Diziler ele yerleşince 2 dakikanın altına inmek yalnız **tekrar** işidir.'),tag='Yap')

yaz(ID,[('Küpü tanı','Parçalar ve hamlelerin dili',[tani,hamle]),('Alt kat','Papatya, beyaz artı, köşeler',[papatya,arti,kose]),('Orta kat','Kenarı yana sokmak',[orta]),('Üst kat','Sarı artıdan son köşeye',[sari,kenar,koseyer,cevir]),('Baştan sona','Karışık küp, kendi küpün, hız',[son,neden])],
 sub='Parmağınla çevirdiğin bir küp, gerçek karışıklıklar ve nedenini söyleyen bir koç. Kat kat ilerleyip baştan sona çözüyorsun; sonra elindeki küpün renklerini gir, onu da çözün.',
 review=[dict(k='Merkezler',v='Yerinden oynamaz; yüzün rengini merkez söyler. Bir parçanın evi, renklerinin merkezlerinin buluştuğu yerdir.'),dict(k='Hamle dili',v='R sağ, L sol, U üst, D alt, F ön, B arka: karşıdan bakıp saat yönünde. R’ ters, R2 yarım tur. y küpün tamamı.'),dict(k='Papatya ve artı',v='Beyaz kenarları sarının çevresine topla. Yan rengi merkeziyle eşle, o yüzü iki kez çevir.'),dict(k='Alt kat',v='Beyaz köşeyi evinin üstüne getir; R U R’ U’, oturana kadar.'),dict(k='Orta kat',v='Sağa: U R U’ R’ U’ F’ U F. Sola: U’ L’ U L U F U’ F’. Üst renk yönü söyler.'),dict(k='Sarı artı',v='F R U R’ U’ F’. Yatık çizgi bir kez; kolları arka ve solda L iki kez.'),dict(k='Sarı kenarlar',v='Uyan ikisi arkada ve sağda: R U R’ U R U2 R’ U.'),dict(k='Köşeler',v='Yer: U R U’ L’ U R’ U’ L. Yön: R’ D’ R D, sarı yukarı bakana kadar; sonra yalnız U ile sıradaki.')])
