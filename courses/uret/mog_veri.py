"""Moğol çağı haritası: Avrasya, 1200 dolayının parçaları. Natural Earth ülkeleri elle çizilen bölge çokgenleriyle kesilir.
Kullanım: python -X utf8 mog_veri.py <ham veri klasörü> <arazi klasörü>  → veri/mog-harita.json, ../gorsel/mog-kabartma.jpg
Birim 500 m. Sınırlar YAKLAŞIKTIR: çağın sınırları kesin çizgi değildi; kursta da böyle yazar."""
import json,sys,os
import numpy as np,shapely
from shapely.geometry import shape,box,Polygon
from shapely.ops import unary_union,transform
from cografya_veri import halkalar,cizgi,ac,golge,KOK
PRO=dict(b0=-12.0,e0=80.0,b1=146.0,e1=-14.0,kx=157.4,ky=222.6,u=2)
# sıra önemli: önce gelen parça ortak alanı alır.  ad:(etiket, ülke kodları ya da '', çokgen ya da None)
C='CHN HKG MAC TWN'
PAR=[
('KORE','Kore','PRK KOR',None),('JPN','Japonya','JPN',None),
('MO','Moğolistan','',[(82,51),(90,51.5),(98,52.8),(108,53.5),(119,52.3),(121,47),(115.5,43.8),(110,42.4),(105,41.8),(97,42.8),(90,45),(84,47)]),
('XX','Batı Xia','CHN MNG',[(94,42.6),(97,42.9),(105,42),(108.5,40.8),(109.5,37.6),(105.5,35.8),(101,36.8),(94,39.2)]),
('JINK','Kuzey Çin','CHN RUS MNG PRK',[(105,42),(110,42.5),(115.5,43.9),(121,47),(119,52.4),(128,54),(139,49),(133,42),(125,39.6),(121.5,38.5),(122.8,36.8),(119,36.6),(114,35.2),(110.4,34.7),(104,36),(109.5,37.6),(108.5,40.8)]),
('JING','Kaifeng çevresi','CHN',[(104,36.3),(110.4,34.8),(114,35.3),(119,36.8),(123,37.2),(122,32.9),(114,32.4),(106,33.4),(103.5,34.2)]),
('DALI','Dali','CHN',[(97,28.6),(103,29),(104.6,26),(106,23.4),(102,20.5),(97,23.5)]),
('SONG','Güney Song','CHN HKG MAC',[(103.5,34.2),(106,33.4),(114,32.4),(122,33),(124,31),(121,25),(113,17),(107,17),(105,23.2),(104.6,26),(103,29),(102.6,32)]),
('TIB','Tibet','CHN IND NPL BTN',[(79,36.2),(90,38),(94,39.2),(101,36.8),(104,35.8),(103.5,33),(103,29),(98,28.2),(92,27.6),(86,28),(79,31)]),
('SIB','Güney Sibirya','RUS KAZ',[(77,56),(84,58.5),(94,57.5),(104,58),(113,55.5),(112,53.6),(98,52.8),(90,51.4),(82,51),(76,53)]),
('KARA','Karahıtay','',[(68,46),(72,47.5),(80,49.5),(82,51.2),(84,47),(90,45),(97,42.9),(94,42.6),(94,39.2),(90,38),(79,36.2),(75.5,36.8),(73.5,39),(70.5,41),(70,43)]),
('MAV','Maveraünnehir','UZB TJK KGZ TKM KAZ AFG',[(61.5,43.6),(64,45.5),(68,46),(70,43),(70.5,41),(73.5,39),(75.5,37),(71.5,36.8),(67.5,37.2),(65,37.6),(62.2,40.3)]),
('HARZ','Harezm','UZB TKM KAZ',[(54,38.5),(54,43),(58,46),(64,45.5),(61.5,43.6),(62.2,40.3),(65,37.6),(61,36.5)]),
('HARI','İran ve Horasan','IRN AFG PAK TKM',[(48.8,38.6),(54,38.3),(61,36.5),(65,37.4),(67.5,37.2),(71.8,36.8),(71,33),(66.5,29.5),(61.5,24.5),(56,25.5),(50,29),(46.4,33.6),(46.6,36)]),
('ABB','Bağdat','IRQ IRN KWT',[(41.5,36),(44,37.2),(46.4,36),(46.4,33.6),(50,29),(46,28),(40,31)]),
('AZER','Azerbaycan','AZE ARM IRN IRQ TUR GEO',[(43.4,39.8),(45.6,41.3),(50.8,41.2),(48.8,38.4),(46.6,36),(44,37),(42.6,37.8)]),
('GURC','Gürcistan','GEO RUS AZE',[(39.6,43.8),(44,43.2),(48,42),(47,41.1),(43.4,40.9),(41.4,41.3)]),
('TRAB','Trabzon','TUR',[(36.6,42.4),(36.8,41.0),(38.6,40.7),(40.6,40.7),(42.2,41.2),(42.2,42.4)]),
('SEL','Anadolu Selçukluları','TUR',[(29.4,39.2),(30.2,40.2),(32.6,42.2),(35.6,42.2),(38,40.9),(41.4,41.2),(43.4,41.2),(44.9,39.6),(43,37.8),(39.5,37.3),(36.5,37.7),(35,36),(32,35.8),(29.6,36.2)]),
('BIZ','İznik ve Balkanlar','TUR GRC BGR MKD ALB',None),
('MEM','Mısır ve Suriye','EGY SYR LBN ISR PSX JOR TUR',None),
('BUL','Volga Bulgarları','RUS',[(45.5,55),(46.5,58),(54,58.5),(56,55),(51.5,52.8),(47,53)]),
('RUS','Rus knezlikleri','RUS UKR BLR',[(22.5,49.2),(23.5,52),(26,56.5),(29,60),(42,61.5),(46.5,58),(45.5,55),(47,53),(41,51),(36,50.6),(31,49.2),(26,47.8)]),
('KIP','Kıpçak bozkırı','RUS UKR KAZ MDA ROU',[(26,47.8),(31,49.2),(36,50.6),(41,51),(47,53),(51.5,52.8),(56,55),(66,55.5),(76,54),(82,51.2),(80,49.5),(72,47.5),(68,46),(64,45.5),(58,46),(53.6,43),(48,42.4),(44,43.4),(39,44),(36,44),(32,45),(28,45.4)]),
('MAC','Macaristan','HUN SVK ROU SRB HRV',[(16,48.6),(19,49.6),(23,49),(26.4,47.6),(26.4,45.3),(20,44.8),(16,46)]),
('POL','Polonya','POL',None),
('ALT','Kutsal Roma','DEU AUT CZE CHE NLD BEL LUX',None),('ITA','İtalya','ITA',None),('FRA','Fransa','FRA',None),
('DEL','Delhi Sultanlığı','IND PAK BGD NPL',[(66.5,29.5),(71,33),(73,34.6),(78,31.5),(84,28),(92,26.5),(90,22),(78,22),(68,23)]),
('VIET','Dai Viet','VNM',[(102,23.5),(108.5,23.5),(108,18),(104.5,17.5),(102,20)]),('CAM','Champa','VNM',[(104.5,17.6),(109,17.6),(110,11),(107,11),(106.5,15)]),
('PAG','Pagan','MMR',None),]
def yumusak(p,n=3):   # Chaikin: köşeler yuvarlanır, sonra komşuya taşacak kadar büyür
  for _ in range(n): p=[q for a,b in zip(p,p[1:]+p[:1]) for q in((a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75))]
  return Polygon(p).buffer(.55)
def uret(ham,ar):
  p=PRO;pr=lambda x,y,z=None:((np.asarray(x)-p['b0'])*p['kx'],(p['e0']-np.asarray(y))*p['ky']);cer=box(p['b0']-3,p['e1']-3,p['b1']+3,p['e0']+4)
  U={}
  for f in ac(ham,'ne_50m_admin_0_countries'):
    g=shape(f['geometry']).buffer(0).intersection(cer)
    if not g.is_empty: U[f['properties']['ADM0_A3']]=g
  kara=unary_union(list(U.values()));kalan=kara;P={};AD={}
  for k,ad,ul,pol in PAR:
    b=unary_union([U[u] for u in ul.split() if u in U]) if ul else kara
    if pol: b=b.intersection(yumusak(pol))
    b=shapely.intersection(b,kalan,grid_size=.001).buffer(0)
    if b.is_empty: print('boş',k);continue
    P[k]=b;kalan=shapely.difference(kalan,b,grid_size=.001).buffer(0);AD[k]=ad
  P['_DIG']=kalan.buffer(.03).buffer(-.03);AD['_DIG']=''
  K=list(P);G=[transform(pr,P[k]).simplify(12) for k in K];il={}
  for k,s in zip(K,G):
    s=s.buffer(0);A=max((q.area for q in (s.geoms if hasattr(s,'geoms') else [s])),default=0);v=halkalar(s,min(6000 if k[0]!='_' else 9000,A*.5))
    if v: il[k]=v
  gol=[transform(pr,shape(f['geometry'])).simplify(10) for f in ac(ham,'ne_50m_lakes') if f['geometry'] and shape(f['geometry']).intersects(cer) and f['properties'].get('featurecla')!='Reservoir'];gol=[q for g in gol for q in halkalar(g.buffer(0),6000)]
  irm={};R={'Volga':'volga','Amu Darya':'ceyhun','Syr Darya':'seyhun','Huang':'sari','Yellow':'sari','Huang He':'sari','Chang Jiang':'yangtze','Yangtze':'yangtze','Orkhon':'orhun','Orhon':'orhun','Onon':'onon','Kerulen':'kerulen','Herlen':'kerulen','Selenga':'selenga','Don':'don','Dnipro':'dinyeper','Danube':'tuna','Tigris':'dicle','Euphrates':'firat','Indus':'indus','Irtysh':'irtis','Ertis':'irtis','Ili':'ili'};ad=set()
  for f in ac(ham,'ne_10m_rivers_lake_centerlines'):
    q=f['properties'];n=q.get('name_en') or q.get('name') or '';m=q.get('name') or '';ad.add(n);k=R.get(n) or R.get(m)
    if k and f['geometry']:
      g=shape(f['geometry']).intersection(cer)
      if not g.is_empty: irm.setdefault(k,[]).append(transform(pr,g).simplify(12))
  irm={k:cizgi(unary_union(v),60) for k,v in irm.items()}
  lab={}
  for k in il:
    c=max((P[k].geoms if hasattr(P[k],'geoms') else [P[k]]),key=lambda q:q.area).representative_point();lab[k]=[AD[k],round(c.x,1),round(c.y,1)]
  H=dict(pro='mog',siyasi=1,kure=1,tek='bölge',**{k:p[k] for k in('b0','e0','kx','ky','u')},w=round((p['b1']-p['b0'])*p['kx']),h=round((p['e0']-p['e1'])*p['ky']),zum=[200,14000],il=il,komsu={},gol=gol,irmak=irm,yol={},hat={},kabart='mog-kabartma',ilad=lab)
  H['kay']='Natural Earth · kabartma: Terrain Tiles';golge(ar,p,H['w'],H['h'],KOK+'/gorsel/mog-kabartma.jpg',1500,5)
  return H
if __name__=='__main__':
  H=uret(sys.argv[1],sys.argv[2]);f=f'{KOK}/uret/veri/mog-harita.json';json.dump(H,open(f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
  print(os.path.getsize(f),len(H['il']),{k:len(v) for k,v in H['irmak'].items()});print(' '.join(H['il']))
