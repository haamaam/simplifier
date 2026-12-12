/* ── sudoku ────────────────────────────────────────────────────────────────
     sudoku  s.g the grid as a string ('.' blank), size 4, 6 or 9 (boxes 2×2, 2×3, 3×3).
             s.mode 'solve' (fill every blank) | 'find' (put the right digit in s.cell [r,c])
             | 'pick' (tap the only cell of unit s.unit where digit s.d can go; unit 'r3' 'c5' 'b2', 0-based).
             s.hl units to highlight; s.notes shows the pencil button. Wrong digits flash red.
     bot: s._ans — for find/pick the answer, for solve the solution string.            */
/*DKCORE*/
function dkBox(n){return n===4?[2,2]:n===6?[2,3]:[3,3];}
function dkUnits(n){const [br,bc]=dkBox(n),U={};for(let i=0;i<n;i++){U['r'+i]=[];U['c'+i]=[];U['b'+i]=[];}
  for(let r=0;r<n;r++)for(let c=0;c<n;c++){const b=Math.floor(r/br)*(n/bc)+Math.floor(c/bc);U['r'+r].push(r*n+c);U['c'+c].push(r*n+c);U['b'+b].push(r*n+c);}return U;}
function dkParse(g){const n=Math.round(Math.sqrt(g.length));return{n,a:[...g].map(ch=>ch==='.'?0:+ch)};}
function dkPeers(n){const U=dkUnits(n),P=[...Array(n*n)].map(()=>new Set());for(const u of Object.values(U))for(const i of u)for(const j of u)if(i!==j)P[i].add(j);return P.map(s=>[...s]);}
function dkCands(a,n,P){P=P||dkPeers(n);return a.map((v,i)=>{if(v)return[];const used=new Set(P[i].map(j=>a[j]));const c=[];for(let d=1;d<=n;d++)if(!used.has(d))c.push(d);return c;});}
function dkCount(a,n,lim){lim=lim||2;const P=dkPeers(n),b=[...a];let cnt=0,sol=null;
  const go=()=>{if(cnt>=lim)return;let best=-1,bc=null;for(let i=0;i<b.length;i++)if(!b[i]){const used=new Set(P[i].map(j=>b[j]));const c=[];for(let d=1;d<=n;d++)if(!used.has(d))c.push(d);if(!c.length)return;if(!bc||c.length<bc.length){best=i;bc=c;if(c.length===1)break;}}
    if(best<0){cnt++;if(!sol)sol=[...b];return;}for(const d of bc){b[best]=d;go();if(cnt>=lim)break;}b[best]=0;};
  go();return{cnt,sol};}
/*DKCORE-END*/
let DKSID=0;
R.sudoku=function(s){const id=++DKSID,{n,a:g0}=dkParse(s.g),P=dkPeers(n),U=dkUnits(n),[br,bc]=dkBox(n),sol=dkCount(g0,n,1).sol,mode=s.mode||'solve';
  let a=[...g0],sel=-1,notes=false,N=a.map(()=>new Set()),won=false,miss=0;
  const tgt=mode==='find'?s.cell[0]*n+s.cell[1]:mode==='pick'?U[s.unit].find(i=>sol[i]===s.d):-1;
  s._ans=mode==='solve'?sol.join(''):mode==='find'?sol[tgt]:tgt;
  const hl=new Set((s.hl||[]).flatMap(u=>U[u]||[]));if(mode==='pick')U[s.unit].forEach(i=>hl.add(i));
  stage.innerHTML=`<h2>${esc(s.q||'Sudoku')}</h2><p class="lead">${fmt(s.b||'')}</p><div class="dkg dk${n}" id="dkg" style="--n:${n}"></div>
    ${mode==='pick'?'':`<div class="dkpad dk${n}pad" style="--n:${n}">${[...Array(n)].map((_,i)=>`<button class="dkd" data-d="${i+1}">${i+1}</button>`).join('')}<button class="dkd dkx" data-d="0">Sil</button>${s.notes?`<button class="dkd dkn" id="dkn">Not al</button>`:''}</div>`}<p class="hfcue" id="dkm"></p>`;
  const draw=()=>{$('dkg').innerHTML=a.map((v,i)=>{const r=Math.floor(i/n),c=i%n,cls=['dkc'];if(g0[i])cls.push('giv');if(hl.has(i))cls.push('hl');if(i===sel)cls.push('sel');
      if(sel>=0&&a[sel]&&v===a[sel])cls.push('same');if((c+1)%bc===0&&c<n-1)cls.push('br');if((r+1)%br===0&&r<n-1)cls.push('bb');if(mode==='find'&&i===tgt)cls.push('tgt');
      const inner=v?v:N[i].size?`<span class="dknt" style="--k:${Math.ceil(Math.sqrt(n))}">${[...Array(n)].map((_,d)=>`<i>${N[i].has(d+1)?d+1:''}</i>`).join('')}</span>`:'';
      return `<button class="${cls.join(' ')}" data-i="${i}">${inner}</button>`;}).join('');
    $('dkg').querySelectorAll('.dkc').forEach(b=>b.onclick=()=>tap(+b.dataset.i));};
  const left=()=>a.filter(v=>!v).length;
  const win=t=>{won=true;cur.tot++;if(!miss)cur.ok++;cur.done++;cur.xp+=mode==='solve'?30:15;hit(!miss);upd();bar({fb:{ok:true,t:t||(miss?'Oldu':cheer()),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  const flash=(i,msg)=>{miss++;cur.combo=0;buzz();$('dkm').textContent=msg;const b=$('dkg').querySelector(`[data-i="${i}"]`);if(b){b.classList.add('bad');setTimeout(()=>b.classList.remove('bad'),700);}};
  const tap=i=>{if(won||DKSID!==id)return;
    if(mode==='pick'){if(g0[i]||a[i])return;if(!hl.has(i)){$('dkm').textContent='İşaretli bölgenin içinden seç.';return;}
      if(i===tgt){a[i]=s.d;draw();win(`${s.d} buraya gider`);}else flash(i,`${s.d} buraya gidemez: aynı satır, sütun ya da kutuda zaten ${s.d} olan bir yer var mı, bak.`);return;}
    if(g0[i]){sel=i;draw();return;}sel=i;draw();};
  const put=d=>{if(won||sel<0||g0[sel])return;
    if(notes&&d){N[sel].has(d)?N[sel].delete(d):N[sel].add(d);draw();return;}
    if(!d){a[sel]=0;draw();return;}
    const clash=P[sel].find(j=>a[j]===d);
    if(clash!=null){flash(sel,`Bu ${['satırda','sütunda','kutuda'].find((_,k)=>[Math.floor(clash/n)===Math.floor(sel/n),clash%n===sel%n,true][k])} zaten ${d} var.`);return;}
    if(sol[sel]!==d){flash(sel,'Kurala uyuyor ama bu hücrenin cevabı bu değil. Daha emin olduğun bir hücreye geç.');return;}
    a[sel]=d;N[sel].clear();P[sel].forEach(j=>N[j].delete(d));if(SOUND&&A())tok();$('dkm').textContent='';draw();
    if(mode==='find'&&sel===tgt)win();else if(mode==='find'){ }else if(!left())win('Bulmaca bitti');};
  if(mode!=='pick')stage.querySelectorAll('.dkd').forEach(b=>{if(b.id==='dkn')b.onclick=()=>{notes=!notes;b.classList.toggle('on',notes);};else b.onclick=()=>put(+b.dataset.d);});
  if(mode==='find')sel=tgt;
  draw();bar({main:{l:mode==='pick'?'Hücreye dokun':mode==='find'?'Rakamı yaz':`Boş hücreleri doldur`,dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};

HERO.sudoku={html:()=>`<div class="hdk">${'53..7....6..195....98....6.'.slice(0,9).split('').map((c,i)=>`<i>${c==='.'?'':c}</i>`).join('')}</div>`,bind:()=>{}};
