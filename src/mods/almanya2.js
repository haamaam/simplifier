/* ── Germany after the war, second module (AL) ──
     alarama   tracing service: which card is the child in the mother's letter: s.tur [{b, m letter, k [[name, age, eyes, mark, memory], …] first is right, x [why not …], ex}]
     albutce   a guest worker's plan: s.tur [{b, ucret per hour, gider, gonMin, hedef DM, yil, mesMax, ex}]
     alyirtik  put a torn page back together: s.tur [{b, sat [lines], q, o [options, first right], ip, ex}]
     albalon   sew a hot-air balloon: s.tur [{b, kg people, ek burner and basket kg, bas, ex}]
     alkur     which rate for the old money in 1990? no right answer: s.ex
   Simplified models.                                                                                        */
/*ALCORE*/
const alBirik=(q,gon,mes)=>q.ucret*173+q.ucret*1.25*4.33*mes-q.gider-gon;
const alYil=(q,gon,mes)=>{const b=alBirik(q,gon,mes);return b>0?q.hedef/b/12:99;};
const alAlan=v=>4.84*Math.pow(v,2/3);
/* night air 8 °C; lift in kg */
const alKal=(v,t)=>(353/281-353/(t+273))*v;
const alAgir=(q,v)=>q.kg+q.ek+alAlan(v)*0.12;
const alSon=(q,v,t)=>t>100?'eridi':alAlan(v)>1350?'kumas':alKal(v,t)<alAgir(q,v)*1.1?'agir':'uctu';
/* rate 1–4 old marks for one new: wage kept, factories alive, people leaving a year (thousand) */
const alKur=r=>({maas:Math.round(1300/r/10)*10,fab:Math.round(18+22*(r-1)),goc:Math.round((350+420*(r-1))/10)*10});
/*ALCORE-END*/
const alSira=(n,k)=>[...Array(n).keys()].sort((a,b)=>((a*5+k*3+2)%7)-((b*5+k*3+2)%7)||a-b);

R.alarama=s=>gkTurlu(s,(t,i,o)=>{let sec=-1,tries=0,bit=false;const E={};
  stage.innerHTML=gkBas(s,t,i)+`<blockquote class="alm">${fmt(t.m)}</blockquote><div class="alg">${alSira(t.k.length,i).map(k=>`<button data-k="${k}" aria-pressed="false"><b>${esc(t.k[k][0])}</b><span>${esc(t.k[k][1])}</span><span>${esc(t.k[k][2])}</span><span>${esc(t.k[k][3])}</span><em>${esc(t.k[k][4])}</em></button>`).join('')}</div>`;
  const kur=()=>bar({main:{l:sec<0?'Bir kart seç':'Bu çocuk',dis:sec<0,on:()=>{if(bit)return;tries++;if(sec===0){bit=true;return o.bitti(t,tries,t.k[0][0]);}E[sec]=1;const b=stage.querySelector(`.alg [data-k="${sec}"]`);b.classList.add('yok');nkYanlis(tries,'Bu değil',t.x[sec-1],()=>{sec=-1;kur();});}}});
  stage.querySelectorAll('.alg button').forEach(b=>b.onclick=()=>{if(bit||E[b.dataset.k])return;sec=+b.dataset.k;stage.querySelectorAll('.alg button').forEach(q=>q.setAttribute('aria-pressed',q===b));kur();});
  kur();s._coz=()=>{if(!bit){bit=true;o.bitti(t,1,t.k[0][0]);}};});

R.albutce=s=>gkTurlu(s,(t,i,o)=>{let gon=t.gonMin+(t.gonBas||0),mes=0,tries=0,bit=false;const tl=n=>Math.round(n).toLocaleString('tr-TR');
  stage.innerHTML=gkBas(s,t,i)+nkCiz(170,'Ayın parası nereye gidiyor')+ttKay('ag1','Memlekete',t.gonMin,t.gonMin+300,10,gon,v=>v+' mark')+ttKay('ag2','Haftada fazla mesai',0,24,1,0,v=>`${v} saat`)+nkKutu([['al1','Ayda artan'],['al2','Hedefe kalan']]);
  const yz=()=>{const b=alBirik(t,gon,mes),y=alYil(t,gon,mes);nkYaz('al1',`${tl(b)} mark`,b<=0?'kotu':'');nkYaz('al2',y>40?'40 yıldan çok':`${y.toFixed(1).replace('.',',')} yıl`,y<=t.yil?'iyi':'kotu');};
  ttOn('ag1',v=>{if(bit)return;gon=v;$('ag1o').textContent=v+' mark';yz();});ttOn('ag2',v=>{if(bit)return;mes=v;$('ag2o').textContent=`${v} saat`;yz();});
  const kur=()=>bar({main:{l:'Bu planla yaşa',on:()=>{if(bit)return;tries++;const y=alYil(t,gon,mes);if(mes>t.mesMax)return nkYanlis(tries,`Haftada ${40+mes} saat`,'Üçüncü ayda pres makinesinde uyukladın, elini kaptırıyordun. Mesaiyi **azalt**.',kur);if(y>t.yil)return nkYanlis(tries,`${y>40?'Hiç bitmiyor':y.toFixed(1).replace('.',',')+' yıl'}`,`Hedefin en çok **${t.yil} yıl**. Biraz mesai ekle; memlekete giden de sınırlı kalsın.`,kur);bit=true;o.bitti(t,tries,`${tl(t.hedef)} mark, ${y.toFixed(1).replace('.',',')} yılda`);}}});
  nkDongu((dt,x)=>{aR(x,0,0,480,170,0,'#f3ece0');const g=t.ucret*173,m=t.ucret*1.25*4.33*mes,T=g+m,L=[['yaşamak',t.gider,'#7f9bb8'],['memleket',gon,'#e0a030'],['biriken',Math.max(0,T-t.gider-gon),'#4f9a5a']],W=440/Math.max(T,t.gider+gon);aT(x,`Eline geçen: ${tl(T)} mark`,240,30,18,'#1d1514');let X=20;for(const[a,v,c]of L){const w=v*W;aR(x,X,50,Math.max(0,w-3),52,6,c);if(w>62)aT(x,a,X+w/2-1,73,14,'#fff');if(w>40)aT(x,tl(v),X+w/2-1,92,14,'#fff');X+=w;}aT(x,`hedef: ${tl(t.hedef)} mark`,240,142,16,'#6b4a2a');});
  yz();kur();s._coz=()=>{if(!bit){for(let m=0;m<=t.mesMax;m++)if(alYil(t,t.gonMin,m)<=t.yil){gon=t.gonMin;mes=m;break;}bit=true;o.bitti(t,1,'Çözüldü');}};});

R.alyirtik=s=>gkTurlu(s,(t,i,o)=>{const n=t.sat.length;let D=alSira(n,i+1),sec=-1,tries=0,faz=0,bit=false;if(D.every((v,k)=>v===k))D.reverse();
  const ciz=()=>{stage.innerHTML=gkBas(s,t,i)+`<div class="aly${faz?' tam':''}">${D.map((v,k)=>`<button data-k="${k}" class="${k===sec?'on':''}" ${faz?'disabled':''}>${esc(t.sat[v])}</button>`).join('')}</div>`+(faz?`<p class="lead">${fmt(t.q)}</p><div class="dfb">${alSira(t.o.length,i).map(k=>`<button class="toggle" data-o="${k}">${esc(t.o[k])}</button>`).join('')}</div>`:'<p class="elf">İki şeride sırayla dokun: yer değiştirirler.</p>');
    stage.querySelectorAll('.aly button').forEach(b=>b.onclick=()=>{const k=+b.dataset.k;if(sec<0)sec=k;else{[D[sec],D[k]]=[D[k],D[sec]];sec=-1;}if(D.every((v,q)=>v===q)){faz=1;ding(1);}ciz();});
    stage.querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>{if(bit)return;tries++;if(b.dataset.o==='0'){bit=true;b.setAttribute('aria-pressed','true');return o.bitti(t,tries,t.o[0]);}nkYanlis(tries,'Tekrar oku',t.ip,ciz);});
    bar({main:{l:faz?'Cevaba dokun':'Kâğıdı birleştir',dis:true,on:()=>{}}});};
  ciz();s._coz=()=>{if(!bit){D=[...Array(n).keys()];faz=1;ciz();bit=true;o.bitti(t,1,t.o[0]);}};});

const ALB={agir:['Yerden kesilmedi','Kaldırma ağırlıktan az. **Daha büyük** balon ya da **daha sıcak** hava gerek.'],eridi:['Kumaş eriyor','Naylon 100 derecenin üstünde yumuşar, dikişler açılır. Alevi kıs, gerekirse balonu büyüt.'],kumas:['Tezgâhtar şüphelendi','Bir dükkândan bu kadar kumaş alınmaz: 1.350 metrekareyi geçme. Balonu küçült, havayı ısıt.']};
R.albalon=s=>gkTurlu(s,(t,i,o)=>{let v=t.bas,h=70,tries=0,bit=false,u=0,kos=0;
  stage.innerHTML=gkBas(s,t,i)+nkCiz(205,'Gece, orman açıklığı ve balon')+ttKay('ab1','Balonun hacmi',800,5600,100,v,q=>q.toLocaleString('tr-TR')+' m³')+ttKay('ab2','İçindeki hava',50,120,2,h,q=>q+' °C')+nkKutu([['ab3','Kaldırır'],['ab4','Ağırlık'],['ab5','Kumaş']]);
  const yz=()=>{const k=alKal(v,h),a=alAgir(t,v),m=alAlan(v);nkYaz('ab3',Math.round(k)+' kg',k>=a*1.1?'iyi':'kotu');nkYaz('ab4',Math.round(a)+' kg');nkYaz('ab5',`${Math.round(m).toLocaleString('tr-TR')} m²`,m>1350?'kotu':'');};
  ttOn('ab1',q=>{if(bit||kos)return;v=q;$('ab1o').textContent=q.toLocaleString('tr-TR')+' m³';yz();});ttOn('ab2',q=>{if(bit||kos)return;h=q;$('ab2o').textContent=q+' °C';yz();});
  const kur=()=>bar({main:{l:'Alevi yak',on:()=>{if(bit||kos)return;const r=alSon(t,v,h);if(r==='uctu'){kos=1;u=0;bar({main:{l:'Yükseliyor',dis:true,on:()=>{}}});return;}tries++;nkYanlis(tries,ALB[r][0],ALB[r][1],kur);}}});
  nkDongu((dt,x,T)=>{if(kos&&!bit){u+=dt/3.4;if(u>=1){u=1;bit=true;tries++;o.bitti(t,tries,'Sınırı aştı');}}if(bit)u=1;aR(x,0,0,480,230,0,'#1a2340');for(let k=0;k<22;k++)aE(x,'rgba(255,255,255,.55)',(k*97)%480,(k*41)%120,1.2);aP(x,'#16301f',[[0,190],[60,176],[130,188],[210,178],[290,190],[370,176],[480,188],[480,230],[0,230]]);aL(x,'#c9ced6',4,[[330,178],[330,206]]);aL(x,'#c9ced6',4,[[312,182],[348,182]]);aT(x,'sınır',330,222,13,'#dfe6ea');for(const q of[300,362]){const a=Math.sin(T*0.6+q)*0.5;x.globalAlpha=0.13;aP(x,'#fff6c0',[[q,184],[q+Math.sin(a-0.12)*230,184-Math.cos(a-0.12)*230],[q+Math.sin(a+0.12)*230,184-Math.cos(a+0.12)*230]]);x.globalAlpha=1;}
    const R=14+Math.cbrt(v)*2.1,X=110+u*300,Y=186-Math.sin(Math.min(1,u)*Math.PI)*Math.max(20,150-R*2.6)-(u>0&&u<1?6:0),D=['#d9a93a','#b5483a','#5b7fae','#4f8a6a'];x.save();x.translate(X,Y);const g=4;for(let k=g;k>0;k--){aE(x,D[k-1],0,-R*1.25-14,R*k/g,R*1.08);}aP(x,D[1],[[-R*0.55,-R*0.42-10],[R*0.55,-R*0.42-10],[7,-9],[-7,-9]]);aL(x,'#e9e2d0',1.4,[[-7,-9],[-9,4]]);aL(x,'#e9e2d0',1.4,[[7,-9],[9,4]]);aR(x,-12,0,24,8,2,'#8a6a42');const al=(h-50)/70;aP(x,'#ffb347',[[-4,-2],[4,-2],[Math.sin(T*18)*2,-8-al*16]]);for(let k=0;k<Math.min(8,Math.round(t.kg/63));k++)aE(x,'#e8b48c',-9+k*2.7,-2,2.4);x.restore();});
  yz();kur();s._coz=()=>{if(!bit){for(let q=800;q<=5600;q+=100)if(alSon(t,q,96)==='uctu'){v=q;h=96;break;}bit=true;o.bitti(t,1,'Çözüldü');}};});

R.alkur=s=>{let r=2,G=new Set([2]),bit=false;const f=q=>q.toFixed(1).replace('.',',').replace(',0','');
  stage.innerHTML=ktBasla(s)+nkCiz(210,'Seçtiğin kurun üç sonucu')+ttKay('ak1','1 Batı markı kaç Doğu markı?',1,4,0.5,2,q=>f(q))+'<p class="elf" id="akt"></p>';
  const kur=()=>{$('akt').textContent=G.size<3?`En az üç ayrı kuru dene (${G.size} / 3).`:'Üçü birden iyi olan bir yer var mı? Yoksa hangisinden vazgeçersin?';bar({main:{l:G.size<3?'Kaydırıp dene':`Kararım: 1’e ${f(r)}`,dis:G.size<3,on:()=>{if(bit)return;bit=true;cur.done++;cur.xp+=25;upd();bar({fb:{ok:true,t:r<=1.5?'Hükümet de buna yakın karar verdi':'Hükümet başka karar verdi',x:fmt(s.ex)},main:{l:'Devam',on:next}});}}});};
  ttOn('ak1',q=>{if(bit)return;r=q;G.add(q);$('ak1o').textContent=f(q);kur();});
  nkDongu((dt,x)=>{aR(x,0,0,480,210,0,'#f3ece0');const K=alKur(r);[['Doğudaki maaş',K.maas/1300,`${K.maas.toLocaleString('tr-TR')} mark`,K.maas>=850],['Ayakta kalan fabrika',K.fab/100,`%${K.fab}`,K.fab>=55],['Yılda batıya taşınan',K.goc/1700,`${K.goc>=1000?(K.goc/1000).toFixed(1).replace('.',',')+' milyon':K.goc+' bin'}`,K.goc<=560]].forEach(([a,u,d,iyi],k)=>{const Y=22+k*62;aT(x,a,20,Y+8,15,'#4a463e','left');aR(x,20,Y+16,330,24,6,'#e2d8c6');aR(x,20,Y+16,Math.max(6,330*Math.min(1,u)),24,6,iyi?'#4f9a5a':'#c8553d');aT(x,d,362,Y+34,16,'#1d1514','left');});});
  kur();s._auto=()=>{if(!bit){bit=true;cur.done++;upd();bar({fb:{ok:true,t:'Karar',x:fmt(s.ex)},main:{l:'Devam',on:next}});}};};

/* small East German car from the side, origin on the road */
ACT.altrabi=(x,a)=>{const c=a.c||'#9fc0c9';if(a.duman)for(let i=0;i<4;i++){const u=((a.T||0)*0.5+i/4)%1;aE(x,`rgba(120,120,130,${0.45*(1-u)})`,-66-u*36,-14-u*14,5+u*9);}aP(x,c,[[-60,-14],[-60,-36],[-40,-40],[-28,-60],[18,-60],[32,-40],[58,-36],[62,-14]]);aP(x,'#dbe8f0',[[-34,-41],[-25,-56],[-6,-56],[-6,-41]]);aP(x,'#dbe8f0',[[-1,-41],[-1,-56],[15,-56],[26,-41]]);aE(x,'#fff3c4',58,-29,4);aL(x,'#c9ced6',3,[[-62,-16],[64,-16]]);for(const X of[-36,36]){aE(x,'#23262c',X,-11,12);aE(x,'#c9ced6',X,-11,6);}if(a.t)aT(x,a.t,0,20,15,a.tc);};
/* the round little car, origin on the road */
ACT.albocek=(x,a)=>{const c=a.c||'#6b7050';x.fillStyle=c;x.beginPath();x.moveTo(-62,-12);x.bezierCurveTo(-62,-46,-38,-62,-6,-62);x.bezierCurveTo(14,-62,22,-52,26,-40);x.bezierCurveTo(48,-40,62,-30,64,-12);x.closePath();x.fill();x.fillStyle='#dbe8f0';x.beginPath();x.moveTo(-34,-40);x.bezierCurveTo(-28,-52,-18,-56,-8,-56);x.lineTo(-8,-40);x.closePath();x.fill();x.beginPath();x.moveTo(-3,-56);x.bezierCurveTo(8,-56,15,-50,19,-40);x.lineTo(-3,-40);x.closePath();x.fill();aL(x,'rgba(0,0,0,.25)',2,[[-5,-38],[-5,-14]]);aE(x,'#fff3c4',56,-28,5);aL(x,'#c9ced6',3,[[-30,-12],[26,-12]]);for(const X of[-40,42]){x.fillStyle=c;x.beginPath();x.arc(X,-14,19,Math.PI,0);x.fill();x.strokeStyle='rgba(0,0,0,.25)';x.lineWidth=1.5;x.stroke();aE(x,'#23262c',X,-12,12);aE(x,'#c9ced6',X,-12,6);}if(a.t)aT(x,a.t,0,20,15,a.tc);};
