"""İyi giyinmek: erkek stili, kalıptan tek parçaya. Ayırt edici parçalar giy2–giy4, genel dersler giy1 ve giy2; çizimler ve oyunlar src/mods/giyim.js."""
from giy4 import *
ID='iyi-giyinmek'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='İyi giyinmek',sub='',cat='hobi',icon='🧥',theme='lacivert',hero=ID,flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Fark','Bir parça neden akılda kalır, göz nereye gider.',[parca,fark,koken]),
 ('Bölüm 2: Boyun','Zincirler, boy, uçlar, bandana ve bolo.',[zincir,kolye,uc,boyunluk]),
 ('Bölüm 3: El ve bilek','Yüzük, taş, saat, bileklik ve metalin gerçeği.',[yuzuk,tas,elde,saat,bilek,metal]),
 ('Bölüm 4: Omuz, baş, ayrıntı','Atkı, şapka, gözlük, mendil, iğne.',[atki,bas,ayrinti]),
 ('Bölüm 5: Sade ama farklı giysi','Fotoğraflı katalog, hangi kelimeyle aranır, nasıl bulunur.',[katalog,katalog2,arama]),
 ('Bölüm 6: Hepsini bir araya getir','Fotoğraf çöz, yere göre seç, kendi imzanı bul.',[analiz,yer,imza]),
 ('Ek: Genel giyim','İstersen: kalıp, renk, kumaş, gömlek, ayakkabı, bakım, alışveriş.',[ilk,ayna,kalip,renk,kumas,gomlek,ayakkabi,dolap,bakim,alis])],
 sub='Seni ayıran parçalar, gerçek fotoğraflarla: zincir, kolye ucu, yüzük, saat, bandana, atkı, şapka. Yanında aramada yazacağın kelimelerle sade ama farklı erkek giysileri.',
 review=[dict(k='Zıtlık',v='Koyu kumaşta parlak metal görünür, açık desende kaybolur.'),dict(k='Zincir isterken',v='Model, kalınlık, boy, ayar: gurmet, 4 mm, 55 cm, 925.'),dict(k='Kulaktan kulağa',v='Saatte çaptan önce buna bak; bileğinin üst genişliğini geçmesin.'),dict(k='Yüzüğe taş',v='Akik, oniks, kaplan gözü. Oltu taşı ve turkuaz kolyeye.'),dict(k='Hakim yaka',v='Katlanmayan, dik duran yaka. İngilizcesi band collar.'),dict(k='Arama tarifi',v='Parça + ayrıntı + kumaş + renk + erkek. “Havalı” ve “retro” yazma.'),dict(k='Omuz dikişi',v='Omuz kemiğinin bittiği yerde durur. Terzinin düzeltemediği tek yer; bedeni ona göre seç.'),dict(k='Ceket bedeni',v='Göğüs çevresinin yarısı: 100 cm ise 50 beden.'),dict(k='Ceket kolu',v='Bilek kemiğinde biter, altından bir santim kadar gömlek görünür.'),dict(k='Tek canlı renk',v='Bir kıyafette bir canlı parça; gerisi sakin renk.'),dict(k='Üst ve alt',v='Koyulukları açıkça ayrılsın.'),dict(k='Kombin sayısı',v='Üst × alt × ayakkabı. Sade parça, sayıyı çarpar.'),dict(k='Başrol',v='Göze çarpan tek parça. İkincisi gelirse ikisi de zayıflar.'),dict(k='Kolye boyu',v='38 cm boyunda 50 cm köprücük kemiğine, 60 cm göğsün üstüne iner. Kalın boyunda bir boy uzunu.'),dict(k='İki kolye',v='Aralarında en az beş santim olsun.'),dict(k='925',v='Binde 925 gümüş. Damgası kilidin yanında olur.'),dict(k='Yüzük ölçüsü',v='Parmağın çevresi (mm) eksi 40. Kuyumcunun halkasıyla doğrula.'),dict(k='Takı çıkarılır',v='Makine, spor, ağır yük: yüzük parmağı soyabilir.'),dict(k='Son düğme',v='Ceketin en alttaki düğmesi iliklenmez, otururken hepsi açılır.')])
