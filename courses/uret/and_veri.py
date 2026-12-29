"""Endülüs haritası: İber yarımadası ve Mağrib yöre yöre, çevresi iri parçalarla (Atlas Okyanusu'ndan Şam'a). Yöntem sel_veri.py ile aynı (kentlere yakınlık, Voronoi).
Kullanım: python -X utf8 and_veri.py <ham veri klasörü>  → veri/and-harita.json, ../gorsel/and-kabartma.jpg   Birim 500 m.
Sınırlar YAKLAŞIKTIR; kursta da böyle yazar."""
import json,sys,os
import numpy as np,shapely
from shapely.geometry import shape,box
from shapely.ops import unary_union,transform
from cografya_veri import halkalar,cizgi,ac,golge,KOK
from sel_veri import bol
PRO=dict(b0=-12.5,e0=49.5,b1=41.5,e1=26.5,kx=178.0,ky=222.6,u=2)
IB=dict(
 GAL=('Galiçya',[(-8.4,43.2),(-8.6,42.3),(-7.6,42.4),(-7.4,43.4)]),
 AST=('Asturias',[(-5.9,43.35),(-5.0,43.3),(-4.0,43.3),(-6.6,43.3)]),
 LEO=('León',[(-5.6,42.6),(-6.4,42.5),(-5.75,41.6),(-5.7,41.0),(-6.5,40.7)]),
 KAS=('Burgos',[(-3.7,42.35),(-4.7,41.7),(-4.1,41.0),(-2.5,41.7),(-3.0,42.9),(-4.7,40.7)]),
 NAV=('Navarra',[(-1.65,42.8),(-2.4,42.5),(-2.4,43.1),(-1.7,43.2)]),
 ARA=('Aragon dağları',[(-0.5,42.55),(0.3,42.4),(0.9,42.6)]),
 ZAR=('Zaragoza',[(-0.9,41.65),(-1.6,41.4),(-0.4,42.1),(0.5,41.6),(-1.1,40.7),(-1.7,42.0),(-0.1,41.1)]),
 KAT=('Katalonya',[(2.15,41.4),(2.8,42.0),(1.5,42.0),(1.9,42.3),(1.2,41.5)]),
 TOR=('Tortosa',[(0.5,40.8),(1.1,41.05)]),
 VAL=('Valencia',[(-0.4,39.5),(-0.1,40.2),(-0.6,38.9),(-1.0,39.8),(0.0,38.8)]),
 BAL=('Balear adaları',[(2.9,39.6),(1.4,38.95),(4.1,39.95)]),
 MUR=('Murcia',[(-1.1,38.0),(-1.0,37.65),(-0.5,38.35),(-1.8,38.0),(-1.9,38.7),(-1.3,38.6)]),
 TOL=('Toledo',[(-4.0,39.85),(-3.2,40.65),(-3.7,40.4),(-4.9,39.95),(-2.1,40.1),(-2.9,39.6),(-3.0,39.0),(-4.0,39.1),(-2.2,40.9)]),
 BAD=('Badajoz',[(-6.95,38.9),(-6.3,38.9),(-6.3,39.5),(-5.8,38.6),(-5.8,40.0),(-7.0,39.6),(-6.6,38.3)]),
 LIZ=('Lizbon',[(-9.1,38.75),(-8.4,39.5),(-7.9,38.6),(-8.7,38.3)]),
 POR=('Porto ve Coimbra',[(-8.6,41.15),(-8.4,40.2),(-7.6,40.6),(-7.2,41.6),(-8.3,41.6),(-7.5,40.1)]),
 ALG=('Algarve',[(-8.0,37.15),(-8.6,37.25),(-7.8,37.9)]),
 SEV=('Sevilla',[(-6.0,37.4),(-6.9,37.3),(-6.3,36.6),(-5.5,37.4),(-5.8,37.9),(-6.8,37.7)]),
 KUR=('Córdoba',[(-4.8,37.9),(-4.9,38.4),(-4.4,37.5),(-5.2,37.7)]),
 JAE=('Jaén',[(-3.8,37.8),(-3.2,38.0),(-3.6,38.3),(-2.9,38.3)]),
 GRA=('Granada',[(-3.6,37.18),(-3.0,37.3),(-3.4,36.85),(-4.1,37.15),(-2.7,37.7)]),
 ALM=('Almería',[(-2.45,36.85),(-2.1,37.3),(-2.8,36.95)]),
 MAL=('Málaga',[(-4.45,36.75),(-5.15,36.75),(-4.8,36.6)]),
 CEB=('Algeciras ve Cebelitarık',[(-5.45,36.15),(-5.7,36.2),(-5.4,36.45)]))
BOL={
 'MAR':dict(TNC=[(-5.8,35.75),(-5.3,35.6),(-5.3,35.85),(-4.2,35.2)],FAS=[(-5.0,34.05),(-6.8,34.0),(-4.0,34.2),(-3.0,35.1),(-2.2,34.6),(-7.6,33.5)],MRK=[(-8.0,31.6),(-9.7,31.5),(-9.5,30.4),(-6.5,31.9),(-9.2,32.3),(-8.0,30.7)],SCL=[(-4.3,31.3),(-6.0,30.3),(-3.0,32.5),(-8,29),(-10.5,28.8)]),
 'DZA':dict(TLM=[(-1.3,34.9),(-0.6,35.7),(0.1,35.4),(0,33)],CEZ=[(3.0,36.7),(1.3,36.1),(4.5,36.3),(3,34.5)],BEC=[(5.1,36.7),(6.6,36.3),(7.7,36.8),(6,34.8)],SHR=[(-1,30.5),(3,31),(7,31),(-3,28.5),(2,27),(8,27)]),
 'FRA':dict(AKV=[(-0.6,44.8),(0.3,46.6),(1.4,43.6),(-1.2,46.1),(-0.4,43.4),(1.3,45.8)],NRB=[(3.0,43.2),(3.9,43.6),(2.6,42.7)],FRK=[(2.3,48.9),(0.7,47.6),(4.8,45.8),(5,47.3),(-1.7,48.1),(3.1,45.8),(6,49)],PRV=[(5.4,43.4),(7.2,43.8),(5.0,44.3),(6,45)])}
UL={'TUN':'IFR','LBY':'LIB','EGY':'MIS','JOR':'SAM','ISR':'SAM','PSX':'SAM','LBN':'SAM','SYR':'SAM','ITA':'ITA','VAT':'ITA','SMR':'ITA','GRC':'GRC','TUR':'TUR','CYP':'KIB','CYN':'KIB','SAH':'SHR'}
AD=dict(TNC='Tanca ve Sebte',FAS='Fas şehri',MRK='Marakeş',SCL='Sicilmase',TLM='Tlemsen',CEZ='Cezayir',BEC='Bicaye',SHR='Sahra',AKV='Akitanya',NRB='Narbonne',FRK='Frank ülkesi',PRV='Provence',IFR='İfrîkıye (Tunus)',LIB='Libya',MIS='Mısır',SAM='Şam ve Filistin',ITA='İtalya',GRC='Yunanistan',TUR='Anadolu',KIB='Kıbrıs')
IRM={'Guadalquivir':'vadi','Tagus':'taco','Tajo':'taco','Ebro':'ebro','Duero':'duero','Douro':'duero','Guadiana':'guadiana','Nile':'nil'}
def uret(ham):
  p=PRO;pr=lambda x,y,z=None:((np.asarray(x)-p['b0'])*p['kx'],(p['e0']-np.asarray(y))*p['ky']);cer=box(p['b0']-2,p['e1']-2,p['b1']+2,p['e0']+2);P={}
  def ekle(k,g): P[k]=unary_union([P[k],g]) if k in P else g
  ib=[]
  for f in ac(ham,'ne_10m_admin_0_countries'):
    a=f['properties']['ADM0_A3'];g=shape(f['geometry']).buffer(0).intersection(cer)
    if g.is_empty: continue
    if a in('ESP','PRT','GIB','AND'): ib.append(g)
    elif a in BOL:
      for k,v in bol2(g,BOL[a]).items(): ekle(k,v)
    else: ekle(UL.get(a,'_DIG'),g)
  g=unary_union(ib).intersection(box(-10,35.95,4.6,44))   # Kanarya, Sebte ve Melilla dışarıda
  for k,v in bol2(g,{k:q[1] for k,q in IB.items()}).items(): ekle(k,v)
  L={**{k:v[0] for k,v in IB.items()},**AD,'_DIG':''};il={};lab={}
  for k,g in P.items():
    s=transform(pr,g.buffer(.004).buffer(-.004)).simplify(4 if k in IB else 9).buffer(0);A=max(q.area for q in (s.geoms if hasattr(s,'geoms') else [s]));v=halkalar(s,min(1500 if k in IB else 6000,A*.5))
    if v: il[k]=v;c=max((g.geoms if hasattr(g,'geoms') else [g]),key=lambda q:q.area).representative_point();lab[k]=[L.get(k,k),round(c.x,2),round(c.y,2)]
  irm={}
  for f in ac(ham,'ne_10m_rivers_lake_centerlines'):
    q=f['properties'];k=IRM.get(q.get('name_en') or '') or IRM.get(q.get('name') or '')
    if k and f['geometry']:
      g=shape(f['geometry']).intersection(cer)
      if not g.is_empty: irm.setdefault(k,[]).append(transform(pr,g).simplify(5))
  irm={k:cizgi(unary_union(v),40) for k,v in irm.items()}
  H=dict(pro='and',siyasi=1,kure=1,tek='yöre',**{k:p[k] for k in('b0','e0','kx','ky','u')},w=round((p['b1']-p['b0'])*p['kx']),h=round((p['e0']-p['e1'])*p['ky']),zum=[150,5000],il=il,komsu={},gol=[],irmak=irm,yol={},hat={},kabart='and-kabartma',ilad=lab)
  H['kay']='Natural Earth · kabartma: Terrain Tiles';golge(ham,p,H['w'],H['h'],KOK+'/gorsel/and-kabartma.jpg',2000,5);return H
def bol2(g,seed):   # bol() extends its cells only over 0..90 E: shift by 20 degrees and back
  from shapely.affinity import translate
  return {k:translate(v,-20) for k,v in bol(translate(g,20),{k:[(x+20,y) for x,y in L] for k,L in seed.items()}).items()}
if __name__=='__main__':
  H=uret(sys.argv[1]);f=f'{KOK}/uret/veri/and-harita.json';json.dump(H,open(f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'));print(os.path.getsize(f),len(H['il']),{k:len(v) for k,v in H['irmak'].items()});print(' '.join(H['il']))
