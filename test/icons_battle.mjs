// Draws the dragon battle game's icons, only needed if it becomes the main page again: node test/icons_battle.mjs [preview folder]
import {createCanvas} from '@napi-rs/canvas'; import fs from 'fs'; const D=new URL('../',import.meta.url).pathname, out=process.argv[2]||D+'icons/';
const {SP,drawDragon}=new Function(fs.readFileSync(D+'src/1-art.js','utf8')+fs.readFileSync(D+'src/2-data.js','utf8')+';return {SP,drawDragon};')();
function icon(n,safe){ const c=createCanvas(n,n),g=c.getContext('2d'); g.scale(n/512,n/512);
  const s=g.createLinearGradient(0,0,0,512); s.addColorStop(0,'#2c5d78'); s.addColorStop(.55,'#e39a4a'); s.addColorStop(1,'#f3cf7a'); g.fillStyle=s; g.fillRect(0,0,512,512);
  g.save(); g.translate(256,300); for(let i=0;i<16;i++){ g.rotate(Math.PI/8); g.beginPath(); g.moveTo(0,0); g.lineTo(-80,-800); g.lineTo(80,-800); g.closePath(); g.fillStyle='rgba(255,240,190,.17)'; g.fill(); } g.restore();
  g.save(); g.translate(256,256); g.scale(safe,safe); g.translate(-256,-256); const z=ZOOM; g.translate(X,Y); g.scale(z,z); drawDragon(g,SP[0],2,{t:1.1,mouth:.55,flap:-.15,rear:.12}); g.restore();
  return c.toBuffer('image/png'); }
const ZOOM=+process.env.Z||2.5, X=+process.env.X||165, Y=+process.env.Y||560;
fs.mkdirSync(out,{recursive:true}); for(const [f,n,k] of [['icon-180',180,1],['icon-192',192,1],['icon-512',512,1],['maskable-512',512,.8]]) fs.writeFileSync(`${out}/${f}.png`,icon(n,k));
