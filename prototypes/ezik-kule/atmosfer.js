/* PROTOTYPE - NOT FOR PRODUCTION
   Ezik Kule atmosferi: renk, ışık huzmesi, toz, esneme, kalp ve yıldız, yumuşak menü, ses düzeyleri.
   Oyunun geçerli değerleri aşağıdaki SEK listesindedir (2026-12-26 seçimi); index.html içindeki GFX renk, parlama ve bulanıklık sayılarının yerine geçer.
   ayar.html aynı listeden panel kurar ve açık oyunda değerleri window.__atmos.ayarla ile değiştirir. */
{
/* ---------- ayar listesi ----------
   grup: [anahtar, ad, açıklama, açık mı, ayarlar, dene düğmesi]
   ayar: [anahtar, ad, değer, en az, en çok, adım, grup kapalıyken] */
const SEK=[['Işık',[
  ['renk','Renk','',1,[['isi','Sıcak parlaklar',1,0,6,.1,0],['serin','Serin gölgeler',1.4,-4,4,.1,0],['doy','Doygunluk',1.1,0,2,.01,1],['kon','Kontrast',0.18,0,1,.01,0],['poz','Parlaklık',1.08,.5,1.6,.01,1],['vin','Kenar kararması',0.23,0,1,.01,0]]],
  ['golge','Gölgeleri yumuşat','Koyu yerleri sıcak bir tonla açar.',1,[['kal','Miktar',0.35,0,1,.01,0]]],
  ['parla','Parlama','',1,[['blm','Güç',0.34,0,2,.01,0],['esik','Ne kadar parlak yer parlasın',1.25,.4,2,.01,1.15]]],
  ['bul','Minyatür bulanıklığı','Oyun alanı net kalır, uzağı bulanıklaşır.',0,[['bm','Bulanıklık',9,0,24,.5,0],['ba','Net alan',9.5,1,20,.5,9.5],['bg','Geçiş yumuşaklığı',7,1,20,.5,7]]],
  ['isin','Işık huzmeleri','Sol üstten süzülen ışık.',1,[['hz','Güç',0.24,0,1.5,.01,0],['hh','Kıpırdama hızı',1.4,0,5,.1,1]]],
  ['lamba','Işıklar','1 değeri oyundaki güçtür.',1,[['gun','Güneş',1,0,2,.01,1],['aks','Akşam turuncusu',0,0,1,.01,0],['dol','Dolgu ışığı',1,0,4,.05,1],['ark','Arka ışık',1,0,6,.1,1]]],
  ['kenar','Kenar ışığı','Kedilerin ve yaratıkların çevresinde yumuşak çizgi.',0,[['kg','Güç',0.5,0,2,.01,0],['ki','İncelik',2.3,1,6,.1,3]]]]],
 ['Hareket',[
  ['toz','Toz zerreleri','',1,[['tzm','Miktar',0.17,0,1,.01,0],['tzb','Boy',1.2,.4,3,.1,1],['tzh','Hız',1,0,4,.1,1]]],
  ['ates','Ateş böcekleri','',0,[['atm','Miktar',0.5,0,1,.01,0],['atb','Boy',1,.4,3,.1,1],['ath','Hız',1,0,4,.1,1]]],
  ['yap','Düşen yapraklar','',0,[['ypm','Miktar',0.4,0,1,.01,0],['ypb','Boy',1,.4,3,.1,1],['yph','Hız',1,0,4,.1,1]]],
  ['yag','Hafif yağmur','',0,[['ygm','Miktar',0.5,0,1,.01,0],['ygb','Boy',1,.4,3,.1,1],['ygh','Hız',1,.2,3,.1,1]]],
  ['ruz','Rüzgâr','Yalnız bitkiler sallanır. En iyi Bahçe’de görünür.',0,[['rzg','Güç',0.5,0,2,.01,0],['rzh','Hız',1,.1,4,.1,1]]],
  ['halka','Su halkaları','Kedi koşarken ayağının altında, yağmur açıksa her yerde.',0,[['hlg','Belirginlik',0.5,0,1,.01,0],['hlb','Boy',1,.4,3,.1,1]]]]],
 ['Dokunuş',[
  ['esne','Esneyip toparlanma','Vurulan yaratık, balık toplayan kedi ve yeni kule katı.',1,[['esg','Güç',0.5,0,1.5,.01,0],['esh','Hız',1,.3,3,.1,1]],'esne'],
  ['kalp','Kalp, yıldız ve puf','Yavru gelince kalp, balık alınca yıldız, düşman gidince puf.',1,[['klm','Miktar',0.2,0,1,.01,0],['klb','Boy',1,.4,2.5,.1,1]],'kalp'],
  ['parca','Oyundaki parçacıklar','Küçük renkli küpler.',1,[['prb','Boy',1,0,3,.1,1]],'parca'],
  ['menu','Yumuşak menüler','Pencereler süzülerek açılır, düğmeler basınca küçülür.',1,[['mns','Açılma süresi (sn)',0.3,.05,1.2,.05,0],['mnb','Basınca küçülme',0.04,0,.25,.01,0]]]]],
 ['Ses',[
  ['duz','Müzik ve efektler','',1,[['mzk','Müzik',0.5,0,3,.05,1],['mzt','Müzik temposu',0.98,.7,1.2,.01,1],['efk','Efektler',1,0,3,.05,1]]],
  ['bog','Menüde boğuk müzik','Oyun dururken ve kart seçerken.',1,[['bgm','Boğukluk',0.89,0,1,.01,0]],'bog'],
  ['ort','Ortam sesi','Kodla üretilir.',0,[['osm','Odun çıtırtısı',0.5,0,1,.01,0],['osy','Yağmur',0,0,1,.01,0],['osk','Kuşlar',0,0,1,.01,0],['osc','Cırcır böcekleri',0,0,1,.01,0]]],
  ['adim','Adım sesi','',1,[['adg','Güç',0.6,0,1,.01,0],['adt','Tizlik',0.09,0,1,.01,.4]]]]]];
const GR=SEK.flatMap(s=>s[1]),ILK={ac:{},v:{}};
for(const g of GR){ILK.ac[g[0]]=!!g[3];for(const p of g[4])ILK.v[p[0]]=p[2]}
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
window.ATMOS={SEK,GR,ILK};
if(window.__game){
let A=ILK,B=null;const sakin=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* V: geçerli değerler, kapalı gruplar etkisiz değeri alır */
const V={},coz=()=>{for(const g of GR)for(const p of g[4])V[p[0]]=A.ac[g[0]]?A.v[p[0]]:p[6]};
const eksik=new Set(),degis=(s,a,b)=>{if(!s.includes(a)){eksik.add(a);return s}return s.replace(a,()=>b)};
const bagla=()=>{const w=window,g=w.__game,T=w.THREE,{S,cam,ren,G}=g,U={uT:{value:0},uRz:{value:0},uRh:{value:1},uK:{value:0},uKi:{value:3},uL:{value:0},uH:{value:0},uHt:{value:0}};
 const b={w,g,T,U,end:null,pick:null,t:0,son:performance.now(),dt:0,ani:new Map(),fl:new WeakMap(),gfx:{...g.GFX},au:null,fps:60};
 b.sun=S.children.find(o=>o.isDirectionalLight&&o.castShadow);b.rim=S.children.find(o=>o.isDirectionalLight&&!o.castShadow);b.hemi=S.children.find(o=>o.isHemisphereLight);
 b.pm=S.children.find(o=>o.isInstancedMesh&&o.instanceMatrix.count==140);b.pmk=1;

 /* malzemeler: bitkilere rüzgâr, zemin dışındakilere kenar ışığı */
 const gorulen=new WeakSet();
 b.tara=()=>S.traverse(o=>{if(!o.isMesh||o.userData.ayar)return;const e=o.geometry;
  if(e.userData.k=='room'&&!e.attributes.aAy&&e.attributes.position){const P=e.attributes.position,C=e.attributes.color,q=new w.Float32Array(P.count*2);
   for(let i=0;i<P.count;i++){q[i*2+1]=1;if(C){const r=C.getX(i),y=C.getY(i),m=C.getZ(i);if(y>r*1.2&&y>m*1.6)q[i*2]=clamp(P.getY(i)-.3,0,3)}}e.setAttribute('aAy',new T.BufferAttribute(q,2))}
  for(const m of [].concat(o.material)){if(!m.isMeshStandardMaterial||gorulen.has(m))continue;gorulen.add(m);const eski=m.onBeforeCompile,ek=m.customProgramCacheKey();
   m.onBeforeCompile=function(s,r){eski.call(this,s,r);Object.assign(s.uniforms,U);
    s.vertexShader=degis(degis(s.vertexShader,'#include <common>','#include <common>\nattribute vec2 aAy;varying float vAy;uniform float uT,uRz,uRh;'),'#include <begin_vertex>','#include <begin_vertex>\nvAy=1.-aAy.y;{vec4 ay=modelMatrix*vec4(position,1.);float s1=sin(uT*uRh*1.3+ay.x*.45+ay.z*.35);transformed.x+=aAy.x*uRz*.13*(s1+.35*sin(uT*uRh*3.1+ay.z*1.7));transformed.z+=aAy.x*uRz*.06*sin(uT*uRh*1.7+ay.x);}');
    s.fragmentShader=degis(degis(s.fragmentShader,'#include <common>','#include <common>\nvarying float vAy;uniform float uK,uKi;'),'#include <opaque_fragment>','outgoingLight+=vec3(1.,.8,.52)*uK*vAy*pow(1.-clamp(dot(normalize(vViewPosition),normal),0.,1.),uKi);\n#include <opaque_fragment>')};
   m.customProgramCacheKey=()=>ek+'ayar';m.needsUpdate=true}});

 /* son görüntü geçişi: gölge açma ve huzme */
 const sonGecis=m=>{b.end=m;Object.assign(m.uniforms,U);let f=m.fragmentShader;
  f=degis(f,'c*=ex;','if(uH>0.){vec2 hp=v-vec2(-.15,1.25);float an=atan(hp.x,-hp.y),hs=(.5+.5*sin(an*22.+uHt*.12))*(.6+.4*sin(an*41.-uHt*.2));c+=vec3(1.,.76,.42)*smoothstep(.3,1.,hs)*smoothstep(1.75,.25,length(hp))*uH*.6;}c*=ex;');
  f=degis(f,'vec2 q=v-.5;','c+=uL*vec3(.34,.24,.17)*(1.-c)*(1.-c)*(1.-c);vec2 q=v-.5;');
  m.fragmentShader='uniform float uL,uH,uHt;'+f;m.needsUpdate=true;uygula()};

 /* havadaki zerreler: konumları ekran kartında hesaplanır */
 const zer=(n,mod,topla)=>{const e=new T.BufferGeometry(),r=new w.Float32Array(n*4).map(()=>Math.random());e.setAttribute('position',new T.BufferAttribute(new w.Float32Array(n*3),3));e.setAttribute('r',new T.BufferAttribute(r,4));
  const m=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:topla?T.AdditiveBlending:T.NormalBlending,uniforms:{t:{value:0},sz:{value:1},px:{value:500}},
   vertexShader:`attribute vec4 r;uniform float t,sz,px;varying vec4 vr;varying float va;void main(){vr=r;va=1.;vec3 p=vec3((r.x-.5)*28.,0.,(r.z-.5)*26.);float s=1.;
   ${['p.y=fract(r.y+t*.012*(.4+r.w))*8.;p.x+=sin(t*.22+r.w*40.)*1.4;p.z+=cos(t*.17+r.x*40.)*1.2;s=.09+.1*r.w;va=.25+.45*(.5+.5*sin(t*.6+r.w*60.));',
     'p.y=.7+r.y*3.2+sin(t*.7+r.w*30.)*.5;p.x+=sin(t*.33+r.w*50.)*2.2;p.z+=cos(t*.27+r.y*50.)*2.;s=.5;va=pow(.5+.5*sin(t*(1.+r.w)+r.x*40.),3.);',
     'float f=fract(r.y-t*.055*(.7+.6*r.w));p.y=f*10.;p.x=(fract(r.x+t*.02)-.5)*30.+sin(t*1.1+r.w*30.)*.9;s=.42+.22*r.w;va=smoothstep(0.,.06,f)*smoothstep(1.,.9,f);',
     'p.y=fract(r.y-t*1.3*(.85+.3*r.w))*13.;s=.95;va=.5;'][mod]}
   vec4 mv=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*mv;gl_PointSize=s*sz*px/-mv.z;vr.z=r.w*40.+t*(1.+r.x);}`,
   fragmentShader:`varying vec4 vr;varying float va;void main(){vec2 d=gl_PointCoord-.5;float a;vec3 c;
   ${['a=smoothstep(.5,.1,length(d));c=vec3(1.,.86,.6);','float l=length(d);a=smoothstep(.5,0.,l);a=a*a*.6+smoothstep(.13,.05,l);c=vec3(1.7,1.25,.28);',
     'float k=cos(vr.z),n=sin(vr.z);d=mat2(k,-n,n,k)*d;d.y*=1.3+.9*abs(sin(vr.z*.7));float w=.24*(1.-pow(abs(d.x)/.46,2.));if(abs(d.x)>.46||abs(d.y)>w)discard;a=1.;c=vr.w<.35?vec3(.75,.2,.04):vr.w<.7?vec3(.85,.42,.05):vec3(.35,.4,.07);c*=abs(d.y)<.015?.65:1.;',
     'a=smoothstep(.022,.0,abs(d.x))*smoothstep(.5,.1,abs(d.y));c=vec3(.75,.88,1.);'][mod]}
   gl_FragColor=vec4(c,a*va);}`});
  const p=new T.Points(e,m);p.frustumCulled=false;p.userData.ayar=1;p.renderOrder=5;p.n=n;p.saat=0;return p};
 b.zer={tz:zer(420,0,true),at:zer(70,1,true),yp:zer(110,2,false),yg:zer(900,3,false)};

 /* su halkaları */
 const halkaG=new T.RingGeometry(.86,1,40);b.halka=Array.from({length:26},()=>{const m=new T.Mesh(halkaG,new T.MeshBasicMaterial({color:0xe6f6ff,transparent:true,opacity:0,depthWrite:false}));m.rotation.x=-Math.PI/2;m.visible=false;m.userData.ayar=1;m.o=1;return m});b.hi=0;b.ht=0;b.yt=0;
 b.halkaAc=(x,z,k)=>{const m=b.halka[b.hi++%26];m.position.set(x,.215,z);m.o=0;m.k=k;m.visible=true};

 /* kalp, yıldız, puf */
 const res=ciz=>{const c=w.document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d');x.translate(32,32);ciz(x);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t},yol=(x,d,f)=>{const p=new w.Path2D(d);x.fillStyle=f;x.strokeStyle='#fffeea';x.lineWidth=5;x.lineJoin='round';x.stroke(p);x.fill(p)};
 const R={kalp:res(x=>yol(x,'M0 22C-30 2-24-22-10-20-4-20 0-14 0-10 0-14 4-20 10-20 24-22 30 2 0 22Z','#f95f66')),yildiz:res(x=>{let d='';for(let i=0;i<10;i++){const a=i*Math.PI/5-Math.PI/2,r=i%2?11:25;d+=(i?'L':'M')+Math.cos(a)*r+' '+Math.sin(a)*r}yol(x,d+'Z','#ffc24d')}),
  puf:res(x=>{const q=x.createRadialGradient(0,0,2,0,0,30);q.addColorStop(0,'rgba(255,246,228,.95)');q.addColorStop(.6,'rgba(255,240,215,.6)');q.addColorStop(1,'rgba(255,240,215,0)');x.fillStyle=q;x.fillRect(-32,-32,64,64)})};
 b.sus=Array.from({length:70},()=>{const q=new T.Sprite(new T.SpriteMaterial({map:R.kalp,transparent:true,depthWrite:false}));q.visible=false;q.userData.ayar=1;q.renderOrder=6;q.o=1;return q});b.si=0;
 b.sac=(tur,x,y,z,n)=>{n=Math.round(n*V.klm*2);for(let i=0;i<n;i++){const q=b.sus[b.si++%70],a=Math.random()*6.28,h=tur=='puf'?1.6:1;q.material.map=R[tur];q.position.set(x,y,z);q.vx=Math.cos(a)*h;q.vz=Math.sin(a)*h;q.vy=tur=='puf'?.5:1.6+Math.random()*1.3;q.o=0;q.sr=tur=='puf'?.7:1.2;q.k=(tur=='puf'?.9:.55)*(.8+Math.random()*.4);q.don=(Math.random()-.5)*.6;q.visible=true}};
 b.ekler=[...Object.values(b.zer),...b.halka,...b.sus];
 b.esnet=o=>{if(!sakin)b.ani.set(o,0)};

 /* arayüz geçişleri */
 b.css=w.document.createElement('style');w.document.head.append(b.css);

 /* ---------- her karede ---------- */
 const cizGercek=ren.render,ZX=new T.Vector2(),aksam=new T.Color(0xff8a3c),yedek={};let eskiBalik=G.fish||0,eskiKat=g.floors.length,once=new Map(),kx=0,kz=0,ks=0;
 const olay=dt=>{const c=g.cat.position,oyna=G.st=='play';
  if(oyna&&G.fish>eskiBalik){b.esnet(g.cat);b.sac('yildiz',c.x,1.8,c.z,3)}eskiBalik=G.fish||0;
  if(g.floors.length>eskiKat&&oyna&&G.t>.5){const f=g.floors[g.floors.length-1];b.esnet(f);const p=f.getWorldPosition(new T.Vector3());b.sac('kalp',p.x,p.y+1.2,p.z,9)}eskiKat=g.floors.length;
  const simdi=new Map();for(const e of g.foes){simdi.set(e,[e.m.position.x,e.m.position.y,e.m.position.z]);if(e.fl>0&&!(b.fl.get(e)>0)&&V.esg)b.esnet(e.m);b.fl.set(e,e.fl)}
  if(oyna&&once.size-simdi.size<9)for(const [e,p] of once)if(!simdi.has(e))b.sac('puf',p[0],p[1]+.7,p[2],4);once=simdi;
  const hiz=Math.hypot(c.x-kx,c.z-kz)/Math.max(dt,.004);kx=c.x;kz=c.z;const kos=oyna&&hiz>1.5&&hiz<30;
  if(kos&&V.hlg&&(b.ht-=dt)<=0){b.ht=.24;b.halkaAc(c.x,c.z,1)}
  if(V.ygm&&V.hlg&&(b.yt-=dt)<=0){b.yt=.06/Math.max(.1,V.ygm);b.halkaAc((Math.random()-.5)*24,(Math.random()-.5)*20,.4)}
  if(kos&&(ks-=dt)<=0){ks=.27;b.au&&b.au.adim()}
  if(b.olmez&&oyna&&G.max)G.hp=G.max};
 const kare=()=>{const n=performance.now(),dt=Math.min(.05,(n-b.son)/1000);b.fps+=(1000/Math.max(1,n-b.son)-b.fps)*.05;b.son=n;b.dt=dt;b.t+=dt;U.uT.value=b.t;U.uHt.value+=dt*V.hh;olay(dt);
  for(const o of b.ekler)if(o.parent!==S)S.add(o);
  ren.getDrawingBufferSize(ZX);const px=ZX.y/(2*Math.tan(cam.fov*Math.PI/360));
  for(const [k,p] of Object.entries(b.zer)){const m=V[k+'m'];p.visible=m>0;p.geometry.setDrawRange(0,Math.ceil(p.n*m));p.saat+=dt*V[k+'h'];p.material.uniforms.t.value=p.saat;p.material.uniforms.sz.value=V[k+'b'];p.material.uniforms.px.value=px}
  for(const m of b.halka)if(m.visible){m.o+=dt/.95;m.visible=m.o<1;m.scale.setScalar((.25+m.o*1.35)*V.hlb*m.k);m.material.opacity=V.hlg*(1-m.o)}
  for(const q of b.sus)if(q.visible){q.o+=dt/q.sr;q.visible=q.o<1;q.vy-=dt*1.4;q.position.x+=q.vx*dt;q.position.y+=q.vy*dt;q.position.z+=q.vz*dt;const s=q.k*V.klb*Math.min(1,q.o*7);q.scale.set(s,s,1);q.material.rotation=q.don*Math.sin(q.o*9);q.material.opacity=1-clamp((q.o-.6)/.4,0,1)}};
 let tar=0,sonKare=-1;
 ren.render=function(s,c){
  if(s!==S||c!==cam){const m=s.children.length==1&&s.children[0].material,u=m&&m.uniforms;if(u&&u.sat&&u.vig&&m!==b.end)sonGecis(m);if(u&&u.th&&m!==b.pick){b.pick=m;uygula()}return cizGercek.call(this,s,c)}
  const n=performance.now();if((V.kg||V.rzg)&&n>tar){tar=n+400;b.tara()}if(n-sonKare>2){sonKare=n;kare()}
  /* ışık ve esneme yalnız bu çizim için değişir, sonra oyunun kendi değerine döner */
  yedek.s=b.sun.intensity;yedek.r=b.rim.intensity;yedek.h=b.hemi.intensity;yedek.c=b.sun.color.getHex();b.sun.intensity*=V.gun;b.rim.intensity*=V.ark;b.hemi.intensity*=V.dol;if(V.aks)b.sun.color.lerp(aksam,V.aks);
  const geri=[];for(const [o,t] of b.ani){const y=t+b.dt*V.esh;if(y>1.1||!V.esg){b.ani.delete(o);continue}b.ani.set(o,y);const a=V.esg*.42*Math.exp(-4.5*y)*Math.cos(y*15);geri.push([o,o.scale.clone()]);o.scale.set(o.scale.x*(1+a*.6),o.scale.y*(1-a),o.scale.z*(1+a*.6))}
  try{return cizGercek.call(this,s,c)}finally{b.sun.intensity=yedek.s;b.rim.intensity=yedek.r;b.hemi.intensity=yedek.h;b.sun.color.setHex(yedek.c);for(const [o,k] of geri)o.scale.copy(k)}};
 sesBagla(b);return b};

/* ---------- ses: müzik ve efekt ayrı yola alınır, ortam sesi kodla üretilir ---------- */
const sesBagla=b=>{const w=b.w,g=b.g;if(g.ac){b.sesGec=true;return}const AC=w.AudioContext||w.webkitAudioContext;if(!AC)return;
 w.AudioContext=function(){const a=new AC(),kaz=a.createGain.bind(a),kay=a.createBufferSource.bind(a),au={a,kaynaklar:[]},ef=kaz(),mz=kaz(),or=kaz(),fl=a.createBiquadFilter();let ilk=true;
  fl.type='lowpass';fl.frequency.value=20000;fl.connect(mz);
  a.createGain=()=>{const n=kaz();if(ilk){ilk=false;const c=n.connect.bind(n);n.connect=h=>{c(ef);mz.connect(h);or.connect(h);return ef.connect(h)}}return n};
  a.createBufferSource=()=>{const n=kay(),c=n.connect.bind(n);n.connect=d=>{if(n.loop&&n.loopEnd>0){/* yalnız müzik: oyunun öbür döngüleri loopEnd kullanmaz */au.kaynaklar.push(n);const dc=d.connect.bind(d);d.connect=()=>dc(fl)}return c(d)};return n};
  const sr=a.sampleRate,tam=(sn,f)=>{const q=a.createBuffer(1,sr*sn,sr);f(q.getChannelData(0));return q},dongu=(q,...ara)=>{const n=kay(),k=kaz();k.gain.value=0;n.buffer=q;n.loop=true;let s=n;for(const [t,f] of ara){const z=a.createBiquadFilter();z.type=t;z.frequency.value=f;s=s.connect(z)}s.connect(k);k.connect(or);n.start();return k};
  const cik=(d,at,f0,f1,sn,v)=>{let p=0;const N=sr*sn|0,s=at*sr|0;for(let i=0;i<N&&s+i<d.length;i++){const u=i/N;p+=2*Math.PI*(f0+(f1-f0)*u)/sr;d[s+i]+=Math.sin(p)*Math.sin(Math.PI*u)*v}};
  const gur=tam(3,d=>{for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1});
  const kurOrt=()=>au.ort={osm:dongu(tam(9,d=>{let y=0;for(let i=0;i<d.length;i++){y+=(Math.random()*2-1-y)*.02;d[i]=y*.5}for(let k=0;k<75;k++){const s=Math.random()*(d.length-3000)|0,v=.1+Math.random()**3*.8,n=60+Math.random()*500;for(let i=0;i<n*5;i++)d[s+i]+=(Math.random()*2-1)*v*Math.exp(-i/n)}}),['lowpass',5200]),
   osy:dongu(gur,['highpass',500],['lowpass',4200]),
   osk:dongu(tam(11,d=>{for(const t of [.6,3.9,4.6,8.1]){const f=2300+Math.random()*1400;for(let i=0;i<4;i++)cik(d,t+i*.16,f+i*90,f*(i%2?.8:1.25),.12,.35)}})),
   osc:dongu(tam(4,d=>{for(const t of [.2,1.3,2.5])for(let i=0;i<9;i++)cik(d,t+i*.055,4300,4250,.035,.3)}))};
  au.adim=()=>{if(!V.adg)return;const n=kay(),k=kaz(),z=a.createBiquadFilter(),t=a.currentTime;n.buffer=gur;z.type='bandpass';z.Q.value=.8;z.frequency.value=(250+V.adt*2200)*(.85+Math.random()*.3);k.gain.setValueAtTime(V.adg*.22,t);k.gain.exponentialRampToValueAtTime(.0008,t+.09);n.connect(z).connect(k).connect(or);n.start(t,Math.random()*2,.1)};
  au.dene=0;
  au.ayarla=()=>{const t=a.currentTime,m=g.save&&g.save.mute?0:1,s=(p,v,h=.08)=>p.setTargetAtTime(v,t,h),dur=/^(pause|pick|end)$/.test(g.G.st)||performance.now()<au.dene;s(mz.gain,m*V.mzk);s(ef.gain,V.efk);s(or.gain,m);for(const k of au.kaynaklar)s(k.playbackRate,V.mzt);s(fl.frequency,V.bgm&&dur?5000*Math.pow(.05,V.bgm):20000,.18);const G={osm:.5,osy:.09,osk:.16,osc:.12};if(!au.ort&&(V.osm||V.osy||V.osk||V.osc))kurOrt();if(au.ort)for(const k in au.ort)s(au.ort[k].gain,V[k]*G[k],.2)};
  b.au=au;au.ayarla();return a}};

/* ---------- değerleri oyuna yaz ---------- */
const uygula=()=>{coz();if(!B)return;const {U,g,gfx}=B;U.uRz.value=V.rzg;U.uRh.value=V.rzh;U.uK.value=V.kg;U.uKi.value=7-V.ki;U.uKi.value=V.ki;U.uL.value=V.kal;U.uH.value=V.hz;
 g.GFX.dofR=V.bm;g.GFX.dofRange=V.ba;g.GFX.dofFall=V.bg;
 if(B.end){const u=B.end.uniforms,k=(a,s)=>a.map(c=>1+(c-1)*s);u.sat.value=V.doy;u.con.value=V.kon;u.vig.value=V.vin;u.ex.value=V.poz;u.bl.value=V.blm;u.warm.value.set(...k(gfx.warm,V.isi));u.cool.value.set(...k(gfx.cool,V.serin))}
 if(B.pick)B.pick.uniforms.th.value=V.esik;
 if(B.pm){const y=Math.max(.001,V.prb);if(y!=B.pmk){B.pm.geometry.scale(y/B.pmk,y/B.pmk,y/B.pmk);B.pmk=y}}
 B.css.textContent=V.mns?`@keyframes ayAc{from{opacity:0;transform:translateY(18px) scale(.97)}}#pick:not([hidden]),#paused:not([hidden]),#end:not([hidden]),#lvl:not([hidden]),#meet:not([hidden]){animation:ayAc ${V.mns}s cubic-bezier(.22,1,.36,1)!important}
 button{transition:transform ${(V.mns*.6).toFixed(2)}s cubic-bezier(.34,1.56,.64,1),filter .15s!important}button:enabled:active{transform:scale(${1-V.mnb})!important}@media(prefers-reduced-motion:reduce){#pick,#paused,#end,#lvl,#meet{animation:none!important}}`:'';
 if(B.au)B.au.ayarla()};
coz();B=bagla();B.V=V;B.eksik=eksik;B.ayarla=a=>{A=a;uygula()};uygula();
setInterval(()=>{if(B.au)B.au.ayarla()},150);
window.__atmos=B;
}
}
