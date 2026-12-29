"""Rusya haritası: Polonya'dan Bering Boğazı'na, bugünkü il sınırlarından toplanmış parçalar. Kullanım: python -X utf8 rus_veri.py <ham veri klasörü>
→ veri/rus-harita.json, ../gorsel/rus-kabartma.jpg   Birim 1 km. Eski sınırlar YAKLAŞIKTIR; kursta da böyle yazar. Doğu boylamları 180'i geçince sürer (Çukotka 185)."""
import json,sys,os
import numpy as np,shapely
from shapely.geometry import shape,box,Polygon
from shapely.affinity import translate
from shapely.ops import unary_union,transform
from cografya_veri import halkalar,cizgi,ac,golge,KOK
PRO=dict(b0=8.0,e0=79.0,b1=191.0,e1=33.0,kx=65.4,ky=111.3,u=1)
IL=dict(   # Rusya'nın bugünkü illeri → parça
 MOS=('Moskova',"Moskva|Moskovskaya|Vladimir|Kostroma|Nizhegorod"),TVE=('Tver',"Tver'"),YAR=('Yaroslavl',"Yaroslavl'|Ivanovo"),RYA=('Ryazan',"Ryazan'|Tula|Lipetsk"),
 NOV=('Novgorod',"Novgorod|Vologda|Arkhangel'sk|Nenets|Karelia|Murmansk"),LEN=('Neva ağzı','Leningrad|City of St. Petersburg'),PSK=('Pskov','Pskov'),
 SMO=('Smolensk',"Smolensk|Kaluga|Bryansk|Orel|Kursk|Belgorod"),KAZN=('Kazan','Tatarstan|Chuvash|Mariy-El|Udmurt|Mordovia|Ul\'yanovsk'),PER=('Perm','Kirov|Perm\'|Komi'),
 BOZ=('Volga–Don bozkırı','Voronezh|Tambov|Penza|Saratov|Samara|Volgograd|Rostov'),AST=('Astrahan',"Astrakhan'|Kalmyk"),URA=('Ural','Bashkortostan|Orenburg|Chelyabinsk|Sverdlovsk|Kurgan'),
 SIBB=('Batı Sibirya',"Tyumen'|Khanty-Mansiy|Yamal-Nenets|Omsk|Tomsk|Novosibirsk|Kemerovo|Altay|Gorno-Altay|Krasnoyarsk|Khakass"),TUV=('Tuva','Tuva'),
 SIBD=('Doğu Sibirya','Irkutsk|Sakha (Yakutia)|Buryat|Chita|Maga Buryatdan|Chukchi Autonomous Okrug|Kamchatka|None'),AMU=('Amur boyu',"Amur|Yevrey|Khabarovsk|Primor'ye"),SAH=('Sahalin','Sakhalin'),
 KAF=('Kuzeybatı Kafkasya',"Krasnodar|Adygey|Stavropol'|Karachay-Cherkess"),KAFD=('Kuzeydoğu Kafkasya','Kabardin-Balkar|North Ossetia|Ingush|Chechnya|Dagestan'),KAL=('Kaliningrad','Kaliningrad'),KIR=('Kırım','Crimea|Sevastopol'))
UK=dict(UKS=('Dinyeper’in solu','Chernihiv|Poltava|Sumy|Kharkiv'),UKG=('Kiev ve çevresi',"Kiev|Kiev City|Zhytomyr|Volyn|Rivne|Khmel'nyts'kyy|Vinnytsya|Cherkasy"),
 UKK=('Karadeniz bozkırı',"Odessa|Mykolayiv|Kherson|Zaporizhzhya|Dnipropetrovs'k|Donets'k|Luhans'k|Kirovohrad"),UKB=('Galiçya',"L'viv|Ternopil'|Ivano-Frankivs'k|Transcarpathia|Chernivtsi"))
UL=dict(BLR=('BLR','Beyaz Rusya'),EST=('EST','Estonya'),LVA=('LVA','Letonya'),LTU=('LTU','Litvanya'),FIN=('FIN','Finlandiya'),ALD=('FIN','Finlandiya'),MDA=('MDA','Besarabya'),GEO=('GEO','Gürcistan'),ARM=('ARM','Ermenistan'),AZE=('AZE','Azerbaycan'),KAZ=('KAZ','Kazakistan'),KAB=('KAZ','Kazakistan'),
 UZB=('UZB','Özbekistan'),TKM=('TKM','Türkmenistan'),KGZ=('KGZ','Kırgızistan'),TJK=('TJK','Tacikistan'),MNG=('MNG','Moğolistan'),CHN=('CHN','Çin'),JPN=('JPN','Japonya'),KOR=('KORE','Kore'),PRK=('KORE','Kore'),TUR=('TUR','Türkiye'),IRN=('IRN','İran'),
 SWE=('SWE','İsveç'),NOR=('NOR','Norveç'),DEU=('DEU','Almanya'),ROU=('ROU','Romanya'),HUN=('HUN','Macaristan'),SVK=('SVK','Slovakya'),CZE=('CZE','Çekya'),BGR=('BGR','Bulgaristan'))
POLR=Polygon([(17.8,51.0),(18.0,52.4),(19.0,53.1),(21.5,53.3),(22.6,54.6),(24.5,54.5),(24.5,50.4),(22,50.5),(20,50.1),(18.8,50.3)])
IRM={'Volga':'volga','Ob':'ob','Irtysh':'irtis','Yenisey':'yenisey','Yenisei':'yenisey','Lena':'lena','Amur':'amur','Don':'don','Dnipro':'dinyeper','Dnieper':'dinyeper','Kama':'kama','Neva':'neva','Ural':'ural'}
def uret(ham):
  p=PRO;pr=lambda x,y,z=None:((np.asarray(x)-p['b0'])*p['kx'],(p['e0']-np.asarray(y))*p['ky']);cer=box(p['b0']-2,p['e1']-2,p['b1']+2,p['e0']+4);P={}
  def kes(g):   # batı yarımküredeki Çukotka ucu 180'in doğusuna eklenir
    a=g.intersection(box(-20,-90,180,90));b=translate(g.intersection(box(-180,-90,-150,90)),360);return unary_union([a,b]).buffer(.006).intersection(cer)
  def ekle(k,g):
    if not g.is_empty:P.setdefault(k,[]).append(g)
  adm={}
  for k,(ad,L) in {**IL,**UK}.items():
    for n in L.split('|'):adm[n]=k
  Rk=dict(IL);var=set()
  for f in ac(ham,'ne_10m_admin_1_states_provinces'):
    q=f['properties']
    if q['adm0_a3'] not in('RUS','UKR'):continue
    n=str(q['name']);k=adm.get(n);var.add(n)
    if not k:print('il yok',n);continue
    ekle(k,kes(shape(f['geometry']).simplify(.01).buffer(0)))
  print('eksik',set(adm)-var)
  for f in ac(ham,'ne_50m_admin_0_countries'):
    a=f['properties']['ADM0_A3'];g=shape(f['geometry']).buffer(0)
    if a in('RUS','UKR'):continue
    g=kes(g)
    if a=='POL':
      ekle('POLR',g.intersection(POLR));ekle('POLB',g.difference(POLR));continue
    ekle(UL[a][0] if a in UL else '_DIG',g)
  L={**{k:v[0] for k,v in {**IL,**UK}.items()},**{v[0]:v[1] for v in UL.values()},'POLR':'Varşova çevresi','POLB':'Batı Polonya','_DIG':''}
  ALT=json.loads(json.dumps(list(P)));il={};lab={};P={k:unary_union(v) for k,v in P.items()}
  import time;t0=time.time();print('okundu')
  K=[k for k in P if k!='_DIG']+['_DIG'];kalan=None;G=[]
  for k in K:   # komşular üst üste binmesin: sonra gelen öncekinden kesilir
    g=shapely.difference(P[k],unary_union([P[q] for q in K[:K.index(k)] if P[q].intersects(P[k])]),grid_size=.0005);kalan=None;G.append(transform(pr,g).buffer(0))
  for k,g in zip(K,G):
    s=g.simplify(4 if k not in('_DIG','CHN','SIBB','SIBD') else 7).buffer(0);A=max(q.area for q in (s.geoms if hasattr(s,'geoms') else [s]));v=halkalar(s,min(1400,A*.5))
    if v:il[k]=v;c=max((P[k].geoms if hasattr(P[k],'geoms') else [P[k]]),key=lambda q:q.area).representative_point();lab[k]=[L.get(k,k),round(c.x,1),round(c.y,1)]
  gol=[transform(pr,shape(f['geometry'])).simplify(4) for f in ac(ham,'ne_50m_lakes') if f['geometry'] and shape(f['geometry']).intersects(cer) and f['properties'].get('featurecla')!='Reservoir'];gol=[q for g in gol for q in halkalar(g.buffer(0),1500)]
  print('parca',time.time()-t0);irm={}
  for f in ac(ham,'ne_50m_rivers_lake_centerlines'):
    q=f['properties'];k=IRM.get(q.get('name_en') or '') or IRM.get(q.get('name') or '')
    if k and f['geometry']:
      g=shape(f['geometry']).intersection(cer)
      if not g.is_empty:irm.setdefault(k,[]).append(transform(pr,g).simplify(5))
  irm={k:cizgi(unary_union(v),40) for k,v in irm.items()}
  print('irmak',time.time()-t0)
  H=dict(pro='rus',siyasi=1,kure=1,tek='bölge',**{k:p[k] for k in('b0','e0','kx','ky','u')},w=round((p['b1']-p['b0'])*p['kx']),h=round((p['e0']-p['e1'])*p['ky']),zum=[200,12000],il=il,komsu={},gol=gol,irmak=irm,yol={},hat={},kabart='rus-kabartma',ilad=lab)
  H['kay']='Natural Earth · kabartma: Terrain Tiles';golge(ham,p,H['w'],H['h'],KOK+'/gorsel/rus-kabartma.jpg',1700,4);return H
if __name__=='__main__':
  H=uret(sys.argv[1]);f=f'{KOK}/uret/veri/rus-harita.json';json.dump(H,open(f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'));print(os.path.getsize(f),len(H['il']),{k:len(v) for k,v in H['irmak'].items()});print(' '.join(H['il']))
