/* ── darbuka ───────────────────────────────────────────────────────────────
     darb  a rhythm s.p over slots: D düm (centre), T tek (rim), k ka (rim, other hand, soft), . rest.
           s.sub slots per beat (2 = eighths, 4 = sixteenths), s.bpm.
           s.mode 'play': one bar of count-in clicks, then s.n bars (3) where you play on the two pads
             (Düm / Tek; k is played on Tek). Hits within ±DRWIN s of the right note count.
             Pass when at least s.need (0.7) of the notes are right. s.guide plays the rhythm softly too.
           'listen': hear and watch it; with s.o / s.a it becomes a question (which rhythm is this?).
           'build': tap the slots to cycle . → D → T → k until they match s.p (listen first).
     bot: s._skip() for play/listen, s._set(s.p) for build.                                 */
/*DRCORE*/
const DRWIN=0.12;
function drNotes(p,sub,bpm,t0,bars){const step=60/bpm/sub,out=[];for(let b=0;b<bars;b++)[...p].forEach((ch,i)=>{if(ch!=='.')out.push({t:t0+(b*p.length+i)*step,k:ch==='D'?'D':'T',i});});return out;}
function drGrade(notes,hits){const used=new Set();let ok=0;const res=notes.map(n=>{let best=-1,bd=DRWIN;hits.forEach((h,j)=>{if(used.has(j)||h.k!==n.k)return;const d=Math.abs(h.t-n.t);if(d<=bd){bd=d;best=j;}});if(best>=0){used.add(best);ok++;return{ok:1,d:hits[best].t-n.t};}return{ok:0};});
  return{ok,n:notes.length,extra:hits.length-used.size,res};}
/*DRCORE-END*/
let DRSID=0;
const drDum=(t,d,v)=>{osc(t,'sine',140,58,v||1,0.38,d);nz(t,200,0.15*(v||1),0.05,d);};
const drTek=(t,d,v)=>{nz(t,2600,0.55*(v||1),0.07,d);osc(t,'triangle',1100,700,0.25*(v||1),0.05,d);};
const drSnd=(ch,t,d,v)=>ch==='D'?drDum(t,d,v):ch==='T'?drTek(t,d,v):ch==='k'?drTek(t,d,(v||1)*0.55):null;
let DRG=null;/* s.grp like "2223": group sizes in slots; marks group starts instead of every beat */
const drGS=(n,sub)=>{if(!DRG)return null;const S=new Set();let k=0;for(const g of String(DRG)){S.add(k);k+=+g;}return S;};
const drRow=(p,sub,id)=>{const G=drGS(p.length,sub),B=i=>G?G.has(i):i%sub===0;let c=0;return`<div class="drrow" id="${id||'drrow'}" style="--n:${p.length}">${[...p].map((ch,i)=>`<span class="drs${B(i)?' drb1':''}${ch==='.'?' rest':''}" data-i="${i}">${ch==='.'?'·':ch==='D'?'Düm':ch==='T'?'Tek':'Ka'}</span>`).join('')}</div><div class="drcnt" style="--n:${p.length}">${[...p].map((_,i)=>`<span>${B(i)?++c:''}</span>`).join('')}</div>`;};
R.darb=function(s){DRG=s.grp||null;const id=++DRSID,mode=s.mode||'play',sub=s.sub||2,p=s.p,bpm=s.bpm||80,step=60/bpm/sub;
  const lit=(row,i)=>{const r=$(row);if(!r)return;r.querySelectorAll('.drs').forEach((e,k)=>e.classList.toggle('on',k===i));};
  const schedule=(pat,bars,t0,d,v,row)=>{const ts=[];for(let b=0;b<bars;b++)[...pat].forEach((ch,i)=>{const t=t0+(b*pat.length+i)*step;drSnd(ch,t,d,v);ts.push([t,i]);});return ts;};
  const animate=(ts,row,done)=>{const go=()=>{if(DRSID!==id)return;const now=ac.currentTime;let i=-1;for(const [t,k] of ts)if(t<=now)i=k;lit(row,ts.length&&now<ts[ts.length-1][0]+step?i:-1);if(now<ts[ts.length-1][0]+step)requestAnimationFrame(go);else if(done)done();};requestAnimationFrame(go);};
  const listenBtn=`<button class="drl" id="drl">▶ Dinle</button>`;
  const hear=(pat,row,bars)=>{if(!A())return;const d=newBus(),t0=ac.currentTime+0.15;animate(schedule(pat,bars||2,t0,d,1,row),row);};
  if(mode==='listen'&&s.o){const {o,a}=shuf(s);choice(o,a,s.ex,`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}${listenBtn}<p class="hfcue">${s.bpm} BPM, iki ölçü.</p>`,()=>{$('drl').onclick=()=>{if(!A())return;const d=newBus();schedule(p,2,ac.currentTime+0.15,d,1);};});return;}
  if(mode==='listen'){stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}${drRow(p,sub)}${listenBtn}<p class="hfcue" id="drm"></p>`;let heard=false;
    $('drl').onclick=()=>{hear(p,'drrow',2);if(!heard){heard=true;$('main').disabled=false;}};s._skip=()=>{heard=true;$('main').disabled=false;$('main').click();};
    bar({main:{l:'Devam',dis:true,on:()=>{cur.done++;next();}}});return;}
  if(mode==='build'){let q=[...(s.ilk||'.'.repeat(p.length))],tries=0,won=false;const cyc={'.':'D',D:'T',T:'k',k:'.'};const allowK=p.includes('k');
    stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div id="drb"></div>${listenBtn}<button class="drl alt" id="drme">▶ Benimkini çal</button><p class="hfcue" id="drm">Kutulara dokun: boş → Düm → Tek${allowK?' → ka':''} → boş.</p>`;
    const draw=()=>{$('drb').innerHTML=drRow(q.join(''),sub,'drbr');$('drbr').querySelectorAll('.drs').forEach(e=>{e.classList.add('tap');e.onclick=()=>{if(won)return;const i=+e.dataset.i;let n=cyc[q[i]];if(n==='k'&&!allowK)n='.';q[i]=n;draw();};});};
    $('drl').onclick=()=>{if(!A())return;const d=newBus();schedule(p,2,ac.currentTime+0.15,d,1);};$('drme').onclick=()=>hear(q.join(''),'drbr',2);
    const chk=()=>{if(won)return;tries++;const ok=q.join('')===p;
      if(ok){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(tries===1);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
      else{if(tries===1)cur.tot++;cur.combo=0;buzz();const wrong=[...p].filter((c,i)=>c!==q[i]).length;bar({fb:{ok:false,t:`${wrong} kutu farklı`,x:'Dinle ve vuruşları say. İpucu: ilk vuruş hep Düm.'},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Düzelt',on:()=>bar({main:{l:'Kontrol et',on:chk}})}});}};
    s._set=x=>{q=[...x];draw();};draw();bar({main:{l:'Kontrol et',on:chk}});return;}
  /* play along */
  const N=s.n||3,need=s.need||0.7;let hits=[],notes=[],t0=0,run=false,tries=0;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}${drRow(p,sub)}<div class="ml"><span id="drm">${bpm} BPM · ${N} ölçü</span></div>
    <div class="drpads"><button class="drpad dum" id="drD">Düm<small>orta</small></button><button class="drpad tek" id="drT">Tek<small>kenar</small></button></div><div id="drres"></div>`;
  const hitPad=k=>{const e=$('dr'+k);e.classList.remove('fl');void e.offsetWidth;e.classList.add('fl');if(!A())return;drSnd(k,ac.currentTime,ac.destination,0.9);if(run)hits.push({t:ac.currentTime,k});};
  ['D','T'].forEach(k=>$('dr'+k).addEventListener('pointerdown',e=>{e.preventDefault();hitPad(k);}));
  const start=()=>{if(!A()){$('drm').textContent='Bu cihazda ses çalışmıyor.';return;}const d=newBus();hits=[];run=true;$('drres').innerHTML='';
    const beat=60/bpm,c0=ac.currentTime+0.2;for(let i=0;i<4;i++)click(c0+i*beat,i===0,d);t0=c0+4*beat;
    for(let b=0;b<N;b++)for(let i=0;i<p.length/sub;i++)click(t0+(b*p.length+i*sub)*step,i===0,d,true);
    if(s.guide)schedule(p,N,t0,d,0.35);
    notes=drNotes(p,sub,bpm,t0,N);s._notes=notes;s._now=()=>ac.currentTime;const ts=[];for(let b=0;b<N;b++)for(let i=0;i<p.length;i++)ts.push([t0+(b*p.length+i)*step,i]);
    const cnt=()=>{if(DRSID!==id)return;const now=ac.currentTime;if(now<t0){$('drm').textContent=String(4-Math.floor((t0-now)/beat));requestAnimationFrame(cnt);}else{$('drm').textContent='Çal!';animate(ts,'drrow',fin);}};requestAnimationFrame(cnt);
    bar({main:{l:'Çalıyor…',dis:true,on:()=>{}}});};
  const fin=()=>{run=false;const g=drGrade(notes,hits),r=g.ok/g.n;tries++;
    $('drres').innerHTML=`<div class="drgr" style="--n:${p.length}">${[...Array(N)].map((_,b)=>[...p].map((ch,i)=>{if(ch==='.')return'<i></i>';const k=notes.findIndex(n=>n.i===i&&Math.abs(n.t-(t0+(b*p.length+i)*step))<1e-6);return`<i class="${g.res[k].ok?'ok':'no'}"></i>`;}).join('')).join('')}</div>`;
    const avg=g.res.filter(x=>x.ok).map(x=>x.d);const lean=avg.length?avg.reduce((a,b)=>a+b,0)/avg.length:0;
    const tip=lean>0.04?' Biraz geç kalıyorsun: tıka yaslan.':lean<-0.04?' Biraz acele ediyorsun.':'';
    if(r>=need){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t:`${g.ok}/${g.n} vuruş yerinde`,x:fmt(s.ex||'')+tip},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;cur.combo=0;bar({fb:{ok:false,t:`${g.ok}/${g.n} vuruş yerinde`,x:`En az %${Math.round(need*100)} gerekiyor.${tip}${g.extra>2?' Fazladan vuruşların var: boş kutularda dur.':''}`},alt:tries>=2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar',on:start}});}};
  s._skip=()=>{cur.tot++;cur.ok++;cur.done++;hit(true);upd();bar({fb:{ok:true,t:'Tamam',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  bar({main:{l:'Başlat',on:start},alt:{l:'Önce dinle',on:()=>hear(p,'drrow',2)}});};

HERO.darbuka={html:()=>`<div class="hdr"><span class="d">Düm</span><span class="t">Tek</span><span class="t">Tek</span><span class="d">Düm</span><span class="t">Tek</span></div>`,bind:()=>{}};
/* info-card figure: rhythm rows s.rows [{n,p}] (or one s.p) with listen buttons; s.sub, s.bpm */
W.drfig={top:true,html:s=>(DRG=s.grp||null,'')+`<div class="drfig wdrag">${(s.rows||[{p:s.p}]).map((r,i)=>`${r.n?`<b class="drfn">${esc(r.n)}</b>`:''}${drRow(r.p,s.sub||2,'drf'+i)}<button class="drl" data-i="${i}">▶ Dinle</button>`).join('')}</div>`,
  bind:s=>{const step=60/(s.bpm||80)/(s.sub||2),R=s.rows||[{p:s.p}];stage.querySelectorAll('.drfig .drl').forEach(b=>b.onclick=()=>{if(!A())return;const p=R[+b.dataset.i].p,d=newBus(),t0=ac.currentTime+0.15;for(let k=0;k<2;k++)[...p].forEach((ch,i)=>drSnd(ch,t0+(k*p.length+i)*step,d,1));});}};
