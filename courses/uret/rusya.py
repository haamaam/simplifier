"""Rusya: çarlardan bugüne. Harita rus_veri.py, metin rus1.py ve rus2.py, oyunlar src/mods/rusya.js."""
from rus2 import *
ID='rusya'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Rusya: çarlardan bugüne',sub='',cat='tarih',icon='🪆',theme='kirmizi',hero='rusya',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Moskova’nın yükselişi','Kiev Rus’u, Moğol haracı, ilk çar, sahte oğullar, Sibirya.',[once,ivan,kargasa,kurk]),
 ('Bölüm 2: İmparatorluk','Petro, Katerina, 1812, serfliğin sonu, romanlar ve ray.',[petro,katerina,n1812,reform,kultur,tren]),
 ('Bölüm 3: Devrim ve Stalin','Kanlı Pazar, 1917, iç savaş, beş yıllık planlar, kamplar.',[b1905,b1917,ic,stalin]),
 ('Bölüm 4: Savaş, uzay, kuyruk','Donmuş göldeki yol, Gagarin, 1977’de bir gün, son altı yıl.',[savas,uzay,gunluk,dagil]),
 ('Bölüm 5: Yeni Rusya','Eriyen ruble, 2000 sonrası, bugünün halkları, üç düğüm.',[doksan,putin,bugun,son])],harita=H,yerler=Y,
 sub='Bin yılın hikâyesi, kopmadan. 1812’de Rus ordusunu yönet, Sibirya hattına makas kur, donmuş Ladoga’dan Leningrad’a un taşı, 1992’de eriyen birikimi kurtar.',
 review=[dict(k='Kiev Rus’u',v='9.–13. yüzyıl; Rusya, Ukrayna ve Belarus’un ortak başlangıç saydığı ülke. 988’de Ortodoks oldu.'),
  dict(k='1480',v='Moskova Altın Orda’ya haraç ödemeyi bitirdi.'),dict(k='IV. İvan, 1547',v='İlk çar. Kazan ve Astrahan’ı aldı, opriçnina ile kendi ülkesini yaktı.'),
  dict(k='1613',v='Kargaşa bitti, Romanovlar başladı; 304 yıl sürdüler.'),dict(k='I. Petro',v='Baltık’a çıktı, 1703’te Petersburg’u kurdu, soyluyu Avrupalı yaptı; köy değişmedi.'),
  dict(k='Küçük Kaynarca, 1774',v='Rus gemileri Karadeniz’e çıktı; dokuz yıl sonra Kırım alındı.'),dict(k='1812',v='Napolyon’un ordusunu önce mesafe ve açlık eritti; kış kalanını bitirdi.'),
  dict(k='1861',v='Serflik kalktı ama köylü toprağın bedelini 49 yıl ödeyecekti.'),dict(k='Sovyet',v='1905’te doğan işçi-asker kurulu; ülkeye adını verdi.'),
  dict(k='Şubat ve Ekim 1917',v='Önce çar düştü, sekiz ay sonra Bolşevikler geçici hükümeti devirdi.'),dict(k='Kolhoz ve plan',v='Köylünün buğdayıyla fabrika kuruldu; 1932–33’te milyonlar açlıktan öldü.'),
  dict(k='Hayat Yolu',v='Kuşatılmış Leningrad’a donmuş Ladoga Gölü’nün üstünden giden yol.'),dict(k='Glasnost ve perestroyka',v='Açıklık ve yeniden yapılanma; düzeni onarmak isterken çözdü.'),
  dict(k='Aralık 1991',v='SSCB sona erdi, on beş ülke çıktı.'),dict(k='1992',v='Fiyatlar serbest bırakıldı, birikimler eridi; bugünkü “düzen” özleminin kaynağı.')])
