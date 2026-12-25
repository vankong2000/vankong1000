/* OXYGEN Forge 2D cartoon character library.
 * Native Canvas vector drawing; no 3D meshes, raster sprites or external assets.
 */
(() => {
  const palettes = [
    {skin:"#71dce8",hair:"#22b9db",outfit:"#171d2d",accent:"#e7faff"},
    {skin:"#ffd1ae",hair:"#39243b",outfit:"#e34e45",accent:"#ffd45d"},
    {skin:"#b7e2a1",hair:"#243d34",outfit:"#315cbb",accent:"#f3e9c8"},
    {skin:"#d9c0ff",hair:"#6535a8",outfit:"#e1a42b",accent:"#fff2ce"},
    {skin:"#f4bdc8",hair:"#8c3e68",outfit:"#3b8f82",accent:"#fff0dc"},
    {skin:"#d6b18b",hair:"#25202b",outfit:"#a33d32",accent:"#f5d2a4"},
    {skin:"#f3e7c8",hair:"#8a5a2e",outfit:"#4c5d75",accent:"#e8f2ff"}
  ];
  const roles = [
    {age:"child",presentation:"girl",hair:"braided",outfit:"school"},
    {age:"child",presentation:"boy",hair:"short",outfit:"hoodie"},
    {age:"teen",presentation:"girl",hair:"long",outfit:"jacket"},
    {age:"teen",presentation:"boy",hair:"swept",outfit:"hoodie"},
    {age:"young_adult",presentation:"woman",hair:"bun",outfit:"shirt"},
    {age:"young_adult",presentation:"man",hair:"spiky",outfit:"jacket"},
    {age:"adult",presentation:"woman",hair:"curly",outfit:"coat"},
    {age:"adult",presentation:"man",hair:"short",outfit:"work"},
    {age:"elderly",presentation:"woman",hair:"wavy",outfit:"coat"},
    {age:"elderly",presentation:"man",hair:"swept",outfit:"vest"}
  ];
  const presets = [];
  for (let r=0; r<roles.length; r++) for (let p=0; p<palettes.length; p++) {
    const role=roles[r], palette=palettes[p];
    presets.push({
      id:`oxygen2d_${String(r*7+p+1).padStart(3,"0")}`,
      name:`${role.age}_${role.presentation}_${p+1}`,
      age_group:role.age, presentation:role.presentation,
      hair: r===5 && p===0 ? "spiky" : role.hair,
      outfit:role.outfit, palette:{...palette}
    });
  }
  // Preserve the approved channel mascot as the first, fixed library identity.
  presets[0] = {
    id:"oxygen2d_hero", name:"IF OXYGEN Main Hero",
    age_group:"young_adult", presentation:"masculine",
    hair:"spiky", outfit:"hoodie",
    palette:{skin:"#71dce8",hair:"#22b9db",outfit:"#171d2d",accent:"#e7faff"}
  };

  function draw(id, x, y, scale=1, pose={}, expression="confident") {
    const p=presets.find(v=>v.id===id) || presets[0], q=p.palette;
    const age=p.age_group, child=age==="child", elder=age==="elderly";
    const head=child?38:elder?35:37, torso=child?58:elder?67:72;
    const armSwing=Number(pose.armSwing||0), legSwing=Number(pose.legSwing||0);
    const lift=Number(pose.jump||0), tilt=Number(pose.headTilt||0);
    const stroke="#21133f";
    c.save(); c.translate(x,y-lift); c.scale(scale,scale);
    c.lineCap="round"; c.lineJoin="round";
    // Rear limbs: thick outlined cartoon strokes with visible joint discs.
    function limb(ax,ay,bx,by,width,color) {
      c.beginPath(); c.moveTo(ax,ay); c.quadraticCurveTo((ax+bx)/2+5,(ay+by)/2,bx,by);
      c.strokeStyle=stroke; c.lineWidth=width+5; c.stroke();
      c.strokeStyle=color; c.lineWidth=width; c.stroke();
      dot(bx,by,width*.27,color,stroke,2.5);
    }
    const hip=torso*.62, shoulder=-torso*.42;
    limb(-13,hip,-19-legSwing*15,torso+32,13,q.outfit);
    limb(13,hip,19+legSwing*15,torso+32,13,q.outfit);
    // Shoes with strong graphic silhouette.
    path(`M${-34-legSwing*15} ${torso+31}q-13 0-16 11q-1 8 9 8h27q7-2 2-10l-9-9Z`,"#f5f0ff",stroke,3);
    path(`M${8+legSwing*15} ${torso+31}q13 0 17 11q1 8-9 8H-11q-7-2-2-10l9-9Z`,"#f5f0ff",stroke,3);
    // Compact torso and outfit panels.
    path(`M-25 ${shoulder}Q-22 ${-torso*.62} 0 ${-torso*.58}Q22 ${-torso*.62} 25 ${shoulder}L21 ${hip}Q0 ${hip+10}-21 ${hip}Z`,q.outfit,stroke,4);
    path(`M-17 ${shoulder+7}Q0 ${shoulder+16} 17 ${shoulder+7}`,null,q.accent,3);
    if(p.outfit==="hoodie"){
      path(`M-15 ${shoulder+1}Q0 ${shoulder-17} 15 ${shoulder+1}L10 ${shoulder+19}Q0 ${shoulder+27}-10 ${shoulder+19}Z`,q.outfit,stroke,3);
      line(-8,shoulder+20,-7,shoulder+34,q.accent,2); line(8,shoulder+20,7,shoulder+34,q.accent,2);
    } else {
      line(0,shoulder+8,0,hip-3,q.accent,2.5);
      dot(0,shoulder+27,2.2,q.accent);
    }
    // Arms and elbow joints.
    const elbowL=-39-armSwing*18, elbowR=39+armSwing*18;
    limb(-21,shoulder+5,elbowL,shoulder+34,12,q.outfit);
    limb(elbowL,shoulder+34,-43-armSwing*23,shoulder+61,10,q.skin);
    limb(21,shoulder+5,elbowR,shoulder+34,12,q.outfit);
    limb(elbowR,shoulder+34,43+armSwing*23,shoulder+61,10,q.skin);
    // Readable palms and five separated digits.
    for(const side of [-1,1]) {
      const hx=side*(43+armSwing*23), hy=shoulder+64;
      dot(hx,hy,8,q.skin,stroke,2.5);
      for(let f=0;f<4;f++) {
        const fx=hx+side*(f-1.5)*4.1, fy=hy+8+Math.abs(f-1.5)*1.8;
        limb(hx+(fx-hx)*.2,hy+2,fx,fy,3.3,q.skin);
      }
      limb(hx-side*3,hy+1,hx-side*10,hy+7,3.5,q.skin);
    }
    // Neck and large readable head.
    box(-8,-torso*.72,16,17,5,q.skin,stroke,3);
    group(0,-torso- head*.48,1,()=>{
      c.rotate(tilt);
      oval(0,0,head,head*1.06,q.skin,stroke,4);
      // Hair silhouette, deliberately kept clear of the eyes.
      const hair=p.hair;
      if(hair==="spiky") path("M-31 -20L-39 -48L-19 -38L-10 -62L2 -39L17 -57L18 -33L38 -42L29 -13Q0 -27-31 -20Z",q.hair,stroke,3);
      else if(hair==="curly") for(let i=0;i<7;i++) dot(-27+i*9,-29-Math.sin(i)*5,10,q.hair,stroke,2);
      else if(hair==="long"||hair==="braided"||hair==="wavy") {
        path("M-32 -20Q-43 -51 0 -54Q42 -50 32 -18L31 38Q20 53 19 26L23 -18Q0 -33-23 -18L-21 38Q-31 52-34 29Z",q.hair,stroke,3);
        if(hair==="braided") for(let i=0;i<4;i++) dot(-34,8+i*10,4.5,q.accent,stroke,1.5);
      } else if(hair==="bun") {
        path("M-31 -18Q-42 -55 0 -53Q42 -54 31 -17Q0 -34-31 -18Z",q.hair,stroke,3);
        dot(25,-43,12,q.hair,stroke,3);
      } else if(hair==="swept") path("M-34 -18Q-38 -52 2 -53Q32 -52 36 -33Q12 -40-3 -24L-22 -13Z",q.hair,stroke,3);
      else path("M-34 -16Q-37 -53 0 -53Q37 -51 34 -16Q0 -33-34 -16Z",q.hair,stroke,3);
      // Eyebrows, eyes and expression.
      const angry=expression==="angry", surprised=expression==="surprised";
      for(const side of [-1,1]) {
        line(side*19,-8,side*8,angry?-17:-13,stroke,4);
        oval(side*14,1,surprised?5:4,surprised?8:6,"#fff",stroke,1.5);
        dot(side*14,2,2.3,stroke);
      }
      if(expression==="happy") path("M-9 17Q0 28 10 17",null,stroke,3);
      else if(surprised) oval(0,20,5,7,"#54213d",stroke,2);
      else if(angry) path("M-9 22Q0 16 9 22",null,stroke,3);
      else line(-7,21,7,21,stroke,2.5);
      if(elder) { line(-28,12,-20,13,"#806a70",1.5); line(20,13,28,12,"#806a70",1.5); }
    });
    c.restore();
  }

  globalThis.OXYGEN_2D_CHARACTERS = Object.freeze(presets);
  globalThis.drawOxygenCharacter2D = draw;
})();
