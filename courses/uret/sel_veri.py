"""Selçuklu haritası: Anadolu yöre yöre, çevresi iri parçalarla (Mısır'dan Maveraünnehir'e). Her yöre, içindeki kentlerin yakınlığına göre çizilir (Voronoi).
Kullanım: python -X utf8 sel_veri.py <ham veri klasörü> <arazi klasörü>  → veri/sel-harita.json, ../gorsel/sel-kabartma.jpg   Birim 500 m.
Sınırlar YAKLAŞIKTIR: çağın sınırları kesin çizgi değildi; kursta da böyle yazar."""
import json,sys,os
import numpy as np,shapely
from shapely.geometry import shape,box,MultiPoint,Point
from shapely.ops import unary_union,transform
from cografya_veri import halkalar,cizgi,ac,golge,KOK
PRO=dict(b0=21.5,e0=46.5,b1=69.0,e1=23.5,kx=178.0,ky=222.6,u=2)
# Anadolu: ad, kentler (boylam,enlem)
TR=dict(
 TRK=('Trakya',[(26.6,41.7),(27.5,41.0),(28.9,41.15),(26.7,40.75),(27.4,41.9)]),
 IZN=('İznik ve Bursa',[(29.7,40.45),(29.1,40.15),(29.9,40.8),(30.4,40.75),(31.2,40.8),(28.1,40.3),(29.2,40.95),(31.4,41.25)]),
 KRS=('Karesi',[(27.9,39.65),(26.9,39.6),(26.4,40.0),(28.1,39.95),(27.0,39.3)]),
 SAR=('Saruhan',[(27.4,38.65),(27.9,38.9),(28.4,38.55),(27.2,39.0)]),
 AYD=('Aydın',[(27.15,38.35),(27.8,37.9),(28.3,38.1),(27.4,38.0),(28.7,38.0)]),
 MEN=('Menteşe',[(28.0,37.35),(28.4,37.1),(28.9,37.3),(29.1,36.7),(27.5,37.1)]),
 GER=('Kütahya ve Denizli',[(30.0,39.4),(29.1,38.7),(30.5,38.75),(29.1,37.9),(29.4,39.1),(29.6,38.4)]),
 HAM=('Isparta',[(30.55,37.8),(30.9,38.0),(31.2,38.3),(30.2,37.5)]),
 TEK=('Antalya',[(30.7,36.95),(30.2,36.6),(31.3,37.0),(29.7,36.4)]),
 ALA=('Alanya',[(32.0,36.6),(31.8,36.9),(32.5,36.3)]),
 SOG=('Söğüt ve Eskişehir',[(30.2,40.0),(30.55,39.75),(31.0,39.7),(30.1,40.2)]),
 ANK=('Ankara',[(32.85,39.95),(31.7,39.5),(33.6,39.9),(32.5,39.3),(34.1,39.3),(33.2,40.2)]),
 KON=('Konya',[(32.5,37.9),(31.7,38.3),(33.2,38.6),(33.6,37.8),(34.0,38.4),(31.8,37.5),(33.4,38.1)]),
 KRM=('Karaman ve İçel',[(33.2,37.2),(33.0,36.7),(33.6,36.6),(33.9,37.2)]),
 KIL=('Kilikya',[(35.3,37.0),(34.6,36.9),(35.8,37.5),(36.1,37.0),(35.2,37.5)]),
 ANT=('Antakya',[(36.15,36.2),(36.2,36.55)]),
 KAY=('Kayseri',[(35.5,38.7),(34.7,38.6),(36.0,38.9),(35.9,38.3),(34.8,39.6),(34.8,38.0)]),
 SIV=('Sivas, Tokat, Amasya',[(37.0,39.75),(36.55,40.3),(35.8,40.65),(35.0,40.5),(36.9,40.6),(37.6,40.2),(36.0,39.6),(35.9,40.1)]),
 KAS=('Kastamonu',[(33.8,41.4),(33.6,40.6),(32.6,41.2),(32.3,41.6),(32.2,40.8)]),
 SIN=('Sinop ve Samsun',[(35.1,41.9),(36.3,41.25),(35.2,41.4)]),
 TRB=('Trabzon',[(39.7,40.95),(38.4,40.85),(40.5,41.0),(37.5,41.0),(39.5,40.6),(41.2,41.25)]),
 MAL=('Malatya',[(38.3,38.35),(37.2,38.2),(37.5,38.7),(38.7,38.1),(39.2,38.65)]),
 URF=('Urfa',[(38.8,37.15),(37.4,37.05),(38.3,37.75),(36.95,37.6),(39.6,36.9)]),
 ART=('Mardin ve Diyarbakır',[(40.7,37.3),(40.2,37.9),(41.0,38.15),(41.4,37.5),(42.2,37.4),(39.8,38.3)]),
 MNG=('Erzincan ve Divriği',[(39.5,39.75),(38.1,39.35),(38.8,39.4),(38.7,40.1),(40.2,39.7),(39.5,39.1)]),
 SAL=('Erzurum',[(41.3,39.9),(40.6,40.3),(42.1,40.1),(41.0,39.45),(42.0,40.6),(42.4,41.1)]),
 AHL=('Ahlat, Malazgirt, Van',[(42.5,38.75),(42.55,39.15),(43.4,38.5),(41.8,38.8),(43.8,37.6),(43.0,39.6),(44.1,39.3),(42.6,38.1)]),
 KRZ=('Kars ve Ani',[(43.1,40.6),(43.4,40.3),(42.8,41.1),(43.9,40.0)]))
UL={'GRC':'GRC','BGR':'BAL','MKD':'BAL','ALB':'BAL','SRB':'BAL','KOS':'BAL','ROU':'KUZ','MDA':'KUZ','UKR':'KUZ','RUS':'KUZ','GEO':'GUR','CYP':'KIB','CYN':'KIB','LBY':'LIB','EGY':'MIS','JOR':'FIL','ISR':'FIL','PSX':'FIL','LBN':'FIL','SAU':'ARB','KWT':'IRK','IRQ':'IRK','ARM':'ERM','AZE':'AZR','UZB':'MAV','KAZ':'BZK','AFG':'GAZ','PAK':'GAZ','TJK':'MAV','KGZ':'MAV','OMN':'ARB','ARE':'ARB','QAT':'ARB','BHR':'ARB'}
AD=dict(GRC='Yunanistan',BAL='Balkanlar',KUZ='Kuzey bozkırları',GUR='Gürcistan',KIB='Kıbrıs',LIB='Libya',MIS='Mısır',FIL='Filistin',ARB='Arabistan',IRK='Irak',ERM='Ermenistan',AZR='Azerbaycan',MAV='Maveraünnehir',BZK='Oğuz bozkırı',GAZ='Gazne',KRI='Kırım',HAL='Halep',SAM='Şam',HOR='Horasan',FAR='Fars',IAC='Rey ve İsfahan',KRN='Kirman',HAR='Harezm',MER='Merv')
BOL={ # büyük ülkeler de kentlere göre bölünür
 'SYR':dict(HAL=[(37.1,36.2),(38.5,36.3),(36.7,35.5),(40.5,36.5),(39,35.6)],SAM=[(36.3,33.5),(38.3,34.5),(36.7,34.6),(40.3,34.9)]),
 'IRN':dict(AZR=[(46.3,38.0),(48.3,38.2),(45.1,37.5),(47,36.5)],IAC=[(51.4,35.6),(51.7,32.6),(48.5,34.8),(53.5,35.6),(50,36.3),(54,32),(47.5,33.5)],FAR=[(52.5,29.6),(50.5,30.5),(54,27.5),(48.7,31.3)],KRN=[(57.1,30.3),(58,28),(60.5,29),(60,26),(56,31.5)],HOR=[(58.8,36.2),(59.6,36.3),(57,37),(59,33.5),(56.5,34.5),(55.5,37.2),(60,34.5)]),
 'TKM':dict(MER=[(62.2,37.6),(61.2,36.5),(63.5,37.2),(58.4,38),(65,38)],HAR=[(59.2,42.3),(60,41.5),(55,41.5),(57,40.5),(54,39.6),(62,39.6)]),
 'UZB':dict(HAR=[(60.4,42),(59.5,43.5),(57.5,43.5)],MAV=[(64.4,39.8),(67,39.7),(66,41.5),(69,41)]),
 'UKR':dict(KRI=[(34.3,45.1),(35.0,45.0),(33.6,45.4)],KUZ=[(33.5,46.6),(36,47),(30,46.5),(38,48)]),
 'RUS':dict(KRI=[(34.1,45.1),(35.2,45.1)],KUZ=[(38.5,45.5),(37.3,45.3),(45,46),(40,44.5)])}
def bol(g,seed):   # her noktanın en yakın olduğu alan
  P=[(k,p) for k,L in seed.items() for p in L];O=np.array([[p[0]*.8,p[1]] for _,p in P])
  V=shapely.voronoi_polygons(MultiPoint(O),extend_to=box(0,0,90,70));R={}
  for v in V.geoms:
    d=[v.distance(Point(q)) for q in O];k=P[int(np.argmin(d))][0];w=transform(lambda x,y,z=None:(np.asarray(x)/.8,y),v);R.setdefault(k,[]).append(w.buffer(1e-6))
  return {k:unary_union(v).intersection(g).buffer(0) for k,v in R.items()}
def uret(ham,ar):
  p=PRO;pr=lambda x,y,z=None:((np.asarray(x)-p['b0'])*p['kx'],(p['e0']-np.asarray(y))*p['ky']);cer=box(p['b0']-2,p['e1']-2,p['b1']+2,p['e0']+2);P={}
  def ekle(k,g): P[k]=unary_union([P[k],g]) if k in P else g
  for f in ac(ham,'ne_10m_admin_0_countries'):
    a=f['properties']['ADM0_A3'];g=shape(f['geometry']).buffer(0).intersection(cer)
    if g.is_empty: continue
    if a=='TUR':
      for k,v in bol(g,{k:q[1] for k,q in TR.items()}).items(): ekle(k,v)
    elif a in BOL:
      for k,v in bol(g,BOL[a]).items(): ekle(k,v)
    else: ekle(UL.get(a,'_DIG'),g)
  L={**{k:v[0] for k,v in TR.items()},**AD,'_DIG':''};il={};lab={}
  for k,g in P.items():
    s=transform(pr,g.buffer(.004).buffer(-.004)).simplify(4 if k in TR else 9).buffer(0);A=max(q.area for q in (s.geoms if hasattr(s,'geoms') else [s]));v=halkalar(s,min(1500 if k in TR else 6000,A*.5))
    if v: il[k]=v;c=max((g.geoms if hasattr(g,'geoms') else [g]),key=lambda q:q.area).representative_point();lab[k]=[L.get(k,k),round(c.x,2),round(c.y,2)]
  gol=[q for f in ac(ham,'ne_10m_lakes') if f['geometry'] and shape(f['geometry']).intersects(cer) and f['properties'].get('featurecla')!='Reservoir' for q in halkalar(transform(pr,shape(f['geometry'])).simplify(5).buffer(0),3000)]
  R={'Amu Darya':'ceyhun','Syr Darya':'seyhun','Tigris':'dicle','Euphrates':'firat','Kizilirmak':'kizilirmak','Kızılırmak':'kizilirmak','Sakarya':'sakarya','Buyuk Menderes':'menderes','Büyük Menderes':'menderes','Murat':'murat','Nile':'nil','Aras':'aras'};irm={}
  for f in ac(ham,'ne_10m_rivers_lake_centerlines'):
    q=f['properties'];k=R.get(q.get('name_en') or '') or R.get(q.get('name') or '')
    if k and f['geometry']:
      g=shape(f['geometry']).intersection(cer)
      if not g.is_empty: irm.setdefault(k,[]).append(transform(pr,g).simplify(6))
  irm={k:cizgi(unary_union(v),40) for k,v in irm.items()}
  H=dict(pro='sel',siyasi=1,kure=1,tek='yöre',**{k:p[k] for k in('b0','e0','kx','ky','u')},w=round((p['b1']-p['b0'])*p['kx']),h=round((p['e0']-p['e1'])*p['ky']),zum=[150,5000],il=il,komsu={},gol=gol,irmak=irm,yol={},hat={},kabart='sel-kabartma',ilad=lab)
  H['kay']='Natural Earth · kabartma: Terrain Tiles';golge(ar,p,H['w'],H['h'],KOK+'/gorsel/sel-kabartma.jpg',1700,5);return H
if __name__=='__main__':
  H=uret(sys.argv[1],sys.argv[2]);f=f'{KOK}/uret/veri/sel-harita.json';json.dump(H,open(f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'));print(os.path.getsize(f),len(H['il']),{k:len(v) for k,v in H['irmak'].items()});print(' '.join(H['il']))
