"""Ata binmek. Metin at1.py ve at2.py, çizimler ve oyunlar src/mods/atbin.js."""
from at2 import *
ID='ata-binmek'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Ata binmek',sub='',cat='hobi',icon='🐎',theme='yesil',hero='atbin',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Yerde','Atın gözü, kulağı, yular, tımar, eyer.',[goz,dil,yular,timar,eyer]),
 ('Bölüm 2: Eyerde','Binmek, dik oturmak, git-dur-dön, manej.',[binis,oturus,yardim,manej]),
 ('Bölüm 3: Yürüyüşler','Ayak sesleri, hafif süratli, dörtnal, kaçan at.',[ayak,kalk,dort,kask]),
 ('Bölüm 4: Kapının dışı','Arazi, sağlık, bizim atlar, ilk dersin, tek başına.',[arazi,saglik,tr,ilkgun,son])],
 sub='Ayla Hoca’nın kulübünde, kır at Duman’la. Ona doğru yandan yaklaş, eyerle, bacak ve dizginle sür, süratlide ritmi yakala, kaçarsa durdur.',
 review=[dict(k='Atın kör yerleri',v='Tam arkası ve alnının hemen önü. Omzundan, seslenerek yaklaş.'),dict(k='Kulak enseye yapışık',v='Son uyarı. Yana açıl, uzaklaş.'),dict(k='Yular ipi',v='Katla, ele ya da bileğe asla dolama.'),dict(k='Toynak kancası',v='Topuktan uca; ortadaki çatal canlıdır, kazınmaz.'),dict(k='Kolan',v='Gevşek bağla, yürüt, binmeden hemen önce yeniden sık.'),dict(k='Üzengi boyu',v='Yaklaşık kolun kadar: parmak tokada, demir koltuk altında.'),dict(k='Doğru oturuş',v='Kulak, omuz, kalça, topuk tek dik çizgide.'),dict(k='Yardımların kuralı',v='Hafifçe iste, cevap gelince hemen bırak.'),dict(k='Manejde karşılaşma',v='Sol omuz sol omza.'),dict(k='Adeta, süratli, dörtnal',v='Dört, iki, üç vuruş.'),dict(k='Hafif süratli',v='Dış ön omuz ileri giderken kalk, gelirken otur.'),dict(k='İnerken',v='Önce iki üzengiyi birden boşalt.'),dict(k='Kaçan at',v='Otur, nefes ver, çek-bırak; geniş daireye al, yavaşladıkça daralt.'),dict(k='Kolik',v='Karnına bakar, eşeler, yuvarlanır, yemez. Hemen veteriner.'),dict(k='Rahvan',v='Aynı yanın ayakları peş peşe iner; binici sarsılmaz.')])
