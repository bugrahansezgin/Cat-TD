/* PROTOTYPE - NOT FOR PRODUCTION
   Ezik Kule'nin üretilmiş sesleri: rüzgâr, hafif yağmur, çim biçici motoru, yağ ve çamur adımları, su fışkırması, boss girişleri.
   Kayıt dosyası yoktur, hepsi tarayıcının ses motorunda hesaplanır. DUZEY sesin yüksekliğidir, buradan kısılıp açılır. */
window.EK_SES=C=>{
const DUZEY={ruzgar:.10,yagmur:.03,motor:.062,yag:.13,camur:.12,sprey:.07,pis:.1,boss:.22,igne:.05,hikaye:.3},PI2=Math.PI*2;
let nb=null;const ac=()=>C.ac(),out=()=>C.out(),sus=()=>C.mute()||!ac();
/* 4 saniyelik beyaz gürültü, her ses bunu süzer */
const gur=()=>{const a=ac();if(nb&&nb.sampleRate==a.sampleRate)return nb;nb=a.createBuffer(1,a.sampleRate*4,a.sampleRate);const q=nb.getChannelData(0);for(let i=0;i<q.length;i++)q[i]=Math.random()*2-1;return nb};
const kaynak=(loop,rate=1)=>{const o=ac().createBufferSource();o.buffer=gur();o.loop=loop;o.playbackRate.value=rate;return o};
const suz=(t,f,q=1)=>{const b=ac().createBiquadFilter();b.type=t;b.frequency.value=f;b.Q.value=q;return b};
const kazanc=v=>{const g=ac().createGain();g.gain.value=v;return g};
const osc=(t,f)=>{const o=ac().createOscillator();o.type=t;o.frequency.value=f;return o};
const bagla=(...a)=>{for(let i=0;i<a.length-1;i++)a[i].connect(a[i+1]);return a[a.length-1]};

/* ---------- sürekli sesler: gerektiğinde kurulur, sonra yalnız düzeyi değişir ---------- */
const KUR={
 /* uğultu + ince ıslık; ikisi de yavaş yavaş yükselip alçalır */
 ruzgar(g){const a=suz('bandpass',420,.9),b=suz('bandpass',980,7),ga=kazanc(1.5),gb=kazanc(1.1),n=kaynak(true),l=osc('sine',.17),m=osc('sine',.41),lf=kazanc(190),mf=kazanc(230),lg=kazanc(.5);
  bagla(n,a,ga,g);bagla(n,b,gb,g);l.connect(lf).connect(a.frequency);m.connect(mf).connect(b.frequency);l.connect(lg).connect(ga.gain);for(const q of [n,l,m])q.start()},
 yagmur(g){const n=kaynak(true),h=suz('highpass',1500,.4),l=suz('lowpass',7000,.4);bagla(n,h,l,g);n.start()},
 /* iki zamanlı motor: alçak testere dişi, saniyede 31 patlama */
 motor(g){const o=osc('sawtooth',62),p=osc('square',31),l=suz("lowpass",620,1),v=kazanc(.55),pg=kazanc(.4),n=kaynak(true,.6),nl=suz('bandpass',260,.8),ng=kazanc(.5);bagla(o,l,v,g);bagla(p,pg,l);bagla(n,nl,ng,v);p.connect(kazanc(.35)).connect(v.gain);g.hiz=r=>{const t=ac().currentTime;o.frequency.setTargetAtTime(62*r,t,.12);p.frequency.setTargetAtTime(31*r,t,.12);l.frequency.setTargetAtTime(620*r,t,.12)};for(const q of [o,p,n])q.start()}};
const L={};
const dongu=(k,v,rate=1)=>{const on=v>0&&!sus();if(!L[k]){if(!on)return;const g=kazanc(0);g.connect(out());KUR[k](g);L[k]=g}const g=L[k],h=on?v*DUZEY[k]:0;if(g.h!=h){g.h=h;g.gain.setTargetAtTime(h,ac().currentTime,h?.35:.12)}if(on&&g.hiz&&g.r!=rate){g.r=rate;g.hiz(rate)}};
/* ist: {ruzgar, yagmur, motor} 0-1 arası istek; hiz: motorun devri */
const ortam=ist=>{for(const k in KUR)dongu(k,ist[k]||0,ist.hiz)};

/* ---------- kısa sesler ---------- */
/* zarf: hızlı açılır, d saniyede söner */
const zarf=(v,d,at=.008,t0=0)=>{const g=kazanc(0),t=ac().currentTime+t0;g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+at);g.gain.exponentialRampToValueAtTime(.0001,t+d);g.connect(out());return g};
const PER=[.82,1,1.2];let sonV=-1;const cesit=()=>{let i;do i=Math.random()*3|0;while(i==sonV);sonV=i;return PER[i]*(1+(Math.random()-.5)*.06)};
const son={};const sik=(k,s)=>{const t=ac().currentTime;if(t-(son[k]??-9)<s)return true;son[k]=t;return false};
const kay=(p,a,b,d,t0=0)=>{const t=ac().currentTime+t0;p.setValueAtTime(a,t);p.exponentialRampToValueAtTime(b,t+d)};
/* çamur: ıslak ezilme, sonra ayağın kurtulma şapırtısı */
const camur=(r=cesit())=>{if(sus()||sik('camur',.16))return;const t=ac().currentTime,n=kaynak(false,r),f=suz('lowpass',900*r,5);kay(f.frequency,1100*r,240*r,.16/r);bagla(n,f,zarf(DUZEY.camur*1.6,.2/r));n.start(t,Math.random()*3,.3);
 const o=osc('sine',150*r);kay(o.frequency,120*r,330*r,.09/r,.09);bagla(o,zarf(DUZEY.camur*.8,.12/r,.03,.08));o.start(t+.08);o.stop(t+.34)};
/* yağ: kaygan, kısa bir vıcık */
const yag=(r=cesit())=>{if(sus()||sik('yag',.2))return;const t=ac().currentTime,o=osc('sine',300*r),n=kaynak(false,r),f=suz('bandpass',1500*r,6);kay(o.frequency,260*r,720*r,.13/r);kay(f.frequency,900*r,2600*r,.15/r);bagla(o,zarf(DUZEY.yag*.55,.15/r,.02));bagla(n,f,zarf(DUZEY.yag*1.5,.18/r,.02));o.start(t);o.stop(t+.3);n.start(t,Math.random()*3,.3)};
/* su: kaydın üstüne eklenen damla; perde her seferinde değişir */
const damla=(r=cesit())=>{if(sus())return;const t=ac().currentTime;for(let i=0;i<3;i++){const o=osc('sine',500),a=i*.055;kay(o.frequency,(520+i*170)*r,(1150+i*210)*r,.05,a);bagla(o,zarf(DUZEY.sprey*.45,.07,.006,a));o.start(t+a);o.stop(t+a+.1)}};
/* deodorant: ince, uzun bir pısss */
const pis=(r=cesit())=>{if(sus()||sik('pis',.12))return;const t=ac().currentTime,n=kaynak(false,r),h=suz('highpass',3200*r,.6),f=suz('peaking',6200*r,1.2);f.gain.value=8;kay(h.frequency,4600*r,2600*r,.8);bagla(n,h,f,zarf(DUZEY.pis,.9,.03));n.start(t,Math.random()*2.5,1)};

/* ---------- hikaye ---------- */
/* gece çökerken: alçalan, uzun bir uğultu */
const gece=()=>{if(sus())return;const t=ac().currentTime;for(const [f,v] of [[110,.5],[164.8,.25]]){const o=osc('sine',f),g=zarf(v*DUZEY.hikaye,3.2,.9);kay(o.frequency,f,f*.6,3);bagla(o,g);o.start(t);o.stop(t+3.3)}};
/* bir şeyler devrilip kırılıyor: tok bir gümleme, gürültü patlaması, birkaç şıngırtı */
const kir=()=>{if(sus())return;const t=ac().currentTime,v=DUZEY.hikaye,o=osc('sine',130);kay(o.frequency,150,42,.28);bagla(o,zarf(v,.4,.004));o.start(t);o.stop(t+.45);
 const n=kaynak(false),f=suz('lowpass',3200,.7);kay(f.frequency,4200,300,.35);bagla(n,f,zarf(v*.9,.4,.004));n.start(t,Math.random()*3,.45);
 for(let i=0;i<4;i++){const a=.05+i*.06+Math.random()*.03,s=osc('triangle',1500+Math.random()*2200);bagla(s,zarf(v*.16,.12,.003,a));s.start(t+a);s.stop(t+a+.15)}};

/* ---------- boss girişleri ---------- */
const nota=(f,t0,d,v,tip='sawtooth',lp=900)=>{const t=ac().currentTime+t0;for(const k of [.995,1.005]){const o=osc(tip,f*k),l=suz('lowpass',lp,1);kay(l.frequency,lp*1.8,lp*.6,d,t0);bagla(o,l,zarf(v*DUZEY.boss,d,.04,t0));o.start(t);o.stop(t+d+.05)}};
const vur=(t0,v=1,f=92)=>{const t=ac().currentTime+t0,o=osc('sine',f);kay(o.frequency,f*1.6,f*.55,.3,t0);bagla(o,zarf(v*DUZEY.boss*1.6,.45,.005,t0));o.start(t);o.stop(t+.5);const n=kaynak(false),l=suz('lowpass',500,1);bagla(n,l,zarf(v*DUZEY.boss*.8,.12,.004,t0));n.start(t,1,.15)};
const GIRIS={
 /* boru: üç notalı, alçalan uyarı */
 boru(){[[196,0,.34],[196,.4,.2],[139,.64,1.1]].forEach(([f,a,d])=>{nota(f,a,d,.3);nota(f/2,a,d,.28,'square',500)});vur(.64,1);vur(1.02,.6)},
 /* davul: hızlanan vuruşlar, sonunda gong */
 davul(){[0,.36,.66,.9,1.08,1.22,1.34].forEach((a,i)=>vur(a,.55+i*.07,80+i*4));[110,163,277].forEach((f,i)=>nota(f,1.5,1.2,.26-i*.05,'triangle',1600))}};
/* bossun kendi sesi, girişin altında duyulur */
const kukre=k=>{const t=ac().currentTime,v=DUZEY.boss;
 if(k=='boss'||k=='blend'||k=='bicer'){const [a,b,d]={boss:[90,340,1.3],blend:[140,620,1.5],bicer:[38,96,1.6]}[k],o=osc('sawtooth',a),l=suz('lowpass',900,1);kay(o.frequency,a,b,d);const g=kazanc(1);if(k!='boss'){const w=osc('square',k=='blend'?27:19),q=kazanc(.6);w.connect(q).connect(g.gain);w.start(t);w.stop(t+d+.2)}bagla(o,l,g,zarf(v*.3,d+.15,.25));o.start(t);o.stop(t+d+.2)}
 else if(k=='kurut'){const n=kaynak(true),f=suz('bandpass',500,1.5);kay(f.frequency,300,1700,1);bagla(n,f,zarf(v*1.1,1.6,.6));n.start(t);n.stop(t+1.7)}
 else if(k=='tost'){for(const [f,a] of [[1320,0],[1760,.16]]){const o=osc('triangle',f);bagla(o,zarf(v*.4,.7,.004,a));o.start(t+a);o.stop(t+a+.75)}}
 else if(k=='fisk'){for(let i=0;i<9;i++){const a=i*.09,o=osc('sine',300);kay(o.frequency,240+(i*97)%260,700+(i*131)%400,.09,a);bagla(o,zarf(v*.35,.11,.01,a));o.start(t+a);o.stop(t+a+.15)}}
 else{const o=osc('sawtooth',70),l=suz('lowpass',420,3);kay(o.frequency,95,48,.9);bagla(o,l,zarf(v*.8,1,.08));o.start(t);o.stop(t+1.1)}};
return{gece,kir,ortam,camur,yag,damla,pis,cesit,kukre,GIRIS,DUZEY,L}};
