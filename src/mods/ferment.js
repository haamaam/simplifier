/* ── home fermentation ─────────────────────────────────────────────────────
     yog    yogurt making: sliders for milk heat (°C), the milk's temperature when the starter
            goes in (°C), starter (spoons per litre) and hours. fmYog() is a small model:
            bacteria work best at 40–46 °C, die above 50; heating milk to 85+ makes it thicker;
            past setting time it keeps souring and weeps whey. Pass when the result matches
            s.want {set:1, thick:1, sour:[lo,hi]}. s.fix fixes some sliders {heat, temp, spoon, hours}.
     brine  salt for a pickle brine: s.water litres; the learner sets grams of salt; pass inside
            s.lo–s.hi percent (salt by weight of water).
     bot: s._ans the slider values / grams.                                             */
/*FMCORE*/
function fmAct(T){return T>50?0:T>=40&&T<=46?1:T>46?0.65:T>=35?0.6:T>=30?0.3:0.1;}
function fmYog(o){const a=fmAct(o.temp),sp=o.spoon,m=sp<=0?0:sp<1?0.75:sp<=2?1:1.1;
  if(!a||!m)return{set:0,dead:o.temp>50,none:!m,sour:0,thick:0,whey:0,setT:Infinity};
  const setT=4.5/(a*m),p=o.hours/setT,set=p>=1?1:0,soft=p>=0.75&&p<1;
  const sour=set?Math.max(0,(o.hours-setT)*a*m):0,thick=set?(o.heat>=85?2:o.heat>=75?1:0):0;
  return{set,soft,sour,thick,whey:sour>4?1:0,setT};}
/*FMCORE-END*/
let FMSID=0;
const fmTxt=r=>r.dead?'Maya öldü: süt mayalanmadı, sadece ılık süt bekledi.':r.none?'Maya yok: süt mayalanmadı.':!r.set?(r.soft?'Henüz tam tutmadı: sulu, akışkan.':'Tutmadı: hâlâ süt.'):
  `${r.thick===2?'Kıvamlı':r.thick===1?'Orta kıvamlı':'Sulu, akışkan'} · ${r.sour<1.5?'az ekşi':r.sour<4?'ekşi':'çok ekşi'}${r.whey?' · üstünde su (kesilmiş)':''}`;
R.yog=function(s){const id=++FMSID,fx=s.fix||{};let v={heat:fx.heat??70,temp:fx.temp??60,spoon:fx.spoon??1,hours:fx.hours??3},tries=0,won=false;
  const sl=(k,lab,min,max,step,u)=>fx[k]!=null?`<p class="fmfx">${lab.replace(/\?$/,"")}: <b>${v[k]} ${u}</b></p>`:`<div class="rnrow"><label for="fm${k}">${lab}</label><input type="range" id="fm${k}" min="${min}" max="${max}" step="${step}" value="${v[k]}"><output id="fm${k}v"></output></div>`;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}
    <div class="fmjar"><svg viewBox="0 0 160 150"><path d="M40 20 h80 v8 q8 4 8 14 v88 q0 12 -12 12 h-72 q-12 0 -12 -12 v-88 q0 -10 8 -14z" class="fmgl"/><path id="fmfill" class="fmy"/><path id="fmwhey" class="fmwh"/><g id="fmtex"></g></svg>
      <div class="fmres"><b id="fmr"></b><small id="fmr2"></small></div></div>
    <div class="${s.feel?'fmfeelm':''}">${sl('heat',s.feel?'Sütü ne kadar ısıttın?':'Sütü kaçta kaynattın?',60,95,5,'°C')}${sl('temp',s.feel?'Mayayı eklerken süt eline nasıl geliyor?':'Mayayı eklerken süt kaç derece?',25,70,1,'°C')}${sl('spoon','Maya (yoğurt), yemek kaşığı / litre',0,4,0.5,'kaşık')}${sl('hours','Mayalanma süresi',1,14,0.5,'saat')}</div>`;
  const draw=()=>{const r=fmYog(v);['heat','temp','spoon','hours'].forEach(k=>{if($('fm'+k+'v'))$('fm'+k+'v').textContent=k==='temp'&&s.feel?fmFeel(v[k]):k==='heat'&&s.feel?fmFeelH(v[k]):k==='heat'||k==='temp'?v[k]+' °C':k==='spoon'?String(v[k]).replace('.',','):String(v[k]).replace('.',',')+' sa';});
    const top=r.whey?52:40,lvl=`M30 ${top} h100 v88 q0 10 -10 10 h-80 q-10 0 -10 -10z`;$('fmfill').setAttribute('d',lvl);
    $('fmfill').setAttribute('class','fmy '+(r.set?(r.thick===2?'thick':'set'):r.soft?'soft':'milk'));
    $('fmwhey').setAttribute('d',r.whey?'M30 40 h100 v12 h-100z':'');
    $('fmtex').innerHTML=r.set?[...Array(r.thick===2?9:5)].map((_,i)=>`<circle cx="${45+(i*29)%75}" cy="${70+(i*17)%55}" r="${r.thick===2?3:2}" class="fmdot"/>`).join(''):'';
    $('fmr').textContent=fmTxt(r);$('fmr2').textContent=r.set?`Tutması ${String(Math.round(r.setT*10)/10).replace('.',',')} saat sürdü`:'';};
  ['heat','temp','spoon','hours'].forEach(k=>{const e=$('fm'+k);if(e)e.oninput=()=>{if(FMSID!==id)return;v[k]=+e.value;draw();};});
  const ok=()=>{const r=fmYog(v),w=s.want;return(!w.set||r.set)&&(w.thick==null||r.thick>=w.thick)&&(!w.sour||(r.sour>=w.sour[0]&&r.sour<=w.sour[1]))&&(!w.nowhey||!r.whey);};
  const chk=()=>{if(won)return;tries++;
    if(ok()){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t:fmTxt(fmYog(v)),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:fmTxt(fmYog(v)),x:fmt(s.why||'İstenen sonuç bu değil. Ayarları değiştir.')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeniden dene',on:()=>bar({main:{l:'Kavanozu aç',on:chk}})}});}};
  s._set=o=>{Object.assign(v,o);['heat','temp','spoon','hours'].forEach(k=>{if($('fm'+k))$('fm'+k).value=v[k];});draw();};
  draw();bar({main:{l:'Kavanozu aç',on:chk}});};

/* no thermometer: what the hand feels instead of degrees (s.feel on a yog step) */
const fmFeel=T=>T>=56?'parmağını sokamıyorsun':T>=48?'parmağını 2–3 saniye tutabiliyorsun':T>=42?'sıcak ama 10’a kadar sayabiliyorsun':T>=36?'ılık, rahat':T>=30?'biraz ılık':'serin';
const fmFeelH=T=>T>=88?'kenarlarda köpürüp kabarıyor':T>=80?'buharı tütüyor, kenarda kabarcıklar':T>=70?'buharı var, kabarcık yok':'ılık';
/* fmsort: triage cards (bins s.bins [{k,n}], s.items [{i emoji, t text, a bin, ex}]) */
R.fmsort=function(s){const id=++FMSID,I=s.items;let i=0,first=true;
  const show=()=>{first=true;const it=I[i];$('fmsc').innerHTML=`<div class="fmsi"><span>${it.i}</span><p>${esc(it.t)}</p><small>${i+1} / ${I.length}</small></div>`;stage.querySelectorAll('.fmsb').forEach(b=>{b.disabled=false;b.classList.remove('right','wrong');});bar({main:{l:'Bir karar ver',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};
  const pick=k=>{if(FMSID!==id)return;const it=I[i],b=stage.querySelector(`.fmsb[data-k="${k}"]`);if(first)cur.tot++;
    if(k===it.a){if(first)cur.ok++;hit(first);upd();b.classList.add('right');stage.querySelectorAll('.fmsb').forEach(x=>x.disabled=true);const last=i===I.length-1;
      bar({fb:{ok:true,t:s.bins.find(x=>x.k===k).n,x:fmt(it.ex)},main:{l:last?'Devam':'Sonraki',on:()=>{if(last){cur.done++;cur.xp+=10;upd();next();}else{i++;show();}}}});}
    else{first=false;cur.combo=0;buzz();b.classList.add('wrong');bar({fb:{ok:false,t:'Bir daha bak',x:fmt(it.no||'Renge, dokuya ve kokuya bak: zararsız bir maya zarı mı, tüylü küf mü, gaz mı?')},main:{l:'Tekrar seç',on:()=>{b.classList.remove('wrong');bar({main:{l:'Bir karar ver',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});}}});}};
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div id="fmsc"></div><div class="fmsbs">${s.bins.map(b=>`<button class="fmsb" data-k="${b.k}">${esc(b.n)}</button>`).join('')}</div>`;
  stage.querySelectorAll('.fmsb').forEach(b=>b.onclick=()=>pick(b.dataset.k));
  s._auto=()=>{const st=()=>{pick(I[i].a);if(i<I.length-1){i++;show();st();}};st();};show();};
R.brine=function(s){const id=++FMSID;let g=s.g0||10,tries=0,won=false;const W=s.water*1000;s._ans=Math.round(W*(s.lo+s.hi)/200/5)*5;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}
    <div class="fmbr"><div class="fmbig"><b id="fmp"></b><small>tuz oranı</small></div><div class="fmsc"><span>${fmtN(s.water)} L su = ${fmtN(W)} g</span><span id="fmg"></span><span id="fmsp"></span></div></div>
    <div class="fmzone"><i style="flex:3">yumuşar, küflenir</i><i style="flex:2" class="ok">çıtır, ekşir</i><i style="flex:3">çok tuzlu, ekşimez</i></div><div class="fmmk" id="fmmk"></div>
    <div class="rnrow"><label for="fms">Tuz</label><input type="range" id="fms" min="0" max="${Math.round(W*0.08/5)*5}" step="5" value="${g}"><output id="fmsv"></output></div>`;
  const pct=()=>g/W*100;
  const draw=()=>{const p=pct();$('fmp').textContent='%'+(Math.round(p*10)/10).toString().replace('.',',');$('fmsv').textContent=fmtN(g)+' g';$('fmg').textContent=`${fmtN(g)} g tuz`;$('fmsp').textContent=`≈ ${String(Math.round(g/18*2)/2).replace('.',',')} yemek kaşığı`;
    $('fmmk').style.left=Math.min(100,p/8*100)+'%';};
  $('fms').oninput=e=>{if(FMSID!==id)return;g=+e.target.value;draw();};
  const chk=()=>{if(won)return;tries++;const p=pct(),ok=p>=s.lo&&p<=s.hi;
    if(ok){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(tries===1);upd();bar({fb:{ok:true,t:`%${(Math.round(p*10)/10).toString().replace('.',',')} tuz`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;buzz();bar({fb:{ok:false,t:p<s.lo?'Az tuz':'Fazla tuz',x:p<s.lo?'Tuz az olunca istenmeyen mikroplar ve küf, iyi bakterilerden önce davranır; sebze yumuşar.':'Çok tuzda iyi bakteriler de çalışamaz: turşu ekşimez, sadece tuzlu kalır.'},main:{l:'Yeniden ayarla',on:()=>bar({main:{l:'Bu kadar tuz',on:chk}})}});}};
  s._set=x=>{g=x;$('fms').value=x;draw();};
  draw();bar({main:{l:'Bu kadar tuz',on:chk}});};

HERO.ferment={html:()=>`<div class="hfm"><span>🥛</span><b>→</b><span>🌡️</span><b>→</b><span>🫙</span></div>`,bind:()=>{}};
