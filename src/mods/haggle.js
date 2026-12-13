/* ── negotiation table ─────────────────────────────────────────────────────
     haggle  a counterpart with a hidden limit s.res. s.role 'buy' (you want a low price; s.ask is the
             seller's first price) or 'sell' (you want a high one; s.ask is their first offer).
             You offer (slider, step s.r), accept their number, or stand up and leave.
             Model (pzAct): an offer past their limit by more than s.ins (0.4 = 40 %) insults them
             (patience −2, no move); otherwise they close s.k (0.4) of the gap, only 0.15 when you jumped
             more than half the gap at once, but never more than half of what is left to s.res,
             so their steps shrink near the limit. Close enough → deal at your number.
             Leaving once: if they still have room they call you back with 30 % of their room left.
             Repeating (or worsening) your last offer gets no move. Patience s.pat rounds, then they walk. Pass when the deal is at or better than s.goal,
             or with s.alt (your outside option) when you end with no deal or a deal better than s.alt.
     bot: s._run(s.sol) with actions: number = offer, 'a' accept, 'w' leave.               */
/*PZCORE*/
function pzNew(s){return{A:s.ask,last:null,pat:s.pat||6,walked:0,deal:null,end:false,ev:[]};}
function pzRound(x,r){return Math.round(x/r)*r;}
function pzAct(st,s,act){const d=s.role==='sell'?-1:1,res=s.res,r=s.r||10,N={...st,ev:[]};if(N.end)return N;
  const better=(a,b)=>d*(a-b)<0;
  if(act==='a'){N.deal=N.A;N.end=true;N.ev.push(['deal',N.A]);return N;}
  if(act==='w'){if(N.walked||!better(res,N.A)){N.end=true;N.ev.push(['gone']);return N;}
    N.walked=1;N.A=pzRound(res+0.3*(N.A-res),r);if(better(N.A,res))N.A=res;N.pat=1;N.ev.push(['back',N.A]);return N;}
  const O=act;
  if(!better(O,N.A)&&O!==N.A){N.deal=O;N.end=true;N.ev.push(['over',O]);return N;}
  if(O===N.A){N.deal=O;N.end=true;N.ev.push(['deal',O]);return N;}
  if(d*(res-O)/res>(s.ins||0.4)){N.pat-=2;N.ev.push(['insult',N.A]);if(N.pat<=0){N.end=true;N.ev.push(['gone']);}return N;}
  if(N.last!=null&&d*(O-N.last)<=0){N.pat--;N.last=O;if(N.pat<=0){N.end=true;N.ev.push(['gone']);}else N.ev.push(['stuck',N.A]);return N;}
  const big=N.last!=null&&d*(O-N.last)>0.5*Math.abs(N.A-N.last),k=big?0.15:(s.k||0.4);
  const mag=Math.min(Math.abs(k*(N.A-O)),0.5*Math.abs(N.A-res));let nA=N.A-Math.sign(N.A-O)*mag;if(better(nA,res))nA=res;nA=pzRound(nA,r);if(better(nA,res))nA=res;
  if(!better(O,res)&&Math.abs(nA-O)<=0.02*s.ask){N.deal=O;N.end=true;N.ev.push(['deal',O]);return N;}
  N.pat--;N.last=O;
  if(N.pat<=0){N.end=true;N.ev.push(['gone']);return N;}
  N.ev.push([nA===N.A?'firm':big?'small':'move',nA]);N.A=nA;return N;}
function pzWin(st,s){const d=s.role==='sell'?-1:1;if(s.alt!=null)return st.end&&(st.deal==null||d*(st.deal-s.alt)<0);return st.deal!=null&&d*(st.deal-s.goal)<=0;}
function pzRun(s,acts){let st=pzNew(s);for(const a of acts){if(st.end)break;st=pzAct(st,s,a);}return st;}
/*PZCORE-END*/
let PZSID=0;
const pzM=(n,s)=>`${fmtN(n)}${s.unit?' '+s.unit:' TL'}`;
const PZLINE={buy:{open:'{A}. Bundan iyisini bulamazsın.',move:['Sana {A} olsun.','Peki, {A}. Ama zor.','Hadi {A}, senin hatırına.'],small:['Birden çok atladın; ancak {A}.','Hmm, {A} diyeyim.'],firm:['{A}, daha aşağısı yok.','Gerçekten olmaz, {A}.'],stuck:['Sen hiç kıpırdamıyorsun ki. {A}.','Aynı rakamı söylüyorsun; benden {A}.'],insult:['Bu fiyata ben de alamam! Ciddi misin?','Dalga mı geçiyorsun? Böyle teklif olmaz.'],back:'Dur, dur! Gel bakalım. Son fiyat {A}.',gone:'Kusura bakma, bu işi yapamayacağız.',deal:'Anlaştık! Hayırlı olsun.',over:'Tamam, hemen paketliyorum!'},
  sell:{open:'Size {A} önerebiliyoruz.',move:['{A} yapabiliriz.','Bütçeyi zorlayarak {A}.','{A}’ye çıkabiliriz.'],small:['Birden çok yükseldiniz; {A} diyelim.','{A} olabilir.'],firm:['{A} gerçekten sınırımız.','Daha fazlası mümkün değil: {A}.'],stuck:['Siz hiç esnemiyorsunuz; teklifimiz {A}.','Aynı rakamda kalırsak ilerleyemeyiz: {A}.'],insult:['Bu rakam bu pozisyon için çok yüksek.','Bu rakamla görüşmeye devam etmek zor.'],back:'Bir dakika, gitmeyin. Son teklifimiz {A}.',gone:'Maalesef anlaşamadık, başarılar dileriz.',deal:'Anlaştık, teklifi yazılı gönderiyoruz.',over:'Harika, hemen kabul ediyoruz!'}};
R.haggle=function(s){const id=++PZSID,role=s.role||'buy',T=PZLINE[role],r=s.r||10,lo=s.lo??pzRound(s.ask*(role==='buy'?0.3:0.8),r),hi=s.hi??pzRound(s.ask*(role==='buy'?1.1:1.6),r);
  let st,tries=0,won=false,O;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="pzbox"><div class="pzhd"><span>${esc(s.who||(role==='buy'?'Satıcı':'İşveren'))}</span><b id="pza"></b><small id="pzp"></small></div><div class="pzlog" id="pzlog"></div></div>
    <div class="rnrow pzrow"><label for="pzs">Teklifin</label><input type="range" id="pzs" min="${lo}" max="${hi}" step="${r}"><output id="pzv"></output></div>
    <div class="pzbtn"><button id="pzo" class="pzb main">Teklif ver</button><button id="pzk" class="pzb">Kabul et</button><button id="pzw" class="pzb">Kalk, git</button></div>${s.alt!=null?`<p class="hfcue">Alternatifin: ${esc(s.altT||'başka yerde')} ${pzM(s.alt,s)}</p>`:''}`;
  const say=(who,t)=>{const e=document.createElement('p');e.className='pzm '+who;e.textContent=t;$('pzlog').appendChild(e);$('pzlog').scrollTop=1e6;};
  const fill=(t,A)=>(Array.isArray(t)?t[st.ev.length+Math.floor(A/r)%t.length]||t[0]:t).replace('{A}',pzM(A,s));
  const head=()=>{$('pza').textContent=pzM(st.A,s);$('pzp').textContent=st.end?'':`sabır: ${'●'.repeat(Math.max(0,st.pat))}${'○'.repeat(Math.max(0,(s.pat||6)-st.pat))}`;
    ['pzo','pzk','pzw','pzs'].forEach(k=>$(k).disabled=st.end);$('pzk').textContent=`Kabul et (${pzM(st.A,s)})`;};
  const reset=()=>{st=pzNew(s);O=pzRound(role==='buy'?s.ask*0.6:s.ask*1.25,r);$('pzs').value=O;$('pzv').textContent=pzM(O,s);$('pzlog').innerHTML='';say('them',fill(T.open,st.A));head();
    bar({main:{l:'Pazarlık sürüyor',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};
  const act=a=>{if(st.end||PZSID!==id)return;
    if(a==='a')say('me',`Tamam, ${pzM(st.A,s)}.`);else if(a==='w')say('me','O zaman ben kalkayım. Teşekkürler.');else say('me',`${pzM(a,s)} veririm.`.replace('veririm',role==='buy'?'veririm':'isterim'));
    st=pzAct(st,s,a);for(const [k,v] of st.ev)say('them',fill(T[k],v??st.A));head();if(st.end)fin();};
  const fin=()=>{tries++;const ok=pzWin(st,s),gap=st.deal==null?'':role==='buy'?`Sen ${pzM(st.deal,s)} ödedin.`:`Sen ${pzM(st.deal,s)} aldın.`;
    const lim=`${role==='buy'?'Satıcının inebileceği en düşük fiyat':'İşverenin çıkabileceği en yüksek rakam'} ${pzM(s.res,s)} idi. `;
    if(ok){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t:st.deal==null?'Anlaşmadan kalktın':gap,x:lim+fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;cur.combo=0;buzz();
      const why=st.deal==null?(s.alt!=null?'':'Anlaşma olmadı. ')+fmt(s.whyNo||'Karşı tarafın sabrı tükendi ya da masadan kalktın.'):fmt(s.why||'Hedefinin gerisinde kaldın.');
      bar({fb:{ok:false,t:st.deal==null?'Anlaşma yok':gap+` Hedef: ${pzM(s.goal??s.alt,s)}`,x:why+(tries>=2?' '+lim:'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Baştan dene',on:reset}});}};
  $('pzs').oninput=e=>{O=+e.target.value;$('pzv').textContent=pzM(O,s);};
  $('pzo').onclick=()=>act(O);$('pzk').onclick=()=>act('a');$('pzw').onclick=()=>act('w');
  s._run=acts=>{for(const a of acts)if(!st.end)act(a);};
  reset();};

HERO.haggle={html:()=>`<div class="hpz"><span class="them">1.200 TL, son fiyat.</span><span class="me">800 veririm.</span></div>`,bind:()=>{}};
