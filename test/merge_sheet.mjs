import {createCanvas} from '@napi-rs/canvas'; import fs from 'fs'; const D=new URL('../',import.meta.url).pathname;
const src=['src/1-art.js','src/2-data.js','fusion/fusion.js'].map(f=>fs.readFileSync(D+f,'utf8')).join('\n')+';return {SP,FUSION,drawDragon,TYPES};';
const {SP,FUSION,drawDragon,TYPES}=new Function('spOf',src.replace(/const spOf\b/,'const spOf_')+'')(id=>SPX(id)); function SPX(id){return SP.find(s=>s.id===id);}
const out=process.argv[2],from=+process.argv[3],to=+process.argv[4]; const prs=[]; const by={}; for(const s of SP)(by[s.els[0]]||=[]).push(s); const ts=Object.keys(by); let q=0;
for(let i=0;i<ts.length;i++)for(let j=i+1;j<ts.length;j++){const a=by[ts[i]],b=by[ts[j]];q++;prs.push([a[q%a.length],b[(q>>1)%b.length]]);}
const l=prs.slice(from,to),cols=6,cw=260,ch=230,c=createCanvas(cols*cw,Math.ceil(l.length/cols)*ch),g=c.getContext('2d');g.fillStyle='#ead9b4';g.fillRect(0,0,c.width,c.height);
l.forEach(([a,b],i)=>{const s=FUSION.species(a.id,b.id);g.save();g.beginPath();g.rect((i%cols)*cw,Math.floor(i/cols)*ch,cw,ch);g.clip();g.translate((i%cols+.55)*cw,(Math.floor(i/cols)+1)*ch-24);g.scale(.62,.62);drawDragon(g,s,3,{t:1.3});g.restore();g.fillStyle='#322';g.font='14px sans-serif';g.fillText(s.names[0]+': '+s.els.join('+'),(i%cols)*cw+8,(Math.floor(i/cols)+1)*ch-6);}); fs.writeFileSync('./'+out+'.png',c.toBuffer('image/png'));
