/* ── piano + ear ───────────────────────────────────────────────────────────
     keys   play s.seq on the keyboard; mode guide (next key lights), name (note names shown),
            ear (listen, then play it back), blind (only s.b tells what to play); s.maxErr
     ear    n rounds of listening: kind hilo | int (s.set semitones) | chord (s.set maj/min/dim/aug);
            pass with s.need right; the right option of the round is kept on s._ans (for the bot)
     staff  a note on the treble staff, press its key; n rounds from s.pool; s._ans = midi
     chord  pick keys to build s.root + s.q; sol: note names                                       */
const PN=['Do','Do#','Re','Re#','Mi','Fa','Fa#','Sol','Sol#','La','La#','Si'];
const isBlk=m=>[1,3,6,8,10].includes(((m%12)+12)%12);
const nm=m=>PN[((m%12)+12)%12];
function midi(n){const r=/^([A-G])([#b]?)(-?\d)$/.exec(n);if(!r)return NaN;return 12*(+r[3]+1)+{C:0,D:2,E:4,F:5,G:7,A:9,B:11}[r[1]]+(r[2]==='#'?1:r[2]==='b'?-1:0);}
function pno(m,t,dur,d,v){const f=440*2**((m-69)/12);
  [[1,1],[2,.42],[3,.2],[4,.1],[5,.05],[6,.03]].forEach(([h,a])=>{const o=ac.createOscillator(),g=ac.createGain();o.type='sine';o.frequency.value=f*h*(1+0.0003*h*h);
    const dk=Math.min(4,(dur||1.2)*1.5/Math.sqrt(h));g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(a*(v||0.2),t+0.005);g.gain.exponentialRampToValueAtTime(a*(v||0.2)*0.35,t+0.12);g.gain.exponentialRampToValueAtTime(0.0001,t+dk);
    o.connect(g).connect(d);o.start(t);o.stop(t+dk+0.05);});}
const tap1=m=>{if(A())pno(m,ac.currentTime+0.005,1.1,ac.destination);};
/* play [[midi|[midis], beats], ...] at bpm; returns the end time in seconds */
function playSeq(seq,bpm,cb){if(!A())return 0;const b=newBus(),bt=60/(bpm||100);let t=ac.currentTime+0.08;const ts=[];
  seq.forEach(([m,d])=>{[].concat(m).forEach(x=>pno(x,t,Math.max(0.5,d*bt*1.3),b,Array.isArray(m)?0.13:0.2));ts.push(t);t+=d*bt;});if(cb)track(ts,cb);return t-ac.currentTime;}
function kbd(lo,hi,lab){const ws=[];for(let m=lo;m<=hi;m++)if(!isBlk(m))ws.push(m);const w=100/ws.length;let h='',bl='';
  ws.forEach((m,i)=>{h+=`<button class="pk w" data-m="${m}" aria-label="${nm(m)}">${lab?`<i>${nm(m)}</i>`:''}</button>`;if(m+1<=hi&&isBlk(m+1))bl+=`<button class="pk b" data-m="${m+1}" aria-label="${nm(m+1)}" style="left:${(i+1)*w}%;width:${w*0.6}%"></button>`;});
  return `<div class="kbd">${h}${bl}</div>`;}
function kbdBind(root,on){root.querySelectorAll('.pk').forEach(k=>k.addEventListener('pointerdown',e=>{e.preventDefault();const m=+k.dataset.m;tap1(m);k.classList.add('on');setTimeout(()=>k.classList.remove('on'),180);on&&on(m,k);}));}
const keyEl=m=>stage.querySelector(`.pk[data-m="${m}"]`);
function flashKey(m,c,ms){const k=keyEl(m);if(!k)return;k.classList.add(c);setTimeout(()=>k.classList.remove(c),ms||400);}
let PSID=0;const pAlive=id=>id===PSID&&cur&&!!stage.querySelector(`[data-ps="${id}"]`);
const pMark=id=>{const h=stage.querySelector('h2');if(h)h.dataset.ps=id;};
/* treble staff: bottom line E4; diatonic position */
const DIA={C:0,D:1,E:2,F:3,G:4,A:5,B:6};
function staffSvg(notes){const pos=n=>{const r=/^([A-G])[#b]?(-?\d)$/.exec(n);return DIA[r[1]]+7*(+r[2])-(2+7*4);};
  const Y=p=>100-p*8,lines=[0,2,4,6,8].map(p=>`<line x1="10" x2="250" y1="${Y(p)}" y2="${Y(p)}" stroke="currentColor" stroke-width="1.4"/>`).join('');
  const clef=`<path d="M46 118c-9 2-13-8-6-11 7-2 9 8 3 10M44 116 L52 28 C54 14 66 16 62 30 C58 44 34 52 34 70 C34 86 58 90 64 76 C68 64 54 56 46 64 C40 70 44 80 50 80" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>`;
  const ns=notes.map((n,i)=>{const p=pos(n),x=120+i*44,sh=n[1]==='#'?`<text x="${x-20}" y="${Y(p)+5}" font-size="18" fill="currentColor">♯</text>`:'';let led='';
    for(let q=-2;q>=p;q-=2)led+=`<line x1="${x-14}" x2="${x+14}" y1="${Y(q)}" y2="${Y(q)}" stroke="currentColor" stroke-width="1.4"/>`;for(let q=10;q<=p;q+=2)led+=`<line x1="${x-14}" x2="${x+14}" y1="${Y(q)}" y2="${Y(q)}" stroke="currentColor" stroke-width="1.4"/>`;
    return led+sh+`<ellipse cx="${x}" cy="${Y(p)}" rx="9" ry="6.5" transform="rotate(-20 ${x} ${Y(p)})" fill="currentColor"/><line x1="${p<4?x+8:x-8}" x2="${p<4?x+8:x-8}" y1="${Y(p)}" y2="${Y(p)+(p<4?-46:46)}" stroke="currentColor" stroke-width="1.6"/>`;}).join('');
  const W_=Math.max(260,130+notes.length*44);return `<svg viewBox="0 0 ${W_} 150" class="staff">${lines.replace(/x2="250"/g,`x2="${W_-10}"`)}${clef}${ns}</svg>`;}
const PINT={1:'Küçük 2’li',2:'Büyük 2’li',3:'Küçük 3’lü',4:'Büyük 3’lü',5:'Tam 4’lü',6:'Triton',7:'Tam 5’li',8:'Küçük 6’lı',9:'Büyük 6’lı',10:'Küçük 7’li',11:'Büyük 7’li',12:'Oktav'};
const CHQ={maj:[[0,4,7],'Majör (aydınlık)'],min:[[0,3,7],'Minör (hüzünlü)'],dim:[[0,3,6],'Eksik (gergin)'],aug:[[0,4,8],'Artık (askıda)']};

Object.assign(R,{
 keys(s){const id=++PSID,seq=s.seq.map(midi),lo=midi(s.lo||'C4'),hi=midi(s.hi||'B5'),mode=s.mode||'guide',maxE=s.maxErr??3;let i=0,err=0,heard=mode!=='ear';
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>${mode==='staff'?`<div class="stw sscroll">${staffSvg(s.seq)}</div><div class="nseq"><span class="cnt" id="kc">0 / ${seq.length}</span></div>`:mode!=='blind'?`<div class="nseq">${seq.map((m,k)=>`<span data-k="${k}">${mode==='ear'?'•':nm(m)}</span>`).join('')}</div>`:`<div class="nseq"><span class="cnt" id="kc">0 / ${seq.length}</span></div>`}
     ${s.bpm||mode==='ear'?`<button class="btn ghost lis" id="ls">${ico('play','f')} ${mode==='ear'?'Dinle':'Nasıl duyulmalı?'}</button>`:''}${kbd(lo,hi,s.labels!==false)}<p class="note" id="kn"></p>`;pMark(id);
   const seqPlay=()=>playSeq(seq.map((m,k)=>[m,(s.dur||[])[k]||1]),s.bpm||100,k=>{flashKey(seq[k],'lit2',300);});
   const mark=()=>{stage.querySelectorAll('.nseq span[data-k]').forEach(e=>{const k=+e.dataset.k;e.className=k<i?'done':k===i?'now':'';if(k<i&&mode==='ear')e.textContent=nm(seq[k]);});
     if($('kc'))$('kc').textContent=i+' / '+seq.length;stage.querySelectorAll('.pk.lit').forEach(e=>e.classList.remove('lit'));if(mode==='guide'&&i<seq.length){const k=keyEl(seq[i]);if(k)k.classList.add('lit');}};
   if($('ls'))$('ls').onclick=()=>{heard=true;seqPlay();};
   const fin=()=>{const ok=err<=maxE;cur.tot++;if(ok){cur.ok++;cur.done++;cur.xp+=20;hit(true);}else{cur.combo=0;}upd();
     setTimeout(()=>{if(pAlive(id))seqPlay();},350);
     if(ok)bar({fb:{ok:true,t:err?`Bitti, ${err} yanlış tuş`:'Hatasız!',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});
     else bar({fb:{ok:false,t:`${err} yanlış tuş`,x:`En fazla ${maxE} yanlışla bitirmelisin. Yavaş çal: hız değil doğruluk.`},alt:{l:'Şimdilik geç',on:pass},main:{l:'Baştan çal',on:()=>{i=0;err=0;mark();bar({main:{l:'Çalarak ilerle',dis:true,on:()=>{}}});}}});};
   kbdBind(stage,(m)=>{if(i>=seq.length||!pAlive(id))return;if(!heard){$('kn').textContent='Önce melodiyi dinle.';return;}
     if(m===seq[i]){i++;mark();if(i===seq.length)fin();}else{err++;flashKey(m,'bad');if(err%3===0&&mode!=='guide')$('kn').innerHTML=`İpucu: sıradaki nota <b>${nm(seq[i])}</b>.`;}});
   mark();bar({main:{l:'Çalarak ilerle',dis:true,on:()=>{}}});
   if(mode==='ear')setTimeout(()=>{if(pAlive(id)){heard=true;seqPlay();}},500);},
 ear(s){const id=++PSID,n=s.n||8,need=s.need||n-2,base=midi(s.base||'C4');let r=0,right=0,ans=0,notes=null,lock=false;const rnd=rng((s.seed||7)+Date.now()%1000);
   const kind=s.kind;const set=kind==='hilo'?null:s.set;
   const labels=kind==='hilo'?['İlki daha tiz','İkincisi daha tiz']:kind==='int'?set.map(k=>PINT[k]):set.map(k=>CHQ[k][1]);
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="erow"><button class="btn ghost lis" id="ep">${ico('speaker','f')} Tekrar dinle</button><span id="er" class="cnt"></span></div><div class="dots" id="ed"></div>
     <div class="opts eo2">${labels.map((l,k)=>`<button class="opt eo" data-i="${k}">${esc(l)}</button>`).join('')}</div>${s.demo?`<div class="edemo">${s.set.map(k=>`<button class="echip" data-d="${k}">${esc(kind==='int'?PINT[k]:CHQ[k][1].split(' ')[0])}</button>`).join('')}</div>`:''}<p class="note" id="en"></p>`;pMark(id);
   const playR=()=>{if(!notes)return;if(notes.h)playSeq([[notes.m,2]],80);else playSeq(notes.m.map(m=>[m,1]),kind==='hilo'?90:84);};
   const mk=()=>{const root=base+Math.floor(rnd()*(s.spread??7));
     if(kind==='hilo'){const g=(s.gap?s.gap[0]+Math.floor(rnd()*(s.gap[1]-s.gap[0]+1)):1+Math.floor(rnd()*4));const up=rnd()<0.5;notes={m:up?[root,root+g]:[root+g,root]};ans=up?1:0;}
     else if(kind==='int'){ans=Math.floor(rnd()*set.length);const k=set[ans];notes=s.harm?{m:[root,root+k],h:1}:{m:[root,root+k]};}
     else{ans=Math.floor(rnd()*set.length);const c=CHQ[set[ans]][0].map(x=>root+x);notes=s.arp?{m:c.concat([c])}:{m:c,h:1};}
     s._ans=ans;};
   const hist=[];const drawDots=()=>{$('ed').innerHTML=Array.from({length:n},(_,k)=>`<i class="${hist[k]===true?'y':hist[k]===false?'n':k===r?'c':''}"></i>`).join('');$('er').textContent=`${right} doğru · ${r}/${n}`;};
   const round=()=>{lock=false;mk();drawDots();stage.querySelectorAll('.eo').forEach(b=>b.classList.remove('right','wrong'));setTimeout(()=>{if(pAlive(id))playR();},350);};
   $('ep').onclick=playR;
   stage.querySelectorAll('.edemo .echip').forEach(c=>c.onclick=()=>{const k=+c.dataset.d||c.dataset.d;if(kind==='int')playSeq([[base,1],[base+k,1]],90);else{const ch=CHQ[c.dataset.d][0].map(x=>base+x);playSeq(ch.map(m=>[m,0.7]).concat([[ch,2]]),110);}});
   stage.querySelectorAll('.eo').forEach(b=>b.onclick=()=>{if(lock||r>=n)return;lock=true;const k=+b.dataset.i,ok=k===ans;hist[r]=ok;if(ok)right++;
     b.classList.add(ok?'right':'wrong');if(!ok)stage.querySelector(`.eo[data-i="${ans}"]`).classList.add('right');if(ok)ding(right>3?3:0);else buzz();
     $('en').innerHTML=ok?'':(kind==='int'&&s.explain!==false?`Bu bir <b>${esc(labels[ans])}</b> idi.`:'');r++;
     if(r<n){setTimeout(()=>{if(pAlive(id)){$('en').textContent='';round();}},ok?650:1300);return;}
     drawDots();const pass_=right>=need;cur.tot++;if(pass_){cur.ok++;cur.done++;cur.xp+=10+right*2;}upd();
     if(pass_)bar({fb:{ok:true,t:`${n} turda ${right} doğru`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});
     else bar({fb:{ok:false,t:`${n} turda ${right} doğru`,x:`Geçmek için ${need} gerekiyor. Kulak tekrarla açılır: bir tur daha.`},alt:{l:'Şimdilik geç',on:pass},main:{l:'Yeni tur',on:()=>{r=0;right=0;hist.length=0;bar({main:{l:'Seçerek ilerle',dis:true,on:()=>{}}});round();}}});});
   bar({main:{l:'Seçerek ilerle',dis:true,on:()=>{}}});round();},
 staff(s){const id=++PSID,pool=s.pool,n=s.n||8,need=s.need||n-1;let r=0,right=0,note='',lock=false;const rnd=rng(11+Date.now()%997);
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="stw" id="sw"></div><div class="erow"><span id="sr" class="cnt"></span></div>${kbd(midi(s.lo||'C4'),midi(s.hi||'B5'),!!s.labels)}<p class="note" id="sn"></p>`;pMark(id);
   const show=()=>{let p;do{p=pool[Math.floor(rnd()*pool.length)];}while(p===note&&pool.length>1);note=p;s._ans=midi(p);$('sw').innerHTML=staffSvg([p]);$('sr').textContent=`${right} doğru · ${r}/${n}`;lock=false;};
   kbdBind(stage,m=>{if(lock||r>=n||!pAlive(id))return;lock=true;const ok=m===s._ans;r++;if(ok){right++;flashKey(m,'good',500);}else{flashKey(m,'bad',600);flashKey(s._ans,'good',900);buzz();}
     $('sn').innerHTML=ok?'':`Bu nota <b>${nm(s._ans)}</b>${Math.abs(m-s._ans)%12===0?' (doğru nota, yanlış oktav)':''}.`;
     if(r<n){setTimeout(()=>{if(pAlive(id)){$('sn').textContent='';show();}},ok?450:1200);return;}
     $('sr').textContent=`${right} doğru · ${r}/${n}`;const p_=right>=need;cur.tot++;if(p_){cur.ok++;cur.done++;cur.xp+=10+right*2;hit(true);}upd();
     if(p_)bar({fb:{ok:true,t:`${n} notadan ${right} doğru`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});
     else bar({fb:{ok:false,t:`${n} notadan ${right} doğru`,x:`Geçmek için ${need} gerekiyor.`},alt:{l:'Şimdilik geç',on:pass},main:{l:'Yeni tur',on:()=>{r=0;right=0;show();bar({main:{l:'Tuşa basarak ilerle',dis:true,on:()=>{}}});}}});});
   show();bar({main:{l:'Tuşa basarak ilerle',dis:true,on:()=>{}}});},
 chord(s){const id=++PSID,want=CHQ[s.q][0].map(x=>(midi(s.root)+x)%12).sort((a,b)=>a-b),sel=new Set();let tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="nseq" id="cs"></div><button class="btn ghost lis" id="cpl">${ico('play','f')} Seçtiklerimi çal</button>${kbd(midi(s.lo||'C4'),midi(s.hi||'B5'),s.labels!==false)}<p class="note" id="cn"></p>`;pMark(id);
   const draw=()=>{stage.querySelectorAll('.pk').forEach(k=>k.classList.toggle('sel',sel.has(+k.dataset.m)));$('cs').innerHTML=sel.size?[...sel].sort((a,b)=>a-b).map(m=>`<span class="now">${nm(m)}</span>`).join(''):'<span>Tuşlara dokunarak seç</span>';$('main').disabled=sel.size<3;};
   kbdBind(stage,m=>{if(!pAlive(id))return;sel.has(m)?sel.delete(m):sel.add(m);draw();});
   $('cpl').onclick=()=>{const c=[...sel].sort((a,b)=>a-b);if(c.length)playSeq(c.map(m=>[m,0.5]).concat([[c,2]]),120);};
   const check=()=>{tries++;const pcs=[...new Set([...sel].map(m=>m%12))].sort((a,b)=>a-b),ok=sel.size===3&&pcs.join()===want.join();
     const c=[...sel].sort((a,b)=>a-b);playSeq([[c,2]],80);
     if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();
     const miss=want.filter(p=>!pcs.includes(p)).map(nm),extra=pcs.filter(p=>!want.includes(p)).map(nm);
     bar({fb:{ok:false,t:'Akor tutmadı',x:esc((sel.size!==3?'Tam üç tuş seç. ':'')+(tries>=2?(extra.length?`Fazla: ${extra.join(', ')}. `:'')+(miss.length?`Eksik: ${miss.join(', ')}.`:''):'Seslerin aralığını yarım ses sayarak kontrol et.'))+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Akoru kontrol et',dis:true,on:check}});draw();}
});
W.prog={html:s=>`<div class="prog">${s.chords.map((c,i)=>`<button class="opt pc2" data-i="${i}"><b>${esc(c[0])}</b><span>${c[1].map(x=>nm(midi(x))).join(' · ')}</span></button>`).join('')}</div><button class="btn ghost lis" id="pall">${ico('play','f')} Sırayla çal (iki tur)</button>${kbd(midi('C4'),midi('B5'),true)}`,
  bind:s=>{const id=++PSID,ch=s.chords.map(c=>c[1].map(midi));pMark(id);const lite=(i)=>{stage.querySelectorAll('.prog .pc2').forEach((b,k)=>b.classList.toggle('on2',k===i));stage.querySelectorAll('.pk').forEach(k=>k.classList.toggle('lit',i>=0&&ch[i].includes(+k.dataset.m)));};
    stage.querySelectorAll('.prog .pc2').forEach(b=>b.onclick=()=>{const i=+b.dataset.i;lite(i);playSeq([[ch[i],2]],90);});
    $('pall').onclick=()=>{const seq=[];for(let r=0;r<2;r++)ch.forEach(c=>{seq.push([[c[0]-12].concat(c),2]);});playSeq(seq,s.bpm||96,k=>{if(pAlive(id))lite(k%ch.length);});};kbdBind(stage);}};
W.piano={html:s=>`<div class="wpiano">${kbd(midi(s.lo||'C4'),midi(s.hi||'B5'),s.labels!==false)}</div>`,bind:()=>{stage.querySelectorAll('.wpiano').forEach(r=>kbdBind(r));}};
HERO.piano={html:()=>`<div class="hpiano">${kbd(60,83,false)}</div>`,bind:root=>{const lit=[60,64,67,72,76,79];root.querySelectorAll('.pk').forEach(k=>{if(lit.includes(+k.dataset.m))k.classList.add('lit');k.addEventListener('pointerdown',()=>tap1(+k.dataset.m));});}};
/* card figure (teaching scheme v2): keyboard with lit keys, optional staff above, optional play button.
   s.lit ['C4','E4'], s.lo/s.hi range, s.staff notes to draw, s.play 'chord' | 'seq' */
W.pfig={top:true,html:s=>`<div class="pfig wdrag">${s.staff?staffSvg(s.staff):''}<div class="wpiano">${kbd(midi(s.lo||'C4'),midi(s.hi||'B4'),s.labels!==false)}</div>${s.play?`<button class="btn ghost lis" id="pfp">${ico('play','f')} Dinle</button>`:''}</div>`,
  bind:s=>{const r=stage.querySelector('.pfig'),L=(s.lit||[]).map(midi);kbdBind(r);r.querySelectorAll('.pk').forEach(k=>{if(L.includes(+k.dataset.m))k.classList.add('lit');});
    if(s.play)$('pfp').onclick=()=>playSeq(s.play==='chord'?[[L,2]]:L.map(m=>[m,1]),s.bpm||100);}};
