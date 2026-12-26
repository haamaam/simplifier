from kur import *
"""Sudoku. The puzzles were made and graded by scripts using src/mods/sudoku2.js: each one needs exactly the technique its
lesson teaches (dkMantik); scripts/validate.mjs re-checks that."""
ID='sudoku-teknik'
_E=os.path.dirname(os.path.abspath(__file__))+f'/{ID}.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku(ID)).items() for i,s in enumerate(ss) if s['t']=='sudoku'},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
TR='#b85a00';KR='#b5483a';YS='#2f7d43';GR='#6b645c'
def eski(k,**q): return dict(E[k],**q)
def kg(n,**k): return ob('dkkagit',k.pop('x',240),145,n=n,**k)
def Y(x,y,t,z=17,c=TR,**k): return yazi(x,y,t,z,c,**k)
K1='3.5.....8.84...6.26.152.7.38..3..2.....761.....7..2..59.3.145.75.2...39.1.....4.6'
K2='..2.6....65..1.3..384...61.5..2.91..4..153..7..96.7..3.26...438..1.3..72....7.9..'
K3='...3...2.9817..5............1..4527.6.91.38.4.5789..3............3..7412.4...6...'
KL='1.6...4...37.2....8..9...7..1.3....6...481...2....6.1..9...8..1....1.78...1...5.2'
KL2='8...3.9.1...2..43.7...1..683.8.2.......6.1.......4.6.923..7...6.89..2...4.5.6...3'
IK='2.5..6...37...28....6.....46..8.173.9.......6.536.9..85.....1....91...73...7..9.5'
ZR='.8153.4...........9.6....137.9.12..5.6.....7.4..79.3.189....6.4...........4.7325.'
UL='5.2..3...9..2..4.8.6..9..2...8..2..4.17...28.6..5..1...3..2..4.2.5..6..1...1..8.2'

kural=D('kural','Tek kural, tek göz hareketi',9,
 A('Bir gazete bağımlılığı',
  T('Bulmacayı 1979’da Amerikalı emekli mimar **Howard Garns** yaptı. Japonlar “rakamlar **tek** kalmalı” sözünü kısaltıp **sudoku** dedi. 2004’te Londra’da bir gazeteye girdi, bir yılda dünyayı sardı.',t=kg(K1)),
  T('Kural tek: her **satırda**, her **sütunda** ve her 3 × 3 **kutuda** 1’den 9’a her rakam **bir kez**.',t=dict(hl='r4 c4 b4')),
  T('Toplama yok, matematik yok. Rakam yerine meyve de olabilirdi. İş, bir şeyin **nereye giremeyeceğini** görmek.',t=dict(hl=''))),
 eski('kural1',q='Isınma: 4 × 4',b='Aynı kural, küçük tahta. Boş hücreye dokun, rakamı seç. **Tahmin etme**: tek ihtimal kalan yerden başla.'),
 A('Çizgi çek',
  T('Bütün işin yarısı şu hareket: **bir rakam** seç, diyelim **2**. Sol üst kutuda 2 yok. Nereye girer?',t=kg(K1,hl='b0')),
  T('Tahtadaki 2’lerden çizgi çek. 2. satırda ve 3. satırda zaten 2 var: o iki satır **kapandı**. Kutunun yalnız üst satırı kaldı.',t=dict(hl='r1 r2',cz='17 22')),
  T('Üst satırda da tek boş hücre var. 2 **oraya** gider. Hücreye değil, **rakama** baktın; buna **gizli tek** denir.',t=dict(hl='b0',cz='1'))),
 dict(t='dktara',h='Rakam avı',b='Üstteki rakamı al, bütün kutuları gez. Yerinin **kesin** olduğu her hücreye dokun. Emin değilsen geç.',tur=[
  dict(g='.....4....1....63756.2318.9.8..9...6..6157.83...86...1.293......74.193..8.5..6.14',d=4),
  dict(g='.51.78.36.2.9....1.4..159.25.97.2....7.14.5...36.89.2...4.9..1...38.1.74.......93',d=5),
  dict(g='845..3.2.1..7.6..9......8...3.869.51..8.1736..6.5.429...2.51..6.9.3721...1..4....',d=8)],ex='Ustalar bir bulmacaya hep böyle başlar: 1’ler, 2’ler, 3’ler… Kolay bulmacalar yalnız bununla biter.'),tag='Yap')

not_=D('tek','Son aday ve notlar',9,
 A('Öbür yönden bakmak',
  T('Bu kez bir **hücreye** bak. Satırında, sütununda ve kutusunda sekiz rakam geçiyorsa geriye **bir** tane kalır: **son aday**.',t=kg(E['tek1']['g'],hl='r0 c0 b0',cz='0')),
  T('Dolu bölgelerde hızlıdır, boş bölgelerde göz yorar. O yüzden sıra: önce rakam avı, sonra **en dolu** satır ve kutular.',t=dict(cz='',hl='b7'))),
 eski('tek1',q='Son aday',b='İşaretli hücrenin satırı, sütunu ve kutusu hangi rakamı **kullanmamış**?'),
 eski('tek3',q='Bir tane daha'),
 A('Kurşun kalem',
  T('Kesin olmayan şeyi aklında tutma, **yaz**. Ustaların yöntemi: bir rakam kutuda yalnız **iki** hücreye sığıyorsa o iki hücrenin köşesine küçük yaz.',t=kg('.........'*9,hl='b0',**{'not':'1:5 11:5 18:37 20:37'})),
  T('Her hücreye dokuz aday yazarsan orman olur, hiçbir şey görmezsin. Notlar **azken** konuşur.',y=Y(425,60,'az not,\nçok bilgi'))),
 dict(t='dkcoz',h='İlk tam bulmacan',b='Üç hakkın var: yanlış rakam bir hak götürür. **Nedenini** söyleyemediğin rakamı yazma. Takılırsan ipucu iste; sana sonraki adımı ve nedenini söyler.',g=K2,ex='Bu bulmaca baştan sona **gizli tekle** çözülür. Bir dahakine ipucu sayını sıfıra indirmeyi dene.'),tag='Yap')

kilit=D('kilit','Kilitli aday',10,
 A('Rakamı koyamıyorsun ama…',
  T('Orta zorlukta tek göz hareketi yetmez. Yeni fikir: rakamın **yerini** bilmesen de **hangi hizada** olduğunu bilebilirsin.',t=kg('1568..429937124...8..965173.1.3.2.46..94812..2....6.1..9...8..1....19784.81...592',hl='c0')),
  T('Bak: 1. sütunda **4** yalnız şu iki hücreye sığıyor. Hangisi, bilmiyoruz. Ama ikisi de **sol alt kutuda**.',t=dict(cz='54 72',hl='c0')),
  T('Demek ki sol alt kutunun 4’ü bu ikisinden biri. Kutunun **öteki** hücrelerine 4 giremez: **sil**. Silmek yeni bir kesinlik açar.',t=dict(hl='b6',kot='56'))),
 dict(t='dkele',h='Adayı sil',b='Bir rakamın bütün olası yerleri yazılı. Tek hizaya **sıkıştığı** bölgeyi bul, sonra **silinecek** adaylara dokun.',tur=[
  dict(g='1568..429937124...8..965173.1.3.2.46..94812..2....6.1..9...8..1....19784.81...592',tek='kilit'),
  dict(g='45.31...7.23..761.71..8.34.17.6...9.6.57..1.2.3...1.76.41.7..6..678....12..163754',tek='kilit'),
  dict(g='6843...5.9536.....7124.5.6..7.9..6.5.4..5..7...57.8.2.8.75..43242.8375.653...47.8',tek='kilit')]),
 dict(t='dkcoz',h='Kilitli aday isteyen',b='Rakam avı bir yerde **durur**. O zaman notları yaz ve hizaya sıkışmış bir rakam ara.',g=KL,ex='Gazetede “orta” diye geçenlerin çoğu bu kadardır.'),tag='Yap')

ikili=D('ikili','İkililer',10,
 A('İki kişilik oda',
  T('İki hücrenin ikisinde de yalnız **1 ve 5** yazıyor. Hangisi 1, hangisi 5? Bilmiyoruz. Ama ikisi **birlikte** bu iki rakamı bitirir.',t=kg('864.9.1359725136843..846927...47.3..4.368.5727...354..638924751..7368249249.5.863',hl='c1',cz='19 64',**{'not':'19:15 64:15'})),
  T('Aynı sütundaki başka hücreye 1 de 5 de **giremez**. Oradaki notlardan sil. Buna **çıplak ikili** denir.',t=dict(kot='28 37 46',**{'not':'19:15 64:15 28:12589 37:19 46:1289'})),
  T('Tersi de var: bir kutuda **3 ve 7** yalnız iki hücreye sığıyorsa, o hücrelerdeki **başka** adaylar silinir. O da **gizli ikili**.',yeni=1,t=kg('.........'*9,hl='b4',cz='30 41',**{'not':'30:37 41:37 31:12 32:24 39:14 40:128'}))),
 dict(t='dkele',h='İkiliyi bul',b='Bütün adaylar yazılı. Sarı bölgede **aynı iki rakamı** taşıyan iki hücreye dokun.',tur=[dict(g='864.9.1359725136843..846927...47.3..4.368.5727...354..638924751..7368249249.5.863',tek='ikili'),dict(g='2.54.6397374592861.963..5246428517399..2..4567536492185.79..1.24.91.5673...7..9.5',tek='ikili')]),
 dict(t='dkcoz',h='İkili isteyen',b='Burada tek bir ikili bütün düğümü çözüyor. Takılana kadar rakam avı, sonra notlar.',g=IK),tag='Yap')

usta=D('usta','Zor ve en zor',10,
 A('Zorluk boşlukta değil',
  T('Bu iki bulmacanın ipucu sayısı **aynı**: otuz. Soldaki yalnız gizli tekle biter…',t=kg(K3)),
  T('…bu ise kilitli aday, ikili ve gizli ikili ister. Zorluğu boşluk sayısı değil, gereken **teknik** belirler.',t=dict(n=UL)),
  T('En az kaç ipucu gerekir? **17**. 2012’de bir ekip bilgisayarları aylarca çalıştırdı: 16 ipuçlu, tek çözümlü bir sudoku **yok**.',y=Y(425,60,'en az 17'))),
 A('X kanadı',
  T('Bir ileri adım. Bir rakam **iki satırda** da yalnız aynı **iki sütuna** sığıyor. Köşeleri bir dikdörtgen kurar.',t=kg('.........'*9,cz='10 16 55 61',hl='r1 r6',**{'not':'10:5 16:5 55:5 61:5'})),
  T('Rakam ya bir çaprazda ya ötekinde. Her iki halde de o iki sütun **dolar**: sütunların kalanından 5’i sil.',t=dict(hl='c1 c7',kot='28 43',**{'not':'10:5 16:5 55:5 61:5 28:5 43:5'}))),
 S('Bir satırda üç boş hücre kaldı. Notlar: ilkinde 2-6, ikincisinde 2-6, üçüncüsünde 2-6-9. Üçüncüye ne yazarsın?',['9: 2 ile 6 ilk iki hücreye kilitli','2: en çok o tekrar ediyor','6: en büyük çift rakam','Bilinemez, tahmin gerekir'],'İlk iki hücre 2 ile 6’yı kendi arasında paylaşacak. Üçüncüye kalan tek rakam **9**.'),
 dict(t='anlat',h='Adını duyacağın ötekiler',bicim='kartlar',b='Gazete sudokusu için bildiklerin yeter. Daha zorunda şu adlar geçer; hepsi bildiğin fikrin büyüğüdür.',beats=[
  dict(t='Üçlü',i='ikilinin büyüğü',b='Üç hücre aralarında yalnız **üç rakamı** paylaşıyorsa o üç rakam başka hücreden silinir. Her birinde üçünün de yazması gerekmez: 2-6, 6-9, 2-9 da üçlüdür.',yeni=1,a=dict(a=ob('kutu',110,130,w=100,h=84,t='2 6',c='#fffdf5',z1=26),b=ob('kutu',240,130,w=100,h=84,t='6 9',c='#fffdf5',z1=26),c=ob('kutu',370,130,w=100,h=84,t='2 9',c='#fffdf5',z1=26))),
  dict(t='Kılıçbalığı',i='X kanadının büyüğü',b='X kanadı iki satır, iki sütundu. Aynısı **üç satır, üç sütunla** olursa adı kılıçbalığıdır.',yeni=1,a=dict(t=kg('.........'*9,cz='10 13 16 37 40 43 64 67 70',hl='r1 r4 r7'))),
  dict(t='Değişik tahtalar',i='kural eklenir',b='**Çapraz** sudokuda iki köşegen de 1–9 ister. **Katil** sudokuda ipucu yerine toplamlar verilir. **Samuray**, iç içe geçmiş beş tahtadır.',yeni=1,a=dict(t=kg('.........'*9,cz=' '.join(str(i*10) for i in range(9))+' '+' '.join(str(8+i*8) for i in range(9)))))]),
 dict(t='dkcoz',h='Zor sudoku',b='Kursun son bulmacası: kilitli aday da ikili de gerekiyor. **Acele yok**; yarıda bırakıp sonra yeni bir gözle bakmak da bir tekniktir.',g=ZR,ex='Gerçekten zor bir sudoku çözdün. Tahmin etmeden biten her bulmaca aynı şeyi söyler: cevap hep oradaydı.'),tag='Yap')

yaz(ID,[('Bölüm 1: Göz','Rakam avı ve ilk bulmaca',[kural,not_]),('Bölüm 2: Silmek','Kilitli aday ve ikililer',[kilit,ikili]),('Bölüm 3: Usta','Zor sudoku',[usta])],
 sub='Tahmin yok, kanıt var. Bir rakamın girebileceği tek yeri gör, adayı sil, ikiliyi yakala. Takılınca ipucu sana cevabı değil, sonraki adımın nedenini söyler.',
 review=[dict(k='Gizli tek',v='Rakamı seç, kutuyu gez: tek yere sığıyorsa oraya.'),dict(k='Son aday',v='Hücrenin satırı, sütunu ve kutusu sekiz rakamı kullanmışsa kalan o.'),dict(k='Not',v='Rakam kutuda yalnız iki yere sığıyorsa köşeye yaz. Az not, çok bilgi.'),dict(k='Kilitli aday',v='Rakam bir bölgede tek hizaya sıkışmışsa o hizanın kalanından sil.'),dict(k='Çıplak ikili',v='İki hücrede aynı iki aday: bölgenin ötekilerinden silinir.'),dict(k='Gizli ikili',v='İki rakam yalnız iki hücreye sığıyorsa o hücrelerdeki başka adaylar silinir.'),dict(k='X kanadı',v='İki satırda aynı iki sütuna sığan rakam: sütunların kalanından sil.'),dict(k='Zorluk',v='Boşluk sayısı değil, gereken teknik. En az ipucu 17.')])
