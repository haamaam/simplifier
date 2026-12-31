"""Narration of a ders filmi: one MP3 per chapter + an index (a sentence = a byte range of its chapter's file).
Voice chosen by the user on 2026-12-31: a designed (not a real person's) documentary narrator, courses/ses/anlatici.flac, spoken by
VoxCPM2 (openbmb, Apache-2.0) on this laptop's GPU. A paragraph is read in one go, so the intonation follows its meaning, and is
cut at the pauses between sentences afterwards. The reference gives only the timbre: with prompt_wav_path (continuation) its
tail leaked into the first syllable ("Önce" → "lence"). Work files: <work>/<paragraph key>-<try>.wav, so every step resumes.
    <venv voxcpm>  scripts/film_ses.py uret   <course> <work> <model dir> [seconds]     reads what is missing or was rejected
    <venv whisper> scripts/film_ses.py denet  <course> <work> <whisper dir> [seconds]   listens, compares, finds the cuts
    <venv ffmpeg>  scripts/film_ses.py paket  <course> <work>                           writes courses/ses/<course>.json, -<n>.mp3
Repeat uret + denet until denet says 0 kaldı. Low priority; uret waits while the GPU is hot."""
import sys,json,re,os,subprocess,ctypes,time,hashlib,difflib,wave
import numpy as np
KOK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');SES=os.path.join(KOK,'courses','ses')
DENE=5
BIR=['','bir','iki','üç','dört','beş','altı','yedi','sekiz','dokuz'];ON=['','on','yirmi','otuz','kırk','elli','altmış','yetmiş','seksen','doksan']
def sayi(n):
    if n==0:return 'sıfır'
    r=[]
    for b,ad in((10**6,'milyon'),(1000,'bin')):
        if n>=b:
            q=n//b;n%=b;r+=([] if b==1000 and q==1 else [sayi(q)])+[ad]
    if n>=100:r+=([] if n//100==1 else [BIR[n//100]])+['yüz'];n%=100
    return ' '.join(r+[w for w in(ON[n//10],BIR[n%10]) if w])
SIRA={'bir':'birinci','iki':'ikinci','üç':'üçüncü','dört':'dördüncü','beş':'beşinci','altı':'altıncı','yedi':'yedinci','sekiz':'sekizinci','dokuz':'dokuzuncu','on':'onuncu','yirmi':'yirminci','otuz':'otuzuncu','kırk':'kırkıncı','elli':'ellinci','yüz':'yüzüncü','bin':'bininci'}
OKU={'Misak-ı Millî':'Misakı Millî','Kuva-yi Milliye':'Kuvayi Milliye','Kocatepe':'Koca Tepe'}   # written → spoken
def okunus(t):
    """as it is read aloud: numbers in words with their suffix joined"""
    def sira(m):
        w=sayi(int(m[1])).split();return ' '.join(w[:-1]+[SIRA.get(w[-1],w[-1])])+' '
    for a,b in OKU.items():t=t.replace(a,b)
    t=re.sub(r'\b(\d{1,3})\. (?=[A-ZÇĞİÖŞÜ])',sira,t)
    t=re.sub(r'(\d+),(\d+)',lambda m:sayi(int(m[1]))+' virgül '+sayi(int(m[2])),t)
    t=re.sub(r"(\d+)[’'](?=\w)",r'\1',t);t=re.sub(r'\d+',lambda m:sayi(int(m[0])),t)
    return t.replace('–',', ')
def sade(t):return re.sub(r'[^a-zçğıöşü]','',okunus(t.replace('Mehmet','Mehmed')).replace('I','ı').replace('İ','i').lower().translate(str.maketrans('âîû','aiu')))
def paragraf(kid):
    L=json.loads(subprocess.run(['node',os.path.join(KOK,'scripts','film-cumle.mjs'),kid],capture_output=True,check=True).stdout.decode('utf8'));G={}
    for c in L:G.setdefault(c['g'],[]).append(c)
    return [(hashlib.sha1(' '.join(okunus(c['t']) for c in q).encode()).hexdigest()[:12],q) for q in G.values()]
def dusuk():
    if os.name=='nt':
        k=ctypes.windll.kernel32;k.GetCurrentProcess.restype=ctypes.c_void_p;k.SetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess()),0x4000)
def sonuc(W,a):
    p=os.path.join(W,a+'.json');return json.load(open(p,encoding='utf8')) if os.path.exists(p) else []
IYI=0.955
def oku(f):
    w=wave.open(f);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768;return a,w.getframerate()
def uret(kid,W,model,sn=250):
    dusuk();t0=time.time();os.makedirs(W,exist_ok=True);is_=[]
    for a,q in paragraf(kid):
        r=sonuc(W,a);n=len(r)
        if any(x['p']>=IYI for x in r) or n>=DENE or os.path.exists(os.path.join(W,f'{a}-{n}.wav')):continue
        is_.append((a,n,' '.join(okunus(c['t']) for c in q)))
    print(len(is_),'paragraf okunacak',flush=True)
    if not is_:return
    import torch;torch.set_num_threads(3);from voxcpm import VoxCPM
    m=VoxCPM.from_pretrained(model,load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate;ref=os.path.join(SES,'anlatici.flac');top=0;k=0
    for a,n,t in is_:
        if time.time()-t0>float(sn):break
        while int(subprocess.run(['nvidia-smi','--query-gpu=temperature.gpu','--format=csv,noheader'],capture_output=True,text=True).stdout.split()[0])>80:time.sleep(4)
        torch.manual_seed(7+n);s=np.asarray(m.generate(text=t,reference_wav_path=ref,cfg_value=2.0,inference_timesteps=10),np.float32)
        g=os.path.join(W,f'{a}-{n}.tmp');w=wave.open(g,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes());w.close();os.replace(g,g[:-4]+'.wav');top+=len(s)/sr;k+=1
    print(k,'okundu,',round(top),'sn ses,',round(time.time()-t0),'sn sürdü',flush=True)
def kes(a,sr,W,C):
    """cut points between sentences: near where the recogniser heard the last word end, in the middle of the longest quiet stretch"""
    S=[sade(c['t']) for c in C];top=sum(map(len,S));H=''.join(sade(w[2]) for w in W);T=[]
    for w in W:T+=[(w[0],w[1])]*len(sade(w[2]))
    M=difflib.SequenceMatcher(None,''.join(S),H,autojunk=False).get_matching_blocks();h=int(.01*sr);e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a)-h,h)]);es=max(.006,.06*np.percentile(e,90));r=[];yer=0
    def cevir(i):
        for b in M:
            if b.a<=i<b.a+b.size:return b.b+i-b.a
        return None
    for s in S[:-1]:
        yer+=len(s);x=[cevir(i) for i in range(yer-1,max(-1,yer-6),-1)];x=next((v for v in x if v is not None),None);y=next((v for v in (cevir(i) for i in range(yer,min(top,yer+5))) if v is not None),None)
        if x is None or y is None:return None
        lo,hi=T[x][1]-.45,T[y][0]+.45;i=max(int(lo/.01),0);j=min(int(hi/.01),len(e));en=(0,0);b=None
        for z in range(i,j+1):
            if z<j and e[z]<es:b=z if b is None else b
            elif b is not None:en=max(en,(z-b,b));b=None
        if en[0]<7:return None
        r.append(round((en[1]+en[0]*.55)*.01,3))
    return r if all(p<q for p,q in zip([0]+r,r+[len(a)/sr])) else None
def denet(kid,W,model,sn=250):
    dusuk();t0=time.time();P=paragraf(kid);m=None
    for a,q in P:
        r=sonuc(W,a);f=os.path.join(W,f'{a}-{len(r)}.wav')
        if not os.path.exists(f):continue
        if time.time()-t0>float(sn):break
        if m is None:
            from faster_whisper import WhisperModel;m=WhisperModel(model,device='cpu',compute_type='int8',cpu_threads=4)
        s,sr=oku(f);n=int(len(s)*16000/sr);x=np.interp(np.arange(n)*sr/16000,np.arange(len(s)),np.convolve(s,np.ones(3)/3,'same')).astype(np.float32)
        g,_=m.transcribe(np.concatenate([x,np.zeros(4000,np.float32)]),language='tr',beam_size=3,word_timestamps=True,condition_on_previous_text=False);w=[(z.start,z.end,z.word) for y in g for z in y.words]
        d=''.join(z[2] for z in w).strip();o=difflib.SequenceMatcher(None,''.join(sade(c['t']) for c in q),sade(d),autojunk=False).ratio();c=kes(s,sr,w,q);hiz=sum(len(k['t']) for k in q)/(len(s)/sr)
        if c is None or not 8<hiz<21:o=min(o,.5)
        if sade(okunus(q[0]['t']).split()[0])[:4]!=sade(d)[:4] and o<1:o-=.045   # the first word must be heard as written
        r.append({'p':round(o,3),'d':d,'kes':c,'hiz':round(hiz,1)});json.dump(r,open(os.path.join(W,a+'.json'),'w',encoding='utf8'),ensure_ascii=False)
    R=[(max((x['p'] for x in sonuc(W,a)),default=0),len(sonuc(W,a)),a,q) for a,q in P];B=[x for x in R if x[0]<IYI];print(len(P),'paragraf,',sum(x[1]>0 for x in R),'dinlendi,',len(B),'kaldı',flush=True)
    for p,n,a,q in sorted(B,key=lambda x:-x[1])[:25]:
        if n:x=max(sonuc(W,a),key=lambda x:x['p']);print(p,n,'|',' '.join(c['t'] for c in q),'|',x['d'],'|',x['kes'],x['hiz'])
def paket(kid,W):
    import imageio_ffmpeg;ff=imageio_ffmpeg.get_ffmpeg_exe();D={};B={};os.makedirs(SES,exist_ok=True);zayif=0
    for a,q in paragraf(kid):
        r=sonuc(W,a);i=max((i for i in range(len(r)) if r[i]['kes'] is not None),key=lambda i:r[i]['p'],default=None)
        if i is None:sys.exit('kullanılabilir kayıt yok: '+' '.join(c['t'] for c in q))
        zayif+=r[i]['p']<IYI;s,sr=oku(os.path.join(W,f'{a}-{i}.wav'));y=np.flatnonzero(np.abs(s)>.012);son=min(len(s),y[-1]+int(.16*sr));s=s[:son];bas=max(0,y[0]-int(.04*sr))
        p=np.abs(s);s=s*min(.12/np.sqrt(np.mean(s[p>.02]**2)),.95/p.max());K=[bas]+[int(x*sr) for x in r[i]['kes']]+[len(s)]
        for c,u,v in zip(q,K,K[1:]):
            z=s[u:v].copy();n=int(.008*sr);z[:n]*=np.linspace(0,1,n);z[-n:]*=np.linspace(1,0,n)
            m=subprocess.run([ff,'-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-ar','44100','-c:a','libmp3lame','-b:a','64k','-write_xing','0','-id3v2_version','0','-f','mp3','-'],input=z.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
            b=B.setdefault(c['p'],bytearray());D[c['k']]=[c['p'],len(b),len(m),round(len(z)/sr,2)];b+=m
    F=[f'{kid}-{p+1}.mp3' for p in range(max(B)+1)]
    for p,f in enumerate(F):open(os.path.join(SES,f),'wb').write(B.get(p,b''))
    json.dump({'f':F,'d':D},open(os.path.join(SES,kid+'.json'),'w',encoding='utf8',newline='\n'),separators=(',',':'))
    print(len(D),'cümle,',round(sum(x[3] for x in D.values())/60,1),'dk,',round(sum(map(len,B.values()))/1e6,2),'MB,',zayif,'paragraf eşiğin altında')
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8');{'uret':uret,'denet':denet,'paket':paket}[sys.argv[1]](*sys.argv[2:])
