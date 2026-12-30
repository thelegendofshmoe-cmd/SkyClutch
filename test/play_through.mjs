import {open} from './harness.mjs'; import fs from 'fs';
const seed=+process.argv[2]||1, egg=+process.argv[3]||0, maxB=+process.argv[4]||120, skill=+process.argv[5]||1;
const g=open({dpr:.4,seed,blind:1}); const T=g.T; await g.run(.3); await g.tap('play'); await g.tap('egg'+egg); await g.tap('take'); await g.run(.6); for(let i=0;i<3;i++) await g.tap('crack'); await g.run(1.4); await g.tap('go'); await g.tap('dlg0');
let n=0,log={},secs=0; const run=async s=>{secs+=s;await g.run(s,15)}; const evoAt={},lines=[]; let shots=new Set();
while(n<maxB && !(T.S.beat[5])){
  const last=[0,1,2,3,4,5].filter(i=>i===0||T.S.beat[i-1]).pop(), L=T.LANDS[last], lead=Math.max(...T.S.team.map(i=>T.S.dragons.find(d=>d.id===i).lv));
  // put best three in the team by hand through the roost
  const best=T.S.dragons.slice().sort((a,b)=>b.lv+b.st*2-a.lv-a.st*2).slice(0,3).map(d=>d.id); if(n%8===7) {T.S.team=best;}
  await g.tap('land'+last); await run(.4); const g1=T.S.wins[last]>=L.need && lead>=L.team[L.team.length-1][1]-1; const kind=g1?'keeper':'explore'; await g.tap(kind); n++; let turns=0, ts=secs; const was=T.S.dragons.length;
  while(true){ await run(.1); const B=T.B; if(!B) throw new Error('lost battle'); if(g.errors.length) throw new Error(g.errors[0]);
    if(T.scene==='evolve'){ await run(3.6); const nm=T.S; lines.push(`   battle ${n}: evolved`); await g.tap('evodone'); await run(.2); continue; }
    if(B.end){ if(B.end.t<1.8){continue;} if(g.has('evo')){ await g.tap('evo'); continue;} break; }
    if(B.tame){ const m=B.tame; if(m.in>.4&&!m.done){ const q=Math.abs(((m.a-m.mid)%6.2832+9.4248)%6.2832-3.1416); if(q<m.wide/2*.8){ await run(Math.random()<.5?.05:.1); if(B.tame) await g.tapAt(100,600);} } continue; }
    if(B.busy) continue;
    if(B.mustSwap){ await run(.06); const i=B.me.findIndex(u=>u.hp>0); await g.tap('sw'+i); continue; }
    await run(.06); if(T.B.busy||T.B.end) continue; turns++; const a=B.me[B.mi],f=B.foes[B.fi]; const newsp=B.kind==='wild'&&!T.S.dragons.some(d=>d.sp===f.d.sp);
    if(newsp&&f.hp<f.max*.45&&T.S.cakes&&g.has('tame')) await g.tap('tame'); else if(skill&&f.next==='slam'&&f.hp>a.atk*1.5) await g.tap('guard'); else if(g.has('sig')&&a.br>=4) await g.tap('sig'); else if(a.br>=2&&g.has('breath')&&!(newsp&&f.hp<f.max*.6)) await g.tap('breath'); else await g.tap('claw');
  }
  const e=T.B.end; log[last+kind+e.how]=(log[last+kind+e.how]||0)+1; lines.push(`${n} L${last} ${kind} vs ${T.B.foes.map(f=>f.d.sp+f.d.lv).join('/')} ${e.how} turns ${turns} ${Math.round(secs-ts)}s got ${T.B.got?T.B.got.sp:'-'} team ${T.S.team.map(i=>{const d=T.S.dragons.find(d=>d.id===i);return d.sp+d.lv+'.'+d.st}).join(' ')} cakes ${T.S.cakes}`);
  const b=g.has('map')?'map':null; await g.tap('map'); await run(.3);
}
console.log(lines.join('\n')); console.log(log,'battles',n,'minutes of bot time',(secs/60).toFixed(1),'dragons',T.S.dragons.length,'errors',g.errors);
fs.writeFileSync(new URL('save'+seed+'.json',import.meta.url),g.store()['skyclutch.save.v1']);
