"""on.py "Prefix|Prefix" : list Commons files whose name starts with a prefix (no search index needed)"""
import sys,os
A=sys.argv[:];src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'wm.py'),encoding='utf-8').read().split("if sys.argv[1]=='search'")[0];exec(src)
import time
for p in A[1].split('|'):
  time.sleep(2.5)
  print('==',p)
  try:r=api(action='query',list='allimages',aiprefix=p,ailimit=14,aiprop='size|extmetadata')
  except SystemExit: print('  bos');continue
  for i in r['query']['allimages']: print('  File:'+i['name'].replace('_',' '),'|',i['width'],'x',i['height'],'|',strip(i['extmetadata'].get('LicenseShortName',{}).get('value')))
