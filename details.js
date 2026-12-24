// V3. New path groups use a 1200 by 675 drawing plane. No reference imagery.
const purple='#280d69',iris='#2a0b75',mouthInk='#402788'
function plane(fn){group(0,0,.8,fn)}
function radial(x,y,r,...cols){let g=c.createRadialGradient(x,y,0,x,y,r);cols.forEach((z,i)=>g.addColorStop(i/(cols.length-1),z));return g}
function within(p,fn){c.save();c.clip(p);fn();c.restore()}
function wash(x,y,r,col){dot(x,y,r,radial(x,y,r,col,col.slice(0,7)+'00'))}
function background(f){
 box(0,0,1200,675,0,grad(195,0,493,571,'#f9a673','#e58152','#ce6338'))
 for(let [x,y,r] of [[42,25,70],[158,144,46],[473,62,69],[915,106,80],[802,668,56]]){
  let u=x+f*.25,h=y-f*.08;dot(u,h,r,radial(u,h,r,'#ffffff28','#ffffff27','#ffffff24','#ffffff00'))
 }
}
function speedFine(f,v,o){plane(()=>{
 background(f)
 const s=1+.100*ease(f/35)*o.push
 group(562.5+(o.watchX-450)*1.25,350+(o.watchY-280)*1.25,s,()=>{
 c.translate(-562.5,-350)
 const flesh='#efecfc',shade='#d6cff2',k='#28105f',stroke=o.fingerStroke
 // Four separate digits, with independent local shadow edges.
 function finger(x,y,w,a){group(x,y,1,()=>{
 let shape=box(0,0,w,99,49,flesh,k,stroke)
 within(shape,()=>box(0,66,w,34,0,shade));paint(shape,null,k,stroke)
 },a)}
 finger(716,391,253,.609);finger(779,221,276,-.008);finger(801,301,286,.04);finger(795,382,268,.085)
 let palm=path('M679 245 C732 201 846 210 899 244 C936 313 939 405 902 454 Q827 521 694 472Z',flesh,k,stroke)
 within(palm,()=>box(675,425,252,80,0,shade));path('M702 473 Q824 522 902 454 Q914 439 920 413',null,k,3.3)
 path('M286 241L438 246V457L286 466Z',flesh,k,stroke)
 path('M295 416L427 416V454L295 461Z',shade)
 let sleeve=path('M-55 161Q150 149 293 205V502Q170 560 -55 553Z','#005dff',k,6)
 within(sleeve,()=>{box(-80,186,361,17,0,'#3785ff');box(-80,443,382,139,0,'#0041c5')})
 box(262,192,82,321,29,'#035eff',k,7)
 for(let i=0;i<8;i++)box(280,223+i*36.24,46,4,1,'#003ec3')
 box(405,207,324,318,70,'#35124735')
 box(700,299,55,102,12,'#ff9417',k,5);for(let i=0;i<6;i++)box(716,303+i*17,32,7,1,'#de6416')
 box(748,307,6,86,3,k)
 box(406,194,313,312,65,grad(459,203,654,483,'#ffad3e','#ff9111','#ed7300'),k,11.5)
 let glass=box(434,221,257,258,46,radial(555,339,176,'#2e226d','#261b60','#1c144f'),k,6)
 within(glass,()=>path('M434 333L544 222H581L434 371Z','#ffffff15'))
 box(549,244,27,41,14,null,'#ffd039',8);box(541,266,42,32,6,'#ffcf32');dot(562.5,279,5,k);box(560,280,5,9,2,k)
 txt(String(o.speed),450,359.4,228,96.2,'#fff5d8')
 txt(o.units,504,442,116,41,'#ffcd31',750)
 })
})}
function tree(x,y,s,seed){
 group(x,y,s,()=>{
 let trunk=grad(-5,0,5,0,'#98512d','#b47849','#663514')
 path('M-4 0L-2 -63L-26 -88L0 -70L28 -93L4 -60L4 0Z',trunk)
 // Unequal crowns and directional occlusion. Draw receding branches first.
 for(let [i,[u,v,r]] of [[-24,-92,21],[8,-85,27],[26,-98,18],[-9,-109,24],[27,-70,18],[-31,-71,18],[-1,-78,18],[22,-109,21],[-31,-112,18],[-11,-93,21],[11,-105,18],[3,-116,13]].entries()){
 let a=u+11*Math.sin(i*seed),b=v+8*Math.cos(i*seed),h=(a+38)/95
 group(a,b,1,()=>{
 let pigment=radial(-r*.44,-r*.63,r*1.7,b< -99?'#9ad931':'#74b829','#4a941c','#266014','#173e10')
 box(-r,-r*.79,r*2,r*1.58,r*.66,pigment)
 oval(0,0,r,r*.84,'rgba(26,58,9,'+(.045+i%3*.06+h*.11)+')')
 },Math.cos(i*12.3)*.25)
 }
 })
}
function home(x,y,s,roof,wall){
 group(x,y,s,()=>{
 path('M0 0V-48L21 -75L50 -46V0Z','#c5b49b')
 box(44,-51,91,51,0,wall);path('M17 -77L111 -77L140 -49L42 -49Z',roof)
 path('M-4 -43L18 -76L22 -75L0 -40Z','#725449')
 for(let i=0;i<3;i++)box(56+i*22,-26,13,19,1,grad(0,-26,0,-7,'#7b9cbb','#a2cbe4'),'#f3ddbe',2)
 box(6,-32,12,32,1,'#8c8277')
 })
}
function fieldFine(coach){
 box(0,0,1200,675,0,grad(0,0,0,305,'#70aef2','#88c6ff','#a4dafe'))
 c.save();c.filter=coach?'blur(2.1px)':'blur(4.2px)'
 path('M-30 220Q180 94 365 171Q510 49 903 200L1210 119V330H-30Z',grad(54,137,1076,270,coach?'#79bb8d':'#99d777','#629d79'))
 if(coach)path('M643 193Q704 129 971 164Q1107 118 1220 121V323H643Z',grad(664,144,1200,250,'#8bc387','#629a77'))
 if(!coach)path('M350 157Q429 160 505 229L978 230L1029 215L1201 176V360H350Z',grad(412,188,1122,335,'#a1d978','#639b5f'))
 let top=coach?292:341
 box(-25,top,1250,715-top,0,grad(0,top,0,650,coach?'#61b12d':'#6ba623',coach?'#499b1b':'#51891d'))
 if(coach){
  path('M-20 356L158 314L326 314L421 675H-20Z','#205b1e21')
  path('M-5 302Q546 296 1210 305',null,'#ce6d35',6)
  for(let [x,y,u,v] of [[-5,375,525,368],[704,382,1094,489],[1094,489,-10,527],[0,324,77,309],[69,312,430,312]])line(x,y,u,v,'#fbf7ef',y>350?(y===375?3.4:7.7):2)
  group(0,143,1,()=>{
   c.transform(1,.014,0,.96,0,0)
   box(-7,0,387,150,0,'#eed9ad')
   box(-7,0,391,12,0,'#fff3d8');box(-7,12,388,6,0,'#c9b083')
   for(let j=0;j<3;j++)for(let i=0;i<8;i++){
    let x=-9+i*49.4,y=18+46*j;box(x,y,39,37,0,grad(x,y,x,y+37,'#417daf','#9abed5','#2169a7'))
    for(let a of [12,25])line(x+a,y,x+a,y+25,'#e7f7ffb0',1.8)
    line(x,y+26,x+38,y+26,'#d8eafa',2)
    path('M'+(x+8)+' '+y+'h9l-11 25h-6Z','#ffffff7a')
   }
  })
  home(876,283,.87,'#ed9552','#f7ddae');home(981,284,1.06,'#939fd1','#f5e2c8');home(760,284,.97,'#e27736','#f8e9d5')
  for(let [i,p] of [[147,294,.64],[316,290,.75],[396,287,.83],[363,303,.94],[526,283,1.32],[813,292,1.08],[937,290,.81],[1175,293,1.18]].entries())tree(...p,8.4+i*2)
  box(781,292,129,16,5,grad(0,292,0,308,'#167aff','#003590'))
 }else{
  home(745,343,.99,'#eb954f','#ffdfb6');home(947,344,.7,'#bb4d20','#ffecca');home(1012,345,.9,'#8b9bd2','#ebd6ac');home(1156,344,.8,'#c45422','#cdafa4')
  path('M-5 181L356 159L373 225V353L-7 366Z','#e9d2a5');path('M322 198L353 160L370 224V341H322Z',grad(310,198,367,204,'#e9d2a5','#ffedc5'));box(-8,340,380,21,0,'#e0781e')
  path('M-5 155L356 159L326 197H-5Z','#d7e5f2');line(356,162,377,231,'#4d413d',8)
  for(let x of [-77,48,171]){
   box(x,225,94,34,2,grad(x,225,x,258,'#6795b5','#7bacc9'),'#b1a687',4)
   path('M'+(x+18)+' 226h11l-16 31h-9Z','#cdeaff14')
  }
  tree(810,362,1.12,9);path('M1152 375L1156 235L1125 206L1161 223L1194 200L1165 235V375Z',grad(1152,0,1166,0,'#85512e','#b57946','#684323'))
  for(let [x,y,w,h,r] of [[1166,225,63,42,0],[1120,222,80,63,-.08],[1181,181,76,49,.04],[1117,149,58,35,.12],[1196,120,68,57,-.1],[1106,143,41,32,.11],[1191,251,59,31,.13],[1090,246,48,34,-.13],[1148,249,43,29,.16],[1240,95,49,60,.22]]){
   group(x,y,1,()=>{
    let light=radial(-w*.25,-h*.95,w*1.46,y<151?'#88c43b':'#55ac27','#37861b','#1a5311','#11390d')
    box(-w,-h,w*2,h*2,Math.min(w,h)*.9,light)
    path('M'+(-.86*w)+' 0Q'+(-w)+' '+(-h)+' 0 '+(-.85*h)+'Q'+(-.76*w)+' '+(-.65*h)+' '+(-.86*w)+' 0','#ceff9c26')
   },r)
  }
  path('M-10 383Q460 390 1210 483L1210 697H-10Z','#fffcdd')
  path('M-10 389Q491 404 1210 565V695H-10Z',grad(0,420,0,675,'#ff5929','#ef4321'))
  for(let [x,y,u,v,p,q] of [[135,464,80,473,-30,675],[227,442,297,517,263,692],[377,453,432,505,620,696],[464,445,799,503,1190,683],[603,454,862,490,1230,598]])path('M-11 410C'+[x,y,u,v,p,q].join(' '),null,'#ffecdb',5)
 }
 c.restore()
 // A fixed fine grain follows the grass and the running surface.
 c.save()
 let d=fieldFine.grain
 if(!d){
 d=document.createElement('canvas');d.width=640;d.height=320
 let h=d.getContext('2d'),seed=12
 for(let i=0;i<29000;i++){
 seed=(seed*16807)%2147483647
 let x=seed%640,y=(seed>>10)%320
 h.fillStyle=seed%3?'#ebffb406':'#18280e09'
 h.fillRect(x,y,2+seed%10,1+seed%4)
 }
 fieldFine.grain=d
 }
 c.globalAlpha=coach?.52:.25
 c.drawImage(d,0,top,1200,675-top);c.restore()
 let horizon=coach?278:347
 c.save();c.filter='blur(1.4px)'
 for(let y of [horizon,horizon+4])line(0,y,1200,y-1,'#fff9e28f',2)
 for(let x=coach?32:49;x<1200;x+=coach?66:98)line(x,horizon-3,x,horizon+(coach?17:23),'#fff6da88',3)
 c.restore()
}
function coachBody(o){
 let k=purple,base=grad(520,410,582,701,o.coachTop,'#12924c','#107e43'),shade=o.coachShade
 // Back arm and sleeve, then two separate taped stripes.
 path('M680 443Q726 381 770 438L862 537L934 564Q988 586 962 642Q941 691 891 661L808 626Q793 620 737 552Z',base,k,6)
 path('M708 433L822 548L911 581L898 607L815 577Q789 567 712 478Z','#ffffff0c')
 path('M871 545Q819 551 827 610Q831 644 869 653L899 666C963 691 1007 589 933 564Z',shade,k,6)
 line(885,598,936,622,'#28895a',39)
 c.save();c.lineCap="butt";for(let j=0;j<2;j++)path('M'+(741+15*j)+' '+(455-14*j)+'L'+(840+11*j)+' '+(566-18*j)+'L'+(906+9*j)+' '+(595-18*j),null,'#fff',13)
 c.restore();for(let i=0;i<3;i++)group(939+12*i,643-10*i,1,()=>{
  box(-17,-15,42,31,16,grad(0,-10,0,15,'#f8f5ff','#cdc5e0'),k,5);line(9,-8,9,-1,'#c3b7d7',3)
 },.42)
 path('M917 598L1056 675H987L911 630Z','#fffef8')
 path('M917 598L960 622L973 664L911 630Z','#fc4032')
 // Collar and zip sit behind the lanyard.
 path('M414 707L420 497Q428 442 494 405L660 398C757 452 775 498 758 607L749 697Z',base,k,6)
 path('M485 417Q517 376 657 403L681 418Q655 439 485 417Z',k)
 path('M602 428L639 428L642 691H625L625 506Z','#e6e3f5',k,4)
 line(619,428,630,476,'white',6);box(617,449,12,48,1,'#f0edff',k,4)
 for(let j of [0,1]){
  line(j?633:573,429,j?630:596,505,k,14)
  line(j?633:573,429,j?630:596,505,'#fffdff',8)
 }
 box(613,480,22,33,1,'#bdb6d7',k,4)
 // Near bent arm with a darker underside.
 path('M382 458C393 389 491 404 484 471L476 542L568 519L612 613L431 662C392 674 357 645 367 600Z',grad(384,456,474,637,'#169b54','#168343'),k,6)
 line(453,463,436,612,'#08713eb0',43);line(414,458,409,603,'#ffffff18',16);line(441,612,544,583,'#08723dbf',42)
 path('M562 517C519 525 488 544 493 581Q496 644 554 630L628 612L621 501Z',shade,k,6)
 line(552,576,596,564,'#288854',34)
 c.save();c.lineCap='butt';path('M399 461L398 642L548 541',null,'#fff',14)
 path('M420 462L410 622L553 561',null,'#fff',14)
 c.restore()
 // Whistle face, rim, hole and specular.
 dot(626,646,25,grad(609,630,641,665,'#fff','#cccadd','#a69fbb'),k,4)
 dot(626,646,8,'#85849e');dot(617,637,6,'#fff9fc')
 for(let x of [581,666])dot(x,512,11,gold,k,3)
 dot(623,558,59,'#ffc21a',k,6);dot(623,558,51,'#191421')
 box(581,534,85,47,6,'#dce8c4')
 txt(o.coachClock,585,557,77,24,'#11191a',690)
}
function speaking(r,lean,hasTongue){
 let [x,y,w,h]=r
 c.save();c.translate(x,y);c.scale(w/100,h/100)
 if(h<16)path('M0 76 Q-6 19 63 4 Q112 -9 97 34 Q80 98 14 100 Q0 100 0 76',mouthInk)
 else {
 if(lean)path('M1 11Q-1 1 28 0Q77 -1 100 35 Q88 110 47 99Q14 94 1 11Z',mouthInk)
 else path('M0 23C-3 8 62 -3 91 1Q110 2 87 44C58 110 29 106 17 87Q4 71 0 23',mouthInk)
 if(hasTongue)path(lean?'M40 57Q51 50 66 58Q54 99 40 57':'M28 58Q40 48 56 60Q41 89 28 58','#ff91a1')
 }
 c.restore()
}
function coachFine(f,o){
 coachBody(o)
 let [l,r,m]=timing.coach[f]
 path('M457 348 Q438 383 483 384',null,purple,5)
 let face=radial(547,247,198,'#fff','#fff','#fff','#fff','#fbf4ff','#e6dbf8')
 oval(585,270,157,155,face,purple,7)
 // Grey grain above the band slopes down toward screen left.
 let crown=path('M423 288C410 101 631 49 722 190L743 237L725 207L676 184L645 192L595 182L504 231L425 278Z',grad(420,143,740,190,'#8e849d','#b2a7b9','#827994'),purple,5)
 within(crown,()=>{for(let j=0;j<12;j++)for(let i=0;i<14;i++)dot(425+29*i+j*4,105+j*13.6+4*Math.sin(i*8),2.5,'#3d324965')})
 group(0,-o.browLift,1,()=>{
 path('M529 231Q564 227 606 231M641 235Q668 230 704 234',null,iris,14)
 })
 path('M434 195C492 189 674 188 732 193C760 194 758 232 733 229Q590 224 434 232C410 235 408 196 434 195Z','#fff',purple,6)
 // Short angular beard, separate stubble patches at chin and sides.
 path('M486 312L501 318L525 360L563 387L606 394L650 388L691 360L726 312L721 331L698 364L664 392L627 408L601 413L566 407L538 392L501 355Z',grad(580,320,577,420,'#ded8e3','#dfd9e5','#ccc6d3','#f5f1f7'),'#c4bdcc',3)
 for(let [x,y,n] of [[500,330,6],[575,400,11],[715,334,5]])for(let j=0;j<n;j++)dot(x+Math.cos(4*j)*n*.9,y+Math.sin(j*3)*3-Math.cos(j*4)*n*.42,1.8,'#888090')
 for(let [j,[x,y,w,h]] of [l,r].entries()){
 let u=x+w/2,v=y+7
 c.save();c.clip(box(x,y,w,h,0))
 oval(u,y+h-(j?39:40),j?23.5:28.8,j?39:40,iris)
 if(f>0){dot(u-10,y+18-(j?3:0),10.3,'#8874b3');dot(u+8,y+h-27,4.6,'#8674b2')}
 box(x,y,w,15,8,iris);c.restore()
 }
 speaking(m,false,m[3]>=26)
}
function runnerHair(t,o){
 // Keep the tuft order fixed. Project it onto the two head poses.
 let L=mix(416,496,t),R=mix(768,847,t),B=mix(267,240,t),D=mix(246,283,t)
 let top=[4,-1,1,3,-6,3,-4,1,-6,-11,3,-3,2,-4,2,-1,1,5,3,5,3,6]
 let base=(x)=>mix(B,D,x)-33*Math.sin(Math.PI*x)
 let edge='M'+L+' '+B,locks=[]
 for(let j=0;j<top.length;j++){
  let a=j/top.length,h=base(a)-99+top[j]+7*Math.sin(a*3.14)-14*(1-a)**4+8*a**5,x=L+1+a*(R-L)+mix(5-23*a,24-30*a,t)
  edge+=' L'+x+' '+h+' h14'+(j%3===1?' l3 16':'')
  locks.push([x+6,h+8,(j%5)*6+35])
 }
 edge+=' L'+R+' '+D+' Q'+((L+R)/2)+' '+(189+4*t)+' '+L+' '+B+'Z'
 path(edge,o.hairTint,purple,10)
 within(new Path2D(edge),()=>{
 for(let [i,[x,y,h]] of locks.entries())if(i%3!==1)line(x,y,x+mix(7,2,t)-5*t,y+h,'#594d6d',3.4)
 })
 for(let q of [.15,.63])line(L+(R-L)*q,base(q),L+21+(R-L)*q,base(q)-2,purple,10)
 path('M'+L+' '+B+' Q'+((L+R)/2)+' '+(190+3*t)+' '+R+' '+D,null,'#20172c',7)
}
function runnerFine(n,o){
 let [b1,b2,e1,e2,m,[L,R]]=timing.rival[n],t=clamp((L-394)/53),a=ease((n-2)/6),x=(L+R)*.5,y=382+6*t
 let k=purple
 function jersey(){path('M339 675L535 539H682Q'+(782+14*t)+' 584 '+(776+12*t)+' 641V710Z',grad(517,565,690,688,'#ff452a','#fa301b','#d12113'),k,7)
 path('M339 675L404 650L773 '+(660+15*t)+'V692H330Z','#fff','#be2114',4)}
 if(n>=15)jersey()
 for(let d of [1,-1]){
 if(d===-1&&n<15)jersey()
 let X=d<0?449+16*t:760+20*t,Y=605+3*t,U=d<0?316+8*t:875+12*t,V=d<0?693:713
 line(X,Y,U,V,k,110);line(X,Y,U,V,'#fa301f',96);line(X-17*d,Y,U,V,'#bb1d13a6',42)
 dot(U-26*d,V-22,43,'#bb2019aa')
 line(U+20-(d<0?25:10),V-42,U-20*d,V+4,'white',14)
 }
 group((o.headTravel-1)*t*54,0,1,()=>{
 let skin=radial(x-46,y-47,268,'#fff','#fff','#fff','#fff','#fffbff','#eadffc')
 let shape=oval(x,y,206,206,skin,k,8)
 within(shape,()=>{
 let u=x+22+26*t
 path('M'+(x-208)+' '+(y-2)+'Q'+(x-207)+' 281 '+(x-105)+' 218L'+(x-134)+' 212Z','#a396b6')
 path('M'+u+' 219q66 42 97 94q13 17 33 34L'+(x+213)+' '+(408+46*t)+'L'+(x+217)+' 168Z','#a194b1')
 path('M'+u+' 219q65 48 100 64L'+(x+207)+' '+(335+31*t)+'L'+(x+208)+' 136Z','#514962')
 })
 runnerHair(t,o)
 for(let [j,[X,Y,W,H]] of [b1,b2].entries()){
 let u=X+12,v=X+W-12,high=Y+11.8-o.browLift,low=Y+H-11.8-o.browLift
 path('M'+u+' '+(j?mix(low,high+1,t):low-2*a)+' C'+(u+37)+' '+(high+1)+' '+(v-37)+' '+(high-5*a-3*(1-t)*a)+' '+v+' '+(j?mix(high+5+6*a,low,t):mix(high,low,a)),null,iris,23.5)
 }
 for(let [j,[X,Y,W,H]] of [e1,e2].entries()){
 let r=j?41.5:36.1,u=X+W/2+(j?mix(1,0,t):mix(a*2,-5,t)),v=Y+H-41,tilt=j?mix(-6,11,t):mix(-14,0,t)
 c.save();c.clip(path('M'+X+' '+(Y+9+Math.max(-tilt,0))+'l'+W+' '+tilt+'v100h-'+W+'Z'))
 oval(u,v,r,41,iris)
 dot(X+W*.5+(j?mix(-12,-15,t):mix(-9+a,-11,t)),Y+H-(j?mix(28,30,t):mix(28,38,a)),8.2,'#f2e6fa');c.restore()
 line(X+9.6,Y+9.6+Math.max(-tilt,0),X+W-9.6,Y+9.6+Math.max(tilt,0),iris,19.1)
 }
 let [X,Y,W,H]=m
 if(n<7)path('M'+(X+8)+' '+(Y+H*.55)+' Q'+(X+W*.63)+' '+(Y+H*1.32-6)+' '+(X+W-8)+' '+(Y+8),null,mouthInk,15)
 else if(n<14||n===22)path('M'+(X+7)+' '+(Y+7)+' Q'+(X+W*.52)+' '+(Y+6)+' '+(X+W-7)+' '+(Y+H-7),null,mouthInk,14)
 else if(H<36)group(X+W/2,Y+H/2,1,()=>oval(0,0,W/2,H*.38,mouthInk),.43)
 else speaking(m,true,true)
 })
}
function verdictFine(f,v,o){
 if(f>=12&&f<34)return rankFine(f-12,v,o)
 plane(()=>{fieldFine(f<12);if(f<12)coachFine(f,o);else runnerFine(f-34,o)})
}
const revised={rain,rank:rankFine,speed:speedFine,verdict:verdictFine,grip:gripFine,bottle:bottleFine}

function knit(o){
 let k=purple
 let liner=path('M180 77L327 78Q350 78 354 106Q405 344 354 586Q350 612 326 612H182Z',radial(254,86,523,'#fffdfa','#ebddc7','#baa282'),k,4)
 within(liner,()=>{
 path('M340 75Q395 331 341 609Q417 550 403 338L370 74Z','#c7ae9055','#b59a765c',1.6)
 wash(252,95,112,'#ffffff9a')
 })
 let p=path('M-13 59Q107 35 177 41Q226 46 250 51Q268 54 271 79C310 265 310 431 270 609Q266 637 243 639Q135 661 -10 631Z',radial(59,198,434,'#b26488','#a9537f','#79315c',o.cuffDark),k,4.4)
 within(p,()=>{
 box(0,0,305,675,0,grad(127,297,298,351,'#40132c00','#3c112a85','#30102ca3'))
 wash(92,206,225,'#af6186cc');wash(119,487,131,'#913966a1')
 for(let [j,y] of [114,164,230,305,385,460,525,576].entries()){
  let w=Math.sin(j*Math.PI/7),l=52+12*w,r=247+14*w
  path('M'+l+' '+y+' Q149 '+(y-2.6)+' '+r+' '+y+' Q145 '+(y+2.5)+' '+l+' '+y,grad(l,y,r,y,'#37122b80','#34112ae6','#31112970'))
 }
 path('M25 38Q106 333 23 646L-9 653V0Z','#43132ce6')
 })
 path('M-24 -3Q37 -6 37 30L37 53Q77 332 37 638V662Q37 686 -24 686Z',grad(-28,0,64,0,'#a6547d','#702c54','#39132f'),k,4)
 path('M23 50C66 232 68 459 23 640Q103 339 23 50',k)
 path('M0 317L26 332L0 321M0 540L27 551L0 543','#451932')
}
function wristWatch(f,o){
 let k=purple
 let strap=path('M433 105Q432 88 450 88L557 90Q576 90 577 110Q608 351 576 583Q574 599 555 600L449 601Q431 601 433 583Q467 341 433 105Z',grad(429,170,588,491,'#a25a2e','#894420','#3e1e0e'),k,4)
 within(strap,()=>{
 wash(470,176,132,'#c07945dd');wash(479,486,134,'#9f5825ec')
 box(426,87,171,516,0,grad(475,0,587,0,'#250d0200','#35170817','#230c06a8'))
 for(let x of [459,554])for(let y of [116,158,199,490,531,573]){
 let z=x+(y<300?(y-116)*.115:(573-y)*.102)
 line(z,y,z+(y<300?2.4:-2.6),y+21,'#cd8b57',2)
 }
 })
 group(504,344,1,()=>{
 for(let a of [-.625,0,.625])group(0,0,1,()=>box(136,a?-12:-17,a?31:28,a?24:34,1,'#c9cde8',k,a?5:6.8),a)
 dot(0,0,146.5,grad(-72,-127,65,115,'#fff','#bec8e1','#717aa0'),k,15.6)
 dot(0,0,114.4,radial(-26,-31,168,'#fffdf4','#fff7df','#e3c792'),'#432e7c',4.2)
 for(let j=0;j<50;j++)group(0,0,1,()=>line(103,0,j%5?96:85,0,j%5?'#8e809c':k,j%5?1.55:5.7),j*Math.PI/25-Math.PI/2)
 path('M-97 -53Q-68 -104 11 -110L-105 8Q-111 -14 -97 -53','#ffffff69')
 box(-47,27,94,43,11,'#ffffff',k,3.5)
 let t=Math.min(f*18/Math.max(1,o.fingerContact),18),n=[3,5,8,10,13,15,18].filter(i=>i<=t).length
 txt((o.finish-.7+n/10).toFixed(1).replace('.',','),-25,50,49,31,k,650)
 line(-44,-27,8,4,'#39217b',8.8);line(-9,7,58,-41,'#391b71',6.6)
 group(0,0,1,()=>line(-26,0,101,0,'#ff613d',5.9),.186+.0246*t)
 dot(0,0,10,'#ff6239',k,2.8)
 })
}
function press(f){
 if(f<3||f>39)return
 let y=f===3?671:f===4?641:f===38?628:f===39?666:timing.tip[f][1],d=y-428
 group(724+d*1.18,507+d,1,()=>{
 c.save();c.shadowColor='#3813782e';c.shadowBlur=37;c.shadowOffsetY=15
 let p=path('M0 79A79 79 0 0 1 0 -79L373 -89L368 101Z',grad(0,-62,0,87,'#e6dff8','#fdfcff','#f1edfc','#d7cbee'),purple,4)
 c.restore()
 within(p,()=>{
 wash(-44,-25,101,'#ffffffee');wash(206,79,64,'#ffffffea')
 for(let j of [103,136,234,262])path('M'+j+' -24q-11 45 0 '+(j===103?99:73),null,'#998bbbc9',1.6)
 })
 path('M-47 30C-107 -22 -31 -56 57 -33Q81 -29 74 -8L74 26Q74 46 52 45Q-16 49 -47 30Z',grad(0,-33,0,44,'#fff9fa','#fff1f6'),'#9281ba',1.9)
 line(-22,36,50,36,'#fff',2.2)
 },.69)
 group(1064+d*1.18,485+d,1,()=>{
 path('M42 218Q-8 124 1 81Q20 -29 146 6L256 214Z',radial(85,95,136,'#fff','#fff','#ebe5fc','#b9acdf'),purple,4)
 path('M69 151Q138 150 148 78',null,'#e1dcf3',1.7)
 })
}
function gripFine(f,v,o){plane(()=>{
 box(0,0,1200,675,0,grad(476,0,350,682,'#f7e0c1','#eaedfb','#e1e5f3','#5ea9f6'))
 wash(240,15,219,'#d3e4f6');wash(611,94,115,'#f1eafa')
 path('M1017 0L1218 0V700H1106L926 481Z','#733254')
 let frame=Math.round(clamp((f-o.fingerContact+18)/58)*58),hit=[.24,.79,1,1,1,1,1,1,.8,.5,.25,.07][frame-16]||0
 group(-3.5*hit,4.1*hit,1,()=>{
 let glove=path('M186 91L519 108C644 82 661 87 843 57L998 25C1072 9 1111 41 1220 40V649Q1135 633 1105 662L1131 698L824 693C706 656 638 592 570 589L483 583L223 595Z',grad(762,60,876,673,'#fff','#f4f1fe','#eeeafa','#f5f2ff','#d5ccef'),purple,4)
 within(glove,()=>{
 wash(916,77,204,'#ffffff');wash(1063,630,162,'#a597d4c9');wash(502,606,169,'#9688d3ad');wash(890,713,154,'#ffffff')
 for(let j of [-1,0,1])path('M837 '+(340+j*64)+'q148 '+(3+39*j)+' 269 '+(5+73*j)+'q-142 '+(-1-40*j)+' -269 '+(-5-73*j),'#cfc9e8')
 path('M1144 103q43 48 0 92q39 -48 0 -92M1168 494q44 41 0 92q40 -51 0 -92','#b4acd7')
 path('M652 175Q629 345 652 515Q621 348 652 175','#d9d2f0')
 })
 wristWatch(f,o);knit(o)
 })
 press(frame)
})}
function bottleFine(f,v,o){plane(()=>{
 let k=f-o.change,second=k>=-3,s=1+.073*ease(f/131),q='#278f66',p='#26165c'
 box(0,0,1200,675,0,radial(581,231,854,'#f1e8d7','#e3d9c8','#c3b9ae','#928f95'))
 wash(64,260,136,'#b4c3d6ce')
 oval(1090,199,117,45,'#f0f2ff28')
 oval(1095,624,360,287,grad(849,334,1038,610,'#707c9700','#6f7d958c'))
 oval(792,705,395,192,grad(473,499,970,676,'#8999aea8','#64718a6a'))
 oval(231,684,281,146,'#69789930')
 let amt=[0,.048,.109,.186,.278,.38,.496,.620,.75,.887,1.018,1.161,1.291,1.432,1.568,1.682,1.786,1.876,1.954,2.008,2.05,2.068,2.073][Math.max(0,Math.min(22,k+1))]
 group(480,337.5,s,()=>{
 c.translate(-480,-337.5)
 oval(498,422,186,433,grad(480,0,480,740,'#54455b00','#48385334'))
 for(let y of [543,588,631])oval(641,y,33,31,'#faf9ff',ink,3)
 path('M140 694L240 580L332 631L319 704Z','#075bff',ink,2.5)
 line(255,591,239,612,'#163390',1.3);line(269,599,253,625,'#163390',1.3)
 box(330,239,300,496,0,grad(330,0,630,0,'#784318','#d28d19','#ffc544','#fabe3a','#eda528','#81501c'),ink,3)
 path('M330 267V226C330 179 426 161 426 140L426 103H534V140C534 161 630 179 630 226V267Q480 282 330 267Z',grad(330,0,630,0,'#9493b3','#d6d6dc','#e1ddd8','#d9d7d5','#8c8caa'),ink,2.8)
 for(let y of [240,253])path('M331 '+y+'q149 14 298 0',null,'#63598c65',2)
 box(417,37,126,67,8,grad(417,0,543,0,'#116746','#29a36b','#146040'),ink,3)
 for(let x=428;x<541;x+=10.4)line(x,45,x,100,'#1d245f86',1.35)
 box(413,103,134,16,0,'#d9efe9',ink,2.5)
 let label=path('M330 267Q480 283 630 267V492Q480 510 330 492Z',q,p,2.4)
 within(label,()=>{
 path('M330 292Q480 306 630 292V471Q480 487 330 471Z',grad(450,300,450,478,'#fff3d1','#ffebaf'))
 for(let i=0;i<7;i++)oval(341+i*44,281+7*Math.sin(i*Math.PI/6),5+3*Math.sin(i*Math.PI/6),5,'#ffffff62')
 // Project each strip of the editable artwork onto the glass cylinder.
 let d=document.createElement('canvas');d.width=1600;d.height=410
 // A separate drawing context keeps the main transform unchanged.
 let ctx=d.getContext('2d');ctx.scale(2,2);ctx.translate(170,-288)
 function lettering(t,x,y,w,h,col,b=700){
 ctx.save();ctx.font=b+' 100px Ink,sans-serif'
 let m=ctx.measureText(t),a=m.actualBoundingBoxAscent,z=m.actualBoundingBoxDescent
 ctx.translate(x,y);ctx.scale(w/(m.actualBoundingBoxRight+m.actualBoundingBoxLeft),h/(a+z))
 ctx.fillStyle=col;ctx.fillText(t,m.actualBoundingBoxLeft,(a-z)/2);ctx.restore()
 }
 function patch(x,y,w,h,r,col,b){ctx.beginPath();ctx.roundRect(x,y,w,h,r);ctx.fillStyle=col;ctx.fill();if(b){ctx.strokeStyle=b;ctx.lineWidth=1.4;ctx.stroke()}}
 patch(-200,344,50,96,22,'#c82e21')
 lettering(o.product[0],-84,346,169,42,'#ce3527')
 lettering(o.product[1],-85,398,161,28,'#125f42')
 patch(-76,431,159,30,18,'#c72b28');lettering('果汁100%',-54,447,108,17,'#fff')
 lettering('500ml',101,469,55,12,'#16112c')
 for(let j=0;j<5;j++)patch(190,316+j*13,110-j%2*18,5,2,'#bfaa70')
 patch(184,389,277,85,5,'#fff','#248160')
 for(let j=0;j<2;j++){
 let y=410+42*j;ctx.strokeStyle='#1c7959';ctx.lineWidth=2
 ctx.stroke(new Path2D('M187 '+(y+14)+'l22 -30 21 30Z'))
 lettering(j?'PET':'プラ',194,y+3,27,8,'#1e7c58')
 if(!j&&k>17)patch(236,398,61,20,3,'#ffe261ae')
 lettering(j?'ボトルは':'キャップ・ラベルは',240,y-1,j?81:199,15,'#221b35')
 lettering(j?'ペットボトル':'プラスチック',240,y+17,123,13,q)
 }
 for(let i=-149;i<149;i++){
 let stretch=.82+.105*ease(amt/2),a=Math.asin(i/150)*stretch,b=Math.asin((i+1)/150)*stretch,u=150*(a+amt)
 c.drawImage(d,2*(170+u),0,(b-a)*300+1,410,480+i,288-8*(i/150)**2,1.14,205)
 }
 box(330,249,300,254,0,grad(330,0,630,0,'#2315497a','#41155303','#ffffff09','#ffffff09','#31195004','#23174780'))
 })
 box(388,222,31,475,0,grad(388,0,419,0,'#ffffff00','#ffffff36','#ffffff00'))
 group(318,583,1,()=>oval(0,0,60,71,'#fbfaff',ink,3),.37)
 group(324,524,1,()=>{box(0,0,137,48,25,'#fbfaff',ink,3);oval(114,24,12,11,'#d3d8f5')},-.11)
 })
 let n=Math.max(0,Math.min(12,k-9)),ax=second?[634,626,614,600,582,562,544,526,510,498,490,486,484][n]:481-5*Math.sin(Math.PI*f/73),ay=second?411+10*ease(n/12):344
 c.setLineDash([5,5]);line(ax,ay,713,277,'#342860',2.6);c.setLineDash([]);dot(ax,ay,8.1,'#fff',ink,3)
 box(687,181,462,98,13,'white',p,3);box(695,233,445,47,6,'#e0eeff')
 box(699,169,118,27,12,p,'white',2)
 box(704,174,25,16,3,'white');dot(716,182,4.5,'#c90c38');txt(o.language,733,184,76,12,'white')
 txt(second?'キャップはプラスチックごみへ':'りんごジュース 100%',699,213,second?190:139,16,'#393448',500)
 if(f>=2&&(k>=0||k< -4))txt(o.answers[+second],706,262,second?415:272,26,'#080b1e',750)
})}

function rankFine(f,v,o){
 plane(()=>{background(f);for(let [x,y,r] of [[97,428,59],[830,372,70]])dot(x,y,r,radial(x,y,r,'#ffffff20','#ffffff1f','#ffffff19','#ffffff00'))})
 group(480,300,1,()=>{
 for(let a of [0,.65])group(0,0,1,()=>box(-31,-278,62,70,14,gold,ink,5),a)
 dot(0,0,219,'#303155',ink,7);dot(0,0,192,'#ffbe14',ink,4)
 box(-172,-101,344,202,24,'#dae8cd',ink,5);line(-168,3,168,3,'#8ba47c',4)
 let k='#192826';txt('1',-134,-49,21,41,'#be401a');txt('er',-107,-61,26,14,'#be401a');txt('2',-140,52,28,41,k);txt('e',-106,41,14,14,k)
 for(let [j,t] of o.times.entries()){
 let x=j?-17:-47,y=j?52:-49,h=j?65:74
 if(t.endsWith(' s')){txt(t.slice(0,-2),x,y,82-x,h,k);txt('s',115,j?61:-45,37,47,k)}
 else txt(t,x,y,152-x,h,k)
 }
 })
}
