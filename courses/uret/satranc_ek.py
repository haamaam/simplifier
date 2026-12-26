"""Satranç kursunun 27 Aralık 2026'da eklenen on bir dersi (satranc.py içinden okunur)."""
def dersler(k):
  D,A,T,S,ob,tt,cq,ch=[k[n] for n in('D','A','T','S','ob','tt','cq','ch')]
  def B(bicim,h,*b,**q): return dict(t='anlat',h=h,bicim=bicim,beats=list(b),**q)
  def K(t,i,b,fen,**q): return dict(t=t,i=i,b=b,yeni=1,a=dict(t=tt(fen,**q)))   # card with its own board
  def P(t,b,g,i=None):
    r=dict(t=t,b=b,g='sat-'+g)
    if i:r['i']=i
    return r
  def X(t,b,**q): return dict(t=t,b=b,a=dict(t=q))   # next beat on the same board
  def soh(h,kisi,ne,*d): return dict(t='sohbet',h=h,kisi=kisi,ne=ne,d=[dict(m=[q[0]],o=[list(o) for o in q[1:]]) for q in d])
  O={}
  O['yazi']=D('yazi','Oyunu okumak',9,
   B('adim','En kısa oyun: iki hamlede mat',
    dict(t='1. f3',b='Satranç yazısında önce **hamle numarası**, sonra beyazın hamlesi gelir. Beyaz f piyonunu bir kare sürdü. Kötü başlangıç: kendi şahının önünü açtı.',a=dict(t=tt('rnbqkbnr/pppppppp/8/8/8/5P2/PPPPP1PP/RNBQKBNR',ok='f2f3',hl='f3'))),
    X('1… e5','Üç nokta “sıra **siyahta**” demek. Siyah ortaya bir piyon koydu, vezirinin çaprazını da açtı.',n='rnbqkbnr/pppp1ppp/8/4p3/8/5P2/PPPPP1PP/RNBQKBNR w - - 0 1',ok='e7e5',hl='e5'),
    X('2. g4','Beyaz bir piyon daha sürdü. Şimdi h4’ten e1’e giden çapraz **bomboş**.',n='rnbqkbnr/pppp1ppp/8/4p3/6P1/5P2/PPPPP2P/RNBQKBNR w - - 0 1',ok='g2g4',hl='h4 g3 f2 e1'),
    X('2… Vh4#','V vezir, h4 gittiği kare, **#** mat. Şahın kaçacağı, araya koyacağı ya da alacağı bir şey yok. Adı **aptal matı**; satrançta bundan kısa oyun olmaz.',n='rnb1kbnr/pppp1ppp/8/4p3/6Pq/5P2/PPPPP2P/RNBQKBNR w - - 0 1',ok='d8h4',hl='',kot='e1')),
   B('kartlar','İşaretler',
    K('Alma: x','Axe5','**x** “alır” demek. Axe5: at e5’teki taşı aldı. Piyon alıyorsa geldiği sütun yazılır: **exd5**.','rnbqkbnr/pppp1ppp/8/4N3/4P3/8/PPPP1PPP/RNBQKB1R',ok='f3e5'),
    K('Şah: +','Fb5+','Hamlenin sonunda **+** varsa şah çekilmiştir. İngilizcesi “check”.','rnbqkbnr/ppp2ppp/8/1B1pp3/4P3/8/PPPP1PPP/RNBQK1NR',ok='b5e8',kot='e8'),
    K('Rok: O-O','kısa ve uzun','Şah kanadına kısa rok **O-O**, vezir kanadına uzun rok **O-O-O**. Hangi karelere gidildiği yazılmaz, çünkü hep aynıdır.','8/8/8/8/8/8/5PPP/5RK1',ok='e1g1 h1f1'),
    K('Terfi: =V','e8=V','Piyon son sıraya vardı ve vezir oldu. Çok seyrek de olsa **=A** görürsün: at, vezirin veremeyeceği bir çatalı verir.','4Q3/8/8/8/8/8/8/8',hl='e8'),
    K('Yorum: ! ve ?','Vxh7!?','Oyunu anlatan kişi ekler. **!** güzel, **?** kötü, **??** büyük hata, **!?** ilginç. Hamlenin parçası değildir.','r4rk1/5ppp/8/8/8/3B4/2Q2PPP/6K1',ok='c2h7'),
    K('İki at aynı yere','Abd2','İki at da d2’ye gidebiliyorsa hangisi olduğu belirtilir. **Abd2**: b sütunundaki at.','8/8/8/8/8/5N2/8/1N6',ok='b1d2 f3d2',hl='d2'),b='Altı işaret. Bunları bilen, dört yüz yıllık oyunları da okur.'),
   ch('Yazıdan oyna','Kitapta şu yazıyor: **1. e4 e5 2. Af3 Ac6 3. Fc4**. Beyazın hamlelerini sen yap; siyah kendi oynar.','rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1','line',['e2e4','e7e5','g1f3','b8c6','f1c4'],'İtalyan açılışını okuyarak kurdun. Bir gazete köşesindeki oyunu da böyle oynatabilirsin.',hint='Harfsiz hamle piyonundur. A at, F fil.'),
   cq('r1bqkb1r/ppp2ppp/2n2n2/3pp1N1/2B1P3/8/PPPP1PPP/RNBQK2R w KQkq - 0 5','Sıra beyazda. Yazıda “5. exd5” var. Hangi hamle?',['e4’teki piyon d5’teki piyonu alıyor','e5’teki piyon d5’e yürüyor','d5’teki piyon e4’ü alıyor'],'Küçük harf **e** piyonun geldiği sütun, x alma, d5 varılan kare.'),
   cq('6k1/5ppp/8/8/8/8/5PPP/R5K1 w - - 0 1','Kitap “1. Ka8#” diyor. Ne oldu?',['Kale a8’e gitti ve mat','Kale a8’e gitti, oyun sürüyor','Şah a8’e gitti ve mat'],'**K** kale, **Ş** şah. **#** oyunun bittiğini söyler; + olsaydı sürerdi.'),tag='Öğren')

  O['evin']=D('evin','Rakip ne istiyor?',9,
   A('Her hamleden önce üç soru',
    T('Yeni başlayanın kaybettiği oyunların çoğunda rakibin planı yoktur; **görülmeyen tek bir tehdit** vardır. Eline taş almadan önce rakibin son hamlesine bak.',t=tt('r1bqk1nr/pppp1ppp/2n5/2b1p3/2B1P3/2N5/PPPP1PPP/R1BQK1NR',hl='c5')),
    T('**Bir: o taş şimdi nereye vuruyor?** Fil c5’e geldi. Çizgisini sonuna kadar izle: d4, e3, **f2**. Şahının yanındaki zayıf kare.',t=dict(hl='c5',ok='c5f2')),
    T('**İki: arkasında ne açıldı?** e7’deki piyon ilerleyince siyah vezirin önü açılmıştı. Bir hamlede **h4**’e çıkabilir.',t=dict(hl='',ok='d8h4 c5f2')),
    T('**Üç: bir hamle daha yapsa ne alır?** Vezir h4, sonra f2’de mat. Bunu gördüysen önlemek kolay: at f3’e çıkar, hem oyuna girer hem h4’ü **kapatır**.',t=dict(n='r1bqk1nr/pppp1ppp/2n5/2b1p3/2B1P3/2N2N2/PPPP1PPP/R1BQK2R b KQkq - 0 1',hl='f3',ok='f3h4'))),
   cq('r1bqk2r/pppp1ppp/2n5/2b1p3/2B1P1n1/2NP1N2/PPP2PPP/R1BQ1RK1 w kq - 6 6','Siyah at az önce g4’e geldi. Fil de c5’te. İkisi birlikte hangi kareye bakıyor?',['f2','h2','e5'],'At g4’ten f2, h2 ve e3’e; fil c5’ten f2’ye bakar. **İkisinin ortak** karesi f2. Kalen ve şahın koruyor, ama artık bunu biliyorsun.',hl=['g4','c5']),
   dict(t='chtara',h='Evini tara',b='Bu kez **kendi** beyaz taşlarına bak. Vurulan ve kimsenin korumadığı her taşa dokun.',kim='w',evim=1,tur=['rnbqkb1r/pppp1ppp/5n2/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - 2 3','rnb1k1nr/2p2p1p/p3p3/1pbpP1p1/3N3q/5Q2/PPPP1PPP/RNB1KB1R w KQkq - 0 1','r1b1q1nr/pp1p1k2/n1N2pp1/7p/1P5P/2PQ2b1/P3PPPR/1RB1KB2 w - - 0 1']),
   ch('Tehdidi durdur','Sen beyazsın. Siyah vezir ile fil **f2**’ye bakıyor: sıradaki hamle mat. Tehdidi kaldır.','r1b1k1nr/pppp1ppp/2n5/2b1p3/2B1P2q/2N5/PPPP1PPP/R1BQK1NR w KQkq - 0 1','line',['d1e2'],'Vezir e2’den f2’yi korudu. **Vf3** ve **Ah3** de olurdu. At f3’e gitseydi yetmezdi: siyah vezir f2’yi yine alırdı.',alt={'0':['d1f3','g2g3','g1h3']},hint='f2’yi bir taş daha korusun ya da veziri kov.'),
   dict(t='chgame',h='Uyarı almadan oyna',b='Rakip orta güçte. Hedefin kazanmak değil: **on beş hamle** boyunca koçu konuşturma. Her hamleden önce üç soruyu sor.',sev=2,seed=33,ex='Koç kaç kez durdurdu? Bir sonraki oyunda o sayıyı düşür; kazanmak arkasından gelir.'),tag='Yap')

  O['desen']=D('desen','Sekiz mat deseni',10,
   B('kartlar','Ezbere bilinecek sekiz resim',
    K('Arka sıra','kale ya da vezir','Şahın önü **kendi piyonlarıyla** kapalı. Önlemi: bir piyonu bir kare sürmek.','R5k1/5ppp/8/8/8/8/5PPP/6K1',hl='a8',kot='g8'),
    K('Merdiven','iki kale','Biri bir sırayı keser, öteki yanındakinden vurur. Şahın yardımına **gerek yok**.','4k2R/6R1/8/8/8/8/8/6K1',hl='h8 g7',kot='e8'),
    K('Destekli vezir','vezir ve bir yardımcı','Vezir şahın burnunun dibinde; ama arkasında onu koruyan bir piyon var. **Alınamaz**.','6k1/6Q1/5P2/8/8/8/8/6K1',hl='g7 f6',kot='g8'),
    K('Boğulmuş mat','yalnız at','Şah **kendi taşlarının** arasında sıkışmış, at üstlerinden atlıyor.','6rk/5Npp/8/8/8/8/6PP/7K',hl='f7',kot='h8'),
    K('Arap matı','kale ve at','Bin yıllık yazmalarda da var. At hem kaleyi koruyor hem **kaçış karesini** kapatıyor.','7k/7R/5N2/8/8/8/8/6K1',hl='h7 f6',kot='h8'),
    K('Anastasia','kale ve at','At e7’den iki kareyi kapatır, kale **kenar sütundan** vurur. Adını bir romandan aldı.','5r2/4Nppk/8/8/8/7R/5PPP/6K1',hl='h3 e7',kot='h7'),
    K('Apolet','yalnız vezir','Şahın iki yanında kendi kaleleri duruyor, omuzdaki **apolet** gibi.','3rkr2/8/4Q3/8/8/8/5PPP/6K1',hl='e6',kot='e8'),
    K('Çift şah','iki taş birden','Fil g5’e çekilince hem o hem arkasındaki kale şah çekti. Araya koymak ya da almak yetmez; şah **kaçmak** zorunda. Mat bir hamle sonra gelir.','rnbk1b1r/pp3ppp/2p5/4q1B1/4n3/8/PPP2PPP/2KR1BNR',hl='g5 d1',ok='g5d8 d1d8',kot='d8'),b='Usta mat ararken hesaptan önce bu resimlerden birini **arar**. Kartı aç, kırmızı karedeki şaha bak.'),
   ch('Hangi resim?','Tek hamlede mat. At hazır bekliyor.','7k/R7/5N2/8/8/8/8/6K1 w - - 0 1','mate',['a7h7'],'**Arap matı.** At h7’yi koruyor, g8’i kapatıyor.',hint='Kale şahın dibine gelirse kim korur?'),
   ch('Hangi resim? 2','Tek hamlede mat. Şah kenar sütunda.','5r2/4Nppk/8/8/8/3R4/5PPP/6K1 w - - 0 1','mate',['d3h3'],'**Anastasia.** At g8 ve g6’yı, piyon g7’yi, kale bütün h sütununu kapattı.',hint='h sütunu bomboş.'),
   ch('Hangi resim? 3','Tek hamlede mat. Şahın iki omzunda kale.','3rkr2/8/8/8/8/1Q6/5PPP/6K1 w - - 0 1','mate',['b3e6'],'**Apolet.** Vezir d7, e7 ve f7’yi birden tuttu; d8 ve f8 zaten dolu.',hint='Şaha iki kare uzaktan, karşıdan bak.'),
   ch('Veziri ver, atla bitir','**İki hamlede** mat. İlk hamle vezir kaybettirir.','5r1k/6pp/7N/8/8/1Q6/6PP/7K w - - 0 1','mate',['b3g8','f8g8','h6f7'],'Vezir g8’e gitti; şah onu alamadı, çünkü at koruyordu. Kale alınca şah **kendi kalesiyle** boğuldu.',n=2,hint='Siyah kaleyi şahın yanına çek.'),
   ch('Viyana, 1910','Richard Réti, Savielly Tartakower’a karşı. **Üç hamlede** mat: önce vezirini ver, sonra iki taşla birden şah çek.','rnb1kb1r/pp3ppp/2p5/4q3/4n3/3Q4/PPPB1PPP/2KR1BNR w kq - 0 9','line',['d3d8','e8d8','d2g5','d8c7','g5d8'],'Şah e8’e kaçsaydı kale d8’de mat ederdi. **Çift şah** olduğu için siyahın bir sürü taşı seyirci kaldı.',hint='Şahı d sütununa çek; kale orada bekliyor.'),tag='Yap')

  O['sonu']=D('sonu','Oyun sonunun üç anahtarı',10,
   A('Karşı karşıya: opozisyon',
    T('Tahtada az taş kaldı. Senin bir piyonun var, rakibin yalnız şahı. Kazanır mısın? Cevap piyonda değil, **şahların duruşunda**.',t=tt('8/8/4k3/8/4K3/4P3/8/8',hl='e4 e6')),
    T('Şahlar arada bir kareyle yüz yüze. Kimin sırası gelirse o **yol vermek** zorunda, çünkü yan yana duramazlar. Sırası gelmeyen üstündür. Bu duruşun adı **opozisyon**.',t=dict(ok='e6d6 e6f6',hl='e4 e6')),
    T('Siyah oynuyorsa çekilir, beyaz şah **öne geçer**, piyon arkasından yürür: kazanç. Beyaz oynuyorsa kendisi çekilir: berabere.',t=dict(n='8/8/3k4/5K2/8/4P3/8/8 w - - 0 1',ok='e4f5',hl='f5'))),
   cq('8/8/4k3/8/3K4/3P4/8/8 w - - 0 1','Beyaz şahını e4’e getirirse sıra siyaha geçer. Neden iyi hamle?',['Şahlar yüz yüze gelir ve siyah yol verir','Piyon hemen vezir çıkar','Siyah şah köşeye hapsolur'],'Karşısına geçtin ve **sıra onda**: çekilmek zorunda. Hangi yana kaçarsa sen öbür yandan ilerlersin.',hl=['e4','e6']),
   dict(t='chgame',h='Piyonu götür',b='Rakip güçlü ve bütün işi piyonunu durdurmak. **Şahı önden** yürüt, piyonu en son oynat. Vezir çıkarsan kazandın.',fen='8/8/4k3/8/8/4K3/4P3/8 w - - 0 1',hedef='terfi',sev=3,seed=5,koc=0,ex='Şah önde, piyon arkada. Fazladan bir piyon hamlesi sakladıysan opozisyonu istediğin an **geri alırsın**.'),
   A('Kale sonları',
    T('Usta oyunlarında en çok görülen son: kale ve piyonlar. İlk kural: kaleni geçer piyonun **arkasına** koy. Piyon ilerledikçe kalenin alanı büyür.',t=tt('8/8/1k6/P7/8/8/6K1/R7',ok='a1a5',hl='a1')),
    T('Kale **önde** durursa tersi olur: piyon ilerledikçe kale sıkışır, sonunda kıpırdayamaz.',t=dict(n='R7/P7/1k6/8/8/8/6K1/8 w - - 0 1',ok='',hl='',kot='a8')),
    T('**Köprü.** Şahın piyonunun önünde, siyah kale durmadan şah çekiyor. Kaleni **dördüncü sıraya** getir: şahın aşağı inince kalen araya girer, şahlar biter.',t=dict(n='1K6/1P2k3/8/8/3R4/8/8/r7 b - - 0 1',ok='d1d4',hl='a4 b4 c4 d4',kot='')),
    T('**Baraj.** Savunan sensen kaleni **altıncı sırada** beklet, rakip şahı geçirmez. Piyon altıncı sıraya basınca kaleni en arkaya indir ve arkadan şah çek. Berabere.',t=dict(n='3k4/7R/r7/3KP3/8/8/8/8 w - - 0 1',ok='',hl='a6 b6 c6 d6 e6 f6 g6 h6'))),
   cq('8/8/1k6/8/P7/8/6K1/7R w - - 0 1','Beyazın a4’te geçer piyonu var. Kaleyi nereye götürürsün?',['a1: piyonun arkasına','h4: piyonu yandan korumaya','h6: şah çekmeye'],'Arkadan iter. Piyon a5, a6, a7 diye ilerledikçe kale **daha çok** kareye bakar.'),
   cq('3k4/7R/r7/3KP3/8/8/8/8 b - - 0 1','Siyahsın ve bir piyon gerisin. Beyaz şah altıncı sıraya çıkmak istiyor. Ne yaparsın?',['Kaleyi 6. sırada bekletirim','Hemen arkadan şah çekerim','Şahımı köşeye götürürüm'],'**Baraj**: kale 6. sıradayken şah geçemez. Piyon e6’ya basarsa şahın saklanacak yeri kalmaz; o zaman arkaya inip şah çekersin.'),
   dict(t='chgame',h='Öndesin: bitir',b='Bir **kale** öndesin. Yöntem: taşları değiş, piyonları değiştirme; sonra bir piyonu vezir yap.',fen='4k3/pp3ppp/2n5/8/8/2N5/PP3PPP/R3K3 w Q - 0 1',sev=2,seed=13,ex='Önde olan **taş** değiştirir, geride olan **piyon** değiştirir. Taş azaldıkça fazlan büyür.'),tag='Yap')

  O['tak2']=D('tak2','Taktik II: savunmayı boz',10,
   A('Savunan taşa saldır',
    T('Bir taş korunuyorsa almak kâr etmez. O zaman soruyu değiştir: onu **kim** koruyor? Savunanı ortadan kaldır, sonra al.',t=tt('r5k1/3b1ppp/5n2/6B1/8/7P/5PP1/3R2K1',ok='f6d7 g5f6',hl='f6',kot='d7')),
    T('**Aşırı yük.** Bir taş iki işe birden bakıyorsa ikisine yetişemez. Burada d8’deki kale hem **arka sırayı** hem **veziri** koruyor.',t=dict(n='3r2k1/5pp1/7p/3q4/8/7P/5PP1/3QR1K1 w - - 0 1',ok='d8d5 d8e8',hl='d8',kot='')),
    T('**Çekme.** Bazen bir taşını vererek rakip taşı **kötü bir kareye** getirirsin. Şah h8’e gelirse f7’deki at hem şaha hem vezire bakar.',t=dict(n='6k1/5pp1/3q4/6N1/8/8/5PP1/4K2R w - - 0 1',ok='h1h8 g5f7',hl='h8',kot='d6'))),
   ch('Savunanı kaldır','Siyah fil d7’de, koruyucusu f6’daki at. Beyaz oynar, bir taş kazan.','r5k1/3b1ppp/5n2/6B1/8/7P/5PP1/3R2K1 w - - 0 1','line',['g5f6','g7f6','d1d7'],'Filini verip atı aldın; siyah fil korumasız kaldı ve düştü.',hint='Önce atı al.'),
   ch('İki işe bir taş','Siyah kale d8’de iki görevli. **Birini** seçmek zorunda bırak.','3r2k1/5pp1/7p/3q4/8/7P/5PP1/3QR1K1 w - - 0 1','line',['e1e8','d8e8','d1d5'],'Kale şahı kurtarmak için e8’e gitti, vezir **sahipsiz** kaldı. 5 verdin, 9 aldın.',hint='Şah çek; kale geri almak zorunda.'),
   ch('Şahı kötü kareye çek','Bir kale ver, bir hamle sonra **çatal** at.','6k1/5pp1/3q4/6N1/8/8/5PP1/4K2R w - - 0 1','line',['h1h8','g8h8','g5f7','h8g8','f7d6'],'Kale 5 puandı, vezir 9. Üstüne bir piyon.',hint='At f7’den nereyi görür? Şah orada olsun.'),
   cq('6k1/5ppp/4b3/8/8/8/PPP2PPP/2K5 b - - 0 1','Siyah fil a2’deki piyonu alırsa beyaz ne yapar?',['b3 oynar, filin çıkışını kapatır','Şahını d1’e çeker','Piyonunu c4’e sürer'],'**Hapsetme**: fil a2’de kalır, şah b2’ye gelip onu alır. Köşedeki bedava piyonu yemeden önce çıkış yoluna bak.',arrows=['e6a2']),
   ch('Kapıyı kapat','Siyah fil a2 piyonunu yedi. **Hapset**.','6k1/5ppp/8/8/8/8/bPP2PPP/2K5 w - - 0 1','line',['b2b3'],'Filin geri dönüş çaprazı kapandı. Şah b2’ye gelecek.',hint='Geri dönüş yolu a2–g8 çaprazı.'),
   S('Rakibin bir atı hem vezirini hem de mat karesini koruyor. İlk sorun ne olmalı?',['Bu atı alabilir ya da kovabilir miyim?','Veziri hemen şimdi alabilir miyim?','Kendi şahımı köşeye çekeyim mi?'],'İki işe bakan taş zincirin zayıf halkasıdır. Onu kaldırırsan iki savunma **aynı anda** çöker.'),tag='Yap')

  O['feda']=D('feda','Feda: verip kazanmak',9,
   A('Ne zaman verilir?',
    T('**Feda**, bir taşı bilerek vermektir; ama karşılıksız değil. Yerine şunlardan birini alırsın: **mat**, daha çok taş ya da rakip şahın kapısının kırılması.',t=tt('rnbq1rk1/ppp2ppp/4p3/3pP3/1b1P4/2NB1N2/PPP2PPP/R1BQK2R',hl='d3 h7')),
    T('Ünlü örnek: **Yunan armağanı**. Siyah rok atmış ama h7’yi koruyacak **f6 atı yok**. Fil h7’yi alır, şah çeker.',t=dict(ok='d3h7')),
    T('Şah alırsa at g5’e gelir, yine şah.',t=dict(n='rnbq1r2/ppp2ppk/4p3/3pP1N1/1b1P4/2N5/PPP2PPP/R1BQK2R b KQ - 0 1',ok='f3g5',hl='h7')),
    T('Şah g8’e dönerse vezir h5’e. Tehdit: **h7’de mat**. Bir fil verdin, bütün kanat açıldı.',t=dict(n='rnbq1rk1/ppp2pp1/4p3/3pP1NQ/1b1P4/2N5/PPP2PPP/R1B1K2R b KQ - 0 1',ok='d1h5 h5h7',hl='',kot='h7'))),
   ch('Yunan armağanı','Aynı saldırıyı şimdi sen oyna.','rnbq1rk1/ppp2ppp/4p3/3pP3/1b1P4/2NB1N2/PPP2PPP/R1BQK2R w KQ - 0 1','line',['d3h7','g8h7','f3g5','h7g8','d1h5'],'Siyah kaleyi e8’e çekerse vezir f7’den girer ve şahı ortaya sürer. Feda etmeden önce **üç şartı** ara: f6’da at yok, e5’te piyonun var, atın g5’e yetişiyor.',hint='Önce h7. Sonra at.'),
   ch('Légal’in tuzağı','1750 dolayları, Paris. At f3’ten oynarsa **vezirin açıkta** kalıyor. Yine de oyna.','rn1qkbnr/ppp2p1p/3p2p1/4p3/2B1P1b1/2N2N2/PPPP1PPP/R1BQK2R w KQkq - 0 5','line',['f3e5','g4d1','c4f7','e8e7','c3d5'],'Siyah veziri yedi ve üç küçük taşla mat oldu. Doğrusu veziri değil **e5’teki atı** almaktı: bir piyon kaybeder ama yaşar. Bedava vezir gördüğünde bir daha bak.',hint='At e5. Vezir giderse f7’den başla.'),
   cq('r1bq1rk1/pppn1ppp/4pn2/3p4/3P4/2NBPN2/PPP2PPP/R1BQK2R w KQ - 0 1','Aynı saldırıyı burada düşünüyorsun: fil h7’yi alsın mı?',['Hayır: f6’daki at h7’yi koruyor','Evet: siyah rok atmış, bu yeter','Evet: fil zaten yalnız 3 puan'],'At f6’dayken h7’deki fili at **geri alır**; saldırı biter, fil gider. Önce o atı kovmak gerekir.',hl=['f6','h7']),
   S('Güçlü oyuncu kalesini at karşılığında verdi ve “iyi takas” dedi. Neyi görmüş olabilir?',['O at tahtanın en etkili taşıydı','At her zaman kaleden güçlüdür','Kaleler açılışta işe yaramaz'],'Fiyat listesi ortalamadır. Tahtanın ortasında kovulamayan bir at, köşede bekleyen kaleden **değerli** olabilir. Buna kalite fedası denir.'),tag='Yap')

  O['tuzak']=D('tuzak','Açılışlar II: cevaplar ve tuzaklar',9,
   B('kartlar','Karşına çıkacak altı açılış',
    K('Fransız','1. e4 e6','Siyah bir sonraki hamlede **d5** ile ortaya vurur. Sağlam ama c8’deki fili uzun süre içeride kalır.','rnbqkbnr/ppp2ppp/4p3/3p4/3PP3/8/PPP2PPP/RNBQKBNR',hl='e6 d5',kot='c8'),
    K('Caro-Kann','1. e4 c6','Fransız’ın kuzeni: yine d5 gelir ama fil **dışarı çıkabilir**. Az riskli, sabırlı oyun.','rnbqkbnr/pp2pppp/2p5/3p4/3PP3/8/PPP2PPP/RNBQKBNR',hl='c6 d5'),
    K('İskandinav','1. e4 d5','Hemen kavga. Vezir erken çıkar ve bir kez **kovalanır**; karşılığında açık ve kolay bir oyun.','rnb1kbnr/ppp1pppp/8/q7/8/2N5/PPPP1PPP/R1BQKBNR',hl='a5',ok='b1c3'),
    K('Şah Hint','1. d4 Af6 2. c4 g6','Siyah ortayı bilerek beyaza bırakır, filini **g7**’ye saklar, sonra e5 ile vurur.','rnbqk2r/ppp1ppbp/3p1np1/8/2PPP3/2N5/PP3PPP/R1BQKBNR',hl='g7',ok='e7e5'),
    K('Londra','1. d4 ve Ff4','Beyaz ne gelirse gelsin **aynı kurulumu** yapar: d4, Ff4, e3, c3. Az ezber isteyenlerin gözdesi.','rnbqkbnr/ppp1pppp/8/3p4/3P1B2/2P1P3/PP3PPP/RN1QKBNR',hl='f4 d4 e3 c3'),
    K('Şah gambiti','1. e4 e5 2. f4','Bir piyon ver, f sütununu aç. 1800’lerin en sevilen açılışlarından; bugün **seyrek**, ama hâlâ tehlikeli.','rnbqkbnr/pppp1ppp/8/4p3/4PP2/8/PPPP2PP/RNBQKBNR',hl='f4'),b='Rakibin ilk iki hamlesine bakıp adını koyabilirsen, ne istediğini de bilirsin.'),
   A('Bedava piyon mu?',
    T('Siyah at d4’e atladı. e5’teki piyon **korumasız** kaldı. Almak ister misin?',t=tt('r1bqkbnr/pppp1ppp/8/4p3/2BnP3/5N2/PPPP1PPP/RNBQK2R',hl='d4',kot='e5')),
    T('At e5’i alırsa siyah vezir **g5**’e çıkar: hem ata hem g2 piyonuna vurur.',t=dict(n='r1b1kbnr/pppp1ppp/8/4N1q1/2BnP3/8/PPPP1PPP/RNBQK2R w KQkq - 0 1',ok='g5e5 g5g2',hl='g5',kot='')),
    T('Açgözlü beyaz f7’yi de alır, vezirle kaleyi çatallar. Şimdi sıra siyahta…',t=dict(n='r1b1kbnr/pppp1Npp/8/6q1/2BnP3/8/PPPP1PPP/RNBQK2R b KQkq - 0 1',ok='f7g5 f7h8',hl='f7'))),
   ch('Açgözlüyü cezalandır','Sen siyahsın. **Üç hamlede** boğulmuş mat.','r1b1kbnr/pppp1Npp/8/6q1/2BnP3/8/PPPP1PPP/RNBQK2R b KQkq - 0 5','line',['g5g2','h1f1','g2e4','c4e2','d4f3'],'Beyaz fil araya girdi, şahını kendi taşlarıyla **boğdu**. Rakip sana bir piyon uzatıyorsa önce “neden?” diye sor.',hint='g2’den gir, e4’ten şah çek, atla bitir.'),
   cq('r1bqkbnr/pppp1ppp/8/4p3/2BnP3/5N2/PPPP1PPP/RNBQK2R w KQkq - 0 4','Aynı konum, bu kez sen beyazsın. Tuzağa basmayan, sağlam hamle hangisi?',['d4’teki atı alırım','e5’i, sonra f7’yi alırım','Vezirimi h5’e çıkarırım'],'Atlar değişince siyahın tuzağı gider; sen rok atıp oyununa bakarsın.'),
   S('Rakibin hiç duymadığın bir açılış oynadı. Ne yaparsın?',['Üç işi yaparım: orta, taş, rok','Onun hamlelerinin aynısını yaparım','Veziri hemen çıkarıp sıkıştırırım'],'Açılışın adını bilmek gerekmez. **Ortayı tut, taşlarını çıkar, rok at**: güçlü birine karşı bile on hamle sağlam durursun.'),tag='Yap')

  O['yapi']=D('yapi','Piyonların haritası',9,
   B('kartlar','Altı piyon sözcüğü',
    K('Geçer piyon','en değerlisi','Önünde ve iki yan sütununda rakip piyon yok. Onu ancak **taşlar** durdurabilir; bir rakip taşı nöbete bağlar.','8/pp4pp/8/3P4/8/8/PP4PP/8',hl='d5'),
    K('Çifte piyon','üst üste','Aynı sütunda iki piyon. Birbirini **koruyamaz**; ama yan sütun kaleye açılır, her zaman kötü değildir.','8/ppp2ppp/8/8/8/2P5/P1P2PPP/8',kot='c2 c3'),
    K('Yalnız piyon','iki yanı boş','Yan sütunlarda arkadaşı yok; onu yalnız taşlar korur. Önündeki kare rakip atın **en sevdiği** yerdir.','8/pp3ppp/4p3/8/3P4/8/PP3PPP/8',kot='d4',hl='d5'),
    K('Geri kalmış','komşusu ilerlemiş','Komşuları öne gitti, o arkada kaldı ve ilerlerse düşüyor. Önü boş sütundan rakip **kale** baskı yapar.','8/pp3ppp/3p4/4p3/4P3/8/PPP2PPP/8',kot='d6'),
    K('Zincir','birbirini koruyan sıra','Her piyon öndekini korur. En öndekine saldırmak boşunadır; zincir **gövdesinden** kırılır.','8/pp3ppp/4p3/3pP3/3P4/2P5/PP3PPP/8',hl='c3 d4 e5'),
    K('Fil yuvası','fianchetto','g3 ya da b3 oynanır, fil **g2** ya da b2’ye yerleşir. Uzun çapraza bakar, şahın kalkanı olur. O fil giderse yuva **delik** kalır.','8/8/8/8/8/6P1/5PBP/6K1',hl='g2',ok='g2a8'),b='Taşlar gelir gider, piyonlar iz bırakır. Bir konuma bakan usta önce **onlara** bakar.'),
   cq('4k3/pp3ppp/4p3/2ppP3/3P4/2P5/PP3PPP/4K3 b - - 0 1','Siyah az önce c5 oynadı. Beyazın c3–d4–e5 zincirinde neyi hedefliyor?',['Zincirin gövdesini, d4’ü','Zincirin ucunu, e5’i','Şahın önündeki f2’yi'],'d4 düşerse e5 de sahipsiz kalır. Uçtaki piyona vurmak onu d4 koruduğu sürece işe yaramaz.'),
   cq('3r2k1/pp3ppp/4p3/3n4/3P4/5N2/PP3PPP/3R2K1 w - - 0 1','Beyazın d4 piyonu yalnız. Siyah at neden tam d5’te duruyor?',['Piyonun önünde, kovulamayan karede','Bir sonraki hamlede d4’ü alacak','Kendi şahını koruyor'],'Onu kovacak **c ya da e piyonu yok**. Bu tür kareye **karakol** denir; at için en iyi yer.',hl=['d5']),
   A('İyi fil, kötü fil',
    T('Filin hep aynı renkte kalır. Kendi piyonların da o renge dizilirse fil duvarın **arkasında** kalır: kötü fil.',t=tt('2b5/8/4p3/3p4/2p5/8/8/8',hl='c8',kot='e6 d5 c4')),
    T('Piyonlar öbür renkteyse fil bütün tahtaya bakar: iyi fil. Kural: piyonlarını filinin **ters** rengine koy.',t=dict(n='2b5/8/3p4/2p1p3/8/8/8/8 w - - 0 1',hl='c8',kot='',ok='c8h3 c8a6')),
    T('Kapalı oyunda **at**, açık oyunda **fil** üstündür: at duvarın üstünden atlar, fil boş çizgi ister.',t=dict(n='8/p1p1p1p1/P1P1P1P1/8/3N4/8/8/8 w - - 0 1',ok='',hl='d4'))),
   S('Piyonlar kilitlenmiş, tahta tıkalı. Rakip, senin filini kendi atıyla değiştirmek istiyor. Ne düşünürsün?',['Memnun olurum: atı daha çok iş yapıyor','İstemem: fil her zaman attan güçlü','Fark etmez: ikisi de 3 puan'],'Fiyatları aynı ama **işleri** başka. Tıkalı tahtada fil çoğu zaman seyircidir; atı ortadan kaldırmak kârdır.'),tag='Öğren')

  O['plan']=D('plan','Ne oynayacağını bilmediğinde',9,
   B('adim','Beş adımda bir plan',
    dict(t='Önce güvenlik',b='Rakibin tehdidi var mı? Korumasız taşım var mı? Şahım güvende mi? Üçü de tamamsa **plan** düşünebilirsin.',a=dict(t=tt('r2q1rk1/ppp2ppp/2n1bn2/3p4/3P4/2N1BN2/PPP2PPP/R2Q1RK1',hl='g1'))),
    X('En tembel taşını bul','Hangi taşın hiç iş yapmıyor? **Onu** oynat. Burada iki kale de piyonların arkasında uyuyor.',hl='a1 f1'),
    X('Kaleye açık yol ver','İçinde piyon olmayan sütuna **açık sütun** denir. Kalen oraya. e sütununda piyon kalmamış: kale e1’e.',hl='e2 e4 e5 e7 e8',ok='f1e1'),
    X('Bir hedef seç','Korunması zor bir piyon, zayıf bir kare, açıkta bir şah. Bütün taşların **aynı yere** baksın; dağınık saldırı sonuç vermez.',hl='',ok='f3e5 e5c6',kot='c6'),
    X('Takası sor','Öndeysen **taş** değiş. Sıkışıksan taş değiş, yerin açılır. Saldırıyorsan taş değiştirme.',ok='',kot='',hl='')),
   cq('r4rk1/ppp2ppp/2n5/8/8/5N2/PPP2PPP/R4RK1 w - - 0 1','İki sütun boş: d ve e. Beyazın en doğal hamlesi hangisi?',['Bir kaleyi d1 ya da e1’e getirmek','a piyonunu iki kare ileri sürmek','Şahını h1 köşesine çekmek'],'Açık sütunu **ilk alan** kazanır; sonra kale yedinci sıraya inip piyonları arkadan vurur.',hl=['d1','e1']),
   cq('r1bq1rk1/ppp2ppp/2np1n2/2b1p3/2B1P3/2NP1N2/PPP2PPP/R1BQ1RK1 w - - 0 8','Hangi hafif taşın hâlâ evinde? Hafif taş, at ve fildir.',['c1’deki fil','f3’teki at','c4’teki fil'],'Fil **c1**’de. g5’e ya da e3’e çıkınca oyuna girer, vezir ve kalenin önü de açılır.'),
   cq('r4rk1/ppp2ppp/2n2n2/8/8/2N2N2/PPP2PPP/R1B2RK1 w - - 0 1','Bir fil öndesin. Rakip atları değiştirmeyi teklif ediyor. Kabul eder misin?',['Evet: taş azaldıkça fazlam büyür','Hayır: önde olan taş saklar','Hayır: at saldırı için gerekir'],'İki ordu da küçülünce fazladan filini **durduracak taş** kalmaz.'),
   dict(t='chgame',h='Orta oyundan başla',b='Açılış bitti, taşlar eşit. Beş adımı uygula: güvenlik, tembel taş, açık sütun, hedef, takas.',fen='r2q1rk1/ppp2ppp/2n1bn2/3p4/3P4/2N1BN2/PPP2PPP/R2Q1RK1 w - - 0 10',sev=2,seed=41,kisa=1,ex='Plan, on hamle ilerisini görmek değildir. **Bir sonraki iyi iş** bitince yenisini seçmektir.'),tag='Yap')

  O['masa']=D('masa','Masada: saat, kural, puan',8,
   B('kartlar','Süreler',
    P('Klasik','Oyuncu başına bir saatten çok. Dünya şampiyonluğu böyle oynanır; bir oyun **beş altı saat** sürebilir.','saat','uzun düşünme'),
    dict(t='Hızlı',i='10–60 dakika',yeni=1,b='Kulüpte ve internette en öğretici olanı: düşünmeye vakit var, akşam da bitmez. Yeni başlayan **15 dakika** ile başlasın.',a=dict(z=ob('saat',240,140,w=80),y=ob('yazi',240,264,t='15 dakika',z1=20,c='#1d1d22'))),
    dict(t='Yıldırım',i='3–5 dakika',yeni=1,b='Refleks ve ezber oyunu. Eğlenceli ama pek bir şey **öğretmez**; hatanı görmeye vaktin yoktur.',a=dict(z=ob('saat',240,140,w=52),y=ob('yazi',240,264,t='3 dakika',z1=20,c='#1d1d22'))),
    dict(t='Eklemeli süre',i='15+10',yeni=1,b='15 dakika ile başlarsın, her hamlede **10 saniye** eklenir. Kazanan konumda süreden kaybetmeyi azaltır.',a=dict(z=ob('saat',240,140,w=68),y=ob('yazi',240,264,t='15 dakika + hamle başına 10 saniye',z1=20,c='#1d1d22'))),b='Her oyuncunun kendi saati vardır. Hamleni yapınca düğmeye basarsın; seninki durur, onunki yürür. Süresi biten kaybeder.'),
   soh('İlk turnuvan','Hakem','Salonda, masanın başında',
    ('Rakibin oturdu. Başlamadan ne yapılır?',('El sıkışırız.','Güzel. Beyazın saati başlasın.','Oyun el sıkışarak başlar, sonuç ne olursa olsun **el sıkışarak** biter.',1),('Hemen hamlemi yaparım.','Bir dakika, önce selamlaşalım.','Selamlaşmadan başlamak kabalık sayılır.',0)),
    ('Atına dokundun, sonra vazgeçtin; fili oynatmak istiyorsun.',('Atı oynatmam gerekir.','Doğru, kural bu.','**Dokunulan taş oynanır.** Yalnız yerini düzelteceksen önce “düzeltiyorum” dersin.',1),('Hamlem bitmedi, istediğimi oynarım.','Hayır, dokunduğun taşla oynayacaksın.','Turnuvada dokunduğun taşı oynamak zorundasın.',0)),
    ('Beraberlik teklif edeceksin. Ne zaman?',('Hamlemi yaparım, teklif ederim, saate basarım.','Tam öyle.','Rakip **kendi süresinde** düşünür. Onun sırasında teklif etmek rahatsız etmektir.',1),('O düşünürken söylerim.','Dikkatini dağıtma lütfen.','Rakip düşünürken konuşulmaz.',0))),
   B('soru','Puan ne demek?',
    dict(t='Elo nedir?',b='Macar kökenli fizikçi **Árpád Élő’nün** bulduğu güç puanı. Güçlüyü yenersen çok, zayıfı yenersen az kazanırsın; kaybedince tersi.',a=dict(t=tt('6k1/5ppp/8/3q4/3Q4/8/5PPP/6K1',hl='d4 d5'))),
    dict(t='Kaç puan iyi?',b='Yeni başlayan 1.000’in altında ya da dolayında, düzenli kulüp oyuncusu 1.500 dolayında, büyükusta 2.500 ve üstünde. Dünyanın en güçlüleri **2.800’e** yaklaşır. İnternet sitelerinin puanı başka hesaplanır, birbirine çevrilmez.'),
    dict(t='Fark ne söyler?',b='**200 puan** öndeysen ortalama dört puanın üçünü alırsın. 400 puan öndeysen on puanın dokuzunu. Yani zayıf olan da arada kazanır.'),
    dict(t='Unvanlar?',b='En yükseği **büyükusta** (GM). Bir kez alınınca ömür boyu taşınır. Altında uluslararası usta (IM) ve FIDE ustası (FM) var. **FIDE**, dünya satranç federasyonudur.')),
   S('Rakibin senden 200 puan güçlü. Dört oyun oynayacaksınız. Ne beklersin?',['Birini almam şaşırtıcı olmaz','Dördünü de kesin kaybederim','Yarı yarıya bölüşürüz'],'200 puan fark, zayıf olana puanların **dörtte biri** kadarını bırakır.'),tag='Öğren')

  O['insan']=D('insan','Satrancın insanları',9,
   B('zaman','Bin beş yüz yıl',
    dict(t='6. yüzyıl · Hindistan',b='Oyunun atası **çaturanga**: “dört bölük” demek. Fil, atlı, savaş arabası, yaya. İran’a geçti, Araplarla Avrupa’ya vardı.',a=dict(t=tt('rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR'))),
    P('12. yüzyıl · Lewis taşları','İskoçya’nın bir adasında kuma gömülü bulundu: mors dişinden krallar ve kraliçeler. Doğunun danışmanı Avrupa’da **kraliçeye** dönüşmüştü.','lewis'),
    P('1770 · Makine Türk','Kavuklu bir kukla, dolabın üstünde satranç oynuyor ve çoğu zaman kazanıyordu; Napolyon’u da yendi. Sırrı dolabın **içinde saklanan** ustaydı. Resim, düzeneğin nasıl çalıştığını tahmin eden bir kitaptan.','turk'),
    P('1886 · İlk şampiyon','**Wilhelm Steinitz.** Onun çağında herkes hemen saldırırdı. Küçük üstünlükleri biriktirip sonra vurmayı o öğretti: bugünkü plan düşüncesi.','steinitz'),
    P('1921 · Capablanca','Kübalı şampiyon. Dört yaşında babasını izleyerek öğrendiği anlatılır. Sekiz yıl boyunca **tek oyun** bile kaybetmedi; oyun sonunun büyük ustası.','capablanca'),
    P('1972 · Fischer ve Spasski','Soğuk Savaş’ın ortasında Reykjavik. Amerikalı **Bobby Fischer**, yirmi dört yıldır Sovyet oyuncularda olan unvanı Boris Spasski’den aldı. Maç dünyada ana haberdi.','fischer'),
    P('1997 · Deep Blue','Dünya şampiyonu **Kasparov**, altı oyunluk maçta bir bilgisayara yenildi. Bugün telefonundaki program ikisinden de güçlü.','deepblue'),
    P('2002 · Judit Polgár','Macar **Polgár**, Kasparov’u hızlı satrançta yendi. Kadınlar şampiyonası yerine genel turnuvalarda oynadı; dünya sekizinciliğine kadar çıktı.','polgar'),
    P('2026 · Sindarov','Magnus Carlsen on yıl şampiyon kaldı, 2023’te unvanı bıraktı. 2024’te 18 yaşındaki **Gukesh**, Aralık 2026’da Özbekistan’dan **Javohir Sindarov** şampiyon oldu.','sindarov')),
   S('Makine Türk 1770’lerde herkesi şaşırttı, Deep Blue 1997’de. Aradaki asıl fark ne?',['Birinde gizli bir insan, ötekinde hesap vardı','İkisi de gizli bir oyuncuyla kazandı','İkisi de aynı yöntemle hesap yaptı'],'Türk bir **gösteriydi**. Deep Blue saniyede yüz milyonlarca konum tarayan gerçek bir makineydi.'),
   cq('4kb1r/p2n1ppp/4q3/4p1B1/4P3/1Q6/PPP2PPP/2KR4 w k - 1 16','Morphy 1858’de bu konumda vezirini verdi. Saldırı neden tuttu?',['Beyazın bütün taşları oyundaydı','Vezir vermek her zaman işe yarar','Siyahın veziri yoktu'],'Steinitz’in öğrettiği de buydu: saldırı cesaretten değil, **birikmiş üstünlükten** doğar. Siyahın h8’deki kalesi ve f8’deki fili hiç oynamamıştı.'),
   B('oku','Türkiye’den bir oyuncu',
    dict(b='Bursalı **Yağız Kaan Erdoğmuş**, 2011 doğumlu. Büyükusta unvanını 12 yaşında aldı. Eylül 2026’daki Satranç Olimpiyatı’nda yenilmeden 2.731 puana çıktı: 15 yaşında ulaşılmış **en yüksek** puan.',a=dict(t=tt('rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR'))),
    dict(t='Nereden başlanır?',b='Birçok ilde satranç kulübü ve halk eğitim kursu var. Turnuvaya girmek için Türkiye Satranç Federasyonu’ndan lisans alınır. İnternetteki ücretsiz siteler sana **kendi gücünde** rakip bulur; ilk ayın en iyi alışkanlığı, her oyundan sonra bir hatana bakmaktır.')),tag='İzle')

  O['usta']=D('usta','Büyük maç',10,
   B('adim','Oyundan sonra: beş dakikalık inceleme',
    dict(t='Bilgisayarı açma',b='Önce **kendin** bak. Programın cevabı akılda kalmaz, kendi bulduğun kalır.',a=dict(t=tt('r1bq1rk1/ppp2ppp/2np1n2/2b1p1B1/2B1P3/2NP1N2/PPP2PPP/R2Q1RK1'))),
    X('Dönüm noktasını bul','Oyun nerede eşitken bozuldu? Çoğu zaman **tek hamle**. O konumu dondur. Diyelim ki burada: beyaz fil g5’e geldi ve sen önemsemedin.',hl='g5'),
    X('Ne düşünmüştün?','“Tehdidi görmedim” mi, “gördüm ama yanlış saydım” mı? İkisinin **ilacı ayrı**: biri tarama, öteki hesap alıştırması.',hl='g5',ok='g5d8',kot='f6'),
    X('Şimdi programa sor','Yalnız o konumu ver. Önerdiği hamleyi değil, **nedenini** anlamaya çalış: at oynarsa vezirin gidiyor, yani at açmazda.',hl='',ok='h7h6'),
    X('Bir cümle yaz','“Filin atımı açmaza aldığını görmedim.” On oyun sonra cümlelerinde **aynı kelime** tekrarlanır; çalışacağın konu odur.',ok='',kot='')),
   dict(t='chgame',h='Siyahla oyna',b='Bu kez ilk hamle rakibin. Beyaz ne açarsa açsın: **orta, taşlar, rok**. Koç hâlâ yanında.',sen='b',sev=2,seed=52,ex='Siyahla oynamak yarım hamle geriden başlamaktır; ama rakibinin ne yaptığını **görüp** oynarsın.'),
   dict(t='chgame',h='Koçsuz, güçlü rakip',b='En güçlü seviye ve uyarı yok. Kaybedersen bozulma; **hangi hamlede** bozulduğunu bul.',sev=3,seed=71,koc=0,ex='Bu seviyeyi yeniyorsan artık karşına bir insan, yanına bir saat koyma zamanı.'),
   S('Bir oyunu kaybettin. Ertesi gün en çok işine yarayacak iş hangisi?',['Bozulduğun tek hamleyi bulmak','Hemen beş yıldırım oyunu oynamak','Yeni bir açılış ezberlemek'],'Aynı hata bir sonraki oyunda da oradadır. **Onu** bulmadan yeni bilgi eklemek delik kovaya su doldurmaktır.'),tag='Yap')
  return O
