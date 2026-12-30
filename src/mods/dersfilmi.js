/* ── ders filmi (VF): a narrated film of the whole course that stops to ask ─────
   C.film = {ad, alt, k:[item, …]}. Everything is drawn live, nothing is downloaded except the photos the lessons use.
     scene     {b, a|g|yeni|z|m (as a beat in _sahne.js), ses?}         no picture of its own = the last one stays
     chapter   {bl:'title', y:'years', b}
     question  {q, o:[right first, …], ok, no:[why not, per wrong option], ders:lesson id}
     tap       {dk:'…', yer:{key:[x,y,name]}, hedef, ok, no:{key:text}, ders}
     decision  {kr:'…', o:[[label, what follows], …]}                    no right answer; the film then tells what really happened
     slider    {kd:'…', min, max, bas, birim, kim: actor whose n follows, son:[[up to, right 0|1, text], …], ders}
     order     {sr:'…', o:[in the right order], no:[hint per item], ok, ders}
     {tk:1}    asks the questions missed since the last one once more
   Narration is recorded: one MP3 per chapter, a sentence is a slice of it. A film without recordings falls back to the
   device's own Turkish voice (missing in many in-app browsers), and without that the subtitles keep the time. One sentence is spoken at a time,
   so a pause resumes at the start of the sentence. Bot: window.__film                                                */
let VF=null;
const vfOku=()=>{try{return JSON.parse(localStorage.getItem(KEY+'-film'))||{};}catch(e){return{};}};
const vfAyar=(k,v)=>{try{if(v===undefined)return localStorage.getItem('simplifier-film-'+k);localStorage.setItem('simplifier-film-'+k,v);}catch(e){return null;}};
const vfMetin=b=>b.b||b.q||b.dk||b.kr||b.kd||b.sr||'';
const vfSoru=b=>!!(b.q||b.dk||b.kr||b.kd||b.sr);
const vfDuz=t=>String(t).replace(/\*\*/g,'');
/* sentences; "15. Kolordu" and "VI. Mehmed" do not end one */
function vfCumle(t){const r=[];let a=0;const re=/[.!?…]+[”"]?\s+/g;let m;while((m=re.exec(t))){const s=t.slice(a,m.index);if(m[0][0]==='.'&&/(^|\s|\*)(\d+|[IVX]+)$/.test(s))continue;r.push(t.slice(a,m.index+m[0].length).trim());a=m.index+m[0].length;}if(a<t.length)r.push(t.slice(a).trim());
  let acik=false;return r.map(s=>{const n=(s.match(/\*\*/g)||[]).length,on=acik;if(n%2)acik=!acik;return (on?'**':'')+s+(acik?'**':'');});}
const VFSIRA={I:'birinci',II:'ikinci',III:'üçüncü',IV:'dördüncü',V:'beşinci',VI:'altıncı'};
const vfSoyle=t=>vfDuz(t).replace(/[“”"]/g,'').replace(/\b([IV]+)\. (?=\S)/g,(q,r)=>VFSIRA[r]?VFSIRA[r]+' ':q).replace(/(\d)\.(\d{3})/g,'$1$2').replace(/(\d+)–(\d+)/g,'$1 ile $2 arası');
const vfAnah=s=>{let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619);return(h>>>0).toString(36);};
const VFTK=['Devam etmeden önce, takıldığın soruya bir daha bakalım.','Devam etmeden önce, takıldığın sorulara bir daha bakalım.'];
/* end of text helpers */
/* recordings: C.film.ses={f:[file per chapter],d:{key:[chapter,first byte,length,seconds]}}, made by scripts/film_ses.py */
const VFSUS='data:audio/wav;base64,UklGRiwAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQgAAACAgICAgICAgA==';/* a moment of silence */
const vfKayit=s=>C&&C.film&&C.film.ses?C.film.ses.d[vfAnah(vfSoyle(s))]:null;
const vfSn=t=>vfCumle(t).reduce((a,s)=>{const k=vfKayit(s);return a+(k?k[3]+0.12:vfDuz(s).length/14.5+0.55);},0);
const vfSure=b=>b.tk?0:vfSn(vfMetin(b))+(vfSoru(b)?9:0.4);
const vfDk=q=>{const s=Math.round(q);return `${s/60|0}:${String(s%60).padStart(2,'0')}`;};
/* the picture of item i, wherever it was set */
function vfGorsel(F,i){let j=i;while(j>0&&!(F[j].g||F[j].a||F[j].yeni||F[j].bl))j--;const b=F[j];if(b.g)return{g:b.g,z:b.z,m:b.m};if(b.bl)return{bl:b.bl,y:b.y};return{a:sahneList(F.slice(0,j+1)).pop(),yeni:1};}
function vfKart(){if(!C.film)return'';const F=C.film,s=vfOku(),T=F.k.reduce((a,b)=>a+vfSure(b),0),n=F.k.filter(vfSoru).length,yar=!s.b&&s.i>1;
  return `<section class="vfk"><button id="vfac"><span class="vfo" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg></span><span class="vfy"><small>Ders filmi · ${Math.round(T/60)} dk · ${n} durak</small><b>${esc(F.ad)}</b><span>${yar?'Kaldığın yerden devam et':s.b?'Yeniden izle':esc(F.alt)}</span></span></button></section>`;}
/* photo: slow push-in; wide ones fill the frame, tall ones stand on their own blurred copy */
function vfFoto(x,b,e,D){x.fillStyle='#15100e';x.fillRect(0,0,480,290);const I=imgGet(b.g);if(!I)return;const o=I.width/I.height,z=b.z||[0.5,0.5,1],s=z[2]*(1+0.08*Math.min(1,e/D)),kap=o>=1.25;
  const w=(kap?Math.max(480,290*o):290*o)*s,h=w/o,yer=(p,L,n)=>n<=L?(L-n)/2:Math.max(L-n,Math.min(0,L/2-p*n)),X=yer(z[0],480,w),Y=yer(z[1],290,h);
  if(!kap){const c=vfFoto.c||(vfFoto.c=document.createElement('canvas'));if(vfFoto.n!==b.g){vfFoto.n=b.g;c.width=24;c.height=14;c.getContext('2d').drawImage(I,0,I.height*0.2,I.width,I.width*14/24,0,0,24,14);}x.imageSmoothingQuality='high';x.drawImage(c,0,0,480,290);x.fillStyle='rgba(15,10,8,.55)';x.fillRect(0,0,480,290);}
  x.drawImage(I,X,Y,w,h);const g=x.createRadialGradient(240,140,150,240,145,300);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.5)');x.fillStyle=g;x.fillRect(0,0,480,290);
  for(const [a,c,t] of b.m||[]){const u=X+a*w,v=Y+c*h,al=u>300?'right':'left',q=al==='left'?12:-12;x.globalAlpha=Math.min(1,Math.max(0,e-0.5)*2);aE(x,'#fff',u,v,7);aE(x,'#c8372d',u,v,4.5);x.font='800 16px Nunito,system-ui';x.textAlign=al;x.lineJoin='round';x.strokeStyle='rgba(15,10,8,.85)';x.lineWidth=4;x.strokeText(t,u+q,v+5);aT(x,t,u+q,v+5,16,'#fff',al);x.globalAlpha=1;}}
function vfBaslik(x,b,e,renk){x.fillStyle=renk;x.fillRect(0,0,480,290);const u=ez(Math.min(1,e/0.9));x.globalAlpha=u;aT(x,b.bl,240,146,34,'#fff','center',900);x.fillStyle='#e7ad3e';x.fillRect(240-60*u,166,120*u,4);if(b.y)aT(x,b.y,240,206,24,'#f0cf8f');x.globalAlpha=1;}
/* quiet sound effects, only where the story has that sound */
SES.vftelgraf=(b,t)=>{const M='.-.. .- .-. .';let T=t;for(const c of M){if(c===' '){T+=0.14;continue;}const d=c==='.'?0.06:0.17;osc(T,'sine',720,0,0.1,d,b);T+=d+0.06;}return T-t;};
SES.vftop=(b,t)=>{for(const q of [0,1.3,2.1]){osc(t+q,'sine',70,32,0.35,0.9,b);const s=ac.createBufferSource(),l=ac.createBiquadFilter(),g=ac.createGain();s.buffer=noise;l.type='lowpass';l.frequency.value=260;env(g,t+q,0.3,1.1);s.connect(l).connect(g).connect(b);s.start(t+q,Math.random()*0.3);s.stop(t+q+0.7);}return 3;};
SES.vfduduk=(b,t)=>{for(const f of [138,174]){const o=ac.createOscillator(),g=ac.createGain();o.type='triangle';o.frequency.value=f;g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(0.13,t+0.25);g.gain.setValueAtTime(0.13,t+1.1);g.gain.exponentialRampToValueAtTime(0.0001,t+1.7);o.connect(g).connect(b);o.start(t);o.stop(t+1.8);}return 1.8;};
/* divisions as blocks: a.n of a.top massed in the south against a.kar, the rest holds the north against a.kuz */
ACT.vfyigin=(x,a)=>{const n=Math.round(a.n),k=a.top-n,blok=(m,X,Y,c,yon)=>{for(let i=0;i<m;i++){const s=i%10,r=(i/10)|0;aR(x,X+s*20,Y+yon*r*15,17,12,2,c);}};
  for(const [Y,ad,biz,on] of [[-62,'Kuzey: Eskişehir önü',k,a.top-a.kar],[62,'Güney: Afyon önü',n,a.kar]]){aR(x,-225,Y-50,450,104,8,'rgba(255,255,255,.55)');aT(x,ad,-214,Y-32,15,'#4a463e','left');blok(on,-214,Y-8,'#5b8fd0',1);blok(biz,14,Y-8,'#c8372d',1);aT(x,String(on),-214,Y+44,17,'#2f5a8a','left',900);aT(x,String(biz),14,Y+44,17,'#b5302a','left',900);}
  aT(x,'Yunan',-150,Math.round(106),14,'#2f5a8a','left');aT(x,'Türk',78,106,14,'#b5302a','left');};
function vfAc(){if(VF||!C||!C.film)return;stopAll();A();const F=C.film.k,kay=vfOku(),n=F.length,T=[0];F.forEach(b=>T.push(T[T.length-1]+vfSure(b)));
  const azH=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,el=document.createElement('div');el.className='vfp';el.id='vfp';el.setAttribute('role','dialog');el.setAttribute('aria-label','Ders filmi: '+C.film.ad);
  const I=p=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${p}"/></svg>`,OY='M8 5.5v13l11-6.5z',DU='M7 5h3.6v14H7zM13.4 5H17v14h-3.6z';
  el.innerHTML=`<div class="vfu"><button id="vfx" aria-label="Filmi kapat">${I('M6.4 5 12 10.6 17.6 5 19 6.4 13.4 12 19 17.6 17.6 19 12 13.4 6.4 19 5 17.6 10.6 12 5 6.4z')}</button><b id="vft"></b><button id="vfno" aria-label="Bu sahneye not bırak">${I('M4 4.5h16v12h-9.4L5.5 20.5v-4H4z')}</button><button id="vfb" aria-label="Bölümler">${I('M4 6h16v2.2H4zM4 11h16v2.2H4zM4 16h16v2.2H4z')}</button></div>
   <div class="vfe"><canvas id="vfc" width="1440" height="870" role="img"></canvas><small id="vfkr"></small><span class="vfd" id="vfd" aria-hidden="true">${I(OY)}</span></div>
   <div class="vfm"><p id="vfs" class="vfs" aria-live="off"></p><div id="vfq" class="vfq"></div></div>
   <div class="vfa"><div class="vfz" id="vfz" role="slider" tabindex="0" aria-label="Filmde ilerle" aria-valuemin="0" aria-valuemax="100"><i id="vfi"></i>${F.map((b,i)=>b.bl&&i?`<em class="b" style="left:${T[i]/T[n]*100}%"></em>`:vfSoru(b)?`<em style="left:${T[i]/T[n]*100}%"></em>`:'').join('')}</div>
    <div class="vfr"><span id="vfn"><b></b><i> / ${vfDk(T[n])}</i></span><button id="vfg" aria-label="Önceki sahne">${I('M7 5h2.4v14H7zM19 5.5v13L10 12z')}</button><button id="vfo" class="vfoy"></button><button id="vfl" aria-label="Sonraki sahne">${I('M14.6 5H17v14h-2.4zM5 5.5v13l9-6.5z')}</button><span class="vfsag"><button id="vfh" aria-label="Hız"></button><button id="vfse"></button><button id="vftam" aria-label="Tam ekran">${I('M4 4h6v2.2H6.2V10H4zM14 4h6v6h-2.2V6.2H14zM4 14h2.2v3.8H10V20H4zM17.8 14H20v6h-6v-2.2h3.8z')}</button></span></div></div>
   <div class="vfbl" id="vfbl" hidden></div>`;
  document.body.appendChild(el);document.documentElement.classList.add('vfon');const cv=$('vfc'),x=cv.getContext('2d'),K=cv.width/480,snap=document.createElement('canvas');snap.width=cv.width;snap.height=cv.height;const renk=getComputedStyle(el).getPropertyValue('background-color');el.classList.add('hazir');
  const v=VF={F,i:0,ara:[],dur:false,bek:false,tok:0,tm:0,el:0,fa:9,son:Object.assign({},kay.son),kac:[],hiz:+vfAyar('hiz')||1,ses:vfAyar('anlatici')!=='0',res:{bl:'',y:''},b:F[0],D:5,anlat:null,bitti:false,bot:false};
  const yaz=()=>{try{localStorage.setItem(KEY+'-film',JSON.stringify({i:v.bitti?0:v.i,son:v.son,b:v.bitti||kay.b?1:0}));}catch(e){}};
  /* narration */
  const trs=()=>voices('tr').sort((a,b)=>/natural|online|google|neural|enhanced|premium/i.test(b.name)-/natural|online|google|neural|enhanced|premium/i.test(a.name));
  const konusur=()=>{if(!v.ses||v.bot||v.olu>1||!window.speechSynthesis||!window.SpeechSynthesisUtterance)return false;try{return trs().length>0||!speechSynthesis.getVoices().length;}catch(e){return false;}};
  /* recorded voice. One <audio> element, unlocked by the tap that opens the film (phones refuse a new one later) */
  const KS=C.film.ses,ses=KS?new Audio():null,PK=[],sesAc=()=>{if(!ses||v.kilitsiz)return;v.kilitsiz=1;ses.src=VFSUS;const p=ses.play();if(p)p.catch(e=>{if(e.name==='NotAllowedError')v.kilitsiz=0;});};
  const paket=p=>PK[p]||(PK[p]=fetch(KS.f[p]).then(r=>{if(!r.ok)throw 0;return r.blob();}).catch(()=>{PK[p]=null;return null;}));
  const cal=(k,tok,bitti,olmadi)=>{let b0=false;const bek=setTimeout(()=>{if(tok===v.tok&&!b0){$('vft').textContent='Ses iniyor…';v.iniyor=1;}},700);
    const vaz=setTimeout(()=>{if(tok===v.tok&&!b0){b0=true;olmadi();}},12000);
    paket(k[0]).then(B=>{clearTimeout(bek);if(tok!==v.tok||VF!==v||b0){clearTimeout(vaz);return;}if(v.iniyor){v.iniyor=0;baslik();}if(!B){clearTimeout(vaz);b0=true;olmadi();return;}
      if(KS.f[k[0]+1])paket(k[0]+1);if(v.url)URL.revokeObjectURL(v.url);v.url=URL.createObjectURL(B.slice(k[1],k[1]+k[2],'audio/mpeg'));ses.src=v.url;ses.defaultPlaybackRate=ses.playbackRate=v.hiz;
      const bir=f=>{if(tok===v.tok&&!v.sbit){v.sbit=1;f();}};v.sbit=0;ses.onended=()=>bir(bitti);ses.onerror=()=>bir(olmadi);
      const p=ses.play();(p||Promise.resolve()).then(()=>{b0=true;clearTimeout(vaz);if(tok!==v.tok)return;clearTimeout(v.tm);v.tm=setTimeout(()=>bir(bitti),k[3]/v.hiz*1500+3000);}).catch(e=>{clearTimeout(vaz);if(tok!==v.tok||b0)return;b0=true;if(e&&e.name==='NotAllowedError')v.kilitsiz=0;bir(olmadi);});});};
  const sus=()=>{v.tok++;clearTimeout(v.tm);if(ses){ses.onended=ses.onerror=null;ses.pause();}try{window.speechSynthesis&&speechSynthesis.cancel();}catch(e){}};
  const oku=(t,cb)=>{sus();const S=vfCumle(t),P=$('vfs');P.innerHTML=S.map(s=>`<span>${fmt(s)}</span>`).join(' ');P.scrollTop=0;let k=0;v.D=S.reduce((a,s)=>a+vfSn(s),0)/v.hiz+0.4;
    const adim=()=>{const tok=++v.tok;clearTimeout(v.tm);if(ses&&!ses.paused)ses.pause();if(k>=S.length){v.anlat=null;[...P.children].forEach(s=>s.className='on');if(cb)v.tm=setTimeout(()=>tok===v.tok&&cb(),v.bot?5:380/v.hiz);return;}
      v.anlat=adim;[...P.children].forEach((s,j)=>s.className=j===k?'on':'');if(P.children[k].offsetTop+P.children[k].offsetHeight>P.scrollTop+P.clientHeight)P.scrollTop=P.children[k].offsetTop;
      const son=()=>{if(tok!==v.tok)return;k++;adim();},sn=v.bot?0.005:vfSn(S[k])/v.hiz;
      const kay1=v.ses&&!v.bot&&ses?vfKayit(S[k]):null,sessiz=()=>{v.tm=setTimeout(son,sn*1000);};
      if(kay1){cal(kay1,tok,()=>{v.tm=setTimeout(son,120/v.hiz);},()=>{v.sesyok=(v.sesyok||0)+1;baslik();sessiz();});return;}
      if(ses||!konusur()){sessiz();return;}
      const u=new SpeechSynthesisUtterance(vfSoyle(S[k])),vc=trs()[0];let bas=false;u.lang='tr-TR';if(vc)u.voice=vc;u.rate=v.hiz;v.u=u;/* kept: Chrome drops an unreferenced utterance and its end event */
      u.onstart=()=>{bas=true;v.olu=0;if(tok===v.tok){clearTimeout(v.tm);v.tm=setTimeout(son,sn*2600+4000);}};u.onend=()=>{if(tok===v.tok)v.tm=setTimeout(son,120);};
      u.onerror=e=>{if(tok!==v.tok)return;clearTimeout(v.tm);v.tm=setTimeout(son,sn*1000);if(e.error==='language-unavailable'||e.error==='voice-unavailable')uyar();};
      v.tm=setTimeout(()=>{if(tok===v.tok&&!bas){/* the voice never started: carry on with subtitles; twice in a row = stop trying */v.olu=(v.olu||0)+1;if(v.olu>1)uyar();try{speechSynthesis.cancel();}catch(e){}son();}},sn*1000+1500);
      try{speechSynthesis.speak(u);}catch(e){}};
    adim();};
  const baslik=()=>{let s=v.i;while(s>0&&!F[s].bl)s--;$('vft').textContent=v.sesyok&&!navigator.onLine?'İnternet yok, film yazıyla akıyor':F[s].bl||C.film.ad;};
  const uyar=()=>{if(v.uy)return;v.uy=1;$('vft').textContent='Türkçe ses bulunamadı, film yazıyla akıyor';};
  /* picture */
  const resim=(b,ana)=>{const g=ana?vfGorsel(F,v.i):b.g||b.a||b.yeni||b.bl?b:null;if(!g)return;const o=v.res,ayni=ana&&!(F[v.i].g||F[v.i].a||F[v.i].yeni||F[v.i].bl);
    if(ayni&&(o.g?o.g===g.g:!!o.L===!!g.a)&&v.ard)return;snap.getContext('2d').drawImage(cv,0,0);v.fa=0;v.el=0;
    if(g.g)v.res={g:g.g,z:g.z,m:g.m};else if(g.bl!=null)v.res={bl:g.bl,y:g.y};
    else{const src=ana?F[v.i]:b,ta=ana?g.a:sahneList([{a:o.L?o.L[1]:{},yeni:1},b]).pop(),ta0=o.L&&!src.yeni&&v.ard?o.L[1]:{};const har=q=>Object.values(q).some(a=>/harita/.test(a.k));if(o.L&&!src.yeni&&v.ard&&!har(ta)&&!har(ta0))v.fa=9;v.res={L:[ta0,JSON.parse(JSON.stringify(ta))],b:{a:src.a||{},yeni:src.yeni}};}
    $('vfkr').textContent=v.res.g?(IMGS[v.res.g]||{}).k||'':'';cv.setAttribute('aria-label',v.res.g?(IMGS[v.res.g]||{}).a||'':vfDuz(vfMetin(b)));};
  let t0=performance.now();const ciz=now=>{if(VF!==v)return;v.raf=requestAnimationFrame(ciz);const dt=Math.min(0.1,Math.max(0,(now-t0)/1000));t0=now;if(!v.dur){v.el+=dt;}v.fa+=dt;const r=v.res,e=azH?2:v.el;x.setTransform(K,0,0,K,0,0);x.globalAlpha=1;
    if(r.g)vfFoto(x,r,azH?0:v.el,Math.max(7,v.D));else if(r.L){panelBg(x,480,290);x.save();if(!v.b.dk){const s=1+(azH?0:0.02*Math.min(1,v.el/8));x.translate(240,145);x.scale(s,s);x.translate(-240,-145);}sahneDraw(x,r.L,1,[{},r.b],Math.min(1,e/0.9),azH?0:v.el);x.restore();}else vfBaslik(x,r,e,renk);
    if(v.b.dk&&v.b.yer)for(const q in v.b.yer){const [X,Y]=v.b.yer[q],sec=v.sec,c=sec?(q===v.b.hedef?'#2f9a3a':q===sec?'#c8372d':null):'#1d1d22';if(c){x.strokeStyle='#fff';x.lineWidth=7;x.beginPath();x.arc(X,Y,11+(sec||azH?0:Math.sin(now/260)*1.5),0,7);x.stroke();x.strokeStyle=c;x.lineWidth=3.5;x.stroke();}}
    if(v.fa<0.55&&!azH){x.setTransform(1,0,0,1,0,0);x.globalAlpha=1-v.fa/0.55;x.drawImage(snap,0,0);x.globalAlpha=1;}
    const p=Math.min(1,(T[v.i]+(v.bitti?1e9:v.araMi?T[v.i+1]-T[v.i]:Math.min(v.el,T[v.i+1]-T[v.i])))/T[n]);$('vfi').style.width=p*100+'%';const yz=vfDk(p*T[n]);if($('vfn').firstChild.textContent!==yz){$('vfn').firstChild.textContent=yz;$('vfz').setAttribute('aria-valuenow',Math.round(p*100));$('vfz').setAttribute('aria-valuetext',yz);}};
  /* flow */
  const dugme=()=>{$('vfo').innerHTML=I(v.dur||v.bek||v.bitti?OY:DU);$('vfo').setAttribute('aria-label',v.bitti?'Baştan izle':v.bek?'Soruyu yeniden oku':v.dur?'Oynat':'Duraklat');el.classList.toggle('dur',v.dur);el.classList.toggle('bek',v.bek||v.bitti);$('vfh').textContent=String(v.hiz).replace('.',',')+'×';$('vfse').innerHTML=I(v.ses?'M4 9h4l5-4v14l-5-4H4zM15.5 8.2a5 5 0 0 1 0 7.6zM16.5 4.6a8.6 8.6 0 0 1 0 14.8v-2.3a6.6 6.6 0 0 0 0-10.2z':'M4 9h4l5-4v14l-5-4H4zM15.4 9.1l1.3-1.3 2 2 2-2L22 9.1l-2 2 2 2-1.3 1.3-2-2-2 2-1.3-1.3 2-2z');$('vfse').setAttribute('aria-label',v.ses?'Anlatıcıyı sustur':'Anlatıcıyı aç');};
  const sonra=()=>{if(v.ara.length){v.araMi=true;goster(v.ara.shift(),false);}else if(v.i<n-1){v.ard=true;git(v.i+1);}else bitir();};
  const git=i=>{v.i=Math.max(0,Math.min(n-1,i));v.ara=[];v.araMi=false;v.bitti=false;yaz();goster(F[v.i],true);v.ard=false;};
  const goster=(b,ana)=>{sus();el.querySelector('.vfm').scrollTop=0;v.b=b;v.bek=false;v.sec=null;
    if(!b.fbk){$('vfq').innerHTML='';el.classList.remove('sor');}$('vfs').className='vfs'+(b.fb===1?' iyi':b.fb===0?' kotu':'');
    if(b.tk){const q=v.kac.splice(0);v.ara=q.length?[{b:VFTK[q.length>1?1:0]}].concat(q.map(k=>Object.assign({},F[k],vfGorsel(F,k),{ikinci:1}))):[];v.ard=true;return sonra();}
    baslik();resim(b,ana);if(b.ses&&v.ses&&!v.bot)sesCal(b.ses);
    if(vfSoru(b)){v.bek=true;sor(b);oku(vfMetin(b),null);}else oku(b.b,sonra);v.ard=true;
    if(v.dur&&!v.bek){v.tok++;clearTimeout(v.tm);try{speechSynthesis.cancel();}catch(e){}}dugme();};
  /* answers. fbk: the marked options stay on screen while the answer is explained */
  const cevap=(ok,metin,ek)=>{const b=v.b,k=v.i;v.bek=false;v.dur=false;if(ok!==2&&!b.ikinci&&v.son[k]===undefined)v.son[k]=ok;if(ok===0&&!b.ikinci&&(b.q||b.dk))v.kac.push(k);yaz();if(v.ses&&!v.bot){if(ok===0)buzz();else ding(1);}
    v.ara=[{b:metin,fb:ok,fbk:1}].concat(ek||[],v.ara);const sc=v.sec;v.araMi=true;goster(v.ara.shift(),false);v.sec=sc;if(b.dk)v.b=Object.assign({},b,{b:metin,q:undefined});};
  const sor=b=>{const Q=$('vfq');el.classList.add('sor');Q.className='vfq';const dug=(L,f)=>{Q.innerHTML=L.map(([t,k])=>`<button class="vfs1" data-k="${k}">${esc(t)}</button>`).join('');Q.querySelectorAll('button').forEach(q=>q.onclick=()=>f(+q.dataset.k,q));};
    if(b.q){const S=shuffle(b.o.map((t,k)=>[t,k])),f=k=>{if(!v.bek)return;Q.querySelectorAll('button').forEach(q=>{q.disabled=true;if(+q.dataset.k===0)q.classList.add('ok');else if(+q.dataset.k===k)q.classList.add('no');});cevap(k===0?1:0,k===0?b.ok:b.no[k-1]);};dug(S,f);v.coz=d=>f(d?0:1);}
    else if(b.kr){const f=k=>{if(!v.bek)return;Q.querySelectorAll('button').forEach(q=>{q.disabled=true;if(+q.dataset.k===k)q.classList.add('sec');});cevap(2,b.o[k][1]);};dug(b.o.map((o,k)=>[o[0],k]),f);v.coz=d=>f(d?0:b.o.length-1);}
    else if(b.dk){Q.innerHTML='<p class="vfip">Haritada bir noktaya dokun.</p>';v.coz=d=>dokun(d?b.hedef:Object.keys(b.yer).find(k=>k!==b.hedef));}
    else if(b.kd){const u=b.bas??b.min,ak=s=>{if(b.kim&&v.res.L&&v.res.L[1][b.kim]){v.res.L[1][b.kim].n=s;v.res.L[0]=v.res.L[1];}$('vfkv').textContent=`${s} ${b.birim}`;};Q.innerHTML=`<label class="vfkd"><b id="vfkv"></b><input type="range" id="vfks" min="${b.min}" max="${b.max}" value="${u}" aria-label="${esc(b.birim)}"></label><button class="vfs1 ana" id="vfko">Böyle yap</button>`;$('vfks').oninput=e=>ak(+e.target.value);ak(u);
      const f=s=>{if(!v.bek)return;const r=b.son.find(q=>s<=q[0]),tek=Object.assign({},b,{ikinci:1,bas:s,kd:'Bir daha dene. '+(b.kisa||b.kd)});Q.querySelectorAll('input,button').forEach(q=>q.disabled=true);cevap(r[1],r[2],r[1]?[]:[tek]);};$('vfko').onclick=()=>f(+$('vfks').value);v.coz=d=>{let i=0;const son=b.son.map(r=>{const a=i?b.son[i-1][0]+1:b.min;i++;return[a,r[1]];});f((son.find(q=>!!q[1]===!!d)||son[0])[0]);};}
    else if(b.sr){let k=0,yan=0;const S=shuffle(b.o.map((t,j)=>[t,j]));const f=(j,q)=>{if(!v.bek||q.disabled)return;if(j!==k){yan++;q.classList.add('no');setTimeout(()=>q.classList.remove('no'),700);if(v.ses&&!v.bot)buzz();oku(b.no[j],null);return;}q.disabled=true;q.classList.add('ok');q.insertAdjacentHTML('afterbegin',`<i>${j+1}</i>`);k++;if(k===b.o.length)cevap(yan?0:1,b.ok);else if(v.ses&&!v.bot)ding(k);};Q.classList.add('sik');dug(S,f);v.coz=d=>{const bul=j=>Q.querySelector(`[data-k="${j}"]`);if(!d)f(b.o.length-1,bul(b.o.length-1));for(let j=0;j<b.o.length;j++)f(j,bul(j));};}};
  const dokun=k=>{const b=v.b;if(!v.bek||!k)return;v.sec=k;$('vfq').innerHTML='';cevap(k===b.hedef?1:0,k===b.hedef?b.ok:b.no[k]);};
  const bitir=()=>{sus();v.bitti=true;v.bek=false;yaz();const Q=F.map((b,i)=>[b,i]).filter(([b])=>vfSoru(b)&&!b.kr),dog=Q.filter(([,i])=>v.son[i]===1).length,yan=Q.filter(([,i])=>v.son[i]===0).map(([b])=>LS.findIndex(l=>l.id===b.ders)).filter((d,i,a)=>d>=0&&a.indexOf(d)===i);el.classList.add('sor');$('vft').textContent='Film bitti';$('vfs').className='vfs';$('vfs').innerHTML=`<span class="on">${Q.length} sorunun <b>${dog}</b> tanesini ilk seferde bildin.${yan.length?' Takıldığın yerlerin dersleri:':''}</span>`;
    $('vfq').className='vfq';$('vfq').innerHTML=yan.map(d=>`<button class="vfs1" data-d="${d}">${esc(LS[d].title)}<small>derse git</small></button>`).join('')+'<button class="vfs1 ana" id="vfds">Derslere dön</button><button class="vfs1" id="vfbas">Filmi baştan izle</button>';
    $('vfq').querySelectorAll('[data-d]').forEach(q=>q.onclick=()=>{const d=+q.dataset.d;vfKapat();openLesson(d);});$('vfds').onclick=()=>vfKapat();$('vfbas').onclick=()=>{v.son={};v.kac=[];v.ard=false;v.bitti=false;git(0);};dugme();};
  /* controls */
  const oyna=d=>{if(v.bitti){if(d===undefined)$('vfbas').click();return;}if(v.bek){if(v.anlat)v.anlat();else oku(vfMetin(v.b),null);return;}v.dur=d===undefined?!v.dur:d;if(v.dur){sus();}else if(v.anlat)v.anlat();else sonra();dugme();};
  const atla=y=>{v.dur=false;if(v.bitti&&y<0){v.bitti=false;v.ard=false;return git(n-1);}if(y>0){if(v.ara.length&&!v.bek)return sonra();if(v.i>=n-1)return bitir();v.ard=false;let j=v.i+1;while(j<n-1&&F[j].tk)j++;return git(j);}v.ard=false;let j=v.araMi?v.i:v.i-1;while(j>0&&F[j].tk)j--;git(j);};
  const sar=p=>{let j=T.findIndex((t,k)=>k<n&&T[k+1]>p*T[n]);if(j<0)j=n-1;while(j>0&&F[j].tk)j--;v.ard=false;v.dur=false;git(j);};
  $('vfx').onclick=()=>vfKapat();$('vfo').onclick=()=>oyna();$('vfg').onclick=()=>atla(-1);$('vfl').onclick=()=>atla(1);
  $('vfz').onclick=e=>{const r=$('vfz').getBoundingClientRect();sar(Math.max(0,Math.min(0.999,(e.clientX-r.left)/r.width)));};
  $('vfh').onclick=()=>{const H=[1,1.25,1.5,0.85];v.hiz=H[(H.indexOf(v.hiz)+1)%H.length];vfAyar('hiz',v.hiz);if(!v.dur&&v.anlat)v.anlat();dugme();};
  $('vfse').onclick=()=>{v.ses=!v.ses;v.olu=0;vfAyar('anlatici',v.ses?'1':'0');if(!v.ses)stopLoop();if(!v.dur&&v.anlat)v.anlat();dugme();};
  $('vftam').onclick=()=>{if(document.fullscreenElement)document.exitFullscreen();else if(el.requestFullscreen)el.requestFullscreen().then(()=>{try{const p=screen.orientation&&screen.orientation.lock&&screen.orientation.lock('landscape');if(p)p.catch(()=>{});}catch(e){}}).catch(()=>{});};if(!el.requestFullscreen)$('vftam').hidden=true;
  $('vfno').onclick=()=>{if(!v.dur&&!v.bek&&!v.bitti)oyna(true);else sus();nWrite();};
  $('vfb').onclick=()=>{const L=$('vfbl');if(!L.hidden){L.hidden=true;return;}if(!v.dur&&!v.bek&&!v.bitti)oyna(true);L.innerHTML='<h3>Bölümler</h3>'+F.map((b,i)=>b.bl?`<button data-i="${i}"${i<=v.i&&!F.slice(i+1,v.i+1).some(q=>q.bl)?' class="on"':''}><span>${vfDk(T[i])}</span><b>${esc(b.bl)}</b><small>${esc(b.y||'')}</small></button>`:'').join('')+(ses?'<p class="vfsk">Ses: Piper, dfki-ot kayıtlarıyla eğitilmiş yapay ses (CC BY-NC-SA 4.0)</p>':'')+'<button class="kpt">Kapat</button>';L.hidden=false;L.querySelectorAll('[data-i]').forEach(q=>q.onclick=()=>{L.hidden=true;v.ard=false;v.dur=false;git(+q.dataset.i);});L.querySelector('.kpt').onclick=()=>{L.hidden=true;};};
  cv.onclick=e=>{if(v.b.dk&&v.bek){const r=cv.getBoundingClientRect(),X=(e.clientX-r.left)/r.width*480,Y=(e.clientY-r.top)/r.height*290;let b=null,m=46;for(const q in v.b.yer){const h=Math.hypot(v.b.yer[q][0]-X,v.b.yer[q][1]-Y);if(h<m){m=h;b=q;}}return dokun(b);}if(!v.bek)oyna();};
  const tus=e=>{if(e.target.matches&&e.target.matches('input'))return;const k=e.key;if(k==='Escape'){if(!document.fullscreenElement)vfKapat();}else if(k===' '&&!(e.target.matches&&e.target.matches('button'))){e.preventDefault();oyna();}else if(k==='ArrowRight')atla(1);else if(k==='ArrowLeft')atla(-1);};
  const gizli=()=>{if(document.hidden){if(!v.dur&&!v.bek&&!v.bitti)oyna(true);else sus();}else kilit();};
  /* the screen must not go dark while someone only listens and reads */
  const kilit=()=>{try{navigator.wakeLock&&navigator.wakeLock.request('screen').then(w=>{if(VF===v)v.wl=w;else w.release();}).catch(()=>{});}catch(e){}};
  const geriT=()=>{if(VF===v)vfKapat(true);};document.addEventListener('keydown',tus);document.addEventListener('visibilitychange',gizli);window.addEventListener('popstate',geriT);
  el.addEventListener('click',sesAc,true);if(v.ses)sesAc();
  v.kapat=()=>{sus();if(v.url)URL.revokeObjectURL(v.url);stopLoop();cancelAnimationFrame(v.raf);document.removeEventListener('keydown',tus);document.removeEventListener('visibilitychange',gizli);window.removeEventListener('popstate',geriT);if(v.wl)v.wl.release().catch(()=>{});if(document.fullscreenElement)document.exitFullscreen().catch(()=>{});el.remove();document.documentElement.classList.remove('vfon');};
  try{history.pushState({vf:1},'');v.tar=true;}catch(e){}
  F.forEach(b=>b.g&&imgGet(b.g));kilit();v.raf=requestAnimationFrame(ciz);if(v.ses&&!ses)setTimeout(()=>{try{if(VF===v&&speechSynthesis.getVoices().length&&!trs().length)uyar();}catch(e){}},1500);
  Object.assign(v,{sesEl:ses,git:i=>{v.ard=false;v.dur=false;git(i);},oyna,sonra,atla,T});git(kay.b?0:Math.min(n-1,kay.i||0));if(kay.b){v.son={};yaz();}$('vfo').focus({preventScroll:true});}
function vfKapat(geriden){const v=VF;if(!v)return;VF=null;v.kapat();if(!geriden&&v.tar)try{history.back();}catch(e){}if(C&&$('lesson').hidden)renderHome();}
window.__film={get v(){return VF;},ac:vfAc,kapat:vfKapat,soyle:vfSoyle,cumle:vfCumle};
