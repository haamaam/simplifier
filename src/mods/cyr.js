/* ── Cyrillic reading ──────────────────────────────────────────────────────
     cyr  s.mode 'build' (default): s.w a word in capitals; under each letter the learner taps the
            sound tile (Turkish spelling). Decoy tiles are the Latin look-alike readings (Р→p, Н→h…).
            s.m the meaning, shown when done; 🔊 reads the word (ru-RU, or s.lang).
          s.mode 'drill': s.L the letters to practise, s.n rounds; one letter at a time, tap its sound
            among six; pass when at least s.need (0–1) are right.
          s.mode 'sign': a sign s.w (lines split by |, s.style blue|green|red|white|brown) and
            options s.o / s.a.
          s.mode 'menu': items s.items [[cyrillic, meaning]…]; tap the one that is s.ask (answer s.a).
     bot: s._ans for menu; build plays s._fill(); drill s._skip().                       */
/*KRCORE*/
const KRMAP={А:'a',Б:'b',В:'v',Г:'g',Д:'d',Е:'e',Ё:'yo',Ж:'j',З:'z',И:'i',Й:'y',К:'k',Л:'l',М:'m',Н:'n',О:'o',П:'p',Р:'r',С:'s',Т:'t',У:'u',Ф:'f',Х:'h',Ц:'ts',Ч:'ç',Ш:'ş',Щ:'şç',Ъ:'—',Ы:'ı',Ь:'—',Э:'e',Ю:'yu',Я:'ya'};
const KRFAKE={В:'b',Н:'h',Р:'p',С:'c',У:'y',Х:'x',Е:'ye',Ь:'b',Ы:'bı',Я:'r',И:'n',П:'n',Г:'r',Л:'l',Д:'d',З:'3',Ш:'w',Ч:'4',Б:'6',Й:'n',Ж:'ж',Ф:'φ',Ю:'io',Ц:'u',Щ:'w',Э:'з',К:'k',М:'m',Т:'t',А:'a',О:'o',Ё:'e',Ъ:'b'};
function krRead(w){return[...w].map(ch=>KRMAP[ch]!=null?KRMAP[ch]:ch).join('').replace(/—/g,'');}
/*KRCORE-END*/
let KRSID=0;
const krL=ch=>KRMAP[ch]!=null;
R.cyr=function(s){const id=++KRSID,mode=s.mode||'build',lang=s.lang||'ru-RU';
  if(mode==='sign'){const {o,a}=shuf(s);choice(o,a,s.ex,`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="krsign ${s.style||'blue'}">${s.w.split('|').map(x=>`<span>${esc(x)}</span>`).join('')}</div>`);return;}
  if(mode==='menu'){let won=false,tries=0;s._ans=s.a;
    stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="krmenu"><div class="krmh">${esc(s.title||'МЕНЮ')}</div>${s.items.map((x,i)=>`<button class="krm" data-i="${i}"><span>${esc(x[0])}</span><i>${x[2]||''}</i></button>`).join('')}</div><p class="hfcue" id="krmm"></p>`;
    stage.querySelectorAll('.krm').forEach(b=>b.onclick=()=>{if(won||KRSID!==id)return;const i=+b.dataset.i;tries++;
      if(i===s.a){won=true;b.classList.add('right');if(tries===1){cur.tot++;cur.ok++;}cur.done++;hit(tries===1);upd();bar({fb:{ok:true,t:`${s.items[i][0]} = ${krRead(s.items[i][0]).toLowerCase()}`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
      else{if(tries===1)cur.tot++;cur.combo=0;buzz();b.classList.add('wrong');$('krmm').textContent=`${s.items[i][0]} = “${krRead(s.items[i][0]).toLowerCase()}”: ${s.items[i][1]}. Başka bir satıra bak.`;}});
    bar({main:{l:'Satıra dokun',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});return;}
  if(mode==='drill')return krDrill(s,id);
  const W=[...s.w],idx=W.map((c,i)=>krL(c)?i:-1).filter(i=>i>=0);let k=0,miss=0,won=false;const got={};
  const pool=()=>{const want=new Set(idx.map(i=>KRMAP[W[i]]));const dec=new Set();idx.forEach(i=>{const f=KRFAKE[W[i]];if(f&&f!==KRMAP[W[i]]&&!want.has(f)&&/^[a-zçşığüö]+$/.test(f))dec.add(f);});
    const extra=['a','e','i','o','u','k','t','s','n','l'].filter(x=>!want.has(x)&&!dec.has(x));while(want.size+dec.size<Math.max(8,want.size+3)&&extra.length)dec.add(extra.shift());return shuffle([...want,...dec]);};
  const tiles=pool();
  stage.innerHTML=`<h2>${esc(s.q||'Oku')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="krw" id="krw"></div><p class="krmean" id="krmean"></p><div class="krt">${tiles.map(t=>`<button class="krb" data-t="${esc(t)}">${t==='—'?'— sessiz':esc(t)}</button>`).join('')}</div><p class="hfcue" id="krc"></p>`;
  const draw=()=>{$('krw').innerHTML=W.map((c,i)=>krL(c)?`<span class="krl${i===idx[k]&&!won?' now':''}${got[i]!=null?' done':''}" data-i="${i}"><b>${esc(c)}</b><i>${got[i]!=null?esc(got[i]==='—'?'·':got[i]):''}</i></span>`:`<span class="krl sp"><b>${c===' '?'&nbsp;':esc(c)}</b><i></i></span>`).join('');};
  const fin=()=>{won=true;draw();cur.tot++;if(!miss)cur.ok++;cur.done++;hit(!miss);upd();
    $('krmean').innerHTML=`<b>${esc(krRead(s.w).toLowerCase())}</b>${s.m?` · ${esc(s.m)}`:''} <button class="krsp" id="krsp">🔊 Dinle</button>`;$('krsp').onclick=()=>speak(s.say||s.w.toLowerCase(),lang);
    bar({fb:{ok:true,t:miss?`Okudun (${miss} yanlış dokunuş)`:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  const tap=t=>{if(won||KRSID!==id)return;const i=idx[k],ch=W[i];
    if(t===KRMAP[ch]){got[i]=t;k++;if(SOUND&&A())tok();$('krc').textContent='';if(k>=idx.length)fin();else draw();}
    else{miss++;cur.combo=0;buzz();const f=KRFAKE[ch]===t;$('krc').textContent=f?`${ch} Latin “${t.toUpperCase()}” harfine benziyor ama öyle okunmaz.`:`${ch} bu sesi vermiyor.`;
      const e=stage.querySelector(`.krb[data-t="${CSS.escape(t)}"]`);if(e){e.classList.add('bad');setTimeout(()=>e.classList.remove('bad'),600);}}};
  stage.querySelectorAll('.krb').forEach(b=>b.onclick=()=>tap(b.dataset.t));
  s._fill=()=>{while(!won)tap(KRMAP[W[idx[k]]]);};
  draw();bar({main:{l:'Harflerin sesine dokun',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};

function krDrill(s,id){const L=[...s.L],N=s.n||12,need=s.need||0.8;let r=0,ok=0,t0=0,cur1=null,lock=false,errs={};
  stage.innerHTML=`<h2>${esc(s.q||'Harf hızı')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="krdr"><span id="krn"></span><b id="krbig"></b><small id="krtm"></small></div><div class="krt krt6" id="kro"></div><p class="hfcue" id="krdm"></p>`;
  const sounds=[...new Set(L.map(c=>KRMAP[c]))];
  const round=()=>{if(KRSID!==id)return;if(r>=N)return end();lock=false;let c;do c=L[rnd(L.length)];while(c===cur1&&L.length>1);cur1=c;const right=KRMAP[c];
    const opts=new Set([right]);const f=KRFAKE[c];if(f&&f!==right&&/^[a-zçşığüö]+$/.test(f))opts.add(f);
    const others=shuffle(sounds.filter(x=>x!==right));while(opts.size<6&&others.length)opts.add(others.pop());
    ['a','o','e','i','k','m'].forEach(x=>{if(opts.size<6)opts.add(x);});
    $('krn').textContent=`${r+1} / ${N}`;$('krbig').textContent=c;
    $('kro').innerHTML=shuffle([...opts]).map(x=>`<button class="krb" data-t="${esc(x)}">${x==='—'?'— sessiz':esc(x)}</button>`).join('');
    $('kro').querySelectorAll('.krb').forEach(b=>b.onclick=()=>{if(lock)return;lock=true;const good=b.dataset.t===right;if(good){ok++;b.classList.add('right');if(SOUND&&A())tok();}else{errs[c]=1;b.classList.add('wrong');buzz();$('krdm').textContent=`${c} = ${right}`;}
      r++;setTimeout(()=>{$('krdm').textContent='';round();},good?350:1100);});};
  const end=()=>{const acc=ok/N,sec=Math.round((Date.now()-t0)/1000),pass_=acc>=need;
    $('krbig').textContent=`${ok}/${N}`;$('kro').innerHTML='';$('krtm').textContent=`${sec} saniye`;
    const miss=Object.keys(errs);cur.tot++;cur.done++;if(pass_)cur.ok++;hit(pass_);upd();
    bar({fb:{ok:pass_,t:pass_?`${ok}/${N} doğru, ${sec} saniye`:`${ok}/${N}: biraz daha tekrar`,x:(miss.length?`Karıştırdıkların: ${miss.map(c=>c+' = '+KRMAP[c]).join(', ')}. `:'')+fmt(s.ex||'')},alt:pass_?null:{l:'Tekrar',on:()=>R.cyr(s)},main:{l:'Devam',on:next}});};
  s._skip=()=>{ok=N;r=N;end();};
  bar({main:{l:'Başla',on:()=>{t0=Date.now();bar({main:{l:'Sesine dokun',dis:true,on:()=>{}}});round();}},alt:{l:'Şimdilik geç',on:pass}});}

HERO.cyr={html:()=>`<div class="hkr"><span>Р</span><b>=</b><span>r</span><span>Н</span><b>=</b><span>n</span><span>В</span><b>=</b><span>v</span></div>`,bind:()=>{}};
