"""Endülüs: Cebelitarık'tan Elhamra'ya. Harita and_veri.py, metin and1.py ve and2.py, oyunlar src/mods/endulus.js."""
from and2 import *
ID='endulus'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Endülüs',sub='',cat='kultur',icon='🌴',theme='yesil',hero='endulus',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Boğazın iki yakası','Vizigotlar, Târık ve Fırat’ı yüzerek geçen şehzade.',[once,gecis,sinir,kacak]),
 ('Bölüm 2: Kurtuba','Çift kemer, su nöbeti, ikinci halife ve ani çöküş.',[kemer,moda,su,halife,sehir,cokus]),
 ('Bölüm 3: Krallar ve çöl','Haraç, çeviri, Murâbıtlar, İbn Rüşd, Las Navas.',[taifa,toledo,cagri,akil,navas]),
 ('Bölüm 4: Granada ve sonrası','Son emirlik, Elhamra, 1492, sürgün ve miras.',[gran,elhamra,son,surgun,miras])],harita=H,yerler=Y,
 sub='711’den 1492’ye İspanya’daki Müslüman ülkenin hikâyesi. Kurtuba’nın çift kemerini kur, su nöbetini dağıt, taifa tahtında otuz yıl kal, Elhamra çinisinin kuralını bul.',
 review=[dict(k='Endülüs',v='711–1492 arası yarımadanın Müslüman hükümdarlarca yönetilen bölümü; büyüklüğü hep değişti.'),dict(k='711',v='Târık bin Ziyâd boğazı geçti; Vizigot kralı Rodrigo öldü, yerini alan çıkmadı.'),dict(k='Tudmîr sözleşmesi, 713',v='Yerel bey vergi karşılığı toprağını ve dinini korudu.'),dict(k='I. Abdurrahman, 756',v='Şam’dan kaçan Emevî; Kurtuba’da emirliği kurdu.'),dict(k='Kurtuba’nın çift kemeri',v='Üstteki çatıyı taşır, alttaki uzun ayakları birbirine bağlar.'),dict(k='Su nöbeti',v='Su süreyle ve toprağın büyüklüğüne göre paylaşılır.'),dict(k='929',v='III. Abdurrahman halifeliğini ilan etti; Fâtımîler daha önce etmişti.'),dict(k='1031',v='Halifelik kaldırıldı, taifalar başladı.'),dict(k='Paria',v='Taifaların kuzeyli krallara ödediği koruma parası.'),dict(k='Toledo, 1085',v='Kastilya’ya geçti; 12. yüzyılda Arapçadan Latinceye çevirinin merkezi oldu.'),dict(k='Murâbıtlar ve Muvahhidler',v='Mağrib’den gelen iki Berberî hanedanı.'),dict(k='Las Navas, 1212',v='Muvahhid gücünü kırdı; Kurtuba 1236, Sevilla 1248’de düştü.'),dict(k='Granada',v='Vasallık, dağ, ticaret ve dengeyle 1492’ye dek yaşadı.'),dict(k='Morisko',v='Vaftiz edilmiş Müslümanlar ve torunları; 1609–14’te sürüldüler.')])
