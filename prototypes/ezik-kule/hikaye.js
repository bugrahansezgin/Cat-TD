/* PROTOTYPE - NOT FOR PRODUCTION
   Ezik Kule'nin açılış hikayesi: 5 durağan çizgi roman karesi. Dokununca ilerler, "Atla" hepsini geçer.
   Kareler ui/hikaye/ klasöründe (Gemini ile çizildi), sesler oyunun kendi seslerinden gelir.
   EK_HIKAYE(ses, bitince): ses = {miyav(hız), mirilti(), cilgin(), muzik(oran), sx} */
(()=>{
/* ses(api, sonra, tut): sonra(ms, iş) kare değişince iptal edilen bir zamanlayıcıdır; tut(dur) sürekli sesi kare değişince susturur */
const KARE=[
 {yazi:'Sıcacık bir gündü. Duman ve altı yavrusu mışıl mışıl uyuyordu…',
  ses(a,sonra){a.muzik(.6);a.mirilti();sonra(2100,()=>a.mirilti())}},
 {yazi:'Derken etraf karardı. Duman tek gözünü araladı.',
  ses(a,sonra){a.muzik(.15);sonra(200,()=>a.sx&&a.sx.gece())}},
 {yazi:'Karanlıkta iki kırmızı göz belirdi…',sinif:'goz',
  ses(a,sonra,tut){a.muzik(0);sonra(500,()=>a.sx&&a.sx.supurge(3));sonra(2000,()=>a.sx&&tut(a.sx.em()))}},
 {yazi:'ÇAT! GÜM! Yavrular dört bir yana kaçıştı!',sinif:'sars',
  ses(a,sonra,tut){a.muzik(0);a.sx&&tut(a.sx.huzun());for(const t of [0,380,820])sonra(t,()=>a.sx&&a.sx.kir());[[160,1.35],[520,1.55],[900,1.25],[1300,1.45]].forEach(([t,h])=>sonra(t,()=>a.miyav(h)))}},
 {yazi:'“Yavrularıma kimse dokunamaz!”',dugme:'Savaş!',
  ses(a,sonra){a.muzik(1);a.cilgin();sonra(150,()=>a.sx&&a.sx.GIRIS.davul())}}];
/* 31. bölüm kazanılınca: uyanış. Hepsi rüyaymış (mı?) */
window.EK_SON=[
 {img:'ui/hikaye/6.jpg',yazi:'“Yavrularımdan uzak dur!”',ses(a,sonra){a.muzik(.5);a.cilgin()}},
 {img:'ui/hikaye/7.jpg',yazi:'“Geçti artık…”',ses(a,sonra){a.muzik(.3);a.mirilti();sonra(2100,()=>a.mirilti())}},
 {img:'ui/hikaye/8.jpg',yazi:'“…Rüya mıymış?”',ses(a,sonra){a.muzik(.8);sonra(600,()=>a.miyav(.8))}},
 {img:'ui/hikaye/9.jpg',yazi:'“Sen yine de uslu dur bakalım.”',ses(a,sonra){a.muzik(1);sonra(500,()=>a.miyav(1))}},
 {img:'ui/hikaye/10.jpg',sinif:'goz',yazi:'“…Yoksa?”',dugme:'Son',ses(a,sonra){a.muzik(0);sonra(700,()=>a.sx&&a.sx.supurge(3))}}];
const yol=i=>'ui/hikaye/'+(i+1)+'.jpg';

const stil=document.createElement('style');stil.textContent=`
#hk{position:fixed;inset:0;z-index:40;background:#000;overflow:hidden;touch-action:manipulation;cursor:pointer;-webkit-user-select:none;user-select:none}
#hk[hidden]{display:none}
#basla{position:fixed;inset:0;z-index:40;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;background:#123c3d}
#basla img{width:min(230px,56vw);border-radius:48px;box-shadow:0 10px 30px #0006}
#basla h2{margin:0;color:#fdefd6;font-size:44px;line-height:1}
#basla button{font-family:inherit;font-size:24px;font-weight:800;padding:16px 56px;border-radius:18px;border:3px solid #5a2a22;background:#ffc24d;color:#5a2a22;box-shadow:0 6px 0 #5a2a22;cursor:pointer}
#hk .resim{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;opacity:0;transition:opacity .6s}
#hk .resim.on{opacity:1;animation:hkYakin 9s ease-out forwards}
#hk .resim.on.goz{animation:hkGoz 9s ease-out forwards;transition-duration:1.4s}
#hk .resim.on.sars{animation:hkSars .14s linear 10,hkYakin 9s 1.4s ease-out forwards}
#hk p{position:absolute;left:12px;right:12px;bottom:calc(env(safe-area-inset-bottom) + 58px);max-width:460px;margin:0 auto;padding:12px 16px;border-radius:16px;border:3px solid #5a2a22;background:var(--cream,#fdefd6);color:var(--ink,#3a1c16);font-size:19px;font-weight:800;line-height:1.3;text-align:center}
#hk .alt{position:absolute;left:0;right:0;bottom:calc(env(safe-area-inset-bottom) + 14px);text-align:center;color:#fdefd6;font-size:14px;opacity:.75;pointer-events:none}
#hk button{position:absolute;font:800 17px/1 inherit;font-family:inherit;border-radius:14px;border:3px solid #5a2a22;background:var(--cream,#fdefd6);color:#5a2a22;cursor:pointer}
#hk .atla{top:calc(env(safe-area-inset-top) + 12px);right:12px;padding:10px 18px}
#hk .git{left:50%;transform:translateX(-50%);bottom:calc(env(safe-area-inset-bottom) + 8px);padding:12px 34px;font-size:20px;background:#ffc24d}
#hk .git[hidden]{display:none}
@keyframes hkYakin{from{transform:scale(1)}to{transform:scale(1.07)}}
@keyframes hkGoz{from{transform:scale(.9)}to{transform:scale(1.12)}}
@keyframes hkSars{0%,100%{transform:translate(0,0)}25%{transform:translate(-9px,5px)}75%{transform:translate(9px,-5px)}}
@media (prefers-reduced-motion:reduce){#hk .resim.on{animation:none}}`;
document.head.append(stil);

/* açılış ekranı: ilk dokunuş sesi açar, sonra hikaye başlar */
window.EK_BASLA=basla=>{
 const el=document.createElement('div');el.id='basla';
 el.innerHTML='<img src="ikon/ikon-512.png" alt=""><h2>Purrtress</h2><button>Başla</button>';
 el.querySelector('button').onclick=()=>{el.remove();basla()};
 document.body.append(el)};

let acik=false;
window.EK_HIKAYE=(ses,bitince,kareler=KARE)=>{
 if(acik)return;acik=true;
 const el=document.createElement('div');el.id='hk';el.setAttribute('role','dialog');el.setAttribute('aria-label','Hikaye');
 el.innerHTML=kareler.map((k,i)=>`<img class="resim ${k.sinif||''}" src="${k.img||yol(i)}" alt="">`).join('')+'<p aria-live="polite"></p><div class="alt">Devam etmek için dokun</div><button class="atla">Atla</button><button class="git" hidden></button>';
 document.body.append(el);
 const resim=el.querySelectorAll('.resim'),yazi=el.querySelector('p'),alt=el.querySelector('.alt'),git=el.querySelector('.git');
 let n=-1,zaman=[],surekli=[],son=0;
 const durdur=()=>{zaman.forEach(clearTimeout);zaman=[];surekli.forEach(d=>d&&d());surekli=[]};
 const tut=d=>surekli.push(d);
 const sonra=(ms,is)=>zaman.push(setTimeout(is,ms));
 const kapat=()=>{durdur();removeEventListener('keydown',tus,true);el.remove();acik=false;ses.muzik(1);bitince()};
 const goster=()=>{durdur();son=performance.now();const k=kareler[++n];
  resim.forEach((r,i)=>r.classList.toggle('on',i==n));yazi.textContent=k.yazi;
  git.hidden=!k.dugme;git.textContent=k.dugme||'';alt.hidden=!!k.dugme;if(k.dugme)git.focus();
  k.ses(ses,sonra,tut)};
 /* yanlışlıkla çift dokunuş kare atlatmasın */
 const ileri=()=>{if(performance.now()-son<600)return;n<kareler.length-1?goster():kapat()};
 const tus=e=>{e.preventDefault();e.stopImmediatePropagation();if(e.repeat)return;e.code=='Escape'?kapat():/^(Space|Enter|ArrowRight)$/.test(e.code)&&ileri()};
 addEventListener('keydown',tus,true);
 el.addEventListener('click',e=>e.target.closest('.atla')?kapat():ileri());
 document.activeElement&&document.activeElement.blur();
 goster()};
})();
