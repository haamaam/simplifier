/* ── Yelken (top-down dinghy) ───────────────────────────────────────────────
     yksail  real-time water view, wind always from the top (north). Boat model: speed polar by
             true wind angle × sail efficiency by angle of attack on the APPARENT wind (boat speed
             pulls it forward), luffing when eased too far, stalling when over-trimmed; heel from
             apparent wind² (capsize past 40°), gusts (dark water, then 8.5 m/s for 5 s); in the
             no-go zone (<30°) the boat stops and drifts back, rudder needs speed; a gybe with the
             boom out past 35° is a crash gybe. Tiller is real: push it left, the bow goes right.
             s.task trim (heading locked, hold ≥92% of best speed 3 s) | reach (s.m marks in order)
             | mob (stop beside s.p: <7 m, <0.8 m/s). s.h0 heading, s.p0 start, s.sh0 sheet, s.v0,
             s.gust, s.cg (crash gybe fails), s.auto (sheet trims itself), s.T time limit.
     ykpic   picture question: s.mode 'rule' two boats s.B[{x,y,h,k}] → which gives way (computed);
             s.mode 'name' one boat heading s.h → point of sail name among s.o (indices of YKNAMES).
     bot: s._auto() runs ykSim (the reference helmsman) and passes when it succeeds.          */
/*YKCORE*/
const YKD=Math.PI/180,YKP={W:5,gW:8.5,k:13,cap:40,mr:10};
function ykWrap(a){return((a+180)%360+360)%360-180;}
function ykPolar(twa){twa=Math.abs(twa);const T=[[0,0],[32,0],[38,0.18],[45,0.5],[55,0.6],[90,0.72],[110,0.75],[135,0.68],[160,0.58],[180,0.52]];for(let i=1;i<T.length;i++)if(twa<=T[i][0]){const[a0,v0]=T[i-1],[a1,v1]=T[i];return v0+(v1-v0)*(twa-a0)/(a1-a0);}return 0.52;}
function ykAs(ab){return ab<=108?18:ab-90;}
function ykEff(al,ab){const as=ykAs(ab);if(al<=as)return Math.pow(Math.max(0,(al-3)/(as-3)),0.7);return Math.max(0.35,Math.exp(-Math.pow((al-as)/24,2)));}
function ykIdeal(ab){return Math.max(0,Math.min(90,ab-ykAs(ab)));}
function ykGust(t,s){if(!s.gust)return{g:0,warn:0};const P=s.gp||16,t0=s.g0||6;if(t<t0-3)return{g:0,warn:0};const ph=((t-t0)%P+P)%P;if(t>=t0&&ph<5)return{g:Math.min(1,ph/0.7,(5-ph)/0.7),warn:0};return{g:0,warn:ph>P-3?1:0};}
function ykNew(s){return{x:(s.p0||[0,0])[0],y:(s.p0||[0,0])[1],h:s.h0??90,v:s.v0??2,sh:s.sh0??30,b:Math.min(s.sh0??30,60),til:0,heel:0,t:0,W:YKP.W,side:0,ev:'',al:0,ab:90,twa:0};}
function ykApp(c,wd){const tE=-c.W*Math.sin(wd*YKD),tN=-c.W*Math.cos(wd*YKD),bE=c.v*Math.sin(c.h*YKD),bN=c.v*Math.cos(c.h*YKD),aE=tE-bE,aN=tN-bN;return{beta:ykWrap(Math.atan2(-aE,-aN)/YKD-c.h),spd:Math.hypot(aE,aN)};}
function ykStep(c,dt,s){const wd=s.wd||0,gu=ykGust(c.t,s);c.W=YKP.W+(s.gw||YKP.gW-YKP.W)*gu.g;c.gw=gu.warn;c.gg=gu.g;c.ev='';
  const twa=ykWrap(wd-c.h),ap=ykApp(c,wd),ab=Math.abs(ap.beta),sd=Math.sign(ap.beta);c.twa=twa;c.ab=ab;c.beta=ap.beta;c.aw=ap.spd;
  if(c.side===0)c.side=sd||1;else if(sd&&sd!==c.side&&ab>3){c.ev=ab>100?(c.b>35?'crash':'gybe'):'tack';c.side=sd;}
  const bt=Math.min(c.sh,ab);c.b+=Math.max(-150*dt,Math.min(150*dt,bt-c.b));
  const al=Math.max(0,ab-c.b),as=ykAs(ab),eff=ykEff(al,ab);c.al=al;c.as=as;c.eff=eff;
  const sc=ab<25?0:ab<=60?1:ab>=150?0.05:1-(ab-60)/90*0.95,pw=al>as?1+(al-as)/40:eff;
  const ht=22*Math.pow(ap.spd/7,2)*sc*pw;c.heel+=(ht-c.heel)*Math.min(1,dt/0.6);
  let vt=Math.abs(twa)<30?-0.25:c.W*ykPolar(twa)*eff;if(c.heel>25)vt*=Math.max(0.3,1-(c.heel-25)/30);
  c.v+=(vt-c.v)*(vt>c.v?1/4:1/5)*dt;
  let w=-c.til*YKP.k*Math.max(0.35,Math.abs(c.v))*(c.v<-0.05?-1:1);if(Math.abs(twa)<30&&Math.abs(c.v)<0.6)w+=-(Math.sign(twa)||1)*4;
  c.h=ykWrap(c.h+w*dt);c.x+=c.v*Math.sin(c.h*YKD)*dt;c.y+=c.v*Math.cos(c.h*YKD)*dt;c.t+=dt;return c;}
function ykTk(){return{i:0,hold:0,tacks:0,gybes:0,msg:''};}
function ykTrack(tk,c,dt,s){tk.msg='';if(c.heel>YKP.cap)return'cap';if(c.ev==='crash'){if(s.cg)return'crash';}if(c.ev==='tack')tk.tacks++;if(c.ev==='gybe'||c.ev==='crash')tk.gybes++;
  if(Math.hypot(c.x,c.y)>(s.wall||600))return'far';
  if(s.task==='trim'){const vb=c.W*ykPolar(s.h0??90);if(c.v>=0.92*vb)tk.hold+=dt;else tk.hold=0;return tk.hold>=3?'ok':'';}
  if(s.task==='mob'){const d=Math.hypot(c.x-s.p[0],c.y-s.p[1]);if(d<7&&Math.abs(c.v)<0.8)return'ok';if(d<7&&c.v>1.4)tk.msg='fast';return'';}
  const m=s.m[tk.i];if(Math.hypot(c.x-m[0],c.y-m[1])<YKP.mr){tk.i++;if(tk.i>=s.m.length)return'ok';}return'';}
/* reference helmsman; o.dumb: direct | noease | loose | nostop */
function ykBot(c,s,st,o){o=o||{};const wd=s.wd||0,ap=ykApp(c,wd),ab=Math.abs(ap.beta);let sh=ykIdeal(ab);
  if(s.task==='trim'){c.sh=o.fixed?(s.sh0??30):sh;c.til=0;return;}
  let P,stop=0;if(s.task==='mob'){const side=st.ms||(st.ms=Math.sign(ykWrap(Math.atan2(c.x-s.p[0],c.y-s.p[1])/YKD-wd))||1),ha=wd+side*62,A=[s.p[0]-34*Math.sin(ha*YKD),s.p[1]-34*Math.cos(ha*YKD)];
    if(!st.ph&&Math.hypot(c.x-A[0],c.y-A[1])<9)st.ph=1;P=st.ph||o.dumb==='direct'?s.p:A;const d=Math.hypot(c.x-s.p[0],c.y-s.p[1]);if((st.ph||o.dumb==='direct')&&o.dumb!=='nostop'&&d<Math.max(5,c.v*5.2+2))stop=1;}
  else P=s.m[st.tk.i];
  const B=Math.atan2(P[0]-c.x,P[1]-c.y)/YKD,rel=ykWrap(B-wd),hs=Math.sign(ykWrap(c.h-wd))||1;let tgt=B;
  if(o.dumb!=='direct'){if(Math.abs(rel)<46)tgt=wd+hs*46;else if(Math.abs(rel)>168)tgt=wd+hs*166;}
  if(o.dumb!=='loose'&&Math.abs(ykWrap(c.h-wd))>130&&Math.sign(ykWrap(tgt-wd))!==hs&&Math.abs(ykWrap(tgt-wd))>100){c.sh=10;if(c.b>18){tgt=c.h;}}
  else c.sh=sh;
  if(stop)c.sh=90;
  if(s.gust&&o.dumb!=='noease'&&c.heel>24)c.sh=Math.min(90,c.sh+(c.heel-24)*4);
  const err=ykWrap(tgt-c.h),wv=Math.max(-36,Math.min(36,err*1.5));c.til=Math.max(-1,Math.min(1,-wv/(YKP.k*Math.max(0.35,Math.abs(c.v)))));}
function ykSim(s,o){const c=ykNew(s),tk=ykTk(),st={tk},dt=1/30;for(let i=0;i<(s.T||90)/dt;i++){ykBot(c,s,st,o);ykStep(c,dt,s);const r=ykTrack(tk,c,dt,s);if(r==='ok')return{ok:1,t:+c.t.toFixed(1),tacks:tk.tacks,gybes:tk.gybes};if(r)return{ok:0,why:r,t:+c.t.toFixed(1)};}return{ok:0,why:'time',x:Math.round(c.x),y:Math.round(c.y),i:tk.i};}
/* right of way: boats [{h,x,y,k:'sail'|'motor'}], wind from wd. returns index that gives way */
function ykGive(B,wd){wd=wd||0;const[a,b]=B;if((a.k==='motor')!==(b.k==='motor'))return a.k==='motor'?0:1;
  const ta=Math.sign(ykWrap(wd-a.h)),tb=Math.sign(ykWrap(wd-b.h));if(ta!==tb)return ta<0?0:1;
  const up=p=>p.x*Math.sin(wd*YKD)+p.y*Math.cos(wd*YKD);return up(a)>up(b)?0:1;}
function ykName(twa){twa=Math.abs(twa);return twa<40?0:twa<55?1:twa<80?2:twa<110?3:twa<160?4:5;}
const YKNAMES=['Kör nokta','Orsa','Dar apaz','Apaz','Geniş apaz','Pupa'];
/*YKCORE-END*/
let YKSID=0;
const YKTIP={cap:['Devrildin','Ani rüzgârda yelken fazla güç üretti. Koyu su gelince iskotayı laçka et: yelken biraz titresin, tekne doğrulur.'],crash:['Kontrolsüz kavança','Bumba bütün açıklığıyla öbür yana savruldu. Önce iskotayı çek (bumba ortaya gelsin), sonra dön, sonra laçka et.'],far:['Çok açıldın','Şamandıraya dön: ekranın kenarındaki ok yönü gösteriyor.']};
function ykBoatPath(g,L,B){g.beginPath();g.moveTo(0,-L/2);g.bezierCurveTo(B*0.62,-L*0.28,B/2,L*0.2,B*0.42,L/2);g.lineTo(-B*0.42,L/2);g.bezierCurveTo(-B/2,L*0.2,-B*0.62,-L*0.28,0,-L/2);g.closePath();}
R.yksail=function(s){const id=++YKSID,lock=s.task==='trim',auto=!!s.auto;let c,tk,run=false,raf=0,last=0,acc=0,done=false,tries=0,note='',noteT=-9,til=0,shIn=s.sh0??30,shK=0,wake=[],wt=0;
  const reset=()=>{c=ykNew(s);ykStep(c,0,s);tk=ykTk();wake=[];note='';shIn=s.sh0??30;if($('yksh'))$('yksh').value=shIn;};
  const goalTxt=lock?'En hızlı iskota ayarını bul ve 3 saniye tut':s.task==='mob'?'Kazazedenin yanında dur (7 m içinde, neredeyse durmuş)':s.m.length>1?`${s.m.length} şamandırayı sırayla dolaş`:'Şamandıraya ulaş';
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="ykwrap"><canvas id="ykc" width="680" height="600"></canvas>
    <div class="ykhud"><b id="ykv">0</b><small>knot</small><em id="ykts"></em></div>
    <div class="ykdial"><svg viewBox="-50 -50 100 100"><circle r="40" class="ykdc"/><path d="M0 0 L${-40*Math.sin(40*YKD)} ${-40*Math.cos(40*YKD)} A40 40 0 0 1 ${40*Math.sin(40*YKD)} ${-40*Math.cos(40*YKD)}Z" class="ykng"/><path d="M0 -49 L-5 -41 L5 -41Z" fill="#fff"/><g id="ykdn"><path d="M0 -30 L6 -14 L6 22 L-6 22 L-6 -14Z" class="ykdb"/></g></svg><small id="ykpn"></small></div>
    <div class="ykheel"><svg viewBox="-50 -48 100 52"><path d="M-40 0 A40 40 0 0 1 40 0" class="ykha"/><path d="M${-40*Math.sin(30*YKD)} ${-40*Math.cos(30*YKD)} A40 40 0 0 0 ${-40*Math.sin(40*YKD)} ${-40*Math.cos(40*YKD)}" class="ykhr"/><path d="M${40*Math.sin(30*YKD)} ${-40*Math.cos(30*YKD)} A40 40 0 0 1 ${40*Math.sin(40*YKD)} ${-40*Math.cos(40*YKD)}" class="ykhr"/><line id="ykhn" x1="0" y1="0" x2="0" y2="-38" class="ykhd"/></svg><small>yatma <b id="ykhl">0°</b></small></div>
    <div class="ykgoal"><span>${esc(goalTxt)}</span><i><u id="ykp"></u></i></div><div class="yknote" id="ykn"></div></div>
    <div class="ykctl">${lock?'':`<div class="ykpad" id="ykpad"><svg viewBox="-60 -50 120 70"><line x1="-56" y1="12" x2="56" y2="12" class="yktr"/><g id="yktl"><line x1="0" y1="12" x2="0" y2="-40" class="yktb"/><circle cx="0" cy="-40" r="6" class="yktk"/><line x1="0" y1="12" x2="0" y2="26" class="ykrd"/></g></svg><span>yeke · ittiğin yönün <b>tersine</b> döner</span></div>`}
    ${auto?'':`<label class="yksh"><small>iskota</small><span>çek</span><input type="range" id="yksh" min="0" max="90" step="1" value="${shIn}"><span>laçka</span></label>`}</div>`;
  reset();const cv=$('ykc'),g=cv.getContext('2d');
  const draw=()=>{const W=cv.width,H=cv.height,k=4.2,X=x=>W/2+(x-c.x)*k,Y=y=>H/2-(y-c.y)*k;
    g.fillStyle='#1d6b93';g.fillRect(0,0,W,H);
    if(c.gg>0){g.fillStyle=`rgba(8,28,58,${0.32*c.gg})`;g.fillRect(0,0,W,H);}
    else if(s.gust){const P=s.gp||16,t0=s.g0||6,ph=((c.t-t0)%P+P)%P,pr=c.t<t0?(c.t-(t0-3))/3:(ph-(P-3))/3;if(pr>0&&pr<=1){const gr=g.createLinearGradient(0,0,0,H*pr);gr.addColorStop(0,'rgba(8,28,58,.35)');gr.addColorStop(1,'rgba(8,28,58,0)');g.fillStyle=gr;g.fillRect(0,0,W,H*pr);}}
    g.strokeStyle='rgba(255,255,255,.16)';g.lineWidth=2;const cs=24,ox=Math.floor((c.x-W/2/k)/cs),oy=Math.floor((c.y-H/2/k)/cs);
    for(let i=ox;i<ox+W/k/cs+2;i++)for(let j=oy;j<oy+H/k/cs+2;j++){const r=Math.sin(i*12.9898+j*78.233)*43758.5453,f=r-Math.floor(r),wx=i*cs+f*cs,wy=j*cs+((f*7)%1)*cs;g.beginPath();g.arc(X(wx),Y(wy),7,Math.PI*1.15,Math.PI*1.85);g.stroke();}
    g.strokeStyle='rgba(255,255,255,.28)';g.lineWidth=1.5;const sp=c.W*k*1.6,off=(c.t*sp)%120;for(let i=0;i<7;i++)for(let j=-1;j<6;j++){const sx=((i*97+j*41)%W),sy=(j*120+off+i*37)%(H+120)-60;g.beginPath();g.moveTo(sx,sy);g.lineTo(sx,sy+18);g.stroke();}
    g.fillStyle='rgba(255,255,255,.5)';for(const w of wake){g.globalAlpha=Math.max(0,1-(c.t-w[2])/6)*0.6;g.beginPath();g.arc(X(w[0]),Y(w[1]),2.5,0,7);g.fill();}g.globalAlpha=1;
    const tgt=s.task==='mob'?[s.p]:s.task==='reach'?s.m:[];
    tgt.forEach((m,i)=>{const px=X(m[0]),py=Y(m[1]),nx=s.task==='mob'||i===tk.i,dn=s.task==='reach'&&i<tk.i;
      if(px<-10||px>W+10||py<-10||py>H+10){if(!nx)return;const a=Math.atan2(py-H/2,px-W/2),ex=W/2+Math.cos(a)*(W/2-26),ey=H/2+Math.sin(a)*(H/2-26);g.save();g.translate(Math.max(20,Math.min(W-20,ex)),Math.max(20,Math.min(H-20,ey)));g.rotate(a);g.fillStyle='#ffb020';g.beginPath();g.moveTo(16,0);g.lineTo(-8,-11);g.lineTo(-8,11);g.fill();g.restore();return;}
      if(s.task==='mob'){g.strokeStyle='#ff4a3a';g.lineWidth=7;g.beginPath();g.arc(px,py,11,0,7);g.stroke();g.fillStyle='#f3c9a0';g.beginPath();g.arc(px,py,5,0,7);g.fill();g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=1.5;g.setLineDash([5,5]);g.beginPath();g.arc(px,py,7*k,0,7);g.stroke();g.setLineDash([]);return;}
      if(nx){g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=1.5;g.setLineDash([5,5]);g.beginPath();g.arc(px,py,YKP.mr*k,0,7);g.stroke();g.setLineDash([]);}
      g.fillStyle=dn?'#8a9aa6':'#ff8a1a';g.beginPath();g.arc(px,py,9,0,7);g.fill();g.fillStyle='#fff';g.font='bold 12px system-ui';g.textAlign='center';g.textBaseline='middle';g.fillText(i+1,px,py+1);});
    g.save();g.translate(W/2,H/2);g.rotate(c.h*YKD);g.scale(1.8,1.8);const L=50,Bm=20;
    g.fillStyle='rgba(0,0,0,.18)';g.save();g.translate(3,4);ykBoatPath(g,L,Bm);g.fill();g.restore();
    g.fillStyle='#f4f1ea';ykBoatPath(g,L,Bm);g.fill();g.strokeStyle='#5b6670';g.lineWidth=1.5;g.stroke();
    g.fillStyle='#cbb894';g.fillRect(-6,4,12,16);
    const sd=c.side||1,bl=30,my=-9,bx=-sd*Math.sin(c.b*YKD)*bl,by=my+Math.cos(c.b*YKD)*bl,fl=c.al<c.as-6,ov=c.al>c.as+12;
    let px=-(by-my)/bl,py=bx/bl;if(px*sd>0){px=-px;py=-py;}const bul=fl?4*Math.sin(c.t*38):6+6*c.eff;
    g.strokeStyle=ov?'#ffd0c8':'#fff';g.fillStyle=ov?'rgba(255,215,205,.9)':'rgba(255,255,255,.92)';g.lineWidth=2.5;g.beginPath();g.moveTo(0,my);g.quadraticCurveTo(bx/2+px*bul*2,(my+by)/2+py*bul*2,bx,by);g.lineTo(0,my);g.fill();
    g.strokeStyle='#33393f';g.lineWidth=3;g.beginPath();g.moveTo(0,my);g.lineTo(bx,by);g.stroke();
    g.strokeStyle='#8a6d3b';g.lineWidth=2.5;const ta=c.til*35*YKD;g.beginPath();g.moveTo(0,L/2-2);g.lineTo(Math.sin(ta)*-16*-1,L/2-2-Math.cos(ta)*16);g.stroke();
    g.fillStyle='#33393f';g.beginPath();g.arc(0,my,3.2,0,7);g.fill();
    const fb=c.beta*YKD;g.strokeStyle='#ffd84a';g.fillStyle='#ffd84a';g.lineWidth=2.5;const wx=-Math.sin(fb)*14,wy=Math.cos(fb)*14;g.beginPath();g.moveTo(-wx*0.3,my-wy*0.3);g.lineTo(wx,my+wy);g.stroke();g.beginPath();g.arc(-wx*0.3,my-wy*0.3,2.5,0,7);g.fill();
    g.restore();
    g.fillStyle='rgba(255,255,255,.9)';g.font='bold 13px system-ui';g.textAlign='left';g.textBaseline='alphabetic';g.fillText('rüzgâr',W/2-22,20);g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.moveTo(W/2+34,8);g.lineTo(W/2+34,30);g.stroke();g.beginPath();g.moveTo(W/2+27,24);g.lineTo(W/2+34,34);g.lineTo(W/2+41,24);g.stroke();
    $('ykv').textContent=(Math.max(0,c.v)*1.944).toFixed(1);$('ykdn').setAttribute('transform',`rotate(${c.h})`);$('ykpn').textContent=YKNAMES[ykName(c.twa)];
    $('ykts').textContent=c.al<c.as-6?'yelken titriyor':c.al>c.as+12?'fazla çekili':'yelken dolu';$('ykts').className=c.al<c.as-6||c.al>c.as+12?'bad':'';
    $('ykhn').setAttribute('transform',`rotate(${-Math.min(50,c.heel)*(c.side||1)})`);$('ykhl').textContent=Math.round(c.heel)+'°';
    const pr=lock?tk.hold/3:s.task==='mob'?0:tk.i/s.m.length;$('ykp').style.width=Math.min(100,pr*100)+'%';$('ykn').textContent=note;
    const tl=$('yktl');if(tl)tl.setAttribute('transform',`rotate(${til*35} 0 12)`);};
  const stop=()=>{run=false;cancelAnimationFrame(raf);};
  const win=()=>{if(done)return;done=true;stop();tries++;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=25;hit(tries===1);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  const fail=r=>{stop();tries++;if(tries===1)cur.tot++;cur.combo=0;buzz();const T=YKTIP[r]||['Süre doldu',s.tip||'Tekrar dene.'];bar({fb:{ok:false,t:T[0],x:T[1]},alt:{l:'Şimdilik geç',on:pass},main:{l:'Tekrar dene',on:()=>{reset();draw();go();}}});};
  const frame=ts=>{if(YKSID!==id||!document.body.contains(cv)){stop();return;}if(!run)return;const dt0=Math.min(0.05,(ts-(last||ts))/1000);last=ts;acc+=dt0;
    while(acc>=1/60){acc-=1/60;if(shK){shIn=Math.max(0,Math.min(90,shIn+shK*40/60));if($('yksh'))$('yksh').value=shIn;}
      c.sh=auto?ykIdeal(c.ab||90):shIn;c.til=lock?0:til;ykStep(c,1/60,s);if(c.t-wt>0.25){wt=c.t;const a=c.h*YKD;wake.push([c.x-Math.sin(a)*5,c.y-Math.cos(a)*5,c.t]);if(wake.length>40)wake.shift();}
      const r=ykTrack(tk,c,1/60,s);if(c.ev==='crash'&&!s.cg){note='Kontrolsüz kavança! Bumba savruldu. Dönmeden önce iskotayı çek.';noteT=c.t;}
      if(c.ev==='tack'&&c.t-noteT>2){note='Tramola!';noteT=c.t;}
      if(r==='ok'){draw();win();return;}if(r){draw();fail(r);return;}if(c.t>(s.T||90)){draw();fail('time');return;}}
    if(c.t-noteT>2.5){note='';if(Math.abs(c.twa)<35&&c.v<1.2){note='Kör noktadasın: rüzgâra bu kadar dar gidilmez. Dümeni bir yana it.';noteT=c.t;}else if(tk.msg==='fast'){note='Çok hızlısın: iskotayı tamamen laçka et, yelken boşalsın.';noteT=c.t;}else if(c.heel>32){note='Çok yattı! İskotayı laçka et.';noteT=c.t-1.8;}else if(c.gw&&c.t>3){note='Koyu su geliyor: ani rüzgâr!';noteT=c.t-1.2;}}
    draw();raf=requestAnimationFrame(frame);};
  const go=()=>{done=false;run=true;last=0;acc=0;bar({main:{l:'Baştan başlat',on:()=>{reset();draw();}},alt:{l:'Şimdilik geç',on:()=>{stop();pass();}}});raf=requestAnimationFrame(frame);};
  const sl=$('yksh');if(sl)sl.oninput=()=>{shIn=+sl.value;};
  const pd=$('ykpad');if(pd){const setT=e=>{const r=pd.getBoundingClientRect();til=Math.max(-1,Math.min(1,((e.clientX-r.left)/r.width*2-1)*1.25));};
    pd.onpointerdown=e=>{e.preventDefault();pd.setPointerCapture(e.pointerId);setT(e);};pd.onpointermove=e=>{if(pd.hasPointerCapture(e.pointerId))setT(e);};pd.onpointerup=pd.onpointercancel=()=>{til=0;};}
  const K={ArrowLeft:0,ArrowRight:0};const kd=e=>{if(YKSID!==id){document.removeEventListener('keydown',kd);document.removeEventListener('keyup',ku);return;}if(e.key in K&&!lock){K[e.key]=1;til=K.ArrowRight-K.ArrowLeft;e.preventDefault();}if(!auto&&(e.key==='ArrowUp'||e.key==='ArrowDown')){shK=e.key==='ArrowUp'?-1:1;e.preventDefault();}};
  const ku=e=>{if(e.key in K){K[e.key]=0;til=K.ArrowRight-K.ArrowLeft;}if(e.key==='ArrowUp'||e.key==='ArrowDown')shK=0;};document.addEventListener('keydown',kd);document.addEventListener('keyup',ku);
  s._auto=()=>{stop();const r=ykSim(s);if(r.ok)win();else fail(r.why);};
  draw();bar({main:{l:'Başla',on:go},alt:{l:'Şimdilik geç',on:pass}});};
function ykBoatSvg(b,wd,lab,sel){const twa=ykWrap((wd||0)-b.h),sd=Math.sign(twa)||1,bo=b.k==="motor"?0:Math.max(28,ykIdeal(Math.abs(twa)*0.82)),bx=-sd*Math.sin(bo*YKD)*16,by=-4+Math.cos(bo*YKD)*16;
  const hull='M0 -18 C8 -10 7 8 6 16 L-6 16 C-7 8 -8 -10 0 -18Z';
  return`<g transform="translate(${b.x} ${-b.y}) rotate(${b.h}) scale(1.7)"><path d="${hull}" class="ykph${b.k==='motor'?' m':''}"/>${b.k==='motor'?'<rect x="-4" y="-2" width="8" height="9" rx="2" class="ykpm"/>':`<path d="M0 -4 Q${bx/2-sd*5} ${(by-4)/2} ${bx} ${by} Z" class="ykps"/><line x1="0" y1="-4" x2="${bx}" y2="${by}" class="ykpb"/>`}</g>${lab?`<text x="${b.x+(b.lx??26)}" y="${-b.y+(b.ly??-26)}" class="ykpl">${lab}</text>`:''}`;}
R.ykpic=function(s){let opts,ans,svg;const wind=`<g class="ykpw"><path d="M-70 -92 v18 M-77 -80 l7 9 l7 -9 M0 -92 v18 M-7 -80 l7 9 l7 -9 M70 -92 v18 M63 -80 l7 9 l7 -9"/><text x="0" y="-98">rüzgâr</text></g>`;
  if(s.mode==='rule'){ans=ykGive(s.B,0);opts=['A yol verir','B yol verir'];svg=s.B.map((b,i)=>ykBoatSvg(b,0,'AB'[i])).join('');}
  else{const n=ykName(ykWrap(0-s.h));opts=s.o.map(i=>YKNAMES[i]);ans=s.o.indexOf(n);svg=`<path d="M0 0 L${-60*Math.sin(40*YKD)} ${-60*Math.cos(40*YKD)} A60 60 0 0 1 ${60*Math.sin(40*YKD)} ${-60*Math.cos(40*YKD)}Z" class="ykpng"/>`+ykBoatSvg({x:0,y:0,h:s.h},0,'');}
  s._ans=ans;choice(opts,ans,s.ex,`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="ykpic"><svg viewBox="-120 -110 240 200">${wind}${svg}</svg></div>`);};
HERO.yelken={html:()=>`<div class="hyk"><svg viewBox="0 0 220 100"><path d="M0 78 Q30 72 60 78 T120 78 T180 78 T240 78 V100 H0Z" fill="#2c7fb0"/><path d="M96 74 L150 74 L142 84 L104 84Z" fill="#f4f1ea"/><path d="M122 70 L122 12 Q146 40 150 70Z" fill="#fff"/><path d="M118 70 L118 22 Q104 48 98 70Z" fill="#f4f1ea"/><line x1="120" y1="10" x2="120" y2="74" stroke="#33393f" stroke-width="2.5"/><path d="M20 22 h40 M28 34 h44 M16 46 h36" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".7"/></svg></div>`,bind:()=>{}};
