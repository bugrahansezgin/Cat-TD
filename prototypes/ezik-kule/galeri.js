/* PROTOTYPE - NOT FOR PRODUCTION
   Ezik Kule galerisi (index.html?galeri): oyundaki her şeyin vitrini.
   Kopya model ya da kopya hareket yoktur: yürüyüş, saldırı ve ölüm oyunun kendi kodundan (window.__game) çalışır,
   listeler oyunun verisinden çıkar. Oyuna yeni yaratık, kart ya da ses eklenince burada kendiliğinden görünür. */
{
const g=window.__game,{G,X,FOE,S,cat,CFG,LV,POW,SK,KIT,KITX,KIT3,KO,gi,GEM,sfx,TAG}=g,E=window.EK,T=window.THREE,PI=Math.PI,hyp=Math.hypot;
const css=document.createElement('link');css.rel='stylesheet';css.href='galeri.css?v=4';document.head.append(css);
window.__stop=true; /* oyunun kendi döngüsü durur, sahneyi galeri yürütür */

/* ---------- metin: yalnız oyunun verisinde adı olmayanlar ---------- */
const AD={cuc:'Salatalık',org:'Portakal',spray:'Su fısfısı',clip:'Tırnak makası',ceri:'Çeri domates'};
const NASIL={cuc:'Yuvaya yürür, çarpınca biter.',org:'Yuvarlanarak hızla yuvaya gelir.',spray:'Uzakta durur, sana ve yuvaya su sıkar. Islanınca yavaşlarsın.',clip:'Yakındaysan seni kovalar, yoksa yuvayı ısırır.',ceri:'Domates ezilince içinden iki tane çıkar.',
 bcuc:'Ağır ağır gelir, yuvaya tos vurup geri seker.',bag:'Yürürken kapısından yeni düşmanlar bırakır.',boss:'Titrer, sonra hızla dalar. 2. aşamada yardımcı çağırır, 3. aşamada yere vurup şok dalgası yayar.'};
const SESAD={hit:'Yumak çarpması',paw:'Pati vuruşu',pop:'Düşman patlaması',fish:'Balık toplama',mew:'Miyav',hurt:'Kedi hasar alır',nest:'Yuva hasar alır',purr:'Mırıltı',win:'Kazandın',lose:'Kaybettin',wet:'Su fışkırması (perdesi değişir)',pis:'Deodorant pısslaması',oil:'Yağa basma',mud:'Çamura basma',boom:'Ağır darbe',tik:'Düğme tıkı',guc:'Güç alma',rage:'Çılgın an',faint:'Bayılma',scratch:'Tırmalama',boss:'Boss geliyor (üç giriş sırayla)',boss2:'Boss girişi: boru',boss3:'Boss girişi: davul'};
const HAVA={gece:'Gece',yag:'Yağ',ocak:'Kızgın ocak',camur:'Çamur',ruzgar:'Rüzgâr',yagmur:'Yağmur'},HI={gece:'moon',yag:'oil',ocak:'burner',camur:'mud',ruzgar:'wind',yagmur:'rain'};
const yeni={};for(const [L,a] of Object.entries(E.NEW))for(const [k,n,t] of a)yeni[k]={n,t,L:+L};
const ad=(k,t=0)=>yeni[k]?.n||AD[k]||(E.BN[k]&&X.bname(k,t*5+1))||k,nasil=k=>yeni[k]?.t||NASIL[k]||'';
const bosslar=Object.keys(FOE).filter(k=>FOE[k].B),kucukler=Object.keys(FOE).filter(k=>!FOE[k].B);
/* hangi bölümlerde çıkar */
const nerede=k=>{if(FOE[k].B){const a=LV.map((l,i)=>l.b.includes(k)?i+1:0).filter(Boolean);return a.length?a.join(', ')+'. bölüm':''}if(k=='ceri')return 'Domatesin içinden';
 const t=E.MIX.map((m,i)=>(i?m[k]:['cuc','org','spray','clip'].includes(k))?i:-1).filter(i=>i>=0),o=[];for(const i of t){const p=o[o.length-1];if(p&&p[1]==i*5)p[1]=i*5+5;else o.push([Math.max(i*5+1,yeni[k]?.L||0),i*5+5])}return o.map(q=>q.join('-')).join(', ')+'. bölümler'};
/* kılık: kuşak değişince modeli değişen yaratıklar. taç: ağır birlik dalgasındaki güçlü hâl */
/* kasa ile dev salatalığın aşaması yok, her zaman aynı saldırırlar */
const asamali=k=>FOE[k].B&&k!='bag'&&k!='bcuc';
const kilikli=k=>X.tg(k,1)!==X.tg(k,0),tacli=k=>!FOE[k].B&&k!='org'&&k!='ceri';

/* ---------- durum ---------- */
const TAB=[['yaratik','Yaratıklar','paw'],['boss','Bosslar','crit'],['kedi','Kediler','tabby'],['guc','Güçler','bolt'],['harita','Haritalar','map'],['kart','Kartlar','tree'],['arayuz','Arayüz','box'],['ses','Sesler','sound']];
const D3=['yaratik','boss','kedi','guc','harita'];
const st={tab:'yaratik',sel:{yaratik:kucukler[0],boss:bosslar[0],kedi:'h',guc:'milk',harita:0},act:'yuru',tier:0,el:0,faz:1,savas:false,lv:1,hava:{},hiz:1,dur:false};
let e0=null,sim='',solo=null,saat=0,ekran=false,bekle=0,son=[],grup=[],yavru=null,uyku=null,hedef=null,plan='',kukla=[];
const kam={y:.5,p:.32,z:1,R:3,t:new T.Vector3(0,1,6),w:new T.Vector3(0,1,6),snap:true,genis:false};

/* ---------- sahneyi kur ---------- */
const temizle=()=>{document.getElementById('toast').style.opacity=0;for(const m of son)S.remove(m);son=[];grup=[];kukla=[];e0=solo=yavru=uyku=hedef=null;plan='';g.inp.x=g.inp.y=0};
/* r: bölge, m: hava ve tuzaklar, L: düşman gücünü ve kılığını belirleyen bölüm */
const kur=(r,m={},L=3)=>{temizle();const l=LV[r*E.BOY+3],eski=l.m;l.m=m;g.start(r*E.BOY+4);l.m=eski;for(const f of g.floors)g.tower.remove(f);g.floors.length=0;if(g.box){S.remove(g.box.m);g.box=null}
 G.L=L;G.told=true;G.hiss=0;G.nine=0;G.size=1;G.inv=0;for(const k of ['box','sharp','wet','pow','post','milk','laser','shield'])G.tips[k]=1;sabit();cat.position.set(0,0,4.2);g.tower.visible=cat.visible=true;kam.snap=true};
/* dalga bitmesin, kedi ve yuva dayansın */
const sabit=()=>{if(!G.q.length)G.q=[['cuc',{}]];G.next=G.need=G.postT=1e9;G.xp=0;G.hp=G.max;if(!(G.down>0))G.chp=G.cmax;if(!(G.rage>0))G.charge=0;if(!st.savas)G.fish=0};
const koy=(k,x,z,el=0)=>{g.spawn([k,{el}]);const e=g.foes[g.foes.length-1];if(el&&!X.tier(G.L)){S.remove(e.m);e.m=X.make(k,0,1);S.add(e.m)}e.m.position.set(x,0,z);return e};
const boyu=m=>{m.updateMatrixWorld(true);const b=new T.Box3().setFromObject(m),s=b.getSize(new T.Vector3());return{h:s.y,r:Math.max(s.x,s.y,s.z)/2,y:(b.max.y+b.min.y)/2}};
const cik=(e,ust)=>{if(e.k=='kostebek'){e.up=ust?1:undefined;e.hid=!ust;e.m.children[0].visible=ust;e.m.children[1].visible=!ust}if(e.k=='salyangoz'){e.in=false;e.m.children[1].visible=true}};
const MZ=6.2,MR=2.3; /* tek başına yürüdüğü çember */

const G_=k=>FOE[k].B?st.tier*5+5:st.tier*5+3;
const yaratikKur=()=>{const k=st.sel[st.tab],a=st.act;
 if(k=='*'){kur(0,{},3);const l=st.tab=='boss'?bosslar:kucukler;grup=l.map((k,i)=>{const e=koy(k,0,0);cik(e,true);e.a=i/l.length*2*PI;return e});G.atk=1e9;sim='grup';cat.visible=false;Object.assign(kam,{R:9.4,genis:true,p:.62,y:0});kam.w.set(0,.6,.6);return}
 const saldir=a=='saldir';kur(saldir&&E.FOE[k]&&yeni[k]?X.regOf(yeni[k].L):0,{},G_(k));
 if(saldir){sim='saldir';basla();Object.assign(kam,{R:FOE[k].B?8:5.4,genis:true,p:.66,y:.12});return}
 g.tower.visible=false;sim='solo';solo=e0=koy(k,0,MZ,st.el);cik(e0,a!='yeralti');solo.a=-1.1;solo.ox=solo.oz=0;const b=boyu(e0.m);Object.assign(kam,{R:Math.max(1.15,b.r*1.45),genis:false,p:.24,y:.5});solo.y=b.y;kam.w.set(0,b.y,MZ)};
/* saldırı: yaratık kenardan gelir, gerçek yapay zekâsıyla oynar */
const basla=()=>{const k=st.sel[st.tab],B=FOE[k].B,q=k=='clip'||k=='ari'?[4.5,8]:[B?8.5:7.6,1.8];e0=koy(k,...q,st.el);if(k=='bicer'||k=='kurut'||k=='blend')e0.g=.9;if(k=='boss')e0.cd=.6;if(B)e0.call=1.5;bekle=0};
const fazla=()=>{const e=e0;if(!e||!e.d.B||st.savas)return;e.hp=e.mx*[1,.6,.3][st.faz-1]};

/* ---------- kediler ---------- */
const kediKur=()=>{const k=st.sel.kedi,a=st.act;kur(0,{},3);sim='kedi';G.atk=1e9;
 if(k=='h'){g.tower.visible=false;cat.position.set(0,0,MZ);cat.rotation.y=0;Object.assign(kam,{R:a=='cilgin'?2.7:2.1,genis:false,p:.24,y:.45});kam.w.set(0,1.25,MZ);if(['pati','cift','donus','keskin','cilgin'].includes(a)){kuklaKoy([[0,MZ+1.75]]);G.atk=.35}return}
 const i=+k;cat.visible=false;cat.position.set(0,0,11);
 if(a=='kule'){g.addFloor(KIT[i],1);g.floors[0].lv=st.lv;kuklaKoy([[5,2.5],[4.2,4.4],[-4.6,3.6]]);Object.assign(kam,{R:5.4,genis:true,p:.4,y:.1});kam.w.set(0,2,1);return}
 if(a=='kutu'){g.putBox(KIT[i],0,MZ);kam.w.set(0,.8,MZ);Object.assign(kam,{R:1.7,genis:false,p:.4,y:.3});g.tower.visible=false;return}
 g.tower.visible=false;
 if(a=='uyu'||a=='mir'){const q=[];g.nap({add:(...m)=>q.push(...m)},i,195,700);for(const m of q){m.position.z+=MZ;S.add(m);son.push(m)}uyku={m:q[0],c:q[1],t:0,b:null};Object.assign(kam,{R:2.5,genis:false,p:.5,y:.2});kam.w.set(0,1.1,MZ);if(a=='mir')mirla();return}
 yavru=g.makeCat(i,1.25);yavru.position.set(0,0,MZ);yavru.a=-1.1;yavru.v=0;S.add(yavru);son.push(yavru);Object.assign(kam,{R:1.75,genis:false,p:.24,y:.5});kam.w.set(0,.95,MZ)};
const mirla=()=>{const k=uyku.c,m=uyku.m;if(!uyku.b)uyku.b={p:m.position.clone(),r:m.rotation.clone(),s:m.scale.clone(),h:k.head.rotation.clone()};uyku.a={m,k:'cat',t:0,v:0,a:0,f:1,b:uyku.b};sfx.purr()};
/* hareketsiz hedefler: yerinde durur, ölmez */
const kuklaKoy=l=>{for(const [x,z] of l){const e=koy('cuc',x,z);e.hp=e.mx=1e9;e.ev=[x,z];kukla.push(e)}};
/* kedinin tek seferlik hareketleri */
const kediYap=a=>{if(a=='hasar'){G.inv=0;g.hurtCat(6)}else if(a=='bayil'){G.inv=0;G.chp=.1;g.hurtCat(20);G.down=3.2}else if(a=='kalk'){G.down>0||(G.down=.01);g.wake()}else if(a=='kalkan')g.usePow('shield');else if(a=='islak')G.wet=4;else if(a=='keskin'){G.sharp=CFG.postTime;sfx.scratch()}else if(a=='cilgin'){G.charge=1;g.rage()}};

/* ---------- güçler ---------- */
const GUC=[...g.DROPS.map(d=>({k:d.k,n:{milk:'Süt',laser:'Lazer',rain:'Yumak yağmuru',shield:'Kalkan'}[d.k]||d.k,t:d.n,i:{milk:'milk',laser:'laser',rain:'storm',shield:'shield'}[d.k],d})),
 {k:'rage',n:'Çılgın an',t:'Kedi büyür, daha sert ve hızlı vurur.',i:'bolt'},{k:'post',n:'Tırmalama tahtası',t:CFG.postTime+' saniye keskin pençe verir.',i:'steelclaw'},{k:'hiss',n:'Büyük tıslama',t:'Yuva çok azalınca bütün düşmanları savurur.',i:'hiss'},{k:'dokme',n:'Dökülen süt',t:'Yuva çevresinde düşmanlar yavaşlar.',i:'bowl'},{k:'balik',n:'Balık',t:'Yenilen düşmandan düşer, yaklaşınca sana gelir.',i:'coin'},{k:'kutu',n:'Kutudaki yavru',t:'Kedi kutuyu bulur, yavruyu yuvaya götürür, kule büyür.',i:'box'}];
const gucKur=()=>{const k=st.sel.guc;kur(0,{},3);sim='guc';G.atk=k=='rage'?.2:1e9;Object.assign(kam,{R:6.8,genis:true,p:.72,y:0});kam.w.set(0,.8,2);bekle=.8;const q=GUC.find(q=>q.k==k);
 if(k=='laser'){/* ışın kulenin en üstündeki yavrudan çıkar */g.addFloor(KIT[KO[0]],1);g.floors[0].cd=1e9}
 if(q.d){g.dropPow(5.6,4,q.d);plan='pow'}else if(k=='post'){g.putPost();const p=g.post;p.m.position.set(6.4,0,4.4);p.r.position.set(6.4,.21,4.4);plan='post'}else if(k=='kutu'){g.putBox(KIT[KO[1]],6,5);plan='kutu'}else if(k=='dokme')G.milk=2;else if(k=='balik'){plan='balik'}};
const gucVer=k=>{if(k=='hiss'){G.hiss=1;G.hp=G.max*.31;g.hurtNest(G.max*.05/CFG.dm(G.L))}else if(k=='rage'){G.charge=1;g.rage()}};
/* düşman akışı: sahnede n düşman dolaşsın */
let akis=0;const akit=(dt,n,l,R=9)=>{if((akis-=dt)>0||g.foes.length>=n)return;akis=.35;const a=Math.random()*2*PI;koy(l[Math.random()*l.length|0],Math.cos(a)*R,Math.sin(a)*R)};
/* kedi verilen noktaya koşar */
const kos=(x,z,yet=.4)=>{const dx=x-cat.position.x,dz=z-cat.position.z,l=hyp(dx,dz);if(l<yet){g.inp.x=g.inp.y=0;return true}g.inp.x=dx/l;g.inp.y=dz/l;return false};

/* ---------- haritalar ---------- */
const haritaKur=()=>{const r=+st.sel.harita,m={};for(const k in st.hava)if(st.hava[k])m[k]={yag:4,ocak:3,camur:4}[k]||1;kur(r,m,r*E.BOY+3);sim='harita';Object.assign(kam,{R:10.5,genis:true,p:.86,y:0});kam.w.set(0,.5,.4)};

/* ---------- her kare ---------- */
const cember=(o,dt,v,R=MR,x=0,z=MZ)=>{o.a+=v/R*dt;return[x+Math.sin(o.a)*R,z+Math.cos(o.a)*R-R*0]};
const adim=dt=>{saat+=dt;sabit();
 if(sim=='solo'){const e=solo,a=st.act;e.t+=dt;e.fl-=dt;const v=a=='yuru'||a=='yeralti'?FOE[e.k].sp:0;
  if(e.olu){/* ölüm: oyunun kendi adımı çalışır */g.step(dt);if((e.olu-=dt)<=0)ac();return}
  const p=e.m.position;const [x,z]=v?cember(e,dt,v):[p.x-e.ox,p.z-e.oz];const s=Math.exp(-dt*7),b=Math.exp(-dt*2.5);e.ox=(e.ox+e.kx*dt)*b;e.oz=(e.oz+e.kz*dt)*b;e.kx*=s;e.kz*=s;p.x=x+e.ox;p.z=z+e.oz;if(v)e.m.rotation.y=e.a+PI/2;else if(!e.don)e.m.rotation.y=0;
  if(e.k=='boss')e.st=0;g.stride(e,v,dt);g.pose(e,dt);if(e.k=='blend'&&a=='dur')e.m.rotation.y=0;
  if(a=='yeralti'&&Math.random()<dt*9)g.burst(p.x,.3,p.z,0x6b4327,2,1.5);
  X.rengi(e);kam.w.set(p.x,solo.y,p.z);return}
 if(sim=='grup'){for(const e of grup){e.t+=dt;const R=7.2,v=1.7;e.a+=v/R*dt;e.m.position.x=Math.sin(e.a)*R;e.m.position.z=Math.cos(e.a)*R;e.m.rotation.y=e.a+PI/2;g.stride(e,v,dt);g.pose(e,dt)}return}
 if(sim=='saldir'){const c=cat.position,k0=1-Math.exp(-dt*.8);if(!st.savas)G.atk=1e9;else if(G.atk>10)G.atk=.2;if(!(G.down>0)){c.x+=(0-c.x)*k0;c.z+=(4.2-c.z)*k0}fazla();g.step(dt);
  while(g.foes.length>13){const i=g.foes.findIndex(e=>e!=e0);S.remove(g.foes[i].m);g.foes.splice(i,1)}
  if(!g.foes.includes(e0)){if((bekle+=dt)>1.3){for(const e of [...g.foes])S.remove(e.m);g.foes.length=0;basla()}}
  else{const p=e0.m.position;kam.w.set(p.x*.42+c.x*.12,.9,p.z*.42+c.z*.12+.4)}return}
 if(sim=='kedi'){const a=st.act;
  if(st.sel.kedi=='h'){const c=cat.position;if(['kos','cilgin','islak'].includes(a)&&!kukla.length){const q=Math.atan2(c.x,c.z-MZ)+.55;kos(Math.sin(q)*MR,MZ+Math.cos(q)*MR,.05)}else if(!['ArrowUp','ArrowDown','ArrowLeft','ArrowRight','KeyW','KeyA','KeyS','KeyD'].some(k=>g.keys[k]))g.inp.x=g.inp.y=0;
   const n0=G.na;g.step(dt);if(G.na!=n0&&a=='cift')G.twin=CFG.twinWait;if(G.na!=n0&&a=='donus'){cat.spin=1;G.atk=1}if(a=='bayil'&&!(G.down>0)&&(bekle+=dt)>1.6){bekle=0;kediYap('bayil')}if(a=='hasar'&&(bekle+=dt)>1.4){bekle=0;kediYap('hasar')}
   for(const e of kukla)if(g.foes.includes(e))e.m.position.set(e.ev[0],0,e.ev[1]);kam.w.set(c.x,1.25,c.z);return}
  if(yavru){const v=a=='yuru'?1:0;yavru.v+=(v-yavru.v)*Math.min(1,dt*10);if(v){const [x,z]=cember(yavru,dt,3.4);yavru.position.set(x,0,z);yavru.rotation.y=yavru.a+PI/2}g.walk(yavru,saat,yavru.v);kam.w.set(yavru.position.x,.95,yavru.position.z);return}
  if(uyku){if(uyku.a){if(g.mapMove(uyku.a,dt)){uyku.a=null;const k=uyku.c;k.head.position.x=0;k.body.scale.setScalar(1);k.tail.rotation.z=0}}else{uyku.t+=dt;uyku.c.body.scale.setScalar(1+Math.sin(uyku.t*1.9)*.02)}return}
  /* kulede: Fındık balık topladığı için onun hedefi arada bir balık bırakır */
  if(a=='kule'){G.atk=1e9;const i=+st.sel.kedi;if(KIT[i].fetch&&(bekle+=dt)>2.2){bekle=0;const e=kukla.shift();if(e){e.hp=0;const v=e.ev;setTimeout(()=>sim=='kedi'&&st.act=='kule'&&kukla.length<3&&kuklaKoy([v]),900)}}g.step(dt);for(const e of kukla)if(g.foes.includes(e)){e.m.position.set(e.ev[0],0,e.ev[1])}cat.position.set(0,0,11)}return}
 if(sim=='guc'){const k=st.sel.guc,c=cat.position;if(!['kutu','post'].includes(k))akit(dt,k=='rain'?9:7,k=='hiss'?['cuc','domates']:['cuc','org','cuc'],8.8);g.step(dt);
  if(plan){if((bekle-=dt)<0){if(plan=='pow'){if(!g.pow){plan='';bekle=0}else{const p=g.pow.m.position;kos(p.x,p.z)}}
    else if(plan=='post'){if(!g.post||G.sharp>0){plan='';G.atk=.1;kuklaKoy([[c.x+1.9,c.z]])}else kos(g.post.m.position.x,g.post.m.position.z)}
    else if(plan=='kutu'){if(!g.box)plan='';else if(g.box.held)kos(0,3.2);else kos(g.box.m.position.x,g.box.m.position.z)}
    else if(plan=='balik'){G.atk=G.atk>10?.1:G.atk;const f=g.fish[0],e=g.foes.filter(e=>!e.hid).sort((a,b)=>hyp(a.m.position.x-c.x,a.m.position.z-c.z)-hyp(b.m.position.x-c.x,b.m.position.z-c.z))[0],q=f||e;q?kos(q.m.position.x,q.m.position.z,1):kos(0,4.2)}}}
  else{kos(0,4.4)}
  for(const e of kukla)if(g.foes.includes(e))e.m.position.set(e.ev[0],0,e.ev[1]);
  if((k=='rage'||k=='hiss')&&!(G.rage>0)&&(bekle-=dt)<0){bekle=k=='rage'?3:4;gucVer(k)}return}
 if(sim=='harita'){const mx=E.MIX[X.tier(G.L)]||{cuc:3,org:2,spray:1,clip:1};G.atk=1e9;akit(dt,8,Object.keys(mx),10);const c=cat.position,q=Math.atan2(c.x,c.z)+.4;kos(Math.sin(q)*6.3,Math.cos(q)*6.3,.05);g.step(dt)}};

/* ---------- kamera: parmakla döner, yakınlaşır. Sahne, panelin açık bıraktığı yerin ortasına gelir ---------- */
const kok=document.createElement('div');kok.id='gal';
const alan=()=>{const r=kok.querySelector('#gsahne').getBoundingClientRect();return r};
window.__kam=(cam,look)=>{if(ekran){if(cam.view)cam.clearViewOffset();return}const w=innerWidth,h=innerHeight,a=alan(),k=kam.snap?1:.14;kam.snap=false;kam.t.lerp(kam.w,k);
 const y=kam.genis?Math.max(-1.1,Math.min(1.1,kam.y)):kam.y;kam.y=y;let d=kam.R*kam.z/(Math.tan(cam.fov*PI/360)*Math.min(a.width,a.height)/h);
 cam.position.set(kam.t.x+Math.sin(y)*Math.cos(kam.p)*d,kam.t.y+Math.sin(kam.p)*d,kam.t.z+Math.cos(y)*Math.cos(kam.p)*d);if(cam.position.z<-16)cam.position.z=-16;look.copy(kam.t);cam.lookAt(look);
 cam.setViewOffset(w,h,w/2-(a.left+a.width/2),h/2-(a.top+a.height/2),w,h)};
/* kedi ve kule görünürlüğünü oyun her karede yeniden açar */
window.__gor=()=>{if(ekran)return;const yok=sim=='solo'||sim=='grup'||sim=='kedi'&&st.sel.kedi!='h';if(yok)cat.visible=false;g.tower.visible=!(sim=='solo'||sim=='kedi'&&!(st.sel.kedi!='h'&&st.act=='kule'))};

let sonZ=0;const kare=n=>{requestAnimationFrame(kare);const ham=Math.min(.05,(n-sonZ)/1000||0);sonZ=n;
 if(ekran){if(G.st=='play')g.step(ham);if(G.st!='menu')g.draw(G.st=='pause'?0:ham);return}
 window.__sessiz=!D3.includes(st.tab);if(window.__sessiz){if(g.SX&&g.ac)g.SX.ortam({});return}if(G.st!='play')g.show('play');const dt=st.dur?0:ham*st.hiz;if(dt)try{adim(dt)}catch(q){hata(q)}g.draw(dt)};
/* bir adım bozulursa sessizce donmaz, ekranda yazar */
const hata=q=>{const h=kok.querySelector('#ghata');h.hidden=false;h.textContent='Sahne hatası: '+q.message;console.error(q);st.dur=true;ciz()};
const ac=()=>{({yaratik:yaratikKur,boss:yaratikKur,kedi:kediKur,guc:gucKur,harita:haritaKur}[st.tab]||(()=>{}))();if(st.tab=='kedi'&&st.sel.kedi=='h'){bekle=0;kediYap(st.act)}};

/* ---------- düğmeler ---------- */
const ACT={foe:k=>[['yuru','Yürü'],['dur','Dur'],['saldir','Saldır'],['vur','Hasar al'],['ol','Öldür'],...(k=='salyangoz'?[['kabuk','Kabuğuna gir']]:[]),...(k=='kostebek'?[['yeralti','Toprak altı']]:[]),...(k=='spray'?[['sik','Su sık']]:[]),...(k=='deodorant'?[['sik','Pıssla']]:[])],
 h:[['dur','Dur'],['kos','Koş'],['pati','Pati'],['cift','Çift pati'],['donus','Dönerek vur'],['keskin','Keskin pençe'],['cilgin','Çılgın an'],['kalkan','Kalkan'],['islak','Islan'],['hasar','Hasar al'],['bayil','Bayıl'],['kalk','Canlan']],
 k:[['yuru','Yürü'],['dur','Dur'],['kule','Kulede at'],['kutu','Kutuda bekle'],['uyu','Uyu'],['mir','Mırla']]};
const yap=a=>{const F=st.tab=='yaratik'||st.tab=='boss';
 if(F&&['vur','ol','kabuk','sik'].includes(a)){if(sim!='solo'||solo.olu){if(st.act=='saldir'||st.act=='yeralti')st.act='yuru';ac()}const e=solo,p=e.m.position;st.dur=false;
  if(a=='vur'){const c=Math.sin(kam.y),d=Math.cos(kam.y);cat.side^=1;g.hit(e,0,-c,-d,7);g.scratch(e,false);sfx.paw()}
  if(a=='ol'){e.hp=0;e.olu=FOE[e.k].B?2.2:1.9;G.atk=1e9;cat.position.set(0,0,11);e.cd=9}
  if(a=='kabuk'){e.in=!e.in;e.m.children[1].visible=!e.in}
  if(a=='sik'){const y=e.m.rotation.y;X.sik(e,Math.sin(y),Math.cos(y))}ciz();return}
 st.act=a;st.dur=false;ac();ciz()};
const kucuk=(k,i,t,on,x='')=>`<button class="gb ${on?'on':''}" data-${k}="${i}" aria-pressed="${!!on}" ${x}>${t}</button>`,sira=(b,ic)=>`<div class="gs">${b?`<b>${b}</b>`:''}<div>${ic}</div></div>`;
const kutu=(i,n,r,on)=>`<button class="gk ${on?'on':''}" data-sel="${i}" aria-pressed="${!!on}">${r}<span>${n}</span></button>`,res=u=>`<img src="${u}" alt="">`,ik=n=>GEM&&n?gi(n):'';
const PH={};let sirada=[];const foto=k=>PH[k]?res(PH[k]):`<img data-foe="${k}" alt="">`;
const fotoCek=()=>{const k=sirada.shift();if(!k)return;if(!PH[k])PH[k]=g.foePic(k,1);kok.querySelectorAll(`[data-foe="${k}"]`).forEach(q=>q.src=PH[k]);setTimeout(fotoCek,30)};
const kart=(q,i)=>`<button data-kart="${i}" class="${q.leg?'leg':q.rare?'rare':''}">${q.i}<span><b>${q.n}</b>${q.d}</span></button>`;

const govde=()=>{const t=st.tab,s=st.sel[t];
 if(t=='yaratik'||t=='boss'){const l=t=='boss'?bosslar:kucukler,tum=s=='*';
  return `<div class="gl">${kutu('*','Hepsi birden','<i class="gh">'+l.length+'</i>',tum)}${l.map(k=>kutu(k,ad(k),foto(k),k==s)).join('')}</div>`+(tum?'':sira('Hareket',ACT.foe(s).map(([a,n])=>kucuk('act',a,n,!['vur','ol','kabuk','sik'].includes(a)&&st.act==a)).join(''))
  +(st.act=='saldir'?(asamali(s)?sira('Boss aşaması',[1,2,3].map(i=>kucuk('faz',i,i+'. aşama',st.faz==i)).join('')):'')+sira('Kedi',kucuk('savas',1,'Karşılık versin',st.savas)):'')
  +(kilikli(s)?sira('Kılık (bölüm)',[0,1,2,3,4,5].map(i=>kucuk('tier',i,(i*5+1)+'-'+(i*5+5),st.tier==i)).join('')):'')+(tacli(s)?sira('Güç',kucuk('el',0,'Normal',!st.el)+kucuk('el',1,'Taçlı',st.el)):''))}
 if(t=='kedi')return `<div class="gl">${kutu('h','Ana kedi',res(g.heroPic()),s=='h')}${KO.map(i=>kutu(i,KIT[i].n,res(g.face3(i)),s==i)).join('')}</div>`+sira('Hareket',(s=='h'?ACT.h:ACT.k).map(([a,n])=>kucuk('act',a,n,st.act==a)).join(''))+(s!='h'&&st.act=='kule'?sira('Yavru seviyesi',[1,2,3].map(i=>kucuk('lv',i,i+'. seviye',st.lv==i)).join('')):'');
 if(t=='guc')return `<div class="gl">${GUC.map(q=>kutu(q.k,q.n,GEM?gi(q.i):'<i class="gh">'+q.n[0]+'</i>',q.k==s)).join('')}</div>`+sira('',kucuk('tekrar',1,'Baştan oynat'));
 if(t=='harita')return `<div class="gl">${E.REG.map((n,r)=>kutu(r,n,GEM?g.regI(r):'<i class="gh">'+(r+1)+'</i>',r==s)).join('')}</div>`+sira('Hava ve tuzaklar',Object.keys(E.MOD).map(k=>kucuk('hava',k,ik(HI[k])+(HAVA[k]||k),st.hava[k])).join(''))+sira('',`<button class="gb" data-ek="harita${s}">Bölüm seçme haritasını aç</button>`);
 if(t=='kart'){const b=(h,f,a='')=>`<h2>${h}</h2>${a?`<p>${a}</p>`:''}<div id="cards">${POW.map((q,i)=>f(q)?kart(q,i):'').join('')}</div>`;
  return b('Güç kartları',q=>!q.leg&&!q.rare,'Karta dokununca oyundaki seçilmiş hâli görünür.')+b('Nadir kartlar',q=>q.rare&&!q.leg)+b('Efsanevi kartlar',q=>q.leg)
  +`<h2>Yetenek ağacı</h2><div id="cols">${SK.map(([n,a],c)=>`<div class="c${c}"><h2>${n}</h2>${a.map(q=>`<div class="node got"><button class="got" tabindex="-1" aria-hidden="true">${q.i}</button><span class="nm">${q.n}</span><small>${q.d}. ${q.m>1?q.m+' seviye, ':''}${q.c} balık${q.s?', '+q.s+' yıldız':''}</small></div>`).join('')}</div>`).join('')}</div>`
  +`<h2>Yavruların 3. seviye güçleri</h2><ul class="gu">${KO.map(i=>`<li>${res(g.face3(i))}<span><b>${KIT[i].n}</b>${KITX[i][0]} 3. seviye: ${KIT3[i]}.</span></li>`).join('')}</ul>`
  +`<h2>Süreli etki kutuları</h2><ul class="gu et">${Object.entries(TAG).map(([k,[n,i]])=>`<li><div id="tag"><span class="${k}">${i}<b>8 sn</b></span></div><span><b>${n}</b></span></li>`).join('')}</ul>`
  +`<h2>Dalga türleri</h2><ul class="gu">${Object.values(E.TYPE).map(q=>`<li><span><b>${q.t||'Normal dalga'}</b>Adet ×${q.n}, can ×${q.hp}, hız ×${q.sp}</span></li>`).join('')}</ul>`}
 if(t=='arayuz')return `<h2>Oyunun gerçek ekranları</h2><p>Dokununca o ekran açılır, üstteki düğmeyle buraya dönersin.</p><div class="ge">${EK_.map(([k,n])=>`<button class="gb" data-ek="${k}">${n}</button>`).join('')}</div>
  <h2>Düğmeler</h2><div class="ge"><button class="go" type="button">Oyna</button><button class="go" type="button" disabled>Kapalı</button><button class="btn" type="button">İkincil</button><button class="btn" type="button" disabled>Kapalı</button></div>
  <h2>Pencere ve portre çerçevesi</h2><div class="ge"><div class="box"><b>Pencere</b><p>Yazılar bu çerçevenin içinde durur.</p></div>${GEM?g.pf(res(g.heroPic())):res(g.heroPic())}</div>
  <h2>Bütün simgeler ve çerçeveler</h2><div id="gdosya"><p>Liste yükleniyor.</p></div>`;
 return `<h2>Sesler</h2><p>Oyunun çaldığı seslerin tamamı. Ses kapalıysa önce aç.</p><div class="ge">${kucuk('sus',1,g.save.mute?'Ses kapalı, aç':'Ses açık',!g.save.mute)}</div><div class="gses">${Object.keys(sfx).map(k=>`<button class="gb" data-ses="${k}">${SESAD[k]||k}</button>`).join('')}</div><p>Menü ve bölüm müziği ilk dokunuştan sonra arkada kendiliğinden çalar.</p>`};

/* ---------- oyunun gerçek ekranları ---------- */
const EK_=[...E.REG.map((n,r)=>['harita'+r,'Harita: '+n]),['yetenek','Yetenekler'],['yavru','Yavrular'],...Object.keys(E.NEW).map(L=>['bolum'+L,L+'. bölüm penceresi']),['tanis','Yeni yavru'],['oyun','Oyun göstergeleri'],['kartsec','Güç seçimi'],['kartleg','Efsanevi seçim'],['bossgel','Boss uyarısı'],['baygin','Baygınlık'],['kurtar','Yuvayı kurtar'],['mola','Mola'],['kazan','Kazandın'],['kaybet','Kaybettin']];
const ekranAc=k=>{temizle();ekran=true;document.body.classList.add('ekran');g.tower.visible=cat.visible=true;const n=+k.replace(/\D/g,'')||0,hud=L=>{g.start(L);g.draw(.016,1)};
 if(k.startsWith('harita')){g.reg=n;g.setTab('map')}else if(k=='yetenek')g.setTab('tree');else if(k=='yavru')g.setTab('kit');else if(k.startsWith('bolum')){g.reg=X.regOf(n);g.setTab('map');g.ask(n)}else if(k=='tanis'){g.setTab('map');g.meet(KO[1],()=>galeriye())}
 else if(k=='oyun'){hud(15);G.w=G.W;G.q=[];g.spawn('blend');G.shield=8;G.laser=0;g.usePow('laser');G.sharp=8;G.wet=5;G.charge=1;G.told=true;G.chp=G.cmax*.6}
 else if(k=='kartsec'||k=='kartleg'){hud(6);const l=CFG.legend;CFG.legend=k=='kartleg'?1:0;$('pw').textContent='Dalga 1 bitti.';g.deal(false);CFG.legend=l}
 else if(k=='bossgel'){hud(15);G.w=G.W;g.warnBoss(LV[14].b)}else if(k=='baygin'){hud(3);G.inv=0;G.chp=.1;g.hurtCat(50)}else if(k=='kurtar'){hud(3);G.safe=0;g.hurtNest(9999)}else if(k=='mola'){hud(3);g.show('pause')}
 else if(k=='kazan'||k=='kaybet'){hud(5);G.w=G.W;G.t=95;G.fish=42;g.finish(k=='kazan')}};
const $=i=>document.getElementById(i),galeriye=()=>{ekran=false;for(const i of ['lvl','meet','warn'])$(i).hidden=true;document.body.classList.remove('ekran');G.st='play';if(D3.includes(st.tab))ac();ciz()};

/* klasördeki bütün görseller; sunucu liste vermezse bunu açıkça yazar */
const dosyalar=async()=>{const d=$('gdosya');if(!d)return;let h='';for(const [p,n] of [['ui/gemini/','Yeni görünüm'],['ui/','Eski görünüm']]){let l=null;try{const t=await fetch(p).then(r=>r.ok?r.text():'');l=[...new Set([...t.matchAll(/href="([^"\/]+\.png)"/g)].map(m=>m[1]))]}catch(q){}
  if(!l||!l.length){h+=`<p class="gyok">${p} klasörünün listesi alınamadı, görseller gösterilemiyor. Galeriyi yerel sunucudan aç.</p>`;continue}
  const s=l.filter(f=>f.startsWith('i_')),c=l.filter(f=>!f.startsWith('i_')),z=(a,k)=>`<div class="gd ${k}">${a.map(f=>`<figure><img src="${p+f}" alt="" loading="lazy"><figcaption>${f.replace(/^i_|\.png$/g,'')}</figcaption></figure>`).join('')}</div>`;
  h+=(s.length?`<h3>${n}: ${s.length} simge</h3>${z(s,'')}`:'')+`<h3>${n}: ${c.length} çerçeve ve düğme</h3>${z(c,'buyuk')}`}if($('gdosya')==d)d.innerHTML=h};

/* ---------- çizim ---------- */
kok.innerHTML=`<div id="gsahne"><div id="gbilgi"></div><p id="ghata" role="alert" hidden></p><div id="ghiz"></div></div><aside id="gpanel"><header><h1>Galeri</h1><a class="gb" href="?${GEM?'gemini':''}">Oyuna dön</a></header><nav id="gtab" aria-label="Galeri bölümleri"></nav><div id="gic"></div></aside><button id="gdon" class="gb">Galeriye dön</button>`;
document.body.append(kok);document.body.classList.add('galeri');
const bilgi=()=>{const t=st.tab,s=st.sel[t];let n='',a='',x='';if(t=='yaratik'||t=='boss'){if(s=='*'){n=t=='boss'?'Bütün bosslar':'Bütün yaratıklar';a='Birine dokun, tek başına gör.'}else{const f=FOE[s];n=(t=='boss'?ad(s,st.tier):ad(s))+(st.el&&tacli(s)?' (taçlı)':'');a=nasil(s);x=[`Can ${f.hp}`,`Hız ${f.sp}`,`Hasar ${f.dmg}`,`Balık ${f.fish}`,nerede(s)].filter(Boolean).map(q=>`<i>${q}</i>`).join('')}}
 else if(t=='kedi'){n=s=='h'?'Ana kedi':KIT[s].n;a=s=='h'?'Ok tuşlarıyla da koşturabilirsin.':KITX[s].join(' ')}else if(t=='guc'){const q=GUC.find(q=>q.k==s);n=q.n;a=q.t}else if(t=='harita'){n=E.REG[s];a=Object.keys(st.hava).filter(k=>st.hava[k]).map(k=>E.MOD[k]).filter(Boolean).join(' ')||'Hava ve tuzakları aç kapat.'}
 $('gbilgi').innerHTML=`<h2>${n}</h2><p>${a}</p>${x?`<div>${x}</div>`:''}`};
const ciz=()=>{const ic=$('gic'),l=ic.querySelector('.gl'),kay=[ic.scrollTop,l?l.scrollLeft:0],ayni=ic.dataset.t==st.tab;document.body.classList.toggle('genis',!D3.includes(st.tab));
 $('gtab').innerHTML=TAB.map(([k,n,i])=>`<button data-tab="${k}" aria-pressed="${k==st.tab}" class="${k==st.tab?'on':''}">${ik(i)}${n}</button>`).join('');ic.innerHTML=govde();ic.dataset.t=st.tab;ic.scrollTop=ayni?kay[0]:0;const l2=ic.querySelector('.gl');if(l2&&ayni)l2.scrollLeft=kay[1];
 bilgi();$('ghiz').innerHTML=kucuk('dur',1,st.dur?'Oynat':'Durdur',st.dur)+(st.dur?kucuk('kare',1,'Kare ileri'):'')+[[.25,'¼'],[.5,'½'],[1,'1']].map(([v,n])=>kucuk('hiz',v,n+'×',st.hiz==v,`aria-label="${v} kat hız"`)).join('')+kucuk('kam',1,'Kamerayı sıfırla');
 if(st.tab=='arayuz')dosyalar();sirada=[...kok.querySelectorAll('[data-foe]')].map(q=>q.dataset.foe);if(sirada.length)setTimeout(fotoCek,60)};
kok.addEventListener('click',q=>{const b=q.target.closest('button');if(!b||b.disabled)return;const d=b.dataset;$('ghata').hidden=true;
 if(b.id=='gdon')return galeriye();
 if(d.tab){st.tab=d.tab;st.act=d.tab=='kedi'&&st.sel.kedi=='h'?'kos':'yuru';st.tier=st.el=0;st.faz=1;st.dur=false;temizle();if(D3.includes(st.tab))ac();ciz();$('gtab').querySelector('.on').scrollIntoView({block:'nearest',inline:'center'});return}
 if(d.sel!==undefined){const t=st.tab;st.sel[t]=t=='harita'?+d.sel:d.sel;if(t=='kedi'){const l=(d.sel=='h'?ACT.h:ACT.k).map(a=>a[0]);if(!l.includes(st.act))st.act=d.sel=='h'?'kos':'yuru'}if(t=='yaratik'||t=='boss'){st.el=0;st.tier=0;if(st.act=='yeralti')st.act='yuru'}st.dur=false;kam.z=1;ac();return ciz()}
 if(d.act){if(st.act==d.act&&uyku&&d.act=='mir')return mirla();return yap(d.act)}
 if(d.faz){st.faz=+d.faz;ac();return ciz()}if(d.tier){st.tier=+d.tier;ac();return ciz()}if(d.el){st.el=+d.el;ac();return ciz()}if(d.lv){st.lv=+d.lv;ac();return ciz()}if(d.savas){st.savas=!st.savas;ac();return ciz()}
 if(d.tekrar){ac();return}if(d.hava){st.hava[d.hava]=!st.hava[d.hava];ac();return ciz()}
 if(d.dur){st.dur=!st.dur;return ciz()}if(d.kare){adim(1/30);g.draw(1/30);return}if(d.hiz){st.hiz=+d.hiz;return ciz()}if(d.kam){kam.z=1;ac();return}
 if(d.ses){sfx[d.ses]();return}if(d.sus){$('ses').click();return ciz()}if(d.ek)return ekranAc(d.ek);
 if(d.kart){const o=b.querySelector('.ok');if(o)o.remove();else b.insertAdjacentHTML('beforeend',`<i class="ok">${GEM?gi('check'):'<svg viewBox="0 0 24 24"><path d="M5 13l5 5 9-11"/></svg>'}</i>`);b.classList.toggle('sec',!o)}});

/* kamera hareketi: sürükle döndür, iki parmak ya da tekerlek yakınlaştır */
{const s=$('gsahne'),P=new Map();let ara=0;const yak=k=>kam.z=Math.max(.45,Math.min(2.2,kam.z*k));
 s.addEventListener('pointerdown',q=>{if(q.target.closest('button'))return;P.set(q.pointerId,[q.clientX,q.clientY]);try{s.setPointerCapture(q.pointerId)}catch(_){}ara=0});
 s.addEventListener('pointermove',q=>{const p=P.get(q.pointerId);if(!p)return;const dx=q.clientX-p[0],dy=q.clientY-p[1];p[0]=q.clientX;p[1]=q.clientY;if(P.size==1){kam.y-=dx*.009;kam.p=Math.max(.04,Math.min(1.45,kam.p+dy*.006))}else{const [a,b]=[...P.values()],l=hyp(a[0]-b[0],a[1]-b[1]);if(ara)yak(ara/l);ara=l}});
 for(const n of ['pointerup','pointercancel'])s.addEventListener(n,q=>{P.delete(q.pointerId);ara=0});
 s.addEventListener('wheel',q=>{q.preventDefault();yak(Math.exp(q.deltaY*.0011))},{passive:false})}
addEventListener('keydown',q=>{if(q.code=='Escape'&&ekran){q.stopImmediatePropagation();galeriye()}},true);
window.__galeri={st,kam,adim,ac,ciz,yap,ekranAc,galeriye,get e0(){return e0},get sim(){return sim},EK:EK_,GUC,ACT,bosslar,kucukler};
ac();ciz();requestAnimationFrame(kare);
}
