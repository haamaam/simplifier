{
const DATA=JSON.parse(document.getElementById('courses').textContent),CATS=DATA.cats,SHQ=(new URLSearchParams(location.search).get('kurs')||'').split(',').filter(Boolean),SHC=DATA.courses.filter(c=>SHQ.includes(c.id)),SHR=new URLSearchParams(location.search).has('kurs'),CAT=SHR?SHC:DATA.courses,LOADED={},BUNDLE={}; /* SHR: opened through a share link, only those courses exist (src/mods/paylas.js) */
CAT.forEach(c=>{if(!c.theme)c.theme=(CATS.find(k=>k.id===c.cat)||{}).theme||'kirmizi';});
let C=null,LS=[];
const THEME={kirmizi:'#d9322a',turuncu:'#c9581a',mavi:'#2457d6',petrol:'#0f6b6b',kahve:'#7a4a24',yesil:'#2f7d32',mor:'#6a3fb5',pembe:'#c2306b',lacivert:'#1f3a8a'};
const lower=s=>String(s).toLocaleLowerCase('tr');
const rnd=n=>Math.floor(Math.random()*n);
const pick=a=>a[rnd(a.length)];
const shuffle=a=>{for(let i=a.length-1;i>0;i--){const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;};
const idx=n=>[...Array(n).keys()];
const fmtN=n=>Number(n).toLocaleString('tr-TR',{maximumFractionDigits:2});
const $=id=>document.getElementById(id);
const on=(id,fn)=>{const e=$(id);if(e)e.onclick=fn};
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt=s=>esc(s).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/\[\[(kk|sn|hh)\|(.+?)\]\]/g,'<span class="ikt $1">$2</span>').replace(/\n/g,'<br>');
const bits=s=>[...(s||'........')].map(c=>c==='x'?1:0);
const pat=p=>({hh:bits(p.hh),sn:bits(p.sn),kk:bits(p.kk)});
const IC={book:'<path d="M4 6c3-1.6 6-1.6 8 0v13c-2-1.6-5-1.6-8 0zM20 6c-3-1.6-6-1.6-8 0v13c2-1.6 5-1.6 8 0z"/>',
play:'<path d="M8 5l11 7-11 7z"/>',sticks:'<path d="M5 20L16.5 8.5M19 20L7.5 8.5"/><circle cx="17.5" cy="7.5" r="2"/><circle cx="6.5" cy="7.5" r="2"/>',
eye:'<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
check:'<path d="M5 12.5l4.5 4.5L19 7.5"/>',lock:'<rect x="6" y="11" width="12" height="9" rx="2"/><path d="M8.5 11V8a3.5 3.5 0 017 0v3"/>',
bolt:'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',speaker:'<path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16 9a4 4 0 010 6M18.5 6.5a7.5 7.5 0 010 11"/>',flame:'<path d="M12 2c1 4 6 6 6 11.5a6 6 0 01-12 0c0-3 1.8-4.4 2.3-7 1.8 1.2 2.7 3 2.7 5 1.3-2.2 1.5-5.6 1-9.5z"/>',
redo:'<path d="M20 12a8 8 0 11-2.6-5.9"/><path d="M20 4v5h-5"/>'};
const ico=(n,c)=>`<svg class="ic ${c||''}" viewBox="0 0 24 24" aria-hidden="true">${IC[n]}</svg>`;
const TAGI={'Öğren':'book','Yap':'sticks','İzle':'eye'};
const NM={kk:'Bas davul',sn:'Trampet',hh:'Hi-hat'};
const CNT=['1','ve','2','ve','3','ve','4','ve'];
const ROWS=[['hh','Hi-hat'],['sn','Trampet'],['kk','Bas']];

/* audio */
let ac=null,noise=null,bus=null,raf=0,tmo=0,loop=null,sink=null;
function A(){
  if(!ac){const AC=window.AudioContext||window.webkitAudioContext;if(!AC)return null;ac=new AC();
    const n=ac.sampleRate;noise=ac.createBuffer(1,n,n);const d=noise.getChannelData(0);for(let i=0;i<n;i++)d[i]=Math.random()*2-1;}
  if(ac.state==='suspended')ac.resume();return ac;}
function env(g,t,v,dur){g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(v,t+0.003);g.gain.exponentialRampToValueAtTime(0.0001,t+dur);}
function osc(t,type,f1,f2,v,dur,d){const o=ac.createOscillator(),g=ac.createGain();o.type=type;o.frequency.setValueAtTime(f1,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+dur*0.35);env(g,t,v,dur);o.connect(g).connect(d);o.start(t);o.stop(t+dur+0.02);}
function nz(t,f,v,dur,d){const s=ac.createBufferSource();s.buffer=noise;const fl=ac.createBiquadFilter();fl.type='highpass';fl.frequency.value=f;const g=ac.createGain();env(g,t,v,dur);s.connect(fl).connect(g).connect(d);s.start(t);s.stop(t+dur+0.02);}
const click=(t,acc,d,soft)=>osc(t,'square',soft?780:acc?1760:1050,0,soft?0.07:acc?0.32:0.16,0.05,d);
const kick=(t,d)=>osc(t,'sine',150,42,1,0.4,d);
const snare=(t,d)=>{nz(t,1800,0.7,0.2,d);osc(t,'triangle',220,160,0.45,0.12,d);};
const hat=(t,d,v)=>nz(t,7500,v||0.25,0.05,d);
const tok=()=>osc(ac.currentTime+0.003,'triangle',620,0,0.35,0.06,ac.destination);
const SND={kk:kick,sn:snare,hh:hat};
function newBus(){stopAll();bus=ac.createGain();bus.connect(ac.destination);return bus;}
function track(ts,cb,done){cancelAnimationFrame(raf);let i=0;const st=()=>{while(i<ts.length&&ts[i]<=ac.currentTime){cb(i);i++;}if(i<ts.length)raf=requestAnimationFrame(st);else if(done)tmo=setTimeout(done,420);};raf=requestAnimationFrame(st);}
function stopLoop(){if(loop){clearInterval(loop.iv);cancelAnimationFrame(loop.r);const f=loop.f;loop=null;f(-1);}}
let tmr=0;
function stopAll(){cancelAnimationFrame(raf);clearTimeout(tmo);clearInterval(tmr);try{window.speechSynthesis&&speechSynthesis.cancel()}catch(e){}sink=null;stopLoop();if(bus){try{bus.disconnect()}catch(e){}bus=null;}}
function startLoop(bpm,getP,f){
  if(!A())return;const b=newBus(),dt=60/bpm/2,q=[];let next=ac.currentTime+0.1,s=0;
  const tick=()=>{while(next<ac.currentTime+0.14){const p=getP();for(const r of ['hh','sn','kk'])if(p[r][s])SND[r](next,b,r==='hh'?0.22:0);q.push([next,s]);next+=dt;s=(s+1)%8;}};
  const vis=()=>{if(!loop)return;while(q.length&&q[0][0]<=ac.currentTime)f(q.shift()[1]);loop.r=requestAnimationFrame(vis);};
  tick();loop={iv:setInterval(tick,25),r:0,f};loop.r=requestAnimationFrame(vis);}
const OPEN=[82.41,110,146.83,196,246.94,329.63],PB={};
function pluckBuf(f){const k=Math.round(f*10);if(PB[k])return PB[k];const sr=ac.sampleRate,N=Math.max(2,Math.round(sr/f)),len=Math.round(sr*1.8),out=new Float32Array(len),q=new Float32Array(N);for(let i=0;i<N;i++)q[i]=Math.random()*2-1;let p=0;for(let i=0;i<len;i++){const v=q[p],n=q[(p+1)%N];q[p]=0.4985*(v+n);out[i]=v;p=(p+1)%N;}const b=ac.createBuffer(1,len,sr);b.getChannelData(0).set(out);return PB[k]=b;}
function strum(ch){if(!A())return;const b=newBus(),t0=ac.currentTime+0.03;[...ch].forEach((c,i)=>{if(c==='x')return;const s=ac.createBufferSource(),g=ac.createGain();s.buffer=pluckBuf(OPEN[i]*2**(+c/12));g.gain.value=0.22;s.connect(g).connect(b);s.start(t0+i*0.035);});}
/* feedback sounds: short and soft; can be switched off from the library footer */
let SOUND=true;try{SOUND=localStorage.getItem('simplifier-sound')!=='off'}catch(e){}
function ding(combo){if(!SOUND||!A())return;const t=ac.currentTime+0.01,up=Math.min(combo||0,6)*40;osc(t,'sine',660+up,0,0.18,0.12,ac.destination);osc(t+0.09,'sine',990+up,0,0.16,0.18,ac.destination);}
function buzz(){if(!SOUND||!A())return;osc(ac.currentTime+0.01,'triangle',220,150,0.16,0.22,ac.destination);}
function chime(){if(!A())return;[0,0.25,0.5].forEach((d,i)=>osc(ac.currentTime+0.02+d,'sine',[880,1100,1320][i],0,0.3,0.4,ac.destination));}
function voices(lang){try{return speechSynthesis.getVoices().filter(v=>v.lang&&v.lang.toLowerCase().startsWith(lang.slice(0,2).toLowerCase()));}catch(e){return [];}}
function speak(t,lang){try{if(!window.speechSynthesis||!window.SpeechSynthesisUtterance)return false;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang=lang;const v=voices(lang)[0];if(v)u.voice=v;u.rate=0.9;speechSynthesis.speak(u);return true;}catch(e){return false;}}
function voiceNote(id,lang){const set=()=>{const el=$(id);if(el&&!voices(lang).length)el.textContent='Cihazında bu dilin sesi bulunamadı; okunuş yanlış çıkabilir. Telefonunun ayarlarından bu dilin sesini indirebilirsin.';};try{if(window.speechSynthesis){if(speechSynthesis.getVoices().length)set();else speechSynthesis.addEventListener('voiceschanged',set,{once:true});}else{const el=$(id);if(el)el.textContent='Bu cihaz seslendirmeyi desteklemiyor.';}}catch(e){}}
function chordSvg(ch){const fr=[...ch].map(c=>c==='x'?-1:+c),hi=Math.max(0,...fr),lo=Math.min(...fr.filter(v=>v>0).concat([99])),base=hi>5?lo:1,X=i=>40+i*34,Y=j=>56+j*40,NM=['Mi','La','Re','Sol','Si','Mi'];
  let g=`<svg viewBox="0 0 250 300" role="img" aria-label="Akor şeması ${ch}">`;
  for(let j=0;j<=5;j++)g+=`<line class="${j===0&&base===1?'nut':'fr'}" x1="${X(0)}" x2="${X(5)}" y1="${Y(j)}" y2="${Y(j)}"/>`;
  for(let i=0;i<6;i++)g+=`<line class="s" x1="${X(i)}" x2="${X(i)}" y1="${Y(0)}" y2="${Y(5)}"/><text class="sl" x="${X(i)}" y="${Y(5)+22}" text-anchor="middle">${NM[i]}</text>`;
  if(base>1)g+=`<text class="mx" x="${X(5)+14}" y="${Y(0)+26}">${base}</text>`;
  fr.forEach((f,i)=>{if(f<0)g+=`<text class="mx" x="${X(i)}" y="${Y(0)-14}" text-anchor="middle">×</text>`;else if(f===0)g+=`<circle class="oc" cx="${X(i)}" cy="${Y(0)-19}" r="7"/>`;});
  return g;}
function chordDots(ch,fg){const fr=[...ch].map(c=>c==='x'?-1:+c),hi=Math.max(0,...fr),lo=Math.min(...fr.filter(v=>v>0).concat([99])),base=hi>5?lo:1,X=i=>40+i*34,Y=j=>56+j*40;let g='';
  fr.forEach((f,i)=>{if(f>0){const cy=Y(f-base)+20;g+=`<circle class="dot" cx="${X(i)}" cy="${cy}" r="13"/>`;if(fg&&/[1-4]/.test(fg[i]))g+=`<text class="dn" x="${X(i)}" y="${cy+5}" text-anchor="middle">${fg[i]}</text>`;}});return g+'</svg>';}
function chordBlock(id,ch,fg,name){return `<div class="fbx">${name?`<div class="fbn">${esc(name)}</div>`:''}<button class="fbb" id="${id}" aria-label="Akoru çal">${chordSvg(ch)}${chordDots(ch,fg)}</button><div class="ctl" style="margin-top:4px">${lb(id+'p','Akoru çal')}</div></div>`;}
function bindChord(id,ch){on(id,()=>strum(ch));on(id+'p',()=>{flash($(id+'p').firstChild);strum(ch);});}
function flash(el){if(!el)return;el.classList.remove('fl');void el.offsetWidth;el.classList.add('fl');}
function lite(el){if(!el)return;el.classList.add('lit');setTimeout(()=>el.classList.remove('lit'),170);}
function metro(bpm,n,acc,cb){if(!A())return;const b=newBus(),dt=60/bpm,t0=ac.currentTime+0.1,ts=[];for(let i=0;i<n;i++){const t=t0+i*dt;click(t,acc(i),b);ts.push(t);}track(ts,cb);}
function kitHit(root,r){const g=root&&root.querySelector('.kit .'+r);if(g&&!RM&&g.animate)g.animate([{transform:'scale(1)'},{transform:'scale(1.08)'},{transform:'scale(1)'}],{duration:200});}
function playPart(r,root){if(!A())return;SND[r](ac.currentTime+0.005,ac.destination,0.3);kitHit(root,r);}

/* drawing */
function kit(){return `<svg class="kit" viewBox="0 0 340 214" role="img" aria-label="Davul seti: hi-hat, trampet ve bas davul">
<ellipse cx="172" cy="201" rx="158" ry="10" fill="#000" opacity=".18"/>
<path d="M322 52V150" stroke="#8e979e" stroke-width="4" stroke-linecap="round"/><ellipse cx="302" cy="50" rx="38" ry="7" fill="#d9a033"/><ellipse cx="296" cy="48.5" rx="22" ry="2.2" fill="#f2cf7a"/>
<g><path d="M266 160L262 199M310 160L314 199" stroke="#8e979e" stroke-width="4" stroke-linecap="round"/><rect x="260" y="112" width="56" height="52" rx="3" fill="#a3241c"/><rect x="260" y="112" width="13" height="52" fill="#c9392f"/><rect x="302" y="112" width="14" height="52" fill="#7d1a14"/><ellipse cx="288" cy="112" rx="28" ry="7" fill="#f6eee7" stroke="#d3d8dc" stroke-width="2.5"/></g>
<g class="hh"><path d="M46 92V199M46 174L25 199M46 174L67 199" stroke="#8e979e" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="46" cy="97" rx="36" ry="6" fill="#b07e18"/><ellipse cx="46" cy="89" rx="36" ry="6.5" fill="#d9a033"/><ellipse cx="40" cy="87.6" rx="20" ry="2.2" fill="#f2cf7a"/><ellipse cx="46" cy="87" rx="7" ry="3" fill="#b07e18"/></g>
<g class="sn"><path d="M108 140V199M108 176L88 199M108 176L128 199" stroke="#8e979e" stroke-width="4" fill="none" stroke-linecap="round"/><rect x="78" y="116" width="60" height="26" rx="3" fill="#2457d6"/><rect x="78" y="116" width="14" height="26" fill="#4d7bf0"/><rect x="124" y="116" width="14" height="26" fill="#1a3f9e"/><g fill="#d3d8dc"><rect x="96" y="122" width="4" height="14" rx="1.5"/><rect x="106" y="122" width="4" height="14" rx="1.5"/><rect x="116" y="122" width="4" height="14" rx="1.5"/></g><ellipse cx="108" cy="116" rx="30" ry="7.5" fill="#f6eee7" stroke="#d3d8dc" stroke-width="2.5"/></g>
<g><rect x="178" y="58" width="48" height="32" rx="3" fill="#a3241c"/><rect x="178" y="58" width="12" height="32" fill="#c9392f"/><rect x="214" y="58" width="12" height="32" fill="#7d1a14"/><ellipse cx="202" cy="58" rx="24" ry="6.5" fill="#f6eee7" stroke="#d3d8dc" stroke-width="2.5"/></g>
<g class="kk"><path d="M164 178L150 199M236 178L250 199" stroke="#8e979e" stroke-width="4" stroke-linecap="round"/><circle cx="200" cy="142" r="56" fill="#a3241c"/><path d="M146 156a56 56 0 0 0 108 0" fill="#7d1a14"/><circle cx="200" cy="142" r="46" fill="#f6eee7" stroke="#d3d8dc" stroke-width="3"/><path d="M167 121a40 40 0 0 1 30-17" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="200" cy="142" r="17" fill="none" stroke="#d9322a" stroke-width="5"/><circle cx="200" cy="142" r="6" fill="#d9322a"/></g>
</svg>`;}
function bindKit(root){for(const r of ['kk','sn','hh']){const g=root.querySelector('.kit .'+r);if(g)g.addEventListener('pointerdown',e=>{e.preventDefault();playPart(r,root);});}}
const lb=(id,l,c)=>`<button class="listen ${c||''}" id="${id}">${c?'':`<span class="ld">${ico('play','f')}</span>`}<span class="lt">${esc(l)}</span></button>`;

/* state */
let KEY='';
const S={done:[],xp:0,last:'',streak:0,rev:{}};
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function readP(id){try{return JSON.parse(localStorage.getItem('simplifier-'+id+'-v2')||localStorage.getItem('simplifier-'+id+'-v1')||'null')||{}}catch(e){return {}}}
const day=o=>{const d=new Date();d.setDate(d.getDate()+o);return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate();};
const streakNow=()=>S.last===day(0)||S.last===day(-1)?S.streak:0;
function bumpStreak(){if(S.last===day(0))return;S.streak=S.last===day(-1)?S.streak+1:1;S.last=day(0);}

/* spaced repetition (Leitner): box 0..4, the next review comes after INT[box] days */
const INT=[1,2,4,8,16];
const iso=o=>{const d=new Date();d.setDate(d.getDate()+o);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');};
const dateTR=s=>{const[y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d).toLocaleDateString('tr-TR',{day:'numeric',month:'long'});};
const allDone=(c=C,st=S)=>c.units.every(u=>u.lessons.every(l=>(st.done||[]).includes(l.id)));
const dueCards=(c=C,st=S)=>(c.review||[]).filter(r=>st.rev&&st.rev[r.k]&&st.rev[r.k].due<=iso(0));
function seedRev(o){let n=0;for(const r of C.review||[])if(!S.rev[r.k]){S.rev[r.k]={b:0,due:iso(o)};n++;}return n;}
function load(){Object.assign(S,{done:[],xp:0,last:'',streak:0,rev:{}},readP(C.id));S.rev=S.rev||{};
  /* courses completed before the review system existed: their review cards are due today */
  if(allDone()&&seedRev(0))save();}

/* home */
function renderHome(){
  const ci=LS.findIndex(l=>!S.done.includes(l.id)),mins=LS.reduce((a,l)=>a+l.mins,0),due=dueCards();
  $('stats').innerHTML=`<span class="chip">${ico('bolt','f b')}${S.xp} XP</span><span class="chip">${ico('flame','f r')}${streakNow()} günlük seri</span><span class="chip">${S.done.filter(id=>LS.some(l=>l.id===id)).length}/${LS.length} ders</span>${due.length?`<span class="chip">${ico('redo')}${due.length} tekrar</span>`:''}`;
  $('sub').textContent=`${C.sub} ${LS.length} kısa ders, yaklaşık ${mins} dakika.`;
  const X=[0,56,84,56,0,-56];let gi=0;
  let h=C.units.map(u=>`<section class="ublk">${u.title?`<div class="unit"><h2>${esc(u.title)}</h2><p>${esc(u.desc)}</p></div>`:''}<ol class="path">${u.lessons.map((l,li)=>{const i=gi++,done=S.done.includes(l.id),now=i===ci,todo=!done&&!now;
    return `<li${now?' class="cur"':''} style="--x:${X[li%6]}"><div class="nwrap">${now?'<span class="bub">Başla</span>':''}<button class="node${now?' now':''}${todo?' todo':''}" data-i="${i}" aria-label="${i+1}. ders: ${esc(l.title)}${done?', tamamlandı':''}">${ico(done?'check':TAGI[l.tag])}</button></div><b class="nt">${esc(l.title)}</b><span class="nm">${esc(l.tag)}, ${l.mins} dk</span></li>`;}).join('')}</ol></section>`).join('');
  if(allDone()&&(C.review||[]).length){
    const nextDue=Object.values(S.rev).map(r=>r.due).sort()[0];
    h+=`<section class="ublk"><div class="unit"><h2>Tekrar</h2><p>${due.length?`${due.length} kart tekrar için hazır. Bildiklerin giderek daha seyrek gelir.`:`Bugünlük tekrar yok. Sonraki tekrar: ${nextDue?dateTR(nextDue):'yakında'}.`}</p></div>${due.length?`<div class="revgo"><button class="btn" id="revgo">Tekrara başla</button></div>`:'<div class="revgo"></div>'}</section>`;}
  $('units').innerHTML=vfKart()+h;on('vfac',vfAc);
  $('units').querySelectorAll('.node').forEach(b=>b.onclick=()=>openLesson(+b.dataset.i));
  on('revgo',openReview);
}
function home(){stopAll();cur=null;$('lesson').hidden=true;$('home').hidden=false;renderHome();}
/* library: catalog only (course content is fetched when a course is opened) */
let LF={cat:'',q:''};
function progOf(c){const p=readP(c.id),d=Math.min(c.n,(p.done||[]).length),due=Object.values(p.rev||{}).filter(r=>r.due<=iso(0)).length;return {d,due,touched:d>0||(p.xp||0)>0};}
function card(c,small){const {d,due}=progOf(c);
  return `<a class="cc${small?' sm':''}" href="#${esc(c.id)}"><span class="ci" style="background:${THEME[c.theme]||THEME.kirmizi}">${esc(c.icon||[...c.title][0])}</span><span class="ct"><b>${esc(c.title)}</b>${small?'':`<span>${esc(c.sub)}</span>`}<span>${d}/${c.n} ders · ${c.mins} dk${due?` · <em class="due">${due} tekrar</em>`:''}</span><span class="cp"><i style="width:${c.n?d/c.n*100:0}%"></i></span></span></a>`;}
/* flagship courses: long, multi-unit, built around their own simulator; shown big and first */
function fcard(c){const {d}=progOf(c);
  return `<a class="amc" href="#${esc(c.id)}" style="--c:${THEME[c.theme]||THEME.kirmizi}"><span class="ami">${esc(c.icon||'')}</span><b>${esc(c.title)}</b><span class="ams">${esc(c.sub)}</span><span class="amm">${c.u} bölüm · ${c.n} ders · ${c.mins} dk${d?` · ${d}/${c.n} tamam`:''}</span><span class="cp"><i style="width:${c.n?d/c.n*100:0}%"></i></span></a>`;}
function renderLib(){
  const nl=CAT.reduce((a,c)=>a+c.n,0),q=lower(LF.q.trim());
  const go=CAT.filter(c=>{const p=progOf(c);return (p.touched&&p.d<c.n)||p.due;});
  $('cont').innerHTML=go.length&&!q?`<h2 class="sh">Devam et</h2><div class="row2">${go.map(c=>card(c,true)).join('')}</div>`:'';
  const hit=CAT.filter(c=>!q||lower(c.title+' '+c.sub+' '+((CATS.find(k=>k.id===c.cat)||{}).name||'')).includes(q));
  $('flag').innerHTML=(q||SHR?'':`<button class="feedgo" id="feedgo"><span class="fgi">⚡</span><b>Kısa bilgiler</b><span>${DATA.feed.n} kart · yukarı kaydırarak öğren</span></button>`)+
    `<h2 class="sh">${q?'Sonuçlar':'Kurslar'}</h2>${hit.length?`<div class="amg">${hit.map(fcard).join('')}</div>`:`<p class="empty">${SHR?'Bu linkteki kurs artık yok.':`“${esc(LF.q)}” için kurs bulunamadı.`}</p>`}`;
  on('feedgo',()=>{location.hash='akis';});
  $('chips').innerHTML='';$('clist').innerHTML='';
  $('libabout').textContent=`${CAT.length} kurs, ${nl} ders${SHR?'':`, ${DATA.feed.n} kısa bilgi`}. İlerlemen yalnızca bu cihazda saklanır.`;
  $('snd').textContent='Sesler: '+(SOUND?'açık':'kapalı');}

/* short-facts feed: full-screen cards, swiped vertically; facts, guess questions and true/false */
const FEED={cards:[],src:[],next:0,busy:false,at:0,jump:-1};
/* position = the card on screen: its file and its place in that file, so the feed resumes there */
function feedPos(v){try{if(v===undefined)return [+localStorage.getItem('simplifier-feed')||0,+localStorage.getItem('simplifier-feed-k')||0];localStorage.setItem('simplifier-feed',v[0]);localStorage.setItem('simplifier-feed-k',v[1]);}catch(e){return [0,0];}}
function feedLoad(){if(FEED.busy||FEED.end)return;const fs=DATA.feed.files;if(!fs.length)return;
  if(FEED.next>=fs.length){FEED.end=true;FEED.src.push([fs.length-1,9999]);feedAdd([{t:'end',th:'lacivert'}]);return;}
  FEED.busy=true;const fi=FEED.next;FEED.next++;
  fetch('k/'+fs[fi]).then(r=>r.json()).then(cs=>{FEED.busy=false;FEED.src.push(...cs.map((_,k)=>[fi,k]));feedAdd(cs);
    if(FEED.jump>0){const el=$('fd').children[FEED.jump];if(el)$('fd').scrollTop=el.offsetTop;}FEED.jump=-1;}).catch(()=>{FEED.busy=false;});}
function feedGo(d){const el=$('fd').children[FEED.at+d];if(el)el.scrollIntoView({behavior:'smooth',block:'start'});}
function feedCard(c,n){const th=THEME[c.th]||THEME.mor;
  let body='';
  if(c.t==='i')body=`<p class="fk">Bilmeye değer</p><h3>${esc(c.h)}</h3><p>${fmt(c.b)}</p>`;
  else if(c.t==='q')body=`<h3>${esc(c.q)}</h3><div class="fo">${c.o.map((o,i)=>`<button data-i="${i}">${esc(o)}</button>`).join('')}</div><p class="fx" hidden>${fmt(c.ex)}</p>`;
  else if(c.t==='m')body=`<p class="fk">Çoğu kişi şuna inanır:</p><h3 class="fmyth">${fmt(c.s)}</h3><button class="fbt frev">Gerçek ne?</button><p class="fx" hidden><b>Aslında:</b> ${fmt(c.ex)}</p>`;
  else if(c.t==='c')body=`<div class="fhero">${HERO[c.hero]?HERO[c.hero].html():''}</div><h3>${esc(c.c)}</h3><p>${esc(c.hook)}</p><button class="fbt fgo" data-id="${esc(c.id)}">Kursa git →</button>`;
  else if(c.t==='end')body=`<h3>Şimdilik hepsi bu</h3><p>Buradaki her kart elle seçildi: çoğu kişinin bilmediği ya da yanlış bildiği şeyler. Yenileri ekledikçe burada görünecek.</p><button class="fbt fgo" data-id="">Kurslara dön</button>`;
  else body=`<p class="fk">Doğru mu, yanlış mı?</p><h3>${fmt(c.s)}</h3><div class="fo two"><button data-v="0">Yanlış</button><button data-v="1">Doğru</button></div><p class="fx" hidden>${fmt(c.ex)}</p>`;
  return `<section class="fcard f${c.t}" style="--c:${th}" data-n="${n}"><div class="fin2">${c.t==='end'?'':`<span class="ftop">${esc(c.i)} ${c.t==='c'?'Amiral kurs':esc(c.c)}</span>`}${body}</div></section>`;}
function feedAdd(cs){const fd=$('fd'),start=FEED.cards.length;FEED.cards.push(...cs);
  fd.insertAdjacentHTML('beforeend',cs.map((c,i)=>feedCard(c,start+i)).join(''));
  fd.querySelectorAll('.fcard:not(.on)').forEach(el=>{el.classList.add('on');const c=FEED.cards[+el.dataset.n];
    const rv=el.querySelector('.frev');if(rv)rv.onclick=()=>{rv.hidden=true;el.querySelector('.fx').hidden=false;el.querySelector('.fmyth').classList.add('done');};
    const go=el.querySelector('.fgo');if(go)go.onclick=()=>{location.hash=go.dataset.id;};
    if(c.t==='c'&&HERO[c.hero]&&HERO[c.hero].bind)HERO[c.hero].bind(el.querySelector('.fhero'));
    el.querySelectorAll('.fo button').forEach(b=>b.onclick=()=>{if(el.classList.contains('done'))return;el.classList.add('done');
      const ok=c.t==='q'?+b.dataset.i===c.a:!!+b.dataset.v===c.v;b.classList.add(ok?'ok':'no');
      if(c.t==='q')el.querySelectorAll('.fo button')[c.a].classList.add('ok');else el.querySelector(`.fo button[data-v="${c.v?1:0}"]`).classList.add('ok');
      el.querySelector('.fx').hidden=false;if(ok)ding(1);else buzz();});
    FEED.io.observe(el);});}
function showFeed(){$('lib').hidden=true;$('home').hidden=true;$('feed').hidden=false;document.title='Kısa bilgiler';
  if(FEED.io)return;
  let [f,k]=feedPos();if(f>=DATA.feed.files.length||k>=9999){f=0;k=0;}FEED.next=f;FEED.jump=k;
  FEED.io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const n=+e.target.dataset.n;FEED.at=n;$('fprev').hidden=!n;
    if(FEED.src[n])feedPos(FEED.src[n]);if(n>=FEED.cards.length-4)feedLoad();}),{root:$('fd'),threshold:0.6});
  feedLoad();}
function setTheme(t){const r=document.documentElement;[...r.classList].forEach(k=>{if(k.startsWith('t-'))r.classList.remove(k)});if(t)r.classList.add('t-'+t);}
function loadCourse(meta){if(LOADED[meta.id])return Promise.resolve(LOADED[meta.id]);
  const f=meta.f,p=BUNDLE[f]||(BUNDLE[f]=fetch('c/'+f).then(r=>{if(!r.ok)throw new Error(r.status);return r.json();}).catch(e=>{delete BUNDLE[f];throw e;}));
  return p.then(b=>{const c=b[meta.id];if(!c)throw new Error('missing');return (LOADED[meta.id]=Object.assign(c,{icon:meta.icon,theme:meta.theme}));});}
function openCourse(c){C=c;LS=C.units.flatMap(u=>u.lessons);KEY='simplifier-'+C.id+'-v2';load();
  setTheme(C.theme||'kirmizi');
  $('ttl').textContent=C.title;document.title=C.title;
  $('about').textContent=`Bu kurs ${new Set(LS.flatMap(l=>l.steps.map(s=>s.t))).size} alıştırma tipinden oluşan bir veri dosyasından çiziliyor. İlerlemen yalnızca bu tarayıcıda saklanır.`;
  $('heroArt').innerHTML='';if(HERO[C.hero]){$('heroArt').innerHTML=HERO[C.hero].html();HERO[C.hero].bind($('heroArt'));}else if(C.icon)$('heroArt').innerHTML=`<div class="hemo" aria-hidden="true">${esc(C.icon)}</div>`;
  $('lib').hidden=true;home();window.scrollTo(0,0);}
function showLib(){$('feed').hidden=true;C=null;setTheme(null);document.title='Simplifier';$('home').hidden=true;$('lib').hidden=false;renderLib();}
function route(){stopAll();cur=null;const hs=decodeURIComponent(location.hash.slice(1)),id=SHR&&CAT.length===1?CAT[0].id:hs,m=CAT.find(x=>x.id===id);$('lesson').hidden=true;
  if(id==='akis'&&!SHR){showFeed();return;}
  $('feed').hidden=true;
  if(!m){showLib();window.scrollTo(0,0);return;}
  if(!LOADED[id]){$('lib').hidden=false;$('home').hidden=true;$('loadmsg').textContent=`“${m.title}” açılıyor…`;$('loadmsg').hidden=false;}
  loadCourse(m).then(c=>{$('loadmsg').hidden=true;if(decodeURIComponent(location.hash.slice(1))===hs)openCourse(c);})
    .catch(e=>{console.error(e&&e.stack);$('loadmsg').textContent=`“${m.title}” yüklenemedi. İnternet bağlantını kontrol edip tekrar dene.`;});}

/* lesson flow */
let cur=null;
const stage=$('stage'),barEl=$('bar');
function bar(o){
  barEl.className='lbar'+(o.fb?(o.fb.ok?' good':' bad')+(o.fb.n?' n':''):'');
  barEl.innerHTML=`<div class="lbi">${o.fb?`<div class="fb"><strong>${o.fb.t}</strong>${o.fb.x?`<span>${o.fb.x}</span>`:''}</div>`:''}<div class="row">${o.alt?`<button class="btn ghost" id="alt">${o.alt.l}</button>`:''}<button class="btn${o.fb&&o.fb.ok?' ok':''}" id="main"${o.main.dis?' disabled':''}>${o.main.l}</button></div></div>`;
  $('main').onclick=o.main.on;if(o.alt)$('alt').onclick=o.alt.on;}
function upd(){if(!cur)return;$('prog').style.width=Math.min(100,cur.done/cur.L.steps.length*100)+'%';$('lxp').innerHTML=(cur.combo>=3?`<span class="combo">${ico('flame','f')}${cur.combo}</span>`:'')+ico('bolt','f')+cur.xp;}
function begin(o){A();stopAll();cur=Object.assign({pos:0,xp:0,ok:0,tot:0,done:0,max:-1},o);cur.q=cur.L.steps.map((_,k)=>k);$('home').hidden=true;$('lesson').hidden=false;render();}
function openLesson(i){begin({i,L:LS[i]});}
function openReview(){const due=shuffle(dueCards().slice());if(!due.length)return;
  begin({i:-1,rev:true,L:{title:'Tekrar',steps:due.map(r=>({t:'recall',k:r.k,v:r.v}))}});}
/* looking back: the counters are remembered as they were when the furthest page was first opened, so rereading or answering again changes nothing */
const SAY=['xp','ok','tot','done','combo','best'];
function gerisi(){if(cur.pos>cur.max){cur.max=cur.pos;cur.gir=SAY.map(k=>cur[k]);cur.qn=cur.q.length;}else{SAY.forEach((k,i)=>cur[k]=cur.gir[i]);cur.q.length=cur.qn;}$('lgeri').disabled=!cur.pos;$('lileri').hidden=cur.pos>=cur.max;}
function geri(){if(!cur||cur.bitti)return;gerisi();const s=cur.L.steps[cur.q[cur.pos]];if(s._geri&&s._geri())return;if(!cur.pos)return;stopAll();cur.pos--;cur.sonda=true;render();cur.sonda=false;}
function ileri(){if(!cur||cur.bitti||cur.pos>=cur.max)return;stopAll();cur.pos++;render();}
function render(){gerisi();const s=cur.L.steps[cur.q[cur.pos]];s._geri=null;upd();stage.onpointerdown=stage.onpointerup=null;stage.classList.remove('vcard');(R[s.t]||R.unknown)(s);stage.scrollTop=0;}
function next(){stopAll();cur.pos++;if(cur.pos>=cur.q.length)finish();else render();}
const pass=()=>{cur.done++;next();};

function choice(opts,ans,ex,head,bind,cls){
  let sel=-1,lock=false;
  const four=opts.length===4&&opts.every(o=>o.length<3);
  stage.innerHTML=head+`<div class="opts${four?' four':''}">${opts.map((o,i)=>`<button class="opt" aria-pressed="false" data-i="${i}">${cls?`<span class="ikt ${cls[i]}">${esc(o)}</span>`:esc(o)}</button>`).join('')}</div>`;
  const bs=[...stage.querySelectorAll('.opt')];
  bs.forEach(b=>b.onclick=()=>{if(lock)return;sel=+b.dataset.i;bs.forEach(x=>x.setAttribute('aria-pressed',x===b));$('main').disabled=false;});
  if(bind)bind(bs);
  bar({main:{l:'Kontrol et',dis:true,on:()=>{
    lock=true;stopAll();const ok=sel===ans;
    bs.forEach(x=>x.setAttribute('aria-pressed','false'));bs[ans].classList.add('right');if(!ok)bs[sel].classList.add('wrong');
    grade(ok,ex,'Doğrusu: '+esc(opts[ans]));}}});
}
/* shuffle the options of steps written in the compact format, keeping track of the right one */
function shuf(s){if(!s.sh)return {o:s.o,a:s.a};const ix=shuffle(idx(s.o.length));return {o:ix.map(i=>s.o[i]),a:ix.indexOf(s.a)};}
/* combo: consecutive right answers in a lesson; from 3 on they give bonus XP and a rising ding */
function hit(ok){if(ok){cur.combo=(cur.combo||0)+1;cur.best=Math.max(cur.best||0,cur.combo);const bonus=cur.combo>=3?5:0;cur.xp+=10+bonus;ding(cur.combo);}else{cur.combo=0;buzz();}}
const cheer=()=>cur.combo>=3?`${cur.combo} doğru üst üste!`:pick(['Harika!','Doğru!','Tam isabet!','İşte bu!','Süper!']);
function grade(ok,ex,wrongT){cur.tot++;hit(ok);if(ok){cur.ok++;cur.done++;}else cur.q.push(cur.q[cur.pos]);
  upd();bar({fb:{ok,t:ok?cheer():wrongT,x:fmt(ex||'')+(ok?'':' Bu soru birazdan yeniden gelecek.')},main:{l:'Devam',on:next}});}

const W={
 pulse:{html:s=>`<div>${[].concat(s.bpm||[90]).map(b=>`<div class="pr"><span class="beat" id="bt${b}"></span>${lb('pb'+b,b+' BPM dinle')}</div>`).join('')}</div>`,
   bind:s=>[].concat(s.bpm||[90]).forEach(b=>on('pb'+b,()=>metro(b,8,()=>false,()=>flash($('bt'+b)))))},
 measure:{html:()=>`<div class="bars" id="mb">${[1,2,3,4].map(n=>`<div class="cell${n===1?' one':''}">${n}</div>`).join('')}</div><div class="ctl">${lb('mp','2 ölçü dinle')}</div>`,
   bind:s=>on('mp',()=>{const cs=$('mb').children;metro(typeof s.bpm==='number'?s.bpm:96,8,i=>i%4===0,i=>lite(cs[i%4]));})},
 kit:{html:()=>`<div id="lk">${kit()}<div class="dpads pads3">${['kk','sn','hh'].map(r=>`<button class="dpad ${r}" id="p${r}">${NM[r]}</button>`).join('')}</div></div>`,
   bind:()=>{const root=$('lk');bindKit(root);for(const r of ['kk','sn','hh'])$('p'+r).addEventListener('pointerdown',e=>{e.preventDefault();flash($('p'+r));playPart(r,root);});}},
 fretboard:{html:s=>chordBlock('fb',s.chord,s.fingers,s.name),bind:s=>bindChord('fb',s.chord)},
 groove:{html:()=>`${grid('gw',false)}<div class="ctl">${lb('gp','Ritmi dinle')}</div>`,
   bind:s=>{const p=pat(s.pattern);toggler($('gp'),()=>p,s.bpm||80,mountGrid('gw',p,false));}}
};

function grid(id,edit){const tg=edit?'button':'span';
  return `<div class="seq" id="${id}"><span></span>${CNT.map((c,i)=>`<span class="hd${i%2?' v':''}" data-s="${i}">${c}</span>`).join('')}${ROWS.map(([r,n])=>`<span class="rl ikt ${r}">${n}</span>${CNT.map((_,i)=>`<${tg} class="c ${r}${i%2?'':' q'}" data-r="${r}" data-s="${i}"${edit?` aria-pressed="false" aria-label="${n}, adım ${i+1}"`:''}></${tg}>`).join('')}`).join('')}</div>`;}
function mountGrid(id,P,edit){
  const el=$(id),cs=[...el.querySelectorAll('.c')],hs=[...el.querySelectorAll('.hd')];let locked=false;
  const draw=()=>cs.forEach(c=>{const v=!!P[c.dataset.r][+c.dataset.s];c.classList.toggle('on',v);if(edit)c.setAttribute('aria-pressed',v);});
  if(edit)cs.forEach(c=>c.onclick=()=>{if(locked)return;const r=c.dataset.r,s=+c.dataset.s;P[r][s]=P[r][s]?0:1;draw();cs.forEach(x=>x.classList.remove('bad','need'));if(P[r][s]&&A())SND[r](ac.currentTime+0.005,ac.destination,0.25);});
  draw();
  return {draw,lock:()=>{locked=true},
    ph:s=>{cs.forEach(c=>c.classList.toggle('ph',+c.dataset.s===s));hs.forEach(h=>h.classList.toggle('ph',+h.dataset.s===s));},
    mark:(bad,need)=>cs.forEach(c=>{const k=c.dataset.r+c.dataset.s;c.classList.toggle('bad',bad.includes(k));c.classList.toggle('need',need.includes(k));})};
}
function evalPat(P,acc){
  let best=null;
  for(const T of acc){const bad=[],need=[];for(const r of ['hh','sn','kk'])for(let i=0;i<8;i++){if(P[r][i]&&!T[r][i])bad.push(r+i);if(!P[r][i]&&T[r][i])need.push(r+i);}
    if(!best||bad.length+need.length<best.bad.length+best.need.length)best={bad,need};}
  return {ok:!best.bad.length&&!best.need.length,...best};
}
function toggler(btn,getP,bpm,g){let playing=false;const lt=btn.querySelector('.lt'),l0=lt.textContent;
  btn.onclick=()=>{if(playing){stopAll();}else{startLoop(bpm,getP,s=>{g.ph(s);if(s<0){playing=false;lt.textContent=l0;}});playing=!!loop;if(playing)lt.textContent='Durdur';}};}

/* timing
   Latency (phone speaker, Bluetooth headphones) shifts every tap by the same amount. The old version
   matched taps first and corrected afterwards, so on fast subdivisions a late-but-steady player had
   taps fall outside the window and counted as misses. Now we search for the device latency first
   (the offset that lets the most taps match), then grade every tap against the shifted grid.
   maxLat stays below a quarter of the note gap so steadily playing on the off-beat is not mistaken
   for "high latency". */
function judge(exp,taps,win,maxLat){
  const match=lat=>{const used=exp.map(()=>null);let extra=0;
    for(const tp of taps){let bi=-1,bd=0;exp.forEach((e,i)=>{if(used[i]!==null||(e.type&&e.type!==tp.type))return;const d=tp.t-lat-e.t;if(Math.abs(d)<=win&&(bi<0||Math.abs(d)<Math.abs(bd))){bi=i;bd=d;}});if(bi<0)extra++;else used[bi]=bd;}
    const ds=used.filter(v=>v!==null);return {used,extra,n:ds.length,dev:ds.length?ds.reduce((a,v)=>a+Math.abs(v),0)/ds.length:9};};
  let best=null;
  for(let k=-3;k<=Math.floor(maxLat*100+1e-9);k++){const lat=k/100,m=match(lat);if(!best||m.n>best.n||(m.n===best.n&&m.dev<best.dev))best={...m,lat};}
  const tol=Math.min(0.15,win*0.85);
  const res=best.used.map(v=>{if(v===null)return{g:'miss',d:null};const a=Math.abs(v);return{g:a<=tol/2?'good':a<=tol?'near':'miss',d:v};});
  const hit=res.filter(r=>r.g!=='miss'),avg=hit.length?Math.round(hit.reduce((a,r)=>a+Math.abs(r.d),0)/hit.length*1000):0;
  return {res,hits:hit.length,extra:best.extra,avg,lat:Math.round(best.lat*1000)};
}
function showRes(r){const n=r.res.length;
  $('res').innerHTML=`<div class="marks" style="--n:${n}">${r.res.map(x=>`<span class="mk ${x.g}"><i style="--o:${x.d===null?0:Math.max(-42,Math.min(42,x.d/0.15*40)).toFixed(1)}"></i></span>`).join('')}</div><p class="cap">Her kutu bir vuruş. Nokta ortada: tam zamanında; solda erken, sağda geç. Boş halka: kaçan vuruş.</p><div class="scores"><div><b>${r.hits}/${n}</b><span>isabet</span></div><div><b>${r.avg} ms</b><span>ortalama sapma</span></div>${r.extra?`<div><b>${r.extra}</b><span>fazla ya da yanlış dokunuş</span></div>`:''}</div>${r.lat?`<p class="note">Telefon ve kulaklık gecikmesi için ${r.lat} ms düzeltme yapıldı.</p>`:''}`;}
function runTap(s,done){
  const sub=s.sub||1,beat=60/s.bpm,iv=beat/sub,b=newBus(),t0=ac.currentTime+0.3,ts=[],exp=[];
  for(let i=0;i<4;i++){const t=t0+i*beat;click(t,i===0,b);ts.push(t);}
  for(let k=0;k<s.n;k++){const t=t0+4*beat+k*iv;click(t,k%(4*sub)===0,b,k%sub!==0);ts.push(t);exp.push({t});}
  const taps=[];
  track(ts,i=>{flash($('ml'));$('msg').textContent=i<4?'Hazırlan: '+(i+1):'Dokun! '+(i-3)+'/'+s.n;},()=>{sink=null;done(judge(exp,taps,Math.min(0.26,iv*0.42),Math.min(0.2,iv*0.25)));});
  sink=type=>taps.push({t:ac.currentTime,type});
}
function runPlay(s,done){
  const beat=60/s.bpm,st=beat/2,bars=s.bars||2,hh=bits(s.hh||'xxxxxxxx'),P={kk:bits(s.part.kk),sn:bits(s.part.sn)};
  const b=newBus(),t0=ac.currentTime+0.3,ts=[],exp=[];
  for(let i=0;i<4;i++){click(t0+i*beat,i===0,b);ts.push(t0+i*beat);}
  for(let m=0;m<bars;m++)for(let k=0;k<8;k++){const t=t0+4*beat+(m*8+k)*st;if(hh[k])hat(t,b,k%2?0.12:0.18);if(P.kk[k])exp.push({t,type:'kk'});if(P.sn[k])exp.push({t,type:'sn'});ts.push(t);}
  let gap=9;for(const ty of ['kk','sn']){const e=exp.filter(x=>x.type===ty);for(let i=1;i<e.length;i++)gap=Math.min(gap,e[i].t-e[i-1].t);}
  const taps=[],cs=$('bx').children;
  track(ts,i=>{flash($('ml'));if(i<4)$('msg').textContent='Hazırlan: '+(i+1);else{const k=(i-4)%8;$('msg').textContent='Çal! '+CNT[k];lite(cs[k]);}},()=>{sink=null;done(judge(exp,taps,Math.min(0.26,gap*0.45),Math.min(0.2,gap*0.25)));});
  sink=type=>taps.push({t:ac.currentTime,type});
}
function hitPad(el,type){if(!A())return;if(type==='tap')tok();else SND[type](ac.currentTime+0.003,ac.destination);flash(el);if(sink)sink(type);}
function runner(s,kind){
  let passed=false,fails=0;
  const go=()=>{if(!A())return;bar({main:{l:'Çalıyor…',dis:true,on:()=>{}}});$('res').innerHTML='';
    (kind==='tap'?runTap:runPlay)(s,r=>{showRes(r);$('msg').textContent=r.hits>=s.need?'Süper!':'Bir daha deneyelim';
      if(r.hits>=s.need){if(!passed){passed=true;cur.xp+=kind==='tap'?20:30;cur.done++;upd();}
        bar({fb:{ok:true,t:kind==='tap'?'Ritim sende!':'Ritmi çaldın!',x:r.hits+'/'+r.res.length+' vuruş isabetli.'},alt:{l:'Tekrar',on:go},main:{l:'Devam',on:next}});}
      else{fails++;bar({fb:{ok:false,t:'Biraz daha',x:'En az '+s.need+' isabet gerekiyor. İçinden sayarak tekrar dene.'},alt:fails>=2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:go}});}});};
  bar({main:{l:'Başlat',on:go}});
}

const R={
 info(s){const w=s.w&&W[s.w],top=w&&w.top;stage.innerHTML=top?`<h2>${esc(s.h)}</h2><div class="vfig">${w.html(s)}</div><p class="lead">${fmt(s.b)}</p>${s.note?`<p class="note">${fmt(s.note)}</p>`:''}<p class="swh">sonraki karta geçmek için sola kaydır ›</p>`:`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>${w?w.html(s):''}${s.note?`<p class="note">${fmt(s.note)}</p>`:''}`;if(w)w.bind(s);if(top)stage.classList.add('vcard');
   let x0=null,y0=0;stage.onpointerdown=e=>{x0=e.target.closest('.wdrag,button,input,canvas')?null:e.clientX;y0=e.clientY;};stage.onpointerup=e=>{if(x0==null)return;const dx=e.clientX-x0,dy=e.clientY-y0;x0=null;if(dx<-60&&Math.abs(dy)<60)pass();};
   bar({main:{l:'Devam',on:pass}});},
 mcq(s){const {o,a}=shuf(s);choice(o,a,s.ex,`<h2>${esc(s.q)}</h2>${s.chord?chordBlock('qc',s.chord,s.fingers,''):''}`,s.chord?()=>bindChord('qc',s.chord):null);},
 /* guess: asked before it is taught; no wrong answers, the reveal is the lesson */
 guess(s){const {o,a}=shuf(s);let sel=-1,lock=false;
   stage.innerHTML=`<p class="kicker">Tahmin et · yanlış cevap yok</p><h2>${esc(s.q)}</h2><div class="opts">${o.map((x,i)=>`<button class="opt" aria-pressed="false" data-i="${i}">${esc(x)}</button>`).join('')}</div>`;
   const bs=[...stage.querySelectorAll('.opt')];
   bs.forEach(b=>b.onclick=()=>{if(lock)return;sel=+b.dataset.i;bs.forEach(x=>x.setAttribute('aria-pressed',x===b));$('main').disabled=false;});
   bar({main:{l:'Tahminim bu',dis:true,on:()=>{lock=true;const ok=sel===a;bs.forEach(x=>x.setAttribute('aria-pressed','false'));bs[a].classList.add('right');if(!ok)bs[sel].classList.add('maybe');
     cur.xp+=5;cur.done++;if(ok)ding(1);upd();
     bar({fb:{ok:true,t:ok?pick(['Sezgin sağlam!','Bildin!','İyi tahmin!']):'Çoğu kişi de böyle tahmin ediyor.',x:(ok?'':'Doğrusu: <b>'+esc(o[a])+'</b>. ')+fmt(s.ex||'')},main:{l:'Devam',on:next}});}}});},
 /* fill: the chosen option drops into the gap of the sentence */
 fill(s){const {o,a}=shuf(s),[pre,post]=s.q.split('___');
   choice(o,a,s.ex,`<p class="kicker">Boşluğu doldur</p><h2 class="fillq">${esc(pre)}<span class="gap" id="gap">     </span>${esc(post||'')}</h2>`,
     bs=>bs.forEach(b=>b.addEventListener('click',()=>{const g=$('gap');g.textContent=o[+b.dataset.i];g.classList.add('full');})));},
 /* tf: quick round of statements; tap Doğru or Yanlış, the explanation shows at once */
 tf(s){const items=s.sh===0?s.items:shuffle(s.items.slice());let k=0,right=0;
   const show=()=>{const it=items[k];
     stage.innerHTML=`<p class="kicker">Doğru mu, yanlış mı? · ${k+1}/${items.length}</p><div class="tfc" id="tfc"><p>${fmt(it.s)}</p></div><div class="tfb"><button class="btn tfy" id="ty">Yanlış</button><button class="btn tfd" id="td">Doğru</button></div><p class="note" id="tfx"></p>`;
     bar({main:{l:'Seç',dis:true,on:()=>{}}});
     const ans=v=>{const ok=v===it.v;hit(ok);cur.tot++;if(ok){cur.ok++;right++;}upd();$('ty').disabled=$('td').disabled=true;
       $('tfc').classList.add(ok?'ok':'no');$(v?'td':'ty').classList.add('picked');
       $('tfx').innerHTML=`<b>${ok?cheer():'Hayır, '+(it.v?'doğru':'yanlış')+'.'}</b> ${fmt(it.ex||'')}`;
       k++;const last=k>=items.length;
       bar({fb:{ok,t:ok?'Doğru':'Yanlış'},main:{l:last?'Devam':'Sıradaki',on:()=>{if(last){cur.done++;next();}else show();}}});};
     on('ty',()=>ans(false));on('td',()=>ans(true));};
   show();},
 listen(s){const {o,a}=shuf(s);choice(o,a,(s.ex||'')+` Söylenen: “${s.say}”.`,`<h2>${esc(s.q)}</h2><div class="ctl" style="margin:0 0 6px">${lb('ls','Dinle')}</div><p class="note" id="vn" style="margin:0 0 14px"></p>`,()=>{on('ls',()=>{flash($('ls').firstChild);if(!speak(s.say,s.lang))$('vn').textContent='Bu cihaz seslendirmeyi desteklemiyor. Söylenen: '+s.say;});voiceNote('vn',s.lang);});},
 order(s){const n=s.items.length;let perm=shuffle(idx(n));if(perm.every((v,i)=>v===i))perm.reverse();let picked=[],lock=false;
   stage.innerHTML=`<h2>${esc(s.q)}</h2><ol class="slots" id="slots">${s.items.map((_,i)=>`<li class="slot" data-i="${i}"><span class="num">${i+1}</span><span class="st"></span></li>`).join('')}</ol><div class="pool" id="pool">${perm.map(k=>`<button class="chip2" data-k="${k}">${esc(s.items[k])}</button>`).join('')}</div><p class="note">Maddelere doğru sırayla dokun. Geri almak için kutusuna dokun.</p>`;
   const sl=[...stage.querySelectorAll('.slot')],pb=[...stage.querySelectorAll('.chip2')];
   const draw=()=>{sl.forEach((el,i)=>{const k=picked[i];el.classList.toggle('full',k!==undefined);el.querySelector('.st').textContent=k===undefined?'':s.items[k];});pb.forEach(b=>b.disabled=picked.includes(+b.dataset.k));$('main').disabled=picked.length<n;};
   pb.forEach(b=>b.onclick=()=>{if(lock||picked.length>=n)return;picked.push(+b.dataset.k);draw();});
   sl.forEach((el,i)=>el.onclick=()=>{if(lock||picked[i]===undefined)return;picked.splice(i,1);draw();});
   bar({main:{l:'Kontrol et',dis:true,on:()=>{lock=true;const ok=picked.every((k,i)=>k===i);
     sl.forEach((el,i)=>{el.classList.remove('full');el.classList.add(picked[i]===i?'right':'wrong');if(picked[i]!==i)el.querySelector('.st').innerHTML=`${esc(s.items[picked[i]])}<small>Doğrusu: ${esc(s.items[i])}</small>`;});
     grade(ok,s.ex,'Sıra tam olmadı');}}});draw();},
 match(s){const n=s.pairs.length,Lf=shuffle(idx(n)),Rt=shuffle(idx(n));let sL=-1,sR=-1,wrong=0,got=0;
   stage.innerHTML=`<h2>${esc(s.q)}</h2><div class="mgrid"><div class="mcol">${Lf.map(i=>`<button class="mt" data-s="L" data-i="${i}" aria-pressed="false">${esc(s.pairs[i][0])}</button>`).join('')}</div><div class="mcol">${Rt.map(i=>`<button class="mt" data-s="R" data-i="${i}" aria-pressed="false">${esc(s.pairs[i][1])}</button>`).join('')}</div></div>`;
   const bs=[...stage.querySelectorAll('.mt')],B=(side,i)=>bs.find(b=>b.dataset.s===side&&+b.dataset.i===i);
   const tryPair=()=>{if(sL<0||sR<0)return;const a=B('L',sL),b=B('R',sR);
     if(sL===sR){[a,b].forEach(x=>{x.classList.add('ok');x.disabled=true;x.setAttribute('aria-pressed','false');});got++;ding(1);}
     else{wrong++;buzz();[a,b].forEach(x=>{x.classList.add('no');x.setAttribute('aria-pressed','false');setTimeout(()=>x.classList.remove('no'),450);});}
     sL=sR=-1;if(got===n){cur.tot++;if(!wrong){cur.ok++;cur.xp+=10;}cur.done++;upd();bar({fb:{ok:true,t:wrong?`Tamamlandı, ${wrong} hata`:'Hepsi doğru!',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}};
   bs.forEach(b=>b.onclick=()=>{if(b.disabled)return;const i=+b.dataset.i;if(b.dataset.s==='L'){sL=i;bs.filter(x=>x.dataset.s==='L').forEach(x=>x.setAttribute('aria-pressed',x===b));}else{sR=i;bs.filter(x=>x.dataset.s==='R').forEach(x=>x.setAttribute('aria-pressed',x===b));}tryPair();});
   bar({main:{l:'Devam',dis:true,on:next}});},
 cards(s){const n=s.cards.length,seen=new Set([0]);let i=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<button class="fc" id="fc" aria-label="Kartı çevir"><span class="ff" id="ff"></span><span class="fbk" id="fbk"></span></button><div class="crow">${s.lang?lb('spk','Dinle'):'<span></span>'}<span class="cnt" id="cn"></span></div><div class="ctl"><button class="listen alt" id="pv"><span class="lt">Önceki</span></button><button class="listen alt" id="nx"><span class="lt">Sonraki</span></button></div>${s.lang?'<p class="note" id="vn"></p>':''}<p class="note">Karta dokununca arkası görünür.</p>`;
   const say=()=>{if(s.lang){const c=s.cards[i];speak(c.say||c.f,s.lang);}};
   const show=()=>{const c=s.cards[i];$('fc').classList.remove('flip');$('ff').textContent=c.f;$('fbk').textContent=c.b;$('cn').textContent=(i+1)+'/'+n;$('main').disabled=seen.size<n;};
   on('fc',()=>$('fc').classList.toggle('flip'));on('nx',()=>{i=(i+1)%n;seen.add(i);show();say();});on('pv',()=>{i=(i-1+n)%n;seen.add(i);show();say();});
   if(s.lang){on('spk',()=>{flash($('spk').firstChild);say();});voiceNote('vn',s.lang);}
   bar({main:{l:'Devam',dis:n>1,on:pass}});show();},
 estimate(s){let v=null;
   /* start the slider at the end farthest from the answer, so its resting spot never gives the answer away */
   const start=Math.abs(s.min-s.answer)>=Math.abs(s.max-s.answer)?s.min:s.max;
   stage.innerHTML=`<h2>${esc(s.q)}</h2><div class="est"><output class="ev" id="ev">?</output><span class="eu">${esc(s.unit)}</span></div><input type="range" id="er" min="${s.min}" max="${s.max}" step="${s.step}" value="${start}" aria-label="Tahminin"><div class="erow"><span>${fmtN(s.min)}</span><span>${fmtN(s.max)}</span></div><p class="note">Kaydırıcıyı sürükle, sonra kontrol et.</p>`;
   const r=$('er'),set=()=>{v=+r.value;$('ev').textContent=fmtN(v);$('main').disabled=false;};r.addEventListener('input',set);
   bar({main:{l:'Kontrol et',dis:true,on:()=>{r.disabled=true;grade(Math.abs(v-s.answer)<=s.tol+1e-9,s.ex,`Doğru cevap: ${fmtN(s.answer)} ${esc(s.unit)}`);}}});},
 compare(s){const P=pick([[64,104],[72,120],[88,132],[60,96]]),f=rnd(2),a=f?P[1]:P[0],b=f?P[0]:P[1];
   choice(['A daha hızlı','B daha hızlı'],f?0:1,s.ex,`<h2>${esc(s.q)}</h2><div class="pair">${lb('la','A’yı dinle')}${lb('lb','B’yi dinle')}</div>`,
     ()=>{on('la',()=>metro(a,6,()=>false,()=>flash($('la').firstChild)));on('lb',()=>metro(b,6,()=>false,()=>flash($('lb').firstChild)));});},
 accent(s){const p=rnd(4);choice(['1','2','3','4'],p,s.ex,`<h2>${esc(s.q)}</h2><div class="ctl" style="margin:0 0 16px">${lb('ls','Dinle')}</div>`,
   bs=>on('ls',()=>metro(s.bpm||92,4,i=>i===p,i=>lite(bs[i]))));},
 sound(s){const k=pick(['kk','sn','hh']);choice(['Bas davul','Trampet','Hi-hat'],['kk','sn','hh'].indexOf(k),s.ex||'Bas derin ve alçak, trampet sert, hi-hat ince ve kısa.',
   `<h2>${esc(s.q)}</h2><div class="ctl" style="margin:0 0 16px">${lb('ls','Sesi çal')}</div>`,()=>on('ls',()=>{if(A()){flash($('ls').firstChild);SND[k](ac.currentTime+0.02,ac.destination,0.3);}}),['kk','sn','hh']);},
 watch(s){const p=pat(s.pattern);stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>${grid('g',false)}<div class="ctl">${lb('pl','Oynat')}</div>`;
   toggler($('pl'),()=>p,s.bpm,mountGrid('g',p,false));bar({main:{l:'Devam',on:pass}});},
 build(s){const acc=s.accept.map(pat),hints=s.hints||[],P={hh:Array(8).fill(0),sn:Array(8).fill(0),kk:Array(8).fill(0)};let hi=0,tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>${grid('g',true)}<div class="ctl">${lb('pl','Dinle')}${hints.length?lb('hint','İpucu','alt'):''}</div><p class="note" id="hn"></p>`;
   const g=mountGrid('g',P,true);toggler($('pl'),()=>P,s.bpm,g);
   on('hint',()=>{const h=hints[Math.min(hi,hints.length-1)];hi++;if(h.fill){P[h.fill]=acc[0][h.fill].slice();g.draw();}$('hn').innerHTML=fmt(h.t);});
   const check=()=>{const r=evalPat(P,acc);tries++;
     if(r.ok){stopAll();g.lock();g.mark([],[]);cur.xp+=20;cur.done++;upd();bar({fb:{ok:true,t:'Ritim hazır!',x:'Dinle’ye basıp kurduğun ritmi çal.'},main:{l:'Devam',on:next}});return;}
     if(tries>1)g.mark(r.bad,r.need);
     bar({fb:{ok:false,t:'Neredeyse',x:(r.bad.length?r.bad.length+' hücre fazla. ':'')+(r.need.length?r.need.length+' hücre eksik. ':'')+(tries>1?'Kırmızı çerçeve fazlayı, kesik çizgi eksiği gösteriyor.':'Bir kez daha kontrol edersen yerlerini işaretleriz.')},main:{l:'Tekrar kontrol et',on:check}});};
   bar({main:{l:'Kontrol et',on:check}});},
 tap(s){const sub=s.sub||1;stage.innerHTML=`<h2>${esc(s.h||'Vuruşa dokun')}</h2><p class="lead">${s.b?fmt(s.b):`${s.bpm} BPM. 4 hazırlık tıkından sonra ${sub===2?'her tıkta ve iki tıkın tam ortasında':'her tıkta'} pede dokun.`}</p><div class="ml"><i id="ml"></i><span id="msg">Hazır olunca Başlat’a dokun</span></div><div class="tapbox"><button class="pad" id="pad" aria-label="Vuruş pedi">Dokun</button></div><div id="res"></div>`;
   $('pad').addEventListener('pointerdown',e=>{e.preventDefault();hitPad($('pad'),'tap');});runner(s,'tap');},
 play(s){const P={kk:bits(s.part.kk),sn:bits(s.part.sn)};
   stage.innerHTML=`<h2>${esc(s.h||'Ritmi çal')}</h2><p class="lead">${fmt(s.b||'Hi-hat bizden. Noktalı adımlarda pedlere dokun.')}</p><div class="ml"><i id="ml"></i><span id="msg">Hazır olunca Başlat’a dokun</span></div><div class="bars eight" id="bx">${CNT.map((c,k)=>{const h=[P.kk[k]?'kk':'',P.sn[k]?'sn':''].filter(Boolean);return `<div class="cell ${h[0]||''}${k%2?' off':''}">${c}<span class="dots">${h.map(x=>`<i class="${x}"></i>`).join('')}</span></div>`;}).join('')}</div><div class="dpads"><button class="dpad kk" id="pk">Bas<small>F tuşu</small></button><button class="dpad sn" id="ps">Trampet<small>J tuşu</small></button></div><div id="res"></div>`;
   $('pk').addEventListener('pointerdown',e=>{e.preventDefault();hitPad($('pk'),'kk');});$('ps').addEventListener('pointerdown',e=>{e.preventDefault();hitPad($('ps'),'sn');});runner(s,'play');},
 mission(s){let did=false;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><div class="mission"><p class="lead">${fmt(s.b)}</p><ul class="chk">${(s.list||[]).map(x=>`<li>${esc(x)}</li>`).join('')}</ul>${s.tip?`<p class="note">${fmt(s.tip)}</p>`:''}${s.timer?`<div class="timer"><output id="tm"></output><button class="listen" id="tmb"><span class="lt">Sayacı başlat</span></button></div>`:''}<button class="toggle" id="did" aria-pressed="false">${ico('check')}Yaptım</button></div>`;
   if(s.timer){let left=s.timer,run=false;const show=()=>{$('tm').textContent=Math.floor(left/60)+':'+String(left%60).padStart(2,'0');};show();
     on('tmb',()=>{A();const lt=$('tmb').querySelector('.lt');if(run){clearInterval(tmr);run=false;lt.textContent='Devam et';return;}if(left<=0)left=s.timer;run=true;lt.textContent='Durdur';
       tmr=setInterval(()=>{left--;show();if(left<=0){clearInterval(tmr);run=false;lt.textContent='Yeniden başlat';chime();flash($('tm'));}},1000);});}
   on('did',()=>{did=!did;$('did').setAttribute('aria-pressed',did);$('main').disabled=!did;});
   bar({alt:{l:'Sonra yaparım',on:pass},main:{l:'Bitir',dis:true,on:()=>{cur.xp+=15;pass();}}});},
 /* review card: try to recall, reveal, then rate yourself; the rating moves the card between Leitner boxes */
 recall(s){
   stage.innerHTML=`<h2>Hatırlıyor musun?</h2><div class="fc rc" id="fc"><span class="ff">${esc(s.k)}</span><span class="fbk">${esc(s.v)}</span></div><p class="note">Önce içinden cevapla, sonra cevabı aç.</p>`;
   const rate=ok=>{const e=S.rev[s.k]||{b:0};e.b=ok?Math.min(e.b+1,INT.length-1):0;e.due=iso(INT[e.b]);S.rev[s.k]=e;save();
     cur.tot++;if(ok){cur.ok++;cur.xp+=5;}cur.done++;next();};
   bar({main:{l:'Cevabı göster',on:()=>{$('fc').classList.add('flip');
     bar({alt:{l:'Bilmiyordum',on:()=>rate(false)},main:{l:'Bildim',on:()=>rate(true)}});}}});},
 unknown(s){stage.innerHTML=`<h2>Bu adım henüz desteklenmiyor</h2><p class="lead">Tip: ${esc(s.t)}</p>`;bar({main:{l:'Geç',on:pass}});}
};

const HERO={kit:{html:kit,bind:bindKit}};
/*@MODS*/
function finish(){cur.bitti=true;$('lgeri').disabled=true;$('lileri').hidden=true;
  stopAll();cur.xp+=cur.rev?0:10;S.xp+=cur.xp;
  if(cur.rev){bumpStreak();save();upd();$('prog').style.width='100%';
    stage.innerHTML=`<div class="fin"><div class="medal">${ico('check')}</div><h2>Tekrar tamamlandı</h2><div class="scores"><div><b>+${cur.xp}</b><span>XP kazandın</span></div><div><b>${cur.ok}/${cur.tot}</b><span>hatırladın</span></div><div><b>${S.streak}</b><span>günlük seri</span></div></div><p class="note">Bildiğin kartlar bir sonraki sefere daha geç gelir; bilemediklerin yarın yeniden sorulur.</p></div>`;
    bar({main:{l:'Yola dön',on:home}});return;}
  const i=cur.i,wasDone=S.done.includes(LS[i].id);if(!wasDone)S.done.push(LS[i].id);
  const finished=!wasDone&&allDone(),seeded=allDone()?seedRev(1):0;
  bumpStreak();save();upd();$('prog').style.width='100%';
  const acc=cur.tot?Math.round(cur.ok/cur.tot*100):100,rev=C.review||[];
  stage.innerHTML=`<div class="fin"><div class="medal">${ico('check')}</div><h2>${finished?'Kursu bitirdin':'Ders tamamlandı'}</h2><p class="lead">${esc(LS[i].title)}</p><div class="scores"><div><b>+${cur.xp}</b><span>XP kazandın</span></div><div><b>%${acc}</b><span>ilk denemede doğru</span></div><div><b>${S.streak}</b><span>günlük seri</span></div></div>${seeded&&rev.length?`<h3>Yarın ${seeded} kısa tekrar seni bekliyor</h3><ul class="rev">${rev.map(r=>`<li><b>${esc(r.k)}</b>${esc(r.v)}</li>`).join('')}</ul><p class="note">Aralıklı tekrar: bildiğin kartlar giderek daha seyrek gelir, unuttukların daha sık.</p>`:''}</div>`;
  bar({main:{l:finished?'Yola dön':'Devam',on:home}});
}

document.addEventListener('keydown',e=>{if(!$('feed').hidden&&(e.key==='ArrowUp'||e.key==='ArrowDown')){e.preventDefault();feedGo(e.key==='ArrowUp'?-1:1);return;}if(e.repeat||$('lesson').hidden)return;const k=e.key.toLowerCase();
  if(e.key==='Escape'){home();return;}
  if(e.target.type!=='range'&&!/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)&&(e.key==='ArrowLeft'||e.key==='ArrowRight')){e.key==='ArrowLeft'?geri():ileri();return;}
  if(e.code==='Space'&&$('pad')){e.preventDefault();hitPad($('pad'),'tap');}
  else if(k==='f'&&$('pk'))hitPad($('pk'),'kk');else if(k==='j'&&$('ps'))hitPad($('ps'),'sn');});
on('close',home);on('lgeri',geri);on('lileri',ileri);
on('fclose',()=>{location.hash='';});on('fprev',()=>feedGo(-1));
let armed=0;
on('reset',()=>{const b=$('reset');if(!armed){armed=setTimeout(()=>{armed=0;b.textContent='İlerlemeyi sıfırla';},3000);b.textContent='Emin misin? Tekrar dokun';return;}
  clearTimeout(armed);armed=0;S.done=[];S.xp=0;S.last='';S.streak=0;S.rev={};save();b.textContent='İlerlemeyi sıfırla';renderHome();});
on('snd',()=>{SOUND=!SOUND;try{localStorage.setItem('simplifier-sound',SOUND?'on':'off')}catch(e){}renderLib();});
$('search').addEventListener('input',e=>{LF.q=e.target.value;renderLib();});
window.addEventListener('hashchange',route);
/* read-only hook for the automated test bot (tests/e2e.py) */
window.__simp={get cur(){return cur},get S(){return S},open(i,p){openLesson(i);if(p){cur.pos=p;render();}}};
const start=()=>route();
window.claude?.hot?.ready?window.claude.hot.ready(start):start();
/* installable app (PWA): only where the page is served from its own site; inside a claude.ai artifact this quietly does nothing */
if(!SHR&&'serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost')){
  try{navigator.serviceWorker.register('sw.js').catch(()=>{});}catch(e){}}
}
