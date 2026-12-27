from kur import *
import fetih_ek as EK
K='#b5302a';Y='#2f7d43';OR='#b85a00';M='#2f5a8a';KH='#6b4a2a'
ID='istanbul-1453'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='İstanbul 1453',sub='',cat='kultur',icon='🏰',theme='mor',hero='fetih',flag=True,review=[],units=[]),ensure_ascii=False))
def seh(**k): return dict(dict(k='fsehir',x=240,y=145,ad=1),**k)
def sur(**k): return dict(dict(k='fsur',x=240,y=175),**k)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def osm(x,y=238,/,**k): return dict(kisi(x,y,c='#a83232',sapka='esarp',sc='#f4efe2'),**k)
def biz(x,y=238,/,**k): return dict(kisi(x,y,c='#5b4a8a',sapka='tac'),**k)
GECE=ob('fon',240,145,z=-9,c='#232c44')
ODA=dict(f=ob('fon',240,145,z=-9,c='#e4dccb'),z=ob('zemin',240,246,z=-8,c='#a88f6a'))

sehir=D('sehir','Bin yıllık bilmece',9,
 A('Kuşatan kim, kuşatılan kim?',
  T('**Osmanlılar** 1300 dolaylarında Bursa yakınında küçük bir beylikti. Yüz elli yıl içinde Batı Anadolu’yu ve Balkanlar’ın çoğunu aldılar. Başkentleri **Edirne** oldu.',a=kt(120,110,'1300\nküçük beylik',180,90,'#f6e0d6'),b=kt(360,110,'1450\niki kıtada devlet',180,90,'#f6e0d6'),o=ok(214,110,266,110)),
  T('Ama topraklarının tam ortasında onlara ait olmayan bir şehir duruyordu: **Konstantinopolis**, bugünkü İstanbul. Anadolu’daki ordu Balkanlar’a geçerken her seferinde onun kıyısından geçmek zorundaydı.',yeni=1,a=kt(90,120,'Osmanlı\nBalkanlar',140,90,'#f6e0d6'),b=kt(240,120,'şehir',110,70,'#e2dcf0'),c=kt(390,120,'Osmanlı\nAnadolu',140,90,'#f6e0d6')),
  T('Şehrin sahibi **Bizans**: eski Roma İmparatorluğu’nun doğu yarısından kalan devlet. Halkı Rumca konuşan Ortodoks Hristiyanlardı ve kendilerine hâlâ “Romalı” derlerdi.',yeni=1,**ODA,a=biz(150),b=kisi(250,238,c='#6a5a7a',kad=1),c=kisi(340,238,c='#5a6a7a',sakal=1))),
 A('Neden herkes bu şehri istiyordu?',
  G('Bu harita 1420’lerde, kuşatmadan otuz yıl önce İtalyan gezgin **Buondelmonti** tarafından çizildi. Üçgen bir şehir: iki yanı deniz, bir yanı kara.','fet-harita'),
  T('Karadeniz’den Akdeniz’e giden her gemi kapısının önünden geçerdi. Doğu Roma İmparatorluğu’nun, yani **Bizans’ın** başkentiydi; bin yüz yıldır ayaktaydı.',s=seh()),
  T('Yirmiden fazla kez kuşatılmış, yalnız **1204’te** Haçlılar içeri girebilmişti; o da denizden, Haliç tarafından. Kara surlarını ise kimse aşamamıştı.',s=dict(sec=3)),
  T('1453’e gelindiğinde imparatorluktan geriye neredeyse yalnız şehir kalmıştı. Bir zamanlar yüz binlerce kişinin yaşadığı surların içinde **50 binden az** insan, tarlalar ve yıkık mahalleler vardı.',yeni=1,a=ob('cubuk',150,230,h=175,w=100,c='#8a6a9a',t='6. yüzyıl',d='400 bin?'),b=ob('cubuk',330,230,h=22,w=100,c='#b5302a',t='1453',d='50 binden az'))),
 A('Üç kat duvar',
  G('Kara surları bugün de ayakta: Marmara’dan Haliç’e **beş buçuk kilometreyi** aşan bir hat. Beşinci yüzyılda yapıldı.','fet-sur'),
  T('Karadan gelen önce **hendekle** karşılaşır: yirmi metre kadar genişlikte bir çukur. Bir kısmı suyla doldurulabilirdi.',s=sur(ad=1,sec='hendek')),
  T('Hendeği geçen, üstünden ok ve taş yağan **dış sura** varır.',s=dict(sec='dis')),
  T('Onu da aşan, iki duvarın arasında sıkışır. Önünde **12 metre** yüksekliğinde, 5 metre kalınlığında **iç sur** vardır. Bir duvar değil, bir tuzak.',s=dict(sec='ic',olc=1))),
 A('Yedi bin kişi',
  T('Mart 1453. İmparator **Konstantinos**, sırdaşı Sfrantzes’e eli silah tutanları saydırdı. Çıkan sayı beş binin altındaydı. “Bunu kimseye söyleme” dedi.',**ODA,a=biz(150,t='Konstantinos'),b=ob('balon',170,96,t='Kimseye söyleme.'),c=kisi(340,238,c='#6a5a3a',sakal=1,yuz='uzgun',t='Sfrantzes')),
  T('İki bin kadar yabancı da katıldı; çoğu Cenevizli ve Venedikli. Toplam yaklaşık **7.000** kişi, 20 kilometreye yakın suru koruyacak.',yeni=1,a=ob('kalabalik',150,190,n=7,w=20,c='#5b4a8a',t='7.000'),b=ob('kalabalik',150,190,n=1,o=0)),
  T('Karşılarında, tarihçilerin bugünkü tahminiyle **50–80 bin** asker vardı. Dönemin Batılı tanıkları 200 binden, 300 binden söz eder; yenilen taraf düşmanı hep büyük sayar.',b=ob('kalabalik',350,200,n=14,w=12,c='#a83232',o=1),b2=ob('kalabalik',350,170,n=14,w=12,c='#a83232'),b3=ob('kalabalik',350,230,n=14,w=12,c='#a83232',t='50–80 bin'))),
 dict(t='fhsavun',h='Surları sen paylaştır',b='7.000 askerin var, beş ayrı duvar. Yazılan ipuçlarını oku, askerleri yerleştir ve saldırıyı karşıla. Her sayı **asker** demektir.',top=70,bas=[14,14,14,14,14],ihtiyac=[24,14,14,6,6],sol=[26,14,14,8,8],
  ip=['Dere yatağı: sur alçakta, toplar karşısında','Tek kat sur, hendek zayıf','Üç kat, sağlam','Zincir kapalı, gemi giremez','Akıntı sert, kıyı kayalık'],
  neden=['Sur burada bir **dere vadisine** iner; karşı tepeden içerisi görünür. En büyük toplar da buraya bakıyor.','Burada üç kat değil **tek kat** sur var; sonradan eklenmiş, hendeği eksik.','Sağlam, ama uzun bir hat; 1.400 kişinin altında boşluk kalıyor.','Zincir gemileri tutuyor ama nöbetçi de ister.','Akıntı korur, yine de gözcü gerekir.'],
  ex='Gerçekte de böyle oldu: imparator ve en iyi zırhlı birlik **Lykos vadisine** yerleşti. Asker yetmediği için yalnız dış sur tutuldu; iç surun kapıları arkalarından kilitlendi.'),
 S('Kuşatan tarafsın. Kara suru üç kat, Marmara kıyısı sert akıntılı, Haliç’in ağzı zincirli. Şehrin **en az askeri** olan yeri için ilk ne gerekir?'.replace('**',''),['Haliç’e gemi sokmak','Marmara’dan merdiven dayamak','Bütün hatta aynı anda saldırmak'],'Haliç surları alçak, tek kat ve neredeyse boş; onları koruyan şey duvar değil **zincir**. Kuşatmanın yarısı bu zincirin hikâyesidir.'),tag='Yap')

hazir=D('hazirlik','Boğaz’ı kesen kale',9,
 A('Ciddiye alınmayan genç',
  G('**II. Mehmed** 1451’de tahta çıktığında 19 yaşındaydı. Avrupa sarayları onu deneyimsiz sandı. Bu portreyi Venedikli Bellini otuz yıl sonra, 1480’de yaptı.','fet-mehmed'),
  T('Babası II. Murad 1422’de şehri kuşatmış, alamamıştı. Mehmed’in vardığı sonuç: şehir, **yardım geldiği sürece** düşmez. Önce yardımın yolunu kesmek gerekir.',s=seh(d=1),o=ok(452,20,440,90,c=K,w=5)),
  G('1452 baharında, Boğaz’ın en dar yerine, 660 metrelik geçidin kıyısına bir kale kurdurdu. Dört ay kadar sürdü. Adı **Boğazkesen**; bugün Rumelihisarı.','fet-hisar'),
  T('Karşı kıyıda dedesinin babasının yaptırdığı Anadoluhisarı vardı. Artık Karadeniz’den gelen gemi durup izin almak zorundaydı. Kasım’da durmayan bir Venedik gemisi tek gülleyle **batırıldı**.',yeni=1,f=ob('fon',240,145,z=-9,c='#cfe4f0'),d=ob('zemin',240,200,z=-8,c='#5f9ec4'),k=ob('fkule',50,206,h=110,duv=50),k2=ob('fkule',436,206,h=76,duv=-40),g=ob('fkadirga',250,236,s=0.8,an='salla'),c=ob('carpi',250,120,w=18))),
 A('Yardım neden gelmiyordu?',
  T('Konstantinos’un tek umudu Batı Avrupa’ydı. Ama Hristiyanlar 1054’ten beri **ikiye ayrılmıştı**: Batı’da Roma’daki Papa’ya bağlı Katolikler, Doğu’da Ortodokslar. Bizanslılar Batılılara **Latin** derdi.',a=kt(120,110,'Katolik\n“Latinler”, Papa',190,90,'#dfe6f2'),b=kt(360,110,'Ortodoks\nBizans',190,90,'#e2dcf0')),
  T('Aradaki kin tazeydi. 1204’te Kudüs’e gitmek için yola çıkan Batılı **Haçlılar** şehri yağmalamış ve elli yedi yıl yönetmişti. Halk bunu unutmadı.',yeni=1,s=seh(d=1),y=yazi(200,205,'1204: Haçlı yağması',20,K)),
  T('Papa’nın şartı şuydu: Ortodoks Kilisesi bana bağlansın, asker yollayayım. Buna **birleşme** denir. İmparator razıydı, halkın çoğu değildi.',yeni=1,**ODA,a=biz(130,t='Konstantinos'),b=kisi(340,238,c='#c9b04a',sakal=1,sapka='tac',t='Papa’nın elçisi'),c=ob('balon',340,96,t='Önce birleşme.')),
  T('Venedik ile Ceneviz ise tüccardı. İki tarafla da ticaret yapıyorlardı; Osmanlı’yla savaşıp **kazancı** kaybetmek istemiyorlardı. Birkaç gemi ve gönüllü dışında kimse kıpırdamadı.',yeni=1,a=kt(90,110,'Bizans',120,60,'#e2dcf0'),b=kt(240,110,'Venedik\nCeneviz',130,74,'#fff1cc'),c=kt(390,110,'Osmanlı',120,60,'#f6e0d6'),o=ok(172,110,152,110,iki=1),o2=ok(308,110,328,110,iki=1))),
 kk('İmparator Konstantinos','Kapındaki topçu',
  dict(z='1452 yazı',b='Macar bir dökümcü, **Orban**, iş arıyor: dev tunç toplar dökebiliyor. İstediği parayı hazine ödeyemiyor; tunç da yok.',a=dict(**ODA,a=biz(120,t='sen'),b=kisi(340,238,c='#6b4a2a',sapka='kasket',t='Orban'),c=ob('balon',340,96,t='Büyük top dökerim.')),
   o=[['Az maaşla tut, oyala','Gerçekte böyle oldu. Küçük maaş bile zamanında ödenemedi; Orban bir süre sonra gitti.'],['Kiliselerin gümüşünü erit, tut','Belki elinde kalırdı. Ama tunç yoktu; şehrin surları da büyük topun geri tepmesini taşımıyordu.']]),
  dict(z='Birkaç ay sonra',b='Orban Edirne’de. Sultan soruyor: “Babil’in surlarını yıkacak top dökebilir misin?” Dört katı maaş veriyor. Sen haberi aldın.',a=dict(a=osm(120,t='Mehmed'),c=dict(t='Babil’inkini bile.')),
   o=[['Papa’ya yaz, yardım iste','Papa’nın şartı var: Doğu Kilisesi **Roma’ya bağlansın**.'],['Surları onar, kendi başına hazırlan','Onarım yapıldı. Ama 20 kilometre duvar için taş ustası, para ve zaman azdı. Papa’ya yine de yazıldı.']]),
  dict(z='12 Aralık 1452',b='Ayasofya’da iki kilisenin birleştiği ilan edilecek. Halkın çoğu öfkeli: 1204’te şehri yağmalayanlar **Latinlerdi**.',a=dict(a=biz(120,t='sen'),b=ob('kalabalik',350,238,n=10,w=15,t='halk'),c=dict(x=350,t='Latin istemeyiz!')),
   o=[['Birliği ilan et','İlan edildi. Halk kiliseye gitmez oldu, Batı’dan ise vaat edilenin **çok azı** geldi.','son','Aynısı oldu'],['Vazgeç, halkı bölme','İçeride huzur, dışarıda yalnızlık. Gelen az sayıdaki gönüllü de belki gelmezdi.','son','Başka bir yalnızlık']]),
  ex='İmparatorun iyi bir seçeneği yoktu; elindekiler kötü ile daha kötüydü.'),
 A('Topun adı: Şahi',
  G('Orban’ın topundan geriye bir şey kalmadı. Bu, ondan 11 yıl sonra Münir Ali’nin döktüğü benzeri; bugün İngiltere’de. **Beş metreden** uzun, iki parça vidayla birleşiyor.','fet-top'),
  G('Ağzına bak: içine bir insan sığar. Attığı taş gülle yarım metreyi aşar. Orban’ınki bundan da uzundu, sekiz metre kadar.','fet-agiz'),
  T('Edirne’den şehre yaklaşık 200 kilometre. Topu **60 öküz** ve yüzlerce adam çekti; önden giden marangozlar köprüleri güçlendirdi. Yol iki aya yakın sürdü.',t=ob('ftop',240,220,gulle=0,t='günde birkaç kilometre'),o=ok(300,90,180,90,'60 öküz',c=KH,w=6)),
  T('Büyük topların çoğunu ise **Osmanlı ustaları** döktü; en bilineni Saruca. Orban tek usta değildi, hikâyesi en iyi anlatılanıydı.',o=None,t=dict(t='14–15 batarya, onlarca top'))),tag='Yap')

top=D('top','Gülleler ve toprak',9,
 A('12 Nisan',
  G('Ordu 2–6 Nisan arasında surların önüne yerleşti. 12 Nisan’da toplar ateşe başladı. Ressam Zonaro bu geliş anını 1900’lerin başında hayal ederek çizdi.','fet-gelis'),
  T('O güne kadar kimse bir şehri böyle **günlerce ve kesintisiz** topa tutmamıştı. En büyük top günde ancak **yedi kez** atabiliyordu: namlu kızıyor, çatlamasın diye ılık yağla soğutuluyordu.',t=ob('ftop',240,210,at=1,gulle=1)),
  T('Dört yüz yıl sonraki toplar kadar isabetli değildi. İlk günler gülleler sura çarptı, toz kalktı, duvar **durdu**.',yeni=1,s=sur(yik=0.1),g=ob('daire',120,190,w=11,c='#5a5a56'))),
 dict(t='fhtop',h='Üç gülle, bir gedik',b='Topçubaşı sensin. Surun üstünde **üç nokta** seç, sonra ateş et. Nereye vurursan duvar çöker?',hedef=185,sol=[[25,3],[35,3],[30,9]],ex='Anlatılana göre topçular önce hep aynı yere vuruyordu. Ordugâhtaki bir **Macar elçisi** gülmüş ve akıl vermiş: “İki gülleyi birbirinden on metre açığa vurun, üçüncüyü aralarına; **üçgen** olsun.”'),
 A('Geceleri örülen duvar',
  T('Sur bir haftada yer yer çöktü. Ama her akşam şehirden kadınlar, çocuklar, keşişler geldi: kazık, çalı, taş, fıçı ve bolca **toprak** taşıdılar.',g=GECE,s=sur(yik=0.8),k=ob('kalabalik',360,176,n=6,w=14)),
  T('Ortaya kazıklı bir **toprak set** çıktı. Taş duvar gülleyle kırılır; yumuşak toprak ise onu yutar. Çamura atılan taş gibi.',s=dict(set=1),k=None),
  T('Böylece iki ay süren bir yarış başladı: gündüz top yıkıyor, gece şehir örüyor. 47 günde yaklaşık **5.000 gülle** atıldı, 25 ton barut yakıldı.',yeni=1,a=ob('cubuk',150,230,h=165,w=90,c='#a83232',t='gündüz yıkılan'),b=ob('cubuk',330,230,h=150,w=90,c='#5b4a8a',t='gece örülen'))),
 dict(t='tani',h='Hangi tanığa sorarsın?',tur=[
  dict(z='Soru 1',b='Surların önünde **hangi gün ne olduğunu** gün gün öğrenmek istiyorsun.',a=dict(a=kt(90,140,'Barbaro\nVenedikli\ngemi cerrahı',150,110,'#dfe6f2',z1=16),b=kt(245,140,'Tursun Bey\nOsmanlı\nkâtibi',140,110,'#f6e0d6',z1=16),c=kt(395,140,'Dukas\nşehirde değildi\nsonra yazdı',150,110,'#eee6d2',z1=16)),o=['Barbaro','Tursun Bey','Dukas'],ex='**Nicolò Barbaro** şehirdeydi ve günlük tutuyordu. Tarih için ona, ama Cenevizliler hakkında dikkatle: Venedikliydi, onlardan nefret ediyordu.',no=['','Tursun Bey oradaydı ama olayları yıllar sonra, sultanı överek yazdı.','Dukas kuşatmayı görmedi.']),
  dict(z='Soru 2',b='Osmanlı karargâhında **neler konuşulduğunu** merak ediyorsun.',a=dict(a=kt(90,140,'Barbaro\nVenedikli\ngemi cerrahı',150,110,'#dfe6f2',z1=16),b=kt(245,140,'Tursun Bey\nOsmanlı\nkâtibi',140,110,'#f6e0d6',z1=16),c=kt(395,140,'Dukas\nşehirde değildi\nsonra yazdı',150,110,'#eee6d2',z1=16)),o=['Tursun Bey','Barbaro','Dukas'],ex='İçeriden olan oydu. Yine de sultana yakın biri **neyi yazmaz**, diye sormak gerekir.',no=['','Barbaro surun öteki yanındaydı.','Dukas karargâhta değildi.']),
  dict(z='Soru 3',b='Bir olayı yalnız **Dukas** yazıyor, ötekiler hiç söz etmiyor. Ona nasıl bakarsın?',a=dict(c=kt(240,140,'yalnız Dukas',220,90,'#eee6d2',z1=22)),o=['Olabilir, ama kesin saymam','Yazdıysa doğrudur','Orada değildi, uydurmuştur'],ex='Dukas tanıklarla konuşmuştu; atılacak bir kaynak değil. Ama **tek kaynağa** dayanan olay “olabilir” rafında durur. Birazdan böyle bir kapıyla karşılaşacaksın.',no=['','Yazılmış olmak yetmez; ikinci bir tanık aranır.','Orada olmayan da doğru bilgi toplayabilir.'])]),tag='Yap')

gemi=D('gemi','Zincir ve tepe',9,
 A('Haliç’in kapısı',
  G('Haliç’in ağzına, tahta dubaların taşıdığı dev bir **zincir** gerildi. Halkaları bugün İstanbul müzelerinde. Osmanlı donanması haftalarca önünde bekledi.','fet-zincir'),
  T('20 Nisan. Papa’nın yolladığı üç Ceneviz gemisi ve bir Bizans yük gemisi geliyor. Osmanlı’nın alçak kadırgaları etraflarını sardı, ama yüksek bordalı gemilere **tırmanamadı**.',f=ob('fon',240,145,z=-9,c='#cfe4f0'),d=ob('zemin',240,190,z=-8,c='#5f9ec4'),a=ob('fkadirga',240,220,s=1.25,c='#2f4a7a',kurek=0,an='salla'),b=ob('fkadirga',90,250,s=0.6,an='salla'),c=ob('fkadirga',400,250,s=0.6,an='salla',ters=1)),
  T('Rüzgâr döndü, dört gemi zincirin arkasına geçti. Sultan kıyıda atını **denize sürerek** bağırdı, derler. Şehirde çanlar çaldı. Mehmed iki gün sonra bambaşka bir şey yapacaktı.',b=dict(o=0.35),c=dict(o=0.35),a=dict(x=360))),
 dict(t='fhgemi',h='Bir gecede yetmiş gemi',b='Zincir kırılmıyor. Yol Galata’nın arkasındaki **tepeden**: 1,6 kilometre. 3.000 kişin ve 9 saatlik bir gecen var. Yol yüzeyini ve ekip büyüklüğünü seç. Sade bir hesap.',sol=170,ex='Kızaklar yağlandı, yelkenler açıldı, davullar çaldı. Tophane’den mi, daha kuzeyden mi geçtiler, hâlâ **tartışılıyor**. Hazırlık da büyük ihtimalle bir geceden uzun sürdü.'),
 A('22 Nisan sabahı',
  G('Şehirdekiler uyandığında yetmiş kadar Osmanlı gemisi **Haliç’in içindeydi**. Zonaro’nun tablosu o anı gösteriyor; tablo olaydan 450 yıl sonra yapıldı.','fet-karadan'),
  T('Yeni bir fikir değildi: Venedikliler 1439’da gemilerini dağdan Garda Gölü’ne indirmişti. Yeni olan **ölçüsü ve zamanıydı**.',s=seh(z=1,h=5,yol=1,d=1)),
  T('28 Nisan gecesi savunanlar gemileri yakmayı denedi; plan duyulmuştu, baskın felaketle bitti. Osmanlılar yakalananları **kazığa** oturttu, şehir de 260 Osmanlı esirini surların üstünde öldürdü.',yeni=1,g=GECE,d=ob('zemin',240,200,z=-8,c='#31486a'),a=ob('fkadirga',150,226,s=0.8,c='#2f4a7a',kurek=0),b=ob('daire',190,196,w=20,c='#ff9a3a'),b2=ob('daire',214,180,w=13,c='#ffd257'),c=ob('fkadirga',360,232,s=0.7))),
 dict(t='fhsavun',h='Yeniden paylaştır',b='Gemiler artık **Haliç’te**. Aynı 7.000 kişi, yeni bir cephe. Bu kez herkese yetmeyecek: hangi duvarı ince bırakacağına sen karar ver.',top=70,bas=[24,14,14,10,8],ihtiyac=[24,14,14,16,6],feda=4,sol=[24,14,14,16,2],gem=5,
  ip=['Toplar hâlâ burada','Tek kat sur','Üç kat, uzun hat','Karşısında 70 gemi, sur alçak','Akıntı sert, kıyı kayalık'],
  neden=['Topların karşısı. Burayı inceltmek kapıyı açmaktır.','Tek kat sur ve şimdi Haliç’e de komşu.','Uzun hat; boşluk bırakırsan merdiven dayanır.','1204’te şehre **buradan** girilmişti. Gemiler bu surun dibinde.','Akıntı korur, yine de tamamen boş kalamaz.'],
  ex='Gemiler şehri almadı. Ama savunanları **altı kilometre** daha ince yaydı. Kuşatmanın en akıllı hamlesi, bir duvarı yıkmak değil, bir duvar daha eklemekti.'),
 S('Gemiler Haliç’e indikten sonra denizden büyük bir saldırı yapmadı. Yine de işe yaradılar. Neden?',['Savunan, asker ayırmak zorunda kaldı','Şehrin suyunu kestiler','Zinciri içeriden açtılar'],'Bir tehdidin gerçekleşmesi gerekmez; **ciddiye alınması** yeter. Satrançta da öyledir.'),tag='Yap')

yeralti=D('yeralti','Yerin altı ve masanın üstü',9,
 A('Köstebek savaşı',
  T('Mayıs ortası. Toplar yetmeyince Osmanlılar **lağım** kazmaya başladı: surun altına uzanan bir tünel. Dipte ateş yakılıp direkler kül edilince duvar çökecek.',f=ob('fon',240,60,z=-9,c='#cfe0ea'),z=ob('zemin',240,110,z=-8,c='#8a6a42',h=200),b=ob('fkule',340,112,h=84,duv=90),t=ob('cizgi',30,200,x2=330,y2=200,w=34,c='#2a1c10'),k=kisi(250,216,s=0.4,c='#a83232'),o=ok(120,170,300,170,'surun altına',c='#ffe9a0')),
  T('Kazanların çoğu, Sırbistan’ın Novo Brdo madenlerinden gelen **ustalardı**. Şehirde de bir uzman vardı: Johannes Grant. Tüneli bulup karşısına tünel kazdırdı.',k2=kisi(400,216,s=0.4,c='#5b4a8a'),t2=ob('cizgi',440,200,x2=360,y2=200,w=34,c='#2a1c10',z=-1)),
  T('Tünel nasıl bulunur? Eski bir yöntem: yere **su dolu taslar** koyarsın. Altta kazma vuruldukça su titrer. En çok titreyen, en yakın olandır.',yeni=1,z=ob('zemin',240,150,z=-8,c='#8a6a42',h=200),a=ob('beher',130,150,dol=0.6,c='#7ab6dd',s=0.6),b=ob('beher',240,150,dol=0.6,c='#7ab6dd',s=0.6),c=ob('beher',350,150,dol=0.6,c='#7ab6dd',s=0.6),h=ob('halka',240,122,w=34,c=K,an='nabiz'),t=ob('daire',250,220,w=24,c='#2a1c10'))),
 dict(t='fhlagim',h='Tüneli bul',b='Tasları yerleştir, titreşimi karşılaştır, karşı tüneli **doğru yerden** kaz.',tur=[dict(tas=3,yer=3,ex='Karşı tünel içeri açıldı, ateş ve dumanla kazanlar püskürtüldü.'),dict(tas=3,yer=7.5,ex='Bu kez iki tas neredeyse eşit titredi: tünel ikisinin arasındaydı.'),dict(tas=2,yer=1,ex='Yalnız iki tasın vardı. Titreme azaldıkça uzaklığı tahmin etmek gerekir.')],ex='16–25 Mayıs arasında tünellerin **hepsi** bulundu. Yakalanan iki subay kalanların yerini de söyledi. Yerin altını savunanlar kazandı.'),
 kk('İmparator Konstantinos','21 Mayıs: elçi geldi',
  dict(z='21 Mayıs',b='Sultanın teklifi: şehri bırak; canın, malın ve Mora’daki toprağın senin olsun. Halka **dokunulmayacak**. Yiyecek azalıyor, yardım yok.',a=dict(**ODA,a=biz(130,t='sen'),b=osm(340,t='elçi'),c=ob('balon',340,96,t='Şehri ver, git.')),
   o=[['Kabul et, halkı kurtar','Mümkündü. Belki otuz bin kişi köle olmazdı. Ama teklifin tutulacağından kimse emin değildi ve bin yıllık imparatorluk imzayla biterdi.'],['Vergi öneririm, şehri veremem','Gerçek cevap buydu: “Şehri vermek ne benim ne de bir başkasının elindedir. Hepimiz kendi isteğimizle ölmeye karar verdik.”']]),
  dict(z='27 Mayıs',b='Venedik donanmasını aramaya çıkan küçük tekne döndü. Yirmi gün denizde dolaşmışlar: **kimse gelmiyor**. Kaçabilirlerdi, haber vermek için dönmüşler.',a=dict(b=kisi(340,238,c='#2f5a8a',yuz='uzgun',t='denizci'),c=dict(t='Yelken yok.')),
   o=[['Halka söylerim','İnsanlar o gece Ayasofya’da, ilk kez Latin ve Rum **birlikte** dua etti.','son','Son ayin'],['Saklarım, umutları kırılmasın','Tekneyi bütün liman görmüştü. O gece Ayasofya yine doldu.','son','Saklanamadı']]),
  ex='Teklifin samimi olup olmadığını bilmiyoruz. Bildiğimiz, iki tarafın da vazgeçmenin bedelini **yenilgiden ağır** saydığı.'),
 kk('Sultan II. Mehmed','26 Mayıs: divan toplandı',
  dict(z='26 Mayıs',b='Elli gündür buradasın. Dört saldırı, bütün tüneller başarısız. **Çandarlı Halil Paşa**: “Batı’dan ordu gelebilir. Çekilelim.” **Zağanos Paşa**: “Son bir saldırı.”',a=dict(**ODA,a=kisi(90,238,c='#4a6a4a',sakal=1,sapka='esarp',sc='#f4efe2',t='Halil'),b=osm(240,t='sen'),c=kisi(390,238,c='#7a4a2a',sakal=1,sapka='esarp',sc='#f4efe2',t='Zağanos')),
   o=[['Kuşatmayı kaldırırım','Orduyu ve tahtını belki kurtarırdın. Ama yeniçeriler bir kez daha başarısız bir genç sultanı affetmeyebilirdi.'],['Bütün hatta genel saldırı','Karar bu oldu. Üç gün hazırlık: hendek doldurulacak, merdivenler taşınacak, toplar **tek bir gediğe** bakacak.']]),
  dict(z='28 Mayıs',b='Askere ne vaat edeceksin? Kural, zorla alınan şehirde **üç gün yağma** hakkı.',a=dict(a=ob('kalabalik',110,238,n=10,w=13,c='#a83232'),c=None),
   o=[['Üç günü ilan ederim','İlan edildi; binalar sultanın, taşınır mal ve insanlar askerindi. Sonuçları şehir çok ağır ödeyecekti.','son','Kural uygulandı'],['Yasaklarım, şehir benim olacak','Dönemin ordusu böyle bir emre uymazdı. Yine de sultanın aklında bu vardı; yağmayı erken bitirmeye çalışacaktı.','son','Çağının dışında']]),
  ex='Halil Paşa haklı çıksaydı bugün onu bilge diye anardık. Fetihten birkaç gün sonra **idam edildi**.'),tag='Yap')

son=D('son','29 Mayıs',9,
 A('Gece yarısından sonra',
  T('Yağmurlu bir gecede davullar çaldı. Saat bir buçuk. Saldırı bütün hatta başladı ama ağırlık tek yerdeydi: **Lykos vadisindeki** yıkık sur ve toprak set.',g=GECE,s=seh(sec=0,kamp=1,h=5,z=1,ad=0)),
  T('Karşı tarafta **Giovanni Giustiniani**, Cenevizli bir komutan, 700 zırhlı adamıyla seti tutuyordu. Elli gündür savunmayı ayakta tutan kişi oydu.',yeni=1,g=GECE,z=ob('zemin',240,240,z=-8,c='#4a4030'),d=ob('duvar',240,240,h=56,w=300),k=kisi(200,186,c='#8a919e',sapka='migfer',sc='#aab2bb',t=''),k2=kisi(290,186,c='#8a919e',sapka='migfer',sc='#aab2bb'),y=yazi(200,30,'Giustiniani',17,'#ffffff'))),
 dict(t='isle',h='Üç dalga',b='Sultanın yerindesin. Karşında yorgun ama zırhlı, dar bir yerde duran bir savunma var. **Hangi sırayla** saldırırsın?',a=dict(g=GECE,s=sur(yik=0.8,set=1)),**{'is':[
  dict(t='Hendeği dal ve toprakla doldur',ok='Günlerce sürdü. Artık geçilebiliyor.',a=dict(y=yazi(90,40,'hendek doldu',16,'#ffffff'))),
  dict(t='Düzensiz birlikleri gönder',ok='İki saat dayandılar, ağır kayıp verdiler. Görevleri kazanmak değil, savunanı **yormaktı**.',er='Hendek dolmadan kimse setin dibine varamaz.',a=dict(y=dict(t='1. dalga'),a=ob('kalabalik',60,236,n=6,w=13,c='#8a7a5a'))),
  dict(t='Anadolu askerini gönder',ok='Daha disiplinliler. Büyük bir gülle seti yardı; giren üç yüz kişi geri atıldı.',er='İlk dalga savunanı yormadan düzenli birliği harcama.',a=dict(y=dict(t='2. dalga'),a=dict(c='#5f7a4a'))),
  dict(t='Yeniçerileri gönder',ok='Dinlenmiş, seçme asker. Karşılarındakiler dört saattir aralıksız dövüşüyordu.',er='En iyi birliğini en sona sakla: yorgun düşmana karşı.',a=dict(y=dict(t='3. dalga'),a=dict(c='#a83232')))]},ex='Savunanlar vardiya değiştiremiyordu; kuşatan değiştirebiliyordu. Son saatlerde farkı **dinlenmiş olmak** yarattı.'),
 A('Kırılma anı',
  T('Şafağa doğru **Giustiniani ağır yaralandı** ve gemisine taşınmak istedi. İç surun kapısı onun için açıldı. Adamları komutanlarının gittiğini gördü; çözülme oradan başladı.',g=GECE,z=ob('zemin',240,240,z=-8,c='#4a4030'),d=ob('duvar',330,240,h=90,w=260),k=kisi(200,238,c='#8a919e',yuz='uzgun',r=0),o=ok(230,130,320,130,'geri',c='#ffd257'),l=ob('kalabalik',90,238,n=6,w=14,c='#8a919e')),
  T('Yeniçeriler setin üstüne çıktı, iki surun arasına doldu, sonra iç sura. Güneş doğarken bayraklar burçlardaydı.',k=None,o=None,l=None,b=ob('kalabalik',110,238,n=9,w=14,c='#a83232'),y=ob('cizgi',330,150,x2=330,y2=60,c='#d9c9a0',w=5),y2=kt(362,78,'',60,34,'#c0392b')),
  G('**Konstantinos** imparatorluk işaretlerini çıkarıp son çarpışmaya katıldı, derler. Nasıl öldüğünü kimse kesin bilmiyor; cesedi hiçbir zaman kesin olarak bulunamadı.','fet-konst')),
 dict(t='fmsort',q='Ne kadar biliyoruz?',b='Fetih hakkında en çok anlatılanlar. Kanıtın gücüne göre ayır.',bins=[dict(k='s',n='Tanıklar birleşiyor'),dict(k='t',n='Tartışmalı'),dict(k='e',n='Sonradan eklenmiş')],items=[
  dict(i='⛵',t='Osmanlı gemileri karadan Haliç’e indirildi.',a='s',ex='İki taraftan tanıklar yazıyor. Tartışılan şey **olup olmadığı** değil, güzergâhı ve ne kadar hazırlık istediği.',no='Hem şehirdekiler hem kuşatanlar bunu yazmıştı.'),
  dict(i='🚪',t='Şehir, açık unutulan küçük bir kapı (Kerkoporta) yüzünden düştü.',a='t',ex='Yalnız **Dukas** yazıyor, o da orada değildi. Kazılarda iç surda böyle bir kapıya rastlanmadı.',no='Tek kaynağa dayanan olayı hangi rafa koyuyorduk?'),
  dict(i='🚩',t='Burca ilk bayrağı Ulubatlı Hasan dikti.',a='t',ex='Adı, Sfrantzes’in kitabına **yüz yıl kadar sonra** yapılmış eklemede geçiyor. Kimi tarihçi uydurma diyor, kimi yaşadığına dair belge gösteriyor.',no='Günün tanıkları bu adı vermiyor; ama iş kapanmış da değil.'),
  dict(i='🩸',t='Giustiniani’nin yaralanıp çekilmesi savunmayı dağıttı.',a='s',ex='Venedikli Barbaro korkaklık diyor, başkaları ölümcül yara; ama çekildiğinde ve sonucunda **birleşiyorlar**.',no='Yorumlar farklı, olay aynı.'),
  dict(i='👼',t='Bir melek imparatoru mermere çevirip sakladı; bir gün dönecek.',a='e',ex='Yenilginin ardından doğan bir **halk efsanesi**. Aynı yıllarda Almanya’da da uyuyan bir imparator bekleniyordu.',no='Bunu bir tanık görmüş olabilir mi?'),
  dict(i='📅',t='İnsanlar o sabah “Orta Çağ bitti” dedi.',a='e',ex='“Orta Çağ” adını ve bitiş tarihini **sonraki yüzyılların** tarihçileri koydu. Kimileri 1492’yi, kimileri matbaayı seçer.',no='İçinde yaşadığın çağın adını kim koyar?')]),
 S('Bir romanda fetihten bir sahne okuyorsun: ayrıntılı, heyecanlı, kahramanın adı belli. İlk sorun ne olmalı?',['Bunu ilk kim, kaç yıl sonra yazmış?','Kahraman hangi taraftaymış?','Olay inandırıcı geliyor mu?'],'İnandırıcılık kanıt değildir; iyi uydurulmuş hikâye gerçeğinden daha inandırıcı olur. **Kaynağa ve zamana** bak.'),tag='Yap')

sonra=D('sonra','Şehrin yeni hayatı',9,
 A('O gün ve sonrası',
  T('Asker şehre girince yağma başladı. Yaklaşık **4.000** kişi öldü, **30 bin** kadar insan esir alındı; aileler çadırlarda pazarlıkla ayrıldı. Zaferin bu yüzü de tarihin parçasıdır.',g=ob('fon',240,145,z=-9,c='#5a4f52'),z=ob('zemin',240,246,z=-8,c='#6f6358'),k=ob('kalabalik',240,240,n=13,w=26,c='#8a8078')),
  G('Mehmed öğleden sonra şehre girdi. Zonaro’nun tablosu zaferi parlak gösterir. Bir tarihçiye göre sultan yıkıntıya bakıp “Nasıl bir şehri yağmaya verdik” demiş.','fet-giris'),
  G('Doğruca **Ayasofya’ya** gitti. Bina camiye çevrildi. Mozaiklerin çoğu sonraki yüzyıllarda ince sıvayla örtüldü; sıva onları bugüne **korudu**.','fet-aya'),
  G('O sıvanın altından 1930’larda çıkan bir mozaik: 13. yüzyıldan **Deisis**. Alt yarısı kayıp, yüzler olduğu gibi duruyor.','fet-deesis')),
 A('Boş bir başkent',
  T('Sultanın elinde nüfusu gitmiş, yarısı yıkık bir şehir vardı. Yağmayı birkaç gün içinde bitirdi, kaçanlara “dönün, evleriniz sizin” dedi.',s=seh()),
  T('Kendi payına düşen esirleri Haliç kıyısına yerleştirdi. Yeni bir Rum **patriği** atadı. Anadolu ve Rumeli’den Müslüman, Hristiyan ve Yahudi aileler getirildi; çoğu gönüllü değil, **sürgünle**.',yeni=1,**ODA,a=kisi(70,238,c='#a83232',sapka='esarp',sc='#f4efe2',t='Konya'),b=kisi(180,238,c='#5b4a8a',t='Trabzon'),c=kisi(290,238,c='#4a6a4a',t='Selanik'),d=kisi(400,238,c='#8a6a3a',t='Kefe')),
  T('Çarşı, yani bugünkü **Kapalıçarşı’nın** çekirdeği, saray ve hanlar yapıldı. 1477 sayımında 16 bin kadar hane vardı: yirmi dört yılda iki kattan fazla büyümüştü. Yüz yıl sonra Avrupa’nın en kalabalık şehirlerindendi.',yeni=1,a=ob('cubuk',110,230,h=26,w=80,c='#b5302a',t='1453',d='çok az'),b=ob('cubuk',240,230,h=70,w=80,c='#8a6a9a',t='1477',d='80–100 bin'),c=ob('cubuk',370,230,h=172,w=80,c='#5b4a8a',t='1550’ler',d='400 bin?')),
  T('Adı da bir günde değişmedi. Osmanlı belgeleri yüzyıllarca **Kostantiniyye** yazdı. İstanbul ise fetihten önce de kullanılan, Rumca “şehre” anlamındaki sözden gelir; resmî ad oluşu **1930**.',yeni=1,a=kt(130,110,'Kostantiniyye',190,60,'#eee6d2'),b=kt(350,110,'İstanbul',190,60,'#dfe6f2'),c=yazi(240,200,'ikisi yüzyıllarca yan yana',18,KH))),
 dict(t='tani',h='Gerçekten bu yüzden mi?',tur=[
  dict(z='İddia 1',b='“Fetih ticaret yollarını kapattı; Avrupalılar bu yüzden **Amerika’yı** buldu.”',a=dict(a=kt(130,110,'1415\nPortekiz Afrika’da',190,80,'#dfe6f2',z1=17),b=kt(350,110,'1454\nVenedik anlaşması',190,80,'#f6e0d6',z1=17)),o=['En fazla küçük bir payı var','Evet, asıl neden budur','Hayır, hiçbir ilgisi yok'],ex='Portekizliler Afrika kıyısında **1415’ten beri** ilerliyordu. Venedik de daha 1454’te sultanla yeni ticaret anlaşması yaptı. Yollar kapanmadı; pahalandı ve el değiştirdi.',no=['','Keşifler fetihten kırk yıl önce başlamıştı.','Doğu ticaretinin pahalanması yeni yol arayanları destekledi.']),
  dict(z='İddia 2',b='“Kaçan Bizanslı bilginler **Rönesans’ı** başlattı.”',a=dict(a=kt(130,110,'1396\nilk Rum hoca Floransa’da',210,80,'#dfe6f2',z1=16),b=kt(360,110,'1453\nyeni bir dalga',180,80,'#f6e0d6',z1=17)),o=['Başlatmadı, hızlandırdı','Evet, onlarla başladı','Hayır, kimse kaçmadı'],ex='Floransa daha **1396’da** bir Bizanslı hocayı Yunanca öğretsin diye çağırmıştı. Fetih yeni bilginler ve kitaplar getirdi; ateş çoktan yanıyordu.',no=['','Yarım yüzyıl önce başlamıştı.','Argyropulos ve Laskaris gibi adlar İtalya’ya geçti.']),
  dict(z='İddia 3',b='“Büyük toplar, yüksek taş surların **devrini** kapattı.”',a=dict(s=sur(yik=0.7)),o=['Büyük ölçüde doğru','Yanlış, sur çok az hasar gördü','Yanlış, toplar yeni değildi'],ex='Toplar yeni değildi ama bu ölçüsü yeniydi. Sonraki yüzyılda kaleler **alçaldı, kalınlaştı** ve toprakla doldu. Tek başına topun yetmediğini, son sözü yine piyadenin söylediğini de unutma.',no=['','Surda dokuz büyük gedik açılmıştı.','Yeni olan ölçü ve süreydi.'])]),
 A('Bugün gez',
  T('**Topkapı–Edirnekapı** arasındaki surlarda yürü: hendek yer yer bostan, iç sur 12 metre. Vatan Caddesi tam **Lykos vadisinden** geçer.',s=seh(sec=0)),
  G('Zincirin halkalarını İstanbul Arkeoloji ve Deniz müzelerinde ararsın. Boğaz’dan geçerken Rumelihisarı’na bak: dört ayda yapılmış bir kale için fazla sağlam.','fet-hisar',[0.5,0.5,1.4])),tag='Yap')

GEZ=sonra['steps'].pop()['beats'][1:]
yaz(ID,[
 ('Bölüm 1: Bin yıllık bilmece','Şehir, surları, yirmi başarısız deneme ve masadaki sekiz kişi.',[sehir,EK.eski,EK.kimler]),
 ('Bölüm 2: Hazırlık','Boğaz’daki kilit, ordunun midesi, yetişmeyen yardım.',[hazir,EK.hisar,EK.ikmal,EK.haber]),
 ('Bölüm 3: Elli üç gün','Toplar, gemiler, tüneller ve surun içindeki hayat.',[top,gemi,yeralti,EK.iceride]),
 ('Bölüm 4: 29 Mayıs','Son gece, efsaneler ve haziranın ilk haftası.',[son,EK.ertesi]),
 ('Bölüm 5: Yeni başkent','Boş şehri doldurmak, dünyaya yayılan haber, surlarda yürüyüş, sınav.',[sonra,EK.kur_,EK.dunya,EK.yuru(GEZ),EK.sinav])],harita=EK.H,
 sub='Bin yıldır alınamayan bir şehir, 7.000 savunucu ve 21 yaşında bir sultan. Surları paylaştır, topa nişan al, Boğaz’a kaleyi sen yerleştir, orduyu doyur, gemileri tepeden aşır; sonra boş şehri 1477’ye kadar doldur.',
 review=EK.REV+[dict(k='Kara surlarının üç katı',v='Hendek, dış sur, 12 metrelik iç sur.'),dict(k='Boğazkesen neden yapıldı?',v='Karadeniz’den gelecek yardımı kesmek için; 1452’de dört ay kadar sürdü.'),dict(k='Toprak set neden dayandı?',v='Yumuşak toprak gülleyi yuttu; taş ise kırılıyordu.'),dict(k='Gemiler karadan inince ne değişti?',v='Savunanlar Haliç surlarına da asker ayırdı, her yer inceldi.'),dict(k='Kerkoporta kapısı',v='Yalnız Dukas yazar, orada değildi; tartışmalı.'),dict(k='Ulubatlı Hasan',v='Adı yaklaşık yüz yıl sonraki bir eklemede geçer; tarihçiler anlaşamıyor.'),dict(k='İstanbul adı',v='Rumca “şehre” sözünden; fetihten önce de vardı, 1930’da resmî oldu.')])
