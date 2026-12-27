"""kur.py'nin üstüne kısa yazımlar: haritasız derinleştirilen kursların hepsi kullanır."""
from kur import *
def ZZ(ad,metin,/,i=None,**a):   # card, date or step with drawn actors: title first
  r=T(metin,yeni=1,**a);r['t']=ad
  if i:r['i']=i
  return r
def FF(onek):
  def F(b,g,t=None,i=None,z=None):
    r=dict(b=b,g=onek+g)
    if t:r['t']=t
    if i:r['i']=i
    if z:r['z']=z
    return r
  return F
def B(bicim,h,*b,**k): return dict(t='anlat',h=h,bicim=bicim,beats=list(b),**k)
def soh(h,kisi_,ne,*d): return dict(t='sohbet',h=h,kisi=kisi_,ne=ne,d=[dict(m=q[0] if isinstance(q[0],list) else [q[0]],o=[list(o) for o in q[1:]]) for q in d])
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def tani(h,*tur): return dict(t='tani',h=h,tur=list(tur))
def q3(b,a,o,ex,no=('','','')): return dict(b=b,a=a,o=o,ex=ex,no=list(no))
def fms(q,b,bins,*items): return dict(t='fmsort',q=q,b=b,bins=[dict(k=k,n=n) for k,n in bins],items=[dict(zip(('i','t','a','ex','no'),v)) for v in items])
def cb(x,h,t,d='',c='#8a9aba',y=220,w=70): return ob('cubuk',x,y,h=h,w=w,t=t,d=d,c=c)
ODA=dict(zf=ob('fon',240,145,z=-9,c='#e9e3d8'),zz=ob('zemin',240,246,z=-8,c='#b3a184'))
GECE=dict(zf=ob('fon',240,145,z=-9,c='#1a2238'),zz=ob('zemin',240,246,z=-8,c='#30384e'))
KIR=dict(zf=ob('fon',240,145,z=-9,c='#dbe6ea'),zz=ob('zemin',240,240,z=-8,c='#8fa36a'))
def derin(ust,su='#5f9ec4',gok='#cfe4f0'): return dict(zf=ob('fon',240,145,z=-9,c=su),zz=ob('kutu',240,ust/2-6,z=-8,w=500,h=ust+12,t='',c=gok,cc='#9cc4dc'))
K='#b5302a';Yy='#2f7d43';OR='#b85a00';MV='#2f5a8a';G1='#4a463e'
