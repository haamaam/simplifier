/* ── scam spotting ─────────────────────────────────────────────────────────
     phish  a message drawn like a phone screen (s.kind sms | mail | wa | call). s.from and the
            items of s.parts are [text, reason?]; a reason marks a red flag. The learner taps
            the suspicious bits, then decides Sahte / Gerçek (s.fake). Pass: verdict right and at
            least s.need flags found (genuine messages: no flags, need 0).
     url    a web address; tap the part that tells who owns it (the registrable domain).
            s.u the address; s.ex explains.
     bot: s._ans = {f:[flag indexes, -1 = sender], v:fake} for phish, the owner label for url. */
let PHSID=0;
const PHK={sms:'Mesajlar',mail:'E-posta',wa:'WhatsApp',call:'Arama'};
R.phish=function(s){const id=++PHSID,P=s.parts,flags=[];if(s.from&&s.from[1])flags.push(-1);P.forEach((p,i)=>{if(p[1])flags.push(i);});if(s.att&&s.att[1])flags.push('a');
  const need=s.need!=null?s.need:Math.max(0,Math.ceil(flags.length*0.6));s._ans={f:flags,v:!!s.fake};let tries=0;
  const run=()=>{tries++;const hit_=new Set(),miss=new Set();let lock=false;
    const seg=(t,i)=>`<span class="phs" data-i="${i}">${esc(t)}</span>`;
    const body=P.map((p,i)=>p[0]==='\n'?'<br>':seg(p[0],i)).join('');
    const head=s.kind==='mail'?`<div class="phmh"><div><small>Kimden</small> ${s.from?seg(s.from[0],-1):''}</div>${s.sub?`<div class="phsub">${esc(s.sub)}</div>`:''}</div>`
      :s.kind==='call'?`<div class="phch"><div class="phav">📞</div>${s.from?seg(s.from[0],-1):''}<small>Arama · konuşma dökümü</small></div>`
      :`<div class="phth"><div class="phav">${s.kind==='wa'?'👤':'💬'}</div>${s.from?seg(s.from[0],-1):''}</div>`;
    stage.innerHTML=`<h2>${esc(s.h||'Bu mesaj gerçek mi?')}</h2><p class="lead">${fmt(s.b||'Şüpheli bulduğun yerlere dokun, sonra karar ver.')}</p>
      <div class="phx ph-${s.kind||'sms'}"><div class="phtop">${PHK[s.kind||'sms']}</div>${head}<div class="phbub">${body}</div>${s.att?`<div class="phatt">📎 ${seg(s.att[0],'a')}</div>`:''}</div>
      <div class="phfl" id="phfl"></div><div class="phv"><button class="btn ghost" data-v="1">🚩 Sahte</button><button class="btn ghost" data-v="0">✅ Gerçek</button></div>`;
    const reason=i=>i===-1?s.from[1]:i==='a'?s.att[1]:P[i][1];
    const list=()=>{$('phfl').innerHTML=[...hit_].map(i=>`<div>🚩 ${esc(reason(i))}</div>`).join('')+(miss.size?`<div class="phm">${miss.size} yerde şüpheli bir şey yok.</div>`:'');};
    stage.querySelectorAll('.phs').forEach(el=>el.onclick=()=>{if(lock)return;const k=el.dataset.i,i=k==='a'?'a':+k;
      if(flags.includes(i)){if(hit_.has(i))return;hit_.add(i);el.classList.add('flag');if(SOUND&&A())tok();}else{if(miss.has(i))return;miss.add(i);el.classList.add('fine');}list();});
    stage.querySelectorAll('.phv button').forEach(b=>b.onclick=()=>{if(lock)return;lock=true;const v=b.dataset.v==='1',okV=v===!!s.fake,found=hit_.size,ok=okV&&found>=need;
      stage.querySelectorAll('.phs').forEach(el=>{const k=el.dataset.i,i=k==='a'?'a':+k;if(flags.includes(i)&&!hit_.has(i))el.classList.add('flag','late');});
      $('phfl').innerHTML=flags.map(i=>`<div class="${hit_.has(i)?'':'late'}">🚩 ${esc(reason(i))}</div>`).join('')||'<div>Bu mesajda bir tuzak işareti yok.</div>';
      stage.querySelectorAll('.phv button').forEach(x=>x.disabled=true);b.classList.add(okV?'right':'wrong');
      if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:s.fake?'Tuzağı yakaladın':'Doğru: bu gerçek',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
      if(tries===1)cur.tot++;cur.combo=0;buzz();
      bar({fb:{ok:false,t:!okV?(s.fake?'Bu sahteydi':'Bu aslında gerçek'):`${found} işaret buldun, en az ${need} gerekiyordu`,x:fmt(s.ex||'')},alt:tries>=2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Bir daha bak',on:run}});});
    bar({main:{l:'Sahte mi, gerçek mi? Yukarıdan seç',dis:true,on:()=>{}}});};
  run();};

/* registrable domain: last two labels, three for second-level country domains like gov.tr */
const PHSLD=/\.(com|gov|org|edu|net|gen|bel|k12|av|bbs|co|ac|pol|tsk)\.(tr|uk)$/;
function phOwner(host){const L=host.split('.');return PHSLD.test(host)?L.length-3:L.length-2;}
R.url=function(s){const id=++PHSID,m=/^(https?:\/\/)?([^/?#]+)(.*)$/.exec(s.u),proto=m[1]||'',host=m[2],rest=m[3]||'',labs=host.split('.'),own=phOwner(host);s._ans=labs[own];let tries=0,lock=false;
  stage.innerHTML=`<h2>${esc(s.h||'Bu adres kimin?')}</h2><p class="lead">${fmt(s.b||'Adresin sahibini gösteren kısma dokun.')}</p>
    <div class="phurl"><span class="phlock">🔒</span><span class="phpr">${esc(proto)}</span>${labs.map((l,i)=>`<button class="phl" data-i="${i}">${esc(l)}</button>${i<labs.length-1?'<span class="phdot">.</span>':''}`).join('')}<span class="phrest">${esc(rest)}</span></div><p class="hfcue" id="phst"></p>`;
  stage.querySelectorAll('.phl').forEach(b=>b.onclick=()=>{if(lock)return;const i=+b.dataset.i;tries++;
    if(i===own){lock=true;b.classList.add('right');stage.querySelectorAll('.phl').forEach((x,j)=>{if(j>own)x.classList.add('tail');else if(j<own)x.classList.add('sub');});
      $('phst').innerHTML=`Sahibi: <b>${esc(labs.slice(own).join('.'))}</b>. Solundaki her şey ${own?'onun kendi seçtiği alt adlar':'yok'}; sağındaki ${labs.length-own-1>1?'uzantılar':'uzantı'} ülke ya da türü gösterir.`;
      if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(tries===1);if(tries>1)ding(0);upd();bar({fb:{ok:true,t:tries===1?cheer():'Tamam',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    b.classList.add('wrong');buzz();if(tries===1)cur.tot++;cur.combo=0;
    $('phst').innerHTML=i<own?'Bu, adresin <b>solunda</b> kalan bir alt ad: sahibi istediği her şeyi buraya yazabilir.':'Bu kısım sadece uzantı (.com, .tr gibi). Sahip, uzantının hemen solundaki addır'+(PHSLD.test(host)?' (com.tr, gov.tr gibi iki parçalı uzantılarda ikisinin solu).':'.');});
  bar({main:{l:'Adrese dokun',dis:true,on:()=>{}}});};

HERO.phish={html:()=>`<div class="hph"><div class="phx ph-sms"><div class="phtop">Mesajlar</div><div class="phth"><div class="phav">💬</div><span class="phs flag">+44 7700 900123</span></div><div class="phbub">Kargonuz gümrükte bekliyor. <span class="phs flag">24 saat içinde</span> 39,90 TL ödemezseniz iade edilecek: <span class="phs flag">kargo-takip.info-tr.com</span></div></div></div>`,bind:()=>{}};
/* phchat  a conversation that unfolds turn by turn (s.kind call | wa). Each turn: their lines (s.turns[i].m), an optional
           SMS that lands meanwhile (sms), and replies o:[{t, r: next|lose|win, x, a}]. next: they answer with a[] and the
           next turn comes; lose: what happens next is shown, then the learner takes the reply back; win: the step ends.
           The last turn has no next. bot: picks the first win reply.                                                     */
R.phchat=function(s){const T=s.turns;let k=0,miss=0,log=[];
  const bub=(w,t)=>`<div class="pcxm ${w}">${w==='sys'?t:esc(t)}</div>`;
  const draw=(opts)=>{$('pcxl').innerHTML=log.join('');$('pcxo').innerHTML=opts?T[k].o.map((o,i)=>`<button class="pcxb" data-i="${i}">${esc(o.t)}</button>`).join(''):'';
    $('pcxl').scrollTop=1e6;$('pcxo').querySelectorAll('.pcxb').forEach(b=>b.onclick=()=>pick(+b.dataset.i));};
  const turn=()=>{const t=T[k];t.m.forEach(x=>log.push(bub('them',x)));if(t.sms)log.push(bub('sys',`<b>📩 SMS</b> ${esc(t.sms)}`));draw(true);bar({main:{l:'Bir cevap seç',dis:true,on:()=>{}}});};
  const pick=i=>{const o=T[k].o[i];log.push(bub('me',o.t));
    if(o.r==='lose'){miss++;buzz();cur.combo=0;log.push(bub('bad',o.x));draw(false);
      bar({fb:{ok:false,t:'Böyle olurdu',x:'Cevabını geri al ve başka bir yol seç.'},main:{l:'Geri al',on:()=>{log.splice(-2,2);draw(true);bar({main:{l:'Bir cevap seç',dis:true,on:()=>{}}});}}});return;}
    if(o.r==='win'){draw(false);if(!miss){cur.tot++;cur.ok++;}else cur.tot++;cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:miss?`Kurtuldun (${miss} hatayla)`:'Kurtuldun',x:fmt(o.x||'')+(s.ex?' '+fmt(s.ex):'')},main:{l:'Devam',on:next}});return;}
    (o.a||[]).forEach(x=>log.push(bub('them',x)));k++;turn();};
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="pcx ${s.kind==='call'?'pcxcall':''}"><div class="pcxtop">${s.kind==='call'?'📞 ':''}${esc(s.who)}${s.kind==='call'?' <small>arama sürüyor</small>':''}</div><div class="pcxl" id="pcxl"></div></div><div class="pcxo" id="pcxo"></div>`;
  turn();
  s._auto=()=>{for(;;){const w=T[k].o.findIndex(o=>o.r==='win');if(w>=0){pick(w);return;}pick(T[k].o.findIndex(o=>o.r==='next'));}};};
