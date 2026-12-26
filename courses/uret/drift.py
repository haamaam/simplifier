from kur import *
E=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/drift.eski.json',encoding='utf-8'))
AS=dict(k='fon',x=240,y=145,c='#5d6166',z=-9);W='#fff';SA='#ffd86b';KR='#ff9a85';MV='#8fd0ff'
def oto(x,y,r=0,**k): return dict(dict(k='oto',x=x,y=y,r=r),**k)

neden=D('tutus','Araba neden kayar?',9,
 A('Aynı refleks, iki yer',
  G('Bu araba kaza yapmıyor. Sürücü arka tekerlekleri bilerek kaydırdı, araç yan yan gidiyor ve kontrol tamamen onda. Buna **drift** denir.','dri-e36'),
  G('Ön tekerleklere bak: araç bir yana dönerken onlar **öbür yana** çevrili. Kursun sonunda bunun nedenini bileceksin.','dri-s15',[0.5,0.6,1.8]),
  T('Trafikte drift yapmayacaksın. Ama kışın buzlu bir yolda arabanın arkası kayarsa kurtaracak olan **tam da bu hareket**. Onu ekranda öğreneceğiz.',f=dict(AS,c='#dfe7ec'),y=ob('duzyol',0,150),a=oto(230,150,-24,fw=26),o=ok(196,196,176,246,'arka kaydı',c='#c0392b',tx=66,ty=8))),
 A('Lastiğin gücü sınırlı',
  T('Arabayı yola bağlayan tek şey dört lastiğin yere değen kısmı. Her biri kabaca **avucun kadar**.',f=AS,a=oto(240,140,-90,s=1.5),d1=ob('halka',214,104,w=17,c=SA),d2=ob('halka',266,104,w=17,c=SA),d3=ob('halka',214,178,w=17,c=SA),d4=ob('halka',266,178,w=17,c=SA)),
  T('Bu küçücük alanın tutma gücü sınırlı. Düz yolda gücün hepsini hızlanmaya ya da frene harcayabilirsin.',yeni=1,f=AS,a=oto(240,90),p=ob('pay',240,210,g=80,d=0),y=yazi(240,258,'lastiğin tutma gücü',16,W)),
  T('Virajda dönmek de güç ister. Dönerken fren yaparsan ikisi **aynı kutuyu** paylaşır. Kutu yetiyorsa sorun yok.',a=dict(r=-14,fw=-18),p=dict(g=35,d=50)),
  T('Kutu taşarsa lastik tutunamaz ve **kayar**. Bütün kaymaların nedeni budur: aynı anda fazla şey istemek.',p=dict(g=55,d=62),a=dict(an='titre'),y=dict(t='sınır aşıldı!',c=KR))),
 dict(t='info',h='Sınırı parmağınla bul',b='Noktayı sürükle: yukarı gaz, aşağı fren, yanlar dönüş. Çember lastiğin gücü. Önce yalnız fren yap, sonra frendeyken dönmeye çalış.',w='dfgrip'),
 A('İki türlü kayma var',
  T('**Önden kayma.** Virajda fren çok gelince ön lastikler kayar. Direksiyonu çeviriyorsun ama araba **dinlemiyor**, dümdüz gidiyor.',f=dict(AS,c='#6f9a5f'),v=ob('viraj',0,0),a=oto(120,176,-42,fw=30,f=dict(x=30,y=262,r=-72)),o=ok(150,146,226,60,'araba buraya gidiyor',c='#ffd0c4',tx=-80,ty=-34,w=5)),
  T('Çoğu kişi panikle direksiyonu daha çok çevirir. Yanlış: kayan lastikten daha fazlasını istiyorsun. **Gazı ya da freni yumuşak bırak**; ön lastik yeniden tutar ve araba döner.',a=dict(x=210,y=112,r=-24,fw=12),o=None,t=ob('tik',330,40,w=14)),
  T('**Arkadan kayma.** Bu kez arka lastikler kaydı. Arka dışarı savrulur, burun içeri döner. Bırakırsan araba kendi çevresinde döner.',yeni=1,f=dict(AS,c='#6f9a5f'),v=ob('viraj',0,0),a=oto(200,116,16,fw=0,duman=1,f=dict(x=90,y=200,r=-50)),o=ok(152,94,112,52,'arka dışarı',c='#ffd0c4',tx=-62,ty=8,w=5)),
  T('Bunun ilacı **karşı direksiyon**. Yani direksiyonu arkanın kaydığı yana çevirmek. Şimdi bunu adım adım yapacağız.',a=dict(fw=-40),o=None,y=yazi(330,190,'ön tekerlekler\ngidilen yöne bakıyor',16,W))),
 S('Yağmurda viraja hızlı girdin. Direksiyonu çeviriyorsun ama araba düz gidiyor. İlk işin ne?',['Gazı yumuşakça bırakırım, direksiyonu daha fazla çevirmem','Direksiyonu sonuna kadar çevirip frene asılırım','Arka kaydığı için karşı direksiyon veririm'],'Kayan ön lastiklerdi; onlardan daha azını istemek gerekir. Karşı direksiyon arkadan kaymanın ilacı.'))

yakala=D('yakala','Kaydır, yakala, topla',10,
 A('Karşı direksiyon',
  T('Araba düz gidiyor. Bakış yönü ile gidiş yönü **aynı**.',f=AS,y=ob('duzyol',0,150,c='#4f5358'),a=oto(130,150),o=ok(180,150,330,150,'gidiş',c=MV,w=5)),
  T('Arka sağa kaydı, burun sola döndü. Ama araba hâlâ **eski yönüne** gidiyor. Aradaki bu açıya **drift açısı** denir.',a=dict(r=-32),b=ok(176,120,270,62,'burnun baktığı yön',c=W,tx=-62,ty=-22)),
  T('Ön tekerlekleri gidiş yönüne çevir: burun sola döndüyse direksiyonu **sağa**. Ön lastikler yeniden tutunur ve burnu geri çeker.',a=dict(fw=32)),
  T('Araba doğrulurken en çok unutulan adım: **direksiyonu ortaya geri getir**. Hâlâ sağa çevriliyse araba bu kez sağa savrulur.',a=dict(r=-6,fw=6,x=130),b=None,y2=yazi(240,250,'doğruldukça direksiyonu ortala',17,SA)),
  T('Buzlu yol kazalarının çoğu ilk kaymada değil, bu **ikinci savrulmada** olur. İlkini yakalayıp sevinen sürücü direksiyonu geç toplar.',a=dict(x=300,y=176,r=40,fw=20),o=None,y2=dict(t='geç toplandı: öbür yana savruldu',c=KR))),
 dict(t='drift',task='kurtar',q='Buzlu yol',b='Düz gidiyorsun, birazdan arka **sağa** kayacak ve burun sola dönecek. Yakala, sonra direksiyonu ortala. Ağır çekimde; yolda kal.',mu=0.35,v0=14,side=1,y0=0,T=14,hiz=0.55,ex='İki hareket: kaydığı yana çevir, doğrulurken geri getir. İkincisi birincisi kadar önemli.'),
 dict(t='drift',task='kurtar',q='Bu kez öbür yana, daha hızlı',b='Arka **sola** kayacak. Gerçek hıza daha yakın.',mu=0.35,v0=15,side=-1,y0=0,T=12,hiz=0.8,ex='Düşünmeye vakit yok, bu yüzden refleks olması gerekir. Gerçek arabada da bunu kapalı kayma pistinde, eğitmenle çalışırlar.'),
 dict(t='info',h='Drift ekranını tanı',b='Şimdi pistteyiz. Araba **arkadan itişli**: gaz yalnız arka tekerlekleri döndürür. Numaralara bak, sonra kendin kaydıracaksın.',w='dffig',fig='tour'),
 dict(E['kick'],q='Bu kez sen kaydır',b='Direksiyonu sola çevir, gaza sonuna kadar bas: arka lastiğe fazla güç gider ve kayar. Açı 25 dereceyi geçince karşı direksiyon ver, gazı azalt, düzelt.'),tag='Yap')

basla=D('elfreni','Kaymayı başlatmanın yolları',8,
 A('Ağırlık kimin üstünde?',
  T('Araba dururken ağırlığı dört lastiğe dağılır. Üstünde ağırlık olan lastik **daha iyi tutunur**.',f=AS,a=oto(240,140,on1=3,ark1=3,s=1.4),y=yazi(240,230,'ön ve arka dengede',17,W)),
  T('Fren yapınca herkes öne doğru eğilir ya; arabanın ağırlığı da öne gider. Ön lastikler tutar, **arka hafifler**.',a=dict(on1=7,ark1=0),o=ok(180,60,300,60,'fren: ağırlık öne',c=SA,w=6),y=dict(t='arka hafif: kaymaya hazır')),
  T('Yağmurlu virajda gazı **birden** kesmek bu yüzden tehlikelidir: arka tam dönerken hafifler. Gazı bırakacaksan yumuşak bırak.',a=dict(r=-20,duman=1),o=None,y=dict(t='gaz aniden kesildi: arka gitti',c=KR)),
  T('Drift sürücüsü aynı şeyi bilerek yapar: viraja girerken gazı kısa keser, arkayı hafifletir ve kaydırır.',a=dict(r=-38,fw=34),y=dict(t='bilerek yapınca: giriş tekniği',c='#9fe0a8'))),
 A('El freni, debriyaj ve çekiş',
  T('**El freni** çoğu arabada yalnız arka tekerlekleri kilitler. Kilitli lastik yana tutunamaz; arka hemen savrulur. Kısa bir çekiş yeter.',f=AS,a=oto(240,140,-12,kil=1,s=1.4,duman=1),o=ok(150,170,96,206,'arka savrulur',c=KR,tx=6,ty=40)),
  T('**Debriyaj vurma**: viraj içinde debriyaja bir an basıp motoru hızlandırır, birden bırakırsın. Biriken güç arka tekere **bir vuruşta** gelir ve lastik kopar. Yarışçıların en çok kullandığı yol budur; debriyajı da çabuk bitirir.',yeni=1,f=AS,a=oto(240,140,-20,guc='arka',duman=1,s=1.4),b=yazi(240,250,'güç bir anda gelir',17,'#ffe08a')),
  T('Güç hangi tekerlekte? **Arkadan itişli** arabada gaz arkayı döndürür: kayan arkayı gazla kaydırmaya devam edersin.',yeni=1,f=AS,a=oto(130,130,-30,guc='arka',duman=1,fw=28,t='arkadan itişli'),b=yazi(130,240,'gaz = kaymaya devam',16,'#9fe0a8')),
  T('**Önden çekişli** arabada gaz önü çeker, araba düzelir. Arka bir an kayar ama tutamazsın. Yoldaki arabaların çoğu böyledir; drift arabaları bu yüzden arkadan itişlidir.',c=oto(350,130,-6,guc='on',t='önden çekişli'),d=yazi(350,240,'gaz = düzelir',16,SA))),
 dict(E['hb'],b='Daha hızlısın. Direksiyonu çevir, **EL FRENİ**’ne kısa bas; açı 30 dereceyi geçince karşı direksiyonla düzelt.'),tag='Yap')

tut=D('tut','Açıyı tut',11,
 A('Gaz açıyı, direksiyon yolu belirler',
  T('Araba kayıyor ve sen durdurmak istemiyorsun. **Az gaz:** arka lastikler yeniden tutunur, açı kapanır, drift biter.',f=AS,a=oto(150,140,-14,fw=12,s=1.2),y=yazi(150,230,'az gaz: açı kapanır',16,W)),
  T('**Çok gaz:** arka iyice savrulur, açı büyür. Fazla kaçırırsan araba fırıldak gibi döner.',b=oto(350,140,-74,fw=40,duman=1,s=1.2),y2=yazi(350,230,'çok gaz: açı büyür',16,KR)),
  T('Arada bir denge var. Sağ ayak açıyı ayarlar, eller ise arabanın **gideceği yolu**. Ön tekerlekler hep gitmek istediğin yere bakar.',a=None,y=None,b=dict(x=240,r=-40,fw=38),y2=dict(x=240,t='denge: yan yan bir çember'),o=ok(292,120,420,112,'gidiş',c=MV,w=5))),
 dict(E['hold'],b='Sola kaydır ve ibreyi yeşil bölgede toplam 4 saniye tut. Açı büyüyorsa gazı azalt, küçülüyorsa gaz ver.'),
 dict(E['circle'],b='Aynı dengeyi koruyarak araba tam bir tur dönsün.'),
 A('Bir yandan öbür yana',
  T('Sola kayıyorsun, sıradaki viraj sağa. Kaymayı durdurup yeniden başlatmak yerine arabayı **sarkaç** gibi kullanırsın.',f=AS,a=oto(120,190,-60,fw=40,duman=1)),
  T('Gazı bir an kes: ağırlık öne biner, araba doğrulmak ister ve hızla öbür yana döner.',a=dict(x=230,y=140,r=-20,fw=0,duman=0),y=yazi(240,40,'gaz kes',18,SA)),
  T('Tam o anda direksiyonu geçir ve yeniden gaz ver. Savrulma artık **sağa**; bunu yeni drifte çevirdin.',a=dict(x=350,y=130,r=42,fw=-38,duman=1),y=dict(t='yeni yöne gaz',c='#9fe0a8'))),
 dict(E['trans'],b='Sola drift et, 1,2 saniye tut. Gazı kes, sağa geç, orada da 1,2 saniye tut.'),tag='Yap')

kultur=D('gercek','Dağ yolundan pistlere',8,
 A('Nereden çıktı?',
  G('1970’lerin Japonya’sı. Gençler gece dağ yollarında (**touge**) yarışıyor. Virajı en hızlı alan değil, en gösterişli kayan konuşulmaya başlıyor.','dri-dag'),
  G('**Keiichi Tsuchiya** o yollardan çıkıp yarış pilotu oldu, kaymayı yarışa taşıdı. 1987’de çektiği video öyle ünlendi ki “Drift Kralı” diye anıldı; o videonun ardından ehliyeti geçici olarak elinden alındı.','dri-dag',[0.5,0.6,1.5]),
  G('1995’te bir çizgi roman, dağ yolunda gece tofu dağıtan bir genci anlattı: “Initial D”. Çizgi roman ve çizgi film, eski ve ucuz arabaları bir kuşağın hayali yaptı.','dri-ebisu')),
 A('Birinci kim olur?',
  G('Drift yarışında **en hızlı kazanmaz**. Hakemler puan verir: çizilen yola ne kadar sadıksın, açın ne kadar büyük, hareketlerin ne kadar akıcı?','dri-lexus'),
  T('Pistte **dokunma noktaları** vardır: arabanın burnu birinin, arkası ötekinin dibinden geçmeli. Duvara santimle yaklaşan puan toplar.',f=AS,d=ob('duvar',240,40,w=460,h=28),a=oto(250,92,24,fw=-30,duman=1),n1=ob('halka',210,62,w=16,c=SA),n2=ob('halka',360,220,w=16,c=SA),y=yazi(360,256,'sıradaki nokta',15,SA)),
  T('Finalde ikişer ikişer çıkılır: **tandem**. Öndeki kusursuz bir çizgi çizer, arkadaki ona yapışık kalıp aynısını yapmaya çalışır. Sonra yer değiştirirler.',yeni=1,f=AS,a=oto(300,110,-38,fw=36,duman=1,t='öndeki'),b=oto(180,180,-42,fw=36,duman=1,c='#d9534a',t='takipçi'))),
 A('Bir drift arabasında ne farklı?',
  T('**Kilitli diferansiyel.** Normal arabada iki arka tekerlek ayrı hızda dönebilir; virajda içteki boşa döner, güç kaçar. Driftte ikisi birlikte dönsün istenir.',f=AS,a=oto(240,130,-90,s=1.6,guc='arka'),y=yazi(240,258,'iki arka tekerlek birlikte',16,W)),
  T('**Büyük direksiyon açısı.** Karşı direksiyonu daha çok verebilmek için ön tekerlekler normalden fazla döner.',a=dict(fw=50,guc=''),y=dict(t='ön tekerlek: normalden çok döner')),
  T('**ESP kapalı.** ESP kaymayı sezer, tek tek tekerleklere fren yapıp gücü keser. Pistte kapatılır. **Yolda asla kapatma**: seni senden hızlı kurtarır.',a=dict(fw=0),y=dict(t='yolda ESP hep açık',c='#9fe0a8'),t=ob('tik',330,130,w=16))),
 A('Yasal ve gerçek hayat',
  T('Türkiye’de trafikte drift yasak: yüksek para cezası, ehliyete ve araca el koyma. Yeri kapalı pist. Birçok kentte **drift okulu** ve **ileri sürüş** eğitimi var.',zem=ZEMIN,p=ob('kutu',120,130,w=170,h=90,t='trafik\nyasak, tehlikeli',c='#f6d9cf'),q=ob('kutu',350,130,w=190,h=90,t='kapalı pist\neğitmen, kask',c='#dcefdf')),
  T('Yolda arkan kayarsa: **1)** direksiyonu kaydığı yana çevir, **2)** gazı yumuşak bırak, **3)** doğrulurken direksiyonu topla. Gözün gitmek istediğin yerde olsun; araba baktığın yere gider.',yeni=1,f=dict(AS,c='#dfe7ec'),y=ob('duzyol',0,150),a=oto(170,150,-18,fw=20),k=ok(225,150,430,150,'buraya bak',c='#ffe45c',w=6))))

yaz('drift',[('Bölüm 1: Kaymak ve kurtarmak','Lastiğin sınırı, buzlu yolda yakalamak',[neden,yakala]),('Bölüm 2: Kaymayı tutmak','Başlatmak, dengelemek, kültürü',[basla,tut,kultur])],
 sub='Araba neden kayar, buzlu yolda nasıl kurtarılır, bir sürücü yan yan nasıl gider? Önce kaymayı yakala, sonra pistte bilerek kaydır.',
 review=[dict(k='Lastik neden kayar?',v='Tutma gücü sınırlı. Aynı anda fazla fren ya da gaz ve dönüş istersen sınır aşılır.'),dict(k='Önden kayma',v='Direksiyonu çeviriyorsun ama araba düz gidiyor: gazı ya da freni yumuşak bırak, daha fazla çevirme.'),dict(k='Arkadan kayma',v='Direksiyonu arkanın kaydığı yana çevir; araba doğrulurken hemen ortala.'),dict(k='İkinci savrulma',v='Karşı direksiyonu geç toplayınca araba öbür yana savrulur; buz kazalarının çoğu budur.'),dict(k='Gazı aniden kesmek',v='Ağırlık öne biner, arka hafifler ve kayar.'),dict(k='Driftte gaz ve direksiyon',v='Gaz açıyı, direksiyon gidilen yolu belirler.'),dict(k='Drift yarışını kim kazanır?',v='En hızlı değil; çizgi, açı ve akıcılıkta en çok puanı alan.')])
