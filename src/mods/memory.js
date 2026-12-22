/* ── memory ────────────────────────────────────────────────────────────────
     mlist   items flash one by one (s.n, s.sec each), then the learner picks them from a grid.
             s.mode 'free' (any order) | 'order'; s.pool 'all'|'market'; s.need; s.hint shown
             while items flash; s.bench 'start'|'end' stores / compares the score.
     mdigits a number (s.len digits, grouped by s.group) is shown for s.sec, then typed back on a
             keypad. s.pegs shows the number-shape image under every digit while it is shown.
     palace  a house plan with ten stops: each item is placed on a stop (self-paced), then the
             learner walks the stops again and picks the item that was there. s.n items.
     faces   s.n generated faces with names (s.hook: show the name's meaning as a picture to tie
             to the face); then the faces come back shuffled and the learner picks the name.
     spaced  forgetting-curve planner: tap days to review; pass when recall on exam day (s.exam)
             ≥ s.t1 and a month later ≥ s.t2, with at most s.max reviews.
     bot: s._skip() ends a timed show phase; s._ans = the answer for the current question
          (array of words for mlist, digit string for mdigits, word/name for palace/faces,
          a day list for spaced).                                                         */
const HFW=[['🐟','Balık'],['🍌','Muz'],['🎈','Balon'],['🔑','Anahtar'],['🦆','Ördek'],['🧲','Mıknatıs'],['🍉','Karpuz'],['🎸','Gitar'],['🐘','Fil'],['☂️','Şemsiye'],
  ['🚲','Bisiklet'],['🍕','Pizza'],['🕯️','Mum'],['🐍','Yılan'],['📚','Kitap'],['🧦','Çorap'],['🦀','Yengeç'],['🪑','Sandalye'],['🎺','Trompet'],['🐝','Arı'],
  ['🌵','Kaktüs'],['⏰','Çalar saat'],['🧸','Ayıcık'],['🐧','Penguen'],['🔨','Çekiç'],['🦉','Baykuş'],['🚀','Roket'],['🎩','Şapka'],['🧯','Yangın tüpü'],['🪁','Uçurtma'],
  ['🐌','Salyangoz'],['🦒','Zürafa'],['🍩','Çörek'],['🧊','Buz'],['🐸','Kurbağa'],['🦜','Papağan'],['💡','Ampul'],['🧤','Eldiven'],['🐢','Kaplumbağa'],['🪣','Kova'],
  ['🎻','Keman'],['🦔','Kirpi'],['⚽','Top'],['🧹','Süpürge'],['🪜','Merdiven'],['🐙','Ahtapot'],['🛼','Paten']];
const HFM=[['🥛','Süt'],['🍞','Ekmek'],['🍅','Domates'],['🥚','Yumurta'],['🧀','Peynir'],['🍋','Limon'],['🧼','Sabun'],['🍌','Muz'],['🍯','Bal'],['🍄','Mantar'],
  ['🥕','Havuç'],['🧻','Tuvalet kâğıdı'],['🥒','Salatalık'],['🍇','Üzüm'],['🫒','Zeytin'],['🍚','Pirinç'],['🧈','Tereyağı'],['🍗','Tavuk'],['☕','Kahve'],['🍫','Çikolata'],
  ['🧅','Soğan'],['🥔','Patates'],['🍎','Elma'],['🧂','Tuz'],['🪥','Diş fırçası'],['🥜','Fıstık'],['🍝','Makarna'],['🫖','Çay']];
const HFPEG=[['🥚','yumurta'],['🕯️','mum'],['🦢','kuğu'],['👄','dudak'],['⛵','yelken'],['🪝','kanca'],['🐌','salyangoz'],['🪃','bumerang'],['⛄','kardan adam'],['🎈','balon']];
/* ten stops along a walk through a small flat: [name, x, y] on a 300×200 plan */
const HFLOC=[['Kapı',22,178],['Ayakkabılık',62,178],['Askılık',62,130],['Koltuk',36,62],['Televizyon',112,26],['Mutfak masası',176,72],['Buzdolabı',272,24],['Ocak',272,90],['Lavabo',182,168],['Yatak',262,164]];
const HFNM=[['Deniz','🌊','dalga'],['Kaya','🪨','kaya'],['Bulut','☁️','bulut'],['Ceylan','🦌','ceylan'],['Doğan','🦅','şahin'],['Pınar','💧','su kaynağı'],['Yıldız','⭐','yıldız'],['Çiçek','🌸','çiçek'],
  ['Barış','🕊️','güvercin'],['Defne','🌿','defne yaprağı'],['Ozan','🎸','saz'],['Toprak','🌱','fide'],['Güneş','☀️','güneş'],['Ece','👑','taç'],['Tolga','⛑️','miğfer'],['Ekin','🌾','buğday'],
  ['Nehir','🏞️','nehir'],['Ilgaz','🏔️','dağ'],['Umut','🌅','gün doğumu'],['Alp','🛡️','kalkan']];
const HFFEM=new Set(['Ceylan','Pınar','Yıldız','Çiçek','Defne','Ece','Nehir']);/* no beard or moustache on these faces */
const HFKEY='simplifier-hf-bench';let HFSID=0;
/* a run is over when a newer one starts or when the learner has left the step */
let HFC=null,HFP=0;const hfYeni=()=>{HFC=cur;HFP=cur?cur.pos:0;return ++HFSID;},hfBitti=id=>id!==HFSID||cur!==HFC||!cur||cur.pos!==HFP;
const hfShuf=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;};
const hfCard=(e,w,cls)=>`<div class="hfc${cls?' '+cls:''}"><span class="hfe">${e}</span><b>${esc(w)}</b></div>`;
const hfDots=(n,k)=>`<div class="hfdots">${Array.from({length:n},(_,i)=>`<i class="${i<k?'on':''}"></i>`).join('')}</div>`;
function hfBench(s,score,n){let B={};try{B=JSON.parse(localStorage.getItem(HFKEY)||'{}')||{};}catch(e){}let cmp='';
  if(s.bench==='start'&&B.start==null)B.start=score;
  if(s.bench==='end'){if(B.start!=null)cmp=score>B.start?`İlk ölçümde <b>${B.start} / ${n}</b> hatırlamıştın, şimdi <b>${score} / ${n}</b>.`:`İlk ölçümde ${B.start} / ${n}, şimdi ${score} / ${n}. Teknik birkaç gün kullanınca oturur.`;B.end=score;}
  try{localStorage.setItem(HFKEY,JSON.stringify(B));}catch(e){}return cmp;}
function hfGrade(s,score,need,again,extra){const ok=score>=need;
  if(ok){if(!s._t){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:(extra?extra+' ':'')+fmt(s.ex||'')},main:{l:'Devam',on:next}});}
  else{if(!s._t)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:`En az ${need} gerekiyordu`,x:extra||'Yeni bir listeyle tekrar dene.'},alt:s._t>=1?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeniden dene',on:again}});}
  s._t=(s._t||0)+1;}
/* timed slideshow: calls show(i) for i<n every ms, then end(); s._skip jumps to the end */
function hfShow(id,s,n,ms,show,end){let i=0,t=null;const step=()=>{if(hfBitti(id)||!stage.isConnected)return;if(i>=n){s._skip=null;end();return;}show(i++);t=setTimeout(step,ms);};
  s._skip=()=>{clearTimeout(t);i=n;step();};step();}

R.mlist=function(s){const id=hfYeni(),n=s.n||10,need=s.need||Math.ceil(n*0.7),bank=s.pool==='market'?HFM:HFW;
  const run=()=>{const items=hfShuf(bank).slice(0,n),grid=hfShuf(items.concat(hfShuf(bank.filter(x=>!items.includes(x))).slice(0,Math.min(bank.length-n,s.extra||Math.max(6,Math.round(n*0.8))))));
    s._ans=null;
    stage.innerHTML=`<h2>${esc(s.h||'Listeyi aklında tut')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="hfw" id="hfw"><p class="hfcue">${n} ${s.pool==='digits'?'parça':'eşya'}, her biri ${String(s.sec||2).replace('.',',')} saniye.${s.mode==='order'?' <b>Sırası da önemli.</b>':''}</p></div>`;
    bar({main:{l:'Başla',on:()=>{if(hfBitti(id))return;bar({main:{l:'İzle…',dis:true,on:()=>{}}});
      hfShow(id,s,n,(s.sec||2)*1000,i=>{if(!$('hfw')){HFSID++;return;}$('hfw').innerHTML=hfDots(n,i+1)+hfCard(items[i][0],items[i][1],'big')+(s.hint?`<p class="hfcue">${fmt(s.hint)}</p>`:'');if(SOUND&&A())tok();},ask);}}});
    function ask(){const picked=[];s._ans=items.map(x=>x[1]);
      $('hfw').innerHTML=`<p class="hfcue" id="hfq">${s.mode==='order'?'Gördüklerine <b>sırayla</b> dokun.':'Gördüklerine dokun, sıra fark etmez.'} <span id="hfcnt">0 / ${n}</span></p><div class="hfgrid">${grid.map(x=>`<button class="hfg" data-w="${esc(x[1])}"><span>${x[0]}</span>${esc(x[1])}</button>`).join('')}</div>`;
      const bs=[...$('hfw').querySelectorAll('.hfg')];
      const paint=()=>{bs.forEach(b=>{const k=picked.indexOf(b.dataset.w);b.classList.toggle('sel',k>=0);b.dataset.n=k>=0&&s.mode==='order'?k+1:'';});$('hfcnt').textContent=picked.length+' / '+n;$('main').disabled=!picked.length;};
      bs.forEach(b=>b.onclick=()=>{const w=b.dataset.w,k=picked.indexOf(w);if(k>=0){if(s.mode==='order')picked.splice(k);else picked.splice(k,1);}else if(picked.length<n)picked.push(w);paint();});
      bar({main:{l:'Bitti',dis:true,on:()=>{const words=items.map(x=>x[1]);
        const sc=s.mode==='order'?picked.filter((w,i)=>words[i]===w).length:picked.filter(w=>words.includes(w)).length;
        bs.forEach(b=>{b.onclick=null;const w=b.dataset.w,inL=words.includes(w),p=picked.includes(w);b.classList.remove('sel');
          if(s.mode==='order'){const k=picked.indexOf(w);if(inL&&k>=0&&words[k]===w)b.classList.add('right');else if(p)b.classList.add('wrong');else if(inL)b.classList.add('miss');b.dataset.n=inL?words.indexOf(w)+1:'';}
          else{if(inL&&p)b.classList.add('right');else if(p)b.classList.add('wrong');else if(inL)b.classList.add('miss');}});
        $('hfq').innerHTML=`<b class="hfsc">${sc} / ${n}</b> ${s.mode==='order'?'doğru sırada':'doğru'}${s.mode==='order'?' · numaralar doğru sırayı gösteriyor':''}`;
        const cmp=sc>=need&&s.bench?hfBench(s,sc,n):'';hfGrade(s,sc,need,run,cmp);}}});}};
  run();};

R.mdigits=function(s){const id=hfYeni(),len=s.len||10,need=s.need||len;
  const run=()=>{let d='';for(let i=0;i<len;i++){let c;do c=String(Math.floor(Math.random()*10));while(i&&c===d[i-1]&&Math.random()<0.7);d+=c;}
    if(s.lead)d=s.lead+d.slice(s.lead.length);
    const grp=s.group||[len],parts=[];let k=0;for(const g of grp){parts.push(d.slice(k,k+g));k+=g;}
    const big=parts.map(p=>`<span class="hfgp">${[...p].map(c=>`<span class="hfdg"><b>${c}</b>${s.pegs?`<i>${HFPEG[c][0]}</i>`:''}</span>`).join('')}</span>`).join('');
    s._ans=null;let buf='';
    stage.innerHTML=`<h2>${esc(s.h||'Numarayı aklında tut')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="hfw" id="hfw"><p class="hfcue">${len} haneli bir sayı ${s.sec||8} saniye görünecek.</p></div>`;
    bar({main:{l:'Başla',on:()=>{if(hfBitti(id))return;bar({main:{l:'Aklında tut…',dis:true,on:()=>{}}});
      $('hfw').innerHTML=`<div class="hfnum">${big}</div><div class="hftm"><i id="hftb"></i></div>${s.hint?`<p class="hfcue">${fmt(s.hint)}</p>`:''}`;
      requestAnimationFrame(()=>{const b=$('hftb');if(b){b.style.transitionDuration=(s.sec||8)+'s';b.style.width='0%';}});
      hfShow(id,s,1,(s.sec||8)*1000,()=>{},ask);}}});
    function ask(){s._ans=d;
      $('hfw').innerHTML=`<p class="hfcue" id="hfq">Şimdi yaz.</p><div class="hfnum hfin" id="hfin"></div>${mmPad()}`;
      const show=()=>{let o='',j=0;for(const g of grp){o+=`<span class="hfgp">${Array.from({length:g},(_,q)=>`<span class="hfdg"><b>${buf[j+q]||'·'}</b></span>`).join('')}</span>`;j+=g;}$('hfin').innerHTML=o;$('main').disabled=buf.length<len;};
      const key=c=>{if(hfBitti(id))return;if(c==='del')buf=buf.slice(0,-1);else if(c==='ok'){if(buf.length===len)check();return;}else if(buf.length<len)buf+=c;show();};
      $('kpd').querySelectorAll('.kp').forEach(b=>b.onclick=()=>key(b.dataset.k));
      const kd=e=>{if(hfBitti(id)||!$('kpd')){document.removeEventListener('keydown',kd);return;}if(/^[0-9]$/.test(e.key))key(e.key);else if(e.key==='Backspace')key('del');else if(e.key==='Enter'){e.preventDefault();key('ok');}};document.addEventListener('keydown',kd);
      bar({main:{l:'Kontrol et',dis:true,on:()=>check()}});show();}
    function check(){if(!$('kpd'))return;$('kpd').hidden=true;let sc=0,o='',j=0;for(const g of grp){o+=`<span class="hfgp">${Array.from({length:g},(_,q)=>{const r=buf[j+q]===d[j+q];if(r)sc++;return `<span class="hfdg ${r?'r':'w'}"><b>${d[j+q]}</b></span>`;}).join('')}</span>`;j+=g;}
      $('hfin').innerHTML=o;$('hfq').innerHTML=`<b class="hfsc">${sc} / ${len}</b> hane doğru yerde`;hfGrade(s,sc,need,run,'');}};
  run();};

function hfPlan(on,marks){return `<svg class="hfplan" viewBox="0 0 300 200" aria-hidden="true">
  <rect x="2" y="2" width="296" height="196" rx="10" class="hfwall"/>
  <path d="M2 112H92V198M142 2V120M142 120H298M222 120V198M92 112H142" class="hfwall"/>
  <text x="70" y="104" class="hfroom">Salon</text><text x="214" y="112" class="hfroom">Mutfak</text><text x="18" y="134" class="hfroom">Antre</text><text x="150" y="194" class="hfroom">Banyo</text><text x="236" y="194" class="hfroom">Yatak odası</text>
  <polyline points="${HFLOC.map(l=>l[1]+','+l[2]).join(' ')}" class="hfpath"/>
  ${HFLOC.map((l,i)=>`<g class="hfloc${i===on?' on':''}${marks&&marks[i]?' '+marks[i]:''}"><circle cx="${l[1]}" cy="${l[2]}" r="11"/><text x="${l[1]}" y="${l[2]+4.5}">${i+1}</text></g>`).join('')}</svg>`;}
R.palace=function(s){const id=hfYeni(),n=Math.min(s.n||8,HFLOC.length),need=s.need||n-1,bank=s.pool==='market'?HFM:HFW;
  const run=()=>{const items=hfShuf(bank).slice(0,n);let k=0;s._ans=null;s._k=-1;
    const learn=()=>{const [e,w]=items[k],L=HFLOC[k][0];
      stage.innerHTML=`<h2>${esc(s.h||'Evinde yürü')}</h2><p class="lead">${k===0&&s.b?fmt(s.b):`Durak ${k+1}: <b>${esc(L)}</b>`}</p>${hfPlan(k)}<div class="hfpair">${hfCard(e,w)}<span class="hfat">→ ${esc(L)}</span></div><p class="hfcue">${s.scenes&&s.scenes[k]?fmt(s.scenes[k]):`<b>${esc(w)}</b> ve <b>${esc(L.toLocaleLowerCase('tr-TR'))}</b>: ikisini garip, büyük, hareketli bir sahnede birleştir. Gözünün önüne getir, sesini ve kokusunu da ekle.`}</p>`;
      bar({main:{l:k<n-1?'Gördüm, sonraki durak':'Gördüm, yürüyüş bitti',on:()=>{if(hfBitti(id))return;k++;if(k<n)learn();else walk();}}});};
    const walk=()=>{const marks=[];let j=0,sc=0;const grid=hfShuf(items.concat(hfShuf(bank.filter(x=>!items.includes(x))).slice(0,4)));
      const q=()=>{s._k=j;s._ans=items[j][1];
        stage.innerHTML=`<h2>Şimdi geri yürü</h2><p class="lead">Durak ${j+1}: <b>${esc(HFLOC[j][0])}</b>. Orada ne vardı?</p>${hfPlan(j,marks)}<div class="hfgrid sm">${grid.map(x=>`<button class="hfg" data-w="${esc(x[1])}"><span>${x[0]}</span>${esc(x[1])}</button>`).join('')}</div>`;
        bar({main:{l:`${sc} / ${j} doğru`,dis:true,on:()=>{}}});
        stage.querySelectorAll('.hfg').forEach(b=>b.onclick=()=>{if(hfBitti(id)||s._k!==j)return;const r=b.dataset.w===items[j][1];marks[j]=r?'r':'w';if(r){sc++;if(SOUND&&A())tok();b.classList.add('right');}else{buzz();b.classList.add('wrong');stage.querySelector(`.hfg[data-w="${CSS.escape(items[j][1])}"]`).classList.add('miss');}
          s._k=-2;j++;setTimeout(()=>{if(hfBitti(id))return;if(j<n)q();else{s._k=-1;stage.querySelector('.lead').innerHTML=`<b class="hfsc">${sc} / ${n}</b> durakta doğru eşya.`;stage.querySelector('.hfgrid').remove();stage.querySelector('.hfplan').outerHTML=hfPlan(-1,marks);hfGrade(s,sc,need,run,'');}},r?450:1300);});};
      q();};
    learn();};
  run();};

/* a simple generated face; v = random numbers in [0,1) */
function hfFace(v){const sk=['#f4d3b6','#e8b98f','#c98e62','#9a6640','#6e4526'][Math.floor(v[0]*5)],hc=['#2b1d16','#5a3a22','#a8692e','#d9b26a','#8a8a8a','#b5342a'][Math.floor(v[1]*6)],
  bg=['#f6d6d0','#d7e6f6','#dcefd9','#f5e6c8','#e6dcf5','#d6f0ee'][Math.floor(v[2]*6)],sh=['#3d5a99','#a8342b','#2f7a54','#6b4aa0','#c27a1c','#444'][Math.floor(v[3]*6)],hs=Math.floor(v[4]*5),
  gl=v[5]<0.35,bd=v[6]<0.3,mo=v[7]<0.25&&!bd,er=v[8]<0.25,fw=36+v[9]*8,br=v[10]<0.5?3.5:2;
  const hair=[`<path d="M${50-fw} 46 Q50 ${6+v[11]*6} ${50+fw} 46 Q${50+fw-4} 26 50 22 Q${50-fw+4} 26 ${50-fw} 46Z" fill="${hc}"/>`,
    `<path d="M${50-fw-3} 74 Q${50-fw-6} 20 50 16 Q${50+fw+6} 20 ${50+fw+3} 74 L${50+fw-4} 74 Q${50+fw-2} 34 50 30 Q${50-fw+2} 34 ${50-fw+4} 74Z" fill="${hc}"/>`,
    `<path d="M${50-fw+2} 38 Q50 22 ${50+fw-2} 38" stroke="${hc}" stroke-width="5" fill="none"/>`,
    `${Array.from({length:9},(_,i)=>`<circle cx="${50-fw+6+i*(2*fw-12)/8}" cy="${28+Math.abs(4-i)*2.5}" r="8" fill="${hc}"/>`).join('')}`,
    `<circle cx="50" cy="12" r="10" fill="${hc}"/><path d="M${50-fw} 46 Q50 14 ${50+fw} 46 Q50 24 ${50-fw} 46Z" fill="${hc}"/>`][hs];
  return `<svg viewBox="0 0 100 100" class="hfface"><rect width="100" height="100" rx="18" fill="${bg}"/><path d="M14 100 Q16 80 50 78 Q84 80 86 100Z" fill="${sh}"/><rect x="42" y="66" width="16" height="14" fill="${sk}"/>
    ${hs===1?hair:''}<ellipse cx="50" cy="50" rx="${fw-8}" ry="27" fill="${sk}"/>${hs!==1?hair:''}
    <path d="M${38-br} 42 h9 M${53-br} 42 h9" stroke="${hc==='#d9b26a'?'#8a6a3a':hc}" stroke-width="${br}" stroke-linecap="round"/>
    <circle cx="42" cy="50" r="2.6" fill="#222"/><circle cx="58" cy="50" r="2.6" fill="#222"/><path d="M50 52 q-3 8 1 9" stroke="rgba(0,0,0,.25)" stroke-width="1.6" fill="none"/>
    ${bd?`<path d="M${50-fw+9} 54 Q50 ${92+v[12]*4} ${50+fw-9} 54 Q${50+fw-12} 72 50 72 Q${50-fw+12} 72 ${50-fw+9} 54Z" fill="${hc}"/>`:''}${mo?`<path d="M42 64 Q50 59 58 64" stroke="${hc}" stroke-width="3.5" fill="none" stroke-linecap="round"/>`:''}
    <path d="M44 ${bd?66:67} Q50 ${v[13]<0.5?71:68} 56 ${bd?66:67}" stroke="#7a2e2a" stroke-width="2" fill="none" stroke-linecap="round"/>
    ${gl?`<g fill="none" stroke="#222" stroke-width="1.8"><circle cx="42" cy="50" r="6.5"/><circle cx="58" cy="50" r="6.5"/><path d="M48.5 50h3"/></g>`:''}${er?`<circle cx="${50-fw+8}" cy="60" r="2.4" fill="#e3b341"/><circle cx="${50+fw-8}" cy="60" r="2.4" fill="#e3b341"/>`:''}</svg>`;}
R.faces=function(s){const id=hfYeni(),n=s.n||6,need=s.need||n-1;
  const run=()=>{const ppl=hfShuf(HFNM).slice(0,n).map(x=>{const v=Array.from({length:14},Math.random);if(HFFEM.has(x[0])){v[6]=v[7]=1;}return{nm:x[0],em:x[1],mean:x[2],v};});let k=0;s._ans=null;s._k=-1;
    const learn=()=>{const p=ppl[k];
      stage.innerHTML=`<h2>${esc(s.h||'Tanışma')}</h2>${k===0&&s.b?`<p class="lead">${fmt(s.b)}</p>`:''}${hfDots(n,k+1)}<div class="hfper">${hfFace(p.v)}<div class="hfnm">${esc(p.nm)}</div>${s.hook?`<p class="hfcue">${p.em} <b>${esc(p.nm)}</b> = ${esc(p.mean)}. Bu resmi yüzündeki en belirgin şeye yapıştır: saçına, gözlüğüne, kulağına…</p>`:`<p class="hfcue">Merhaba, ben ${esc(p.nm)}.</p>`}</div>`;
      bar({main:{l:k<n-1?'Sonraki kişi':'Herkesle tanıştım',on:()=>{if(hfBitti(id))return;k++;if(k<n)learn();else quiz();}}});};
    const quiz=()=>{const order=hfShuf(ppl);let j=0,sc=0;
      const q=()=>{const p=order[j];s._k=j;s._ans=p.nm;const opts=hfShuf([p].concat(hfShuf(ppl.filter(x=>x!==p)).slice(0,3)));
        stage.innerHTML=`<h2>Bu kim?</h2>${hfDots(n,j+1)}<div class="hfper">${hfFace(p.v)}</div><div class="opts">${opts.map(x=>`<button class="opt" data-w="${esc(x.nm)}">${esc(x.nm)}</button>`).join('')}</div>`;
        bar({main:{l:`${sc} / ${j} doğru`,dis:true,on:()=>{}}});
        stage.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{if(hfBitti(id)||s._k!==j)return;const r=b.dataset.w===p.nm;if(r){sc++;if(SOUND&&A())tok();b.classList.add('right');}else{buzz();b.classList.add('wrong');stage.querySelector(`.opt[data-w="${p.nm}"]`).classList.add('right');}
          s._k=-2;j++;setTimeout(()=>{if(hfBitti(id))return;if(j<n)q();else{s._k=-1;stage.innerHTML=`<h2>${sc} / ${n} isim</h2><div class="hfppl">${ppl.map(x=>`<div>${hfFace(x.v)}<b>${esc(x.nm)}</b></div>`).join('')}</div>`;const cmp=sc>=need&&s.bench?hfBench(s,sc,n):'';hfGrade(s,sc,need,run,cmp);}},r?450:1300);});};
      q();};
    learn();};
  run();};

/* forgetting curve: stability S grows more when the review comes just before forgetting */
const HFS0=1.2,HFG=3.0;
function hfCurve(days,until){let S=HFS0,last=0;const pts=[],ev=[];const rd=days.slice().sort((a,b)=>a-b);let di=0;
  for(let t=0;t<=until;t+=0.25){while(di<rd.length&&rd[di]<=t){const d=rd[di],R=Math.exp(-(d-last)/S);pts.push([d,R]);ev.push([d,R]);S=R<0.3?Math.max(HFS0,S*0.7):S*(1+HFG*(1-R));last=d;pts.push([d,1]);di++;}pts.push([t,Math.exp(-(t-last)/S)]);}
  return {pts,ev,at:t=>{let S2=HFS0,l2=0;for(const d of rd){if(d>t)break;const R=Math.exp(-(d-l2)/S2);S2=R<0.3?Math.max(HFS0,S2*0.7):S2*(1+HFG*(1-R));l2=d;}return Math.exp(-(t-l2)/S2);}};}
R.spaced=function(s){const id=hfYeni(),ex=s.exam||30,H=ex*2,max=s.max||5,t1=s.t1||0.8,t2=s.t2||0.5;let days=(s._days||s.start||[]).slice();s._days=days;s._ans=s.sol;s._tr=s._tr||0;
  stage.innerHTML=`<h2>${esc(s.h||'Tekrar planı')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="hfsp"><svg viewBox="0 0 320 150" id="hfcv"></svg><div class="hfdays" id="hfdy">${Array.from({length:ex-1},(_,i)=>`<button class="hfd" data-d="${i+1}">${i+1}</button>`).join('')}</div><p class="hfcue" id="hfst"></p></div>`;
  const X=t=>16+t/H*296,Y=r=>8+(1-r)*112;
  const draw=()=>{const c=hfCurve(days,H),r1=c.at(ex),r2=c.at(H);
    $('hfcv').innerHTML=`<rect x="16" y="${Y(1)}" width="296" height="${Y(t1)-Y(1)}" class="hfok"/><line x1="16" x2="312" y1="${Y(t2)}" y2="${Y(t2)}" class="hfgd"/>
      <line x1="${X(ex)}" x2="${X(ex)}" y1="4" y2="122" class="hfex"/><text x="${X(ex)}" y="138" class="hfax" text-anchor="middle">Sınav</text><text x="${X(H)-2}" y="138" class="hfax" text-anchor="end">+1 ay</text><text x="16" y="138" class="hfax">Öğrendin</text>
      <polyline points="${c.pts.map(p=>X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1)).join(' ')}" class="hfln"/>
      ${c.ev.map(([d,R])=>`<circle cx="${X(d)}" cy="${Y(R)}" r="3.2" class="${R<0.3?'hflost':'hfrv'}"/>`).join('')}
      <circle cx="${X(ex)}" cy="${Y(r1)}" r="5" class="${r1>=t1?'hfgood':'hfbad'}"/><circle cx="${X(H)}" cy="${Y(r2)}" r="5" class="${r2>=t2?'hfgood':'hfbad'}"/>
      <text x="${X(ex)+7}" y="${Y(r1)+4}" class="hfval">%${Math.round(r1*100)}</text><text x="${X(H)-8}" y="${Math.max(16,Y(r2)-8)}" class="hfval" text-anchor="end">%${Math.round(r2*100)}</text>`;
    const lost=c.ev.filter(e=>e[1]<0.3).length;
    $('hfst').innerHTML=`Tekrar: <b>${days.length} / ${max}</b> · Sınav günü <b>%${Math.round(r1*100)}</b> (hedef %${Math.round(t1*100)}) · bir ay sonra <b>%${Math.round(r2*100)}</b> (hedef %${Math.round(t2*100)})${lost?` · <span class="hfwarn">${lost} tekrarda çoktan unutmuştun: baştan öğrendin</span>`:''}`;
    $('hfdy').querySelectorAll('.hfd').forEach(b=>b.classList.toggle('on',days.includes(+b.dataset.d)));$('main').disabled=!days.length;return [r1,r2];};
  $('hfdy').querySelectorAll('.hfd').forEach(b=>b.onclick=()=>{if(hfBitti(id))return;const d=+b.dataset.d,k=days.indexOf(d);if(k>=0)days.splice(k,1);else if(days.length<max)days.push(d);else{buzz();return;}if(SOUND&&A())tok();draw();});
  bar({main:{l:'Bu planla dene',dis:!days.length,on:()=>{const [r1,r2]=draw();const tries=++s._tr;const ok=r1>=t1&&r2>=t2;
    if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();
    const why=r1<t1&&r2>=t2?'Sınav gününe kadar fazla unutuluyor.':r1>=t1?'Sınavı kurtardın ama bir ay sonra çoğu gitmiş: tekrarları sona yığmak böyle olur.':'İki hedef de tutmadı.';
    bar({fb:{ok:false,t:'Plan yetmedi',x:why+' '+(tries>=2?fmt(s.hint||''):'Noktaların nerede düştüğüne bak.')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Planı değiştir',on:()=>R.spaced(s)}});}}});
  draw();};

HERO.memory={html:()=>`<div class="hhf">${hfPlan(-1)}<div class="hhfi">${HFLOC.slice(0,8).map((l,i)=>`<span style="left:${l[1]/3}%;top:${l[2]/2}%">${['🐟','🔑','🎈','🐘','☂️','🍉','🐧','🚀'][i]}</span>`).join('')}</div></div>`,bind:()=>{}};
