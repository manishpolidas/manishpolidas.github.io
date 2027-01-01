// Draws the town and its machines: assets/works/*.svg, each with both lights (name.svg, name.svg#n). node draw.mjs; prints where every machine stands.
import fs from 'node:fs';
/* ---------- the iso drawing kit ---------- */
const U=20,CX=.866,P=17;
const C={coral:['#FF8C78','#F7674F','#CE4836'],sun:['#FFDB73','#FBBD2E','#D8941A'],white:['#FFFFFF','#E6F3EF','#C0DCD4'],teal:['#45B29E','#26897A','#17665B'],ink:['#2F675D','#174C43','#0E332D'],mint:['#DDF5EC','#ACDFCF','#88C8B6'],sky:['#9ADCF5','#5BB8DF','#3A8DB6'],pink:['#FFD0D8','#F6A3B3','#D77F91'],plate:['#F1FBF7','#CBE9DF','#A3D2C4']};
const pr=(x,y,z=0)=>[(x-y)*CX*U,(x+y)*.5*U-z*U];
const r1=n=>Math.round(n*10)/10;
let B='';
const pts=a=>a.map(p=>r1(p[0])+' '+r1(p[1])).join('L');
const poly=(a,f,x='')=>{B+=`<path d="M${pts(a)}Z" fill="${f}"${x}/>`};
const q3=(a,f,x)=>poly(a.map(p=>pr(...p)),f,x);
const line3=(a,c,w,x='')=>{B+=`<path d="M${pts(a.map(p=>pr(...p)))}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"${x}/>`};
function hull(p){p=[...p].sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const h=[];for(const s of[p,[...p].reverse()]){const b=h.length;for(const q of s){while(h.length>=b+2){const[o,a]=[h[h.length-2],h[h.length-1]];if((a[0]-o[0])*(q[1]-o[1])-(a[1]-o[1])*(q[0]-o[0])<=0)h.pop();else break}h.push(q)}h.pop()}return h}
function shadow(x,y,w,d,h,z=0){const a=h*.55,b=-h*.12;poly(hull([[x,y],[x+w,y],[x+w,y+d],[x,y+d],[x+a,y+b],[x+w+a,y+b],[x+w+a,y+d+b],[x+a,y+d+b]].map(p=>pr(p[0],p[1],z))),'#0E332D',' opacity=".13"')}
/* box: corner x,y,z and size */
function box(x,y,z,w,d,h,c,o={}){c=C[c]||c;
 q3([[x,y+d,z],[x+w,y+d,z],[x+w,y+d,z+h],[x,y+d,z+h]],c[1]);
 q3([[x+w,y,z],[x+w,y+d,z],[x+w,y+d,z+h],[x+w,y,z+h]],c[2]);
 q3([[x,y,z+h],[x+w,y,z+h],[x+w,y+d,z+h],[x,y+d,z+h]],c[0]);
 if(!o.noedge)line3([[x,y+d,z+h],[x+w,y+d,z+h],[x+w,y,z+h]],'#fff',1.1,' opacity=".55"')}
const circ=(x,y,z,r,ax='z',n=32)=>Array.from({length:n},(_,i)=>{const a=i/n*Math.PI*2,c=Math.cos(a)*r,s=Math.sin(a)*r;return ax=='z'?pr(x+c,y+s,z):ax=='x'?pr(x,y+c,z+s):pr(x+c,y,z+s)});
/* upright cylinder */
function cyl(x,y,z,r,h,c,o={}){c=C[c]||c;const r2=o.r2??r;
 const lo=circ(x,y,z,r),hi=circ(x,y,z+h,r2);poly(hull([...lo,...hi]),c[1]);
 const rx=r*1.2247,rx2=r2*1.2247,X=pr(x,y)[0];
 const half=(k)=>{const a=circ(x,y,z,r).filter(p=>p[0]>=X+rx*U*k),b=circ(x,y,z+h,r2).filter(p=>p[0]>=X+rx2*U*k);return hull([...a,...b])};
 poly(half(.1),c[2]);poly(hi,c[0]);}
/* lying roller along x or y, starting at x,y,z (centre of first end) */
function roll(x,y,z,r,len,ax,c,o={}){c=C[c]||c;const e=ax=='x'?[x+len,y]:[x,y+len];
 const a=circ(x,y,z,r,ax),b=circ(e[0],e[1],z,r,ax);
 poly(hull([...a,...b]),c[1]);
 const g=(t)=>ax=='x'?[pr(x,y+Math.cos(t)*r,z+Math.sin(t)*r),pr(x+len,y+Math.cos(t)*r,z+Math.sin(t)*r)]:[pr(x+Math.cos(t)*r,y,z+Math.sin(t)*r),pr(x+Math.cos(t)*r,y+len,z+Math.sin(t)*r)];
 poly(hull([...g(1.1),...g(1.9)]),c[0]);
 poly(b,o.end||c[2]);if(o.hub!==0)poly(circ(e[0],e[1],z,r*.42,ax),o.hub||'#fff')}
function ball(x,y,z,r,c){c=C[c]||c;const[X,Y]=pr(x,y,z);B+=`<circle cx="${r1(X)}" cy="${r1(Y)}" r="${r*U}" fill="${c[1]}"/><path d="M${r1(X+r*U*.25)} ${r1(Y-r*U*.97)}a${r*U} ${r*U} 0 0 1 0 ${r1(r*U*1.94)}a${r*U*1.5} ${r*U*1.5} 0 0 0 0 ${r1(-r*U*1.94)}" fill="${c[2]}"/><ellipse cx="${r1(X-r*U*.3)}" cy="${r1(Y-r*U*.42)}" rx="${r*U*.34}" ry="${r*U*.22}" fill="${c[0]}"/>`}
/* flat art on a plane: t top, l left-front (along x), r right-front (along y) */
function plane(t,x,y,z,inner){const[X,Y]=pr(x,y,z);const m={t:[CX,.5,-CX,.5],l:[CX,.5,0,1],r:[CX,-.5,0,1]}[t];B+=`<g transform="matrix(${m} ${r1(X)} ${r1(Y)})">${inner}</g>`}
const R=(x,y,w,h,f,r=0)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}"${r?` rx="${r}"`:''}/>`;
function paper(x,y,z,w=1.6,d=2.1,n=1,o={}){for(let i=0;i<n;i++){const k=z+i*.12;q3([[x,y+d,k],[x+w,y+d,k],[x+w,y+d,k+.1],[x,y+d,k+.1]],'#CFE5DD');q3([[x+w,y,k],[x+w,y+d,k],[x+w,y+d,k+.1],[x+w,y,k+.1]],'#9FC7BA');q3([[x,y,k+.1],[x+w,y,k+.1],[x+w,y+d,k+.1],[x,y+d,k+.1]],'#fff')}
 const k=z+n*.12-.02;if(!o.blank)for(let i=0;i<4;i++)q3([[x+.25,y+.35+i*.4,k],[x+w-(i==3?.7:.25),y+.35+i*.4,k],[x+w-(i==3?.7:.25),y+.5+i*.4,k],[x+.25,y+.5+i*.4,k]],i?'#BFDAD1':(o.c||'#F7674F'))}
function worker(x,y,z,c='coral',hat='sun'){const[X,Y]=pr(x,y,z);const k=C[c],h=C[hat];
 B+=`<g transform="translate(${r1(X)} ${r1(Y)})"><ellipse cx="4" cy="0" rx="10" ry="4.5" fill="#0E332D" opacity=".15"/><path d="M-5-10v9h4v-9zM1-10v9h4v-9z" fill="#174C43"/><path d="M-7-10v-10a7 7 0 0 1 14 0v10z" fill="${k[1]}"/><path d="M1-10v-16.8a7 7 0 0 1 6 6.8v10z" fill="${k[2]}"/><circle cy="-31" r="6.5" fill="#FFD9B8"/><path d="M-8-32a8 8 0 0 1 16 0l2 1.6h-20z" fill="${h[1]}"/><path d="M1-40a8 8 0 0 1 7 8h-7z" fill="${h[2]}"/></g>`}
function tree(x,y,s=1,k=0){const[X,Y]=pr(x,y);const a=[['#45B29E','#26897A','#17665B'],['#7CCDB4','#4FAF96','#338C76']][k%2];
 B+=`<g transform="translate(${r1(X)} ${r1(Y)}) scale(${s})"><ellipse cx="14" cy="-1" rx="26" ry="9" fill="#0E332D" opacity=".13"/><path d="M-3-16h6v16h-6z" fill="#A8603F"/>`+(k%3==0?`<path d="M0-84L22-20a24 9 0 0 1-44 0z" fill="${a[1]}"/><path d="M0-84L22-20a24 9 0 0 1-14 8z" fill="${a[2]}"/>`:`<circle cy="-38" r="25" fill="${a[1]}"/><path d="M5-62.500a25 25 0 0 1 0 49a40 40 0 0 0 0-49" fill="${a[2]}"/><ellipse cx="-8" cy="-50" rx="9" ry="6" fill="${a[0]}"/>`)+'</g>'}
/* ---------- the machines. each draws round 0,0 ---------- */
const M={
 press:{back(){shadow(-3,-2,6.2,6,7);box(-3,-2,0,6,6.4,1.5,'coral');
   plane('l',-3,4.4,1.5,R(8,7,50,15,'#0E332D',3)+`<circle cx="75" cy="14" r="6" fill="#FBBD2E"/><circle cx="93" cy="14" r="6" fill="#fff"/>`);
   plane('r',3,4.4,1.5,[0,1,2,3].map(i=>R(14+i*26,8,15,5,'#FF8C78',2)+R(14+i*26,17,15,5,'#FF8C78',2)).join(''));
   box(-2,-1.6,1.5,4,5.6,.25,'ink');
   box(-3,-1.8,1.5,.9,1.6,7,'white');
   line3([[-2.5,-.2,2.4],[-2.5,-.2,7.6]],'#ACDFCF',3)},
  head(){box(-1.9,-2.1,6,3.8,3.9,.5,'white');box(-1.5,-1.7,6.5,3,3,.45,'sun');cyl(0,-.2,6.95,.72,2.1,'mint')},
  front(){box(2.1,-1.8,1.5,.9,1.6,7,'white');box(-3.1,-2,8.5,6.2,2.5,1.4,'coral');
   plane('l',-3.1,.5,9.9,[0,1,2,3,4].map(i=>`<path d="M${12+i*22} 24l9-18h11l-9 18z" fill="${i%2?'#fff':'#FBBD2E'}"/>`).join(''));
   cyl(0,-.7,9.9,.95,.5,'sun');cyl(0,-.7,10.4,.5,.6,'ink');
   box(3,-1.5,3,.5,1,2,'ink');plane('r',3.5,-.5,5,`<circle cx="10" cy="12" r="6" fill="#FBBD2E"/><circle cx="10" cy="29" r="5" fill="#fff"/>`)}},
 merge:{draw(){shadow(-2.6,-2.4,5,4.8,5);box(-2.5,-2.3,0,5,4.7,1.2,'teal');
   box(-2.5,-2.3,1.2,1.7,2,3.6,'white');box(.9,-2.3,1.2,1.6,2,2.6,'white');
   paper(-2.45,-2.25,4.8,1.6,1.9,4,{c:'#26897A'});paper(.9,-2.25,3.8,1.55,1.9,4);
   q3([[-.8,-2.1,4.6],[-.8,-.5,4.6],[-.3,1,2.9],[-.3,-.6,2.9]],C.sun[0]);
   box(-1.6,-.4,1.2,3.2,2.7,1.7,'coral');plane('l',-1.6,2.3,2.9,R(12,9,42,6,'#0E332D',3)+R(12,20,42,6,'#0E332D',3));paper(-.9,-.1,2.9,1.7,2.1,2,{})}},
 split:{draw(){shadow(-2.6,-2.2,5,4.6,5);box(-2.5,-2.2,0,5,4.6,1.2,'sun');plane('l',-2.5,2.4,1.2,[0,1,2,3].map(i=>`<path d="M${6+i*24} 24l9-24h11l-9 24z" fill="#0E332D"/>`).join(''));
   paper(-2.2,-1.1,1.2,1.8,2.7,5,{});paper(.45,-1.1,1.2,1.8,2.7,5,{});
   box(-.35,-2.1,1.2,.7,.9,5.2,'ink');
   q3([[0,-1.2,5.8],[0,2.2,4.1],[0,2.2,2.6],[0,-1.2,2.6]],'#fff');q3([[0,-1.2,3],[0,2.2,3],[0,2.2,2.5],[0,-1.2,2.5]],'#9FC7BA');
   box(-.3,-1.3,5.8,.6,3.9,.6,'coral');roll(0,2.6,6.1,.38,1,'y','ink')}},
 sign:{draw(){shadow(-2.6,-2.3,5,4.6,5);box(-2.5,-2.3,0,5,4.6,1,'sky');paper(-1.5,-1.2,1,2.9,3.2,3,{c:'#5BB8DF'});
   line3([[-.7,1.5,1.5],[-.4,.9,1.5],[-.1,1.6,1.5],[.3,1,1.5],[.5,1.5,1.5],[1,1.2,1.5]],'#0E332D',2.6);
   box(-2.4,-2.2,1,1,1,5.4,'white');box(-2.4,-2.2,6.4,4,1,.8,'coral');box(.9,-2.1,5.2,.5,.8,1.3,'ink');
   const a=pr(1,1.2,1.5),b=pr(1.5,-.6,5.9);B+=`<g transform="translate(${r1(a[0])} ${r1(a[1])}) rotate(${r1(Math.atan2(b[1]-a[1],b[0]-a[0])*57.3)})"><path d="M0 0L18-8v16z" fill="#fff"/><path d="M0 0L18 0v8z" fill="#C0DCD4"/><path d="M0 0l7-3v6z" fill="#0E332D"/><path d="M18-9h58v9H18z" fill="#FFDB73"/><path d="M18 0h58v9H18z" fill="#FBBD2E"/><path d="M76-9h12a9 9 0 0 1 0 18H76z" fill="#F7674F"/><path d="M58-9h5v18h-5z" fill="#0E332D"/></g>`}},
 stamp:{draw(){shadow(-2.5,-2.4,5,4.8,7);box(-2.5,-2.4,0,5,4.8,1,'pink');paper(-1.4,-1.2,1,3.3,3.3,3,{blank:1});
   plane('t',-1.4,-1.2,1.4,`<circle cx="33" cy="33" r="19" fill="none" stroke="#F7674F" stroke-width="4"/><path d="M24 33l7 7 12-14" fill="none" stroke="#F7674F" stroke-width="4"/>`);
   box(-2.4,-2.3,1,.9,.9,7.1,'teal');box(1.5,-2.3,1,.9,.9,7.1,'teal');box(-2.4,-2.3,8.1,4.8,1.9,.8,'teal');
   box(-1.5,-1.4,3.3,3,3,.5,'ink');box(-1.6,-1.5,3.8,3.2,3.2,.7,'coral');cyl(0,0,4.5,.55,1.6,'sun',{r2:.45});ball(0,0,6.6,.95,'sun');cyl(0,-.6,7.3,.35,.9,'ink')}},
 ocr:{draw(){shadow(-2.5,-2.4,5,4.8,5);box(-2.5,-2.4,0,5,4.8,1.3,'white');plane('l',-2.5,2.4,1.3,R(10,8,44,6,'#26897A',3)+`<circle cx="76" cy="12" r="6" fill="#F7674F"/>`);
   paper(-1.5,-.9,1.3,3.2,2.8,2,{c:'#26897A'});q3([[-1.5,.9,1.6],[1.7,.9,1.6],[1.7,1.15,1.6],[-1.5,1.15,1.6]],'#FBBD2E');
   box(-2.3,-2.2,1.3,1.1,1,3.2,'teal');box(-2.3,-2.2,4.5,3.6,1,.9,'teal');
   const[X,Y]=pr(.4,.2,4.5);B+=`<g transform="translate(${r1(X)} ${r1(Y)})"><path d="M22 20l26 27" stroke="#0E332D" stroke-width="13" stroke-linecap="round"/><path d="M26 24l21 22" stroke="#F7674F" stroke-width="7" stroke-linecap="round"/><circle r="34" fill="#0E332D"/><circle r="28" fill="#9ADCF5"/><path d="M-20 20A28 28 0 0 0 20-20z" fill="#5BB8DF"/><path d="M-14-6h28M-14 4h18" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M-34 0a34 34 0 0 1 34-34v6a28 28 0 0 0-28 28z" fill="#2F675D"/></g>`}},
 redact:{draw(){shadow(-2.6,-2.3,5.2,4.6,4);box(-2.6,-2.3,0,5.2,4.6,1,'coral');paper(-2,-1.7,1,4,3.6,2,{blank:1});
   plane('t',-2,-1.7,1.22,R(8,10,64,6,'#BFDAD1')+R(8,22,42,6,'#BFDAD1')+R(8,34,64,9,'#0E332D')+R(8,49,50,9,'#0E332D')+R(8,63,30,4,'#BFDAD1'));
   box(-2.5,-2.2,1,.6,.8,3.4,'white');box(1.9,-2.2,1,.6,.8,3.4,'white');box(-2.5,-2.2,4.4,5,.8,.6,'sun');
   line3([[1.95,-1,4.6],[1.95,.2,2.6]],'#174C43',6);line3([[-2.1,-1,4.6],[-2.1,.2,2.6]],'#174C43',6);
   roll(-1.9,.2,2.3,1,3.8,'x','ink',{hub:'#FBBD2E'})}},
 vault:{draw(){shadow(-2.5,-2.3,5,4.6,5.5);box(-2.5,-2.3,0,5,4.6,.6,'ink');box(-2.2,-2,.6,4.4,4,4.8,'teal');
   box(-2.3,-2.1,5.4,4.6,4.2,.5,'white');
   poly(circ(0,2.02,3,1.75,'y'),'#0E332D');poly(circ(0,2.3,3,1.6,'y'),'#FBBD2E');poly(circ(0,2.3,3,1.2,'y'),'#FFDB73');
   for(let i=0;i<4;i++){const a=i*Math.PI/4+.2;line3([[Math.cos(a)*.85,2.5,3+Math.sin(a)*.85],[-Math.cos(a)*.85,2.5,3-Math.sin(a)*.85]],'#0E332D',4)}
   poly(circ(0,2.6,3,.34,'y'),'#F7674F');
   plane('r',2.2,2,5.4,R(20,16,40,50,'#26897A',4)+`<circle cx="40" cy="35" r="8" fill="#FBBD2E"/><path d="M36 36h8l3 18H33z" fill="#FBBD2E"/>`)}},
 word:{draw(){shadow(-2.5,-2.3,5,4.6,5);box(-2.5,-2.3,0,5,4.6,1,'ink');box(-2.3,-2.1,1,4.2,2.9,3.4,'sky');
   plane('l',-2.3,.8,4.4,R(8,8,64,44,'#fff',5)+`<path d="M26.9 17Q27.6 16.9 28.6 16.9Q29.6 16.8 30.4 16.8Q31.1 16.8 32.1 16.9Q33.2 16.9 33.9 17.1L42.1 42.6Q41.4 43 40.4 43.1Q39.4 43.3 38.6 43.3Q37.1 43.3 36.3 42.7Q35.5 42 34.9 40L32.2 30.4Q31.8 28.8 31.2 26.7Q30.6 24.5 30.1 22.6H29.9Q29.7 23.6 29.4 24.9Q29.1 26.2 28.7 27.5Q28.4 28.8 28.1 29.8L24.2 43Q23.6 43.2 23 43.2Q22.3 43.2 21.6 43.2Q20.9 43.2 20.1 43.2Q19.2 43.1 18.7 42.9L18.5 42.5ZM27.3 37.6Q27 37.6 26.7 37.6Q26.3 37.5 26 37.5Q25.6 37.5 25.4 37.5H22.2L24 32.8H26.8Q27.1 32.8 27.4 32.8Q27.8 32.8 28.1 32.8Q28.5 32.8 28.7 32.8H31.5Q31.8 32.8 32.1 32.8Q32.5 32.8 32.8 32.8Q33.2 32.8 33.4 32.8H36.3L37.9 37.5H34.7Q34.4 37.5 34.1 37.5Q33.7 37.5 33.3 37.6Q33 37.6 32.7 37.6ZM43.5 37.8Q43.5 35.5 44.6 34.1Q45.6 32.6 47.4 31.9Q49.1 31.2 51 31.2Q51.9 31.2 53.2 31.2Q54.5 31.3 55.5 31.5V35.2Q54.7 35.1 53.6 35Q52.4 35 51.7 35Q50.4 35 49.8 35.7Q49.3 36.4 49.3 37.4Q49.3 38.2 49.8 38.7Q50.2 39.2 51 39.2Q52.2 39.2 53.4 38.4Q54.5 37.5 55.4 36.1L56.2 39.9Q55.4 40.8 54.5 41.6Q53.5 42.4 52.3 43Q51 43.6 49.3 43.6Q47.3 43.6 46.1 42.7Q44.8 41.8 44.1 40.5Q43.5 39.2 43.5 37.8ZM60.7 40.2Q60.6 41 60 42Q59.5 42.9 58.9 43.3Q57.3 43.3 56.2 42.5Q55.1 41.8 54.5 40.8Q53.9 39.7 53.8 38.7V30.6Q53.8 29.4 53.2 28.8Q52.6 28.2 51.3 28.2Q50.1 28.2 48.6 28.6Q47.2 28.9 45.7 29.4Q45 28.7 44.7 27.5Q44.3 26.4 44.2 25.3Q45.5 24.7 47.1 24.4Q48.6 24 50.2 23.8Q51.7 23.6 52.9 23.6Q54.6 23.6 56.1 24.2Q57.7 24.8 58.7 26.2Q59.7 27.6 59.7 30.1V37.8Q59.7 38.6 60 39.2Q60.2 39.9 60.7 40.2Z" fill="#0E332D"/>`);
   box(-1.6,-1.7,4.4,2.8,1.9,.5,'white');paper(-1.1,-1.5,4.9,1.8,1.5,4,{c:'#F7674F'});
   plane('r',1.9,.8,4.4,[0,1,2].map(i=>R(12,12+i*12,34,5,'#9ADCF5',2)).join(''));
   box(-1.7,.9,1,3,1.3,.35,'sun');paper(-1.3,1,1.35,2.2,1.1,2,{blank:1})}},
 hopper:{draw(){shadow(-2.5,-2.3,5,4.6,5);box(-2.4,-2.2,0,4.8,4.4,1.1,'teal');box(-1.7,-1.6,1.1,3.4,3.2,2,'white');plane('l',-1.7,1.6,3.1,R(10,9,48,20,'#0E332D',4)+R(15,15,38,8,'#FBBD2E',2));
   cyl(0,0,3.1,.9,1.9,'sun',{r2:2.1});poly(circ(0,0,5,1.75),'#0E332D');box(-.9,-.7,4.8,.9,.9,1.2,'coral');ball(.5,.3,5.5,.55,'sky');paper(-.1,-1.2,5.3,1,1.1,3,{blank:1})}},
 camera:{draw(){shadow(-2.5,-2,5,4,4);box(-2.6,-1.9,0,5.2,3.8,.5,'ink');box(-2.4,-1.7,.5,4.8,3.4,3.4,'pink');box(-1.5,-1.4,3.9,2,2.6,.8,'coral');cyl(1.5,-.2,3.9,.5,.4,'sun');
   poly(circ(0,1.72,2.2,1.4,'y'),'#fff');roll(0,1.7,2.2,1.1,.8,'y','ink',{end:'#2F675D',hub:'#9ADCF5'})}},
 print:{draw(){shadow(-2.6,-2.2,5.2,4.4,4);box(-2.6,-2.1,0,5.2,4.2,1.2,'white');box(-2.6,-2.1,1.7,5.2,4.2,1.9,'sun');q3([[-2.6,2.1,1.2],[2.6,2.1,1.2],[2.6,2.1,1.7],[-2.6,2.1,1.7]],'#0E332D');q3([[2.6,2.1,1.2],[2.6,-2.1,1.2],[2.6,-2.1,1.7],[2.6,2.1,1.7]],'#0E332D');
   q3([[-1.5,1.9,1.45],[1.5,1.9,1.45],[1.5,4,.9],[-1.5,4,.9]],'#fff');q3([[-1,2.5,1.3],[1,2.5,1.3],[1,2.8,1.23],[-1,2.8,1.23]],'#F7674F');q3([[-1,3.1,1.14],[1,3.1,1.14],[1,3.3,1.1],[-1,3.3,1.1]],'#BFDAD1');
   q3([[-1.5,-1.4,3.6],[1.5,-1.4,3.6],[1.5,-2.2,5.8],[-1.5,-2.2,5.8]],'#fff');roll(-2.2,.2,3.9,.5,4.4,'x','teal')}},
 office:{draw(){shadow(-2.5,-2,5,4,6);box(-2.5,-2,0,2.3,4,6,'teal');box(0,-2,0,2.4,4,4.4,'white');
   for(let i=0;i<4;i++)plane('l',-2.5,2,5.8-i*1.4,R(5,4,36,21,'#45B29E',3)+R(15,11,16,5,'#FBBD2E',2));
   for(let i=0;i<3;i++)plane('l',0,2,4.2-i*1.4,R(5,4,38,21,'#fff',3)+R(16,11,16,5,'#F7674F',2));
   paper(.4,-1.2,4.4,1.7,2.2,6)}},
 shop:{draw(){shadow(-2.5,-2,5,4,4.5);box(-2.5,-2,0,5,4,1.9,'white');plane('l',-2.5,2,1.9,R(6,8,88,7,'#26897A',3));box(-2.3,-1.9,1.9,.3,.3,2.5,'ink');box(2,-1.9,1.9,.3,.3,2.5,'ink');box(-1.7,.2,1.9,1.2,1.2,1,'coral');cyl(.9,.8,1.9,.6,.3,'sun');cyl(.9,.8,2.2,.6,.3,'sun');cyl(.9,.8,2.5,.6,.3,'sun');
   for(let i=0;i<5;i++)q3([[-2.6+i*1.04,-2.1,5.6],[-1.56+i*1.04,-2.1,5.6],[-1.56+i*1.04,2.3,4.3],[-2.6+i*1.04,2.3,4.3]],i%2?'#fff':'#F7674F');
   for(let i=0;i<5;i++)q3([[-2.6+i*1.04,2.3,4.3],[-1.56+i*1.04,2.3,4.3],[-1.56+i*1.04,2.3,3.8],[-2.6+i*1.04,2.3,3.8]],i%2?'#E6F3EF':'#CE4836')}},
 study:{draw(){shadow(-2.3,-2,4.6,4,4.5);[['coral',0,0],['white',.2,.9],['teal',-.15,1.8],['sun',.1,2.7]].forEach(([c,o,z])=>{box(-2.2+o,-1.7,z,4.2,3.4,.9,c,{});q3([[-2+o,1.72,z+.2],[1.7+o,1.72,z+.2],[1.7+o,1.72,z+.68],[-2+o,1.72,z+.68]],'#fff')});
   cyl(0,0,3.6,1.1,.8,'ink');box(-1.6,-1.6,4.4,3.2,3.2,.22,'ink');line3([[0,0,4.64],[1.2,1.62,4.64],[1.2,1.62,3.5]],'#FBBD2E',3)}},
 home:{draw(){shadow(-2.3,-2,4.6,4,5);box(-2.2,-1.9,0,4.4,3.8,2.8,'white',{noedge:1});plane('l',-2.2,1.9,2.8,R(36,14,20,42,'#F7674F',3)+R(8,14,20,20,'#9ADCF6',3)+R(64,14,17,20,'#9ADCF6',3));plane('r',2.2,1.9,2.8,R(24,14,26,22,'#9ADCF6',3));
   q3([[2.2,1.9,2.8],[2.2,-1.9,2.8],[2.2,0,5.1]],'#C0DCD4');box(-1.4,-1.3,3.4,.8,.8,2.4,'sun');
   q3([[-2.5,-.05,5.3],[2.5,-.05,5.3],[2.5,2.3,2.5],[-2.5,2.3,2.5]],'#26897A');q3([[2.5,-.05,5.3],[2.5,2.3,2.5],[2.5,2.3,2.2],[2.5,-.05,5]],'#17665B');q3([[2.5,-.05,5.3],[2.5,-2.3,2.5],[2.5,-2.3,2.2],[2.5,-.05,5]],'#17665B')}},
 dock:{draw(){shadow(-5.4,-5.4,8.4,5,6);box(-5.4,-5.4,0,8.4,4.6,5,'white');
   plane('l',-5.4,-.8,5,R(14,26,64,74,'#0E332D',3)+R(14,26,64,16,'#2F675D',3)+R(14,46,64,4,'#2F675D')+R(92,26,64,74,'#0E332D',3)+R(100,66,20,34,'#F7674F')+R(122,76,24,24,'#FBBD2E'));
   plane('r',3,-.8,5,[0,1,2].map(i=>R(10+i*27,30,17,22,'#9ADCF6',3)).join(''));
   box(-5.7,-5.7,5,9,5.2,.7,'coral');cyl(-3,-3.3,5.7,.8,1.3,'sun');cyl(-.6,-3.3,5.7,.8,1.9,'sun');
   for(let i=0;i<8;i++)q3([[-5.4+i*1.05,-.8,4.2],[-4.35+i*1.05,-.8,4.2],[-4.35+i*1.05,.7,3.4],[-5.4+i*1.05,.7,3.4]],i%2?'#fff':'#FBBD2E');
   shadow(-2,1.2,4.6,4.4,1.4);box(-2,1.1,0,4.6,4.6,1.2,'sun');box(-1.7,1.4,1.2,4,4,.2,'ink');plane('l',-2,5.7,1.2,[0,1,2,3].map(i=>`<path d="M${4+i*23} 24l9-24h11l-9 24z" fill="#0E332D"/>`).join(''));
   worker(-3.6,3.4,0,'coral','sun');worker(4.4,2.6,0,'sky','white');box(3.6,-4.8,0,1.6,1.6,1.5,'pink');box(3.9,-2.6,0,1.3,1.3,1.1,'teal')}},
 delivery:{draw(){shadow(-3.4,-6.2,9,4.2,5);
   roll(-1.6,-6,.8,.85,4,'y','ink');roll(4.3,-6,.8,.85,4,'y','ink');
   box(-3.6,-6.2,.9,6.9,4.1,4.6,'white');plane('l',-3.6,-2.1,5.5,R(10,12,118,66,'#26897A',6)+`<path d="M24 34h54v-13l32 24-32 24v-13H24z" fill="#FFDB73"/>`);
   box(3.3,-6,.9,2.7,3.7,3.4,'coral');plane('l',3.3,-2.3,4.3,R(9,10,32,24,'#9ADCF5',4));plane('r',6,-2.3,4.3,R(8,9,58,25,'#9ADCF5',4)+`<circle cx="12" cy="52" r="6" fill="#FFDB73"/><circle cx="62" cy="52" r="6" fill="#FFDB73"/>`);
   roll(-1.7,-2.900,.8,.85,.9,'y','ink');roll(4.3,-2.900,.8,.85,.9,'y','ink');
   if(alone)return;shadow(-4.4,.6,5.2,5.4,1.2);cyl(-2.2,2.9,0,3.2,.9,'sun');cyl(-2.2,2.9,.9,2.8,.3,'white');
   worker(3.4,2,0,'sky','sun');worker(3,5,0,'coral','white')}}
};
/* ---------- where everything stands ---------- */
const CELLS=w=>({arr:[0,0],mark:[1,0],small:[1,1],priv:[2,1],from:w?[1,2]:[2,2],into:w?[2,2]:[1,2],photo:[0,-1],print:[2,0],many:[1,-1],shop:[3,1],study:[2,-1],home:[3,0],dock:w?[0,2]:[3,2],out:[3,-1],park:w?[3,2]:[0,2],pond:[0,1]});
const COL={arr:'coral',mark:'sky',small:'sun',into:'teal',from:'pink',photo:'coral',priv:'teal',print:'sky',many:'sun',shop:'pink',study:'sky',home:'coral'};
let alone=0;
const LA=[-3,3],RB=[3,-3],O=[0,0];
const MACH={merge:['arr',LA],split:['arr',RB],sign:['mark',LA],stamp:['mark',RB],press:['small',LA],ocr:['small',RB],redact:['priv',LA],vault:['priv',RB],word:['from',O],hopper:['into',O],camera:['photo',O],print:['print',O],office:['many',O],shop:['shop',O],study:['study',O],home:['home',O],dock:['dock',O],delivery:['out',O]};
/* ---------- colours by night ---------- */
const NIGHT={'#FFFFFF':'#DCEBE6','#E6F3EF':'#A7C4BB','#C0DCD4':'#7C9F95','#DCEFE8':'#7C9F95','#A6DFCD':'#124039','#CDF0E4':'#1B5147','#8ACDB9':'#0F3B34','#6BB5A0':'#0B2E29','#FFE4DD':'#4F3A41','#FFF2CC':'#454A2C','#DDF3FC':'#264A5C','#FFE8ED':'#573B47','#D3F2E7':'#1F5549','#26897A':'#1F7264','#5FBBA2':'#57AD96','#8FD8EE':'#1E5B70','#B5E7F5':'#39809A','#9ADCF6':'#FFE08A','#0E332D':'#051B18','#174C43':'#103A33','#2F675D':'#2B675B','#CFE5DD':'#A7C4BB','#9FC7BA':'#6F968A','#BFDAD1':'#93B5AA','#F1FBF7':'#CFE2DB'};
const up=c=>{c=c.toUpperCase();return c.length==4?'#'+[...c.slice(1)].map(x=>x+x).join(''):c};
const dim=c=>'#'+[1,3,5].map(i=>Math.round(parseInt(c.slice(i,i+2),16)*.86).toString(16).padStart(2,'0')).join('');
/* One file with both lights: name.svg by day, name.svg#n by night. Every colour is a class. */
function file(name,body,vb){const seen=new Map(),cls=c=>{c=up(c);if(!seen.has(c)){const n=seen.size;seen.set(c,String.fromCharCode(97+n%26)+(n>25?Math.floor(n/26):''))}return seen.get(c)};
 body=body.replace(/ fill="(#[0-9A-Fa-f]+)"/g,(_,c)=>` class="${cls(c)}"`).replace(/ stroke="(#[0-9A-Fa-f]+)"/g,(_,c)=>` class="${cls(c)}_"`).replace(/<(\w+)([^>]*?) class="([^"]+)"([^>]*?) class="([^"]+)"/g,'<$1$2 class="$3 $5"$4');
 // the same colour twice in a row is one shape
 for(let i=0;i<3;i++)body=body.replace(/<path d="([^"]*)" class="(\w+)"\/><path d="([^"]*)" class="\2"\/>/g,'<path d="$1$3" class="$2"/>');
 const css=(f)=>[...seen].map(([c,k])=>f(k,c)).join('');
 const has=k=>body.includes(`${k}_`);
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" id="n" viewBox="${vb.join(' ')}"><style>${css((k,c)=>`.${k}{fill:${c}}${has(k)?`.${k}_{stroke:${c}}`:''}`)}${css((k,c)=>{const n=NIGHT[c]||dim(c);return`:target .${k}{fill:${n}}${has(k)?`:target .${k}_{stroke:${n}}`:''}`})}</style>${body}</svg>`;
 fs.writeFileSync(new URL('../../../assets/works/'+name+'.svg',import.meta.url),svg);return svg.length}
const grab=f=>{B='';f();return B},at=(s,x,y,z=0)=>{const[X,Y]=pr(x,y,z);return`<g transform="translate(${r1(X)} ${r1(Y)})">${s}</g>`};
function rnd(s){return()=>(s=(s*16807)%2147483647)/2147483647}
function town(w){const CELL=CELLS(w),pos=k=>CELL[k].map(v=>v*P),mpos=m=>pos(MACH[m][0]).map((v,i)=>v+MACH[m][1][i]),items=[];let out=grab(()=>{
  q3([[-11.5,-28.5,0],[62.5,-28.5,0],[62.5,45.5,0],[-11.5,45.5,0]],'#A6DFCD');
  const belt=(a,b)=>{const ax=a[0]==b[0]?'y':'x',L=ax=='x'?b[0]-a[0]:b[1]-a[1],w=1.35;
   if(ax=='x'){shadow(a[0],a[1]-w,L,2*w,.7);box(a[0],a[1]-w,0,L,2*w,.6,'white',{noedge:1});q3([[a[0]+.1,a[1]-1,.6],[b[0]-.1,a[1]-1,.6],[b[0]-.1,a[1]+1,.6],[a[0]+.1,a[1]+1,.6]],'#26897A');
    for(let i=1.5;i<L-1;i+=2.4)q3([[a[0]+i-.3,a[1]-.42,.6],[a[0]+i+.35,a[1],.6],[a[0]+i-.3,a[1]+.42,.6]],'#5FBBA2')}
   else{shadow(a[0]-w,a[1],2*w,L,.7);box(a[0]-w,a[1],0,2*w,L,.6,'white',{noedge:1});q3([[a[0]-1,a[1]+.1,.6],[a[0]+1,a[1]+.1,.6],[a[0]+1,b[1]-.1,.6],[a[0]-1,b[1]-.1,.6]],'#26897A');
    for(let i=1.5;i<L-1;i+=2.4)q3([[a[0]-.42,a[1]+i+.3,.6],[a[0],a[1]+i-.35,.6],[a[0]+.42,a[1]+i+.3,.6]],'#5FBBA2')}};
  for(const k of[-.5,.5,1.5])belt([-.47*P,k*P],[3.47*P,k*P]);
  for(const k of[.5,1.5,2.5])belt([k*P,-1.47*P],[k*P,2.47*P]);
  for(const i of[.5,1.5,2.5])for(const j of[-.5,.5,1.5]){cyl(i*P,j*P,0,1.9,.65,'sun');poly(circ(i*P,j*P,.65,1.35),'#F1FBF7');poly(circ(i*P,j*P,.65,.5),'#F7674F')}
  const r=rnd(77),T=[];for(let i=0;i<150;i++){const x=-34+r()*122,y=-54+r()*130,[X,Y]=pr(x,y);if(!(x>-13.5&&x<64.5&&y>-30&&y<47)&&X>-1150&&X<1650&&Y>-480&&Y<1080)T.push([x,y])}
  T.sort((a,b)=>a[0]+a[1]-b[0]-b[1]).forEach((t,i)=>tree(t[0],t[1],.7+r()*.6,i%5))});
 for(const k in CELL){const[x,y]=pos(k);items.push([x+y-900,at(grab(()=>{
   if(k=='pond'||k=='park'){shadow(-6.5,-6.5,13,13,.5);box(-6.5,-6.5,0,13,13,.35,['#CDF0E4','#8ACDB9','#6BB5A0']);poly(circ(1,1,.36,3.3),'#8FD8EE');poly(circ(1.3,1.2,.36,2.5),'#B5E7F5');[[-4.6,-4.4,.9,0],[-1,-5,.75,1],[5,-4.5,.8,2],[-5,0,.7,4],[-4.6,4.8,.85,3],[5,5,.7,1]].forEach(t=>tree(...t));box(-3.4,-1.9,.35,.7,2.8,.5,'coral');return}
   const c=COL[k]||'sun',two=['arr','mark','small','priv'].includes(k);shadow(-6.5,-6.5,13,13,.7);box(-6.5,-6.5,0,13,13,.28,C[c],{noedge:1});box(-6.5,-6.5,.28,13,13,.22,[{coral:'#FFE4DD',sun:'#FFF2CC',sky:'#DDF3FC',pink:'#FFE8ED',teal:'#D3F2E7'}[c],'#FFFFFF','#DCEFE8']);
   line3([[-5.9,-5.9,.5],[5.9,-5.9,.5],[5.9,5.9,.5],[-5.9,5.9,.5],[-5.9,-5.9,.5]],C[c][0],2.5);
   if(!COL[k])return;
   if(!two){tree(-5,-4.8,.7,1);tree(-3.4,-5.2,.5,4);box(-5.2,2.6,.5,1.4,1.4,1.2,c);box(3.9,4,.5,1.2,1.2,1.1,'white');paper(-4.9,4.6,.5,1.1,1.2,3,{blank:1})}
   else{tree(-5.2,-5.2,.65,1);box(4.7,1.6,.5,1.1,1.1,1,c);box(4.9,3.1,.5,.8,.8,.7,'white');paper(-1.2,-5.6,.5,1.2,1.5,4,{blank:1})}}),x,y)])}
 for(const m in MACH){const[x,y]=mpos(m);items.push([x+y,at(machine(m),x,y,.5)])}
 const pe=[[1.2,1.2,'sky','sun'],[17.7,1,'coral','sun'],[35,18.3,'pink','sun'],[2.3,-12.3,'sky','white'],[18,18.5,'sky','sun'],[38.5,-20,'coral','sun'],[29.5,31,'coral','sun'],[38.5,4.5,'pink','white'],[46,21.5,'sun','coral'],[19.5,-12.2,'coral','sun'],[55.5,4.2,'sky','sun'],[20.8,38.2,'coral','white']];
 pe.forEach(([x,y,a,b])=>items.push([x+y+.5,at(grab(()=>worker(0,0,.5,a,b)),x,y)]));
 [[4,25.5,1],[8.5,3,1],[20,-8.5,1],[49,8.5,2],[42.5,33,0]].forEach(([x,y,i])=>items.push([x+y-60,at(grab(()=>paper(-.65,-.85,.62,1.3,1.7,1+i,{c:['#F7674F','#26897A','#FBBD2E'][i]})),x,y)]));
 items.sort((a,b)=>a[0]-b[0]).forEach(i=>out+=i[1]);
 const n=file('town-'+(w?'wide':'tall'),out,VB);console.log(w?'wide':'tall',n);
 return Object.fromEntries(Object.keys(MACH).map(m=>{const[X,Y]=pr(...mpos(m),.5);return[m,[r1(X),r1(Y)]]}))}
const VB=[-1200,-560,2900,1680];
function machine(m){return grab(()=>{const k=M[m];if(m=='press'){k.back();k.head();k.front()}else k.draw();
 if(m=='dock'){for(let i=0;i<14;i++){const z=1.4+i*.19,x=-1.3,y=1.2;q3([[x,y+4.2,z],[x+3.2,y+4.2,z],[x+3.2,y+4.2,z+.15],[x,y+4.2,z+.15]],'#CFE5DD');q3([[x+3.2,y,z],[x+3.2,y+4.2,z],[x+3.2,y+4.2,z+.15],[x+3.2,y,z+.15]],'#9FC7BA');q3([[x,y,z+.15],[x+3.2,y,z+.15],[x+3.2,y+4.2,z+.15],[x,y+4.2,z+.15]],'#fff')}
  plane('t',-1.3,1.2,1.4+13*.19+.15,`<path d="M5 5h54v19H5z" fill="#F7674F"/><path d="M5 27h54v25H5z" fill="#CDF0E4"/><path d="M5 42c10-8 18 4 28-3s14-10 26-7v20H5z" fill="#8FD8EE"/><circle cx="12" cy="46" r="2.400" fill="#0E332D"/><circle cx="50.500" cy="32" r="3" fill="#F7674F"/>`+R(10,12,30,5,'#0E332D')+R(5,56,34,3,'#174C43')+R(5,62,54,2,'#9FC7BA')+R(5,66,54,2,'#9FC7BA')+R(5,70,48,2,'#9FC7BA')+R(5,75,15,5,'#FBBD2E'))}})}
const wide=town(1),tall=town(0);
for(const m in MACH)if(m!='dock'&&m!='delivery')file(m,machine(m),[-110,-230,240,330]);
alone=1;file('van',machine('delivery'),[-35,-205,305,245]); // the lorry without its yard
console.log(JSON.stringify({wide,tall}));
