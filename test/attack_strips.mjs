import {open} from './harness.mjs'; import {createCanvas} from '@napi-rs/canvas'; import fs from 'fs';
// node rows.mjs out "sp:st:move:foe:fst:startFrames:step[:foeAttacks]" ...
const [,,out,...rows]=process.argv; const n=7,cw=222,ch=Math.round(cw*575/390); const c=createCanvas(n*cw,rows.length*ch),x=c.getContext('2d'); let errs=[];
for(const [ri,r] of rows.entries()){ const [sp,st,move,fsp,fst,start,step,fa]=r.split(':'); const lv=[5,12,30]; const mk=(sp,st,id)=>({id,sp,st:+st,lv:lv[Math.min(2,st)],xp:0,spirit:4,gild:0});
 const s={v:1,at:1,next:4,dragons:[mk(sp,st,'d1')],team:['d1'],cakes:3,wins:[0,0,0,0,0,0],beat:[1,1,1,1,1,1],here:1,book:{},tips:{first:1,tame:1,el:1,wind:1},opts:{snd:1,calm:0},won:4,tamed:2,dry:0};
 const g=open({store:{'skyclutch.save.v1':JSON.stringify(s)},dpr:1}),T=g.T; T.go('map'); await g.run(.1); T.Battle.start('wild',+(process.env.LAND||ri%5)); const u=T.unit(mk(fsp,fst)); u.max=u.hp=u.show=2000; T.B.foes[0]=u; for(let i=0;i<300&&T.B.busy;i++) await g.run(1/30); const me=T.B.me[0]; me.hp=me.max=3000; me.br=5; u.br=5; me.fid=u.fid=99; me.idle.w=u.idle.w=0; u.next=fa||'claw'; me.spd=fa?1:999; if(fa){u.wound=fa==='slam'?1:0;} await g.run(.05);
 T.Battle.act(fa?'claw':move); await g.run((+start)/60,60); for(let i=0;i<n;i++){ if(i) await g.run((+step)/60,60); const q=g.real,k=q.width/390; x.drawImage(q,0,0,390*k,575*k,i*cw,ri*ch,cw-3,ch-3);} errs.push(...g.errors.slice(0,1)); }
fs.writeFileSync('./'+out+'.png',c.toBuffer('image/png')); if(errs.length) console.log(out,errs);
