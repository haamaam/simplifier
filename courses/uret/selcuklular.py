"""Selçuklular ve Anadolu: Cend'den Söğüt'e. Harita sel_veri.py, metin sel1.py ve sel2.py."""
from sel2 import *
ID='selcuklular'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Selçuklular ve Anadolu',sub='',cat='kultur',icon='🏹',theme='petrol',hero='selcuk',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Bozkırdan saraya','Yüz çadırlık bir boy, üç kuşakta sultanlık.',[oguz,tugrul,nizam]),
 ('Bölüm 2: Anadolu’nun kapısı','1071 öncesi, Malazgirt ve gelen beyler.',[once,malazgirt,beyler]),
 ('Bölüm 3: Haçlılar ve Bizans','Kaybedilen İznik, tutulan Konya.',[hacli,denge,miryo,bolusme]),
 ('Bölüm 4: Altın çağ','Limanlar, Keykubad, kervan, şehir, sanat, şiir.',[liman,keykubad,kervan,sehir,sanat,ses]),
 ('Bölüm 5: Çözülme ve miras','Babaîler, Kösedağ, gölge sultanlar, beylikler.',[babai,kosedag,vesayet,beylik,miras])],harita=H,yerler=Y,
 sub='Aral’ın kıyısından Konya’ya, oradan Söğüt’e üç yüz yıl. Malazgirt’te hilali doğru saatte kapat, Miryokefalon boğazını tut, Keykubad’ın kesesini yönet, taç kapının yıldızını pergelle çiz.',
 review=[dict(k='Dandanakan, 1040',v='Selçuklular Gaznelileri yendi; Horasan’da devlet oldular.'),dict(k='İkta',v='Maaş yerine vergi hakkı; Osmanlı tımarının atası.'),dict(k='Malazgirt, 1071',v='Alp Arslan, Romen Diyojen’i yendi. Kapıyı asıl açan, ardından gelen Bizans iç savaşı.'),dict(k='Hilal',v='Merkez çekilir, kanatlar sarar; düşman geri dönerken vurulur.'),dict(k='1097',v='İznik elden çıktı, başkent Konya oldu.'),dict(k='Danişmentliler',v='Sivas–Tokat beyliği; 1178’e kadar Selçuklunun rakibi.'),dict(k='Miryokefalon, 1176',v='II. Kılıç Arslan, Manuel’in ordusunu dar boğazda durdurdu.'),dict(k='Üç liman',v='Antalya 1207, Sinop 1214, Alanya 1221.'),dict(k='Kervansaray',v='30–40 kilometrede bir; üç gün ücretsiz konaklama.'),dict(k='Ahiler',v='Zanaatkâr kardeşliği: çırak, kalfa, usta.'),dict(k='Babaî ayaklanması',v='1239–40, Türkmenlerin Selçuklu yönetimine karşı ayaklanması.'),dict(k='Kösedağ, 1243',v='Moğol zaferi; Selçuklular vergiye bağlandı.'),dict(k='Uç',v='Sınır kuşağı; beylikler burada doğdu.')])
