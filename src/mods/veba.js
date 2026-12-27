/* ── Kara Veba (VB) ─────────────────────────────────────────────────────────
     vbgrow  R = contacts/day × days infectious × chance per contact. s.base {c,d,p(%)}; s.ms measures
             [{n,e,f:'c'|'d'|'p',x,cost}] toggled as chips; done when R < 1 and total cost ≤ s.budget.
             Bars show new cases per generation from s.n0 (10) over s.gens (6).
     vbport  quarantine planner. s.k infected ships (8) among s.n ships (40); incubation s.inc [a,b] days;
             every ship has been s.sea days at sea without a port. Ship 0 is the worst case (longest incubation,
             caught just before leaving), so the answer is b − sea (0 if negative). The learner sets the
             quarantine days; symptoms are revealed only on check. Pass: none slips and days ≤ answer + s.tol (1).
     vbwage  after the plague: lords s.rivals [{n,w,need}] and you (s.need) compete for s.pool workers; workers go
             to the highest wage first (a rival wins a tie). Find the lowest wage on the s.min..s.max/s.step grid
             that still brings s.need workers. Pass: that wage or one step above.
     All three are simplified teaching models, not historical statistics.
     bot: s._auto()                                                                                         */
/*VBCORE*/
function vbR(base,ms,on){let c=base.c,d=base.d,p=base.p;ms.forEach((m,i)=>{if(!on[i])return;if(m.f==='c')c*=m.x;else if(m.f==='d')d*=m.x;else p*=m.x;});return{c,d,p,R:c*d*p/100,cost:ms.reduce((a,m,i)=>a+(on[i]?m.cost:0),0)};}
function vbGrowBest(s){const n=s.ms.length;let best=null;for(let k=0;k<1<<n;k++){const on=s.ms.map((_,i)=>!!(k>>i&1)),r=vbR(s.base,s.ms,on);if(r.R<1-1e-9&&r.cost<=s.budget&&(!best||r.cost<best.r.cost))best={on,r};}return best;}
function vbShips(s){const [a,b]=s.inc,k=s.k||8,sea=s.sea||0,sp=s.spread??6,out=[{inc:b,x:sea}];
  for(let i=1;i<k;i++)out.push({inc:Math.round(a+(b-a)*((i*5)%k)/(k-1)),x:sea+Math.round(sp*((i*3)%k)/(k-1))});
  return out.map(o=>({...o,sym:o.inc-o.x}));}
function vbPortAns(s){return Math.max(0,s.inc[1]-(s.sea||0));}
function vbWage(s,w){const L=[...s.rivals.map(r=>({...r,me:false})),{n:'Sen',w,need:s.need,me:true}].sort((x,y)=>y.w-x.w||(x.me?1:0)-(y.me?1:0));
  let left=s.pool;for(const l of L){l.got=Math.min(l.need,left);left-=l.got;}return L;}
function vbWageAns(s){for(let w=s.min;w<=s.max+1e-9;w=Math.round((w+s.step)*100)/100){if(vbWage(s,w).find(l=>l.me).got>=s.need)return w;}return null;}
/*VBCORE-END*/
let VBSID=0;
const vbN=x=>fmtN(Math.round(x*100)/100);
const vbFin=(s,ok,tries,t)=>{if(!ok)return false;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return true;};
const vbMiss=(tries)=>{if(tries===1)cur.tot++;cur.combo=0;buzz();};

R.vbgrow=function(s){const n0=s.n0||10,G=s.gens||6;let on=s.ms.map(()=>false),tries=0,done=false;
  const best=vbGrowBest(s);s._ans=best&&best.on;
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <div class="vbfm" id="vbfm"></div><div class="vbbars" id="vbbars"></div>
    <div class="vbbud" id="vbbud"></div><div class="vbms">${s.ms.map((m,i)=>`<button class="vbm" data-i="${i}"><span>${m.e||''}</span><b>${esc(m.n)}</b><small>${m.f==='c'?'temas':m.f==='d'?'gün':'şans'} ×${vbN(m.x)} · bedel ${m.cost}</small></button>`).join('')}</div>`;
  const draw=()=>{const r=vbR(s.base,s.ms,on),grow=r.R>=1;
    $('vbfm').innerHTML=`<span><b>${vbN(r.c)}</b><small>temas/gün</small></span><i>×</i><span><b>${vbN(r.d)}</b><small>gün dolaşır</small></span><i>×</i><span><b>%${vbN(r.p)}</b><small>bulaşma şansı</small></span><i>=</i><span class="vbr ${grow?'up':'down'}"><b>R ${vbN(r.R)}</b><small>${grow?'büyüyor':'sönüyor'}</small></span>`;
    const v=[...Array(G+1)].map((_,g)=>n0*Math.pow(r.R,g)),mx=Math.max(...v,n0);
    $('vbbars').innerHTML=v.map((x,g)=>`<div class="vbb"><i class="${grow?'up':'down'}" style="height:${Math.max(2,x/mx*100)}%"></i><b>${x>=10000?Math.round(x/1000)+'b':Math.round(x)}</b><small>${g?g+'.':'baş'}</small></div>`).join('');
    $('vbbud').innerHTML=`Bedel: <b class="${r.cost>s.budget?'over':''}">${r.cost} / ${s.budget}</b> <small>şehrin dayanabileceği</small>`;
    stage.querySelectorAll('.vbm').forEach(b=>{b.classList.toggle('on',on[+b.dataset.i]);b.disabled=done;});};
  stage.querySelectorAll('.vbm').forEach(b=>b.onclick=()=>{on[+b.dataset.i]=!on[+b.dataset.i];draw();});
  const check=()=>{tries++;const r=vbR(s.base,s.ms,on),ok=r.R<1&&r.cost<=s.budget;
    if(vbFin(s,ok,tries,`R ${vbN(r.R)}: her kuşak bir öncekinden küçük`)){done=true;draw();return;}
    vbMiss(tries);bar({fb:{ok:false,t:r.cost>s.budget?'Şehir bunu kaldıramaz':'Salgın hâlâ büyüyor',x:r.cost>s.budget?`Bedel ${r.cost}, sınır ${s.budget}. Aynı etkiyi daha ucuza veren önlemi bul.`:`R ${vbN(r.R)}. Formüldeki hangi sayıyı en ucuza küçültebilirsin?`},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
  draw();bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{on=s._ans.slice();draw();check();};};

R.vbport=function(s){const sh=vbShips(s),ans=vbPortAns(s),tol=s.tol??1,mx=s.max||40,N=s.n||40;let q=s.start||0,tries=0,shown=false,done=false;s._ans=ans;
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <div class="vbinfo"><span>🦠 Kuluçka <b>${s.inc[0]}–${s.inc[1]} gün</b></span>${s.sea?`<span>🌊 Denizde <b>${s.sea} gün</b>, limana uğramadı</span>`:''}${s.sea?'':`<span>🌊 Yolculuk 0–${s.spread??6} gün</span>`}<span>⛵ ${N} ${s.who||'gemi'} geldi; hastalığı taşıyabilecek ${sh.length} ${s.who||'gemi'} aşağıda</span></div>
    <div class="vbrow"><label for="vbq">Karantina</label><input type="range" id="vbq" min="0" max="${mx}" step="1" value="${q}"><output id="vbqo"></output></div>
    <div class="vbcost" id="vbcost"></div><div class="vbships" id="vbsh"></div>`;
  const P=x=>Math.max(0,Math.min(100,x/mx*100));
  const draw=()=>{$('vbqo').textContent=q+' gün';$('vbcost').innerHTML=`Bekleyen yük: <b>${fmtN(N*q)} ${s.who==='yolcu'?'kişi':'gemi'}-gün</b>`;
    $('vbsh').innerHTML=`<div class="vbax"><span>varış</span><span>${mx}. gün</span></div>`+sh.map((o,i)=>{const pre=o.sym<=0,in_=o.sym<=q;
      return `<div class="vbs"><span class="vbsn">${s.who==='yolcu'?'🧳':'⛵'}</span><div class="vbst"><i class="vbq" style="width:${P(q)}%"></i>${shown?pre?'<em>yolda belirti verdi: ayrı tutulur, sayaç son vakadan başlar</em>':`<b class="vbdot ${in_?'in':'out'}" style="left:${P(o.sym)}%">${o.sym}</b>`:'<em>?</em>'}</div></div>`;}).join('');};
  const sl=$('vbq');sl.addEventListener('input',()=>{q=+sl.value;if(!done)shown=false;draw();});sl.disabled=false;
  const check=()=>{tries++;shown=true;const slip=sh.filter(o=>o.sym>q);draw();
    if(vbFin(s,!slip.length&&q<=ans+tol,tries,`${q} gün: hastaların hepsi limanda yakalandı`)){done=true;sl.disabled=true;return;}
    vbMiss(tries);bar({fb:{ok:false,t:slip.length?`${slip.length} ${s.who||'gemi'} hastalığı şehre soktu`:'Gemiler boşuna bekliyor',x:slip.length?`Belirtiler ${slip.map(o=>o.sym+'.').join(', ')} günde çıktı. Gemide biri limandan çıkmadan hemen önce hastalık kapmış olabilir.`:`Hiç kaçan yok, ama son belirti ${Math.max(...sh.map(o=>o.sym))}. günde çıktı. Daha kısa bir bekleme de yeterdi.`},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
  draw();bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{q=ans;sl.value=q;draw();check();};};

R.vbwage=function(s){const ans=vbWageAns(s),u=s.unit||'peni';let w=s.start??s.min,tries=0,done=false;s._ans=ans;
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <div class="vbinfo"><span>👷 İşçi: <b>${s.pool}</b></span><span>🌾 Sana gereken: <b>${s.need}</b></span></div>
    <div class="vbrow"><label for="vbw">Günlük ücretin</label><input type="range" id="vbw" min="${s.min}" max="${s.max}" step="${s.step}" value="${w}"><output id="vbwo"></output></div>
    <div class="vblords" id="vbl"></div><p class="vbnote">İşçi en çok ödeyene gider; eşit ücrette eski efendisinde kalır.</p>`;
  const draw=()=>{$('vbwo').textContent=vbN(w)+' '+u;
    $('vbl').innerHTML=vbWage(s,w).map(l=>`<div class="vbl${l.me?' me':''}${l.got<l.need?' short':''}"><b>${esc(l.n)}</b><span>${vbN(l.w)} ${u}</span><div class="vblb"><i style="width:${l.got/l.need*100}%"></i></div><small>${l.got}/${l.need}</small></div>`).join('');};
  const sl=$('vbw');sl.addEventListener('input',()=>{w=+sl.value;draw();});
  const check=()=>{tries++;const me=vbWage(s,w).find(l=>l.me),ok=me.got>=s.need&&w<=ans+s.step+1e-9;
    if(vbFin(s,ok,tries,`${vbN(w)} ${u}: ${s.need} işçi senin tarlanda`)){done=true;sl.disabled=true;return;}
    vbMiss(tries);bar({fb:{ok:false,t:me.got<s.need?`Yalnız ${me.got} işçi geldi`:'Gereğinden fazla ödüyorsun',x:me.got<s.need?'Hasat tarlada çürür. Sıradaki efendiden fazlasını vermen gerekiyor.':'İşçilerin hepsi geldi; ama daha düşük bir ücret de yeterdi.'},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
  draw();bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{w=ans;sl.value=w;draw();check();};};

HERO.veba={html:()=>`<div class="hvb"><svg viewBox="0 0 200 120"><rect width="200" height="120" fill="#1f2a3a"/><circle cx="160" cy="26" r="12" fill="#f2e6b8"/><path d="M0 92 Q25 86 50 92 T100 92 T150 92 T200 92 V120 H0Z" fill="#2d4a66"/><path d="M50 88 H140 L128 100 H62Z" fill="#6b4a2f"/><rect x="93" y="30" width="3" height="58" fill="#4a3322"/><path d="M96 34 L128 58 L96 78Z" fill="#e8dcc0"/><path d="M93 34 L70 60 L93 76Z" fill="#d8cba8"/><rect x="96" y="22" width="14" height="8" fill="#c9564b"/></svg></div>`,bind:()=>{}};
ACT.sican=(x,a)=>{const c=a.c||'#6b625a';x.save();if(a.olu)x.scale(1,-1),x.translate(0,14);aE(x,c,0,-9,24,10);aE(x,c,23,-11,9,7);aE(x,'#d9a8a0',19,-18,4);aE(x,'#1d1d22',27,-13,1.6);aL(x,'#c98a80',2.5,[[-22,-7],[-36,-3],[-48,-9]]);for(const X of [-10,-2,8,15])aL(x,c,3,[[X,-2],[X+2,3]]);x.restore();if(a.t)aT(x,a.t,0,20,15);};
ACT.pirecik=(x,a)=>{aE(x,'#8a4a2a',0,-8,10,7);aE(x,'#5a2a1a',9,-9,4);for(const X of [-5,0,5])aL(x,'#8a4a2a',1.8,[[X,-4],[X-3,2],[X+1,5]]);if(a.t)aT(x,a.t,0,20,14);};
ACT.cami=(x,a)=>{aR(x,-50,-40,100,40,2,'#d9d2c0');x.fillStyle='#8fa3ae';x.beginPath();x.arc(0,-40,36,Math.PI,0);x.fill();aL(x,'#c9a24a',2,[[0,-76],[0,-86]]);if(a.min!==0)for(const X of [-62,62]){aR(x,X-5,-96,10,96,1,'#e6dfce');aP(x,'#8fa3ae',[[X-7,-96],[X,-116],[X+7,-96]]);}for(const X of [-30,0,30])aR(x,X-6,-26,12,26,5,'#8a7a5a');if(a.t)aT(x,a.t,0,20,15);};
ACT.dag=(x,a)=>{aP(x,a.c||'#8f9fa6',[[-90,0],[-20,-84],[20,-50],[46,-72],[100,0]]);aP(x,'#f4f7f9',[[-36,-65],[-20,-84],[-2,-68],[-14,-62],[-22,-68]]);};
ACT.mezar=(x,a)=>{x.fillStyle='#9a958a';x.beginPath();x.moveTo(-22,0);x.lineTo(-22,-34);x.quadraticCurveTo(0,-60,22,-34);x.lineTo(22,0);x.fill();aL(x,'#6b665c',3,[[0,-42],[0,-22]]);aL(x,'#6b665c',3,[[-8,-34],[8,-34]]);for(const Y of [-14,-7])aR(x,-12,Y,24,2.5,1,'#6b665c');};
