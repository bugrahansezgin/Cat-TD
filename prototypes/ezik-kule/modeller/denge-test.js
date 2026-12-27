/* PROTOTYPE - NOT FOR PRODUCTION
   Denge ölçümü: oyunu çizmeden, bot ile hızlıca oynatır. Oyun açıkken konsoldan yüklenir, kayda hiçbir şey yazmaz.
   olc({bolum:[25,30],tekrar:4,kart:'kule'|'karisik',kedi:true|false,usta:true (kedi hiç bayılmaz),cilgin:true,yavru:[3,3,3,3,1,1],sk:'hep'|{}}) */
{
const g=window.__game;window.__stop=true;Storage.prototype.setItem=()=>{};g.save.mute=true;
let toh=1;const rnd0=()=>{toh=(toh+0x6D2B79F5)|0;let t=Math.imul(toh^toh>>>15,1|toh);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};Math.random=rnd0;
const KULE=['Çift yumak','Telaşlı kule','Seken yumak','Ağır yumak','Keskin göz','Yumak fırtınası'];
const HEP=Object.fromEntries(g.SK.flatMap(([,a])=>a.map(q=>[q.k,q.m])));
const git=(c,p)=>{const x=p.x-c.x,z=p.z-c.z,l=Math.hypot(x,z)||1;return[x/l,z/l,l]};
window.oynaBot=async(L,o={},tohum=1)=>{toh=tohum*7919+L*31;const {G,cat,inp}=g;g.save.sk={...(o.sk&&o.sk!='hep'?o.sk:HEP)};g.save.kl=o.yavru||[3,3,3,3,1,1];g.start(L);G.kurt=0;const kc=()=>{if(o.kedi===false||o.vurmaz)G.cd=0};kc();if(o.kule)G.td*=o.kule;
 const wk={};let t=0,n=0,kay=0,bay=0,az=1,t0=performance.now(),kat=0;
 while(t<420&&G.st!='end'){if(performance.now()-t0>40){await new Promise(r=>setTimeout(r,0));t0=performance.now()}
  if(G.st=='pick'){G.lock=0;const b=[...document.querySelectorAll('#cards button:not([disabled])')];if(!b.length)break;const ad=q=>g.PW[+q.dataset.i].n,k=(o.kart!='karisik'&&b.find(q=>KULE.includes(ad(q))))||b[Math.random()*b.length|0];g.choose(+k.dataset.i);kc();continue}
  if(G.st!='play'){if(G.st=='menu')break;g.show('play')}
  const c=cat.position;let v=null,e=null,d=99,B=null;for(const f of g.foes){if(f.d.B)B=f;if(f.hid)continue;const l=Math.hypot(f.m.position.x-c.x,f.m.position.z-c.z);if(l<d){d=l;e=f}}
  if(o.kedi===false)v=null;else if(g.box)v=git(c,g.box.held?{x:0,z:0}:g.box.m.position);else if(g.pow&&!B)v=git(c,g.pow.m.position);else if(e&&d>1.5+(e.d.r||.5)*.5)v=git(c,e.m.position);
  if(B&&B.k=='bicer'&&(B.st==1||B.st==2)&&o.kedi!==false){const p=B.m.position,x=c.x-p.x,z=c.z-p.z,y=x*B.vz-z*B.vx;if(Math.abs(y)<2.9&&x*B.vx+z*B.vz>-1){const s=y>=0?1:-1;v=[B.vz*s,-B.vx*s]}}
  if(o.kedi!==false&&o.cilgin&&g.foes.length>5)g.rage();
  inp.x=v?v[0]:0;inp.y=v?v[1]:0;if(o.usta)G.inv=1;const h=G.hp,dn=G.down>0;g.step(1/30);t+=1/30;if(G.hp<h){kay+=h-G.hp;wk[G.w]=(wk[G.w]||0)+h-G.hp}if(!dn&&G.down>0)bay++;az=Math.min(az,G.hp/G.max);kat=Math.max(kat,g.floors.length)}
 const ek=document.getElementById('end').innerText;return{kaz:/kurtuldu/i.test(ek)&&G.st=='end',sn:Math.round(t),kay:Math.round(kay),bay,az:Math.round(az*100),w:G.w+'/'+G.W,kat,wk,balik:Math.round(G.fish)}};
/* gerçekçi 25. bölüm oyuncusu: o ana dek kazanılan balıkla alınabilenler */
window.ORTA={claw:3,fur:3,twin:1,spin:1,nine:1,yarn:3,fast:3,pal:1,big:1,nest:3,purr:3,nose:1,hiss:1,steel:1,master:1,oak:1};window.ORTAY=[3,2,3,2,2,2];
/* 30. bölüme normal gelen oyuncu */
window.ORTA30={...ORTA,steel:2,master:2,oak:2};window.ORTA30Y=[3,3,3,3,2,2];
window.ozet=async(bolum,tekrar=16)=>{const f=x=>{const m=x.match(/^(\d+): (\d+)\/(\d+) .*can %(\d+).*kaybı ([^|]*)/);return m[1]+': %'+Math.round(m[2]/m[3]*100)+' can'+m[4]+' ['+m[5].trim()+']'},R={usta:[],orta:[],acemi:[]};for(const L of bolum){const g=L>27?{sk:ORTA30,yavru:ORTA30Y}:{sk:ORTA,yavru:ORTAY},a={bolum:[L],tekrar,cilgin:true};R.usta.push(f((await olc({...a,usta:true}))[0]));R.orta.push(f((await olc({...a,...g,usta:true,kart:'karisik'}))[0]));R.acemi.push(f((await olc({...a,kart:'karisik'}))[0]))}return R};
/* dört oyuncu tipi: usta (hiç bayılmaz), bot (acemi), orta güç, yalnız kuleye güvenen */
window.dort=async(bolum,ek={},tekrar=4)=>({usta:await olc({bolum,tekrar,usta:true,cilgin:true,...ek}),acemi:await olc({bolum,tekrar,cilgin:true,kart:'karisik',...ek}),orta:await olc({bolum,tekrar,usta:true,cilgin:true,kart:'karisik',sk:ORTA,yavru:ORTAY,...ek}),kuleyle:await olc({bolum,tekrar,usta:true,vurmaz:true,...ek})});
window.olc=async o=>{const R=[];for(const L of o.bolum){const a=[];for(let i=0;i<(o.tekrar||4);i++)a.push(await oynaBot(L,o,i+1));const ort=k=>Math.round(a.reduce((x,q)=>x+q[k],0)/a.length);R.push(`${L}: ${a.filter(q=>q.kaz).length}/${a.length} | ${ort('sn')}sn | en az can %${ort('az')} | kayıp ${ort('kay')} | bayılma ${(a.reduce((x,q)=>x+q.bay,0)/a.length).toFixed(1)} | kat ${ort('kat')} | balık ${ort('balik')} | dalga kaybı ${Object.keys(a[0].wk).length?[1,2,3,4,5,6,7].map(w=>Math.round(a.reduce((x,q)=>x+(q.wk[w]||0),0)/a.length)).join(' '):'-'} | ${a.map(q=>q.w).join(' ')}`)}return R};
}
