"""Evde kuvvet: aletsiz antrenman. Sağlık öğüdü değil; genel ilkeler. ACSM 2026 (haftada bölge başına yaklaşık 10 set, tükenmeye 2-3 tekrar kala), DSÖ 2020 (haftada en az 2 gün), Morton 2018 (protein ~1,6 g/kg)."""
from ortak import *
ODAC=dict(zf=ob('fon',240,145,z=-9,c='#e6ebe6'),zz=ob('zemin',240,238,z=-8,c='#b9a78a'),zm=ob('kutu',240,243,z=-7,w=380,h=12,t='',c='#4f7f86',cc='#3f6a70'))
KGT=dict(zf=ob('fon',240,145,z=-9,c='#f1efe6'))
MUT=dict(zf=ob('fon',240,145,z=-9,c='#efe4d2'),zz=ob('zemin',240,240,z=-8,c='#c2a57c'))
def fg(har,x=240,y=237,/,**k): return ob('kuvfig',x,y,har=har,**k)
def ks(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(c='#2f7d83'),**k)))

# ───────── 1
neden=D('neden','Neden kuvvet?',8,
 A('Emeklilik hesabı',
  T('Kas, otuz yaşından sonra **kendiliğinden** azalır; altmıştan sonra hızlanır. Kimse fark etmez, ta ki bir gün koltuktan kalkmak iş olana kadar. Kuvvet, geç kullanılacak bir **birikim hesabı**.',**KGT,a=cb(90,150,'30 yaş','',c='#2f7d83'),b=cb(200,130,'50','',c='#5a9aa0'),c=cb(310,100,'70','',c='#c8a05a'),d=cb(420,60,'80+','',c='#c8573a')),
  T('İyi haber: hesap **her yaşta** açılabiliyor. Doksan yaşındakilerle yapılan bir çalışmada bile sekiz haftada bacak kuvveti kat kat arttı; bazıları bastonunu bıraktı.',yeni=1,**ODAC,a=dict(ks(140,sac='#e2e0da',c='#7a5a7a')),b=ob('ok',200,170,x2=270,y2=170,w=5),c=fg('comelme',350)),
  T('Dünya Sağlık Örgütü’nün yetişkine önerisi: haftada **en az iki gün** bütün büyük kasları çalıştır. Uzun süre izlenen insanlarda haftada 30–60 dakika kuvvet çalışması, **yüzde 10–20** daha az ölümle birlikte görülüyor.',yeni=1,**KGT,a=kt(130,130,'2 gün',150,80,'#d9ecea',z1=30),b=kt(340,130,'30–60 dk\nhaftada',170,90,'#d9ecea',z1=24))),
 fms('Duyduğun söz','Spor salonunda, kahvede, internette. Hangisi yerinde?',[('d','Doğru'),('y','Yanlış')],
  ('👩','Kadınlar ağırlık kaldırırsa kocaman olur.','y','Büyük kas **yıllar**, çok yemek ve çoğu zaman ilaç ister. Kemik erimesine karşı ise en iyi savunmalardan.','Kaç yılda, ne kadar yemekle?'),
  ('🏠','Aletsiz çalışarak da kas büyür.','d','Kas aleti tanımaz, **zorlanmayı** tanır. Hafif yük bile sona yaklaşınca büyütüyor.','Kas neyi hisseder?'),
  ('🔥','Mekik çekersem göbeğim erir.','y','Yağ, çalışan kasın **üstünden** değil bütün bedenden gider.','Yağ hangi kasın üstünde duruyor diye bilir mi?'),
  ('🦵','Diz ağrısı olan bacak çalıştırmamalı.','y','Uyluk kası dizin **amortisörü**. Doğru hareket ve doktor onayıyla çoğu zaman ağrıyı azaltır.','Dizi kim taşıyor?'),
  ('⏱️','Haftada bir saat bile fark yaratır.','d','En büyük kazanç **sıfırdan bire** geçerken.','Hiç yapmayan neyi kazanır?')),
 A('Önce şunları oku',
  T('Göğüs ağrısı, bayılma, kontrolsüz tansiyon, yeni ameliyat, gebelik ya da bilinen kalp hastalığı varsa **önce doktorunla** konuş. Bu kurs genel bilgi verir, senin yerine karar vermez.',**KGT,a=yazi(240,170,'🩺',90)),
  T('Çalışırken **göğüste baskı, baş dönmesi, keskin eklem ağrısı** olursa dur. Kasın yanması, titremesi ve nefes nefese kalmak ise beklenen şey. Farkı on ikinci derste açacağız.',yeni=1,**KGT,a=kt(125,130,'dur:\nkeskin, batan,\nbaş dönmesi',180,110,'#f6d9d0',z1=18),b=kt(355,130,'sürdür:\nyanma, titreme,\nzorlanma',180,110,'#dcebd6',z1=18))),
 tani('Ne kadar yeter?',
  q3('Hiç yapmayan biri haftada **iki kez 30 dakika** başlıyor. Beş gün yapan arkadaşına göre kazancı?',dict(**KGT,a=cb(120,20,'0 gün','',c='#8a9aba'),b=cb(240,130,'2 gün','',c='#2f7d83'),c=cb(360,160,'5 gün','',c='#5a9aa0')),['Büyük bölümünü alır','Yarısından azını alır','Hiç almaz'],'İlk setler en değerlisi; sonrası giderek **azalan** getiri. İki günü bozmadan sürdürmek, beş günü üç hafta yapmaktan iyidir.',['','Eğri başta diktir.','Haftada bir set bile sıfırdan iyidir.']),
  q3('Kuvvet çalışan kişinin **kemiğine** ne olur?',dict(**ODAC,a=fg('comelme',240)),['Yük bindiği için sıkılaşır','Aşınır','Hiçbir şey'],'Kemik de canlı doku; yük bulduğu yere **malzeme** yığar. Uzayda yüksüz kalan astronotun kemiği bu yüzden erir.',['','Eklem kıkırdağı bile ölçülü yükü sever.','Kasın çektiği her yer uyarılır.'])),tag='Öğren')

# ───────── 2
olcu=D('olcu','Bugünkü sen',8,
 A('Terazi değil, sayı',
  T('Aynada bir ay fark görmezsin; **sayıda** iki haftada görürsün. O yüzden bugün ölçeceğiz. Kötü çıkması iyi: yükselecek yer var demek.',**KGT,a=ob('belge',240,145,w=150,h=170,t='1. gün',z1=24)),
  T('Üç ölçü: **şınav**, bir dakikada **çömelme**, **plank**. Önce iki dakika yerinde yürü, kollarını çevir. Bozuk biçimle gelen tekrarı **sayma**; kendini kandırırsan son derste kaybeden sen olursun.',yeni=1,**ODAC,a=fg('sinav',150),b=fg('comelme',360))),
 dict(t='kuvtest',h='İlk ölçüm',b='Şimdi yapabilirsen yap. Yapamıyorsan **tahminini** gir, bu hafta ölçüp geri dön. Sayılar yalnız bu telefonda durur.',sakla='ilk',ex='Bu üç sayı pusulan. Kursun son dersinde yanına **yenileri** yazılacak. Kimseyle karşılaştırma: yaş, boy ve kilo sayıyı değiştirir.'),
 tani('Ölçmenin kuralı',
  q3('İlk ölçümde 12 şınav, dört hafta sonra 12 şınav. Ama bu kez göğsün **yere kadar** indi. İlerledin mi?',dict(**ODAC,a=fg('sinav',240,u=1)),['Evet, aynı sayı daha çok iş','Hayır, sayı aynı','Belli olmaz'],'Yarım tekrar yarım iştir. Bu yüzden ölçümde biçimi **sabit** tut; yoksa sayı büyür, sen büyümezsin.',['','Yol iki katına çıktı.','Yol uzadı; hesap açık.']),
  q3('Plank sırasında **bel çöktü**, ama kollar duruyor. Saat ne zaman durur?',dict(**ODAC,a=fg('plank',240,u=0,hata='bel')),['Bel çöktüğü an','Kollar bırakınca','Bir dakika dolunca'],'Çöktükten sonra yükü kas değil **bel omurları** taşır. Kırk düzgün saniye, iki dakikalık çökük plankten değerlidir.',['','Kollar en son pes eder.','Süre değil, düzgün süre.'])),tag='Yap')

# ───────── 3
buyume=D('buyume','Kas neden büyür?',9,
 A('Sinir önce öğrenir',
  T('İlk iki üç haftada kuvvet hızla artar, ama kol aynı kalır. Büyüyen kas değil, **beynin** onu çağırma becerisi: daha çok lif, aynı anda. Bisiklet öğrenmek gibi.',**KGT,a=cb(130,130,'1–3. hafta','sinir',c='#c8a05a'),b=cb(340,150,'4. haftadan sonra','+ kas',c='#2f7d83')),
  T('Sonra lifler kalınlaşır. Sinyal şudur: kas **gerilirken zorlanıyor**. Kan pompalaması, ter, ertesi günkü ağrı sinyal **değil**, yalnız yan etkidir.',yeni=1,**KGT,a=kt(130,130,'zorlanma\n= sinyal',170,90,'#dcebd6',z1=22),b=kt(350,130,'ter, ağrı\n= yan etki',170,90,'#eee7da',z1=22))),
 A('Son üç tekrar',
  T('Sıradan bir sette ilk tekrarlar **kolay**dır: beyin yalnız küçük lifleri yollar. Yoruldukça büyükleri de çağırır. Yani asıl iş, setin **sonundaki** birkaç tekrarda.',**KGT,**{f't{i}':cb(60+i*45,22+i*i*1.9,str(i+1),'',c='#c8573a' if i>5 else '#8ab0b0',w=34) for i in range(9)}),
  T('Tükenene kadar gitmek gerekmiyor. 2026’daki uzman kılavuzuna göre tükenmeye **iki üç tekrar kala** durmak yetiyor. Buna “yedekte iki tekrar” diyelim. İşareti: çıkış **yavaşlar**.',yeni=1,**ODAC,a=fg('sinav',240))),
 dict(t='kuvyedek',h='İki tekrar kala dur',tur=[
  dict(har='sinav',max=12,b='Kişi şınav çekiyor. Kaç tekrarı olduğunu bilmiyorsun. **Çıkış hızını** izle; yavaşlayınca, tükenmeden 1–3 tekrar önce seti bitir.',ex='Hız, dürüst bir göstergedir: “daha yaparım” diyen dil yanılır, yavaşlayan kol yanılmaz.'),
  dict(har='comelme',max=16,b='Şimdi çömelme. Bacak daha **sinsi** yorulur; ilk on tekrar bir şey söylemez.',ex='Acemi genellikle beş altı tekrar **erken** bırakır. Haftada bir, güvenli bir harekette (köprü, masa şınavı) sonuna kadar gidip tahminini **ayarla**.')]),
 tani('Hangi set işe yaradı?',
  q3('Ayşe 30 tekrar kolay çömeldi, durdu. Burak 11 tekrar bölünmüş çömelme yaptı, son ikisi çok zordu. Kası **kim** uyardı?',dict(**ODAC,a=fg('comelme',130),b=fg('bolunmus',350)),['Burak','Ayşe','İkisi de aynı'],'5 ile 30 tekrar arasında büyüme **benzer**, yeter ki set sona yaklaşsın. Ayşe’nin otuzuncusu hâlâ kolaydı.',['','Sayı çok, zorlanma az.','Sonları aynı değil.']),
  q3('Antrenmanın ertesi günü **hiç** ağrın yok. Boşa mı gitti?',dict(**KGT,a=yazi(240,180,'🤷',100)),['Hayır, ağrı ölçü değildir','Evet, daha çok yapmalı','Evet, kas zorlanmamış'],'Ağrı en çok **yeni** hareketten sonra gelir ve alıştıkça kaybolur. Ölçü, defterdeki sayıdır.',['','Ağrı kovalamak sakatlar.','Alışmış kas ağrımaz ama büyür.'])),tag='Yap')

# ───────── 4
itme=D('itme','İtme: şınavın merdiveni',11,
 B('adim','Bir düzgün şınav',
  T('Göğüs, omuz ve kolun arkası. Aynı zamanda **hareketli bir plank**.',**ODAC,a=fg('sinav',240)),
  ZZ('Elleri yerleştir','Omuz genişliğinden biraz açık. Yeri **tut** ve hafifçe dışa çevirir gibi yap: omuz yerine oturur.',**ODAC,a=fg('sinav',240,u=0)),
  ZZ('Tahta ol','Kalçanı ve karnını sık. Baştan topuğa **tek çizgi**.',**ODAC,a=fg('sinav',240,u=0),b=ob('cizgi',150,155,x2=335,y2=222,c='#c8573a',w=3)),
  ZZ('İn','Üç saniyede. Dirsekler gövdeye **45 derece**, T harfi gibi yana değil. Göğüs yere bir yumruk kala.',**ODAC,a=fg('sinav',240,u=1)),
  ZZ('Yeri it','Kendini kaldırma, **yeri** uzaklaştır. Tepede kürek kemiklerini de aç. Nefesi çıkarken ver.',**ODAC,a=fg('sinav',240)),giris=1),
 dict(t='kuvbicim',h='Nesi yanlış?',tur=[
  dict(har='sinav',hata='bel',b='Kişiyi izle. Çizgi **bir yerde** kırılıyor; oraya dokun.',ex='Karın gevşeyince kalça sarkar, yük bele biner. Kalçayı sıkmak düzeltir; yetmezse **daha kolay** bir basamağa in.'),
  dict(har='sinav',hata='kalca',b='Bu kez tersi. Nereye dokunursun?',ex='Kalça havadayken şınav kısalır: yorulan bedenin **kaçış yolu**. Sayı artar, iş azalır.'),
  dict(har='sinav',hata='bas',b='Bir yanlış daha.',ex='Baş yere önce varınca göğüs indi **sanılır**. Bakışın elinin bir karış önünde olsun, boyun gövdenin devamı.')]),
 A('Ağırlığı eğim ayarlar',
  T('Şınavda bedeninin **yüzde 64’ünü** itersin. Diz üstünde 49. Elleri altmış santim yükseğe koyarsan 41. Ayaklarını kaldırırsan 74. Halter plakası değiştirmek gibi, bedava.',**KGT,a=cb(70,82,'60 cm','%41',c='#5a9aa0',w=54),b=cb(165,98,'diz','%49',c='#5a9aa0',w=54),c=cb(260,128,'yer','%64',c='#2f7d83',w=54),d=cb(355,148,'ayak 60','%74',c='#c8573a',w=54)),
  T('Diz üstü yerine **yüksekten** başlamanı öneririm: beden aynı çizgide kalır, yalnız yük azalır. Tezgâh, masa, koltuk kolu, merdiven basamağı: merdivenin **gerçek basamakları**.',yeni=1,**ODAC,a=fg('egik',240))),
 dict(t='kuvkol',h='Yüksekliği seç',tur=[
  dict(kilo=70,guc=36,en=8,cok=15,b='**70 kiloluk** biri yerde hiç şınav çekemiyor. Elleri ne kadar yükseğe koysun ki **8–15** tekrar çıksın?',ex='Mutfak tezgâhı ya da sağlam masa. 15’i geçince **on santim** in. Yer, sıfırdan üç dört ay uzakta; ama her hafta görünür.'),
  dict(kilo=80,guc=80,en=8,cok=12,b='**80 kiloluk**, yerde 16 çekebilen biri. Daha zor bir basamak: **8–12** tekrar.',ex='Ayaklar koltukta. Yükü artırmanın öbür yolları: **yavaşlamak**, altta bir saniye beklemek, sırt çantasına kitap koymak.')]),
 tani('Merdivende hangi basamak?',
  q3('Masa şınavında **üç set 15** yapıyorsun, sonu kolay. Sıradaki?',dict(**ODAC,a=fg('egik',240)),['Daha alçak bir yer','Dört set 25','Haftada altı gün'],'Tekrarı sonsuza götürmek dayanıklılık yapar. Kuvvet için **zorlaştır**, tekrar yine sekize düşsün.',['','Ciğer çalışır, kas uyur.','Dinlenmeden büyüme olmaz.']),
  q3('Şınavda **omzunun önü** batıyor. İlk neyi denersin?',dict(**ODAC,a=fg('sinav',240,u=1)),['Dirsekleri gövdeye yaklaştırmak','Daha hızlı yapmak','Ağrıya alışmak'],'Yana açılan dirsek omuz eklemini sıkıştırır. Yaklaştır, biraz **yükselt**, yine batıyorsa o hareketi bırak ve uzmana göster.',['','Hız yükü artırır.','Batan ağrıya alışılmaz.'])),tag='Yap')

# ───────── 5
cekme=D('cekme','Çekme: evin eksik yarısı',9,
 A('Neden herkes atlar?',
  T('Evde itmek kolaydır: yer hep orada. Çekmek için **tutunacak** bir şey gerek. O yüzden evde çalışanların göğsü güçlenir, sırtı zayıf kalır; omuzlar öne yuvarlanır.',**ODAC,a=fg('sinav',150),b=ob('carpi',360,150,w=40)),
  T('Bütün gün ekrana eğilen biri için **asıl ihtiyaç** çekmedir. Kural: her itme setine bir **çekme** seti.',yeni=1,**KGT,a=kt(130,130,'itme\n5 set',150,90,'#d9ecea',z1=24),b=yazi(240,140,'=',40),c=kt(350,130,'çekme\n5 set',150,90,'#d9ecea',z1=24))),
 B('adim','Masa altı çekiş',
  T('Ters çevrilmiş şınav. Sağlam, **devrilmeyen** bir masa ister.',**ODAC,a=fg('cekis',250)),
  ZZ('Masayı sına','Dört ayaklı, ağır, sabit. Kenarına asılıp **tüm ağırlığınla** çek; kımıldıyor ya da kalkıyorsa **kullanma**. Cam ve tek ayaklı masa olmaz.',**ODAC,a=fg('cekis',250,u=0)),
  ZZ('Altına yat','Göğsün masanın kenarı hizasında. Kenarı iki elinle **omuzdan biraz geniş** tut, topuklar yerde.',**ODAC,a=fg('cekis',250,u=0)),
  ZZ('Önce kürek kemikleri','Kolu bükmeden önce kürek kemiklerini birbirine ve **aşağı** çek. Sırt böyle uyanır.',**ODAC,a=fg('cekis',250,u=.3)),
  ZZ('Göğsü masaya getir','Dirsekler kaburgaya sürtsün. Tepede bir saniye. Üç saniyede in. Kalça **sarkmasın**.',**ODAC,a=fg('cekis',250,u=1)),
  ZZ('Kolaylaştır, zorlaştır','Dizleri bük, ayağı yaklaştır: **kolay**. Ayakları sandalyeye koy: **zor**.',**ODAC,a=fg('cekis',250)),giris=1),
 B('kartlar','Masa yoksa',
  ZZ('Sırt çantası','İçine kitap ya da su şişesi koy, **tart**. Kalçadan eğil, çantayı göbeğine çek. On kilodan başla.',i='kürek çekme',**ODAC,a=fg('mentese',200,u=1),b=yazi(330,215,'🎒',50)),
  ZZ('Havlu ile kendine karşı','Havluyu iki ucundan tut, bir elin **çeksin**, öbürü dirensin. Yavaş, her yana sekiz tekrar.',i='her yerde',**ODAC,a=ks(240),b=ob('cizgi',195,150,x2=285,y2=150,c='#c8573a',w=8)),
  ZZ('Park','Barfiks demiri ya da çocuk parkının **alçak** demiri: masa altı çekişin aynısı, daha sağlamı. Haftada bir oraya yürü.',i='dışarıda',zf=ob('fon',240,145,z=-9,c='#d9ead2'),zz=ob('zemin',240,238,z=-8,c='#8aa864'),a=yazi(240,190,'🌳',90)),
  ZZ('Yapma','Kapı koluna ya da kapının üstüne **asılma**: menteşe, kol ve cam sakatlar. Kalorifer borusu da olmaz.',i='tehlike',**KGT,a=yazi(200,175,'🚪',80),b=ob('carpi',300,150,w=44))),
 dict(t='kuvbicim',h='Bak ve dokun',tur=[
  dict(har='cekis',hata='bel',b='Masa altı çekiş. Çizgi **nerede** kırılıyor?',ex='Kalça sarkınca kollar kısa yoldan kurtulur. Kalçayı sık; **köprü** gibi düşün.')]),
 tani('Dengele',
  q3('Bir programda 12 set şınav, 0 set çekme var. Altı ay sonra en olası şikâyet?',dict(**ODAC,a=dict(ks(240,yuz='uzgun'))),['Omuz önünde ağrı','Dizde ağrı','Tansiyon düşmesi'],'Omuz eklemi, önden ve arkadan çeken iplerle ortada durur. Biri güçlenirse **kayar**.',['','Diz bu işin dışında.','İlgisi yok.']),
  q3('Çekerken **yalnız kolların** yoruluyor. Ne eksik?',dict(**ODAC,a=fg('cekis',250)),['Önce kürek kemiğini çekmek','Daha hızlı çekmek','Eldiven'],'El kanca, kol ip; **motor sırtta**. Dirseğini arka cebine sokuyormuş gibi düşün.',['','Hız, kolu daha da öne çıkarır.','Kayma yoksa gerekmez.'])),tag='Yap')

# ───────── 6
comelme=D('comelme','Çömelme: sandalyeden özgürlük',10,
 A('Zaten yapıyorsun',
  T('Koltuktan kalkarken, tuvalette, yerden poşet alırken. Bebekler **kusursuz** çömelir; biz sandalyeyle unuturuz. Bu ders hatırlatma.',**ODAC,a=fg('comelme',240)),
  T('Çalışan: uyluk önü, kalça, bel çevresi. Bedenin **en büyük** kasları. O yüzden en çok nefes kesen de bu.',yeni=1,**ODAC,a=ob('kuvfig',240,237,har='on'))),
 B('adim','Kutuya otur',
  T('Arkana bir **sandalye** koy. Öğretmenin o.',**ODAC,a=fg('comelme',240)),
  ZZ('Ayaklar','Omuz genişliği, burunlar hafif dışa. Yeri üç noktadan hisset: **topuk, başparmak, serçe**.',**ODAC,a=ob('kuvfig',240,237,har='on',u=0)),
  ZZ('Önce kalça','Kalçayı geriye gönder, sandalyeyi arıyormuş gibi. Kollar **öne**: denge.',**ODAC,a=fg('comelme',240,u=.4)),
  ZZ('Dizler ayakla','Diz, ayağın **ikinci parmağı** yönünde gider. İçe düşmesin.',**ODAC,a=ob('kuvfig',240,237,har='on',u=1)),
  ZZ('İn ve kalk','Uyluk yere paralel olana ya da sırtın yuvarlanmaya başlayana kadar. Kalkarken yeri **it**, tepede kalçayı sık.',**ODAC,a=fg('comelme',240,u=1)),giris=1),
 dict(t='kuvbicim',h='Bak ve dokun',tur=[
  dict(har='on',hata='diz',b='Önden bakıyorsun. Nereye dokunursun?',ip='Omuzlar düz, ayaklar yerinde. **Arada** kalan yere bak.',ex='Dizler içe kaçıyor: kalçanın yanı zayıf. Dizleri dışa **itmeyi** düşün ya da dizinin üstüne bir lastik geçir.'),
  dict(har='comelme',hata='topuk',b='Yandan. Yükün **nereye** kaydığına bak.',ip='Yerle ilişkisini düşün: nesi **değmiyor**?',ex='Topuk kalkınca yük dize ve parmak ucuna gider. Ayak bileğin sertse topuğun altına ince bir **kitap** koy; bu hile değil.'),
  dict(har='comelme',hata='sirt',b='Bir tane daha.',ip='Omuz ile kalça arasındaki çizgi **düz mü**?',kabul=['o','k'],ex='Göğsü öne göster: karşındaki, tişörtünün **yazısını** okuyabilsin. Yuvarlanma başlıyorsa o kadar inmek yeter.')]),
 A('Diz parmağı geçmesin mi?',
  T('Eski bir öğüt. Merdiven inerken dizin **her gün** parmağını geçer. Sorun geçmesi değil, topuğun kalkması ve birden yüklenmek. Uzun uyluklu biri için bu zorunluluktur.',**ODAC,a=fg('comelme',240,u=1),b=ob('cizgi',192,80,x2=192,y2=235,c='#c8573a',w=2)),
  T('Merdiven: **sandalyeye otur kalk** → sandalyesiz → üç saniyede inen → altta iki saniye duran → **bölünmüş çömelme**. Sonuncusu bir ayağa yük bindirir; alet almadan zorluğu ikiye katlar.',yeni=1,**ODAC,a=fg('comelme',130),b=fg('bolunmus',350))),
 tani('Sen öğretmensin',
  q3('Annen koltuktan **ellerini kullanmadan** kalkamıyor. Nereden başlatırsın?',dict(**MUT,a=dict(ks(240,kad=1,c='#7a5a7a',sac='#d8d8dc')),b=yazi(340,215,'🛋️',100)),['Yüksek bir yerden otur kalk','Yarım çömelme, desteksiz','Merdiven koşusu'],'Üstüne minder koyup **yükselt**: aynı hareket, kısa yol. Her hafta bir minder eksilt. Beş kez elsiz kalkmak, yaşlılıkta düşme riskini gösteren bir ölçüdür.',['','Düşme tehlikesi var.','Henüz değil.']),
  q3('50 çömelme artık **çok kolay**. Alet yok. En iyi hamle?',dict(**ODAC,a=fg('bolunmus',240)),['Bölünmüş çömelmeye geçmek','200 çömelme yapmak','Günde üç kez yapmak'],'Tek bacağa binen yük neredeyse iki katı. Tekrar **10’a** düşer, büyüme yeniden başlar.',['','On dakika nefes, az kuvvet.','Dinlenme gitti.'])),tag='Yap')

# ───────── 7
kalca=D('kalca','Kalça: görünmeyen motor',9,
 A('Uyuyan kas',
  T('Bütün gün üstünde oturduğun kas, bedenin **en güçlüsü**. Oturdukça uyur, işini bele devreder; bel de sızlanır. Uyandırmanın en kısa yolu yerde yatmak.',**ODAC,a=fg('kopru',240)),
  T('İki hareket öğreneceksin: **köprü** (yerde, güvenli) ve **menteşe** (ayakta, yerden yük kaldırmanın provası).',yeni=1,**ODAC,a=fg('kopru',140,235,u=1),b=fg('mentese',360))),
 B('adim','Köprü',
  T('Sırtüstü yat, dizler bükülü.',**ODAC,a=fg('kopru',240,u=0)),
  ZZ('Ayaklar yakın','Parmak ucun topuğuna **değecek** kadar yakın. Uzak olursa iş uyluk arkasına kaçar, kramp girer.',**ODAC,a=fg('kopru',240,u=0)),
  ZZ('Kuyruğu kıvır','Belini yere hafifçe **bastır**. Kalkmadan önce kalçayı sık.',**ODAC,a=fg('kopru',240,u=.2)),
  ZZ('Topuktan it','Omuzdan dize **düz çizgi** olunca dur. Bel kemerlenmesin; tepede iki saniye.',**ODAC,a=fg('kopru',240,u=1)),
  ZZ('Tek bacak','Kolaylaşınca bir ayağı havaya kaldır. Kalça **yana düşmesin**.',**ODAC,a=fg('kopru',240,u=1)),giris=1),
 B('adim','Menteşe',
  T('Kapıyı **kalçanla** kapattığını düşün. Diz az bükülür, asıl hareket kalçadan.',**ODAC,a=fg('mentese',240)),
  ZZ('Duvarı ara','Duvara bir ayak uzakta, sırtın dönük dur. Kalçanı geriye gönderip duvara **dokun**.',**ODAC,a=fg('mentese',240,u=.6),b=ob('kutu',290,150,w=16,h=170,t='',c='#cfc6b4')),
  ZZ('Sırt masa','Baş, sırt, kuyruk sokumu: hepsine değen bir **süpürge sapı** hayal et. Değmeyi bırakan yer yuvarlanıyordur.',**ODAC,a=fg('mentese',240,u=1)),
  ZZ('Uyluk arkası gerilince dur','Daha aşağısı belden gelir. Kalçayı **öne** sürerek kalk.',**ODAC,a=fg('mentese',240,u=1)),
  ZZ('Yük ekle','Sırt çantasını iki elinle tut. Sonra **tek bacak** üstünde dene.',**ODAC,a=fg('mentese',240,u=1),b=yazi(185,225,'🎒',36)),giris=1),
 dict(t='kuvbicim',h='Bak ve dokun',tur=[
  dict(har='mentese',hata='sirt',b='Bir koliyi böyle kaldırıyor. **Neresi** yanlış?',ip='Süpürge sapı nereye değmezdi?',kabul=['o','k'],ex='Boş elle bir kez zararsız; ama ağır yükte bütün gerilim diske biner. **Kalçadan** katlan, yükü bedenine yakın tut.'),
  dict(har='kopru',hata='ayak',b='Köprü yapıyor, uyluk arkasına **kramp** giriyor. Neden?',ip='Kalça yüksek, gövde düz. **Diz açısına** bak.',kabul=['diz'],ex='Ayaklar uzakta. Yaklaştır; tepede diz açısı aşağı yukarı **doksan derece** olsun.')]),
 tani('Günlük hayat',
  q3('Yerden **bebek** kaldıracaksın. Hangisi?',dict(**MUT,a=fg('mentese',160,236),b=fg('comelme',340,236)),['Yaklaş, çömel, göğsüne al, kalk','Bacaklar düz, eğil, uzan','Belden bükül, hızlıca çek'],'Yük ne kadar **yakınsa** bel o kadar az çalışır. Kol boyu uzakta tutulan beş kilo, belinde elli kilo gibi hissedilir.',['','Kolun uzunluğu yükü katlar.','Hız ani yük demek.']),
  q3('Uzun yürüyüşten sonra **belin** yoruluyor, kalçan hiç. Ne düşündürür?',dict(**MUT,a=dict(ks(240,yuz='uzgun'))),['Kalçanın işini bel yapıyor','Ayakkabın küçük','Yeterince su içmedin'],'Haftada iki kez köprü ve menteşe çoğu kişide bunu hafifletir. Bacağa vuran ağrı, uyuşma, güç kaybı varsa **doktora**.',['','Ayak ağrısı yapardı.','Yorgunluk yapar, yer seçmez.'])),tag='Yap')

# ───────── 8
govde=D('govde','Gövde: mekikten vazgeç',8,
 A('Asıl işi bükülmek değil',
  T('Karın kasının günlük işi seni bükmek değil, **bükülmeni önlemek**: poşet taşırken, otobüs fren yaparken. O yüzden durarak, **direnerek** çalıştıracağız.',**ODAC,a=fg('plank',240)),
  T('Karın kasları herkeste var; görünüp görünmemesi üstündeki **yağa** ve genlere bağlı. Güçlü gövdenin işareti çizgi değil, sağlam bir şınavdır.',yeni=1,**ODAC,a=fg('sinav',240))),
 B('kartlar','Üç yön, üç hareket',
  ZZ('Plank','Belin **çökmesine** direnir. Dirsek omzun altında, kalça sıkılı. 20–45 saniye yeter; dayanıyorsan dirsekleri bir karış öne al.',i='öne',**ODAC,a=fg('plank',240)),
  ZZ('Yan plank','**Yana** düşmeye direnir; poşeti tek elde taşımanın aynısı. Zorsa alttaki dizini yere koy.',i='yana',**ODAC,a=fg('yanplank',240)),
  ZZ('Ölü böcek','Sırtüstü, kollar ve dizler havada. Karşılıklı kol ve bacağı **yavaşça** uzat; bel yerden **kalkmasın**. Bel ağrısı geçmişi olanın dostu.',i='dönmeye',**ODAC,a=fg('olubocek',240))),
 dict(t='kuvbicim',h='Bak ve dokun',tur=[
  dict(har='plank',hata='bel',b='Kırkıncı saniye. **Neresi** bıraktı?',ex='Burada süreyi durdur. Devam etmek, bel omurlarına **asılmaktır**.'),
  dict(har='plank',hata='kalca',b='Üç dakika plank yapan arkadaşın böyle duruyor. Nereye dokunursun?',ex='Çatı biçimi: yük omuza ve iskelete gider, karın **dinlenir**. Dakikalar bu yüzden kolay geçiyor.')]),
 tani('Ne kadar?',
  q3('Plankta **iki dakikaya** ulaştın. Sıradaki?',dict(**ODAC,a=fg('plank',240)),['Dirsekleri öne alıp zorlaştırmak','Aynı biçimde beş dakikaya kadar çalışmak','Plankı bırakmak'],'Dakikalar sabrı ölçer. Dirsekleri öne almak ya da bir ayağı kaldırmak **kası** ölçer.',['','Rekor için evet, kuvvet için hayır.','Bir basamak yukarısı var.']),
  q3('Şınav ve çömelme yapan biri ayrıca **her gün** karın çalışmalı mı?',dict(**ODAC,a=fg('sinav',140),b=fg('comelme',360)),['Haftada iki üç kez yeter','Evet, karın kası her gün çalışmak ister','Hiç gerek yok'],'Gövde zaten her harekette iş görüyor. Karın da **öbür kaslar gibi** dinlenerek büyür.',['','O bir efsane.','Yana ve dönmeye direnmeyi şınav öğretmez.'])),tag='Yap')

# ───────── 9
tempo=D('tempo','Üç saniye',7,
 A('Bedava ağırlık',
  T('Aynı şınavı **üç saniyede** inerek yap. Hiçbir alet eklemedin ama kas iki kat uzun gergin kaldı. İnerken kas uzayarak dayanır; büyümenin iyi bir bölümü **o yolda**.',**KGT,a=kt(100,130,'in\n3 sn',120,90,'#f6d9d0',z1=26),b=kt(240,130,'dur\n1 sn',120,90,'#eee7da',z1=26),c=kt(380,130,'kalk\n1 sn',120,90,'#dcebd6',z1=26)),
  T('Yavaşlığın ikinci armağanı: yanlışını **hissedersin**. Hızlı tekrarda bel çöker, fark etmezsin. Üç saniyede saklanacak yer yoktur.',yeni=1,**ODAC,a=fg('sinav',240,hiz=5.5))),
 dict(t='kuvtempo',h='Basılı tut, in',b='Düğmeye **bas**: beden iner. Üç saniye dolunca **bırak**: kalkar. Beş tekrarın en az dördü tempoda olsun.',har='sinav',**{'in':3},ex='Şimdi yerde aynısını dene: üç say, dokun, kalk. Muhtemelen her zamanki tekrarının **yarısında** kalacaksın. İşte bu, ağırlık eklemekti.'),
 A('Setler arası',
  T('Dinlenme zaman kaybı değil. Bir dakikadan az dinlenirsen ikinci set **yarım** kalır. Büyük hareketlerde **iki dakika**, küçüklerde bir. Süre azsa itme ile çekmeyi **art arda** yap: biri çalışırken öbürü dinlenir.',**ODAC,a=fg('sinav',130),b=ob('ok',225,120,x2=265,y2=120,w=5,iki=1),c=fg('cekis',370))),
 tani('Saati kullan',
  q3('Yirmi dakikan var: şınav, çekiş, çömelme, köprü. En iyi düzen?',dict(**KGT,a=yazi(240,185,'⏲️',100)),['İkişerli eşleştir, sırayla yap','Dördünü hiç dinlenmeden art arda yap','Yalnız şınav yap'],'Şınav–çekiş, sonra çömelme–köprü. Nefesin değil kasın **sınırlasın**; toplam set artar, süre artmaz.',['','İlk üçünden sonra her şey yarım kalır.','Üç bölge boşta.']),
  q3('Hızlı ve yavaş aynı sayıda tekrar yapan iki kişi. Yavaş olan **daha az ağırlıkla** çalışmış gibi görünür mü?',dict(**ODAC,a=fg('comelme',240,hiz=6)),['Görünür, ama kası benzer zorlanır','Evet, o yüzden belirgin biçimde az kazanır','Hayır, hep yavaş yapmalı'],'Tempo bir **araç**: ağırlığın yoksa zorluk ondan. Çok yavaş da olmasın; on saniyelik inişte sinir sıkılır, kas az çalışır.',['','Sona yaklaşırsa kazanç benzer.','Üç dört saniye yeter.'])),tag='Yap')

# ───────── 10
isinma=D('isinma','Beş dakikalık kapı',6,
 B('adim','Isınma',
  T('Amaç terlemek değil, **prova**. Beş dakika. Sabahsa iki dakika daha ekle.',**ODAC,a=ks(240,adim=1)),
  ZZ('Nabız: 2 dk','Yerinde yürü, dizleri kaldır, merdiven in çık. Kas **ısınınca** daha hızlı ve güvenli kasılır.',**ODAC,a=ks(240,adim=1)),
  ZZ('Eklemler: 1 dk','Bilek, omuz, kalça, ayak bileği: yavaş **daireler**. Ekran başında duranın en çok omuz ve bileğe ihtiyacı var.',**ODAC,a=ks(240,el=1)),
  ZZ('Prova: 2 dk','Bugünkü ilk hareketin **kolay** hâli: şınavsa masada 8, çömelmeyse yarım 10. Beden, yolu hatırlar.',**ODAC,a=fg('egik',240)),giris=1),
 fms('Önce mi, sonra mı?','Bunu antrenmanın neresine koyarsın?',[('o','Önce'),('s','Sonra ya da ayrı')],
  ('🤸','Bir dakika **duran** uyluk esnetmesi'.replace('**',''),'s','Uzun ve duran esnetme kuvveti kısa süre **azaltır**; sakatlanmayı önlediği de gösterilemedi. Bittiğinde yap.','Uyuşuk lastik mi istersin?'),
  ('🚶','Yerinde yürüyüş','o','Nabız ve ısı.','Soğuk motorla yola çıkılır mı?'),
  ('🏠','Masada kolay şınav','o','En iyi ısınma, hareketin **kendisi**.','Neye hazırlanıyorsun?'),
  ('🛁','Sıcak duş','s','Kas gevşer, ama **provanın** yerini tutmaz.','Omzun yolu öğrendi mi?')),
 tani('Atlansa ne olur?',
  q3('On dakikan var. Beşi ısınmaya mı gitsin?',dict(**KGT,a=yazi(240,185,'🕙',100)),['İlk seti kolay yap, o ısınma olsun','Evet, kural kuraldır','Isınma da antrenman da olmasın'],'Kısa günde ilk hareketin **hafif** hâliyle başla, sonra ağırlaştır. Kusursuz ısınma bekleyen antrenman yapılmaz.',['','Beş dakika kalır; yazık.','On dakika, sıfırdan büyüktür.']),
  q3('Kış sabahı, saat 6.30, ev **soğuk**. Isınmada ne değişir?',dict(**KGT,a=yazi(240,185,'🥶',100)),['İki üç dakika uzar','Hiçbir şey değişmez','Isınma yerine esnetme yapılır'],'Sabah omurga diskleri de su çekmiş, **gergin** olur; kalkar kalkmaz ağır öne eğilme yapma. Yürü, eklemleri çevir, sonra başla.',['','Soğuk kas geç uyanır.','Duran esnetme ısıtmaz.'])),tag='Öğren')

# ───────── 11
seans=D('seans','İlk seans: şimdi',12,
 A('Hazırlık',
  T('Bu ders okunmaz, **yapılır**. Bir metrekare yer, sağlam bir masa ya da tezgâh, bir havlu. Çorapla kayma; çıplak ayak ya da ayakkabı.',**ODAC,a=fg('egik',240)),
  T('Şimdi yapamayacaksan **ne zaman** yapacağını seç, telefonuna saatini koy ve dersi o saatte aç. Belirsiz söz, tutulmaz.',yeni=1,**KGT,a=yazi(240,185,'⏰',100))),
 dict(t='kuvseans',h='Tüm beden, iki tur',b='Her hareketi yap, “**Seti yaptım**” de; dinlenmeyi telefon saysın. Tükenmeden iki tekrar kala bırak.',din=60,set=[
  dict(har='egik',ad='Yüksekten şınav',t='8–12 tekrar',**{'not':'Masa ya da tezgâh. Üç saniyede in.'}),
  dict(har='cekis',ad='Masa altı çekiş',t='6–10 tekrar',**{'not':'Masan sağlam değilse **havlu** ya da çantayla.'}),
  dict(har='comelme',ad='Çömelme',t='10–15 tekrar',**{'not':'Gerekirse sandalyeye otur kalk.'}),
  dict(har='kopru',ad='Köprü',t='12–15 tekrar',**{'not':'Tepede iki saniye sık.'}),
  dict(har='plank',ad='Plank',sn=20,**{'not':'Bel çökerse dizini yere koy.'}),
  dict(har='egik',ad='Yüksekten şınav, 2. tur',t='8–12 tekrar',**{'not':'İlk turdan bir iki eksik çıkması **olağan**.'}),
  dict(har='cekis',ad='Masa altı çekiş, 2. tur',t='6–10 tekrar'),
  dict(har='comelme',ad='Çömelme, 2. tur',t='10–15 tekrar'),
  dict(har='kopru',ad='Köprü, 2. tur',t='12–15 tekrar'),
  dict(har='olubocek',ad='Ölü böcek',sn=30,**{'not':'Yavaş; bel yerden kalkmasın.'})],ex='Kaç tekrar yaptığını şimdi **yaz**: kâğıda, telefona. Haftaya bugünkü hâlinle yarışacaksın. Yarın bacağın ağrıyabilir; yürüyüş iyi gelir.'),
 tani('Bitince',
  q3('İkinci turda şınavın 12’den **7’ye** düştü. Ne değiştirirsin?',dict(**ODAC,a=fg('egik',240)),['Daha uzun dinlenirim','Hiç dinlenmem','Şınavı bırakırım'],'Bir dakika sana kısa gelmiş; **iki** dakika dene. Düşüş iki üç tekrarsa her şey yolunda.',['','Daha da düşer.','Tam öğreniyordun.']),
  q3('Seans bitti, kendini **çok iyi** hissediyorsun. Yarın yine yapayım mı?',dict(**ODAC,a=dict(ks(240,yuz='mutlu'))),['Yarın yürüyüş, öbür gün seans','Evet, her gün yaparım','Hayır, bir hafta dinlenirim'],'İlk hafta istek boldur, **tendon** değil. İki gün ara ver; isteği cebinde tut, üçüncü haftada lazım olacak.',['','İkinci haftada sızı başlar.','Kazanç soğur.'])),tag='Yap')

# ───────── 12
agri=D('agri','Ağrının dili',8,
 A('Üç ayrı ses',
  T('**Yanma**: setin sonunda, kasın ortasında, durunca geçer. İşin sesi. **Ertesi gün ağrısı**: 24–48 saat, iki yanda aynı, hareket edince açılır. Yeniliğin sesi.',**KGT,a=kt(130,130,'yanma\ndurunca geçer',190,90,'#dcebd6',z1=20),b=kt(350,130,'ertesi gün\nikisi bir',190,90,'#eee7da',z1=20)),
  T('**Uyarı**: eklemde, tek yanda, keskin ya da batan; hareket sırasında artar, gece uyandırır. Bu, “**bugün bunu yapma**” der. Şişlik, uyuşma, güç kaybı varsa beklemeden doktor.',yeni=1,**KGT,a=kt(240,130,'eklemde, tek yanda,\nkeskin',260,100,'#f6d9d0',z1=24)),
  T('Baş dönmesi, göğüste baskı, kola yayılan ağrı: antrenman değil, **112**.',yeni=1,**KGT,a=yazi(240,185,'🚑',110))),
 kk('Deniz, üçüncü hafta','Dizin sesi',
  dict(z='Salı, ısınma',b='Çömelirken sağ dizinin önünde bir **batma**. Yürürken yok. Programda 4 set çömelme var.',a=dict(**ODAC,a=fg('comelme',240,u=.6)),
   o=[['Dişimi sıkar, yaparım','Dördüncü sette batma **merdivene** kadar geldi.'],['Yarıya kadar inip köprüyü artırırım','Batma olmadı; kalça iyi yoruldu. Antrenman **bozulmadı**, değişti.']]),
  dict(z='İki hafta sonra',b='Yarım çömelme rahat, tam iniş hâlâ biraz batıyor. Topuğunu kitaba koyunca **geçiyor**.',a=dict(),
   o=[['Kitapla sürdürür, her hafta biraz inerim','Altı hafta sonra kitapsız. Sorun dizde değil, **ayak bileğindeymiş**.','son','Geri dönüş yolu'],['Bacak çalışmayı bırakırım','Diz üç ay sonra yine ağrıdı; bu kez **merdivende**. Zayıflayan bacak dizi korumadı.','son','Kaçınmanın bedeli']]),
  ex='Kural: 10 üstünden **3’ü geçmeyen** ve ertesi sabah artmayan rahatsızlıkla, hareketi değiştirip sürdür. Geçerse dur. İki haftada düzelmiyorsa bir uzman baksın.'),
 fms('Ne yaparsın?','Durumu oku, kararı ver.',[('s','Sürdür'),('d','Değiştir'),('h','Dur, danış')],
  ('🔥','Şınavın onuncusunda kolun arkası yanıyor','s','Beklenen ses. İki tekrar daha.','Durunca geçer mi?'),
  ('🦴','Plankta bileğin ağrıyor, yumrukta ağrımıyor','d','Dirsek üstü ya da **yumruk**; hareket aynı, açı başka.','Aynı kası başka tutuşla?'),
  ('⚡','Eğilince bacağına **elektrik** gibi inen ağrı'.replace('**',''),'h','Sinir belirtisi olabilir.','Kas ağrısı bacağa iner mi?'),
  ('🥵','Ateşin var, 38,5','h','Boğazdan aşağı hastalıkta **dinlen**. Hafif nezlede yürüyüş olur.','Beden neyle savaşıyor?'),
  ('😖','İki uyluğun da dünkü seanstan ağrılı','s','Bugün **üst beden** ya da yürüyüş. Hareket ağrıyı açar.','İki yan da mı?')),tag='Yap')

# ───────── 13
hafta=D('hafta','Haftayı kur',9,
 A('Doz',
  T('2026 kılavuzunun başlangıç dozu: her bölge haftada **iki gün**, toplam **on set** kadar. Yani bir günde beş set itme, beş set çekme… Yeni başlayana altı set de yeter.',**KGT,a=kt(110,130,'2 gün',130,80,'#d9ecea',z1=26),b=yazi(205,140,'×',34),c=kt(285,130,'3–5 set',130,80,'#d9ecea',z1=26),d=yazi(400,140,'= 6–10',26,K)),
  T('Kas çalışırken değil, **dinlenirken** büyür: onarım iki gün kadar sürer. O yüzden aynı bölgeyi üst üste iki gün çalıştırma. Farklı bölgeyse sorun yok.',yeni=1,**KGT,**{f'd{i}':kt(75+i*66,140,t,58,70,c,z1=15) for i,(t,c) in enumerate([('Pzt\nçalış','#f6d9d0'),('Sal\nonar','#eee7da'),('Çar\nbüyü','#dcebd6'),('Per\nçalış','#f6d9d0'),('Cum\nonar','#eee7da'),('Cmt\nbüyü','#dcebd6')])})),
 dict(t='kuvplan',h='Haftanı düzenle',dk=80,b='Güne dokundukça değişir. Beş bölge haftada **iki kez**, aynı bölge üst üste değil, en az bir **yürüyüş**, en çok **80 dakika**.',ex='En kısa çözüm iki “tüm beden”: **70 dakika**. Dört güne bölmek de olur, ama iki gün kaçırılması daha zor bir plandır. Yoğun insan için az gün, dolu seans.'),
 A('Senin haftan',
  T('Şimdi gerçeğini düşün: hangi iki gün **en az** iptal ediliyor? Cuma akşamı planlanan antrenman, planlanmamış antrenmandır.',**KGT,a=yazi(240,185,'📅',110)),
  T('Bir günü kaçırırsan ertesi güne **kaydır**; ikiye katlama. Bir haftayı kaçırırsan hiçbir şey kaybetmedin: kuvvet üç haftaya yakın yerinde durur.',yeni=1,**KGT,a=cb(110,150,'0','',c='#2f7d83'),b=cb(200,148,'1 hafta','',c='#2f7d83'),c=cb(290,142,'3 hafta','',c='#5a9aa0'),d=cb(380,105,'8 hafta','',c='#c8a05a'))),
 tani('Yoğun hafta',
  q3('Bu hafta yalnız **on beş dakikan** var. En değerli kullanım?',dict(**KGT,a=yazi(240,185,'⌛',100)),['Beş hareketten birer zor set','Yalnız karın','Haftaya bırakmak'],'Bölge başına haftada bir iki zor set, kazanılanı **korumaya** yeter. Yoğun dönemlerde hedef büyümek değil, zinciri koparmamak.',['','Beş bölgeden biri.','Zincirin kopması, bir haftadan pahalı.']),
  q3('Pazartesi tüm beden, salı yine tüm beden, sonra beş gün boş. Neyi **kaybediyorsun**?',dict(**KGT,a=kt(150,130,'Pzt + Sal',160,80,'#f6d9d0',z1=24),b=kt(350,130,'5 gün boş',150,80,'#eee7da',z1=22)),['İkinci seansın kalitesini','Hiçbir şey, toplam aynı','Yalnız vaktini'],'Salı günü kas hâlâ yorgun: setler eksik. Salıyı **perşembeye** al, aynı emek daha çok getirir.',['','Toplam aynı görünür, yapılan değil.','Vakit aynı kalır.'])),tag='Yap')

# ───────── 14
ilerle=D('ilerle','Biraz daha',9,
 A('Milo’nun danası',
  T('Eski Yunan’da güreşçi **Milo**, yeni doğmuş danayı her gün omzunda taşırmış. Dana büyüdükçe Milo da güçlenmiş. Hikâye uydurma olabilir, ilke değil: yük **yavaş yavaş** artmalı.',zf=ob('fon',240,145,z=-9,c='#e9dcc0'),zz=ob('zemin',240,238,z=-8,c='#b99a68'),a=ks(150,c='#c8a05a'),b=yazi(330,205,'🐂',110)),
  T('Alet yokken artırmanın **beş** yolu: bir tekrar fazla, bir set fazla, daha yavaş iniş, altta duraklama, **daha zor basamak**. Her seferinde yalnız **birini** değiştir.',yeni=1,**KGT,**{f'k{i}':kt(60+i*90,130,t,82,74,'#d9ecea',z1=15) for i,t in enumerate(['+1\ntekrar','+1\nset','yavaş\niniş','altta\ndur','zor\nbasamak'])}),
  T('Pratik kural, **8’den 12’ye**: bir hareketi 8 tekrarla başlat. Her seansta bir ekle. Üç sette de 12’ye ulaşınca bir üst basamağa geç ve yeniden 8’den başla.',yeni=1,**KGT,**{f'k{i}':cb(60+i*52,h,str(v),'',c='#2f7d83' if i<5 else '#c8573a',w=38) for i,(v,h) in enumerate([(8,70),(9,85),(10,100),(11,115),(12,130),(8,95),(9,110),(10,125)])})),
 dict(t='kuvilerle',h='Sekiz hafta',hedef=18,b='Gücün 10. Sekiz haftada **18** yap. Her hafta nasıl bir hafta olacağını seç; yorgunluk yüzde 70’i geçince kazanç düşer, 100’ü geçince **ağrı** başlar.',ex='Kazanan dizi hep aynı ritimde: birkaç zorlu hafta, sonra bir **hafif**. Hafif hafta setlerin yarısını yapmaktır; tembellik değil, planın parçası.'),
 kk('Selin, altıncı hafta','Sayı durdu',
  dict(z='Defter',b='Şınav üç seanstır **10, 10, 9**. Uykun iyi değildi, iş yoğun.',a=dict(**KGT,a=ob('belge',150,145,w=120,h=150,t='10\n10\n9',z1=24),b=dict(ks(350,yuz='uzgun'))),
   o=[['Bir set daha eklerim','Dördüncü sette 5’te kaldın. Yorgunluğun üstüne yorgunluk.'],['Bir hafta yarısını yaparım','Haftaya deftere **12** yazdın. Kuvvet oradaydı, üstü örtülüydü.']]),
  dict(z='Onuncu hafta',b='Yine durdu; bu kez **uykun da yemeğin de** yerinde. Altı haftadır aynı hareket.',a=dict(),
   o=[['Hareketi değiştiririm: ayaklar yüksekte','Tekrar 6’ya düştü, sonra yükseldi. Durma, bir **basamak** işaretiymiş.','son','Yeni basamak'],['Kahve içer, bağıra bağıra yaparım','Bir gün 11 oldu, ertesi 9. **Heyecan** kas yapmaz.','son','Eski basamak']]),
  ex='Önce uyku ve yorgunluğa bak, sonra programa. Sıralama önemli: çoğu “tıkanma” **dinlenme** eksiğidir.'),
 tani('Defteri oku',
  q3('Hafta 1: 8-8-7. Hafta 2: 9-8-8. Hafta 3: 10-9-8. Ne yaparsın?',dict(**KGT,a=ob('belge',240,145,w=150,h=170,t='8-8-7\n9-8-8\n10-9-8',z1=26)),['Aynen sürdürürüm','Hemen zor basamağa geçerim','Programı değiştiririm'],'İlerliyor. Çalışan şeye **dokunma**. 12-12-12 olunca konuşuruz.',['','Henüz 12’lere varmadın.','İnternette yeni program görmek neden değildir.']),
  q3('Bu kez sayılar: 12-12-12, sonu da **kolay**. Şimdi?',dict(**KGT,a=ob('belge',240,145,w=150,h=170,t='12-12-12',z1=26)),['Bir üst basamak, yeniden 8’den','Aynı basamakta 20’ye kadar','Haftada beş güne çıkmak'],'Ödülün: tekrar **düşecek**. Sayının düşmesi burada gerileme değil, yeni katın birinci basamağı.',['','Dayanıklılığa döner.','Gün değil, zorluk eksik.'])),tag='Yap')

# ───────── 15
yemek=D('yemek','Tuğla ve uyku',8,
 A('Tuğla: protein',
  T('Antrenman “inşaat başlasın” der; **protein** tuğladır. Araştırmalarda kazanç, kilo başına günde **1,6 gram** dolayında düzleşiyor. 70 kiloluk biri için 110 gram kadar. Fazlası pek bir şey eklemiyor.',**KGT,a=cb(100,70,'0,8','yetmez',c='#c8a05a'),b=cb(240,140,'1,6','yeter',c='#2f7d43'),c=cb(380,146,'2,5','aynı',c='#8a9aba')),
  T('Bu bir ilaç dozu değil, **üst sınıra yakın** bir hedef. Böbrek hastalığın varsa hedefi doktorun koyar.',yeni=1,**KGT,a=yazi(240,180,'🩺',80))),
 B('kartlar','Türk mutfağında 25 gram',
  ZZ('Mercimek ve bulgur','İki kepçe mercimek çorbası ile bir tabak **bulgur**: birbirinin eksiğini tamamlar, birlikte 20 gramı geçer.',i='ucuz',**MUT,a=yazi(240,185,'🍲',100)),
  ZZ('Yumurta ve yoğurt','İki yumurta 12–13, bir kâse yoğurt 8–10, bir dilim peynir **6** gram.',i='kahvaltı',**MUT,a=yazi(160,185,'🥚',80),b=yazi(320,185,'🥣',80)),
  ZZ('Tavuk, balık, et','Avuç içi kadar, **yüz gram** pişmiş: 25–30 gram.',i='akşam',**MUT,a=yazi(240,185,'🍗',100)),
  ZZ('Kuru fasulye','Bir tabak 15 gram; yanında **yoğurtla** 25. Toz almadan da olur.',i='cumartesi',**MUT,a=yazi(240,185,'🫘',100))),
 A('Usta gece gelir',
  T('Uyku kısalınca aynı antrenman **daha az** getirir, iştah artar, sakatlık riski yükselir. Yedi saatin altına düzenli düşen biri, program değil **yatış saati** değiştirmeli.',**GECE,a=yazi(240,180,'🛌',110)),
  T('Kilo vermek istiyorsan yemeği azaltırsın; ama kuvveti ve proteini **koruyarak**. Yoksa verilen kilonun bir bölümü kastır. Kilo almak istiyorsan günde bir ara öğün kadar fazlası yeter.',yeni=1,**KGT,a=kt(130,130,'yağ gitsin',160,70,'#eee7da',z1=22),b=kt(350,130,'kas kalsın',160,70,'#dcebd6',z1=22))),
 fms('Gerekli mi?','Reklamlar bunları satıyor. Yeni başlayan için?',[('g','İşe yarar'),('b','Boş ver')],
  ('🥤','Antrenmandan sonraki “30 dakikalık pencere”','b','Günün **toplamı** önemli; pencere saatlerce açık.','Kas saate mi bakar?'),
  ('🧂','Kreatin','g','En çok araştırılmış takviyelerden; **küçük** ama gerçek bir artış. Şart değil; böbrek hastası sormadan almaz.','Yüzlerce çalışma ne diyor?'),
  ('💊','Yağ yakıcı hap','b','İşe yarayanı **tehlikeli**, güvenlisi etkisiz.','Etkisi kanıtlı olsa ilaç olurdu.'),
  ('☕','Bir fincan kahve, bir saat önce','g','Bir iki tekrar kazandırabilir. **Akşam** içersen uykudan götürür.','Uykuyu unutma.'),
  ('🥛','Protein tozu','b','Süt tozunun pahalısı. Yemekle yetişmiyorsa **kolaylık**, o kadar.','Yemek yetişiyor mu?')),
 tani('Bir gün',
  q3('70 kilosun. Bugün: kahvaltıda simit çay, öğle tost, akşam makarna. **Ne eksik**?',dict(**MUT,a=yazi(110,180,'🥯',60),b=yazi(240,180,'🥪',60),c=yazi(370,180,'🍝',60)),['Tuğla: 40 gram bile değil','Vitamin hapı','Daha çok ekmek'],'Simidin yanına **yumurta ve peynir**, tosta ayran, makarnaya ton balığı ya da mercimek. Üç küçük ek, iki katı protein.',['','Önce büyük parça.','Ekmek var, tuğla yok.']),
  q3('Haftada iki seans yapıyorsun, yemeğin yerinde, ama gecede **beş saat** uyuyorsun. İlk neyi düzeltirsin?',dict(**GECE,a=yazi(240,185,'🕐',90)),['Yatış saatini','Protein miktarını','Seans sayısını'],'Usta gelmezse tuğla yığılı kalır. Telefonu **başka odada** şarja takmak, çoğu takviyeden daha çok iş görür.',['','O zaten yerinde.','Yorgunluğa yorgunluk eklenir.'])),tag='Öğren')

# ───────── 16
alis=D('alis','İrade değil, düzen',8,
 A('Neden bırakılır?',
  T('Programların çoğu kötü olduğu için değil, **üçüncü haftada** bırakıldığı için işe yaramaz. İstek dalgalıdır; o yüzden isteğin düşük olduğu güne göre plan yap.',**KGT,**{f'k{i}':cb(60+i*52,h,str(i+1),'',c='#2f7d83' if h>60 else '#c8573a',w=36) for i,h in enumerate([150,130,45,95,40,110,60,120])}),
  T('İki numara. **Çapa**: var olan bir alışkanlığa bağla. “Çayı koyunca iki set.” **En küçük hâl**: kötü günde yalnız **bir set**. Sıfır ile bir arasında dünya kadar fark var; zincir kopmaz.',yeni=1,**MUT,a=yazi(140,185,'🫖',90),b=ob('ok',205,160,x2=260,y2=160,w=5),c=fg('egik',360,236,s=.8))),
 kk('Emre, işten 19.30’da dönüyor','Üçüncü hafta',
  dict(z='Çarşamba, yorgun',b='Seans günü. Koltuk sıcak, matın dolapta. 35 dakikalık program **dağ** gibi.',a=dict(**MUT,a=dict(ks(150,yuz='uzgun')),b=yazi(340,215,'🛋️',100)),
   o=[['Yarın iki katını yaparım','Yarın da yorgundun; üstüne **borç** eklendi.'],['Yalnız bir set şınav','Bir setten sonra üç hareket daha çıktı. Çıkmasa da **olurdu**.']]),
  dict(z='Pazar',b='Haftayı düzeltmek istiyorsun. Neyi değiştirirsin?',a=dict(),
   o=[['Mat salonda açık dursun, saat 7.15 sabah','Karar vermen gerekmiyor; **üstüne basıyorsun**. Altıncı haftadasın.','son','Düzen'],['Kendime daha çok kızayım','İki hafta sürdü. Suçluluk **yakıt değil**, frendir.','son','İrade']]),
  ex='Ortamı değiştiren, kendini değiştirmek zorunda kalmaz.'),
 fms('Hangi numara?','Durumu düzelten araç hangisi?',[('c','Çapa'),('k','En küçük hâl'),('o','Ortam')],
  ('🪥','“Hep unutuyorum.”','c','Diş fırçalamadan **önce** on çömelme.','Her gün yaptığın bir şeye bağla.'),
  ('📦','“Matı çıkarmaya üşeniyorum.”','o','Çıkarma: **yatağın yanında** açık dursun.','Engeli kim koydu?'),
  ('🤒','“Bugün hiç hâlim yok.”','k','Bir set. Sonra bırakmak **serbest**.','Sıfırdan büyük en küçük sayı?'),
  ('📱','“Başlamadan telefona dalıyorum.”','o','Telefon mutfakta, zamanlayıcı **duvar saati**. Ya da bu dersin seansı.','Dikkatini kim çalıyor?')),
 tani('Kendine söz',
  q3('Hangisi **tutulacak** bir plan?',dict(**KGT,a=ob('belge',240,145,w=170,h=160,t='plan',z1=24)),['Salı ve cuma 7.15, çaydan önce','Bu ay geçen aydan daha çok spor yapmak','Vakit bulunca her gün'],'Gün, saat, yer, çapa. Araştırmalarda böyle **yazan**ların başlama oranı belirgin yüksek. Şimdi seninkini yaz.',['','“Daha çok” ne zaman?','Vakit bulunmaz, ayrılır.']),
  q3('Tatile gittin, **on gün** hiçbir şey yapmadın. Dönünce?',dict(**KGT,a=yazi(240,185,'🏖️',100)),['Kaldığım yerden','Sıfırdan, en kolay basamaktan başlarım','Açığı kapatmak için iki kat yaparım'],'On günde kuvvet yerinde durur; ilk seans biraz **paslı** olur, ikincide açılır. Kaybedilen şey genellikle kas değil, **sıra**.',['','Üç haftaya kadar pek kayıp yok.','İki kat, ertesi haftayı da götürür.'])),tag='Yap')

# ───────── 17
herkes=D('herkes','Herkes için ayar',8,
 fms('Kime hangi basamak?','Aynı beş hareket, başka başlangıç. Eşleştir.',[('a','Sandalye ve tezgâh'),('b','Yer'),('c','Tek bacak, ayak yüksekte')],
  ('👵','72 yaşında, yürüyor, hiç çalışmamış','a','Otur kalk, tezgâh şınavı, **tutunarak** denge. En çok kazanacak kişi o.','Düşmemesi için ne tutar?'),
  ('🧑‍💻','30 yaşında, masabaşı, 10 şınav çekiyor','b','Yerde şınav, çömelme, masa altı çekiş. **Çekmeye** ağırlık ver.','10 tekrar hangi basamak?'),
  ('⚽','22 yaşında, futbolcu, 40 şınav','c','40 tekrar dayanıklılıktır; **zorlaştır**.','Tekrarı sekize düşürecek ne?'),
  ('🤱','Doğumdan üç ay sonra, doktor onaylı','a','Nefes, köprü, ölü böcek, tezgâh. **Taban** önce; plank ve zıplama sonra.','Karın duvarı neyi bekliyor?')),
 B('soru','Sık sorulan',
  ZZ('Âdet günlerinde?','İyi hissediyorsan **olduğu gibi**. Kötü günde en küçük hâl. Kuvvet, çoğu kişide sancıyı da hafifletir; döngüye göre program için kanıt zayıf.',**ODAC,a=fg('comelme',240)),
  ZZ('Tansiyonum var?','İlaçla dengedeyse kuvvet çalışması tansiyona **iyi** gelir; önce doktoruna sor. Nefesini **tutma**: çıkarken ver. Uzun plank yerine kısa setler.',**KGT,a=yazi(240,180,'🫀',90)),
  ZZ('13 yaşındaki oğlum?','Boyunu **kısaltmaz**; o bir efsane. Kendi bedeniyle, düzgün biçim, oyun gibi. Tükenene kadar değil.',**ODAC,a=dict(ob('kisi',240,238,s=1.5,boy='cocuk',c='#c88a20'))),
  ZZ('Çok kiloluyum, şınav imkânsız?','**Duvardan** başla. Kilolu bedenin bacağı zaten güçlüdür: her gün yük taşıyor. Çömelme ve köprüde hızlı ilerlersin.',**ODAC,a=fg('egik',240))),
 A('Denge: sessiz kuvvet',
  T('Altmış beş yaş üstünde en tehlikeli kaza **evde düşmek**. Diş fırçalarken tek ayak üstünde dur; yanında lavabo olsun. Kolaylaşınca gözünü kapat.',**MUT,a=ks(240,sac='#d8d8dc'),b=yazi(340,170,'🪥',60)),
  T('Elli yaşından sonra on saniye tek ayakta durabilmek, uzun dönem sağlıkla **birlikte** görülüyor. Neden değil, işaret; ama çalışılabilen bir işaret.',yeni=1,**KGT,a=kt(240,135,'10 saniye\ntek ayak',220,100,'#d9ecea',z1=28))),
 tani('Evde öğretmek',
  q3('Baban 68 yaşında, “bizden geçti” diyor. Hangi cümle işe yarar?',dict(**MUT,a=dict(ks(140)),b=dict(ks(330,sac='#d8d8dc',c='#6a6a5a',t='baban'))),['“Şu sandalyeden beş kez elsiz kalkalım”','“Kas erimesi istatistikleri kötü”','“Benim programımı yap”'],'Küçük, birlikte, **şimdi**. İkinci gün altı olur ve sayı işi devralır.',['','Korku kısa sürer.','Onun basamağı başka.']),
  q3('Komşun 45 yaşında, kalbine **stent** takılmış, senden program istiyor.',dict(**MUT,a=dict(ks(150)),b=dict(ks(330,c='#8a5a3a',t='komşun'))),['Önce kardiyoloğuna sorsun, sonra birlikte','İlk seansı hemen birlikte yaparız','Hiç kıpırdamasın'],'Kalp hastasına çoğu zaman hareket **önerilir**; ama dozu doktor ve kalp rehabilitasyonu belirler. İyi niyet, izin yerine geçmez.',['','Sınırını sen bilemezsin.','Hareketsizlik de riskli.'])),tag='Öğren')

# ───────── 18
sinav=D('sinav','Dört hafta sonra',12,
 dict(t='kuvbicim',h='Göz muayenesi',tur=[
  dict(har='comelme',hata='topuk',b='Hızlı bak, dokun.',ip='Yere değmeyen ne?',ex='Topuk. Altına ince bir kitap, zamanla kitapsız.'),
  dict(har='cekis',hata='bel',b='Bu?',ex='Kalça. Çekiş de bir **tahtadır**.'),
  dict(har='mentese',hata='sirt',b='Ve bu?',ip='Süpürge sapı.',kabul=['o','k'],ex='Sırt. Kalçadan katlan.')]),
 dict(t='kuvkol',h='Basamağı seç',tur=[dict(kilo=60,guc=24,en=8,cok=15,b='**60 kilo**, hiç şınavı yok, omuzları zayıf. 8–15 tekrar çıkacak yükseklik?',ex='Tezgâhtan yüksek, duvardan alçak. **Kitaplık rafı** ya da merdiven korkuluğu; önce sağlamlığını sına.')]),
 dict(t='kuvseans',h='İkinci seans: bir basamak yukarı',b='Dört haftadır çalışıyorsan bunu dene; başlıyorsan ilk seansa dön. **İkişerli** eşleşme var.',din=75,set=[
  dict(har='sinav',ad='Şınav (ya da alçak basamak)',t='6–12 tekrar',**{'not':'Üç saniyede in.'}),
  dict(har='cekis',ad='Masa altı çekiş',t='8–12 tekrar',**{'not':'Bacakları uzat.'}),
  dict(har='bolunmus',ad='Bölünmüş çömelme, sağ',t='8 tekrar',**{'not':'Bir elinle duvara dokunabilirsin.'}),
  dict(har='bolunmus',ad='Bölünmüş çömelme, sol',t='8 tekrar'),
  dict(har='mentese',ad='Menteşe, çantayla',t='10–12 tekrar',**{'not':'Sırt masa gibi düz.'}),
  dict(har='sinav',ad='Şınav, 2. tur',t='6–12 tekrar'),
  dict(har='cekis',ad='Çekiş, 2. tur',t='8–12 tekrar'),
  dict(har='yanplank',ad='Yan plank, sağ',sn=20),
  dict(har='yanplank',ad='Yan plank, sol',sn=20)],ex='Bu seansı haftada iki kez, **8’den 12’ye** kuralıyla. Üç set 12 olunca hangi hareketi zorlaştıracağını biliyorsun.'),
 dict(t='kuvtest',h='Son ölçüm',b='İlk gündeki aynı **üç ölçü**, aynı biçimle. Dört hafta geçmediyse geç; geçince geri dön.',sakla='son',ex='Sayı arttıysa sırrını biliyorsun: düzenli, biraz daha, dinlenerek. Artmadıysa deftere bak: **kaç seans** gerçekten yapıldı?'),
 tani('Kursu cebine koy',
  q3('Bir arkadaşın “**nereden başlayayım?**” dedi. Otuz saniyede ne dersin?',dict(**MUT,a=dict(ks(150)),b=dict(ks(330,c='#c8a05a'))),['Haftada iki gün, beş hareket, sonu zor','Önce iyi bir ayakkabı ve üyelik al','Her gün yüz mekik çek'],'İtme, çekme, çömelme, kalça, gövde. İki tekrar kala dur, yaz, haftaya **bir fazla**.',['','Alışveriş, başlamak değildir.','Bir bölge, dinlenmesiz.']),
  q3('Altı ay sonra tek bir şeye bakacaksan **neye** bakarsın?',dict(**KGT,a=ob('belge',240,145,w=150,h=170,t='defter',z1=24)),['Defterdeki seans sayısına','Aynadaki karın kasına','Tartıya'],'Elli seans yapan biri **mutlaka** güçlenmiştir. Gerisi genler, sofra ve sabır.',['','Işığa ve yağa bağlı.','Kas ağırdır; tartı şaşırtır.'])),tag='Yap')

ID='evde-kuvvet'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Evde kuvvet: aletsiz antrenman',sub='',cat='saglik',icon='💪',theme='yesil',hero='kuvvet',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Başlamadan','Neden, nereden ve kas nasıl büyür?',[neden,olcu,buyume]),
 ('Bölüm 2: Beş hareket','İtme, çekme, çömelme, kalça, gövde.',[itme,cekme,comelme,kalca,govde]),
 ('Bölüm 3: Doğru yapmak','Tempo, ısınma, ilk seans, ağrı.',[tempo,isinma,seans,agri]),
 ('Bölüm 4: Sürdürmek','Haftalık plan, ilerleme, yemek, alışkanlık.',[hafta,ilerle,yemek,alis]),
 ('Bölüm 5: Herkes ve son ölçüm','Yaşa ve duruma göre ayar; sayıları karşılaştır.',[herkes,sinav])],
 sub='Spor salonu yok, alet yok: bir masa ve bir havlu. Form hatasını gör, şınavı kendi basamağına ayarla, iki tekrar kala dur, haftanı kur, seansı telefonla birlikte yap ve dört hafta sonra yeniden ölç.',
 review=[dict(k='Beş hareket',v='İtme, çekme, çömelme, kalça, gövde.'),dict(k='Yedekte iki tekrar',v='Çıkış yavaşlayınca, tükenmeden 1–3 tekrar önce dur.'),dict(k='Doz',v='Her bölge haftada en az iki gün, toplam 6–10 set.'),dict(k='Şınavın yükü',v='Yerde ağırlığın %64’ü; eller 60 cm yüksekte %41; ayaklar 60 cm yüksekte %74.'),dict(k='8’den 12’ye',v='8 tekrarla başla, her seans bir ekle, 12’lere varınca zorlaştır.'),dict(k='Tempo',v='Üç saniyede in, bir saniye dur, kalk.'),dict(k='Bir çekme, bir itme',v='Omuz için set sayıları eşit olsun.'),dict(k='Menteşe',v='Kalçadan katlanmak: sırt düz, kalça geride.'),dict(k='Uyarı ağrısı',v='Eklemde, tek yanda, keskin: hareketi değiştir ya da dur.'),dict(k='Protein',v='Kilo başına günde 1,6 g dolayı; fazlası pek eklemez.'),dict(k='Hafif hafta',v='Birkaç zorlu haftadan sonra setlerin yarısı.'),dict(k='En küçük hâl',v='Kötü günde bir set: zincir kopmaz.')])
