/* ── colour ────────────────────────────────────────────────────────────────
     mix    paint pots; each tap adds one part. Mixing follows Kubelka–Munk per channel, so
            paints darken as they mix like real paint. s.pal pigment keys (RNP), s.rec the
            recipe that makes the target (and the bot's answer), s.tol the colour distance (ΔE)
            that counts as a match. A live tip says lighter/darker/yellower/bluer…
     rgb    three light sliders (red, green, blue light) to match s.c [r,g,b] 0–255.
     contrast  a sign: slide the text lightness until the contrast ratio ≥ s.min (default 4.5).
            s.bg background hex, s.hue/s.sat the text colour family, s.L0 start lightness.
     wheel  12-hue wheel: tap the s.ask ('comp' | 'analog' | 'triad') of hue s.base.
     kelvin bulb colour temperature slider; a room lights up; pass inside [s.lo, s.hi].
     bot: s._ans / s._set.                                                            */
/*RNCORE*/
const RNP={Y:['Sarı',[0.98,0.82,0.04]],R:['Kırmızı',[0.85,0.06,0.10]],B:['Mavi',[0.10,0.20,0.75]],W:['Beyaz',[0.94,0.94,0.94]],K:['Siyah',[0.04,0.04,0.045]],M:['Macenta',[0.92,0.08,0.6]],C:['Camgöbeği',[0.06,0.55,0.88]]};
const rnKS=r=>(1-r)**2/(2*r),rnKR=k=>1+k-Math.sqrt(k*k+2*k);
function rnMix(rec){let t=0;const s=[0,0,0];for(const [k,w] of Object.entries(rec)){if(!w)continue;t+=w;for(let i=0;i<3;i++)s[i]+=w*rnKS(RNP[k][1][i]);}return t?s.map(v=>rnKR(v/t)):null;}
const rnS=v=>v<=0.0031308?12.92*v:1.055*Math.pow(v,1/2.4)-0.055,rnL=v=>v<=0.04045?v/12.92:Math.pow((v+0.055)/1.055,2.4);
function rnLab(lin){const [r,g,b]=lin,X=(0.4124*r+0.3576*g+0.1805*b)/0.95047,Y=0.2126*r+0.7152*g+0.0722*b,Z=(0.0193*r+0.1192*g+0.9505*b)/1.08883;
  const f=t=>t>0.008856?Math.cbrt(t):7.787*t+16/116;return[116*f(Y)-16,500*(f(X)-f(Y)),200*(f(Y)-f(Z))];}
const rnDE=(a,b)=>{const p=rnLab(a),q=rnLab(b);return Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2]);};
const rnHex=lin=>'#'+lin.map(v=>Math.round(Math.max(0,Math.min(1,rnS(v)))*255).toString(16).padStart(2,'0')).join('');
const rn8=c=>c.map(v=>rnL(v/255));
const rnHexIn=h=>rn8([1,3,5].map(i=>parseInt(h.slice(i,i+2),16)));
const rnLum=lin=>0.2126*lin[0]+0.7152*lin[1]+0.0722*lin[2];
const rnCR=(a,b)=>{const x=rnLum(a),y=rnLum(b);return (Math.max(x,y)+0.05)/(Math.min(x,y)+0.05);};
function rnHsl(h,s,l){s/=100;l/=100;const k=n=>(n+h/30)%12,a=s*Math.min(l,1-l),f=n=>l-a*Math.max(-1,Math.min(k(n)-3,9-k(n),1));return[f(0),f(8),f(4)].map(v=>rnL(v));}
/*RNCORE-END*/
let RNSID=0;
const rnTip=(cur_,tgt)=>{const p=rnLab(cur_),q=rnLab(tgt),d=[q[0]-p[0],q[1]-p[1],q[2]-p[2]],t=[];
  if(Math.abs(d[0])>4)t.push(d[0]>0?'daha açık':'daha koyu');if(Math.abs(d[2])>6)t.push(d[2]>0?'daha sarı':'daha mavi');if(Math.abs(d[1])>6)t.push(d[1]>0?'daha kırmızı':'daha yeşil');
  return t.length?'Hedef: '+t.slice(0,2).join(', '):'Çok yakın';};
const rnPot=(c,lab,n)=>`<span class="rnpot" style="--c:${c}"><i></i><b>${esc(lab)}</b>${n!=null?`<small>${n}</small>`:''}</span>`;
R.mix=function(s){const id=++RNSID,tgt=rnMix(s.rec),tol=s.tol||8,pal=s.pal||['Y','R','B','W','K'];let rec={},hist=[],won=false,tries=0;s._ans=s.rec;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}
    <div class="rnsw"><div><div class="rnc" style="background:${rnHex(tgt)}"></div><small>Hedef</small></div><div><div class="rnc" id="rnme"></div><small>Senin karışımın</small></div></div>
    <p class="rntip" id="rntip">Kaplardan boya ekle: her dokunuş bir ölçü.</p>
    <div class="rnpal">${pal.map(k=>`<button class="rnadd" data-k="${k}">${rnPot(rnHex(RNP[k][1]),RNP[k][0])}<small id="rnn${k}">0</small></button>`).join('')}</div>
    <div class="rkx"><button class="btn ghost" id="rnu">↶ Geri al</button><button class="btn ghost" id="rnz">Boşalt</button><button class="btn ghost" id="rnok">Bu oldu</button></div>`;
  const draw=()=>{const m=rnMix(rec);$('rnme').style.background=m?rnHex(m):'repeating-linear-gradient(45deg,var(--line) 0 6px,transparent 6px 12px)';pal.forEach(k=>$('rnn'+k).textContent=rec[k]||0);
    $('rntip').textContent=m?rnTip(m,tgt):'Kaplardan boya ekle: her dokunuş bir ölçü.';};
  stage.querySelectorAll('.rnadd').forEach(b=>b.onclick=()=>{if(won||RNSID!==id)return;const k=b.dataset.k;rec[k]=(rec[k]||0)+1;hist.push(k);if(SOUND&&A())tok();draw();});
  $('rnu').onclick=()=>{if(won||!hist.length)return;const k=hist.pop();rec[k]--;draw();};
  $('rnz').onclick=()=>{if(won)return;rec={};hist=[];draw();};
  $('rnok').onclick=()=>{if(won)return;const m=rnMix(rec);if(!m)return;tries++;const de=rnDE(m,tgt);
    if(de<=tol){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();
      const r=Object.entries(s.rec).map(([k,w])=>`${w} ${RNP[k][0].toLowerCase()}`).join(' + ');
      bar({fb:{ok:true,t:tries===1?cheer():'Oldu',x:fmt(`Bir tarif: ${r}. `+(s.ex||''))},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:'Henüz değil',x:rnTip(m,tgt)+'.'},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Karıştırmaya devam',on:()=>bar({main:{l:'Rengi tuttur',dis:true,on:()=>{}}})}});}};
  s._set=r=>{rec={...r};draw();};
  draw();bar({main:{l:'Rengi tuttur',dis:true,on:()=>{}}});};

R.rgb=function(s){const id=++RNSID,tgt=rn8(s.c),tol=s.tol||10;let v=[0,0,0],tries=0,won=false;s._ans=s.c;
  const nm=['Kırmızı','Yeşil','Mavi'],cc=['#d42020','#1a8a2a','#2a4bdf'];
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}
    <div class="rnlit"><svg viewBox="0 0 200 150"><rect width="200" height="150" fill="#000"/><g style="mix-blend-mode:screen" id="rnlg">${[[78,60],[122,60],[100,98]].map((p,i)=>`<circle cx="${p[0]}" cy="${p[1]}" r="44" id="rnlc${i}" style="mix-blend-mode:screen"/>`).join('')}</g></svg>
    <div class="rnsw rnsw2"><div><div class="rnc" style="background:${rnHex(tgt)}"></div><small>Hedef</small></div><div><div class="rnc" id="rnme"></div><small>Senin ışığın</small></div></div></div>
    ${[0,1,2].map(i=>`<div class="rnrow"><label for="rnl${i}" style="color:${cc[i]}">${nm[i]} ışık</label><input type="range" id="rnl${i}" min="0" max="255" step="5" value="0"><output id="rnl${i}v">0</output></div>`).join('')}
    <p class="rntip" id="rntip"></p>`;
  const draw=()=>{const lin=rn8(v);[0,1,2].forEach(i=>{const c=[0,0,0];c[i]=v[i];$('rnlc'+i).setAttribute('fill',`rgb(${c.join(',')})`);$('rnl'+i+'v').textContent=Math.round(v[i]/2.55)+'%';});
    $('rnme').style.background=rnHex(lin);const ch=[0,1,2].filter(i=>Math.abs(v[i]-s.c[i])>30).map(i=>`${nm[i].toLowerCase()} ışık ${v[i]<s.c[i]?'az':'fazla'}`);$('rntip').textContent=tries&&ch.length?'İpucu: '+ch.join(', ')+'.':'';};
  [0,1,2].forEach(i=>$('rnl'+i).oninput=e=>{if(RNSID!==id)return;v[i]=+e.target.value;draw();});
  const chk=()=>{if(won)return;tries++;const de=rnDE(rn8(v),tgt);
    if(de<=tol){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t:tries===1?cheer():'Oldu',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;buzz();draw();bar({fb:{ok:false,t:'Henüz değil',x:$('rntip').textContent||'Biraz daha ayarla.'},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Ayarlamaya devam',on:()=>bar({main:{l:'Bu oldu',on:chk}})}});}};
  s._set=t=>{v=[...t];[0,1,2].forEach(i=>$('rnl'+i).value=v[i]);draw();};
  draw();bar({main:{l:'Bu oldu',on:chk}});};

R.contrast=function(s){const id=++RNSID,bg=rnHexIn(s.bg),min=s.min||4.5;let L=s.L0!=null?s.L0:50,tries=0,won=false;
  for(let l=0;l<=100;l+=2){if(rnCR(rnHsl(s.hue||0,s.sat||0,l),bg)>=min+0.3){s._ans=l;if(rnLum(bg)<0.18)continue;break;}}
  if(rnLum(bg)<0.18){for(let l=100;l>=0;l-=2)if(rnCR(rnHsl(s.hue||0,s.sat||0,l),bg)>=min+0.3){s._ans=l;break;}}
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}
    <div class="rnsign" id="rnsg" style="background:${s.bg}"><b>${esc(s.txt||'Otobüs 7 dakika sonra')}</b><small>${esc(s.sub||'Peron 3 · aktarma için alt geçidi kullanın')}</small></div>
    <div class="rncr"><span>Kontrast</span><b id="rncv"></b><span id="rncs"></span></div>
    <div class="rnrow"><label for="rnct">Yazı rengi: koyu ← → açık</label><input type="range" id="rnct" min="0" max="100" step="2" value="${L}"><output id="rnctv"></output></div>`;
  const tc=()=>rnHsl(s.hue||0,s.sat||0,L);
  const draw=()=>{const c=tc(),r=rnCR(c,bg);$('rnsg').style.color=rnHex(c);$('rncv').textContent=r.toFixed(1).replace('.',',')+' : 1';$('rnctv').textContent='%'+L;
    const st=$('rncs');st.textContent=r>=7?'çok iyi':r>=4.5?'okunur':r>=3?'sadece büyük yazı':'okunmaz';st.className=r>=min?'rngood':'rnbad';};
  $('rnct').oninput=e=>{if(RNSID!==id)return;L=+e.target.value;draw();};
  const chk=()=>{if(won)return;tries++;const r=rnCR(tc(),bg);
    if(r>=min){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(tries===1);upd();bar({fb:{ok:true,t:`Kontrast ${r.toFixed(1).replace('.',',')} : 1`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;buzz();bar({fb:{ok:false,t:`${r.toFixed(1).replace('.',',')} : 1 yetmez`,x:`Küçük yazı için en az ${String(min).replace('.',',')} : 1 gerekir. Yazıyı arka plandan daha çok ayır.`},main:{l:'Ayarlamaya devam',on:()=>bar({main:{l:'Bu okunur',on:chk}})}});}};
  s._set=l=>{L=l;$('rnct').value=l;draw();};
  draw();bar({main:{l:'Bu okunur',on:chk}});};

const RNWH=['Sarı','Sarı-turuncu','Turuncu','Kırmızı-turuncu','Kırmızı','Kırmızı-mor','Mor','Mavi-mor','Mavi','Mavi-yeşil','Yeşil','Sarı-yeşil'];
const RNWC=['#f7d417','#f9a81b','#f47d20','#ee4d23','#e1251b','#b5207a','#6f2a8f','#3b3b98','#1f5fae','#118b8a','#2aa23a','#93c01f'];
R.wheel=function(s){const id=++RNSID,b=s.base,want=s.ask==='comp'?[(b+6)%12]:s.ask==='analog'?[(b+1)%12,(b+11)%12]:[(b+4)%12,(b+8)%12];s._ans=want;let sel=[],tries=0;
  const seg=i=>{const a0=(i*30-105)*Math.PI/180,a1=((i+1)*30-105)*Math.PI/180,R1=92,R0=48,p=(r,a)=>`${(100+r*Math.cos(a)).toFixed(1)},${(100+r*Math.sin(a)).toFixed(1)}`;
    return `<path class="rnseg ${i===b?'base':''}" data-i="${i}" fill="${RNWC[i]}" d="M${p(R0,a0)} L${p(R1,a0)} A${R1} ${R1} 0 0 1 ${p(R1,a1)} L${p(R0,a1)} A${R0} ${R0} 0 0 0 ${p(R0,a0)}Z"/>`;};
  const lab={comp:'tamamlayıcısına (tam karşısındaki renk)',analog:'iki komşusuna',triad:'üçlü uyumdaki iki rengine (eşit aralıklı üç renk)'}[s.ask];
  stage.innerHTML=`<h2>${esc(s.q||'Renk çarkı')}</h2><p class="lead">${fmt(s.b||`**${RNWH[b]}** rengin ${lab} dokun.`)}</p>
    <svg viewBox="0 0 200 200" class="rnwh">${RNWH.map((_,i)=>seg(i)).join('')}<circle cx="100" cy="100" r="40" fill="${RNWC[b]}"/><text x="100" y="104" class="rnwt">${esc(RNWH[b])}</text></svg><p class="hfcue" id="rnwm"></p>`;
  stage.querySelectorAll('.rnseg').forEach(p=>p.onclick=()=>{if(RNSID!==id)return;const i=+p.dataset.i;if(i===b||sel.includes(i))return;sel.push(i);p.classList.add('pick');
    if(sel.length<want.length){$('rnwm').textContent=RNWH[i]+' seçildi.';return;}
    tries++;const ok=sel.every(x=>want.includes(x));
    if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(tries===1);upd();$('rnwm').textContent=sel.map(x=>RNWH[x]).join(' ve ');stage.querySelectorAll('.rnseg').forEach(q=>q.onclick=null);
      bar({fb:{ok:true,t:tries===1?cheer():'Tamam',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;buzz();$('rnwm').textContent=`Doğrusu: ${want.map(x=>RNWH[x]).join(' ve ')}. Bir daha dene.`;
      stage.querySelectorAll('.rnseg.pick').forEach(q=>q.classList.remove('pick'));sel=[];want.forEach(x=>stage.querySelector(`.rnseg[data-i="${x}"]`).classList.add('hint'));}});
  bar({main:{l:'Çarka dokun',dis:true,on:()=>{}}});};

function rnK(k){const t=k/100;let r,g,b;if(t<=66){r=255;g=99.47*Math.log(t)-161.12;b=t<=19?0:138.52*Math.log(t-10)-305.04;}else{r=329.7*Math.pow(t-60,-0.1332);g=288.12*Math.pow(t-60,-0.0755);b=255;}
  return [r,g,b].map(v=>Math.round(Math.max(0,Math.min(255,v))));}
R.kelvin=function(s){const id=++RNSID;let k=s.k0||6500,tries=0;s._ans=Math.round((s.lo+s.hi)/200)*100;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}
    <svg viewBox="0 0 300 170" class="rnroom"><defs><radialGradient id="rnrg${id}" cx="50%" cy="20%" r="90%"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".55" stop-color="#000" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".8"/></radialGradient></defs>
      <rect width="300" height="170" id="rnwall" fill="#ddd"/><rect width="300" height="170" fill="url(#rnrg${id})"/><rect y="128" width="300" height="42" fill="#000" opacity=".25"/>
      <line x1="150" y1="0" x2="150" y2="22" stroke="#222" stroke-width="2"/><path d="M134 22 h32 l-6 12 h-20z" fill="#333"/><circle cx="150" cy="38" r="6" id="rnbulb"/>
      ${s.scene==='work'?'<rect x="90" y="108" width="120" height="8" fill="#5a4636"/><rect x="128" y="88" width="44" height="22" rx="2" fill="#2b2b33"/>':s.scene==='bath'?'<rect x="110" y="60" width="80" height="56" rx="6" fill="#cfd7dd" opacity=".6"/><rect x="120" y="116" width="60" height="18" fill="#e8e8e8" opacity=".7"/>':'<rect x="70" y="104" width="160" height="26" rx="6" fill="#7a5a48"/><rect x="74" y="92" width="44" height="14" rx="6" fill="#e9e1d6"/>'}
    </svg>
    <div class="rnrow"><label for="rnk">Ampulün rengi: sıcak ← → soğuk</label><input type="range" id="rnk" min="2200" max="6500" step="100" value="${k}"><output id="rnkv"></output></div>`;
  const draw=()=>{const c=`rgb(${rnK(k).join(',')})`;$('rnwall').setAttribute('fill',c);$('rnbulb').setAttribute('fill',c);$('rnkv').textContent=fmtN(k)+' K';};
  $('rnk').oninput=e=>{if(RNSID!==id)return;k=+e.target.value;draw();};
  const chk=()=>{tries++;const ok=k>=s.lo&&k<=s.hi;
    if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(tries===1);upd();bar({fb:{ok:true,t:`${fmtN(k)} K uygun`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;buzz();bar({fb:{ok:false,t:k<s.lo?'Fazla sarı':'Fazla beyaz-mavi',x:fmt(s.why||'')},main:{l:'Tekrar ayarla',on:()=>bar({main:{l:'Bunu seçiyorum',on:chk}})}});}};
  s._set=v=>{k=v;$('rnk').value=v;draw();};
  draw();bar({main:{l:'Bunu seçiyorum',on:chk}});};

HERO.color={html:()=>`<div class="hrn"><span style="background:${rnHex(RNP.Y[1])}"></span><b>+</b><span style="background:${rnHex(RNP.B[1])}"></span><b>=</b><span style="background:${rnHex(rnMix({Y:1,B:1}))}"></span></div>`,bind:()=>{}};
