"""small.py <course> : all lesson sheets side by side at reading size, cropped to the part above the buttons"""
import sys,glob
from PIL import Image
id=sys.argv[1];fs=sorted(glob.glob(f'o_{id}/{id}/L*_S*.png'));W=205;out=[]
cells=[]
for f in fs:
  im=Image.open(f).convert('RGB');n=max(1,round((im.width-10)/400))
  for i in range(n):
    if i==1 and n in(2,3) and im.width<1300: pass
    c=im.crop((10+i*400,70,10+i*400+390,680));cells.append(c.resize((W,int(610*W/390)),Image.LANCZOS))
cols=9;h=cells[0].height;per=cols*6
for p in range(0,len(cells),per):
  q=cells[p:p+per];o=Image.new('RGB',(cols*(W+4),((len(q)+cols-1)//cols)*(h+4)),'#888')
  for i,c in enumerate(q):o.paste(c,(i%cols*(W+4),i//cols*(h+4)))
  o.save(f'sm_{id}_{p//per}.png');print(f'sm_{id}_{p//per}.png',o.size,len(q))
