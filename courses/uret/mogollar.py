from mogol2 import *
ID='mogollar'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Moğollar ve İpek Yolu',sub='',cat='kultur',icon='🐎',theme='petrol',hero='mogol',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Bozkır','Otun, atın ve yayın dünyası.',[bozkir,temucin,onluk,at,yay]),
 ('Bölüm 2: Dört yöne','Çin, Harezm, Hazar çevresi, Macaristan.',[cin,harezm,subutay,olum,avrupa]),
 ('Bölüm 3: İmparatorluk','Posta, başkent, Anadolu, Bağdat, Kubilay, deniz.',[yam,karakurum,kosedag,bagdat,kubilay,deniz]),
 ('Bölüm 4: İpek Yolu','Kervanlar, eşyalar, yolcular.',[ipek,kervan,esya,yolcu]),
 ('Bölüm 5: Geriye kalan','Dört hanlık, efsaneler, bugün.',[hanlik,miras,sinav])],harita=H,yerler=Y,
 sub='Onon kıyısında terk edilen bir çocuktan dünyanın en geniş kara imparatorluğuna. Sürünü dört otlakta gezdir, beş atla 100 kilometre git, menzilleri diz, kervanı Azak’tan Pekin’e götür.',
 review=[dict(k='Kışlak',v='Yazın uğranmayan otlak: ot kışa saklanır.'),dict(k='1206',v='Kurultay Temuçin’i Cengiz Han seçti; boylar onluklara karıştırıldı.'),dict(k='Tümen',v='On bin atlı. Emir dört basamakta iner: 10.000, 1.000, 100, 10.'),dict(k='Bileşik yay',v='İçte boynuz sıkışır, dışta sinir uzar, arada ağaç tutar.'),dict(k='Sahte kaçış',v='Düşmanın saflarını kovalatarak dağıtmak; Kalka ve Kösedağ’da işledi, Ayn Calut’ta kendilerine karşı kullanıldı.'),dict(k='Otrar, 1218',v='450 kişilik kervanın öldürülmesi Harezm savaşını başlattı.'),dict(k='Yam',v='Bir at koşusu arayla menziller: at durur, haber durmaz.'),dict(k='Paiza',v='Taşıyana menzillerde at ve yemek hakkı veren levha.'),dict(k='Kösedağ, 1243',v='Anadolu Selçukluları yenildi, Moğollara bağlandı; Türkmenler batıya yığıldı.'),dict(k='Ayn Calut, 1260',v='Memlûkler Moğolları yendi; sınır Fırat oldu.'),dict(k='Yuan',v='Kubilay’ın Çin’de kurduğu hanedan, 1271–1368.'),dict(k='Pegolotti',v='1340 dolayında Azak’tan Pekin’e yolu gün gün yazan Floransalı.'),dict(k='Dört hanlık',v='Yuan, Çağatay, Altın Orda, İlhanlı.'),dict(k='İpek Yolu',v='Adı 1877’den; tek yol değil, vahadan vahaya bir ağ.')])
