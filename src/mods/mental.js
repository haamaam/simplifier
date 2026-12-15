/* ── mental math ───────────────────────────────────────────────────────────
     drill  a run of s.n generated problems (s.kind), typed on an on-screen keypad (or the
            keyboard). s.need right answers pass; s.tol = relative tolerance (cart).
            s.bench 'start'|'end': stores / compares the average seconds per problem.
     chain  one problem worked in written steps: s.parts [{l, a}]; s.area [a,b,c] draws (a+b)×c
            as a rectangle whose two cells fill in as the first two rows are answered.
     bot: s._k = index of the current problem / row, s._ans = its answer.            */
const mmN=n=>(+n).toLocaleString('tr-TR');
const mmR=(a,b)=>a+Math.floor(Math.random()*(b-a+1));
const mmP=a=>a[Math.floor(Math.random()*a.length)];
const MMSUF={4:'ü',5:'i',8:'i',10:'u',12:'si',15:'i',16:'sı',20:'si',24:'ü',25:'i',30:'u',32:'si',40:'ı',50:'si'};
const MMITEM=['Ekmek','Süt','Peynir','Domates','Yumurta','Makarna','Zeytin','Çay','Elma','Deterjan','Yoğurt','Pirinç','Tavuk','Kahve'];
const MMGEN={
  add2:()=>{let a,b;do{a=mmR(23,89);b=mmR(14,79);}while(a%10+b%10<10||a%10===0||b%10===0);return {q:`${a} + ${b}`,a:a+b};},
  sub2:()=>{let a,b;do{a=mmR(51,98);b=mmR(12,49);}while(a%10>=b%10);return {q:`${a} − ${b}`,a:a-b};},
  tbl:()=>{const a=mmR(6,9),b=mmR(6,9);return {q:`${a} × ${b}`,a:a*b};},
  mul1:()=>{let a;do a=mmR(13,98);while(a%10===0);const b=mmR(3,9);return {q:`${a} × ${b}`,a:a*b};},
  addnear:()=>{const b=mmP([19,29,39,49,59,28,38,98,99,199,198]),a=b>90?mmR(112,486):mmR(23,78);return {q:`${a} + ${b}`,a:a+b};},
  change:()=>{const t=mmP([100,1000,1000,500,200]);let x;do x=mmR(Math.ceil(t*0.12),t-3);while(x%10===0);return {q:`${mmN(t)} − ${mmN(x)}`,a:t-x};},
  x11:()=>{let a;do a=mmR(12,98);while(a%10===0);return {q:`${a} × 11`,a:a*11};},
  sq5:()=>{const d=mmR(1,9);return {q:`${d}5²`,a:(d*10+5)**2};},
  x5:()=>{const a=Math.random()<0.6?mmR(14,98):mmR(112,348);return {q:`${a} × 5`,a:a*5};},
  near:()=>{const b=mmP([19,29,39,49,98,99,101,102,199]),c=mmR(3,9);return Math.random()<0.5?{q:`${b} × ${c}`,a:b*c}:{q:`${c} × ${b}`,a:b*c};},
  pct:()=>{if(Math.random()<0.3){const p=mmP([4,8,12,16,24,32]),n=mmP([25,50]);return {q:`${n} TL’nin %${p}’${MMSUF[p]}`,a:p*n/100};}
    const p=mmP([10,5,15,20,25,50]),n=mmR(3,24)*20;return {q:`${n} TL’nin %${p}’${MMSUF[p]}`,a:n*p/100};},
  disc:()=>{const p=mmP([10,20,25,30,40,50]),n=mmR(4,60)*20;return {q:`${mmN(n)} TL, %${p} indirim`,sub:'İndirimli fiyat kaç TL?',a:n*(100-p)/100};},
  cart:()=>{const it=MMITEM.slice().sort(()=>Math.random()-0.5).slice(0,5).map(n=>[n,mmR(4,89)+mmP([0.9,0.5,0.75,0.95,0.25,0.9])]),tot=it.reduce((a,x)=>a+x[1],0);
    return {html:`<div class="mrc">${it.map(([n,p])=>`<div><span>${n}</span><b>${p.toFixed(2).replace('.',',')}</b></div>`).join('')}<div class="mrt"><span>Toplam</span><b>?</b></div></div>`,a:Math.round(tot),sub:'Yaklaşık kaç TL? (%5 pay)'};},
};
MMGEN.base=()=>MMGEN[mmP(['add2','sub2','tbl','mul1'])]();
MMGEN.mix=()=>MMGEN[mmP(['addnear','change','x11','sq5','x5','near','pct','mul1'])]();
const MMKEY='simplifier-mm-bench',mmS=x=>x.toFixed(1).replace('.',',');
const mmB=k=>k==='del'?'<button class="kp kx" data-k="del" aria-label="Sil">⌫</button>':k==='ok'?'<button class="kp ko" data-k="ok" aria-label="Gönder">✓</button>':`<button class="kp" data-k="${k}">${k}</button>`;
const mmPad=wide=>`<div class="kpd${wide?' kw':''}" id="kpd">${(wide?[1,2,3,4,5,'del',6,7,8,9,0,'ok']:[1,2,3,4,5,6,7,8,9,'del',0,'ok']).map(mmB).join('')}</div>`;
let MMSID=0;
/* keypad + keyboard input; returns nothing, calls key(k) while this step is on the page */
function mmBind(id,key){$('kpd').querySelectorAll('.kp').forEach(b=>b.onclick=()=>{if(id===MMSID)key(b.dataset.k);});
  const kd=e=>{if(id!==MMSID||!$('kpd')){document.removeEventListener('keydown',kd);return;}
    if(/^[0-9]$/.test(e.key))key(e.key);else if(e.key==='Backspace')key('del');else if(e.key==='Enter'){e.preventDefault();key('ok');}};
  document.addEventListener('keydown',kd);}
R.drill=function(s){const id=++MMSID,n=s.n||10,need=s.need||Math.ceil(n*0.7),gen=MMGEN[s.kind]||MMGEN.base;let tries=0;
  const run=()=>{tries++;let k=0,right=0,buf='',t0=0,lock=false,P=null;const times=[],marks=[];
    stage.innerHTML=`<h2>${esc(s.h||'Hız turu')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="mmw"><div class="mmtop"><span class="mdots" id="mdo"></span><span class="mtm" id="mt">0,0 sn</span></div><div class="mq" id="mq"></div><div class="msub" id="msb"></div><div class="ma" id="ma"></div></div>${mmPad()}`;
    const dots=()=>{$('mdo').innerHTML=Array.from({length:n},(_,i)=>`<i class="${i<marks.length?(marks[i]?'mg':'mb'):i===k?'mc':''}"></i>`).join('');};
    const show=()=>{P=gen();s._ans=P.a;s._k=k;buf='';lock=false;$('mq').innerHTML=P.html||esc(P.q);$('mq').className='mq'+(P.html?' rc':'');$('msb').textContent=P.sub||'';$('ma').textContent='';$('ma').className='ma';dots();t0=performance.now();
      bar({main:{l:`Soru ${k+1} / ${n}`,dis:true,on:()=>{}}});};
    const tick=setInterval(()=>{if(id!==MMSID||!$('mt')){clearInterval(tick);return;}if(!lock)$('mt').textContent=mmS((performance.now()-t0)/1000)+' sn';},100);
    const done=()=>{clearInterval(tick);s._k=-1;const avg=times.reduce((a,b)=>a+b,0)/times.length,ok=right>=need;let cmp='';
      let B={};try{B=JSON.parse(localStorage.getItem(MMKEY)||'{}')||{};}catch(e){}
      if(s.bench==='start'&&ok&&!B.start){B.start=avg;}
      if(s.bench==='end'&&ok){if(B.start){const f=Math.round((1-avg/B.start)*100);cmp=f>0?`İlk ölçümde soru başına <b>${mmS(B.start)} sn</b> harcıyordun, şimdi <b>${mmS(avg)} sn</b>: <b>%${f} daha hızlısın.</b>`:`İlk ölçümde ${mmS(B.start)} sn, şimdi ${mmS(avg)} sn. Hız birkaç gün düzenli pratikle gelir; doğruluk zaten yerinde.`;}B.end=avg;}
      try{localStorage.setItem(MMKEY,JSON.stringify(B));}catch(e){}
      $('mq').className='mq mres';$('mq').innerHTML=`${right} / ${n} <small>doğru</small>`;$('msb').innerHTML=`Soru başına ortalama <b>${mmS(avg)} sn</b>`;$('ma').innerHTML=cmp;$('ma').className='ma mcmp';$('mt').textContent='';$('kpd').hidden=true;dots();
      if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
      if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:`${need} doğru gerekiyordu`,x:'Acele etme: önce doğru, hız sonra gelir. Yeni sorularla bir tur daha.'},alt:tries>=2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeni tur',on:run}});};
    const key=c=>{if(lock)return;
      if(c==='del'){buf=buf.slice(0,-1);}else if(c==='ok'){if(!buf)return;lock=true;const v=+buf,t=(performance.now()-t0)/1000,good=s.tol?Math.abs(v-P.a)<=P.a*s.tol:v===P.a;
        times.push(t);marks.push(good);if(good)right++;$('mt').textContent=mmS(t)+' sn';
        $('ma').className='ma '+(good?'mgd':'mbd');$('ma').textContent=good?(s.tol&&v!==P.a?`✓ tam: ${mmN(P.a)}`:`✓ ${mmN(v)}`):`${mmN(v)} ✗ doğrusu ${mmN(P.a)}`;
        if(good){if(SOUND&&A())tok();}else buzz();k++;dots();
        setTimeout(()=>{if(id!==MMSID)return;if(k>=n)done();else show();},good?(s.tol?900:380):1500);return;}
      else if(buf.length<6)buf+=c;$('ma').textContent=buf?mmN(buf):'';};
    mmBind(id,key);show();};
  run();};
function mmArea(s){const [a,b,c]=s.area,W=280,wa=Math.max(70,Math.min(W-70,W*a/(a+b))),H=70;
  return `<svg class="marea" viewBox="-6 -22 ${W+30} ${H+30}"><text x="${wa/2}" y="-8" text-anchor="middle">${a}</text><text x="${wa+(W-wa)/2}" y="-8" text-anchor="middle">${b}</text>
    <rect id="mc0" x="0" y="0" width="${wa}" height="${H}" rx="6"/><rect id="mc1" x="${wa}" y="0" width="${W-wa}" height="${H}" rx="6"/>
    <text x="${wa/2}" y="${H/2+6}" text-anchor="middle" id="mt0" class="mct">${a} × ${c}</text><text x="${wa+(W-wa)/2}" y="${H/2+6}" text-anchor="middle" id="mt1" class="mct">${b} × ${c}</text>
    <text x="${W+4}" y="${H/2+5}" class="mside">${c}</text></svg>`;}
R.chain=function(s){const id=++MMSID,P=s.parts;let k=0,buf='',miss=0,first=true;
  stage.innerHTML=`<h2>${esc(s.h||'Adım adım')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="mmw mch"><div class="mq${s.q.length>11?' sm':''}">${esc(s.q)}</div>${s.area?mmArea(s):''}<div class="mhrows">${P.map((p,i)=>`<div class="mhrow" id="mr${i}"><span>${esc(p.l)}</span><b id="mv${i}"></b></div>`).join('')}</div><p class="note" id="mh"></p></div>${mmPad(1)}`;
  const focus=()=>{P.forEach((_,i)=>$('mr'+i).classList.toggle('cur',i===k));s._k=k;s._ans=k<P.length?P[k].a:null;$('mv'+k).textContent='?';};
  bar({main:{l:'Satırları doldur',dis:true,on:()=>{}}});
  const key=c=>{if(k>=P.length)return;
    if(c==='del')buf=buf.slice(0,-1);
    else if(c==='ok'){if(!buf)return;const v=+buf;
      if(v===P[k].a){$('mr'+k).classList.add('done');$('mv'+k).textContent=mmN(v);if(s.area&&k<2){$('mc'+k).classList.add('on');$('mt'+k).textContent=mmN(v);}
        if(SOUND&&A())tok();k++;buf='';miss=0;$('mh').textContent='';
        if(k>=P.length){P.forEach((_,i)=>$('mr'+i).classList.remove('cur'));s._k=-1;cur.tot++;if(first){cur.ok++;hit(true);}else ding(0);cur.done++;upd();
          bar({fb:{ok:true,t:first?cheer():'Tamam!',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
        focus();return;}
      first=false;miss++;buf='';buzz();const r=$('mr'+k);r.classList.remove('shk');void r.offsetWidth;r.classList.add('shk');$('mv'+k).textContent='?';
      if(miss>=2)$('mh').innerHTML=`İpucu: ${esc(P[k].l)} = <b>${mmN(P[k].a)}</b>`;return;}
    else if(buf.length<6)buf+=c;
    $('mv'+k).textContent=buf?mmN(buf):'?';};
  mmBind(id,key);focus();};
HERO.mental={html:()=>`<div class="hmm"><div class="hmq">47 × 6</div><div class="hmr"><span>40 × 6 = <b>240</b></span><span>7 × 6 = <b>42</b></span></div><div class="hma">= 282</div><div class="hmt">⏱ 2,8 sn</div></div>`,bind:()=>{}};
