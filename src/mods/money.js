/* ── money simulators ──────────────────────────────────────────────────────
     budget  split a monthly income into categories (sliders); rules: sum = income, min per
             category, saving share at least s.save %
     grow    monthly saving + yearly (real) return + years → balance chart; goal: reach s.target
             with the dials not in s.lock
     card    credit-card debt: pick a monthly payment, see months to zero and total interest;
             goal: debt gone within s.months
     info w:'infl'  inflation: a basket that shrinks as years pass                                 */
const TL=v=>Math.round(v).toLocaleString('tr-TR')+' ₺';
const PALET=['#2457d6','#c9581a','#0f6b6b','#c2306b','#6a3fb5','#2f7d32','#7a4a24','#1f3a8a'];
function donut(parts){let a=-Math.PI/2,s='';const tot=parts.reduce((x,p)=>x+p.v,0)||1;
  parts.forEach((p,i)=>{if(!p.v)return;const b=a+p.v/tot*Math.PI*2,lg=b-a>Math.PI?1:0,R=70,r=42;
    const P=(t,rr)=>`${100+rr*Math.cos(t)} ${100+rr*Math.sin(t)}`;
    s+=`<path d="M${P(a,R)} A${R} ${R} 0 ${lg} 1 ${P(b-1e-4,R)} L${P(b-1e-4,r)} A${r} ${r} 0 ${lg} 0 ${P(a,r)}Z" fill="${p.c}"/>`;a=b;});
  return `<svg viewBox="0 0 200 200" class="donut">${s}</svg>`;}
function lineChart(series,opt){const W=320,H=170,mx=Math.max(1,...series.flatMap(s=>s.v)),n=Math.max(...series.map(s=>s.v.length))-1||1;
  const X=i=>34+i/n*(W-44),Y=v=>H-22-(v/mx)*(H-40);
  const grid=[0,0.5,1].map(f=>`<line x1="34" x2="${W-10}" y1="${Y(mx*f)}" y2="${Y(mx*f)}" stroke="var(--line)"/><text x="30" y="${Y(mx*f)+4}" text-anchor="end" font-size="9" fill="currentColor">${mx*f>=1e6?fmtN(Math.round(mx*f/1e5)/10)+' mn':mx*f>=1e3?Math.round(mx*f/1e3)+' bin':Math.round(mx*f)}</text>`).join('');
  const body=series.map(s=>{const pts=s.v.map((v,i)=>`${X(i)},${Y(v)}`).join(' ');return s.fill?`<polygon points="${X(0)},${Y(0)} ${pts} ${X(s.v.length-1)},${Y(0)}" fill="${s.c}" opacity=".35"/><polyline points="${pts}" fill="none" stroke="${s.c}" stroke-width="2.5"/>`:`<polyline points="${pts}" fill="none" stroke="${s.c}" stroke-width="2.5" ${s.dash?'stroke-dasharray="5 4"':''}/>`;}).join('');
  const lab=(opt&&opt.xl)||'';return `<svg viewBox="0 0 ${W} ${H}" class="lchart">${grid}${body}${opt&&opt.target?`<line x1="34" x2="${W-10}" y1="${Y(opt.target)}" y2="${Y(opt.target)}" stroke="#c0392b" stroke-dasharray="4 4"/>`:''}<text x="${W-10}" y="${H-6}" text-anchor="end" font-size="9" fill="currentColor">${esc(lab)}</text></svg>`;}
const slider=(id,lab,min,max,step,val)=>`<div class="mrow"><label for="${id}">${esc(lab)}</label><input type="range" id="${id}" min="${min}" max="${max}" step="${step}" value="${val}"><output id="${id}v"></output></div>`;
function grade2(ok,s,bad,tries){if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.xp+=20;cur.done++;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return true;}
  if(tries===1)cur.tot++;cur.combo=0;buzz();return false;}

function growSim(m,r,y,init){const vals=[],dep=[];let b=init||0,d=init||0;vals.push(b);dep.push(d);
  for(let k=1;k<=y*12;k++){b=b*(1+r/100/12)+m;d+=m;if(k%12===0){vals.push(b);dep.push(d);}}return {vals,dep,b,d};}
function cardSim(B,i,p,cap){let b=B,int=0,k=0;const v=[b];while(b>0.5&&k<cap){const f=b*i/100;int+=f;b=b+f-p;k++;if(k%1===0)v.push(Math.max(0,b));if(p<=f)break;}
  return {months:b<=0.5?k:Infinity,int,v};}

const MONEYR={
 budget(s){const cats=s.cats,val={};let tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="bud"><div class="bdon" id="bd"></div><div><p class="inc">Gelir <b>${TL(s.income)}</b></p><p class="rest" id="rs"></p><ul class="leg" id="lg"></ul></div></div>
     <div class="msl">${cats.map((c,i)=>slider('bc'+i,c.n,0,s.income,s.step||500,(s.start||{})[c.k]||0)).join('')}</div>`;
   const draw=()=>{let sum=0;cats.forEach((c,i)=>{val[c.k]=+$('bc'+i).value;sum+=val[c.k];$('bc'+i+'v').textContent=TL(val[c.k]);});
     const left=s.income-sum;$('rs').innerHTML=left===0?'<span class="mok">Her lira bir yere gitti</span>':left>0?`Dağıtılmamış: <b>${TL(left)}</b>`:`<span class="mno">${TL(-left)} fazla harcıyorsun</span>`;
     $('bd').innerHTML=donut(cats.map((c,i)=>({v:val[c.k],c:PALET[i%8]})));
     $('lg').innerHTML=cats.map((c,i)=>`<li><i style="background:${PALET[i%8]}"></i>${esc(c.n)} <b>%${Math.round(val[c.k]/s.income*100)}</b></li>`).join('');return sum;};
   cats.forEach((c,i)=>$('bc'+i).addEventListener('input',draw));draw();
   const check=()=>{tries++;const sum=draw(),bad=[];
     if(sum!==s.income)bad.push(sum>s.income?'Gelirinden fazlasını dağıttın.':'Her lirayı bir yere ver: birikim de bir kalemdir.');
     cats.forEach(c=>{if(c.min&&val[c.k]<c.min)bad.push(`${c.n} en az ${TL(c.min)} (${c.why||'gerçekçi alt sınır'}).`);if(c.max!==undefined&&val[c.k]>c.max)bad.push(`${c.n} en fazla ${TL(c.max)}.`);});
     const sv=cats.filter(c=>c.save).reduce((a,c)=>a+val[c.k],0);if(s.save&&sv<s.income*s.save/100)bad.push(`Birikim gelirin en az %${s.save}’i olmalı; şu an %${Math.round(sv/s.income*100)}.`);
     if(grade2(!bad.length,s,bad,tries))return;if(tries>=2&&s.hint)bad.push('İpucu: '+s.hint);
     bar({fb:{ok:false,t:'Bütçe tutmadı',x:esc(bad.join(' '))},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Bütçeyi onayla',on:check}});},
 grow(s){const st=Object.assign({monthly:2000,rate:4,years:20,init:0},s.start),L=s.lock||[];let tries=0,last=null;
   const dials=[['monthly','Aylık birikim',0,s.mmax||20000,250,TL],['rate','Yıllık reel getiri',0,12,0.5,v=>'%'+fmtN(v)],['years','Süre',1,45,1,v=>v+' yıl']];
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="gchart" id="gc"></div><div class="gsum" id="gs"></div>
     <div class="msl">${dials.map(([k,l,a,b,stp])=>slider('g'+k,l,a,b,stp,st[k])).join('')}</div>`;
   dials.forEach(([k])=>{if(L.includes(k))$('g'+k).disabled=true;});
   const draw=()=>{dials.forEach(([k,,,,,f])=>{st[k]=+$('g'+k).value;$('g'+k+'v').textContent=f(st[k]);});
     last=growSim(st.monthly,st.rate,st.years,st.init);
     $('gc').innerHTML=lineChart([{v:last.dep,c:'#8a8f98',fill:1},{v:last.vals,c:'#2f7d32'}],{target:s.target,xl:st.years+'. yıl'});
     $('gs').innerHTML=`<span>Toplam yatırdığın <b>${TL(last.d)}</b></span><span>Getiri <b class="mok">${TL(last.b-last.d)}</b></span><span>Sonuç <b>${TL(last.b)}</b></span>`;};
   dials.forEach(([k])=>$('g'+k).addEventListener('input',draw));draw();
   if(!s.target){bar({main:{l:'Devam',on:pass}});return;}
   const check=()=>{tries++;const ok=last.b>=s.target&&(!s.mmaxGoal||st.monthly<=s.mmaxGoal);
     if(grade2(ok,s,null,tries))return;
     bar({fb:{ok:false,t:'Hedefe varmadı',x:`Sonuç ${TL(last.b)}, hedef ${TL(s.target)}.${s.mmaxGoal&&st.monthly>s.mmaxGoal?` Aylık en fazla ${TL(s.mmaxGoal)} ayırabiliyorsun.`:''}${tries>=2&&s.hint?' İpucu: '+s.hint:''}`},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Planı onayla',on:check}});},
 card(s){let p=s.start||Math.round(s.balance*s.minPct/100),tries=0,r=null;const cap=600;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="cardv"><span>Borç <b>${TL(s.balance)}</b></span><span>Aylık faiz <b>%${fmtN(s.rate)}</b></span></div><div class="gchart" id="cc"></div><div class="gsum" id="cs2"></div>
     <div class="msl">${slider('cp','Her ay ödeyeceğin',s.pmin||500,s.pmax||s.balance,s.step||250,p)}</div>`;
   const draw=()=>{p=+$('cp').value;$('cpv').textContent=TL(p);r=cardSim(s.balance,s.rate,p,cap);
     $('cc').innerHTML=lineChart([{v:r.v.slice(0,Math.min(r.v.length,121)),c:'#c2306b',fill:1}],{xl:r.months===Infinity?'borç bitmiyor':r.months+'. ay'});
     $('cs2').innerHTML=r.months===Infinity?`<span class="mno">Ödemen faizi bile karşılamıyor: borç hiç bitmez.</span>`:`<span>Süre <b>${r.months>=12?Math.floor(r.months/12)+' yıl '+(r.months%12?r.months%12+' ay':''):r.months+' ay'}</b></span><span>Ödenen faiz <b class="mno">${TL(r.int)}</b></span><span>Toplam ödeme <b>${TL(s.balance+r.int)}</b></span>`;};
   $('cp').addEventListener('input',draw);draw();
   const check=()=>{tries++;const ok=r.months<=s.months;
     if(grade2(ok,s,null,tries))return;
     bar({fb:{ok:false,t:'Henüz değil',x:`${r.months===Infinity?'Borç hiç bitmiyor.':'Borç '+r.months+' ayda bitiyor.'} Hedef: en fazla ${s.months} ay.`},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Ödeme planını onayla',on:check}});}
};

/* life: 12 months; each month pick a lifestyle (spend, joy); scripted events hit the account; money
   below zero goes onto the card at s.cardRate % a month; surplus pays the card first, then the fund.
   goal: debt 0 at the end, fund >= s.fund, joy >= s.joy                                            */
function lifeRun(s,picks){let fund=s.fund0||0,debt=0,joy=0,int=0;const log=[];
  picks.forEach((c,m)=>{const ch=s.opts[c],ev=(s.events||{})[m+1];let net=s.income-s.fixed-ch.v+(ev?ev.v:0);
    if(debt>0){const f=debt*s.cardRate/100;debt+=f;int+=f;}
    if(net<0){const take=Math.min(fund,-net);fund-=take;net+=take;debt+=-net;net=0;}
    const pay=Math.min(debt,net);debt-=pay;net-=pay;fund+=net;joy+=ch.j;log.push({fund,debt,ev});});
  return {fund,debt,joy,int,log};}
MONEYR.life=function(s){let picks=[],tries=0;const N=s.months||12;
  const AY=['Oca','Şub','Mar','Nis','May','Haz','Tem','Ağu','Eyl','Eki','Kas','Ara'];
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="lifeh"><span>Maaş <b>${TL(s.income)}</b></span><span>Sabit gider <b>${TL(s.fixed)}</b></span><span>Hedef: borç 0, fon ≥ <b>${TL(s.fund)}</b>, keyif ≥ <b>${s.joy}</b></span></div>
    <div class="months" id="mo"></div><div class="lstat" id="ls"></div><div class="evc" id="ev"></div><div class="lopts" id="lo"></div>`;
  const draw=()=>{const r=lifeRun(s,picks),m=picks.length;
    $('mo').innerHTML=Array.from({length:N},(_,i)=>{const L=r.log[i];return `<div class="mo${i===m?' now':''}${L?(L.debt>0?' red':' fine'):''}"><i>${AY[i%12]}</i>${L?`<b style="height:${Math.min(100,L.fund/Math.max(s.fund,1)*100)}%"></b>${L.debt>0?`<u style="height:${Math.min(100,L.debt/Math.max(s.fund,1)*100)}%"></u>`:''}`:''}${(s.events||{})[i+1]&&i<m?'<em>!</em>':''}</div>`;}).join('');
    $('ls').innerHTML=`<span>Acil durum fonu <b class="mok">${TL(r.fund)}</b></span><span>Kart borcu <b class="${r.debt>0?'mno':''}">${TL(r.debt)}</b></span><span>Keyif <b>${r.joy}</b></span>${r.int>0?`<span>Ödenen faiz <b class="mno">${TL(r.int)}</b></span>`:''}`;
    const last=m?(s.events||{})[m]:null;
    $('ev').innerHTML=last?`<div class="${last.v<0?'bad':'good'}"><b>${AY[(m-1)%12]}:</b> ${esc(last.n)} <strong>${last.v<0?'':'+'}${TL(last.v)}</strong></div>`:'';
    if(m<N){$('lo').innerHTML=`<p class="q">${AY[m%12]} ayı nasıl geçsin?</p>`+s.opts.map((o,i)=>`<button class="opt lopt" data-i="${i}"><b>${esc(o.n)}</b><span>${TL(o.v)} harcama · keyif ${o.j>0?'+':''}${o.j}</span></button>`).join('');
      $('lo').querySelectorAll('.lopt').forEach(b=>b.onclick=()=>{picks.push(+b.dataset.i);if(SOUND&&A())tok();draw();});
      bar({alt:m?{l:'Baştan',on:()=>{picks=[];draw();}}:null,main:{l:'Ay seç',dis:true,on:()=>{}}});return;}
    $('lo').innerHTML='';tries++;const bad=[];
    if(r.debt>0.5)bad.push(`Yılı ${TL(r.debt)} kart borcuyla kapattın.`);if(r.fund<s.fund)bad.push(`Fon ${TL(r.fund)}, hedef ${TL(s.fund)}.`);if(r.joy<s.joy)bad.push(`Keyif ${r.joy}, en az ${s.joy} olmalı: yıl boyunca kendini hiç ödüllendirmemek de sürdürülemez.`);
    if(grade2(!bad.length,s,bad,tries))return;
    bar({fb:{ok:false,t:'Yıl hedefi tutmadı',x:esc(bad.join(' '))+(tries>=2&&s.hint?' İpucu: '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yılı yeniden oyna',on:()=>{picks=[];draw();}}});};
  draw();};
Object.assign(R,MONEYR);
W.infl={html:s=>`<div class="infl"><div class="basket" id="bk"></div><div class="msl">${slider('iy','Geçen yıl',0,10,1,0)}${slider('ir','Yıllık enflasyon',0,80,5,s.rate||40)}</div><p class="gsum" id="ib"></p></div>`,
  bind:s=>{const items=['🍞','🥛','🧀','🍅','🥚','🍎','🫒','🍚','☕','🧈','🍫','🥩'];
    const f=()=>{const y=+$('iy').value,r=+$('ir').value;$('iyv').textContent=y+' yıl';$('irv').textContent='%'+r;const k=1/Math.pow(1+r/100,y),n=Math.max(0,Math.round(items.length*k*10)/10);
      $('bk').innerHTML=items.map((e,i)=>`<span style="opacity:${i<Math.floor(n)?1:i<n?0.4:0.08}">${e}</span>`).join('');
      $('ib').innerHTML=`<span>Bugünkü <b>1.000 ₺</b>’nin alım gücü: <b>${TL(1000*k)}</b></span><span>Aynı sepet artık <b>${TL(1000/k)}</b></span>`;};
    $('iy').addEventListener('input',f);$('ir').addEventListener('input',f);f();}};
HERO.money={html:()=>`<div class="hmoney">${lineChart([{v:growSim(0,0,30,0).dep.map((_,i)=>i*24000),c:'#cfd6df',fill:1},{v:growSim(2000,5,30,0).vals,c:'#ffffff'}],{xl:'30 yıl'})}</div>`,bind:()=>{}};
