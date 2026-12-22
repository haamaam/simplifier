"""kat.py "Category name" [filter regex] : list files in a Commons category (does not use the busy search index)"""
import sys,re
A=sys.argv[:];src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'wm.py'),encoding='utf-8').read().split("if sys.argv[1]=='search'")[0];exec(src)
for c in A[1].split('|'):
  try:r=api(action='query',generator='categorymembers',gcmtitle='Category:'+c,gcmtype='file',gcmlimit=60,prop='imageinfo',iiprop='size|extmetadata')
  except SystemExit: print('--',c,'bos');continue
  print('==',c)
  for p in r['query']['pages'].values():
    i=p['imageinfo'][0];m=i['extmetadata'];l=strip(m.get('LicenseShortName',{}).get('value'))
    if i['width']<450 or not re.search(A[2] if len(A)>2 else '.',p['title'],re.I) or p['title'].lower().endswith(('.svg','.ogg','.webm','.pdf','.tif','.tiff')): continue
    print(' ',p['title'],'|',i['width'],'x',i['height'],'|',l)
