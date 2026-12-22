/* ── İskambil (KG) ──────────────────────────────────────────────────────────
     Cards are strings: suit S H D C (maça kupa karo sinek) + rank A 2..10 J Q K, e.g. "H10", "SQ".
     W.kgfig  card rows for info cards: s.rows [{l,c:[card|'~emoji|label'],dim:[i..],hi:[i..]}]
     kgout    count the outs: s.hand (+ s.board, s.gone) are seen; s.need patterns "H*" (all hearts),
              "*7" (all sevens), "SA" (one card). The learner taps every unseen card that helps on a 4×13
              grid (a suit or rank header toggles its whole row or column). Pass: exactly the outs.
              Feedback gives outs / unseen as the chance of drawing one next.
     kgpis    pişti, laying onto an empty table: s.hand (4 cards), s.seen (cards already played). The
              opponent can only take your card with the same rank (or a jack, which is the same risk for every
              card), so the safest card is the rank with the fewest copies still unaccounted for. Jacks never.
     kgtrick  one trick: s.table cards already played in order (lead first), s.trump suit or null, s.hand.
              s.rule 'basic' = follow suit if you can; 'batak' = also trump when void, and beat the trick
              if you can. s.goal 'cheap' = win as cheaply as possible, or throw the lowest if you can't;
              'lose' = don't take it; throw the highest card that still loses.
     All three are deterministic; the answer is a set of equally good cards.
     bot: s._auto()                                                                                         */
/*KGCORE*/
const KGS='SHDC',KGR=['A','2','3','4','5','6','7','8','9','10','J','Q','K'];
function kgDeck(){const d=[];for(const s of KGS)for(const r of KGR)d.push(s+r);return d;}
const kgRank=c=>c.slice(1),kgSuit=c=>c[0];
function kgVal(c){const i=KGR.indexOf(kgRank(c));return i===0?14:i+1;}
function kgOk(c){return typeof c==='string'&&KGS.includes(c[0])&&KGR.includes(c.slice(1));}
function kgSeen(s){return [...(s.hand||[]),...(s.board||[]),...(s.gone||[])];}
function kgOuts(s){const seen=new Set(kgSeen(s));
  return kgDeck().filter(c=>!seen.has(c)&&(s.need||[]).some(p=>(p[0]==='*'||p[0]===c[0])&&(p.slice(1)==='*'||p.slice(1)===kgRank(c))));}
function kgPisLeft(s,c){const r=kgRank(c);return 4-[...(s.seen||[]),...s.hand].filter(x=>kgRank(x)===r).length;}
function kgPisAns(s){const cand=s.hand.filter(c=>kgRank(c)!=='J');const m=Math.min(...cand.map(c=>kgPisLeft(s,c)));return cand.filter(c=>kgPisLeft(s,c)===m);}
function kgBeats(a,b,lead,tr){if(a[0]===b[0])return kgVal(a)>kgVal(b);if(tr&&a[0]===tr)return true;if(tr&&b[0]===tr)return false;return false;}
function kgWin(cards,tr){const lead=cards[0][0];let w=0;for(let i=1;i<cards.length;i++)if(kgBeats(cards[i],cards[w],lead,tr))w=i;return w;}
const kgTakes=(s,c)=>kgWin([...s.table,c],s.trump)===s.table.length;
function kgLegal(s){const lead=s.table[0][0],f=s.hand.filter(c=>c[0]===lead);let L=f.length?f:s.hand;
  if(s.rule==='batak'){if(!f.length&&s.trump){const t=s.hand.filter(c=>c[0]===s.trump);if(t.length)L=t;}
    const w=L.filter(c=>kgTakes(s,c));if(w.length)L=w;}
  return L;}
function kgTrickAns(s){const L=kgLegal(s);
  if(s.goal==='lose'){const lo=L.filter(c=>!kgTakes(s,c));if(!lo.length)return [];const m=Math.max(...lo.map(kgVal));return lo.filter(c=>kgVal(c)===m);}
  const w=L.filter(c=>kgTakes(s,c)),pool=w.length?w:L,m=Math.min(...pool.map(kgVal));return pool.filter(c=>kgVal(c)===m);}
/*KGCORE-END*/
const KGSY={S:'♠',H:'♥',D:'♦',C:'♣'},KGSN={S:'maça',H:'kupa',D:'karo',C:'sinek'};
const kgRed=c=>c[0]==='H'||c[0]==='D';
const kgName=c=>KGSN[c[0]]+' '+({A:'as',J:'vale',Q:'kız',K:'papaz'}[kgRank(c)]||kgRank(c));
const kgTxt=c=>`<b class="kgt${kgRed(c)?' r':''}">${kgRank(c)}${KGSY[c[0]]}</b>`;
function kgCard(c,cls=''){if(c[0]==='~'){const [e,l]=c.slice(1).split('|');return `<span class="kgc kgx ${cls}"><i>${e}</i>${l?`<small>${esc(l)}</small>`:''}</span>`;}
  return `<span class="kgc kgi ${cls}" data-c="${c}" role="img" aria-label="${kgName(c)}" style="background-image:url(${kkUrl(c)})"></span>`;}
const kgFin=(s,ok,tries,t)=>{if(!ok)return false;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return true;};
const kgMiss=(tries,t,x,check)=>{if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t,x},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};

W.kgfig={top:true,html:s=>`<div class="kgfig">${(s.rows||[]).map(r=>`<div class="kgrow">${r.l?`<span class="kgl">${esc(r.l)}</span>`:''}<div class="kgcs">${r.c.map((c,i)=>kgCard(c,((r.dim||[]).includes(i)?'dim ':'')+((r.hi||[]).includes(i)?'hi':''))).join('')}</div></div>`).join('')}</div>`,bind:()=>{}};

R.kgout=function(s){const outs=new Set(kgOuts(s)),seen=new Set(kgSeen(s)),unseen=52-seen.size;let on=new Set(),tries=0,done=false;s._ans=[...outs];
  const row=(l,cs)=>cs&&cs.length?`<div class="kgrow"><span class="kgl">${l}</span><div class="kgcs">${cs.map(c=>kgCard(c)).join('')}</div></div>`:'';
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <div class="kgfig">${row('Elin',s.hand)}${row(s.boardL||'Masada',s.board)}</div>
    <div class="kggrid" id="kggrid"></div><div class="kgcnt" id="kgcnt"></div>`;
  const draw=()=>{$('kggrid').innerHTML=`<span></span>${KGR.map(r=>`<button class="kgh" data-r="${r}">${r}</button>`).join('')}`+
      [...KGS].map(su=>`<button class="kgh kgsu${su==='H'||su==='D'?' r':''}" data-s="${su}">${KGSY[su]}</button>`+KGR.map(r=>{const c=su+r,sn=seen.has(c);
        return `<button class="kgg${su==='H'||su==='D'?' r':''}${sn?' seen':''}${on.has(c)?' on':''}${done&&outs.has(c)?' out':''}" data-c="${c}" ${sn||done?'disabled':''}>${sn?'·':r}</button>`;}).join('')).join('');
    $('kgcnt').innerHTML=`Seçtiğin: <b>${on.size}</b> kart · görmediğin: <b>${unseen}</b> kart`;
    stage.querySelectorAll('.kgg').forEach(b=>b.onclick=()=>{const c=b.dataset.c;on.has(c)?on.delete(c):on.add(c);draw();});
    stage.querySelectorAll('.kgh').forEach(b=>b.onclick=()=>{if(done)return;const cs=kgDeck().filter(c=>!seen.has(c)&&(b.dataset.s?c[0]===b.dataset.s:kgRank(c)===b.dataset.r));
      const all=cs.every(c=>on.has(c));cs.forEach(c=>all?on.delete(c):on.add(c));draw();});};
  const check=()=>{tries++;const miss=[...outs].filter(c=>!on.has(c)),extra=[...on].filter(c=>!outs.has(c));
    if(kgFin(s,!miss.length&&!extra.length,tries,`${outs.size} kart işine yarar: ${outs.size}/${unseen} ≈ %${Math.round(outs.size/unseen*100)}`)){done=true;draw();return;}
    kgMiss(tries,extra.length?`${extra.length} kart işine yaramıyor`:`${miss.length} kartı atladın`,extra.length?`Örneğin ${kgName(extra[0])} gelirse ne olur? Hedefe bir daha bak.`:'Görmediğin her kart desteden gelebilir. Satır başındaki renk ya da sütun başındaki sayı, o satırı ya da sütunu tek seferde seçer.',check);};
  draw();bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{on=new Set(outs);draw();check();};};

R.kgpis=function(s){const ans=new Set(kgPisAns(s)),seen=new Set(s.seen||[]);let pick=null,tries=0,done=false;s._ans=[...ans];
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <div class="kglbl">Oynanmış kartlar <small>(${seen.size})</small></div><div class="kggrid sm" id="kgpg"></div>
    <div class="kglbl">Elin: masaya ne atarsın?</div><div class="kghand" id="kgph"></div>`;
  $('kgpg').innerHTML=`<span></span>${KGR.map(r=>`<b class="kgh">${r}</b>`).join('')}`+[...KGS].map(su=>`<b class="kgh kgsu${su==='H'||su==='D'?' r':''}">${KGSY[su]}</b>`+KGR.map(r=>{const c=su+r,mine=s.hand.includes(c);
    return `<i class="kgg${su==='H'||su==='D'?' r':''}${seen.has(c)?' gone':mine?' mine':''}">${seen.has(c)?r:mine?r:''}</i>`;}).join('')).join('');
  const draw=()=>{$('kgph').innerHTML=s.hand.map(c=>`<button class="kgpick${pick===c?' on':''}" data-c="${c}" ${done?'disabled':''}>${kgCard(c)}${done?`<small>rakipte ≤ ${kgPisLeft(s,c)}</small>`:''}</button>`).join('');
    stage.querySelectorAll('.kgpick').forEach(b=>b.onclick=()=>{pick=b.dataset.c;draw();});};
  const check=()=>{if(!pick)return;tries++;const left=kgPisLeft(s,pick);
    if(kgFin(s,ans.has(pick),tries,`${kgName(pick)}: rakipte en fazla ${left} tane olabilir`)){done=true;draw();return;}
    const best=[...ans][0];
    kgMiss(tries,kgRank(pick)==='J'?'Valeyi boş masaya harcama':`Rakipte ${left} tane ${kgRank(pick)} olabilir`,kgRank(pick)==='J'?'Vale yerdeki her şeyi alır; boş masaya atılan vale hiçbir şey almaz.':`Bir sayıdan 4 tane var. Oynanmışları ve kendi elindekileri say: ${kgRank(best)} için rakipte en fazla ${kgPisLeft(s,best)} tane kalıyor.`,check);};
  draw();bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{pick=[...ans][0];draw();check();};};

R.kgtrick=function(s){const ans=new Set(kgTrickAns(s)),legal=new Set(kgLegal(s)),who=s.who||['Sol','Karşı','Sağ'].slice(-s.table.length);let pick=null,tries=0,done=false;s._ans=[...ans];
  const lead=s.table[0][0];
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <div class="kginfo">${s.trump?`<span>Koz: <b class="kgt${s.trump==='H'||s.trump==='D'?' r':''}">${KGSY[s.trump]} ${KGSN[s.trump]}</b></span>`:'<span>Koz yok</span>'}<span>İstenen renk: <b class="kgt${lead==='H'||lead==='D'?' r':''}">${KGSY[lead]} ${KGSN[lead]}</b></span></div>
    <div class="kgtable" id="kgtb"></div><div class="kglbl">Elin</div><div class="kghand" id="kgth"></div>`;
  const draw=()=>{const cards=pick&&done?[...s.table,pick]:s.table,w=kgWin(cards,s.trump);
    $('kgtb').innerHTML=cards.map((c,i)=>`<div class="kgtc${i===w?' win':''}">${kgCard(c)}<small>${i<s.table.length?esc(who[i]||''):'Sen'}${i===w?' · alıyor':''}</small></div>`).join('');
    $('kgth').innerHTML=s.hand.map(c=>`<button class="kgpick${pick===c?' on':''}" data-c="${c}" ${done?'disabled':''}>${kgCard(c)}</button>`).join('');
    stage.querySelectorAll('.kgpick').forEach(b=>b.onclick=()=>{pick=b.dataset.c;draw();});};
  const check=()=>{if(!pick)return;tries++;const c=pick,takes=kgTakes(s,c),f=s.hand.some(x=>x[0]===lead);
    if(kgFin(s,ans.has(c),tries,s.goal==='lose'?`${kgName(c)} kaybeder ve büyük bir karttan kurtuldun`:takes?`${kgName(c)} eli alır, büyükler elinde kalır`:`Bu eli alamıyordun; ${kgName(c)} en ucuz kayıp`)){done=true;draw();return;}
    let t,x;
    if(!legal.has(c)){if(f&&c[0]!==lead){t='Renge uymak zorunlu';x=`İstenen renk ${KGSN[lead]}. Elinde ${KGSN[lead]} varken başka renk atamazsın.`;}
      else if(s.rule==='batak'&&!f&&s.trump&&c[0]!==s.trump){t='Koz atmak zorunlu';x=`Elinde ${KGSN[lead]} yok ama koz var. Batakta bu durumda koz atılır.`;}
      else{t='Büyütmek zorunlu';x='Elinde bu eli alabilecek bir kart var. Batakta alabiliyorsan almak zorundasın.';}}
    else if(s.goal==='lose'){t=takes?'Bu kart eli alır':'Daha büyüğünü atabilirsin';x=takes?'Şu an yerde kazanan karttan büyük. Bu oyunda aldığın el ceza puanı getirir.':'Bu kart da kaybeder; ama elinde kaybedecek daha büyük bir kart var. Büyükleri tehlikesizken elden çıkar.';}
    else{const anyWin=[...legal].some(x=>kgTakes(s,x));
      t=takes?'Gereğinden büyük':anyWin?'Bu kart eli almıyor':'Daha küçüğünü at';
      x=takes?'Daha küçük bir kartın da bu eli alıyor. Büyük kartı sonraki eller için sakla.':anyWin?'Yerde kazanan karttan küçük. Elinde bu eli alabilecek bir kart var.':'Bu eli hiçbir kartın alamıyor. En küçük kartı ver; büyükler sonra el alır.';}
    kgMiss(tries,t,x,check);};
  draw();bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{pick=[...ans][0];draw();check();};};

HERO.kagit={html:()=>`<div class="hkg"><svg viewBox="0 0 200 120"><rect width="200" height="120" fill="#1f5c44"/><ellipse cx="100" cy="128" rx="120" ry="40" fill="#184a37"/>${[['A','♠',-24,'#222'],['K','♥',-8,'#c0392b'],['Q','♦',8,'#c0392b'],['J','♣',24,'#222']].map(([r,su,a,col])=>`<g transform="rotate(${a} 100 120)"><rect x="80" y="22" width="40" height="58" rx="5" fill="#fbf8f1" stroke="#d8d0bf"/><text x="85" y="36" font-size="11" font-weight="700" fill="${col}">${r}</text><text x="100" y="60" text-anchor="middle" font-size="20" fill="${col}">${su}</text></g>`).join('')}</svg></div>`,bind:()=>{}};
