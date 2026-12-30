// Draws the app icons from the adventure's own pictures: node test/icons.mjs [preview folder]
import {createCanvas,loadImage} from '@napi-rs/canvas'; import fs from 'fs'; const D=new URL('../',import.meta.url).pathname, out=process.argv[2]||D+'icons/', S=[D+'adventure-source/sheets/',D+'adventure/sheets/'].find(p=>fs.existsSync(p));
const hero=await loadImage(S+'hero1.png'), lamp=await loadImage(S+'flora.png'), at=JSON.parse(fs.readFileSync(S+'flora.json','utf8')).lamp, pal=await loadImage(S+'b_wispkit1.png');
function icon(n,safe){ const c=createCanvas(n,n),g=c.getContext('2d'); g.scale(n/512,n/512); g.imageSmoothingEnabled=n<400;
  const s=g.createLinearGradient(0,0,0,512); s.addColorStop(0,'#2a1c48'); s.addColorStop(.5,'#7d3f62'); s.addColorStop(.8,'#f0a04f'); g.fillStyle=s; g.fillRect(0,0,512,512);
  g.save(); g.translate(256,256); g.scale(safe,safe); g.translate(-256,-256);
  const r=g.createRadialGradient(256,270,20,256,270,250); r.addColorStop(0,'rgba(255,214,130,.75)'); r.addColorStop(1,'rgba(255,190,110,0)'); g.fillStyle=r; g.fillRect(-100,-100,712,712);
  g.fillStyle='rgba(255,236,190,.9)'; for(const [x,y,k] of [[70,70,8],[440,54,8],[392,120,4],[120,150,4],[256,36,4],[30,190,4],[486,190,4]]) g.fillRect(x,y,k,k);
  g.fillStyle='#33431f'; g.beginPath(); g.ellipse(256,560,480,140,0,0,7); g.fill(); g.fillStyle='#4a5f2a'; g.beginPath(); g.ellipse(256,572,460,140,0,0,7); g.fill();
  g.drawImage(pal,0,0,80,80,-86,-32,480,480); // Foxfire, and the hero with the lantern
  g.drawImage(hero,0,0,48,56,180,130,288,336);
  const L=[372,386], q=g.createRadialGradient(L[0]+35,L[1]+42,8,L[0]+35,L[1]+42,170); q.addColorStop(0,'rgba(255,226,140,.95)'); q.addColorStop(.35,'rgba(255,190,90,.5)'); q.addColorStop(1,'rgba(255,170,70,0)'); g.fillStyle=q; g.fillRect(L[0]-140,L[1]-130,350,350);
  g.fillStyle='#2b2233'; g.fillRect(L[0]+14,L[1]-21,42,7); g.fillRect(L[0]+7,L[1]-14,7,14); g.fillRect(L[0]+56,L[1]-14,7,14); g.drawImage(lamp,...at,L[0],L[1],70,77); g.restore(); return c.toBuffer('image/png'); }
fs.mkdirSync(out,{recursive:true}); for(const [f,n,k] of [['icon-180',180,1],['icon-192',192,1],['icon-512',512,1],['maskable-512',512,.8]]) fs.writeFileSync(`${out}/${f}.png`,icon(n,k));
