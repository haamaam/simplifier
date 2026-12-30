"""Beden dili, birinci yarı: yüzde 93 efsanesi, kavuşuk kol, normal hâl, yüz, yalan, sorular, duruş, göz, eller. beden-dili.py kullanır.
Kaynaklar: Mehrabian 1967 (iki deney) ve kendi açıklaması; Bond ve DePaulo 2006 (yalan sezme %54); Barrett ve ark. 2019 (yüz ifadeleri); Friedman ve Elliot (kavuşuk kol); Binetti ve ark. 2016 (göz teması, 498 kişi); güç duruşu toplu incelemesi 2022. Kaynaksız, genel bilgi: jestler, durak, grup düzeni."""
from ortak import *
F=FF('bed-')
STU=dict(zf=ob('fon',240,145,z=-9,c='#e9e3d8'),zz=ob('zemin',240,256,z=-8,c='#c9bca4'))
V0=dict(kol='yan',ayak='acik',ifade='notr',t='',omuz=0,one=0,bas=0,ust='#2f5a8a',alt='#3a3f4a',boy=212)
def temiz(d):   # karar: an actor of an earlier scene leaves when it is not listed again
  gor=set()
  for q in d:
    a=q.get('a') or {}
    for i in gor-set(a): a[i]=None
    gor|=set(a);q['a']=a
  return d
def kk2(kim,h,*d,**k): return kk(kim,h,*temiz(d),**k)
def P(x,**k): return ob('bdein',x,262,**dict(V0,**k))
SEN=dict(ust='#2f5a8a');DEF=dict(kad=1,sac='#4a2d20',ust='#7a3b2e');KER=dict(sakal=1,ust='#3f7a4c');YAS=dict(sac='#b9b5ad',ust='#5a4a7a')
def bir(**k): return dict(**STU,a1=P(240,**k))
def iki(a,b): return dict(**STU,b1=P(140,**a),b2=P(340,**b))
def uc(a,b,c): return dict(**STU,c1=P(88,**a),c2=P(240,**b),c3=P(392,**c))
def yuz(**k): return dict(zf=ob('fon',240,145,z=-9,c='#e9e3d8'),y1=ob('bdeyuz',240,132,**dict(dict(t='',isaret='',ifade='notr'),**k)))
def el(ad,**k): return dict(zf=ob('fon',240,145,z=-9,c='#e9e3d8'),e1=ob('bdeel',240,140,**dict(dict(ad=ad,t=''),**k)))
def tk(ad,**k): return dict(zf=ob('fon',240,145,z=-9,c='#e9e3d8'),k1=ob('bdetok',240,140,**dict(dict(ad=ad,t=''),**k)))
def kus(ks,**k): return dict(zf=ob('fon',240,145,z=-9,c='#d9c9a8'),q1=ob('bdekus',240,135,**dict(dict(k_=ks,isaret=''),**k)))
def yan(m,**k): return dict(**STU,n1=ob('bdeyan',240,240,**dict(dict(m=m,geri=0,t=''),**k)))
def sec(h,*tur): return dict(t='gysec',h=h,tur=[dict(b=q[0],d=0,ex=q[1],o=list(q[2:]),**({'yat':1} if q[2]['ak']!='bdein' else {})) for q in tur])
def g(t,no=None,ak='bdein',**k): return dict(dict(ak=ak,t=t,sus=1,**({'no':no} if no else {})),**k)

# ───────── 1
ilk=D('ilk','Yüzde 93 yalanı',7,
 A('İki hafta sonrası',
  T('Bu sensin. İki hafta içinde iki önemli günün var: perşembe bir **iş görüşmesi**, ertesi cumartesi arkadaşın Kerem’in kimseyi tanımadığın **daveti**.',**bir(**SEN,kol='onde',ifade='sikik',t='sen')),
  T('Komşun Defne tiyatro oyuncusu. Her gece bedeniyle yalan söyler, işi bu. Teklifi: “Akşamları gel, **görmeyi** ve **durmayı** çalışalım.”',yeni=1,**iki(dict(SEN,t='sen'),dict(DEF,kol='bel',ifade='gulumse',t='Defne'))),
  T('Defne’nin ilk şartı var: “İnternette okuduğun **işaret sözlüğünü** kapıda bırak. Burnunu kaşıyan, burnu kaşındığı için kaşıyor olabilir.”',yeni=1,**iki(dict(SEN,t='sen',ifade='saskin'),dict(DEF,kol='burun',ifade='gulumse',t='Defne')))),
 A('Şu ünlü rakam',
  T('“İletişimin yüzde 93’ü sözsüzdür.” Seminerlerin demirbaşı: %7 söz, %38 ses, %55 yüz. Kaynağı psikolog Albert Mehrabian’ın 1967’deki **iki küçük deneyi**.',**STU,a=cb(120,20,'söz','%7'),b=cb(240,92,'ses','%38'),c=cb(360,132,'yüz','%55')),
  T('Deneyde insanlar **tek bir kelime** duydu, yanında bir ses tonu ya da bir yüz fotoğrafı vardı. Soru şuydu: konuşan karşısındakini seviyor mu?',yeni=1,**yuz(ifade='kizgin',isaret='90,60,“canım”')),
  T('Sonuç yalnız şu: söz ile yüz **çeliştiğinde**, duyguyu yüzden okuruz. Mehrabian da rakamın başka konuşmalara uymadığını kendisi yazdı.',yeni=1,**yuz(ifade='kizgin',isaret='90,60,“iyiyim”')),
  T('Denemesi kolay: yabancı dilde bir filmi sessiz izle. Yüzde 93’ünü anlaman gerekirdi. **Kimin üzgün olduğunu** anlarsın, neden üzgün olduğunu değil.',yeni=1,**iki(dict(DEF,ifade='uzgun',kol='kalp'),dict(KER,ifade='sikik',kol='acik')))),
 tani('Söz mü, yüz mü?',
  q3('Kerem’e “Kırıldın mı?” dedin. “Yok canım” dedi; sesi düz, gözü yerde. Hangisi ağır basar?',bir(**KER,ifade='uzgun',by=.9,kol='cep',t='“Yok canım”'),['Yüzü ve sesi','Söylediği söz','İkisi de boş'],'Rakamın geçerli olduğu yer tam burası: konu **duygu** ve söz yüzle çelişiyor.',['','Duygu sorusunda çelişki varsa söz geride kalır.','Çelişkinin kendisi bir haber.']),
  q3('Görüşmede işin **maaşını ve saatlerini** anlattılar. Bunun yüzde kaçı beden dilinden gelir?',iki(dict(SEN,t='sen'),dict(YAS,kol='anlat',t='müdür')),['Neredeyse hiçbiri','Yaklaşık yüzde elli beşi','Yüzde doksan üçü'],'Bilgi **sözle** taşınır. Beden, o bilgiyi nasıl bir havayla söylediğini anlatır.',['','O sayı yalnız yüz ve duygu içindi.','Öyle olsaydı maaşı mimikten bilirdin.'])))

# ───────── 2
kol=D('kol','Kavuşan kollar',8,
 B('soru','Bu kişi ne hissediyor?',
  T('Dört insan, **aynı kollar**. Kitaplar “savunmada, kapalı” der. Dört soruya sırayla dokun, sahnenin gerisini gör.',**uc(dict(KER,kol='kavusuk'),dict(DEF,kol='kavusuk'),dict(YAS,kol='kavusuk'))),
  ZZ('Durakta bekleyen?','Aralık ayı, saat yedi buçuk, ceketi ince. **Üşüyor.** Sıcak bir odada aynı kolu görmezdin.',**bir(**KER,kol='kavusuk',omuz=.8,ifade='sikik')),
  ZZ('Bulmaca çözen?','Zor bir soruya dalmış. Bir araştırmada kolunu kavuşturanlar çözülmez soruda **daha uzun** direndi.',**bir(**DEF,kol='kavusuk',ifade='dusun')),
  ZZ('Konser izleyen?','Oturacak yer yok, elini koyacak yer yok. Yüzü gülüyor, ayağı tempo tutuyor. Yalnızca **rahat**.',**bir(**YAS,kol='kavusuk',ifade='gercek',ayakT=1)),
  ZZ('Azar işiten?','Az önce kolları açıktı. Müdür sesini yükseltince kapandı, bir adım geriledi. İşte bu **bir şey söylüyor**.',**bir(**SEN,kol='kavusuk',ifade='sikik',omuz=.6,bx=-.8)),giris=1),
 A('Üç soru',
  T('Dördünü ayıran kol değildi. Defne’nin üç sorusu vardı ve bundan sonra her derste kullanacaksın.',**uc(dict(KER,kol='kavusuk',omuz=.8),dict(DEF,kol='kavusuk',ifade='dusun'),dict(YAS,kol='kavusuk',ifade='gercek'))),
  T('**Bağlam:** Ortam bunu açıklıyor mu? Soğuk, dar koltuk, ağır çanta, yorgunluk. Açıklıyorsa orada dur.',yeni=1,**bir(**KER,kol='kavusuk',omuz=.8,t='soğuk mu?')),
  T('**Normal hâl:** Bu kişi hep böyle mi durur? Yoksa bir an **önce** değişti mi?',yeni=1,**iki(dict(SEN,kol='acik',t='bir dakika önce'),dict(SEN,kol='kavusuk',t='şimdi'))),
  T('**Küme:** Aynı şeyi söyleyen en az **üç** işaret var mı? Kol, ses, mesafe, bakış… Tek işaret, işaret değildir.',yeni=1,**bir(**SEN,kol='kavusuk',ifade='sikik',omuz=.6,bx=-.8,t='kol + omuz + bakış'))),
 fms('Hangi soru?','Her cümle üç sorudan birini cevaplıyor.',[('b','Bağlam'),('n','Normal hâl'),('k','Küme')],
  ('🥶','Balkonda konuşuyorsunuz, hava dört derece','b','Titremek ve kapanmak **havadan**.','Kişiyi değil **ortamı** anlatıyor.'),
  ('🗣️','Kerem zaten hep hızlı konuşur','n','Onun **alıştığı** hızı bu.','Kerem’in **her zamanki** hâlini anlatıyor.'),
  ('🧩','Sesi kısıldı, geri çekildi, cevapları tek kelime','k','Üç işaret **aynı yönü** gösteriyor.','Burada birkaç işaret **bir arada**.'),
  ('🪑','Sandalyenin kolu yok, bardak elinde','b','Elini koyacak **yer** arıyor olabilir.','Kişiyi değil **eşyayı** anlatıyor.'),
  ('📉','Bir saattir gülüyordu, bu konuda sustu','n','**Kendi** hâlinden saptı.','Az önceki hâliyle **karşılaştırıyor**.')))

# ───────── 3
taban=D('taban','Önce normalini gör',8,
 A('Beş dakikalık havadan sudan',
  T('Defne: “İyi bir seyirci oyuncunun ilk sahnesini dikkatle izler. **Sakinken nasıl** olduğunu bilmezsen, neyin değiştiğini nereden bileceksin?”',**iki(dict(SEN,t='sen'),dict(DEF,kol='anlat',t='Defne'))),
  T('Bu yüzden önemli konuyu hemen açma. Yol, hava, yemek konuş. O sırada **dört şeye** bak: eli ne yapıyor, ne hızda konuşuyor, nereye bakıyor, ayağı durur mu?',yeni=1,**bir(**KER,kol='tekcep',ayakT=1,isaret='',t='eli, sesi, gözü, ayağı')),
  T('Sonra asıl soruyu sor ve **farkı** ara. Çıkan yeni hareket kadar, **duran** hareket de haberdir.',yeni=1,**iki(dict(KER,kol='anlat',t='önce'),dict(KER,kol='onde',t='sonra')))),
 dict(t='bdefark',h='Ne değişti?',b='Önce ve sonra',tur=[
  dict(b='Kerem davet için **içecekleri** alacaktı. Önce sohbet et, sonra **asıl soruyu** sor.',sohbet='Yol nasıldı,\ntrafik var mıydı?',soru='İçecekleri\naldın mı?',k=dict(KER,ayakT=1),once=dict(kol='tekcep',ifade='gulumse'),sonra=dict(kol='ense',ifade='sikik'),
   o=['Eli ensesine gitti','Ayağını sallamaya başladı','Bir elini cebine soktu'],no=['','Ayağı sohbette de sallanıyordu. Onun **normali** bu.','Eli sohbet ederken cepteydi; soruda **çıktı**.'],ex='Ayak hep sallanıyordu. Yeni olan **ense** ve kaybolan gülümseme. “Unuttun galiba?” diye gülerek sorabilirsin.'),
  dict(b='İş arkadaşın Nil heyecanlı biridir. Teslim tarihini sor.',sohbet='Hafta sonu\nne yaptın?',soru='Cuma gününe\nyetişir mi?',k=dict(DEF,ifade='gulumse'),once=dict(kol='anlat'),sonra=dict(kol='onde'),
   o=['Elleri durdu','Gülümsemeye başladı','Kollarını iki yana açtı'],no=['','Gülümseme iki hâlde de **aynı**.','Kolları sohbette açıktı; şimdi **kapandı**.'],ex='Duran hareket de değişimdir. Dili “yetişir” dese bile sor: “Seni **zorlayan** bir yer var mı?”'),
  dict(b='Kiralık daireyi gezdiren emlakçı. Kolları baştan beri kavuşuk.',sohbet='Mahalle\nsakin mi?',soru='Kışın duvarlar\nnem yapıyor mu?',k=dict(YAS,kol='kavusuk'),once=dict(ifade='notr'),sonra=dict(ifade='dusun',bx=-.9),
   o=['Gözünü kaçırdı','Kollarını kavuşturdu','Bir adım geri çekildi'],no=['','Kollar en baştan kavuşuktu.','Yerinden **kıpırdamadı**.'],ex='Saklıyor da olabilir, **hatırlamaya** çalışıyor da. Göz kaçırmak kanıt değil; dolap arkasındaki duvara kendin bak.')]),
 tani('Değişim ne demek?',
  q3('Nil’in elleri soruda durdu. Şimdi elinde ne var?',bir(**DEF,kol='onde',ifade='gulumse',t='Nil'),['Yeni bir soru sebebi','Yalan söylediğinin kanıtı','Hiçbir şey'],'Değişim “**burada bir şey var**” der, ne olduğunu söylemez. Onu ancak konuşarak öğrenirsin.',['','Yorgunluk, hesap yapma, çekinme de elleri durdurur.','Bir saattir sallanan eller boşuna durmaz.']),
  q3('Yeni tanıştığın biri **sürekli** gözünü kaçırıyor. İlk düşüncen?',bir(**YAS,ifade='dusun',bx=-.9,kol='cep'),['Belki normali budur','Benden hiç hoşlanmadı','Bir şey gizliyor'],'Çekingen insanlar vardır, bakışı ağır bulan **kültürler** ve kişiler vardır. Karşılaştıracak bir “öncesi” elinde yok.',['','Bunun için **değişim** görmen gerekir.','Gizleyenler çoğu kez gözünün içine bakar.'])))

# ───────── 4
yz=D('yuz','Yüz ne kadar ele verir?',8,
 A('İki gülümseme',
  F('1860’larda Fransız hekim Duchenne, yüz kaslarına elektrik verip hangi kasın ne yaptığını çıkardı. Bulduğu şey bugün onun **adıyla** anılıyor.','duc'),
  T('Nezaket gülümsemesi **ağızla** yapılır. Dudak köşeleri kalkar, gözler olduğu gibi kalır.',yeni=1,**yuz(ifade='gulumse',isaret='165,96,yalnız ağız,34,64')),
  T('İçten gülümsemede yanak kalkar, göz **kısılır**, gözün kenarı kırışır. Buna Duchenne gülümsemesi denir.',yeni=1,**yuz(ifade='gercek',isaret='92,-60,göz kenarı,64,-6')),
  T('Kesin ayraç değil: iyi oyuncular göz kenarını da **bilerek** kırıştırır. Nezaket gülümsemesi de kötü bir şey değil; kasiyer sana onu **hediye** ediyor.',yeni=1,**iki(dict(KER,ifade='gulumse',t='nezaket'),dict(DEF,ifade='gercek',t='içten')))),
 sec('Hangisi içten?',
  ('Göz kenarına bak: hangisi **gerçekten** eğleniyor?','Yanak kalkmış, göz **kısılmış**, kenarı kırışmış.',g('Gözü kısık','',ak='bdeyuz',ifade='gercek',sakal=1),g('Gözü iri','Yalnız ağzı gülüyor: **nezaket** gülümsemesi.',ak='bdeyuz',ifade='gulumse',sakal=1)),
  ('Fotoğrafçı “gülün” dedi. Hangisi yalnızca **poz** veriyor?','Ağız gülüyor, göz **aynı kalmış**. Bir dahaki pozda komik bir şey düşün.',g('Gözü iri','',ak='bdeyuz',ifade='gulumse',kad=1,sac='#4a2d20'),g('Gözü kısık','Bunun gözü de gülüyor.',ak='bdeyuz',ifade='gercek',kad=1,sac='#4a2d20'))),
 A('Kızgın yüz masalı',
  T('Çatık kaş, sıkılı ağız: “kızgın yüz”. Emojiden bile tanırsın. Peki kızan insan gerçekten **böyle** mi görünür?',**yuz(ifade='kizgin',sakal=1)),
  T('Beş araştırmacı bini aşkın çalışmayı taradı: insanlar öfkelenince kaşlarını ortalama **dörtte bir ile üçte bir** arası çatıyor. Çoğu öfke başka görünür.',yeni=1,**uc(dict(KER,ifade='kizgin',t='çatar'),dict(DEF,ifade='gulumse',t='gülümser'),dict(YAS,ifade='sikik',t='susar'))),
  T('Tersi de doğru: kaş çatan kişi kızgın olmayabilir. **Odaklanmış**, gözünü güneş almış ya da midesi ağrıyor olabilir.',yeni=1,**uc(dict(KER,ifade='kizgin',t='düşünüyor'),dict(DEF,ifade='agri',t='başı ağrıyor'),dict(YAS,ifade='kizgin',t='uzağı görmüyor')))),
 tani('Toplantıda',
  q3('Sen anlatırken müdür **kaşını çattı**. Önceki sunumda da aynıydı ve sonunda “çok iyi” demişti.',bir(**YAS,ifade='kizgin',kol='cene',t='müdür'),['Dinliyor, sürdürürüm','Beğenmedi, burada keserim','Kızdı, özür dilerim'],'Onun **normali** bu: dikkat yüzü. Yine de sonunda “Takıldığınız yer var mı?” diye sorabilirsin.',['','Elindeki önceki örnek **tersini** söylüyor.','Özür dileyecek bir şey olmadı.']),
  q3('Birinin ne hissettiğini **en sağlam** nasıl öğrenirsin?',iki(dict(SEN,t='sen'),dict(DEF,ifade='sikik',kol='kavusuk')),['Ona sorarak','Yüzüne dikkat kesilerek','Kollarına bakarak'],'“Biraz durgunsun, **iyi misin?**” Beden dili bu soruyu ne zaman soracağını gösterir.',['','Yüz tek başına sık sık yanıltır.','Kol sana havayı da anlatabilir.'])))

# ───────── 5
def ys(b,k,y,kisa): return dict(b=b,k=k,y=y,kisa=kisa)
yalan=D('yalan','Yalanı görebilir misin?',9,
 A('Bir iddia',
  T('Defne: “Tiyatrodan sekiz arkadaşım sana birer cümle söyleyecek. Kimi doğru, kimi uydurma. **Bedenlerine bak**, tahmin et.”',**iki(dict(SEN,t='sen'),dict(DEF,kol='acik',ifade='gulumse',t='Defne'))),
  T('Bildiğin her şeyi kullan: göz kaçırma, burun, eller, ter, ayak. Hızlı karar ver; sonucu **en sonda** birlikte göreceğiz.',yeni=1,**uc(dict(KER,kol='burun'),dict(DEF,kol='onde',elT=1),dict(YAS,ter=1,kol='ense')))),
 dict(t='bdeyalan',h='Sekiz kişi, sekiz cümle',b='Doğru mu, yalan mı?',tur=[
  ys('“Geçen yaz Kaçkarlar’da dört gün **çadırda** kaldım.”',dict(sakal=1,sac='#5a3a1f',ust='#a5502c',kol='burun',ifade='sikik'),0,'Çadırda dört gün'),
  ys('“Lisede okulun **satranç** birincisiydim.”',dict(kad=1,sac='#b98a4a',ust='#8a6a2a',kol='yan',ifade='gulumse'),1,'Satranç birincisi'),
  ys('“Bir keresinde **asansörde** üç saat mahsur kaldım.”',dict(YAS,kol='onde',elT=1,ter=1),0,'Asansörde üç saat'),
  ys('“Hiç **uçağa** binmedim.”',dict(ust='#8a6a2a',kol='acik',ifade='gercek'),0,'Uçağa binmedi'),
  ys('“Üç **kedim** var, biri tek gözlü.”',dict(kad=1,sac='#1f1a18',ust='#2f5a8a',kol='ense',bx=-.9),1,'Üç kedi'),
  ys('“Dedem **trombon** çalardı.”',dict(sac='#7a4a26',ust='#5a4a7a',kol='kavusuk',ayakT=1),1,'Trombon çalan dede'),
  ys('“Bir **ayda** on iki kilo verdim.”',dict(sakal=1,sac='#1f1a18',ust='#7a3b2e',kol='bel',ifade='gulumse'),1,'Ayda on iki kilo'),
  ys('“Çocukken **denizde** bir gün kayboldum.”',dict(kad=1,sac='#b9b5ad',ust='#3f7a4c',kol='kalp',ifade='uzgun'),0,'Denizde kaybolmak')],
  ex='Dördü doğru, dördü yalandı. Hiçbir hareket cevaba **bağlı değildi**: doğru söyleyen de terledi, yalancı da rahattı. Gerçek hayatta da buna yakın.'),
 A('Yazı turadan dört puan fazla',
  T('İki yüzden çok araştırma toplandı, yaklaşık yirmi beş bin kişi yalan aradı. Ortalama isabet: **yüzde 54**. Yazı tura elli verir.',**STU,a=cb(150,93,'yazı tura','%50'),b=cb(330,100,'insan','%54',c='#2f5a8a')),
  T('Polis, hâkim, psikolog? Uzmanlar da **aynı yerde** çıktı. Daha iyi görmüyorlar, yalnızca daha emin konuşuyorlar.',yeni=1,**uc(dict(KER,kol='bel',t='polis'),dict(YAS,kol='cati',t='hâkim'),dict(DEF,kol='cene',t='psikolog'))),
  F('Yalan makinesi de yalanı ölçmez; nabız, nefes ve ter ölçer. Korkan masum da **terler**. Sonucu bu yüzden bugün hâlâ tartışılıyor.','yalan'),
  T('Neden göremiyoruz? Çünkü yalancının bedeni ile **gergin** insanın bedeni aynı. Gördüğün şey stres; stresin sebebi görünmez.',yeni=1,**iki(dict(SEN,ter=1,kol='onde',elT=1,t='yalan söylüyor'),dict(SEN,ter=1,kol='onde',elT=1,t='yanlış anlaşılmaktan korkuyor')))),
 tani('Kasadaki eksik',
  q3('Kasadan para eksildi. Çırağa sordun; **kızardı, terledi**, sesi titredi. Ne biliyorsun?',bir(**KER,ter=1,kol='onde',elT=1,ifade='sikik',t='çırak'),['Gergin olduğunu','Parayı aldığını','Bir şey sakladığını'],'Suçlanan herkes gerilir. **Kasa kaydına** bak; beden dili mahkeme değildir.',['','Masum biri de aynı görünür.','Saklayan da, korkan da terler.']),
  q3('Satıcı gözünün içine bakıp hiç kıpırdamadan “kazasız” dedi. Bu **güven** verir mi?',bir(**YAS,kol='yan',ifade='gulumse',t='satıcı'),['Hayır, kayda bakarım','Evet, bakışı çok sağlam','Evet, eli titremedi'],'Göz kaçırmanın yalan işareti olduğunu **yalancı da** biliyor. Hasar kaydı ise kimseye bakmaz.',['','Bakış, bilerek yapılabilen bir şeydir.','Rahat yalan söyleyen çok insan var.'])))

# ───────── 6
sor=D('sor','İzleme, sor',8,
 A('Beden yerine hikâye',
  T('Araştırmacılar yön değiştirdi: yalancının bedenine değil, **işine** bak. Uydurduğunu aklında tutmak, doğruyu anlatmaktan **zordur**.',**iki(dict(SEN,t='sen',kol='cene'),dict(KER,kol='anlat',ifade='dusun'))),
  T('İyi sorularla isabet bir derlemede **yüzde 71’e** çıktı; aynı deneylerde yalnız izleyenler 56’da kaldı. Yine de her on kişiden üçünde yanılıyorsun.',yeni=1,**STU,a=cb(150,103,'izleyen','%56'),b=cb(330,131,'soran','%71',c='#2f7d43'))),
 B('kartlar','Üç iyi soru',
  ZZ('Aç: “Baştan anlat”','Evet-hayır sorma. “O günü bana **baştan** anlatır mısın?” Doğru söyleyen ayrıntıya boğar, uyduran kısa keser.',i='1',**iki(dict(SEN,kol='acik'),dict(KER,kol='anlat'))),
  ZZ('Beklenmedik','“Tamir ne kadar sürdü?”yü hazırlamıştır. “**Beklerken nerede oturdun?**”u hazırlamamıştır.',i='2',**iki(dict(SEN,kol='cene'),dict(KER,ifade='dusun'))),
  ZZ('Kontrol edilebilir','“Bunu **kim** biliyor, fişi var mı?” Doğru söyleyen kontrol edebileceğin ayrıntılar verir. Uyduran bulanık konuşur.',i='3',**iki(dict(SEN,kol='acik'),dict(KER,kol='isaret')))),
 soh('İkinci el telefon','Satıcı','İlandaki telefon, parkta buluştunuz',
  (['Telefon tertemiz abi. Hiç açılmadı, tamir görmedi.'],
   ['Ne zaman, nereden aldın?','İki yıl önce, çarşıdaki bayiden. Faturası evde.','**Açık** ve kontrol edilebilir: tarih, dükkân, fatura.',1],
   ['Yalan söylüyorsun gibi geldi, gözünü kaçırdın.','Ayıp oluyor ama! Almayacaksan alma.','Göz kaçırma kanıt değil. Suçlanan kişi **kapanır**, artık bilgi alamazsın.',0]),
  (['Faturayı bulurum ya… Bir yerlerdeydi.'],
   ['Tamam. Ekranı neden değişti?','Ekran mı? Ha… O garantiden değişti sanırım.','Beklemediği soru: “hiç açılmadı” ile **çelişen** bir cevap geldi.',1],
   ['Tamamdır, sana güveniyorum.','Sağ ol kardeşim, pişman olmazsın.','Bulanık bir “bir yerlerdeydi” duydun. **Bir soru daha** sorabilirdin.',0]),
  (['Garantiden diyorum ya, kâğıdı yok ama.'],
   ['Ayarlardan parça geçmişine bakalım mı?','…Peki, bak. Orijinal olmayabilir ekran.','Bedenini izlemedin, **cihazı** konuşturdun. Artık fiyatı konuşabilir ya da gidersin.',1],
   ['Yemin eder misin?','Vallahi billahi orijinal.','Yemin **bedavadır**; ne doğruyu ne yalanı ayırır.',0])),
 tani('Kendi hayatında',
  q3('Ustaya boruyu değiştirtmiştin. “Değiştirdim” diyor, rahat görünüyor. En iyi soru?',bir(**YAS,kol='cep',ifade='gulumse',t='usta'),['Eskisini görebilir miyim?','Doğru söylüyorsun, değil mi?','Neden bana bakmıyorsun?'],'Çıkan parça **elle tutulur**. Kibar, suçlamayan ve cevabı kontrol edilebilen bir soru.',['','“Evet” demek bir saniye sürer.','Bakışı sana bir şey kanıtlamaz.']),
  q3('Bu soruları **her gün**, eşine dostuna sorar mısın?',iki(dict(SEN,kol='isaret',ifade='kizgin'),dict(DEF,ifade='uzgun')),['Hayır, ilişki yıpranır','Evet, herkes yalan söyler','Evet, alışkanlık olsun'],'İnsanların çoğu **çoğu zaman** doğru söyler. Bu sorular para, iş ve güvenlik için; sofra için değil.',['','Günlük yalanların çoğu küçük nezaketlerdir.','Sorguya çekilen dost, bir süre sonra uğramaz.'])))
