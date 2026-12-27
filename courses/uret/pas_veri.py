"""Pasifik haritası: dunya-harita.json'dan hafif çizgi (boylam 0-360, ondalık derece). Çıktı: veri/pasifik.json"""
import json,os
V=os.path.join(os.path.dirname(os.path.abspath(__file__)),'veri');H=json.load(open(V+'/dunya-harita.json',encoding='utf-8'))
def sade(P,e):
  if len(P)<3:return P
  a,b=P[0],P[-1];m,k=0,0
  for i in range(1,len(P)-1):
    X,Y=b[0]-a[0],b[1]-a[1];L=X*X+Y*Y;t=max(0,min(1,((P[i][0]-a[0])*X+(P[i][1]-a[1])*Y)/L)) if L else 0
    d=((P[i][0]-a[0]-X*t)**2+(P[i][1]-a[1]-Y*t)**2)**.5
    if d>m:m,k=d,i
  return sade(P[:k+1],e)[:-1]+sade(P[k:],e) if m>e else [a,b]
O={}
for k,R in H['il'].items():
  T=[]
  for r in R:
    x=y=0;P=[]
    for q in r.split(' '):
      a,b=map(int,q.split(','));x+=a;y+=b;P.append((x/H['kx']+H['b0'],H['e0']-y/H['ky']))
    P=[(lo+360 if lo<-25 else lo,la) for lo,la in P];X=[p[0] for p in P];Y=[p[1] for p in P]
    if max(X)<90 or min(X)>255 or max(Y)<-26 or min(Y)>66 or max(X)-min(X)>200:continue
    al=(max(X)-min(X))*(max(Y)-min(Y))
    if al<0.12:continue
    P=[(max(80,min(262,a)),max(-40,min(74,b))) for a,b in P];h=len(P)//2
    P=sade(P[:h+1],.18)[:-1]+sade(P[h:],.18)
    if len(P)>3:T.append(' '.join(f'{round(a*10)},{round(b*10)}' for a,b in P))
  if T:O[k]=T
s=json.dumps(O,separators=(',',':'));open(V+'/pasifik.json','w').write(s);print(len(s),len(O),' '.join(O))
