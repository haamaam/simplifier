"""İstanbul 1453: derinleştirme (27 Aralık 2026). istanbul-1453.py bunu içeri alır."""
from ortak import *
from osmanli_ortak import harita,DENIZ,M
F=FF('fet-')
OS='#c8963a'
H=harita({},[q for q in DENIZ if q[0].startswith(('Akd','Kar','Ege','Adr'))])
def hr(b,en=40,boy=28,km=1800,**k): return M(b,en,boy,km,**k)
DZ=dict(zf=ob('fon',240,145,z=-9,c='#cfe0e8'),zz=ob('zemin',240,240,z=-8,c='#5f8aa0'))
SHR=lambda **k:ob('fsehir',240,145,**k)

# ───────── eski kuşatmalar
eski=D('eski','Yirmi denemenin dersi',10,
 B('zaman','Kim geldi, neden döndü?',
  ZZ('626','Avarlar karadan, İranlılar Boğaz’ın karşısından. İki ordu **buluşamadı**: aradaki suya Bizans gemileri hâkimdi. Ders: donanman yoksa kara ordusu surun dibinde bekler.',s=SHR(kamp=1,b=1,ad=1)),
  F('717–718, Arap ordusu ve donanması. Boruyla püskürtülen, suda sönmeyen bir ateş gemileri yaktı: **Rum ateşi**. Tarifi o kadar iyi saklandı ki bugün de bilinmiyor. Kış, açlık ve Bulgar akınları gerisini getirdi.','ates','717'),
  F('**1204**. Tek başarılı giriş, yine Hristiyan bir ordudan: Dördüncü Haçlı Seferi. Venedik gemileri Haliç zincirini aştı, alçak **deniz surlarına** tırmandılar. Bu yağma şehrin belini kırdı. Tablo, 1840, Delacroix.','latin','1204'),
  F('1394’ten başlayarak **Yıldırım Bayezid** sekiz yıl yolu kesti; şehir açlıktan düşmek üzereydi. 1402’de Timur, Ankara’da Bayezid’i yendi. Konstantinopolis elli yıl daha yaşadı.','bayezid','1394–1402'),
  ZZ('1422','II. Mehmed’in babası **II. Murad** denedi: birkaç top, kuleler, büyük bir hücum. İki buçuk ay sonra kardeşinin isyanı yüzünden çekildi. O yılın topları surda ancak çentik açıyordu.',s=SHR(kamp=1,t1=1,ad=1))),
 fms('Her kuşatmada ne eksikti?','Üç eksik, dört kuşatma. Mehmed’in listesi buradan çıkıyor.',[('d','Deniz'),('t','Top'),('z','Zaman')],
  ('🏹','626: Avarların karadan ordusu var, suyu geçecek gemisi yok','d','Şehir denizden beslendi, ordular **birleşemedi**.','İki ordu neden buluşamadı?'),
  ('🔥','717: Donanma var ama yakılıyor, kış bastırıyor','d','Su yolu yine açık kaldı: tahıl gelmeyi sürdürdü.','Yanan neydi?'),
  ('⚔️','1402: Abluka sekiz yıl sürdü, Ankara’dan kötü haber geldi','z','Kuşatma sürerken **başka bir düşman** geldi. Ders: önce komşularla barış.','Bayezid’i kim durdurdu?'),
  ('🧱','1422: Hücum güçlü, sur sapasağlam','t','Otuz yılda top bambaşka bir şey oldu.','Sur neden açılmadı?')),
 A('Mehmed’in dört işareti',
  T('Listeyi sen de çıkardın: suyu kes, komşuyu sustur, suru yıkacak topu bul, **çabuk** bitir. 1451–52’de Macarlarla üç yıllık, Venedik’le ticaret anlaşması imzaladı; Mora’ya ordu yolladı ki yardım gelmesin.',a=kt(130,90,'suyu kes',180,64,'#dfe6f2',z1=24),b=kt(350,90,'komşuyu sustur',180,64,'#dcefdf',z1=20),c=kt(130,195,'topu bul',180,64,'#f6d9cf',z1=24),d=kt(350,195,'çabuk bitir',180,64,'#fff1cc',z1=24)),
  hr('Hazırlık haritada: Edirne’den yol, Gelibolu’dan donanma, Boğaz’da kale, Mora’da ikinci bir ordu. Şehir, düğüm atılmadan önce **halkanın** içinde kalıyor.',en=39.6,boy=26.4,km=1150,yeni=1,yaz='Edirne@26.56,41.68|İstanbul@28.98,41.02|Gelibolu@26.67,40.41|Mora@22.3,37.6',oklar='26.8,41.6 27.8,41.4 28.7,41.1:#c8963a:6|26.9,40.4 27.8,40.7 28.8,40.9:#2f76a8:6|25.6,41 23.8,39.6 22.6,38.2:#c8963a:5')),
 tani('Geçmişten ders',
  q3('1452’de Mehmed’e akıl veren bir vezirsin. Macar kralı barış istiyor, **ağır** bir ticaret ayrıcalığı karşılığında. Ne dersin?',dict(**ODA,a=ob('belge',240,140,w=150,h=150,t='barış',z1=24)),['Ver: iki yıl sessizlik yeter','Reddet: önce onu yenelim','Oyala, cevap verme'],'Bayezid’i surdan değil **arkadan** vurdular. Mehmed ayrıcalıkları cömertçe dağıttı, hepsini sonra geri aldı.',['','İki cephe, iki yarım ordu.','Cevapsız elçi, düşmana dönüşür.']),
  q3('Sur bin yıl dayandı. 1453’te değişen **sur mu, saldıran mı**?',dict(a=ob('fsur',240,150,ad=1)),['Saldıran: barut büyüdü','Sur: yıllardır onarılmamıştı, çürümüştü','İkisi de aynıydı, şans'],'Surlar 1440’larda onarılmıştı bile. Ama 5. yüzyılın duvarı 5. yüzyılın silahına göre yapılmıştı.',['','Son imparator parasını oraya harcadı.','Şans bir gün sürer, elli üç gün değil.'])),tag='Öğren')

# ───────── kimler
kimler=D('kimler','Masadaki sekiz kişi',10,
 B('kartlar','Surların dışı',
  F('**II. Mehmed**, 21. Tahta ilk kez 12 yaşında oturdu, vezirler babasını geri çağırdı. O günü unutmadı. Geceleri surların planını çizdiği, uyuyamadığı anlatılır. Madalya otuz yıl sonrasından.','madalya','Sultan','21 yaşında'),
  ZZ('Çandarlı Halil Paşa','Sadrazam; ailesi dört kuşaktır devleti yönetiyor. **Kuşatmaya karşı**: “Bütün Hristiyanları başımıza toplarız.” Rakipleri onun Bizans’tan rüşvet aldığını söyler. Mehmed’i tahttan indiren de oydu.',i='ihtiyatlı',**ODA,a=kisi(240,c='#6b5a3a',sakal=1,sapka='sarik',sc='#f4efe2',t='sadrazam')),
  ZZ('Zağanos Paşa','Savaş yanlısı, sonradan Müslüman olmuş, sultanın lalası. Galata tarafını ve **gemilerin** tepeden geçişini o yönetti. Meclisteki kavga: Halil ile Zağanos.',i='atılgan',**ODA,a=kisi(240,c='#8a2c2c',sakal=1,sapka='sarik',sc='#f4efe2',t='vezir'))),
 B('kartlar','Surların içi',
  F('**Konstantinos Paleologos**, 48. Dul, çocuksuz, borçlu. Şehri bırakıp Mora’da yaşayabilirdi; her öneriyi geri çevirdi. Son imparator olacağını biliyor muydu? Büyük olasılıkla **evet**.','konst','İmparator','48 yaşında'),
  ZZ('Loukas Notaras','Şehrin en zengini, donanma komutanı. Ona atfedilen söz: “Latin külahı görmektense **Türk sarığı** görmeyi yeğlerim.” Söylediği kuşkulu; ama halkın çoğu böyle düşünüyordu.',i='büyük dük',**ODA,a=kisi(240,c='#4a3a6a',sakal=1,t='Notaras')),
  ZZ('Giovanni Giustiniani','Cenevizli sur ustası. Kendi parasıyla **700 asker** getirdi; karşılığı Limni adası olacaktı. Kara surunun en zayıf yerini kendi istedi.',i='Cenevizli',a=ob('fsur',240,150,set=1)),
  F('**Kardinal İsidoros**, Papa’nın elçisi. Kiev’den Roma’ya uzanan bir hayat. 200 okçu getirdi, Ayasofya’da birleşmeyi ilan etti. Düşüş günü giysisini bir ölüyle değiştirip **kaçtı**; kellesi diye başkasınınki gezdirildi.','isidor','Kardinal','Papa’nın adamı')),
 fms('Kim söylerdi?','Cümleyi sahibine ver.',[('h','Halil Paşa'),('z','Zağanos'),('n','Notaras'),('g','Giustiniani')],
  ('🕊️','“Kuşatmayı kaldıralım; Batı’dan ordu gelirse iki ateş arasında kalırız.”','h','Fetihten birkaç gün sonra tutuklandı, **idam edildi**: bir sadrazamın ilk idamı.','Kim baştan karşıydı?'),
  ('⚡','“İskender dünyayı daha az askerle aldı. Devam!”','z','26 Mayıs meclisinde sözü o kazandı.','Kim savaş istiyordu?'),
  ('⛪','“Papa’ya boyun eğmektense…”','n','Fetihten sonra sultanla görüştü; birkaç gün içinde **öldürüldü**. Nedeni kaynağa göre değişir.','Halkın Latin kinini kim dile getiriyor?'),
  ('🧱','“Taş yerine toprak yığın. Yumuşak duvar gülleyi yutar.”','g','Elli gün boyunca seti her gece yeniden kurdurdu.','Sur ustası kim?')),
 tani('Kişiler ve kararlar',
  q3('Halil Paşa’nın kuşatmaya karşı çıkması onu **hain** mi yapar?',dict(**ODA,a=kisi(150,c='#6b5a3a',sakal=1,sapka='sarik',sc='#f4efe2',t='Halil'),b=ob('balon',330,100,t='Riskli.')),['Hayır, ihtiyat da bir görüştür','Evet, sultana karşı çıktı','Evet, sonunda idam edildi'],'Ceza suçun kanıtı değildir. Kaybetselerdi tarih onu **haklı çıkan** diye yazacaktı.',['','Danışman bunun için var.','Galip gelen tarafın kararı o.']),
  q3('Notaras’ın ünlü sözünü yalnız **Dukas** yazıyor, orada değildi, Notaras’ı da sevmezdi. Bu sözü nasıl anlatırsın?',dict(a=ob('belge',240,140,w=170,h=150,t='Dukas',z1=24)),['“Ona atfedilen bir söz”','“Notaras’ın son sözü”','Hiç anlatmam, çünkü kesin yalandır'],'Şüpheli söz çöpe atılmaz: o dönemde **neye inanıldığını** gösterir.',['','Kesin değil, son sözü de değil.','Kesin yalan olduğunu da bilmiyoruz.'])),tag='Öğren')

# ───────── hisar
hisar=D('hisar','Boğaz’a kilit',9,
 A('Neden tam orası?',
  F('Karşı kıyıda altmış yıldır bekleyen bir kule vardı: **Anadoluhisarı**, Yıldırım Bayezid’den. Tek kıyı yetmiyordu. Mehmed’in adamları Boğaz’ı boydan boya ölçtü. Aranan üç şey: dar su, **alçak kıyı**, yakın taş.','anadolu'),
  T('Topu kuleye değil **suyun kıyısına** koydular. Gülle yukarıdan suya girer; kıyıdan ise suyu sıyırarak, sekerek gider ve geminin **su kesimini** vurur. Geminin zayıf yeri orasıdır.',yeni=1,**DZ,a=ob('fkadirga',330,222),b=ob('fkule',80,240,h=130,duv=90),c=ok(180,226,262,222,w=6))),
 dict(t='fhhisar',h='Kaleyi sen yerleştir',tur=[
  dict(b='Top yaklaşık **700 metre** atıyor. Geçen gemi karşı kıyıya yaslanır. Tek kıyıdan bütün suyu kapatacağın yeri bul. (Genişlik, görünsün diye büyütüldü.)',is_='yer',menzil=700,ex='Bugünkü **Rumelihisarı**: genişlik 660 metre. İkinci Köprü de aynı dar yere yapıldı. Boğaz’ın kuzeyindeki öteki dar yer bile bir kilometre.'),
  dict(b='Akıntıyla gelen gemi menzilde **yedi dakika** kalır; topu doldurmak daha uzun sürer. Yani her top **bir kez** atar, onda bir vurur. %90 güvence için en az kaç top?',is_='top',hedef=90,ex='**22 top**. Tek dev top kale kurtarmaz; çok sayıda ucuz top kurtarır. Donanmalar bunu iki yüz yıl sonra keşfedip yan yana dizdi.')]),
 A('Dört ayda bir kale',
  T('Nisan–ağustos 1452. Üç büyük kule, üç vezire verildi: Halil, Zağanos, Saruca. Kim önce bitirecek? Mehmed **yarıştırdı**. Yıkık kiliselerin sütunları bile taş oldu; bugün duvarda seçilir.',a=ob('fkule',110,240,h=150,t='Saruca'),b=ob('fkule',240,240,h=130,t='Zağanos'),c=ob('fkule',370,240,h=160,t='Halil')),
  F('Kasım 1452: Venedikli kaptan **Antonio Rizzo** durmadı. Bir gülle gemiyi batırdı; tayfa kıyıda yakalandı, öldürüldü. Haber Venedik’e ulaştığında anladılar: Karadeniz’in tahıl yolu artık başkasının.','hisar')),
 tani('Kilidin mantığı',
  q3('Bir kaptan geceleyin, ışıksız, akıntıyla geçmeyi deniyor. Kalenin buna karşı en iyi **ucuz** önlemi?',dict(**GECE,a=ob('fkule',90,240,h=120),b=ob('fkadirga',330,240)),['Karşı kıyıda ateş yakmak','Daha büyük bir top daha döktürmek','Suya taş atmak'],'Karşıda ateş yanarsa gemi **gölge** olur. İki kıyıda iki kale bu işe de yarıyordu.',['','Görmediğini büyük topla da vuramazsın.','Derinlik yetmiş metre.']),
  q3('Rumelihisarı bir kaledir ama asıl silahı nedir?',dict(a=ob('resim',240,140,n='fet-hisar',w=270,cer=1)),['Gemiyi durdurup kâğıt sorması','Kulelerinin yüksekliği','İçindeki binlerce asker'],'Duran gemi **vergi** öder, yükünü gösterir. Kale bir gümrük kapısıydı; top yalnız cezası.',['','Yükseklik gösteriş ve gözcü için.','Garnizon yaklaşık 400 kişiydi.'])),tag='Yap')
for q in hisar['steps'][1]['tur']: q['is']=q.pop('is_')

# ───────── ikmal
ikmal=D('ikmal','Ordunun midesi',9,
 A('Seksen bin kişi, on beş bin at',
  T('Tarih kitabı “ordu yürüdü” der. Yürüyen şey bir **şehirdir**: fırıncı, nalbant, terzi, imam, cerrah. Günde 64 ton ekmeklik, 60 ton arpa. Açlık, içeridekiler kadar dışarıdakileri de vurur.',a=cb(130,90,'insan','64 t',c='#c98a3a'),b=cb(250,84,'at','60 t',c='#8a7a4a'),c=cb(370,174,'günde','124 t',c='#c8553d')),
  T('Edirne 230 kilometre. Öküz günde 15 kilometre yürür: gidiş dönüş **bir ay**. Araba başına yarım ton. Bir gemi aynı sürede bin kat taşır. Bu yüzden Mehmed’in ilk işi donanma oldu.',yeni=1,**DZ,a=kt(110,90,'1 araba\n0,5 ton / ay',180,80,'#fff1cc',z1=20),b=kt(350,90,'1 gemi\n480 ton / ay',190,80,'#dfe6f2',z1=20),g=ob('gemi',350,246,s=1.2,an='salla'))),
 dict(t='fhikmal',h='55 günü çıkar',b='Sultanın yazıcısısın. Araba, gemi ve önceden depo: üçünü ayarla. Ambar **hiç** sıfırın altına inmesin, hazine 2.200’ü aşmasın.',para=2200,ex='Çözüm gemide ve **depoda**. Gerçekte de bahardan önce tahıl yığıldı, vergisi toplandı; Gelibolu’dan gemiler düzenli geldi. Ekmek yetti, hastalık da çıkmadı: az konuşulan bir başarı.'),
 B('kartlar','Çadır kentte bir gün',
  ZZ('Su','Dereler az. Kuyu kazılır, sakalar taşır. Tuvalet çukuru kuyudan **uzağa**: bunu bilmeyen ordular düşmandan çok ishalden ölürdü.',i='kuyu ve çukur',**KIR,a=ob('kalabalik',240,240,n=9)),
  ZZ('Ücret','Yeniçeriye **ulufe**: üç ayda bir maaş. Sipahi toprağının gelirinden gelir. Gönüllü başıbozuk ise yağmayı bekler; ilk dalgada onlar yürüdü.',i='kim neden geldi?',a=cb(130,60,'yeniçeri','maaş'),b=cb(250,100,'sipahi','toprak'),c=cb(370,150,'başıbozuk','yağma',c='#c8553d')),
  ZZ('Haber','Atlı ulak Edirne’ye bir buçuk günde varır. Surun önündeki bir söylenti, bir haftada Balkanlar’da **isyan** olabilir. O yüzden her zafer büyütülerek yazılırdı.',i='ulak',a=ok(100,150,380,150,'Edirne: 1,5 gün',w=6)),
  ZZ('Barut','Güherçile, kükürt, odun kömürü. Büyük top tek atışta yaklaşık **yarım ton** gülle fırlatır. Barut ıslanırsa iş biter: yağmurlu geceler savunanın dostuydu.',i='karışım',a=kt(110,140,'güherçile\n%75',130,90,'#f4efe2',z1=20),b=kt(250,140,'kömür\n%15',120,90,'#8a8580',z1=20),c=kt(385,140,'kükürt\n%10',120,90,'#fff1a8',z1=20))),
 tani('Ambar memuru',
  q3('40. gün. Komutan “asker aç değil, **ekmek payını artıralım**, moral düzelsin” diyor. Ambarda on günlük var.',dict(a=cb(150,60,'ambar','10 gün'),b=cb(330,90,'kalan','15+ gün',c='#c8553d')),['Önce gemi gelsin, sonra','Artır: hücum yakında','Atların payını kesip askere ver'],'Hesap **en kötü** güne göre yapılır. Zaten 47. günden sonra mecliste “dönelim” sözünü açlık değil yorgunluk açtırdı.',['','“Yakında” bir tarih değil.','Aç at top çekemez, sipahi savaşamaz.']),
  q3('Şehrin içi daha mı kolay doyuyordu? 50 bin kişi, limanı **zincirli**, dışarıda Osmanlı donanması.',dict(s=SHR(z=1,d=1,ad=1)),['Surun içinde tarla vardı ama az','Hayır, hiçbir şey yetişmiyordu','Evet, Venedik her hafta yolladı'],'Boş mahalleler **bostana** dönmüştü. Yine de mayısta ekmek dağıtımına kurul kuruldu; nöbet yerinden evine ekmek götürmek için ayrılanlar oluyordu.',['','Sur içi yarı köydü.','Bir gemi bile gelmedi; 20 Nisan’dakiler son oldu.'])),tag='Yap')

# ───────── haber
haber=D('haber','Yetişmeyen yardım',9,
 A('Bir mektup kaç günde gider?',
  hr('Konstantinopolis’ten Venedik’e deniz yolu bir ay kadar. Konstantinos’un **ocakta** yazdığı mektup şubatta okunur; gemiler ancak nisanda hazırlanır.',en=41.2,boy=20.6,km=1900,yaz='Venedik@12.33,45.43|Roma@12.5,41.9|İstanbul@28.98,41.02|Eğriboz@23.6,38.46',cizgi='28.6,40.8 26,40 24.3,37.6 22.6,36.2 20.6,37.4 18.8,40.2 15.6,43.2 12.6,45.2:#2f76a8:4:1'),
  T('Kuşatma haberi yolculukta yaşlanır. Venedik Senatosu **19 Şubat’ta** yardım kararı aldı, sonra ödemeyi, komutanı, güzergâhı tartıştı. Filo mayıs sonunda Ege’deydi, **rüzgâr bekliyordu**.',yeni=1,a=cb(90,40,'ocak','mektup'),b=cb(190,70,'şubat','karar'),c=cb(290,110,'nisan','para'),d=cb(390,160,'29 Mayıs','Ege’de',c='#c8553d'))),
 soh('Venedik, mart 1453','Senatör Marco','kırmızı cüppeli, iki gemisi Karadeniz’de çalışıyor; bu kişi kurgu',
  ['Sen Konstantinopolis’ten gelen elçisin. Bana açık söyle: şehir **düşer mi**?',('Yardım gelmezse, evet','“Dürüstsün. Geçen elçi ‘asla’ demişti; ona beş gemi bile vermedik.”'),('Asla, surlar bin yıllık','“O zaman gemiye ne gerek var?” Salonda güldüler.')],
  ['Yollarsak sultan Venedikli tüccarları **hapseder**, limanlarını kapatır. Zararı kim karşılar?',('Şehir düşerse o liman zaten onun','Notunu aldı. “İşte bu cümleyi oylamadan önce tekrarla.”'),('Tanrı karşılar','“Tanrı bankamızda hesap açmadı.”')],
  ['Papa gemilerin parasını **bizden** istiyor, biz ondan. İkisi de sırayla bekliyor.',('Sen önce iki gemi çıkar, o utansın','İki kadırga çıktı. Üçüncüsü tartışılırken nisan bitti.'),('Papa’yı beklerim','“Biz de. Beklemek konusunda ustayız.”')],
  ['Son soru. Cenevizliler Galata’da sultana **tarafsızlık** sözü vermiş. Onlar kazanırken biz niye savaşalım?',('Sonra sıra herkese gelir','Haklı çıktın: on yıl sonra Venedik, Osmanlı’yla **on altı yıl** savaştı.'),('Onları da ikna edin','“Bir Venedikliden Ceneviz’i sevmesini istiyorsun.”')]),
 A('Ortak malın kaderi',
  T('Herkes yardımdan yanaydı, herkes **önce ötekinin** gitmesini bekledi. Adı ortak eylem sorunu: apartmanda bozulan asansör gibi. Yararı hepsine, bedeli ilk adım atana.',a=kisi(90,c='#8a2c3a',t='Papa'),b=kisi(200,c='#2f5a8a',t='Venedik'),c=kisi(310,c='#3f6a4a',t='Macaristan'),d=kisi(410,c='#8a6a3a',t='Aragon')),
  T('Haberi alınca ne oldu? Şehir düştükten **bir ay sonra**, 29 Haziran’da Venedik’te mektup okundu; tanıklar salonda ağlayanlar olduğunu yazar. Yardım filosu daha dönmemişti.',yeni=1,**DZ,a=ob('gemi',240,250,s=1.8,an='salla'))),
 tani('Geç kalan',
  q3('Apartmanda çatı akıyor. Herkes “**önce ötekiler** versin” diyor. Venedik’ten öğrendiğin en işe yarar adım?',dict(a=ob('ev',240,240,s=2)),['Son gün ve pay yazılı olsun','Herkese sırayla kızmak','En üst kata bırakmak'],'Bekleyeni harekete geçiren öfke değil, **tarih ve tutar**dır. Senato “yardım edelim” dedi, “şu gün şu para” diyemedi.',['','Utanç bir kez işler.','Çatı herkesin; su hepsine iner.']),
  q3('3 Mayıs’ta gizlice çıkan küçük tekne yirmi gün yardım aradı, bulamadı. Tayfaya “**dönmeyelim**, şehir bitti” diyen oldu. Ne yaptılar?',dict(**DZ,a=ob('gemi',240,250,s=1.2,an='salla')),['Döndüler: imparatora haber sözü vermişlerdi','Venedik’e kaçtılar','Osmanlı’ya teslim oldular'],'On iki kişi, öleceklerini bilerek **geri girdi**. Barbaro yazar: imparator her birine tek tek teşekkür edip ağladı.',['','Yol açıktı, gitmediler.','Yakalanmadan zinciri geçtiler.'])),tag='Öğren')

# ───────── içeride
iceride=D('iceride','İçeride, mayıs ayı',9,
 A('Surun arkasında bir mahalle',
  F('Sur içinin çoğu bostan ve yıkıntı; dolu olan on üç kadar mahalle, aralarında duvarlar. Evden sura **yürüyerek** gidip geliniyor. Bugün de surun dibinde aynı bostanlar ekiliyor.','bostan'),
  F('Su sorun değildi: Roma’dan kalma kemerler ve yer altı **sarnıçları**. Yerebatan’ın kuyusundan sarkıtılan kovaya bazen balık takılırdı. Şehir susuzluktan değil, **insansızlıktan** düştü.','sarnic')),
 B('zaman','Kötü işaretler haftası',
  ZZ('22 Mayıs','Dolunay gecesi ay **kararmaya** başladı, üç saat ince bir hilal kaldı. Şehirde eski bir kehanet vardı: “Ay göğün ortasında kararınca…” Bugün hesaplıyoruz: o gece gerçekten **parçalı ay tutulması** oldu.',zf=ob('fon',240,145,z=-9,c='#141b30'),a=ob('daire',240,130,w=56,c='#f4e8b8'),b=ob('daire',222,122,w=52,c='#3a2f2a')),
  ZZ('25 Mayıs dolayı','Meryem ikonası sokaklarda gezdirilirken **düştü**, kaldıramadılar. Ardından öyle bir dolu ve sağanak ki alayı dağıttı, çocukları su sürükledi.',**GECE,a=ob('kalabalik',240,240,n=14)),
  ZZ('26 Mayıs','Sabah şehir **yoğun sis** içinde uyandı; mayısta görülmez. “Tanrı gidişini gizliyor” dediler. Bazı bilim insanları uzaktaki bir yanardağ patlamasını işaret eder; kanıtlanmış değil.',zf=ob('fon',240,145,z=-9,c='#cfd3d6'),a=ob('cami',240,240,s=1.2,min=0,o=0.35)),
  ZZ('O gece','Ayasofya’nın kubbesinde **ışıklar** dolaştı. İki taraf da gördü, iki taraf da kendine yordu. Fırtına sonrası sivri uçlarda parlayan elektrik, Aziz Elmo ateşi, olabilir.',**GECE,a=ob('cami',240,240,s=1.3,min=0),b=ob('daire',240,96,w=9,c='#8fd0ff'))),
 karar('Fırıncı Anna',
  dict(z='12 Mayıs',b='Anna’sın: Lykos vadisine yakın bir fırının var, iki çocuğun, surda nöbet tutan bir **kocan**. Kurul un payını kesti: günde yarım çuval. Kuyruk uzuyor.',a=dict(zf=ob('fon',240,145,z=-9,c='#e6dcc8'),zz=ob('zemin',240,240,z=-8,c='#a89f8c'),a=kisi(120,c='#8a5a6a',kad=1,sapka='esarp',sc='#4a5f8a',t='Anna'),k=ob('kalabalik',340,240,n=9)),
   o=[['Önce sura giden ekmeği ayırırım','Kuyruktakiler homurdandı, ama nöbetçiler evlerine **koşmayı** bıraktı. Sur dolu kaldı.'],['Gelene veririm, biten biter','Öğlene ekmek bitti. O gece üç nöbetçi ailesine yemek aramaya gitti.']]),
  dict(z='18 Mayıs',b='Giustiniani her gece **toprak ve çalı** taşıyacak gönüllü istiyor: kadınlar, çocuklar, rahipler. Sırtında çocuk uyuyor.',a=dict(k=None,a=dict(yuz='uzgun'),s=ob('fsur',330,190,s=0.55,set=1)),
   o=[['Çocukları komşuya bırakır, giderim','Sabaha kadar fıçı doldurdun. Şafakta duvar yine **ayaktaydı**; kimse nasıl olduğunu anlamadı.'],['Fırın sönmesin, kalırım','Ekmek de duvardır. İki yüz kişi senin ekmeğinle taş taşıdı.']]),
  dict(z='28 Mayıs, akşam',b='Yarın hücum var, herkes biliyor. Ayasofya’da Latin ve Ortodoks **yan yana** son ayinde. Kayınbiraderin limandaki bir Ceneviz gemisinde iki yer bulmuş.',a=dict(s=None,a=dict(yuz='saskin'),c=ob('cami',330,240,s=1.2,min=0)),
   o=[['Çocukları gemiye bindirir, kalırım','Gemi öğleye doğru zinciri aşıp kaçtı: o gün kurtulan birkaç bin kişiden ikisi onlar.','son','Gemi'],['Hep birlikte ayine giderim','Yüz yıllık küslük bir akşamlığına bitti. Sabah kapılar kırıldığında **oradaydınız**.','son','Ayasofya']]),
  ex='Anna kurgu; un kurulu, gece taşıyanlar, son ayin ve kaçan gemiler tanıkların yazdığı şeyler.'),
 tani('İşaret mi, haber mi?',
  q3('Aynı ışığı iki taraf da gördü, ikisi de “**bizim için**” dedi. Bu ne öğretir?',dict(**GECE,a=ob('cami',240,240,s=1.3,min=0),b=ob('daire',240,96,w=9,c='#8fd0ff')),['İşaretin anlamını bakan koyar','Işık gerçekten Osmanlı’yı seçti','Kimse bir şey görmedi, uyduruldu'],'Olay gerçek, **yorum** taraflı. Mehmed’in kampında da korku vardı; hocası “müjde” diyerek yatıştırdı.',['','Kazanan sonradan öyle anlatır.','İki düşman tanık aynı şeyi yazıyor.']),
  q3('Tutulmayı **bugün** nasıl doğruluyoruz?',dict(zf=ob('fon',240,145,z=-9,c='#141b30'),a=ob('daire',240,130,w=56,c='#f4e8b8'),b=ob('daire',222,122,w=52,c='#3a2f2a')),['Ay’ın yörüngesini geriye hesaplayarak','Surların fotoğrafına bakarak','Kehanet kitabından'],'Gökyüzü tarihçinin **saatidir**: tanığın verdiği gün tutuyorsa öteki sözlerine güven artar.',['','1453’te fotoğraf yok.','Kehanetler çoğu kez olaydan sonra yazılır.'])),tag='Yap')

# ───────── ertesi
ertesi=D('ertesi','Haziranın ilk haftası',9,
 A('Karşı kıyı: Galata',
  F('Haliç’in öbür yanı, Ceneviz kenti Galata. Resmen **tarafsızdı**: gündüz sultana yağ sattı, gece şehre haber ve adam taşıdı. Şimdi kapısında anahtarla bekliyor.','galata'),
  T('**1 Haziran 1453** ahitnamesi: evleriniz, dükkânlarınız, kiliseleriniz sizin; vergi ödeyeceksiniz; yeni kilise yok, surlarınız **alçaltılacak**. Rumca yazıldı; bir nüshası bugün Londra’da.',yeni=1,a=ob('belge',240,140,w=190,h=180,t='ahitname',muhur=1,z1=26))),
 B('kartlar','Dört yol',
  ZZ('Kaçanlar','Osmanlı denizcileri yağmaya koşunca Haliç’teki on beş yirmi gemi zinciri kesip çıktı. Üst üste binmiş **birkaç bin** kişi. Girit’e, Sakız’a, Venedik’e.',i='gemiyle',**DZ,a=ob('gemi',160,250,s=1.2,an='salla'),b=ob('gemi',330,250,s=1.4,an='salla')),
  ZZ('Satılanlar','Otuz bine yakın esir. Zengini fidye ödedi, yoksulu Edirne ve Bursa pazarlarında **satıldı**. Kardinaller, manastırlar yıllarca para toplayıp geri almaya çalıştı.',i='esir',**ODA,a=ob('kalabalik',240,240,n=14)),
  ZZ('Yerinde kalanlar','Bazı mahalleler kapısını kendisi açıp **teslim** oldu; oralar yağmalanmadı, kiliseleri kaldı. Bu yüzden Samatya’da, Fener’de kiliseler uzun süre Rumlarda kaldı.',i='teslim olan',a=ob('ev',150,240,s=1.3),b=ob('ev',320,240,s=1.3)),
  ZZ('Yazanlar','Sfrantzes esir düştü, ailesini kaybetti, serbest kalıp keşiş oldu, **anılarını** yazdı. Bildiğimiz cümlelerin çoğu, böyle birkaç kişinin kaleminden.',i='tanık',a=ob('belge',240,140,w=170,h=160,t='anılar',z1=26))),
 A('İki idam',
  T('Sadrazam **Halil Paşa** tutuklandı, kırk gün sonra öldürüldü. Dört kuşaklık bir vezir ailesinin gücü bitti; sultan bundan sonra vezirlerini çoğu kez saraydan yetişen **kendi adamlarından** seçti.',**ODA,a=kisi(240,c='#6b5a3a',sakal=1,sapka='sarik',sc='#f4efe2',yuz='uzgun',t='Halil Paşa')),
  T('**Notaras** ise önce şehrin yöneticisi yapılacaktı. Birkaç gün sonra oğullarıyla idam edildi. Batılı yazarlar zalimlikle açıklar, Osmanlı kaynakları güvensizlikle: iki taraf iki hikâye.',yeni=1,a=kt(130,140,'Batılı yazarlar\n“zalimlik”',190,90,'#f6d9cf',z1=20),b=kt(350,140,'Osmanlı kaynakları\n“tedbir”',200,90,'#dcefdf',z1=20))),
 tani('Belgeyi oku',
  q3('Ahitname Galata’ya kiliselerini bırakıyor ama **surlarını alçalttırıyor**. Sultan neyi hedefliyor?',dict(a=ob('resim',240,140,n='fet-galata',w=190,cer=1)),['Ticaret sürsün, savunma bitsin','Cenevizliler hemen şehri terk etsin','Taşları kendi sarayına alsın'],'Zengin ama **savunmasız** bir liman. Tüccar kalır, komutan gider.',['','Kalmalarını istedi; vergiyi onlar ödüyor.','Taş yan kazanç; asıl mesele kapı.']),
  q3('Bir mahallede fetihten **eski** bir kilise bugün de kilise. En olası açıklama?',dict(a=ob('ev',240,240,s=1.8)),['Mahalle teslim olmuştu','Osmanlılar onu hiç görmedi','Sonradan izinle yapıldı'],'Kural: zorla alınan yerde yağma, teslim olan yerde **söz**. Yüzyıllar sonra mahkemede bile bu kural hatırlatıldı.',['','Şehrin ortasında bir yapı.','O zaman fetihten eski olmazdı.'])),tag='Öğren')

# ───────── kur
kur_=D('kur','Boş şehri doldur',10,
 A('Bir başkent nasıl kurulur?',
  F('Ocak 1454. Sultan, Papa’ya karşı çıkmış bir keşişi köle olarak satıldığı evden buldurdu, **patrik** yaptı: Gennadios. Rumlar için bir mesaj: dönün, kiliseniz var. Batı için de: birleşme bitti.','gennadios'),
  F('Su: Roma’dan kalan **Bozdoğan Kemeri** onarıldı, çeşmeler yeniden aktı. Susuz mahalleye kimse gelmez. Bugün altından geçtiğin kemer, dördüncü yüzyıldan beri çalıştı.','kemer'),
  F('Merkez: 1463–1470’te Fatih Camii; çevresinde sekiz medrese, hastane, aşevi, çarşı. Bir **külliye** mahalleyi yanında getirir. İlk cami 1766 depreminde yıkıldı; gördüğün sonradan yapılan.','fatihcami')),
 A('Sürgün: zorla komşu',
  T('Gönüllü az gelince emir çıktı: Karaman’dan, Bursa’dan, Trabzon’dan, Mora’dan **sürgün**. Aksaray mahallesi Aksaraylılardan, Çarşamba Çarşambalılardan adını aldı. Bazıları ilk fırsatta kaçtı.',a=kt(110,80,'Aksaray',150,60,'#fff1cc',z1=22),b=kt(110,170,'Çarşamba',150,60,'#dcefdf',z1=22),c=kt(110,240,'Balat',150,50,'#dfe6f2',z1=22),d=ok(200,160,320,160,w=6),e=ob('cami',400,240,s=0.8)),
  T('Bir ara vergiye **kira** eklediler: “bedava” denilen evler için para istendi. Halk ayaklandı, şehir yine boşaldı, karar geri alındı. İnsan çağırmak kolay, **tutmak** zor.',yeni=1,**ODA,k=ob('kalabalik',240,240,n=14,c='#8a5a4a'))),
 dict(t='fhkur',h='24 yılın var',b='Sultanın imar emirisin. Her dört yılda **iki iş** seç. Suyu ve işi olmayan şehir insan tutmaz. 1477’ye kadar **16 bin hane**.',hedef=16,ex='1477 sayımı: surların içinde ve Galata’da yaklaşık **16 bin hane**. Yarıdan çoğu Müslüman, dörtte biri kadarı Rum; Yahudi, Ermeni, Latin mahalleleri. Yüz yıl sonra Avrupa’nın en kalabalık kentlerinden.'),
 tani('İmar masası',
  q3('Yeni bir ilçe yapıldı, 20 bin konut boş. Belediye “**kira yardımı** verelim, gelsinler” diyor. 1470’lerden ne sorarsın?',dict(a=ob('bina',130,240,h=140,w=70,t=''),b=ob('bina',240,240,h=160,w=70,t=''),c=ob('bina',350,240,h=120,w=70,t='')),['Orada iş ve ulaşım var mı?','Binaların rengi nasıl olsun?','Kaç yıl zorunlu oturacaklar?'],'Ucuz ev insanı **getirir**, iş ve su **tutar**. İkisinden küçük olan tavandır.',['','Renk kimseyi tutmaz.','Zorla gelen, ilk fırsatta gitti.']),
  q3('Sultan bir Ortodoks keşişi neden patrik yaptı?',dict(a=ob('resim',240,140,n='fet-gennadios',w=190,cer=1)),['Halk kalsın, Batı’yla birleşmesin','Kendisi Ortodoks olmak istedi','Papa öyle istedi'],'Tek kararla iki kazanç: **vergi veren** halk ve bölünmüş Hristiyanlık.',['','Böyle bir niyeti olduğuna dair söylentiler Batı’daydı.','Papa’nın en istemediği adamdı.'])),tag='Yap')

# ───────── dünya
dunya=D('dunya','Haber yayılınca',9,
 B('zaman','Dalgalar',
  ZZ('Temmuz 1453','Roma. Papa haçlı seferi çağırdı; kralları dolaşan elçiler ağırlandı. Ertesi kış Burgonya Dükü **görkemli bir ziyafette** bir sülün üzerine yemin etti. Kimse yola çıkmadı.',a=yazi(240,130,'“Yemin ederim ki…”',34,K)),
  ZZ('1454','Mainz. Gutenberg’in yeni makinesinden çıkan ilk tarihli basılı kâğıtlardan biri: Türklere karşı savaş parası için **bağış belgesi**. Hemen ardından bir “Türk takvimi”. Matbaa işe haberle başladı.',a=ob('belge',240,140,w=180,h=180,t='1454',z1=30)),
  F('**1456, Belgrad**. Mehmed’in büyük topları bu kez yetmedi: Hunyadi’nin ordusu ve bir keşişin topladığı köylüler kenti kurtardı. Sultan yaralandı. Belgrad ancak 1521’de alındı.','belgrad','1456'),
  hr('**1460–61**: Mora ve Trabzon. Bizans’ın son iki parçası da gitti. 1480’de İtalya’nın topuğundaki Otranto’ya asker çıktı; Mehmed ertesi yıl ölünce geri çekildiler.',en=40.2,boy=28,km=2400,t='1460–80',yaz='Mora@22.3,37.4|Trabzon@39.72,41.0|Otranto@18.49,40.14|İstanbul@28.98,41.02',oklar='28.5,40.8 25,39 22.8,38:#c8963a:5|29.4,41.3 34,42.2 39.2,41.3:#c8963a:5|20.4,40.4 19.4,40.3 18.7,40.2:#c8963a:5'),
  F('**1472, Moskova**. Son imparatorun yeğeni Sofya, büyük knez III. İvan’la evlendi. Çift başlı kartal Rusya’ya geçti; sonra bir keşiş yazdı: “İki Roma düştü, **üçüncüsü** ayakta.”','moskova','1472')),
 fms('1453 mü yaptı?','Sonuç mu, zaten yolda mıydı?',[('e','Büyük ölçüde 1453’ün sonucu'),('h','Zaten başlamıştı')],
  ('🏛️','Rusya’nın kendini “Üçüncü Roma” sayması','e','İkincisi düşmeden üçüncüsü olmaz.','Hangi Roma’nın yeri boşaldı?'),
  ('🎨','İtalya’da Rönesans','h','Floransa kubbesi 1436’da bitmişti. Kaçan bilginler **hızlandırdı**, başlatmadı.','Tarihlere bak.'),
  ('🧭','Portekizlilerin Afrika kıyısını dolaşması','h','1430’larda yola çıkmışlardı. Baharat yolu fetihten sonra da açıktı.','Ne zaman başlamışlardı?'),
  ('🏰','Avrupa kalelerinin alçalıp kalınlaşması','e','Top çağının dersi. Tek neden 1453 değil ama en ünlü **örnek** oydu.','Yüksek sur neye yenildi?')),
 tani('Çağ değişti mi?',
  q3('Okulda “Orta Çağ 1453’te **bitti**” denir. O sabah Londra’da bir çiftçi bunu fark etti mi?',dict(**KIR,a=kisi(240,c='#8a7a4a',t='çiftçi')),['Hayır: çağları tarihçiler sonradan çizer','Evet, haberi duyunca hayatı değişti','Evet, çünkü yeni bir takvim geldi'],'Başka ülkelerde 1492 ya da matbaa seçilir. Çizgi, **kolay anlatmak** için.',['','Haber bile aylar sonra ulaştı.','Takvim 1582’de değişti.']),
  q3('Yüz kişi “yardım edelim” diye yemin etti, kimse gitmedi. En iyi **açıklama**?',dict(a=yazi(240,130,'yemin ≠ gemi',40,K)),['Yeminin bedeli yoktu','Hepsi yalancıydı','Haberi duymadılar'],'Söz bedavaysa çok söylenir. Venedik’teki dersin aynısı: **tarih ve tutar** yok.',['','Çoğu o gece içtendi.','Yemin zaten haber üzerineydi.'])),tag='Öğren')

# ───────── yürüyüş
yuru=lambda GEZ:D('yuru','Surlar boyunca',9,
 B('adim','Güneyden kuzeye, altı kilometre',
  F('Bir pazar sabahı, rahat ayakkabı, su. Marmara kıyısından Haliç’e yürüyoruz. Yaklaşık **iki buçuk saat**; fotoğrafla üç. Gündüz ve iki kişi git, bazı yerler tenha.','maket'),
  F('Bizans imparatorunun zafer kapısı, **Altın Kapı**, burada. Fatih arkasına üç kule daha ekletti: hazine ve zindan. Marmaray’ın Kazlıçeşme durağı on dakika.','yedikule','Yedikule'),
  F('Surun hendeği yüzyıllardır **bostan**: marul, roka, maydanoz. Yedikule marulu adını buradan alır. Hendeğe iner gibi yolun kenarından bak; üç katı buradan en iyi görürsün.','bostan','Hendek bostanları'),
  F('Bizans adıyla Aziz Romanos kapısı. **Büyük top** bu kesime bakıyordu. Vatan Caddesi surları keserek geçer: Lykos deresi yatağı, savunmanın en alçak yeri.','romanos','Topkapı ve vadi'),
  F('Şehrin en yüksek tepesi. Mehmed 29 Mayıs öğleden sonra **bu kapıdan** girdi. Üstündeki levha bunu yazar. Yanında Mihrimah Sultan Camii.','edirnekapi','Edirnekapı'),
  F('Bizans sarayından ayakta kalan tek büyük yapı. Osmanlı’da fil ahırı, çini ve **cam atölyesi** oldu; bugün müze. Buradan aşağısı Blahernai: surun tek katlı, hendeksiz ucu. Sonra Haliç.','tekfur','Tekfur Sarayı'),giris=1),
 A('Müzede ara',
  F('Topkapı’daki **Panorama 1453** Müzesi: dev bir kubbenin içinde 29 Mayıs sabahı. Etkileyici ama bir **sanat eseri**; hangi ayrıntıların kaynağı var, artık sen ayırabilirsin.','panorama'),
  F('Zeyrek: 12. yüzyıldan bir Bizans manastır kilisesi. Fetihten sonra ilk **medrese** oldu, sonra cami. Aynı binada iki şehri birden görürsün.','zeyrek'),
  *GEZ),
 tani('Surun dibinde',
  q3('Yanındaki arkadaş yıkık bir burcu gösterip “burayı **Şahi** topu yıktı” diyor. Ne sorarsın?',dict(a=ob('resim',240,140,n='fet-romanos',w=260,cer=1)),['1453’ten sonra deprem oldu mu?','Topun ağırlığı kaç tondu acaba?','Burcun adı ne?'],'1509, 1766, 1894, 1999: her büyük **deprem** surdan parça aldı. Bugünkü yıkıkların çoğu topun değil.',['','İlginç ama yıkığı açıklamaz.','Ad, nedeni söylemez.']),
  q3('Yalnız **bir saatin** var, üç kat suru ve hendeği en iyi görmek istiyorsun.',dict(a=ob('resim',240,140,n='fet-maket',w=260,cer=1)),['Yedikule–Belgradkapı arası','Haliç kıyısındaki deniz surları','Tekfur Sarayı’nın bahçesi'],'En sağlam, onarılmış kesim. Kuzeye gittikçe hendek ve dış sur **kaybolur**.',['','Orası tek kat.','Orada da tek kat; saray güzeldir.'])),tag='Yap')

# ───────── sınav
sinav=D('sinav','Kronikçinin sınavı',12,
 karar('Üç meclis',
  dict(z='Mart 1453, Edirne',b='Genç bir **divan kâtibisin**. Mehmed soruyor: “Toplar hazır, gemiler hazır. Ama Macarlarla barışın bitmesine yıllar var; **şimdi mi**, seneye mi?”',a=dict(**ODA,a=kisi(120,c='#3f5a6a',sapka='sarik',sc='#f4efe2',t='kâtip'),b=ob('balon',330,100,t='Şimdi mi?')),
   o=[['Şimdi: arkamız sessiz','Bayezid’i hatırladın. Barış bir **penceredir**, hep açık kalmaz.'],['Seneye: ordu büyüsün','Bir yılda surlar da onarılır, Venedik de karar alır. Mehmed kaşını kaldırdı.']]),
  dict(z='21 Nisan',b='Dört gemi, koca donanmanın önünden geçip limana girdi. Asker dağınık. Halil Paşa: “**Onurlu** bir barış isteyelim.” Donanma komutanının başı isteniyor.',a=dict(b=ob('fkadirga',330,240)),
   o=[['Zincirin arkasına başka yol bulalım','Ertesi gece **yetmiş gemi** tepeden indi. Yenilgiye en iyi yanıt, soruyu değiştirmek.'],['Donanmayla bir daha hücum','Zincir, akıntı, yüksek bordalar… hiçbiri değişmedi. İkinci kez aynı duvara.']]),
  dict(z='29 Mayıs, öğleden sonra',b='Şehre girdiniz. Askerin üç gün yağma **hakkı** var, söz verilmişti. Sultan yıkıntıya bakıyor. Bu şehir artık başkent.',a=dict(b=ob('cami',340,240,s=1.2,min=0)),
   o=[['Bugün durdurup insanları yerleştirelim','Kaynakların çoğu yağmanın **üç günden önce** kesildiğini yazar. Boş başkent, başkent değildir.','son','Kuran'],['Söz sözdür, üç gün','Asker sevindi. Şehri doldurmak yirmi beş yıl sürdü; her fazladan gün bir yıl eklerdi.','son','Tutan']]),
  ex='Üç meclisin ortak sorusu: bugünün kazancı, yarının **neyini** harcıyor?'),
 fms('Neden düştü?','Etkisi büyük mü, süs mü?',[('b','Asıl neden'),('s','Hikâyenin süsü')],
  ('💣','53 gün süren top ateşi','b','Suru yıktı, savunanı **uykusuz** bıraktı.','Geceleri kim çalışıyordu?'),
  ('🚪','Açık unutulan Kerkoporta kapısı','s','Yalnız **bir** kaynak, Dukas, yazıyor.','Kaç tanık anlatıyor?'),
  ('⚖️','Yedi bine karşı elli binden çok asker','b','Sekiz bin nöbet yeri var, **yedek** yok.','Savunan kaç kişiydi?'),
  ('🌘','Ay tutulması ve kötü işaretler','s','Moral bozdu, sur yıkmadı.','İşaret duvar yıkar mı?'),
  ('⛵','Venedik filosunun gecikmesi','b','Umut da **yardım** da gelmedi.','Filo o sabah neredeydi?')),
 dict(t='fhhisar',h='Bir kez daha hesap',tur=[dict(b='Bu kez hedef **%75** güvence yeter: her top bir kez atar, onda bir vurur. En az kaç top?',is_='top',hedef=75,ex='**14 top**. Yüzde 75’ten 90’a çıkmak için sekiz top daha gerekiyordu: son yüzdeler hep **pahalıdır**.')]),
 tani('Son iki',
  q3('Bir romancı sana soruyor: “Son hücumu **kimin gözünden** anlatayım, en az bilinen ama kaynağı olan kim?”',dict(a=ob('belge',240,140,w=170,h=170,t='roman',z1=30)),['Barbaro: günlük tutan gemi doktoru','Ulubatlı Hasan: ilk bayrağı diken','Mermere dönüşen imparator'],'Venedikli Nicolò Barbaro **gün gün** yazdı. Ötekilerin hikâyesi sonradan büyüdü.',['','Adını yüz yıldan sonra yazılmış bir metinde görürüz.','Güzel efsane, tanığı yok.']),
  q3('“Fetih mi, düşüş mü?” İki ülkenin okul kitabı aynı günü **farklı** adla yazıyor.',dict(a=kt(130,140,'fetih',160,80,'#fff1cc',z1=30),b=kt(350,140,'düşüş',160,80,'#dfe6f2',z1=30)),['İkisi de aynı olayın iki ucu','Biri yalan söylüyor','Doğrusu “işgal”dir, öyle yazılmalı'],'Kazananın sabahı, kaybedenin akşamı. Bu kursta **ikisini** de duydun.',['','Olay aynı, ad bakış açısı.','O da bir taraf adı.'])),tag='Yap')
for q in sinav['steps'][2]['tur']: q['is']=q.pop('is_')

REV=[dict(k='Önceki kuşatmaların üç eksiği',v='Denize hâkim olmak, suru yıkacak top, arkada barış (zaman).'),dict(k='Halil Paşa ve Zağanos',v='Biri kuşatmaya karşı, öteki yanlısı. Fetihten sonra Halil idam edildi.'),dict(k='Rumelihisarı’nın yeri',v='Boğaz’ın en dar noktası, yaklaşık 660 m: tek kıyıdan top menzilinde.'),dict(k='Orduyu ne doyurdu?',v='Gemi ve önceden kurulan depo; öküz arabası bir ayda yarım ton taşır.'),dict(k='Venedik filosu 29 Mayıs’ta neredeydi?',v='Ege’de, rüzgâr bekliyordu.'),dict(k='Galata ahitnamesi',v='1 Haziran 1453: malınız, kiliseniz sizin; vergi verin, surları alçaltın.'),dict(k='1477 sayımı',v='Yaklaşık 16 bin hane; yarıdan çoğu Müslüman.')]
