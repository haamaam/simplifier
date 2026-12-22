/* ── surus (SR): the road seen from the driver's seat ────────────────────────
     A flat road in perspective: camera 1.25 m above the ground, x to the right, z ahead (metres), horizon at y=112.
     tehlike  hazard perception. s.sahne = key of SRS. Everything moves by itself; the learner touches the danger as soon as it
              shows. Each scene: v speed (m/s), T length (s), ip clue time, son last moment to brake in time, el(t,z) list of
              things {k,x,z,…} (z relative to the car), hx/hz where the danger is. Early (before son) passes.
     frenle   choose a speed, drive, a child steps out s.d metres ahead at a random moment; press FREN. Real reaction time,
              real braking (mu). Pass: stop, at a speed of at least s.en. Shows the impact speed otherwise.
     takip    following distance: touch when the car ahead passes the pole, touch again when you pass it. Then judge the gap.
     bots: s._auto()                                                                                         */
const srP=(x,z)=>{const f=500/Math.max(0.6,z);return [240+x*f,112+1.25*f,f];};
const SRK={
 araba:(c,o,f)=>{const w=1.75*f,h=1.42*f;aR(c,-w/2,-h*0.62,w,h*0.5,h*0.1,o.c||'#4a6fa5');aP(c,o.c||'#4a6fa5',[[-w*0.42,-h*0.6],[-w*0.33,-h],[w*0.33,-h],[w*0.42,-h*0.6]]);aP(c,'#1c2733',[[-w*0.36,-h*0.63],[-w*0.29,-h*0.94],[w*0.29,-h*0.94],[w*0.36,-h*0.63]]);aR(c,-w*0.46,-h*0.17,w*0.18,h*0.17,1,'#15171b');aR(c,w*0.28,-h*0.17,w*0.18,h*0.17,1,'#15171b');
   const L=o.fren?'#ff3b30':'#8a1f1a';for(const s of [-1,1]){aR(c,s*w*0.39-w*0.08,-h*0.5,w*0.16,h*0.12,1,L);if(o.fren)aE(c,'rgba(255,70,50,.35)',s*w*0.39,-h*0.44,w*0.17);}if(o.fren)aR(c,-w*0.12,-h*0.9,w*0.24,h*0.05,1,'#ff3b30');aR(c,-w*0.14,-h*0.34,w*0.28,h*0.1,1,'#fff');
   if(o.kafa){aP(c,'#ffe39a',[[-w*0.36,-h*0.63],[-w*0.29,-h*0.94],[w*0.29,-h*0.94],[w*0.36,-h*0.63]]);aE(c,'#2a1a12',-w*0.15,-h*0.76,w*0.085,w*0.1);aR(c,-w*0.26,-h*0.7,w*0.22,h*0.07,1,'#2a1a12');}if(o.kapi){const q=o.kapi;aP(c,o.c||'#4a6fa5',[[-w*0.46,-h*0.6],[-w*(0.46+0.5*q),-h*0.66],[-w*(0.46+0.5*q),-h*0.1],[-w*0.46,-h*0.16]]);aP(c,'#1c2733',[[-w*0.46,-h*0.88],[-w*(0.44+0.46*q),-h*0.92],[-w*(0.46+0.5*q),-h*0.64],[-w*0.46,-h*0.6]]);}},
 on:(c,o,f)=>{SRK.araba(c,{c:o.c||'#8a8f96'},f);const w=1.75*f,h=1.42*f;for(const s of [-1,1])aE(c,'#fff6d0',s*w*0.37,-h*0.44,w*0.08);},
 yan:(c,o,f)=>{const w=4.1*f,h=1.4*f,q=o.c||'#b5483a',s=o.yon||-1;c.save();c.scale(s,1);aR(c,-w/2,-h*0.62,w,h*0.42,h*0.14,q);aP(c,q,[[-w*0.3,-h*0.6],[-w*0.18,-h],[w*0.14,-h],[w*0.28,-h*0.6]]);aP(c,'#1c2733',[[-w*0.25,-h*0.62],[-w*0.16,-h*0.92],[w*0.12,-h*0.92],[w*0.22,-h*0.62]]);for(const X of [-0.3,0.3]){aE(c,'#15171b',w*X,-h*0.18,h*0.2);aE(c,'#8a8f96',w*X,-h*0.18,h*0.09);}aE(c,'#fff6d0',w*0.47,-h*0.46,h*0.07);c.restore();},
 minibus:(c,o,f)=>{const w=2*f,h=2.35*f;aR(c,-w/2,-h,w,h*0.88,w*0.06,o.c||'#e8e4da');aR(c,-w*0.4,-h*0.9,w*0.8,h*0.3,2,'#2c3a48');aR(c,-w*0.44,-h*0.14,w*0.2,h*0.14,1,'#15171b');aR(c,w*0.24,-h*0.14,w*0.2,h*0.14,1,'#15171b');for(const s of [-1,1])aR(c,s*w*0.42-w*0.05,-h*0.36,w*0.1,h*0.1,1,'#8a1f1a');},
 otobus:(c,o,f)=>{const w=2.5*f,h=3*f;aR(c,-w/2,-h,w,h*0.92,w*0.05,o.c||'#c0392b');aR(c,-w*0.42,-h*0.86,w*0.84,h*0.34,2,'#2c3a48');aR(c,-w*0.4,-h*0.1,w*0.2,h*0.1,1,'#15171b');aR(c,w*0.2,-h*0.1,w*0.2,h*0.1,1,'#15171b');if(o.sinyal&&Math.sin(o.t*9)>0)aE(c,'#ffb02e',-w*0.42,-h*0.3,w*0.06);else aE(c,'#a86a1a',-w*0.42,-h*0.3,w*0.06);aE(c,'#8a1f1a',w*0.42,-h*0.3,w*0.06);},
 yaya:(c,o,f)=>{c.scale(f/72*(o.s||1),f/72*(o.s||1));ACT.kisi(c,{c:o.c||'#c0567a',adim:o.yuru?1:0,T:o.t*1.6,ten:'a',pc:'#33353d',sac:o.sac});},
 ayak:(c,o,f)=>{for(const s of [-1,1])aR(c,(s*0.11+Math.sin((o.t||0)*8)*0.04*s)*f-0.05*f,-0.24*f,0.1*f,0.24*f,1,'#33353d');},
 top:(c,o,f)=>{const r=0.14*f;aE(c,'#ff7a2e',0,-r-Math.abs(Math.sin(o.t*6))*0.25*f,r);},
 direk:(c,o,f)=>{aR(c,-0.05*f,-2.4*f,0.1*f,2.4*f,0,'#d5d9dd');aR(c,-0.35*f,-2.9*f,0.7*f,0.5*f,2,'#2f6fb0');},
 agac:(c,o,f)=>{aR(c,-0.12*f,-1.8*f,0.24*f,1.8*f,0,'#5a3d26');aE(c,'#4f8a43',0,-2.6*f,1.1*f);},
 ev:(c,o,f)=>{const w=7*f;aR(c,o.x<0?-w:0,-5.5*f,w,5.5*f,0,o.c||'#d9b98a');for(let r=0;r<2;r++)for(let i=0;i<3;i++)aR(c,(o.x<0?-w:0)+w*(0.12+i*0.3),(-4.7+r*2.2)*f,w*0.16,1.1*f,1,'#8fb6d6');},
 durak:(c,o,f)=>{aR(c,-0.05*f,-2.5*f,0.1*f,2.5*f,0,'#6b737a');aR(c,-0.3*f,-2.6*f,0.6*f,0.6*f,2,'#f2c230');}
};
function srRoad(c,S,o={}){const sky=o.gece?'#141a2c':o.sis?'#d3d7da':'#cfe3f2',gr=o.otoyol?'#8fae7a':'#b9b3a6';aR(c,0,0,480,113,0,sky);aR(c,0,112,480,178,0,o.kar?'#eef2f5':gr);const q=(a,b,col)=>{const A=srP(a,3),B=srP(b,3),C=srP(b,220),D=srP(a,220);aP(c,col,[[A[0],A[1]],[B[0],B[1]],[C[0],C[1]],[D[0],D[1]]]);};
  const L=o.otoyol?-5.4:-5.3,Rr=o.otoyol?5.4:o.park?3.9:2;q(L,Rr,o.kar?'#c9d3da':o.islak?'#4a5058':'#5d636b');q(L-0.16,L,'#e8ebee');q(Rr,Rr+0.16,'#e8ebee');
  for(const X of o.otoyol?[-1.75,1.75]:[-1.75])for(let i=0;i<26;i++){const z=i*8-(S%8)+1;if(z<2.6)continue;const a=srP(X-0.07,z),b=srP(X+0.07,z),e=srP(X+0.07,z+3),d=srP(X-0.07,z+3);aP(c,'#f4f6f8',[[a[0],a[1]],[b[0],b[1]],[e[0],e[1]],[d[0],d[1]]]);}}
function srDraw(c,S,obj,o={}){srRoad(c,S,o);const t=o.t||0,A=[];if(o.evler!==0)for(let i=0;i<9;i++){const z=i*15-(S%15)+6,n=Math.floor(S/15)+i;if(o.otoyol){A.push({k:'agac',x:n%2?-9:9,z});}else{A.push({k:'ev',x:-8.5,z:z+4,c:['#d9b98a','#c9a08a','#b9c0a8'][n%3]});A.push({k:'ev',x:o.park?7:6,z,c:['#c4b49a','#d3a98a','#a8b4c0'][(n+1)%3]});}}
  for(const q of [...A,...obj].filter(q=>q.z>1.3&&q.z<200).sort((a,b)=>b.z-a.z)){const [X,Y,f]=srP(q.x,q.z);c.save();c.translate(X,Y);if(o.sis)c.globalAlpha=Math.max(0,Math.min(1,1.25-q.z/45));(SRK[q.k])(c,{...q,t},f);c.restore();}
  if(o.gece){const g=c.createRadialGradient(240,170,20,240,170,250);g.addColorStop(0,'rgba(10,14,28,0)');g.addColorStop(1,'rgba(10,14,28,.85)');c.fillStyle=g;c.fillRect(0,0,480,290);}
  aP(c,'#2b2e34',[[0,290],[0,262],[90,250],[390,250],[480,262],[480,290]]);aR(c,196,256,88,28,8,'#15171b');aT(c,Math.round(o.kmh??50)+' km/sa',240,276,15,'#ffe9b0');
  aR(c,0,0,480,9,0,'#2b2e34');aP(c,'#2b2e34',[[0,0],[26,0],[0,120]]);aP(c,'#2b2e34',[[480,0],[454,0],[480,120]]);}
/*SRCORE*/
const SRV=14,srC=(a,b,x)=>Math.max(a,Math.min(b,x));
const SRS={
 top:{v:10,T:7,ip:3.1,son:4.6,o:{park:1},ad:'Top',hx:t=>srC(-1,3.2,3.2-(t-3.1)*1.7),z0:62,neden:'Topun arkasından çocuk gelir. Topu görünce fren yaparsan çocuk çıktığında çoktan yavaşlamış olursun.'},
 kapi:{v:9,T:7.1,ip:2.4,son:4.8,o:{park:1},ad:'Kapı',hx:()=>2.9,z0:58,neden:'Ötekiler boştu; bunun **iç ışığı yanıyordu**, içinde bir baş vardı. Kapı her an açılabilir. Yavaşla ya da arada bir kapı boyu bırak.'},
 fren:{v:25,T:7.4,ip:3,son:4.7,o:{otoyol:1},ad:'Fren lambaları',hx:()=>-0.6,z0:null,neden:'Önündeki daha frene basmadı, ama **onun önündeki** bastı. Uzağa bakan sürücü bir iki saniye kazanır.'},
 otobus:{v:10,T:7,ip:1.9,son:4.7,o:{},ad:'Otobüsün önü',hx:t=>srC(-1,1.3,1.3-(t-4.9)*1.3),z0:64,neden:'Biri inip otobüsün **önüne** yürüdü ve gözden kayboldu. Büyük ihtimalle karşıya geçecek; o seni, sen onu göremiyorsun.'},
 yan:{v:13,T:6.3,ip:2.4,son:4.4,o:{},ad:'Yan yoldan çıkan araba',hx:t=>srC(-1,6,6.4-(t-2.4)*1.7),z0:74,neden:'Dur çizgisine gelen araba **yavaşlamıyordu**. Hakkın sende olsa da göz göze gelmediysen ayağın frende dursun.'}};
function srEl(k,t){const s=SRS[k],S=s.v*t,z=q=>q-S,A=[];
  if(k==='top'){A.push({k:'araba',x:3,z:z(40),c:'#7a8a5a'},{k:'araba',x:3,z:z(47),c:'#4a6fa5'},{k:'minibus',x:3,z:z(56)},{k:'araba',x:3,z:z(68),c:'#b5483a'},{k:'on',x:-3.4,z:120-S-t*8});if(t>3.1)A.push({k:'top',x:srC(-4,3.4,3.4-(t-3.1)*2),z:z(62)});if(t>4.4)A.push({k:'yaya',x:srC(-1,3.2,3.2-(t-4.4)*1.6),z:z(61.5),s:0.62,yuru:1,c:'#e0a030'});}
  if(k==='kapi'){for(const [q,c] of [[30,'#7a8a5a'],[37,'#8a8f96'],[66,'#b5483a'],[73,'#5b6b8c']])A.push({k:'araba',x:3,z:z(q),c});A.push({k:'araba',x:2.9,z:z(58),c:'#4a6fa5',kafa:1,kapi:srC(0,1,(t-4.7)*1.6)});}
  if(k==='fren'){const g1=22-srC(0,20,(t-4.6))**2*2.4,g2=52-srC(0,20,(t-3))**2*2.6;A.push({k:'araba',x:0,z:Math.max(5,g1),c:'#5b6b8c',fren:t>4.6},{k:'minibus',x:-3.4,z:70+t*2},{k:'araba',x:-1.1,z:Math.max(g1+7,g2),c:'#b5483a',fren:t>3},{k:'araba',x:3.5,z:40+t*3,c:'#7a8a5a'});}
  if(k==='otobus'){A.push({k:'otobus',x:2.2,z:z(56),sinyal:1},{k:'durak',x:5.2,z:z(52)},{k:'on',x:-3.4,z:140-S-t*9,c:'#5b6b8c'});if(t>1.5&&t<=4.9)A.push({k:'yaya',x:Math.max(2.6,5.9-(t-1.5)*0.9),z:z(62),yuru:1,c:'#3f6fa8'});if(t>4.9)A.push({k:'yaya',x:srC(-1,1.3,1.3-(t-4.9)*1.3),z:z(63),yuru:1,c:'#3f6fa8'});}
  if(k==='yan'){A.push({k:'yan',x:Math.max(-0.4,9-(t)*1.7),z:z(74),c:'#b5483a'},{k:'agac',x:5,z:z(60)},{k:'on',x:-3.4,z:150-S-t*9});}
  return A;}
function srYer(k,t){const s=SRS[k];if(k==='fren'){const e=srEl(k,t)[2];return [e.x,e.z];}if(k==='yan')return [Math.max(-0.4,9-t*1.7),74-s.v*t];if(k==='kapi')return [2.6,58-s.v*t];if(k==='otobus')return [t<4.9?Math.max(2.6,5.9-(t-1.5)*0.9):1.3-(t-4.9)*1.3,62-s.v*t];return [t<4.4?3.4-(t-3.1)*2:3.2-(t-4.4)*1.6,62-s.v*t];}
/* stopping: v km/h, r reaction s, mu → metres travelled; impact speed (km/h) if an obstacle is d metres away */
function srFren(v,r,mu,d){const m=v/3.6,a=mu*9.81,yol=m*r+m*m/(2*a),k=d-m*r;return {yol,vur:yol<=d?0:Math.sqrt(k<=0?m*m:m*m-2*a*k)*3.6};}
/*SRCORE-END*/
const srWin=(s,t,x)=>{cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t,x:fmt(x)},main:{l:'Devam',on:next}});};
R.tehlike=s=>{const K=SRS[s.sahne];let t=0,on=false,last=0,yanlis=0,tries=0,mark=null;cancelAnimationFrame(raf);
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="dofw anw"><canvas id="anc" width="480" height="290" role="img" aria-label="Sürücü koltuğundan yol" style="cursor:crosshair;touch-action:manipulation"></canvas></div><p class="note" id="thn" aria-live="polite">Tehlikeyi gördüğün an **üstüne** dokun.</p>`.replace(/\*\*(.+?)\*\*/,'<b>$1</b>');
  const draw=()=>{const c=hi2('anc');if(!c)return;srDraw(c,K.v*t,srEl(s.sahne,t),{...K.o,t,kmh:K.v*3.6});if(mark){c.strokeStyle=mark[2];c.lineWidth=5;c.beginPath();c.arc(mark[0],mark[1],30,0,7);c.stroke();}};
  const yer=()=>{const [x,z]=srYer(s.sahne,t),[X,Y,f]=srP(x,Math.max(z,2));return [X,Y-0.7*f,Math.max(44,1.7*f)];};
  const son=(ok,gec)=>{on=false;cancelAnimationFrame(raf);draw();tries++;if(ok){if(tries===1){cur.tot++;cur.ok++;}const g=Math.max(0,K.son-t);srWin(s,`${g.toFixed(1).replace('.',',')} saniye önceden gördün`,K.neden);return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:gec?'Geç kaldın':'Kaçırdın',x:fmt((gec?'Gördün, ama artık yumuşak duracak yer kalmamıştı. ':'')+(tries>=2?K.neden:'Bir daha izle: tehlike görünmeden önce **bir işaret** veriyor.'))},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeniden izle',on:go}});};
  const loop=n=>{if(!on||!$('thn'))return;raf=requestAnimationFrame(loop);t+=last?Math.min(0.1,Math.max(0,(n-last)/1000)):0;last=n;draw();if(t>=K.T-1)son(false,false);};
  const go=()=>{t=0;last=0;on=true;yanlis=0;mark=null;$('thn').innerHTML='Tehlikeyi gördüğün an <b>üstüne</b> dokun.';bar({main:{l:'Yolu izle',dis:true,on:()=>{}}});raf=requestAnimationFrame(loop);};
  $('anc').onpointerdown=e=>{if(!on)return;const r=e.currentTarget.getBoundingClientRect(),X=(e.clientX-r.left)/r.width*480,Y=(e.clientY-r.top)/r.height*290,[hx,hy,hr]=yer();
    if(t>=K.ip&&Math.hypot(X-hx,Y-hy)<hr){mark=[hx,hy,'#2fd05a'];son(t<=K.son,true);}else{yanlis++;$('thn').textContent=yanlis>4?'Rastgele dokunma; işareti bekle.':'Orada şu an tehlike yok.';}};
  draw();bar({main:{l:'Sür',on:go}});s._auto=()=>{t=(K.ip+K.son)/2;const [x,y]=yer();mark=[x,y,'#2fd05a'];son(true,true);};};
R.frenle=s=>{const mu=s.mu||0.8,H=s.hiz||[30,50,70];let v=s.bas||H[H.length-1],ph=0,t=0,te=0,tb=0,x=0,last=0,tries=0,vm=0,xe=0;const log=[];cancelAnimationFrame(raf);
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="dofw anw"><canvas id="anc" width="480" height="290" role="img" aria-label="Sürücü koltuğundan yol"></canvas></div><div class="cekr" id="frh">${H.map(h=>`<button class="cekc" data-v="${h}">${h}<small>km/sa</small></button>`).join('')}</div><button class="btn dkb" id="frb" disabled>FREN</button><div id="frl" class="note"></div>`;
  const lab=()=>stage.querySelectorAll('.cekc').forEach(b=>{b.setAttribute('aria-pressed',+b.dataset.v===v);b.disabled=ph>0&&ph<3;});stage.querySelectorAll('.cekc').forEach(b=>b.onclick=()=>{v=+b.dataset.v;lab();draw();});
  const draw=()=>{const c=hi2('anc');if(!c)return;const o=[];for(let i=0;i<8;i++){const z=i*9-(x%9)+10;if(!(ph>=2&&Math.abs(z-(xe+s.d-x))<5))o.push({k:'araba',x:3,z,c:['#7a8a5a','#8a8f96','#5b6b8c','#b5483a'][(Math.floor(x/9)+i)%4]});}
    if(ph>=2){const z=xe+s.d-x;o.push({k:'yaya',x:Math.max(0.2,2.4-(t-te)*3),z:Math.max(1.4,z),s:0.7,yuru:1,c:'#e0a030'});}srDraw(c,x,o,{park:1,islak:mu<0.6,kar:mu<0.3,t,kmh:ph?vm*3.6:v});if(ph>=2&&ph<4&&tb){aT(c,'FREN',240,40,22,'#ff5a4a');}};
  const bit=(vur,kal)=>{ph=4;cancelAnimationFrame(raf);draw();ph=0;lab();$('frb').disabled=true;tries++;const r=tb?tb-te:null,ok=!vur&&v>=s.en;log.push(`${v} km/sa: ${vur?`<b>${Math.round(vur)} km/sa hızla çarptın</b>`:`${Math.max(0.1,kal).toFixed(1).replace('.',',')} m kala durdun`}${r!=null?` (tepkin ${r.toFixed(2).replace('.',',')} sn)`:''}`);$('frl').innerHTML=log.slice(-3).join('<br>');
    if(ok){if(tries===1){cur.tot++;cur.ok++;}srWin(s,`${v} km/sa hızda durabildin`,s.ex||'');return;}if(tries===1)cur.tot++;cur.combo=0;buzz();
    bar({fb:{ok:false,t:vur?`Çarpma hızı ${Math.round(vur)} km/sa`:'Durdun, ama fazla yavaştın',x:fmt(vur?(tb?'Frene bastın, yol yetmedi. Başka bir hız dene.':'Frene hiç basamadın.'):`Bu yolda ${s.en} km/sa hızla da durabilirsin. Dene.`)},alt:tries>=4?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeniden sür',on:go}});};
  const loop=n=>{if(!$('frb')||!ph)return;raf=requestAnimationFrame(loop);const dt=last?Math.min(0.05,Math.max(0,(n-last)/1000)):0;last=n;t+=dt;if(tb)vm=Math.max(0,vm-mu*9.81*dt);x+=vm*dt;if(ph===1&&t>te){ph=2;te=t;xe=x;}draw();if(ph===2){const kal=xe+s.d-x-1;if(kal<=0){bit(vm*3.6,0);return;}if(tb&&vm<=0)bit(0,kal);}};
  const go=()=>{ph=1;t=0;x=0;last=0;tb=0;te=1.8+Math.random()*2.6;vm=v/3.6;lab();$('frb').disabled=false;bar({main:{l:'Yolu izle',dis:true,on:()=>{}}});raf=requestAnimationFrame(loop);};
  $('frb').onpointerdown=e=>{e.preventDefault();if(ph===1){$('frl').textContent='Erken: yolda kimse yok. Devam et.';return;}if(ph===2&&!tb)tb=t;};
  lab();draw();bar({main:{l:'Sür',on:go}});s._auto=()=>{v=s.en;ph=2;te=0;tb=0.4;xe=0;const r=srFren(v,0.4,mu,s.d-1);x=r.yol;bit(r.vur,s.d-1-r.yol);};};
R.takip=s=>{let i=0,t=0,on=false,last=0,a=0,b=0;cancelAnimationFrame(raf);const Q=s.tur;
  const show=()=>{const q=Q[i];t=0;a=b=0;on=false;stage.innerHTML=`<p class="kicker">${i+1} / ${Q.length} · ${esc(q.z)}</p><h2>${esc(s.h)}</h2><p class="lead">${fmt(q.b||s.b)}</p><div class="dofw anw"><canvas id="anc" width="480" height="290" role="img" aria-label="Öndeki araba ve levha"></canvas></div><button class="btn dkb" id="tkd">Öndeki levhayı geçti</button><p class="note" id="tkn2" aria-live="polite"></p>`;$('tkd').disabled=true;draw();
    $('tkd').onpointerdown=e=>{e.preventDefault();if(!on)return;if(!a){a=t;$('tkd').textContent='Ben levhadayım';$('tkn2').textContent='Say: bin bir, bin iki…';}else if(!b){b=t;}};bar({main:{l:'Sür',on:()=>{on=true;last=0;$('tkd').disabled=false;bar({main:{l:'Levhayı bekle',dis:true,on:()=>{}}});raf=requestAnimationFrame(loop);}}});};
  const zp=()=>Q[i].v/3.6*(2.2+Q[i].sn)-Q[i].v/3.6*t;
  const draw=()=>{const q=Q[i],c=hi2('anc'),V=q.v/3.6;if(!c)return;srDraw(c,V*t,[{k:'araba',x:0,z:Math.max(5,V*q.sn),c:'#4a6fa5'},{k:'direk',x:6,z:zp()+0.01}],{otoyol:1,t,kmh:q.v,islak:q.islak});};
  const loop=n=>{if(!on||!$('tkd'))return;raf=requestAnimationFrame(loop);t+=last?Math.min(0.1,Math.max(0,(n-last)/1000)):0;last=n;draw();if(zp()<-6||b)sor();};
  const sor=()=>{on=false;cancelAnimationFrame(raf);const q=Q[i],o=a&&b?b-a:null,ok=q.sn>=q.en;$('tkd').remove();$('tkn2').innerHTML=(o!=null&&o<8?`Ölçtüğün: <b>${o.toFixed(1).replace('.',',')} saniye</b>. `:'Levhada iki kez dokunamadın; ')+`gerçeği ${String(q.sn).replace('.',',')} saniye. Bu mesafe ne?<div class="opts">${['Yeterli','Fazla yakın'].map((x,k)=>`<button class="opt" data-k="${k}">${x}</button>`).join('')}</div>`;
    stage.querySelectorAll('.opt').forEach(w=>w.onclick=()=>{const k=+w.dataset.k,d=(k===0)===ok;stage.querySelectorAll('.opt').forEach(z=>{z.disabled=true;});w.classList.add(d?'right':'wrong');cev(d);});bar({main:{l:'Seç',dis:true,on:()=>{}}});};
  const cev=d=>{const q=Q[i],son=i===Q.length-1;cur.tot++;if(d)cur.ok++;if(son){cur.done++;cur.xp+=20;}hit(d);upd();bar({fb:{ok:d,t:d?'Doğru':'Tersi',x:fmt(q.ex)},main:{l:son?'Devam':'Sıradaki yol',on:son?next:()=>{i++;show();}}});};
  s._auto=()=>{on=false;cev(true);};show();};
/* koltuk: a still from the driver's seat for the guided pages. sahne/tt a frame of a hazard scene, or ob: '' ; g night, sis fog, is wet */
ACT.koltuk=(x,a)=>{x.save();x.beginPath();x.roundRect(-200,-121,400,242,10);x.clip();x.translate(-200,-121);x.scale(400/480,242/290);const K=SRS[a.sahne]||{v:14,o:{}},t=a.tt??((a.T||0)%6),O=a.sahne?srEl(a.sahne,t):a.on?[{k:'araba',x:0,z:a.on,c:'#4a6fa5',fren:a.fren}]:[];srDraw(x,K.v*t,O,{...K.o,otoyol:a.oto,gece:a.g,sis:a.sis,islak:a.isl,kar:a.kar,t,kmh:a.kmh??K.v*3.6});x.restore();if(a.t)aT(x,a.t,0,142,16);};
/* kus: road from above for distances. a.v metres scale; bars: tep reaction, fr braking metres, en obstacle at metre; car position p metres */
ACT.yolmesafe=(x,a)=>{const k=a.k1||4,Y=0;aR(x,-10,-24,a.uz||440,48,4,'#5d636b');for(let i=0;i<15;i++)aR(x,i*30,-1,14,2,0,'#fff');if(a.tep)aR(x,0,-20,a.tep*k,40,2,'rgba(242,194,48,.75)');if(a.fr)aR(x,(a.tep||0)*k,-20,a.fr*k,40,2,'rgba(192,57,43,.75)');if(a.en){aR(x,a.en*k-2,-30,4,60,0,'#1d1d22');aT(x,a.enad||'',a.en*k,-36,14);}
  const X=(a.p||0)*k;aR(x,X-26,-10,27,20,5,a.c||'#f2b01e');aR(x,X-10,-8,7,16,2,'#1c2733');if(a.t)aT(x,a.t,0,44,16,'#1d1d22','left');};
/* parkus: parallel parking from above. x1,y1 centre of the learner's car, r1 its angle; isa 1 = headlight in the mirror, 2 = front corner */
ACT.parkus=(x,a)=>{aR(x,-230,-90,460,164,0,'#5d636b');aR(x,-230,74,460,70,0,'#c9c2b4');aR(x,-230,72,460,4,0,'#8a8474');const car=(X,Y,g,c)=>{x.save();x.translate(X,Y);x.rotate(g*Math.PI/180);aR(x,-50,-21,100,42,9,c);aR(x,8,-17,18,34,4,'#1c2733');aR(x,-40,-15,12,30,3,'#1c2733');aE(x,'#fff3b0',47,-14,4);aE(x,'#fff3b0',47,14,4);aE(x,'#d23',-48,-14,3);aE(x,'#d23',-48,14,3);x.restore();};
  car(20,46,0,'#8a3b3b');car(-226,46,0,'#33507a');const X=(a.x1||0)+20,Y=(a.y1||0),g=a.r1||0,Q=g*Math.PI/180;car(X,Y,g,'#f2b01e');if(a.isa===1){x.setLineDash([6,5]);aL(x,'#ffd257',3,[[X+12*Math.cos(Q)+22*Math.sin(Q),Y+12*Math.sin(Q)-22*Math.cos(Q)],[-179,60]]);x.setLineDash([]);x.strokeStyle='#ff9d2e';x.lineWidth=4;x.beginPath();x.arc(-179,60,11,0,7);x.stroke();}
  if(a.isa===2){const q=g*Math.PI/180;x.strokeStyle='#ff9d2e';x.lineWidth=4;x.beginPath();x.arc(X+50*Math.cos(q)-21*Math.sin(q),Y+50*Math.sin(q)+21*Math.cos(q),12,0,7);x.stroke();}};
