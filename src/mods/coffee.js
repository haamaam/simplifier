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
  g+=lab(X(20),Y((b[2]+b[3])/2)+4,'iyi kahve');const ax=(x,y,s,al)=>`<text x="${x}" y="${y}" font-size="13" font-weight="800" text-anchor="${al}" fill="currentColor" opacity=".8">${s}</text>`;
  g+=ax(32,187,'ekşi','start')+ax(308,187,'acı','end')+`<text font-size="13" font-weight="800" fill="currentColor" opacity=".8" text-anchor="end" transform="translate(22 22) rotate(-90)">ağır</text><text font-size="13" font-weight="800" fill="currentColor" opacity=".8" text-anchor="start" transform="translate(22 168) rotate(-90)">sulu</text>`;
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
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div id="cc"></div><div class="ctaste"><div id="cu"></div><p id="ct"></p></div><div class="gsum" id="cs"></div><div class="msl">${SL.filter(q=>!L.includes(q[0])).map(([k,l,a,b,stp])=>slider('c'+k,l,a,b,stp,st[k])).join('')}</div>${L.length?`<p class="note">Aynı kalıyor: ${SL.filter(q=>L.includes(q[0])).map(q=>q[1].toLocaleLowerCase('tr')+' <b>'+q[5](st[q[0]])+'</b>').join(', ')}</p>`:''}`;
  const get=()=>{const v={};SL.forEach(([k,,,,,f])=>{if(L.includes(k)){v[k]=st[k];return;}v[k]=+$('c'+k).value;$('c'+k+'v').textContent=f(v[k]);});if(!esp)v.temp=v.temp??93;return Object.assign({},st,v);};
  let tasted=false,reveal=false;const BL=s.blind;
  const draw=()=>{const v=get(),r=esp?espCalc(v):brewCalc(m,v);
    if(!BL||reveal)$('cc').innerHTML=chart(r.ey,r.tds,m,trail);else $('cc').innerHTML='';
    if(!BL||tasted){$('cu').innerHTML=cupSvg(r.tds,m);$('ct').innerHTML=BL&&!reveal?taste(r.ey,r.tds,COF[m].box).replace(/^<b>[^<]*<\/b>: (.)/,(x,c)=>'<b>Tadı</b>: '+c):taste(r.ey,r.tds,COF[m].box);}else{$('cu').innerHTML=cupSvg(1.2,'v60').replace(/fill="rgb[^"]*"/,'fill="#d9cfc4"');$('ct').innerHTML='<b>Henüz tatmadın.</b> Ayarla, demle, tadına bak.';}
    $('cs').innerHTML=`<span>Oran <b>1 g kahveye ${fmtN(Math.round((esp?v.yield:v.water)/v.dose*10)/10)} g ${esp?'espresso':'su'}</b></span><span>${esp?'Akış süresi':'Süre'} <b>${esp?Math.round(r.t)+' sn':fmtN(Math.round(r.t*10)/10)+' dk'}</b></span>`;return {v,r};};
  SL.filter(q=>!L.includes(q[0])).forEach(([k])=>$('c'+k).addEventListener('input',()=>{tasted=false;draw();}));draw();
  const check=()=>{tries++;tasted=true;const {r}=draw(),b=COF[m].box;trail.push([r.ey,r.tds]);draw();const bad=[];
    if(BL&&tries<3){if(r.ey<b[0])bad.push('Ekşi, tuzumsu, kısa bir bitiş.');else if(r.ey>b[1])bad.push('Acı, ağızda kuruluk bırakıyor.');if(r.tds<b[2])bad.push('Sulu, ince.');else if(r.tds>b[3])bad.push('Ağır, çok yoğun.');}else{
    const adv=(h,o)=>{const k=o.filter(([q])=>!L.includes(q)&&SL.some(x=>x[0]===q)).map(x=>x[1]);return h+(k.length?': '+k.join(' ya da ')+'.':'.');};
    if(r.ey<b[0])bad.push(adv('Az demlenmiş (ekşi)',[['grind','daha ince öğüt'],['temp','daha sıcak su kullan'],['time','daha uzun beklet'],['yield','biraz daha akıt']]));else if(r.ey>b[1])bad.push(adv('Fazla demlenmiş (acı)',[['grind','daha iri öğüt'],['temp','suyu biraz soğut'],['time','süreyi kısalt'],['yield','biraz daha az akıt']]));
    if(r.tds<b[2])bad.push(adv('Sulu',esp?[['dose','daha çok kahve koy'],['yield','daha az akıt']]:[['dose','daha çok kahve koy'],['water','daha az su kullan']]));else if(r.tds>b[3])bad.push(adv('Fazla yoğun',esp?[['yield','daha çok akıt'],['dose','daha az kahve koy']]:[['water','daha çok su kullan'],['dose','daha az kahve koy']]));}
    if(esp&&(r.t<24||r.t>32))bad.push(`${Math.round(r.t)} saniyede aktı; 24–32 olmalı.`);
    if(!bad.length){reveal=true;draw();if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:'Kupa tamam',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:BL&&tries<3?'Tadı':'Tadına bak',x:esc(bad.join(' '))+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeniden demle',on:check}});};
  bar({main:{l:esp?'Espresso çek ve tat':'Demle ve tat',on:check}});}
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
ACT.fpres=(x,a)=>{const H=150,p=a.p||0,my=-H-6+p*(H-26);aR(x,-46,-H+14,92,H-14,4,'#7a4a26');const n=a.iri?26:80,r=a.iri?5:2;for(let i=0;i<n;i++){const X=-42+(i*37)%84,y0=-6-((i*53)%(p>0.9?20:(a.dag?120:22)));aE(x,'#33190b',X,Math.max(y0,p>0.05?my+8:-999),r);}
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
/* tatmap: the brewing chart. e extraction 10..26, d strength 0.8..1.8 (null hides the point), kutu 1 = shows the good zone, yat/dik 1 = axis names */
ACT.tatmap=(x,a)=>{const w=300,h=180,X=e=>-w/2+(e-10)/16*w,Y=d=>h/2-(d-0.8)*h;aR(x,-w/2,-h/2,w,h,6,'#fffdf8');x.strokeStyle='#cbbfae';x.lineWidth=2;x.stroke();if(a.kutu){aR(x,X(18),Y(1.45),X(22)-X(18),Y(1.15)-Y(1.45),4,'#bfe0c0');x.strokeStyle='#2f9a3a';x.stroke();aT(x,'iyi kahve',X(20),Y(1.52),13,'#2f7d43');}
  if(a.yat){aT(x,'ekşi',X(12.4),h/2+20,16,'#b5483a');aT(x,'dengeli',X(20),h/2+20,16,'#2f7d43');aT(x,'acı',X(24.8),h/2+20,16,'#6a3d1e');}
  if(a.dik){aT(x,'ağır',-w/2-28,-h/2+20,16,'#6a3d1e');aT(x,'sulu',-w/2-28,h/2-8,16,'#5b86a3');}
  if(a.e){aE(x,'#fff',X(a.e),Y(a.d),12);aE(x,a.e>=18&&a.e<=22&&a.d>=1.15&&a.d<=1.45?'#2f9a3a':'#c9581a',X(a.e),Y(a.d),9);if(a.ad)aT(x,a.ad,X(a.e),Y(a.d)-18,14);}};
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
