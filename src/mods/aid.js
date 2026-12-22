/* ── first aid & scenarios ─────────────────────────────────────────────────
     cpr    tap the chest n times; live rate gauge; pass when the average is in [lo,hi] and most
            intervals are too (guide: a soft 110/min click to follow)
     spot   tap the right place on a drawing (target circle in the drawing's own units)
     scene  a branching situation: each node has text, a picture and choices; a wrong choice shows
            its consequence and stays, a right one moves on (go) until 'end'. Reusable for any
            "what do you do now?" story: first aid, negotiation, scams, rights.                   */
const FIG={
 torso:`<svg viewBox="0 0 200 260" class="fig"><rect x="84" y="0" width="32" height="34" rx="8" fill="#e5b691"/><path d="M84 26 Q60 34 34 38 Q12 44 8 78 L2 170 L26 172 L36 96 L40 250 L160 250 L164 96 L174 172 L198 170 L192 78 Q188 44 166 38 Q140 34 116 26 Z" fill="#f1c7a6" stroke="#b98a6a" stroke-width="2"/>
  <path d="M52 48 Q78 44 96 54 M148 48 Q122 44 104 54" fill="none" stroke="#d3a07c" stroke-width="3" stroke-linecap="round"/><path d="M100 60 V146" stroke="#dcae8c" stroke-width="5" stroke-linecap="round"/><path d="M100 146 Q82 152 62 176 M100 146 Q118 152 138 176" fill="none" stroke="#dcae8c" stroke-width="3" stroke-linecap="round"/>
  <circle cx="68" cy="104" r="3" fill="#c98a70"/><circle cx="132" cy="104" r="3" fill="#c98a70"/><path d="M97 206 q3 6 6 0" fill="none" stroke="#b9805e" stroke-width="3" stroke-linecap="round"/><path d="M40 238 H160 V250 H40Z" fill="#4a5a78"/><text x="124" y="211" font-size="11" fill="#8a6a50">göbek</text><text x="106" y="150" font-size="10" fill="#8a6a50">kaburga ucu</text></svg>`,
 baby:`<svg viewBox="0 0 200 260" class="fig"><g fill="#f6d2b6" stroke="#c99a7a" stroke-width="2"><path d="M62 104 L26 140 q-8 12 6 18 L70 132Z"/><path d="M138 104 L174 140 q8 12 -6 18 L130 132Z"/><rect x="60" y="92" width="80" height="118" rx="34"/><circle cx="100" cy="52" r="42"/></g><path d="M62 178 H138 V200 Q100 226 62 200Z" fill="#fff" stroke="#cbbfae"/><path d="M80 14 Q100 2 120 14" fill="none" stroke="#c9a07a" stroke-width="7" stroke-linecap="round"/><path d="M80 52 h10 M110 52 h10 M92 72 q8 5 16 0" fill="none" stroke="#7a5a48" stroke-width="2.5" stroke-linecap="round"/><circle cx="82" cy="112" r="3" fill="#d39a80"/><circle cx="118" cy="112" r="3" fill="#d39a80"/><path d="M100 98 V146" stroke="#e3b090" stroke-width="4" stroke-linecap="round"/><circle cx="100" cy="164" r="2.5" fill="#c98a70"/></svg>`,
 arm:`<svg viewBox="0 0 200 260" class="fig"><path d="M70 10 Q60 120 80 250 L130 250 Q140 120 130 10 Z" fill="#f1c7a6" stroke="#b98a6a" stroke-width="2"/>
  <path d="M100 150 l-10 18 m10 -18 l10 18" stroke="#b3261e" stroke-width="3"/><circle cx="100" cy="160" r="12" fill="rgba(179,38,30,.35)"/><text x="100" y="20" text-anchor="middle" font-size="11" fill="#8a6a50">omuz</text><text x="100" y="244" text-anchor="middle" font-size="11" fill="#8a6a50">el</text></svg>`};
function cprGauge(){return `<svg viewBox="0 0 200 120" class="gauge"><path d="M20 110 A80 80 0 0 1 180 110" fill="none" stroke="var(--line)" stroke-width="16"/>
  <path id="gz" fill="none" stroke="var(--ok)" stroke-width="16"/><line id="gn" x1="100" y1="110" x2="100" y2="40" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/><circle cx="100" cy="110" r="7" fill="var(--ink)"/>
  <text x="20" y="128" font-size="11" text-anchor="middle" fill="currentColor">60</text><text x="180" y="128" font-size="11" text-anchor="middle" fill="currentColor">160</text></svg>`;}
const gA=v=>Math.PI*(1-(Math.max(60,Math.min(160,v))-60)/100),gP=v=>[100+80*Math.cos(gA(v)),110-80*Math.sin(gA(v))];
const AIDR={
 cpr(s){const n=s.n||30,lo=s.lo||100,hi=s.hi||120;let ts=[],done=false,iv=0,tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="cpr"><div class="gwrap">${cprGauge()}<output id="rate">–</output><span class="unit">bası/dk</span></div>
     <button class="chest" id="ch" aria-label="Göğüs: buraya bas">${FIG[s.fig||'torso']}<span class="hands" id="hd"></span></button><p class="cnt2" id="cn">0 / ${n}</p></div>`;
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
/* basi: hold firm pressure on a bleeding arm for s.sn seconds without letting go */
R.basi=s=>{const N=s.sn||12;let p=0,on=false,last=0,kan=0,done=false,kac=0;cancelAnimationFrame(raf);
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="dofw anw"><canvas id="anc" width="480" height="290" role="img" aria-label="Kanayan kol" style="touch-action:none"></canvas></div><button class="btn dkb" id="bsb">Basılı tut: bezle bastır</button><p class="note" id="bsn" aria-live="polite">Kan akıyor.</p>`;
  const draw=t=>{const x=hi2('anc');if(!x)return;panelBg(x,480,290);x.save();x.translate(240,150);ACT.kolu(x,{bez:on||done?1:p>0?1:0,bas:on?1:0,kan:on?Math.max(0,0.25-p/N*0.25):1,T:t/1000,O:1});x.restore();const k=Math.floor(kan);for(let i=0;i<Math.min(26,k);i++)aE(x,'#b3261e',210+(i*47)%90,238+(i*13)%30,5+(i%3)*2);
    aR(x,40,24,400,16,8,'#e4d8c8');aR(x,40,24,Math.max(16,400*p/N),16,8,'#2f9a3a');};
  const loop=n=>{if(!$('bsb')||done)return;raf=requestAnimationFrame(loop);const dt=last?Math.min(0.1,Math.max(0,(n-last)/1000)):0;last=n;if(on){p+=dt;$('bsn').innerHTML=p<N*0.4?'Bez kana bulandı. <b>Kaldırma</b>, bastırmaya devam et.':p<N*0.75?'Yavaşladı. Kolun yoruldu; ağırlığını ver.':'Neredeyse durdu…';if(p>=N)bit();}else kan+=dt*3;draw(n);};
  const bit=()=>{done=true;on=false;draw(0);$('bsb').disabled=true;cur.tot++;if(!kac)cur.ok++;cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:kac?`Durdu. ${kac} kez bıraktın`:'Hiç bırakmadan durdurdun',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  const B=$('bsb');B.addEventListener('pointerdown',e=>{e.preventDefault();if(!done)on=true;});const rel=()=>{if(on&&!done){on=false;if(p>0.6){kac++;$('bsn').innerHTML='<b>Bıraktın:</b> oluşan pıhtı koptu, kan yeniden akıyor. Baştan.';p=0;buzz();}}};for(const e of ['pointerup','pointercancel','pointerleave'])B.addEventListener(e,rel);B.addEventListener('contextmenu',e=>e.preventDefault());
  B.addEventListener('keydown',e=>{if((e.key===' '||e.key==='Enter')&&!e.repeat&&!done)on=true;});B.addEventListener('keyup',rel);
  bar({main:{l:'Kan durunca devam',dis:true,on:()=>{}}});s._auto=()=>{p=N;bit();};raf=requestAnimationFrame(loop);};
/* yatan: a person lying on the ground, head left. yan 0 on the back … 1 recovery position; agiz 1 mouth open; bacak 0..1 legs raised; c shirt */
ACT.yatan=(x,a)=>{const sk=SKIN[a.ten]||SKIN.a,c=a.c||'#6b7f9a',y=a.yan||0,b=a.bacak||0,pc='#33353d';
  if(y>0.5){aL(x,sk,8,[[-46,-14],[-70,-34],[-56,-46]]);aR(x,-52,-34,72,32,12,c);aL(x,pc,13,[[14,-16],[50,-40],[72,-10]]);aL(x,pc,13,[[14,-12],[92,-8]]);aR(x,88,-16,16,9,3,'#1d1d22');aL(x,c,9,[[-40,-22],[-70,-14]]);aE(x,sk,-72,-14,5);aE(x,a.sac||'#3a2416',-76,-25,15,14);aE(x,sk,-72,-21,12,12);aE(x,'#1d1d22',-74,-19,1.6);aL(x,'#8a4a3a',2,[[-68,-12],[-62,-12]]);}
  else{aR(x,-50,-26,74,24,10,c);aL(x,pc,13,[[20,-14],[62,-12-b*30],[100,-10-b*34]]);aR(x,94,-24-b*34,10,15,3,'#1d1d22');aL(x,c,8,[[-40,-10],[4,-6]]);aE(x,sk,8,-6,5);aE(x,a.sac||'#3a2416',-74,-16,15,14);aE(x,sk,-70,-17,13,12);aE(x,'#1d1d22',-66,-25,1.6);if(a.agiz)aE(x,'#7a2e24',-59,-16,2.5,3.5);if(b)aR(x,78,-8-b*28,34,8+b*28,3,'#b98a5a');}
  if(a.nefes)for(let i=0;i<3;i++){const u=((a.T||0)*0.35+i/3)%1;x.globalAlpha=(a.O??1)*(1-u)*0.7;aE(x,'#9fb8cc',-58+u*10,-34-u*26,4+u*5);}if(a.t)aT(x,a.t,0,20,15);};
/* govde: a bare chest from above, head up. ped1/ped2 AED pads, el 1 = two hands on the breastbone, bas 1 = pressing; aci 1 = shows the bone */
ACT.govde=(x,a)=>{const sk='#f1c7a6';aE(x,'#3a2416',0,-112,22,25);aE(x,'#efc09c',0,-106,18,22);aR(x,-11,-90,22,18,4,'#e5b691');aP(x,sk,[[-14,-78],[-62,-68],[-78,-48],[-86,30],[-68,32],[-60,-22],[-56,96],[56,96],[60,-22],[68,32],[86,30],[78,-48],[62,-68],[14,-78]]);aL(x,'#d8a47e',2.5,[[-46,-60],[-6,-54]]);aL(x,'#d8a47e',2.5,[[46,-60],[6,-54]]);aL(x,'#dcae8c',4,[[0,-48],[0,20]]);aL(x,'#dcae8c',2.5,[[0,20],[-34,46]]);aL(x,'#dcae8c',2.5,[[0,20],[34,46]]);aE(x,'#c98a70',-30,-14,2.6);aE(x,'#c98a70',30,-14,2.6);aR(x,-56,86,112,14,2,'#4a5a78');
  if(a.ped1){aR(x,-48,-50,34,42,6,'#fff');x.strokeStyle='#2f9a3a';x.lineWidth=3;x.stroke();aT(x,'⚡',-31,-22,18,'#2f9a3a');aL(x,'#8a8f96',2.5,[[-48,-30],[-110,-10]]);}if(a.ped2){aR(x,22,16,34,42,6,'#fff');x.strokeStyle='#2f9a3a';x.lineWidth=3;x.stroke();aT(x,'⚡',39,44,18,'#2f9a3a');aL(x,'#8a8f96',2.5,[[56,40],[90,70],[-110,70]]);}
  if(a.el){const q=a.bas?1-Math.abs(Math.sin((a.T||0)*5.8))*0.12:1;x.save();x.translate(0,2);x.scale(q,q);aR(x,-13,-24,26,44,10,'#d99f78');aR(x,-20,-13,40,24,10,'#e2ad88');for(let i=0;i<4;i++)aL(x,'#b9805e',1.5,[[-14+i*9,-12],[-14+i*9,-2]]);x.restore();}if(a.t)aT(x,a.t,0,120,15);};
/* oed: the device. ekran = text on its label, yanan 1 = shock button flashing, acik 0/1 */
ACT.oed=(x,a)=>{aR(x,-52,-40,104,84,12,'#2f9a3a');aR(x,-44,-32,88,30,6,'#eaf6ec');const L=String(a.ekran||'OED').split('\n');L.forEach((l,i)=>aT(x,l,0,-13+(i-(L.length-1)/2)*13,L.length>1?11:15,'#1d3a22'));aE(x,'#1d5a26',-24,20,13);aT(x,'⏻',-24,26,17,'#fff');const q=a.yanan&&Math.sin((a.T||0)*9)>0;aE(x,q?'#ffb02e':'#a8641c',24,20,14);aT(x,'⚡',24,27,18,'#fff');if(a.t)aT(x,a.t,0,64,15);};
/* bebek: an infant. arka 1 = face down along a forearm, el 1 = two thumbs on the chest with the hands around it */
ACT.bebek=(x,a)=>{const sk='#f6d2b6';if(a.arka){x.save();x.rotate(0.35);aL(x,'#d99f78',34,[[-130,34],[60,34]]);aR(x,-60,-22,104,44,20,'#a8d0e6');aL(x,sk,13,[[-56,6],[-88,18]]);aL(x,sk,12,[[36,14],[48,30]]);aE(x,sk,66,4,25,23);aE(x,'#c9a07a',58,-10,20,12);aE(x,'#d99f78',66,30,20,9);x.restore();if(a.vur){const u=Math.abs(Math.sin((a.T||0)*4));x.save();x.translate(0,-46-u*26);x.rotate(0.35);aR(x,-20,-10,40,18,8,'#e2ad88');x.restore();}}
  else{aL(x,sk,15,[[-34,-6],[-66,20]]);aL(x,sk,15,[[34,-6],[66,20]]);aL(x,sk,18,[[-16,66],[-30,96]]);aL(x,sk,18,[[16,66],[30,96]]);aR(x,-38,-24,76,96,30,sk);aR(x,-34,52,68,26,12,'#fff');aE(x,sk,0,-58,37,35);aE(x,'#c9a07a',0,-82,22,9);aL(x,'#7a5a48',2.5,[[-17,-56],[-9,-56]]);aL(x,'#7a5a48',2.5,[[9,-56],[17,-56]]);aE(x,a.mor?'#7a6a9a':'#c97a70',0,-40,6,3);aE(x,'#d39a80',-17,4,2.4);aE(x,'#d39a80',17,4,2.4);
    if(a.el){const q=a.bas?Math.abs(Math.sin((a.T||0)*5.8))*3:0;for(const s of [-1,1]){aL(x,'#d99f78',20,[[s*70,46],[s*44,26]]);aL(x,'#e2ad88',12,[[s*42,24],[s*5,14+q]]);aE(x,'#f3cdb0',s*6,13+q,4,4);}}}if(a.t)aT(x,a.t,0,120,15);};
/* kolu: a forearm with a deep cut. kan 0..1 flow, bez 1 cloth, bas 1 hands pressing, turnike 1 band above the wound */
ACT.kolu=(x,a)=>{const sk='#e8b892';aL(x,sk,50,[[-210,-34],[-60,0],[110,6]]);aR(x,96,-24,58,56,20,sk);for(let i=0;i<4;i++)aL(x,sk,13,[[140,-14+i*13],[186,-18+i*14]]);aL(x,sk,13,[[110,-16],[132,-48]]);aT(x,'dirsek',-70,-46,14,'#8a6a50');aL(x,'#8a1f1a',7,[[0,-10],[26,8]]);
  const k=a.kan??1;if(k>0.02&&!a.bez)for(let i=0;i<8;i++){const u=((a.T||0)*0.9+i/8)%1;x.globalAlpha=(a.O??1)*(1-u*0.5)*k;aE(x,'#b3261e',10+(i%3)*7,8+u*78,5);}x.globalAlpha=a.O??1;
  if(a.bez){aR(x,-22,-30,72,60,8,'#fff');aE(x,'rgba(179,38,30,.75)',14,0,10+22*(a.bas?0.8:1),9+16*(a.bas?0.8:1));}if(a.bas){aR(x,-14,-46,60,34,12,'#c98a5e');aR(x,-8,-30,50,28,10,'#d99a70');}if(a.turnike){aR(x,-108,-46,20,80,4,'#2b2e34');aR(x,-122,-14,48,9,3,'#e07b00');}if(a.t)aT(x,a.t,0,80,15);};
