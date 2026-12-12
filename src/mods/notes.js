/* ── page notes ────────────────────────────────────────────────────────────
     A speech-bubble button on every lesson page and course page opens a sheet to leave a note
     about exactly that page. Notes are kept on the device (works offline) and sent together as
     one prefilled GitHub issue (label "not"); no token lives in the app.
     Read them with:  gh issue list --label not --state open --json number,title,body       */
const NKEY='simplifier-notes',NURL='https://github.com/haamaam/simplifier/issues/new';
const nGet=()=>{try{return JSON.parse(localStorage.getItem(NKEY)||'[]')||[];}catch(e){return [];}};
const nPut=a=>{try{localStorage.setItem(NKEY,JSON.stringify(a));}catch(e){}nBadge();};
const nOpenCount=()=>nGet().filter(n=>!n.sent).length;
const nTxt=h=>String(h||'').replace(/<[^>]+>/g,'').replace(/\*\*/g,'').replace(/\s+/g,' ').trim().replace(/^(.{88}).{3,}$/,'$1…');
/* where the user is right now */
function nCtx(){
  if(cur&&!$('lesson').hidden){const k=cur.q[cur.pos],s=cur.L.steps[k]||{},L=cur.i>=0?LS[cur.i]:null;
    return {c:C?C.id:'',ct:C?C.title:'',l:L?L.id:'tekrar',lt:cur.L.title||'',li:cur.i+1,si:k+1,sn:cur.L.steps.length,t:s.t||'son',h:nTxt(s.h||s.q||(s.items&&s.items[0]&&s.items[0].s))};}
  if(C&&!$('home').hidden)return {c:C.id,ct:C.title,lt:'Kurs sayfası'};
  if(!$('feed').hidden){const n=FEED.at,c=FEED.cards[n]||{},sr=FEED.src[n]||[0,0];return {c:'akis',ct:'Kısa bilgiler',l:c.id||'',lt:c.c||'',k:`k${sr[0]}#${sr[1]}`,t:{i:'bilgi',q:'tahmin',tf:'doğru-yanlış'}[c.t]||c.t,h:nTxt(c.h||c.q||c.s)};}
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
    const n=nOpenCount();nSheet(`<h3>Not kaydedildi</h3><p class="nctx">Gönderilmeyi bekleyen ${n} not var. İstersen şimdi gönder, istersen birkaç not biriktirip kütüphanedeki <b>Notlar</b> düğmesinden toplu gönder.</p>
      <div class="nrow"><button class="btn ghost" id="ncl">Tamam</button><button class="btn" id="ngo">Şimdi gönder</button></div>`);on('ncl',nClose);on('ngo',nSend);});}
function nList(){const a=nGet().filter(n=>!n.sent);
  nSheet(`<h3>Notların</h3>${a.length?`<ul class="nls">${a.map(n=>`<li><div><small>${esc(nWhere(n))}</small><p>${esc(n.txt)}</p></div><button class="icon ndel" data-id="${n.id}" aria-label="Notu sil">×</button></li>`).join('')}</ul>
    <p class="nctx">Gönder’e basınca GitHub’da notlarınla dolu bir sayfa açılır; orada <b>Create</b> düğmesine bas. Notlar herkese açık depoda görünür.</p>`:'<p class="nctx">Bekleyen not yok. Her ders sayfasının üstündeki ya da kısa bilgi kartlarının sağ altındaki konuşma balonuna basarak not bırakabilirsin.</p>'}
    <div class="nrow"><button class="btn ghost" id="ncl">Kapat</button>${a.length?`<button class="btn" id="ngo">GitHub’a gönder (${a.length})</button>`:''}</div>`);
  on('ncl',nClose);on('ngo',nSend);
  $('nsh').querySelectorAll('.ndel').forEach(b=>b.onclick=()=>{nPut(nGet().filter(n=>String(n.id)!==b.dataset.id));nList();});}
function nSend(){const a=nGet(),todo=a.filter(n=>!n.sent),day=new Date().toLocaleDateString('tr-TR',{day:'numeric',month:'short'});let body='<!-- simplifier-notes v1 -->\n',used=[];
  for(const n of todo){const part=`\n### ${n.c||'genel'}${n.l?' › '+n.l:''}${n.si?` › sayfa ${n.si}/${n.sn} (${n.t})`:''}${n.k?` › kart ${n.k}`:''}\n${nWhere(n)}${n.h?`\n> ${n.h}`:''}\n\n${n.txt}\n`;
    if(encodeURIComponent(body+part).length>6500&&used.length)break;body+=part;used.push(n.id);}
  const url=`${NURL}?labels=not&title=${encodeURIComponent(`Notlar: ${used.length} not · ${day}`)}&body=${encodeURIComponent(body)}`;
  window.open(url,'_blank','noopener');
  nPut(a.map(n=>used.includes(n.id)?Object.assign(n,{sent:true}):n));const left=nOpenCount();
  nSheet(`<h3>GitHub açıldı</h3><p class="nctx">${used.length} not hazır. Açılan sayfada <b>Create</b>’e basınca bana ulaşır.${left?` ${left} not sığmadı; onlar için Notlar’dan bir kez daha gönder.`:''}</p><div class="nrow"><button class="btn" id="ncl">Tamam</button></div>`);on('ncl',nClose);}
function nBadge(){const n=nOpenCount(),b=$('nout');if(b){b.hidden=!n;b.innerHTML=`💬 ${n} not · gönder`;}}
on('lnote',nWrite);on('fnote',nWrite);on('hnote',nWrite);on('nout',nList);on('nall',nList);nBadge();
