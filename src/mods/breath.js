/* ── breathing ─────────────────────────────────────────────────────────────
     pace  a circle grows on the in-breath, waits on holds, shrinks on the out-breath.
           s.seq [[phase, sec], …] with phase in|hold|out (two 'in' in a row = a top-up sniff);
           s.n rounds. s.mode 'follow' (just do it) | 'sync': hold the button down while
           breathing in, let go while breathing out; pass when the match ≥ s.need (0–1).
     rate  tap on every out-breath for s.sec seconds → breaths per minute (stored the first
           time; s.cmp shows the change).
     reso  breathing rate slider; the heart-rate wave that rides on the breath grows biggest
           near 6 breaths a minute; pass when the swing ≥ s.min beats.
     bot: s._skip() finishes a timed step as if done perfectly; reso: s._ans = a good rate.  */
let BRSID=0;const BRKEY='simplifier-br-rate';
const BRL={in:'Nefes al',hold:'Tut',out:'Ver'};
R.pace=function(s){const id=++BRSID,seq=s.seq,n=s.n||4,sync=s.mode==='sync',cyc=seq.reduce((a,x)=>a+x[1],0);let tries=0;
  const plan=seq.map(([p,t])=>(p==='hold'?'tut ':p==='in'?'al ':'ver ')+String(t).replace('.',',')).join(' · ');
  const run=()=>{let raf=0,t0=0,down=false,good=0,all=0,done=false;tries++;
    stage.innerHTML=`<h2>${esc(s.h||'Nefes')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="brw"><svg viewBox="0 0 200 200" class="brc"><circle cx="100" cy="100" r="92" class="brg"/><circle cx="100" cy="100" r="40" id="brc" class="brf"/><text x="100" y="98" id="brl" class="brl">Hazır</text><text x="100" y="122" id="brt" class="brt"></text></svg><p class="brpl">${plan} sn</p>
      <div class="brm"><span id="brn">Tur 0 / ${n}</span>${sync?`<span id="brs">Uyum —</span>`:''}</div>${sync?`<button class="brb" id="brb">Nefes alırken basılı tut</button>`:''}</div>`;
    const fin=sc=>{if(done)return;done=true;cancelAnimationFrame(raf);s._skip=null;const ok=!sync||sc>=s.need;
      $('brl').textContent=sync?'%'+Math.round(sc*100):'Bitti';$('brt').textContent=sync?'uyum':'';
      if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:sync?'Ritmi tuttun':'Güzel',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
      if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:`Uyum %${Math.round(sc*100)}`,x:`En az %${Math.round(s.need*100)} gerekiyor. Daire büyürken basılı tut, küçülürken bırak; acele etme.`},alt:tries>=2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Bir daha',on:run}});};
    s._skip=()=>fin(1);
    if(sync){const b=$('brb'),dn=e=>{e.preventDefault();down=true;b.classList.add('on');},up=()=>{down=false;b.classList.remove('on');};
      b.addEventListener('pointerdown',dn);b.addEventListener('pointerup',up);b.addEventListener('pointerleave',up);b.addEventListener('pointercancel',up);
      const kd=e=>{if(id!==BRSID||!$('brb')){document.removeEventListener('keydown',kd);document.removeEventListener('keyup',ku);return;}if(e.code==='Space'){e.preventDefault();down=true;b.classList.add('on');}},ku=e=>{if(e.code==='Space'){down=false;b.classList.remove('on');}};
      document.addEventListener('keydown',kd);document.addEventListener('keyup',ku);}
    let last=-1,lp='';
    const loop=ts=>{if(id!==BRSID||!$('brc')||done)return;if(!t0)t0=ts;const el=(ts-t0)/1000-3;
      if(el<0){$('brl').textContent='Hazır';$('brt').textContent=Math.ceil(-el)+'';raf=requestAnimationFrame(loop);return;}
      const k=Math.floor(el/cyc);if(k>=n){fin(all?good/all:1);return;}
      let u=el-k*cyc,i=0;while(u>=seq[i][1]){u-=seq[i][1];i++;}const [p,d]=seq[i];
      let prevIn=0;for(let j=0;j<i;j++)if(seq[j][0]==='in')prevIn+=seq[j][1];const totIn=seq.filter(x=>x[0]==='in').reduce((a,x)=>a+x[1],0);
      let f;if(p==='in')f=(prevIn+u)/totIn;else if(p==='out')f=1-u/d;else f=seq.slice(0,i).some(x=>x[0]==='out')?0:1;
      $('brc').setAttribute('r',(40+48*f).toFixed(1));$('brl').textContent=(p==='in'&&i>0&&seq[i-1][0]==='in')?'Bir yudum daha':BRL[p];$('brt').textContent=Math.ceil(d-u)+'';
      $('brn').textContent=`Tur ${k+1} / ${n}`;if(p+i!==lp){lp=p+i;if(SOUND&&A())tok();}
      if(sync&&p!=='hold'&&u>0.45){const dt=last<0?0:Math.min(0.1,el-last);all+=dt;if(down===(p==='in'))good+=dt;$('brs').textContent='Uyum %'+Math.round(all?good/all*100:0);}
      last=el;raf=requestAnimationFrame(loop);};
    bar({main:{l:'Başla',on:()=>{if(id!==BRSID)return;bar({main:{l:sync?'Daireyi takip et':'Daireyi izle, onunla nefes al',dis:true,on:()=>{}}});raf=requestAnimationFrame(loop);}}});};
  run();};

R.rate=function(s){const id=++BRSID,sec=s.sec||60;
  stage.innerHTML=`<h2>${esc(s.h||'Nefesini say')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="brw"><div class="brbig" id="brn">0</div><p class="hfcue" id="brt">${sec} saniye boyunca her nefes verişinde düğmeye dokun. Nefesini değiştirmeye çalışma.</p><button class="brb" id="brb" disabled>Nefes verdim</button></div>`;
  let n=0,t=null,end=0,done=false;
  const fin=bpm=>{if(done)return;done=true;clearInterval(t);s._skip=null;$('brb').disabled=true;bpm=Math.round(bpm);let B={};try{B=JSON.parse(localStorage.getItem(BRKEY)||'{}')||{};}catch(e){}
    let cmp='';if(B.first==null)B.first=bpm;else if(s.cmp)cmp=` İlk ölçümünde ${B.first} idi.`;try{localStorage.setItem(BRKEY,JSON.stringify(B));}catch(e){}
    $('brn').textContent=bpm;$('brt').innerHTML=`<b>Dakikada ${bpm} nefes.</b> ${bpm<10?'Yavaş ve sakin bir nefes.':bpm<=20?'Dinlenirken normal aralıkta (12–20).':'Dinlenme için hızlı: stres, yorgunluk ya da az önceki hareket olabilir.'}${cmp}`;
    cur.tot++;cur.ok++;cur.done++;cur.xp+=15;hit(true);upd();bar({fb:{ok:true,t:'Ölçüldü',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  s._skip=()=>fin(14);
  $('brb').onclick=()=>{if(id!==BRSID||done)return;n++;$('brn').textContent=n;if(SOUND&&A())tok();};
  bar({main:{l:'Başla',on:()=>{if(id!==BRSID)return;$('brb').disabled=false;end=Date.now()+sec*1000;bar({main:{l:sec+' sn',dis:true,on:()=>{}}});
    t=setInterval(()=>{if(id!==BRSID||!$('brb')){clearInterval(t);return;}const r=Math.ceil((end-Date.now())/1000);if(r<=0){fin(n*60/sec);return;}$('main').textContent=r+' sn';},250);}}});};

/* heart-rate swing (beats) at a breathing rate f (breaths per minute): biggest near 6 */
const brAmp=f=>2+12/(1+Math.pow((f-6)/2.2,2));
R.reso=function(s){const id=++BRSID,min=s.min||11;let tries=0;s._ans=6;
  stage.innerHTML=`<h2>${esc(s.h||'Kalbinle nefes')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="brw"><svg viewBox="0 0 320 170" id="brv" class="brv"></svg><p class="hfcue" id="brst"></p></div><div class="msl">${slider('brf','Nefes hızı',4,16,0.5,s.start||14)}</div>`;
  const draw=()=>{const f=+$('brf').value,a=brAmp(f),W=296,T=30,X=t=>12+t/T*W;let br='',hr='';
    for(let t=0;t<=T;t+=0.1){const ph=2*Math.PI*f/60*t;br+=`${X(t).toFixed(1)},${(130-22*Math.sin(ph)).toFixed(1)} `;hr+=`${X(t).toFixed(1)},${(62-a*2.6*Math.sin(ph-0.5)).toFixed(1)} `;}
    $('brv').innerHTML=`<text x="12" y="14" class="hfax">Nabız (atım/dk)</text><polyline points="${hr}" class="brhr"/><text x="12" y="104" class="hfax">Nefes</text><polyline points="${br}" class="brbr"/><text x="308" y="166" class="hfax" text-anchor="end">30 saniye</text>`;
    $('brfv').textContent=fmtN(f)+' nefes/dk';$('brst').innerHTML=`Nabız her nefeste <b>±${fmtN(Math.round(a*10)/10)} atım</b> dalgalanıyor.`;return a;};
  $('brf').addEventListener('input',draw);draw();
  const check=()=>{const a=draw();tries++;
    if(a>=min){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:'Rezonans',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:'Dalga küçük',x:`En az ±${min} atım hedefleniyor. `+(tries>=2?'Dakikada 5–7 nefesi dene.':'Kaydırıcıyı oynatıp dalganın nerede büyüdüğüne bak.')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Bu hızda dene',on:check}});};
  bar({main:{l:'Bu hızda dene',on:check}});};

HERO.breath={html:()=>`<div class="hbr"><svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="92" class="brg"/><circle cx="100" cy="100" r="60" class="brf hbrc"/><text x="100" y="106" class="brl">Nefes al</text></svg></div>`,bind:()=>{}};
