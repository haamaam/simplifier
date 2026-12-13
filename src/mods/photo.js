/* ── photo editing ─────────────────────────────────────────────────────────
     pxedit  a drawn scene shot with faults s.fault {ev, con, temp, tint, rot}; the learner corrects
             with sliders s.keys (default the fault's keys). The camera clips light first (fault
             exposure and colour are applied, then values above white are lost), so a blown sky
             stays white whatever you do. Live histogram. Pass when every faulted key is undone
             within tolerance (PXTOL). s.pick lets the learner tap a neutral spot for white balance.
             s.mode 'ask': the faulted photo + histogram and options s.o / s.a.
             s.scene beach | room | portrait | city.
     pxcrop  three crops of a scene (s.crops [[x,y,w,h] in 0–1]); options A/B/C, answer s.a.
     bot: s._set(s.sol) then the main button.                                             */
/*PXCORE*/
const PXTOL={ev:0.3,con:12,temp:8,tint:8,rot:1};
const PXRNG={ev:[-3,3,0.1],con:[-60,60,1],temp:[-60,60,1],tint:[-60,60,1],rot:[-10,10,0.5]};
function pxOff(f,c){const o={};for(const k in f){const t=(f[k]||0)+((c&&c[k])||0);if(Math.abs(t)>PXTOL[k]+1e-9)o[k]=t;}return o;}
function pxOk(f,c){return!Object.keys(pxOff(f,c)).length;}
/*PXCORE-END*/
let PXSID=0;
const PXW=300,PXH=200,pxMem={};
function pxScene(kind){if(pxMem[kind])return pxMem[kind];const B=new Float32Array(PXW*PXH*3);
  const set=(i,r,g,b)=>{B[i*3]=r*0.45;B[i*3+1]=g*0.45;B[i*3+2]=b*0.45;};
  for(let y=0;y<PXH;y++)for(let x=0;x<PXW;x++){const u=x/PXW,v=y/PXH,i=y*PXW+x;let c;
    if(kind==='beach'){const hz=0.55;
      if(v<hz){const t=v/hz;c=[0.25+0.5*t,0.45+0.4*t,0.85+0.1*t];const d=Math.hypot(u-0.75,v-0.18);if(d<0.07)c=[1.8,1.7,1.4];else if(d<0.16)c=c.map(z=>z+(0.16-d)*4);
        const cl=Math.hypot((u-0.25)*0.6,v-0.2);if(cl<0.07)c=[1.05,1.05,1.07];}
      else if(v<0.75){const w=0.5+0.5*Math.sin(u*60+v*90);c=[0.05+0.04*w,0.22+0.06*w,0.38+0.08*w];}
      else{c=[0.72,0.6,0.42];const ux=u-0.3,uy=v-0.78;if(uy<0&&uy>-0.2&&Math.abs(ux)<-uy*1.2&&v>0.6)c=[0.75,0.1,0.08];if(Math.abs(ux)<0.006&&v>0.62)c=[0.3,0.3,0.3];}
}
    else if(kind==='room'){c=[0.62,0.6,0.57];if(u>0.08&&u<0.38&&v>0.1&&v<0.55){c=(Math.abs(u-0.23)<0.006||Math.abs(v-0.325)<0.008)?[0.85,0.85,0.85]:[1.25,1.3,1.4];}
      if(v>0.72){c=[0.35,0.22,0.12];}if(v>0.55&&v<0.78&&u>0.5&&u<0.92){c=[0.18,0.32,0.55];if(v<0.6)c=[0.14,0.26,0.47];}
      if(u>0.12&&u<0.24&&v>0.66&&v<0.8)c=[0.18,0.18,0.18];if(u>0.14&&u<0.22&&v>0.68&&v<0.78)c=[0.2,0.2,0.2];
      const lp=Math.hypot(u-0.7,v-0.25);if(lp<0.05)c=[0.95,0.85,0.6];if(Math.abs(u-0.7)<0.004&&v<0.2)c=[0.1,0.1,0.1];}
    else if(kind==='portrait'){const t=u;c=[0.18+0.12*t,0.3+0.1*Math.sin(v*4),0.28+0.1*(1-t)];
      const fx=(u-0.5)/0.14,fy=(v-0.42)/0.24,f=fx*fx+fy*fy;const hx=(u-0.5)/0.16,hy=(v-0.36)/0.27;
      if(hx*hx+hy*hy<1&&v<0.4)c=[0.08,0.05,0.04];if(f<1)c=[0.66,0.45,0.35].map(z=>z*(1-0.18*Math.max(0,fx)));
      if(f<1&&Math.abs(fy+0.15)<0.08&&Math.abs(Math.abs(fx)-0.4)<0.12)c=[0.1,0.07,0.06];if(f<1&&Math.abs(fy-0.45)<0.06&&Math.abs(fx)<0.35)c=[0.5,0.2,0.2];
      if(v>0.68&&Math.abs(u-0.5)<0.15+(v-0.68)*1.2)c=[0.82,0.82,0.8];}
    else{const hz=0.62;c=v<hz?[0.55+0.2*v,0.65+0.15*v,0.85]:[0.12,0.25,0.35];
      for(let k=0;k<9;k++){const x0=0.04+k*0.105,h=0.18+((k*37)%9)/30;if(u>x0&&u<x0+0.085&&v>hz-h&&v<hz){c=[0.4+0.05*(k%3),0.36,0.32+0.04*(k%2)];if(((x*0.5|0)%5<2)&&((y*0.5|0)%6<3))c=[0.9,0.8,0.5];}}
      if(v>hz&&v<hz+0.01)c=[0.8,0.8,0.8];}
    set(i,...c);}
  return pxMem[kind]=B;}
const pxWB=(c,t,m)=>{c[0]*=1+0.004*t;c[2]*=1-0.004*t;c[1]*=1-0.003*m;};
function pxRender(cv,kind,F,C,hist){const B=pxScene(kind),ctx=cv.getContext('2d'),img=ctx.createImageData(PXW,PXH),D=img.data,H=new Array(48).fill(0);
  const ang=((F.rot||0)+(C.rot||0))*Math.PI/180,z=1+0.035*Math.abs((F.rot||0)+(C.rot||0)),ca=Math.cos(ang)/z,sa=Math.sin(ang)/z,cx=PXW/2,cy=PXH/2;
  const e1=Math.pow(2,F.ev||0),e2=Math.pow(2,C.ev||0),k=1+((F.con||0)+(C.con||0))/100*1.2;let lo=0,hi=0;const c=[0,0,0];
  for(let y=0;y<PXH;y++)for(let x=0;x<PXW;x++){const dx=x-cx,dy=y-cy;let sx=Math.round(cx+dx*ca-dy*sa),sy=Math.round(cy+dx*sa+dy*ca);sx=Math.min(PXW-1,Math.max(0,sx));sy=Math.min(PXH-1,Math.max(0,sy));const j=(sy*PXW+sx)*3;
    c[0]=B[j]*e1;c[1]=B[j+1]*e1;c[2]=B[j+2]*e1;pxWB(c,F.temp||0,F.tint||0);for(let q=0;q<3;q++)c[q]=Math.min(1,c[q])*e2;pxWB(c,C.temp||0,C.tint||0);
    const o=(y*PXW+x)*4;let L=0;for(let q=0;q<3;q++){let g=Math.pow(Math.max(0,c[q]),1/2.2);g=0.5+(g-0.5)*k;g=Math.min(1,Math.max(0,g));D[o+q]=g*255;L+=g*[0.3,0.59,0.11][q];}
    D[o+3]=255;H[Math.min(47,Math.floor(L*48))]++;if(L>0.985)hi++;if(L<0.015)lo++;}
  ctx.putImageData(img,0,0);
  if(hist){const h=hist.getContext('2d'),W=hist.width,HH=hist.height,mx=Math.max(...H.slice(1,47),1);h.clearRect(0,0,W,HH);
    H.forEach((n,i)=>{const bh=Math.min(HH,n/mx*HH*0.9);h.fillStyle=(i===0||i===47)&&n>PXW*PXH*0.01?'#e74c3c':'#8a8f98';h.fillRect(i*W/48,HH-bh,W/48-1,bh);});}
  return{lo:lo/(PXW*PXH),hi:hi/(PXW*PXH)};}
const PXLAB={ev:'Pozlama',con:'Kontrast',temp:'Sıcaklık',tint:'Ton',rot:'Düzleştir'};
const pxFmt=(k,v)=>k==='ev'?(v>0?'+':'')+String(Math.round(v*10)/10).replace('.',','):k==='rot'?String(v).replace('.',',')+'°':(v>0?'+':'')+v;
const pxWhy=o=>Object.entries(o).map(([k,t])=>k==='ev'?(t<0?'Hâlâ karanlık.':'Fazla parlak.'):k==='temp'?(t>0?'Hâlâ fazla sarı, turuncu.':'Fazla mavi.'):k==='tint'?(t>0?'Fazla macenta, pembe.':'Fazla yeşil.'):k==='con'?(t<0?'Hâlâ soluk, gri.':'Fazla sert.'):'Ufuk hâlâ eğik.').join(' ');
R.pxedit=function(s){const id=++PXSID,F=s.fault,keys=s.keys||Object.keys(F);let C={},tries=0,won=false;
  const head=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="pxw"><canvas id="pxc" width="${PXW}" height="${PXH}" class="pxc"></canvas>${s.grid?'<div class="pxgrid"></div>':''}</div><div class="pxh"><canvas id="pxhi" width="240" height="46"></canvas><small id="pxclip"></small></div>`;
  const draw=()=>{if(PXSID!==id||!$('pxc'))return;const r=pxRender($('pxc'),s.scene,F,C,$('pxhi'));$('pxclip').textContent=[r.hi>0.01?`bembeyaz: %${Math.round(r.hi*100)}`:'',r.lo>0.01?`simsiyah: %${Math.round(r.lo*100)}`:''].filter(Boolean).join(' · ');};
  if(s.mode==='ask'){const {o,a}=shuf(s);choice(o,a,s.ex,head,()=>draw());return;}
  stage.innerHTML=head+`${s.pick?'<p class="hfcue">Fotoğrafta <b>gri ya da beyaz olması gereken</b> bir yere dokun: renkler ona göre ayarlanır.</p>':''}<div id="pxs">${keys.map(k=>{const [mn,mx,st]=PXRNG[k];return`<div class="rnrow"><label for="px${k}">${PXLAB[k]}</label><input type="range" id="px${k}" min="${mn}" max="${mx}" step="${st}" value="0"><output id="px${k}v">0</output></div>`;}).join('')}</div>`;
  const sync=()=>keys.forEach(k=>{$('px'+k).value=C[k]||0;$('px'+k+'v').textContent=pxFmt(k,C[k]||0);});
  let raf=0;const later=()=>{cancelAnimationFrame(raf);raf=requestAnimationFrame(draw);};
  keys.forEach(k=>{$('px'+k).oninput=e=>{C[k]=+e.target.value;$('px'+k+'v').textContent=pxFmt(k,C[k]);later();};});
  if(s.pick)$('pxc').onclick=e=>{const r=$('pxc').getBoundingClientRect(),x=Math.floor((e.clientX-r.left)/r.width*PXW),y=Math.floor((e.clientY-r.top)/r.height*PXH);
    const B=pxScene(s.scene),j=(y*PXW+x)*3,e1=Math.pow(2,F.ev||0),c=[B[j]*e1,B[j+1]*e1,B[j+2]*e1];pxWB(c,F.temp||0,F.tint||0);for(let q=0;q<3;q++)c[q]=Math.min(1,c[q]);
    const cl=(v,[a,b])=>Math.max(a,Math.min(b,Math.round(v)));let t=(c[2]-c[0])/(0.004*(c[0]+c[2]));t=cl(t,PXRNG.temp);const rb=c[0]*(1+0.004*t);let m=(1-rb/Math.max(c[1],1e-4))/0.003;m=cl(m,PXRNG.tint);
    if(keys.includes('temp'))C.temp=t;if(keys.includes('tint'))C.tint=m;sync();draw();};
  const chk=()=>{if(won)return;tries++;const off=pxOff(F,C);
    if(!Object.keys(off).length){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t:tries===1?cheer():'Oldu',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:'Henüz değil',x:pxWhy(off)+(tries>=2&&s.hint?' '+fmt('İpucu: '+s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Ayarlamaya devam',on:()=>bar({main:{l:'Bitti',on:chk}})}});}};
  s._set=o=>{C={...o};sync();draw();};
  draw();bar({main:{l:'Bitti',on:chk},alt:{l:'Şimdilik geç',on:pass}});};

R.pxcrop=function(s){
  choice(s.crops.map((_,i)=>'ABCD'[i]),s.a,s.ex,`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="pxcr">${s.crops.map((c,i)=>`<figure><canvas id="pxk${i}" width="${Math.round(PXW*c[2])}" height="${Math.round(PXH*c[3])}"></canvas><figcaption>${'ABCD'[i]}</figcaption></figure>`).join('')}</div>`,()=>{
    const full=document.createElement('canvas');full.width=PXW;full.height=PXH;pxRender(full,s.scene,{},{},null);
    s.crops.forEach((c,i)=>{const k=$('pxk'+i);if(!k)return;const x=k.getContext('2d');x.drawImage(full,c[0]*PXW,c[1]*PXH,c[2]*PXW,c[3]*PXH,0,0,k.width,k.height);
      x.strokeStyle='rgba(255,255,255,.55)';x.lineWidth=1;for(const f of[1/3,2/3]){x.beginPath();x.moveTo(k.width*f,0);x.lineTo(k.width*f,k.height);x.moveTo(0,k.height*f);x.lineTo(k.width,k.height*f);x.stroke();}});});};

HERO.photo={html:()=>`<div class="hpx"><canvas id="hpxc" width="${PXW}" height="${PXH}"></canvas></div>`,bind:()=>{const c=$('hpxc');if(c)pxRender(c,'beach',{temp:-25},{},null);}};
