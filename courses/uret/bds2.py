"""Birinci Dünya Savaşı ve Çanakkale, ikinci yarı."""
from bds1 import *
GH=lambda **k:gh('yarimada',**k)
AR=lambda **k:gh('ariburnu',**k)
N=lambda *a,**k:nk('yarimada',*a,**k)
NA=lambda *a,**k:nk('ariburnu',*a,**k)
KZ=lambda **k:gh('kuzey',**k)
NK=lambda *a,**k:nk('kuzey',*a,**k)
MVI='#2f5a8a'

# ───────── 8 · 25 Nisan
cikarma=D('cikarma','25 Nisan, şafak',13,
 A('Denizden olmadı, karadan',
  T('Beş hafta sonra İtilaf 75 bin askerle geri geldi: İngiliz, Fransız, Hint; ve Mısır’da eğitim gören **Anzaklar**, yani Avustralya ve Yeni Zelanda kolordusu. Hedef: tepeleri alıp tabyaları **arkadan** susturmak.',**GH(**N('seddul','Seddülbahir',62,8),**N('ari','Arıburnu',-44,-6),**N('conk','Conkbayırı',46,-10),**N('alci','Alçıtepe',42,-8),**N('kilit','Kilitbahir',36,-12),o1=yl('yarimada',(40.02,26.13),'seddul',c=MVI),o2=yl('yarimada',(40.235,26.19),'ari',c=MVI))),
  F('Savunan 5. Ordu’nun başında bir Alman var: **Liman von Sanders**. Kıyıda ince bir perde bıraktı, asıl gücü **geride** tuttu. En çok kuzeydeki Bolayır’dan korkuyordu; yanıldı.','liman')),
 dict(t='dokun',h='Nereye çıkarlar?',a=GH(),
  yer=dict(ari=[*PG('yarimada',*GY['ari']),'Arıburnu'],kaba=[*PG('yarimada',*GY['kaba']),'Kabatepe düzlüğü'],seddul=[*PG('yarimada',*GY['seddul']),'Seddülbahir'],conk=[*PG('yarimada',*GY['conk']),'Conkbayırı'],alci=[*PG('yarimada',*GY['alci']),'Alçıtepe'],suvla=[*PG('yarimada',*GY['suvla']),'Suvla']),d=[
  dict(b='İngilizler için: gemi topları **üç yandan** vurabilsin. Yarımadanın neresi?',hedef='seddul',ok='**Seddülbahir**, burun ucu. Beş küçük kumsal. Karşılarında Ertuğrul Koyu’nda birkaç bölük var.',yan=dict(kaba='Orada yalnız batıdan vurabilir.')),
  dict(b='Anzaklar düz kumsala çıkıp yarımadayı **enine kesecekti**. Haritada batı kıyısındaki en alçak geçit nerede?',hedef='kaba',ok='**Kabatepe’nin** düzlüğü. Ama karanlıkta kayıklar iki kilometre **kuzeye**, uçurumların dibine, Arıburnu’na vardı. Neden, hâlâ tartışılıyor: akıntı, hata ya da son dakika kararı.',yan=dict(suvla='Orası da düz; ama hedefe uzak. Ağustosta deneyecekler.',ari='Oraya çıktılar ama istedikleri yer değildi.')),
  dict(b='Kuzeydeki sıranın en yüksek yerlerinden biri. Buradan **Boğaz görünür**. Kim tutarsa o kazanır.',hedef='conk',ok='**Conkbayırı**, 260 metre. Kıyıdan üç kilometre, ama dik ve dere yarıklı. O sabah ikisi de oraya koştu.',yan=dict(alci='O da önemli, güneyin anahtarı. Ama Arıburnu’na çıkanın hedefi değil.'))],
  ex='İlk günün hedefleri Alçıtepe ile Conkbayırı’ydı. İtilaf sekiz buçuk ayda **ikisine de** ulaşamadı.'),
 B('zaman','Conkbayırı’na yarış',
  ZZ('04.30','İlk bin beş yüz Anzak karaya atlıyor. Kıyıdaki bir bölük, 200 kadar er, ateş ediyor ve tepelere çekiliyor. Güneş doğarken öncüler iki kilometre içeride.',**AR(**NA('ari','Arıburnu',-48,-4),**NA('conk','Conkbayırı',52,-6),**NA('kanli','Kanlısırt',46,10),o1=yl('ariburnu',(40.236,26.262),(40.238,26.295),c=MVI))),
  ZZ('08.00','Bigalı’daki yedek tümenin komutanı **Yarbay Mustafa Kemal**. Kendisinden bir tabur istendi. Haritaya baktı: mesele Conkbayırı. Emir beklemeden bütün **57. Alay’ı** ve bir bataryayı alıp yola çıktı.',**AR(**NA('ari','Arıburnu',-48,-4),**NA('conk','Conkbayırı',-60,-6),**NA('kanli','Kanlısırt',46,10),o1=yl('ariburnu',(40.236,26.262),(40.238,26.295),c=MVI)),o2=yl('ariburnu',(40.253,26.345),(40.2525,26.312),c='#a3231b')),
  ZZ('09.30','Tepede geri çekilen erlere rastladı. “Neden kaçıyorsunuz?” “Efendim, düşman… cephanemiz bitti.” “Cephane yoksa süngünüz var” dedi, **yere yatırdı**. Karşıdakiler de yattı. “Kazandığımız an bu andır” diye yazacak.',**AR(**NA('ari','Arıburnu',-48,-4),**NA('conk','Conkbayırı',-60,-6),**NA('kanli','Kanlısırt',46,10),o1=yl('ariburnu',(40.238,26.285),(40.247,26.303),c=MVI))),
  ZZ('10.00','57. Alay geldi. Emri sonradan anlatılır: “Size taarruzu emretmiyorum, **ölmeyi emrediyorum**.” Alay gün boyu saldırdı; komutanı dâhil büyük bölümü sonraki aylarda öldü. Akşam Anzaklar kıyıdaki dar şeride sıkışmıştı.',**AR(**NA('ari','Arıburnu',-48,-4),**NA('conk','Conkbayırı',60,-6),**NA('kanli','Kanlısırt',46,10)),o3=yl('ariburnu',(40.251,26.306),(40.240,26.292),c='#a3231b',w=7),**NA('alay','57. Alay',46,12))),
 A('Güney ucu',
  F('Ertuğrul Koyu. **River Clyde** adlı kömür gemisi, içinde iki bin askerle bilerek karaya oturtuldu; yanlarına kapılar açılmıştı. Kapıdan çıkan vuruldu: denizin elli metre açığa kadar kızardığını bir pilot yazdı.','clyde'),
  T('Karşıda Ezineli **Yahya Çavuş** ve altmış üç eri. Subayları ölünce komutayı aldı; bir gün boyunca bin kişilik dalgaları kıyıda tuttu. Adı mezar taşında, koyun üstünde.',yeni=1,**KIR,a=fes(150,236,sapka='migfer'),b=yazi(330,140,'63 kişi',34,K)))
 ,tani('Şafaktan sonra',
  q3('Mustafa Kemal, komutanından izin almadan bütün alayı götürdü. **Yanılsaydı?** Asıl çıkarma Bolayır’da olsaydı?',dict(**AR(**NA('conk','Conkbayırı',52,-6))),['Mahkemeye çıkabilirdi','Hiçbir şey olmazdı, emir gelirdi','Liman von Sanders teşekkür ederdi'],'Tek yedek yanlış yerde kalırdı. Riski **biliyordu**; o yüzden aynı anda rapor da yolladı. Kararı doğru yapan şans değil, haritayı daha önce karış karış gezmiş olmasıydı.',['','Tümen, ordunun tek yakın yedeğiydi.','Sanders o sabah Bolayır’da bekliyordu.']),
  q3('Anzaklar ilk akşam geri çekilmek için izin istedi. Cevap: “**Kazın, kazın, kazın.**” Bunun anlamı neydi?',dict(**AR(**NA('ari','Arıburnu',-48,-4)),y=yazi(330,250,'2 km genişlik, 1 km derinlik',17,G1)),['Siper savaşı buraya da geldi','Tepenin altında maden arıyorlardı','Ertesi gün gideceklerdi'],'Siperden kaçmak için gelmişlerdi; **aynı siperi** bir uçurumun kenarına kazdılar. Sekiz ay orada kaldılar.',['','“Diggers” adı Avustralya askerine burada yapıştı.','Tekneler yetmezdi; gidemezlerdi.'])),tag='Yap')

# ───────── 9 · yaz
yaz_=D('yaz','Sekiz metre',10,
 A('Bombasırtı',
  F('Yaz boyunca siperler o kadar yakındı ki konuşmalar duyuluyordu: bazı yerde **sekiz metre**. El bombası düşünce kapıp geri atıyorlardı. Konserve ve sigara değiş tokuşu yapılan anlar da oldu.','grup'),
  T('Sıcak 40 derece, su **günde iki litre**, çoğu Mısır’dan gemiyle. Ölüler iki siper arasında kalmış. Sinekler: “Reçelli ekmeği ağzına sinek yemeden götüremezsin.” Dizanteri iki tarafta da kurşun kadar öldürdü.',yeni=1,**KIR,a=er(130,236,yuz='uzgun'),b=ob('kutu',300,215,w=60,h=60,t='2 L',c='#7fb0cc',z1=24),c=ob('daire',400,60,w=30,c='#f2b13c'))),
 karar('24 Mayıs, dokuz saat',
  dict(z='Şafak, Arıburnu',b='Beş gün önceki saldırıdan üç bin Osmanlı askerinin cesedi iki siper arasında. Koku dayanılmaz, salgın yakın. Karşıdan **beyaz bir bez** sallanıyor. Sen nöbetçi subaysın.',a=dict(**KIR,a=fes(110,236,sapka='migfer',t='sen'),b=ob('cizgi',380,236,x2=380,y2=150,c='#5a4630',w=4),c=ob('kutu',405,160,w=46,h=30,t='',c='#ffffff')),
   o=[['Ateşi kestirir, bir subay yollarım','İki tarafın kurmayları görüştü: **dokuz saat** ateşkes. Ortaya beyaz bayraklarla bir çizgi çekildi.'],['Hiledir, ateş açarım','Hileye karşı kural vardı: beyaz bez kutsaldır. Ateş açan, kendi ölülerini de **gömemez**.']]),
  dict(z='16.00',b='Askerler yan yana mezar kazdı. Karşıdaki er sana bir tütün tabakası uzatıyor. Yarım saat sonra süre bitiyor.',a=dict(b=er(330,236),c=ob('kutu',290,190,w=26,h=16,t='',c='#c9a86a')),
   o=[['Alır, karşılığında düğmemi veririm','“Hoşça kal” demişler, elleriyle göstermişler. 16.45’te bir tüfek patladı ve **her şey yeniden** başladı.','son','Bir düğme'],['Almam, mesafemi korurum','Bunu da anlayanlar oldu. Yine de günlüklerde o günden hep aynı cümle var: “**Bize benziyorlar**.”','son','Uzaktan bakış']]),
  ex='Anlatılanlar iki tarafın günlüklerinde birbirini tutuyor. Savaş hikâyelerinde ender görülen bir şey.'),
 A('Ağustos: son büyük deneme',
  T('6 Ağustos gecesi üç hamle birden. **Kanlısırt’a** oyalama saldırısı, dere yataklarından **Conkbayırı’na** gizli tırmanış, kuzeyde **Suvla’ya** yirmi bin kişilik yeni bir çıkarma.',**KZ(**NK('kanli','Kanlısırt',48,10),**NK('conk','Conkbayırı',56,8),**NK('suvla','Suvla',-8,-14),**NK('anaf','Anafartalar',58,-8),o1=yl('kuzey',(40.293,26.196),(40.299,26.234),c=MVI),o2=yl('kuzey',(40.243,26.279),(40.251,26.302),c=MVI))),
  T('Suvla’da kıyı neredeyse **boştu**. Çıkan general yaşlı ve yavaştı; askerler iki gün kumsalda yüzdü, su bekledi. O iki günde Osmanlı yedekleri geldi. Anafartalar komutası **Mustafa Kemal’e** verildi.',o1=dict(c='#7f9bb8'),o3=yl('kuzey',(40.297,26.395),(40.285,26.334),c='#a3231b')),
  T('10 Ağustos şafağı, Conkbayırı. Tepenin bir yanı Yeni Zelandalılarda. Mustafa Kemal topçu ateşi olmadan, **sessizce**, süngüyle saldırttı. Bir şarapnel göğsündeki saate geldi. Tepe geri alındı.',o1=None,o2=None,o3=None,o4=yl('kuzey',(40.268,26.335),(40.2535,26.312),c='#a3231b',w=7))),
 tani('Neden olmadı?',
  q3('Suvla’daki general: “Askerim iyi çıktı, dinleniyor.” Kıyıdan bakan bir kurmay ise **ağlamaklı** yazıyor. Neyi görüyordu?',KZ(**NK('suvla','20.000 kişi',-10,-16),**NK('anaf','1.500 kişi',56,-8)),['Boş tepeleri ve geçen saatleri','Denizdeki fırtınayı','Kendi topçusunun hatasını'],'Baskının değeri **saatle** ölçülür. Kırk sekiz saatlik dinlenme, sekiz aylık seferin en pahalı uykusu oldu.',['','Deniz sakindi.','Asıl eksik emir ve su idi.']),
  q3('Mustafa Kemal 1915’te **yarbay**, 34 yaşında. Çanakkale onun için neyi değiştirdi?',dict(**KIR,a=fes(240,236,t='1915')),['Ülke çapında tanınan bir komutan oldu','Hemen devlet başkanı oldu','Ordudan ayrıldı'],'Dört yıl sonra Samsun’a çıktığında askerler onu “**Anafartalar kahramanı**” diye tanıyordu. Kurtuluş Savaşı kursunun ilk sayfası buradan açılır.',['','Daha sekiz yıl var.','Kafkasya ve Suriye’ye gönderildi.'])),tag='Yap')

# ───────── 10 · tahliye ve anma
tahliye=D('tahliye','Sessizce gitmek, sonra hatırlamak',10,
 B('kartlar','Seksen bin kişi nasıl kaybolur?',
  ZZ('Karar','Kasımda bir **kar fırtınası**: siperde donanlar, boğulanlar. Yeni İngiliz komutan üç gün baktı, “gidelim” dedi. Kurmaylar tahliyede yarıya yakın kayıp hesapladı.',i='Kasım 1915',**KAR,a=er(150,232,yuz='uzgun'),b=er(300,232,yuz='uzgun')),
  ZZ('Sessizlik saatleri','Haftalar önceden, her gece birkaç saat **hiç ateş etmediler**. Karşı taraf sessizliğe alıştı. Sonra o sessizlikte gemilere binildi.',i='alıştırma',**GECE,a=yazi(240,130,'… … …',50,'#cfd8e8')),
  ZZ('Kendi ateşleyen tüfek','Tetiğe iple bir teneke bağlı; üstteki kaptan içine **su damlıyor**. Yirmi dakikada doluyor, tüfek patlıyor. Boş siper, dolu gibi ses çıkardı.',i='su damlası',**GECE,a=ob('cizgi',90,150,x2=330,y2=130,c='#6a4a2a',w=9),b=ob('kutu',230,190,w=40,h=34,t='',c='#9aa2ac'),c=ob('cizgi',230,140,x2=230,y2=172,c='#d9dde2',w=2),d=ob('daire',230,104,w=4,c='#7fc0ee'),e=ob('kutu',230,80,w=46,h=26,t='su',c='#7fb0cc',z1=13)),
  ZZ('Çuvallı ayaklar','Ayaklara çuval, tekerleklere paçavra. 20 Aralık ve 9 Ocak geceleri son kayıklar ayrıldı. Kayıp: birkaç kişi. Seferin **en başarılı** hareketi, geri çekilişiydi.',i='8–9 Ocak 1916',**derin(150,'#24425c','#1a2238'),g=ob('gemi',300,170,yelken=0,s=0.9),h=ob('daire',120,60,w=16,c='#f4efd8')))
 ,A('Geriye kalan',
  T('Sekiz buçuk ay. İki tarafta yaklaşık **yüz binin üstünde** ölü: Osmanlı’da cephede yaklaşık 57 bin, hastalıkla birlikte 80 bini aşan; İtilaf’ta 44–46 bin.',a=cb(150,150,'Osmanlı','80 bin +',c='#c8963a'),b=cb(330,84,'İtilaf','≈ 45 bin',c='#7f9bb8')),
  T('Sonuçlar uzağa gitti. Rusya’ya yol açılmadı; içeride açlık ve öfke büyüdü. İstanbul düşmedi. Churchill koltuğunu yitirdi. Bulgaristan Almanya’nın yanına geçti, Berlin–İstanbul **treni** işledi.',yeni=1,m=dict(M('',45,25,3300,bolge='alm avus osm bul',goster='berlin istanbul sofya',oklar='13.6,52.3 16.6,48.4 20.4,44.9 23.3,42.8 28.6,41.1:#a3231b:6')['a']['m'])),
  F('Avustralya ve Yeni Zelanda ilk kez **kendi adlarıyla** savaşmıştı. 25 Nisan, Anzak Günü, orada en büyük anma günü oldu. Kanlısırt’taki bu mezarlığa her yıl binlercesi gelir; şafak töreni karanlıkta başlar.','lone'),
  F('Seddülbahir’in üstündeki **Şehitler Abidesi**, 1960. Dört ayaklı, 41 metre. Türkiye’de anma günü 18 Mart. İki tarafın mezarlıkları bugün aynı milli parkın içinde, yan yana.','abide')),
 fms('Gezmeye gidersen','Bir gün, araba, sabah 9. Hangisi hangi hikâyenin yeri?',[('s','Güney: Seddülbahir'),('k','Kuzey: Arıburnu–Conkbayırı'),('b','Boğazın kıyısı')],
  ('⛴️','River Clyde’ın karaya oturduğu koy','s','Ertuğrul Koyu. Üstünde Yahya Çavuş’un anıtı, altında İngiliz mezarlığı.','Hangi kuvvet çıkmıştı oraya?'),
  ('⛰️','Boğaz’ı da Ege’yi de aynı anda gördüğün tepe','k','Conkbayırı. Mustafa Kemal’in saatinin parçalandığı yer işaretli.','Kim tutarsa kazanıyordu?'),
  ('🏰','Yonca biçimli kale ve Seyit Onbaşı’nın tabyası','b','Kilitbahir ve Rumeli Mecidiye.','18 Mart hangi savaştı: deniz mi, kara mı?'),
  ('🎖️','57. Alay Şehitliği','k','Siperlerin arası yürüyerek görülür: yol, eski iki hattın **tam ortasından** geçer.','Alay hangi tepeye koştu?')),
 tani('Sayılar ve sözler',
  q3('Bir afişte “Çanakkale’de **250 bin şehit** verdik” yazıyor. Doğrusu?',dict(a=yazi(240,140,'250.000 ?',44,K)),['Toplam kayıp o kadar','Doğru, hepsi cephede şehit','Az bile söylemiş'],'“Kayıp” askerlikte ölü, yaralı, hasta, esir **hepsidir**. Genelkurmay’ın sayısı 57 bin dolayında cephe şehididir. Doğru sayıyı söylemek anıyı küçültmez.',['','Kaynaklar öyle demiyor.','Daha çok değil.']),
  q3('Neden ülkeler **kaybettikleri** bir seferi en büyük anma günü yaptı?',dict(a=kt(240,140,'25 Nisan',240,90,'#dfe6f2',z1=32)),['İlk kez kendi adlarıylaydılar','Orada kazandıklarını sanıyorlar','O gün tatil olsun diye'],'Yenilgiler de **ortak bir hikâye** kurar. Bizim için de Çanakkale yalnız bir zafer değil, sonraki savaşın okulu oldu.',['','Ders kitaplarında yenilgi diye anlatılır.','Tatil, anmadan sonra geldi.'])),tag='Öğren')

# ───────── 11 · öteki cepheler
cepheler=D('cepheler','Çölde, bataklıkta, dağda',11,
 gez('Osmanlı’nın dört yılı','Bir devletin ordusu dokuz cepheye bölündü. Noktalara dokun, sonra soruları bul.',34.5,38.5,3900,'canakkale sarikamis erzurum kut bagdat basra kanal gazze kudus medine galicya',[
  ('Bir İngiliz ordusu 147 gün aç kaldı, atlarını yedi ve **teslim oldu**. Aynı yıl, Çanakkale’den dört ay sonra.','kut','Halil Paşa’nın 13 bin esiri. İngilizler kuşatmayı kaldırmak için rüşvet bile önerdi; Lawrence bu görevle geldi.','Dicle’nin kıvrımında, Bağdat’ın güneydoğusunda.'),
  ('Hedef: İngiltere’nin **can damarı**. Askerler on günde çölü geçti, sırtlarında **sal** taşıyarak.','kanal','Şubat 1915. Birkaç sal karşıya geçti; İngiliz topçusu bekliyordu. Kanal kapanmadı ama yüz binlerce asker orada bağlı kaldı.','Akdeniz ile Kızıldeniz arasında.'),
  ('Ateşkes imzalandı, komutan silahı **bırakmadı**. Hurma ve çekirge yiyerek ocak 1919’a kadar.','medine','Fahrettin Paşa: “Peygamberin şehrini teslim etmem.” Sonunda kendi subayları ikna etti.','Hicaz demiryolunun son istasyonu.'),
  ('Osmanlı askeri **karda**, Ukrayna ovasında, bir Avusturya ordusunu kurtarmaya gönderildi.','galicya','30 bin seçme asker gitti, yarısı dönmedi. Aynı aylarda Anadolu’da asker kalmamıştı.','Haritanın en kuzeyindeki nokta.')]),
 A('Kut ve teslim',
  F('Ortada iki komutan, 29 Nisan 1916. Esir general **Townshend** İstanbul’da bir adada ağırlandı. On iki bin askerinin **üçte birinden çoğu** ise yürüyüşlerde ve kamplarda öldü.','kut'),
  M('Ertesi yıl İngilizler demiryolu döşeyerek, su borusu çekerek geri geldi. **Bağdat** Mart 1917’de, **Kudüs** Aralık’ta düştü. Çöl, sayı ve ikmalle geçiliyordu.',33,39,2300,bolge='osmt',goster='bagdat kudus gazze basra',oklar='47.8,30.4 46.4,31.8 44.6,33.1:#2f5a8a:7|32.4,30.8 34.1,31.3 35.0,31.7:#2f5a8a:7')),
 B('kartlar','Aynı topraklara üç söz',
  ZZ('Şerif Hüseyin’e','1915–16 mektupları: ayaklanırsan savaştan sonra bağımsız bir **Arap devletini** tanırız. Sınırlar muğlak bırakıldı. Haziran 1916’da ayaklandı.',i='Mekke emiri',a=ob('belge',240,140,w=190,h=160,t='Arap\ndevleti',z1=24)),
  ZZ('Fransa’ya','Mayıs 1916, gizli **Sykes–Picot** anlaşması: Suriye ve Lübnan Fransa’ya, Irak ve Ürdün Britanya’ya. Bir cetvel ve iki renkli kalem.',i='gizli',a=ob('belge',240,140,w=190,h=160,t='Sykes–\nPicot',z1=24)),
  ZZ('Siyonist örgüte','Kasım 1917, **Balfour Bildirisi**: Filistin’de Yahudi halkı için bir “ulusal yurt” desteklenecek; oradaki öteki halkların haklarına zarar verilmeden.',i='67 sözcük',a=ob('belge',240,140,w=190,h=160,t='Balfour',z1=24)),
  F('Ayaklanan Araplarla ray sabote eden İngiliz subayı **T. E. Lawrence** üç sözden de haberdardı. Savaştan sonra madalyasını geri çevirdi. Üçünün birbiriyle nasıl bağdaşacağı bugün de **tartışılıyor**.','lawrence','Arada kalan','Arabistanlı Lawrence'),b='Britanya aynı yıllarda üç tarafa söz verdi. Metinler elimizde; yorumlar çok.'),
 tani('İkmal',
  q3('Osmanlı erinin günlük ekmeği 1917’de Filistin cephesinde 900 gramdan **300 grama** indi. Buğday vardı. Sorun neydi?',dict(**KIR,t=ob('tren',240,220,s=1.5)),['Taşımak','Askerin iştahsız olması','İngilizlerin buğdayı alması'],'Tek hat, odunla giden tren. Toros tünelleri 1918’e kadar bitmedi: her çuval iki kez **indirilip** katıra yüklendi. İngilizler ise Mısır’dan ray ve su borusu döşeyerek yürüdü.',['','Açlıktan firar etti yarım milyonu.','Buğday Suriye’de ve Anadolu’daydı.']),
  q3('2,9 milyon kişi silah altına alındı. Ölenlerin **çoğunu** ne öldürdü?',dict(a=cb(150,60,'savaşarak','≈ 1/4'),b=cb(330,160,'hastalık','≈ 3/5',c='#c8553d')),['Tifüs, dizanteri, sıtma','Top ve kurşun','Soğuk'],'Tahminlere göre 770 bin dolayında ölünün **beşte üçü** hastalıktan. Bir ordunun en önemli silahı sabun, kaynamış su ve ekmektir.',['','Batı cephesinde evet, burada hayır.','Sarıkamış’ta çok, toplamda az.'])),tag='Öğren')

# ───────── 12 · yıpratma
yipratma=D('yipratma','Verdun ve Somme',11,
 A('Kan pompası',
  M('Şubat 1916. Alman kurmay başkanı Falkenhayn, Fransızların **asla bırakamayacağı** bir kaleyi seçti: Verdun. Amaç şehri almak kadar, savunanı “kanından boşaltmak”tı. Sonuçta iki taraf da kanadı.',49.5,4.8,620,boya='FRA:#a9bdd0 BEL:#d9b98a LUX:#d9b98a FRAL:#d9b98a DEU:#d9b98a',goster='verdun paris somme',cizgi='2.75,51.15 2.9,50.85 2.8,50.4 2.75,50.0 2.85,49.5 3.5,49.42 4.2,49.25 5.0,49.22 5.45,49.28 5.55,48.95 6.4,48.8 7.0,48.4 6.95,47.9 7.1,47.5:#1d1d22:4'),
  T('On ay. Kaleye giden tek yol, elli kilometrelik toprak bir şose: her **on dört saniyede** bir kamyon geçti. Sonunda çizgi başladığı yerdeydi; yaklaşık **üç yüz bin** ölü.',yeni=1,**CAM,**{f'k{i}':ob('kamyon',80+i*110,236,s=0.8) for i in range(4)}),
  F('Yükü hafifletmek için İngilizler **Somme’da** saldırdı. 1 Temmuz 1916, 07.30: askere “yürüyün, tel kesildi” dendi. Kesilmemişti. Akşama **19.240 ölü**: Britanya tarihinin en kanlı günü.','somme')),
 A('Neden bu kadar kötü gitti?',
  T('Bombardıman susunca derin sığınaklardaki Almanlar yukarı koştu; merdiven **iki dakika** sürüyordu. İngilizlerin iki yüz metreyi yürümesi üç. Bütün gün, bu bir dakikanın içinde kaybedildi.',a=cb(150,80,'siperden çıkmak','2 dk',c='#b98a52'),b=cb(330,120,'açıklığı geçmek','3 dk',c='#7f9bb8')),
  T('Öğrenilen çözüm: mermiler durmasın, askerin **önünden yürüsün**. Topçu birkaç dakikada bir doksan metre ileri sıçrar, piyade dumanın dibinde gider: “yürüyen perde”. Yaklaşmak, geride kalmaktan **daha az** öldürüyordu.',yeni=1,**CAM,a=er(110,238,adim=1),b=er(150,238,adim=1),o=ok(230,150,400,150,'perde',c=K),**{f'd{i}':ob('daire',290+i*40,222,w=18,c='#8a8172') for i in range(4)})),
 dict(t='bdsbaraj',h='Perdenin arkasında',tur=[
  dict(b='Mermiler her sıçrayışta 90 metre ileri gider. **Hemen arkasında** kal: siper uyanmadan orada ol, ama perdenin içine girme. Üç siper var.',camur=0,ex='1917’de iyi eğitilmiş birlikler perdeye **elli metre** yaklaşırdı. Komutanlar saatleri saniyesine kadar ayarlardı; kol saati erkekler arasında bu savaşta yayıldı.'),
  dict(b='Aynı plan, yağmurdan sonra. İkinci siperin önü **çamur**: hızın yarıya iniyor. Perde ise saatine göre gidiyor, seni beklemez.',camur=1,ex='Passchendaele, 1917: çamurda perde kaçtı, binlerce asker ortada kaldı, bazıları **boğuldu**. Plan havaya bağlıydı, hava plana bakmadı.')]),
 A('Çamurdan çıkan makine',
  F('15 Eylül 1916. Sipere doğru **yavaş yürüyen demir** geliyor: tank. Adı gizlilik içindi: işçilere “su deposu yapıyoruz” denmişti. 49’undan 21’i cepheye varabildi. İçerisi 50 derece.','tank'),
  F('Havada **Manfred von Richthofen**, Kızıl Baron: seksen uçak düşürdü, 25 yaşında öldü. Pilotların ömrü bazı aylarda haftalarla ölçüldü. Uçak savaşın başında yalnız **bakıyordu**; sonunda bombalıyordu.','richthofen')),
 tani('Ders ne?',
  q3('Somme beş ay sürdü, bir milyon kayıp, kazanılan **on kilometre**. General Haig “yıpratma başarılı” dedi. Hangi ölçüye göre?',dict(a=yazi(240,110,'10 km',44,OR),b=yazi(240,180,'≈ 1.000.000 kayıp, iki taraf',22,K)),['Karşı tarafın kaybına göre','Alınan toprağın genişliğine göre','Askerlerin moraline göre'],'Yıpratmada harita değil **sayı** önemlidir. Askerler bunu “kasap defteri” diye anladı. Haig’in kasap mı, çaresiz mi olduğu İngiltere’de hâlâ tartışılıyor.',['','On kilometre kimseye zafer gibi görünmedi.','1917’de Fransız ordusunda isyan çıktı.']),
  q3('1916’da tank **az sayıda** kullanıldı. 1917 Cambrai’de 400 tanesi birden. Hangi üstünlük ilkinde boşa harcandı?',dict(a=ob('kutu',240,150,w=200,h=90,t='49 → 400',c='#8a8f7a',tc='#fff',z1=30)),['Şaşırtma','Hız üstünlüğü','Yakıt'],'Karşı taraf çaresini öğrendi. Yeni silahın en değerli günü **ilk** günüdür. İngilizler bunu, gazı erken kullanan Almanlardan öğrenmeliydi.',['','Yürüyen adam hızındaydı zaten.','Sorun yakıt değil, bozulan parçalardı.'])),tag='Yap')

# ───────── 13 · deniz
deniz=D('deniz','Açlık savaşı',11,
 A('Abluka',
  M('Britanya, donanmasıyla Kuzey Denizi’nin iki kapısını kapattı: Almanya’ya gübre, yağ, buğday **giremedi**. 1917 kışında Almanlar şalgam yedi. Donanma bir kez kırmayı denedi: **Jutland**, 250 gemi, berabere.',56,4,1900,bolge='alm gbr',goster='jutland londra berlin',cizgi='-3,58.8 5.2,60.4:#2f5a8a:5:1|1.3,51.1 1.9,50.95:#2f5a8a:6',yaz='abluka@0.6,60.6'),
  F('Almanya’nın cevabı denizin **altından**. 7 Mayıs 1915’te bir denizaltı, yolcu gemisi **Lusitania’yı** on sekiz dakikada batırdı: 1.200’e yakın ölü, 128’i Amerikalı. Gemide cephane de vardı. Almanya geri adım attı.','lusitania'),
  T('1 Şubat 1917: Almanya her gemiyi **uyarısız** batıracağını duyurdu. Hesap: Amerika savaşa girse bile, Britanya altı ayda aç kalır. Nisanda günde **on üç gemi** battı. Londra’da altı haftalık buğday kalmıştı.',yeni=1,a=cb(130,40,'Ocak 1917','300 bin ton'),b=cb(290,150,'Nisan 1917','860 bin ton',c='#c8553d'))),
 dict(t='bdskonvoy',h='Altmış gemi',b='Koyu halkalar denizaltıların **görebildiği** alan. Aynı altmış gemiyi önce tek tek, sonra üç kümede geçir. (Denizaltılar gerçekte daha seyrekti.)',seed=[0,0]),
 A('Tersine düşün',
  T('Amiraller “toplu gemi, toplu hedef” diyordu. Hesap tersini söyledi: okyanusta **üç küme**, altmış tek gemiden çok daha zor bulunur. Bulunan küme de destroyerlerle çevrilidir. Kayıp yüzde **birin** altına indi.',a=cb(150,130,'tek başına','%25’e kadar',c='#c8553d'),b=cb(330,8,'konvoyda','%1',c='#5fb36a'))),
 dict(t='bdstel',h='Bir telgraf, bir savaş',b='Ocak 1917. Londra’daki **40 numaralı odada** masana bu geldi: Alman dışişleri bakanı Zimmermann’dan Meksika’daki elçisine. Sayıları kitaptan çöz.',kod={'12137':'savaş','22260':'birlikte','36477':'Teksas','56567':'New Mexico','16102':'para','14991':'yardım','52262':'Meksika','18222':'ittifak','17149':'öneri','39695':'barış','21272':'geri alma'},mesaj=[52262,18222,17149,22260,12137,16102,14991,21272,36477,56567],son=dict(no='5905 11310 10391 10371',b='Son yer kitapta **yok**: bu yüzden heceyle yazmışlar, AR·IZ·ON·A. Neresi?',o=['Arizona','Arjantin','Ankara'],x='Hecelere ve komşularına bak: Teksas, New Mexico… ve sınırdaki üçüncü eyalet.',t='“Meksika, ittifak önerisi: birlikte savaş, para yardımı; geri alınacak: Teksas, New Mexico, Arizona.”'),ex='İngilizler telgrafı Amerika’ya verdi, ama şifreyi çözdüklerini **saklayarak**: “Meksika’da bir postaneden aldık” dediler. 1 Mart’ta gazetelerdeydi. 6 Nisan 1917: **Amerika savaşa girdi.**'),
 tani('Okyanusun iki yakası',
  q3('Zimmermann’a gazeteciler “sahte mi?” diye sordu. Ne dedi?',dict(a=dict(k='resim',x=240,y=145,n='bds-zimm',w=170,cer=1)),['“Doğrudur.”','“İngiliz uydurması.”','“Yorum yok.”'],'İnkâr etse Amerikalıların yarısı inanacaktı. Bir sözcükle **bütün kuşkuyu** kaldırdı. Nedenini kimse bilmiyor.',['','Herkes bunu bekliyordu.','Keşke, dedi Berlin.']),
  q3('Amerika Nisan 1917’de katıldı ama ilk büyük birlikleri ancak **1918 yazında** savaştı. O zamana dek katkısı neydi?',dict(a=kt(125,130,'para',170,80,'#dcefdf',z1=26),b=kt(355,130,'gemi, buğday',190,80,'#fff1cc',z1=24)),['Para, buğday ve destroyer','Hiçbir şey','Yalnız moral'],'Bir yıl sonra ise günde **on bin** taze asker geliyordu. Almanya’nın saati çalışmaya başlamıştı.',['','Britanya iflasın eşiğindeydi.','Moral de vardı, ama karın doyurmaz.'])),tag='Yap')
deniz['steps'][1]['seed']=[11,29]

# ───────── 14 · cephe gerisi
geri=D('geri','Evde kalanlar',10,
 B('kartlar','Topyekûn savaş',
  F('Erkekler gidince mermiyi **kadınlar** yaptı. Britanya’da bir milyon kadın mermi fabrikasında; TNT derilerini sarartır, “kanaryalar” denirdi. Savaştan sonra işten çıkarıldılar, ama 1918’de **oy hakkı** geldi.','kadin','Kanarya kızlar','Britanya'),
  ZZ('Biletçi hanımlar','İstanbul’da ilk kez kadın memurlar, çöpçüler, tramvay biletçileri. **Kadınları Çalıştırma Cemiyeti** 1916’da kuruldu. Bir kadın taburu bile vardı: yol yaptı.',i='Osmanlı',**ODA,a=kisi(170,238,cins='k',c='#5a4a6a',sapka='esarp',sc='#e9e2d0'),b=kisi(310,238,cins='k',c='#3a4a6a',sapka='esarp',sc='#e9e2d0')),
  ZZ('Harp ekmeği','İstanbul’da ekmek karneye bağlandı: süpürge tohumu, mısır koçanı, bazen **saman** karışık. Fiyatlar dört yılda yirmi kat. Vagon bulan tüccar zengin oldu: “harp zengini” sözü o yıllardan.',i='İstanbul',a=ob('ekmek',150,150,s=1.6),b=cb(330,150,'fiyatlar','× 20',c='#c8553d')),
  ZZ('Afiş','“**Sana ihtiyacımız var**” diyen parmak, karşı tarafı canavar çizen resim. Bir devlet ilk kez halkının duygusunu bu ölçekte yönetti. Sonraki reklamcılar ve diktatörler ders aldı.',i='propaganda',a=kt(240,140,'SANA İHTİYACIMIZ VAR',330,130,'#f2d9a8',z1=24))),
 B('kartlar','Üç kapanmamış yara',
  ZZ('1915','Hükümet, Rus ordusuyla iş birliği yapıldığı gerekçesiyle Anadolu’daki **Ermenileri** Suriye’ye sürme kararı aldı. Yüz binlerce insan yolda ve sürgünde öldü. Birçok ülke ve tarihçi bunu **soykırım** sayar; Türkiye bu tanımı reddeder, savaş koşullarını ve karşılıklı ölümleri vurgular.',i='tehcir',a=kt(240,130,'1915',200,100,'#e9e2d2',z1=44)),
  ZZ('Doğudan göç','Rus ilerleyişiyle yüz binlerce Müslüman köylü batıya kaçtı: **muhacirlik**. Karadeniz’den Sivas’a yürüyenlerin önemli bölümü yolda açlık ve hastalıktan öldü.',i='1916',**KAR,**{f'k{i}':kisi(80+i*75,232,c=c,sapka='esarp' if i%2 else '',sc='#e9e2d0',boy='cocuk' if i==2 else '') for i,c in enumerate(['#6a5a3a','#5a4a6a','#7a4a3a','#4a5a6a','#6a5a3a'])}),
  ZZ('Lübnan’da açlık','Çekirge, abluka ve el konan tahıl birleşti: Lübnan Dağı’nda nüfusun **üçte biri** öldü. Beyrutlu yaşlılar savaşa hâlâ “seferberlik” der: Türkçe sözcük Arapçada **kıtlık** demek oldu.',i='1915–18',**KIR,a=ob('cuval',240,238,s=1.5,c='#c9b98a'),b=ob('carpi',240,170,w=36))),
 A('Son düşman',
  F('1918 baharı. Kışlalarda bir **grip**. Savaşan ülkelerde sansür vardı; tarafsız İspanya yazdı, adı öyle kaldı. Yaşlıyı değil, **yirmisindekini** öldürüyordu. Tahmin 50 milyon: savaştan çok.','grip')),
 tani('Evdekiler',
  q3('1917’de Berlin’de, Petrograd’da, Viyana’da ayaklanmaları **kim** başlattı?',dict(**KAR,**{f'k{i}':kisi(80+i*80,232,cins='k',c=c,sapka='esarp',sc='#e9e2d0',yuz='uzgun') for i,c in enumerate(['#6a5a3a','#5a4a6a','#7a4a3a','#4a5a6a'])}),['Ekmek kuyruğundaki kadınlar','Generaller','Öğrenciler'],'Petrograd’da 8 Mart 1917, **Dünya Kadınlar Günü**. Ekmek isteyen kadın işçiler sokağa çıktı; bir hafta sonra çar tahtını bırakmıştı.',['','Onlar en son taraf değiştirdi.','Katıldılar, başlatmadılar.']),
  q3('Hastalığın adı neden **yanlış** ülkeye verildi?',dict(a=ob('gazete',240,140,s=2)),['Yazabilen tek basın oradaydı','İspanya’da başladı','İspanyol askeri taşıdı'],'Haberi yazan ülke, haberin **sahibi** sanıldı. Başladığı yer kesin değil; güçlü adaylardan biri ABD’de bir kışla.',['','Oradan önce başka ülkelerde görüldü.','İspanya savaşta değildi.'])),tag='Öğren')

# ───────── 15 · Rusya
rusya=D('rusya','1917: Rusya çıkıyor',9,
 B('zaman','Üç yüz yıllık taç',
  F('**II. Nikolay** ordunun başına kendisi geçti; artık her yenilgi onundu. İki milyona yakın asker ölmüştü. Petrograd’da ekmek yoktu. 15 Mart 1917’de bir tren vagonunda tahttan çekildi.','nikola','Mart 1917'),
  F('Geçici hükümet savaşa devam etti: hatası bu oldu. Almanya, İsviçre’deki sürgün **Lenin’i** mühürlü bir trenle Rusya’ya yolladı: “Mikrop gibi” demişti Churchill. Lenin üç sözcükle geldi: **barış, ekmek, toprak**.','lenin','Nisan'),
  ZZ('7 Kasım','Bolşevikler Petrograd’da postaneyi, garı, köprüleri, sonra Kışlık Saray’ı aldı. Tiyatrolar o gece açıktı. Ruslar o günü **Ekim** Devrimi der: takvimleri 13 gün geriydi.',**GECE,a=ob('bina',130,238,s=1.3),b=ob('bina',240,238,s=1.5),c=ob('bina',350,238,s=1.3)),
  M('3 Mart 1918, **Brest-Litovsk**. Lenin barışı satın aldı: Polonya, Baltık, Ukrayna gitti; nüfusun üçte biri. Osmanlı’ya da **Kars, Ardahan, Batum** geri verildi, kırk yıl sonra.',48.5,34,3700,t='Mart 1918',boya='POL:#d9b98a LTU:#d9b98a LTVI:#d9b98a LVA:#d9b98a EST:#d9b98a BLR:#d9b98a BLBA:#d9b98a UKR:#d9b98a UKVO:#d9b98a FIN:#d9b98a TRKA:#c8963a GEBA:#c8963a RUS:#7c8f63',goster='brest petro sarikamis',lejek='#d9b98a=Rusya’dan kopan|#c8963a=Osmanlı’ya dönen',lejyer='sag')),
 A('Gizli çekmece',
  T('Yeni hükümet çarın kasasını açtı, gizli antlaşmaları **gazetede** yayımladı: İstanbul Rusya’ya, Suriye Fransa’ya, Irak Britanya’ya… Araplar Sykes–Picot’yu böyle öğrendi. Diplomasinin utancı ilk kez manşetti.',**ODA,a=ob('gazete',240,140,s=2)),
  T('Amerikan başkanı **Wilson** cevap olarak On Dört İlke’yi yayımladı: gizli antlaşma olmasın, halklar kendi geleceğini belirlesin. Her sömürgede umut yarattı. Kimin için geçerli olduğu **Paris’te** anlaşılacaktı.',yeni=1,**ODA,a=ob('belge',240,140,w=190,h=170,t='14 ilke',z1=30))),
 tani('Zincirleme',
  q3('Çanakkale kapalı kalmasaydı Rusya’daki devrim **belki** olmazdı, der bazı tarihçiler. Hangi bağı kuruyorlar?',dict(m=dict(M('',46,32,3000,bolge='osmt rus',goster='canakkale petro istanbul')['a']['m'])),['Silah yolu kapalı kaldı','Lenin Çanakkale’den geçti','Çar Gelibolu’da öldü'],'Buğday satamadı, silah alamadı. “Belki”yi unutma. Rusya’nın kendi dertleri büyüktü; kapalı boğaz onları **ağırlaştırdı**. Tarihte tek neden aramak genellikle yanıltır.',['','Trenle, kuzeyden geldi.','1918’de Yekaterinburg’da öldürüldü.']),
  q3('Almanya Rusya’yı savaştan çıkardı. Kırk tümenini batıya taşıyabilirdi. Acelesi neydi?',dict(a=cb(130,60,'Amerikan askeri','Mart: 300 bin',c='#7f9bb8'),b=cb(330,170,'','Ağustos: 1,5 milyon',c='#7f9bb8')),['Amerikalılar geliyordu','Yaz tatili yaklaşıyordu','Ruslar savaşa geri dönüyordu'],'Bir pencere: **birkaç ay**. Ludendorff bütün kozunu mart 1918’e koydu.',['','Kimse tatil düşünmüyordu.','Rusya’da iç savaş başlamıştı.'])),tag='Öğren')

# ───────── 16 · son
SON2='6.4,48.8 7.0,48.4 6.95,47.9 7.1,47.5'
son=D('son','On birinci ayın on biri',11,
 dict(t='ghcephe',h='Sekiz ayda gidiş, dönüş',b='1918. Üç yıl kıpırdamayan çizgi birden **hareketleniyor**. Paris’e ne kadar yaklaştığına, sonra ne kadar hızlı döndüğüne bak.',goster='paris verdun ypres compiegne',**BATIP,kare=[
  dict(t='20 Mart 1918',b='Alman ordusu bir yıl önce kendi isteğiyle geri çekilip betondan bir hat kurmuştu. Rusya’dan gelen tümenlerle ilk kez **sayıca üstün**.',p='2.75,51.15 2.95,50.8 2.9,50.4 3.15,50.0 3.35,49.6 3.9,49.42 4.3,49.25 5.1,49.2 5.4,49.3 5.55,48.95 '+SON2),
  dict(t='Temmuz 1918',b='Beş büyük saldırı. Küçük, hızlı birlikler sert yerlerin **etrafından** dolandı. Paris’e 90 kilometre; dev bir top şehri vurdu. Ama ordu yorgun, aç ve deposuz: ele geçirdikleri İngiliz ambarında şarap ve reçel buldular, **durdular**.',p='2.75,51.15 2.8,50.88 2.55,50.72 2.75,50.4 2.45,49.9 2.6,49.55 3.0,49.38 3.35,49.05 3.8,49.05 4.3,49.2 5.1,49.2 5.4,49.3 5.55,48.95 '+SON2,ok='3.2,50.0 2.85,49.95 2.6,49.9:#a3231b:7|3.8,49.45 3.6,49.25 3.4,49.12:#a3231b:7'),
  dict(t='Eylül 1918',b='8 Ağustos: 450 tank, uçaklar, yürüyen perde, hepsi **birlikte**. Ludendorff “ordunun kara günü” dedi: birlikler ilk kez toplu teslim oldu. Artık her gün geri.',p='2.75,51.1 2.95,50.8 2.95,50.3 3.2,49.9 3.4,49.5 4.0,49.35 5.1,49.2 5.6,49.1 5.95,49.0 '+SON2,ok='2.45,49.85 2.8,49.88 3.1,49.95:#2f5a8a:7|3.2,49.05 3.4,49.25 3.6,49.42:#2f5a8a:7',g='bds-tank'),
  dict(t='11 Kasım 1918',b='Alman ordusu hâlâ Fransa ve Belçika topraklarında. Hiçbir düşman askeri Almanya’ya girmemişti. Bu ayrıntıyı **unutma**: yirmi yıl sonra pahalıya patlayacak.',p='3.7,51.25 3.75,50.85 3.95,50.45 4.1,50.15 4.3,49.9 4.9,49.7 5.2,49.5 5.5,49.3 5.95,49.0 '+SON2)],
  tur=[dict(b='Alman ordusunun Paris’e **en çok** yaklaştığı kare.',kare=[1],ip='Çizginin batıya iki büyük cep yaptığı kare.',ex='En ileri gittikleri gün, en **zayıf** oldukları gündü: hat uzamış, yedek bitmişti.')]),
 B('zaman','Altı haftada dört ortak',
  M('**29 Eylül.** Selanik’ten kalkan ordu cepheyi yardı, Bulgaristan ateşkes istedi. Berlin–İstanbul treni **durdu**.',42,24,1500,t='Bulgaristan',bolge='bul osmt',goster='sofya istanbul',oklar='22.6,40.9 23.0,41.8 23.2,42.5:#2f5a8a:6'),
  M('**30 Ekim.** Suriye cephesi eylülde çökmüştü. Limni’de, Agamemnon zırhlısında **Mondros** imzalandı. Bir maddesi: güvenlik gerekirse İtilaf istediği yeri **işgal edebilir**. O maddenin ne demek olduğu iki hafta sonra İstanbul’da görüldü.',38.5,31,2600,t='Osmanlı',bolge='osmt',goster='mondros istanbul'),
  M('**3 Kasım.** Avusturya-Macaristan ateşkesi imzaladığında artık yoktu: Çekler, Macarlar, Güney Slavlar kendi devletlerini ilan etmişti.',47.5,17,1500,t='Avusturya',boya='AUT:#e6cf94 HUN:#c9b0d0 CZE:#a9c7a0 SVK:#a9c7a0 HRV:#a9bdd0 HRIS:#a9bdd0 SVN:#a9bdd0 BIH:#a9bdd0 SRVO:#a9bdd0 PLGA:#e0a9a0 ROTR:#e6b98a ROBU:#e6b98a UKZA:#a9c7a0',goster='viyana'),
  F('**11 Kasım.** Kayzer kaçmış, Almanya cumhuriyet olmuştu. Ateşkes bu vagonda sabah **05.10’da** imzalandı; ama saat 11.00’de yürürlüğe girecekti. O altı saatte iki bin yedi yüz kişi daha öldü. Sonuncusu, 10.59’da, bir Amerikalı.','compiegne','Almanya')),
 tani('Son sabah',
  q3('Saat 10.00. Komutansın; ateşkesi biliyorsun. Karşıdaki köprü alınırsa rapora iyi yazılır. Bazıları **saldırdı**. Neden?',dict(**CAM,s=ob('saat',380,90,s=1.6,n=10),a=er(150,238)),['Terfi ve güvensizlik','Ateşkes emrini almamışlardı','Saatleri yanlıştı'],'Amerikan Kongresi sonradan soruşturdu; kimse ceza almadı. Savaşın saçmalığını tek bir **saate** sığdıran sabah.',['','Sabah altıda telsizle bildirilmişti.','Saat 11 herkese söylendi.']),
  q3('Almanya’da birçok kişi 1918’e “**yenilmedik**, sırtımızdan vurulduk” dedi. Buna inanmayı ne kolaylaştırdı?',dict(m=dict(M('',49.8,6.5,900,bolge='alm fra bel',goster='compiegne',cizgi='3.7,51.25 3.75,50.85 3.95,50.45 4.1,50.15 4.3,49.9 4.9,49.7 5.2,49.5 5.5,49.3 5.95,49.0 6.4,48.8 7.0,48.4 6.95,47.9 7.1,47.5:#1d1d22:4')['a']['m'])),['Ülkeleri işgal edilmemişti','Savaşı aslında kazanmışlardı','Gazeteler her şeyi doğru yazmıştı'],'Ordu çöktüğünü **bilen** generaller ateşkesi istedi, sonra suçu sivillere attı. Bu yalanı en çok kullanacak kişi, o gün gazdan kör olmuş hâlde hastanede yatan bir onbaşıydı: Hitler.',['','Ludendorff kendisi ateşkes istemişti.','Sansür yüzünden halk zafer bekliyordu.'])),tag='Yap')

# ───────── 17 · barış
baris=D('baris','Barış mı, ara mı?',11,
 A('Aynalı Salon',
  F('28 Haziran 1919, suikastın beşinci yılı. Fransa’nın başbakanı **Clemenceau**, “Kaplan”: ülkesinin kuzeydoğusu yıkık, 1,4 milyon genç ölü. Almanya’nın bir daha **ayağa kalkamamasını** istiyor.','clemenceau'),
  F('Antlaşma 440 madde. **231’incisi** savaşın sorumluluğunu Almanya’ya yüklüyordu. Üstüne tazminat: 132 milyar altın mark. Ordu yüz bin kişiyle sınırlı. Almanlara okutuldu, tartıştırılmadı.','versay')),
 ilk('Haritadan silinenler, haritaya yazılanlar',49.5,20,2600,
  (['POL','PLPO','PLGA'],'123 yıl sonra geri gelen ülke. Rusya, Almanya ve Avusturya’dan **üç parça** alarak kuruldu.','**Polonya**. Denize çıkabilsin diye Almanya’yı ikiye bölen bir koridor verildi: sonraki savaşın bahanesi.'),
  ('FRAL','Fransa’nın kırk sekiz yıl beklediği bölge.','**Alsas-Loren**. 1914’te Fransız askerinin haritalarında siyah boyalıydı.'),
  (['CZE','SVK','UKZA'],'Avusturya-Macaristan’dan doğan, iki kardeş halkın ortak devleti.','**Çekoslovakya**. İçinde üç milyon Alman da kaldı: Südetler. Yirmi yıl sonra adını yine duyacaksın.'),
  (['SRB','HRV','BIH','SVN','MKD','MNE','KOS','SRNI','SRSA','SRVO'],'Suikastın hedeflediği şey: Güney Slavların **tek** devleti.','**Yugoslavya**. 1914’te kurşunu atanın hayali; 1990’larda dağılacak.')),
 A('Peki Osmanlı?',
  M('10 Ağustos 1920, **Sevr**: İstanbul ve boğazlar uluslararası denetimde, doğuda Ermenistan, güneyde özerk bir Kürt bölgesi, İzmir Yunanistan’a. Antlaşmayı İstanbul imzaladı, **Ankara** tanımadı. Hiç uygulanmadı.',37,36,2700,boya='TRTR:#a9bdd0 TUR:#e6cf94 SYR:#c9b0d0 LBN:#c9b0d0 IRQ:#b9c9a0 JOR:#b9c9a0 PSX:#b9c9a0 ISR:#b9c9a0',goster='istanbul',lejek='#c9b0d0=Fransız mandası|#b9c9a0=İngiliz mandası|#e6cf94=Anadolu: savaş sürüyor',lejyer='sag'),
  M('**Manda**: “kendi başına ayakta duramayan” ülkeyi bir süre yönetme yetkisi. Suriye ile Lübnan Fransa’ya, Irak, Ürdün ve Filistin Britanya’ya. Arap devleti sözü tutulmadı. Bugünkü sınırların çoğu bu masadan.',33,39,1900,goster='',boya='SYR:#c9b0d0 LBN:#c9b0d0 IRQ:#b9c9a0 JOR:#b9c9a0 PSX:#b9c9a0 ISR:#b9c9a0',lejek='#c9b0d0=Fransız mandası|#b9c9a0=İngiliz mandası',lejyer='sag')),
 B('kartlar','Dört imparatorluk, bir daha yok',
  ZZ('Rusya','Romanovlar, 304 yıl. Yerine Sovyetler.',i='1917',a=kt(240,140,'1613 – 1917',280,90,'#dfe6d5',z1=32)),
  ZZ('Almanya','Hohenzollernler. Yerine zayıf doğan bir cumhuriyet: **Weimar**. On dört yıl yaşayacak.',i='1918',a=kt(240,140,'1871 – 1918',280,90,'#ecdcc4',z1=32)),
  ZZ('Avusturya-Macaristan','Habsburglar, altı yüz yıl. Yerine yedi devlet.',i='1918',a=kt(240,140,'1282 – 1918',280,90,'#e6dcec',z1=32)),
  ZZ('Osmanlı','623 yıl. Yerine, dört yıllık bir savaştan sonra, **Türkiye Cumhuriyeti**. Yenilen taraftan, barış antlaşmasını **yeniden yazdıran** tek ülke.',i='1922',a=kt(240,140,'1299 – 1922',280,90,'#f2e0b8',z1=32))),
 tani('Yirmi yıl sonra',
  q3('Fransız mareşali Foch antlaşmayı görünce: “Bu barış değil, **yirmi yıllık ateşkes**.” Ne demek istedi?',dict(a=kt(125,130,'1919',170,90,'#dfe6f2',z1=32),b=kt(355,130,'1939',170,90,'#f6d9cf',z1=32),o=ok(215,130,265,130)),['Almanya yeniden deneyecek','Antlaşmanın süresi yirmi yıldı','Askerler yirmi yıl dinlensin'],'Yirmi yıl, altmış dört gün sonra. Kızdıracak kadar sert, durduramayacak kadar yumuşaktı. Foch’a göre daha **sert** olmalıydı; ekonomist Keynes’e göre daha **yumuşak**. İkisi de felaketi doğru gördü, çareyi zıt yönde.',['','Süresi yazmıyordu.','Ordular terhis edilmişti.']),
  q3('Clemenceau’nun gözünden bak: neden bu kadar **sertti**?',dict(a=cb(150,150,'Fransız erkeği, 20–32 yaş','her 4’ten 1’i öldü',c='#7f9bb8',w=90)),['Ülkesi iki kez işgal görmüştü','Almanca bilmediği için anlamadı','Seçim kampanyasıydı'],'Kararı **anlamak**, onaylamak değildir. Kırk yılda iki kez işgal edilen ülke, üçüncüsünü önlemek istiyordu. Araç yanlış çıktı.',['','Çok iyi İngilizce bilirdi.','Bir yıl sonra kaybetti zaten.'])),tag='Yap')

# ───────── 18 · miras + sınav
miras=D('miras','Yüz yıl sonra cebinde',8,
 B('kartlar','Bu savaştan kalan eşyalar',
  ZZ('Kol saati','1914’te erkek için “kadın süsü”ydü. Perdenin arkasında yürürken cep saatini çıkaracak el yoktu. 1920’de **herkesin** bileğindeydi.',i='saat',a=ob('saat',240,140,s=2.4,n=11)),
  ZZ('Yaz saati','Kömürden tasarruf için ilk kez Almanya, Nisan 1916. Türkiye 2016’dan beri bütün yıl **o** saatte.',i='bir saat ileri',a=ob('saat',150,140,s=1.7,n=2),b=ob('saat',330,140,s=1.7,n=3),o=ok(205,140,275,140)),
  ZZ('Kan bankası','Sodyum sitrat kanı pıhtılaştırmadan bekletti. 1917’de ilk **kan deposu**, siperin iki kilometre arkasında. Plastik cerrahi de yüzü dağılan askerlerle başladı.',i='tıp',a=ob('halka',240,140,w=60,c='#c8372d'),b=yazi(240,152,'0 +',34,'#c8372d')),
  F('Flandre’nin çamurunda ilk açan çiçek. Kanadalı bir askerî doktorun şiirinden sonra simge oldu: kasımda İngiliz yakasındaki kırmızı **gelincik**.','gelincik','Gelincik','11 Kasım'),
  ZZ('Bilinmeyen asker','Adı bulunamayan milyonlar için **tek** bir mezar: Paris’te takın altında, Londra’da kilisede. Ankara’da, Çanakkale’de de var. Her anne “belki benimki” diyebilsin diye.',i='mezar',**KIR,a=ob('kutu',240,200,w=140,h=60,t='?',c='#c9ced6',z1=34))),
 fms('Doğru mu, efsane mi?','On yedi dersten aklında ne kaldı?',[('d','Doğru'),('e','Efsane')],
  ('🎄','1914 Noelinde bazı askerler ateşi kesti','d','Yüz bin dolayında asker. Ertesi yıl yasaklandı.','Kim şarkı söylüyordu?'),
  ('❄️','Sarıkamış’ta 90 bin kişi tek gecede dondu','e','İki haftalık harekât; donma, çarpışma ve **tifüs** birlikte. Sayı da tartışmalı.','Harekât kaç gün sürdü?'),
  ('⚓','18 Mart’ta zırhlıları boğazın ortasındaki mayınlar batırdı','e','Kıyıya **paralel** tek bir hat: Nusret’inki.','Gemiler nerede dönüyordu?'),
  ('🇪🇸','İspanyol gribi İspanya’da başladı','e','Orada yalnız **yazıldı**.','Kimin basını özgürdü?'),
  ('🚢','Konvoy, tek tek gitmekten güvenlidir','d','Okyanusta üç kümeyi bulmak, altmış gemiyi bulmaktan zordur.','Kaç gemi battı iki denemede?'),
  ('📜','Osmanlı savaşa meclis kararıyla girdi','e','Bir avuç insan ve bir baskınla. Bakanların çoğu gazeteden öğrendi.','29 Ekim’de kim emir verdi?')),
 gez('Son tur','Dört yıl, sekiz nokta, beş soru. Hangisi nerede?',44,24,4300,'saray canakkale verdun kut brest compiegne mondros sarikamis',[
  ('Şoför yanlış sokağa saptı.','saray','Her şey burada başladı.','Balkanlar.'),
  ('Yirmi altı mayın.','canakkale','18 Mart 1915.','İki deniz arasındaki dar kapı.'),
  ('On dört saniyede bir kamyon, on ay.','verdun','300 bin ölü, aynı çizgi.','Fransa’nın doğusu.'),
  ('Rusya’nın savaştan çıktığı masa.','brest','3 Mart 1918.','Bugünkü Belarus sınırı.'),
  ('Sabah 05.10’da imza, 11.00’de sessizlik.','compiegne','Hitler 1940’ta Fransa’ya teslim belgesini **aynı vagonda** imzalatacak.','Paris’in kuzeyi.')],kisa=1),
 tani('Son iki soru',
  q3('Savaşın ilk günlerinde İngiliz bakan Grey pencereden bakıp “Avrupa’nın **lambaları sönüyor**; ömrümüzde yandığını göremeyeceğiz” dedi. Haklı mıydı?',dict(**GECE,**{f'l{i}':ob('daire',80+i*80,150,w=9,c='#ffd257' if i<2 else '#4a5270') for i in range(5)}),['Kendisi için evet','Hayır, savaş kısa sürdü','Hayır, şaka yapıyordu'],'1933’te öldü, yandığını görmedi. 1914 ile 1945’i **tek** bir uzun savaş sayan tarihçiler var: arada yirmi yıllık bir mola. Bir sonraki kurs o moladan başlayacak.',['','Dört yıl sürdü, arkası geldi.','Ağladığını yazar yanındakiler.']),
  q3('Bu kurstan tek bir cümle seç. Hangisi en çok **başka olaylarda** da işine yarar?',dict(a=kt(240,140,'bir cümle',260,90,'#fff1cc',z1=30)),['Freni olmayan plan tehlikelidir','Küçük gemi büyük gemiyi her zaman yener','Kış her zaman gelir'],'Tren tarifeleri, ittifaklar, “geç kalırsak” korkusu. **Fren** yapacak kimse kalmayınca, yanlış bir sokak yetti.',['','Nusret, gözlem sayesinde kazandı.','Bilmek de gerekiyordu.'])),tag='Yap')
