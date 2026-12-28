"""Sihirbazlık: dikkat, kendiliğinden çalışan kart ve sayı numaraları, para, kâğıt, akıl okuma, sahne. Hepsi ortak bilgi olan klasikler; yaşayan ustaların satılan sırları yok."""
from ortak import *
F=FF('sih-')
def rs(n,w=380,**k): return dict(k='resim',x=240,y=145,n='sih-'+n,w=w,cer=1,**k)
SAH=dict(zp=ob('hobsahne',240,145,z=-9))
YES=dict(zf=ob('fon',240,145,z=-9,c='#1f5a44'))
MOR=dict(zf=ob('fon',240,145,z=-9,c='#efe8f4'))
W='#ffe9b0'
def kr(n,x,y=145,/,w=80,**k): return ob('kart',x,y,n=n,w=w,**k)
def krl(n,x=240,y=145,/,w=60,**k): return ob('kartlar',x,y,n=n,w=w,**k)
def el(x,y=140,/,hal='acik',**k): return ob('hobel',x,y,hal=hal,**k)
def sb(x,y=236,/,**k): return dict(kisi(x,y,**dict(dict(c='#1d1d22',ceket=1,sapka='silindir',yuz='duz'),**k)))
def yz(x,y,t,z=18,c=W,**k): return yazi(x,y,t,z,c,**k)

# ───────── 1
sasir=D('sasir','Önce sen şaşır',8,
 A('Perde',
  T('Sihirbazlık yalan söylemenin **dürüst** hâlidir: seyirci kandırıldığını bilir, nasıl olduğunu bulamaz ve bundan keyif alır. Bu kursta masanın öbür yanına geçeceksin.',**SAH,a=ob('hobsapka',240,190,tavsan=1)),
  T('Ama önce seyirci koltuğuna otur. O “**nasıl?!**” duygusunu bir kez kendin yaşamazsan, başkasına neyi yaşattığını bilemezsin.')),
 dict(t='hobyirmi',h='Bir kart tut',b='Yirmi bir karttan birini **aklında** tut; dokunma, söyleme. Yalnız hangi **sütunda** olduğunu göster. Üç kez soracağım.',ex='Hile yok, ezber yok, kaçamak bakış yok. Bir dahaki adımda bunu **kendin** yapacaksın; dördüncü derste nedenini de göreceksin.'),
 A('Az önce ne oldu?',
  T('Bir **etki** yaşadın: “aklımdaki kartı bildi.” Perdenin arkasında bir **yöntem** vardı. Sihirbazın bütün işi, bu ikisinin arasını mümkün olduğunca **uzak** tutmaktır.',**MOR,a=kt(110,140,'etki',150,90,'#fff',z1=24),b=kt(370,140,'yöntem',150,90,'#fff',z1=24),c=ob('ok',196,140,x2=284,y2=140,w=5,iki=1,c=K),d=yazi(240,215,'arası uzak kalsın',20,K)),
  F('Modern sihirbazlığın babası sayılan Parisli saatçi **Robert-Houdin** şöyle derdi: sihirbaz el çabukluğu yapan biri değil, **sihirbaz rolü oynayan bir oyuncudur**. Yani numara elde başlar, ama yüzde ve sözde biter.','roberth')),
 tani('Sır kimin?',
  q3('Yirmi bir kart numarasını yaptın, herkes bayıldı. Kuzenin yalvarıyor: “**Nasıl yaptın, söyle!**”',dict(**SAH,a=sb(140),b=kisi(330,236,yuz='saskin')),['Gülümser, başka numara gösteririm','Hemen bütün sırrı anlatırım, sevinir','Kızar, sorma derim'],'Söylersen bir saniye “ha” der ve **büyü ölür**: “bu muymuş?” Öğrenmek isteyen kişiye ise öğretilir; o ayrı bir sohbettir.',['','Sevinç, cevabın değil **sorunun** içindeydi.','Merakı cezalandırma; en büyük alkış o.']),
  q3('Aynı numarayı **hemen bir daha** yapmanı istiyorlar. Neden yapmazsın?',dict(**YES,a=krl('X X X X X',240,140,w=70)),['Nereye bakacaklarını artık bilirler','Kartlar yorulur','İkinci seferde numara kendiliğinden bozulur'],'İlk seferde sonucu bilmiyorlardı. İkincide **yönteme** bakarlar. Tekrar istenirse başka yöntemle, benzer bir etki yap.',['','Keşke yorulsalardı.','Bozulmaz; tam tersine çözülür.'])),tag='Öğren')

# ───────── 2
dikkat=D('dikkat','Gözün gördüğü, aklın görmediği',10,
 dict(t='hobgoril',h='Topları say',b='Üç beyaz, üç siyah top. Yalnız **beyazların duvara kaç kez çarptığını** say. On yedi saniye. Çoğu kişi bir iki tane kaçırır.',ex='1999’da iki psikolog aynı deneyi basket topuyla yaptı: sayanların **yaklaşık yarısı**, ortadan geçen goril kılığındaki kişiyi görmedi. Göz oradaydı, **dikkat** değildi.'),
 A('Dikkat bir el feneri',
  T('Göz geniş görür, dikkat **dar**. Aydınlattığın yeri bilirsin; gerisini beynin “herhâlde aynıdır” diye doldurur. Sihirbaz feneri **senin elinden** tutar.',**GECE,a=ob('daire',330,150,w=52,c='#ffe9a0'),b=kr('HQ',330,150,w=58),c=ob('cizgi',120,200,x2=290,y2=160,c='#ffe9a0',w=14),d=ob('kisi',90,240,c='#3f6fa8'),e=kr('SK',160,90,w=40,o=.25)),
  T('Feneri çeviren üç şey: **hareket** (büyük hareket küçüğü örter), **bakış** (sen nereye bakarsan oraya bakarlar) ve **soru** (cevap arayan göz o an göremez).',yeni=1,**MOR,a=kt(90,140,'hareket',120,80,z1=18),b=kt(240,140,'bakış',120,80,z1=18),c=kt(390,140,'soru',120,80,z1=18))),
 dict(t='hobfark',h='Ne değişti?',tur=[
  dict(sahne=0,b='İki görüntü sırayla geliyor, arada kısa bir **boşluk** var. Değişen tek şeyi bul ve dokun.',ex='Boşluk olmasa **bir anda** görürdün: değişim gözü çeker. Araya giren yarım saniye izi siler. Sahnede o boşluk bir öksürük, bir şaka, bir mendildir.'),
  dict(sahne=1,b='Bu kez sahnedesin. Yine tek bir şey değişiyor.',ex='İnsanlar bir şeyin **yok olduğunu** çabuk, **renginin** değiştiğini geç fark eder. Kutunun rengini soran çıkmaz: kimse bakmamıştır.')]),
 tani('Feneri tut',
  q3('Cebinden bir şey alman gerekiyor. **En iyi an** hangisi?',dict(**SAH,a=sb(170),b=kisi(330,236,yuz='mutlu')),['Seyirci güldüğü an','Herkes sessizce sana bakarken','“Şimdi dikkat edin” dedikten sonra'],'Gülen insan gözünü kısar, başını geriye atar, **gevşer**. Şakayı bu yüzden numaranın ortasına koyarlar, sonuna değil.',['','En kötü an.','Feneri kendin doğrultmuş olursun.']),
  q3('Bir elini hızla sallayıp öbürüyle iş yapıyorsun, ama yakalıyorlar. Neden?',dict(**SAH,a=sb(240)),['Büyük hareketin bir nedeni yoktu','Elin yeterince hızlı değildi','Işık çok kuvvetliydi'],'“El gözden hızlıdır” bir efsane. İşe yarayan **hız değil, anlam**: değneği almak, mendili silkmek gibi doğal bir sebep.',['','Göz elden hızlıdır.','Karanlık şüphe doğurur.'])),tag='Yap')

# ───────── 3
kural=D('kural','Üç kural ve ayna',7,
 B('kartlar','Thurston’ın kuralları',
  F('Afişte omzuna şeytan konan Howard **Thurston**, bir asır önce Amerika’nın en büyük gösterisini yapıyordu. Kitabına üç kural yazdı; bugün hâlâ geçerli.','thurston','Kim söylemiş?','1908'),
  ZZ('Önceden söyleme','“Şimdi para kaybolacak” dersen **herkes paraya** bakar. Sonucu ancak olduktan sonra adlandır.',i='1',**SAH,a=sb(150),b=ob('balon',320,110,t='şimdi ne olacak?')),
  ZZ('Tekrarlama','Aynı kişiye aynı numara, **aynı gün** yapılmaz.',i='2',**YES,a=krl('HA HA',240,140,w=90),b=ob('carpi',240,140,w=40)),
  ZZ('Anlatma','Yöntemi değil. Ama öğrenmek isteyene **kaynağını** göster: bir kitap, bir kurs, bir alıştırma.',i='3',**MOR,a=yazi(240,170,'🤫',100))),
 A('Kaç kez çalışmalı?',
  T('Acemi, numarayı doğru yapana kadar çalışır. Usta, **yanlış yapamayana** kadar. Önce elin öğrensin, sonra sözü ekle; ikisini birden düşünemezsin.',**MOR,a=cb(120,40,'eller','',c='#d9a441'),b=cb(240,80,'+ söz','',c='#d9a441'),c=cb(360,130,'+ bakış','',c='#d9a441')),
  T('**Ayna** ellerini gösterir, telefon kamerası **bakışını**. Kendini çekip sessiz izle: gizli işi yaparken gözün kaçıyor, nefesin kesiliyor, omzun kalkıyor mu? Seyirci bunu görür.',yeni=1,**MOR,a=kt(150,145,'',110,170,'#dfeaf0',cc='#8a5a36'),b=yazi(340,165,'📱',80)),
  T('Masa takımı: bir deste **iyi** iskambil, iki aynı bozuk para, bir A4 kâğıdı, makas. Kursun tümü bununla geçer. Kart numaralarında destenin 52 kart, jokersiz olduğuna bak.')),
 fms('Söylenir mi?','Gösterinin ortasındasın. Bu cümle numarayı güçlendirir mi, öldürür mü?',[('g','Güçlendirir'),('o','Öldürür')],
  ('🗣️','“Elimde hiçbir şey yok, bakın, gerçekten yok!”','o','Kimse sormamıştı. Şüpheyi **sen** getirdin. Elini boş göster, sus.','Kim kuşkulandı?'),
  ('🎴','“Kartını hatırla; benim için önemli.”','g','Unutursa **final** de gider. Yanındakine de göstermesini iste.','Finalde ne lazım?'),
  ('😬','“Şimdi biraz zor bir yer…”','o','Zorluğu değil, **olanaksızlığı** görmeleri gerek.','Kime yarar bu bilgi?'),
  ('🙂','“Desteyi sen kes. Bir daha kesmek ister misin?”','g','Serbest seçim, yöntemi **uzaklaştırır**. Beşinci derste nedenini göreceksin.','Kim karar verdi?'),
  ('🎁','“Şimdi size sıradan bir iskambil destesi…”','o','“Sıradan” dediğin an sıradan **olmaktan** çıkar.','Kaşığa “sıradan kaşık” der misin?')),tag='Öğren')

# ───────── 4
sutun=D('sutun','Üç kez üç',11,
 A('Yirmi bir kartın sırrı',
  T('Kartları **satır satır**, yüzü açık üç sütuna dizdim. Sen sütununu gösterdin. O sütunu öbür ikisinin **arasına** koyup toplam üç kez yineledim. Hepsi bu.',**YES,a=krl('X X X',240,70,w=44,ara=120),b=krl('X X X',240,140,w=44,ara=120),c=krl('X X X',240,210,w=44,ara=120)),
  T('Birinci seferde kartın **yedi** kart arasında kaldı. Onlar ortaya gelip yeniden dağılınca her sütuna iki üç tane düştü: sen gösterince **üçe** indi. Üçüncüde tek kart kaldı ve hep aynı yere geldi: **11. sıra**.',yeni=1,**YES,a=yz(80,150,'21',46),b=ob('ok',115,135,x2=165,y2=135,w=5,c=W),c=yz(195,150,'7',46),d=ob('ok',225,135,x2=275,y2=135,w=5,c=W),e=yz(300,150,'3',46),f=ob('ok',328,135,x2=378,y2=135,w=5,c=W),g=yz(405,150,'1',46)),
  T('Yani bana üç kez “hangi üçte bir?” sorusunu cevapladın. Aklını okumadım; **sen söyledin**, ama söylediğini fark etmedin. En iyi numaralar böyledir: bilgi, bilgi gibi görünmez.')),
 A('Daha güçlüsü: istenen sıra',
  T('27 kartla bir adım öteye gidebilirsin: seyirci bir de **sayı** söyler, kart tam o sıraya gelir. Bu kez sütunu hep ortaya koymuyorsun; **üste, ortaya ya da alta**.',**YES,a=krl('X X X X X',240,110,w=56),b=yz(240,240,'“on dördüncü sıraya gelsin!”',22)),
  T('Üst **0**, orta **1**, alt **2** say. İlk toplama birlerle, ikincisi üçlerle, sonuncusu **dokuzlarla** çarpılır. Toplamına 1 ekle: kartın sırası. Örnek: üst, orta, alt = 0×1 + 1×3 + 2×9 = 21, artı 1: **22**.',yeni=1,**YES,a=kt(90,90,'1. kez\n×1',110,70,z1=18),b=kt(240,90,'2. kez\n×3',110,70,z1=18),c=kt(390,90,'3. kez\n×9',110,70,z1=18),d=yz(240,190,'üst 0 · orta 1 · alt 2',24))),
 dict(t='hobsutun',h='Kartı istenen sıraya getir',tur=[
  dict(n=14,b='Seyirci “**14**” dedi. Önce bir çıkar: 13. Bunu 9, 3 ve 1’lerle yaz: 9 + 3 + 1. Sütunu her seferinde nereye koyacaksın?',ex='Bir, bir, bir: hep **orta**. Yirmi bir kart numarası bunun küçük kardeşi; matematikçi Gergonne 1814’te yazdı.'),
  dict(n=20,b='Bu kez “**20**”. 19’u dokuzlara, üçlere, birlere böl. İlk toplama **birler**.',ex='19 = 2×9 + 0×3 + 1: **orta, üst, alt**. Sen hesaplarken “hangi destedeydi?” diye konuş; kimse hesap yaptığını anlamaz.'),
  dict(n=6,b='“**6**”. Yardım yok.',ex='5 = 0×9 + 1×3 + 2: **alt, orta, üst**. Üç basit yer, 27 ayrı sonuç: üçlük sayı sistemi, elinde.')]),
 kk('Aile yemeği','Seyirci yanlış sütun gösterdi',
  dict(z='Üçüncü toplama bitti',b='Kartı açtın: “Bu değil.” Kuzenin **bir kere** yanlış sütunu göstermiş. Herkes bakıyor.',a=dict(**YES,a=kr('S4',240,135,w=110)),
   o=[['“Bir kez yanlış gösterdin!” derim','Haklısın. Ve masada herkes sustu.'],['Gülerim: “Kart bugün inatçı.” Yeni numaraya geçerim','Numara seyirciyi suçlamaz. On altıncı ders tam bunun için.']]),
  dict(z='Bir dahaki sefere',b='Aynı hatayı nasıl **önlersin**?',a=dict(),
   o=[['Kartı yanındakine de göster derim','İki kişi hatırlar, biri şaşırınca öbürü düzeltir.','son','Sağlam yöntem'],['Hızlı dizerim, düşünmesinler','Hızlı dizersen kartlarını göremezler; hata artar.','son','Daha çok hata']]),
  ex='Kendiliğinden çalışan numarada tek risk **seyircinin** şaşırmasıdır. Yavaş diz, kartın sütununu iki kez sor.'),tag='Yap')

# ───────── 5
anahtar=D('anahtar','Komşusu ele verir',9,
 B('adim','Anahtar kart',
  T('Dört yüz yıllık bir yöntem: seyircinin kartını değil, **yanındakini** bilirsin.',**YES,a=krl('X X X X X X',240,140,w=70)),
  ZZ('Kaçamak bakış','Desteyi masaya vurup düzeltirken **alttaki** karta bir an bak. Bu senin anahtarın. Durup bakma: düzeltmek zaten doğal bir hareket.',**YES,a=kr('X',170,140,w=100),b=kr('D7',310,140,w=100,par=1,t='altta')),
  ZZ('Kart seçilsin','Kartları yelpaze yap, birini çeksinler, baksınlar, yanındakine göstersinler. Desteyi **masaya** bırak.',**YES,a=krl('X X X X X X X',240,130,w=70,yel=4)),
  ZZ('Üste koy, kes','Seyirci kartını destenin **üstüne** koyar. Sen desteyi kesip tamamlarsın: alttaki anahtar, tam onun kartının **üstüne** iner.',**YES,a=kr('D7',240,95,w=76,par=1),b=kr('X',240,195,w=76),c=yz(370,100,'anahtar',17),d=yz(370,200,'onun kartı',17)),
  ZZ('İstediği kadar kessin','Kesmek sırayı **bozmaz**, yalnız başlangıcı değiştirir: deste bir halkadır. Anahtar ile kart ayrılmaz.',**YES,a=ob('halka',240,140,w=88,h=5,c=W),b=kr('D7',328,120,w=42,par=1),c=kr('X',318,190,w=42)),
  ZZ('Bul','Desteyi üstten başlayıp kartları birer birer **yüzü açık** diz. Anahtarın hemen **ardından** gelen kart onunki. Sakın hemen gösterme!',**YES,a=krl('S3 HK D7 C9 S5 DJ',240,140,w=70,par='3')),giris=1),
 dict(t='hobanahtar',h='Sen dene',tur=[
  dict(kes=2,b='Alttaki kartı gör, seyirci kartını koysun, **en az iki kez** kesilsin. Sonra kartları açıp bul.',ex='Karıştırmak ile kesmek aynı şey **değildir**. Karıştırırlarsa anahtar kaybolur; bu yüzden “kes” dersin ve desteyi elinle kesme hareketine uzatırsın.'),
  dict(kes=4,uc=1,b='Daha çok kessinler. Bu kez anahtarın **tatsız** bir yere düşebilir.',ex='Halka! Son kartın komşusu **ilk** karttır. Bunu bilmeyen acemi tam burada terler.')]),
 A('Bulduktan sonra',
  T('Kartı bildin. Ama “bu!” dersen etki yarım kalır. Bileğini tutsunlar, parmağın kartların üstünde gezsin, bir an **duraksasın**. “Nabzın burada hızlandı.”',**SAH,a=sb(150),b=kisi(330,236,yuz='saskin'),c=ob('balon',240,90,t='nabzın…')),
  T('Yöntem beş saniye, **gösteri** otuz saniye sürer. Seyirci yıllar sonra kartı değil, bileğini tutuşunu anlatır.')),
 tani('Kart nerede?',
  q3('Seyirci desteyi eline alıp **karıştırmaya** başladı. Anahtar gitti. Ne yaparsın?',dict(**YES,a=rs('desle',300)),['Başka bir numaraya dönerim','Karıştırma diye bağırırım','Yine de rastgele bir kart gösteririm'],'“Güzel, iyice karışsın, çünkü şimdi **sen** bulacaksın.” ve sıradaki derste göreceğin **dokuzuncu kart**. Seyirci bir planın bozulduğunu hiç bilmez.',['','Artık herkes kesmenin önemli olduğunu biliyor.','51’e 1 şansın var.']),
  q3('Anahtarını **unuttun**. Kartlar masada açık. Ne kaldı elinde?',dict(**YES,a=krl('S3 HK D7 C9 S5 DJ',240,140,w=70)),['Seyircinin yüzü ve bir soru','Hiçbir şey, pes ederim','Bütün kartları ezberlerim'],'“Kırmızı mıydı?” Doğruysa: “biliyordum.” Yanlışsa: “öyle söylemeni bekliyordum, siyah.” Kart kart **daralt**; bu da bir numara.',['','Seyirci bunu bilmiyor.','Geç kaldın.'])),tag='Yap')

# ───────── 6
zorla=D('zorla','Seçtiğini sandı',9,
 A('Özgür seçim, tek sonuç',
  T('“İstediğin kartı seç” dersin ve **senin** istediğin kart gelir. Buna **zorlama** denir. Seçilen kartı baştan bilirsen sonucu bir zarfa bile yazabilirsin.',**YES,a=krl('X X HQ X X',240,140,w=76,par='2')),
  T('En kolayı **çapraz kesme**: istediğin kart destenin üstünde. Seyirci desteyi keser, sen alt yarıyı onun üstüne **çapraz** koyarsın: “kestiğin yeri işaretleyelim.”',yeni=1,**YES,a=kr('X',240,150,w=100),b=ob('kart',240,130,n='X',w=100,r=90),c=yz(400,140,'çapraz',18)),
  T('Biraz konuş: zarfı göster, soru sor. **On beş saniye** yeter; kimse hangi yarının üst olduğunu hatırlamaz. Üstteki yarıyı kaldır: “tam kestiğin karta bak.” Baktığı kart, baştan **üstte duran** karttı.')),
 dict(t='hobsayi',h='Dokuzuncu kart',b='Bir başka zorlama; matematiği kendisi yapıyor. 10 ile 19 arası bir sayı seç, o kadar kart sayılsın, **rakamları toplamı** kadarı geri alınsın. **Üç ayrı** sayıyla dene.',ex='N kart sayınca sıra **ters döner**, rakamları toplamı kadar geri alınca hep dokuzuncuya gelinir. (10+b) − (1+b) = 9. Zorlamak istediğin kartı baştan **dokuzuncu** sıraya koy.'),
 B('adim','Tahmin zarfı: ilk gerçek numaran',
  T('Dokuzuncu kartı zorlamaya çevirelim. Kapıdan girmeden önce hazır olursun; seyirci hazırlık yaptığını hiç öğrenmez.',**YES,a=kt(240,140,'zarf',170,110,'#efe0c0',z1=24)),
  ZZ('Hazırlık','Kupa kızı desteye **dokuzuncu** sıraya. Kâğıda “kupa kızı” yaz, zarfa koy, kapat.',**YES,a=krl('X X X X X X X X HQ',240,140,w=60,ara=42,par='8')),
  ZZ('Zarfı ver','Gösteriye zarfla başla: “Bunu **sen** sakla.” Bir daha dokunma.',**SAH,a=sb(150),b=kisi(330,236),c=kt(240,110,'zarf',80,50,'#efe0c0',z1=15)),
  ZZ('Sayı seçilsin','“Ondan büyük, yirmiden küçük bir sayı.” **Seçen o**. Saydır, rakamları topla, geri say, üstteki kartı ayır.',**YES,a=yz(240,120,'17',60),b=yz(240,190,'1 + 7 = 8',28)),
  ZZ('Dur ve özetle','“Zarf başından beri sende. Sayıyı sen seçtin.” Sonra kartı **çevirsin**, zarfı **o** açsın.',**YES,a=kr('HQ',160,140,w=110,par=1),b=kt(330,140,'kupa\nkızı',120,90,'#fff',z1=24)),giris=1),
 tani('Özgürlük hissi',
  q3('Seyirci “**ya başka sayı deseydim?**” diye sordu. En iyi cevap?',dict(**SAH,a=sb(150),b=kisi(330,236,yuz='saskin'),c=ob('balon',330,105,t='ya 12 deseydim?')),['“Neden 12 demedin?”','“Yine aynı kart çıkardı”','“Bir daha deneyelim”'],'Doğru cevabı verirsen yöntemi **vermiş** olursun. Soruyu ona geri ver: özgürce seçtiğini kendisi söyleyecek.',['','Tam da sır bu.','İkinci sayıda aynı kart gelir ve biter.']),
  q3('Karşındaki matematik öğretmeni: rakam toplamına **takılacak**. Ne yaparsın?',dict(**YES,a=yz(240,150,'1 + 7',50)),['Çapraz kesmeyi kullanırım','Daha hızlı sayarım','Sayıyı ben seçerim'],'Aynı etkiye giden **birkaç yol** bilmek bunun içindir. Seyirciye göre yöntem değişir, gösteri değişmez.',['','Hız dikkatini artırır.','Özgür seçim gitti.'])),tag='Yap')

# ───────── 7
dizili=D('dizili','Baştan sona sıralı',9,
 A('Karışık görünen düzen',
  T('Öyle bir deste düşün ki bir kart görünce **sonrakini** bilirsin; ama kim baksa karışık sanır. Amerikalı vodvil sanatçısı **Si Stebbins** 1898’de sattı; fikir daha da eski.',**YES,a=krl('CA H4 S7 D10 CK H3',240,140,w=70)),
  T('İki kural. Tür sırası: **s**inek, **k**upa, **m**aça, **k**aro. Aklında tut: “**S**ınıfta **k**alan **m**aymun **k**açar.” Sayı ise her kartta **üç** artar.',yeni=1,**YES,a=krl('CA H4 S7 D10',240,120,w=80,ara=100),b=yz(240,232,'+3      +3      +3',26)),
  T('Vale 11, kız 12, papaz 13. On üçü geçince baştan: kız (12) + 3 = 15, eksi 13 = **iki**. Elli iki kartın sonunda başa döner; yani deste yine bir **halka**.',yeni=1,**YES,a=krl('SQ D2 C5 H8',240,130,w=80,ara=100))),
 dict(t='hobdizi',h='Sıradaki kart?',tur=[
  dict(k='H5',b='Desteyi kesip alttaki karta göz attın: **kupa beşli**. Üstteki kapalı kart ne?',ex='Kupadan sonra maça, beş artı üç sekiz. Bunu **iki saniyede** söyler hâle gel; her otobüs durağında bir kart düşün.'),
  dict(k='SJ',b='Alttaki **maça vale**. On üçü geçmeye dikkat.',ex='11 + 3 = 14, eksi 13: **as**. En çok burada takılınır; yalnız J, Q, K’den sonrakileri ezberle: as, iki, üç.'),
  dict(k='DK',b='Alttaki **karo papaz**. Tür de sayı da başa dönüyor.',ex='Karodan sonra yeniden **sinek**; 13 + 3 = 16, eksi 13 = üç.')]),
 B('kartlar','Bununla ne yapılır?',
  ZZ('Aklını okurum','Seyirci desteyi keser, üstteki kartı alır, göğsüne tutar. Sen kalanı kenara koyarken **alttakine** bak: kartı söyle.',i='1',**YES,a=kr('X',170,140,w=90),b=kr('H8',310,140,w=90,par=1)),
  ZZ('Eksik kart','Bir kart çekip cebine koysun. Desteyi hızla yay: iki komşu arasında **3 yerine 6** varsa aradaki kayıptır.',i='2',**YES,a=krl('CA H4 D10 CK',240,140,w=80,ara=96)),
  ZZ('Kesmeye izin','Tam **kesme** diziyi bozmaz; istedikleri kadar kessinler. Karıştırmaya izin yok.',i='kural',**YES,a=ob('halka',240,140,w=86,h=6,c=W))),
 tani('Dizili deste',
  q3('Gösterinin **başında** bu numarayı yaptın. Arkasına yirmi bir kart numarasını koyacaksın. Ya tersi olsaydı?',dict(**YES,a=krl('X X X X X',240,140,w=70)),['Dizi, sıra gelmeden bozulmuş olurdu','Hiç fark etmezdi','Kartlar yetmezdi'],'Hazırlık isteyen numara **önce** gelir. On yedinci derste program kurarken karşına çıkacak.',['','Dağıtıp toplayınca sıra gider.','Kart sayısı aynı.']),
  q3('Meraklı biri desteyi açıp kartlara bakıyor. **Neyi** fark edebilir?',dict(**YES,a=krl('CA H4 S7 D10 CK H3 S6 D9',240,140,w=66)),['Renklerin sırayla değiştiğini','Kartların işaretli olduğunu','Eksik kart olduğunu'],'Siyah, kırmızı, siyah, kırmızı… Diziyi uzun süre **açık** gösterme. Birkaç saniyelik yelpaze karışık görünür.',['','İşaret yok.','Elli iki kart tam.'])),tag='Yap')

# ───────── 8
sayi=D('sayi','Aklındaki sayı',9,
 dict(t='hobikili',h='Bir sayı tut',b='1 ile 63 arasında bir sayı tut. Altı kart göstereceğim; sayın kartta **var mı, yok mu**, yalnız onu söyle.',oku=[37,22,51],ex='Her sayı, 1, 2, 4, 8, 16 ve 32’nin **tek bir** toplamıdır. “Var” dediğin kartların ilk sayılarını topladım. Bilgisayarın hafızası da sayıları tam böyle tutar.'),
 A('Neden altı kart yeter?',
  T('Her “var” ya da “yok” olasılıkları **yarıya** böler: 64, 32, 16, 8, 4, 2, 1. Altı soru, altmış dört ayrı cevap. Yedinci kartla 127’ye, onuncuyla **binin** üstüne çıkarsın.',**MOR,**{f'k{i}':cb(60+i*60,170/(1.75**i),'',str(64>>i),c='#8a6ab0',w=44) for i in range(7)}),
  T('Kartları kâğıda yazıp cüzdanında taşı. Gösteride toplama yaptığını belli etme: kartlara değil **gözlerine** bak, sayıyı iki parçada söyle. “Otuzlarda… otuz yedi.”',yeni=1,**SAH,a=sb(150),b=kisi(330,236,yuz='saskin'),c=ob('balon',150,64,t='otuz… yedi!'))),
 B('kartlar','Cebinde iki sayı numarası daha',
  ZZ('1089','Üç basamaklı, ilk ve son rakamı en az **iki** farklı bir sayı: 742. Ters çevir (247), büyükten küçüğü çıkar: 495. Onu da ters çevirip **topla**: 495 + 594.',i='tahmin',**MOR,a=yazi(240,110,'742 − 247 = 495',30),b=yazi(240,170,'495 + 594 = 1089',34,K)),
  ZZ('Hep 1089','Ne seçilirse seçilsin sonuç **1089**. Kitabın 108. sayfasının 9. satırını önceden ezberle: “o satırı oku” demeden sen söyle.',i='etki',**MOR,a=yazi(240,150,'📖',90),b=yazi(240,235,'108. sayfa, 9. satır',20)),
  ZZ('Zarın altı','Zarın karşılıklı yüzleri **7** eder. Üç zarı üst üste koysunlar; en üstte 4 varsa görünmeyen beş yüzün toplamı 21 − 4 = 17.',i='zar',**MOR,a=yazi(240,170,'🎲🎲🎲',64))),
 tani('Sayı kimin?',
  q3('Seyirci 1089 için **484** seçti. Ne olur?',dict(**MOR,a=yazi(240,150,'484 − 484 = 0',36,K)),['Fark sıfır çıkar, numara çöker','Yine 1089 çıkar','Sonuç 484 olur'],'“İlk ve son rakamı **farklı** olsun” demeyi unutma. Kuralı, kural gibi değil **öneri** gibi söyle: “işi zorlaştıralım, rakamları farklı olsun.”',['','Kuralın istisnası bu.','Çıkarma yapıldı.']),
  q3('Hesap numaralarında en sık bozulan şey nedir?',dict(**MOR,a=kisi(150,236),b=yazi(330,160,'📝',80)),['Seyircinin hesabı','Senin ezberin','Kâğıdın boyutu'],'Telefonunun **hesap makinesini** ver ya da iki kişiye birden yaptır. Yanlış toplayan bir amca, kusursuz numarayı batırır.',['','1089 kolay unutulmaz.','Zarf yeter.'])),tag='Yap')

# ───────── 9
para=D('para','Paranın gittiği yer',10,
 A('En eski el',
  F('Bir asırlık bir sihir kitabından. Adam boş elini gösteriyor, ama eline değil **sana** bakıyor. Para numarası parmakla olduğu kadar **gözle** yapılır.','para'),
  T('Öğreneceğin hareketin adı Fransız düşürmesi (**French drop**). Para bir elden ötekine geçmiş gibi görünür; oysa hiç geçmez.',yeni=1,**MOR,a=el(150,140,para=1),b=el(330,140,hal='yumruk'),c=yazi(150,250,'burada',17,K),d=yazi(330,250,'sanılan yer',17,G1))),
 B('adim','Beş hareket',
  T('Büyükçe bir madenî para al: 5 ya da 20 TL. Aynanın karşısında, **çok yavaş**.',**MOR,a=el(240,140,para=1)),
  ZZ('Tut','Parayı sol elinin başparmağı ile orta parmağının ucunda, **yatay** tut. Avuç yukarı, parmaklar hafif kıvrık.',**MOR,a=el(240,140,para=1)),
  ZZ('Yaklaş','Sağ elin sol elin üstüne gelir; başparmağı paranın **altından** geçer. Bir an para sağ elin parmaklarıyla örtülür.',**MOR,a=el(200,140,para=1),b=el(270,130,hal='yumruk')),
  ZZ('Bırak','Sağ el kapanırken sol başparmağını **gevşet**: para sol avucuna düşer. Tutma, fırlatma; yalnız düşsün.',**MOR,a=el(170,150,hal='sakli',para=1),b=el(300,120,hal='yumruk')),
  ZZ('Götür','Sağ elin yumruk hâlinde yana, **yukarı** gider. Gözün onunla gitsin. Sol elin hiçbir şey olmamış gibi iner.',**MOR,a=el(130,190,hal='sakli',t='doğal iner'),b=el(340,90,hal='yumruk',t='gözün burada')),
  ZZ('Bekle','Hemen açma. **Bir nefes** say, üfle, parmakları tek tek aç: boş. O nefes, sol elini unutmaları içindir.',**MOR,a=el(330,120),b=yazi(130,150,'1… 2…',40,K)),giris=1),
 dict(t='hobbakis',h='Gözün nerede?',b='Para gerçekte **sol** elinde kalacak. Her vuruşta nereye bakacağını seç; seyirci seni izliyor.',tur=[
  dict(b='**1.** Parayı gösteriyorsun: “Bir madenî para.” Sol elinde duruyor.',dogru='sol',sol='acik',solp=1,ex='Bu sırada paraya bakmak **doğru**: göstermek istediğin şey o.',no='Para gösterirken başka yere bakmak, ilk şüpheyi doğurur.'),
  dict(b='**2.** Sağ elin parayı **alıyormuş gibi** kapandı. Aslında para sol avucuna düştü.',dogru='sag',sol='sakli',sag='yumruk',ex='Gerçekten alsaydın sağ eline bakardın. **İnandığın** yere bak.',no='Sol eline baktın: herkes “orada bir şey var” dedi.'),
  dict(b='**3.** Sol elini indirmen gerek; para hâlâ orada.',dogru='sag',sol='sakli',sag='yumruk',ex='Gözün sağda kalsın, sol elin kendi başına **insin**. Bakılmayan el yoktur.',no='İnen ele bakarsan inişi olay yaparsın.'),
  dict(b='**4.** Sağ yumruğunu açmadan hemen önce…',dogru='seyirci',sol='sakli',sag='yumruk',ex='Göz göze gel, bir **soru** sor: “Emin misin?” Cevap ararken bakmazlar.',no='Tam bu an onların yüzüne bakılır: merak, orada doğar.'),
  dict(b='**5.** Açıyorsun: boş!',dogru='sag',sol='sakli',sag='acik',ex='**Sen de şaşır**. Sihirbaz şaşırmazsa ortada yalnız bir yöntem kalır.',no='Boş ele bakmayan sihirbaz, dolu elin yerini söyler.')],
  ex='Kural tek cümle: **gizlediğin yere bakma, inandığın yere bak**. Gerçekten alıp yapma ile “sanki” almayı aynanın karşısında sırayla yap; ikisi aynı görünene dek.'),
 tani('Para nerede?',
  q3('Sihir bitti, para hâlâ sol avucunda. **Nasıl** kurtulursun?',dict(**SAH,a=sb(240)),['Cebimden değnek alırken bırakırım','Elimi arkama saklarım','Parayı yere atar, hemen üstüne basarım'],'Sonraki işin gerekçesi, bu işin **temizliğidir**. Değnek, mendil, mum: cebe girmek için bir sebep.',['','Arkaya giden el, bağıran eldir.','Ses çıkar.']),
  q3('Çocuklara yapacaksın. Parayı **nerede** ortaya çıkarmak en iyisi?',dict(**SAH,a=sb(150),b=ob('kisi',330,236,s=1.5,boy='cocuk',c='#c88a20')),['Çocuğun kulağının arkasında','Kendi cebimde','Masanın altında'],'Kayboluş yarım bir öyküdür; **dönüş** tamamlar. Çocuğun kulağı, sahnenin en güzel yeridir. (Küçük çocuklarda parayı geri al: ağza girer.)',['','“Zaten cebindeydi!”','Orada olduğunu zaten düşünüyorlardı.'])),tag='Yap')

# ───────── 10
bardak=D('bardak','Üç bardak, üç kart',10,
 A('Hokka oyunu',
  F('Yaklaşık 1502, Bosch’un çevresinden. Masada **bardak ve top**. Herkes sihirbaza bakıyor; solda gözlüklü adam öndekinin **kesesini** çalıyor. Dikkat yönlendirmenin beş yüz yıllık resmi.','bosch'),
  T('Türkçe **hokkabaz** tam bunu anlatır: Farsça “hokka oynatan”. Romalı Seneca iki bin yıl önce “bardakçıların hilesi hoşuma gider, ama **öğrenince** tadı kaçar” diye yazmıştı.',yeni=1,**SAH,a=ob('hobbardak',240,190,goster=1,top=1))),
 B('adim','Bir önde olmak',
  T('Bardak oyununun kalbi tek cümle: sen her zaman **bir adım öndesin**. Seyirci bir topun peşindeyken sen sıradakini koymuşsundur.',**MOR,a=ob('hobbardak',240,190)),
  ZZ('Gizli dördüncü','Seyirci üç top sayar; aslında **dört** top var. Biri baştan bir bardağın altında.',**MOR,a=ob('hobbardak',240,190,goster=1,top=1)),
  ZZ('Dolu bardağı ortaya','İçinde top olan bardağı **ağzı aşağı**, hızla değil rahatça koy. Top içeride kalır.',**MOR,a=ob('hobbardak',240,190,goster=1,top=1)),
  ZZ('Bir top “geçer”','Üstüne bir top koy, ikinci bir bardağı üstüne geçir, dokun. İkisini **birlikte** kaldır: top masada. Gördükleri, baştan altta olandı.',**MOR,a=ob('hobbardak',240,190,kalk=1,top=1)),
  ZZ('Üstteki artık fazlalık','Kapattığın top şimdi iki bardak arasında **gizli**: bir sonraki geçişin hazır.',**MOR,a=yazi(240,150,'yine bir öndesin',30,Yy)),giris=1),
 A('Sokaktaki kardeşi',
  F('Üç kart, karton kutu, kalabalık. “**Bul karayı, al parayı**.” Burada sihir yok; bu bir **dolandırıcılık**. Farkını bilmek, bu kursun en para eden dersi.','monte')),
 dict(t='hobkara',h='Sokakta beş el',b='Cebinde 100 lira. Kupa kızını izle. İlk el bedava. **Gözüne güven**; istediğin an kalkıp gidebilirsin.',ex='Kartı doğru izlesen de sonunda kaybedersin: atan el iki kart tutar, alttaki yerine **üstteki** kartı bırakır. Kazanan “müşteri”, uyaran “dost”, gözcü: hepsi ekiptir. En iyisi hiç **başlamamak**.'),
 tani('Sahne mi, tuzak mı?',
  q3('Sihirbaz da kandırıyor, bul karayıcı da. **Fark** nerede?',dict(a=rs('bosch',360)),['Sihirbaz kandıracağını baştan söyler','Sihirbazın eli daha hızlıdır','Dolandırıcı kart kullanır'],'Seyirci **razıdır** ve bir şey kaybetmez. Numarayla para, güven ya da sağlık alınıyorsa adı sihir değildir.',['','El aynı el.','İkisi de kullanır.']),
  q3('Yanındaki “köşesi kıvrık, kız o!” diye fısıldıyor. Köşe gerçekten **kıvrık**. Ne düşünürsün?',dict(**YES,a=krl('X X X',240,140,w=90,ara=120)),['Kıvrım başka karta aktarılacak','Büyük şans, çok para koyarım','Adam bana acımış'],'Bu numaranın adı “**kulak**”: bir atışta kızı düzeltip öbürünü kıvırır. Çok parası olana açılan en eski kapı.',['','Tam olarak bunu bekliyorlar.','Ekipte herkesin bir rolü var.'])),tag='Yap')

# ───────── 11
kagit=D('kagit','Kâğıt, makas, lastik',9,
 A('Yarım tur',
  F('Bir şerit al, bir ucunu **yarım tur** çevir, yapıştır. Artık tek yüzü var: kalemi kaldırmadan her yerini boyarsın. Alman matematikçi **Möbius** 1858’de yazdı; 1880’lerde sihir kitaplarına girmişti bile.','mobius'),
  T('Bir gazete sayfasından üç uzun şerit kes: biri **düz**, biri **yarım**, biri **tam tur** çevrilmiş. Uzaktan üçü de aynı halka görünür. Şimdi ortalarından boylu boyunca keseceksin.',yeni=1,**MOR,a=ob('hobserit',90,130,s=.56,bur=0,t='düz'),b=ob('hobserit',240,130,s=.56,bur=1,t='yarım tur'),c=ob('hobserit',390,130,s=.56,bur=2,t='tam tur'))),
 tani('Kesince ne çıkar?',
  q3('**Düz** halkayı ortasından boyunca kesiyorsun.',dict(**MOR,a=ob('hobserit',240,145,bur=0,kes=1)),['İki ayrı halka','Bir uzun halka','İç içe iki halka'],'Beklenen sonuç. Sihirde ilk şerit bu olur: seyirci **kuralı öğrendim** sansın.',['','O sıradaki şerit.','O üçüncü şerit.']),
  q3('**Yarım tur** çevrilmiş halkayı aynı biçimde kesiyorsun.',dict(**MOR,a=ob('hobserit',240,145,bur=1,kes=1)),['Bir uzun halka','İki ayrı halka','İç içe iki halka'],'Tek yüzü ve **tek kenarı** olan şerit ikiye ayrılamaz; iki kat uzun, tek halka çıkar. Kâğıtla dene, inanmak zor.',['','Az önceki kural burada işlemez.','Bir tane daha kaldı.']),
  q3('**Tam tur** çevrilmiş halka?',dict(**MOR,a=ob('hobserit',240,145,bur=2,kes=1)),['İç içe iki halka','İki ayrı halka','Bir uzun halka'],'İkisi zincir gibi **geçmiş** çıkar. Üç seyirciye üç şerit ve üç makas ver: aynı işi yaptılar, üç ayrı sonuç aldılar. Yöntem gözlerinin önündeydi.',['','Uzaktan üçü aynı görünür; sır bu.','O yarım turdu.'])),
 B('adim','Zıplayan lastik',
  T('Cebinde her zaman bir paket lastiği dursun. **On saniyede** öğrenilir, ömür boyu çalışır.',**MOR,a=el(240,140)),
  ZZ('Tak','Lastiği **işaret ve orta** parmağına geçir. Seyirciye avucunun arkasını göster.',**MOR,a=el(240,140),b=ob('halka',257,92,w=17,h=5,c='#c8574a')),
  ZZ('Gizlice ger','Yumruk yaparken öbür elinle lastiği kendine doğru çek ve **dört parmağın ucunu** da içine sok.',**MOR,a=el(240,140,hal='yumruk'),b=ob('halka',214,140,w=26,h=5,c='#c8574a')),
  ZZ('Göster','Dışarıdan bakan lastiği yalnız ilk **iki** parmakta görür.',**MOR,a=el(240,140,hal='yumruk'),b=ob('cizgi',219,124,x2=219,y2=156,c='#c8574a',w=5),c=yazi(360,130,'1 2 | 3 4',24)),
  ZZ('Aç','Parmaklarını birden aç: lastik **yüzük ve serçe** parmağına zıplar. İkinci bir lastiği parmak uçlarına kilit gibi dola, yine geçer.',**MOR,a=el(240,140),b=ob('halka',221,92,w=17,h=5,c='#c8574a')),giris=1),
 fms('Hangi yöntem?','Dört klasik etki. Arkasındaki düşünceyi seç.',[('b','Baştan hazır'),('e','İki tane var'),('d','Doğa kanunu')],
  ('✂️','Kesilen ip tek parça oluyor','e','Kesilen yer, asıl ipe takılmış **kısa bir ilmektir**. Düğüm sanılan parça kayıp gider.','Kesilen gerçekten uzun ip mi?'),
  ('🌀','Aynı kesişten iç içe halkalar çıkıyor','d','**Topoloji**. Kâğıt senin yerine çalışır.','Kim büktü?'),
  ('📰','Yırtılan gazete sayfası bütün açılıyor','e','Arkasına aynı sayfadan bir **ikinci**, katlanmış olarak yapıştırılır.','Aynı sayfadan kaç tane alınabilir?'),
  ('✉️','Zarftaki yazı seçilen kartı biliyor','b','Tahmin doğru değil, **seçim** zorlanmıştı.','Altıncı ders.')),tag='Yap')

# ───────── 12
tahmin=D('tahmin','Zihin okumanın muhasebesi',9,
 A('Bir önde, bu kez kâğıtta',
  T('Üç soru soracaksın, cevapları **duymadan önce** yazdığın üç kâğıtta çıkacak. Sır, bardaklardaki fikir: her kâğıtta bir **önceki** sorunun cevabını yazarsın.',**MOR,a=kt(110,140,'1',90,110,z1=34),b=kt(240,140,'2',90,110,z1=34),c=kt(370,140,'3',90,110,z1=34)),
  T('İlk kâğıda, hiç duymadığın cevabı değil, sonunda **zorlayacağın** şeyi yazarsın: örneğin dokuzuncu kart. Seyirci sıranın kaydığını göremez; çünkü kâğıtları hep **sorudan önce** bardağa atarsın.')),
 B('adim','Üç kâğıt numarası',
  T('Bir bardak, üç küçük kâğıt, bir kalem. Destenin dokuzuncu kartı kupa kızı.',**MOR,a=yazi(130,170,'🥛',70),b=kt(330,140,'üç kâğıt ✏️',150,80,z1=22)),
  ZZ('“Çocukluk arkadaşının adı?”','**Sormadan** yaz ve at. Senin yazdığın: “kupa kızı”. Sonra adı sor: “Defne.”',**MOR,a=kt(150,130,'yazdığın:\nkupa kızı',170,90,'#f2ddd0',z1=18),b=kt(350,130,'duyduğun:\nDefne',150,90,'#dfe8cf',z1=18)),
  ZZ('“Gitmek istediğin şehir?”','Önce yaz: “**Defne**”. At. Sonra sor: “Lizbon.”',**MOR,a=kt(150,130,'yazdığın:\nDefne',170,90,'#f2ddd0',z1=18),b=kt(350,130,'duyduğun:\nLizbon',150,90,'#dfe8cf',z1=18)),
  ZZ('“Bir kart seç”','Yaz: “**Lizbon**”. At. Dokuzuncu kartı zorla: kupa kızı.',**MOR,a=kt(150,130,'yazdığın:\nLizbon',170,90,'#f2ddd0',z1=18),b=kr('HQ',350,135,w=84)),
  ZZ('Bardağı dök','Üçü de içeride. Kâğıtları **kendin** aç ve sırayla koy; başkası açarsa sıra ortaya çıkabilir.',**MOR,a=kt(110,140,'Defne',110,80,z1=18),b=kt(240,140,'Lizbon',110,80,z1=18),c=kt(370,140,'kupa kızı',110,80,z1=18)),giris=1),
 tani('Muhasebe hatası',
  q3('Heyecanlandın, ikinci kâğıda “Lizbon”u yazmak istedin; ama **henüz sormadın**. Ne yazmalısın?',dict(**MOR,a=kt(240,140,'2. kâğıt: ?',200,100,z1=26)),['Az önce duyduğum adı','Aklıma gelen bir şehri','Hiçbir şey, boş atarım'],'Kendine fısılda: “**bir öncekini** yaz.” Numaranın tek ezberi budur.',['','Tutma şansı yüzde bir.','Dökünce boş kâğıt çıkar.']),
  q3('Son soru neden mutlaka **zorlanabilen** bir şey olmalı?',dict(**MOR,a=kr('HQ',240,140,w=100,par=1)),['Cevabını en başta yazdım','Son soruyu kimse dinlemez','Kart sormak daha şık'],'Zincirin ucunu **önceden** bilmen gerek. Zorlayamadığın bir soruyu sona koyarsan ilk kâğıt boşa gider.',['','Tam tersine, en çok onu dinlerler.','Şık, ama nedeni bu değil.'])),
 kk('Okul gecesi','“Gerçekten aklımı okudun mu?”',
  dict(z='Gösteriden sonra',b='Bir kadın kenara çekiyor. Sesi titriyor: “Annem geçen yıl öldü. Ona bir şey **sorabilir** misin?”',a=dict(**ODA,a=kisi(150,240,c='#1d1d22',ceket=1,t='sen'),b=kisi(330,240,kad=1,yuz='uzgun',c='#6a5a7a')),
   o=[['“Hayır. Ben sihirbazım, bu bir oyundu.”','Yüzü düştü; ama doğru olan buydu.'],['“Sana iyi olduğunu söylüyor” derim, teselli olur','Bir cümleyle numara bitti, **aldatma** başladı. Yarın yine gelecek.']]),
  dict(z='Aynı akşam',b='Afişine ne yazarsın?',a=dict(b=kt(330,140,'“Zihin\nokuyucu”',140,100,'#fff',z1=20)),
   o=[['“Akıl oyunları”; sonunda oyun olduğunu söylerim','Houdini de öyle yaptı: ömrünün son yıllarını **sahte medyumları** açığa çıkarmaya verdi.','son','Dürüst yalancı'],['“Gerçek medyum”','Alkış aynı, vicdan başka.','son','Bir çizgi geçildi']]),
  ex='Zihin numaraları, insanların **inanmak istediği** yere dokunur. Bu yüzden en çok onlarda dürüstlük gerekir.'),tag='Yap')

# ───────── 13
okuma=D('okuma','Herkese uyan elbise',8,
 dict(t='hobbarnum',h='Seni okuyayım',b='Üç küçük soru, sonra **sana özel** bir okuma. Dürüstçe puan ver.',ex='Mevsimin, rengin, bakışın hiç kullanılmadı. Psikolog **Forer** 1949’da öğrencilerine böyle tek bir metin dağıttı: ortalama puan beş üzerinden **4,26**.'),
 A('Neden tuttu?',
  F('Bu etkiye sirkçi **P. T. Barnum’un** adı verildi: “herkese göre bir şeyimiz var.” Cümleler iki yanlıdır (**bazen** konuşkan, **bazen** kapalı), övgü içerir ve sen örneği kendi hayatından bulursun.','barnum'),
  T('Fal, burç, “kişilik testi” sonuçları bu dokumayla örülür. Bir okumayı sınamanın yolu: **başkasına** oku. Ona da uyuyorsa sana özel değildir.',yeni=1,**MOR,a=kisi(120,236),b=kisi(240,236,kad=1,c='#8a5a7a'),c=kisi(360,236,c='#4f7a4a'),d=yazi(240,70,'“bazen kararsız olursun”',22,K))),
 B('soru','Soğuk okuma nasıl yapılır?',
  ZZ('Görünenden başla','Yüzük izi, nasır, boya lekesi, telefonun kılıfı. **Gördüğünü** söyleme, sonucunu söyle: “Ellerinle çalışıyorsun.”',**MOR,a=el(170,140),b=yazi(330,150,'👀',70)),
  ZZ('Soruyu cümle gibi söyle','“Suyla ilgili bir şey **var**…” Doğruysa o anlatır; yanlışsa “yakında olacak.” Buna **olta** denir.',**MOR,a=yazi(240,170,'🎣',100)),
  ZZ('Tutanı an, tutmayanı unut','On cümleden üçü tutsa, **üçünü** anlatır. Medyumun başarısı seyircinin hafızasındadır.',**MOR,**{f'k{i}':ob('daire',70+i*38,145,w=14,c=Yy if i in(2,5,8) else '#cfc6da') for i in range(10)}),
  ZZ('Sende ne işe yarar?','Kart numarasında, kartı **bildiğin hâlde** okuyarak bulursun: “Kırmızı… sakin birisin, küçük değil… kız mı?” Yöntem kart, gösteri **insan**.',**YES,a=kr('HQ',240,140,w=110,par=1))),
 tani('Kendini koru',
  q3('Falcı: “Üstünde **nazar** var, ama ücretini verirsen çözerim.” Hangi yöntemi tanıdın?',dict(**ODA,a=yazi(150,170,'🔮',80),b=kisi(330,240,yuz='saskin')),['Korku yaratıp çaresini satmak','Bardaklarda bir önde olmak','Dizili deste kullanmak'],'Önce **sorun** uydurulur, sonra çözümü satılır. Sınaması kolay: “Neyim olduğunu yazıp zarfa koyar mısın? Ben de bir arkadaşımı yollayacağım.”',['','O bir sahne tekniği.','Kart yok.']),
  q3('Arkadaşın burcunun **çok doğru** çıktığını söylüyor. Bozmadan nasıl denersin?',dict(**MOR,a=kisi(150,236),b=yazi(330,160,'♌',80)),['Yanlış burcu okur, puan isterim','Burçlar saçma derim','Kendi burcumu anlatırım'],'Başka burcun metnini onunki diye oku. Yine “tam ben!” derse deney **kendini** anlatır. Sonra birlikte gülün.',['','Haklı olabilirsin, ama kimse böyle ikna olmaz.','Yalnız sohbet uzar.'])),tag='Öğren')

# ───────── 14
sunum=D('sunum','Numara değil, hikâye',9,
 A('Aynı yöntem, iki gösteri',
  T('**Birinci:** “Bir kart seç. Koy. Kesiyorum. Kartın bu.” Seyirci: “Güzelmiş.”',**SAH,a=sb(150),b=kr('D7',320,140,w=80)),
  T('**İkinci:** “Dedem iskambilin **yalan söyleyemeyeceğini** söylerdi. Kartını tut; ben sorayım, sen her soruya ‘hayır’ de. Kart senin yerine cevap verecek.” Yöntem aynı: anahtar kart.',**SAH,a=sb(150),b=kisi(330,236),c=ob('balon',330,100,t='hayır!')),
  T('Fark: bir **karakter**, bir **soru**, bir **bedel**. Seyirci artık kartı değil, yalanının yakalanıp yakalanmayacağını merak ediyor.')),
 B('adim','Beş vuruşluk iskelet',
  T('Her numara, en kısası bile, bu beş vuruşla anlatılır.',**MOR,**{f'k{i}':ob('daire',80+i*80,145,w=22,c='#8a6ab0',t=str(i+1)) for i in range(5)}),
  ZZ('Kanca','İlk cümle bir **merak** olsun: “Bu parayı üç kez kaybettim.” Kendini tanıtma, özür dileme.',**MOR,a=yazi(240,170,'🪝',90)),
  ZZ('Kural','Ne olduğunu **anlasınlar**. Anlaşılmayan mucize mucize değildir. “Üç bardak, bir top.”',**MOR,a=ob('hobbardak',240,190)),
  ZZ('Gerilim','Bir engel koy: “Sen kes.” “Gözünü kapat.” **Zorlaştıkça** değeri artar.',**MOR,a=cb(120,40,'','',c='#8a6ab0'),b=cb(240,95,'','',c='#8a6ab0'),c=cb(360,160,'','',c='#8a6ab0')),
  ZZ('Durak','Sonuçtan önce **sus**. İki saniye. En pahalı an budur, acemi en çok bunu harcar.',**SAH,a=sb(240),b=yz(240,70,'…',50)),
  ZZ('An ve iniş','Göster, **sen de** bak, gülümse, bir adım geri at: alkış yeri. Hemen toplanmaya başlama.',**SAH,a=sb(240,el=1),b=yz(240,60,'✦',40)),giris=1),
 soh('Masada bir bozguncu','Tolga, seyirci','Doğum günü. Kart numaranın ortasında Tolga araya giriyor. Sen sihirbazsın.',
  ['Ben bunu biliyorum! Destede numara var.',['Hayır, yok, sen sus.','Masada bir **düello** başladı; artık herkes Tolga’yı izliyor.',0],['Güzel göz! O zaman kartları sen karıştır.','Enerjisini **iş** yaptın. Artık yardımcın.',1]],
  ['Karıştırdım. Hadi bakalım şimdi.',['Artık yapamam, bozdun.','Planın olduğunu söyledin.',0],['Mükemmel. Kimse karıştırmadı diyemez. Bir de sayı söyle: ondan büyük, yirmiden küçük.','Dizili gitti, **dokuzuncu kart** geldi: dokuzuncuya göz atman yeterdi.',1]],
  ['On altı. Ama yine de nasıl yaptığını anlayacağım.',['Anlarsan bana da anlat!','Güldüler. **Sen küçülmedin**, o büyüdü; gösteri sürüyor.',1],['Anlayamazsın, sıradan biri için zor.','Kahkaha gitti, tatsızlık kaldı.',0]]),
 tani('Söz ve sessizlik',
  q3('Para kaybolurken ne **demezsin**?',dict(**SAH,a=sb(240)),['“Parayı sağ elime alıyorum”','“Bunu dedem öğretti”','“Soğuk mu geldi sana da?”'],'Gördüklerini **anlatma**: “alıyorum” dersen “alıyor mu?” diye düşünürler. Söz hareketin üstünü değil, **yanını** doldurur.',['','Bir karakter kuruyor.','Dikkati bedene çekti, güzel.']),
  q3('Numara bitti, kimse alkışlamıyor; **bitip bitmediğini** anlamadılar. Neyi unuttun?',dict(**SAH,a=sb(170),b=ob('kalabalik',360,236,n=5,w=20)),['Durup bir adım geri çekilmeyi','Daha yüksek sesle konuşmayı','Bir numara daha yapmayı'],'Beden nokta koyar: eller açılır, omuz iner, göz **kalkar**. Yarım saniyelik kıpırtısızlık “bitti” demektir.',['','Ses değil, işaret eksik.','Biteni bitirmeden yenisi başlamaz.'])),tag='Öğren')

# ───────── 15
aci=D('aci','Oturduğun yer sırdır',7,
 A('Her numaranın kör açısı',
  T('Aynada kusursuz. Ama masada, yanda oturan kuzen avucunun **içini** görüyor. Her gizleme yalnız belli yönlerden gizlidir: buna **açı** denir.',**MOR,a=el(150,140,hal='sakli',para=1),b=yazi(330,120,'👁️',60),c=ob('ok',300,130,x2=200,y2=150,w=4)),
  T('İki çözüm var. Biri **bedenini** çevirmek, öbürü seyirciyi yerleştirmek: “Şöyle öne gelin, rahat görün.” Kibarlık gibi durur; aslında **hazırlıktır**.')),
 dict(t='hobaci',h='Kimse görmesin',tur=[
  dict(ki=[-40,-10,20,72],b='Yukarıdan bakıyorsun. Para **sağ avucunda** saklı; kızıl alandan bakan görür. Bedenini çevir.',ex='Birkaç derece yetti. Gösteriye başlamadan masada **en uçtaki** iki kişiyi bul; açını onlara göre kur.'),
  dict(ki=[-30,20,95,-175],b='Bu kez biri yanında, biri **arkanda**. Tek bir açı kurtarıyor.',ex='Arkanda biri varsa çoğu para numarası **yapılmaz**. O masada kendiliğinden çalışan kartlara geç: onların kötü açısı yoktur.')]),
 fms('Bu masada olur mu?','Çevren kapalı: önünde, yanında, arkanda seyirci var.',[('o','Güvenli'),('t','Tehlikeli')],
  ('🃏','Yirmi yedi kartlık sütunlar','o','Sır ellerinde değil, **toplama sırasında**.','Ne gizliyorsun?'),
  ('🪙','Parayı avuçta saklamak','t','Arkadan bakan için para **apaçık**.','Avucunun arkasında kim var?'),
  ('✉️','Dokuzuncu kart ve zarf','o','Hazırlık gösteriden **önce** bitti.','Gizli bir hareket var mı?'),
  ('🎩','Şapkadan yüklenen eşya','t','Yükleme bir anlığına **yandan** görünür.','Eşya nereden geliyor?'),
  ('✂️','Üç gazete şeridi','o','Bükümü göstersen bile kimse **sonucu** bilmez.','Kâğıt ne saklar?')),
 tani('Işık ve mesafe',
  q3('Arkanda büyük bir **pencere** var. Ne olur?',dict(zf=ob('fon',240,145,z=-9,c='#cfe2ee'),a=kt(240,110,'',260,150,'#fffbe6'),b=sb(240)),['Yüzüm kararır, ellerim siluet olur','Işık arkadan gelince daha büyülü görünürüm','Hiçbir şey değişmez'],'Işık **senin yüzüne** gelsin. Göz kamaşırsa ellere daha çok bakarlar; parmak araları da ışık sızdırır.',['','Fotoğrafta belki; masada değil.','Seyircinin göz bebeği söyler.']),
  q3('Telefonla **çekmek** istiyorlar. Kamera insandan nasıl ayrılır?',dict(**MOR,a=yazi(240,175,'📱',100)),['Bakışımı izlemez, geri sarılır','İnsandan çok daha az ayrıntı görür','Renkleri göremez'],'Kamerada **bakış** yönlendirmesi çalışmaz. Çekilecekse kendiliğinden çalışan bir numara seç; ya da “bunu yalnız siz görün” de.',['','Tam tersi, daha çok.','Görür.'])),tag='Yap')

# ───────── 16
hata=D('hata','Batınca ne yapmalı?',8,
 A('Seyirci planı bilmiyor',
  T('Bir numara yarıda bozulduğunda bunu **bilen tek kişi** sensin. Yüzün söylemezse kimse öğrenmez. Üstelik sonucu baştan söylemediysen, hâlâ her sonuç mümkündür.',**SAH,a=sb(240,yuz='duz'),b=yz(240,70,'?',50)),
  T('Bu yüzden ustalar tek yol değil, **çıkışlar** bilir: A tutmazsa B, o da tutmazsa C. Seyirciye hepsi “zaten böyle olacaktı” gibi görünür.',yeni=1,**MOR,a=kt(80,145,'seçim',110,64,z1=18),b=ob('ok',140,130,x2=240,y2=80,w=4),c=ob('ok',140,145,x2=240,y2=145,w=4),d=ob('ok',140,160,x2=240,y2=210,w=4),e=kt(320,75,'A: doğru kart',150,46,'#dfe8cf',z1=16),f=kt(320,145,'B: “ters çevir”',150,46,'#fff1cc',z1=16),g=kt(320,215,'C: yeni numara',150,46,'#f2ddd0',z1=16))),
 kk('On kişinin önünde','Kart yanlış çıktı',
  dict(z='Kartı açtın',b='“Kartın bu!” **Karo dokuz**. Seyirci başını sallıyor: “Hayır.”',a=dict(**YES,a=kr('D9',240,135,w=110)),
   o=[['“Tüh, olmadı” derim','On kişi senin için üzüldü. Sihir bitti, şefkat başladı.'],['“Elbette değil. Bu kart bize sayıyı söylüyor: dokuz.”','Durdun, gülümsedin. Hâlâ masadasın; şimdi dokuz kart sayıyorsun.']]),
  dict(z='On saniye sonra',b='Anahtarını hatırladın: gerçek kart destenin **üstünden dördüncü**.',a=dict(a=krl('X X X X X X',240,135,w=70)),
   o=[['“Dokuz… karoda kaç köşe var? Dört. Dördüncü kart.”','Uydurdun ve alkış, planlı olandan **büyük** oldu.','son','Hata, numaraya dönüştü'],['Desteyi karıştırıp baştan başlarım','Kartı da kaybettin.','son','İkinci batış']]),
  ex='Bu kaçışın adı “**yanlış kart, doğru iş**”. Bazı sihirbazlar bilerek yanlış kartla başlar: seyirci seni bir an için **yener**, sonra düşüş büyür.'),
 B('kartlar','Dört can simidi',
  ZZ('Adlandırma','Ne olacağını önceden **söylememek**, en ucuz sigortadır.',i='1',**MOR,a=yazi(240,170,'🤐',100)),
  ZZ('“Kartının adını söyle”','Kartı bilmiyorsan sonunda sor, desteyi çevirip ara: bulunca **yer değiştirme** numarasına bağla.',i='2',**YES,a=krl('X X X X',240,140,w=80)),
  ZZ('Komik düşüş','Para yere düştü: “Ağırlaşmış.” Güldürdüğün an **onardığın** andır.',i='3',**SAH,a=sb(170),b=ob('para',330,236,n=1)),
  ZZ('Kusursuz son','Elinde her zaman **hiç bozulmayan** bir numara dursun: zarf ve dokuzuncu kart. Ne olursa olsun onunla bitir.',i='4',**YES,a=kr('HQ',240,140,w=110,par=1))),
 tani('Ertesi sabah',
  q3('Gösteri kötü geçti. **İlk** ne yaparsın?',dict(**ODA,a=kisi(150,240,yuz='uzgun'),b=ob('belge',330,140,w=140,h=170,t='notlar',z1=18)),['Aynı gece üç satır not alırım','Sihri bırakırım','Bütün numaraları değiştiririm'],'Ne bozuldu, **ne zaman**, yüzler neredeydi? Çoğu batış elden değil, tempodan. Bir şeyi değiştir, aynı numarayı üç kişiye daha yap.',['','Batmadan usta olan yok.','Bir sorun için hepsini atma.']),
  q3('Biri sırrı **bağırdı**: “Altta kart vardı!” Haklı.',dict(**SAH,a=sb(150),b=kisi(330,236),c=ob('balon',330,100,t='altta!')),['“Seni işe alalım” der, devam ederim','İnkâr eder, tartışırım','Yüzüm kızarır, toplarım'],'Kabul de etme, inkâr da. **Gül**, bir sonraki numaraya geç; o numaranın yöntemi başkaysa az önceki de sorgulanmaz.',['','Tartışma, suçu doğrular.','Bir ses, bütün gösteri değildir.'])),tag='Öğren')

# ───────── 17
program=D('program','On dakikalık gösteri',9,
 A('Üç numara, bir yay',
  T('Yirmi numara bilen değil, **üç** numarayı kusursuz yapan sihirbazdır. On dakika için üç yeter: bir açılış, bir orta, bir final.',**SAH,a=yz(150,150,'1',60),b=yz(240,150,'2',60),c=yz(330,150,'3',60)),
  T('**Açılış** kısa ve gözle görülür: “bu kişi işini biliyor.” **Orta** seyirciyle oynanır. **Final** en olanaksız olanıdır; ondan sonra selam verilir, başka numara değil.',yeni=1,**MOR,a=cb(110,90,'açılış','',c='#8a6ab0'),b=cb(240,65,'orta','',c='#8a6ab0'),c=cb(370,165,'final','',c='#8a6ab0'))),
 dict(t='hobset',h='Programını kur',b='Yedi numaradan üçünü seç; **dokunma sırası** program sırasıdır. Süre, tür, etki ve hazırlığa bak.',ex='Kaybolan para, dizili deste, zarf: tek çözüm bu değil, **24** iyi program var. Aynı üçünü on kez yap, sonra birini değiştir.'),
 B('kartlar','Kime oynuyorsun?',
  ZZ('Çocuklar','Kısa, renkli, **onlar yapsın**: değneği çocuk tutsun, sen beceremez gibi yap. Kart onlara soyuttur.',i='4–8 yaş',**SAH,a=ob('kisi',150,236,s=1.5,boy='cocuk',c='#c88a20'),b=ob('kisi',240,236,s=1.5,boy='cocuk',c='#4f7a4a'),c=ob('kisi',330,236,s=1.5,boy='cocuk',c='#c8574a')),
  ZZ('Aile masası','Zihin numaraları ve **kişisel** eşya: dayının yüzüğü, babaannenin parası.',i='6 kişi',**ODA,a=kisi(120,240),b=kisi(240,240,kad=1,c='#7a5a7a'),c=kisi(360,240,sac='#d8d8dc')),
  ZZ('Kalabalık','On kişiden sonra kart **görünmez**. Büyük hareket, gazete, ip; kart kullanacaksan seçen kişi yüksek sesle söylesin.',i='30 kişi',**SAH,a=ob('kalabalik',240,236,n=18,w=20)),
  ZZ('Bir kişi','Kafede, sırada. Lastik ve para. En çok **bunu** yapacaksın.',i='cep',**MOR,a=el(240,140,para=1))),
 tani('Son hazırlık',
  q3('Yarın gösteri var, bugün **çok güçlü** yeni bir numara öğrendin. Eklersin, değil mi?',dict(**ODA,a=kisi(240,240)),['Hayır, bir ay sonra','Evet, finale koyarım','Evet, açılışa koyarım'],'Yeni numara önce **bir** kişiye, sonra beş kişiye yapılır. Heyecan altında el ancak **eski** bildiğini yapar.',['','Final en sağlamının yeri.','İlk izlenimi riske atarsın.']),
  q3('Zarf numarasında yazdığın kart **kupa kızı**. Dizili deste de programda. Ne çakışır?',dict(**YES,a=kr('HQ',170,140,w=90),b=krl('CA H4 S7',340,140,w=60)),['Dokuzuncu sıradaki kart dizide başka','İkisi de çok uzun','Zarf desteye sığmaz'],'Diziyi **kurarken** dokuzuncu kartın ne olduğuna bak ve zarfa onu yaz: sinek asla başlarsan 9. kart **sinek kızdır**. İki numara, tek hazırlık.',['','Süreleri iki üç dakika.','Zarfa kâğıt giriyor.'])),tag='Yap')

# ───────── 18
tarih=D('tarih','Beş yüz yıllık kulis',9,
 B('zaman','Kısa bir geçit',
  F('Cadı avları sürerken İngiliz toprak sahibi **Reginald Scot**, hokkabaz numaralarını açıklayan bu kitabı yazdı: “Bunlar büyü değil, el işi; insanları **yakmayın**.” İlk sihir kitaplarından biri, can kurtarmak içindi.','scot','1584'),
  F('Macar mucit Kempelen’in **“Türk”ü**: sarıklı bir kukla satranç oynuyor, Napolyon’u bile yeniyordu. Çizer bir insanın saklandığını sezdi ama yerini yanlış tahmin etti; içinde gerçekten **bir usta** vardı.','turk','1770'),
  F('Saatçi **Robert-Houdin**, cübbeyi ve külahı attı, davetli gibi **frakla** çıktı. Bugünkü sihirbaz görüntüsü ondan. Ehrich Weiss adlı bir çocuk ona hayran kalıp kendine **Houdini** adını seçti.','roberth','1845'),
  F('**Houdini**: kelepçe, su dolu dolap, zincir. Kaçış numarasını sinema gibi pazarladı. Annesinin ölümünden sonra ruh çağıranlara gitti, hepsinde **kendi mesleğinin** hilelerini tanıdı ve peşlerine düştü.','houdini','1926'),
  F('Bursa doğumlu **Zati Sungur**, Berlin’in Wintergarten sahnesinde ünlendi, 1936’da İstanbul’a döndü. Türkiye’de birkaç kuşak sihri onun gösterilerinde gördü.','zati','1936')),
 A('Direklerarası’ndan bugüne',
  T('Osmanlı şenliklerinde ve ramazan gecelerinde **hokkabaz**, yanında alık yardımcısı “**yardak**” ile çıkardı. Numara kadar atışmaları da izlenirdi: dikkat yönlendirmenin en eğlenceli hâli.',**SAH,a=dict(kisi(170,236,sapka='sarik',sc='#e8dcc0',c='#8a4a2c',biyik=1,yuz='duz'),t='hokkabaz',tc=W),b=dict(kisi(310,236,sapka='fes',c='#4f7a4a',yuz='saskin'),t='yardak',tc=W)),
  T('**Sır**, bu işin parasıdır. Eski bir ortak numarayı öğrenmek serbest; yaşayan bir sihirbazın **kendi icadını** izinsiz yapmak ya da internette açıklamak ise ayıp sayılır. Bu kurstakiler eski, **ortak** klasikler.')),
 fms('Kim, ne yaptı?','İsmi izinden tanı.',[('s','Scot'),('r','Robert-Houdin'),('h','Houdini'),('z','Zati Sungur')],
  ('🤵','Sihirbaza frak giydirdi','r','“Sihirbaz rolü oynayan bir **oyuncu**.”','Saatçiydi.'),
  ('🔥','Hokkabazların cadı olmadığını yazdı','s','1584, bir **savunma** kitabı.','Cadı avı çağı.'),
  ('⛓️','Sahte medyumların peşine düştü','h','Kılık değiştirip seanslarına girerdi.','Kaçış ustası.'),
  ('🇹🇷','Wintergarten’dan İstanbul’a döndü','z','1898–1984.','Bursa doğumlu.')),
 tani('Neden hâlâ?',
  q3('İnternette her numaranın açıklaması var. Sihir neden **ölmedi**?',dict(**SAH,a=sb(240),b=yz(240,70,'▶',44)),['Bilmek ile yaşamak ayrı şey','Videoların çoğu yanlış','Yeni numara çıkmıyor'],'Yöntemi okuyan “ha” der ve **unutur**. Yanı başında, kendi parasıyla olan biten ise anlatılır. Yöntem ucuzladı, **an** pahalandı.',['','Çoğu doğru.','Her yıl çıkıyor.'])
  ,q3('Bir film “sihirbazın sırrı: ikiz kardeşi” diyor. Gerçekte de sık mı?',dict(**SAH,a=sb(170),b=sb(310)),['Evet: “iki tane var” en eski fikir','Hayır, hiç kullanılmadı','Yalnız filmlerde olur'],'İki top, iki kart, iki ip, iki **insan**. On birinci derste gazetenin arkasına yapıştırdığın sayfanın aynısı.',['','Pek çok ünlü ışınlanma öyle.','Filmin ilham aldığı gerçek.'])),tag='Öğren')

# ───────── 19
sinav=D('sinav','Perde açılıyor',10,
 dict(t='hobsutun',h='Final provası',tur=[
  dict(n=9,b='Seyirci “**9**” dedi. Kartı oraya getir, çünkü dokuzuncu kartın ne işe yaradığını **sen biliyorsun**.',ex='8 = 0×9 + 2×3 + 2: **alt, alt, üst**. Şimdi seyircinin aklındaki kart destenin dokuzuncusu: sayı seçtir, rakamları topla… İki numarayı **birbirine bağladın**.')]),
 dict(t='hobdizi',h='İki saniyede',tur=[
  dict(k='C9',b='Alttaki **sinek dokuz**.',ex='Kupa kızı. İstersen zarfta bu yazsın.'),
  dict(k='DQ',b='Alttaki **karo kız**.',ex='12 + 3 = 15, eksi 13 = iki; karodan sonra **sinek**.')]),
 fms('Hangi derste?','Sahnede başına gelen, hangi araçla çözülür?',[('b','Bakış'),('a','Açı'),('c','Çıkış yolu'),('d','Duraklama')],
  ('👀','Herkes sol eline bakıyor, para orada','b','Sen baktığın için. **İnandığın** ele bak.','Kim çevirdi feneri?'),
  ('🪑','Yandaki sandalyeye biri oturdu','a','Bedenini çevir ya da numarayı **değiştir**.','Avucunun arkası.'),
  ('🃏','“Kartım bu değil”','c','“Elbette değil.” Yol B.','Plan kimin aklında?'),
  ('🤷','Sonuç çıktı, kimse fark etmedi','d','Sonuçtan önce **iki saniye** sus.','Beş vuruşun dördüncüsü.')),
 tani('İlk seyircin',
  q3('Bu akşam ilk kez yapacaksın. **Hangi** numara?',dict(**YES,a=kr('HQ',170,140,w=90,par=1),b=kt(330,140,'zarf',120,80,'#efe0c0',z1=22)),['Dokuzuncu kart ve zarf','Para düşürme','Bardaklar ve toplar'],'Kendiliğinden çalışıyor, kötü açısı yok, hazırlığı önceden bitiyor. Elin titrese de **çalışır**. Para bir hafta ayna ister.',['','Güzel hedef, ilk gece için riskli.','Bir ay sonra.']),
  q3('Bitirdin; annen gözleri parlayarak bakıyor: “**Nasıl oldu bu?**” Ne hissedersin, ne dersin?',dict(**ODA,a=kisi(150,240,c='#1d1d22',ceket=1,t='sen'),b=kisi(330,240,kad=1,yuz='saskin',c='#7a5a7a',t='annen')),['Gülümser, “ben de merak ediyorum” derim','“Çok basitti” der, anlatırım','Desteyi hızla saklarım'],'Birinci dersteki şaşkınlığı şimdi **sen verdin**. O yüzü sakla; sihirbazın kazancı odur. Yarın üç kişiye daha.',['','O parıltı bir saniyede söner.','Suçlu gibi kaçma; hâlâ sahnedesin.'])),tag='Yap')

ID='sihirbazlik'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Sihirbazlık',sub='',cat='hobi',icon='🎩',theme='mor',hero='sihir',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Akıl','Önce şaşır, sonra dikkatin nasıl çalıştığını gör.',[sasir,dikkat,kural]),
 ('Bölüm 2: Kendiliğinden çalışanlar','Kart ve sayı: matematik senin yerine yapar.',[sutun,anahtar,zorla,dizili,sayi]),
 ('Bölüm 3: Eller','Para, bardak, kâğıt, lastik.',[para,bardak,kagit]),
 ('Bölüm 4: Zihin okumak','Tahmin, soğuk okuma ve dürüstlük.',[tahmin,okuma]),
 ('Bölüm 5: Sahne','Hikâye, açı, hata, program.',[sunum,aci,hata,program]),
 ('Bölüm 6: Perde','Ustalar ve ilk gösterin.',[tarih,sinav])],
 sub='Önce sayfa sana numara yapsın, sonra sırrını öğren. 27 kartı istenen sıraya getir, anahtar kartla bul, akıldaki sayıyı oku, bakışınla para sakla, bul karayıda neden kaybettiğini gör, on dakikalık programını kur.',
 review=[dict(k='Etki ve yöntem',v='Seyircinin yaşadığı ile gerçekte olan. İkisini uzak tut.'),dict(k='Üç kural',v='Önceden söyleme, tekrarlama, anlatma.'),dict(k='27 kart',v='Sıra = 1 + ilk×1 + ikinci×3 + üçüncü×9 (üst 0, orta 1, alt 2).'),dict(k='Anahtar kart',v='Seyircinin kartını değil komşusunu bilirsin; kesmek sırayı bozmaz.'),dict(k='Zorlama',v='Özgür görünen seçimin tek sonucu olması.'),dict(k='Dokuzuncu kart',v='10–19 arası say, rakam toplamı kadar geri al: hep dokuzuncu.'),dict(k='Dizili deste',v='Sinek, kupa, maça, karo; sayı her kartta üç artar.'),dict(k='Bakış kuralı',v='Gizlediğin yere değil, inandığın yere bak.'),dict(k='Bir önde olmak',v='Seyirci bir topun peşindeyken sıradaki hazırdır.'),dict(k='Bul karayı',v='Sihir değil dolandırıcılık: doğru izlesen de atışta değişir.'),dict(k='Barnum etkisi',v='Herkese uyan sözleri kendine özel sanmak.'),dict(k='Beş vuruş',v='Kanca, kural, gerilim, durak, an.'),dict(k='Çıkış yolu',v='Planı yalnız sen bilirsin; A olmazsa B.'),dict(k='Hokkabaz',v='Farsça “hokka oynatan”: bardak ve top ustası.')])
