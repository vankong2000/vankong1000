const ink='#270e62',milk='#fcfaff',gold='#ffcb32',blue='#045aff',clamp=t=>Math.max(0,Math.min(1,t)),ease=t=>clamp(t)**2*(3-2*clamp(t)),mix=(a,b,t)=>a+(b-a)*t
function grad(x,y,u,v,...colors){let g=c.createLinearGradient(x,y,u,v);colors.forEach((z,i)=>g.addColorStop(i/(colors.length-1),z));return g}
function paint(p,b,k,w=3){if(b){c.fillStyle=b;c.fill(p)}if(k){c.lineWidth=w;c.strokeStyle=k;c.stroke(p)}}
function box(x,y,w,h,r,b,k,s){let p=new Path2D;p.roundRect(x,y,w,h,r);paint(p,b,k,s);return p}
function oval(x,y,a,b,col,k,w){let p=new Path2D;p.ellipse(x,y,a,b,0,0,7);paint(p,col,k,w);return p}
function dot(x,y,r,...a){return oval(x,y,r,r,...a)}
function path(d,...a){let p=new Path2D(d);paint(p,...a);return p}
function line(x,y,u,v,k=ink,w=3){path('M'+x+' '+y+' L'+u+' '+v,null,k,w)}
function group(x,y,s,fn,r=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);fn();c.restore()}
function txt(s,x,y,w,h,b,weight=800,fit=true,face='Ink'){c.save();c.font=weight+' 100px '+face+',sans-serif';let m=c.measureText(s),a=m.actualBoundingBoxAscent,d=m.actualBoundingBoxDescent,q=m.actualBoundingBoxLeft+m.actualBoundingBoxRight;c.translate(x,y);c.scale(Math.min(w/q,(fit?2:1)*h/(a+d)),h/(a+d));c.fillStyle=b;c.fillText(s,m.actualBoundingBoxLeft,(a-d)/2);c.restore()}
function bokeh(f,v){box(0,0,960,540,0,grad(140,0,420,520,'#fea976','#e58253','#ce6338'));if(v==1)return;for(let [x,y,r] of [[14,20,67],[380,52,53],[731,86,58],[125,130,39],[644,535,42],[60,364,40]]){let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,'#ffffff28');g.addColorStop(.85,'#ffffff1f');g.addColorStop(1,'#ffffff00');dot(x,y,r,g)}}
function arm(o,scale,value,unit,v){
 group(o.watchX+(v==2?1.7:0),o.watchY+(v==2?1.6:0),scale,()=>{
 let lil='#d6cff0',w='#efecfc'
 box(-320,-89,460,178,45,w,ink,6);box(-310,56,365,31,8,lil)
 for(let [x,y,a,l] of [[119,14,.61,205],[159,-118,0,250],[162,-47,.04,275],[162,23,.09,254]])group(x,y,1,()=>{c.save();c.clip(box(0,0,l,81,44,w,ink,10));box(0,54,l,32,0,lil);c.restore()},a)
 c.save();c.clip(path('M90 -100Q180 -131 280 -86Q320 -4 279 86Q196 146 90 92Z',w,ink,9));box(100,62,200,70,0,lil);c.restore()
 c.save();c.clip(path('M-540 -160 Q-355 -172 -205 -119 L-205 119 Q-369 180 -540 165Z',blue,ink,10));box(-540,45,415,155,0,'#0341c6');box(-535,-138,363,14,0,'#3984ff');c.restore()
 box(-246,-132,65,264,24,blue,ink,6);for(let i=-104;i<120;i+=30)line(-232,i,-196,i,'#003dc2',3)
 box(124,-42,34,84,7,'#ff9a1b',ink,7);for(let i=-34;i<=37;i+=13)line(128,i,153,i,'#c65a27',4)
 box(-129,-116,267,264,56,'#46184355');box(-130,-130,260,260,54,grad(-100,-112,112,118,'#ffb740','#ff9014','#e77104'),ink,10)
 box(-106,-106,212,212,38,grad(-108,-90,95,113,'#1d164d','#261d66','#1c154e'),ink,6);path('M-105 -18 L-20 -105 L16 -105 L-105 16Z','#ffffff18')
 box(-11,-88,22,28,11,null,gold,7);box(-18,-70,36,26,5,gold);dot(0,-61,4,ink);line(0,-60,0,-53,ink,3)
 txt(value,-(v===1?84:94),6,v===1?169:188,79,'#fff6d8');if(unit)txt(unit,-48,75,96,35,gold,750)
 })
}
function speed(f,v,o){bokeh(f,v);arm(o,v===1?.93:.970+.098*ease(f/35)*o.push,o.speed,o.units,v)}
function rank(f,v,o){bokeh(f,v);group(480,300,v===1?.94:1,()=>{
 for(let a of [0,.65])group(0,0,1,()=>box(-31,-278,62,70,14,gold,ink,5),a)
 dot(0,0,219,'#303155',ink,7);dot(0,0,192,'#ffbe14',ink,4);box(-172,-101,344,202,24,'#d9e8cc',ink,5);line(-168,3,168,3,'#8ba47c',4)
 let k='#192826';txt('1',-134,-49,21,41,'#be401a');txt('er',-107,-61,26,14,'#be401a');txt('2',-140,52,28,41,k);txt('e',-106,41,14,14,k)
 txt(o.times[0],-47,-49,199,74,k);txt(o.times[1],-17,51,169,65,k)
})}
function bottle(f,v,o){
 box(0,0,960,540,0,grad(0,0,96,520,'#dcd4c7','#ede2cd','#aaa7ad'));oval(393,340,154,340,'#574c5d0e');oval(833,489,241,219,grad(684,255,840,520,'#868b9c40','#60728dd0'));oval(611,557,320,148,'#697b9748');oval(133,540,181,103,'#697b972f')
 let k=f-o.change,rot=ease((k-(v===1?-8:2))/(v===1?9:16)),s=v===1?1:1+.075*ease(f/131),q='#209165'
 group(384,285,s,()=>{
 box(-120,-107,240,420,4,grad(-120,0,120,0,'#8e5a25','#ffd15c','#eda827','#84511e'),ink,3)
 path('M-120 -105C-120 -148 -42 -155 -42 -176V-207H42V-176C42 -155 120 -148 120 -105V-54H-120Z',grad(-120,0,120,0,'#9894b3','#e8e7e6','#d7d6d1','#9792ac'),ink,2.5)
 box(-50,-256,100,54,7,grad(-50,0,50,0,'#11745a','#2d9e71','#0e563d'),ink,3)
 for(let x=-43;x<50;x+=8)line(x,-250,x,-205,'#14345898',1)
 box(-53,-203,106,13,0,'#dcefe9',ink,2)
 for(let y of [-80,-69])path('M-119 '+y+' q119 10 238 0',null,'#76688b77',1.5)
 c.save();c.clip(path('M-118 -64Q0 -53 118 -64V108Q0 120 -118 108Z',q,ink,2))
 for(let x=-94;x<120;x+=40)oval(x,-54,6,4,'#ffffff55')
 path('M-119 -46Q0 -36 119 -46V90Q0 102 -119 90Z','#fff0c3')
 group(-256*rot,0,1,()=>{
 txt(o.product[0],-75,-5,150,34,'#c63227',750);txt(o.product[1],-78,36,153,24,'#0d653e',700)
 box(-72,58,144,25,16,'#cb3227');txt('果汁100%',-53,71,105,15,'white',700);txt('500ml',84,87,31,11,ink)
 for(let j=0;j<5;j++)line(154,-30+j*11,224-j%2*18,-28+j*11,'#c6ae76',4)
 box(151,23,215,66,4,'white','#39816c',1)
 for(let j=0;j<2;j++){let y=42+j*31;path('M157 '+(y+7)+'l13 -22 14 22Z',null,q,1.4);txt(['キャップラベルは','ボトルは'][j],190,y-6,j?85:153,12,ink,700);txt(['プラスチック','ペットボトル'][j],190,y+7,104,11,q,700)}
 })
 if(k>18)box(-90,23,147,19,1,'#ffe94666');box(-120,-65,240,185,0,grad(-120,0,120,0,'#24173678','#ffffff22','#fff0','#fff0','#21174166'));c.restore()
 for(let y of [151,185,220])oval(130,y,25,24,milk,ink,2.5)
 path('M-269 272L-193 179L-126 232L-156 280Z',blue,ink,2)
 oval(-128,181,49,55,milk,ink,2.5);group(-162,134,1,()=>{box(0,0,112,39,23,milk,ink,2.5);dot(93,19,10,'#d3d5f2')},-.108)
 })
 let second=k>=-3,ax=384+s*(second?118-114*rot:-3),ay=285+s*(second?50:-10)
 c.setLineDash([4,5]);line(ax,ay,580,218,ink,2);c.setLineDash([]);dot(ax,ay,7,milk,ink,2.5)
 group(v===1?-19:0,0,1,()=>{
 box(550,145,369,78,10,'#fff','#201755',2.5);box(556,186,357,38,5,'#dfedff');box(560,135,94,22,10,'#20184f','#fff',2)
 box(564,140,19,12,3,'#fff');dot(574,146,3.7,'#d61a3c');txt(o.language,587,147,60,10,'white')
 txt(second?'キャップはプラスチックごみへ':'りんごジュース 100%',559,170,second?153:113,13,'#3d3845',500)
 if(f<2||(k<0&&k>=-4))txt('…',566,204,12,3,'#62778b')
 if(f>=2&&(k>=0||k< -4))txt(o.answers[+second],565,209,second?332:218,second?22:21,'#080b1e',750)
 })
}
function grip(f,v,o){
 box(0,0,960,540,0,grad(510,0,488,540,'#f9e2c6','#e4e8f6','#56a1ee'));box(838,0,122,540,0,'#743554')
 group(-2*ease((f-16)/2)*(1-ease((f-26)/3)),2*ease((f-16)/2)*(1-ease((f-26)/3)),1,()=>{
 path('M145 72 L421 83 Q600 61 780 20 C860 3 891 38 1010 30 L1000 525 Q900 495 869 550 L637 550 Q540 508 475 471 L175 470Z',grad(679,45,767,549,'#fffefd','#f6f4fe','#efeafa','#d5cdf2','#fbfbff'),ink,3)
 for(let y of [222,270,320])line(670,y,888,y+(y-270)*1.17,'#d1cce8',1.4)
 path('M348 72H452Q492 259 454 478H346Q378 260 348 72Z',grad(355,106,449,443,'#af6839','#6b341b','#402211'),ink)
 for(let x of [370,448])for(let y of [93,129,395,430,456])line(x,y,x+2,y+15,'#d59155',1.4)
 group(403,275,1,()=>{
 for(let a of [-.65,0,.65])group(0,0,1,()=>box(108,-14,25,28,2,'#c7cbed',ink,5),a)
 dot(0,0,117,grad(-52,-104,90,89,'white','#c2c8e7','#737ca2'),ink,12);dot(0,0,92,grad(-51,-54,74,90,'#fffef5','#fff7dd','#e4c894'),ink,3)
 for(let i=0;i<60;i++)group(0,0,1,()=>line(82,0,i%5?77:68,0,ink,i%5?0.75:4),Math.PI*i/30)
 box(-37,22,75,34,8,'white',ink,3)
 let t=clamp(f/(v===1?25:18)),n=v===1?Math.floor(t*7):[3,5,8,10,13,15,18].filter(x=>x<=f).length
 txt((o.finish-.7+n/10).toFixed(1).replace('.',','),-19,39,38,21,ink,700)
 line(-35,-21,9,5,ink,7);line(-8,7,47,-34,ink,5)
 group(0,0,1,()=>line(-20,0,82,0,'#f75c36',4.6),.18+t*.46);dot(0,0,8,'#ff6134',ink,2)
 })
 path('M174 62H266C316 58 316 489 265 489H174Z',grad(212,98,295,419,'#fff9ec','#ebdcc3','#bea584'),ink)
 path('M-22 43Q101 22 202 43C251 57 255 485 202 508Q89 529 -20 505Z',grad(93,63,190,466,'#ae6583','#8e4165','#401533'),ink)
 for(let i=0;i<7;i++)line(38,90+i*60,198,90+i*60,'#39152e70',1.5)
 path('M-20 0Q32 -9 30 24Q80 276 30 529L26 550H-20Z',grad(0,110,52,110,'#84365f','#421334'),ink)
 })
 let u=ease((f-3)/10)-ease((f-31)/10)
 group(717-150*u,620-218*u+(v===1?34:0),1,()=>{
 box(-62,-62,432,124,62,grad(0,-60,0,60,'#e2dbf6','#fff','#eeeafe'),ink)
 box(-47,-33,105,66,30,'#fff5f7','#a08fbe',1.6)
 for(let j of [72,91,183,208])path('M'+j+' -30 q-10 30 0 60',null,'#afa0c6',1.4)
 oval(334,-104,113,84,milk,ink)
 },.653)
}
// Two cuts carried through the line. Keep the score face independent.
function field(coach){
 box(0,0,960,540,0,grad(0,0,0,300,'#70aff3','#a6dbff'))
 c.save();c.filter='blur(2.4px)'
 for(let i=0;i<4;i++)oval(i*256+174,240,290,116+27*Math.cos(i*4),'#80b877')
 box(-20,coach?229:272,1010,330,0,grad(0,250,0,525,'#5eae1f','#58961a'))
 if(coach){
 for(let y of [249,297,416])line(-10,y,y==416?877:510,y-9,'#fff8df',4)
 line(543,303,877,408,'#fff',5)
 box(-10,116,314,118,0,'#fff1da')
 for(let i=0;i<9;i++)for(let j=0;j<3;j++)box(i*35,126+j*37,28,29,0,'#629bc6')
 }else{
 box(-6,132,300,158,1,'#ebd6ad');box(-8,128,292,29,2,'#e6ebf4');box(-8,267,309,23,0,'#d57c2d')
 for(let i=0;i<4;i++)box(i*97-68,180,78,26,2,'#70a2c2')
 path('M-10 307Q385 307 980 389V545H-10Z','#fff6d7')
 path('M-10 311Q296 314 980 451V545H-10Z',grad(0,362,12,540,'#ff5a26','#ed4523'))
 for(let i=0;i<6;i++)path('M-10 '+(340-i*5)+' Q'+(140+80*i)+' 370 '+(i*i*48-33)+' 578',null,'#fff6dc',5)
 }
 for(let x of [618,733,804,895]){box(x,184+30*(x%2),91,47,0,'#ffe4c3');path('M'+(x-8)+' '+(184+30*(x%2))+'l19 -25h59l30 25Z','#bd6348')}
 for(let x of coach?[116,278,328,659,788,934]:[645,910,969])group(x,coach?232:283,x>=900?1.6:.85,()=>{
 box(-4,-87,8,92,2,'#795e31')
 for(let j=0;j<9;j++){let a=32*Math.sin(j*5),b=-85+29*Math.cos(j*5);dot(a,b,24,grad(a-7,b-19,a+11,b+14,'#78af29','#254f11'))}
 })
 c.restore()
}
function verdict(f,v,o){
 if(f>=12&&f<34)return rank(f-12,v,o)
 let coach=f<12;field(coach)
 let n=f-34,t=ease((n-9)/6),skin=grad(-50,-135,15,166,'#fff','#fff','#f6f0fc')
 if(coach){
 group(469,218,1,()=>{
 let k='#127744';box(-105,104,244,282,91,grad(-30,134,135,207,'#20a158',k),ink,6)
 for(let d of [-1,1]){
 let x=d*118,u=d*197,z=d>0?250:-29
 for(let [col,w] of [[ink,88],[k,77],['white',16]])path('M'+x+' 155L'+u+' 267L'+z+' 231',null,col,w)
 }
 line(253,250,358,312,'#fbfaf3',33);line(267,257,298,275,'#f83827',32)
 for(let x of [-12,38])line(x,109,31,284,'white',7)
 dot(31,299,20,'#cecce4',ink);dot(30,298,6,'#797388');dot(30,227,48,gold,ink,4);dot(30,227,39,ink);box(-5,208,70,37,3,'#efeeca');txt('52.00',0,228,60,20,'#191a20')
 dot(0,-4,127,skin,ink,5);path('M-126 1 C-131 -151 75 -175 119 -54L-51 -49Z','#8b8499',ink,4)
 for(let x=-86;x<100;x+=22)for(let y=-88;y<-51;y+=14)dot(x,y+5*Math.sin(x*y),2,'#63586d')
 for(let d of [-1,1]){let x=30+d*44;oval(x,12,20,29,ink);line(x-23,-10,x+24,-10,ink,11);line(x-23,-33,x+23,-29,ink,9);dot(x-5,6,6,'#a29dc5')}
 box(-137,-64,269,32,17,'white',ink,5)
 path('M-78 32 Q24 151 98 31 Q40 194 -78 32Z','#e0dce5','#bcb2c6',2)
 if(f<7)oval(25,68,11,14,ink);else line(16,68,37,68,ink,5)
 });return}
 let red='#ef281c'
 box(304,424,316,228,99,grad(337,405,425,578,'#ff402b','#df2115'),ink,6);box(319,526,298,23,2,'#fffcf4')
 for(let d of [-1,1]){for(let [k,w] of [[ink,93],[red,81]])line(484+d*134,481,484+d*229,552,k,w);line(484+d*213,502,484+d*180,555,'white',10)}
 group((v===1?450:482)+44*t,307+4*t,1,()=>{
 dot(0,0,164,skin,ink,6);path('M18 -146Q117 -104 163 5Q162 -141 18 -146','#70647e')
 let hair='#181324';path('M-133 -103L-135 -181Q0 -225 134 -174L139 -94Q4 -154 -133 -103',hair,ink,6)
 for(let i=0;i<15;i++){let x=-124+17*i,y=-181+Math.sin(i*41)*7+Math.abs(x)*.16;line(x,y,x+3,-128+Math.abs(x)*.12,hair,16);line(x-5,y,x-3,y+34,'#5e5672',2)}
 for(let d of [-1,1]){let x=-34+d*57;oval(x,-11,31,32,ink);line(x-34,-29,x+35,-29,ink,15);dot(x-9,-3,7,'#f8eaff');path('M'+(x-35)+' -69 q32 '+(d<0&&n>=7?-19:-8)+' 70 0',null,ink,17)}
 if(n<5)path('M-53 39 Q-26 68 -6 33',null,ink,11)
 else if(n<13||n===22||n===23)line(-44,47,-15,50,ink,9)
 else {oval(-28,54,14,18,ink);dot(-28,61,4,'#fb8d85')}
 },-.11+.21*t)
}
