// Original proof. World units: 960 by 540. Objects further away move less.
function park(t,pan){
 box(-500,-100,2100,780,0,grad(0,0,0,510,'#5994dc','#cee9ff','#fff0be'))
 for(let i=0;i<10;i++)oval(146*i-160-pan*.05,135+25*Math.cos(i*4),114,59,'#e9f5ff5e')
 group(-pan*.14,0,1,()=>{
 for(let i=0;i<12;i++){
 let x=i*149-330,y=195+46*Math.sin(i*13)
 box(x,y,149,170,2,['#f2c698','#ffecd1','#f1ad85','#efcfae'][i%4])
 box(x+118,y,32,160,2,'#b3705035')
 path('M'+(x-4)+' '+y+'l18 -33h108l32 33Z','#a95750')
 for(let j=0;j<3;j++)for(let k=0;k<2;k++){let a=x+13+j*35,b=y+12+49*k;box(a,b,21,33,1,grad(a,b,a,b+31,'#53618a','#accfe4'),'#fff6d9',3);box(a-3,b+31,27,4,0,'#ffecca')}
 }
 })
 box(-500,326,2000,260,0,grad(0,326,0,510,'#64b862','#34804a','#82b557'))
 for(let i=0;i<14;i++)group(-300+i*122-pan*.35,350,.65+.18*Math.sin(i),()=>{
 oval(0,4,91,13,'#00394738');path('M-13 2L-6 -101L9 -114L13 2Z','#825135')
 for(let j of [-1,1,0]){let x=j*40,y=-172+Math.abs(j)*52;let g=c.createRadialGradient(x-23,y-34,1,x,y,77);g.addColorStop(0,'#acc94a');g.addColorStop(.53,'#539949');g.addColorStop(1,'#14614b');oval(x,y,67,72,g)}
 })
 box(-500,382,2000,270,0,grad(0,380,0,553,'#dad8db','#9aaac2','#767eb0'))
 for(let i=-10;i<14;i++)line(480+i*85-pan*.6,382,480+i*190-pan,547,'#59659177',1.6)
 for(let y of [384,404,442,512])line(-250,y,1250,y,'#63668277',2)
 for(let i=0;i<10;i++)oval(i*153-145-pan*.7,418+74*(i%3)/2,70,7,'#c2e6ff69')
 group(185-pan*.64,375,1,()=>{
 for(let x of [-98,98]){box(x,-83,8,114,2,'#473e55');box(x,-8,29,9,2,'#473e55')}
 for(let y of [-79,-57,-35,-12])box(-122,y,246,18,3,grad(0,y,0,y+18,'#ffbf6c','#af6340'),'#6c473e',1)
 })
 group(836-pan*.64,374,1,()=>{box(-6,-240,12,255,5,'#30334b');box(-14,-43,28,65,4,'#383754');path('M-14 -226L-27 -288L28 -288L13 -226Z','#fff5bc','#292845',6);path('M-36 -289L0 -318L36 -289Z','#383754')})
}
function rainLayer(f,stop,front,pan){
 let t=Math.min(f,stop),m=front?57:143
 for(let i=0;i<m;i++){
 let a=(i*173.1%37)/37,x=(i*398.37+2100-t*(1+a)-pan*(front?1.4:.62))%1160-72,y=((i*143.77+t*(front?16:10)*(1+a))%651)-59,r=front?4:2
 if(f<stop){line(x,y,x-5,y+r*8,'#347dbe77',front?4:2);line(x,y,x-5,y+r*8,'#e0faffeb',front?2.6:1.6)}
 else {oval(x,y,r*1.27,r*1.74,'#77cbffd8','#eefaffc9',1);dot(x-1,y-r*.55,r*.42,'white')}
 }
}
function scoop(){
 path('M-38 0H38L0 110Z',grad(-38,0,38,0,'#c2742d','#ffdf90','#d78530'),ink,3)
 for(let i=0;i<5;i++){line(-30+i*5,14+i*16,24-i*4,36+i*15,'#b56434',2);line(30-i*5,14+i*16,-24+i*4,36+i*15,'#b56434',2)}
 box(-42,-7,84,16,5,'#f4b04b',ink,2)
}
function cream(col,phase){
 scoop();let g=grad(0,-83,0,12,'#ffe1ec',col,'#d33570')
 path('M-44 -21 C-50 -103 51 -103 44 -19 Q66 4 36 6 Q24 14 16 3 Q1 18 -13 5 Q-31 17 -36 5 Q-66 6 -44 -21Z',g,ink,3)
 for(let i=0;i<10;i++){let x=Math.sin(i*27)*31,y=-17-39*((i*2.42)%1);line(x,y,x+5,y+3,['#fff8cb','#c82463','#ac2452'][i%3],3.5)}
 oval(-20,-57,10,5,'#fff9')
 if(phase<1){let y=phase*17;box(-40,-4,13,17+y,8,col);dot(-33.5,9+y,7,col);dot(-36,7+y,2,'white')}
}
function face(f,mode){
 let g=c.createRadialGradient(-24,-48,5,0,0,96);g.addColorStop(0,'#d9ffff');g.addColorStop(.54,'#80e8ef');g.addColorStop(.88,'#42c2d4');g.addColorStop(1,'#23899f');dot(0,0,88,g,ink,4);path('M-82 -38L-99 -91L-62 -73L-46 -127L-18 -79L12 -132L29 -81L70 -107L59 -62L92 -73L78 -35Q0 -68 -82 -38Z',grad(-45,-132,35,-40,'#a3f7ff','#39c8e3','#1685b9'),ink,4)
 let blink=[18,19,131,132,269,270].includes(f)
 for(let d of [-1,1]){
 let x=35*d,y=mode===2?-10:2
 if(blink)line(x-16,y,x+17,y,ink,6)
 else if(mode==1||mode==3){oval(x,4,16,24,ink);dot(x-4,-7,6,'white');dot(x+5,11,3,'#eed4ff')}
 else {oval(x+(mode==2?9:3),8,12,12,ink);line(x-19,0,x+20,0,ink,7);dot(x+6,6,2,'white')}
 let by=mode===3?-43:mode===1?-34:mode===2?-20-9*d:-24
 path('M'+(x-18)+' '+by+' q17 '+(mode===3?-15:-6)+' 35 '+(mode===2?10*d:0),null,ink,7)
 if(mode===3)oval(x*1.5,25,12,5,'#ff929d88')
 }
 if(mode===1)oval(3,43,8,11,ink)
 else if(mode===2)path('M-8 39 Q5 34 16 42',null,ink,5)
 else if(mode===3)path('M-10 39Q6 44 18 37',null,ink,5)
 else path('M-13 38 Q2 52 20 32',null,ink,5)
}
function hero(f,o,mode,has){
 let col=o.jacket
 for(let d of [-1,1]){box(d*25-18,171,36,92,12,'#2b3062',ink,4);box(d*31-27,245,54,27,13,milk,ink,4);line(d*31-20,264,d*31+20,264,'#8882ad',3)}
 box(-55,68,110,135,24,grad(-55,93,55,142,'#064291',col,'#0457a8'),ink,4)
 box(-51,176,102,17,4,'#064c99',ink,3);path('M-35 166L-24 135H24L35 166Z','#0071ce',ink,3)
 for(let d of [-1,1]){
 line(49*d,100,70*d,143,ink,39);line(49*d,100,70*d,143,col,31)
 let x=d<0?-68:has?120:33,y=d<0?171:has?112:115
 line(70*d,143,x,y,ink,38);line(70*d,143,x,y,col,30)
 if(d>0&&has)group(x,y-59,.83,()=>cream(o.flavour,clamp((f-o.drip+23)/23)))
 oval(x,y,17,20,milk,ink,3)
 if(d>0&&!has){box(37,99,23,32,6,'#ff9b22',ink,3);box(41,103,15,24,5,ink)}
 line(13*d,83,18*d,114,'#77e7ff',4)
 }
 group(mode==2?6:0,4*Math.sin(f*.083),1,()=>face(f,mode),mode===2?.13:0)
}
function pink(x,y,r,col){group(x,y,r,()=>{path('M0 -1.66 Q1.66 .55 0 1 Q-1.66 .62 0 -1.66Z',grad(-1,0,1,0,'#ffb6dd',col,'#d62260'),'#8d1f51',.075);oval(-.27,.05,.15,.34,'white')})}
function rain(f,v,o){
 let stop=o.stop,pan=45*Math.sin(f*.025),s=1,t=0,x=o.hero,y=188,m=0
 if(f>=42&&f<82){
 bokeh(f,2);arm(o,1+.1*ease((f-42)/40),'','',2);if(f<stop)path('M426 248L501 296L426 344Z',gold);else for(let x of [412,461])box(x,246,27,97,6,gold)
 let u=ease((f-51)/16)-ease((f-70)/10);group(478,620-341*u,1,()=>{box(-41,-10,82,423,42,grad(-40,0,40,0,'#e4ddf9','#fff','#ece6ff'),ink,5);box(-28,9,56,91,30,'#fff4f7','#a091bf',2)},-.35)
 if(f>=stop){c.globalAlpha=1-(f-stop)/14;dot(474,279,36+7*(f-stop),null,'#ffe893',6);c.globalAlpha=1}return
 }
 if(f>=142&&f<190){
 let u=clamp((f-o.drip)/18)
 c.save();c.filter='blur(12px)';group(-50,-60,1.2,()=>park(f,pan));c.restore()
 rainLayer(90,68,true,pan)
 pink(490,130+491*u*u,42-6*u,o.flavour);return
 }
 if(f<42){s=1+.76*ease(f/42);x=o.hero+37*ease(f/42);y=177+34*ease(f/42)}
 else if(f<112){s=.9+.1*ease((f-82)/30);m=1}
 else if(f<142){s=2.24+.25*ease((f-112)/30);m=0;y=238}
 else if(f<240){s=2.3;m=2;y=229;x=381}
 else {s=1.57-.46*ease((f-240)/38);x=423;y=196;m=f<265?2:3}
 c.save();group(480,265,Math.max(1,s*.82),()=>{c.translate(-480,-265);park(f,pan);rainLayer(f,stop,false,pan)});c.restore()
 oval(x,y+269*s,100*s,16*s,'#1a1b5355')
 group(x,y,s,()=>hero(f,o,m,f>=240))
 if(f>=190&&f<225){let u=clamp((f-191)/13);pink(658,40+335*u*u,17*(1-ease((f-206)/13)),o.flavour)}
 if(f>=240&&f<263){let a=clamp((f-240)/20);pink(x+93*s,y+(68+168*a*a)*s,7*s,o.flavour)}
 rainLayer(f,stop,true,pan)
}
