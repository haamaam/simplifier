"""Ders filmi of kurtulus-cumhuriyet (player: src/mods/dersfilmi.js). Own script: short spoken lines, not a copy of the lessons."""
from kur import *
K='#b5302a';Y='#2f7d43';OR='#b85a00';M='#2f5a8a'
AC='#fff1cc';YE='#d9f0dd';KI='#f8ded8';MA='#dfe8f4';KU='#efe3cf'
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',17),**k)
def har(**k): return dict(dict(k='kzharita',x=240,y=134),**k)
def gh(**k): return dict(dict(k='ghharita',x=240,y=145,goster='istanbul',sec='',bolge='o1914',boya='',il='',irmak='',yaz='',cizgi='',oklar='',lej='',lejek='',lejyer='sol',boladi=0),**k)
ODA=dict(zf=ob('fon',240,145,z=-9,c='#e4dccb'),zz=ob('zemin',240,246,z=-8,c='#a88f6a'))
KIR=dict(zf=ob('fon',240,145,z=-9,c='#dde6ea'),zz=ob('zemin',240,238,z=-8,c='#b3a676'))
def ask(x,/,**k): return kisi(x,238,**dict(dict(c='#6f7355',sapka='kalpak'),**k))
def siv(x,/,**k): return kisi(x,238,**dict(dict(c='#3a4a6a',ceket=1),**k))
def dedi(x,t,**k): return ob('balon',x,96,t=t,**k)
def BL(ad,y,b): return dict(bl=ad,y=y,b=b)
def _r(d,a,yeni):   # picture of a question, sized like T()
  if a:
    r=T('x',yeni=yeni,**a);d['a']=r['a']
    if yeni:d['yeni']=1
  return d
def Q(q,o,ok,no,ders,yeni=1,**a): return _r(dict(q=q,o=o,ok=ok,no=no,ders=ders),a,yeni)
KALAN='Osmanlı yönetiminde kalan'
ISG='bogaz cukurova ingiliz italyan kars izmir'
BIR='bogaz=Müttefikler birlikte'

FILM=dict(ad='Çöküşten Cumhuriyet’e',alt='1876’dan 1938’e tek oturuşta. Film durur, sorar, cevabına göre devam eder.',k=[
 # ── 1
 BL('Buraya nasıl gelindi?','1876–1918','1918 sonbaharı. Bir ülkenin ordusu dağıtılıyor, başkentinin önünde yabancı savaş gemileri duruyor. Beş yıl sonra aynı topraklarda **yeni bir devlet** kurulacak.'),
 G('Bu nasıl oldu? Birlikte izleyeceğiz. Arada durup sana soracağım, sonra **verdiğin cevaba göre** devam edeceğiz.','krt-beyoglu',[.5,.5,1]),
 T('Kırk yıl geriden başlayalım. **1876’da** Osmanlı Devleti’nin toprakları hâlâ üç kıtadaydı. Ama hızla eriyordu.',yeni=1,h=gh(en=38,boy=31,km=4700,bolge='c1876 b1876',lej='c1876 b1876')),
 T('İki yıl sonra Rusya’yla savaş kaybedildi, Balkanların büyük bölümü koptu. Padişah **Abdülhamid** yeni açılmış Meclis’i kapattı ve otuz yıl tek başına yönetti.',yeni=1,h=gh(en=39.5,boy=31,km=3300,bolge='o1878',boya='BGR:#d9884a BGPL:#e8bd8a SRB:#4f9a8a SRNI:#4f9a8a ROU:#4f9a8a RODO:#4f9a8a TRKA:#7c8f63 GEBA:#7c8f63 BIH:#a08bb0 CYP:#7fa9c4',lejek='#c8963a=Osmanlı|#4f9a8a=ayrılanlar|#d9884a=Bulgaristan|#7c8f63=Rusya’ya|#a08bb0=Avusturya’ya')),
 G('1908’de genç subaylar dağa çıktı ve Meclis yeniden açıldı. Arkalarında gizli bir dernek vardı: **İttihat ve Terakki**. Mustafa Kemal de üyesiydi.','osm-niyazi',[.5,.35,1]),
 T('Dört yıl sonra **Balkan Savaşı** çıktı. Arnavutluk, Makedonya ve Selanik birkaç ayda gitti.',yeni=1,h=gh(en=41.2,boy=24,km=1500,goster='selanik istanbul',boya='ALB:#b9a98a SRSA:#7f9a6a KOS:#7f9a6a MKD:#7f9a6a GRMK:#4f86b0 GREP:#4f86b0 GRKR:#4f86b0 GRAD:#4f86b0 GRC:#4f86b0 GRTE:#4f86b0 GRNA:#4f86b0 GRBT:#d9884a BGMK:#d9884a BGRO:#d9884a BGR:#d9884a BGPL:#d9884a SRB:#7f9a6a SRNI:#7f9a6a',yaz='Arnavutluk@19.4,41.0|Sırbistan@21.0,43.6|Yunanistan@22.0,39.2|Bulgaristan@25.2,43.0')),
 G('Yüz binlerce insan Anadolu’ya kaçtı. Bu göç geride bir korku bıraktı: **çekilecek başka yer kalmadı**.','osm-muhacir',[.4,.6,1.1]),
 T('1913’te derneğin önderleri hükümeti silahla devirdi. Artık ülkeyi üç kişi yönetiyordu: **Enver, Talat ve Cemal**. Ertesi yıl Almanya’nın yanında dünya savaşına girdiler.',yeni=1,**ODA,a=kisi(110,238,c='#6a705a',sapka='kalpak',t='Enver'),b=kisi(240,238,c='#3a3a4a',ceket=1,sapka='fes',t='Talat'),c=kisi(370,238,c='#5a604a',sapka='kalpak',sakal=1,t='Cemal')),
 dict(G('Çanakkale’de boğaz tutuldu, Mustafa Kemal orada ün kazandı. Ama öteki cepheler çöktü ve savaş **kaybedildi**.','bds-bouvet',[.6,.45,1.15]),ses='vftop'),
 # ── 2
 BL('Çöküş','1918–1919','Birinci bölüm bitti. Şimdi yenilginin ertesi günündeyiz.'),
 G('30 Ekim 1918, Limni adası. Bir İngiliz savaş gemisinde **Mondros Ateşkesi** imzalandı. Ateşkes barış değildir: silahlar susar, toprakların geleceği sonra konuşulur.','osm-mondros',[.55,.6,1.05]),
 T('Karşı taraf İngiltere, Fransa ve İtalya’ydı. Onlara **müttefikler** diyeceğiz. Ateşkese göre Osmanlı ordusu evine yollanacak, silahlar depolara konacaktı.',yeni=1,a=kt(90,80,'İngiltere',130,60,MA),b=kt(240,80,'Fransa',130,60,MA),c=kt(390,80,'İtalya',130,60,MA),d=kt(140,200,'asker evine',190,60,KI),e=kt(340,200,'silah depoya',190,60,KI)),
 T('Bir de **yedinci madde** vardı. Müttefikler şöyle diyordu: “Güvenliğimizi tehdit eden bir durum çıkarsa istediğimiz yeri işgal ederiz.”',yeni=1,a=ob('belge',240,140,w=230,h=220,t='madde 7'),y=yazi(240,150,'“bir durum\nçıkarsa…”',24,K)),
 Q('Bir kasabada küçük bir kavga çıktı. Orası işgal edilecek mi, edilmeyecek mi? Bu metne göre **buna kim karar verir**?',['Müttefikler','Osmanlı hükümeti','Tarafsız bir mahkeme'],
   'Neyin tehdit olduğuna da yalnız onlar karar veriyordu. Yani bu madde **her kapıyı açan bir anahtardı**.',
   ['Metin ona söz hakkı vermiyordu. “Bizim güvenliğimiz” diyen müttefiklerdi; **tehdidi de onlar tarif edecekti**.','Metinde böyle bir mahkeme yok. “Bizim güvenliğimiz” diyen müttefiklerdi; **tehdidi de onlar tarif edecekti**.'],'ateskes',yeni=0),
 T('Birkaç ay içinde harita böyle doldu. Boğazlarda üç ülke birlikte. Güneyde İngilizler ve Fransızlar, güneybatıda İtalyanlar. Doğuda Kars, yeni kurulan **Ermenistan’da**.',yeni=1,h=har(kom=1,kalan=KALAN,bolge='bogaz cukurova ingiliz italyan kars',lej=BIR,goster='İstanbul Adana Antalya Kars')),
 G('15 Mayıs 1919. **Yunan ordusu İzmir’e çıktı**. Şehrin Rumları bayraklarla karşıladı. Sonra silahlar patladı: o gün üç dört yüz Türk, yüz kadar Rum öldü ya da yaralandı.','krt-izmir15',[.45,.6,1.05]),
 T('Yunanistan burayı istiyordu, çünkü kıyıda kalabalık bir Rum nüfusu yaşıyordu. Bölgenin bütününde ise **Müslümanlar daha kalabalıktı**. İngiltere, Yunanistan’ı destekledi.',yeni=1,h=har(kalan=KALAN,bolge='izmir',goster='İzmir',vur='İzmir',bak='90,120,1.8')),
 G('Haber ülkeyi sarstı. Sultanahmet Meydanı’nda **on binlerce kişi** toplandı.','krt-sultanahmet',[.5,.55,1.1]),
 T('Kasabalarda dernekler kuruldu, Ege’de köylüler silaha sarıldı. Ama her biri yalnız **kendi şehrini** düşünüyordu. Onları birleştirecek biri gerekiyordu.',yeni=1,a=kt(90,90,'Erzurum\nderneği',140,76,YE),b=kt(240,170,'İzmir\nderneği',140,76,YE),c=kt(390,90,'Trakya\nderneği',140,76,YE),y=yazi(240,60,'?',40,K)),
 T('Birleşmek için önce toplanmak gerekir. Dağıtılmayan tek büyük ordu **Erzurum’daydı**. Başındaki Kâzım Karabekir Paşa silahları teslim etmiyordu.',yeni=1,h=har(kalan=KALAN,bolge=ISG,lej=BIR,goster='Erzurum',vur='Erzurum')),
 dict(dk='Dernekler büyük bir toplantı yapacak. Yer **işgalden uzak** olmalı, yakınında onları koruyacak bir ordu bulunmalı. Nerede toplanırsın? Haritada dokun.',a=dict(h=har(kalan=KALAN,bolge=ISG,lej=BIR,goster='İstanbul İzmir Adana Erzurum',alt='İstanbul İzmir Adana Erzurum')),yeni=1,
   yer=dict(e=[384,103,'Erzurum'],i=[83,68,'İstanbul'],z=[38,149,'İzmir'],a=[238,194,'Adana']),hedef='e',ders='ateskes',
   ok='Erzurum. İlk büyük kongre gerçekten de **orada** toplanacak.',
   no=dict(i='İstanbul’da müttefik askeri var; toplantı ilk gün basılırdı. Uygun yer, ordunun durduğu **Erzurum**.',z='İzmir’e Yunan ordusu çıktı; orada toplanmak imkânsız. Uygun yer, ordunun durduğu **Erzurum**.',a='Adana’yı Fransızlar tutuyor. Uygun yer, ordunun durduğu **Erzurum**.')),
 # ── 3
 BL('Dernekten harekete','1919','Dağınık dernekleri bir araya getirecek kişi, resmî bir görevle yola çıktı.'),
 dict(T('İzmir’in işgalinin ertesi günü **Mustafa Kemal Paşa** vapurla İstanbul’dan ayrıldı. Kâğıt üstündeki görevi Samsun çevresinde düzeni sağlamaktı. **19 Mayıs’ta** Samsun’a çıktı.',yeni=1,h=har(kalan=KALAN,bolge=ISG,lej=BIR,goster='İstanbul Samsun',yol='İstanbul İnebolu Samsun',vur='Samsun')),ses='vfduduk'),
 dict(T('Samsun’da İngiliz askeri vardı. İçeriye geçti ve bütün valilere gizlice telgraf çekti: **her şehir işgali protesto etsin**. Dağınık öfke tek ses gibi duyuldu.',yeni=1,**ODA,a=ask(130,t='M. Kemal'),m=ob('kztelgraf',330,230,s=1.5)),ses='vftelgraf'),
 T('Haziranda Amasya’dan bütün ülkeye bir cümle yolladı: “Milletin bağımsızlığını yine milletin **azim ve kararı** kurtaracaktır.” Yani padişahı ya da yabancı bir devleti bekleme.',yeni=1,a=kt(240,130,'“Milletin bağımsızlığını\nyine milletin azim ve kararı\nkurtaracaktır.”',410,130,AC,z1=23)),
 T('İstanbul onu geri çağırdı. Dönmedi ve temmuzda **askerlikten istifa etti**. Artık ne rütbesi vardı ne emir verme yetkisi. İstanbul tutuklanmasını istedi.',yeni=1,**ODA,a=siv(150,t='M. Kemal'),b=ob('belge',340,140,w=120,h=140,t='tutukla')),
 dict(kr='Şimdi sen **Kâzım Karabekir Paşa’sın**. Ordun var, masanda tutuklama emri var. Mustafa Kemal yan odada, yanında tek asker yok. Ne yaparsın?',yeni=1,a=T('x',**ODA,a=ask(110,t='sen: Karabekir'),b=ob('belge',240,140,w=90,h=106,t='tutukla'),c=siv(370,t='M. Kemal'))['a'],
   o=[['Emre uymam, ona destek olurum','Hükümete karşı geldin, artık sen de asi sayılabilirsin. Ama hareketin arkasında bir ordu var.'],['Emri uygularım','Hükümetle aran bozulmadı. Ama hareket önderini kaybetti; Sivas’taki büyük toplantı belki de hiç yapılamazdı.']]),
 G('Gerçek Karabekir odaya girdi, selam durdu ve şöyle dedi: “Ben ve kolordum **emrinizdeyiz**.” Kolordu, on binden çok askeri olan büyük birliktir.','krt-karabekir',[.5,.2,1.05]),
 G('Önce Erzurum’da, eylülde **Sivas’ta** kongre toplandı. Bütün dernekler tek dernekte birleşti. İki ana karar: ülke bölünemez, yabancı bir devletin yönetimi kabul edilemez.','krt-sivas',[.5,.35,1.1]),
 Q('Eylül 1919. Mustafa Kemal’in rütbesi yok, padişah da onu istemiyor. Peki şehirlere yazarken **gücünü nereden alıyor**?',['Kongredeki temsilcilerin oyundan','Padişahın verdiği görevden','Eski paşalık rütbesinden'],
   'Bu yeni bir şeydi. Artık bir paşa olarak değil, **seçilmiş bir başkan** olarak konuşuyordu.',
   ['O görev bitmişti; İstanbul onu tutuklatmak istiyordu. Dayanağı, onu başkan seçen **temsilcilerdi**.','Temmuzda istifa etmişti. Dayanağı, onu başkan seçen **temsilcilerdi**.'],'kongre',yeni=0),
 # ── 4
 BL('İki başkent','1920','Bir ülke, iki yönetim. Bu yıl herkes taraf seçmek zorunda kalacak.'),
 T('Sivas, İstanbul’la telgrafı kesti. Hükümet düştü ve seçim yapıldı. Yeni Meclis Ocak 1920’de **Misak-ı Millî’yi** kabul etti: ateşkes günü elimizde olan, çoğunluğu Türk ve Kürt topraklar bölünemez.',yeni=1,h=har(kom=1,sinir=1,goster='İstanbul Ankara Erzurum Sivas')),
 T('Mustafa Kemal İstanbul’a gitmedi. **Ankara’ya** yerleşti: ülkenin ortası, işgal bölgelerinden uzak, üstelik trenin son durağı.',yeni=1,h=har(kalan=KALAN,bolge=ISG,lej=BIR,goster='Ankara İstanbul Eskişehir',yol='Ankara Eskişehir İstanbul',vur='Ankara',alt='Eskişehir')),
 dict(T('Haklı çıktı. **16 Mart 1920’de** müttefikler İstanbul’u resmen işgal etti, Meclis’i bastı, siyasetçileri Malta adasına sürdü. Bir telgraf memuru olanları anbean Ankara’ya yazdı.',yeni=1,**ODA,a=kisi(110,238,c='#4a5a6a',t='Manastırlı Hamdi'),m=ob('kztelgraf',250,236,s=1.3),s=dedi(320,'Şimdi içeri\ngiriyorlar…')),ses='vftelgraf'),
 G('İstanbul’da seçilmiş kimse kalmayınca Ankara kendi Meclis’ini kurdu. **23 Nisan 1920**, Büyük Millet Meclisi. İlkesi yeniydi: egemenlik padişahın değil, **milletindir**.','krt-meclis',[.5,.5,1.05]),
 T('İstanbul bir **fetva**, yani din adına verilen hüküm yayımladı: Ankara’dakiler isyancıdır. Ankara müftüsü karşı fetva yazdı: padişah esirdir, bu hüküm geçersizdir.',yeni=1,**KIR,u=ob('kzucak',120,60),b=ob('belge',160,130,w=84,h=100,t='İstanbul'),c=ob('belge',330,130,w=84,h=100,t='Ankara'),e=ob('ev',245,238,s=.9)),
 T('Halk **ikiye bölündü**. Düzce’den Yozgat’a ayaklanmalar çıktı. Yani savaş yalnız işgalcilerle değildi; içeride de bir iç savaş vardı.',yeni=1,a=ob('kalabalik',115,215,n=9,w=18,c='#8a5a4a',t='İstanbul’dan yana'),b=ob('kalabalik',365,215,n=9,w=18,c='#5b6b8c',t='Ankara’dan yana'),y=yazi(240,90,'aynı köy, iki fetva',26,K)),
 G('10 Ağustos 1920. İstanbul hükümeti **Sevr Antlaşması’nı** imzaladı. Bu kez geçici bir işgal değil, kalıcı bir paylaşımdı.','krt-sevr',[.5,.6,1.05]),
 T('Batı Yunanistan’ın yönetimine, doğu Ermenistan’a veriliyordu. Güneydoğuda Kürtlere özerklik vardı. Güney ve güneybatı Fransa ile İtalya’nın etki alanıydı. Boğazlar ise **uluslararası bir kurulun**.',yeni=1,h=har(bolge='bogaz izmir trakya ermeni kurt fransiz italyan',lej='bogaz=Boğazlar kurulu|fransiz=Fransa etkisi|italyan=İtalya etkisi',kalan='Osmanlı’da kalan',goster='İstanbul Ankara')),
 T('Ama bir kural var: antlaşma imzayla bitmez, ülkenin **meclisi onaylamazsa** yürürlüğe girmez.',yeni=1,a=ob('belge',130,140,w=120,h=140,t='imza'),o=ok(205,140,275,140),b=kt(370,140,'meclis\nonayı',150,90,YE,z1=20)),
 Q('Padişah nisanda İstanbul’daki Meclis’i kapatmıştı. Ankara’daki Meclis ise Sevr’i tanımıyor. **O zaman Sevr’e ne olur?**',['İmzalı ama geçersiz bir kâğıt olarak kalır','Padişah tek başına onaylar, yürürlüğe girer','Ankara’nın onayı sayılmaz, yürürlüğe girer'],
   'Onaylayacak bir meclis yoktu. Sevr hiç yürürlüğe girmedi; **zorla uygulatmak** gerekiyordu. Bunu da en çok Yunan ordusu deneyecekti.',
   ['Kural neydi? Onayı **meclis** verir. İstanbul’unki kapalıydı, Ankara’nınki reddetti. Sevr hiç yürürlüğe girmedi.','Kural neydi? Onayı **meclis** verir. İstanbul’unki kapalıydı, yani onay verecek kimse kalmamıştı. Sevr hiç yürürlüğe girmedi.'],'sevr',yeni=0),
 dict(tk=1),
 # ── 5
 BL('Üç cephe','1920–1921','Ankara’nın karşısında üç ordu, elinde tek bir ordu var.'),
 T('**Batıda** Yunan ordusu, **güneyde** Fransızlar, **doğuda** Ermenistan. Üçüyle birden baş etmek imkânsızdı. Cepheler birer birer kapatılmalıydı.',yeni=1,h=har(bolge='yunan20 fransiz kars',goster='Ankara Bursa Antep Kars',alt='Antep')),
 dict(dk='Elindeki tek hazır ordu Karabekir’inki, yani **Erzurum’daki**. Önce hangi cepheye yürürsün? Haritada dokun.',ders='dogu-guney',a=dict(h=har(bolge='yunan20 fransiz kars',goster='Bursa Antep Kars Erzurum',alt='Bursa Antep Kars Erzurum')),yeni=1,
   yer=dict(k=[429,81,'Kars'],b=[85,94,'Bursa'],a=[288,191,'Antep']),hedef='k',ok='Doğu. Ordu zaten yanındaydı; bin kilometre yürümesi gerekmedi.',
   no=dict(b='Bursa’ya bin kilometre var, ordu oraya aylarca varamazdı. Üstelik doğu sınırı boş kalırdı. Önce ordunun yanındaki **doğu** cephesi kapatıldı.',a='Oraya giden yol uzundu ve doğu sınırı boş kalırdı. Önce ordunun yanındaki **doğu** cephesi kapatıldı.')),
 T('Karabekir sonbaharda **Kars’ı** aldı. Aralıkta Ermenistan’la antlaşma imzalandı, doğu cephesi kapandı. Bölgede hem Müslüman hem Ermeni köylerinde **çok sayıda sivil öldü**.',yeni=1,h=har(bolge='yunan20 fransiz',goster='Ankara Kars Erzurum',yol='Erzurum Kars',vur='Kars',alt='Erzurum')),
 T('Güneyde ordu yoktu. **Maraş, Urfa ve Antep** halkı Fransızlara karşı kendisi direndi. Sokak savaşlarında her iki taraftan da binlerce sivil öldü. Fransa 1921’de anlaşıp çekildi.',yeni=1,h=har(bolge='yunan20 fransiz',goster='Maraş Urfa Antep',bak='300,160,2.1',alt='Antep')),
 G('Batıda başlangıçta düzenli ordu yoktu. Köylüler, efeler, eski subaylar vardı: **Kuva-yi Milliye**. Cesur ama dağınıktılar. Yunan ordusu Bursa’ya kadar ilerledi.','krt-kuva',[.5,.6,1.05]),
 G('Ankara ders çıkardı: çeteler kalkacak, tek komutaya bağlı **düzenli ordu** kurulacak. Bu yeni ordu 1921 başında **İnönü’de** Yunan ilerleyişini iki kez durdurdu.','krt-inonu',[.45,.4,1.1]),
 T('Şimdi silah gerekiyordu. Bir kısmı İstanbul’daki depolardan gizlice kaçırıldı, bir kısmı **Sovyetler’den** gemiyle geldi.',yeni=1,**dict(ODA,zf=ob('fon',240,145,z=-9,c='#cfe0ea'),zz=ob('zemin',240,238,z=-8,c='#5f9ec4')),g=ob('kzvapur',250,232,s=1.7)),
 T('Sandıklar **İnebolu’da** kıyıya indi. Oradan Ankara’ya 344 kilometre dağ yolu vardı. Kağnıları çoğunlukla kadınlar, çocuklar ve yaşlılar sürdü.',yeni=1,**KIR,k=ob('kzkagni',290,238,s=1.7),a=kisi(110,238,c='#8a5a6a',kad=1,uzun=1,adim=1)),
 Q('İnebolu’da **liman bile yoktu**; sandıklar dalgada kayıklara indiriliyordu. O halde neden daha rahat bir liman seçilmedi?',['Büyük limanlar işgal altındaydı','Cephe İnebolu’nun hemen yanındaydı','Gemi kaptanları orayı istedi'],
   'İstanbul, İzmir, Mersin: hepsinde yabancı asker vardı. **Zor yol, tek açık yoldu.**',['Cephe yüzlerce kilometre uzaktaydı, bu yüzden o uzun dağ yolu gerekti. Asıl neden: büyük limanlarda **yabancı asker** vardı.','Kaptanlar için de zor bir yerdi. Asıl neden: büyük limanlarda **yabancı asker** vardı.'],'inebolu',h=har(bolge='yunan21 bogaz italyan fransiz',lej=BIR,goster='İnebolu Ankara İstanbul İzmir',yol='İnebolu Kastamonu Ankara')),
 # ── 6
 BL('Sakarya ve Büyük Taarruz','1921–1922','Savaşın kaderi iki yazda belli olacak.'),
 T('Temmuz 1921. Yunan ordusu büyük bir saldırıyla **Eskişehir’i** aldı. Türk ordusu yenildi ve kuşatılmak üzereydi.',yeni=1,h=har(bolge='yunan21',goster='Eskişehir Ankara Afyon Kütahya',vur='Eskişehir',bak='140,100,1.6',alt='Afyon Kütahya')),
 dict(kr='Karar senin. Eskişehir’i savunmaya devam mı edersin, yoksa **yüz kilometre geri** çekilip onu bırakır mısın? Meclis çekilmene çok kızacak.',
   o=[['Çekilirim, orduyu kurtarırım','Gerçekte de bu yapıldı. Meclis ateş püskürdü; başkenti Kayseri’ye taşımayı konuşanlar oldu.'],['Kalırım, toprak bırakmam','Kuşatılırdın. Kaybedilen şehir geri alınır, ama elinde **ikinci bir ordu** yok. Bu yüzden gerçekte ordu Sakarya Nehri’nin gerisine çekildi.']]),
 G('Çekilmenin gizli bir kazancı vardı. Yunan ordusu demiryolundan uzaklaştı. Artık suyunu, ekmeğini, mermisini **bozkırdan** taşımak zorundaydı.','krt-col',[.45,.55,1.1]),
 T('Mustafa Kemal başkomutan oldu ve şu emri verdi: “Hattı müdafaa yoktur, **sathı müdafaa** vardır.” Satıh, alan demek. Yani bir çizgiyi değil, bütün araziyi savun.',yeni=1,a=ob('cizgi',30,140,x2=210,y2=140,c='#b5302a',w=7),x=ob('carpi',120,140,w=26),y=yazi(120,240,'hat: tek çizgi',20,'#1d1d22'),z=yazi(360,240,'satıh: bütün alan',20,'#1d1d22'),**{f't{i}':ob('daire',X,Y0,w=11,c='#b5302a') for i,(X,Y0) in enumerate([(280,70),(350,55),(430,75),(300,125),(375,115),(445,140),(275,180),(345,175),(415,195)])}),
 Q('Bir tepeyi tutuyorsun. Yandaki birlik kendi tepesinden atıldı ve geride yeni bir tepeye tutundu. **Bu emre göre sen ne yaparsın?**',['Kendi tepemde kalırım','Onun hizasına çekilirim','Hemen onun tepesine koşarım'],
   'Eski kuralda bir delik bütün cepheyi geri çekerdi. Bu emirle **herkes kendi yerini** tuttu, delik büyümedi.',['Bu, eski **çizgi** düşüncesiydi: bir delik herkesi geri çeker. Yeni emir tersini söylüyordu: yandakine bakıp çekilme, yerini tut.','O zaman senin tepen boş kalırdı. Emir şuydu: yandakine bakma, **kendi yerini** tut.'],'sakarya',yeni=0),
 dict(G('Sakarya Savaşı **22 gün 22 gece** sürdü. Yunan ordusu Ankara’ya ulaşamadan geri çekildi. Komutanlar haritayı masada değil, tepede okuyordu.','krt-duatepe',[.55,.3,1.1]),ses='vftop'),
 T('Sonra bir yıl süren bir sessizlik. İki ordu da iki yüz bin kişiye yakındı. Ama siperdeki orduya saldıran, **o noktada üç kat** kalabalık olmalıydı.',yeni=1,a=kt(120,140,'savunan\n1',130,100,MA,z1=22),b=kt(345,140,'saldıran\n3',200,150,KI,z1=26)),
 T('Toplamda eşitsen tek yol var: bir yere gizlice yığılmak, geri kalanı az askerle tutmak. Senin **yirmi tümenin** var; bir tümen yaklaşık on bin kişi.',yeni=1,t=ob('vfyigin',240,140,n=10,top=20,kar=4)),
 dict(kd='Güneyde karşında **4 tümen** var. Kuzeyi tutmak için en az **5 tümen** bırakmalısın. Yirmi tümenin kaçını güneye yığarsın?',kisa='Güneyde 4 tümene karşı üç kat olmalısın, kuzeyde en az 5 tümen kalmalı.',a=dict(t=ob('vfyigin',240,140,n=10,top=20,kar=4)),yeni=1,min=6,max=18,bas=10,birim='tümen güneye',kim='t',ders='buyuk-taarruz',
   son=[[11,0,'Dört tümene karşı üç kat değilsin. Saldırı siperlerin önünde **durur**.'],[15,1,'Güneyde en az üç kat oldun, kuzey de boş kalmadı. Gerçek plan da buydu: **gizlice güneye yığılmak**.'],[18,0,'Güney çok güçlü, ama kuzeyde beşten az tümen kaldı. Karşı taraf **oradan Ankara’ya yürür**.']]),
 dict(G('**26 Ağustos 1922**, Kocatepe. Birlikler haftalarca gece yürümüş, gündüz ağaç altında saklanmıştı. Saldırı beklenmeyen yerden geldi. 30 Ağustos’ta Yunan ordusunun büyük bölümü dağılmıştı.','krt-kocatepe',[.5,.3,1.02]),ses='vftop'),
 T('Emir ünlüdür: “Ordular, ilk hedefiniz **Akdeniz’dir**. İleri!” Dokuz günde İzmir’e varıldı. **9 Eylül’de** Türk süvarisi şehre girdi.',yeni=1,h=har(goster='Afyon Uşak İzmir Ankara',yol='Afyon Uşak İzmir',vur='İzmir',bak='100,120,1.7',alt='Uşak Ankara')),
 G('Bu günlerin ağır bir yüzü de var. Çekilen Yunan ordusu geçtiği kasabaları yaktı. İzmir’de çıkan büyük yangında on binlerce insan öldü ya da kaçtı. Kimin çıkardığı **hâlâ tartışmalı**.','krt-yangin',[.6,.45,1.08]),
 dict(tk=1),
 # ── 7
 BL('Masadaki savaş','1922–1923','Silahlar sustu. Kazanılanın kâğıda geçmesi gerekiyor.'),
 T('Geriye Doğu Trakya, İstanbul ve Boğazlar kalmıştı. Orada **İngiliz askeri** duruyordu. İki taraf karşı karşıya geldi ama kimse ilk kurşunu atmadı. **Mudanya’da** ateşkes imzalandı, Trakya savaşmadan geri alındı.',yeni=1,h=har(bolge='bogaz trakya',lej='bogaz=İngiliz askeri',goster='İstanbul Edirne Mudanya Çanakkale',vur='Mudanya',bak='90,75,2',alt='Mudanya')),
 T('Barış görüşmesi İsviçre’de, **Lozan’da** olacaktı. Müttefikler iki davetiye yolladı: biri Ankara’daki Meclis’e, biri İstanbul’daki padişaha.',yeni=1,a=kt(120,140,'davetiye\nAnkara',170,100,YE,z1=20),b=kt(360,140,'davetiye\nİstanbul',170,100,KU,z1=20)),
 Q('Aynı ülkeden **iki ayrı heyet** masaya otursa bu kimin işine yarar?',['Karşı tarafın','Ankara’nın, oyu ikiye çıkar','Padişahın, tek söz onun olur'],
   'Karşı taraf birini ötekine karşı kullanırdı. Ankara’nın **tek ses** olması gerekiyordu.',['Masada oy sayılmaz, pazarlık yapılır. İki heyet çelişince **karşı taraf** kazanırdı.','Ankara’nın heyeti de masada olacaktı, yani tek söz kimsenin olmazdı. Bu karışıklık **karşı tarafın** işine yarardı.'],'lozan',yeni=0),
 G('Meclis **1 Kasım 1922’de** saltanatı, yani padişahlığı kaldırdı. Son padişah altıncı Mehmed, iki hafta sonra sarayın arka kapısından çıkıp bir İngiliz gemisine bindi.','krt-vahdettin',[.6,.5,1.1]),
 G('Lozan’da **İsmet Paşa** aylarca pazarlık etti. En zorlu konulardan biri **kapitülasyonlardı**: yabancı tüccar daha az vergi ödüyor, suç işlerse kendi konsolosluğunda yargılanıyordu.','krt-lozan',[.35,.4,1.1]),
 Q('Heyetin emri açık: **kendi ülkende kendi yasanı uygulamanı** engelleyen şeyi kabul etme, gerekirse masadan kalk. Karşı taraf bunlardan hangisini isterse kalkarsın?',['Kapitülasyonlar sürsün','Borcun bir kısmını siz ödeyin','Musul’u sonra görüşelim'],
   'Yasan yabancıya işlemiyorsa bağımsız değilsin. Görüşmeler gerçekten koptu, sonra yeniden başladı ve kapitülasyonlar **kaldırıldı**.',['Borç ağır ama pazarlık edilebilir; taksite bağlandı. Yasanı kendi ülkende geçersiz kılan **kapitülasyonlardı**.','Musul önemliydi ama gerçekten de sonraya bırakıldı. Yasanı kendi ülkende geçersiz kılan **kapitülasyonlardı**.'],'lozan',yeni=1,a=kt(90,140,'borçlar',130,90,KU),b=kt(240,140,'Musul',130,90,KU),c=kt(390,140,'kapitü-\nlasyonlar',130,90,KU)),
 T('**24 Temmuz 1923**. Lozan Antlaşması imzalandı, bugünkü sınırların büyük bölümü çizildi. Ekimde son işgal askerleri İstanbul’dan ayrıldı.',yeni=1,h=har(kom=1,sinir=1,dolu=1,goster='Ankara İstanbul İzmir Erzurum')),
 G('Bir sözleşme daha vardı: **nüfus mübadelesi**, yani değiş tokuşu. 1,2 milyon kadar Ortodoks Yunanistan’a, 400 bine yakın Müslüman Türkiye’ye geçmek zorunda kaldı. Kimseye sorulmadı.','krt-mubadil',[.45,.25,1]),
 # ── 8
 BL('Yeni ülke','1923–1938','Savaş bitti, sınır çizildi. Şimdi bu devletin bir adı ve kuralları olacak.'),
 T('**29 Ekim 1923**. Meclis anayasaya tek bir cümle ekledi: “Türkiye Devleti’nin hükümet şekli **cumhuriyettir**.” Yani devletin başı artık doğuştan gelmez, seçilir. İlk cumhurbaşkanı Mustafa Kemal oldu.',yeni=1,a=kt(240,140,'“Hükümet şekli\ncumhuriyettir.”',390,150,AC,z1=32)),
 G('1924’te **halifelik**, yani Müslümanların din önderliği makamı da kaldırıldı. Son halife Abdülmecid Efendi ailesiyle sürgüne gitti.','krt-halife',[.5,.2,1.05]),
 T('1926’da **Medeni Kanun** çıktı. Birden çok kadınla evlenmek yasaklandı, kız ve oğul mirastan eşit pay aldı. Eskiden her dinin kendi aile kuralı vardı; artık herkese tek yasa.',yeni=1,**ODA,a=kisi(150,238,c='#8a5a6a',kad=1,t='Ayşe: 1 pay'),b=kisi(330,238,c='#4a6a8a',t='Hasan: 1 pay')),
 G('1928’de **yeni harfler** geldi. Okuma bilen de bilmeyen de aynı sıraya oturdu. Okuryazarlık sekiz yılda iki katına çıktı; ama yeni kuşak dedesinin mektubunu okuyamaz oldu.','krt-harf2',[.45,.35,1.05]),
 T('Yol düz değildi. 1925’te doğuda **Şeyh Said ayaklanması** çıktı. Hükümet sert yasalar çıkardı, muhalefet partisini de kapattı. Kendisi bunu güvenlikle açıkladı; partililer asıl hedefin **muhalefet** olduğunu söyledi.',yeni=1,a=kt(125,140,'hükümet:\n“güvenlik”',200,100,KU,z1=20),b=kt(355,140,'partililer:\n“hedef muhalefet”',210,100,KI,z1=20)),
 G('Kadınlar 1934’te milletvekili **seçme ve seçilme** hakkını aldı, ertesi yıl Meclis’e girdiler. Ama kısa denemeler dışında tek parti vardı; çok partili seçim **1946’da** geldi.','krt-kadin',[.5,.35,1.05]),
 T('Ülke yoksuldu, dört kişiden üçü köyde yaşıyordu. Devlet üç bin kilometreye yakın **yeni demiryolu** döşedi, ilk büyük fabrikaları kurdu.',yeni=1,h=har(sinir=1,goster='Ankara Sivas Samsun',yol='Ankara Sivas Samsun')),
 T('**10 Kasım 1938’de** Atatürk öldü. Ülke hâlâ yoksuldu. Ama yirmi yıl önce limanları tutulan, ordusu dağıtılan bu yer artık **kendi yasasını yapan** bir devletti.',yeni=1,h=har(kom=1,sinir=1,dolu=1,goster='Ankara')),
 dict(tk=1),
 dict(sr='Son iş. Zinciri sen kur: hangisi önce olmasaydı **sonraki olamazdı**? İlkinden başlayarak sırayla dokun.',o=['Dernekler birleşti','Ankara’da Meclis açıldı','Düzenli ordu kuruldu','Lozan’da masaya oturuldu','Cumhuriyet ilan edildi'],ders='hatirlamak',
   no=['Bu en baştaydı.','Bundan önce ülke adına konuşacak **birleşmiş** bir hareket gerekiyordu.','Orduyu kuran karar bir **Meclis’ten** çıktı. Önce o olmalı.','Masaya eşit oturmak için önce **sahada** kazanmak gerekiyordu.','Cumhuriyetin adı, sınırları tanındıktan **sonra** kondu.'],
   ok='Önce dernekler, sonra Meclis, sonra ordu, sonra masa, en sonda da **devletin adı**. Savaşı ve barışı kazandıran bu sıraydı.'),
 T('Film burada bitiyor. Ayrıntılar derslerde: orada cepheyi **sen tutacak**, Lozan’da masaya **sen oturacaksın**.',yeni=1,a=ob('kalabalik',240,215,n=14,w=26),y=yazi(240,90,'Çöküşten Cumhuriyet’e',30,K)),
])
