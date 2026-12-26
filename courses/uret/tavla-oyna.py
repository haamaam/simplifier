from kur import *
"""Tavla. Opening answers are the moves strong players (and backgammon programs) agree on; scripts/validate.mjs checks that
every listed move is legal for its roll."""
ID='tavla-oyna'
_E=os.path.dirname(os.path.abspath(__file__))+f'/{ID}.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku(ID)).items() for i,s in enumerate(ss) if s['t']=='tavla'},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
TR='#b85a00';KR='#b5483a';YS='#2f7d43';GR='#6b645c'
def eski(k,**q): return dict(E[k],**q)
def tt(me='24:2 13:5 8:3 6:5',op='1:2 12:5 17:3 19:5',**k): return ob('tvtahta',240,145,me=me,op=op,**k)
def Y(x,y,t,z=18,c=TR,**k): return yazi(x,y,t,z,c,**k)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def m(*q): return [[int(a) for a in x.split('/')] for x in q]
def Z(d,*iyi,n='',ip=None,pos=None):
  r=dict(d=d,iyi=[m(*q.split()) for q in iyi],**{'not':n})
  if ip:r['ip']=ip
  if pos:r['pos']=pos
  return r

tahta=D('tahta','Tahta ve yol',9,
 A('Beş bin yıllık yarış',
  T('İran’da, **Şehr-i Sûhte**’de yaklaşık 5.000 yıllık bir tahta ve zarlar bulundu. Oyun değişti, fikir aynı: **zar** ne verirse, onu **akılla** oynamak.',t=tt()),
  T('Sen **beyazsın**. Yirmi dört hane var, numaralar **senin** yolun: 24’ten başlayıp 1’e doğru inersin. Rakip tam tersine gider.',t=dict(hl='24')),
  T('Her oyuncunun **15 pulu** var ve oyun hep aynı dizilişle başlar: **24**’te 2, **13**’te 5, **8**’de 3, **6**’da 5. Rakibin dizilişi bunun aynadaki hâlidir.',t=dict(hl='24 13 8 6')),
  T('Son altı hane (1–6) **evin**. Bütün pulların oraya gelince toplamaya başlarsın. Hepsini ilk toplayan kazanır.',t=dict(hl='1 2 3 4 5 6'))),
 A('Zarın dili',
  T('Zar adları **Farsça** sayılardır: yek, dü, se, cihar, penç, şeş. “**Şeş beş**” 6-5, “dü şeş” yani **düşeş** 6-6.',**{f'z{i}':ob('tvzar',90+(i%3)*150,95+(i//3)*110,n=i+1,t=['yek','dü','se','cihar','penç','şeş'][i]) for i in range(6)}),
  T('Çift gelen zarların kendi adı vardır. 6-6 en sevilenidir.',yeni=1,**{f'c{i}{j}':ob('tvzar',68+(i%3)*160+j*44,88+(i//3)*124,n=i+1,w=38) for i in range(6) for j in range(2)},**{f'ad{i}':Y(90+(i%3)*160,140+(i//3)*124,['hepyek','dubara','düse','dörtcihar','dübeş','düşeş'][i],17) for i in range(6)}),
  T('İki zar, **iki ayrı** hamledir; istersen ikisini de aynı pulla oynarsın. **Çift** gelirse aynı sayıyı **dört** kez oynarsın.',yeni=1,t=tt()),
  T('Kahvede en çok kavga çıkaran kural: iki zarı da oynayabiliyorsan **oynamak zorundasın**. Yalnız biri oynanabiliyorsa **büyüğünü**.',t=dict(hl=''))),
 eski('tahta2',q='Arka pulu kurtar',b='6-5 geldi. En arkadaki pullarından **birini** 13’e kadar götür. Önce pula, sonra yeşil yere dokun.'),
 A('Açık pul, kapı',
  T('Tek duran pul **açıktır**. Rakip üstüne gelirse **kırılır**: ortadaki çubuğa gider, bütün yolu baştan yürür.',t=tt(me='24:2 13:5 8:1 7:2 6:5',hl='8')),
  T('İki ya da daha çok pulun durduğu hane **kapıdır**: rakip oraya **basamaz**. Tavla baştan sona kapı kurma işidir.',t=dict(me='24:2 13:5 8:2 6:4 5:2',hl='5 6 8')),
  T('Kırılan pul önce **girmek** zorundadır: rakibin evindeki boş bir haneden. Orada kaç kapısı varsa, girmek o kadar zor.',t=dict(me='13:5 8:3 6:6',bm=1,op='1:2 12:4 17:3 19:3 20:2 22:1',hl='19 20 21 22 23 24'))),
 eski('kirma2',q='Kır',b='Rakip 9’da tek pul bıraktı. 3-1 ile ona ulaş.'),
 eski('kirma5',q='Girerken vur',b='Pulun kırık, 4-2 geldi. Rakip de bir yerde açık vermiş. Hem gir hem **kır**.'),tag='Yap')

kapi=D('kapi','Açılış: kapı yapan zarlar',10,
 A('Hangi haneler altın?',
  T('En değerli kapı **5. hane**, sonra **4** ve **7**. Rakibin arka pulları tam bu yoldan kaçar; önlerine duvar örüyorsun.',t=tt(me='24:2 13:4 8:3 6:4 5:2',hl='4 5 7')),
  T('Yan yana **altı kapı** yaparsan arkasındaki pul **hiç** çıkamaz: hiçbir zar altı haneyi atlayamaz. Buna **prim** denir.',t=dict(me='24:2 9:2 8:2 7:2 6:3 5:2 4:2',op='1:2 12:4 17:4 19:5',hl='4 5 6 7 8 9')),
  T('Bazı zarlar hazır kapı getirir. Kural: bir haneye **iki ayrı yerden**, iki zarla aynı anda in.',t=dict(me='24:2 13:5 8:3 6:5',op='1:2 12:5 17:3 19:5',hl='8 6'))),
 dict(t='tvatlas',h='İlk zarın',b='Oyun yeni başladı. **Ustanın oynayacağı** hamleyi bul; hedefi ben söylemeyeceğim. Bir ipucu: evinde ya da hemen önünde yeni bir kapı ara.',tur=[
  Z([3,1],'8/5 6/5',n='3-1 açılışın en iyi zarı: **5. hane** kapandı.',ip='Bir haneye hem 3 hem 1 uzaklıktan in.'),
  Z([4,2],'8/4 6/4',n='4. hane: evinde ikinci duvar.',ip='Bir haneye hem 4 hem 2 uzaklıktan in.'),
  Z([6,1],'13/7 8/7',n='7, 8 ve 6: yan yana **üç** kapı. Rakibin altılıları kapandı.',ip='6 oynayınca nereye varıyorsun? 1 ile oraya kim gelir?'),
  Z([5,3],'8/3 6/3',n='3. hane biraz derin ama açılışta hazır kapı geri çevrilmez.',ip='Evinde bir hane daha kapanıyor.'),
  Z([6,6],'24/18 24/18 13/7 13/7',n='Düşeş: arka pullar ilerledi, önlerinde de duvar.',ip='Dört altılı: iki kapı birden.'),
  Z([3,3],'8/5 8/5 6/3 6/3','24/21 24/21 13/10 13/10','13/10 13/10 8/5 8/5','24/21 24/21 8/5 8/5','24/21 24/21 6/3 6/3',n='Üç üçlü çok esnektir: **5. hane** içinde olan her kurulum güçlü.',ip='Dört üçlün var: iki hamlesi 5. haneyi kapatabilir.'),
  Z([1,1],'8/7 8/7 6/5 6/5',n='Hepyek küçük görünür ama 5 ve 7 birden kapanır: açılışın en güzel sürprizi.',ip='7 ve 5’e aynı anda bak.')]),
 S('4, 5, 6 ve 8. hanelerde kapın var. Rakibin iki arka pulu senin 1. hanende. Tek zarla dışarı kaçabilmesi için hangi sayıya muhtaç?',['6: 7. hane hâlâ açık','5: 6. haneye konar','4: 5. haneye konar','3: 4. haneye konar'],'1’den saymaya başla: 3, 4 ve 5 uzaklık **kapalı**, 6 uzaklık 7. hane, açık. Oraya da kapı yaparsan beşli duvar olur ve altılı da kapanır.'),tag='Yap')

acilis=D('acilis','Açılış: kapı yapmayan zarlar',10,
 A('Asıl sınav burada',
  T('6-2, 4-1, 5-4… Hazır kapı yok. Ustalar iki şey yapar: ortadan bir pul **indirir** (13’ten), arkadan bir pulu **kıpırdatır** (24’ten).',t=tt(hl='13 24')),
  T('İnen pul bir sonraki turda **kapı malzemesi** olur. Açıkta kalmak kötü değil mi? **Erkenken** değil: kırılırsan az yol kaybedersin.',t=dict(me='24:2 13:4 10:1 8:3 6:5',hl='10')),
  T('Açık vereceksen **uzağa** ver. Rakip puluna 6 hane ve daha yakınsa bir zarla vurulursun; 7 ve ötesi **iki** zar ister.',t=dict(hl='',x=300),y=Y(56,110,'6 hane:\n36’da 17',15),y2=Y(56,180,'7 hane:\n36’da 6',15))),
 dict(t='tvatlas',h='Ustanın eli',b='Kapı yok. Ya ortadan malzeme indir, ya arka pulu öne al, ya ikisini birden. Bazı zarların **birden çok** doğru cevabı var.',tur=[
  Z([6,5],'24/18 18/13',n='İngilizcesi “âşığın sıçrayışı”: arka pul bir solukta ortaya, güvene vardı.',ip='İki zarı tek pulla dene.'),
  Z([5,2],'13/11 13/8','24/22 13/8',n='11’deki pul yarın 5 ya da 4’e kapı kurar.',ip='13’ten iki pul indirmeyi düşün.'),
  Z([4,3],'24/20 13/10','24/21 13/9','13/10 13/9',n='Üçü de oynanır: malzeme indirmek ya da rakibin 5. hanesine göz dikmek.',ip='Bir pul ortadan, bir pul arkadan.'),
  Z([6,4],'24/18 13/9','8/2 6/2','24/18 18/14',n='Üç ayrı üslup, üçü de eşit sayılır: ilerle, evi kapa ya da kaç.',ip='Kaçmak, ilerlemek ya da derin bir kapı.'),
  Z([2,1],'13/11 6/5','24/23 13/11',n='Cesur olan 5’e tek pul koyar: vurulmazsan altın kapı senin.',ip='Küçük zar: 13’ten malzeme indir.')]),
 eski('guvenli3',q='Uzaktan kapat',b='4’teki açık pul rakibin burnunun dibinde. 6-3 ile vurulma ihtimalini **en aza** indir.'),
 eski('guvenli4',q='İki yama',b='İki açığın var: 9 ve 5. 5-4 ile ikisini birden kapat.'),tag='Yap')

yaris=D('pip','Vur, kaç, yarış',10,
 A('Önde misin, geride mi?',
  T('Her pulun evden çıkana kadar gideceği hane sayısını topla: **pip**. Az olan **öndedir**. 6. hanedeki iki pul 12 pip eder.',t=tt(me='6:2 5:2 3:1',op='19:3 20:3 21:3',hl='6 5 3')),
  T('**Öndeysen** kaç: teması kes, yarışa çevir. **Gerideysen** kalma: rakibin evinde bir kapı tut, **açık vermesini** bekle.',yeni=1,k1=kt(130,130,'öndeyim\nkaçarım',180,84,'#d9f0dd',z1=21),k2=kt(350,130,'gerideyim\nbeklerim',180,84,'#ffe2c4',z1=21)),
  T('Bir atış ortalama **8 pip** getirir. 16 pip gerideysen iki atış gerideysin demektir.',y=Y(240,220,'8 pip = bir atış'))),
 eski('pip1'),
 eski('pip2',o=['Sen öndesin: 83’e 87','Rakip önde: 83’e 91','Eşit: 85’e 85','Rakip önde: 87’ye 79']),
 S('30 pip öndesin ama arkada, 24’te iki pulun kalmış. Rakip önlerine beş kapılık duvar örüyor. Şimdi 6‑5 geldi. Ne yaparsın?',['Bir pulumu hemen kaçırırım: duvar kapanıyor','Evimde güzel bir kapı yaparım','İkisini de yerinde bırakır, beklerim','Ortadaki pulları eve taşırım'],'Yarışta önde olmak, arkada **hapis** pul varken işe yaramaz. Kaçış hamlesi en çok **duvar bitmeden** değerlidir.'),
 A('Toplama',
  T('Bütün pulların evdeyse toplarsın: 6 gelince 6. haneden bir pul çıkar. O hanede pul yok ve daha **arkada** pul da yoksa en arkadakini alırsın.',t=tt(me='6:3 5:3 4:3 3:2 2:2 1:2',op='19:3 20:3 21:3 22:3 23:3',hl='6')),
  T('Rakibin evinde ya da çubukta pulu varken acele etme: arkadan **çift çift** boşalt, tek pul bırakma. Bu saatte kırılmak oyunu verir.',t=dict(me='6:2 5:3 4:4 3:2 2:2 1:2',op='1:1 19:4 20:4 21:3 22:3',hl='6'))),
 eski('topla5'),
 eski('sinav0',q='Kır ve kapat',b='5-3 geldi. Rakibin evinin önünde açığı var. En **sert** hamleyi bul: hem vur hem üstünü ört.'),tag='Yap')

oyun=D('oyun','Koçla bir oyun',14,
 A('Masaya oturmadan',
  T('Her elde aynı üç soruyu sor: **kırabilir** miyim? **Kapı** yapabilir miyim? Açık verirsem **kaç zar** beni vurur?',k1=kt(90,130,'kır?',120,70,'#ffd9cf',z1=24),k2=kt(240,130,'kapı?',120,70,'#d9f0dd',z1=24),k3=kt(390,130,'açık?',120,70,'#fff1cc',z1=24)),
  T('Rakip hiç pul toplayamadan sen bitirirsen **mars**: oyun **iki** sayılır. Umutsuzsan bile bir pulunu eve sokup toplamaya bak.',y=Y(240,220,'mars = 2 oyun'))),
 eski('oyun3',q='Koçlu oyun',b='İlk zarı sen atıyorsun; Türk usulü, çift de gelebilir. Çok daha iyi bir hamle **kaçırırsan** koç seni durdurur.',koc=1,ex='Tavlada iyi oyuncu da kaybeder. Ölçü skor değil, koçun kaç kez konuştuğudur.'),
 dict(t='anlat',h='Aynı tahta, başka oyunlar',bicim='kartlar',b='Burada öğrendiğin, kahvede “erkek tavlası” denen klasik oyun. Aynı tahtada başka oyunlar da oynanır.',beats=[
  dict(t='Hapis',i='kırmak yok',b='Rakibin tek pulunun üstüne gelirsen pul **kırılmaz**, altında **hapis** kalır; sen kalkana kadar oynayamaz. Bütün pullar tek hanede başlar.',yeni=1,a=dict(t=tt(me='24:15',op='1:15'))),
  dict(t='Gülbahar',i='çift zincirleme',b='Kırma ve hapis **yoktur**; tek pul bile haneyi kapatır. Çift atınca yalnız onu değil, **sıradaki çiftleri** de oynarsın. Ayrıntısı kahveden kahveye değişir; oturmadan sor.',yeni=1,a={f'z{i}':ob('tvzar',120+i*120,140,n=i+4) for i in range(3)}),
  dict(t='Turnuva tavlası',i='katlama küpü',b='Dünya turnuvalarında bir de **katlama küpü** vardır: önde olan “iki katına” der, rakip ya kabul eder ya eli bırakır.',yeni=1,a=dict(k=ob('kutu',240,130,w=110,h=110,t='2',c='#fffdf5',cc='#8a7a58',z1=54)))]),
 A('Zar mı, akıl mı?',
  T('Tek elde zar kazanır. **Yüz elde** iyi oyuncu. 1990’larda **TD-Gammon** adlı bir program, kendi kendine bir buçuk milyon oyun oynayarak ustaların seviyesine çıktı.',k=ob('kutu',240,130,w=250,h=90,t='1.500.000 oyun',c='#d5e6f2',z1=28)),
  T('Ustalara yeni şeyler de öğretti: bazı zarlarda beş kuşağın oynadığı açılışı **değiştirdiler**. Şans oyununda bile hatasını sayan ilerler.',y=Y(240,220,'hatanı say, zarı değil'))),tag='Yap')

yaz(ID,[('Bölüm 1: Tahta','Yol, zar, kırmak ve kapı',[tahta]),('Bölüm 2: Açılış','Ustanın ilk hamlesi',[kapi,acilis]),('Bölüm 3: Oyun','Yarış, toplama ve koçlu maç',[yaris,oyun])],
 sub='Zar gelir, karar senin. On iki açılış zarında ustanın hamlesini bul, açığını say, duvar ör, doğru anda kaç. Sonda bilgisayara karşı, yanında koçla bir oyun.',
 review=[dict(k='Zar adları',v='Yek 1, dü 2, se 3, cihar 4, penç 5, şeş 6.'),dict(k='Oynama zorunluluğu',v='İki zar da oynanıyorsa ikisi; biri oynanıyorsa büyüğü.'),dict(k='En değerli kapılar',v='5, sonra 4 ve 7.'),dict(k='Kapı yapan açılışlar',v='3-1: 5. hane. 4-2: 4. 6-1: 7. 5-3: 3.'),dict(k='Kapısız açılış',v='13’ten malzeme indir ya da 24’ten bir pul kıpırdat. 6-5: kaç.'),dict(k='Vurulma',v='6 hane uzakta 17/36, 7 hanede 6/36. Açık vereceksen uzağa ver.'),dict(k='Prim',v='Yan yana altı kapı: arkasındaki pul çıkamaz.'),dict(k='Önde ve geride',v='Öndeysen kaç, gerideysen rakip evinde kapı tut ve bekle.'),dict(k='Mars',v='Rakip hiç toplayamadan bitirirsen iki sayılır.')])
