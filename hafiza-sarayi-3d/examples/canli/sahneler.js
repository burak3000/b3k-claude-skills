/* Örnek canlı sahneler. Her imge: ad(renk,lokus){ const g=new THREE.Group(); ... dongu(g,T,(s,t)=>{...}); return g; },
   Kalıbı örnek al; kişileri ve nesneleri kendi metnine göre yeniden kur, bu sahneleri kopyalayıp geçme. */
boskafa(c){const g=new THREE.Group(),ten=W.skin,sac=isil('#1c100a',.2);
  const bas=new THREE.Group();bas.position.set(-.5,1.2,0);bas.rotation.y=.2;g.add(bas);
  g.add(cy(.25,.4,.62,W.woodD,-.5,.31,0,20),cy(.42,.42,.07,brass(),-.5,.64,0,28));
  const R=.55;bas.add(M(new THREE.SphereGeometry(R,36,24,0,Math.PI*2,Math.PI*.27,Math.PI*.73),isil('#e8b48e',.15,{side:THREE.DoubleSide})),M(new THREE.CircleGeometry(.4,32),duz('#140a14'),[0,.33,0],[-Math.PI/2,0,0]),
    S(.12,ten,0,-.08,.56),S(.14,ten,-.55,-.02,0,[.5,1,.8]),S(.14,ten,.55,-.02,0,[.5,1,.8]),bx(.42,.08,.09,sac,0,-.22,.52));
  const gz=[-.2,.2].map(x=>{const w=S(.11,duz('#ffffff'),x,.08,.47,[1,1,.6]),p=S(.045,W.black,x,.08,.55);bas.add(w,p,bx(.23,.045,.05,sac,x,.24,.46,0,0,x<0?.2:-.2));return p;});
  const agz=S(.12,mat('#4a0a10'),0,-.35,.4,[1,.5,.5]);bas.add(agz);
  /* kafatası kapağı: menteşeli saçlı kapak */
  const kapak=new THREE.Group();kapak.position.set(0,.36,-.4);bas.add(kapak);
  kapak.add(M(new THREE.SphereGeometry(R*1.01,36,16,0,Math.PI*2,0,Math.PI*.27),sac,[0,-.36,.4]));
  /* içi bomboş: örümcek ağı ve kaçan kuş */
  const ag=new THREE.Group();ag.position.set(0,.5,0);bas.add(ag);const ip=duz('#e8e8f4');
  for(let i=0;i<8;i++){const a=i/8*Math.PI*2,m=cy(.004,.004,1,ip,0,0,0,4);uzatM(m,V(0,.05,0),V(Math.cos(a)*.38,-.12,Math.sin(a)*.38));ag.add(m);}
  [.14,.27].forEach(r=>ag.add(M(new THREE.TorusGeometry(r,.004,4,8),ip,[0,.05-r*.45,0],[Math.PI/2,0,0])));
  ag.add(S(.04,W.black,.1,-.02,.12));
  const kus=new THREE.Group();g.add(kus);const km=isil('#ffd24a',.6);kus.add(S(.09,km,0,0,0,[1,.85,1.2]),S(.06,km,0,.08,.08),Co(.025,.07,duz('#ff7a1a'),0,.07,.16,[Math.PI/2,0,0],6),S(.013,W.black,.035,.1,.12));
  const kanat=[-1,1].map(y=>{const k=new THREE.Group();k.position.set(y*.07,.03,0);k.add(bx(.17,.016,.11,km,y*.085,0,0));kus.add(k);return k;});
  const ar=adam('takim');ar.g.position.set(.72,0,.2);ar.g.rotation.y=-.95;g.add(ar.g);
  const tokmak=new THREE.Group();g.add(tokmak);const sapT=cy(.035,.035,1,W.woodM,0,0,0,10),kafaT=new THREE.Group();kafaT.add(cy(.17,.17,.36,isil('#8a5a2a',.25),0,0,0,18,Math.PI/2),M(new THREE.TorusGeometry(.172,.018,8,24),W.iron,[0,0,.13]),M(new THREE.TorusGeometry(.172,.018,8,24),W.iron,[0,0,-.13]));tokmak.add(sapT,kafaT);
  const yld=[];for(let i=0;i<7;i++){const s=star(duz(i%2?'#ffffff':'#ffe45c'),-.2,1.9,.3,.085);g.add(s);yld.push(s);}
  dongu(g,5.6,(s,t)=>{const vur=s<1?0:s<1.25?yum((s-1)/.25):s<1.7?1:s<2.2?1-yum((s-1.7)/.5):s<2.7?0:s<2.9?yum((s-2.7)/.2):s<3.4?1:1-yum((s-3.4)/.4);
    const carp=(s>1.22&&s<1.8)||(s>2.87&&s<3.45),acik=yum((s-3.0)/.4)*(1-yum((s-5.1)/.4));
    const el=V(.5,1.62,.5).lerp(V(.35,1.5,.45),vur),uc=V(.62,2.4,.25).lerp(V(-.02,1.66,.25),vur);uzatM(sapT,el,uc);kafaT.position.copy(uc);kafaT.rotation.z=-.4+vur*1.5;
    ar.g.updateMatrix();const yerel=el.clone().applyMatrix4(ar.g.matrix.clone().invert());ar.kol(yerel.clone().add(V(-.1,-.05,0)),yerel);ar.agiz(carp?1:.3);ar.govde.rotation.x=vur*.2;
    bas.rotation.z=carp?Math.sin(t*38)*.09:0;bas.position.x=-.5-(carp?.06:0);gz.forEach((p,i)=>p.position.x=(i?.2:-.2)+(carp?(i?-.06:.06):0));agz.scale.y=carp?1.2:.4;
    kapak.rotation.x=-acik*1.9;ag.visible=acik>.2;
    const u=Math.max(0,s-3.3);kus.visible=acik>.5;kus.position.set(-.5+Math.sin(u*3)*.8,1.75+Math.min(.75,u*.9)+Math.sin(u*9)*.05,Math.cos(u*3)*.4);kus.rotation.y=u*3+1.6;kanat.forEach((k,i)=>k.rotation.z=Math.sin(t*28)*.8*(i?1:-1));
    yld.forEach((m,i)=>{m.visible=carp;const a=i/7*6.28+t*5;m.position.set(-.05+Math.cos(a)*.35,1.68+Math.sin(a)*.35,.45);});});
  return g;},
cekistirme(c){const g=new THREE.Group();
  const ar=adam('takim');g.add(ar.g);
  const T=[-1,1].map(y=>{const a=adam('isci');a.g.position.set(y*1.22,0,-.05);a.g.rotation.y=-y*1.25;g.add(a.g);return{a,y};});
  /* arkadan uzanan eller */
  const perde=isil('#8a1020',.35,{roughness:.9});for(let i=0;i<9;i++)g.add(cy(.12,.14,2.5,perde,-1.2+i*.3,1.25,-.95,10));g.add(cy(.045,.045,2.8,brass(),0,2.52,-.9,10,0,0,Math.PI/2));
  const eller=[[-.8,1.9],[.75,2.05],[-.15,2.3],[.4,.55],[-.55,.7]].map(([x,y],i)=>{const k=cy(.05,.065,1,isil('#f2efe6',.2),0,0,0,10),e=hand(W.skin,0,0,0);e.scale.setScalar(.55);g.add(k,e);return{x,y,i,k,e};});
  const cizgi=[];for(let i=0;i<8;i++){const b=bx(.22,.025,.02,duz('#ffe45c'),0,0,0);g.add(b);cizgi.push(b);}
  dongu(g,5,(s,t)=>{const ceks=Math.sin(t*5.5)*.2;ar.g.position.set(ceks,.28+Math.abs(Math.sin(t*11))*.07,.05);ar.g.rotation.z=-ceks*.5;
    ar.kol(V(-.78,1.42-ceks*.2,.05),V(.78,1.42+ceks*.2,.05));ar.bacak.forEach((b,i)=>{b.rotation.x=Math.sin(t*14+i*Math.PI)*.9;b.rotation.z=(i?1:-1)*.15;});ar.agiz(.7+Math.abs(Math.sin(t*9))*.5);ar.pat(1);ar.kafa.rotation.y=Math.sin(t*8)*.5;
    T.forEach(q=>{q.a.g.position.x=q.y*1.22+ceks;q.a.govde.rotation.x=-.28-q.y*ceks*.4;const el=V(ceks+q.y*.8,1.7-q.y*-ceks*.2,.07);q.a.g.updateMatrix();const l=el.applyMatrix4(q.a.g.matrix.clone().invert());q.a.kol(l.clone().add(V(-.07,0,-.03)),l.clone().add(V(.07,-.03,0)));q.a.agiz(.3);q.a.bacak[0].rotation.x=.35;q.a.bacak[1].rotation.x=-.25;});
    eller.forEach(q=>{const kav=.5+.5*Math.sin(t*4+q.i*1.9),om=V(q.x*1.25,q.y,-.85),uc=V(q.x*1.25,q.y,-.85).lerp(V(ceks+q.x*.35,q.y*.55+.75,-.1),kav);uzatM(q.k,om,uc);q.e.position.copy(uc);q.e.rotation.z=Math.atan2(ceks-uc.x,1.35-uc.y)*-1;});
    cizgi.forEach((b,i)=>{const y=i<4?-1:1,u=(t*2+i*.23)%1;b.position.set(ceks+y*(.38+u*.2),1.9+(i%4)*.12,.25);b.rotation.z=y*(i%4-1.5)*.35;b.visible=u<.7;});});
  return g;},
yananadam(c){const g=new THREE.Group();
  const alv=()=>{const f=new THREE.Group(),dil=(r,h,renk,x,y,z,o,e=0)=>{f.add(S(r,duz(renk,o),x,y-h*.32,z,[1,.8,1]),Co(r*.98,h,duz(renk,o),x,y,z,[0,0,e],14));};
    dil(.2,.62,'#ff3a00',0,.06,0,.9);dil(.12,.4,'#ff4a00',-.16,-.02,.02,.9,.35);dil(.12,.4,'#ff4a00',.16,-.02,.02,.9,-.35);dil(.13,.44,'#ffa300',0,-.02,.11,.95);dil(.07,.25,'#fff36a',0,-.08,.2,1);return f;};
  g.add(M(new THREE.RingGeometry(.55,1.05,48),duz('#140804',.75),[0,.03,0],[-Math.PI/2,0,0],[1.15,.7,1]));
  const ar=adam('takim');g.add(ar.g);
  const ates=new THREE.Group();ates.position.set(0,.74,-.24);ar.g.add(ates);
  const al=[[0,.05,1.15],[-.26,0,.85],[.26,0,.85],[0,.4,.75],[-.14,-.22,.65],[.16,-.2,.65]].map(([x,y,k])=>{const f=alv();f.position.set(x,y,-.08);f.scale.setScalar(k);ates.add(f);return{f,k};});
  const yer=[[-1.15,.2],[-.6,-.55],[.7,-.6],[1.25,.1],[0,-.75]].map(([x,z],i)=>{const f=alv();f.position.set(x,.28,z);g.add(f);return f;});
  const duman=[];for(let i=0;i<14;i++){const m=S(.1,duz('#8a8088',.4),0,1,0);g.add(m);duman.push(m);}
  const kivil=[];for(let i=0;i<16;i++){const m=S(.025,duz(i%2?'#ffb627':'#ff5a1a'),0,1,0);g.add(m);kivil.push(m);}
  dongu(g,6,(s,t)=>{const zip=s>3.6&&s<5.2,kz=zip?Math.sin((s-3.6)/1.6*Math.PI):0,a=t*3.4,r=zip?0:.72;
    ar.g.position.set(Math.sin(a)*r,zip?kz*.85:Math.abs(Math.sin(t*10))*.12,Math.cos(a)*r*.55);ar.g.rotation.y=zip?.25:Math.atan2(Math.cos(a),-Math.sin(a)*.55);
    ar.bacak.forEach((b,i)=>b.rotation.x=zip?(i?.7:-.7):Math.sin(t*15+i*Math.PI)*.95);
    ar.kol(V(-.5,1.85+Math.sin(t*13)*.18,.1),V(.5,1.85-Math.sin(t*13)*.18,.1));ar.agiz(1.2);ar.pat(1.2);
    al.forEach((q,i)=>q.f.scale.set(q.k*(1+Math.sin(t*17+i)*.2),q.k*(1.25+Math.sin(t*12+i*2)*.35+kz*.7),q.k));
    yer.forEach((f,i)=>f.scale.set(.5,.45+Math.sin(t*9+i*1.4)*.16+kz*.4,.5));
    duman.forEach((m,i)=>{const u=(t*.7+i/14)%1,b=a-u*2.2;m.position.set(Math.sin(b)*r+Math.sin(i*3)*.15,1.0+u*1.5+kz*.4,Math.cos(b)*r*.55-.2);m.scale.setScalar(.35+u*1.2*(1-u*.4));});
    kivil.forEach((m,i)=>{const u=(t*1.4+i/16)%1,q=i*2.4;m.position.set(ar.g.position.x+Math.cos(q)*u*.8,ar.g.position.y+.8+Math.sin(q*1.7)*u*.5-u*u*.5,ar.g.position.z+Math.sin(q)*u*.5);m.scale.setScalar(1-u*.8);});});
  return g;},
