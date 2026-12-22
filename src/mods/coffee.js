/* ── coffee ────────────────────────────────────────────────────────────────
     cezve     heat slider; foam rises in real time, take it off before it boils over         */
const cupSvg=(tds,m)=>{const k=Math.max(0,Math.min(1,(tds-(m==='esp'?5:0.8))/(m==='esp'?10:1.0))),c=`rgb(${Math.round(150-110*k)},${Math.round(95-75*k)},${Math.round(50-40*k)})`;
  return `<svg viewBox="0 0 90 70" class="cup"><path d="M14 18 L76 18 L70 60 Q45 68 20 60Z" fill="#fff" stroke="#cbb"/><ellipse cx="45" cy="20" rx="29" ry="5" fill="${c}"/>${m==='esp'?`<ellipse cx="45" cy="20" rx="22" ry="3.5" fill="rgba(210,150,90,.75)"/>`:''}<path d="M76 26 q12 2 8 14 q-3 8 -11 8" fill="none" stroke="#cbb" stroke-width="3"/></svg>`;};
let CSID=0;
Object.assign(R,{
 cezve(s){const id=++CSID;let heat=s.start||3,T=20,foam=0,state='idle',t0=0,last=0,raf=0,tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="cezw"><svg viewBox="0 0 200 170" id="cz"></svg><div class="cezi"><span>Sıcaklık <b id="czT">20 °C</b></span><span id="czs">Ocak kapalı</span></div></div>
     <div class="msl">${slider('czh','Ocak',1,5,1,heat)}</div><div class="row cz2"><button class="btn ghost" id="czgo">Ocağı yak</button><button class="btn" id="czoff" disabled>Ocaktan al</button></div>`;
   const lab=['','çok kısık','kısık','orta','yüksek','harlı'];
   const draw=()=>{const lvl=Math.min(1.15,foam),top=60,rim=60,fy=128-lvl*68;
     $('cz').innerHTML=`<rect x="58" y="150" width="84" height="10" rx="3" fill="#333"/>${state==='on'?`<path d="M70 150 q5 -12 10 0 q5 -12 10 0 q5 -12 10 0 q5 -12 10 0 q5 -12 10 0 q5 -12 10 0" fill="#3a7bff" opacity="${0.3+heat*0.12}"/>`:''}
       <path d="M60 ${rim} L66 140 Q100 152 134 140 L140 ${rim}Z" fill="#c98a3c" stroke="#8a5a20" stroke-width="2"/><path d="M140 70 L190 52" stroke="#8a5a20" stroke-width="6" stroke-linecap="round"/>
       <clipPath id="czc"><path d="M62 ${rim-20} L66 140 Q100 150 134 140 L138 ${rim-20}Z"/></clipPath><g clip-path="url(#czc)"><rect x="50" y="${110}" width="100" height="40" fill="#3b2416"/>${foam>0.02?`<rect x="50" y="${fy}" width="100" height="${Math.max(0,112-fy)}" fill="#a3703f"/><path d="M50 ${fy} ${Array.from({length:10},(_,i)=>`q5 ${-4-((i*7)%3)} 10 0`).join(' ')}" fill="#c08850"/>`:''}</g>
       ${state==='boil'?`<path d="M64 ${rim} q-8 30 -4 70" stroke="#a3703f" stroke-width="7" fill="none"/><path d="M136 ${rim} q8 30 4 70" stroke="#a3703f" stroke-width="7" fill="none"/>`:''}<line x1="58" x2="142" y1="${rim}" y2="${rim}" stroke="#8a5a20" stroke-width="3"/>`;
     $('czT').textContent=Math.round(T)+' °C';};
   const fin=ok=>{state=ok?'done':'boil';cancelAnimationFrame(raf);draw();$('czoff').disabled=true;tries++;
     if(ok){const q=s._q;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:q,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:s._q,x:s._why+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeniden dene',on:reset}});};
   const loop=ts=>{if(id!==CSID||!$('cz'))return;if(!last)last=ts;const dt=Math.min(0.05,(ts-last)/1000)*(s.fast||1);last=ts;
     T=Math.min(100,T+dt*heat*4.2);if(T>62)foam+=dt*(heat>=4?0.55:0.3)*(T-60)/30;s._foam=foam;
     $('czs').textContent=foam<0.15?(T<62?'Isınıyor…':'Dipte küçük kabarcıklar'):foam<0.75?'Köpük yükseliyor…':foam<1?'Köpük ağza yaklaştı!':'Taşıyor!';
     if(foam>=1.12){s._q='Taştı';s._why='Kahve kaynayıp taştı: köpük dağıldı, telve yandı.';fin(false);return;}draw();raf=requestAnimationFrame(loop);};
   const reset=()=>{cancelAnimationFrame(raf);T=20;foam=0;last=0;state='idle';$('czgo').disabled=false;$('czoff').disabled=true;$('czs').textContent='Ocak kapalı';draw();bar({main:{l:'Ocaktan alınca değerlendirilecek',dis:true,on:()=>{}}});};
   $('czh').addEventListener('input',()=>{heat=+$('czh').value;$('czhv').textContent=lab[heat];});$('czhv').textContent=lab[heat];
   $('czgo').onclick=()=>{if(state!=='idle')return;state='on';$('czgo').disabled=true;$('czoff').disabled=false;last=0;raf=requestAnimationFrame(loop);};
   $('czoff').onclick=()=>{if(state!=='on')return;const f=foam;
     if(f<0.75){s._q='Erken aldın';s._why='Köpük daha ağza ulaşmadı: kahve ılık ve köpüksüz kalır.';fin(false);return;}
     if(heat>=4){s._q='Köpük kaba';s._why='Yüksek ateşte kahve aniden kabarır; köpük iri kabarcıklı olur ve çabuk söner. Kısık ateş, ince ve kalıcı köpük verir.';fin(false);return;}
     s._q='Tam kıvamında';fin(true);};
   reset();}
});
HERO.coffee={html:()=>`<div class="hcoffee">${cupSvg(1.6,'esp')}</div>`,bind:()=>{}};
/* ckmilk: steaming milk without a thermometer. Real time; the wand tip is either at the surface (draws air, foam grows)
   or deeper (milk rolls, small bubbles fold in). Air taken after ~40 °C makes big bubbles that do not fold back. */
/*CKCORE*/
const CK={rate:1.8,air:0.028,t0:5};
function ckNew(){return {T:CK.t0,vol:1,sm:0,big:0,t:0};}
function ckStep(m,dt,mode){m.T+=CK.rate*dt;m.t+=dt;
  if(mode==='air'){if(m.T<40){m.vol+=CK.air*dt;m.sm+=0.008*dt;}else{m.vol+=CK.air*0.6*dt;m.big+=0.07*dt;}}
  else if(mode==='sub'){m.sm-=m.sm*0.25*dt;m.big-=m.big*0.02*dt;}return m;}
function ckFeel(T){return T<15?'sürahi buz gibi':T<30?'serin':T<42?'ılık':T<55?'sıcak, rahatça tutuyorsun':T<67?'avucunu ancak 1–2 saniye tutabiliyorsun':'avucunu hiç dayayamıyorsun';}
function ckSound(T,mode){return !mode?'sessiz':T>68?'tiz bir çığlık':mode==='air'?'tsss-tsss: kâğıt yırtılır gibi':'alçak, düzgün bir uğultu';}
function ckJudge(m,w){const bad=[];
  if(m.T<55)bad.push('Süt ılık kaldı: içeceği soğutur.');else if(m.T>68)bad.push('Süt fazla ısındı: pişmiş tat geldi, tatlılık kayboldu, köpük sönmeye başladı.');
  if(m.vol<w.vol[0])bad.push(m.vol<1.05?'Hiç köpük yok: ucu yüzeye yaklaştırıp hava almadın.':'Köpük az: istenen içecek için daha uzun hava al.');
  else if(m.vol>w.vol[1])bad.push('Köpük fazla: sürahi taşacak kadar hava aldın.');
  if(m.sm+m.big>0.15)bad.push(m.big>0.1?'İri kabarcıklar: süt ısındıktan sonra hava aldın, bunlar artık karışmaz.':'Köpük kabarcıklı: hava aldıktan sonra ucu daldırıp yeterince döndürmedin.');
  return bad;}
function ckSim(plan){const m=ckNew();for(const [mo,sec] of plan)for(let i=0;i<Math.round(sec*20);i++)ckStep(m,0.05,mo);return m;}
function ckBot(w){const tg=(w.vol[0]+w.vol[1])/2,m=ckNew();let a=0,b=0;while(m.vol<tg){ckStep(m,0.05,'air');a+=0.05;}while(m.T<62){ckStep(m,0.05,'sub');b+=0.05;}return [['air',a],['sub',b]];}
/*CKCORE-END*/
R.ckmilk=function(s){const w=s.want||{vol:[1.15,1.3]};let m=ckNew(),mode='sub',on=false,raf=0,last=0,tries=0,done=false;
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="ckw"><svg viewBox="0 0 200 190" id="ckj"></svg>
    <div class="ckinfo"><div class="ckhand"><span>✋ Sürahi elinde</span><b id="ckf"></b></div><div class="ckhand"><span>👂 Ses</span><b id="cks"></b></div><div class="ckhand"><span>⏱</span><b id="ckt">0 sn</b></div></div></div>
    <div class="row ckpos"><button class="btn ghost" id="ckair">Uç yüzeyde: hava al</button><button class="btn ghost" id="cksub">Uç içeride: döndür</button></div>
    <button class="btn" id="ckgo">Buharı aç</button>`;
  const draw=()=>{const lv=Math.min(1.85,m.vol),base=172,h0=60,top=base-h0*lv,foamH=Math.max(0,(m.vol-1)*h0),bub=m.sm+m.big;
    let dots='';const n=Math.round(Math.min(30,bub*120));for(let i=0;i<n;i++){const x=48+((i*37)%96),y=top+3+((i*13)%Math.max(4,foamH-4)),r=m.big>0.1&&i%2?4:1.6;dots+=`<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="#b8a48c" stroke-width="1"/>`;}
    const tipY=mode==='air'?top+1:top+26,swirl=on&&mode==='sub'?`<path d="M70 ${top+30} q30 -14 60 0" fill="none" stroke="#e6dccf" stroke-width="2" opacity=".8"/>`:'';
    $('ckj').innerHTML=`<path d="M40 ${base-112} L150 ${base-112} L158 ${base} L32 ${base}Z" fill="#eef0f2" stroke="#9aa3ab" stroke-width="2"/><path d="M152 ${base-96} q30 6 22 46 q-4 18 -18 22" fill="none" stroke="#9aa3ab" stroke-width="5"/>
      <clipPath id="ckc"><path d="M41 ${base-111} L149 ${base-111} L157 ${base-1} L33 ${base-1}Z"/></clipPath><g clip-path="url(#ckc)"><rect x="20" y="${top}" width="160" height="${base-top}" fill="${m.T>68?'#f4ead8':'#fbf8f1'}"/><rect x="20" y="${top}" width="160" height="${foamH}" fill="#fffdf9" opacity=".9"/>${dots}${swirl}</g>
      ${m.vol>1.85?`<path d="M40 ${base-112} q-8 30 -4 60" stroke="#fffdf9" stroke-width="6" fill="none"/>`:''}
      <line x1="120" y1="0" x2="${mode==='air'?100:92}" y2="${tipY}" stroke="#6b737a" stroke-width="5" stroke-linecap="round"/>${on?`<circle cx="${mode==='air'?100:92}" cy="${tipY}" r="4" fill="#fff" stroke="#6b737a"/>`:''}`;
    $('ckf').textContent=ckFeel(m.T);$('cks').textContent=ckSound(m.T,on&&mode);$('ckt').textContent=Math.floor(m.t)+' sn';
    $('ckair').classList.toggle('on',mode==='air');$('cksub').classList.toggle('on',mode==='sub');};
  const fin=()=>{on=false;done=true;cancelAnimationFrame(raf);draw();tries++;$('ckgo').textContent='Baştan';const bad=ckJudge(m,w);
    if(!bad.length){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:'İpeksi köpük',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:'Fincana dökünce',x:esc(bad.join(' '))+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeni süt',on:reset}});};
  const loop=ts=>{if(!on)return;const dt=last?Math.min(0.1,(ts-last)/1000):0;last=ts;ckStep(m,dt,mode);draw();if(m.T>85){fin();return;}raf=requestAnimationFrame(loop);};
  const reset=()=>{cancelAnimationFrame(raf);m=ckNew();on=false;done=false;mode='sub';$('ckgo').textContent='Buharı aç';draw();bar({main:{l:'Buharı kapatınca değerlendirilecek',dis:true,on:()=>{}}});};
  $('ckair').onclick=()=>{mode='air';draw();};$('cksub').onclick=()=>{mode='sub';draw();};
  $('ckgo').onclick=()=>{if(done){reset();return;}if(!on){on=true;last=0;$('ckgo').textContent='Buharı kapat';raf=requestAnimationFrame(loop);}else fin();};
  s._auto=()=>{cancelAnimationFrame(raf);m=ckSim(ckBot(w));fin();};
  reset();};
/* ── drawings for the guided pages (stage 480×290, see _sahne.js) ── */
/* tane: a cut coffee particle, radius w; n = how deep water has emptied it (px), sus: dots leaving */
ACT.tane=(x,a)=>{const w=a.w||40,n=Math.min(w,a.n||0);aE(x,'#d9b68c',0,0,w,w*0.94);if(w-n>0.6)aE(x,'#4a2a16',0,0,w-n,(w-n)*0.94);x.strokeStyle='#8a5a34';x.lineWidth=2;x.beginPath();x.ellipse(0,0,w,w*0.94,0,0,7);x.stroke();
  if(a.sus)for(let i=0;i<9;i++){const g=i*0.698,u=((a.T||0)*0.4+i*0.37)%1;x.save();x.globalAlpha=(a.O??1)*(1-u);aE(x,'#8a5a2c',Math.cos(g)*(w+4+u*20),Math.sin(g)*(w+4+u*20),2.6);x.restore();}if(a.t)aT(x,a.t,0,w+22,a.z1||15);};
/* huni: filter cone cut in half. kahve 0..1 bed height, su 0..1 water level, dam 1 = dripping, gaz 1 = bubbles, dolu 0..1 server */
ACT.huni=(x,a)=>{const top=-96,bot=6,W=y=>12+(bot-y)/(bot-top)*74,lay=(h,c)=>{const y=bot-(bot-top)*h;aP(x,c,[[-W(y),y],[W(y),y],[W(bot),bot],[-W(bot),bot]]);return y;};
  aP(x,'#fffdf8',[[-W(top),top],[W(top),top],[W(bot),bot],[-W(bot),bot]]);if(a.su>0)lay(Math.max(a.su,a.kahve||0),'#a9825a');const yb=a.kahve>0?lay(a.kahve,a.su>0||a.islak?'#4a2a16':'#7a4e2c'):bot;
  if(a.gaz)for(let i=0;i<9;i++){const u=((a.T||0)*0.5+i*0.29)%1;x.save();x.globalAlpha=(a.O??1)*(1-u);x.strokeStyle='#e8cfa8';x.lineWidth=2;x.beginPath();x.arc(-40+i*10,yb+8-u*22,3+u*4,0,7);x.stroke();x.restore();}
  aL(x,'#8a8f96',5,[[-W(top)-4,top-2],[-W(bot)-3,bot]]);aL(x,'#8a8f96',5,[[W(top)+4,top-2],[W(bot)+3,bot]]);aR(x,-52,bot+2,104,6,3,'#8a8f96');
  if(a.kap!==0){x.strokeStyle='#9fb3c2';x.lineWidth=3;x.beginPath();x.roundRect(-44,bot+20,88,72,10);x.stroke();const h=64*Math.min(1,a.dolu||0);if(h>1)aR(x,-41,bot+89-h,82,h,8,'#6a3d1e');}
  if(a.dam)for(let i=0;i<3;i++){const u=((a.T||0)*1.3+i/3)%1;aE(x,'#6a3d1e',0,bot+10+u*40,2.6,4);}if(a.t)aT(x,a.t,0,bot+112,15);};
/* katman: a glass whose layers are millilitres: esp, su, sut, kop; mx full glass; ad 1 = names beside it */
const KTM=[['esp','#4a2614','espresso'],['su','#a9c9dc','sıcak su'],['sut','#efe0c8','sıcak süt'],['kop','#fffaf0','süt köpüğü']];
ACT.katman=(x,a)=>{const H=a.h||150,w=a.w||84,mx=a.mx||240;let y=0;for(const [k,c,n] of KTM){const v=a[k]||0,h=v/mx*H;if(h<0.5)continue;aR(x,-w/2+3,y-h,w-6,h,2,c);if(k==='kop')for(let i=0;i<10;i++){x.strokeStyle='#e0d0b4';x.lineWidth=1;x.beginPath();x.arc(-w/2+10+(i*29)%(w-20),y-4-(i*7)%Math.max(5,h-6),2,0,7);x.stroke();}
    if(a.ad){aL(x,'#8a7a66',1.5,[[w/2+2,y-h/2],[w/2+12,y-h/2]]);aT(x,n,w/2+16,y-h/2+5,14,'#1d1d22','left');}y-=h;}
  x.strokeStyle='#8fa3b2';x.lineWidth=4;x.beginPath();x.moveTo(-w/2,-H-8);x.lineTo(-w/2,0);x.lineTo(w/2,0);x.lineTo(w/2,-H-8);x.stroke();if(a.t)aT(x,a.t,0,22,a.z1||16);};
/* fpres: a French press cut in half. p 0 = plunger up … 1 = down, kahve grain size 1 fine | 3 coarse, kacak n fine bits above the mesh */
ACT.fpres=(x,a)=>{const H=150,p=a.p||0,my=-H-6+p*(H-26);aR(x,-46,-H+14,92,H-14,4,'#7a4a26');const n=a.iri?26:80,r=a.iri?5:2;for(let i=0;i<n;i++){const X=-42+(i*37)%84,y0=-6-((i*i*17+i*53)%(p>0.9?20:(a.dag?120:22)));aE(x,'#33190b',X,Math.max(y0,p>0.05?my+8:-999),r);}
  for(let i=0;i<Math.round(a.kacak||0);i++)aE(x,'#33190b',-40+(i*31)%80,-H+22+(i*47)%100,1.8);
  if(a.p!=null){aL(x,'#8a8f96',5,[[0,my],[0,my-(H*0.55)]]);aR(x,-45,my-3,90,7,2,'#6b737a');aE(x,'#33353d',0,my-H*0.55,9);}
  x.strokeStyle='#8fa3b2';x.lineWidth=4;x.beginPath();x.moveTo(-48,-H);x.lineTo(-48,0);x.lineTo(48,0);x.lineTo(48,-H);x.stroke();aL(x,'#33353d',8,[[50,-H+20],[76,-H+30],[76,-40],[50,-30]]);if(a.t)aT(x,a.t,0,22,15);};
/* espk: espresso basket cut in half. akis 0..1 stream width, su 1 = pressing water, dolu 0..1 cup, yol 1 = channel */
ACT.espk=(x,a)=>{aR(x,-74,-126,148,20,4,'#6b737a');aR(x,-60,-106,120,14,0,'#a9c9dc');aR(x,-60,-92,120,40,2,a.c||'#5a3218');if(a.yol)aP(x,'#a9c9dc',[[24,-92],[33,-92],[30,-72],[35,-52],[25,-52],[21,-72]]);
  x.strokeStyle='#8a8f96';x.lineWidth=5;x.beginPath();x.moveTo(-62,-106);x.lineTo(-62,-50);x.lineTo(62,-50);x.lineTo(62,-106);x.stroke();if(a.su)for(const X of [-40,-13,13,40]){const u=((a.T||0)*0.8)%1;aP(x,'#3f86b5',[[X-6,-106+u*8],[X+6,-106+u*8],[X,-96+u*8]]);}
  const k=a.akis||0;if(k>0)aP(x,'#8a4f20',[[-3-k*7,-46],[3+k*7,-46],[2+k*5,14],[-2-k*5,14]]);aP(x,'#fff',[[-36,8],[36,8],[28,56],[-28,56]]);const d=Math.min(1,a.dolu||0);if(d>0)aP(x,'#5a3218',[[-29-6*d,54-38*d],[29+6*d,54-38*d],[27,54],[-27,54]]);if(d>0.1)aR(x,-29-6*d,52-38*d,58+12*d,5,2,'#c98a45');
  x.strokeStyle='#cbbfae';x.lineWidth=2.5;x.beginPath();x.moveTo(-36,8);x.lineTo(-28,56);x.lineTo(28,56);x.lineTo(36,8);x.stroke();if(a.t)aT(x,a.t,0,76,15);};
/* czv: copper cezve cut open. kop foam 0..1.1, ates 0..1, iri 1 = big bubbles, tas 1 = boiling over */
ACT.czv=(x,a)=>{const f=a.kop||0;if(a.ates)for(let i=0;i<7;i++){const h=10+a.ates*22+Math.sin((a.T||0)*9+i*2)*4;aP(x,i%2?'#ff9d3c':'#f2662a',[[-44+i*13,30],[-34+i*13,30],[-39+i*13,30-h]]);}aR(x,-52,28,104,6,2,'#4a4a52');
  const P=[[-36,-92],[-30,-74],[-46,-4],[-40,4],[40,4],[46,-4],[30,-74],[36,-92]];aP(x,'#f7e7d2',P);x.save();x.beginPath();P.forEach(([u,v],i)=>x[i?'lineTo':'moveTo'](u,v));x.clip();aR(x,-60,-46,120,60,0,'#4a2a16');const y=-46-f*46;if(f>0){aR(x,-60,y,120,f*46+1,0,'#b98048');const n=a.iri?8:26,r=a.iri?6:2;for(let i=0;i<n;i++){x.strokeStyle='#e6bd8a';x.lineWidth=1.3;x.beginPath();x.arc(-34+(i*29)%68,y+4+(i*11)%Math.max(5,f*44),r,0,7);x.stroke();}}
  x.restore();if(a.tas)for(const s of [-1,1])aP(x,'#a86f3c',[[s*30,-94],[s*46,-88],[s*56,2],[s*46,4],[s*36,-70]]);x.strokeStyle='#b5672c';x.lineWidth=6;x.lineJoin='round';x.beginPath();P.forEach(([u,v],i)=>x[i?'lineTo':'moveTo'](u,v));x.stroke();aL(x,'#8a4a1c',8,[[36,-74],[96,-104]]);if(a.t)aT(x,a.t,0,54,15);};
/* fincan: a cup seen from the side, koy 0 weak … 1 strong, -1 water, -2 empty */
ACT.fincan=(x,a)=>{const k=a.koy??0.5,m=(p,q)=>Math.round(p+(q-p)*k);aL(x,'#d8cfc4',6,[[36,-44],[54,-42],[52,-22],[32,-18]]);aP(x,'#fff',[[-38,-52],[38,-52],[28,-4],[-28,-4]]);x.strokeStyle='#cbbfae';x.lineWidth=2.5;x.stroke();aE(x,k<-1?'#efe8dc':k<0?'#bcdcec':`rgb(${m(190,45)},${m(140,25)},${m(90,14)})`,0,-52,35,7);if(a.kopuk)aE(x,'#c08a50',0,-52,32,6);aR(x,-46,-4,92,6,3,'#e6dccf');if(a.t)aT(x,a.t,0,22,a.z1||15);};
/* dokus: pour filter coffee. Real seconds run 4× faster. s.dose 15, s.water 250.
   free water drains with q = 0.30·√free; the bed keeps 2 g water per gram; more than 120 g of free water overflows. */
/*DKCORE*/
const DK={rate:6,cap:120};
function dkNew(){return {t:0,W:0,free:0,D:0,abs:0,first:0,stop:0,second:0,over:false,log:[]};}
function dkStep(m,dt,on,dose){m.t+=dt;if(on){if(!m.W)m.first=m.t;if(m.stop&&!m.second){if(m.t-m.stop<4)m.stop=0;else m.second=m.t;}m.W+=DK.rate*dt;const a=Math.min(DK.rate*dt,dose*2-m.abs);m.abs+=a;m.free+=DK.rate*dt-a;if(!m.second)m.bloom=m.W;}
  else if(m.W&&!m.stop)m.stop=m.t;const q=Math.min(m.free,0.30*Math.sqrt(m.free)*dt);m.free-=q;m.D+=q;if(m.free>DK.cap)m.over=true;return m;}
function dkJudge(m,s){const b=[],dose=s.dose||15,w=s.water||250;if(m.over)return ['Su huninin kenarından taştı. Suyu birkaç parçada dök: seviye yükselince dur, biraz insin, sonra devam et.'];
  if(!m.second)b.push('Ön ıslatma yapmadın: suyu durmadan döktün. Kaçan gaz suyu itti, kahvenin bir kısmı tatsız kaldı.');else{if(m.bloom<dose*1.7)b.push('İlk su az geldi: altta kuru kahve kaldı.');else if(m.bloom>dose*5)b.push('İlk su çok geldi: gaz çıkarken suyun çoğu boşa aktı.');const p=m.second-m.stop;if(p<22)b.push(`Islatınca yalnız ${Math.round(p)} saniye bekledin; gazın çıkması için 30–40 saniye gerek.`);else if(p>75)b.push('Islattıktan sonra fazla bekledin, kahve soğudu.');}
  if(m.W<w-20)b.push(`Yalnız ${Math.round(m.W)} g su döktün: kahve ağır ve az oldu.`);else if(m.W>w+20)b.push(`${Math.round(m.W)} g su döktün: kahve sulu oldu.`);return b;}
function dkBot(s){const m=dkNew(),d=0.05,go=(g)=>{while(m.W<g){dkStep(m,d,true,s.dose||15);}},w=(q)=>{for(let i=0;i<q/d;i++)dkStep(m,d,false,s.dose||15);};go((s.dose||15)*3);w(35);go(150);w(20);go(s.water||250);while(m.free>3)dkStep(m,d,false,s.dose||15);return m;}
/*DKCORE-END*/
const dkT=t=>`${Math.floor(t/60)}:${String(Math.floor(t%60)).padStart(2,'0')}`;
R.dokus=s=>{const dose=s.dose||15,water=s.water||250;let m,on=false,run=false,done=false,last=0,tries=0;cancelAnimationFrame(raf);
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="dofw anw"><canvas id="anc" width="480" height="290" role="img" aria-label="Huni ve terazi"></canvas></div><button class="btn dkb" id="dkb">Basılı tut: su dök</button><p class="note" id="dkn" aria-live="polite"></p>`;
  const say=()=>!m.W?`Önce kahveyi ıslat: **${dose*2}–${dose*4} g** su, sonra dur.`:!m.second&&!m.stop?(m.W<dose*2?'Islanıyor…':m.W<dose*4.5?'Yeter, **dur** ve bekle.':'Fazla oldu, dur.'):!m.second?(m.t-m.stop<30?`Gaz çıkıyor. Bekle: **${Math.round(m.t-m.stop)} sn**`:'Kabarcıklar azaldı. Dökmeye devam et.'):m.free>85?'Su çok yükseldi, biraz **dur**.':m.W<water-10?`Parça parça dök. Hedef **${water} g**.`:'Tamam. Kalan suyun süzülmesini bekle.';
  const draw=()=>{const x=hi2('anc');if(!x)return;panelBg(x,480,290);x.save();x.translate(150,150);ACT.huni(x,{kahve:0.3,su:m.W?0.3+0.7*Math.min(1,m.free/DK.cap):0,islak:m.W>0,gaz:m.stop&&!m.second||(m.W>0&&m.W<60),dam:m.free>2,dolu:m.D/230,T:m.t/4,O:1});x.restore();
    if(on){aL(x,'#7db4d6',7,[[150,20],[150,150-6-102*(0.3+0.7*Math.min(1,m.free/DK.cap))+6]]);aL(x,'#8a8f96',12,[[196,8],[156,14]]);}
    aR(x,290,60,160,76,12,'#26282e');aT(x,Math.round(m.W)+' g',370,108,32,'#8fe0a0');aT(x,'terazi: dökülen su',370,160,14,'#6b645c');aT(x,dkT(m.t),370,212,30,'#1d1d22');aT(x,'geçen süre',370,234,14,'#6b645c');if(m.over)aT(x,'TAŞTI',150,30,22,'#c0392b');$('dkn').innerHTML=fmt(say());};
  const fin=()=>{done=true;run=on=false;cancelAnimationFrame(raf);draw();$('dkb').disabled=true;tries++;const b=dkJudge(m,s);if(!b.length){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:`${dkT(m.t)} dakikada güzel bir demleme`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:'Bir daha dene',x:esc(b.join(' '))},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeniden demle',on:reset}});};
  const loop=ts=>{if(!run||!$('dkb'))return;raf=requestAnimationFrame(loop);const dt=last?Math.min(0.1,Math.max(0,(ts-last)/1000))*4:0;last=ts;dkStep(m,dt,on,dose);draw();if(m.over||m.W>water+45||(m.second&&!on&&m.free<3&&(m.W>=water-20||m.t-m.second>70))||m.t>330)fin();};
  const press=e=>{e.preventDefault();if(done)return;on=true;if(!run){run=true;last=0;raf=requestAnimationFrame(loop);}},rel=()=>{on=false;};
  const reset=()=>{m=dkNew();on=run=done=false;$('dkb').disabled=false;draw();bar({main:{l:'Süzülünce değerlendirilecek',dis:true,on:()=>{}}});};
  const B=$('dkb');B.addEventListener('pointerdown',press);for(const e of ['pointerup','pointercancel','pointerleave'])B.addEventListener(e,rel);B.addEventListener('contextmenu',e=>e.preventDefault());
  B.addEventListener('keydown',e=>{if((e.key===' '||e.key==='Enter')&&!e.repeat)press(e);});B.addEventListener('keyup',rel);
  s._auto=()=>{cancelAnimationFrame(raf);m=dkBot(s);fin();};reset();};
/* kavur: roast by eye. Real photographs taken at measured bean temperatures; stop inside s.want [lo,hi] °C */
const KVR=[[24,'Çiğ çekirdek'],[166,'Sararıyor, ot kokusu'],[196,'Kahverengi, ekmek kokusu'],[204,'Çok açık kavrulmuş'],[210,'Açık kavrulmuş'],[218,'Orta'],[227,'Orta-koyu'],[232,'Koyu, yüzeyde ilk yağ'],[238,'Çok koyu'],[243,'Yanık tadı başladı'],[249,'Kömürleşiyor']];
const kvAd=T=>{let i=0;while(i<KVR.length-1&&KVR[i+1][0]<=T)i++;return i;};
R.kavur=s=>{let T=24,t=0,run=false,done=false,last=0,tries=0;cancelAnimationFrame(raf);const nm=i=>'kah-r'+String(i).padStart(2,'0');KVR.forEach((_,i)=>imgGet(nm(i)));
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><figure class="gfig kvf"><img src="${imgSrc(nm(0))}" alt="Kavrulan çekirdekler" id="kv0"><img src="${imgSrc(nm(1))}" alt="" id="kv1">${credit(nm(0))}</figure><div class="gsum"><span>Çekirdek <b id="kvT"></b></span><span>Süre <b id="kvt"></b></span></div><p class="note" id="kvs" aria-live="polite"></p><button class="btn" id="kvb" style="width:100%">Kavurmaya başla</button>`;
  const ses=()=>!run&&!done?'Tambur dönüyor, çekirdekler çiğ.':T<150?'Sessiz. Çekirdek içindeki suyu kaybediyor.':T<196?'Sarardı, ekmek gibi kokuyor.':T<206?'**Çıt! Çıt!** Mısır patlar gibi: birinci çatlama.':T<224?'Sessizlik. Renk hızla koyulaşıyor.':T<236?'**Çıtır çıtır**, daha ince bir ses: ikinci çatlama.':'Duman çıkıyor, yüzey yağlandı.';
  const draw=()=>{const i=kvAd(T),n=Math.min(KVR.length-1,i+1),u=n>i?(T-KVR[i][0])/(KVR[n][0]-KVR[i][0]):0,a=$('kv0'),b=$('kv1');if(a.dataset.i!=i){a.dataset.i=i;a.src=imgSrc(nm(i));b.src=imgSrc(nm(n));}b.style.opacity=Math.max(0,Math.min(1,u));$('kvT').textContent=Math.round(T)+' °C';$('kvt').textContent=dkT(t);$('kvs').innerHTML=fmt(ses());};
  const fin=()=>{run=false;done=true;cancelAnimationFrame(raf);draw();$('kvb').disabled=true;tries++;const ok=T>=s.want[0]&&T<=s.want[1],ad=KVR[kvAd(T)][1];if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:`${Math.round(T)} °C: tam zamanında`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:`${Math.round(T)} °C: ${ad.toLowerCase()}`,x:fmt(T<s.want[0]?(s.erken||'Erken boşalttın.'):(s.gec||'Geç kaldın.'))},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeni parti',on:reset}});};
  const loop=ts=>{if(!run||!$('kvb'))return;raf=requestAnimationFrame(loop);const dt=last?Math.min(0.1,Math.max(0,(ts-last)/1000)):0;last=ts;T+=dt*(T<150?14:T<190?7:2.1);t+=dt*(T<190?22:15);draw();if(T>=250)fin();};
  const reset=()=>{T=24;t=0;run=done=false;$('kvb').disabled=false;$('kvb').textContent='Kavurmaya başla';draw();bar({main:{l:'Boşaltınca değerlendirilecek',dis:true,on:()=>{}}});};
  $('kvb').onclick=()=>{if(done)return;if(!run){run=true;last=0;$('kvb').textContent='Şimdi boşalt!';raf=requestAnimationFrame(loop);}else if(T<60)return;else fin();};
  s._auto=()=>{T=(s.want[0]+s.want[1])/2;t=600;fin();};reset();};
/* bardak: build the drink a guest describes. s.sip [{q, want:{esp,su,sut,kop:[min,max] ml}, ad, ex}]; every tap adds 30 ml */
R.bardak=s=>{let i=0,v,tries=0;const B=[['esp','Espresso'],['su','Sıcak su'],['sut','Sıcak süt'],['kop','Köpük']];cancelAnimationFrame(raf);
  const draw=()=>{const x=hi2('anc');if(!x)return;panelBg(x,480,290);x.save();x.translate(210,246);ACT.katman(x,{...v,h:200,w:130,mx:270,ad:1});x.restore();const sum=B.reduce((a,[k])=>a+v[k],0);$('bkm').textContent=`Bardakta ${sum} ml`;stage.querySelectorAll('.bkb').forEach(b=>b.disabled=sum>=270);};
  const show=()=>{const q=s.sip[i];v={esp:0,su:0,sut:0,kop:0};tries=0;stage.innerHTML=`<p class="kicker">Müşteri ${i+1} / ${s.sip.length}</p><h2>${esc(s.h)}</h2><p class="lead">${fmt(q.q)}</p><div class="dofw anw"><canvas id="anc" width="480" height="290" role="img" aria-label="Bardak"></canvas></div><p class="note" id="bkm"></p><div class="bkg">${B.map(([k,n])=>`<button class="btn ghost bkb" data-k="${k}">+30 ml ${n}</button>`).join('')}</div>`;
    stage.querySelectorAll('.bkb').forEach(b=>b.onclick=()=>{v[b.dataset.k]+=30;draw();});draw();
    const sor=()=>{const bad=[];for(const [k,n] of B){const w=q.want[k]||[0,0];if(v[k]<w[0])bad.push(`${n} az.`);else if(v[k]>w[1])bad.push(w[1]?`${n} fazla.`:`${n} istemiyor.`);}tries++;const son=i===s.sip.length-1;
      if(!bad.length){if(tries===1)cur.ok++;cur.tot++;if(son){cur.done++;cur.xp+=20;}hit(true);upd();bar({fb:{ok:true,t:q.ad,x:fmt(q.ex||'')},main:{l:son?'Devam':'Sıradaki müşteri',on:son?next:()=>{i++;show();}}});}
      else{cur.combo=0;buzz();bar({fb:{ok:false,t:'Müşteri bir yudum aldı',x:esc(bad.join(' '))+(tries>=2?' '+fmt(q.ip||''):'')},alt:{l:'Bardağı boşalt',on:()=>{v={esp:0,su:0,sut:0,kop:0};draw();norm();}},main:{l:'Tekrar sun',on:sor}});}};
    const norm=()=>bar({alt:{l:'Boşalt',on:()=>{v={esp:0,su:0,sut:0,kop:0};draw();}},main:{l:'Müşteriye ver',on:sor}});norm();
    s._auto=()=>{for(const [k] of B)v[k]=(q.want[k]||[0])[0];draw();sor();};};show();};

/* ninja: my own simplified drawing of a machine laid out like the Ninja Luxe Café Pro (parts per its owner's guide).
   Fields: kol 0 none | 1 in the grinding cradle | 2 in the group head; lev 0..1 tamper lever; ogut 1 = grinding; akis 0..1 stream;
   dolu 0..1 cup; bardak 0 hides the cup; sut 1 = frothing; cur/rec grind numbers; msg text on the panel; hl 'part:label,part:label' */
const NJP={hazne:[-84,-236],su:[-8,-246],isitici:[74,-246],ogutme:[-128,-158],lever:[-140,-108],yuva:[-76,-96],grup:[22,-106],orta:[22,-150],grind:[-76,-150],guc:[-44,-150],sicaksu:[-14,-150],boy:[58,-150],suttip:[86,-150],froth:[114,-150],ekran:[-58,-182],surahi:[100,-66],cubuk:[100,-112],tepsi:[-40,-10]};
ACT.ninja=(x,a)=>{const st='#c9ced3',dk='#2b2e34',T=a.T||0;
  aR(x,-124,-232,252,232,12,'#8f979e');aR(x,-112,-112,232,92,4,'#5d646b');
  aR(x,-118,-262,66,50,8,'#d9e4ea');for(let i=0;i<22;i++)aE(x,i%2?'#5a3319':'#6e4322',-110+(i%8)*7.4,-222-((i/8)|0)*9,4.4,3.2);aR(x,-122,-266,74,7,3,dk);
  aR(x,-38,-258,60,26,5,'#bcdcec');aR(x,-42,-262,68,7,3,dk);aR(x,32,-240,92,9,3,st);for(let i=0;i<8;i++)aR(x,38+i*11,-242,4,9,1,dk);
  aR(x,-104,-204,236,78,8,dk);aR(x,-100,-200,228,40,5,'#15171b');
  aT(x,String(a.cur??9),-78,-176,17,'#ffe9b0');aT(x,String(a.rec??9),-42,-176,17,'#9fe0a8');aT(x,'şimdi',-78,-165,8,'#9aa0a6');aT(x,'önerilen',-42,-165,8,'#9aa0a6');if(a.msg&&(Math.sin(T*6)>-0.5))aT(x,a.msg,48,-176,14,'#ffb35c');
  for(const k of ['grind','guc','sicaksu','boy','suttip','froth']){const [X,Y]=NJP[k];aE(x,'#e8ebee',X,Y,8);aE(x,'#aab1b8',X,Y,5.5);}aE(x,'#e8ebee',22,-150,17);aE(x,'#aab1b8',22,-150,13);
  aE(x,'#6b737a',-128,-158,10,15);for(let i=0;i<5;i++)aL(x,'#3a3f45',1.4,[[-135,-168+i*5],[-121,-168+i*5]]);
  const L=(a.lev||0)*26;aL(x,'#3a3f45',9,[[-112,-104],[-146,-110+L]]);aR(x,-160,-118+L,24,12,6,dk);aR(x,-90,-126,28,14+L*0.5,2,'#a8afb6');
  aR(x,-108,-74,64,7,2,'#3a3f45');aR(x,-8,-128,60,16,4,st);aR(x,96,-126,6,70,3,st);
  aR(x,-120,-20,250,20,5,'#3a3f45');for(let i=0;i<20;i++)aR(x,-108+i*9,-18,4,5,1,'#8f979e');
  const kl=(X,Y)=>{aR(x,X-26,Y,52,20,4,st);aR(x,X-7,Y+16,14,42,6,dk);aE(x,dk,X,Y+58,9,6);};if(a.kol===1)kl(-76,-98);
  if(a.ogut)for(let i=0;i<8;i++){const u=(T*1.8+i/8)%1;aE(x,'#5a3319',-84+(i*5)%18,-116+u*18,2.2);}
  if(a.kol===2){if(a.akis>0){const k=a.akis;aP(x,'#8a4f20',[[14-k*2,-92],[30+k*2,-92],[24+k*3,-40],[20-k*3,-40]]);}aR(x,-4,-112,52,20,4,st);aL(x,dk,13,[[22,-92],[22,-66]]);aE(x,dk,22,-62,9,7);}
  if(a.bardak!==0){const d=Math.min(1,a.dolu||0);aP(x,'#fff',[[0,-50],[44,-50],[38,-20],[6,-20]]);if(d>0){aP(x,'#5a3218',[[5.5-4*d,-22-24*d],[38.5+4*d,-22-24*d],[38,-22],[6,-22]]);if(d>0.15)aR(x,3,-24-24*d,38,4,2,'#c98a45');}aL(x,'#fff',4,[[43,-42],[53,-38],[42,-28]]);}
  if(a.surahi!==0){aP(x,'#dfe4e8',[[70,-88],[126,-88],[132,-20],[64,-20]]);const h=34+(a.kopuk||0)*22;aP(x,'#fdf6e8',[[67,-20-h],[129,-20-h],[131,-22],[65,-22]]);if(a.kopuk)aR(x,68,-22-h,61,6,3,'#fff');aL(x,dk,7,[[132,-78],[148,-70],[146,-36],[133,-30]]);aL(x,'#7a828a',5,[[99,-126],[96,-34]]);if(a.sut)for(let i=0;i<6;i++){const u=(T*0.9+i/6)%1;aL(x,'#d9cdb8',2,[[76+i*8,-30-u*24],[82+i*8,-34-u*24]]);}}
  if(a.hl)String(a.hl).split(',').forEach(q=>{const [k,n]=q.split(':'),P=NJP[k];if(!P)return;const big=['hazne','su','isitici','yuva','surahi','orta'].includes(k)?24:15;x.strokeStyle='#ff9d2e';x.lineWidth=4;x.beginPath();x.arc(P[0],P[1],big+Math.sin(T*4)*1.5,0,7);x.stroke();
    if(n){x.font='800 15px Nunito,system-ui';const w=x.measureText(n).width+16,bx=Math.max(-230,Math.min(238-w,P[0]-w/2)),by=P[1]+big+5;aR(x,bx,by,w,24,6,'#1d1d22');aT(x,n,bx+w/2,by+17,15,'#fff');}});};
/* npanel: the control panel up close, English labels as printed on the machine. sec = lit style, hl = ringed button, cur, rec, str 1..3, msg */
ACT.npanel=(x,a)=>{const O=['ristretto','espresso','lungo','americano','cold-pressed'],K=['classic','rich','over ice','cold brew'],G='#8b9198',on='#ffe9b0';aR(x,-226,-96,452,192,16,'#2b2e34');aR(x,-216,-88,432,104,8,'#15171b');
  aT(x,String(a.cur??9),-184,-32,34,on);aT(x,String(a.rec??9),-126,-32,34,'#9fe0a8');aT(x,'grind size',-155,-68,12,G);aT(x,'current',-184,-14,11,G);aT(x,'recommended',-124,-14,11,G);
  O.forEach((o,i)=>aT(x,o,-26,-68+i*16,13,a.sec===o?on:G));K.forEach((o,i)=>aT(x,o,78,-68+i*16,13,a.sec===o?on:G));[0,1,2].forEach(i=>aE(x,i<(a.str||2)?on:'#4a4f56',-116+i*12,8,3.5));if(a.msg&&Math.sin((a.T||0)*6)>-0.5)aT(x,a.msg,78,4,17,'#ffb35c');
  const B={grind:[-184,46,'start\ngrind'],guc:[-116,46,'temp\nstrength'],sicaksu:[-54,46,'hot\nwater'],orta:[16,50,'start brew'],boy:[80,46,'size'],suttip:[136,46,'milk\ntype'],froth:[192,46,'start\nfroth']};
  aT(x,'froth',178,-68,12,G);['süt','ince','kalın','çok kalın','soğuk'].forEach((o,i)=>aT(x,o,178,-52+i*14,11,a.kop===i?on:G));
  for(const k in B){const [X,Y,n]=B[k],r=k==='orta'?26:15;aE(x,'#e8ebee',X,Y,r);aE(x,'#aab1b8',X,Y,r*0.75);aT(x,n,X,k==='orta'?92:74,11,'#d5d9dd');if(a.hl===k){x.strokeStyle='#ff9d2e';x.lineWidth=5;x.beginPath();x.arc(X,Y,r+7+Math.sin((a.T||0)*4)*1.5,0,7);x.stroke();}}};
/* cek: brew once, taste, change ONE thing. s.arac 'espresso'|'press'; s.kon = controls shown: g grind 1–25, str strength 1..3, t temperature 0..2, dk minutes.
   The brewing time of an espresso is never a control: the machine pours a fixed amount and the grind decides how long that takes. */
/*CEKCORE*/
function cekHes(s,v){const pr=s.arac==='press',d=v.g-s.iyi,tat=pr?-d*0.4+(v.dk-4)*0.9:-d*0.6+(v.t-1)*1.5+(s.kav==='koyu'?1.5:s.kav==='acik'?-1.5:0);
  const ml=pr?0:[72,45,36][v.str-1],sn=pr?v.dk*60:Math.round(28*Math.exp(-0.1*d)*Math.sqrt(ml/45));return {tat,ml,sn,guc:v.str-(s.guc||2)};}
function cekIyi(s,v){const r=cekHes(s,v);return Math.abs(r.tat)<=1&&r.guc===0;}
/*CEKCORE-END*/
R.cek=s=>{const pr=s.arac==='press',v=Object.assign({g:s.iyi,str:2,t:1,dk:4},s.start),K=s.kon,TN=['LO (düşük)','M (orta)','HI (yüksek)'];let tries=0,busy=false,log=[],anim=null,last=null;cancelAnimationFrame(raf);
  const inc=g=>g<=4?'çok ince':g<=10?'ince':g<=16?'orta':g<=20?'iri':'çok iri';
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="dofw anw"><canvas id="anc" width="480" height="290" role="img" aria-label="Kahve demleniyor"></canvas></div><div class="ceksn"><span id="ckm">Henüz tatmadın.</span></div><div id="ckb"></div>
   <div class="msl">${K.includes('g')?slider('ckg','Öğütme sayısı',1,25,1,v.g):''}${K.includes('dk')?slider('ckd','Bekleme',1,10,1,v.dk):''}</div>
   ${K.includes('str')?`<div class="cekr"><b>STRENGTH</b>${[1,2,3].map(i=>`<button class="cekc" data-k="str" data-v="${i}">${'●'.repeat(i)}<small>${['uzun','normal','kısa'][i-1]}</small></button>`).join('')}</div>`:''}
   ${K.includes('t')?`<div class="cekr"><b>Sıcaklık</b>${[0,1,2].map(i=>`<button class="cekc" data-k="t" data-v="${i}">${['LO','M','HI'][i]}<small>${['düşük','orta','yüksek'][i]}</small></button>`).join('')}</div>`:''}`;
  const lab=()=>{if($('ckg'))$('ckgv').textContent=`${v.g} · ${inc(v.g)}`;if($('ckd'))$('ckdv').textContent=v.dk+' dakika';stage.querySelectorAll('.cekc').forEach(b=>b.setAttribute('aria-pressed',v[b.dataset.k]===+b.dataset.v));};
  if($('ckg'))$('ckg').addEventListener('input',e=>{v.g=+e.target.value;lab();});if($('ckd'))$('ckd').addEventListener('input',e=>{v.dk=+e.target.value;lab();});stage.querySelectorAll('.cekc').forEach(b=>b.onclick=()=>{if(busy)return;v[b.dataset.k]=+b.dataset.v;lab();});lab();
  const bars=()=>{if(!last||s.kor&&!log.ok)return '';const row=(l,r,q)=>`<div class="cekb"><span>${l}</span><i><u style="left:${50+Math.max(-46,Math.min(46,q))}%"></u></i><span>${r}</span></div>`;return row('ekşi','acı',last.tat*10)+(K.includes('str')?row('sulu','ağır',last.guc*30):'');};
  const draw=u=>{const x=hi2('anc');if(!x)return;panelBg(x,480,290);x.save();if(pr){x.translate(240,235);ACT.fpres(x,{iri:v.g>16,dag:u<0.85,p:u<0.85?null:(u-0.85)/0.15*0.95,T:u*9,O:1});}else{const r=cekHes(s,v);x.translate(200,280);ACT.ninja(x,{kol:2,cur:v.g,rec:s.oner??'–',akis:u>0.06&&u<1?Math.min(1.6,28/r.sn):0,dolu:u*r.ml/72,surahi:0,T:u*9,O:1});}x.restore();
    const r=cekHes(s,v);if(u>0)aT(x,pr?Math.floor(u*v.dk)+' dk':Math.round(u*r.sn)+' sn',418,96,34,'#1d1d22');if(!pr&&u>0)aT(x,Math.round(u*r.ml)+' ml',418,132,20,'#6b645c');};draw(0);
  const say=r=>{const a=r.tat<-1?(r.tat<-3?'Çok ekşi, yüzünü buruşturuyor':'Ekşi'):r.tat>1?(r.tat>3?'Çok acı, ağzını kurutuyor':'Acı'):'Ekşi değil, acı değil: tatlı ve dengeli',g=r.guc<0?' Sulu, tadı uzakta.':r.guc>0?' Çok yoğun, ağır.':'';return a+'.'+g;};
  const neden=r=>pr?'':r.tat<-1&&r.sn<24?`Su ${r.sn} saniyede geçti: kahveye değmeden kaçtı.`:r.tat>1&&r.sn>34?`${r.sn} saniye sürdü: su kahvenin içinde fazla oyalandı.`:r.guc===0||!K.includes('str')?`Süre: ${r.sn} saniye.`:'';
  const son=()=>{busy=false;tries++;const r=cekHes(s,v),ok=cekIyi(s,v);last=r;log.ok=ok;log.push([v.g,r.tat]);$('ckm').innerHTML=`<b>${esc(say(r))}</b> ${esc(neden(r))}`;$('ckb').innerHTML=bars();
    if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:tries+(tries===1?'. denemede':' denemede')+' buldun',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;bar({fb:{ok:false,t:say(r),x:fmt((neden(r)+' ')+(tries>=2?(s.ip||''):'Bir şeyi değiştir, yeniden tat.'))},alt:tries>=4?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeniden demle',on:go}});};
  const go=()=>{if(busy)return;busy=true;bar({main:{l:'Demleniyor…',dis:true,on:()=>{}}});const t0=performance.now(),D=pr?2200:Math.max(1400,Math.min(4200,cekHes(s,v).sn*85)),lp=n=>{if(!$('ckm'))return;const u=Math.max(0,Math.min(1,(n-t0)/D));draw(u);if(u<1)raf=requestAnimationFrame(lp);else son();};raf=requestAnimationFrame(lp);};
  bar({main:{l:'Demle ve tat',on:go}});
  s._auto=()=>{cancelAnimationFrame(raf);Object.assign(v,s.sol);if($('ckg'))$('ckg').value=v.g;if($('ckd'))$('ckd').value=v.dk;lab();draw(1);son();};};
/* usta: work the machine. s.d [{z,b,hedef,a:{state changes shown while waiting},ok,yan:{part:text}}]; the learner taps the right part */
const NJN={hazne:'Çekirdek haznesi',su:'Su haznesi',isitici:'Fincan ısıtıcı',ogutme:'Öğütme düğmesi',lever:'Bastırma kolu',yuva:'Öğütme yuvası',grup:'Demleme başlığı',orta:'Orta düğme',grind:'START GRIND',guc:'STRENGTH',sicaksu:'HOT WATER',boy:'SIZE',suttip:'MILK TYPE',froth:'START FROTH',surahi:'Süt sürahisi',cubuk:'Buhar çubuğu',tepsi:'Damla tepsisi'};
R.usta=s=>{let i=0,yan=0,A={},wait=false,hl='';cancelAnimationFrame(raf);const X0=238,Y0=282,SC=1.02;
  stage.innerHTML=`<p class="kicker" id="usz"></p><h2>${esc(s.h)}</h2><div class="dofw anw"><canvas id="anc" width="480" height="290" role="img" aria-label="Makine: doğru parçaya dokun" style="cursor:pointer;touch-action:manipulation"></canvas></div><p class="ant" id="usb" style="min-height:0"></p><p class="note" id="usn" aria-live="polite"></p>`;
  const lp=n=>{if(!$('usb'))return;raf=requestAnimationFrame(lp);const x=hi2('anc');panelBg(x,480,290);x.save();x.translate(X0,Y0);x.scale(SC,SC);ACT.ninja(x,{...A,T:n/1000,O:1,hl});x.restore();};
  const show=()=>{const d=s.d[i];Object.assign(A,d.a||{});hl='';wait=false;$('usz').textContent=`Adım ${i+1} / ${s.d.length}`;$('usb').innerHTML=fmt(d.b);$('usn').textContent='Makinenin doğru yerine dokun.';bar({main:{l:'Makineye dokun',dis:true,on:()=>{}}});};
  const tap=k=>{if(wait)return;const d=s.d[i];if(k!==d.hedef){yan++;hl=k;$('usn').innerHTML=`<b>${NJN[k]}.</b> `+fmt((d.yan||{})[k]||'Şu an gereken bu değil.')+(yan>2?` Aradığın: <b>${NJN[d.hedef]}</b>.`:'');buzz();return;}
    wait=true;yan=0;hl=k;Object.assign(A,d.son||{});$('usn').innerHTML='';const last=i===s.d.length-1;ding(1);if(last){cur.tot++;cur.ok++;cur.done++;cur.xp+=20;upd();}
    bar({fb:{ok:true,t:NJN[k],x:fmt(d.ok)+(last&&s.ex?'<br><br>'+fmt(s.ex):'')},main:{l:last?'Devam':'Sonra?',on:last?next:()=>{i++;show();}}});};
  $('anc').onclick=e=>{const r=e.currentTarget.getBoundingClientRect(),x=((e.clientX-r.left)/r.width*480-X0)/SC,y=((e.clientY-r.top)/r.height*290-Y0)/SC;let b=null,m=36;for(const k in NJP){if((k==='yuva'||k==='grup')&&0)continue;const q=Math.hypot(NJP[k][0]-x,NJP[k][1]-y);if(q<m){m=q;b=k;}}if(b)tap(b);};
  s._auto=()=>{while(i<s.d.length-1){tap(s.d[i].hedef);i++;show();}tap(s.d[i].hedef);};s._tap=tap;show();raf=requestAnimationFrame(lp);};
