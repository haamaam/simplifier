/* ── Hydroponics (topraksız tarım) ─────────────────────────────────────────
     hydro  a deep-water tank with s.st.n lettuce plants on a raft. Live meters: pH, EC (mS/cm),
            water °C, level, day, plant grams. Actions: A/B nutrient (ml), pH down/up (ml), top up
            water, fresh reservoir, air pump, cooling, light hours. Model in HYCORE: growth limited
            by the worst of pH/EC availability, light, root oxygen (pump, warm water → rot), water
            temperature; plants drink water faster than salts so EC creeps up; pH drifts up daily.
            s.mode 'mix': prepare the solution; pass when hyGoal(state, s.goal) is ''.
            s.mode 'run': s.days days in steps of s.step (3); s.ev {day:{T:..}} events with s.evt
            text; goal checked at the end (g grams, rot max, ok: no symptoms).
            s.hide: meters hidden until the learner taps Ölç. s.allow limits the action buttons.
     bot: s._auto() plays hyAuto every step.                                              */
/*HYCORE*/
const HYTAP={ec:0.3,ph:7.4};
function hyNew(o){return Object.assign({d:0,V:20,Vmax:20,ec:HYTAP.ec,ph:HYTAP.ph,T:20,Tb:20,air:true,cool:false,light:16,B:3,n:4,rot:0,age:0,a:0,b:0,hist:[]},o||{});}
function hyPhF(p){return p>=5.5&&p<=6.5?1:Math.max(0.15,1-(p<5.5?5.5-p:p-6.5)*0.8);}
function hyEcF(e){return e<0.8?Math.max(0.1,e/0.8):e<=1.8?1:Math.max(0.15,1-(e-1.8)*0.7);}
function hyLiF(h){return h<6?0.25:h<=16?0.25+0.75*(h-6)/10:h<=18?1:0.9;}
function hyO2(s){const T=s.cool?s.T-4:s.T;return(s.air?1:0.55)-Math.max(0,T-22)*0.07;}
function hyTempF(s){const T=s.cool?s.T-4:s.T;return T<16?0.75:T<=23?1:Math.max(0.5,1-(T-23)*0.08);}
function hyF(s){const lvl=s.V/s.Vmax,ab=(s.a+s.b)>0?Math.min(s.a,s.b)/Math.max(s.a,s.b):1;
  const nut=Math.min(hyPhF(s.ph),hyEcF(s.ec))*(s.age>14?0.85:1)*(ab<0.7?0.6:1);
  return{ph:hyPhF(s.ph),ec:hyEcF(s.ec),nut,li:hyLiF(s.light),root:Math.max(0,1-s.rot*1.4)*(lvl<0.35?0.3:1),temp:hyTempF(s),ab,lvl};}
function hyDay(s){const f=hyF(s),g=f.nut*f.li*f.root*f.temp,K=260;
  s.B+=0.2*g*s.B*(1-s.B/K);
  const o2=hyO2(s);if(o2<0.6)s.rot=Math.min(1,s.rot+(0.6-o2)*0.25);else s.rot=Math.max(0,s.rot-0.03);
  if(s.V/s.Vmax<0.35)s.rot=Math.min(1,s.rot+0.05);
  const w=Math.min(s.V,s.n*0.0013*s.B*(0.5+s.light/32)*(s.T/20));const salt=s.ec*s.V-w*s.ec*0.55;
  s.V=Math.max(0,s.V-w);s.ec=s.V>0.5?Math.max(0.05,salt/s.V):s.ec;
  s.ph=Math.min(8.2,s.ph+0.04+0.07*Math.min(1.5,s.B/120));s.age++;s.d++;s.g=g;return s;}
function hySym(s){const f=hyF(s),out=[];
  if(s.rot>0.25)out.push(['rot','Kökler kahverengi, elinde kayıyor, kötü kokuyor.']);
  if(f.lvl<0.35)out.push(['dry','Kök uçları suya değmiyor, yapraklar pörsük.']);
  if(s.ph>6.8)out.push(['phhi','En üstteki yeni yapraklar sararıyor ama damarları yeşil.']);
  if(s.ph<5.0)out.push(['phlo','Kök uçları kısa ve koyu, yaprak kenarlarında lekeler var.']);
  if(s.ec>2.3)out.push(['echi','Yaprak uçları kahverengi ve kuru, bitki solgun.']);
  if(s.ec<0.55)out.push(['eclo','Bütün bitki soluk; önce yaşlı alt yapraklar sararıyor.']);
  if(f.li<0.6)out.push(['dark','Gövde ince uzun, yapraklar seyrek.']);
  if(f.temp<0.8&&s.rot<=0.25)out.push(['hot','Bitki öğlenleri pörsüyor, akşam toparlanıyor.']);
  if(f.ab<0.7)out.push(['ab','Yeni yapraklar buruşuk ve lekeli çıkıyor.']);
  return out;}
function hyAct(s,a,v){v=v??1;
  if(a==='A'||a==='B'){if(s.V<1)return s;const k=a==='A'?'a':'b';s[k]+=v;s.ec+=0.3*v/Math.max(1,s.V);s.ph=Math.max(5,s.ph-0.06*v/Math.max(1,s.V));}
  else if(a==='dn')s.ph=Math.max(2.5,s.ph-6*v/Math.max(1,s.V));
  else if(a==='up')s.ph=Math.min(9,s.ph+6*v/Math.max(1,s.V));
  else if(a==='w'){const add=Math.min(v,s.Vmax-s.V);if(add>0){s.ec=(s.ec*s.V+HYTAP.ec*add)/(s.V+add);s.ph=(s.ph*s.V+HYTAP.ph*add)/(s.V+add);s.V+=add;}}
  else if(a==='fresh'){s.V=s.Vmax;s.ec=HYTAP.ec;s.ph=HYTAP.ph;s.age=0;s.a=0;s.b=0;}
  else if(a==='air')s.air=!s.air;else if(a==='cool')s.cool=!s.cool;else if(a==='light')s.light=v;
  return s;}
/* a sensible grower: used by validate and the bot */
function hyAuto(s,ecT){ecT=ecT||1.3;if(!s.air)hyAct(s,'air');if((s.cool?s.T-4:s.T)>23&&!s.cool)hyAct(s,'cool');if(s.light<14)hyAct(s,'light',16);
  if(s.age>=14||s.ec>ecT+0.3||s.rot>0.25||Math.abs(s.a-s.b)>2)hyAct(s,'fresh');
  if(s.V<s.Vmax)hyAct(s,'w',s.Vmax-s.V);
  let g=0;while(s.ec<ecT-0.1&&g++<200){hyAct(s,'A',1);hyAct(s,'B',1);}
  g=0;while(s.ph>6.1&&g++<60)hyAct(s,'dn',0.5);g=0;while(s.ph<5.6&&g++<60)hyAct(s,'up',0.5);return s;}
function hyRun(s0,days,ev,pol){const s=hyNew(JSON.parse(JSON.stringify(s0)));const E=ev||{};for(let d=0;d<days;d++){if(E[s.d])Object.assign(s,E[s.d]);if(pol&&d%3===0)pol(s);hyDay(s);}return s;}
function hyGoal(s,G){const sy=hySym(s);if(G.v&&s.V/s.Vmax<G.v)return'v';if(G.ec&&!(s.ec>=G.ec[0]&&s.ec<=G.ec[1]))return'ec';if(G.ph&&!(s.ph>=G.ph[0]&&s.ph<=G.ph[1]))return'ph';
  if(G.ab&&(s.a+s.b===0||Math.min(s.a,s.b)/Math.max(s.a,s.b)<0.85))return'ab';if(G.g&&s.B<G.g)return'g';if(G.rot!=null&&s.rot>G.rot)return'rot';if(G.ok&&sy.length)return'sym:'+sy[0][0];return'';}
/*HYCORE-END*/
let HYSID=0;
const hyN=(x,d)=>String(Math.round(x*10**d)/10**d).replace('.',',');
function hySvg(s){const sy=new Set(hySym(s).map(x=>x[0])),lv=s.V/s.Vmax,wy=150-lv*95,r=Math.min(30,5+Math.sqrt(s.B)*1.65),rl=Math.min(70,10+Math.sqrt(s.B)*4);
  const leaf=sy.has('phhi')?'#b9c63a':sy.has('eclo')?'#a9c96a':sy.has('dark')?'#7fb069':'#3f9e3a',tip=sy.has('echi'),root=s.rot>0.25?'#8a5a2b':s.rot>0.1?'#c9b07a':'#f4f1e6';
  const xs=[52,104,156,208].slice(0,s.n),lo=Math.max(0,(hyLiF(s.light)-0.25)/0.75);
  let g=`<rect x="20" y="8" width="220" height="10" rx="4" class="hylamp"/>${[40,80,120,160,200,240].slice(0,5).map(x=>`<path d="M${x+10} 18 l-10 40 h20z" class="hyray" style="opacity:${0.05+lo*0.25}"/>`).join('')}`;
  g+=`<rect x="14" y="54" width="232" height="104" rx="6" class="hytank"/><rect x="16" y="${wy}" width="228" height="${156-wy}" class="hywater"/>`;
  if(s.air)g+=[...Array(7)].map((_,i)=>`<circle cx="${30+i*32}" cy="${wy+12+(i*23)%(150-wy>20?150-wy-14:6)}" r="2.5" class="hybub"/>`).join('');
  g+=`<rect x="18" y="56" width="224" height="9" rx="3" class="hyraft"/>`;
  xs.forEach(x=>{g+=`<path d="M${x} 65 ${[...Array(5)].map((_,k)=>`M${x-6+k*3} 65 q${(k-2)*4} ${rl/2} ${(k-2)*6} ${rl}`).join(' ')}" class="hyroot" style="stroke:${root}"/>`;
    const sw=s.light<10?1.6:1;g+=`<g transform="translate(${x} 56)">${s.light<10?`<rect x="-2" y="${-r*0.9}" width="4" height="${r*0.9}" class="hystem"/>`:''}${[0,72,144,216,288].map(a=>`<ellipse cx="${Math.cos(a*Math.PI/180)*r*0.45}" cy="${-r*0.55*sw-Math.sin(a*Math.PI/180)*r*0.25}" rx="${r*0.55}" ry="${r*0.42}" fill="${leaf}" stroke="${tip?'#7a4b1d':'#2c6b28'}" stroke-width="${tip?2.5:1}"/>`).join('')}<circle cx="0" cy="${-r*0.6*sw}" r="${r*0.3}" fill="${leaf}" style="filter:brightness(1.15)"/></g>`;});
  if(s.cool)g+=`<text x="232" y="148" class="hyico">❄</text>`;
  return`<svg viewBox="0 0 260 162" class="hysvg">${g}</svg>`;}
R.hydro=function(s){const id=++HYSID,mode=s.mode||'run',step=s.step||3,G=s.goal||{},AL=s.allow||['A','B','dn','up','w','fresh','air','cool','light'];
  let st,tries=0,won=false,seen,log;
  const reset=()=>{st=hyNew(JSON.parse(JSON.stringify(s.st||{})));seen={};log=s.start||'';};reset();
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="hybox"><div id="hyv"></div><div class="hymet" id="hym"></div></div><p class="hylog" id="hylog"></p><div class="hysym" id="hysym"></div><div class="hyctl" id="hyc"></div>`;
  const met=(k,l,v,u,bad)=>!s.hide||seen[k]?`<div class="hym1${bad?' bad':''}"><small>${l}</small><b>${v}</b><i>${u}</i></div>`:`<button class="hym1 hyms" data-m="${k}"><small>${l}</small><b>Ölç</b><i>&nbsp;</i></button>`;
  const btn=(a,l,v)=>AL.includes(a)?`<button class="hyb" data-a="${a}" data-v="${v??''}">${l}</button>`:'';
  const draw=()=>{$('hyv').innerHTML=hySvg(st);const f=hyF(st),T=st.cool?st.T-4:st.T;
    $('hym').innerHTML=met('ph','pH',st.V<1?'–':hyN(st.ph,1),'',st.V>=1&&(st.ph<(G.ph?G.ph[0]:5.5)||st.ph>(G.ph?G.ph[1]:6.5)))+met('ec','EC',st.V<1?'–':hyN(st.ec,2),'mS/cm',st.V>=1&&(st.ec<(G.ec?G.ec[0]:0.8)||st.ec>(G.ec?G.ec[1]:1.8)))+met('t','Su',hyN(T,0),'°C',T>23)+met('v','Seviye',Math.round(st.V/st.Vmax*100),'%',f.lvl<0.5)+
      (mode==='run'?`<div class="hym1"><small>Gün</small><b>${st.d}</b><i>/ ${s.days}</i></div><div class="hym1"><small>Bitki</small><b>${Math.round(st.B)}</b><i>g</i></div>`:`<div class="hym1"><small>A / B</small><b>${hyN(st.a,0)} / ${hyN(st.b,0)}</b><i>ml</i></div>`);
    $('hym').querySelectorAll('.hyms').forEach(b=>b.onclick=()=>{seen[b.dataset.m]=1;if(SOUND&&A())tok();draw();});
    const sy=hySym(st);$('hysym').innerHTML=mode==='run'&&sy.length?`<b>Gözlem</b>${sy.map(x=>`<span>${esc(x[1])}</span>`).join('')}`:'';
    $('hylog').textContent=log;
    $('hyc').innerHTML=btn('A','A +5 ml',5)+btn('B','B +5 ml',5)+btn('A','A +1 ml',1)+btn('B','B +1 ml',1)+btn('dn','pH − 1 ml',1)+btn('up','pH + 1 ml',1)+btn('w',mode==='mix'?'Su ekle 4 L':'Su ekle 2 L',mode==='mix'?4:2)+btn('fresh','Suyu tazele')+
      (AL.includes('air')?`<button class="hyb tog${st.air?' on':''}" data-a="air">Hava pompası: ${st.air?'açık':'kapalı'}</button>`:'')+(AL.includes('cool')?`<button class="hyb tog${st.cool?' on':''}" data-a="cool">Gölge + buz şişesi: ${st.cool?'var':'yok'}</button>`:'')+
      (AL.includes('light')?`<div class="rnrow hylt"><label for="hyl">Işık</label><input type="range" id="hyl" min="6" max="20" step="1" value="${st.light}"><output>${st.light} saat/gün</output></div>`:'');
    $('hyc').querySelectorAll('.hyb').forEach(b=>b.onclick=()=>{if(won||HYSID!==id)return;const a=b.dataset.a,v=b.dataset.v?+b.dataset.v:undefined;act(a,v);});
    const l=$('hyl');if(l)l.oninput=()=>{st.light=+l.value;l.nextElementSibling.textContent=st.light+' saat/gün';$('hyv').innerHTML=hySvg(st);};};
  const NAME={A:'A besini',B:'B besini',dn:'pH düşürücü',up:'pH yükseltici',w:'Su',fresh:'',air:'',cool:''};
  const act=(a,v)=>{const p={ph:st.ph,ec:st.ec};if(st.V<1&&a!=='w'&&a!=='fresh'){log='Tank boş. Önce su: koyu şişeler susuz kapta birleşip çöker.';buzz();draw();return;}if(a==='w'&&st.V>=st.Vmax){log='Tank dolu.';draw();return;}hyAct(st,a,v);if(SOUND&&A())tok();
    log=a==='fresh'?'Tank boşaltıldı, temiz musluk suyuyla dolduruldu: besin yok, pH 7,4.':a==='air'?(st.air?'Hava taşı köpürüyor.':'Pompa kapandı: su durgun.'):a==='cool'?(st.cool?'Tank gölgede, içinde donmuş su şişesi: su ~4 °C serin.':'Soğutma kaldırıldı.'):
      `${NAME[a]} ${v} ${a==='w'?'L':'ml'}: pH ${hyN(p.ph,1)} → ${hyN(st.ph,1)}, EC ${hyN(p.ec,2)} → ${hyN(st.ec,2)}`;draw();};
  const fail=(why)=>{if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:why[0],x:why[1]},alt:tries>=2?{l:'Şimdilik geç',on:pass}:null,main:mode==='mix'?{l:'Düzelt',on:()=>start()}:{l:'Baştan dene',on:()=>{reset();draw();start();}}});};
  const WHY={v:['Tank dolmadı','Bitkinin kökü suya yetişmeli. Suyu tamamla; unutma, su ekledikçe çorba seyrelir.'],ec:['EC hedefte değil',`Hedef ${hyN(G.ec?.[0]||0,1)}–${hyN(G.ec?.[1]||0,1)} mS/cm. Az ise A ve B’yi eşit ekle; çoksa su ekle.`],ph:['pH hedefte değil','Musluk suyu baziktir, besin onu yalnız biraz indirir; gerisi pH düşürücünün işi. 20 litrede 1 ml, pH’ı 0,3 kadar indirir. Fazla kaçırırsan yükselticiyle geri al.'],ab:['A ve B eşit değil','İki şişe birlikte bir besin takımı: hep eşit miktarda, ayrı ayrı suya katılır.'],
    g:['Hasat zayıf',''],rot:['Kökler çürüdü','Durgun ve ılık su oksijensiz kalır. Hava pompası ve serin su kökü korur.']};
  const judge=()=>{tries++;const r=hyGoal(st,G);
    if(!r){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t:mode==='run'?`${Math.round(st.B)} g marul, kökler ${st.rot<0.1?'bembeyaz':'sağlam'}${(st.cool?st.T-4:st.T)>23?'; su hâlâ ılık, 22 °C altı daha güvenli':''}`:`EC ${hyN(st.ec,2)}, pH ${hyN(st.ph,1)}: çözelti hazır`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    const sy=hySym(st);fail(r.startsWith('sym:')?['Bitki hâlâ sorunlu',sy[0][1]+' '+(s.why||'')]:r==='g'?['Hasat zayıf',`Bitki ${Math.round(st.B)} g, hedef ${G.g} g. `+(sy.length?sy.map(x=>x[1]).join(' '):'Ölçümleri sık kontrol et: pH yükselir, su azaldıkça EC artar.')]:WHY[r]);};
  const adv=()=>{if(won||HYSID!==id)return;let msg='';for(let i=0;i<step&&st.d<s.days;i++){const e=s.ev&&s.ev[st.d];if(e)Object.assign(st,e);if(s.evt&&s.evt[st.d])msg=s.evt[st.d];hyDay(st);}
    log=msg;if(s.hide)seen={};draw();if(st.d>=s.days)judge();};
  const start=()=>bar(mode==='mix'?{main:{l:'Çözelti hazır',on:judge}}:{main:{l:`${step} gün ilerle`,on:adv},alt:{l:'Şimdilik geç',on:pass}});
  s._auto=()=>{if(mode==='mix'){hyAuto(st,G.ec?(G.ec[0]+G.ec[1])/2:1.3);draw();judge();return;}while(!won&&st.d<s.days){hyAuto(st,s.ecT);adv();}};
  draw();start();};
HERO.hydro={html:()=>`<div class="hhy">${hySvg(Object.assign(hyNew(),{B:120}))}</div>`,bind:()=>{}};
/* hidro: a tank cut open. su 0..1 level, hava 1 bubbles, b plant size 0.3..1.4, kc root colour, yc leaf colour, tip 1 burnt tips, uzun 1 leggy, kapak 0 no lid */
ACT.hidro=(x,a)=>{const w=190,h=110,su=a.su??0.85,b=a.b??1,K=a.T||0,yc=a.yc||'#3f9e3a';aR(x,-w/2,-h,w,h,8,'#dfe6ea');const wy=-h*su+4;aR(x,-w/2+6,wy,w-12,-wy-6,4,a.suc||'#9fd0ea');if(a.hava)for(let i=0;i<12;i++){const u=(K*0.35+i/12)%1;aE(x,'rgba(255,255,255,.85)',-w/2+20+(i*37)%(w-40),-8+u*(wy+10),2+i%3);}if(a.hava)aR(x,-34,-12,68,7,3,'#5b656c');
  if(a.kapak!==0)aR(x,-w/2-6,-h-9,w+12,12,4,'#f3f1ea');for(let i=-3;i<=3;i++){x.strokeStyle=a.kc||'#f6f2e2';x.lineWidth=3.4;x.lineCap='round';x.beginPath();x.moveTo(i*3,-h+4);x.bezierCurveTo(i*9,-h+30*b,i*4+Math.sin(K*1.3+i)*3,-h+50*b,i*10+Math.sin(K*1.1+i)*4,-h+(66+Math.abs(i%2)*12)*Math.min(1.15,b));x.stroke();}
  const s=b,uz=a.uzun?26:0;if(uz)aR(x,-3,-h-9-uz-8,6,uz+10,3,'#9cc47a');for(const [g,l] of [[-78,46],[78,46],[-48,54],[48,54],[-18,52],[18,52],[0,44]]){x.save();x.translate(0,-h-6-uz);x.rotate(g*Math.PI/180);x.scale(s*(uz?0.75:1),s*(uz?0.8:1));aE(x,yc,0,-l*0.6,uz?8:14,l*0.55);aL(x,'rgba(255,255,255,.35)',2,[[0,-6],[0,-l]]);if(a.tip)aE(x,'#7a4a22',0,-l*1.08,7,5);x.restore();}if(a.t)aT(x,a.t,0,24,15);};
/* yaprak: one leaf close up. tur saglam | damar (yellow between green veins) | soluk (all pale) | uc (burnt edge) */
ACT.yaprak=(x,a)=>{const k=a.tur||'saglam',c=k==='damar'?'#d9d84a':k==='soluk'?'#c9d58a':'#4aa043',v=k==='damar'?'#3f8a35':k==='soluk'?'#b3c072':'#357a30';x.fillStyle=c;x.beginPath();x.moveTo(0,52);x.bezierCurveTo(-52,30,-46,-40,0,-58);x.bezierCurveTo(46,-40,52,30,0,52);x.fill();if(k==='uc'){x.save();x.clip();aE(x,'#7a4a22',0,-62,44,26);aE(x,'#7a4a22',-46,0,12,40);aE(x,'#7a4a22',46,0,12,40);x.restore();}aL(x,v,5,[[0,70],[0,-46]]);for(const y of [-24,-4,16,34])for(const s of [-1,1])aL(x,v,3,[[0,y+8],[s*(28-Math.abs(y)*0.25),y-10]]);if(a.t)aT(x,a.t,0,92,a.z1||15);};
