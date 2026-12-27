/* ── Roma, second half (RO) ───────────────────────────────────────────────────
     rmsayi    build a number with stone letters; s.tur [{b, sayi, ex}]
   Actors: rmcannae (faz 0…4, the battle seen from above), rmyolk (road in layers, n), rmtas (a stone with letters: yazi, vur 'a|b' lit words), rmsaat (sun clock: uzun day length h, su hour)   bot: s._auto() */
/*ROCORE*/
const roOku=t=>{const V={I:1,V:5,X:10,L:50,C:100,D:500,M:1000};let s=0;for(let i=0;i<t.length;i++){const a=V[t[i]],b=V[t[i+1]]||0;s+=a<b?-a:a;}return s;};
const roYaz=n=>{let s='';for(const [v,h] of [[1000,'M'],[900,'CM'],[500,'D'],[400,'CD'],[100,'C'],[90,'XC'],[50,'L'],[40,'XL'],[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']])while(n>=v){s+=h;n-=v;}return s;};
/* allowed: the tidy form, or the stonecutter's form that only adds (IIII, XXXX) */
const roOlur=(t,n)=>t===roYaz(n)||(roOku(t)===n&&!/(I[VXLCDM]|V[XLCDM]|X[LCDM]|L[CDM]|C[DM]|D[M])/.test(t)&&!/(I{5}|X{5}|C{5}|VV|LL|DD)/.test(t));
/*ROCORE-END*/
R.rmsayi=s=>{let i=0;const show=()=>{const t=s.tur[i];let y='',tries=0,bit=false;stage.innerHTML=`<p class="kicker">Taş ${i+1} / ${s.tur.length}</p><h2>${esc(s.h)}</h2><p class="lead">${fmt(t.b)}</p>`+nkCiz(150,'Taşa kazınan sayı')+`<div class="ror">${'IVXLCDM'.split('').map(h=>`<button data-h="${h}"><b>${h}</b><small>${roOku(h).toLocaleString('tr-TR')}</small></button>`).join('')}<button data-h="-" aria-label="Son harfi sil"><b>⌫</b><small>sil</small></button></div>`;
    const kur=()=>bar({main:{l:y?'Kazı':'Harflere dokun',dis:!y,on:bak},alt:tries>2?{l:'Şimdilik geç',on:pass}:null});
    const bak=()=>{if(bit)return;tries++;const sn=i===s.tur.length-1;if(!roOlur(y,t.sayi)){const v=roOku(y);return nkYanlis(tries,`Bu ${v.toLocaleString('tr-TR')} ediyor`,v===t.sayi?`Değer doğru ama Romalı böyle yazmazdı. Büyükten küçüğe sırala.`:'Büyükten küçüğe ekle. Küçük harf büyüğün **önünde** durursa çıkarılır: IV = 4, IX = 9.',kur);}bit=true;cur.tot+=tries===1;cur.ok+=tries===1;if(sn){cur.done++;cur.xp+=20;}hit(tries===1);upd();bar({fb:{ok:true,t:`${y} = ${t.sayi.toLocaleString('tr-TR')}`,x:fmt(t.ex)},main:{l:sn?'Devam':'Sıradaki taş',on:sn?next:()=>{i++;show();}}});};
    stage.querySelectorAll('.ror button').forEach(b=>b.onclick=()=>{if(bit)return;y=b.dataset.h==='-'?y.slice(0,-1):(y+b.dataset.h).slice(0,14);kur();if(SOUND&&A())tok();});
    nkDongu((dt,x)=>{aR(x,30,22,420,106,6,'#d9d2c2');aR(x,40,32,400,86,3,'#e7e1d3');aT(x,y||'?',240,96,y.length>9?38:58,y?'#8a2f22':'#b9ae95');});kur();s._coz=()=>{y=roYaz(t.sayi);bak();};};
  s._auto=()=>{for(;;){s._coz();if(i===s.tur.length-1)break;i++;show();}};show();};
/* Cannae from above: Rome attacks upwards, Hannibal's thin centre bends and the wings close */
ACT.rmcannae=(x,a)=>{const f=a.faz||0,R1='#b5302a',H='#2f6fa3';aR(x,-240,-145,480,290,0,'#d8cba0');aP(x,'#8fbbd0',[[-240,-145],[-206,-145],[-196,-60],[-214,20],[-200,145],[-240,145]]);aT(x,'Aufidus ırmağı',-150,134,13,'#2f6a82');
  const ara=(p,q)=>p+(q-p)*Math.max(0,Math.min(1,f)),u=Math.max(0,Math.min(1,f-1)),w=Math.max(0,Math.min(1,f-2)),z=Math.max(0,Math.min(1,f-3));
  const bl=(X,Y,W,Hh,c,r)=>{x.save();x.translate(X,Y);if(r)x.rotate(r);aR(x,-W/2,-Hh/2,W,Hh,2,c);x.strokeStyle='rgba(0,0,0,.35)';x.lineWidth=1;x.strokeRect(-W/2,-Hh/2,W,Hh);x.restore();};
  const ry=ara(70,24)-u*42-w*14;for(let k=0;k<3;k++)bl(0,ry+k*20,170-w*20-z*30,16,R1);
  const bel=ara(-34,-34);for(let k=-3;k<=3;k++){const kav=(1-Math.abs(k)/3)*(26-u*92-w*10);bl(k*27,bel+kav*(f<1?1:1)-(f<0.2?0:0),24,13,H);}
  for(const s of [-1,1]){bl(s*(118-z*18),-30+u*8+w*44+z*10,24,44,'#1f4d75',w*s*0.35);}
  const at=(X,Y,c)=>{aE(x,c,X,Y,15,8);aE(x,c,X+11,Y-6,5,4);};at(-158,ara(62,40)+u*0,R1);at(158,62,R1);if(f<1.5){}
  const hx=-158+w*158,hy=-36+Math.min(1,f)*0+u*70+w*56+z*4;at(f<2?-158:hx-0,f<1?-36:Math.min(118,hy),H);at(158-w*0-z*70,-36+u*40+w*40+z*44,H);
  if(z>0){x.save();x.globalAlpha=(a.O??1)*z;x.strokeStyle='#1f4d75';x.lineWidth=5;x.setLineDash([9,7]);x.beginPath();x.ellipse(0,18,140,92,0,0,7);x.stroke();x.restore();}
  aT(x,'Hannibal: 50 bin',60,-126,15,'#1f4d75');aT(x,'Roma: 80 bin',172,134,15,'#8a1f18');};
/* a Roman road cut open; n = layers present */
ACT.rmyolk=(x,a)=>{const n=Math.round(a.n??5);aR(x,-240,-145,480,145,0,'#dcebf5');aR(x,-240,0,480,145,0,'#8a6a45');const L=[['kazılmış, tokmaklanmış toprak',96,'#6b5236'],['yumruk büyüklüğünde taşlar',66,'#9a9488'],['kireç harçlı çakıl',38,'#b8ad98'],['ince kum',16,'#d8c493'],['büyük taş levhalar',-10,'#7d8288']];
  for(let i=0;i<n;i++){const [,y,c]=L[i],h=i===4?26:i===3?22:28;aP(x,c,[[-150,y],[150,y],[150,y+h],[-150,y+h]]);if(i===1)for(let k=0;k<11;k++)aE(x,'#7f7a70',-138+k*27,y+14,12,10);if(i===2)for(let k=0;k<26;k++)aE(x,'#8f8672',-144+(k*37)%290,y+6+(k*7)%18,3);if(i===4){for(let k=0;k<7;k++)aP(x,k%2?'#8b9097':'#73787e',[[-150+k*43,y+4],[-140+k*43,y-3-((k*3)%5)],[-114+k*43,y-2],[-108+k*43,y+4],[-108+k*43,y+h],[-150+k*43,y+h]]);aR(x,-166,y-12,14,h+14,2,'#5f646a');aR(x,152,y-12,14,h+14,2,'#5f646a');}}
  if(n)aT(x,L[n-1][0],0,-60,18,'#3a2c14');if(n>4){aT(x,'↘ su',-196,30,15,'#dff2fa');aT(x,'su ↙',196,30,15,'#dff2fa');}};
/* a stone with carved lines; vur = words shown in red */
ACT.rmtas=(x,a)=>{const w=a.w||400,h=a.h||150;aR(x,-w/2,-h/2,w,h,5,'#d6cebd');aR(x,-w/2+9,-h/2+9,w-18,h-18,2,'#e8e2d4');const L=String(a.yazi).split('\n'),z=a.z1||34,V=String(a.vur||'').split('|').filter(Boolean);x.font=`800 ${z}px Georgia,serif`;x.textAlign='left';L.forEach((l,i)=>{const W=l.split(' '),b=x.measureText(' ').width,t=W.reduce((p,q)=>p+x.measureText(q).width,0)+b*(W.length-1);let X=-t/2;for(const q of W){x.fillStyle=V.includes(q)?'#c8372d':'#4a4236';x.fillText(q,X,(i-(L.length-1)/2)*z*1.3+z*0.34);X+=x.measureText(q).width+b;}});if(a.t)aT(x,a.t,0,h/2+26,17);};
/* twelve Roman hours between sunrise and sunset; gun = daylight in modern hours */
ACT.rmsaat=(x,a)=>{const g=a.gun||12,d=12-g/2,X=h=>-210+(h-3.5)*24.7;aR(x,-240,-145,480,290,0,'#e9f1f5');aR(x,X(d),-20,X(d+g)-X(d),46,0,'#ffe08a');aR(x,-240,-20,X(d)+240,46,0,'#39435f');aR(x,X(d+g),-20,240-X(d+g),46,0,'#39435f');for(let i=0;i<=12;i++){const p=X(d+g*i/12);aL(x,'#7a5a1c',2,[[p,-20],[p,26]]);if(i<12&&(g>10||i%2===0))aT(x,String(i+1),(p+X(d+g*(i+1)/12))/2,10,13,'#5a4212');}for(const h of [4,8,12,16,20])aT(x,`${h}.00`,X(h),52,14);aT(x,a.t||'',0,-60,18);if(a.su){const p=(X(d+g*(a.su-1)/12)+X(d+g*a.su/12))/2;aP(x,'#c8372d',[[p-9,-40],[p+9,-40],[p,-22]]);}aE(x,'#f2b13c',0,-104,18);};
ACT.rmtavuk=(x,a)=>{const g=Math.sin((a.T||0)*2)*3;aL(x,'#d98a2a',3,[[-6,-16],[-8,0]]);aL(x,'#d98a2a',3,[[7,-16],[9,0]]);aE(x,'#f4efe2',0,-30,26,18);aP(x,'#e6dcc4',[[-20,-36],[-40,-54],[-34,-28]]);aE(x,'#f4efe2',22,-50+g,10);aP(x,'#c8372d',[[16,-59+g],[20,-66+g],[24,-60+g],[28,-65+g],[29,-57+g]]);aP(x,'#d98a2a',[[31,-51+g],[40,-48+g],[31,-46+g]]);aE(x,'#1d1d22',25,-52+g,1.8);if(a.t)aT(x,a.t,0,22,15,a.tc);};
