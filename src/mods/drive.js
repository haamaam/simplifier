/* ── driving ───────────────────────────────────────────────────────────────
     park   top-down car (bicycle model: rear axle, wheelbase, steering lock); steer with a
            slider, hold İleri/Geri; level from DLV; done when the whole body sits in the slot,
            straight; touching a car or the curb is a crash. s._run(seq) replays [steer,dir,sec]
     brake  mode react: measure the user's reaction time (3 tries)
            mode speed: pick a speed, the car brakes for an obstacle at s.dist m on s.road;
            pass when it stops in time and the speed is at least s.atLeast
     yield  intersection drawing; tap the cars in the order they may go (s.sol ids)          */
const DCAR={L:2.6,rear:0.9,front:3.4,w:0.9,maxSt:0.6,v:1.4};
const DLV={
 isinma:{W:26,H:12,start:{x:2,y:5.4,a:0},obs:[[2,7.4,6.4,9.4],[21.6,7.4,26,9.4]],curb:9.6,slot:[13,0.3,23,3.3],aTol:0.12},
 paralel:{W:26,H:12,start:{x:15.5,y:5.4,a:0},obs:[[2,7.4,7.6,9.4],[15.4,7.4,21,9.4]],curb:9.6,slot:[7.6,7.4,15.4,9.6],aTol:0.12},
 dik:{W:24,H:14,start:{x:6,y:4.6,a:0},obs:[[7.8,8.6,10,14],[13,8.6,15.2,14]],curb:14,slot:[10.2,8.7,12.8,14],aTol:0.12,wantA:-Math.PI/2,bays:1}
};
function dCorners(c){const ca=Math.cos(c.a),sa=Math.sin(c.a);return [[-DCAR.rear,-DCAR.w],[DCAR.front,-DCAR.w],[DCAR.front,DCAR.w],[-DCAR.rear,DCAR.w]].map(([u,v])=>[c.x+u*ca-v*sa,c.y+u*sa+v*ca]);}
function dInPoly(p,P){let s=0;for(let i=0;i<4;i++){const a=P[i],b=P[(i+1)%4];s+=((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))>0?1:-1;}return Math.abs(s)===4;}
function dHits(c,lv){const P=dCorners(c);for(let i=0;i<4;i++){const a=P[i],b=P[(i+1)%4];for(let k=0;k<6;k++){const x=a[0]+(b[0]-a[0])*k/6,y=a[1]+(b[1]-a[1])*k/6;
    if(y>lv.curb||x<0||x>lv.W||y<0)return true;for(const r of lv.obs)if(x>r[0]&&x<r[2]&&y>r[1]&&y<r[3])return true;}}
  for(const r of lv.obs)for(const q of [[r[0],r[1]],[r[2],r[1]],[r[0],r[3]],[r[2],r[3]]])if(dInPoly(q,P))return true;return false;}
function dStep(c,st,dir,dt){const v=dir*DCAR.v;c.x+=v*Math.cos(c.a)*dt;c.y+=v*Math.sin(c.a)*dt;c.a+=v/DCAR.L*Math.tan(st*DCAR.maxSt)*dt;}
function dParked(c,lv){const s=lv.slot,inS=dCorners(c).every(([x,y])=>x>=s[0]-0.05&&x<=s[2]+0.05&&y>=s[1]-0.05&&y<=s[3]+0.05);
  let da=(((c.a-(lv.wantA||0))%Math.PI)+Math.PI)%Math.PI;da=Math.min(da,Math.PI-da);return {inS,da,ok:inS&&da<=lv.aTol};}
function dCarDraw(g,c,col,st,k){g.save();g.translate(c.x*k,c.y*k);g.rotate(c.a);const r=DCAR.rear*k,f=DCAR.front*k,w=DCAR.w*k;
  g.fillStyle='rgba(0,0,0,.25)';g.fillRect(-r+2,-w+3,r+f,2*w);
  g.fillStyle='#222';for(const [u,v,turn] of [[0,-w,0],[0,w,0],[DCAR.L*k,-w,1],[DCAR.L*k,w,1]]){g.save();g.translate(u,v);if(turn)g.rotate((st||0)*DCAR.maxSt);g.fillRect(-0.35*k,-0.13*k,0.7*k,0.26*k);g.restore();}
  g.fillStyle=col;g.beginPath();g.roundRect(-r,-w*0.95,r+f,w*1.9,0.35*k);g.fill();
  g.fillStyle='rgba(20,30,45,.75)';g.beginPath();g.roundRect(DCAR.L*k*0.62,-w*0.75,0.75*k,w*1.5,0.15*k);g.fill();g.beginPath();g.roundRect(-r+0.35*k,-w*0.7,0.5*k,w*1.4,0.12*k);g.fill();
  g.fillStyle='rgba(255,255,255,.18)';g.fillRect(-r+0.95*k,-w*0.7,DCAR.L*k*0.62-(-r+0.95*k)-0.1*k,w*1.4);
  g.fillStyle='#ffe9a8';g.fillRect(f-0.12*k,-w*0.8,0.12*k,0.35*k);g.fillRect(f-0.12*k,w*0.45,0.12*k,0.35*k);g.fillStyle='#d23';g.fillRect(-r,-w*0.8,0.1*k,0.3*k);g.fillRect(-r,w*0.5,0.1*k,0.3*k);g.restore();}
function dScene(g,lv,k,cw,ch){g.fillStyle='#5d636b';g.fillRect(0,0,cw,ch);g.fillStyle='#c9c2b4';g.fillRect(0,lv.curb*k,cw,ch-lv.curb*k);g.fillStyle='#9a9384';g.fillRect(0,lv.curb*k,cw,3);
  g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=2;g.setLineDash([14,12]);g.beginPath();const my=lv.bays?3.2:3.6;g.moveTo(0,my*k);g.lineTo(cw,my*k);g.stroke();g.setLineDash([]);
  if(lv.bays){g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=2;for(let x=5.4;x<lv.W;x+=2.6){g.beginPath();g.moveTo(x*k,8.6*k);g.lineTo(x*k,ch);g.stroke();}}
  const s=lv.slot;g.fillStyle='rgba(120,220,140,.16)';g.fillRect(s[0]*k,s[1]*k,(s[2]-s[0])*k,(s[3]-s[1])*k);g.strokeStyle='rgba(140,240,160,.9)';g.setLineDash([6,5]);g.strokeRect(s[0]*k,s[1]*k,(s[2]-s[0])*k,(s[3]-s[1])*k);g.setLineDash([]);
  const cols=['#8a3b3b','#33507a','#6b6b6b','#7a6a2a'];lv.obs.forEach((r,i)=>{const w=r[2]-r[0],h=r[3]-r[1],vert=h>w;dCarDraw(g,vert?{x:(r[0]+r[2])/2,y:r[1]+0.2+DCAR.rear,a:Math.PI/2}:{x:r[0]+0.2+DCAR.rear,y:(r[1]+r[3])/2,a:0},cols[i%4],0,k);});}
let DSID=0;
Object.assign(R,{
 park(s){const id=++DSID,lv=DLV[s.lvl];let c=Object.assign({},lv.start),st=0,dir=0,crash=false,last=0,acc=0,tries=0,moved=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="pkw"><canvas id="pc"></canvas><div class="pmsg" id="pm"></div></div>
     <div class="pctl"><button class="pbtn" id="pr">◀ Geri</button><div class="steer"><input type="range" id="ps" min="-1" max="1" step="0.05" value="0"><div class="slab"><span>Sol</span><b id="psv">Düz</b><span>Sağ</span></div></div><button class="pbtn" id="pf">İleri ▶</button></div>
     <p class="note" id="pn">${s.tip?fmt(s.tip):''}</p>`;
   const cv=$('pc'),g=cv.getContext('2d'),cw=cv.parentElement.clientWidth||340,k=cw/lv.W,ch=Math.round(lv.H*k);cv.width=cw*2;cv.height=ch*2;cv.style.height=ch+'px';g.scale(2,2);
   const draw=()=>{dScene(g,lv,k,cw,ch);dCarDraw(g,c,crash?'#e2556b':'#f2b01e',st,k);const p=dParked(c,lv);
     $('pm').textContent=crash?'Çarptın!':p.ok?'Tam yerinde':p.inS?`Açı ${Math.round(p.da*180/Math.PI)}°, düzelt`:'';$('pm').className='pmsg'+(crash?' bad':p.ok?' good':'');};
   const loop=t=>{if(id!==DSID||!cur||!cv.isConnected)return;if(last){acc+=Math.min(0.1,(t-last)/1000);while(acc>=1/60){acc-=1/60;if(dir&&!crash){dStep(c,st,dir,1/60);moved++;if(dHits(c,lv)){crash=true;dir=0;buzz();
       bar({fb:{ok:false,t:'Çarptın',x:'Gerçekte bu bir tampon ya da jant hasarı olurdu. Baştan dene: yavaş git, aynalara (ekrana) bak.'},main:{l:'Baştan',on:reset}});}}}}last=t;draw();requestAnimationFrame(loop);};
   const reset=()=>{c=Object.assign({},lv.start);crash=false;dir=0;st=0;$('ps').value=0;$('psv').textContent='Düz';mainBar();};
   const hold=(el,d)=>{const on=e=>{e.preventDefault();if(!crash)dir=d;el.classList.add('on');},off=()=>{dir=0;el.classList.remove('on');};
     el.addEventListener('pointerdown',on);['pointerup','pointerleave','pointercancel'].forEach(ev=>el.addEventListener(ev,off));};
   hold($('pf'),1);hold($('pr'),-1);
   const kd=e=>{if(id!==DSID||!cv.isConnected){removeEventListener('keydown',kd);removeEventListener('keyup',ku);return;}if(e.key==='ArrowUp')dir=crash?0:1;else if(e.key==='ArrowDown')dir=crash?0:-1;else if(e.key==='ArrowLeft'||e.key==='ArrowRight'){st=Math.max(-1,Math.min(1,st+(e.key==='ArrowLeft'?-0.25:0.25)));$('ps').value=st;$('ps').dispatchEvent(new Event('input'));}else return;e.preventDefault();};
   const ku=e=>{if(e.key==='ArrowUp'||e.key==='ArrowDown')dir=0;};addEventListener('keydown',kd);addEventListener('keyup',ku);
   $('ps').addEventListener('input',()=>{st=+$('ps').value;$('psv').textContent=Math.abs(st)<0.05?'Düz':(st<0?'Sol ':'Sağ ')+Math.round(Math.abs(st)*100)+'%';});
   const check=()=>{if(crash)return;tries++;const p=dParked(c,lv);
     if(p.ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=25;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();
     bar({fb:{ok:false,t:'Henüz park etmedin',x:p.inS?`Araç yerinde ama ${Math.round(p.da*180/Math.PI)}° yamuk. Biraz ileri-geri yaparak düzelt.`:'Aracın tamamı yeşil alanın içinde olmalı.'+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:{l:'Baştan',on:reset},main:{l:'Park ettim',on:check}});};
   const mainBar=()=>bar({alt:{l:'Baştan',on:reset},main:{l:'Park ettim',on:check}});
   s._run=seq=>{reset();for(const [a,d,t] of seq){st=a;for(let i=0;i<Math.round(t*60);i++){dStep(c,a,d,1/60);if(dHits(c,lv)){crash=true;break;}}if(crash)break;}st=0;draw();return !crash;};
   mainBar();requestAnimationFrame(loop);},
 brake(s){const id=++DSID;
   if(s.mode==='react'){const N=s.n||3,res=[];let t0=0,armed=false,tm=0;
     stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="rx" id="rx"><div class="road"></div><div class="hz" id="hz">⚽</div><p id="rxm">Hazır ol…</p></div><button class="btn big brk" id="bk">FREN</button><div class="gsum" id="rs"></div>`;
     const go=()=>{armed=false;$('hz').className='hz';$('rxm').textContent='Yolu izle…';clearTimeout(tm);tm=setTimeout(()=>{if(id!==DSID||!$('hz'))return;armed=true;t0=performance.now();$('hz').className='hz on';$('rxm').textContent='';},1400+Math.random()*2600);};
     const show=()=>{const avg=res.reduce((a,b)=>a+b,0)/res.length;$('rs').innerHTML=res.map((r,i)=>`<span>${i+1}. deneme <b>${(r/1000).toFixed(2).replace('.',',')} s</b></span>`).join('')+(res.length?`<span>Ortalama <b>${(avg/1000).toFixed(2).replace('.',',')} s</b></span>`:'');return avg;};
     $('bk').addEventListener('pointerdown',e=>{e.preventDefault();if(res.length>=N)return;if(!armed){clearTimeout(tm);$('rxm').textContent='Erken bastın! Top çıkmadan fren yok.';setTimeout(()=>{if(id===DSID&&$('hz'))go();},900);return;}
       armed=false;res.push(performance.now()-t0);$('hz').className='hz on hit';const avg=show();
       if(res.length<N){$('rxm').textContent='Tekrar…';setTimeout(()=>{if(id===DSID&&$('hz'))go();},900);return;}
       const a=avg/1000,d50=50/3.6*a,d90=90/3.6*a;s._avg=a;$('rxm').textContent='';cur.tot++;cur.ok++;cur.done++;cur.xp+=15;upd();
       bar({fb:{ok:true,t:`Tepki süren ${a.toFixed(2).replace('.',',')} saniye`,x:`Bu sürede saatte 50 km giden araç frene dokunmadan <b>${Math.round(d50)} m</b>, saatte 90 km giden <b>${Math.round(d90)} m</b> yol alır. Burada sinyali bekliyordun; gerçek trafikte tehlike sürprizdir ve tepki 1–1,5 saniyeyi bulur.`},main:{l:'Devam',on:next}});});
     bar({main:{l:'Fren düğmesine bas',dis:true,on:()=>{}}});go();return;}
   const MU={kuru:[0.8,'Kuru asfalt'],islak:[0.5,'Islak asfalt'],kar:[0.25,'Karlı yol'],buz:[0.1,'Buzlu yol']},mu=MU[s.road][0],rt=s.react||1,D=s.dist;let v=s.start||70,tries=0,anim=0;
   const dist=kmh=>{const m=kmh/3.6;return [m*rt,m*m/(2*mu*9.81)];};
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="cardv"><span>Yol <b>${MU[s.road][1]}</b></span><span>Tepki <b>${String(rt).replace('.',',')} s</b></span><span>Engel <b>${D} m</b></span></div>
     <div class="bkw"><canvas id="bc"></canvas></div><div class="gsum" id="bs"></div><div class="msl">${slider('bv','Hız',20,130,5,v)}</div>`;
   const cv=$('bc'),g=cv.getContext('2d'),cw=cv.parentElement.clientWidth||340,ch=96;cv.width=cw*2;cv.height=ch*2;cv.style.height=ch+'px';g.scale(2,2);
   const span=Math.max(D*1.25,30),X=m=>14+m/span*(cw-28);
   const paint=(pos,phase)=>{g.fillStyle='#5d636b';g.fillRect(0,0,cw,ch);g.fillStyle='#fff';for(let x=0;x<cw;x+=28)g.fillRect(x,ch/2-1,14,2);
     g.fillStyle=s.road==='kar'||s.road==='buz'?'rgba(230,240,255,.35)':s.road==='islak'?'rgba(120,160,220,.25)':'transparent';g.fillRect(0,0,cw,ch);
     g.font='26px system-ui';g.textAlign='center';g.fillText(s.obj||'🚸',X(D)+10,ch/2+28);g.fillStyle='#e2556b';g.fillRect(X(D),ch/2+2,3,ch/2-4);
     if(phase){const [r]=dist(v);g.fillStyle='rgba(255,210,80,.35)';g.fillRect(X(0),ch/2+8,X(Math.min(pos,r))-X(0),ch/2-16);if(pos>r){g.fillStyle='rgba(30,30,30,.45)';g.fillRect(X(r),ch/2+14,X(pos)-X(r),6);g.fillRect(X(r),ch-22,X(pos)-X(r),6);}}
     dCarDraw(g,{x:X(pos)/7-DCAR.front,y:ch*0.72/7,a:0},'#f2b01e',0,7);};
   const sum=()=>{const [r,b]=dist(v);$('bs').innerHTML=`<span>Tepki mesafesi <b>${Math.round(r)} m</b></span><span>Fren mesafesi <b>${Math.round(b)} m</b></span><span>Toplam <b class="${r+b<=D?'mok':'mno'}">${Math.round(r+b)} m</b></span>`;};
   $('bv').addEventListener('input',()=>{v=+$('bv').value;$('bvv').textContent=v+' km/sa';$('bs').innerHTML='';paint(0,0);});$('bvv').textContent=v+' km/sa';paint(0,0);
   const runIt=()=>{tries++;const [r,b]=dist(v),tot=r+b,ms=v/3.6;let t=0,last=0;cancelAnimationFrame(anim);
     const fr=ts=>{if(id!==DSID||!cv.isConnected)return;if(!last)last=ts;const dt=Math.min(0.05,(ts-last)/1000)*1.6;last=ts;t+=dt;let pos;if(t<=rt)pos=ms*t;else{const tb=t-rt,dec=mu*9.81,tstop=ms/dec;pos=r+(tb>=tstop?b:ms*tb-dec*tb*tb/2);}
       const end=pos>=tot-0.01;paint(Math.min(pos,tot),1);if(!end){anim=requestAnimationFrame(fr);return;}sum();verdict(tot);};
     if(s._fast){paint(tot,1);sum();verdict(tot);}else anim=requestAnimationFrame(fr);};
   const verdict=tot=>{const ok=tot<=D&&v>=(s.atLeast||0);
     if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:`${Math.round(D-tot)} m kala durdun`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();
     bar({fb:{ok:false,t:tot>D?`Durmadın: ${Math.round(tot-D)} m geç`:`Çok yavaş`,x:tot>D?'Hızı düşür. Fren mesafesi hızın karesiyle büyür: hızı biraz azaltmak mesafeyi çok kısaltır.':`Durdun, ama ${s.atLeast} km/sa hızdan yavaş gitmek bu yolda trafiği tıkar. Güvenli en yüksek hızı bul.`},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar sür',on:runIt}});};
   bar({main:{l:'Sür ve fren yap',on:runIt}});},
 yield(s){const id=++DSID,picked=[];let tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="ywrap">${yieldSvg(s)}</div><div class="nseq" id="yo"></div>`;
   const draw=()=>{stage.querySelectorAll('.ycar').forEach(e=>{const k=picked.indexOf(e.dataset.id);e.classList.toggle('pk2',k>=0);const t=e.querySelector('.yn');if(t)t.textContent=k>=0?k+1:t.dataset.l;});
     $('yo').innerHTML=picked.length?picked.map((p,i)=>`<span class="now">${i+1}. ${esc((s.cars.find(c=>c.id===p)||{}).n||p)}</span>`).join(''):'<span>Araçlara geçiş sırasıyla dokun</span>';$('main').disabled=picked.length<s.cars.length;};
   stage.querySelectorAll('.ycar').forEach(e=>e.addEventListener('click',()=>{const k=picked.indexOf(e.dataset.id);if(k>=0)picked.splice(k);else picked.push(e.dataset.id);draw();}));
   const check=()=>{tries++;const ok=picked.join()===s.sol.join();
     if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();const first=s.cars.find(c=>c.id===s.sol[0]);
     bar({fb:{ok:false,t:'Sıra bu değil',x:tries>=2?`İlk geçen: ${esc(first.n)}. `+fmt(s.hint||''):fmt(s.hint1||'Önce levhalara ve ışıklara, sonra sağdan gelene bak.')},alt:{l:'Sırayı sil',on:()=>{picked.length=0;draw();bar({main:{l:'Sırayı kontrol et',dis:true,on:check}});}},main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Sırayı kontrol et',dis:true,on:check}});draw();}
});
/* intersection: 300×300, roads 80 wide, right-hand traffic. car: {id,n,from:n|s|e|w,turn:l|s|r,kind:car|amb|bike|bus,inside} */
function yieldSvg(s){const C=150,Rw=40;let g=`<svg viewBox="0 0 300 300" class="ysvg"><rect width="300" height="300" fill="#9bbf7a"/>`;
  if(s.kind==='round'){g+=`<rect x="${C-Rw}" y="0" width="${2*Rw}" height="300" fill="#5d636b"/><rect x="0" y="${C-Rw}" width="300" height="${2*Rw}" fill="#5d636b"/><circle cx="${C}" cy="${C}" r="78" fill="#5d636b"/><circle cx="${C}" cy="${C}" r="34" fill="#7fae5e" stroke="#ddd" stroke-width="3"/><circle cx="${C}" cy="${C}" r="56" fill="none" stroke="#fff" stroke-dasharray="8 8" stroke-width="1.5" opacity=".6"/>`;}
  else g+=`<rect x="${C-Rw}" y="0" width="${2*Rw}" height="300" fill="#5d636b"/><rect x="0" y="${C-Rw}" width="300" height="${2*Rw}" fill="#5d636b"/>`;
  for(const [x1,y1,x2,y2] of [[C,0,C,C-Rw-4],[C,C+Rw+4,C,300],[0,C,C-Rw-4,C],[C+Rw+4,C,300,C]])g+=`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#fff" stroke-width="2" stroke-dasharray="10 8"/>`;
  const SG={yolver:(x,y)=>`<g transform="translate(${x} ${y})"><path d="M-11 -9 L11 -9 L0 10Z" fill="#fff" stroke="#d22" stroke-width="3.5" stroke-linejoin="round"/></g>`,
    dur:(x,y)=>`<g transform="translate(${x} ${y})"><path d="M-5 -12 L5 -12 L12 -5 L12 5 L5 12 L-5 12 L-12 5 L-12 -5Z" fill="#d22" stroke="#fff" stroke-width="1.5"/><text y="3.5" font-size="7.5" font-weight="800" text-anchor="middle" fill="#fff">DUR</text></g>`,
    ana:(x,y)=>`<g transform="translate(${x} ${y})"><path d="M0 -12 L12 0 L0 12 L-12 0Z" fill="#f5c400" stroke="#fff" stroke-width="2.5"/></g>`,
    kirmizi:(x,y)=>`<g transform="translate(${x} ${y})"><rect x="-6" y="-15" width="12" height="30" rx="3" fill="#222"/><circle cy="-8" r="4" fill="#f33"/><circle cy="0" r="4" fill="#552"/><circle cy="8" r="4" fill="#253"/></g>`,
    yesil:(x,y)=>`<g transform="translate(${x} ${y})"><rect x="-6" y="-15" width="12" height="30" rx="3" fill="#222"/><circle cy="-8" r="4" fill="#522"/><circle cy="0" r="4" fill="#552"/><circle cy="8" r="4" fill="#3d4"/></g>`};
  const SP={s:[C+Rw+16,C+Rw+16],n:[C-Rw-16,C-Rw-16],e:[C+Rw+16,C-Rw-16],w:[C-Rw-16,C+Rw+16]};
  for(const [d,t] of Object.entries(s.signs||{}))if(SG[t])g+=SG[t](...SP[d]);
  /* approach positions (right lane) and heading (deg, 0 = up) */
  const P={s:[C+Rw/2,C+(s.kind==='round'?100:Rw+34),0],n:[C-Rw/2,C-(s.kind==='round'?100:Rw+34),180],e:[C+(s.kind==='round'?100:Rw+34),C-Rw/2,270],w:[C-(s.kind==='round'?100:Rw+34),C+Rw/2,90]};
  const col={car:'#f2b01e',amb:'#fff',bike:'#2a9d8f',bus:'#3a6fd8'};
  for(const c of s.cars){let [x,y,h]=P[c.from];if(c.inside){const ang={n:-90,e:0,s:90,w:180}[c.from]*Math.PI/180;x=C+56*Math.cos(ang);y=C+56*Math.sin(ang);h={n:270,e:0,s:90,w:180}[c.from];}
    const len=c.kind==='bus'?40:c.kind==='bike'?16:26,wd=c.kind==='bike'?7:14;
    const turnA=c.turn==='l'?-90:c.turn==='r'?90:0,arr=c.inside?`<path d="M0 -${len/2+6} q 0 -12 -10 -16" fill="none" stroke="#fff" stroke-width="3" marker-end="url(#ah)" opacity=".9"/>`:`<path d="M0 -${len/2+4} ${turnA===0?'l 0 -26':turnA<0?'q 0 -18 -18 -22':'q 0 -14 14 -18'}" fill="none" stroke="#fff" stroke-width="3" marker-end="url(#ah)" opacity=".9"/>`;
    g+=`<g class="ycar" data-id="${c.id}" transform="translate(${x} ${y}) rotate(${h})" style="cursor:pointer">${arr}<rect x="${-wd/2}" y="${-len/2}" width="${wd}" height="${len}" rx="4" fill="${col[c.kind||'car']}" stroke="#222" stroke-width="1.2"/>${c.kind==='amb'?`<rect x="-2" y="-6" width="4" height="12" fill="#d22"/><rect x="-6" y="-2" width="12" height="4" fill="#d22"/><rect x="-6" y="${-len/2+1}" width="12" height="3" fill="#36f"/>`:`<rect x="${-wd/2+2}" y="${-len/2+4}" width="${wd-4}" height="6" rx="2" fill="rgba(20,30,45,.7)"/>`}<g transform="translate(${wd/2+13} 0) rotate(${-h})"><circle class="yb" r="11" fill="rgba(20,20,20,.75)" stroke="#fff" stroke-width="1.5"/><text class="yn" data-l="${esc(c.kind==='amb'?'+':c.id.toUpperCase())}" y="4.5" font-size="12.5" font-weight="800" text-anchor="middle" fill="#fff">${esc(c.kind==='amb'?'+':c.id.toUpperCase())}</text></g></g>`;}
  return g+`<defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#fff"/></marker></defs></svg>`;}
HERO.drive={html:()=>`<div class="hdrive"><canvas id="hdc"></canvas></div>`,bind:root=>{const cv=root.querySelector('#hdc');if(!cv)return;const lv=DLV.paralel,cw=Math.min(360,(root.clientWidth||340)-20),k=cw/lv.W,ch=Math.round(9.8*k);cv.width=cw*2;cv.height=ch*2;cv.style.width=cw+'px';cv.style.height=ch+'px';const g=cv.getContext('2d');g.scale(2,2);g.translate(0,0);
  const c=Object.assign({},lv.start);for(const [a,d,t] of [[1,-1,2.5],[-1,-1,1.2]])for(let i=0;i<t*60;i++)dStep(c,a,d,1/60);dScene(g,lv,k,cw,ch);dCarDraw(g,c,'#f2b01e',-1,k);}};
/* ── mirror: side-mirror angle vs blind spot ───────────────────────────────
     top view of two lanes; coverage of the inside mirror (±20° from the rear window), the left
     mirror (θ±10°, θ = slider, own car hides the first 3°) and peripheral vision while glancing
     at the mirror (≥55° from straight back, seen from the eye). A strip along the next lane shows
     where a vehicle would be invisible. Pass: blind stretch ≤ s.max m (default 2). bot: s._ans = θ  */
const MIR={M:[0.9,4.75],E:[0.2,5.2],W:[-1.6,5.75],lane:2.25,x0:-22,x1:6,v0:-15,v1:5};
function mirSees(bx,th){const by=MIR.lane,at=(p)=>Math.atan2(p[1]-by,p[0]-bx)*180/Math.PI;
  if(bx<MIR.W[0]&&at(MIR.W)<=20)return 'ic';
  if(bx<MIR.M[0]){const f=at(MIR.M);if(f>=Math.max(3,th-10)&&f<=th+10)return 'yan';}
  if(bx>=MIR.E[0]||at(MIR.E)>=55)return 'cevre';return '';}
function mirBlind(th){let L=0;for(let x=MIR.x0;x<MIR.x1;x+=0.1)if(!mirSees(x,th))L+=0.1;return L;}
/* ── refpark: parallel parking by reference points ─────────────────────────
     the car reverses slowly on its own while Geri is on; four driving-school moves (full right,
     straight, full left, stop). A crash names the phase that went wrong. s.lvl: paralel | dar.
     bot: s._run([[steer,dir,sec],…])                                                          */
DLV.dar={W:26,H:12,obs:[[2,7.4,8.8,9.4],[15.4,7.4,21,9.4]],curb:9.6,slot:[8.8,7.4,15.4,9.6],aTol:0.12};
const RPV=0.7,RPSTART={x:16.3,y:5.4,a:0};
function rpStep(c,st,dir,dt){const v=dir*(dir>0?0.5:RPV);c.x+=v*Math.cos(c.a)*dt;c.y+=v*Math.sin(c.a)*dt;c.a+=v/DCAR.L*Math.tan(st*DCAR.maxSt)*dt;}
function rpHitWhat(c,lv){const P=dCorners(c);for(let i=0;i<4;i++){const a=P[i],b=P[(i+1)%4];for(let k=0;k<6;k++){const x=a[0]+(b[0]-a[0])*k/6,y=a[1]+(b[1]-a[1])*k/6;
    if(y>lv.curb)return 'curb';for(let j=0;j<lv.obs.length;j++){const r=lv.obs[j];if(x>r[0]&&x<r[2]&&y>r[1]&&y<r[3])return j?'front':'rear';}if(x<0||x>lv.W||y<0)return 'edge';}}
  for(let j=0;j<lv.obs.length;j++){const r=lv.obs[j];for(const q of [[r[0],r[1]],[r[2],r[1]],[r[0],r[3]],[r[2],r[3]]])if(dInPoly(q,P))return j?'front':'rear';}return '';}
Object.assign(R,{
 mirror(s){const id=++DSID,max=s.max||2;let th=s.start||6,tries=0,bike=null;
   let best=0,bl=1e9;for(let t=0;t<=40;t++){const L=mirBlind(t);if(L<bl){bl=L;best=t;}}s._ans=best;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="pkw"><canvas id="mc"></canvas></div><div class="mirst" id="mm"></div>
     <div class="mirc"><label for="mang">Sol aynanın açısı</label><input type="range" id="mang" min="0" max="40" step="1" value="${th}"><div class="slab"><span>İçe (kendi aracın)</span><b id="mangv"></b><span>Dışa</span></div></div>
     <div class="mirlg"><span><i style="background:#5aa0ff"></i>İç dikiz</span><span><i style="background:#ffd257"></i>Sol ayna</span><span><i style="background:#7fdc8a"></i>Göz ucu</span><span><i style="background:#ff5a5a"></i>Kör nokta</span></div>
     <button class="btn ghost mirgo" id="mgo">Motosikleti geçir</button>`;
   const cv=$('mc'),g=cv.getContext('2d'),cw=cv.parentElement.clientWidth||340,span=MIR.v1-MIR.v0,k=cw/span,ch=Math.round(7.6*k);cv.width=cw*2;cv.height=ch*2;cv.style.height=ch+'px';g.scale(2,2);
   const X=x=>(x-MIR.v0)*k,Y=y=>y*k;
   const wedge=(o,a1,a2,col)=>{g.fillStyle=col;g.beginPath();g.moveTo(X(o[0]),Y(o[1]));for(const a of [a1,a2]){const r=a*Math.PI/180;g.lineTo(X(o[0]-30*Math.cos(r)),Y(o[1]-30*Math.sin(r)));}g.closePath();g.fill();};
   const draw=()=>{g.fillStyle='#5d636b';g.fillRect(0,0,cw,ch);g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=2;g.setLineDash([14,12]);g.beginPath();g.moveTo(0,Y(4.1));g.lineTo(cw,Y(4.1));g.stroke();g.setLineDash([]);
     g.save();g.beginPath();g.rect(0,0,cw,Y(4.1));g.clip();
     wedge(MIR.W,-20,20,'rgba(90,160,255,.28)');wedge(MIR.M,Math.max(3,th-10),th+10,'rgba(255,210,87,.38)');
     g.fillStyle='rgba(127,220,138,.25)';g.beginPath();g.moveTo(X(MIR.E[0]),Y(MIR.E[1]));const r=55*Math.PI/180;g.lineTo(X(MIR.E[0]-30*Math.cos(r)),Y(MIR.E[1]-30*Math.sin(r)));g.lineTo(cw,0);g.lineTo(cw,Y(4.1));g.closePath();g.fill();
     for(let x=MIR.x0;x<MIR.x1;x+=0.1)if(!mirSees(x,th)){g.fillStyle='rgba(255,70,70,.55)';g.fillRect(X(x),Y(0.5),0.1*k+1,Y(3.5)-Y(0.5));}g.restore();
     for(let x=MIR.x0;x<MIR.x1;x+=0.1){const v=mirSees(x,th);g.fillStyle={ic:'#5aa0ff',yan:'#ffd257',cevre:'#7fdc8a','':'#ff5a5a'}[v];g.fillRect(X(x),Y(0.12),0.1*k+1,5);}
     dCarDraw(g,{x:-2+DCAR.rear-MIR.v0,y:5.75,a:0},'#f2b01e',0,k);
     g.fillStyle='#222';g.beginPath();g.arc(X(MIR.M[0]),Y(MIR.M[1]),3,0,7);g.fill();
     if(bike){const v=mirSees(bike.x,th);g.save();g.translate(X(bike.x),Y(MIR.lane));g.fillStyle=v?'#e8e8e8':'#ff5a5a';g.beginPath();g.roundRect(-1.1*k,-0.35*k,2.2*k,0.7*k,0.3*k);g.fill();g.fillStyle='#222';g.beginPath();g.arc(0.2*k,0,0.28*k,0,7);g.fill();
       if(!v){g.fillStyle='#fff';g.font=`800 ${Math.max(11,0.9*k)}px Nunito,sans-serif`;g.textAlign='center';g.fillText('Görmüyorsun!',0,-0.7*k);}g.restore();}
     const L=mirBlind(th),own=th<8?'aynanın büyük kısmında kendi aracın':th<13?'kendi aracının kenarı ancak görünüyor':'kendi aracın görünmüyor';
     $('mangv').textContent=th+'°';$('mm').textContent=`Kör nokta: ${L.toFixed(1).replace('.',',')} m · ${own}`;$('mm').className='mirst'+(L<=max?' good':'');};
   $('mang').addEventListener('input',()=>{th=+$('mang').value;draw();});
   $('mgo').onclick=()=>{let t0=0;bike={x:MIR.x0};const step=t=>{if(id!==DSID||!cv.isConnected)return;if(!t0)t0=t;bike.x=MIR.x0+(t-t0)/1000*5;draw();if(bike.x<MIR.x1)requestAnimationFrame(step);else{bike=null;draw();}};requestAnimationFrame(step);};
   const check=()=>{tries++;const L=mirBlind(th);
     if(L<=max){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:`Kör nokta hâlâ ${L.toFixed(1).replace('.',',')} m`,x:th<best?'Aynayı biraz daha dışa çevir: kendi aracını görmek sana bilgi vermez, o alanı iç dikiz zaten gösteriyor.':'Fazla dışa çevirdin: bu kez iç dikiz ile yan ayna arasında boşluk açıldı.'},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
   draw();bar({main:{l:'Kontrol et',on:check}});},
 refpark(s){const id=++DSID,lv=DLV[s.lvl||'paralel'];let c,st,stT,mv,crash,trail,tries=0,last=0,acc=0,tt=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="pkw"><canvas id="rc"></canvas><div class="pmsg" id="rm"></div></div>
     <div class="rpst" role="group" aria-label="Direksiyon"><button class="rpb" data-st="-1">⟲ Tam sol</button><button class="rpb" data-st="0">Düz</button><button class="rpb" data-st="1">Tam sağ ⟳</button></div>
     <div class="rpmv" role="group" aria-label="Vites"><button class="rpb" data-mv="-1">◀ Geri</button><button class="rpb" data-mv="0">■ Dur</button><button class="rpb" data-mv="1">İleri ▶</button></div>`;
   const cv=$('rc'),g=cv.getContext('2d'),cw=cv.parentElement.clientWidth||340,k=cw/lv.W,ch=Math.round(lv.H*k);cv.width=cw*2;cv.height=ch*2;cv.style.height=ch+'px';g.scale(2,2);
   const why=w=>w==='curb'?(st>0.3?'Direksiyon sağa kırıkken fazla geri gittin. Araç kaldırıma yaklaşık 40° açı yapınca direksiyonu düzelt.':'Arka tekerin kaldırıma değdi: düz geri giderken fazla gittin. Sağ ön köşen öndeki aracın tamponunu geçtiği an sola kır.')
     :w==='front'?(st<-0.3?'Sola çok erken kırdın: sağ ön köşen öndeki aracın arka tamponunu geçmeden kırarsan ona sürtersin.':'Öndeki araca sürttün: sağa kırıp geri giderken burnun sola savrulur ama arka köşe ona yakın kalır. Başlarken yan mesafe 1 metre civarı olmalı.')
     :w==='rear'?'Arkadaki araca çarptın: fazla geri gittin. Son aşamada arkaya yarım metre bırak; gerekirse dur, düzelt ve biraz ileri gel.':'Yolun dışına çıktın.';
   const sync=()=>{stage.querySelectorAll('[data-st]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.st===stT));stage.querySelectorAll('[data-mv]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.mv===mv));};
   const draw=()=>{dScene(g,lv,k,cw,ch);if(trail.length>1){g.strokeStyle='rgba(255,230,120,.8)';g.lineWidth=2;g.setLineDash([4,4]);g.beginPath();trail.forEach(([x,y],i)=>i?g.lineTo(x*k,y*k):g.moveTo(x*k,y*k));g.stroke();g.setLineDash([]);}
     dCarDraw(g,c,crash?'#e2556b':'#f2b01e',st,k);const p=dParked(c,lv),deg=Math.round(Math.abs(c.a)*180/Math.PI);
     $('rm').textContent=crash?'Çarptın!':p.ok?'Tam yerinde':`Açı ${deg}°`;$('rm').className='pmsg'+(crash?' bad':p.ok?' good':'');};
   const crashNow=w=>{crash=true;mv=0;sync();buzz();bar({fb:{ok:false,t:'Çarptın',x:why(w)},main:{l:'Baştan',on:reset}});};
   const loop=t=>{if(id!==DSID||!cur||!cv.isConnected)return;if(last){acc+=Math.min(0.1,(t-last)/1000);while(acc>=1/60){acc-=1/60;
       st+=Math.max(-1.6/60,Math.min(1.6/60,stT-st));if(mv&&!crash){rpStep(c,st,mv,1/60);if((tt+=1/60)>0.15){tt=0;trail.push([c.x-0.0,c.y]);}const w=rpHitWhat(c,lv);if(w)crashNow(w);}}}
     last=t;draw();requestAnimationFrame(loop);};
   const reset=()=>{c=Object.assign({},lv.ref||RPSTART);st=0;stT=0;mv=0;crash=false;trail=[[c.x,c.y]];sync();mainBar();};
   stage.querySelectorAll('[data-st]').forEach(b=>b.onclick=()=>{if(crash)return;stT=+b.dataset.st;sync();if(SOUND&&A())tok();});
   stage.querySelectorAll('[data-mv]').forEach(b=>b.onclick=()=>{if(crash)return;mv=+b.dataset.mv;sync();});
   const check=()=>{if(crash)return;mv=0;sync();tries++;const p=dParked(c,lv);
     if(p.ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=25;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();
     bar({fb:{ok:false,t:'Henüz park etmedin',x:p.inS?`Araç cepte ama ${Math.round(p.da*180/Math.PI)}° yamuk: son aşamada sola kırılı geri gitmeye biraz daha devam etmeliydin.`:'Aracın tamamı yeşil alanın içinde olmalı.'+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:{l:'Baştan',on:reset},main:{l:'Park ettim',on:check}});};
   const mainBar=()=>bar({alt:{l:'Baştan',on:reset},main:{l:'Park ettim',on:check}});
   s._run=seq=>{reset();for(const [a,d,t] of seq){st=stT=a;for(let i=0;i<Math.round(t*60);i++){rpStep(c,a,d,1/60);if(rpHitWhat(c,lv)){crash=true;break;}}if(crash)break;}draw();return !crash;};
   reset();requestAnimationFrame(loop);},
});
