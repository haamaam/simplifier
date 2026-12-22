/* ── Greek, second part: reading real signs, small letters included ──────────
     yuoku   a sign, four readings: s.tur [{w, stil, y reading (checked against yuTok), x:[wrong…], m meaning, ex, sn}]. With sn the sign
             drives away after that many seconds (a bus). After the answer the word is taken apart letter by letter and can be heard
     yusec   signs in a place, choose where to go: s.b task, s.lev [{w, stil, m}], s.a, s.ex
   stage actors: tabela (t, stil, okn reading under it), harf (t big letter, a, b notes)                                      */
/*YUCORE*/
const YU1={α:'a',β:'v',γ:'ğ',δ:'d',ε:'e',ζ:'z',η:'i',θ:'th',ι:'i',κ:'k',λ:'l',μ:'m',ν:'n',ξ:'ks',ο:'o',π:'p',ρ:'r',σ:'s',ς:'s',τ:'t',υ:'i',φ:'f',χ:'h',ψ:'ps',ω:'o'};
const YU2={ου:'u',αι:'e',ει:'i',οι:'i',υι:'i',μπ:'b',ντ:'d',γκ:'g',γγ:'ng',τζ:'dz',τσ:'ts',αυ:'a',ευ:'e'};
const YUA={ά:'α',έ:'ε',ή:'η',ί:'ι',ό:'ο',ύ:'υ',ώ:'ω',ϊ:'ι',ΐ:'ι',ϋ:'υ'};
/* the word cut into sounds: [{t letters as written, s sound, v stressed}] */
function yuTok(w){const C=[...w].map(c=>{const l=c.toLowerCase();return {c,l:YUA[l]||l,v:'άέήίόύώΐ'.includes(l),ay:'ϊΐϋ'.includes(l)};}),o=[],un=x=>x&&'αεηιουω'.includes(x.l),ince=(x,y)=>x&&('εηιυ'.includes(x.l)||(y&&['αι','οι'].includes(x.l+y.l)&&!x.v&&!y.ay));
  for(let i=0;i<C.length;i++){const a=C[i],b=C[i+1];if(YU1[a.l]==null){o.push({t:a.c,s:a.c===' '?' ':'',sp:1});continue;}
    if(b&&a.l==='γ'&&'ιε'.includes(b.l)){const j=b.l==='ε'&&C[i+2]&&C[i+2].l==='ι'?i+2:b.l==='ι'?i+1:0;if(j&&!C[j].v&&!b.v&&un(C[j+1])){o.push({t:C.slice(i,j+1).map(x=>x.c).join(''),s:'y'});i=j;continue;}}
    const k=b&&!a.v&&!b.ay?a.l+b.l:'';if(k&&YU2[k]){let s=YU2[k];if(k==='αυ'||k==='ευ'){const n=C[i+2];s+=!n||YU1[n.l]==null||'θκξπσςτφχψ'.includes(n.l)?'f':'v';}o.push({t:a.c+b.c,s,v:b.v});i++;continue;}
    if(b&&a.l===b.l&&!un(a)){o.push({t:a.c+b.c,s:YU1[a.l]});i++;continue;}
    let s=YU1[a.l];if(a.l==='γ'&&ince(b,C[i+2]))s='y';if(a.l==='σ'&&b&&'βγδμ'.includes(b.l))s='z';o.push({t:a.c,s,v:a.v});}
  return o;}
const yuOku=w=>yuTok(w).map(x=>x.s).join('');
/*YUCORE-END*/
const YUS={mavi:['#1c4f9c','#fff'],yesil:['#1c7a45','#fff'],kahve:['#6a4424','#fff6e0'],beyaz:['#fdfcf7','#1d1d22'],mermer:['#e9e5da','#5a544a'],otobus:['#15171c','#ffb52e'],ilac:['#ffffff','#1a6a8a'],kirmizi:['#b3261e','#fff']};
const yuTab=(w,st)=>{const [b,c]=YUS[st||'mavi'];return `<div class="yut ${st||'mavi'}${w.length>12?' uz':''}" style="background:${b};color:${c}"><span lang="el">${esc(w)}</span></div>`;};
const yuParca=w=>`<div class="yup">${yuTok(w).map(x=>x.sp?'<span class="b"></span>':`<span class="${[...x.t].length>1?'di':''}${x.v?' v':''}"><b lang="el">${esc(x.t)}</b><i>${esc(x.s)}</i></span>`).join('')}</div>`;
const yuSes=w=>`<button class="krsp" id="yus">🔊 Dinle</button>`;
R.yuoku=function(s){s._bit=0;let i=0,yan=0;const show=()=>{const q=s.tur[i],o=[q.y,...q.x],ix=shuffle(idx(o.length)),son=i===s.tur.length-1;let bas=false;
    stage.innerHTML=`<p class="kicker">${i+1} / ${s.tur.length}</p>`+ktBasla(s)+`<div id="yug" class="yug">${q.sn?`<div class="yub"><button class="mzl" id="yuh">Hazırım</button></div>`:yuTab(q.w,q.stil)}</div><div id="yud"></div><div class="opts">${ix.map(k=>`<button class="opt" data-k="${k}"${q.sn?' disabled':''}>${esc(o[k])}</button>`).join('')}</div>`;
    if(q.sn)$('yuh').onclick=()=>{$('yug').innerHTML=yuTab(q.w,q.stil);const e=$('yug').firstChild;stage.querySelectorAll('.opt').forEach(b=>b.disabled=false);tmo=setTimeout(()=>{if(!bas&&document.body.contains(e))e.classList.add('git');},q.sn*1000);};
    bar({main:{l:q.sn?'Tabelayı oku':'Nasıl okunur?',dis:true,on:()=>{}}});
    const sec=k=>{if(bas)return;bas=true;const ok=k===0;stage.querySelectorAll('.opt').forEach(b=>{b.disabled=true;if(+b.dataset.k===0)b.classList.add('right');else if(+b.dataset.k===k)b.classList.add('wrong');});if(!ok){yan++;buzz();}
      $('yug').innerHTML=yuTab(q.w,q.stil);$('yud').innerHTML=yuParca(q.w)+`<p class="krmean"><b>${esc(q.m)}</b> ${yuSes(q.w)}</p>`;$('yus').onclick=()=>speak(q.w.toLowerCase(),'el-GR');const x=fmt(q.ex||''),t=ok?`${q.y}: ${esc(q.m)}`:'Doğrusu: '+esc(q.y);
      if(son)ktBit(s,yan<=Math.floor(s.tur.length/3),t,x);else{if(ok)ding(1);bar({fb:{ok,t,x},main:{l:'Sıradaki',on:()=>{i++;show();}}});}};
    stage.querySelectorAll('.opt').forEach(b=>b.onclick=()=>sec(+b.dataset.k));s._sec=sec;};s._auto=()=>{i=s.tur.length-1;show();s._sec(0);if(s._bit&&yan)yan=0;};show();};
R.yusec=function(s){s._bit=0;let n=0;stage.innerHTML=ktBasla(s)+`<div class="yul">${shuffle(idx(s.lev.length)).map(i=>`<button data-i="${i}">${yuTab(s.lev[i].w,s.lev[i].stil)}</button>`).join('')}</div><div id="yud"></div>`;bar({main:{l:'Tabelaya dokun',dis:true,on:()=>{}}});
  const sec=i=>{if(s._bit)return;const L=s.lev[i],ok=i===s.a;stage.querySelector(`.yul [data-i="${i}"]`).classList.add(ok?'ok':'no');if(ok){$('yud').innerHTML=yuParca(L.w);ktBit(s,n<1,`${yuOku(L.w)}: ${esc(L.m)}`,'');}else{n++;buzz();$('yud').innerHTML=yuParca(L.w)+`<p class="krmean">Burası <b>${esc(L.m)}</b>.</p>`;}};
  stage.querySelectorAll('.yul button').forEach(b=>b.onclick=()=>sec(+b.dataset.i));s._auto=()=>sec(s.a);};
ACT.tabela=(x,a)=>{const [b,c]=YUS[a.stil||'mavi'],z=a.z1||34,L=String(a.t).split('\n'),w=a.w||Math.max(...L.map(q=>q.length))*z*0.74+40,h=L.length*z*1.2+26;aR(x,-w/2,-h/2,w,h,10,b);x.strokeStyle=a.stil==='beyaz'||a.stil==='ilac'||a.stil==='mermer'?'#b9b2a2':'rgba(255,255,255,.7)';x.lineWidth=2.5;x.stroke();L.forEach((q,i)=>aT(x,q,0,(i-(L.length-1)/2)*z*1.2+z*0.36,z,c));if(a.okn)aT(x,a.okn,0,h/2+30,22,'#b85a00');};
ACT.harf=(x,a)=>{aT(x,a.t,0,0,a.z1||92,a.c||'#1c4f9c');if(a.a)aT(x,a.a,0,38,a.z2||24,'#b85a00');if(a.b)aT(x,a.b,0,64,15,'#6b645c');};
/* the ox head turning into Α: a.u 0 head, 1 letter */
ACT.okuz=(x,a)=>{const g=(a.u??0)*Math.PI;x.save();x.rotate(g);x.strokeStyle=a.c||'#1d1d22';x.lineWidth=10;x.lineCap='round';x.lineJoin='round';x.beginPath();x.moveTo(-44,-66);x.lineTo(0,44);x.lineTo(44,-66);x.stroke();x.beginPath();x.moveTo(-31,-24);x.lineTo(31,-24);x.stroke();if(!(a.u>0.05)){aE(x,'#1d1d22',-11,-8,4);aE(x,'#1d1d22',11,-8,4);}x.restore();if(a.t)aT(x,a.t,0,a.ty??98,18,'#6b645c');};
