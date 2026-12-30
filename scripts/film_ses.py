"""Records the narration of a ders filmi: one MP3 per chapter + an index (a sentence = a byte range of its chapter's file).
    <venv python> scripts/film_ses.py <course id> <voice.onnx> [--hepsi]
Needs piper-tts and imageio-ffmpeg; runs offline on 4 cores at low priority. Voice: rhasspy/piper-voices tr_TR-dfki-medium
(trained on data under CC BY-NC-SA 4.0: free, non-commercial use, name the source). Unchanged sentences are kept.
Writes courses/ses/<id>.json {f:[file per chapter], d:{key:[chapter, first byte, length, seconds]}} and courses/ses/<id>-<n>.mp3"""
import sys,json,re,os,subprocess,ctypes
import numpy as np
KOK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');SES=os.path.join(KOK,'courses','ses')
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
def okunus(t):
    """how the sentence is read aloud: numbers as words, suffixes joined, no marks the voice stumbles on"""
    def sira(m):
        w=sayi(int(m[1])).split();return ' '.join(w[:-1]+[SIRA.get(w[-1],w[-1])])+' '
    t=re.sub(r'\b(\d+)\. (?=[A-ZÇĞİÖŞÜ][a-zçğıöşü]+ (?!ordusu))(?!$)',lambda m:sira(m) if len(m[1])<4 else m[0],t)
    t=re.sub(r'(\d+),(\d+)',lambda m:sayi(int(m[1]))+' virgül '+sayi(int(m[2])),t)
    t=re.sub(r'\d+',lambda m:sayi(int(m[0])),t)
    t=re.sub(r"(?<=\w)[’'](?=\w)",'',t).replace('Misak-ı','Misakı').replace('Kuva-yi','Kuvayi')
    return t.replace('–',', ').replace('…','.')
def kirp(a,sr):
    """cut silence at both ends, keep a breath, same loudness for every sentence"""
    y=np.flatnonzero(np.abs(a)>0.012);a=a[max(0,y[0]-int(.03*sr)):y[-1]+int(.09*sr)]
    p=np.abs(a);r=np.sqrt(np.mean(a[p>0.02]**2));a=a*min(0.13/r,0.97/p.max());n=int(.012*sr);a[:n]*=np.linspace(0,1,n);a[-n:]*=np.linspace(1,0,n);return a
def main():
    kid,model=sys.argv[1],sys.argv[2]
    if os.name=='nt':
        k=ctypes.windll.kernel32;k.GetCurrentProcess.restype=ctypes.c_void_p;h=ctypes.c_void_p(k.GetCurrentProcess());k.SetPriorityClass(h,0x4000);k.SetProcessAffinityMask(h,ctypes.c_size_t(0xF))
    import onnxruntime as ort,imageio_ffmpeg,warnings;warnings.simplefilter('ignore');from piper import PiperVoice
    S0=ort.InferenceSession;so=ort.SessionOptions();so.intra_op_num_threads=4;so.inter_op_num_threads=1;so.add_session_config_entry('session.intra_op.allow_spinning','0')
    ort.InferenceSession=lambda m,sess_options=None,**k:S0(m,sess_options=so,**k)   # as many threads as cores used, or they fight
    ff=imageio_ffmpeg.get_ffmpeg_exe();L=json.loads(subprocess.run(['node',os.path.join(KOK,'scripts','film-cumle.mjs'),kid],capture_output=True,check=True).stdout.decode('utf8'))
    os.makedirs(SES,exist_ok=True);yol=os.path.join(SES,kid);eski={}
    if os.path.exists(yol+'.json') and '--hepsi' not in sys.argv:
        E=json.load(open(yol+'.json',encoding='utf8'));P=[open(os.path.join(SES,f),'rb').read() for f in E['f']];eski={k:(P[p][a:a+n],s) for k,(p,a,n,s) in E['d'].items()}
    v=None;D={};B={};yeni=0
    for c in L:
        if c['k'] not in eski:
            v=v or PiperVoice.load(model);q=list(v.synthesize(okunus(c['t'])));sr=q[0].sample_rate;a=[]
            for i,z in enumerate(q):a+=([np.zeros(int(.25*sr),np.float32)] if i else [])+[z.audio_float_array]
            a=kirp(np.concatenate(a).astype(np.float32),sr);m=subprocess.run([ff,'-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','48k','-write_xing','0','-id3v2_version','0','-f','mp3','-'],input=a.tobytes(),capture_output=True,check=True).stdout
            eski[c['k']]=(m,round(len(a)/sr,2));yeni+=1
        m,s=eski[c['k']];b=B.setdefault(c['p'],bytearray());D[c['k']]=[c['p'],len(b),len(m),s];b+=m
    F=[f'{kid}-{p+1}.mp3' for p in range(max(B)+1)]
    for p,f in enumerate(F):open(os.path.join(SES,f),'wb').write(B.get(p,b''))
    json.dump({'f':F,'d':D},open(yol+'.json','w',encoding='utf8',newline='\n'),separators=(',',':'))
    print(len(D),'cümle,',yeni,'yeni,',round(sum(x[3] for x in D.values())/60,1),'dk,',round(sum(map(len,B.values()))/1e6,2),'MB')
if __name__=='__main__':main()
