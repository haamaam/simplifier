from gitar2 import *
ID='gitar'
f=f'{KOK}/{ID}.json'
if not json.load(open(f,encoding='utf-8')).get('flag'):
  open(f,'w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Gitar',sub='',cat='muzik',icon='🎸',theme='turuncu',hero='gitar',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Eline al','Hangi gitar, oturuş, akort, ilk temiz ses ve tab.',[sec,parca,akort,ilkses,tab]),
 ('Bölüm 2: İlk şarkıların','Sekiz akor, geçiş, sağ elin motoru.',[minor,acik,gecis,vurus,sarki]),
 ('Bölüm 3: Müziği anlamak','Sapın alfabesi, dört akorun sırrı, kapo.',[nota,dort,kapo]),
 ('Bölüm 4: Parmaklar','Arpej, bare, pentatonik, süsler.',[arpej,bare,penta,teknik]),
 ('Bölüm 5: Gitarcı olmak','Elektro, ustalar, bakım, çalışma düzeni, sahne.',[elektro,usta,bakim,calis,sinav])],
 sub='Akort etmekten ilk doğaçlamana. Akorları sapa sen yerleştir, sesini duy; deseni zamanında vur, tabdan ezgi çal, telefonun mikrofonuyla kendi gitarını akort et. Gitarın yoksa da çalışır.',
 review=[dict(k='Teller, kalından inceye',v='Mi La Re Sol Si Mi (E A D G B E).'),dict(k='Nereye basılır?',v='Metal çubuğun hemen arkasına, parmak ucuyla dik.'),dict(k='İki ses dalgalanıyorsa',v='Akortsuz; dalga durunca aynı ses.'),dict(k='Tabda en üst çizgi',v='En ince Mi teli. Sayı perde, 0 boş.'),dict(k='Em ile E farkı',v='Tek parmak: Sol teli 1. perde. Minör gölgeli, majör aydınlık.'),dict(k='Am → C çıpası',v='İşaret (Si 1) ve orta (Re 2) kalkmaz.'),dict(k='Sağ kol',v='Hiç durmaz: sayılar aşağı, “ve”ler yukarı.'),dict(k='Evrensel desen',v='↓ · ↓ ↑ · ↑ ↓ ↑'),dict(k='1–5–6m–4, Sol’de',v='G – D – Em – C'),dict(k='Kapo 2, G şekli',v='A duyulur.'),dict(k='Parmak adları, sağ el',v='p kalın teller; i Sol, m Si, a ince Mi.'),dict(k='F çıkmıyorsa',v='Fmaj7 çal; bareyi 5. perdede çalış.'),dict(k='Solo tıkanınca',v='Şarkının ezgisini çal; arada sus.')])
