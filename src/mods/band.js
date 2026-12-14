/* ── Band (müzik grubu kurmak) ─────────────────────────────────────────────
     bnmix  a small-venue soundcheck. Drums are acoustic (s.st.drum dB, hot rods −7 dB); guitar and
            bass amps are loud on stage (knob 0–10); keys and vocal come only from the PA; the singer
            hears a wedge monitor over the stage noise. Vocal clarity = vocal vs others in the mid band;
            feedback when the PA vocal passes 103 dB or the monitor its limit (99, or 108 with the
            wedge behind the mic, in the cardioid's null). s.goal {clar, mon, max, hear:[keys]}.
            s.allow the controls shown (gt bs ky vo mon rods wedge).
     bnkit  pick gear from s.items [{n,p,tags,d}] under s.goal.budget covering s.goal.need tags.
     bnloop a synthesised 2-bar band loop. Explore (default): mute each player, read what vanished; Devam
            opens after all four were muted once. s.miss = the silent player → question with s.o/s.a.
            s.late: two versions A/B, the bass drags in s.late ('A'|'B'); question with s.o/s.a.
     bot: bnloop s._skip() explores all; s._set(state) for bnmix; s._sel(indices) for bnkit.                            */
/*BNCORE*/
const BNMID={dr:0.3,gt:0.65,bs:0.15,ky:0.5,vo:0.8};
function bnP(db){return Math.pow(10,db/10);}function bnDb(p){return p>0?10*Math.log10(p):-99;}
function bnState(o){return Object.assign({drum:97,rods:false,gt:8,bs:6,ky:85,vo:88,mon:88,wedge:'side',gtPA:-99,bsPA:-99},o||{});}
function bnCalc(x){const dr=x.drum-(x.rods?7:0),gtAmp=80+2.5*x.gt,bsAmp=78+2.5*x.bs;
  const L={dr,gt:bnDb(bnP(gtAmp-3)+bnP(x.gtPA)),bs:bnDb(bnP(bsAmp-4)+bnP(x.bsPA)),ky:x.ky,vo:x.vo};
  const tot=bnDb(Object.values(L).reduce((a,v)=>a+bnP(v),0));
  const om=['dr','gt','bs','ky'].reduce((a,k)=>a+bnP(L[k])*BNMID[k],0);const clar=bnDb(bnP(L.vo)*BNMID.vo)-bnDb(om);
  const stage=bnDb(bnP(dr+2)+bnP(gtAmp-2)+bnP(bsAmp-6)),monC=x.mon-stage;
  const fbLim=x.wedge==='back'?108:99,fb=Math.max(x.vo-103,x.mon-fbLim);
  return{L,tot,clar,monC,fb,stage};}
function bnCheck(x,G){const r=bnCalc(x);
  if(r.fb>0)return['fb','Mikrofon ötüyor (geri besleme): hoparlörden çıkan ses mikrofona girip dönüyor.'];
  if(G.max&&r.tot>G.max)return['loud',`Salon ${Math.round(r.tot)} dB: sınır ${G.max} dB. Seyirci kulağını kapatıyor, mekân sesi kesiyor.`];
  if(G.clar!=null&&r.clar<G.clar)return['clar','Vokal anlaşılmıyor: sözler enstrümanların içinde kayboluyor.'];
  if(G.mon!=null&&r.monC<G.mon)return['mon','Solist kendini duyamıyor: monitördeki sesi sahne gürültüsünün altında kalıyor.'];
  for(const k of (G.hear||[])){if(r.L[k]<r.L.vo-(G.under||10))return['hear:'+k,`${BNNAME[k]} salonda duyulmuyor.`];}
  return null;}
const BNNAME={dr:'Davul',gt:'Gitar',bs:'Bas',ky:'Klavye',vo:'Vokal'};
const BNCTL={gt:[0,10,0.5],bs:[0,10,0.5],ky:[60,100,1],vo:[70,105,1],mon:[70,105,1],gtPA:[60,100,1],bsPA:[60,100,1]};
function bnSolve(x0,G,allow){const keys=allow.filter(k=>BNCTL[k]),tg=allow.filter(k=>k==='rods'||k==='wedge');let best=null;
  const grids=keys.map(k=>{const[a,b]=BNCTL[k],n=k==='gt'||k==='bs'?10:7,out=[];for(let i=0;i<=n;i++)out.push(Math.round((a+(b-a)*i/n)*2)/2);return out;});
  const togs=[];for(let m=0;m<1<<tg.length;m++)togs.push(m);
  const rec=(i,x)=>{if(best)return;if(i===keys.length){for(const m of togs){const y={...x};tg.forEach((k,j)=>{if(m>>j&1){if(k==='rods')y.rods=!x.rods;else y.wedge=x.wedge==='back'?'side':'back';}});if(!bnCheck(y,G)){best=y;return;}}return;}
    for(const v of grids[i]){rec(i+1,{...x,[keys[i]]:v});if(best)return;}};rec(0,{...x0});return best;}
function bnKitOk(items,sel,G){const tot=sel.reduce((a,i)=>a+items[i].p,0),tags=new Set(sel.flatMap(i=>items[i].tags));const miss=G.need.filter(t=>!tags.has(t));return{tot,miss,ok:!miss.length&&tot<=G.budget};}
function bnKitSolve(items,G){let best=null;for(let m=0;m<1<<items.length;m++){const sel=items.map((_,i)=>i).filter(i=>m>>i&1);const r=bnKitOk(items,sel,G);if(r.ok&&(!best||r.tot<best.tot))best={sel,tot:r.tot};}return best;}
/*BNCORE-END*/
let BNSID=0;
const BNLAB={gt:['Gitar amfisi (sahnede)',v=>String(v).replace('.',',')],bs:['Bas amfisi (sahnede)',v=>String(v).replace('.',',')],ky:['Klavye (salon hoparlörü)',v=>v+' dB'],vo:['Vokal (salon hoparlörü)',v=>v+' dB'],mon:['Solistin monitörü',v=>v+' dB']};
function bnStage(x){const w=x.wedge==='back';return`<svg viewBox="0 0 300 120" class="bnsvg"><rect x="4" y="4" width="292" height="70" rx="8" class="bnstg"/>
  <g transform="translate(150 28)"><circle r="13" class="bndr"/><circle cx="-22" cy="4" r="8" class="bndr"/><circle cx="22" cy="4" r="8" class="bndr"/><text y="-15" class="bnt">davul${x.rods?' (hot rod)':''}</text></g>
  <rect x="30" y="14" width="34" height="26" rx="3" class="bnamp"/><text x="47" y="50" class="bnt">gitar ${String(x.gt).replace('.',',')}</text><rect x="236" y="12" width="34" height="30" rx="3" class="bnamp"/><text x="253" y="52" class="bnt">bas ${String(x.bs).replace('.',',')}</text>
  <g transform="translate(150 58)"><circle r="6" class="bnsing"/><line x1="0" y1="6" x2="0" y2="14" class="bnmic"/>${w?`<path d="M-12 22 h24 l-4 -6 h-16z" class="bnwdg"/>`:`<path d="M20 4 h22 l-4 6 h-14z" class="bnwdg"/>`}<text x="${w?0:31}" y="${w?33:-2}" class="bnt">monitör</text></g>
  <path d="M10 76 h280" class="bnedge"/>${[...Array(11)].map((_,i)=>`<circle cx="${30+i*24}" cy="${96+(i%2)*10}" r="6" class="bnaud"/>`).join('')}<text x="150" y="118" class="bnt">seyirci</text></svg>`;}
R.bnmix=function(s){const id=++BNSID,G=s.goal||{},AL=s.allow||['gt','vo'];let x=bnState(s.st),tries=0,won=false,howl=0;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}${bnStage(x).replace('<svg','<svg id="bnsv"')}<div class="bnmet" id="bnm"></div><div class="bnctl" id="bnc"></div>`;
  const bar1=(lab,val,lo,hi,mark,good,txt)=>{const p=v=>Math.max(0,Math.min(100,(v-lo)/(hi-lo)*100));return`<div class="bnbar${good?'':' bad'}"><small>${lab}</small><i><u style="width:${p(val)}%"></u>${mark!=null?`<b style="left:${p(mark)}%"></b>`:''}</i><span>${txt}</span></div>`;};
  const draw=()=>{const r=bnCalc(x);$('bnsv').outerHTML=bnStage(x).replace('<svg','<svg id="bnsv"');
    let h='';
    h+=bar1('Salon',r.tot,80,110,G.max,!G.max||r.tot<=G.max,Math.round(r.tot)+(G.max?` / ${G.max}`:'')+' dB');
    h+=bar1('Sözler anlaşılıyor mu',r.clar,-15,10,G.clar??null,G.clar==null||r.clar>=G.clar,r.clar>=(G.clar??0)?'net':r.clar>-4?'zor':'kayboluyor');
    if(G.mon!=null)h+=bar1('Solist kendini duyuyor mu',r.monC,-20,8,G.mon,r.monC>=G.mon,r.monC>=G.mon?'duyuyor':'duyamıyor');
    h+=`<div class="bnfb${r.fb>0?' on':r.fb>-3?' warn':''}">${r.fb>0?'🔊 ÖTÜYOR: geri besleme':r.fb>-3?'Geri besleme sınırında':'Geri besleme yok'}</div>`;
    h+=`<div class="bnlv">${Object.entries(r.L).map(([k,v])=>`<div><i style="height:${Math.max(4,(v-70)*2.2)}px" class="${k==='vo'?'vo':''}${(G.hear||[]).includes(k)&&v<r.L.vo-(G.under||10)?' low':''}"></i><small>${BNNAME[k]}</small></div>`).join('')}</div>`;
    $('bnm').innerHTML=h;if(r.fb>0&&!howl&&SOUND&&A()){howl=1;try{const o=ac.createOscillator(),gg=ac.createGain();o.frequency.value=2400;gg.gain.value=0.04;o.connect(gg);gg.connect(ac.destination);o.start();o.stop(ac.currentTime+0.35);}catch(e){}}if(r.fb<=0)howl=0;};
  const ctl=()=>{let h='';AL.forEach(k=>{if(BNCTL[k]){const[a,b,st]=BNCTL[k];h+=`<div class="rnrow bnrow"><label for="bn${k}">${BNLAB[k][0]}</label><input type="range" id="bn${k}" min="${a}" max="${b}" step="${st}" value="${x[k]}"><output id="bn${k}v">${BNLAB[k][1](x[k])}</output></div>`;}});
    if(AL.includes('rods'))h+=`<button class="bntog${x.rods?' on':''}" data-k="rods">Davulcu: ${x.rods?'hot rod (çubuk demeti)':'normal baget'}</button>`;
    if(AL.includes('wedge'))h+=`<button class="bntog${x.wedge==='back'?' on':''}" data-k="wedge">Monitör: ${x.wedge==='back'?'mikrofonun tam arkasında':'mikrofonun yanında'}</button>`;
    $('bnc').innerHTML=h;AL.forEach(k=>{const e=$('bn'+k);if(e)e.oninput=()=>{if(BNSID!==id||won)return;x[k]=+e.value;$('bn'+k+'v').textContent=BNLAB[k][1](x[k]);draw();};});
    $('bnc').querySelectorAll('.bntog').forEach(b=>b.onclick=()=>{if(won)return;const k=b.dataset.k;if(k==='rods')x.rods=!x.rods;else x.wedge=x.wedge==='back'?'side':'back';if(SOUND&&A())tok();ctl();draw();});};
  const chk=()=>{if(won)return;tries++;const f=bnCheck(x,G);
    if(!f){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t:'Ses oturdu',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();const tip=(s.tips&&s.tips[f[0].split(':')[0]])||'';bar({fb:{ok:false,t:f[1],x:fmt(tip)},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Ayarlamaya devam',on:()=>bar({main:{l:'Dinle',on:chk}})}});};
  s._set=o=>{Object.assign(x,o);ctl();draw();};
  ctl();draw();bar({main:{l:'Dinle',on:chk}});};
R.bnkit=function(s){const id=++BNSID,G=s.goal,IT=s.items;let sel=new Set(),tries=0,won=false;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="bnneed" id="bnn"></div><div class="bnkit">${IT.map((it,i)=>`<button class="bnit" data-i="${i}"><b>${esc(it.n)}</b><span>${fmtN(it.p)} ₺</span>${it.d?`<small>${esc(it.d)}</small>`:''}</button>`).join('')}</div><div class="bnsum" id="bns"></div>`;
  const NEED=s.needNames||{};
  const draw=()=>{const r=bnKitOk(IT,[...sel],G),tags=new Set([...sel].flatMap(i=>IT[i].tags));
    $('bnn').innerHTML=G.need.map(t=>`<span class="${tags.has(t)?'ok':''}">${tags.has(t)?'✓':'○'} ${esc(NEED[t]||t)}</span>`).join('');
    $('bns').innerHTML=`<b class="${r.tot>G.budget?'over':''}">${fmtN(r.tot)} ₺</b> / ${fmtN(G.budget)} ₺ bütçe`;
    stage.querySelectorAll('.bnit').forEach(b=>b.classList.toggle('on',sel.has(+b.dataset.i)));};
  stage.querySelectorAll('.bnit').forEach(b=>b.onclick=()=>{if(won||BNSID!==id)return;const i=+b.dataset.i;sel.has(i)?sel.delete(i):sel.add(i);if(SOUND&&A())tok();draw();});
  const chk=()=>{if(won)return;tries++;const r=bnKitOk(IT,[...sel],G);
    if(r.ok){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(tries===1);upd();bar({fb:{ok:true,t:`${fmtN(r.tot)} ₺ ile hazırsınız`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:r.miss.length?`Eksik: ${r.miss.map(t=>NEED[t]||t).join(', ')}`:`Bütçe ${fmtN(r.tot-G.budget)} ₺ aşıldı`,x:fmt(s.why||'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Listeyi düzelt',on:()=>bar({main:{l:'Bu listeyle başla',on:chk}})}});};
  s._sel=a=>{sel=new Set(a);draw();};
  draw();bar({main:{l:'Bu listeyle başla',on:chk}});};
/* loop */
const BNW={dr:['🥁','Davul','Zaman kayboldu: herkes çalıyor ama nabız yok, parça havada duruyor.'],bs:['🎸','Bas','Zemin gitti: ses inceldi, davulla akorların arası boşaldı.'],gt:['🎶','Gitar','Dolgu gitti: melodi tek başına kaldı, şarkının rengi (akorlar) yok.'],vo:['🎤','Melodi','Şarkı altyapıya döndü: akılda kalacak şey yok.']};
const BNCH=[[45,[57,60,64]],[41,[53,57,60]],[48,[55,60,64]],[43,[55,59,62]]],BNMEL=[76,0,74,72,0,72,74,0,69,0,72,69,0,67,69,0,67,0,72,76,0,74,72,0,74,0,71,67,0,71,74,0];
const bnHz=m=>440*2**((m-69)/12);
function bnPlay(el,mute,lag){if(!A())return null;const bus=newBus(),step=60/104/2,G={};for(const k of ['dr','bs','gt','vo']){G[k]=ac.createGain();G[k].gain.value=mute[k]?0:1;G[k].connect(bus);}
  let i=0,t=ac.currentTime+0.1;const tick=()=>{if(!document.body.contains(el)){stop();return;}while(t<ac.currentTime+0.35){const b=i%8,c=BNCH[Math.floor(i/8)%4];
      nz(t,7000,0.12,0.04,G.dr);if(b===0||b===3||b===4)osc(t,'sine',130,50,0.75,0.22,G.dr);if(b===2||b===6)nz(t,1500,0.35,0.13,G.dr);
      if(b!==7){const f=bnHz(c[0]);osc(t+(lag||0),'sawtooth',f,0,0.13,0.2,G.bs);osc(t+(lag||0),'triangle',f*2,0,0.16,0.2,G.bs);}
      if(b===0||b===3||b===6)c[1].forEach(n=>osc(t,'triangle',bnHz(n),0,0.09,0.3,G.gt));
      const m=BNMEL[i%32];if(m)osc(t,'square',bnHz(m),0,0.06,0.26,G.vo);i++;t+=step;}};
  tick();const iv=setInterval(tick,120);let on=true;const stop=()=>{if(!on)return;on=false;clearInterval(iv);bus.gain.value=0;};return{G,stop,set:(k,v)=>{G[k].gain.setTargetAtTime(v?0:1,ac.currentTime,0.01);}};}
R.bnloop=function(s){const id=++BNSID;let pl=null;const K=['dr','bs','gt','vo'];
  const head=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}`;
  if(s.o){const {o,a}=shuf(s),ab=!!s.late;const btn=(l,v)=>`<button class="drl bnp" data-v="${v}">▶ ${l}</button>`;
    choice(o,a,s.ex,head+(ab?btn('A','A')+btn('B','B'):btn('Dinle','x')),()=>{stage.querySelectorAll('.bnp').forEach(e=>e.onclick=()=>{const was=e.classList.contains('on');if(pl){pl.stop();pl=null;}stage.querySelectorAll('.bnp').forEach(x=>x.classList.remove('on'));if(was)return;pl=bnPlay(e,s.miss?{[s.miss]:1}:{},ab&&e.dataset.v===s.late?0.11:0);e.classList.add('on');});});return;}
  const mute={},seen=new Set();stage.innerHTML=head+`<button class="drl" id="bnpl">▶ Grubu çal</button><div class="bnpp">${K.map(k=>`<button data-k="${k}"><span>${BNW[k][0]}</span><b>${BNW[k][1]}</b><small>çalıyor</small></button>`).join('')}</div><p class="bnsay" id="bnsay">Önce çal, sonra birine dokunup sustur.</p>`;
  const done=()=>bar({main:{l:'Devam',on:()=>{if(pl)pl.stop();cur.done++;next();}}});
  $('bnpl').onclick=()=>{if(pl){pl.stop();pl=null;$('bnpl').textContent='▶ Grubu çal';}else{pl=bnPlay($('bnpl'),mute);$('bnpl').textContent='■ Durdur';}};
  stage.querySelectorAll('.bnpp button').forEach(b=>b.onclick=()=>{if(BNSID!==id)return;const k=b.dataset.k;if(!pl)$('bnpl').onclick();mute[k]=!mute[k];b.classList.toggle('off',mute[k]);b.querySelector('small').textContent=mute[k]?'sustu':'çalıyor';if(pl)pl.set(k,mute[k]);if(mute[k]){seen.add(k);$('bnsay').textContent=BNW[k][2];}else $('bnsay').textContent=`${BNW[k][1]} geri geldi.`;if(seen.size===4)done();});
  s._skip=()=>{stage.querySelectorAll('.bnpp button').forEach(b=>b.click());};
  bar({main:{l:'Dördünü de sustur',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};
HERO.band={html:()=>`<div class="hbn">${bnStage(bnState({rods:false}))}</div>`,bind:()=>{}};
