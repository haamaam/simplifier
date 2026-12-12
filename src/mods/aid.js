/* ── first aid & scenarios ─────────────────────────────────────────────────
     cpr    tap the chest n times; live rate gauge; pass when the average is in [lo,hi] and most
            intervals are too (guide: a soft 110/min click to follow)
     spot   tap the right place on a drawing (target circle in the drawing's own units)
     scene  a branching situation: each node has text, a picture and choices; a wrong choice shows
            its consequence and stays, a right one moves on (go) until 'end'. Reusable for any
            "what do you do now?" story: first aid, negotiation, scams, rights.                   */
const FIG={
 torso:`<svg viewBox="0 0 200 260" class="fig"><path d="M40 40 Q100 10 160 40 L178 120 Q170 200 150 250 L50 250 Q30 200 22 120 Z" fill="#f1c7a6" stroke="#b98a6a" stroke-width="2"/>
  <circle cx="100" cy="20" r="0" /><path d="M100 50 V150" stroke="#d8a888" stroke-width="3"/><path d="M60 70 Q100 82 140 70 M56 95 Q100 110 144 95 M56 120 Q100 136 144 120" fill="none" stroke="#e0b394" stroke-width="2"/>
  <circle cx="70" cy="100" r="4" fill="#c98a70"/><circle cx="130" cy="100" r="4" fill="#c98a70"/><circle cx="100" cy="200" r="4" fill="#c98a70"/>
  <path d="M90 152 Q100 160 110 152" fill="none" stroke="#c98a70" stroke-width="2"/><text x="100" y="244" text-anchor="middle" font-size="11" fill="#8a6a50">göbek: alttaki nokta</text></svg>`,
 baby:`<svg viewBox="0 0 200 260" class="fig"><ellipse cx="100" cy="150" rx="70" ry="95" fill="#f6d2b6" stroke="#c99a7a" stroke-width="2"/>
  <circle cx="72" cy="105" r="4" fill="#d39a80"/><circle cx="128" cy="105" r="4" fill="#d39a80"/><path d="M72 105 H128" stroke="#e8b89c" stroke-dasharray="4 4"/><path d="M100 80 V160" stroke="#e3b090" stroke-width="2"/><circle cx="100" cy="195" r="4" fill="#d39a80"/></svg>`,
 arm:`<svg viewBox="0 0 200 260" class="fig"><path d="M70 10 Q60 120 80 250 L130 250 Q140 120 130 10 Z" fill="#f1c7a6" stroke="#b98a6a" stroke-width="2"/>
  <path d="M100 150 l-10 18 m10 -18 l10 18" stroke="#b3261e" stroke-width="3"/><circle cx="100" cy="160" r="12" fill="rgba(179,38,30,.35)"/><text x="100" y="20" text-anchor="middle" font-size="11" fill="#8a6a50">omuz</text><text x="100" y="244" text-anchor="middle" font-size="11" fill="#8a6a50">el</text></svg>`};
function cprGauge(){return `<svg viewBox="0 0 200 120" class="gauge"><path d="M20 110 A80 80 0 0 1 180 110" fill="none" stroke="var(--line)" stroke-width="16"/>
  <path id="gz" fill="none" stroke="var(--ok)" stroke-width="16"/><line id="gn" x1="100" y1="110" x2="100" y2="40" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/><circle cx="100" cy="110" r="7" fill="var(--ink)"/>
  <text x="20" y="128" font-size="11" text-anchor="middle" fill="currentColor">60</text><text x="180" y="128" font-size="11" text-anchor="middle" fill="currentColor">160</text></svg>`;}
const gA=v=>Math.PI*(1-(Math.max(60,Math.min(160,v))-60)/100),gP=v=>[100+80*Math.cos(gA(v)),110-80*Math.sin(gA(v))];
const AIDR={
 cpr(s){const n=s.n||30,lo=s.lo||100,hi=s.hi||120;let ts=[],done=false,iv=0,tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="cpr"><div class="gwrap">${cprGauge()}<output id="rate">–</output><span class="unit">bası/dk</span></div>
     <button class="chest" id="ch" aria-label="Göğüs: buraya bas">${FIG.torso}<span class="hands" id="hd"></span></button><p class="cnt2" id="cn">0 / ${n}</p></div>`;
   const [x1,y1]=gP(lo),[x2,y2]=gP(hi);$('gz').setAttribute('d',`M${x1} ${y1} A80 80 0 0 1 ${x2} ${y2}`);
   if(s.guide){iv=setInterval(()=>{if(!$('ch')){clearInterval(iv);return;}if(SOUND&&A())click(ac.currentTime+0.005,false,ac.destination,true);$('hd').classList.remove('g');void $('hd').offsetWidth;$('hd').classList.add('g');},60000/110);tmr=iv;}
   const rateOf=a=>{const d=[];for(let i=1;i<a.length;i++)d.push(a[i]-a[i-1]);return d;};
   const press=e=>{if(e)e.preventDefault();if(done)return;const t=performance.now();ts.push(t);const hd=$('hd');hd.classList.remove('p');void hd.offsetWidth;hd.classList.add('p');
     const d=rateOf(ts.slice(-5));if(d.length){const r=Math.round(60000/(d.reduce((a,b)=>a+b,0)/d.length)),[x,y]=gP(r);$('gn').setAttribute('x2',x);$('gn').setAttribute('y2',y);
       $('rate').textContent=r;$('rate').className=r<lo?'slow':r>hi?'fast':'good';}
     $('cn').textContent=`${ts.length} / ${n}`;if(ts.length>=n)finish2();};
   const finish2=()=>{done=true;clearInterval(iv);tries++;const d=rateOf(ts).slice(1),rates=d.map(x=>60000/x),avg=Math.round(rates.reduce((a,b)=>a+b,0)/rates.length),inr=rates.filter(r=>r>=lo-3&&r<=hi+3).length/rates.length;
     const ok=avg>=lo&&avg<=hi&&inr>=0.6;
     if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.xp+=25;cur.done++;hit(true);upd();bar({fb:{ok:true,t:'Ritim tam yerinde!',x:`Ortalama ${avg}/dk, basıların %${Math.round(inr*100)}’i hedefte. ${fmt(s.ex||'')}`},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;buzz();
     bar({fb:{ok:false,t:avg<lo?'Biraz yavaş':avg>hi?'Biraz hızlı':'Tempo dalgalı',x:`Ortalama ${avg}/dk, hedef ${lo}–${hi}. ${avg<lo?'Daha hızlı ve kararlı bas.':avg>hi?'Acele etme: her basıdan sonra göğsün tamamen geri gelmesine izin ver.':'Sabit bir ritim tut; içinden “bir-ve-iki-ve” say.'}`},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:()=>{ts=[];done=false;$('cn').textContent=`0 / ${n}`;$('rate').textContent='–';$('rate').className='';bar({main:{l:'Göğse bas',dis:true,on:()=>{}}});}}});};
   $('ch').addEventListener('pointerdown',press);CPRKEY=press;
   bar({main:{l:'Göğse bas',dis:true,on:()=>{}}});},
 spot(s){let done=false,tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="spot" id="sp">${FIG[s.fig]}<i class="mark" id="mk" hidden></i><i class="tgt2" id="tg" hidden></i></div>`;
   const box=$('sp'),svg=box.querySelector('svg'),[tx,ty,tr]=s.target;
   const place=(el,x,y,r)=>{const b=svg.getBoundingClientRect(),k=b.width/200;el.style.left=(x*k)+'px';el.style.top=(y*k)+'px';if(r){el.style.width=el.style.height=(2*r*k)+'px';}el.hidden=false;};
   svg.addEventListener('click',e=>{if(done)return;const b=svg.getBoundingClientRect(),k=200/b.width,x=(e.clientX-b.left)*k,y=(e.clientY-b.top)*k;tries++;
     place($('mk'),x,y);const ok=Math.hypot(x-tx,y-ty)<=tr;
     if(ok){done=true;place($('tg'),tx,ty,tr);if(tries===1){cur.tot++;cur.ok++;}cur.xp+=15;cur.done++;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;buzz();if(tries>=2)place($('tg'),tx,ty,tr);
     bar({fb:{ok:false,t:'Biraz daha',x:fmt(s.miss||'')+(tries>=2?' Doğru bölge işaretlendi.':'')},main:{l:'Tekrar dokun',dis:true,on:()=>{}}});});
   bar({main:{l:'Resme dokun',dis:true,on:()=>{}}});},
 scene(s){let id=s.start||'a',mistakes=0,first=true;
   const show=(note)=>{const N=s.nodes[id];
     stage.innerHTML=`${s.kicker?`<p class="kicker">${esc(s.kicker)}</p>`:''}<h2>${esc(s.h)}</h2><div class="scn">${N.time?`<span class="stime">${esc(N.time)}</span>`:''}${N.img?`<div class="simg">${esc(N.img)}</div>`:''}${note?`<p class="snote">${fmt(note)}</p>`:''}<p class="stxt">${fmt(N.t)}</p></div>
       <div class="opts">${N.o.map((c,i)=>`<button class="opt" data-i="${i}">${esc(c.l)}</button>`).join('')}</div><p class="note" id="sx"></p>`;
     bar({main:{l:'Bir seçenek seç',dis:true,on:()=>{}}});
     stage.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{const c=N.o[+b.dataset.i];
       if(c.bad){mistakes++;first=false;b.classList.add('wrong');b.disabled=true;buzz();$('sx').innerHTML='<b>Olmaz:</b> '+fmt(c.bad);return;}
       b.classList.add('right');ding(1);
       if(c.go==='end'||!c.go){if(first){cur.tot++;cur.ok++;}else cur.tot++;cur.xp+=Math.max(5,25-mistakes*5);cur.done++;upd();
         bar({fb:{ok:true,t:mistakes?`Tamamlandı, ${mistakes} yanlış karar`:'Kusursuz müdahale!',x:fmt((c.ok?c.ok+' ':'')+(s.ex||''))},main:{l:'Devam',on:next}});return;}
       id=c.go;bar({main:{l:'Devam',on:()=>show(c.ok)}});});};
   show();}
};
let CPRKEY=null;
document.addEventListener('keydown',e=>{if(e.code==='Space'&&$('ch')&&CPRKEY&&!e.repeat){e.preventDefault();CPRKEY();}});
Object.assign(R,AIDR);
HERO.aid={html:()=>`<div class="haid">${FIG.torso}<span class="hands g"></span></div>`,bind:()=>{}};
