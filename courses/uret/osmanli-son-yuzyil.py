from osmanli3 import *
ID='osmanli-son-yuzyil'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Osmanlı’nın son yüzyılı',sub='',cat='kultur',icon='🕰️',theme='kahve',hero='osmanli',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Eski düzen','Öncesinin özeti, 1800’de harita, iki ordulu devlet ve bir isyan.',[once,harita1,nizam,yunan,misir]),
 ('Bölüm 2: Tanzimat','Can, mal, namus sözü; Kırım, borç ve değişen şehir.',[tanzimat,kirim,borc,sehir]),
 ('Bölüm 3: Bir anayasa, otuz yıl','1876, 93 Harbi, Yıldız ve çöle döşenen ray.',[mesrutiyet,harp,hamit,ray]),
 ('Bölüm 4: Son on dört yıl','Jön Türkler, 1908, 31 Mart, Trablusgarp, Balkanlar, büyük savaş.',[muhalif,y1908,y1909,trablus,balkan,karar14,cephe]),
 ('Bölüm 5: Kapanış','Son padişah, geriye kalanlar ve haritadan okuma.',[son,sinav])],harita=H,yerler=Y,
 sub='1800’de üç kıtaya yayılan bir devlet, 1922’de neden yoktu? Yeniçeriden telgrafa, borç tahvilinden Plevne’ye, Hicaz treninden son padişahın arka kapıdan çıkışına: haritası, kararları ve insanlarıyla.',
 review=[dict(k='İltizam',v='Vergi toplama hakkını peşin para verene satmak.'),dict(k='Vaka-i Hayriye',v='1826: Yeniçeri Ocağı’nın kaldırılması.'),dict(k='Gülhane, 1839',v='Can, mal, namus güvencesi; Tanzimat’ın başlangıcı.'),dict(k='Tahvilin gerçek faizi',v='Yılda ödenen ÷ eline geçen. 5 ÷ 43,5 ≈ %11,5.'),dict(k='Düyun-ı Umumiye',v='1881’de kurulan, bazı vergileri doğrudan toplayan alacaklılar idaresi.'),dict(k='Ezani saat',v='Güneş batınca saat 12 olur; her akşam yeniden kurulur.'),dict(k='Kanun-i Esasi',v='1876 anayasası. Meclis 1878’de kapatıldı, 1908’de yeniden açıldı.'),dict(k='93 Harbi',v='1877–78 Osmanlı–Rus Savaşı. Plevne beş ay dayandı; Berlin Antlaşması’yla bitti.'),dict(k='Balkan Savaşı’nın sonucu',v='Osmanlı Avrupa’daki topraklarının beşte dördünü kaybetti; büyük göç oldu.'),dict(k='Saltanat ne zaman kalktı?',v='1 Kasım 1922. Halifelik 3 Mart 1924.')])
