import { readFileSync } from 'node:fs';
const src = readFileSync(process.argv[2], 'utf8');
const body = src.slice(src.indexOf('function judge('), src.indexOf('function showRes('));
const judgeNew = new Function(body + 'return judge;')();
// original version, verbatim logic
function judgeOld(exp,taps,win){
  const used=exp.map(()=>null);let extra=0;
  for(const tp of taps){let bi=-1,bd=0;exp.forEach((e,i)=>{if(used[i]!==null||(e.type&&e.type!==tp.type))return;const d=tp.t-e.t;if(Math.abs(d)<=win&&(bi<0||Math.abs(d)<Math.abs(bd))){bi=i;bd=d;}});if(bi<0)extra++;else used[bi]=bd;}
  const ds=used.filter(v=>v!==null).sort((x,y)=>x-y);let lat=ds.length?ds[Math.floor(ds.length/2)]:0;lat=Math.max(-0.03,Math.min(0.22,lat));
  const tol=Math.min(0.15,win*0.85);
  const res=used.map(v=>{if(v===null)return{g:'miss'};const a=Math.abs(v-lat);return{g:a<=tol/2?'good':a<=tol?'near':'miss'};});
  return {hits:res.filter(r=>r.g!=='miss').length};
}
let seed=1;const rand=()=>(seed=(seed*16807)%2147483647)/2147483647;
function sim(bpm,sub,n,lat,jit,shift=0){
  const iv=60/bpm/sub,exp=[...Array(n)].map((_,k)=>({t:k*iv}));
  const taps=exp.map(e=>({t:e.t+lat+shift+(rand()*2-1)*jit}));
  const win=Math.min(0.26,iv*0.42),maxLat=Math.min(0.2,iv*0.25);
  return [judgeOld(exp,taps,win).hits, judgeNew(exp,taps,win,maxLat).hits];
}
console.log('Gecikme | 80 BPM dörtlük (12 vuruş, geçme 8) | 70 BPM sekizlik (16 vuruş, geçme 11)');
for(const lat of [0,0.05,0.1,0.15,0.2,0.25]){
  const q=sim(80,1,12,lat,0.03), e=sim(70,2,16,lat,0.03);
  console.log(`${String(lat*1000).padStart(4)} ms | eski ${String(q[0]).padStart(2)}  yeni ${String(q[1]).padStart(2)} | eski ${String(e[0]).padStart(2)}  yeni ${String(e[1]).padStart(2)}`);
}
const off=sim(80,1,12,0,0.02,60/80/2);
console.log(`Hep ara vuruşta (ters tempo) çalan, 80 BPM: eski ${off[0]}, yeni ${off[1]} isabet (0 olmalı)`);
