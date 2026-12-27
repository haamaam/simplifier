"""Gitar, ikinci yarı."""
from gitar1 import *

# ───────── 11
nota=D('nota','Sapın alfabesi',10,
 A('On iki basamak',
  T('Müzikte yalnız **on iki** nota var, sonra başa döner. Her perde bir basamak. Do, Do♯, Re, Re♯, Mi, Fa, Fa♯, Sol, Sol♯, La, La♯, Si… yine Do. **♯** (diyez): bir basamak tiz.',s=ob('gtsap',240,140,v='2,1,Do|2,2,Do♯|2,3,Re|2,4,Re♯|2,5,Mi|2,6,Fa|2,7,Fa♯|2,8,Sol',son=8)),
  T('Tek tuzak: **Mi ile Fa**, **Si ile Do** arasında diyez yok; yan yanalar. Piyanoda siyah tuşun olmadığı iki yer. Bunu bilirsen boş telden başlayıp her perdeyi **sayarak** bulursun.',s=dict(v='1,0,Mi,#2f7d43|1,1,Fa,#2f7d43|1,2,Fa♯|1,3,Sol|2,0,Si,#2f7d43|2,1,Do,#2f7d43|2,2,Do♯|2,3,Re'))),
 A('Neden öğreneyim?',
  T('Çünkü akorların adı, en kalın çalınan telin **notasıdır**. Kalın Mi’nin üçüncü perdesi Sol: Sol majör oradan başlar. Kalın iki teli ezberleyen, sapın **yarısını** okur.',s=ob('gtsap',240,140,v='6,0,Mi|6,1,Fa|6,3,Sol|6,5,La|5,0,La|5,2,Si|5,3,Do|5,5,Re')),
  T('On ikinci perdede her tel kendine **döner**: aynı ad, bir oktav tiz. Telin tam yarısıdır orası. Yarıya bölmek sesi bir oktav yükseltir: bunu Pisagor da tek telli bir aletle ölçmüştü.',yeni=1,a=ob('cizgi',50,140,x2=430,y2=140,c='#c9a24a',w=5),b=ob('cizgi',240,110,x2=240,y2=170,c='#c8372d',w=4),c=yazi(145,115,'yarısı',18,G1),d=yazi(335,115,'yarısı',18,G1),e=yazi(240,205,'12. perde: bir oktav',22,OR))),
 dict(t='gtnota',h='Hepsini bul',tur=[
  dict(b='İlk beş perdede **Do** kaç yerde? Boş tellerden sayarak hepsini bul: La telinde ve Si telinde başla.',nota=0,ex='Aynı Do, farklı yerlerde farklı **renk** taşır: kalın telde koyu, ince telde parlak. Usta, notayı seçtiği gibi **yerini** de seçer.'),
  dict(b='Şimdi **Sol**. Biri zaten boş duruyor.',nota=7,ex='Beş tane: iki Mi’nin üçüncü perdesi, Re’nin beşi, boş Sol. İki Mi teli aynı adları taşır: birini öğren, ikisini bil.')]),
 tani('Say ve bul',
  q3('La telinin **ikinci** perdesi Si. **Üçüncüsü** ne?',dict(s=ob('gtsap',240,140,v='5,0,La|5,2,Si|5,3,?,#c8372d')),['Do','Si♯, yani siyah tuş','Do♯'],'Si ile Do arası yalnız **bir** perde. Do majörün yüzük parmağı tam orada.',['','O iki notanın arasında boşluk yok.','Bir fazla saydın.']),
  q3('Basçı “**La’dan** giriyoruz” dedi. Kalın Mi telinde nereye bakarsın?',dict(s=ob('gtsap',240,140,v='6,0,Mi|6,5,?,#c8372d')),['Beşinci perde','Üçüncü perde','İkinci perde'],'Sapın yanındaki **ikinci nokta**. Akort ederken de oraya basmıştın: boş La ile aynıydı.',['','O Sol.','O Fa♯.'])),tag='Yap')
nota['steps'][2]['tur'][1]['ex']='Dört yerde: iki Mi’nin üçüncü perdesi, Re’nin beşinci perdesi ve boş Sol. İki Mi teli aynı adları taşır: birini öğren, **ikisini** bil.'

# ───────── 12
dort=D('dort','Dört akorun sırrı',10,
 A('Ev, yol, gerilim',
  T('Bir tonun yedi notası, yedi akoru var. Sol majörde: G, Am, Bm, C, D, Em… Birincisi **ev**: şarkı orada dinlenir. Beşincisi **gerilim**: eve dönmek ister. Dördüncüsü **gezinti**.',a=cb(70,70,'1','G  ev',c='#5fb36a',w=58),b=cb(170,120,'4','C  gezinti',c='#e0a030',w=58),c=cb(290,170,'5','D  gerilim',c='#c8553d',w=58),d=cb(400,95,'6m','Em  gölge',c='#8a9aba',w=58)),
  T('Akorlara harf yerine **sayı** ver: 1-5-6-4. Sol’de G-D-Em-C, Do’da C-G-Am-F. Şarkı aynı, yalnız **yüksekliği** değişti. Nashville’de stüdyo müzisyenleri notayı hâlâ böyle, sayıyla yazar.',yeni=1,a=kt(240,90,'1 – 5 – 6m – 4',330,64,'#fff1cc',z1=28),b=kt(125,190,'G  D  Em  C',210,60,'#dcefdf',z1=20),c=kt(355,190,'C  G  Am  F',210,60,'#dfe6f2',z1=20))),
 duy('Eve döndü mü?',
  dy('Dört akor. Sonunda **dinlendi mi**, asılı mı kaldı?',['a:320003','a:x32010','a:xx0232','a:320003'],['Dinlendi: eve geldi','Asılı kaldı'],'G – C – D – **G**: gerilimden eve. Binlerce şarkının son saniyesi.'),
  dy('Şimdi bunu dinle.',['a:320003','a:x32010','a:xx0232'],['Asılı kaldı','Dinlendi: eve geldi'],'**D**’de bıraktım. İçinden “ee?” dedin; kulağın kuralı çoktan biliyormuş.'),
  dy('Sonu beklenmedik.',['a:320003','a:x32010','a:xx0232','a:022000'],['Eve değil, gölgeye döndü','Eve döndü','Asılı kaldı'],'D’den G beklerken **Em** geldi. Adı aldatıcı bitiş: filmlerde “bitti” derken yeni sahne açar.',['','Son akor aydınlık değildi.','Duruldu, ama başka bir odada.'])),
 dict(t='gtakort',h='Bir minör daha',tur=[ak('Dm','D’nin üçgeni: ince Mi’de parmak **birinci** perdeye iner, Si 3 ve Sol 2 kalır. İki kalın tel yine susar.','Am, Dm, E: türkülerin üç ayaklı sehpası.'),ak('B7','Dört parmak birden: La 2, Re 1, Sol 2, ince Mi 2. Si boş, kalın Mi **susar**.','Mi’ye dönen gerilim. E – A7 – **B7**: blues’un üç akoru cebinde.')]),
 sar('On iki ölçü blues','1912’den beri aynı on iki ölçü: **E7** ev, **A7** gezinti, **B7** gerilim. Rock’n’roll bunun hızlısı.',80,('E7',16),('A7',8),('E7',8),('B7',4),('A7',4),('E7',8),kal='D-DUD-DU',soz='B7 gelince “bitiyor” hissini bekle: on iki ölçü biter, çember **yeniden** başlar.'),
 tani('Sayılarla düşün',
  q3('Şarkı C’de: **C – G – Am – F**. Solist “bir ses yukarı” dedi, D’ye. Sırayı sayıya çevir: 1-5-6-4. D’de ne olur?',dict(a=kt(240,140,'1 – 5 – 6m – 4  →  D’de ?',400,70,'#fff1cc',z1=24)),['D – A – Bm – G','D – G – Am – C','E – B – C♯m – A'],'D’den say: 1 D, 4 G, 5 A, 6 Bm. **Bm** bareli akor; on beşinci derste.',['','Yalnız ilk harfi değiştirdin.','O bir ses daha yukarısı.']),
  q3('Dört akorlu dizinin yüzlerce şarkıda aynı olması **çalıntı** mı?',dict(a=yazi(240,130,'1 – 5 – 6 – 4',46,OR)),['Hayır, ortak maldır','Evet, hepsi','Yalnız ilk şarkı çok ünlüyse'],'Korunan şey **ezgi** ve sözdür. Akor dizisi, dilin grameri gibi: herkes aynı kalıpla farklı şey söyler.',['','O zaman blues diye bir tür olmazdı.','Ün, hakkı değiştirmez.'])),tag='Yap')

# ───────── 13
kapo=D('kapo','Kapo: taşınabilir eşik',8,
 A('Bir mandal, yeni bir ton',
  F('**Kapo** sapa takılan bir kıskaç: bütün telleri aynı perdeden basar, yani eşiği **ileri taşır**. Sen bildiğin akorları basarsın, ses yükselir. “Hile” diyenlere aldırma; ustaların çantasında da var.','kapo'),
  T('Her perde bir basamak. İkinci perdeye kapo tak, **G** şeklini bas: duyulan **A**. Şekil elinde aynı, kulağa gelen iki basamak tiz.',yeni=1,a=kt(110,130,'elin\nG',130,90,'#dcefdf',z1=26),b=yazi(240,140,'+ 2 perde',22,OR),c=kt(370,130,'duyulan\nA',130,90,'#fff1cc',z1=26))),
 dict(t='gtkapo',h='Zor şarkıyı kolaylaştır',tur=[
  dict(b='Şarkı **A – E – F♯m – D**. F♯m bareli, zor. Kapoyu kaydır: elinle bastıklarının **hepsi** açık (yeşil) akor olsun.',ses=['A','E','F#m','D'],ex='G – D – Em – C: dört akorlu makine. Kapo 2, bin şarkının gizli ayarıdır.'),
  dict(b='**B – F♯ – G♯m – E**. Dördü de zor görünüyor.',ses=['B','F#','G#m','E'],ex='Dördüncü perdede yine aynı dört şekil. Zor ton yok; **yanlış yerdeki kapo** var.'),
  dict(b='**Fm – D♯ – C♯**. Karanlık bir film müziği.',ses=['Fm','D#','C#'],ex='Bir perde yeter: Em – D – C.')]),
 tani('Kapoyla',
  q3('Kapoyu taktın, akorlar **falsolu** duyuluyor.',dict(a=ob('resim',240,140,n='git-kapo',w=220,cer=1)),['Çubuğun dibine alırım','Daha çok sıkarım','Kapo bozuk, yenisini alırım'],'Parmak gibi: perdenin ortasına değil çubuğun **hemen arkasına**. Fazla sıkı kapo telleri çeker, sesi tizleştirir.',['','Sıktıkça falso artar.','Yeri değiştirince düzelir.']),
  q3('İki gitarcısınız. Biri açık **G** çalıyor. Öteki kapo 7 ile **C** şekli basıyor. Ne olur?',dict(a=kt(125,130,'kapo yok\nG',160,90,'#dcefdf',z1=24),b=kt(355,130,'kapo 7\nC şekli',160,90,'#fff1cc',z1=24)),['Aynı akor, biri koyu biri parlak','İki farklı ton, kavga','Biri ötekinin sesini tamamen susturur'],'C + 7 basamak = **G**. Kayıtlarda gitarların o “geniş” duyulması çoğu kez bu numaradır.',['','Say: Do’dan yedi basamak yukarı.','Farklı bölgelerdeler, yer açarlar.'])),tag='Yap')

# ───────── 14
arpej=D('arpej','Parmakla çalmak',10,
 A('Her parmağın bir teli var',
  F('**Francisco Tárrega**, 1800’lerin sonu: bugünkü klasik oturuşun ve parmak tekniğinin babası. Küçükken gözünü zedelemişti; babası “kör olursa müzikle geçinsin” diye derse verdi.','tarrega'),
  T('Kural: **p** (başparmak) üç kalın tel: 6, 5, 4. **i** Sol, **m** Si, **a** ince Mi. Elin teller üzerinde asılı durur; parmaklar avuca doğru, **küçük** hareketle çeker.',yeni=1,a=ob('gtsap',240,140,v='6,0,p,#5b6b8c|5,0,p,#5b6b8c|4,0,p,#5b6b8c|3,0,i|2,0,m|1,0,a')),
  T('Akorun seslerini sırayla çalmaya **arpej** denir; “arp gibi”. Sol el akoru tutar, sağ el damla damla döker. Aynı üç akor, bambaşka bir şarkı.',yeni=1,t=ob('gttabc',240,130,v='5,3 4,2 3,0 2,1 1,0 2,1 3,0 4,2',t='Do: p p i m a m i p'))),
 dict(t='gttab',h='Damla damla',tur=[
  dict(b='Sol elin **Am** tutuyor. Sağ el: p i m a m i. Tabı izle.',tab='5,0 3,2 2,1 1,0 2,1 3,2 5,0 3,2 2,1 1,0 2,1 3,2',bpm=150,son=5,ex='Altı vuruşluk salıncak. Başparmağı biraz **daha gür** çal: bas sesi yürüyüşü taşır.'),
  dict(b='**Yükselen Güneşin Evi**: sahibi bilinmeyen bir Amerikan türküsü. Am’den Do’ya, Re’ye.',tab='5,0 4,2 3,2 2,1 1,0 2,1 5,3 4,2 3,0 2,1 1,0 2,1 4,0 3,2 2,3 1,2 2,3 3,2',bpm=170,son=5,ex='1964’te bir İngiliz grubu bu arpejle listelerin başına oturdu. Düzenlemede yalnız **orgcunun** adı yazıldı; telifi de o aldı.')]),
 A('Serbest el',
  T('Tırnak mı, parmak ucu mu? Klasikçiler sağ elde **bir iki milimetre** tırnak bırakır: ses parlar. Çelik tel tırnağı yer; etle çalmak daha yumuşak. İkisi de doğru, sesini seç.',a=kt(125,130,'tırnak\nparlak',170,90,'#fff1cc',z1=24),b=kt(355,130,'et\nyumuşak',170,90,'#f2d9a8',z1=24)),
  T('Başparmak bir **davulcu** gibi dört vuruşu taşırken öteki parmaklar ezgiyi çalarsa tek gitar iki kişi olur. Adı Travis stili. Yavaş başla: önce başparmak tek başına **on dakika**, düşünmeden yürüsün.',yeni=1,a=kt(110,130,'p\ndavul',130,90,'#dfe6f2',z1=22),b=kt(270,130,'i m a\nezgi',150,90,'#fff1cc',z1=22),c=kt(410,130,'= 2',90,90,'#dcefdf',z1=26))),
 tani('Sağ el',
  q3('Arpej çalarken elin telden tele **zıplıyor**, sık sık yanlış tel.',dict(a=ob('gtsap',240,140,v='6,0,p,#5b6b8c|3,0,i|2,0,m|1,0,a')),['Parmaklar telinde beklesin','Hepsini başparmakla çalarım','Ele bakarak çalarım'],'Parmaklar çalmadan önce tellerin üstünde **hazır** durur: bir daktilo gibi. Zıplayan el, yerini bulmaya çalışan eldir.',['','Hız sınırın yarıya iner.','Bakmak ilk gün olur; sonra göz sol ele gerek.']),
  q3('Sessiz bir şarkıda solist fısıldıyor. **Pena** mı, parmak mı?',dict(a=yazi(240,130,'fısıltı',40,G1)),['Parmak, ses yumuşar','Sert pena, sesi bastırsın','Hiç çalmam'],'Eşlik, solistin **altında** yürür. Aynı akoru arpejle çalınca söze boşluk kalır.',['','Sözü kimse duymaz.','Bazen o da doğru cevaptır!'])),tag='Yap')

# ───────── 15
bare=D('bare','Fa duvarı',10,
 A('Herkesin takıldığı yer',
  F('**Bare**: işaret parmağı altı teli birden yatırarak basar; parmağın **kapo** olur. Gitarı bırakanların önemli bölümü burada, Fa majörde bırakır. Oysa mesele güç değil, **açı**.','bare'),
  T('Neden zor? Fa birinci perdede: eşiğin dibinde tel en **gergin** yerindedir. Aynı şekli beşinci perdede bas, yarı güçle çıkar. Önce orada öğren, sonra yavaş yavaş aşağı in.',yeni=1,a=cb(130,170,'1. perde','zor',c='#c8553d'),b=cb(250,110,'3. perde','orta',c='#e0a030'),c=cb(370,70,'5. perde','kolay',c='#5fb36a')),
  T('Üç numara: işaret parmağını düz değil, hafif **yan** yatır (kemik tarafı). Güç koldan gelsin, başparmaktan değil. Temiz basman gereken yalnız kalın Mi ve **iki ince** tel; ortayı öteki parmaklar basıyor.',yeni=1,s=sm(*AK['F'],t='F'))),
 dict(t='gtakort',h='Dolambaçlı yol, sonra kapı',tur=[
  ak('Fmaj7','Bare yok: ince Mi **boş**, Si 1, Sol 2, Re 3; iki kalın tel susar. Çoğu şarkıda F’nin yerine geçer.','Adı “Fa majör yedi”. Biraz düşlü duyulur; kimse “yanlış” demez.'),
  ak('F','Bütün kapı: birinci perdede **altı tel**, üstüne Mi majörün şekli. Kalın Mi 1, La 3, Re 3, Sol 2, Si 1, ince Mi 1.','Bak: altındaki şekil **E**. İşaret parmağın eşik oldu, Mi’yi bir perde taşıdın.'),
  ak('Bm','Bu kez **Am** şekli, ikinci perdede: La 2, Re 4, Sol 4, Si 3, ince Mi 2. Kalın Mi susar.','Am’nin eşiğini iki perde taşıdın: La + 2 = **Si** minör.')]),
 A('İki şekil, yirmi dört akor',
  T('E şekli: kökü **kalın Mi** telinde. Üçüncü perdede Sol, beşincide La, yedincide Si majör. Am şekli: kökü **La** telinde. Sapın alfabesini öğrenmenin ödülü bu.',a=ob('gtsap',240,140,v='6,1,F|6,3,G|6,5,A|6,7,B|6,8,C|5,3,Cm,#2f76a8|5,5,Dm,#2f76a8|5,7,Em,#2f76a8',son=8)),
  T('Elektro gitarda çoğu kez yalnız **iki kalın tel** yeter: kök ve beşlisi. Adı **power akor**, yazısı G5. Ne majör ne minör; bozuk sesle gür. Rock’ın duvarı bundan örülür.',yeni=1,s=sm('355xxx','134000',t='G5: güç akoru'))),
 tani('Duvarın önünde',
  q3('Üç haftadır F çıkmıyor, şarkıların hepsinde F var, canın **sıkıldı**.',dict(s=sm(*AK['F'])),['Fmaj7 ile çalmayı sürdürürüm','F çıkana dek hiç şarkı çalmam','Gitarı bırakırım'],'Bare kası **altı sekiz haftada** gelir. O arada müzik durmasın; müzik durursa kas da gelmez.',['','En çok böyle bırakılır.','Duvarın öbür yanında yirmi dört akor var.']),
  q3('Bare basınca **avuç içi**, başparmağın dibi ağrıyor.',dict(a=kt(125,130,'başparmakla\nsıkmak',180,90,'#f6d9cf',z1=20),b=kt(355,130,'kolun ağırlığıyla\nçekmek',180,90,'#dcefdf',z1=18)),['Kolumla geriye çekerim','Dişimi sıkar, devam ederim','El egzersiz yayı alırım'],'Dene: başparmağını sapa **değdirmeden** bare bas. Çıkıyorsa doğru yoldasın; güç kolun ağırlığından.',['','Kiriş ağrısı haftalar sürer.','Güç eksik değil, yanlış yerde.'])),tag='Yap')

# ───────── 16
penta=D('penta','Beş notayla doğaçlama',10,
 A('Yanlış nota yok',
  T('Yedi notadan “kavgacı” ikisini at: kalan beşi, **pentatonik**. Çin’de, Afrika’da, İskoçya’da, Anadolu’da ayrı ayrı bulunmuş. Bu beşini hangi sırayla çalarsan çal, akorun üstünde **uyar**.',a=yazi(240,120,'La  Do  Re  Mi  Sol',32,OR),b=yazi(240,180,'La minör pentatonik',20,G1)),
  T('Gitarda bir **kutu**: beşinci perdede işaret parmağın, her telde iki nota. 1. parmak 5. perde, 3. parmak 7., 4. parmak 8. Kırmızılar **La**: ev.',yeni=1,a=ob('gtsap',240,140,v='6,5,La|6,8,Do,#2f76a8|5,5,Re,#2f76a8|5,7,Mi,#2f76a8|4,5,Sol,#2f76a8|4,7,La|3,5,Do,#2f76a8|3,7,Re,#2f76a8|2,5,Mi,#2f76a8|2,8,Sol,#2f76a8|1,5,La|1,8,Do,#2f76a8',son=8))),
 dict(t='gttab',h='Kutunun içinde',tur=[
  dict(b='Kutuyu **yukarı** çık. Her telde iki nota.',tab='6,5 6,8 5,5 5,7 4,5 4,7 3,5 3,7 2,5 2,8 1,5 1,8',bpm=150,son=8,ex='Günde beş kez çık in. Bir hafta sonra parmakların kendi bulur.'),
  dict(b='Küçük bir **soru cevap**: ilk yarı sorar, ikinci yarı eve döner.',tab='3,5 3,7 2,5 3,7 3,5,2 3,7 3,5 4,7,3',bpm=130,son=8,ex='Konuştun: “geliyor musun?” … “geldim.” İyi solo hızlı parmak değil, **cümle** kurmaktır.')]),
 dict(t='gtdogac',h='Şimdi sen',b='Eşliği başlat, ışıklı notalardan **istediğini** çal. Acele etme: bir cümle, bir nefes. Kırmızı La’da dinlen.',akor=[['Am',AK['Am'][0],4],['G',AK['G'][0],4],['F',AK['F'][0],4],['E',AK['E'][0],4]],bpm=84,kal='D-DUD-DU',son=8,kok=9,kutu='6,5 6,8 5,5 5,7 4,5 4,7 3,5 3,7 2,5 2,8 1,5 1,8'),
 A('Neden bazen “olmuyor”?',
  T('En sık hata: **durmamak**. Şarkıcı nefes alır; parmak almaz. Kuralı koy: dört nota çal, dört nota **sus**. İkincisi: hep kutunun başından başlamak. Ortadan gir.',a=kt(125,130,'dıgıdıgıdıgı',190,80,'#f6d9cf',z1=22),b=kt(355,130,'cümle … nefes',190,80,'#dcefdf',z1=22)),
  T('Türküler çoğu kez pentatonik değildir: **perdeler arasında** sesler vardır, bağlamanın fazladan perdeleri onlar için. Gitarda o sesleri **teli gererek** ya da perdesiz sapla bulursun.',yeni=1,a=ob('resim',240,140,n='git-ogur',w=260,cer=1))),
 tani('Solo sırası sende',
  q3('Grup sekiz ölçü solo verdi. **Heyecandan** her şeyi ilk iki ölçüde çaldın, altı ölçü kaldı.',dict(a=yazi(240,130,'6 ölçü daha…',34,K)),['Tek bir notayı uzatırım','Aynısını daha hızlı çalarım','Durur, gülümserim'],'B.B. King bir notayla salonu ayağa kaldırırdı. Şüphedeysen şarkının **ezgisini** çal: herkes onu biliyor.',['','Hız, söyleyecek sözün kalmayınca bağırmaktır.','İki ölçü olur; altı ölçü uzun.']),
  q3('Şarkı **Em**. Am kutusunu biliyorsun, beşinci perdede. Nereye kaydırırsın?',dict(a=ob('gtsap',240,140,v='6,5,La|6,0,Mi,#2f76a8',son=8)),['On ikinci perdeye','Yedinci perdeye, iki nokta öteye','Üçüncü perdeye'],'Kutunun evi kalın Mi telindeki kök. Mi: boş tel ve **on ikinci** perde. Şekil aynı, yer başka.',['','O Si minör olurdu.','O Sol minör.'])),tag='Yap')

# ───────── 17
teknik=D('teknik','Sol elin süsleri',9,
 B('kartlar','Beş küçük hareket',
  ZZ('Çekiçleme','Notayı çal, sonra başka parmağı telin üstüne **çekiç** gibi indir: pena vurmadan ikinci ses. Tabda h: 5h7.',i='hammer-on',t=ob('gttabc',240,130,v='3,5 3,7',t='5 h 7')),
  ZZ('Çekme','Tersi: parmağı kaldırırken teli hafifçe **aşağı çek**. Tabda p: 7p5. İkisi birlikte, tek pena vuruşuyla dört nota demektir.',i='pull-off',t=ob('gttabc',240,130,v='3,7 3,5',t='7 p 5')),
  F('Parmağı kaldırmadan **kaydır**: ses akar. Tabda eğik çizgi: 5/7. Parmağa cam ya da metal boru takarsan perdeler ortadan kalkar: slayt gitar. Boru telin **tam çubuğun üstünde** durur, basmaz.','slayt','Kaydırma','slide'),
  ZZ('Germe','Teli yukarı **it**: tel gerilir, ses tizleşir, ağlar. Üç parmakla it, bilekten çevir. Hedef notayı önce duy, sonra ona **kadar** ger; yarısı falso.',i='bend',a=ob('cizgi',60,170,x2=200,y2=170,c='#c9a24a',w=5),b=ob('cizgi',200,170,x2=280,y2=110,c='#c9a24a',w=5),c=ob('cizgi',280,110,x2=420,y2=170,c='#c9a24a',w=5)),
  ZZ('Boğma','Sağ elinin kenarını köprünün **üstüne** koy: teller tok, kısa çıkar. Rock’ta “çuka çuka”, sessiz çalışmanın da yolu.',i='palm mute',**gt('kopru'))),
 duy('Hangisi?',
  dy('Bir nota, sonra ses **aktı**, durmadan yükseldi.','s:3,5,7,kay',['Kaydırma','Çekiçleme','Boğma'],'Arada bütün sesleri duydun: **kaydırma**.',['','Çekiçlemede ses birden sıçrar.','Boğmada ses kısalır.']),
  dy('Bu kez ikinci ses **birden** geldi, pena yoktu.','s:3,5,7,cek',['Çekiçleme','Kaydırma','Germe'],'**Çekiçleme**: iki ayrı basamak.',['','Akmadı, sıçradı.','Geri inmedi.']),
  dy('Ses yükseldi, orada kaldı, sonra **geri indi**.','s:2,8,10,ger',['Germe','Kaydırma','Çekiçleme'],'**Germe**: insan sesine en çok benzeyen hareket. Gitarı “ağlatan” o.',['','Geri inişi duydun mu?','İkinci basamak değil, bir eğri.']),
  dy('Kısa, tok, sıra sıra.','m:6,0 6,0 5,2 6,0 6,0 5,3 6,0 5,2',['Boğma','Germe','Çekiçleme'],'**Boğma**: tel çalıyor ama çınlamıyor.',['','Ses eğilmedi.','Her notada pena vardı.'])),
 A('Titreşim: imza',
  T('**Vibrato**: basılı parmağı hafifçe sallamak. Uzun notayı canlı tutar. Her gitarcının vibratosu **parmak izi** gibidir: kimi dar ve hızlı, kimi geniş ve ağır. Bir notadan tanınan gitarcı, bununla tanınır.',a=yazi(240,130,'~~~~~~~',60,OR)),
  T('Süsün kuralı baharatınki: **az**. Her notayı geren solo, her kelimeyi bağıran konuşmacıdır. Bir cümlede bir süs; en önemli heceye.',yeni=1,a=yazi(240,130,'bir cümle, bir süs',30,G1))),
 tani('Uygula',
  q3('Bir tam ses gerdin, ama **falsolu**: hedefe varmıyor.',dict(a=cb(150,120,'vardığın','biraz pes',c='#c8553d'),b=cb(330,150,'hedef','',c='#5fb36a')),['Önce hedef notayı dinlerim','Daha hızlı ve sert gererim','Teli gevşetirim'],'7’yi gerip 9’un sesine çıkacaksan önce **9’a bas**, kulağına koy. Germek kas değil, kulak işidir.',['','Hızlı falso, yine falso.','O zaman bütün gitar bozulur.']),
  q3('Çekiçleme sesin **çok cılız**.',dict(p=ob('gtparmak',240,130,yer=0.1)),['Hızla ve dik inerim','Daha çok bastırırım','Penayı sert vururum'],'Güç değil **hız**: çekiç küçük ama çabuktur.',['','Yavaş basmak telin titreşimini söndürür.','İkinci ses penadan değil, parmaktan gelecek.'])),tag='Yap')

# ───────── 18
elektro=D('elektro','Fişe takınca',9,
 A('Mıknatıslı kulak',
  F('**Manyetik**: çevresine binlerce tur bakır sarılmış mıknatıslar. Üstünde titreyen **çelik** tel, telde küçük bir akım doğurur. Köprüye yakın olan parlak, sapa yakın olan yuvarlak duyulur. Naylon telle çalışmaz.','manyetik'),
  F('O cılız akımı **amfi** büyütür. Tarihteki en güzel kaza: amfiyi fazla açınca ses **bozuldu**, tırnaklandı, uzadı. 1950’lerde bazıları hoparlörünü jiletle yardı. Bozuk ses bir türün adı oldu.','amfi')),
 B('kartlar','Ayağının altındaki kutular',
  ZZ('Sürüş (overdrive, distortion)','Dalganın tepesini **keser**: ses kalınlaşır, uzar. Bozuk sesle dolu akor çamurlaşır; o yüzden iki telli güç akoru kullanılır.',i='tırnaklı ses',a=ob('eldalga',130,130,s=0.7,tip='ac',t='temiz'),b=ob('eldalga',355,130,s=0.7,tip='ac',kes=4,c='#c8553d',t='tepesi kesik')),
  ZZ('Yankı (delay)','Çaldığını saniyenin yarısı sonra **geri söyler**. Tek gitar iki kişi olur. Süreyi şarkının hızına ayarla, yoksa kavga eder.',i='geri söyleyen',a=yazi(240,130,'la  la  la',44,OR)),
  ZZ('Oda (reverb)','Banyoda söylüyormuşsun gibi: ses bir **mekâna** yerleşir. En sessiz ama en çok kullanılan efekt.',i='mekân',a=yazi(240,130,'((( ♪ )))',50,MV)),
  ZZ('Vah','Ayağınla sallanan pedal: sesin parlaklığını açıp kapar; gitar **konuşur**.',i='vah vah',a=ob('resim',240,140,n='git-pedal',w=300,cer=1))),
 fms('Sıra önemli','Gitardan amfiye kutular bu sırayla dizilir. Şunlar **başa** mı, **sona** mı?',[('b','Başa'),('s','Sona')],
  ('🎚️','Akort aleti','b','Temiz sinyal ister. Üstelik basınca gitarı **susturur**: şarkı arasında sessiz akort.','Hangisi temiz ses ister?'),
  ('🔥','Sürüş','b','Yankıdan **önce**: önce sesi kur, sonra çoğalt.','Yankıyı bozarsan ne olur?'),
  ('🏔️','Oda (reverb)','s','Oda en dıştadır: hiç kimse odayı **bozmaz**.','Gerçekte ses en son nerede çınlar?'),
  ('🗣️','Yankı (delay)','s','Odadan hemen önce. Sürüşün önüne koyarsan yankılar **çamura** döner.','Yankıların temiz mi olsun?')),
 tani('Kablo takılı',
  q3('Evde çalarken harika duyulan ses, provada davulun yanında **kayboldu**.',dict(a=cb(150,60,'evde orta sesler','az'),b=cb(330,150,'provada gereken','çok',c='#e0a030')),['Orta sesleri açarım','Bozukluğu sonuna açarım','Bası açarım'],'Gitarın evi **orta** seslerdir. Tek başına güzel duyulan “oyuk” ses, grupta bas ile zilin arasında ezilir.',['','Daha çok bozuk, daha az net.','O bölge basçının.']),
  q3('Amfiden sürekli **vızıltı** geliyor; tellere **dokununca** azalıyor.',dict(**gt('delik','elektro')),['Çoğu kez olağan bir şey','Gitar elektrik kaçırıyor, atarım','Hoparlör patlak'],'Tek bobin, çevredeki elektriği de **duyar**. Çift bobinliler (humbucker) bunu birbirine karşı sarılıp susturur. Dokununca **karıncalanıyorsan** ise dur: prizin toprağına baktır.',['','Karıncalanma yoksa tehlike yok.','Patlak hoparlör cızırdar, vızıldamaz.'])),tag='Öğren')

# ───────── 19
usta=D('usta','Altı telin yolculuğu',9,
 B('zaman','Uddan sahneye',
  F('Kısa saplı, perdesiz, yarım armut gövdeli. Araplarla 8. yüzyılda **Endülüs’e** girdi. “Lavta” ve İngilizce “lute” sözcükleri **el-ud**’dan gelir.','ud','Ud'),
  F('1500’ler İspanya’sı. **Vihuela**: gitar gibi yassı, uda benzer akortlu. Gitar o sırada dört çift telli, sokak çalgısıydı; soylular vihuelayı severdi. Sokak kazandı.','vihuela','1500’ler'),
  F('Marangoz **Antonio de Torres** gövdeyi büyüttü, kapağı inceltti. Sesi kapağın verdiğini göstermek için yanları **mukavvadan** bir gitar yaptı: güzel çalıyordu. Bugünkü klasik gitar onun kalıbı.','torres','1850’ler'),
  F('Paris. 18 yaşında karavanı yandı, sol elinin iki parmağı **kullanılmaz** oldu. Doktorlar gitarı bırak dedi. İki parmakla sololarını yeniden kurdu ve Avrupa cazını yarattı: **Django Reinhardt**.','django','1930’lar'),
  F('Kilisede ilahi söyleyen bir kadın, elinde elektro gitar, 1945’te listelere girdi. **Sister Rosetta Tharpe**: Elvis de, Chuck Berry de onu dinleyerek büyüdü. Rock’n’roll’un ninesi.','tharpe','1945'),
  F('**Jimi Hendrix**, solak; sağlak gitarı **ters çevirip** çaldı. Nota okumazdı. Ünlü olduğu yalnız **dört yıl** sürdü; gitarcılar o dört yılı hâlâ çözmeye çalışıyor.','hendrix','1967')),
 A('Bizim taraf',
  F('**Anadolu rock**: 1960’larda Altın Mikrofon yarışması “türküyü Batı çalgısıyla çal” dedi. Cem Karaca, Moğollar, Erkin Koray, Selda. **Barış Manço** bağlamayla elektro gitarı aynı sahneye koydu. Bugün dünya DJ’leri o plakları arıyor.','manco'),
  F('**Erkan Oğur**, 1976: gitarın perdelerini söktü. Türkülerin perdeler arasındaki seslerini **perdesiz** klasik gitarla çaldı; çalgıyı dünyaya tanıtanlardan oldu. Bu fotoğrafta elinde kopuz.','ogur')),
 dict(t='gttab',h='Bir riff yaz tarihe',tur=[dict(b='Dört notayla akılda kalan bir **riff** (dönen kısa ezgi). Bunu ben uydurdum; ünlü olması senin elinde.',tab='6,0 6,3 5,0,2 6,0 6,3 5,1 5,0,2 6,0 6,3 5,0 6,3 6,0,2',bpm=150,son=5,ex='Riff’in sırrı **tekrar** ve boşluk. Telefonuna kaydet: kendi dört notanı bul, bir hafta boyunca değiştirme.')]),
 tani('Hikâyeden pay',
  q3('Django iki parmakla, Hendrix ters gitarla, Oğur perdesiz. **Ortak** olan ne?',dict(a=kt(100,130,'2 parmak',130,70,'#fff1cc'),b=kt(240,130,'ters',110,70,'#dfe6f2'),c=kt(385,130,'perdesiz',130,70,'#dcefdf')),['Engelden kendi seslerini kurdular','Hepsi konservatuvarlıydı','Hepsi çok pahalı gitarlar kullandı'],'“Benim parmaklarım kısa” diyorsan: kısa parmakla **senin** sesin çıkacak.',['','Hiçbiri değildi, Oğur dışında.','Django’nunki ödünçtü.']),
  q3('Bir plakta “gitar” sesi var ama perdeler arasında **kayıyor**, bağlama gibi. Hangi ihtimaller?',dict(a=ob('resim',240,140,n='git-slayt',w=260,cer=1)),['Slayt, germe ya da perdesiz gitar','Yanlış akort','Kayıt eskimiş, plak yavaş dönüyor'],'Üçü de aynı kapıyı açar: **iki basamağın arasını**. Batı piyanosunda olmayan odaları.',['','Bütün şarkı boyunca aynı yere kaymazdı.','Diğer çalgılar temiz.'])),tag='Öğren')

# ───────── 20
bakim=D('bakim','Tel değiştirmek ve bakım',9,
 dict(t='isle',h='Telleri değiştir',b='Çelik telli akustik gitar. Yeni takım, tel sarma kolu, kargaburnu. **Sırayla**.',a=dict(**gt('tel'),y=yazi(240,250,'eski, kararmış teller',18,G1)),**{'is':[
  dict(t='Teli burgudan iyice gevşet',ok='Tel yumuşadı. Gergin teli kesmek **kamçıdır**: gözüne gelir, sap da birden boşalır.',a=dict(y=dict(t='gevşek'))),
  dict(t='Köprüdeki pimi çıkar, teli al',er='Gergin telin pimi çıkmaz; zorlarsan kırılır.',ok='Kargaburnuyla dik çektin, pim çıktı.',a=dict(g=dict(vur='kopru'),y=dict(t='pim çıktı'))),
  dict(t='Sapı kuru bezle sil',er='Eski tel üstündeyken perdelerin arası temizlenmez.',ok='Yılda bir iki kez koyu ağaç sapa **bir damla** limon yağı da sürülür. Verniklilere değil.',a=dict(g=dict(vur='sap'),y=dict(t='temiz sap'))),
  dict(t='Yeni telin halkasını deliğe koy, pimi bastır, teli yukarı çek',er='Önce eskisi çıkmalı, sap silinmeli.',ok='Halka kapağın altına **dayandı**. Çekmezsen gererken pim fırlar.',a=dict(g=dict(vur='kopru'),y=dict(t='pim oturdu'))),
  dict(t='Burguda iki üç tur bırak, sar',er='Köprü tarafı tutmadan burguyu çevirirsen boşa döner.',ok='Az tur kayar, çok tur esner: **iki üç** tur, aşağı doğru.',a=dict(g=dict(vur='burgu'),y=dict(t='2–3 tur'))),
  dict(t='Akort et, çekiştir, yeniden akort et',er='Tel sarılmadan akort tutmaz.',ok='Üçüncü turda oturdu. Fazla uçları **kes**: açıkta kalan uç parmak deler.',a=dict(g=dict(vur='tel'),y=dict(t='yeni ses!')))]},ex='Naylon telde köprüde pim yok, **düğüm** var: fotoğraf çekip aynısını at. Çelik teli klasik gitara asla takma: çekişi köprüyü söker.'),
 A('Ağaç nefes alır',
  T('Gitarın düşmanı **kuruluk**: kışın kalorifer yanında kapak çatlar, perdelerin ucu elini tırmalar. En iyisi %45–55 nem. Kılıfında dursun; petekten, güneşli camdan, araba bagajından uzak.',a=cb(110,60,'%20','çatlar',c='#c8553d'),b=cb(240,130,'%50','mutlu',c='#5fb36a'),c=cb(370,170,'%80','şişer',c='#4d8fb0')),
  F('Sarımlı kalın teller kirle **ağırlaşır**, ses matlaşır. Çaldıktan sonra kuru bezle bir kez sil: teller iki kat uzun yaşar. Haftada her gün çalan iki üç ayda bir, az çalan altı ayda bir değiştirir.','tel')),
 tani('Atölyede',
  q3('Yazın bütün gün **arabada** kaldı. Akşam köprünün arkası hafifçe kabarmış.',dict(**gt('kopru')),['Gevşetir, ustaya götürürüm','Üstüne ağırlık koyarım','Çalmaya devam ederim, kendi iner'],'70 dereceye çıkan bagajda **tutkal** yumuşar. Telleri gevşetmek yükü alır; usta yeniden yapıştırır.',['','Ağırlık kapağı da çökertir.','Bir gece fırlayabilir.']),
  q3('Teller yıldan yıla **yükseldi**, basmak zorlaştı. Bir arkadaş “sapın içindeki demiri çevir” dedi.',dict(**gt('sap')),['Ustaya götürürüm','Kendim çeviririm, tam tur','İnce tel takarım, geçer'],'**Sap demiri** (truss rod) sapın eğrisini ayarlar. Fazlası sapı kırar. Bak, öğren; ilkini ustanın yanında yap.',['','Bir tur, bir gitar.','Biraz rahatlatır, eğriyi düzeltmez.'])),tag='Yap')

# ───────── 21
calis=D('calis','Günde on beş dakika',9,
 A('Az, sık, amaçlı',
  T('Haftada bir üç saat değil, **her gün on beş dakika**. Beyin öğrendiğini uykuda yerleştirir: yedi gece, bir geceden iyidir. Gitarı kılıfta değil **sehpada**, gözünün önünde tut: en büyük engel fermuardır.',a=cb(150,60,'haftada 1 × 105 dk','1 gece'),b=cb(330,170,'7 × 15 dk','7 gece',c='#5fb36a')),
  T('Dağılım: 1 dk akort, 3 dk örümcek, 5 dk **tek** zor yer, 5 dk şarkı, 1 dk serbest. “Tek zor yer” bölümü seni ilerletir; “şarkı” bölümü seni **ertesi güne** getirir. İkisinden de vazgeçme.',yeni=1,a=cb(70,20,'akort','1',w=54),b=cb(160,60,'ısınma','3',w=54),c=cb(250,120,'zor yer','5',c='#c8553d',w=54),d=cb(340,120,'şarkı','5',c='#5fb36a',w=54),e=cb(430,20,'serbest','1',w=54))),
 karar('Üçüncü ay',
  dict(z='Pazar akşamı',b='İki haftadır **ilerlemiyorsun** gibi. Aynı üç şarkı, aynı takılmalar. Kılıfın fermuarı kapalı.',a=dict(**ODA,a=kisi(150,240,c='#4a6a8a',yuz='uzgun',t='sen'),b=kt(340,160,'kılıf',110,130,'#33353d',tc='#fff',z1=20)),
   o=[['İlk haftadan kalan kaydı dinlerim','“Bu **ben** miydim?” Duramadan gülümsedin. İlerleme aynada değil, kayıtta görünür.'],['Yeni gitar bakarım','İlanlarda iki saat geçti. Gitar değişse de **sağ elin** aynı kalacak.']]),
  dict(z='Doğum günü masası',b='Arkadaşın gitarı uzattı: “Çalsana!” Üç şarkı biliyorsun, ellerin **titriyor**.',a=dict(b=None,k=ob('kalabalik',340,240,n=5,w=26)),
   o=[['En kolayını, yavaş, iki kıta çalarım','Kimse Am’deki cızırtıyı duymadı. İkinci nakaratta **söylediler**. O gece yarım yıllık çalışmaya bedel.','son','İlk konser'],['“Daha hazır değilim”','Bir yıl sonra da öyle hissedeceksin. Hazır olmak, **çalarak** olur.','son','Gelecek sefer']]),
  ex='Titreyen ele çare: ilk şarkı, **uykunda** çalabildiğin olsun. Ve yavaş başla; heyecan zaten hızlandıracak.'),
 A('Yolun haritası',
  T('**Üç ay**: altı akor, iki ritim, beş şarkı. **Altı ay**: bare, kapo, arpej. **Bir yıl**: pentatonik, bir grupla prova. Bu yalnız bir ortalama; on dört yaşındaki komşunla **yarışma**.',a=cb(110,60,'3 ay','5 şarkı'),b=cb(240,115,'6 ay','bare'),c=cb(370,170,'1 yıl','grup',c='#5fb36a')),
  T('Öğretmen şart mı? Değil; ama **ilk ay** iki üç ders, yanlış duruşu yıllarca taşımaktan kurtarır. Sonra kendi başına gidersin, takılınca bir ders daha.',yeni=1,a=kt(240,130,'ilk ay: 2–3 ders',300,80,'#fff1cc',z1=28))),
 tani('Plan yap',
  q3('Yalnız **on dakikan** var, dört işten birini seçeceksin. Yarın akşam Am–F geçişli bir şarkı çalacaksın.',dict(a=yazi(240,130,'10 dakika',44,OR)),['Am–F geçişini döndürürüm','Bütün şarkıyı üç kez çalarım','Yeni bir şarkıya başlarım'],'On dakika = yüz elli geçiş. Şarkının **%5’ini** çalıştın ama takılan %5’ini.',['','Geçişi on iki kez denemiş olursun.','Yarın iki yarım şarkın olur.']),
  q3('Metronomda 80’de kusursuz çalıyorsun, 90’da **dağılıyor**.',dict(a=cb(150,130,'80','temiz',c='#5fb36a'),b=cb(330,150,'90','dağınık',c='#c8553d')),['Üçer üçer çıkarım','90’da ısrar ederim','80’de kalırım, yeter'],'El **küçük** adımı fark etmez. Bir de hile: 100’ü dene, dağıl, sonra 90’a dön; yavaş gelecek.',['','Dağınıklığı ezberlersin.','Dinleyen de sıkılır, sen de.'])),tag='Öğren')

# ───────── 22
sinav=D('sinav','Sahne sırası sende',11,
 dict(t='gtakort',h='Resme bakmadan',tur=[ak('Am','Yalnız adını veriyorum. Kalın Mi **susar**.','İlk haftadan.'),ak('G','Sıradaki. Altı tel de çalınır.','Üç köşe.'),ak('D','Son. Yalnız dört ince tel.','Üçgen.')]),
 duy('Kulak sınavı',
  dy('Dört akor. Sonunda ne oldu?',['a:x32010','a:133211','a:320003','a:x32010'],['Eve döndü','Asılı kaldı','Gölgeye döndü'],'C – F – G – **C**. 1-4-5-1: gerilimden eve.',['','Son akor ilkiyle aynıydı.','Son akor majördü.']),
  dy('Akor tel tel çalınıyor. Hangisi **sustu**?','h:x3z010',['Re teli','La teli','Hepsi temiz'],'Orta parmak yatık kalmış: **Re** sustu. Do majörde en sık olan budur.',['','İlk duyduğun La teliydi ve temizdi.','İkinci ses “tık” dedi.']),
  dy('Son: hangi süs?','s:1,5,8,ger',['Germe','Boğma','Çekiçleme'],'**Germe**, hem de bir buçuk ses.',['','Çınladı.','Akarak yükseldi.'])),
 dict(t='gtvurus',h='Evrensel desen, gerçek hızda',tur=[dict(b='Deseni artık biliyorsun. Bu kez **75**. İstersen hızı düşür.',kal='D-DU-UDU',bpm=75,akor=AK['G'][0],ex='Buna dört akor ekle: işte konser.')]),
 sar('Son şarkı','**Em – C – G – D**. Eşliği başlat, “Gitar sende”ye bas, kendi gitarınla ya da mırıldanarak bitir. Bu, senin sahnen.',84,('Em',4),('C',4),('G',4),('D',4),soz='Takılırsan durma: bir sonraki akorda **yetiş**.'),
 fms('Doğru mu, efsane mi?','Altı cümle.',[('d','Doğru'),('e','Efsane')],
  ('👐','Kısa parmakla gitar çalınmaz','e','Django iki parmakla çaldı. Gereken **açı**, uzunluk değil.','Kim iki parmakla çalıyordu?'),
  ('🎼','Nota bilmeden iyi gitarcı olunur','d','Tab, akor resmi ve kulak yeter. Nota bilmek ise kapı **açar**.','Hendrix okuyor muydu?'),
  ('📅','Haftada bir uzun çalışmak, her gün kısa çalışmaya denktir','e','Uyku öğretir: yedi gece.','Beyin ne zaman yerleştirir?'),
  ('🔧','Yeni tel takılınca akort çabuk bozulur','d','Esniyor. Çekiştir, akort et, tekrar.','İki günlük teli hatırla.'),
  ('🎸','Kapo kullanmak acemiliktir','e','Şarkıyı sese uydurur, gitara yeni **renk** verir.','İki gitar aynı akoru nasıl farklı çaldı?'),
  ('😖','Bilek ağrısı normaldir, alışılır','e','Parmak ucu sızlar; bilek **ağrımaz**. Dur, duruşu düzelt.','Hangi ağrı normaldi?')),tag='Yap')
