from kur import *
import tamir_ek as EK
K='#b5302a';Y='#2f7d43';OR='#b85a00';M='#2f6fa3';G1='#4a463e'
ID='ev-tamiri'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Evde tamirat',sub='',cat='kultur',icon='🛠️',theme='mavi',hero='tamir',flag=True,review=[],units=[]),ensure_ascii=False))
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
ODA=dict(zf=ob('fon',240,145,z=-9,c='#efe6d6'),zz=ob('zemin',240,240,z=-8,c='#b89a72'))
def mus(**k): return dict(dict(k='tmmusluk',x=240,y=150),**k)
def sif(**k): return dict(dict(k='tmsifon',x=230,y=165),**k)
def rez(**k): return dict(dict(k='tmrez',x=240,y=145),**k)
def duv(x,y=130,/,**k): return dict(dict(k='tmduvar',x=x,y=y),**k)
def cat(x,y,tur,t='',**k): return dict(dict(k='tmcatlak',x=x,y=y,tur=tur),**({'t':t} if t else {}),**k)

vana=D('vana','Önce vanayı bul',8,
 A('Gece ikide su',
  T('Lavabonun altındaki hortum patladı. Dakikada **on beş yirmi litre** su yere akıyor. Usta en erken bir saatte gelir. Ne yaparsın?',**ODA,k=kisi(130,240,c='#5b6b8c',yuz='saskin',t='sen'),l=ob('kutu',350,150,w=130,h=20,c='#fff'),s=ob('kutu',350,238,w=170,h=12,c='#8cc8ea',cc='#8cc8ea'),d=ob('daire',350,196,w=9,c='#3f9fe0',an='zipla')),
  T('Tek doğru cevap var: **vanayı kapatmak**. Evdeki en değerli tamir bilgisi budur ve öğrenmesi bir dakika sürer.',s=None,d=None,k=dict(yuz=''),t=ob('tik',350,90,w=22)),
  T('Bu kurs bir evin en sık beş derdini anlatıyor: damlayan musluk, tıkanan gider, susmayan rezervuar, duvardan düşen raf, dökülen boya. Her birinde önce **arızayı bulacak**, sonra tek bir şeyi onaracaksın.',yeni=1,a=kt(90,90,'musluk',120,54,'#cfe6f5'),b=kt(240,90,'gider',120,54,'#d9f0dd'),c=kt(390,90,'rezervuar',130,54,'#cfe6f5'),d=kt(165,180,'duvar',120,54,'#f2d9a8'),e=kt(315,180,'boya',120,54,'#e8dcf2'))),
 A('Üç vana',
  T('**Ara vana**: her musluğun ve rezervuarın altındaki küçük vana. Yalnız o noktanın suyunu keser. Evin geri kalanı çalışır.',m=mus(),h=ob('halka',216,262,w=22,c=OR)),
  T('**Daire vanası**: girişte, banyoda ya da mutfak dolabında olur. Bütün evi keser. Saat yönünde çevirince kapanır.',yeni=1,**ODA,b=ob('kutu',240,140,w=260,h=30,c='#c9ced6'),v=ob('daire',240,140,w=26,c='#c8372d',t='↻',z1=24),y=yazi(240,206,'saat yönü: kapanır',18,K)),
  T('**Sayaç vanası**: daire vanası tutmuyorsa sayacın yanındaki son çare. Bugün kalk, **üçünü de bul**, birer kez çevirip dene. Yıllardır dokunulmayan vana sıkışır.',v=dict(t='1 2 3',z1=14),y=dict(t='yılda bir çevir ki sıkışmasın',c=Y))),
 A('Senin sınırın',
  T('Bu kurstaki işlerde yanlış yaparsan en kötü ihtimalle **su** akar. Üç yerde yanlış can alır: **gaz borusu**, **elektrik panosu**, üst katları taşıyan **taşıyıcı duvar**. Bunlar ustanın işi.',a=kt(90,120,'gaz',120,64,'#f8ded8'),b=kt(240,120,'elektrik\npanosu',130,64,'#f8ded8'),c=kt(395,120,'taşıyıcı\nduvar',130,64,'#f8ded8')),
  T('**Kör tapa**: borunun ağzına elle vidalanan küçük kapak. Hortumu ya da musluğu çıkardığın yeri kapatır. Birkaç liradır; bir tanesi çekmecede dursun.',yeni=1,a=ob('kutu',150,130,w=180,h=40,c='#c9ced6',t='boru ucu',z1=16),b=ob('kutu',330,130,w=46,h=62,c='#d9a62c'),o=ok(300,130,250,130,c=OR),y=yazi(330,190,'kör tapa',18,OR))),
 karar('Hortum patladı',
  dict(z='02.10',b='Banyonun altından su fışkırıyor. Lavabonun ara vanası elinde **dönmüyor**, kireç tutmuş.',a=dict(**ODA,k=kisi(130,240,c='#5b6b8c',yuz='saskin',t='sen'),s=ob('kutu',350,238,w=150,h=12,c='#8cc8ea',cc='#8cc8ea'),l=ob('kutu',350,150,w=130,h=20,c='#fff')),
   o=[['Daire vanasını kapatırım','Bir dakika sürdü. Su kesildi.'],['Penseyle ara vanayı zorlarım','Eski vana kırıldı. Artık daha geniş bir delikten akıyor; yine daire vanasına koştun.']]),
  dict(z='02.15',b='Su durdu ama yerde göl var. Suyun içinden bir **uzatma kablosu** geçiyor.',a=dict(s=dict(w=230),u=ob('cizgi',250,236,x2=450,y2=228,c='#1d1d22',w=6)),
   o=[['Önce sigortayı kapatırım','Doğru sıra. Islak zeminde fişe dokunulmaz; sigorta kuru yerdedir.'],['Fişi hemen çekerim','Şansın yaver gitti. Islak ayakla prize uzanmak evdeki en tehlikeli hareketlerden biridir.']]),
  dict(z='02.30',b='Her yer kurudu. Yeni hortum yarın alınacak. Kız kardeşin duş almak istiyor.',a=dict(s=None,u=None,g=kisi(330,240,c='#c8773a',kad=1,uzun=1,t='kardeşin')),
   o=[['Lavabo ağzını kör tapayla kapatıp suyu açarım','Beş liralık bir kör tapa. Evin geri kalanı sabaha kadar çalıştı.','son','Usta işi'],['Bütün gece susuz kalırız','Olur, ama mutfak çekmecesinde duran bir **kör tapa** herkesi kurtarırdı.','son','Yarına kadar']]),
  ex='Sıra: **suyu kes, elektriği kes, kurula, sonra düşün.**'),tag='Yap')

musluk=D('musluk','Damlayan musluk',9,
 A('Damla nereden?',
  G('Saniyede bir damla azımsanır. Damlanın büyüklüğüne göre günde **5–20 litre** su demektir; sıcak suysa faturaya gaz da eklenir.','tmr-damla'),
  T('Tek kollu muslukların içinde bir **kartuş** vardır: sıcakla soğuğu karıştıran iki seramik disk. Disk çizilince musluk ağzından damlar.',m=mus(sec='kartus')),
  T('Kolun hemen altındaki halka **bilezik**. Kartuşu yuvasına bastırır. Gevşerse kartuş oynar ve musluk açıkken su kolun dibinden çıkar.',m=dict(sec=''),h=ob('halka',215,101,w=26,h=6,c=OR)),
  G('İki kollu eski musluklarda disk yerine vidalı bir **iç takım** ve ucunda lastik conta var. Damlatan çoğu zaman yalnız o contadır.','tmr-eski'),
  T('Ağzındaki süzgecin adı **perlatör**. Suya hava karıştırır. Kireç tutunca su yana sıçrar ya da cılız akar. Bozuk değil, kirlidir; **sirke** kireci çözer.',yeni=1,m=mus(sec='perlator')),
  T('Su kesilip geri gelince borunun dibindeki **pas ve kum** yola çıkar. Perlatörün ince süzgeci bunları yakalar ve tıkanır.',m=dict(t='süzgeç pası tutar'))),
 dict(t='tani',h='Hangi parça?',tur=[
  dict(b='Kol tamamen kapalı. Su **musluğun ağzından** damlıyor.',a=dict(m=mus(dam='agiz')),o=['Kartuş aşınmış','Perlatör kireçlenmiş','Alttaki hortum gevşemiş'],ex='Kapalıyken geçen su, onu kapatan parçanın işidir. **Kartuş** değişir; musluğun markası ve çapı (35 ya da 40 mm) lazım, eskisini söküp yanında götür.',no=['','Perlatör suyu tutmaz, yalnız biçimler.','Hortum gevşek olsa dolabın içi ıslanırdı.']),
  dict(b='Su yalnız musluk **açıkken** ve **kolun dibinden** sızıyor.',a=dict(m=mus(dam='kol')),o=['Kolun altı gevşek','Perlatör kireçli','Musluk çatlamış'],ex='Kolun altındaki **bilezik** kartuşu bastırır. Önce onu sık; yetmezse kartuşun lastikleri yaşlanmıştır.',no=['','Perlatör musluğun ucundadır.','Çatlak kapalıyken de sızdırırdı.']),
  dict(b='Mutfakta su eskisinden **çok cılız**, bir de yana sıçrıyor. Banyoda basınç normal.',a=dict(m=mus(sec='perlator')),o=['Perlatörü sirkeye koyarım','Kartuşu yenisiyle değiştiririm','Su idaresini ararım'],ex='Elle ya da bezle sökülür. Bir gece **sirkede** kalınca kireç çözülür. En ucuz tamir budur ve usta bunun için gelmez.',no=['','Kartuş akışı kısabilir ama suyu yana sıçratmaz.','Banyoda basınç normal; şebekede sorun yok.'])]),
 dict(t='isle',h='Kartuşu değiştir',b='Yeni kartuş elinde. **Doğru sırayla** yap.',a=dict(m=mus(dam='agiz')),**{'is':[
  dict(t='Alttaki iki ara vanayı kapat',ok='Musluğu açıp içindeki suyu boşalttın.',a=dict(m=dict(dam='',t='su kesildi'))),
  dict(t='Lavabo deliğini bezle kapat',ok='Küçük vida gidere kaçarsa bütün iş durur.',er='Önce su. Kartuşu sökünce tavana fışkırır.',a=dict(m=dict(t='delik kapalı'))),
  dict(t='Koldaki kapağı kaldır, vidayı sök',ok='Kırmızı mavi küçük kapağın altında, altıgen anahtarla (alyan) dönen bir vida varmış.',er='Vida düşebilir; önce deliği kapat.',a=dict(m=dict(t='kol çıktı'))),
  dict(t='Bileziği çöz, eski kartuşu çıkar',ok='Fotoğrafını çektin: altındaki iki çıkıntı **hangi yöne** bakıyor?',er='Kol yerindeyken bilezik görünmez.',a=dict(m=dict(ic=0,sec='kartus',t='yuva boş'))),
  dict(t='Yuvayı sil, yenisini aynı yönde oturt',ok='Çıkıntılar deliklere oturdu. Ters takılsa sıcakla soğuk yer değiştirirdi.',er='Eski kartuş hâlâ içeride.',a=dict(m=dict(ic=1,t='yeni kartuş'))),
  dict(t='Topla, vanaları yavaşça aç',ok='Beş dakika bekledin: ne ağızdan ne dipten damla var.',er='Kartuş takılmadan su verilmez.',a=dict(m=dict(sec='',t='kuru')))]},ex='Parça birkaç yüz lira, iş yarım saat. En kritik an sökmek değil, sökmeden önce çektiğin **fotoğraf**.'),
 S('Mahallede su kesilmişti, şimdi geldi. Musluğu açtın, kahverengi akıyor. En doğrusu?',['Perlatörü söküp bir dakika akıtırım','Kartuşu hemen yenisiyle değiştiririm','Musluğu kapatıp yarını beklerim'],'Pas akıp gider. Perlatör yerinde olsaydı hepsi onun süzgecine dolardı. Kartuşta bir sorun yok; beklersen pas boruda yine çöker.'),tag='Yap')

gider=D('gider','Tıkalı gider',9,
 A('Kıvrımdaki su',
  T('Lavabonun altındaki kıvrım süs değildir. İçinde hep **bir bardak su** durur. O su, kanalizasyon kokusunu tutan kapıdır. Adı **sifon**.',s=sif(su=1)),
  G('Seninki kıvrım değil de böyle bir **şişe** olabilir. İş aynı: su dipte bekler, alttaki kapak elle çevrilince açılır.','tmr-sifon'),
  T('Uzun süre kullanılmayan giderde su **kurur**, kapı açılır, koku gelir. İlacı bir bardak sudur.',s=sif(su=0,koku=1)),
  T('Aynı kıvrım saçı, yağı ve sabunu da toplar. Tıkanıklıkların çoğu **elinin yetişeceği** yerdedir.',s=dict(su=1,koku=0,tik=1,dol=1)),
  T('Binanın borusu da **nefes** alır: çatıya çıkan bir kolu vardır, adı havalık. Su inerken oradan hava girer. Giremezse boru, havayı en yakın **sifondan** çeker.',yeni=1,b=ob('kutu',240,130,w=26,h=210,c='#b8a88a',cc='#8a7a5a'),o=ok(300,30,260,40,'hava',c=M,tx=26,ty=-4),k=ob('kutu',110,190,w=150,h=50,t='senin sifonun',c='#cfe6f5',z1=16),o2=ok(188,190,224,190,c=M)),
  T('Dairedeki bütün giderler sonunda **tek bir boruda** birleşir: ana hat. Yalnız biri yavaşsa sorun onun sifonundadır.',yeni=1,a=kt(90,60,'lavabo',110,44,'#cfe6f5'),b=kt(90,125,'duş',110,44,'#cfe6f5'),c=kt(90,190,'mutfak',110,44,'#cfe6f5'),o1=ok(150,60,300,110,c=M),o2=ok(150,125,300,125,c=M),o3=ok(150,190,300,140,c=M),d=kt(380,125,'ana hat',140,60,'#d8c9a8'))),
 A('Neden kimyasalla başlamıyoruz?',
  T('Lavabo açıcılar çok kuvvetli **yakıcı** kimyasallardır. Gözü ve deriyi yakar, eski boruyu inceltir. İşe yaramazsa artık içi yakıcı sıvı dolu bir sifonu sökmek zorundasın.',a=kt(130,120,'lavabo açıcı\nyakıcı',190,84,'#f8ded8'),b=kt(350,120,'içi dolu\ntıkalı sifon',190,84,'#f2d9a8')),
  T('İki temizlik ürününü **asla karıştırma**. Çamaşır suyu ile tuz ruhu birleşince klor gazı çıkar; kapalı banyoda dakikalar içinde zehirler.',yeni=1,a=kt(120,120,'çamaşır suyu',170,60,'#eaf1fb'),b=kt(360,120,'tuz ruhu',170,60,'#f8ded8'),x=ob('carpi',240,120,w=20),y=yazi(240,220,'klor gazı: zehir',22,K))),
 dict(t='isle',h='Lavaboyu aç',b='Su lavaboda duruyor, çok yavaş iniyor. **Kolaydan zora** git.',a=dict(s=sif(tik=1,dol=1)),**{'is':[
  dict(t='Süzgeçteki saçı elle ya da plastik telle çek',ok='Banyo lavabosunda işin yarısı burada biter. Bu kez yetmedi.',a=dict(s=dict(t='saç çıktı'))),
  dict(t='Taşma deliğini bezle tıka, pompayla bas',ok='Delik açık kalırsa basınç oradan kaçar. On kez hızlı bastın; su kıpırdadı ama açılmadı.',er='Önce gözle görüneni al; pompa saçı daha derine iter.',a=dict(p=ob('tmpompa',230,66,bas=1,s=0.7),s=dict(t='pompa'))),
  dict(t='Sifonun altına kova koy, elle çöz',ok='Bir avuç gri çamur çıktı. Plastik sifon **elle** çözülür; pense dişi ezer.',er='Önce sökmeden olanları dene.',a=dict(p=None,s=dict(sok=1,tik=0,t='sifon söküldü'))),
  dict(t='Parçayı kovada yıka, lastiği yerine oturt',ok='Lastiğin ince yanı yukarı bakar. Ters takılan lastik damlatır.',er='Sifon hâlâ yerinde.',a=dict(s=dict(t='temiz'))),
  dict(t='Elle sık, suyu aç, altına kuru peçete koy',ok='Peçete kuru kaldı: sızdırmıyor.',er='Lastik oturmadan sıkarsan damlar.',a=dict(s=dict(sok=0,dol=0,su=1,t='akıyor')))]},ex='Sifon temizse ama yine akmıyorsa tıkanıklık **duvarın içindedir**. O zaman “yılan” denen, borunun içinde döne döne ilerleyen uzun yay ya da usta.'),
 dict(t='tani',h='Koku ve ses ne diyor?',tur=[
  dict(b='Yazlıktan döndünüz. Banyo **kanalizasyon** kokuyor, giderler çalışıyor.',a=dict(s=sif(su=0,koku=1)),o=['Sifonun suyu kurumuş','Sifon tıkanmış','Boru kırılmış'],ex='Her gidere bir bardak su dök. Uzun tatilden önce üstüne bir kaşık **sıvı yağ** eklersen su aylarca buharlaşmaz.',no=['','Tıkalı olsa su inmezdi.','Kırık boru koku kadar ıslaklık da yapar.']),
  dict(b='Üst komşu sifonu çekince senin lavabon **gurulduyor**, içindeki su inip kalkıyor.',a=dict(s=sif(su=0.5)),o=['Binanın havalığı tıkalı','Sifonun lastiği ters','Musluk kaçırıyor'],ex='Borular hava alamayınca senin sifonundan emer. Bu dairenin değil **apartmanın** işidir; yönetime söyle.',no=['','Ters lastik damlatır, ses yapmaz.','Musluğun giderle ilgisi yok.']),
  dict(b='Mutfak, banyo ve duş **aynı anda** yavaşladı. Tuvalette de su yükseliyor.',a=dict(s=sif(tik=1,dol=1)),o=['Ana hat tıkalı','Üç sifon birden tıkalı','Şebeke basıncı düşük'],ex='Üç gider aynı gün ayrı ayrı tıkanmaz; **ortak** oldukları yere bak. Su kullanmayı bırak ve usta çağır.',no=['','Aynı günde üç ayrı arıza çok düşük ihtimal.','Basınç musluğu etkiler, gideri değil.'])]),tag='Yap')

rezervuar=D('rezervuar','Susmayan rezervuar',8,
 A('Kutunun içi',
  T('Kapağı kaldır; içindeki su **temizdir**. Sifonu çekince alttaki lastik **klape** kalkar, su bir anda klozete iner, klape kapanır.',r=rez(ad=1,h=0.85)),
  T('Su alçalınca **şamandıra** iner ve doldurma vanasını açar. Su yükselince şamandıra vanayı kapatır. Elektriksiz, yüz yıldır aynı düzen.',r=dict(h=0.35,akis=1)),
  T('Ortadaki dik boru **taşma borusudur**: vana kapanmazsa su yere değil klozete gider. Evi korur ama arızayı da **gizler**; ses yoksa fark etmezsin.',r=dict(h=1,f=1.1,akis=1,tas=1)),
  T('Sessiz kaçağı bulmak için suya birkaç damla **gıda boyası** damlat, yarım saat sifonu çekme. Klozetin suyu renklendiyse klape kaçırıyordur.',yeni=1,a=ob('beher',150,230,dol=0.8,c='#7a4fa3',t='rezervuar'),o=ok(215,170,285,170,'30 dakika'),b=ob('beher',340,230,dol=0.5,c='#c9b5e0',t='klozet: renkli!')),
  T('Su **sayacı** yalnız evde bir yerden su geçerken döner. Bir vanayı kapatmak, onun arkasında kalan her şeyi sudan ayırır.',yeni=1,a=ob('daire',240,120,w=56,c='#fff'),h=ob('halka',240,120,w=56,h=7,c=M),y=yazi(240,128,'00412',24),o=ok(60,120,170,120,'su',c=M),o2=ok(310,120,420,120,c=M))),
 dict(t='tmrez',h='Arızayı izle, tek şeyi onar',tur=[
  dict(b='Rezervuar doldu ama **tıslama hiç kesilmiyor**. Suyun nereye gittiğini izle.',f=1.1,h0=0.9,t='Şamandıra ayarı',ex='Şamandıra çok yukarıda kapatıyordu; su ondan önce taşma borusuna varıyordu. Ayar vidası bir **tornavidalık** iştir. Su, borunun iki üç santim altında dursun.',no='Su taşma borusunun ağzına bakıyor mu? Şamandıra ondan önce kapatmalı.'),
  dict(b='Kimse sifon çekmiyor ama yarım saatte bir **kendi kendine doluyor**.',k=1,h0=0.85,t='Klape değişti',ex='Alttan yavaş yavaş sızan su seviyeyi düşürür, vana açılıp tamamlar. Buna “hayalet sifon” derler. **Klape lastiği** birkaç yılda sertleşir.',no='Su nereden eksiliyor? Alttaki kırmızı parçaya bak.'),
  dict(b='Sifondan sonra dolması **on dakika** sürüyor. Mutfakta basınç normal.',v=0.2,h0=0.15,t='Ara vana açıldı',ex='Biri tamir için kısmış, tam açmayı unutmuş. En pahalı yanlış, vanaya bakmadan **iç takımı** değiştirmektir.',no='Doldurma vanasından su az geliyor. Ondan önce ne var?')],
  ex='Kaçıran bir rezervuar günde **yüzlerce litre** su harcayabilir. Evin en büyük su kaçağı çoğu zaman en sessiz olanıdır.'),
 S('Bütün musluklar kapalı ama sayaç dönüyor. Tuvaletin ara vanasını kapattın, sayaç durdu. Kaçak nerede?',['Rezervuarda','Mutfak musluğunda','Sayacın kendisinde'],'Musluklar kapalıyken dönen sayaç kaçağın **var** olduğunu, vana da **yerini** söyledi. Şimdi gıda boyası damlat: klape mi, taşma borusu mu, onu da görürsün.'),tag='Yap')

duvar=D('duvar','Duvara asmak',10,
 A('Duvar konuşur',
  T('Rafı düşüren şey çoğu zaman vida değil, duvarın **ne olduğunu bilmemektir**. Evlerde en sık dört türü çıkar: beton, delikli tuğla, gazbeton, alçıpan.',a=duv(120,120,duvar='beton',w=80,h=90,t='beton'),b=duv(230,120,duvar='tugla',w=80,h=90,t='tuğla'),c=duv(340,120,duvar='gaz',w=80,h=90,t='gazbeton'),d=duv(450,120,duvar='alci',w=80,h=90,t='alçıpan')),
  T('**Alçıpan**: iki karton arasında ince alçı levha, arkası boş. Vurunca davul gibi **boş** öter. Delince beyaz alçı tozu gelir.',yeni=1,ses='tmalci',a=duv(310,120,duvar='alci',w=150,h=170,t='davul gibi')),
  T('**Beton**: kolonlar ve kirişler. Ses **tiz, sert ve kısa**, tozu gri. Delmek için ucu dönerken çekiç gibi de vuran **darbeli** matkap ister.',ses='tmbeton',a=dict(duvar='beton',t='tiz ve kısa')),
  T('**Delikli tuğla**: içi oyuk pişmiş toprak. Ses **tok ve boğuk**, tozu kırmızı. Darbe içindeki ince duvarları kırar; darbesiz delinir.',ses='tmtugla',a=dict(duvar='tugla',t='tok, boğuk')),
  T('**Gazbeton**: içi hava kabarcığı dolu, hafif blok. Köpük gibi yumuşaktır, tırnağınla çizersin. Tozu beyaz ve pudra gibi ince.',a=dict(duvar='gaz',t='yumuşak'))),
 A('Duvara göre dübel',
  T('**Dübel** deliğin içinde genişleyip duvarı sıkar. Sıkacak bir şey yoksa döner. Bu yüzden her duvarın dübeli ayrıdır.',yeni=1,a=duv(300,130,duvar='tugla',w=170,h=180,db=0),o=ok(80,70,250,122,'dübel',c=OR,ty=-36,tx=-92)),
  G('Plastik dübeller. Yanlardaki **kanatlar** delikte dönmesini engeller; vida girince ortadan yarılıp açılır. Üstteki uzun olan, delikli tuğlanın birkaç iç duvarını birden kavrar.','tmr-dubel'),
  G('Boşluklu duvarın dübelleri başkadır: metal olanların gövdesi vidayı sıktıkça levhanın **arkasında** şişer ya da kelebek gibi açılır.','tmr-metal'),
  T('Gazbetonun dübeli ayrıdır: dişleri çok **geniş**, çünkü yumuşak malzemede yükü yaymak gerekir. Betonda ise arkada açılacak boşluk yoktur; sıkı oturan plastik dübel tutar.',yeni=1,a=duv(330,120,duvar='gaz',w=180,h=170,db=2,t='geniş dişli'))),
 A('Raf bir kaldıraçtır',
  T('Rafın ucuna konan yük, rafın altını duvara bastırır, **üst vidayı** ise dışarı çeker. Yük duvardan uzaklaştıkça çekiş artar.',a=duv(200,130,duvar='tugla',w=120,h=190,db=1),r=ob('kutu',290,140,w=170,h=12,c='#8a6a42'),y=ok(355,60,355,128,'yük',c=K,tx=34),o=ok(216,104,266,104,'çeker',c=K,ty=-8)),
  T('Çekişi azaltmanın üç yolu: yükü duvara **yaklaştır**, üstle alt vidanın arasını **aç**, üst sıraya **daha çok vida** koy. Alıştırmada bu çekişi sayı olarak göreceksin.',yeni=1,a=kt(90,120,'yakın\ntut',120,80,'#d9f0dd'),b=kt(240,120,'arayı\naç',120,80,'#d9f0dd'),c=kt(390,120,'vidayı\nçoğalt',120,80,'#d9f0dd'))),
 dict(t='tani',h='Vur ve dinle',tur=[
  dict(b='Parmağınla vurdun. **Dinle.** Ne duvarı?',ses='tmalci',a=dict(**ODA,k=kisi(150,240,c='#5b6b8c',el=1),w=ob('kutu',330,130,w=200,h=210,c='#f2efe8',t='?',z1=50)),o=['Alçıpan','Beton','Tuğla'],ex='**Davul gibi boş** ses: ince levhanın arkası boşluk. Ağır şeyi levhaya değil, arkadaki metal profile vidala; mıknatıs profili bulur.',no=['','Beton tiz ve kısa ses verir.','Tuğla tok ses verir, çınlamaz.']),
  dict(b='Bu duvar?',ses='tmbeton',a=dict(**ODA,k=kisi(150,240,c='#5b6b8c',el=1),w=ob('kutu',330,130,w=200,h=210,c='#dfe1e4',t='?',z1=50)),o=['Beton','Alçıpan','Tuğla'],ex='**Tiz, sert, kısa.** Parmağın acır. Kolon ve kirişler böyledir. Demire denk gelirsen deliği birkaç santim kaydır; **kolonu delik deşik etme**.',no=['','Alçıpan davul gibi öter.','Tuğla daha tok ve boğuktur.']),
  dict(b='Ya bu? Matkaptan **kırmızı toz** geliyor.',ses='tmtugla',a=dict(**ODA,k=kisi(150,240,c='#5b6b8c',el=1),w=ob('kutu',330,130,w=200,h=210,c='#efe0d2',t='?',z1=50)),o=['Delikli tuğla','Beton','Gazbeton'],ex='Sesin yetmediği yerde **toz** konuşur: kırmızı tuğla, gri beton, beyaz ve pudra gibi gazbeton. Tuğlada darbeyi **kapat**; darbe delikleri kırar.',no=['','Beton tozu gridir.','Gazbeton tozu beyazdır.'])]),
 dict(t='tmdubel',h='As ve bırak',tur=[
  dict(duvar='tugla',ad='📚',kg=20,kol=15,boy=12,b='Tuğla duvara **kitap rafı**, 20 kilo. Dübel ve vida sayısını seç.',ex='Çekiş, yükün kendisinden fazla: raf bir **kaldıraç** gibi üst vidayı söker. Uzun dübel tuğlanın birkaç iç duvarını birden kavrar.'),
  dict(duvar='alci',ad='🪞',kg=12,kol=3,boy=40,b='Alçıpana **ayna**, 12 kilo, duvara yapışık.',ex='Duvara yakın yük az çeker. **Kelebek** arkada açılıp levhayı geniş bir yüzeyle tutar.'),
  dict(duvar='gaz',ad='🗄️',kg=45,kol=18,boy=60,b='Gazbetona **mutfak dolabı**, dolu hâli 45 kilo.',ex='Gazbeton köpük gibidir; geniş dişli **özel dübeli** yükü yayar. Dolabı ayrıca boydan bir rayla asmak en sağlamıdır.'),
  dict(duvar='tugla',ad='📺',kg=25,kol=40,boy=20,b='Tuğla duvara **hareketli kollu** televizyon askısı. Kol açılınca 40 santim öne çıkıyor.',ex='Aynı 25 kilo, duvara yapışık bir televizyonda dört kat az çekerdi. **Kol uzadıkça** yük büyür; kutudaki kilo değeri kol kapalıykendir.')],
  ex='Buradaki sayılar öğretmek için; asarken dübel paketindeki tabloyu oku ve **yarısına** güven.'),
 A('Delmeden önce',
  T('Kablolar düğmeden ve prizden **dik yukarı** ya da **yatay** gider. Prizin tam üstünü, altını ve yanını delme.',w=ob('kutu',240,130,w=380,h=220,c='#f7f3ea'),p=ob('kutu',150,200,w=36,h=36,c='#fff',t='⏚',z1=18),b=ob('cubuk',150,180,h=156,w=40,c='#f6c9c0'),b2=ob('kutu',290,200,w=240,h=34,c='#f6c9c0',cc='#f6c9c0'),t=ob('tik',330,80,w=18),x=ob('carpi',150,90,w=16)),
  T('Musluk, duş ve kaloriferin çevresinde de borular vardır. Duvardaki boruyu ve kabloyu bulan ucuz bir **dedektör** ya da banyonun fayans döşenirken çekilmiş fotoğrafı seni selden kurtarır.',yeni=1,m=mus(ic=1)),
  T('Matkaba istediğin derinlikte **bant** sar. Önce darbesiz başla, delik kaçmasın. Altına ikiye katlanmış yapışkanlı not kâğıdı yapıştır: tozu tutar.',yeni=1,a=duv(330,130,duvar='tugla',w=150,h=180),b=ob('cizgi',90,130,x2=322,y2=130,w=9,c='#8a919e'),c=ob('kutu',230,130,w=14,h=20,c='#c8372d'),y=yazi(110,96,'bant: burada dur',16,K),oo=ok(180,100,222,120,c=K,w=3))),
 S('Dübel deliğe girdi ama vidayı sıktıkça **dönüyor**, tutmuyor. En doğrusu?'.replace('**',''),['Çıkarıp daha uzun dübelle yeniden denerim','Kürdan sıkıştırıp vidalarım','Daha kalın vidayı zorlarım'],'Dönen dübel, kavrayacak malzeme bulamamıştır. Kürdan bir tablo için idare eder; **raf ve televizyon** için asla.'),tag='Yap')

boya=D('boya','Çatlak, küf ve boya',9,
 A('Çatlağın dili',
  T('Saç teli kadar ince, dağınık **kılcal** çatlak sıvanın kurumasındandır. Macunla kapanır.',a=cat(240,130,'kil','kılcal')),
  T('Kapı ve pencere köşesinden çıkan eğik çatlak **oturma** işaretidir. Çoğu zararsızdır; ama önce izle: uçlarını kurşun kalemle işaretle, tarihi yaz.',yeni=1,a=cat(240,130,'kose','köşeden eğik')),
  T('Tuğla sırasını izleyen **basamaklı** ve bozuk para girecek kadar açık çatlak ya da kolondaki çatlak **mühendis** ister. Boyama, fotoğrafını çek ve sor. Depremden sonra eve girmeden sor.',yeni=1,a=cat(240,130,'basamak','basamaklı, geniş')),
  T('Nemin iki kaynağı var. **İçeriden**: odanın ılık buharı en soğuk duvarda suya döner, kışın ve havasız köşede artar. **Borudan**: su kullandıkça büyür, mevsim dinlemez.',yeni=1,k1=ob('kutu',130,120,w=200,h=84,t='yoğuşma\nsoğuk köşe, kış',c='#cfe6f5',z1=17),k2=ob('kutu',355,120,w=200,h=84,t='kaçak\nsu kullandıkça',c='#f8ded8',z1=17))),
 dict(t='tani',h='Bu duvara ne yaparsın?',tur=[
  dict(b='Kuzey duvarının **alt köşesi** siyah noktalı. Dolap duvara dayalıydı, pencere kışın hiç açılmıyor.',a=dict(a=cat(240,130,'nem')),o=['Havalandırır, dolabı çekerim','Üstüne kalın boya atarım','Duvarı kırdırırım'],ex='**Yoğuşma**: ılık nemli hava soğuk duvarda suya döner, küf başlar. Eldiven ve maskeyle temizle, dolabı 5–10 santim aç, günde iki kez on dakika pencere aç.',no=['','Küf boyanın altında büyür ve geri çıkar.','Duvar değil hava sorunu.']),
  dict(b='Banyonun **arkasındaki** odada boya kabarıyor. Yaz kış aynı, duş alınca büyüyor.',a=dict(a=cat(240,130,'nem')),o=['Önce su kaçağını buldururum','Havalandırırım','Neme dayanıklı boya sürerim'],ex='Duşla büyüyen leke **boru ya da derz** (fayans arası dolgu) kaçağıdır. Kaynak kapanmadan sürülen her boya, iki ay sonra yine kabarır.',no=['','Yoğuşma duştan sonra arkadaki odada büyümez.','Suyu içeride hapseder, sıvayı döker.']),
  dict(b='Çatlağın iki ucunu işaretlemiştin. Altı ay sonra çatlak **işaretleri geçmiş**.',a=dict(a=cat(240,130,'kose')),o=['Mühendise gösteririm','Macunla kapatırım','Bir yıl daha beklerim'],ex='Duran çatlak ile **yürüyen** çatlak arasındaki fark o kurşun kalem çizgisidir. Macun kanıtı da kapatır.',no=['','Yürüyen çatlak macunu da yırtar.','Altı ayda ilerledi; bekleme süresi doldu.'])]),
 A('Boyadan önce',
  T('Boya altındakini gizlemez, **gösterir**. Delikler **macunla** dolar. Kuruyan macun **zımparayla** düzlenir, tozu silinir; tozlu yüzeye hiçbir şey yapışmaz.',a=kt(120,120,'macun\ndoldurur',170,80,'#f2d9a8'),b=kt(360,120,'zımpara\ndüzler',170,80,'#e6dcc8'),o=ok(210,120,270,120)),
  T('**Astar**, boyanın altına sürülen ilk kattır. Macunlu yer boyayı duvardan daha çok emer; astar emişi **eşitler**. Yoksa macunlar leke gibi görünür.',yeni=1,a=kt(120,120,'astarsız:\nlekeli',170,80,'#f8ded8'),b=kt(360,120,'astarlı:\neşit',170,80,'#d9f0dd')),
  T('Rulo köşeye giremez, orası fırçanın işi. Kuruyan boyaya sonradan değen rulo **iz** yapar. Bu yüzden ruloya, kenar daha **ıslakken** geçilir.',yeni=1,a=ob('kutu',240,120,w=340,h=180,c='#a9d0e6',cc='#3f7fa6',t='orta: rulo',z1=20),y=yazi(240,236,'kenar: fırça',17,M))),
 dict(t='isle',h='Odayı boya',b='Eşyalar çıktı, boya hazır. Güzel duran boyanın sırrı **sıradır**.',a=dict(**ODA,w=ob('kutu',240,120,w=400,h=200,c='#e8dcc6',t='eski duvar',z1=20)),**{'is':[
  dict(t='Duvarı sil, deliklere macun çek',ok='Yağlı duvar boyayı kusar; mutfakta önce sabunlu bez.',a=dict(w=dict(t='macun çekildi'))),
  dict(t='Kuruyunca zımparala, tozunu al',ok='Lambayı yandan tuttun; görünmeyen tümsekler ortaya çıktı.',er='Daha zımparalanacak bir şey yok.',a=dict(w=dict(t='pürüzsüz'))),
  dict(t='Astar sür',ok='Astar emiciliği eşitler. Atlansaydı macunlu yerler **mat leke** olarak kalırdı.',er='Tozun üstüne sürülen astar kabuk gibi kalkar.',a=dict(w=dict(c='#f4f1ea',t='astar'))),
  dict(t='Köşeleri fırçayla geç',ok='Beş santimlik bir çerçeve çizdin.',er='Astarsız duvar boyayı içer; bir kat fazla para.',a=dict(w=dict(cc='#5f9ec4',t='köşeler'))),
  dict(t='Köşe ıslakken ruloyla ortayı boya',ok='W çizer gibi sür, sonra düzelt. **Islak kenar** kuralı: kuruyan kenar iz yapar.',er='Rulo köşeye giremez; önce fırça.',a=dict(w=dict(c='#a9d0e6',t='1. kat'))),
  dict(t='Kutudaki süre dolunca ikinci katı at',ok='Bandı boya **tam kurumadan** çektin, kenar tertemiz.',er='Birinci kat daha yok.',a=dict(w=dict(c='#8fc0de',t='bitti')))]},ex='İşin üçte ikisi boyadan **önce** biter. Aceleci boyacı aynı odayı iki kez boyar.'),
 S('Oda 4 × 5 metre, tavan 2,5 metre. Kapı ve pencere toplam 5 m². İki kat boya, litresi 10 m² kaplıyor. Kaç litre?',['8 litre','4 litre','16 litre'],'Çevre 18 × 2,5 = 45 m², eksi 5 = 40. İki kat **80 m²**, yani 8 litre. Aynı partiden al; ayrı partinin tonu tutmaz.'),tag='Yap')

sinir=D('sinir','Ne zaman dur?',8,
 A('Küçük işler, büyük rahatlık',
  T('**Gıcırdayan kapı**: pimi yukarı çek, sil, bir damla makine yağı ya da mum sür. Zeytinyağı kısa sürede yapışkanlaşır.',**ODA,d=ob('kutu',240,130,w=110,h=210,c='#b98b4a',cc='#6b4a2a'),h=ob('halka',190,60,w=20,c=OR),h2=ob('halka',190,200,w=20,c=OR)),
  T('**Sürten kapı**: önce menteşe vidasını sık. Gevşemişse deliğe tutkallı kürdan doldur, kuruyunca yeniden vidala. Rendeye çoğu zaman gerek kalmaz.',h=dict(c=K)),
  T('**Sigorta** bekçidir: hattan fazla akım geçerse kablo ısınıp yanmadan elektriği keser. Sık atıyorsa çoğu zaman bozuk olan o değildir, hatta bir dert vardır.',yeni=1,a=kt(110,120,'fazla akım',150,60,'#f8ded8'),b=kt(360,120,'sigorta keser',170,60,'#d9f0dd'),o=ok(190,120,270,120)),
  T('**Sallanan priz ya da düğme**: dokunma, sigortayı kapat, sonra bak. Isınan, cızırdayan ya da yanık kokan priz **elektrikçi** işidir.',yeni=1,**ODA,p=ob('kutu',240,130,w=90,h=90,c='#fff',t='⏚',z1=44),x=ob('carpi',330,80,w=18))),
 dict(t='fmsort',q='Sen mi, usta mı?',b='Kararı üç soru verir: yanlış yaparsam ne olur, geri alabilir miyim, yasa izin veriyor mu?',bins=[dict(k='s',n='Kendim'),dict(k='u',n='Usta')],items=[
  dict(i='🚿',t='Kireçlenmiş duş başlığı cılız akıtıyor.',a='s',ex='Poşete sirke koy, başlığa bağla, bir gece beklet.',no='En kötü ne olabilir?'),
  dict(i='🔥',t='Kombinin altından hafif gaz kokusu geliyor.',a='u',ex='Elektriğe dokunma, pencereyi aç, çık ve **187’yi** ara.',no='Yanlışın bedeli nedir?'),
  dict(i='🧱',t='İki oda arasındaki duvarı kaldırmak istiyorsun.',a='u',ex='Taşıyıcıysa binanı tehlikeye atarsın. Önce **mühendis**, sonra belediye.',no='Bu geri alınabilir bir iş mi?'),
  dict(i='🪑',t='Sallanan sandalyenin ayağı.',a='s',ex='Sök, eski tutkalı kazı, ahşap tutkalı sür, iple sık, bir gün bekle.',no='Kırarsan kaybın ne?'),
  dict(i='⚡',t='Sigorta her gün aynı saatte atıyor.',a='u',ex='Sigorta **uyarıyor**. Daha büyüğüyle değiştirmek yangını davet etmektir.',no='Sigortanın görevi neydi?'),
  dict(i='🪟',t='Pencere kenarından soğuk geliyor.',a='s',ex='Yapışkanlı fitil on dakikalık iş. Mum alevini kenarda gezdir; titrediği yer kaçak.',no='Fitili beğenmezsen sökebilir misin?')]),
 karar('Usta kapıda',
  dict(z='Telefonda',b='Banyoda sızıntı var. İlk aradığın usta: “Gelmeden fiyat veremem, bakarız.”',a=dict(**ODA,k=kisi(130,240,c='#5b6b8c',t='sen'),u=kisi(340,240,c='#3b5a7a',sapka='kasket',t='usta'),b=ob('balon',340,96,t='Bakarız.')),
   o=[['Servis ücretini ve saatini sorarım','“Gelip bakma şu kadar, tamirden düşerim.” Artık sürpriz yok.'],['Hemen gelsin yeter','Geldi, beş dakika baktı, servis ücreti istedin olmadı. Tartışma başladı.']]),
  dict(z='Banyoda',b='“Bütün tesisat çürümüş, **kırıp yenilemek** lazım.” Sızıntı yalnız duş alınca çıkıyor.',a=dict(b=dict(t='Hepsi kırılacak.')),
   o=[['Kırmadan kaçak testi isterim','Boya testi: sorun duş teknesinin **silikonuymuş**. Bir tüp silikon, yarım saat.'],['Usta bilir, kıralım','Üç gün toz. Kaçak yine duruyordu; silikona bakan olmadı.']]),
  dict(z='Çıkarken',b='İş bitti. Neyi istersin?',a=dict(b=dict(t='Eline sağlık.')),
   o=[['Fatura ve “şu kadar ay benden” sözünü yazılı','İki ay sonra yine sızdı; bir telefon, ücretsiz geldi.','son','Yazılı söz'],['Bir şey istemem, güveniyorum','İki ay sonra telefonu açan olmadı.','son','Uçan söz']]),
  ex='Bilmek yalnız kendin yapmak için değil, **ne istediğini söyleyebilmek** içindir.'),
 S('Yeni eve taşındın. İlk akşam yalnız yarım saatin var. Hangisini yaparsın?',['Vanayı ve sigortayı bulup bir kez denerim','Sallanan prizi hemen sıkılaştırırım','Gıcırdayan kapıları yağlarım'],'Priz de önemli, ama ona dokunmak için bile önce **hangi sigortayı** kapatacağını bilmen gerekir. Kapı bekler; su ve elektrik beklemez.'),tag='Yap')

yaz(ID,[
 ('Bölüm 1: Başlamadan','Vana, alet çekmecesi, doğru uç.',[vana,EK.alet]),
 ('Bölüm 2: Su','Musluk, gider, rezervuar, silikon ve derz.',[musluk,gider,rezervuar,EK.silikon]),
 ('Bölüm 3: Duvar','Asmak, ölçmek, delik kapatmak, boyamak.',[duvar,EK.tablo,EK.delik,boya]),
 ('Bölüm 4: Kapı, ısı, makine','Yamuk kapak, soğuk petek, görünmeyen gaz, beyaz eşya.',[EK.kapak,EK.petek,EK.gaz,EK.makine]),
 ('Bölüm 5: Ev güvende','Depreme hazırlık ve davetsiz misafirler.',[EK.deprem,EK.misafir]),
 ('Bölüm 6: Sınır','Kendin mi, usta mı; kim öder; son sınav.',[sinir,EK.kira,EK.sinav])],
 sub='Damlayan musluk, soğuk petek, yamuk kapak, düşen raf. Önce arızayı bul, sonra tek parçayı onar. Duvara vurup dinle, silikonu sabit elle çek, kombiye basınç ver, depremde devrilecek dolabı bağla.',
 review=EK.REV+[dict(k='Su basınca sıra',v='Suyu kes, elektriği kes, kurula, sonra düşün.'),dict(k='Musluk ağzından damlıyor',v='Kartuş aşınmış. Eskisini yanında götür.'),dict(k='Su cılız ve yana sıçrıyor',v='Perlatörü sirkede beklet.'),dict(k='Sifondaki su ne işe yarar?',v='Kanalizasyon kokusunu tutar. Kurursa bir bardak su dök.'),dict(k='Rezervuar kendi kendine doluyor',v='Klape kaçırıyor. Gıda boyasıyla dene.'),dict(k='Tozun rengi',v='Kırmızı tuğla, gri beton, beyaz pudra gazbeton.'),dict(k='Raf neden düşer?',v='Yük duvardan uzaklaştıkça üst vidayı daha çok çeker.'),dict(k='Kablo nereden geçer?',v='Priz ve düğmenin dik üstünden, altından ve yanından.'),dict(k='Çamaşır suyu ile tuz ruhu',v='Asla karıştırma: klor gazı.'),dict(k='Gaz kokusu',v='Düğmeye basma, pencereyi aç, çık, 187’yi ara.')])
