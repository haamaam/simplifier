/* ── Cyrillic reading ──────────────────────────────────────────────────────
     cyr  s.sc script: ru (default) | gr | ja (hiragana+katakana; ゃゅょ combos one box, っ doubles, ー lengthens) | ko (Hangul syllables split into jamo boxes; finals before ㅇ carry over).
          s.mode 'compose' (ko): build the word s.w from jamo tiles in order; s.r shown romanization.
          s.sc Digraphs (ΟΥ, ΜΠ…) are one box with one sound.
          s.mode 'build' (default): s.w a word in capitals; under each letter the learner taps the
            sound tile (Turkish spelling). Decoy tiles are the Latin look-alike readings (Р→p, Н→h…).
            s.m the meaning, shown when done; 🔊 reads the word (ru-RU, or s.lang).
          s.mode 'drill': s.L the letters to practise, s.n rounds; one letter at a time, tap its sound
            among six; pass when at least s.need (0–1) are right.
          s.mode 'sign': a sign s.w (lines split by |, s.style blue|green|red|white|brown) and
            options s.o / s.a.
          s.mode 'menu': items s.items [[cyrillic, meaning]…]; tap the one that is s.ask (answer s.a).
     bot: s._ans for menu; build plays s._fill(); drill s._skip().                       */
/*KRCORE*/
const KRMAP={А:'a',Б:'b',В:'v',Г:'g',Д:'d',Е:'e',Ё:'yo',Ж:'j',З:'z',И:'i',Й:'y',К:'k',Л:'l',М:'m',Н:'n',О:'o',П:'p',Р:'r',С:'s',Т:'t',У:'u',Ф:'f',Х:'h',Ц:'ts',Ч:'ç',Ш:'ş',Щ:'şç',Ъ:'—',Ы:'ı',Ь:'—',Э:'e',Ю:'yu',Я:'ya'};
const KRFAKE={В:'b',Н:'h',Р:'p',С:'c',У:'y',Х:'x',Е:'ye',Ь:'b',Ы:'bı',Я:'r',И:'n',П:'n',Г:'r',Л:'l',Д:'d',З:'3',Ш:'w',Ч:'4',Б:'6',Й:'n',Ж:'ж',Ф:'φ',Ю:'io',Ц:'u',Щ:'w',Э:'з',К:'k',М:'m',Т:'t',А:'a',О:'o',Ё:'e',Ъ:'b'};
const GRMAP={Α:'a',Β:'v',Γ:'g',Δ:'d',Ε:'e',Ζ:'z',Η:'i',Θ:'th',Ι:'i',Κ:'k',Λ:'l',Μ:'m',Ν:'n',Ξ:'ks',Ο:'o',Π:'p',Ρ:'r',Σ:'s',Τ:'t',Υ:'i',Φ:'f',Χ:'h',Ψ:'ps',Ω:'o'};
const GRDI={ΟΥ:'u',ΑΙ:'e',ΕΙ:'i',ΟΙ:'i',ΜΠ:'b'};
const GRFAKE={Η:'h',Ρ:'p',Χ:'x',Υ:'y',Β:'b',Σ:'e',Π:'n',Γ:'r',Ω:'w',Ν:'v',Λ:'a',Δ:'a',Θ:'o',Ξ:'e',Φ:'o',Ψ:'y',ΟΥ:'oy',ΑΙ:'ai',ΕΙ:'ei',ΟΙ:'oi',ΜΠ:'mp'};
const KOL=[...'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'],KOV=[...'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'],KOT=['',...'ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ'];
const KOLS='g kk n d tt r m b pp s ss — j jj ch k t p h'.split(' '),KOVS='a ae ya yae eo e yeo ye o wa wae oe yo u wo we wi yu eu ui i'.split(' '),KOTS=['',...'k k k n n n t l l l l l l l l m p p t t ng t t k t p t'.split(' ')];
const KOMAP={};KOL.forEach((c,i)=>{KOMAP[c]=KOLS[i];});KOV.forEach((c,i)=>{KOMAP[c]=KOVS[i];});KOMAP['ㅇ']='—';
const KOFAKE={ㅓ:'o',ㅗ:'eo',ㅜ:'eu',ㅡ:'u',ㅐ:'e',ㅔ:'ae',ㄱ:'k',ㅋ:'g',ㅈ:'ch',ㅊ:'j',ㄷ:'t',ㅌ:'d',ㅂ:'p',ㅍ:'b',ㄹ:'n',ㄴ:'r',ㅏ:'eo',ㅕ:'yo',ㅛ:'yeo',ㅁ:'n',ㅇ:'o',ㅎ:'o'};
function koDec(ch){const c=ch.codePointAt(0)-0xAC00;if(c<0||c>11171)return null;return[Math.floor(c/588),Math.floor(c%588/28),c%28];}
function koCom(l,v,t){return String.fromCodePoint(0xAC00+(l*21+v)*28+(t||0));}
const JAMAP={"あ": "a", "い": "i", "う": "u", "え": "e", "お": "o", "か": "ka", "き": "ki", "く": "ku", "け": "ke", "こ": "ko", "さ": "sa", "し": "shi", "す": "su", "せ": "se", "そ": "so", "た": "ta", "ち": "chi", "つ": "tsu", "て": "te", "と": "to", "な": "na", "に": "ni", "ぬ": "nu", "ね": "ne", "の": "no", "は": "ha", "ひ": "hi", "ふ": "fu", "へ": "he", "ほ": "ho", "ま": "ma", "み": "mi", "む": "mu", "め": "me", "も": "mo", "や": "ya", "ゆ": "yu", "よ": "yo", "ら": "ra", "り": "ri", "る": "ru", "れ": "re", "ろ": "ro", "わ": "wa", "を": "o", "ん": "n", "が": "ga", "ぎ": "gi", "ぐ": "gu", "げ": "ge", "ご": "go", "ざ": "za", "じ": "ji", "ず": "zu", "ぜ": "ze", "ぞ": "zo", "だ": "da", "ぢ": "ji", "づ": "zu", "で": "de", "ど": "do", "ば": "ba", "び": "bi", "ぶ": "bu", "べ": "be", "ぼ": "bo", "ぱ": "pa", "ぴ": "pi", "ぷ": "pu", "ぺ": "pe", "ぽ": "po", "ア": "a", "イ": "i", "ウ": "u", "エ": "e", "オ": "o", "カ": "ka", "キ": "ki", "ク": "ku", "ケ": "ke", "コ": "ko", "サ": "sa", "シ": "shi", "ス": "su", "セ": "se", "ソ": "so", "タ": "ta", "チ": "chi", "ツ": "tsu", "テ": "te", "ト": "to", "ナ": "na", "ニ": "ni", "ヌ": "nu", "ネ": "ne", "ノ": "no", "ハ": "ha", "ヒ": "hi", "フ": "fu", "ヘ": "he", "ホ": "ho", "マ": "ma", "ミ": "mi", "ム": "mu", "メ": "me", "モ": "mo", "ヤ": "ya", "ユ": "yu", "ヨ": "yo", "ラ": "ra", "リ": "ri", "ル": "ru", "レ": "re", "ロ": "ro", "ワ": "wa", "ヲ": "o", "ン": "n", "ガ": "ga", "ギ": "gi", "グ": "gu", "ゲ": "ge", "ゴ": "go", "ザ": "za", "ジ": "ji", "ズ": "zu", "ゼ": "ze", "ゾ": "zo", "ダ": "da", "ヂ": "ji", "ヅ": "zu", "デ": "de", "ド": "do", "バ": "ba", "ビ": "bi", "ブ": "bu", "ベ": "be", "ボ": "bo", "パ": "pa", "ピ": "pi", "プ": "pu", "ペ": "pe", "ポ": "po", "ヴ": "vu"};const JADI={"きゃ": "kya", "キャ": "kya", "きゅ": "kyu", "キュ": "kyu", "きょ": "kyo", "キョ": "kyo", "しゃ": "sha", "シャ": "sha", "しゅ": "shu", "シュ": "shu", "しょ": "sho", "ショ": "sho", "ちゃ": "cha", "チャ": "cha", "ちゅ": "chu", "チュ": "chu", "ちょ": "cho", "チョ": "cho", "にゃ": "nya", "ニャ": "nya", "にゅ": "nyu", "ニュ": "nyu", "にょ": "nyo", "ニョ": "nyo", "ひゃ": "hya", "ヒャ": "hya", "ひゅ": "hyu", "ヒュ": "hyu", "ひょ": "hyo", "ヒョ": "hyo", "みゃ": "mya", "ミャ": "mya", "みゅ": "myu", "ミュ": "myu", "みょ": "myo", "ミョ": "myo", "りゃ": "rya", "リャ": "rya", "りゅ": "ryu", "リュ": "ryu", "りょ": "ryo", "リョ": "ryo", "ぎゃ": "gya", "ギャ": "gya", "ぎゅ": "gyu", "ギュ": "gyu", "ぎょ": "gyo", "ギョ": "gyo", "じゃ": "ja", "ジャ": "ja", "じゅ": "ju", "ジュ": "ju", "じょ": "jo", "ジョ": "jo", "びゃ": "bya", "ビャ": "bya", "びゅ": "byu", "ビュ": "byu", "びょ": "byo", "ビョ": "byo", "ぴゃ": "pya", "ピャ": "pya", "ぴゅ": "pyu", "ピュ": "pyu", "ぴょ": "pyo", "ピョ": "pyo", "ファ": "fa", "フィ": "fi", "フェ": "fe", "フォ": "fo", "ティ": "ti", "ディ": "di", "シェ": "she", "ジェ": "je", "チェ": "che", "ウィ": "wi", "ウェ": "we", "ヴァ": "va"};const JAFAKE={"さ": "chi", "ち": "sa", "ぬ": "me", "め": "nu", "る": "ro", "ろ": "ru", "わ": "re", "れ": "wa", "ね": "wa", "は": "ho", "ほ": "ha", "い": "ri", "り": "i", "き": "sa", "あ": "o", "お": "a", "け": "ha", "こ": "ni", "に": "ko", "シ": "tsu", "ツ": "shi", "ソ": "n", "ン": "so", "ク": "ta", "タ": "ku", "ノ": "me", "メ": "no", "ウ": "fu", "ワ": "u", "ア": "ma", "マ": "a", "コ": "yu", "ユ": "ko", "チ": "te", "テ": "chi", "ヌ": "su", "ス": "nu", "ナ": "me", "ロ": "ko", "ホ": "ki", "キ": "ho", "ラ": "fu", "フ": "ra", "ケ": "ku"};
function jaFix(out){for(let i=0;i<out.length;i++){const x=out[i];if(x.t==='っ'||x.t==='ッ'){const n=out[i+1];x.s=n&&n.s?(n.s.startsWith('ch')?'t':n.s[0]):'—';x.why='Küçük つ/ツ arkadaki ünsüzü ikiler: kısa bir duraklama.';}else if(x.t==='ー'){const p=out[i-1];x.s=p&&p.s?p.s.slice(-1):'—';x.why='ー önceki ünlüyü uzatır: aynı ünlü bir daha.';}else if(x.t==='を'||x.t==='ヲ'){x.s='o';}}return out;}
const KRS={ja:{map:JAMAP,fake:JAFAKE,di:JADI,lang:'ja-JP',menu:'メニュー',name:'Latin',extra:'っッー'},ko:{map:KOMAP,fake:KOFAKE,di:{},lang:'ko-KR',menu:'메뉴',name:'Latin'},ru:{map:KRMAP,fake:KRFAKE,di:{},lang:'ru-RU',menu:'МЕНЮ',name:'Latin'},gr:{map:GRMAP,fake:GRFAKE,di:GRDI,lang:'el-GR',menu:'ΜΕΝΟΥ',name:'Latin'}};
function krToks(w,sc){const S=KRS[sc||'ru'],a=[...w],out=[];if(sc==='ko'){let g=0;const LIA={ㄱ:'g',ㄲ:'kk',ㄴ:'n',ㄷ:'d',ㄹ:'r',ㅁ:'m',ㅂ:'b',ㅅ:'s',ㅆ:'ss',ㅇ:'ng',ㅈ:'j',ㅊ:'ch',ㅋ:'k',ㅌ:'t',ㅍ:'p',ㅎ:'—'};for(let j=0;j<a.length;j++){const ch=a[j];const d=koDec(ch);if(!d){out.push({t:ch,sp:1});continue;}const pv=j>0&&koDec(a[j-1]),ll=d[0]===5&&pv&&pv[2]===8;out.push({t:KOL[d[0]],s:d[0]===11?'—':ll?'l':KOLS[d[0]],g,p:0,syl:ch,...(ll?{why:'ㄹㄹ yan yana gelince ikisi de l okunur: ll.'}:{})},{t:KOV[d[1]],s:KOVS[d[1]],g,p:1,syl:ch});if(d[2]){const nx=a[j+1]&&koDec(a[j+1]),tt=KOT[d[2]],base=KOTS[d[2]];let sd=base,why='';if(nx&&nx[0]===11&&LIA[tt]){sd=LIA[tt];why=`Arkadaki hece ㅇ (sessiz) ile başlıyor: ${tt} oraya kayar ve “${sd==='—'?'sessiz':sd}” okunur.`;}else if(nx&&(nx[0]===2||nx[0]===6)&&'kpt'.includes(base)&&base.length===1){sd={k:'ng',p:'m',t:'n'}[base];why=`Arkadan ㄴ ya da ㅁ geliyor: “${base}” burunlaşıp “${sd}” olur.`;}out.push({t:tt,s:sd,g,p:2,syl:ch,...(why?{why}:{})});}g++;}return out;}for(let i=0;i<a.length;i++){const two=a[i]+(a[i+1]||'');
  if(S.di[two]!=null){out.push({t:two,s:S.di[two]});i++;}else if(S.map[a[i]]!=null)out.push({t:a[i],s:S.map[a[i]]});else if(S.extra&&S.extra.includes(a[i]))out.push({t:a[i],s:''});else out.push({t:a[i],sp:1});}return sc==='ja'?jaFix(out):out;}
function krRead(w,sc){return krToks(w,sc).map(x=>x.sp?x.t:x.s).join('').replace(/—/g,'');}
/*KRCORE-END*/
let KRSID=0;
R.cyr=function(s){const id=++KRSID,mode=s.mode||'build',S=KRS[s.sc||'ru'],lang=s.lang||S.lang,rd=w=>krRead(w,s.sc);
  if(mode==='sign'){const {o,a}=shuf(s);choice(o,a,s.ex,`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="krsign ${s.style||'blue'}">${s.w.split('|').map(x=>`<span>${esc(x)}</span>`).join('')}</div>`);return;}
  if(mode==='menu'){let won=false,tries=0;s._ans=s.a;
    stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="krmenu"><div class="krmh">${esc(s.title||S.menu)}</div>${s.items.map((x,i)=>`<button class="krm" data-i="${i}"><span>${esc(x[0])}</span><i>${x[2]||''}</i></button>`).join('')}</div><p class="hfcue" id="krmm"></p>`;
    stage.querySelectorAll('.krm').forEach(b=>b.onclick=()=>{if(won||KRSID!==id)return;const i=+b.dataset.i;tries++;
      if(i===s.a){won=true;b.classList.add('right');if(tries===1){cur.tot++;cur.ok++;}cur.done++;hit(tries===1);upd();bar({fb:{ok:true,t:`${s.items[i][0]} = ${rd(s.items[i][0]).toLowerCase()}`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
      else{if(tries===1)cur.tot++;cur.combo=0;buzz();b.classList.add('wrong');$('krmm').textContent=`${s.items[i][0]} = “${rd(s.items[i][0]).toLowerCase()}”: ${s.items[i][1]}. Başka bir satıra bak.`;}});
    bar({main:{l:'Satıra dokun',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});return;}
  if(mode==='drill')return krDrill(s,id,S);
  if(mode==='compose')return koCompose(s,id);
  const T=krToks(s.w,s.sc),idx=T.map((x,i)=>x.sp?-1:i).filter(i=>i>=0);let k=0,miss=0,won=false;const got={};
  const ok_=f=>/^[a-zçşığüö]+$/.test(f);
  const pool=()=>{const want=new Set(idx.map(i=>T[i].s));const dec=new Set();idx.forEach(i=>{const f=S.fake[T[i].t];if(f&&f!==T[i].s&&!want.has(f)&&ok_(f))dec.add(f);});
    const extra=['a','e','i','o','u','k','t','s','n','l'].filter(x=>!want.has(x)&&!dec.has(x));while(want.size+dec.size<Math.max(8,want.size+3)&&extra.length)dec.add(extra.shift());return shuffle([...want,...dec]);};
  const tiles=pool();
  stage.innerHTML=`<h2>${esc(s.q||'Oku')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="krw" id="krw"></div><p class="krmean" id="krmean"></p><div class="krt">${tiles.map(t=>`<button class="krb" data-t="${esc(t)}">${t==='—'?'— sessiz':esc(t)}</button>`).join('')}</div><p class="hfcue" id="krc"></p>`;
  const box=(x,i)=>`<span class="krl${x.t.length>1?' di':''}${i===idx[k]&&!won?' now':''}${got[i]!=null?' done':''}" data-i="${i}"><b>${esc(x.t)}</b><i>${got[i]!=null?esc(got[i]==='—'?'·':got[i]):''}</i></span>`;
  const draw=()=>{if(s.sc==='ko'){let h='',g=-1;T.forEach((x,i)=>{if(x.sp){h+=`<span class="krl sp"><b>&nbsp;</b><i></i></span>`;return;}if(x.g!==g){if(g>=0)h+='</span></span>';g=x.g;h+=`<span class="krblk"><b class="krsyl">${esc(x.syl)}</b><span class="krj">`;}h+=box(x,i);});if(g>=0)h+='</span></span>';$('krw').innerHTML=h;return;}
    $('krw').innerHTML=T.map((x,i)=>!x.sp?`<span class="krl${x.t.length>1?' di':''}${i===idx[k]&&!won?' now':''}${got[i]!=null?' done':''}" data-i="${i}"><b>${esc(x.t)}</b><i>${got[i]!=null?esc(got[i]==='—'?'·':got[i]):''}</i></span>`:`<span class="krl sp"><b>${x.t===' '?'&nbsp;':esc(x.t)}</b><i></i></span>`).join('');};
  const fin=()=>{won=true;draw();cur.tot++;if(!miss)cur.ok++;cur.done++;hit(!miss);upd();
    $('krmean').innerHTML=`<b>${esc(rd(s.w).toLowerCase())}</b>${s.m?` · ${esc(s.m)}`:''} <button class="krsp" id="krsp">🔊 Dinle</button>`;$('krsp').onclick=()=>speak(s.say||s.w.toLowerCase(),lang);
    bar({fb:{ok:true,t:miss?`Okudun (${miss} yanlış dokunuş)`:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  const tap=t=>{if(won||KRSID!==id)return;const i=idx[k],x=T[i];
    if(t===x.s){got[i]=t;k++;if(SOUND&&A())tok();$('krc').textContent='';if(k>=idx.length)fin();else draw();}
    else{miss++;cur.combo=0;buzz();const f=S.fake[x.t]===t;$('krc').textContent=(s.sc==='ko'||s.sc==='ja')?(()=>{const o=Object.keys(S.map).filter(c=>S.map[c]===t&&c!==x.t&&(s.sc!=='ja'||(c>='ア')===(x.t[0]>='ア'))).slice(0,2);return x.why?x.why:x.p===2?`${x.t} hecenin sonunda “${x.s}” okunur.`:o.length?`“${t}” sesi ${o.join(' / ')} harfinin; bu ${x.t}.`:`${x.t} bu sesi vermiyor.`;})():f?(x.t.length>1?`${x.t} harf harf okunmaz: iki harf birlikte tek ses verir.`:`${x.t} Latin “${t.toUpperCase()}” harfine benziyor ama öyle okunmaz.`):`${x.t} bu sesi vermiyor.`;
      const e=stage.querySelector(`.krb[data-t="${CSS.escape(t)}"]`);if(e){e.classList.add('bad');setTimeout(()=>e.classList.remove('bad'),600);}}};
  stage.querySelectorAll('.krb').forEach(b=>b.onclick=()=>tap(b.dataset.t));
  s._fill=()=>{while(!won)tap(T[idx[k]].s);};
  draw();bar({main:{l:'Harflerin sesine dokun',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};

function krDrill(s,id,S){const MAP=S.map,FK=S.fake;const L=[...s.L],N=s.n||12,need=s.need||0.8;let r=0,ok=0,t0=0,cur1=null,lock=false,errs={};
  stage.innerHTML=`<h2>${esc(s.q||'Harf hızı')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="krdr"><span id="krn"></span><b id="krbig"></b><small id="krtm"></small></div><div class="krt krt6" id="kro"></div><p class="hfcue" id="krdm"></p>`;
  const sounds=[...new Set(L.map(c=>MAP[c]))];
  const round=()=>{if(KRSID!==id)return;if(r>=N)return end();lock=false;let c;do c=L[rnd(L.length)];while(c===cur1&&L.length>1);cur1=c;const right=MAP[c];
    const opts=new Set([right]);const f=FK[c];if(f&&f!==right&&/^[a-zçşığüö]+$/.test(f))opts.add(f);
    const others=shuffle(sounds.filter(x=>x!==right));while(opts.size<6&&others.length)opts.add(others.pop());
    ['a','o','e','i','k','m'].forEach(x=>{if(opts.size<6)opts.add(x);});
    $('krn').textContent=`${r+1} / ${N}`;$('krbig').textContent=c;
    $('kro').innerHTML=shuffle([...opts]).map(x=>`<button class="krb" data-t="${esc(x)}">${x==='—'?'— sessiz':esc(x)}</button>`).join('');
    $('kro').querySelectorAll('.krb').forEach(b=>b.onclick=()=>{if(lock)return;lock=true;const good=b.dataset.t===right;if(good){ok++;b.classList.add('right');if(SOUND&&A())tok();}else{errs[c]=1;b.classList.add('wrong');buzz();$('krdm').textContent=`${c} = ${right}`;}
      r++;setTimeout(()=>{$('krdm').textContent='';round();},good?350:1100);});};
  const end=()=>{const acc=ok/N,sec=Math.round((Date.now()-t0)/1000),pass_=acc>=need;
    $('krbig').textContent=`${ok}/${N}`;$('kro').innerHTML='';$('krtm').textContent=`${sec} saniye`;
    const miss=Object.keys(errs);cur.tot++;cur.done++;if(pass_)cur.ok++;hit(pass_);upd();
    bar({fb:{ok:pass_,t:pass_?`${ok}/${N} doğru, ${sec} saniye`:`${ok}/${N}: biraz daha tekrar`,x:(miss.length?`Karıştırdıkların: ${miss.map(c=>c+' = '+MAP[c]).join(', ')}. `:'')+fmt(s.ex||'')},alt:pass_?null:{l:'Tekrar',on:()=>R.cyr(s)},main:{l:'Devam',on:next}});};
  s._skip=()=>{ok=N;r=N;end();};
  bar({main:{l:'Başla',on:()=>{t0=Date.now();bar({main:{l:'Sesine dokun',dis:true,on:()=>{}}});round();}},alt:{l:'Şimdilik geç',on:pass}});}

function koCompose(s,id){const T=krToks(s.w,'ko').filter(x=>!x.sp);let k=0,miss=0,won=false;
  const SIM={ㅏ:'ㅓ',ㅓ:'ㅏ',ㅗ:'ㅜ',ㅜ:'ㅗ',ㄱ:'ㅋ',ㅋ:'ㄱ',ㅂ:'ㅍ',ㅍ:'ㅂ',ㅈ:'ㅊ',ㅊ:'ㅈ',ㄷ:'ㅌ',ㅌ:'ㄷ',ㅐ:'ㅔ',ㅔ:'ㅐ',ㅡ:'ㅜ',ㄴ:'ㄹ',ㄹ:'ㄴ',ㅁ:'ㅇ',ㅇ:'ㅁ',ㅅ:'ㅈ'};
  const want=new Set(T.map(x=>x.t)),dec=new Set();T.forEach(x=>{const f=SIM[x.t];if(f&&!want.has(f))dec.add(f);});for(const x of 'ㅏㅗㅣㄴㅁㅅ')if(want.size+dec.size<10&&!want.has(x))dec.add(x);
  const tiles=shuffle([...want,...dec]);
  stage.innerHTML=`<h2>${esc(s.q||'Yaz')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<p class="krtarget"><b>${esc(s.r||krRead(s.w,'ko'))}</b>${s.m?` · ${esc(s.m)}`:''}</p><div class="krout" id="krout"></div><div class="krt kojt">${tiles.map(t=>`<button class="krb" data-t="${t}">${t}</button>`).join('')}</div><p class="hfcue" id="krc"></p>`;
  const text=()=>{let out='',blk=null;const flush=()=>{if(!blk)return;const l=KOL.indexOf(blk[0]),v=blk[1]?KOV.indexOf(blk[1]):-1,t=blk[2]?KOT.indexOf(blk[2]):0;out+=v<0?blk[0]:koCom(l,v,t);blk=null;};
    for(let i=0;i<k;i++){const x=T[i];if(x.p===0){flush();blk=[x.t];}else blk[x.p]=x.t;}flush();return out;};
  const draw=()=>{$('krout').innerHTML=`<span>${esc(text())}</span><i class="krcur"></i>`;};
  const tap=t=>{if(won||KRSID!==id)return;const x=T[k];if(t===x.t){k++;if(SOUND&&A())tok();$('krc').textContent='';draw();if(k>=T.length){won=true;cur.tot++;if(!miss)cur.ok++;cur.done++;hit(!miss);upd();bar({fb:{ok:true,t:`${s.w}`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}}
    else{miss++;cur.combo=0;buzz();$('krc').textContent=x.p===0?'Hecenin ilk harfi (ünsüz) bu değil.':x.p===1?'Hecenin ünlüsü bu değil.':'Hecenin son harfi bu değil.';const e=stage.querySelector(`.krb[data-t="${t}"]`);if(e){e.classList.add('bad');setTimeout(()=>e.classList.remove('bad'),600);}}};
  stage.querySelectorAll('.krb').forEach(b=>b.onclick=()=>tap(b.dataset.t));s._fill=()=>{while(!won)tap(T[k].t);};
  draw();bar({main:{l:'Harflere sırayla dokun',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});}

HERO.hangul={html:()=>`<div class="hkr hko"><span>ㅎ</span><b>+</b><span>ㅏ</span><b>+</b><span>ㄴ</span><b>=</b><span>한</span></div>`,bind:()=>{}};
HERO.kana={html:()=>`<div class="hkr"><span>す</span><b>=</b><span>su</span><span>シ</span><b>=</b><span>shi</span><span>ツ</span><b>=</b><span>tsu</span></div>`,bind:()=>{}};
HERO.cyr={html:()=>`<div class="hkr"><span>Р</span><b>=</b><span>r</span><span>Н</span><b>=</b><span>n</span><span>В</span><b>=</b><span>v</span></div>`,bind:()=>{}};
HERO.greek={html:()=>`<div class="hkr"><span>Η</span><b>=</b><span>i</span><span>Ρ</span><b>=</b><span>r</span><span>Χ</span><b>=</b><span>h</span></div>`,bind:()=>{}};
