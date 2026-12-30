/* ── page notes ────────────────────────────────────────────────────────────
     A speech-bubble button on every lesson page and course page opens a sheet to leave a note
     about exactly that page. Notes are kept on the device (works offline) and sent as a GitHub
     issue (label "not"): directly through the API when the deploy injected NTOK (an issues-only
     token from the NOTE_TOKEN Actions secret, never in the repo), else as a prefilled new-issue page.
     Read them with:  gh issue list --label not --state open --json number,title,body       */
const NKEY='simplifier-notes',NURL='https://github.com/haamaam/simplifier/issues/new',NAPI='https://api.github.com/repos/haamaam/simplifier/issues';
const NTOK=/*@NOTETOKEN*/'';let nBroken=false,nBusy=false;
const nGet=()=>{try{return JSON.parse(localStorage.getItem(NKEY)||'[]')||[];}catch(e){return [];}};
const nPut=a=>{const s=a.filter(n=>n.sent);if(s.length>40)a=a.filter(n=>!n.sent||s.indexOf(n)>=s.length-40);try{localStorage.setItem(NKEY,JSON.stringify(a));}catch(e){}nBadge();};
const nDirect=()=>NTOK&&!nBroken;
const nOpenCount=()=>nGet().filter(n=>!n.sent).length;
const nTxt=h=>String(h||'').replace(/<[^>]+>/g,'').replace(/\*\*/g,'').replace(/\s+/g,' ').trim().replace(/^(.{88}).{3,}$/,'$1…');
/* where the user is right now */
function nCtx(){
  if(VF)return {c:C.id,ct:C.title,l:'film',lt:'Ders filmi',si:VF.i+1,sn:VF.F.length,t:'film',h:nTxt(vfMetin(VF.b)).slice(0,120)};
  if(cur&&!$('lesson').hidden){const k=cur.q[cur.pos],s=cur.L.steps[k]||{},L=cur.i>=0?LS[cur.i]:null;
    return {c:C?C.id:'',ct:C?C.title:'',l:L?L.id:'tekrar',lt:cur.L.title||'',li:cur.i+1,si:k+1,sn:cur.L.steps.length,t:s.t||'son',h:nTxt(s.h||s.q||(s.items&&s.items[0]&&s.items[0].s))};}
  if(C&&!$('home').hidden)return {c:C.id,ct:C.title,lt:'Kurs sayfası'};
  if(!$('feed').hidden){const n=FEED.at,c=FEED.cards[n]||{},sr=FEED.src[n]||[0,0];return {c:'akis',ct:'Kısa bilgiler',l:c.id||'',lt:c.c||'',k:`k${sr[0]}#${sr[1]}`,t:{i:'bilgi',q:'tahmin',tf:'doğru-yanlış',m:'mit',c:'kurs vitrini',end:'son kart'}[c.t]||c.t,h:nTxt(c.h||c.q||c.s)};}
  return {c:'',ct:'Kütüphane',lt:''};}
const nWhere=x=>[x.ct,x.li?`${x.li}. ders: ${x.lt}`:x.lt,x.si?`sayfa ${x.si}/${x.sn}`:'',x.k?`kart ${x.k} (${x.t})`:''].filter(Boolean).join(' › ');
function nSheet(inner){nClose();const el=document.createElement('div');el.className='nsh';el.id='nsh';el.innerHTML=`<div class="nbox" role="dialog" aria-modal="true">${inner}</div>`;
  el.addEventListener('click',e=>{if(e.target===el)nClose();});el.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Escape')nClose();});
  document.body.appendChild(el);return el;}
function nClose(){const e=$('nsh');if(e)e.remove();}
function nWrite(){const x=nCtx();
  nSheet(`<h3>${x.k?'Bu karta not':'Bu sayfaya not'}</h3><p class="nctx">${esc(nWhere(x))}${x.h?`<br><i>“${esc(x.h)}”</i>`:''}</p>
    <textarea id="ntx" rows="5" maxlength="2000" placeholder="Ne yanlış, ne eksik, ne kafa karıştırıyor, ne hoşuna gitti?"></textarea>
    <div class="nrow"><button class="btn ghost" id="ncl">Vazgeç</button><button class="btn" id="nsv" disabled>Kaydet</button></div>`);
  const ta=$('ntx');ta.focus();ta.oninput=()=>{$('nsv').disabled=!ta.value.trim();};on('ncl',nClose);
  on('nsv',()=>{const v=ta.value.trim();if(!v)return;const a=nGet();a.push(Object.assign({id:Date.now(),at:new Date().toISOString(),txt:v},x));nPut(a);
    if(nDirect()){nSheet(`<h3>Gönderiliyor…</h3><p class="nctx">${esc(nWhere(x))}</p>`);nPost().then(ok=>{if(!$('nsh'))return;
      if(ok){nSheet(`<h3>Gönderildi ✓</h3><p class="nctx">Notun bana ulaştı. Teşekkürler!</p>`);setTimeout(nClose,1300);}
      else nSheet(`<h3>Not kaydedildi</h3><p class="nctx">${nBroken?'Doğrudan gönderilemedi; Notlar düğmesinden GitHub sayfasıyla gönderebilirsin.':'Şu an internet yok gibi. Bağlantı gelince kendiliğinden gönderilecek.'}</p><div class="nrow"><button class="btn" id="ncl">Tamam</button></div>`),on('ncl',nClose);});return;}
    const n=nOpenCount();nSheet(`<h3>Not kaydedildi</h3><p class="nctx">Bekleyen ${n} not var. Birikince kütüphanenin üstündeki sarı <b>Notlar</b> düğmesinden hepsini tek seferde gönderebilirsin.</p>
      <div class="nrow"><button class="btn ghost" id="ngo">Şimdi gönder</button><button class="btn" id="ncl">Tamam</button></div>`);on('ncl',nClose);on('ngo',nSend);});}
function nList(){const a=nGet().filter(n=>!n.sent);
  nSheet(`<h3>Notların</h3>${a.length?`<ul class="nls">${a.map(n=>`<li><div><small>${esc(nWhere(n))}</small><p>${esc(n.txt)}</p></div><button class="icon ndel" data-id="${n.id}" aria-label="Notu sil">×</button></li>`).join('')}</ul>
    <p class="nctx">${nDirect()?'Bunlar henüz gönderilemedi (internet yoktu). Gönder’e bas ya da bağlantı gelince kendiliğinden gider.':'Gönder’e basınca GitHub’da notlarınla dolu bir sayfa açılır; orada en alttaki yeşil <b>Create</b> düğmesine basınca bana ulaşır.'} Notlar herkese açık depoda görünür.</p>`:'<p class="nctx">Bekleyen not yok. Her ders sayfasının üstündeki ya da kısa bilgi kartlarının sağ altındaki konuşma balonuna basarak not bırakabilirsin.</p>'}
    ${a.length?'<div class="nrow"><button class="btn ghost" id="ncp">Hepsini kopyala</button></div>':''}<div class="nrow"><button class="btn ghost" id="ncl">Kapat</button>${a.length?`<button class="btn" id="ngo">Gönder (${a.length})</button>`:''}</div>`);if(a.length)on('ncp',nCopy);
  on('ncl',nClose);on('ngo',()=>{if(!nDirect())return nSend();$('ngo').disabled=true;$('ngo').textContent='Gönderiliyor…';nPost().then(ok=>{if(ok){nSheet(`<h3>Gönderildi ✓</h3>`);setTimeout(nClose,1100);}else nList();});});
  $('nsh').querySelectorAll('.ndel').forEach(b=>b.onclick=()=>{nPut(nGet().filter(n=>String(n.id)!==b.dataset.id));nList();});}
const nDay=()=>new Date().toLocaleDateString('tr-TR',{day:'numeric',month:'short'});
const nPart=n=>`\n### ${n.c||'genel'}${n.l?' › '+n.l:''}${n.si?` › sayfa ${n.si}/${n.sn} (${n.t})`:''}${n.k?` › kart ${n.k}`:''}\n${nWhere(n)}${n.h?`\n> ${n.h}`:''}\n\n${n.txt}\n`;
const nTitle=list=>list.length===1?`Not: ${nWhere(list[0]).slice(0,70)}`:`Notlar: ${list.length} not · ${nDay()}`;
/* direct send of every unsent note as one issue; true when nothing is left */
async function nPost(){if(!nDirect())return false;if(nBusy)return false;const todo=nGet().filter(n=>!n.sent);if(!todo.length)return true;nBusy=true;
  try{const r=await fetch(NAPI,{method:'POST',headers:{Authorization:'Bearer '+NTOK,Accept:'application/vnd.github+json','Content-Type':'application/json'},
      body:JSON.stringify({title:nTitle(todo),labels:['not'],body:'<!-- simplifier-notes v1 -->\n'+todo.map(nPart).join('')})});
    if(r.status===401||r.status===403||r.status===404)nBroken=true;
    if(!r.ok)return false;const ids=todo.map(n=>n.id);nPut(nGet().map(n=>ids.includes(n.id)?Object.assign(n,{sent:true}):n));return true;}
  catch(e){return false;}finally{nBusy=false;}}
/* opening GitHub's page is not sending: a note counts as sent only after the user says "Create" was pressed */
function nSend(){const a=nGet(),todo=a.filter(n=>!n.sent);let body='<!-- simplifier-notes v1 -->\n',used=[];
  for(const n of todo){const part=nPart(n);
    if(encodeURIComponent(body+part).length>6500&&used.length)break;body+=part;used.push(n.id);}
  const url=`${NURL}?labels=not&title=${encodeURIComponent(nTitle(todo.filter(n=>used.includes(n.id))))}&body=${encodeURIComponent(body)}`;
  window.open(url,'_blank','noopener');
  const left=todo.length-used.length;
  nSheet(`<h3>Bir adım kaldı</h3><p class="nctx">GitHub’da ${used.length} notla dolu bir sayfa açıldı. Orada en alttaki yeşil <b>Create</b> düğmesine basmadan notlar <b>gitmez</b>. Bastıktan sonra buraya dön.${left?` ${left} not sığmadı; onlar için bir kez daha gönder.`:''}</p>
    <div class="nrow"><button class="btn ghost" id="nno">Hayır, kalsın</button><button class="btn" id="nyes">Evet, Create’e bastım</button></div>`);
  on('nno',nList);on('nyes',()=>{nPut(nGet().map(n=>used.includes(n.id)?Object.assign(n,{sent:true}):n));if(nOpenCount())nList();else{nSheet('<h3>Teşekkürler ✓</h3>');setTimeout(nClose,1100);}});}
function nCopy(){const t=nGet().filter(n=>!n.sent).map(nPart).join('').trim(),b=$('ncp'),ok=()=>{if(b)b.textContent='Kopyalandı ✓';},el=()=>{const e=document.createElement('textarea');e.value=t;$('nsh').appendChild(e);e.select();try{document.execCommand('copy');ok();}catch(_){}e.remove();};
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok,el);else el();}
/* until 26 Dec 2026 a note was marked sent as soon as the page opened; none written after issue #14 ever arrived → put those back once */
{const K='simplifier-notes-geri1';try{if(!localStorage.getItem(K)){localStorage.setItem(K,'1');const L=nGet();if(L.some(n=>n.sent&&String(n.at)>'2026-12-24T19:32:38'))nPut(L.map(n=>n.sent&&String(n.at)>'2026-12-24T19:32:38'?Object.assign(n,{sent:false}):n));}}catch(e){}}
function nBadge(){const n=nOpenCount(),b=$('nout');if(b){b.hidden=!n;b.innerHTML=`💬 ${n} not · gönder`;}}
on('lnote',nWrite);on('fnote',nWrite);on('hnote',nWrite);on('nout',nList);on('nall',nList);nBadge();
if(NTOK){addEventListener('online',()=>nPost());setTimeout(()=>{if(nOpenCount())nPost();},3000);}
