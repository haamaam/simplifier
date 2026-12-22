import os;KOK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..').replace('\\','/')
import sys,glob
from PIL import Image,ImageDraw
fs=sorted(glob.glob(KOK+'/courses/gorsel/'+sys.argv[1]+'*.jpg'));n=5
o=Image.new('RGB',(n*300,((len(fs)+n-1)//n)*250),'#222');d=ImageDraw.Draw(o)
for i,f in enumerate(fs):
  im=Image.open(f);im.thumbnail((296,230));o.paste(im,(i%n*300,i//n*250));d.text((i%n*300+4,i//n*250+234),f.replace('\\','/').split('/')[-1],fill='#fff')
o.save(sys.argv[2])
