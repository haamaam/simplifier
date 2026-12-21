/* ── coffee ────────────────────────────────────────────────────────────────
     brew      method v60 | press: dose, water, grind (1 powder … 10 coarse), °C, (press: minutes);
               extraction EY = 28 % · (1 − e^(−k·t)), k from grind and temperature; strength TDS from
               dose, EY and the water left in the grounds; goal: inside the brewing box (+ s.lock)
     espresso  grind (fine steps), dose, yield → shot time, EY, TDS; goal: box + 24–32 s
     cezve     heat slider; foam rises in real time, take it off before it boils over         */
const COF={v60:{c:2.88,box:[18,22,1.15,1.45],ty:[0.8,1.8]},press:{c:3.4,box:[18,22,1.15,1.45],ty:[0.8,1.8]},esp:{box:[18,22,8,12],ty:[5,15]}};
const gp=g=>1/Math.pow(g,1.2);
function brewCalc(m,v){let t=v.time;if(m==='v60')t=3*Math.pow(5/v.grind,0.8);const k=COF[m].c*gp(v.grind)*Math.pow(2,(v.temp-93)/25),ey=28*(1-Math.exp(-k*t)),bev=v.water-2*v.dose,tds=v.dose*ey/bev;return {ey,tds,t,bev};}
function espCalc(v){const t=27*Math.pow(2.5/v.grind,1.5)*(v.yield/(v.dose*2)),k=0.0804*Math.sqrt(gp(v.grind)),ey=28*(1-Math.exp(-k*t)),tds=v.dose*ey/v.yield;return {ey,tds,t};}
function taste(ey,tds,box){const u=ey<box[0],o=ey>box[1],w=tds<box[2],s=tds>box[3];
  const e=u?'ekşi, tuzlu, yavan bitiş':o?'acı, kuru, burukluk bırakan':'dengeli, tatlı, temiz bitiş';const st=w?'sulu, ince gövde':s?'ağır, yoğun':'dolgun ama yormuyor';return `<b>${u?'Az demlenmiş':o?'Fazla demlenmiş':'Demlenme iyi'}</b>: ${e}. Gövde ${st}.`;}
function chart(ey,tds,m,trail){const b=COF[m].box,[y0,y1]=COF[m].ty,X=x=>30+(x-10)/(26-10)*280,Y=y=>170-(y-y0)/(y1-y0)*150;
  const lab=(x,y,t)=>`<text x="${x}" y="${y}" font-size="10" text-anchor="middle" fill="currentColor" opacity=".55">${t}</text>`;
  let g=`<svg viewBox="0 0 320 196" class="cchart"><rect x="30" y="20" width="280" height="150" fill="var(--card)" stroke="var(--line)"/>`;
  g+=`<rect x="${X(b[0])}" y="${Y(b[3])}" width="${X(b[1])-X(b[0])}" height="${Y(b[2])-Y(b[3])}" fill="rgba(47,154,58,.16)" stroke="#2f9a3a" stroke-dasharray="4 3"/>`;
  g+=lab(X(14),Y(y1)+12,'güçlü, ekşi')+lab(X(20),Y(y1)+12,'güçlü')+lab(X(24.2),Y(y1)+12,'güçlü, acı')+lab(X(14),Y(y0)-6,'sulu, ekşi')+lab(X(20),Y(y0)-6,'sulu')+lab(X(24.2),Y(y0)-6,'sulu, acı')+lab(X(14),Y((b[2]+b[3])/2)+3,'ekşi')+lab(X(24.2),Y((b[2]+b[3])/2)+3,'acı')+lab(X(20),Y((b[2]+b[3])/2)+3,'ideal');
    g+=`<text x="170" y="194" font-size="10" text-anchor="middle" fill="currentColor" opacity=".8">Az demlendi ← → Çok demlendi</text><text x="10" y="100" font-size="10" fill="currentColor" opacity=".8" transform="rotate(-90 8 100)" text-anchor="middle">Sulu ← → Koyu</text>`;
  if(trail)g+=trail.map(([a,c])=>`<circle cx="${X(Math.max(10,Math.min(26,a)))}" cy="${Y(Math.max(y0,Math.min(y1,c)))}" r="3" fill="#8a6a4a" opacity=".35"/>`).join('');
  const inb=ey>=b[0]&&ey<=b[1]&&tds>=b[2]&&tds<=b[3];
  return g+`<circle cx="${X(Math.max(10,Math.min(26,ey)))}" cy="${Y(Math.max(y0,Math.min(y1,tds)))}" r="7" fill="${inb?'#2f9a3a':'#c9581a'}" stroke="#fff" stroke-width="2"/></svg>`;}
const cupSvg=(tds,m)=>{const k=Math.max(0,Math.min(1,(tds-(m==='esp'?5:0.8))/(m==='esp'?10:1.0))),c=`rgb(${Math.round(150-110*k)},${Math.round(95-75*k)},${Math.round(50-40*k)})`;
  return `<svg viewBox="0 0 90 70" class="cup"><path d="M14 18 L76 18 L70 60 Q45 68 20 60Z" fill="#fff" stroke="#cbb"/><ellipse cx="45" cy="20" rx="29" ry="5" fill="${c}"/>${m==='esp'?`<ellipse cx="45" cy="20" rx="22" ry="3.5" fill="rgba(210,150,90,.75)"/>`:''}<path d="M76 26 q12 2 8 14 q-3 8 -11 8" fill="none" stroke="#cbb" stroke-width="3"/></svg>`;};
const GRL=g=>g<=1.5?'un gibi toz':g<=3?'pudra şekeri gibi':g<=4.5?'ince tuz gibi':g<=6?'kum gibi':g<=7.5?'iri kum gibi':'kaba tuz gibi';
let CSID=0;
function brewUI(s,esp){const m=esp?'esp':s.method||'v60',L=s.lock||[],st=Object.assign(esp?{grind:3.2,dose:18,yield:36}:{dose:15,water:250,grind:5,temp:93,time:4},s.start);let tries=0;const trail=[];
  const SL=esp?[['grind','Öğütme',1,6,0.1,v=>fmtN(v)+' · '+GRL(v)],['dose','Kahve',14,22,0.5,v=>fmtN(v)+' g'],['yield','Fincandaki espresso',20,60,1,v=>v+' g']]
    :[['dose','Kahve',8,60,1,v=>v+' g'],['water','Su',150,m==='press'?1000:500,10,v=>v+' g'],['grind','Öğütme',1,10,0.5,v=>fmtN(v)+' · '+GRL(v)],['temp','Su sıcaklığı',80,100,1,v=>v+' °C']].concat(m==='press'?[['time','Demleme süresi',1,10,0.5,v=>fmtN(v)+' dk']]:[]);
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div id="cc"></div><div class="ctaste"><div id="cu"></div><p id="ct"></p></div><div class="gsum" id="cs"></div><div class="msl">${SL.map(([k,l,a,b,stp])=>slider('c'+k,l,a,b,stp,st[k])).join('')}</div>`;
  SL.forEach(([k])=>{if(L.includes(k))$('c'+k).disabled=true;});
  const get=()=>{const v={};SL.forEach(([k,,,,,f])=>{v[k]=+$('c'+k).value;$('c'+k+'v').textContent=f(v[k]);});if(!esp)v.temp=v.temp??93;return Object.assign({},st,v);};
  let tasted=false,reveal=false;const BL=s.blind;
  const draw=()=>{const v=get(),r=esp?espCalc(v):brewCalc(m,v);
    if(!BL||reveal)$('cc').innerHTML=chart(r.ey,r.tds,m,trail);else $('cc').innerHTML='';
    if(!BL||tasted){$('cu').innerHTML=cupSvg(r.tds,m);$('ct').innerHTML=BL&&!reveal?taste(r.ey,r.tds,COF[m].box).replace(/^<b>[^<]*<\/b>: (.)/,(x,c)=>'<b>Tadı</b>: '+c):taste(r.ey,r.tds,COF[m].box);}else{$('cu').innerHTML=cupSvg(1.2,'v60').replace(/fill="rgb[^"]*"/,'fill="#d9cfc4"');$('ct').innerHTML='<b>Henüz tatmadın.</b> Ayarla, demle, tadına bak.';}
    $('cs').innerHTML=`<span>Oran <b>1 g kahveye ${fmtN(Math.round((esp?v.yield:v.water)/v.dose*10)/10)} g ${esp?'espresso':'su'}</b></span><span>${esp?'Shot süresi':'Süre'} <b>${esp?Math.round(r.t)+' sn':fmtN(Math.round(r.t*10)/10)+' dk'}</b></span>${BL&&!reveal?'':`<span>Demlenme <b>%${fmtN(Math.round(r.ey*10)/10)}</b> <small>(ideal 18–22)</small></span>`}`;return {v,r};};
  SL.forEach(([k])=>$('c'+k).addEventListener('input',()=>{tasted=false;draw();}));draw();
  const check=()=>{tries++;tasted=true;const {r}=draw(),b=COF[m].box;trail.push([r.ey,r.tds]);draw();const bad=[];
    if(BL&&tries<3){if(r.ey<b[0])bad.push('Ekşi, tuzumsu, kısa bir bitiş.');else if(r.ey>b[1])bad.push('Acı, ağızda kuruluk bırakıyor.');if(r.tds<b[2])bad.push('Sulu, ince.');else if(r.tds>b[3])bad.push('Ağır, çok yoğun.');}else{
    const adv=(h,o)=>{const k=o.filter(([q])=>!L.includes(q)&&SL.some(x=>x[0]===q)).map(x=>x[1]);return h+(k.length?': '+k.join(' ya da ')+'.':'.');};
    if(r.ey<b[0])bad.push(adv('Az demlenmiş (ekşi)',[['grind','daha ince öğüt'],['temp','daha sıcak su kullan'],['time','daha uzun beklet'],['yield','biraz daha akıt']]));else if(r.ey>b[1])bad.push(adv('Fazla demlenmiş (acı)',[['grind','daha iri öğüt'],['temp','suyu biraz soğut'],['time','süreyi kısalt'],['yield','biraz daha az akıt']]));
    if(r.tds<b[2])bad.push(adv('Sulu',esp?[['dose','daha çok kahve koy'],['yield','daha az akıt']]:[['dose','daha çok kahve koy'],['water','daha az su kullan']]));else if(r.tds>b[3])bad.push(adv('Fazla yoğun',esp?[['yield','daha çok akıt'],['dose','daha az kahve koy']]:[['water','daha çok su kullan'],['dose','daha az kahve koy']]));}
    if(esp&&(r.t<24||r.t>32))bad.push(`Shot ${Math.round(r.t)} sn; 24–32 sn olmalı.`);
    if(!bad.length){reveal=true;draw();if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:'Kupa tamam',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:BL&&tries<3?'Tadı':'Tadına bak',x:esc(bad.join(' '))+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeniden demle',on:check}});};
  bar({main:{l:esp?'Shot çek':'Demle ve tat',on:check}});}
W.brewmap={html:()=>{const P=[[15,1.21,'Ekşi'],[20,1.21,'Dengeli'],[24.5,1.21,'Acı']];const b=COF.v60.box;let svg=chart(20,1.3,'v60');svg=svg.replace(/<circle[^>]*r="7"[^>]*\/>/,'');
  const X=x=>30+(x-10)/(26-10)*280,Y=y=>170-(y-0.8)/(1.0)*150;
  svg=svg.replace('</svg>',P.map(([e,d,l],i)=>`<circle cx="${X(e)}" cy="${Y(d)}" r="7" fill="${i===1?'#2f9a3a':'#c9581a'}" stroke="#fff" stroke-width="2"/>`).join('')+'</svg>');
  return `<div class="cmap">${svg}<div class="cmapc">${P.map(([e,d,l])=>`<div>${cupSvg(d,'v60')}<b>${l}</b><small>${e<18?'su erken ayrıldı':e>22?'su fazla çekti':'tatlı, temiz'}</small></div>`).join('')}</div></div>`;},bind:()=>{}};
Object.assign(R,{
 brew(s){brewUI(s,false);},
 espresso(s){brewUI(s,true);},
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
