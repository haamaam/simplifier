/* ── probability lab ───────────────────────────────────────────────────────
     pexp   guess a probability on a slider, then run the experiment 1, 10 or 1000 times and
            watch the running share settle. s.kind picks the experiment (PQK below) and its
            options; s.tol (percentage points) is how close the guess must be to count as right;
            s.noguess skips the guess. The step is done once s.min counted trials have run.
     rgen   the learner makes up s.n coin flips "at random"; then a real random row of the
            same length appears beside it, with the longest run and the number of switches.
     monty  three doors, play the game show by hand s.n times; a tally keeps stay and switch apart.
     bot: s._ans the true percentage; s._skip() runs/finishes a step at once.            */
let PQSID=0;
const pqR=n=>Math.floor(Math.random()*n);
function pqRun(n,k){/* P(longest run of equal flips ≥ k in n fair flips) */
  if(k<=1)return 1;let f=new Array(k).fill(0);f[1]=1;/* f[r]: prob current run = r, no run ≥ k yet */
  for(let i=2;i<=n;i++){const g=new Array(k).fill(0);let tot=0;for(let r=1;r<k;r++)tot+=f[r];g[1]=tot/2;for(let r=1;r<k-1;r++)g[r+1]=f[r]/2;f=g;}
  return 1-f.reduce((a,b)=>a+b,0);}
function pqC(n,k){if(k<0||k>n)return 0;let r=1;for(let i=1;i<=k;i++)r=r*(n-k+i)/i;return r;}
const pqDie=d=>String(d);
const PQK={
  coin:{p:s=>pqRun(s.n,s.k),one:s=>{let a='',L=1,best=1;for(let i=0;i<s.n;i++){const c=Math.random()<.5?'Y':'T';if(i&&c===a[i-1]){L++;if(L>best)best=L;}else L=1;a+=c;}return{hit:best>=s.k,txt:`${a.slice(0,30)}${s.n>30?'…':''} · en uzun seri ${best}`};}},
  next:{p:()=>.5,one:s=>{let run=0,tries=0;while(run<s.k){tries++;run=Math.random()<.5?run+1:0;}const h=Math.random()<.5;return{hit:h,txt:`${tries} atış sonra ${s.k} tura üst üste geldi → sonraki: ${h?'tura':'yazı'}`};}},
  dice2:{p:s=>(6-Math.abs(7-s.sum))/36,one:s=>{const a=1+pqR(6),b=1+pqR(6);return{hit:a+b===s.sum,txt:`🎲 ${a} + ${b} = ${a+b}`,v:a+b};}},
  six:{p:s=>1-Math.pow(5/6,s.n),one:s=>{const d=[];for(let i=0;i<s.n;i++)d.push(1+pqR(6));return{hit:d.includes(6),txt:'🎲 '+d.map(pqDie).join(' · ')+(d.includes(6)?' → 6 var':'')};}},
  monty:{p:s=>s.sw?2/3:1/3,one:s=>{const car=pqR(3),pick=pqR(3);const win=s.sw?pick!==car:pick===car;return{hit:win,txt:`Araba ${car+1}. kapıda, ilk seçim ${pick+1}. kapı → ${s.sw?'değiştirdin':'kaldın'}: ${win?'araba 🚗':'keçi 🐐'}`};}},
  bday:{p:s=>{let q=1;for(let i=0;i<s.n;i++)q*=(365-i)/365;return 1-q;},one:s=>{const seen=new Map();let hit=null;for(let i=0;i<s.n;i++){const d=pqR(365);if(seen.has(d)&&!hit)hit=d;seen.set(d,1);}
    if(hit==null)return{hit:false,txt:`${s.n} kişi: ortak doğum günü yok`};const dt=new Date(2025,0,1+hit);return{hit:true,txt:`${s.n} kişi: ${dt.getDate()} ${['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'][dt.getMonth()]} iki kişinin ortak günü`};}},
  test:{p:s=>s.prev*s.sens/(s.prev*s.sens+(1-s.prev)*s.fp),unit:'pozitif',one:s=>{const sick=Math.random()<s.prev,pos=Math.random()<(sick?s.sens:s.fp);
    return{count:pos,hit:sick,txt:`${sick?'Hasta':'Sağlıklı'} biri, test ${pos?'pozitif':'negatif'}${pos?(sick?' → gerçekten hasta':' → yanlış alarm'):' (sayılmaz)'}`};}},
  lotto:{p:s=>{let t=0;for(let m=s.m;m<=s.pick;m++)t+=pqC(s.pick,m)*pqC(s.of-s.pick,s.pick-m);return t/pqC(s.of,s.pick);},
    one:s=>{const pool=[...Array(s.of).keys()].map(x=>x+1),draw=[];for(let i=0;i<s.pick;i++)draw.push(pool.splice(pqR(pool.length),1)[0]);const mine=[3,11,17,25,32,44].slice(0,s.pick);const m=mine.filter(x=>draw.includes(x)).length;
    return{hit:m>=s.m,txt:`Çekiliş ${draw.sort((a,b)=>a-b).join(' ')} · ${m} tuttu`};}},
  rul:{p:()=>18/37,one:()=>{const n=pqR(37),red=[1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36].includes(n);return{hit:red,txt:`${n} ${n===0?'🟢':red?'🔴':'⚫'}`};}}
};
const pqPct=p=>{const v=p*100;return v<1?v.toFixed(2).replace('.',','):v<10?v.toFixed(1).replace('.',','):String(Math.round(v));};
R.pexp=function(s){const id=++PQSID,K=PQK[s.kind],P=K.p(s),tol=s.tol!=null?s.tol:10,min=s.min||(s.kind==='test'?150:300),ng=!!s.noguess;
  s._ans=Math.round(P*100);let guess=ng?null:null,n=0,h=0,all=0,pts=[],busy=false,done=false,last='';
  const hist=s.kind==='dice2'?new Array(13).fill(0):null;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}
    ${ng?'':`<div class="pqg" id="pqgw"><div class="pqgl"><span>Tahminin</span><output id="pqgv">%50</output></div><input type="range" id="pqg" min="0" max="100" step="1" value="50"><div class="pqgs"><span>imkânsız</span><span>yarı yarıya</span><span>kesin</span></div><button class="btn ghost" id="pqok">Tahminim bu</button></div>`}
    <div class="pqlab ${ng?'':'off'}" id="pqlab"><div class="pqbig"><b id="pqp">–</b><small id="pqn">henüz deneme yok</small></div>
    <svg viewBox="0 0 300 120" class="pqch" id="pqch"></svg><p class="pqlast" id="pqlast">&nbsp;</p>
    <div class="pqbs">${[1,10,1000].map(k=>`<button class="btn ghost pqr" data-n="${k}" ${ng?'':'disabled'}>${k===1?'1 kez':k+' kez'}</button>`).join('')}</div></div>`;
  const draw=()=>{const g=$('pqch');if(!g)return;let o='';if(!hist)[0,25,50,75,100].forEach(v=>{const y=110-v;o+=`<line x1="28" x2="296" y1="${y}" y2="${y}" class="pqgr"/><text x="24" y="${y+3}" class="pqt">%${v}</text>`;});else o+=`<text x="30" y="10" class="pqt" style="text-anchor:start">Her toplam kaç kez geldi</text>`;
    if(hist){const mx=Math.max(1,...hist);for(let v=2;v<=12;v++){const x=30+(v-2)*24,ht=hist[v]/mx*96;o+=`<rect x="${x+3}" y="${110-ht}" width="18" height="${ht}" class="pqhb ${v===s.sum?'on':''}"/><text x="${x+12}" y="119" class="pqt pqtc">${v}</text>`;}}
    else{if(guess!=null)o+=`<line x1="28" x2="296" y1="${110-guess}" y2="${110-guess}" class="pqgu"/><text x="294" y="${110-guess-3}" class="pqt pqtr">tahmin</text>`;
      if(pts.length>1){const N=pts.length;o+=`<polyline class="pqln" points="${pts.map((p,i)=>`${(28+i/(N-1)*268).toFixed(1)},${(110-p*100).toFixed(1)}`).join(' ')}"/>`;}}
    g.innerHTML=o;$('pqp').textContent=n?'%'+pqPct(h/n):'–';
    $('pqn').textContent=n?`${fmtN(h)} / ${fmtN(n)} ${s.kind==='test'?'pozitif testte gerçekten hasta':'denemede oldu'}${s.kind==='test'?` · ${fmtN(all)} kişi test edildi`:''}`:'henüz deneme yok';$('pqlast').textContent=last||' ';};
  const step=()=>{const r=K.one(s);all++;if(r.count===false){last=r.txt;return;}n++;if(r.hit)h++;if(hist)hist[r.v]++;last=r.txt;
    if(n<=200||n%Math.ceil(n/200)===0)pts.push(h/n);};
  const fin=()=>{if(done||n<min)return;done=true;const near=ng||Math.abs(guess-P*100)<=tol;
    cur.tot+=ng?0:1;if(near&&!ng)cur.ok++;cur.done++;cur.xp+=near?20:8;if(!ng)hit(near);upd();
    const t=ng?`Gerçek olasılık %${pqPct(P)}`:near?`İyi tahmin: gerçek %${pqPct(P)}`:`Gerçek olasılık %${pqPct(P)}, sen %${guess} dedin`;
    bar({fb:{ok:near||ng,t,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  const run=k=>{if(busy)return;busy=true;stage.querySelectorAll('.pqr').forEach(b=>b.disabled=true);
    if(k<=10){for(let i=0;i<k;i++)step();draw();busy=false;stage.querySelectorAll('.pqr').forEach(b=>b.disabled=false);fin();return;}
    let left=k;const tick=()=>{if(!$('pqch')||PQSID!==id)return;const c=Math.min(left,Math.ceil(k/40));for(let i=0;i<c;i++)step();left-=c;draw();
      if(left>0)requestAnimationFrame(tick);else{busy=false;stage.querySelectorAll('.pqr').forEach(b=>b.disabled=false);fin();}};requestAnimationFrame(tick);};
  stage.querySelectorAll('.pqr').forEach(b=>b.onclick=()=>run(+b.dataset.n));
  if(!ng){const gi=$('pqg');gi.oninput=()=>{$('pqgv').textContent='%'+gi.value;};
    $('pqok').onclick=()=>{guess=+gi.value;gi.disabled=true;$('pqok').remove();$('pqgw').classList.add('set');$('pqlab').classList.remove('off');stage.querySelectorAll('.pqr').forEach(b=>b.disabled=false);draw();
      bar({main:{l:`En az ${min} ${s.kind==='test'?'pozitif test':'deneme'} gerekli`,dis:true,on:()=>{}}});};}
  s._skip=()=>{if(!ng&&guess==null){$('pqg').value=s._ans;$('pqok').click();}while(n<min)step();draw();fin();};
  draw();bar({main:{l:ng?`En az ${min} deneme yap`:'Önce tahminini seç',dis:true,on:()=>{}}});};

R.rgen=function(s){const N=s.n||30;let me='';
  const row=a=>`<div class="pqrow">${[...a].map(c=>`<i class="pqco ${c==='T'?'t':'y'}">${c}</i>`).join('')}</div>`;
  const stat=a=>{let L=1,best=a?1:0,sw=0;for(let i=1;i<a.length;i++){if(a[i]===a[i-1]){L++;best=Math.max(best,L);}else{L=1;sw++;}}return{best,sw};};
  const show=()=>{stage.innerHTML=`<h2>${esc(s.q||'Rastgele ol')}</h2><p class="lead">${fmt(s.b||`Kafandan ${N} kez yazı tura at: Y ya da T’ye bas, olabildiğince rastgele olsun.`)}</p>
    <p class="pqcnt"><b>${me.length}</b> / ${N}</p>${row(me)}<div class="pqbs pqyt"><button class="btn ghost" data-c="Y">Yazı (Y)</button><button class="btn ghost" data-c="T">Tura (T)</button></div>`;
    stage.querySelectorAll('.pqyt button').forEach(b=>b.onclick=()=>{me+=b.dataset.c;if(SOUND&&A())tok();me.length>=N?end():show();});
    bar({main:{l:'Rastgele bas',dis:true,on:()=>{}}});};
  const end=()=>{let real='';for(let i=0;i<N;i++)real+=Math.random()<.5?'Y':'T';const a=stat(me),b=stat(real);
    stage.innerHTML=`<h2>Seninki ve gerçek rastgele</h2><p class="lead">Üstte senin dizin, altta bilgisayarın attığı gerçek ${N} atış.</p>
      <p class="pqrl">Senin dizin · en uzun seri <b>${a.best}</b> · yön değişimi <b>${a.sw}</b></p>${row(me)}
      <p class="pqrl">Gerçek rastgele · en uzun seri <b>${b.best}</b> · yön değişimi <b>${b.sw}</b></p>${row(real)}
      <p class="pqnote">${N} gerçek atışta en uzun seri çoğu zaman <b>4–6</b>, yön değişimi <b>${Math.round((N-1)/2)}</b> civarıdır. İnsanlar seriden kaçınır: çok sık değiştirir, 4–5’lik seriyi “rastgele değil” sanıp yazmaz.</p>`;
    cur.done++;cur.xp+=10;upd();bar({fb:{ok:true,t:a.sw>b.sw+3?'Fazla düzenli değiştirdin':a.best<4?'Seriden kaçındın':'Gerçek rastgeleye yakın',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  s._skip=()=>{while(me.length<N)me+=Math.random()<.5?'Y':'T';end();};show();};

R.monty=function(s){const N=s.n||8,T={kal:[0,0],deg:[0,0]};let r=0;
  const tally=()=>`<div class="pqtl"><div><small>Kaldığında</small><b>${T.kal[1]} / ${T.kal[0]}</b> kazandın</div><div><small>Değiştirdiğinde</small><b>${T.deg[1]} / ${T.deg[0]}</b> kazandın</div></div>`;
  const doors=(st,car,pick,open)=>`<div class="pqds">${[0,1,2].map(i=>{const o=open.includes(i);return`<button class="pqd ${o?'open':''} ${i===pick?'pick':''}" data-d="${i}" ${st==='pick'?'':'disabled'}><span>${o?(i===car?'🚗':'🐐'):'🚪'}</span><small>${i+1}</small></button>`;}).join('')}</div>`;
  const round=()=>{const car=pqR(3);
    stage.innerHTML=`<h2>${esc(s.q||'Üç kapı')}</h2><p class="lead">Kapılardan birinin arkasında araba, ikisinde keçi var. Bir kapı seç. (${r+1}. oyun / ${N})</p>${doors('pick',car,-1,[])}${tally()}`;
    bar({main:{l:'Bir kapı seç',dis:true,on:()=>{}}});
    stage.querySelectorAll('.pqd').forEach(b=>b.onclick=()=>{const pick=+b.dataset.d,opts=[0,1,2].filter(i=>i!==pick&&i!==car),op=opts[pqR(opts.length)],other=[0,1,2].find(i=>i!==pick&&i!==op);
      stage.innerHTML=`<h2>Sunucu bir kapı açtı</h2><p class="lead">Sunucu arabanın yerini biliyor ve <b>${op+1}. kapıyı</b> açıp keçiyi gösterdi. Seçimini değiştirir misin?</p>${doors('ask',car,pick,[op])}
        <div class="pqbs"><button class="btn ghost" id="pqk">${pick+1}. kapıda kal</button><button class="btn ghost" id="pqdg">${other+1}. kapıya geç</button></div>${tally()}`;
      bar({main:{l:'Kal ya da değiştir',dis:true,on:()=>{}}});
      const res=sw=>{const fin=sw?other:pick,win=fin===car,k=sw?'deg':'kal';T[k][0]++;if(win)T[k][1]++;r++;win?ding(1):buzz();
        stage.innerHTML=`<h2>${win?'Araba senin! 🚗':'Keçi 🐐'}</h2><p class="lead">${sw?'Değiştirdin':'Kaldın'}; araba ${car+1}. kapıdaydı.</p>${doors('end',car,fin,[0,1,2])}${tally()}`;
        if(r>=N)over();else bar({main:{l:'Yeni oyun',on:round}});};
      $('pqk').onclick=()=>res(false);$('pqdg').onclick=()=>res(true);});};
  const over=()=>{cur.done++;cur.xp+=15;upd();bar({fb:{ok:true,t:`${N} oyun bitti`,x:fmt(s.ex||'Az oyunda şans karışır. Bir sonraki adımda 1000 kez oynatacağız.')},main:{l:'Devam',on:next}});};
  s._skip=()=>{r=N;over();};round();};

HERO.prob={html:()=>`<div class="hpq"><div class="pqds"><span class="pqd"><span>🚪</span></span><span class="pqd open"><span>🐐</span></span><span class="pqd"><span>🚪</span></span></div><p>Değiştirir misin?</p></div>`,bind:()=>{}};
/* pqgrid  the 36 outcomes of two dice as a 6×6 board; tap every outcome that satisfies the rule, the share is k/36.
           rule sum (s.v), six (at least one 6), hit (tavla: a checker s.v points away is hit: one die, the sum, or a double
           moved up to four times; points in between are open)
   pqtree  natural frequencies: of s.N people fill in sick, sick & positive, healthy, healthy & positive, all positives, share */
/*PQXCORE*/
function pqxOk(rule,v,a,b){if(rule==='sum')return a+b===v;if(rule==='six')return a===6||b===6;
  if(rule==='hit'){if(a===v||b===v)return true;if(a!==b)return a+b===v;for(let k=2;k<=4;k++)if(a*k===v)return true;return false;}return false;}
function pqxSet(rule,v){const r=[];for(let a=1;a<=6;a++)for(let b=1;b<=6;b++)if(pqxOk(rule,v,a,b))r.push(a*10+b);return r;}
function pqfVals(s){const sick=Math.round(s.N*s.prev),sp=Math.round(sick*s.sens),hl=s.N-sick,hp=Math.round(hl*s.fp),pos=sp+hp;return {sick,sp,hl,hp,pos,share:Math.round(sp/pos*100)};}
/*PQXCORE-END*/
const PQXF=['⚀','⚁','⚂','⚃','⚄','⚅'];
R.pqgrid=function(s){const ans=pqxSet(s.rule,s.v),A=new Set(ans);let on=new Set(),tries=0,show=false;s._ans=ans;
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="pqx" id="pqx"></div><p class="pqxc" id="pqxc"></p>`;
  const draw=()=>{let h='<div class="pqxh"></div>'+PQXF.map(f=>`<div class="pqxh">${f}</div>`).join('');
    for(let a=1;a<=6;a++){h+=`<div class="pqxh">${PQXF[a-1]}</div>`;for(let b=1;b<=6;b++){const k=a*10+b,o=on.has(k),cls=show?(o&&A.has(k)?'y':o?'x':A.has(k)?'m':''):o?'on':'';h+=`<button class="pqxb ${cls}" data-k="${k}">${a}·${b}</button>`;}}
    $('pqx').innerHTML=h;$('pqxc').innerHTML=`İşaretli: <b>${on.size}</b> / 36 = <b>%${fmtN(Math.round(on.size/36*1000)/10)}</b>`;
    $('pqx').querySelectorAll('.pqxb').forEach(b=>b.onclick=()=>{if(show)return;const k=+b.dataset.k;on.has(k)?on.delete(k):on.add(k);draw();});};
  const check=()=>{tries++;const miss=ans.filter(k=>!on.has(k)).length,extra=[...on].filter(k=>!A.has(k)).length;
    if(!miss&&!extra){show=true;draw();if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:`${ans.length} / 36 = %${fmtN(Math.round(ans.length/36*1000)/10)}`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();if(tries>=3){show=true;draw();}
    bar({fb:{ok:false,t:'Sayım tutmadı',x:[miss?`${miss} uygun sonuç eksik.`:'',extra?`${extra} işaret kurala uymuyor.`:''].join(' ')+(tries>=2&&s.hint?' '+fmt(s.hint):'')+(tries>=3?' Yeşil doğru, kırmızı fazla, sarı eksik.':'')},alt:tries>=2?{l:'Şimdilik geç',on:pass}:null,main:{l:tries>=3?'Devam':'Kontrol et',on:tries>=3?pass:check}});};
  draw();bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{on=new Set(ans);draw();check();};};
R.pqtree=function(s){const V=pqfVals(s),F=[['sick','Hasta'],['sp','Pozitif (hasta)'],['hl','Sağlıklı'],['hp','Yanlış pozitif'],['pos','Pozitiflerin toplamı'],['share','Hasta olanların yüzdesi']];let tries=0;s._ans=V;
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="pqf"><div class="pqfroot">${fmtN(s.N)} kişi</div>
    <div class="pqf2">${[['sick','sp'],['hl','hp']].map(([a,b])=>`<div class="pqfcol"><label>${a==='sick'?'Hasta':'Sağlıklı'}<input id="pqf_${a}" inputmode="numeric" autocomplete="off"></label><span class="pqfar">↓ testi pozitif</span><label>${a==='sick'?'Pozitif':'Yanlış pozitif'}<input id="pqf_${b}" inputmode="numeric" autocomplete="off"></label></div>`).join('')}</div>
    <label class="pqfw">Testi pozitif olanların toplamı<input id="pqf_pos" inputmode="numeric" autocomplete="off"></label>
    <label class="pqfw">Pozitiflerin yüzde kaçı gerçekten hasta?<span class="pqfpc"><input id="pqf_share" inputmode="numeric" autocomplete="off"> %</span></label></div>`;
  const rd=k=>{const x=$('pqf_'+k).value.replace(',','.').trim();return x===''?NaN:+x;};
  const check=()=>{tries++;const bad=[];
    for(const [k,l] of F){const v=rd(k),tol=k==='share'?1:k==='hp'||k==='pos'?1:0,ok=Math.abs(v-V[k])<=tol;$('pqf_'+k).classList.toggle('bad',!ok);$('pqf_'+k).classList.toggle('good',ok);if(!ok)bad.push(l);}
    if(!bad.length){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:`Pozitiflerin %${V.share}’i hasta`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();
    bar({fb:{ok:false,t:'Bazı kutular tutmadı',x:esc(bad.join(', '))+'.'+(tries>=2?` İpucu: hasta = ${fmtN(s.N)} × ${fmtN(s.prev)}; yanlış pozitif = sağlıklı × ${fmtN(s.fp)}.`:'')+(tries>=3?` Cevaplar: ${V.sick}, ${V.sp}, ${V.hl}, ${V.hp}, ${V.pos}, %${V.share}.`:'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
  bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{for(const [k] of F)$('pqf_'+k).value=V[k];check();};};
