/* ── Büyük Buhran (BB) ──────────────────────────────────────────────────────
     bblev  buying shares on credit. Own money 1000, leverage k (position k·1000, debt (k−1)·1000) along
            s.path [[label, price]…]. Margin call when equity / position < s.mm (0.1): you are sold out
            and keep what is left (it can be negative: you owe the broker). s.goal 'reach' (s.x): the
            smallest k on s.kmin..s.kmax/s.step that ends with equity ≥ x without a call; 'survive': the largest
            k with no call. Pass: exactly that k.
     bbrun  a bank: deposits 100, capital s.cap, reserves r % in cash, the rest loans. Day by day depositors
            withdraw w of what is left: w starts at s.shock; after a calm day it halves (not below s.base), after
            a fire sale (loans sold at s.fire of their value, the loss eats capital) it grows ×1.5. Tools:
            'lend' central bank lends cash at par against loans; 'insure' deposits insured → w = s.base.
            The bank fails when capital < 0 or it cannot pay. mode 'reserve': slider r, pass = lowest r on the
            5 % grid that survives (or one step above); 'watch': fixed r, just run; 'tools': chips s.tools, pass =
            survive. Yearly profit = loans·6 % − deposits·2 %.
     Both are simplified teaching models.  bot: s._auto()                                                   */
/*BBCORE*/
function bbLev(s,k){const P0=s.path[0][1],B=(k-1)*1000,mm=s.mm??0.1;let out=null;const pts=s.path.map(([l,p])=>{if(out)return{l,p,eq:out.eq,out:true};
  const V=k*1000*p/P0,eq=V-B;if(eq/V<mm){out={l,eq:Math.round(eq)};return{l,p,eq:Math.round(eq),call:true};}return{l,p,eq:Math.round(eq)};});
  return{pts,call:out,fin:pts[pts.length-1].eq};}
function bbLevAns(s){const ks=[];for(let k=s.kmin;k<=s.kmax+1e-9;k=Math.round((k+s.step)*100)/100)ks.push(k);
  if(s.goal==='reach')return ks.find(k=>{const r=bbLev(s,k);return!r.call&&r.fin>=s.x;})??null;
  const ok=ks.filter(k=>!bbLev(s,k).call);return ok.length?ok[ok.length-1]:null;}
function bbRun(s,r,tools){const T=new Set(tools||[]),fire=s.fire??0.7,base=s.base??0.02;let D=100,E=s.cap,C=r,L=100+E-r,w=T.has('insure')?base:s.shock,cb=0;const days=[];
  for(let d=1;d<=(s.days||5);d++){const A=w*D;let sold=0,loss=0,borrow=0;let need=A-C;
    if(need>0&&T.has('lend')){borrow=Math.min(need,L);L-=borrow;cb+=borrow;C+=borrow;need-=borrow;}
    if(need>0){sold=need/fire;if(sold>L){days.push({d,A,C:0,E,fail:'pay'});return{days,fail:d,why:'pay'};}L-=sold;loss=sold-need;E-=loss;C+=need;}
    C-=A;D-=A;days.push({d,A,C,E,D,sold,loss,borrow});if(E<0)return{days,fail:d,why:'cap'};
    w=T.has('insure')?base:sold>0?Math.min(0.6,w*1.5):Math.max(base,w*0.5);}
  return{days,fail:0};}
function bbProfit(r,cap){return Math.round(((100+cap-r)*0.06-100*0.02)*10)/10;}
function bbRunAns(s){for(let r=0;r<=100;r+=5)if(!bbRun(s,r,[]).fail)return r;return null;}
/*BBCORE-END*/
let BBSID=0;
const bbN=x=>fmtN(Math.round(x*10)/10);
const bbFin=(s,ok,tries,t)=>{if(!ok)return false;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return true;};
const bbMiss=t=>{if(t===1)cur.tot++;cur.combo=0;buzz();};

R.bblev=function(s){const ans=bbLevAns(s);s._ans=ans;let k=s.start??s.kmin,tries=0,done=false;const mx=Math.max(...s.path.map(p=>p[1]));
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <div class="vbrow"><label for="bbk">Kaldıraç</label><input type="range" id="bbk" min="${s.kmin}" max="${s.kmax}" step="${s.step}" value="${k}"><output id="bbko"></output></div>
    <div class="bbsum" id="bbsum"></div><div class="bbch" id="bbch"></div>`;
  const draw=()=>{const r=bbLev(s,k),emx=Math.max(1000,...r.pts.map(p=>Math.abs(p.eq)));
    $('bbko').textContent=bbN(k)+'×';
    $('bbsum').innerHTML=`<span>Senin paran <b>1.000 $</b></span><span>Borç <b>${fmtN((k-1)*1000)} $</b></span><span>${s.pos||'Hisse'} <b>${fmtN(k*1000)} $</b></span>`;
    $('bbch').innerHTML=r.pts.map(p=>`<div class="bbp${p.out?' out':''}${p.call?' call':''}"><small class="bbpx">${s.ix||'endeks'} ${p.p}</small><div class="bbbar"><i class="ix" style="height:${p.p/mx*100}%"></i><i class="eq ${p.eq<0?'neg':''}" style="height:${Math.min(100,Math.abs(p.eq)/emx*100)}%"></i></div><b>${p.out?'—':fmtN(p.eq)}</b><small>${esc(p.l)}</small>${p.call?'<em>satıldın</em>':''}</div>`).join('')+'<p class="bblg"><i class="ix"></i> borsa endeksi <i class="eq"></i> senin paran ($)</p>';};
  const sl=$('bbk');sl.addEventListener('input',()=>{k=+sl.value;draw();});
  const check=()=>{tries++;const r=bbLev(s,k);
    if(bbFin(s,Math.abs(k-ans)<1e-9,tries,s.goal==='reach'?`${bbN(k)}× yetti: ${fmtN(r.fin)} $`:`${bbN(k)}×: zorla satılmadan dibi gördün`)){done=true;sl.disabled=true;return;}
    bbMiss(tries);let t,x;
    if(r.call){t=`${r.call.l} tarihinde zorla satıldın`;x=r.call.eq<0?`Hisseler borcu bile karşılamadı: aracı kuruma ${fmtN(-r.call.eq)} $ borçlu çıktın.`:`Elinde ${fmtN(r.call.eq)} $ kaldı. Daha az borç al.`;}
    else if(s.goal==='reach'&&r.fin<s.x){t='Hedefe varamadın';x=`${fmtN(r.fin)} $ oldu, hedef ${fmtN(s.x)} $. Biraz daha borç al.`;}
    else{t=s.goal==='reach'?'Gereğinden fazla borç':'Daha fazlasını da kaldırırdın';x=s.goal==='reach'?'Hedefe daha az borçla da varıyordun; fazla borç düşüşte seni daha erken yakar.':'Bu kaldıraçla zorla satılmadın; biraz daha yükseği de dayanıyordu.';}
    bar({fb:{ok:false,t,x},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
  draw();bar({main:{l:'Kontrol et',on:check}});s._auto=()=>{k=ans;sl.value=k;draw();check();};};

R.bbrun=function(s){const id=++BBSID,mode=s.mode||'reserve',ans=mode==='reserve'?bbRunAns(s):null;s._ans=ans;let r=mode==='reserve'?(s.start??0):s.r,on=new Set(),tries=0,ran=false;
  const TN={lend:['🏛️','Merkez bankası borç verir','kredileri teminat göster, nakit al'],insure:['🛡️','Mevduat sigortası','devlet mevduatı garanti eder'],close:['🚪','Kapıları kapat','ödemeleri durdur']};
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <div class="bbbank" id="bbbank"></div>
    ${mode==='reserve'?`<div class="vbrow"><label for="bbr">Kasadaki para</label><input type="range" id="bbr" min="0" max="60" step="5" value="${r}"><output id="bbro"></output></div>`:''}
    ${mode==='tools'?`<div class="vbms">${s.tools.map(t=>`<button class="vbm" data-t="${t}"><span>${TN[t][0]}</span><b>${TN[t][1]}</b><small>${TN[t][2]}</small></button>`).join('')}</div>`:''}
    <div class="bbdays" id="bbdays"></div>`;
  const bank=()=>{$('bbbank').innerHTML=`<div class="bbbs"><div><small>Kasada nakit</small><b>${bbN(r)}</b></div><div><small>Verilen kredi</small><b>${bbN(100+s.cap-r)}</b></div><div><small>Mevduat</small><b>100</b></div><div><small>Sermaye</small><b>${s.cap}</b></div></div><p class="bbprof">Yıllık kâr: <b>${bbN(bbProfit(r,s.cap))}</b> <small>(kredi %6 getirir, mevduata %2 ödenir)</small></p>`;
    if(mode==='reserve')$('bbro').textContent='%'+r;};
  const days=res=>{$('bbdays').innerHTML=res.days.map(d=>`<div class="bbd${d.fail||(res.fail===d.d)?' fail':''}"><b>${d.d}. gün</b><span>çekilen ${bbN(d.A)}</span>${d.borrow?`<span class="g">merkez bankası ${bbN(d.borrow)}</span>`:''}${d.sold?`<span class="r">kredi satıldı, zarar ${bbN(d.loss)}</span>`:''}<span>sermaye ${bbN(Math.max(d.E,-99))}</span></div>`).join('')+(res.fail?`<p class="bbend fail">${res.fail}. gün: banka battı. ${res.why==='pay'?'Ödeyecek para kalmadı.':'Zarar sermayeyi aştı.'}</p>`:`<p class="bbend ok">Banka panikten sağ çıktı.</p>`);};
  bank();
  if(mode==='reserve'){const sl=$('bbr');sl.addEventListener('input',()=>{r=+sl.value;ran=false;$('bbdays').innerHTML='';bank();});}
  if(mode==='tools')stage.querySelectorAll('.vbm').forEach(b=>b.onclick=()=>{const t=b.dataset.t;on.has(t)?on.delete(t):on.add(t);b.classList.toggle('on',on.has(t));$('bbdays').innerHTML='';});
  if(mode==='watch'){const res=bbRun(s,r,[]);let i=0;const res2={...res,days:[]};
    const end=()=>{days(res);bar({fb:{ok:true,n:!!res.fail,t:res.fail?`${res.fail}. gün: sağlam banka battı`:'Banka dayandı',x:fmt(s.ex||'')},main:{l:'Devam',on:()=>{cur.done++;next();}}});};
    const tick=()=>{if(!$('bbdays')||BBSID!==id)return;res2.days=res.days.slice(0,++i);res2.fail=i>=res.days.length?res.fail:0;days(res2);if(i<res.days.length)setTimeout(tick,700);else end();};
    bar({main:{l:'İzle…',dis:true,on:()=>{}}});setTimeout(tick,500);s._auto=()=>{i=res.days.length;end();};return;}
  const check=()=>{tries++;const T=[...on];
    if(T.includes('close')){bbMiss(tries);days({days:[],fail:1,why:'pay'});$('bbdays').innerHTML=`<p class="bbend fail">Kapıyı kapatan banka ödemeyi durdurmuş olur: mevduat sahipleri için bu, batmakla aynı.</p>`;bar({fb:{ok:false,t:'Panik büyür',x:'Kapanan bankayı gören komşu bankaların müşterileri de koşar.'},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});return;}
    const res=bbRun(s,r,T);days(res);
    const ok=!res.fail&&(mode!=='reserve'||r<=ans+5);
    if(bbFin(s,ok,tries,mode==='reserve'?`%${r} nakitle panikten çıktın`:'Banka ayakta')){if($('bbr'))$('bbr').disabled=true;return;}
    bbMiss(tries);bar({fb:{ok:false,t:res.fail?'Banka battı':'Fazla nakit tutuyorsun',x:res.fail?(mode==='reserve'?'Kasada daha çok nakit tut.':'Başka bir önlem dene.'):`Batmadın ama kasada fazla para bekliyor: kâr ${bbN(bbProfit(r,s.cap))}. Daha azıyla da dayanırdın.`},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
  bar({main:{l:mode==='reserve'?'Paniği başlat':'Paniği başlat',on:check}});
  s._auto=()=>{if(mode==='reserve'){r=ans;$('bbr').value=r;bank();}else{on=new Set(s.sol);}check();};};

HERO.buhran={html:()=>`<div class="hbb"><svg viewBox="0 0 200 120"><rect width="200" height="120" fill="#e9e1d2"/><polyline points="10,90 40,80 70,60 95,30 110,85 135,65 160,95 190,108" fill="none" stroke="#c9564b" stroke-width="5" stroke-linejoin="round"/><g fill="#3d3a36">${[0,1,2,3,4,5].map(i=>`<rect x="${20+i*28}" y="96" width="14" height="22" rx="7"/><circle cx="${27+i*28}" cy="92" r="6"/>`).join('')}</g><rect x="150" y="20" width="40" height="40" fill="#8a8072"/><path d="M146 22 L170 8 L194 22Z" fill="#6f665b"/><text x="170" y="46" text-anchor="middle" font-size="9" fill="#fff" font-weight="700">BANKA</text></svg></div>`,bind:()=>{}};
