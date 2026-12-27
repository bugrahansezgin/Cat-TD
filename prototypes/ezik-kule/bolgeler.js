/* PROTOTYPE - NOT FOR PRODUCTION
   Ezik Kule, 6-30. bölümler: her 5 bölümde değişen haritalar (Salon, Banyo, Mutfak, Çalışma odası, Garaj, Bahçe) ve yaratıklar, yeni bosslar, dalga türleri.
   Üstteki EK nesnesi yalnız sayı ve yazıdır: denge ve metin buradan değişir. Alttaki EK_KUR modelleri, haritaları ve davranışları kurar. */
window.EK={
 /* bölge adları. BOY: her haritada kaç bölüm var. RIK: sekmedeki simgenin adı (ui/gemini/i_*.png), boşsa odadaki bir eşyanın 3B resmi */
 REG:['Salon','Banyo','Mutfak','Çalışma odası','Garaj','Bahçe'],BOY:5,RIK:['sofa','','stove','','','daisy'],
 /* zemindeki tuzakların odaya göre görünüşü: [renk, saydamlık, uyarı yazısı, simgenin renk kayması]. Yazmayan odada eski hâli */
 YER:{3:{yag:[0x2f4a9e,.86,'Dökülen mürekkepte kayarsın.','hue-rotate(185deg) saturate(1.2)'],ocak:[0,0,'Kızgın ısıtıcı herkesi yakar, düşmanı üstüne çek.','']},
  4:{yag:[0x2b2830,.86,'Motor yağında kayarsın.','saturate(.25) brightness(.6)'],camur:[0x8f918f,.96,'Islak çimento herkesi yavaşlatır.','saturate(0) brightness(1.35)'],ruzgar:[0,0,'Aralık kapıdan giren rüzgâr seni sürükler.','']}},
 /* ad, dalga sayısı, boss, üçüncü yıldız koşulu, süre hedefi (sn), dalga türleri (harf başına bir dalga), ek özellikler
    türler: n normal, s sürü, a ağır, u uzaktan, i iki yön, k koşu
    ekler: gece, yag (yağ birikintisi), ocak (kızgın ocak), camur, ruzgar, yagmur */
 LV:[
  ['Mutfak eşiği',5,[],'nest',130,'nsnks',{}],
  ['Buzdolabı önü',6,['bcuc'],'kit',140,'nusnkn',{yag:4}],
  ['Lavabo altı',6,['bag'],'cat',155,'nisnin',{}],
  ['Çöp kovası',6,['bcuc','bcuc'],'nest',140,'nsaksn',{yag:5}],
  ['Blender tezgâhı',5,['blend'],'kit',120,'nsinn',{}],
  ['Çalışma masası',6,[],'cat',155,'nansks',{ocak:3}],
  ['Isıtıcı önü',6,['boss'],'nest',145,'nuasin',{ocak:4}],
  ['Mürekkep lekesi',6,['bag','bcuc'],'kit',160,'inkain',{yag:3}],
  ['Gece atıştırması',7,['boss','bcuc'],'cat',160,'nskaisn',{gece:1}],
  ['Kahvaltı savaşı',6,['tost'],'nest',145,'nasikn',{ocak:3}],
  ['Garaj kapısı',5,[],'kit',135,'nsnis',{}],
  ['Aralık kapı',6,['bag'],'cat',155,'nusnkn',{ruzgar:1}],
  ['Islak çimento',6,['bcuc'],'nest',175,'nasnin',{camur:5}],
  ['Takım dolabı',7,['bcuc','bag'],'kit',205,'inskain',{}],
  ['Hortum düğümü',5,['fisk'],'cat',155,'nsaun',{camur:3}],
  ['Köstebek tarlası',6,[],'nest',160,'nansks',{}],
  ['Rüzgârlı tepe',6,['bag','bcuc'],'kit',160,'nksain',{ruzgar:1}],
  ['Fırtına',7,['bcuc','bcuc'],'cat',190,'nsuakin',{yagmur:1,ruzgar:1,camur:3}],
  ['Ay ışığı',7,['bag','bag'],'nest',170,'nksiasn',{gece:1}],
  ['Son savunma',7,['bicer'],'kit',180,'nsaikun',{camur:3}],
  /* 31: hikayenin finali. Bahçeden eve, salona dönülür (regOf) */
  ['Eve dönüş',7,['boss'],'nest',180,'nsaikun',{gece:1}]],
 /* eski 6-10. bölümlere eklenenler */
 EDIT:{6:{d:'nsnknn'},7:{d:'nisnkn'},8:{d:'nusann'},9:{d:'nskain',m:{ruzgar:0}},10:{b:['kurut'],d:'nsaikun',m:{gece:1}}},
 /* düşman kalabalığı ve çıkış aralığı: 11. bölümden sonrası */
 size:[1.3,1.25,1.25,1.2,1,1.2,1.15,1.15,1.1,1,1.15,1.1,1.1,1.05,.95,1.1,1.05,.8,.95,.9],gap:1.6,
 FOE:{ /* once: yuvaya çarpınca biter. hold: yuvanın dibinde durup vurur. fly: çamura ve ocağa basmaz */
  balon:{hp:10,sp:1.6,dmg:5,r:.6,fish:1,once:1,fly:1},
  domates:{hp:20,sp:1.75,dmg:7,r:.62,fish:2,once:1},
  ceri:{hp:7,sp:2.9,dmg:3,r:.38,fish:1,once:1},
  tencere:{hp:34,sp:1.25,dmg:7,r:.75,fish:3,hold:1},
  ari:{hp:11,sp:3.2,dmg:4,r:.45,fish:1,once:1,fly:1},
  salyangoz:{hp:36,sp:1.15,dmg:7,r:.7,fish:3,hold:1},
  kostebek:{hp:30,sp:2.5,dmg:7,r:.65,fish:3,hold:1},
  firca:{hp:20,sp:2.2,dmg:2,r:.5,fish:2,hold:1,every:.4},       /* every: yuvaya kaç saniyede bir vurur */
  deodorant:{hp:26,sp:1.45,dmg:6,r:.58,fish:2,stop:5.2},         /* stop: yuvaya en çok bu kadar yaklaşır */
  kurut:{hp:400,sp:1.05,dmg:15,r:1.4,fish:35,B:1},
  blend:{hp:430,sp:1.05,dmg:16,r:1.4,fish:40,B:1},
  tost:{hp:430,sp:1.7,dmg:12,r:1.5,fish:45,B:1},
  fisk:{hp:430,sp:2.2,dmg:12,r:1.4,fish:50,B:1},
  bicer:{hp:520,sp:2,dmg:15,r:1.6,fish:60,B:1}},
 /* her 5 bölümlük kuşakta hangi düşman ne sıklıkta gelir (0: 1-5. bölümler, eski kural) */
 MIX:[null,{cuc:4,org:2,spray:1.4,clip:1,balon:2.2,firca:1.8,deodorant:1.4},{cuc:3,domates:3,spray:1.4,org:1.2,clip:.8,firca:1.2,deodorant:1},{cuc:2.6,tencere:2,org:2,spray:1,domates:1.6,firca:1.2,deodorant:1},{ari:2.4,cuc:2.6,salyangoz:1.5,spray:1.2,org:1.2,firca:.8,deodorant:.8},{kostebek:2,cuc:2.6,ari:1.6,clip:1.2,salyangoz:1,org:1.2,balon:.8}],
 LIGHT:['cuc','org','ari','balon'],HEAVY:['clip','domates','tencere','salyangoz','kostebek'],
 /* dalga türü: adet, aralık, can ve hız katı */
 TYPE:{n:{n:1,g:1,hp:1,sp:1},s:{t:'Sürü geliyor!',n:1.7,g:.52,hp:.55,sp:1.05},a:{t:'Ağır birlik!',n:.42,g:1.7,hp:1.5,sp:.92,big:1},u:{t:'Uzaktan saldırıyorlar!',n:.8,g:1.1,hp:.9,sp:1},i:{t:'İki yönden geliyorlar!',n:1.1,g:.95,hp:.9,sp:1},k:{t:'Koşucular!',n:.95,g:1.05,hp:.7,sp:1.45}},
 /* 10. bölümden sonra güçlenen kediye yetişen zorluk: [bölüm, düşman canı, düşman hasarı, boss canı] katları, aradakiler oranlanır */
 /* dik: [bölüm, eğim, ilk dalga]. Kule bölüm içinde 2 kattan 7 kata çıkar; sonraki dalgalar buna yetişsin diye can (1+eğim*(dalga-1)^1.3) ile çarpılır */
 dik:[[20,0,1],[25,.15,.9],[30,.05,.8]],
 hard:[[9,1,1,1],[10,1.15,1.15,1.4],[11,1.3,1.2,1.2],[12,1.2,1.15,1.2],[15,1.35,1.25,1.5],[16,1.45,1.3,1.4],[17,1.25,1.15,1.4],[20,1.7,1.5,1.9],[21,1.99,1.73,2.03],[22,1.89,1.57,2.03],[23,1.99,1.62,2.13],[24,1.94,1.57,2.08],[25,2.29,1.94,2.5],[26,1.87,1.4,1.92],[27,1.91,1.46,2.13],[28,2.1,1.62,2.24],[29,2.05,1.57,2.24],[30,1.92,1.4,2.24]],
 night:{sp:1.12,fish:2},                 /* gece: düşman hızı ve balık katı */
 patch:{r:1.7,oil:.16,mud:.58,heat:22,burn:9,cycle:[3.2,1,2.2]},   /* zemin: yarıçap, yağda tutuş, çamurda hız, ocağın düşmana (sn başına) ve kediye hasarı, soğuk/uyarı/sıcak süresi */
 wind:.85,shell:[5,1.1,.2],lid:.3,    /* rüzgâr itişi; salyangoz: açık süre, kapalı süre, kapalıyken alınan hasar; tencerenin yumaktan aldığı hasar */
 iz:[.3,2.2,.62,.62],                      /* salyangoz izi: aralık, ömür (sn), yarıçap, üstünde kedinin hızı */
 cift:[2,.13,.6],                          /* çift ağızlı fısfıs: ilk kuşak, damlaların açısı, damla başına yuva hasarı katı */
 deo:{menzil:4.6,aci:.5,hazir:.75,sure:.9,ara:2.4,dmg:7,it:4.5}, /* deodorant: koninin boyu ve yarım açısı, titreme ve sıkma süresi, iki sıkma arası, kediye hasar, geri itme hızı */
 pop:[1.45,5],                             /* balon patlaması: yarıçap, hasar */
 boss:{gust:7.5,gustDmg:7,pull:4.1,toast:[1.6,15,5],jet:.5,dash:15,call:7.5},
 /* ilk görüldüğü bölümde tanıtılan yaratıklar */
 NEW:{6:[['balon','Balon','Patlarken yakınındaysan canını yakar. Kuleye bırak ya da uzaktan vur.']],7:[['firca','Diş fırçası','Yuvanın dibine gelip durmadan fırçalar. Koş, patinle kov.']],8:[['deodorant','Deodorant','Uzaktan önüne geniş bir pıss sıkar. Titreyince yana kaç.']],10:[['kurut','Saç kurutma makinesi','Rüzgârı seni savurur. Üflerken önünde durma.']],
  11:[['domates','Domates','Ezilince ikiye bölünür.']],15:[['blend','Blender','Dönerken seni içine çeker. Ters yöne koş!']],
  16:[['tencere','Tencere','Kapağı yumakları sektirir. Onu patinle devir.']],20:[['tost','Tost makinesi','Kırmızı halkaların içinden çık, tost düşüyor!']],
  21:[['ari','Arı','Yuvaya değil sana saldırır.'],['salyangoz','Salyangoz','Kabuğuna girince zor hasar alır. Çıkmasını bekle.']],25:[['fisk','Bahçe hortumu','Yılan gibi kıvrılır, başlarından su püskürtür. Suların arasından geç.']],
  26:[['kostebek','Köstebek','Yerin altından gelir, yuvanın dibinde çıkar.']],30:[['bicer','Çim biçme makinesi','Kırmızı şeritten kaç, sonra arkasından vur.']]},
 MOD:{gece:'Gece: düşmanlar daha hızlı, balıklar iki kat değerli.',yag:'Yağ birikintisinde kayarsın.',ocak:'Kızgın ocak herkesi yakar, düşmanı üstüne çek.',camur:'Çamur herkesi yavaşlatır.',ruzgar:'Rüzgâr seni sürükler.',yagmur:''},
 /* boss adları, kuşağa göre */
 BN:{bcuc:['Dev salatalık','Zırhlı salatalık','Dev patlıcan','Dev acı biber','Dev sarı kabak','Dev kaktüs'],boss:['Robot süpürge','Altın süpürge','Bakır süpürge','Kara süpürge','Yeşil süpürge','Mor süpürge'],bag:['Kedi taşıma kasası','Demir kasa','Şefin kasası','Kızıl kasa','Hasır kasa','Kraliyet kasası'],
  kurut:'Saç kurutma makinesi',blend:'Blender',tost:'Tost makinesi',fisk:'Bahçe hortumu',bicer:'Çim biçme makinesi'},
 /* renk değişimi: [eski ton, genişlik, yeni ton, doygunluk katı, parlaklık katı]. Ton 'g' ise gri yüzeyler boyanır: ['g', ton, doygunluk, parlaklık katı] */
 SKIN:{
  cuc:[0,[[100,50,158,1,.8]],[[100,50,285,.95,.82]],[[100,50,4,1.9,1.08]],[[100,50,46,2,1.55]],[[100,50,132,.8,1.5]]],
  /* portakal hep portakal rengi kalır, kuşağı yanlarındaki kapaklar belli eder */
 org:[0,[[30,26,33,1.05,1.03]],[[30,26,23,1.05,.95]],[[30,26,27,.95,.88]],[[30,26,35,1.05,1]],[[30,26,30,1.05,.97]]],
 /* fısfısın yalnız suyu renk değiştirir, başlığı kırmızı kalır */
 spray:[0,[[195,24,328,1.5,1.05]],[[195,24,275,1.15,.95]],[[195,24,46,2.1,.9]],[[195,24,104,1.1,.82]],[[195,24,8,1.7,.95]]],
 /* makasın çeliği çelik kalır, sapları değişir */
 clip:[0,[[88,24,330,1.1,1.25]],[[88,24,26,1.4,1.2]],[[88,24,206,1.1,1.15]],[[88,24,274,.85,1.2]],[[88,24,2,1.15,1.1]]],
 boss:[0,[[205,40,42,1.3,1.15]],[[205,40,18,.95,1.1]],[[205,40,350,.5,.45]],[[205,40,120,.8,.95]],[[205,40,276,.8,1]]],
  bag:[0,[[200,30,215,.25,.95],[18,24,42,.8,1]],[[200,30,8,1.1,1],[18,24,40,.7,1.1]],[[200,30,350,.9,.6],[18,24,14,.9,.7]],[[200,30,36,1,1.35],[18,24,110,.6,.8]],[[200,30,272,.9,.9],[18,24,44,1.2,1]]]}
};

window.EK_KUR=C=>{
const {nap,KO,T,S,G,CFG,FOE,LV,geo,mk,rb,taper,sph,ball,cyl,cone,cube,tor,surf,phys,unpack,MODEL,FG,LEG,legged,addBrush,bigCuc,orgR,JAW,burst,toast,sfx,spawn,hurtCat,hurtNest,cat,rnd,clamp,hyp,sun,hemi,rim,SAL,LITE,RICH,ENV,woolM,haliM,yt,mp,at,postG,fishG,boxG,makeCat,dropG,ringG,ringM,mat,physHook}=C,E=window.EK,PI=Math.PI;
/* zorluk eğrisi: CFG'nin can ve hasar kurallarının üstüne biner */
const hard=(L,i)=>{const h=E.hard;if(L<=h[0][0])return 1;for(let j=1;j<h.length;j++)if(L<=h[j][0]){const a=h[j-1],b=h[j];return a[i]+(b[i]-a[i])*(L-a[0])/(b[0]-a[0])}return h[h.length-1][i]};
const dik=(L,i)=>{const h=E.dik;if(L<=h[0][0])return h[0][i];for(let j=1;j<h.length;j++)if(L<=h[j][0]){const a=h[j-1],b=h[j];return a[i]+(b[i]-a[i])*(L-a[0])/(b[0]-a[0])}return h[h.length-1][i]};
{const {hp,dm,bossHp}=CFG;CFG.hp=(L,w)=>hp(L,w)*hard(L,1)*(w==1?dik(L,2):1+dik(L,1)*(w-1)**1.3);CFG.dm=L=>dm(L)*hard(L,2);CFG.bossHp=L=>bossHp(L)*hard(L,3)}
const tier=L=>Math.min(5,Math.floor((L-1)/5)),regOf=L=>L==31?0:Math.min(E.REG.length-1,Math.floor((L-1)/E.BOY)),yer=k=>(E.YER[reg]||{})[k];
const SS=new T.SphereGeometry(1,LITE?16:24,LITE?11:16),dome=new T.SphereGeometry(1,LITE?16:24,8,0,PI*2,0,PI/2),arc=new T.TorusGeometry(1,.16,6,14,PI),cone8=new T.ConeGeometry(1,1,12);
const DK=0x1d1a22;

/* ---------- yüz ve ayaklar: bütün yeni yaratıklarda ortak ---------- */
const face=(y,z,x,s,brow=DK,mouth=1)=>[...[-1,1].flatMap(d=>[[SS,DK,[d*x,y,z],[s,s*1.12,s*.55]],[SS,0xffffff,[d*x+s*.3,y+s*.42,z+s*.46],s*.27],[SS,0xffffff,[d*x-s*.3,y-s*.38,z+s*.46],s*.13],[rb(s*2.5,s*.62,s*.62,s*.28),brow,[d*x*1.05,y+s*1.5,z+s*.12],1,[0,0,d*.42]]]),...(mouth?[[arc,DK,[0,y-s*1.75,z+s*.25*mouth],[s*.6,s*.5,s*.6]]]:[])];
const feet=(x,r,c,z=.12)=>[-1,1].map(d=>[SS,c,[d*x,r*.75,z],[r,r*.8,r*1.45]]);
const arms=(x,y,r,c,z=.15)=>[-1,1].flatMap(d=>[[SS,c,[d*x,y,z],[r*.8,r*1.9,r*.8],[0,0,d*.7]],[SS,c,[d*(x+r*1.15),y-r*1.5,z+r*.5],r]]);

/* ---------- yeni yaratık modelleri (yüzleri +z yönüne bakar) ---------- */
/* Blender modeli varsa (yaratiklar.js) o, dosya yüklenmediyse aşağıdaki basit şekil kullanılır */
const NG={},EM=window.EK_MODEL||{},ng=(k,kind,parts)=>NG[k]=()=>{if(NG[k].g)return NG[k].g;const e=EM[k];let g;if(e){g=unpack(e.slice(1));if(e[0]!=1)g.scale(1/e[0],1/e[0],1/e[0])}else g=geo(parts());return NG[k].g=phys(g,kind)};
ng('balon','plastic',()=>[[SS,0xe8476a,[0,1.72,0],[.66,.78,.66]],[cone8,0xc22f52,[0,.9,0],[.17,.22,.17]],[SS,0xff9ab0,[-.24,2.12,.36],[.13,.2,.08],[0,-.5,.3]],[cyl,0xfff0d2,[0,.5,0],[.022,.66,.022]],[tor(.11,.03),0xffc24d,[0,.2,0]],...face(1.78,.6,.22,.125,0x8d1f3c,2.6)]);
ng('domates','peel',()=>[[SS,0xe0382c,[0,.86,0],[.76,.65,.74]],...[0,1,2,3,4].map(i=>[SS,0xc92b22,[Math.cos(i*1.257+.6)*.4,.9,Math.sin(i*1.257+.6)*.38],[.42,.6,.42]]),...[0,1,2,3,4,5].map(i=>[SS,0x3f8f3c,[Math.sin(i*1.047)*.3,1.47,Math.cos(i*1.047)*.3],[.12,.05,.34],[.32,i*1.047,0]]),[cyl,0x35702f,[0,1.62,0],[.06,.3,.06],[0,0,.25]],...face(.98,.7,.27,.14,0x7a1712,4),...feet(.32,.2,0xb3261d),...arms(.76,.75,.13,0xd0332a)]);
ng('tencere','shell',()=>[[taper(.76,.66,.92),0x3d6fb4,[0,.86,0]],[tor(.75,.07),0xe8edf2,[0,1.32,0],1,[PI/2,0,0]],[dome,0xdfe6ec,[0,1.34,0],[.72,.34,.72]],[tor(.52,.03),0xaeb9c4,[0,1.55,0],1,[PI/2,0,0]],[SS,0x2a2a33,[0,1.76,0],[.16,.13,.16]],...[-1,1].map(d=>[tor(.2,.065),0x2a2a33,[d*.86,1.12,0],1,[PI/2,0,0]]),...[-1,1].flatMap(d=>[[SS,0xffffff,[d*.24,.98,.66],[.17,.18,.1]]]),...face(.98,.72,.24,.11,0x1f3d6b),...feet(.33,.2,0x2c548c)]);
ng('ari','ari',()=>[[SS,0xffc531,[0,1.5,-.08],[.44,.42,.58]],...[-.38,-.1].map((z,i)=>[tor(i?.4:.36,.07),0x2a2028,[0,1.5,z],[1,.95,1.4]]),[SS,0xffc531,[0,1.56,.42],[.36,.34,.32]],[cone8,0x2a2028,[0,1.46,-.76],[.1,.34,.1],[-PI/2,0,0]],...[-1,1].flatMap(d=>[[SS,0xeaf6ff,[d*.5,1.98,-.1],[.5,.05,.27],[0,d*.35,d*.42]],[SS,0xd4ebfb,[d*.4,1.9,-.42],[.34,.045,.19],[0,d*.7,d*.35]],[cyl,0x2a2028,[d*.14,1.95,.54],[.025,.3,.025],[.4,0,d*-.35]],[SS,0x2a2028,[d*.2,2.1,.61],.06]]),...face(1.58,.69,.16,.1,0x2a2028)]);
ng('kabuk','peel',()=>[[SS,0xa85c38,[0,.95,-.2],[.4,.78,.78]],...[-1,1].flatMap(d=>[[tor(.52,.15),0xc97a4a,[d*.24,.95,-.2],1,[0,PI/2,0]],[tor(.27,.13),0xe2a066,[d*.36,.95,-.2],1,[0,PI/2,0]],[SS,0xf2c98a,[d*.42,.95,-.2],[.12,.14,.14]]])]);
ng('sumuk','peel',()=>[[SS,0xe8c79a,[0,.24,.05],[.42,.24,1.02]],[SS,0xf0d3a8,[0,.62,.78],[.34,.48,.32]],...[-1,1].flatMap(d=>[[cyl,0xf0d3a8,[d*.2,1.15,.86],[.05,.45,.05],[.15,0,d*-.25]],[SS,DK,[d*.26,1.4,.92],[.13,.14,.13]],[SS,0xffffff,[d*.26+.04,1.45,1.03],.04],[rb(.3,.08,.08,.03),0x8a5a3c,[d*.26,1.57,.95],1,[0,0,d*.45]]]),[arc,DK,[0,.56,1.08],[.1,.09,.1]]]);
ng('kostebek','fur',()=>[[SS,0x5c4436,[0,.78,0],[.62,.78,.56]],[SS,0x8a6a54,[0,.62,.32],[.4,.5,.3]],[SS,0x5c4436,[0,1.22,.18],[.48,.42,.46]],[SS,0xb99478,[0,1.08,.56],[.24,.18,.24]],[SS,0xf28a94,[0,1.14,.8],[.12,.1,.1]],[dome,0xffc531,[0,1.36,.12],[.52,.4,.52],[-.12,0,0]],[tor(.52,.055),0xe89f1c,[0,1.37,.13],1,[PI/2-.12,0,0]],[cyl,0x3a3f4a,[0,1.56,.56],[.14,.14,.14],[PI/2-.3,0,0]],[SS,0xfff7c8,[0,1.58,.64],[.12,.12,.06]],...[-1,1].flatMap(d=>[[SS,0x5c4436,[d*.62,.82,.22],[.2,.32,.2],[-.6,0,d*.5]],...[-1,0,1].map(i=>[cone8,0xfff0d2,[d*.72+i*.1,.62,.56],[.055,.28,.055],[PI/2+.3,0,0]])]),...face(1.2,.6,.2,.085,0x33241c,0),...feet(.28,.18,0x8a6a54)]);
ng('tumsek','wool',()=>[[SS,0x6b4327,[0,.05,0],[.85,.42,.85]],...[0,1,2,3,4,5,6].map(i=>[ball,i%2?0x7d5233:0x573520,[Math.cos(i*.9)*.6,.2,Math.sin(i*.9)*.6],.2+i%3*.05])]);
ng('firca','plastic',()=>[[SS,0x12a89c,[0,.75,0],[.44,.55,.44]],[cyl,0x12a89c,[0,1.45,0],[.15,.5,.15]],[rb(.5,.86,.17,.08),0x12a89c,[0,2.02,-.02]],[rb(.44,.78,.34,.06),0xffffff,[0,2.02,.22]],...face(.92,.4,.185,.115,0x0a4f4a),...feet(.2,.165,0x0c756e)]);
ng('deodorant','plastic',()=>[[cyl,0xffffff,[0,.8,0],[.51,1.2,.51]],[cyl,0x7a45cc,[0,.38,0],[.52,.4,.52]],[dome,0xc4ccd6,[0,1.38,0],[.52,.28,.52]],[cyl,0x7a45cc,[0,1.86,0],[.22,.38,.22]],...face(.98,.48,.215,.13,0x4a2a86),...feet(.27,.2,0x5b31a8)]);
ng('kurut','plastic',()=>[[SS,0xef6a94,[0,2.15,-.25],[1.08,1.02,1.15]],[taper(.72,.95,1.2),0xf386a8,[0,2.1,.85],1,[PI/2,0,0]],[tor(.72,.13),0x3a3f4a,[0,2.1,1.45]],[cyl,0x2a1a22,[0,2.1,1.4],[.66,.12,.66],[PI/2,0,0]],...[.5,.3].map(r=>[tor(r,.05),0xff9a3c,[0,2.1,1.47]]),[tor(.62,.1),0x3a3f4a,[0,2.15,-1.3]],...[0,1,2].map(i=>[rb(1,.09,.1,.03),0x3a3f4a,[0,1.9+i*.25,-1.36]]),[rb(.72,1.7,.8,.3),0xd94f7c,[0,.95,-.4]],[rb(.3,.5,.12,.05),0xffc24d,[0,1.05,.02]],...feet(.55,.38,0xc23f6b),...arms(1.12,1.7,.24,0xef6a94),
 [cyl,0x3a3f4a,[0,.45,-1.1],[.09,1,.09],[1.1,0,0]],...face(2.98,.42,.36,.2,0x8d1f4c,0)]);
ng('blend','shell',()=>[[rb(2.1,1.2,1.9,.35),0x2b6f86,[0,.95,0]],[rb(1.5,.5,.12,.05),0x1d4a5c,[0,.95,.95]],...[-1,0,1].map(i=>[SS,[0xf0563f,0xffc24d,0x7fd08a][i+1],[i*.45,.95,1.03],[.15,.15,.08]]),[taper(.98,.72,1.9),0xc9ece4,[0,2.5,0]],[taper(.86,.755,1.05),0xe85f86,[0,2.12,0],[1.08,1,1.08]],[tor(.97,.09),0x9fd3c8,[0,3.42,0],1,[PI/2,0,0]],[cyl,0x2a3440,[0,3.56,0],[1,.26,1]],[cyl,0xf0563f,[0,3.78,0],[.42,.24,.42]],[tor(.55,.13),0x9fd3c8,[1.12,2.55,0],[.7,1.15,1]],...[0,1,2,3].map(i=>[cube,0x9fd3c8,[-.78,2+i*.32,.35],[.2,.05,.08],[0,-1.1,0]]),...face(2.75,.86,.36,.2,0x1d4a5c),...feet(.62,.36,0x1d4a5c)]);
ng('tost','shell',()=>[[rb(2.9,1.9,1.8,.55),0xe9e2d2,[0,1.45,0]],[rb(2.95,.42,1.86,.2),0xd9533f,[0,.7,0]],...[-.38,.38].flatMap(z=>[[rb(2.1,.1,.42,.04),0x2a2028,[0,2.4,z]],[rb(1.5,1,.3,.14),0xd99a52,[z*.5,2.68,z]],[rb(1.2,.72,.33,.1),0xf2cf8e,[z*.5,2.7,z]]]),[rb(.14,.9,.3,.06),0x2a2028,[1.46,1.5,.25]],[rb(.4,.22,.5,.09),0xd9533f,[1.6,1.8,.25]],...[-1,1].map(d=>[SS,0xf0907c,[d*1,1.22,.86],[.2,.12,.08]]),...face(1.62,.88,.46,.24,0x7a3a22),...feet(.8,.38,0xb8432f),[cyl,0x3a3f4a,[-1.3,.5,-.9],[.07,1.1,.07],[1.1,0,.4]]]);
ng('hortum','plastic',()=>{const boru=(n,r)=>new T.TubeGeometry(new T.CatmullRomCurve3(n.map(q=>new T.Vector3(...q))),LITE?20:32,r,LITE?8:12);
 return[...[[1.22,.27],[1,.68],[.76,1.07]].flatMap(([R,h],i)=>[[tor(R,.25),i%2?0x4aa552:0x2f8a3a,[0,h,0],1,[PI/2,0,0]],[SS,0xffc531,[Math.sin(i*2.3+1)*R,h,Math.cos(i*2.3+1)*R],.31]]),
  [cyl,0x2f8a3a,[0,1.15,0],[.34,.8,.34]],[SS,0xffc531,[0,1.55,0],[.44,.3,.44]],
  [boru([[-.9,.25,-.9],[-1.6,.2,-1.1],[-1.5,.2,-1.9],[-.6,.2,-1.8]],.2),0x4aa552],[cyl,0xd99a3c,[-.45,.2,-1.76],[.26,.34,.26],[0,0,PI/2]]]});
ng('hortumbas','plastic',()=>[[new T.TubeGeometry(new T.CatmullRomCurve3([[0,1.45,0],[.34,1.95,.16],[-.24,2.35,.42],[0,2.12,.8]].map(q=>new T.Vector3(...q))),LITE?20:32,.2,LITE?8:12),0x4aa552],
 [SS,0x4aa552,[0,2.08,.9],[.4,.31,.42]],[cyl,0xffc531,[0,2,1.24],[.24,.3,.24],[PI/2,0,0]],[tor(.24,.07),0xd99a3c,[0,2,1.4]],[SS,0x14324a,[0,2,1.36],[.17,.17,.06]],
 ...[-1,1].flatMap(d=>[[SS,0xffffff,[d*.2,2.33,1.02],[.15,.15,.12]],[SS,DK,[d*.19,2.33,1.13],[.07,.09,.04]],[rb(.3,.09,.09,.03),0x1f5a28,[d*.21,2.5,1.08],1,[0,0,d*.45]]])]);
ng('bicer','shell',()=>[[rb(2.6,.85,3,.35),0xd93a32,[0,.98,0]],[rb(2.75,.22,3.15,.1),0x2a2a33,[0,.62,0]],[rb(1.5,.8,1.5,.25),0x3a3f4a,[0,1.7,-.2]],[cyl,0x23252d,[0,2.16,-.2],[.55,.2,.55]],[cyl,0xffc531,[0,2.3,-.2],[.4,.1,.4]],...[0,1,2,3].map(i=>[rb(1.56,.07,.12,.03),0x6b7380,[0,1.5+i*.15,.56]]),...[[-1.42,.95],[1.42,.95],[-1.42,-1.1],[1.42,-1.1]].flatMap(([x,z])=>[[cyl,0x23252d,[x,.48,z],[.48,.34,.48],[0,0,PI/2]],[cyl,0xffc531,[x*1.09,.48,z],[.24,.1,.24],[0,0,PI/2]]]),...[-1,1].map(d=>[cyl,0x9aa3ad,[d*.85,2,-2],[.08,2.4,.08],[-.75,0,0]]),[cyl,0x2a2a33,[0,2.85,-2.82],[.12,2,.12],[0,0,PI/2]],[rb(2,1.1,1.3,.4),0x3f7d45,[0,1.3,-2.05]],...[-4,-3,-2,-1,0,1,2,3,4].map(i=>[cone8,0xfff6e0,[i*.26,.62,1.55],[.13,.42,.13],[PI-.25,0,0]]),...[-1,1].map(d=>[SS,0xffe27a,[d*.72,1.24,1.42],[.36,.36,.16]]),...face(1.24,1.55,.72,.2,0x5a120e,0)]);
ng('ekmek','cloth',()=>[[rb(1.1,1.1,.3,.13),0xb9742f,[0,0,0]],[rb(.86,.86,.34,.1),0xf2cf8e,[0,0,0]]]);

/* ---------- dokulu malzemeler: gözenek ve benek gölgelendiricide hesaplanır, tek üçgen eklemez ---------- */
/* Yüzey küçük küplere bölünür, her küpün içinde yeri rastgele bir nokta vardır; n: noktanın yüzeye yönü, d: noktaya yakınlık */
const doku=(ad,f)=>{const m=mat.clone();m.customProgramCacheKey=()=>'ek-'+ad;m.onBeforeCompile=q=>{if(RICH)physHook(q);const tie=(k,a,b)=>{q[k]=q[k].replace(a,b)};
 tie('vertexShader','#include <common>','#include <common>\nvarying vec3 vO;varying mat3 vNM;');tie('vertexShader','#include <begin_vertex>','#include <begin_vertex>\nvO=position;vNM=normalMatrix;');
 tie('fragmentShader','#include <common>',`#include <common>
varying vec3 vO;varying mat3 vNM;
vec3 h3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}
vec4 nokta(vec3 p,float R){vec3 c=floor(p),o=.5+(h3(c)-.5)*(1.-2.*R),d=p-c-o;return vec4(d,1.-smoothstep(0.,R,length(d)));}`);
 tie('fragmentShader','#include <color_fragment>','#include <color_fragment>\n'+f[0]);tie('fragmentShader','#include <normal_fragment_maps>','#include <normal_fragment_maps>\n'+f[1])};return m};
/* portakal kabuğu: iki boy gözenek; yalnız turuncu yerlerde */
const kabukM=doku('kabuk',['const mat3 D1=mat3(.36,.48,-.8,-.8,.6,0.,.48,.64,.6),D2=mat3(.6,0.,.8,.64,.6,-.48,-.48,.8,.36);vec4 g1=nokta(D1*vO*12.,.33),g2=nokta(D2*vO*17.+7.3,.31),g3=nokta(D1*D2*vO*15.+3.1,.32);g1=g1.w>g3.w?g1:g3;float tm=smoothstep(.25,.5,vColor.r-vColor.b)*smoothstep(.03,.12,vColor.g)*smoothstep(.03,.12,vColor.r-vColor.g);diffuseColor.rgb*=1.-tm*(.36*g1.w+.26*g2.w);',
 'normal=normalize(normal+vNM*(g1.xyz*g1.w*2.6+g2.xyz*g2.w*2.)*tm);']);
/* emaye: mavi yüzeyde irili ufaklı beyaz benekler */
const emayeM=doku('emaye',['vec4 g1=nokta(vO*6.5,.30),g2=nokta(vO*11.+3.7,.26);float tm=smoothstep(.10,.2,vColor.b-vColor.r)*step(.2,vColor.b);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.92,1.),tm*max(smoothstep(.25,.42,g1.w),.85*smoothstep(.3,.5,g2.w)));','']);
const ozel=(m,q)=>{m.userData.m=q;m.material=q;return m},rengi=(e,k=e.fl>0)=>e.m.traverse(q=>{if(q.isMesh&&!q.userData.fx)q.material=k?C.flash:q.userData.m||mat});
/* ---------- ayrı duran parçalar ---------- */
const pc=(k,kind,f)=>{const n='_'+k;ng(n,kind,()=>[[SS,0xffffff,[0,0,0],.01]]);if(EM[k]){const g=unpack(EM[k].slice(1));NG[n].g=phys(f?f(g):g,kind)}};
const OMUZ=[.5,.86,.1],MIL=1.4,MK=.88;
pc('makasA','clip',g=>g.scale(MK,MK,MK));pc('makasB','clip',g=>g.scale(MK,MK,MK));pc('tac','gold');pc('teker','clip');pc('kostebekkol','fur',g=>g.translate(-OMUZ[0],-OMUZ[1],-OMUZ[2]));pc('sise','plastic');pc('siskafa1','plastic');pc('siskafa2','plastic');pc('yumak','wool');pc('yagmurguc','wool');pc('lazerguc','clip');pc('sut','plastic');
/* çim biçicinin tekerlekleri: [x, yarıçap, z] */
const TEKER=[[-1.45,.5,.95],[1.45,.5,.95],[-1.42,.56,-1.05],[1.42,.56,-1.05]];
/* fısfısın göbeğindeki etiket: şişenin yüzeyine oturan eğri kâğıt. Üstünde pati ve su damlası var, "kedi kovar" der gibi çizili */
let etM=null,etG=null;const etiket=()=>{if(!etM){const v=document.createElement('canvas');v.width=512;v.height=320;const x=v.getContext('2d'),O=(a,b,p,q,c,w=0)=>{x.fillStyle=c;x.beginPath();x.ellipse(a,b,p,q,w,0,7);x.fill()};
 x.fillStyle='#e23b32';x.beginPath();x.roundRect(6,6,500,308,46);x.fill();x.fillStyle='#fffaf0';x.beginPath();x.roundRect(24,24,464,272,34);x.fill();x.fillStyle='#ffc531';x.fillRect(24,232,464,30);x.fillStyle='#1f7fb0';x.fillRect(24,262,464,10);
 /* kedi yüzü */const K='#e8913a';x.fillStyle=K;for(const d of [-1,1]){x.beginPath();x.moveTo(178+d*86,140);x.lineTo(178+d*74,42);x.lineTo(178+d*18,84);x.fill()}O(178,138,88,72,K);x.fillStyle='#fff3dc';O(178,168,44,30,'#fff3dc');for(const d of [-1,1]){x.strokeStyle='#2a2028';x.lineWidth=9;x.lineCap='round';x.beginPath();x.moveTo(178+d*50,112);x.lineTo(178+d*24,126);x.lineTo(178+d*50,138);x.stroke();x.lineWidth=5;x.beginPath();x.moveTo(178+d*52,166);x.lineTo(178+d*96,160);x.moveTo(178+d*52,178);x.lineTo(178+d*94,184);x.stroke()}O(178,152,11,8,'#c0405a');
 /* damlalar */for(const [a,b,k] of [[350,120,1.25],[426,96,.8],[424,178,.95]]){x.fillStyle='#2f9fd8';x.beginPath();x.moveTo(a,b-54*k);x.bezierCurveTo(a+18*k,b-20*k,a+34*k,b,a+34*k,b+16*k);x.arc(a,b+16*k,34*k,0,PI);x.bezierCurveTo(a-34*k,b,a-18*k,b-20*k,a,b-54*k);x.fill();O(a-13*k,b+16*k,7*k,13*k,'#d8f3ff',.3)}
 const t=new T.CanvasTexture(v);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;etM=surf({map:t,transparent:true,roughness:.5,specular:0x333333,shininess:30});const R=.685*.62+.007;etG=new T.CylinderGeometry(R,R,.4,22,1,true,-.76,1.52);etG.translate(0,.42,0)}const m=new T.Mesh(etG,etM);m.receiveShadow=true;m.userData.m=etM;return m};
/* portakalın iki yanındaki kapaklar; yuvarlanma ekseninde durduğu için yüz hep açık kalır */
const YAN=[null,[0xaeb8c2,0xffc531],[0xf4f4f0,0xe0382c],[0x3a3f4a,0xaeb8c2],[0x4d9a4a,0x7fc25a],[0x6d4aa8,0xffc531]],yanlar=t=>{const [a,b]=YAN[t];return[-1,1].flatMap(d=>[[tor(.43,.07),a,[d*.42,0,0],1,[0,PI/2,0]],[SS,a,[d*.5,0,0],[.13,.36,.36]],
 ...(t==3?[[cone8,0xe8edf2,[d*.74,0,0],[.12,.34,.12],[0,0,d*-PI/2]]]:[[SS,b,[d*.6,0,0],[.07,.15,.15]]]),...Array.from({length:t==2?4:6},(_,i,n=t==2?4:6)=>{const w=i/n*2*PI,y=Math.cos(w),z=Math.sin(w);return t==4?[SS,b,[d*.5,y*.36,z*.36],[.05,.2,.11],[w,0,0]]:t==3?[cone8,0xe8edf2,[d*.56,y*.36,z*.36],[.07,.22,.07],[0,0,d*-PI/2]]:[SS,b,[d*(t==2?.55:.47),y*(t==2?.24:.45),z*(t==2?.24:.45)],t==2?[.09,.1,.1]:.07]})])};

/* ---------- eski yaratıkların kuşak kılıkları: renk + zırh/şapka ---------- */
const ST=0xaeb8c2,HAT=[null,
 R=>[[dome,ST,[0,0,0],[R*1.12,R*.95,R*1.12]],[tor(1,.12),0xffc24d,[0,0,0],R*1.12,[PI/2,0,0]],[arc,0x7d8894,[0,0,0],[R*1.06,R*.95,R*.9],[0,PI/2,0]],[SS,0xffc24d,[0,R*1,0],R*.18]],
 R=>[[cyl,0xfff2dc,[0,R*.2,0],[R*.92,R*.6,R*.92]],[tor(1,.1),0xf0563f,[0,R*.02,0],R*.92,[PI/2,0,0]],...[0,1,2,3,4,5].map(i=>[SS,0xfff2dc,[Math.cos(i*1.047)*R*.62,R*.85,Math.sin(i*1.047)*R*.62],[R*.52,R*.48,R*.52]]),[SS,0xfff2dc,[0,R*1.05,0],[R*.7,R*.5,R*.7]]],
 R=>[[dome,0x4a4f5c,[0,0,0],[R*1.12,R*.95,R*1.12]],[tor(1,.14),0x2e313a,[0,0,0],R*1.12,[PI/2,0,0]],...[-1,1].flatMap(d=>[[cyl,0xd8b684,[d*R*1.1,R*.4,0],[R*.24,R*.5,R*.24],[0,0,d*-1.15]],[cone8,0xfff0d2,[d*R*1.5,R*.95,0],[R*.22,R*1.1,R*.22],[0,0,d*-.25]]]),...[0,1,2,3].map(i=>[SS,0xffc24d,[Math.cos(i*1.571+.785)*R*1.05,R*.18,Math.sin(i*1.571+.785)*R*1.05],R*.13])],
 R=>[[cyl,0xf2cf74,[0,0,0],[R*1.85,R*.12,R*1.85]],[tor(1,.05),0xd9ad4c,[0,0,0],R*1.82,[PI/2,0,0]],[tor(1,.04),0xd9ad4c,[0,R*.07,0],R*1.4,[PI/2,0,0]],[dome,0xf6da8c,[0,R*.05,0],[R*1,R*.85,R*1]],[tor(1,.12),0xf0563f,[0,R*.18,0],R*.98,[PI/2,0,0]]],
 R=>[[dome,0x6d4aa8,[0,0,0],[R*1.12,R*.95,R*1.12]],[tor(1,.14),0xffc531,[0,0,0],R*1.12,[PI/2,0,0]],...[0,1,2,3,4,5].map(i=>[cone8,0xffe9a8,[Math.cos(i*1.047)*R*.85,R*.62,Math.sin(i*1.047)*R*.85],[R*.17,R*.75,R*.17],[Math.sin(i*1.047)*.8,0,Math.cos(i*1.047)*-.8]]),[cone8,0xffe9a8,[0,R*1.3,0],[R*.2,R*.8,R*.2]]]];
/* şapkanın oturduğu yer: [yükseklik, z, kafa yarıçapı] */
const HEAD={cuc:[1.42,0,.43],spray:[1.9,-.02,.2],clip:[2.18,0,.3],boss:[1.95,-.1,.78],bcuc:[2.58,0,.9],bag:[2.72,0,.62],balon:[2.38,0,.3],domates:[1.42,0,.34],tencere:[1.84,0,.3],ari:[1.84,.36,.22],salyangoz:[1.66,-.2,.3],kostebek:[1.7,.1,.32],firca:[2.42,-.04,.24],deodorant:[2.02,0,.2]};
const col=new T.Color(),hsl={};
const tint=(r,g,b,rules)=>{col.setRGB(r,g,b);col.getHSL(hsl,T.SRGBColorSpace);const H=hsl.h*360;for(const q of rules){if(q[0]=='g'){if(hsl.s<.14&&hsl.l>.35&&hsl.l<.93){col.setHSL(q[1]/360,q[2],clamp(hsl.l*q[3],0,.95),T.SRGBColorSpace);return col}continue}
 let d=Math.abs(H-q[0]);d=Math.min(d,360-d);if(d<=q[1]&&hsl.s>.14&&hsl.l>.1&&hsl.l<.97){let n=q[2];/* ton içindeki küçük oynama korunur */col.setHSL((((n+(H-q[0])*.2)/360)+1)%1,clamp(hsl.s*q[3],0,1),clamp(hsl.l*q[4],0,.95),T.SRGBColorSpace);return col}}return col};
const recolor=(g,rules)=>{const c=g.attributes.color;for(let i=0;i<c.count;i++){tint(c.getX(i),c.getY(i),c.getZ(i),rules);c.setXYZ(i,col.r,col.g,col.b)}return g};
/* parçaları dizinli bir modele ekler */
const join=(g,parts)=>{const a=geo(parts),n=g.attributes.position.count,m=a.attributes.position.count,o=new T.BufferGeometry();for(const k of ['position','normal','color']){const q=new Float32Array((n+m)*3);q.set(g.attributes[k].array.subarray(0,n*3));q.set(a.attributes[k].array,n*3);o.setAttribute(k,new T.BufferAttribute(q,3))}o.setIndex([...(g.index?g.index.array:Array.from({length:n},(_,i)=>i)),...Array.from({length:m},(_,i)=>n+i)]);return o};
/* iki dizinli modeli birleştirir */
const ekle=(a,b)=>{const n=a.attributes.position.count,m=b.attributes.position.count,o=new T.BufferGeometry();for(const k of ['position','normal','color']){const q=new Float32Array((n+m)*3);q.set(a.attributes[k].array,0);q.set(b.attributes[k].array,n*3);o.setAttribute(k,new T.BufferAttribute(q,3))}o.setIndex([...a.index.array,...Array.from(b.index.array,i=>n+i)]);return o};
const shift=(parts,x,y,z)=>parts.map(([g,c,p=[0,0,0],...r])=>[g,c,[p[0]+x,p[1]+y,p[2]+z],...r]);
const KD={cuc:'veg',bcuc:'veg',org:'peel',boss:'shell',bag:'cloth'},GC={};
const base={balon:'balon',domates:'domates',ceri:'domates',tencere:'tencere',ari:'ari',salyangoz:'kabuk',kostebek:'kostebek'};
/* t. kuşağın k modeli; el: dalga içindeki taçlı, güçlü hâli */
/* balonun rengi her bölümde değişir: sıra bölüm numarasından gelir */
const BALON=[[0,0],[348,205],[348,140],[348,45],[348,275],[348,24]],BC=[0xe8476a,0x3f9fe0,0x4fb86a,0xf2c22e,0x9a62d8,0xf28a2e];
const tg=(k,t)=>{const key=k+t;if(GC[key])return GC[key];
 if(k=='balon')return GC[key]=phys(t?recolor(NG.balon().clone(),[[348,40,BALON[t][1],t==3?1.15:1,t==3?1.1:1]]):NG.balon(),'plastic');
 if(k=='spray'){const g=recolor(NG._sise().clone(),t&&E.SKIN.spray[t]||[]),q=NG['_siskafa'+(t>=E.cift[0]?2:1)]();g.deleteAttribute('aR');return GC[key]=phys(ekle(g,q),'plastic')}
 if(k=='clip'||k=='jaw'){const g=NG[k=='clip'?'_makasA':'_makasB']();if(!t)return g;const q=g.clone();q.deleteAttribute('aR');return GC[key]=phys(recolor(q,E.SKIN.clip[t]),'clip')}
 if(k=='org'){const g=recolor(unpack(MODEL.org),t&&E.SKIN.org[t]||[]);return GC[key]=phys(t?join(g,yanlar(t)):g,'peel')}
 if(NG[k])return NG[k]();if(!t)return FG[k];
 const hd=HEAD[k],hat=hd&&HAT[t],rules=E.SKIN[k=='bcuc'?'cuc':k][t]||[];
 let g=k=='boss'?FG.boss.clone():unpack(MODEL[k]);if(k=='boss'){g.deleteAttribute('aR');g.attributes.color=g.attributes.color.clone()}
 recolor(g,rules);if(hat)g=join(g,shift(hat(hd[2]),0,hd[0],hd[1]));
 if(LEG[k]){const q={...LEG[k],c:LEG[k].c.map(c=>{col.set(c);const v=tint(col.r,col.g,col.b,rules);return v.getHex()})};g=legged(g,q)}
 return GC[key]=phys(g,KD[k])};
/* düşmanın sahnedeki nesnesi. userData.m: parçanın kendi malzemesi. İlk iki çocuk sırası davranış koduna bağlıdır, taç ve etiket sona eklenir */
const make=(k,t,el,L=G.L)=>{const grp=(...a)=>{const m=new T.Group();m.add(...a);return m};let m,bas;
 if(k=='org'){const q=ozel(mk(tg('org',t)),kabukM);q.position.y=orgR;q.rotation.x=rnd(0,6);m=grp(q)}
 else if(k=='salyangoz')m=grp(mk(tg(k,t)),mk(NG.sumuk()));
 else if(k=='kostebek'){const b=mk(tg(k,t));if(EM.kostebekkol)for(const d of [1,-1]){const q=mk(NG._kostebekkol());q.position.set(d*OMUZ[0],OMUZ[1],OMUZ[2]);q.scale.x=d;b.add(q)}m=grp(b,mk(NG.tumsek()));bas=b}
 else if(k=='fisk'){const h=grp(...[0,1,2,3].map(i=>{const q=mk(NG.hortumbas());q.rotation.y=i*PI;q.visible=i<2;return q}));m=grp(mk(NG.hortum()),h)} /* bahçe hortumu; iç adı 'fisk' kaldı */
 else if(k=='clip'){m=grp(mk(tg('clip',t)),mk(tg('jaw',t)));for(const q of m.children)q.position.y=MIL}
 else if(k=='spray'){m=mk(tg('spray',t));m.add(etiket())}
 else if(k=='bicer'){m=mk(NG.bicer());for(const [x,R,z] of TEKER){const q=mk(NG._teker());q.position.set(x,R,z);q.scale.setScalar(R/.5);m.add(q)}}
 else if(k=='tencere')m=ozel(mk(tg(k,t)),emayeM);
 else m=mk(tg(k=='ceri'?'domates':k=='salyangoz'?'kabuk':k,k=='balon'?L%BC.length:t));
 if(k=='boss')addBrush(m);if(k=='firca')m.rotation.order='YXZ'; /* öne eğilme yüzünün baktığı yöne olsun */
 if(k=='ceri')m.scale.setScalar(.58);if(k=='bcuc')m.scale.setScalar(bigCuc);
 if(el&&k!='org'){const [y,z,R]=HEAD[k],c=mk(NG._tac());c.scale.setScalar(Math.max(.26,R)*1.02);c.position.set(0,y-R*.12+(LEG[k]?LEG[k].up:0),z);c.rotation.z=-.09;(bas||(k=='salyangoz'?m.children[0]:m)).add(c);m.scale.multiplyScalar(1.22)}return m};
NG.salyangoz=()=>NG.kabuk();NG.ceri=()=>NG.domates();
const COL={cuc:[0x5fae4d,0x3f8f6a,0x7a4a9c,0xe0382c,0xffc531,0x3fa08c],org:0xff9226,spray:[0x4fb3dc,0xf08ab4,0x9a7ad0,0xf2b830,0x7fb84a,0xe05a48],clip:0xcfd8df,boss:0xf0563f,bag:0x2f6fa8,domates:0xe0382c,ceri:0xe0382c,tencere:0x3d6fb4,ari:0xffc531,salyangoz:0xc97a4a,kostebek:0x6b4327,firca:0x12a89c,deodorant:0x8a55dc,kurut:0x3a3c46,blend:0xe85f86,tost:0xd99a52,fisk:0x6cc6ee,bicer:0xd93a32};COL.bcuc=COL.cuc;
const color=e=>{if(e.k=='balon')return BC[G.L%BC.length];const c=COL[e.k];return Array.isArray(c)?c[tier(G.L)]:c};
const bname=(k,L)=>{if(L==31&&k=='boss')return 'Dev robot süpürge';const n=E.BN[k];return Array.isArray(n)?n[tier(L)]:n};

/* ---------- haritalar: zemin, eşyalar ---------- */
const cvT=(w,h,f,rep)=>{const v=document.createElement('canvas');v.width=w;v.height=h;f(v.getContext('2d'));const t=new T.CanvasTexture(v);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;if(rep){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rep,rep)}return t};
const texC={},floorTex=r=>texC[r]||(texC[r]=r==1?
 /* banyo: krem karolar, köşelerinde küçük mavi baklavalar */
 cvT(1024,1024,x=>{x.fillStyle='#a9c0c6';x.fillRect(0,0,1024,1024);const n=8,s=128,A=['#f4f3ec','#eceee8','#f8f6f0'];for(let i=0;i<n;i++)for(let j=0;j<n;j++){x.fillStyle=A[(i*5+j*3)%3];x.beginPath();x.roundRect(i*s+3,j*s+3,s-6,s-6,9);x.fill();x.strokeStyle='#ffffffaa';x.lineWidth=4;x.beginPath();x.moveTo(i*s+14,j*s+9);x.lineTo(i*s+s-14,j*s+9);x.stroke()}
  for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){for(const [k,c] of [[31,'#a9c0c6'],[26,(i+j)%2?'#6fb3c4':'#8cc6cf']]){x.fillStyle=c;x.beginPath();x.moveTo(i*s,j*s-k);x.lineTo(i*s+k,j*s);x.lineTo(i*s,j*s+k);x.lineTo(i*s-k,j*s);x.fill()}}}):r==3?
 /* çalışma odası: koyu ceviz, dama dizilmiş parke */
 cvT(1024,1024,x=>{let z=11;const R=()=>(z=(z*16807)%2147483647)/2147483647,s=256,T0=['#a9744a','#9f6b43','#b37d51','#a67047','#96643f'];for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++){const d=(i+j)%2,a=i*s+(d?k*64:0),b=j*s+(d?0:k*64),w=d?64:s,h=d?s:64;x.fillStyle='#5f3d26';x.fillRect(a,b,w,h);x.fillStyle=T0[R()*5|0];x.beginPath();x.roundRect(a+2,b+2,w-4,h-4,5);x.fill();x.strokeStyle='#6b442a40';x.lineWidth=2;for(let q=0;q<5;q++){const u=8+R()*48,v=R()*6;x.beginPath();if(d){x.moveTo(a+u,b+8);x.quadraticCurveTo(a+u+v,b+s/2,a+u,b+s-8)}else{x.moveTo(a+8,b+u);x.quadraticCurveTo(a+s/2,b+u+v,a+s-8,b+u)}x.stroke()}x.strokeStyle='#ffe2bd30';x.lineWidth=3;x.beginPath();x.moveTo(a+6,b+5);x.lineTo(a+w-6,b+5);x.stroke()}}):r==4?
 /* garaj: beton, geniş derzler ve soluk lekeler */
 cvT(1024,1024,x=>{x.fillStyle='#bdb9ae';x.fillRect(0,0,1024,1024);let z=5;const R=()=>(z=(z*16807)%2147483647)/2147483647;for(let i=0;i<2;i++)for(let j=0;j<2;j++){x.fillStyle=(i+j)%2?'#c4c0b5':'#b8b4a9';x.fillRect(i*512,j*512,512,512)}
  for(let i=0;i<2600;i++){x.fillStyle=['#a8a49a55','#d2cec455','#9c988e44'][i%3];x.beginPath();x.arc(R()*1024,R()*1024,1+R()*2.6,0,7);x.fill()}for(let i=0;i<7;i++){const a=120+R()*780,b=120+R()*780,k=30+R()*60,g=x.createRadialGradient(a,b,4,a,b,k);g.addColorStop(0,'#8d897f3c');g.addColorStop(1,'#8d897f00');x.fillStyle=g;x.fillRect(a-k,b-k,k*2,k*2)}
  x.strokeStyle='#8f8b81';x.lineWidth=9;for(const q of [0,512,1024]){x.beginPath();x.moveTo(q,0);x.lineTo(q,1024);x.moveTo(0,q);x.lineTo(1024,q);x.stroke()}x.strokeStyle='#dad6cb';x.lineWidth=3;for(const q of [7,519]){x.beginPath();x.moveTo(q,0);x.lineTo(q,1024);x.moveTo(0,q);x.lineTo(1024,q);x.stroke()}
  x.strokeStyle='#8f8b8199';x.lineWidth=3;for(const [a,b] of [[640,90],[180,700]]){x.beginPath();x.moveTo(a,b);let p=a,q=b;for(let i=0;i<7;i++)x.lineTo(p+=R()*34,q+=(R()-.35)*40);x.stroke()}}):r==2?
 /* mutfak: krem ve yeşil karo, derzli */
 cvT(1024,1024,x=>{x.fillStyle='#b9a68c';x.fillRect(0,0,1024,1024);const n=8,s=128,A=['#f7ead0','#f2e2c4','#faf0da'],B=['#8fc4b4','#86bcac','#9acdbd'];for(let i=0;i<n;i++)for(let j=0;j<n;j++){x.fillStyle=((i+j)%2?B:A)[(i*5+j*3)%3];x.beginPath();x.roundRect(i*s+4,j*s+4,s-8,s-8,12);x.fill();x.strokeStyle='#ffffff66';x.lineWidth=4;x.beginPath();x.moveTo(i*s+16,j*s+10);x.lineTo(i*s+s-16,j*s+10);x.moveTo(i*s+10,j*s+16);x.lineTo(i*s+10,j*s+s-16);x.stroke();x.strokeStyle='#5a3a2222';x.beginPath();x.moveTo(i*s+16,j*s+s-10);x.lineTo(i*s+s-14,j*s+s-10);x.lineTo(i*s+s-10,j*s+16);x.stroke()}}):
 /* bahçe: biçilmiş çim şeritleri ve kısa ot çizgileri */
 cvT(1024,1024,x=>{for(let i=0;i<4;i++){x.fillStyle=i%2?'#79b84c':'#6aa943';x.fillRect(0,i*256,1024,256)}let z=7;const R=()=>(z=(z*16807)%2147483647)/2147483647;for(let i=0;i<5200;i++){const a=R()*1024,b=R()*1024,l=7+R()*13;x.strokeStyle=['#5b963a88','#8cca5c88','#a2d86c66','#4f883377'][i%4];x.lineWidth=2+R()*1.6;x.beginPath();x.moveTo(a,b);x.lineTo(a+(R()-.5)*7,b-l);x.stroke()}for(let i=0;i<46;i++){const a=R()*1024,b=R()*1024;for(let j=0;j<5;j++){x.fillStyle='#fffdf0';x.beginPath();x.arc(a+Math.cos(j*1.257)*5,b+Math.sin(j*1.257)*5,3.6,0,7);x.fill()}x.fillStyle='#ffc531';x.beginPath();x.arc(a,b,3.4,0,7);x.fill()}}));
const plane=(r,w,h,tile)=>{const g=new T.PlaneGeometry(w,h),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*w/tile,u.getY(i)*h/tile);const t=floorTex(r);t.wrapS=t.wrapT=T.RepeatWrapping;const m=new T.Mesh(g,surf({map:t,specular:0x222222,shininess:[0,40,40,18,8,4][r],roughness:[0,.4,.34,.55,.8,.95][r]}));m.rotation.x=-PI/2;m.receiveShadow=true;return m};
const check=cvT(512,512,x=>{x.fillStyle='#fff3dc';x.fillRect(0,0,512,512);for(let i=0;i<8;i++){x.fillStyle='#e8705a88';if(i%2)x.fillRect(i*64,0,64,512);if(i%2)x.fillRect(0,i*64,512,64)}x.strokeStyle='#d9533f';x.lineWidth=16;x.strokeRect(8,8,496,496)});
const rug=(o,x,z,n,pal,k=1)=>{const m=haliM(n,pal,k);m.position.x=x;m.position.z=z;o.add(m)};
const kPal=(i,n)=>i==n-1?0xd8c3a2:i==n-4?0xc6ab89:i>5?0xbb9e80:i==5?0xd8c3a2:0xc5a98a; /* halılar soluk: zeminle yakın ton, geri planda kalsın */
const blanket=(w)=>{const g=rb(w,.12,w,.05,1),gp=g.attributes.position,gu=g.attributes.uv;for(let i=0;i<gp.count;i++)gu.setXY(i,gp.getX(i)/w+.5,gp.getZ(i)/w+.5);const m=new T.Mesh(g,surf({map:check,bumpMap:yt,bumpScale:.6,roughness:.92,specular:0x0c0c0c,shininess:4}));m.receiveShadow=true;return m};
/* eşyalar: [parça listesi], tabanı yerde, orta noktası sıfırda */
const KT=[0xf0563f,0xfff0d2,0x1c7f7c,0xf2c079,0x3d6fb4,0x7fae6a],P={
 /* --- banyo --- */
 kuvet:()=>[[rb(9.4,3,4.4,1.3),0xfdfbf4,[0,2.2,0]],[rb(9.9,.5,4.9,.24),0xffffff,[0,3.6,0]],[rb(8.6,.3,3.6,.14),0x9fdcea,[0,3.78,0]],...[[-3.4,1.5],[3.4,1.5],[-3.4,-1.5],[3.4,-1.5]].map(([x,z])=>[SS,0xe0a93a,[x,.42,z],[.5,.45,.5]]),
  ...[[-3.2,.5,.8],[-2.4,-.5,1],[-1.5,.6,.75],[-.6,-.4,.9],[.4,.7,.65],[1.2,-.6,.75],[-3.4,-.8,.6],[2.1,.7,.5],[-1.9,1.2,.5]].map(([x,z,k])=>[SS,0xffffff,[x,4+k*.18,z],[k,k*.75,k]]),
  [cyl,0xe3ecf2,[4.35,4.9,0],[.17,2.6,.17]],[tor(.55,.16),0xe3ecf2,[3.8,6.1,0]],...[-1,1].map(d=>[SS,0xf0563f,[4.35,4.2,d*.75],[.24,.24,.24]])],
 ordek:()=>[[SS,0xffc531,[0,.62,0],[.85,.62,1]],[SS,0xffc531,[0,1.45,.42],.56],[SS,0xffb01f,[0,.85,-.95],[.4,.36,.36]],[SS,0xf0762f,[0,1.36,.98],[.28,.13,.26]],...[-1,1].flatMap(d=>[[SS,DK,[d*.24,1.6,.86],[.1,.12,.07]],[SS,0xffffff,[d*.24+.03,1.65,.92],.035],[SS,0xffb01f,[d*.78,.72,-.1],[.18,.34,.52]]])],
 lavabo:()=>[[rb(5.4,3.3,3,.2),0x7fbcc4,[0,1.75,0]],...[-1,1].flatMap(d=>[[rb(2.4,2.5,.14,.07),0x9ed2d6,[d*1.28,1.7,1.52]],[SS,0xe0a93a,[d*.35,1.9,1.66],.14]]),[rb(5.8,.5,3.4,.2),0xfdfbf4,[0,3.65,0]],[SS,0xffffff,[0,3.85,.1],[1.5,.35,1.1]],[SS,0x9fdcea,[0,4.02,.1],[1.2,.2,.85]],[cyl,0xe3ecf2,[0,4.5,-1.15],[.13,1.3,.13]],[tor(.42,.12),0xe3ecf2,[0,5.1,-.75],1,[0,PI/2,0]],[cyl,0xf39ab0,[1.95,4.35,-.6],[.34,.9,.34]],[cyl,0xfff3dc,[1.95,4.95,-.6],[.13,.4,.13]],[cyl,0xffc531,[-2,4.25,-.6],[.4,.7,.4]],...[0,1].map(i=>[cyl,[0xf0563f,0x3d8fd0][i],[-2.1+i*.25,4.9,-.6],[.07,1.2,.07],[0,0,.2-i*.4]])],
 ayna:()=>[[rb(4.4,5,.35,.17),0xe0a93a,[0,0,0]],[rb(3.8,4.4,.2,.1),0xd8f1f5,[0,0,.16]],[rb(.35,3.2,.06,.03),0xffffff,[-.7,.2,.28],1,[0,0,-.45]],[rb(.16,2.2,.06,.03),0xffffff,[-.1,-.3,.28],1,[0,0,-.45]]],
 klozet:()=>[[rb(2.7,2.9,1.3,.35),0xfdfbf4,[0,3.4,-1.2]],[rb(2.95,.4,1.55,.18),0xffffff,[0,5,-1.2]],[SS,0xe3ecf2,[0,5.25,-1.2],[.32,.14,.32]],[taper(1.15,.85,1.8),0xfdfbf4,[0,.9,.1]],[SS,0xfdfbf4,[0,1.75,.5],[1.4,.7,1.7]],[tor(1.05,.26),0x7fbcc4,[0,2.25,.55],[1.1,1.35,1],[PI/2,0,0]],[SS,0x9fdcea,[0,2.1,.55],[1,.16,1.25]]],
 havluluk:()=>[...[-1,1].map(d=>[cyl,0xc98650,[d*1.5,3.4,0],[.15,6.8,.15]]),...[1.4,3.2,5,6.5].map(y=>[cyl,0xc98650,[0,y,0],[.12,3,.12],[0,0,PI/2]]),[rb(2.2,2.7,.5,.2),0xf0705a,[0,3.8,.05]],[rb(2.24,.35,.54,.12),0xfff0d2,[0,2.9,.05]],[rb(1.9,1.7,.46,.2),0xfff3dc,[.1,5.75,.05]],...[-1,1].map(d=>[rb(.5,.3,1.8,.12),0xa9683d,[d*1.5,.15,0]])],
 sepet:()=>[[taper(1.55,1.25,2.9),0xe0b678,[0,1.45,0]],...[.6,1.3,2].map(y=>[tor(1.28+y*.1,.09),0xc98f4c,[0,y,0],1,[PI/2,0,0]]),[tor(1.56,.17),0xc98f4c,[0,2.9,0],1,[PI/2,0,0]],[SS,0x7fbcc4,[-.4,3.05,.2],[.95,.6,.9]],[SS,0xf0705a,[.6,3,-.3],[.8,.55,.8]],[rb(.8,1.5,.24,.1),0xfff3dc,[.9,2.4,1.25],1,[-.12,.55,.1]]],
 kagit:()=>[[cyl,0xffffff,[0,.75,0],[.75,1.5,.75],[0,0,PI/2]],...[-1,1].map(d=>[cyl,0xc9a27a,[d*.76,.75,0],[.28,.04,.28],[0,0,PI/2]]),[rb(1.46,.07,2.6,.03),0xf6f4ee,[0,.08,1.3]]],
 sabun:()=>[[rb(1.9,.35,1.3,.16),0x7fbcc4,[0,.2,0]],[rb(1.5,.6,.95,.26),0xf6a0b4,[0,.6,0]],...[[.6,1,.3,.3],[.2,1.1,-.2,.22],[-.4,1,.25,.26],[.95,.7,-.3,.2]].map(([x,y,z,k])=>[SS,0xffffff,[x,y,z],k])],
 sampuan:()=>[[rb(1.2,2.2,.9,.32),0x7fae6a,[0,1.1,0]],[cyl,0xfff3dc,[0,2.4,0],[.35,.5,.35]],[rb(.75,.8,.08,.04),0xfff3dc,[0,1.1,.46]],[rb(1.05,1.7,.85,.3),0xf39ab0,[1.35,.85,.35]],[cyl,0xffffff,[1.35,1.9,.35],[.28,.45,.28]]],
 /* --- çalışma odası --- */
 masa:()=>[[rb(11.4,.5,4.6,.2),0xa9683d,[0,3.85,0]],...[-1,1].flatMap(d=>[[rb(2.8,3.5,4,.18),0x8a4f2c,[d*4.1,1.85,0]],...[0,1,2].flatMap(i=>[[rb(2.4,.92,.14,.06),0xb9753f,[d*4.1,.8+i*1.07,2.04]],[SS,0xe0a93a,[d*4.1,.8+i*1.07,2.16],.13]])]),[rb(5.6,1.9,.24,.1),0x8a4f2c,[0,2.6,-1.6]],
  /* bilgisayar, defter, kupa, kalemlik */[rb(3.4,2.2,.24,.12),0x3a3f4a,[0,5.55,-.9],1,[-.14,0,0]],[rb(3.05,1.85,.08,.04),0x9edbe8,[0,5.56,-.75],1,[-.14,0,0]],[SS,0xfff3dc,[0,5.45,-.7],[.42,.36,.05]],...[-.25,.25].map(d=>[cone,0xfff3dc,[d,5.8,-.72],[.14,.26,.05]]),[rb(3.4,.2,1.8,.09),0xaeb8c2,[0,4.2,.5]],[rb(2.9,.06,1.1,.03),0x3a3f4a,[0,4.33,.4]],[rb(1.7,.24,1.3,.08),0xf0563f,[2.9,4.22,.7],1,[0,.25,0]],[rb(1.55,.1,1.15,.04),0xfffaee,[2.95,4.38,.72],1,[0,.25,0]],
  [cyl,0x1c7f7c,[-2.7,4.6,.8],[.42,.95,.42]],[tor(.28,.08),0x1c7f7c,[-3.15,4.6,.8]],[cyl,0x5a3a26,[-2.7,5.05,.8],[.35,.06,.35]],[cyl,0xf2c079,[4.5,4.7,-.6],[.45,1.1,.45]],...[0,1,2].map(i=>[cyl,[0xf0563f,0x3d6fb4,0x4d9a4a][i],[4.3+i*.2,5.5,-.6],[.08,1.3,.08],[0,0,.15-i*.15]]),
  /* masa lambası */[cyl,0x2a9088,[-4.4,4.2,-.6],[.8,.22,.8]],[cyl,0xe0a93a,[-4.2,5.2,-.6],[.09,2,.09],[0,0,-.25]],[cyl,0xe0a93a,[-3.6,6.55,-.5],[.09,1.7,.09],[0,0,-1]],[taper(.35,.95,1.05),0x2a9088,[-2.9,6.75,-.4],1,[0,0,.35]],[SS,0xfff0a8,[-2.75,6.3,-.4],[.5,.3,.5]]],
 raf:(w=8,h=9.6)=>[[cube,0x6d4128,[0,h/2,-.9],[w,h,.3]],...[-1,1].map(d=>[rb(.45,h+.2,2.4,.12),0x8a4f2c,[d*w/2,h/2,0]]),...Array.from({length:4},(_,i)=>[rb(w+.3,.36,2.5,.12),0x9a5c34,[0,.25+i*(h-.4)/3,0]]),
  ...Array.from({length:3},(_,i)=>Array.from({length:Math.floor((w-1.2)/.78)},(_,j)=>{const q=i*7+j*3,hh=1.55+q%4*.24;return j==(i*3+2)%8?null:[rb(.62,hh,1.45,.08),KT[q%6],[-w/2+.85+j*.78,.45+i*(h-.4)/3+hh/2,.15],1,[0,0,q%9==4?.16:0]]}).filter(Boolean)).flat(),[SS,0x4d9a4a,[w*.28,h+.95,0],[.75,.8,.7]],[taper(.55,.42,.75),0xf0705a,[w*.28,h+.45,0]]],
 kure:()=>[[cyl,0x8a4f2c,[0,.18,0],[1,.36,1]],[cyl,0xe0a93a,[0,.9,0],[.13,1.2,.13]],[tor(1.5,.1),0xe0a93a,[0,2.75,0],1,[0,0,.4]],[SS,0x5fb0d0,[0,2.75,0],1.3],...[[.6,.6,1],[-.7,.1,.95],[.2,-.7,1],[-.3,.95,.6],[.95,-.2,.6]].map(([x,y,z],i)=>{const l=Math.hypot(x,y,z);return[SS,i%2?0x7fae6a:0x8fbf72,[x/l*1.08,2.75+y/l*1.08,z/l*1.08],[.5,.4,.36]]})],
 koltuk:()=>[...[0,1,2,3,4].map(i=>[rb(.3,.24,1.7,.1),0x3a3f4a,[Math.sin(i*1.257)*.75,.38,Math.cos(i*1.257)*.75],1,[0,i*1.257,0]]),...[0,1,2,3,4].map(i=>[SS,0x2a2028,[Math.sin(i*1.257)*1.5,.24,Math.cos(i*1.257)*1.5],.25]),[cyl,0x9aa3ad,[0,1.4,0],[.2,2,.2]],[rb(3,.75,2.9,.34),0x2f7f78,[0,2.7,0]],[rb(2.8,3.4,.7,.32),0x2a9088,[0,5,-1.25],1,[-.1,0,0]],...[-1,1].map(d=>[rb(.35,.3,1.9,.13),0x3a3f4a,[d*1.65,3.8,-.1]])],
 kitaplar:(k=4)=>Array.from({length:k},(_,i)=>[[rb(2.5-i*.16,.5,1.8,.1),KT[(i*2+k)%6],[(i%2?.12:-.1),.27+i*.52,0],1,[0,i%2?.18:-.12,0]],[rb(2.3-i*.16,.34,1.72,.05),0xfffaee,[(i%2?.2:-.02),.27+i*.52,.09],1,[0,i%2?.18:-.12,0]]]).flat(),
 kursunkalem:()=>[[cyl,0xffc531,[0,.36,0],[.34,4.2,.34],[0,0,PI/2]],[cone8,0xf2d6a8,[2.5,.36,0],[.34,.8,.34],[0,0,-PI/2]],[cone8,0x2a2028,[2.8,.36,0],[.12,.28,.12],[0,0,-PI/2]],[cyl,0xaeb8c2,[-2.2,.36,0],[.36,.4,.36],[0,0,PI/2]],[cyl,0xf39ab0,[-2.6,.36,0],[.34,.5,.34],[0,0,PI/2]]],
 kagitlar:()=>[...[[0,0,.62],[1.3,.5,.5],[-.9,.9,.44]].map(([x,z,k],i)=>[new T.IcosahedronGeometry(1,1),i%2?0xf2ead6:0xfffaee,[x,k*.85,z],[k,k*.9,k],[i,i*2,0]]),[rb(1.9,.05,2.5,.02),0xfffaee,[.4,.06,-1.3],1,[0,.4,0]],...[0,1,2,3].map(i=>[rb(1.3,.03,.09,.01),0x9db4c8,[.4-Math.sin(.4)*(i*.4-.6),.1,-1.3+(i*.4-.6)],1,[0,.4,0]])],
 copk:()=>[[taper(1.25,.95,2.4),0x6b7f8c,[0,1.2,0]],[tor(1.25,.12),0x4f616d,[0,2.4,0],1,[PI/2,0,0]],...[[-.3,.2,.6],[.5,-.2,.5],[.1,.55,.42]].map(([x,z,k])=>[new T.IcosahedronGeometry(1,1),0xfffaee,[x,2.55,z],k])],
 /* --- garaj --- */
 araba:()=>[[rb(7.4,2.1,6.6,.75),0xf0705a,[0,1.95,0]],[rb(6,2.3,3.9,.85),0xf6cfa0,[0,3.75,-1]],[rb(5.2,1.35,.3,.14),0x9edbe8,[0,3.85,.95],1,[-.18,0,0]],[rb(.16,1.1,.1,.04),0xffffff,[-1.3,3.95,1.13],1,[-.18,0,-.4]],[rb(7.7,.6,.7,.27),0xe8edf2,[0,1.25,3.3]],[rb(3,.75,.24,.11),0x3a3f4a,[0,2,3.3]],...[-.9,-.3,.3,.9].map(x=>[rb(.14,.6,.1,.04),0xe8edf2,[x,2,3.45]]),...[-1,1].flatMap(d=>[[SS,0xe8edf2,[d*2.65,2.15,3.15],[.75,.75,.4]],[SS,0xfff0a8,[d*2.65,2.15,3.38],[.58,.58,.3]],[cyl,0x23252d,[d*3.35,.95,2],[1,.8,1],[0,0,PI/2]],[cyl,0xe8edf2,[d*3.78,.95,2],[.5,.1,.5],[0,0,PI/2]],[cyl,0x23252d,[d*3.35,.95,-2],[1,.8,1],[0,0,PI/2]],[SS,0xf0705a,[d*3.95,3.3,.9],[.4,.32,.25]]])],
 tezgah2:(w=8)=>[[rb(w,.5,3.4,.16),0xc98650,[0,3.7,0]],...[-1,1].flatMap(d=>[-1,1].map(z=>[rb(.5,3.5,.5,.12),0x9a5c34,[d*(w/2-.5),1.75,z*1.2]])),[rb(w-.8,.3,2.6,.1),0xb9753f,[0,1.1,0]],[rb(1.7,1.2,1.7,.16),0xd2a06a,[-w*.25,1.85,0]],[rb(1.3,.9,1.4,.14),0x3d6fb4,[w*.18,1.7,.1]],
  /* mengene, çekiç */[rb(1.1,.6,1,.14),0x3d6fb4,[w/2-1.3,4.25,.3]],[rb(.3,.9,1.1,.09),0x5c86c4,[w/2-1.75,4.7,.3]],[rb(.3,.9,1.1,.09),0x5c86c4,[w/2-.85,4.7,.3]],[cyl,0xaeb8c2,[w/2-1.3,4.4,1.1],[.09,1.3,.09],[PI/2,0,0]],[cyl,0xa9683d,[-w*.1,4.08,.5],[.13,1.9,.13],[0,.4,PI/2]],[rb(.45,.42,1.1,.1),0x7d8894,[-w*.1+.9,4.15,.12],1,[0,.4,0]]],
 takim:()=>[[rb(3.2,1.5,1.7,.2),0xe0382c,[0,.8,0]],[rb(3.3,.35,1.8,.13),0xb8281e,[0,1.55,0]],[rb(.7,.35,.12,.05),0xe8edf2,[0,1.3,.92]],...[-1,1].map(d=>[cyl,0x3a3f4a,[d*.8,2.05,0],[.1,.8,.1]]),[cyl,0x3a3f4a,[0,2.45,0],[.16,1.8,.16],[0,0,PI/2]]],
 lastik:(n=3)=>Array.from({length:n},(_,i)=>[[tor(1.25,.5),i%2?0x33363f:0x2a2c34,[(i%2)*.14,.5+i*.92,0],1,[PI/2,0,0]],[tor(1.25,.12),0x4b4f5a,[(i%2)*.14,.98+i*.92,0],1,[PI/2,0,0]]]).flat(),
 koni:()=>[[rb(2,.28,2,.1),0xf0762f,[0,.14,0]],[taper(.18,.78,2.5),0xf0762f,[0,1.5,0]],[taper(.42,.55,.55),0xfffaee,[0,1.55,0],1.03]],
 boya:()=>[...[[0,0,0xf0563f],[1.5,.5,0x3d8fd0],[.6,-1.2,0xffc531]].flatMap(([x,z,c])=>[[cyl,0xc9d1d8,[x,.7,z],[.7,1.4,.7]],[cyl,c,[x,.72,z],[.715,.7,.715]],[cyl,c,[x,1.41,z],[.6,.05,.6]],[tor(.7,.06),0x9aa3ad,[x,1.4,z],1,[PI/2,0,0]]])],
 kutular:()=>[[rb(3,2.4,2.8,.1),0xd2a06a,[0,1.2,0]],[rb(.5,2.42,2.84,.04),0xe8c894,[0,1.2,0]],[rb(2.2,1.7,2,.1),0xc48f58,[-.2,3.25,.1],1,[0,.3,0]],[rb(.4,1.72,2.04,.04),0xe0b678,[-.2,3.25,.1],1,[0,.3,0]],[rb(1.7,1.4,1.7,.1),0xdcae7a,[2.5,.7,.6],1,[0,-.3,0]]],
 pano:(w=9)=>[[rb(w,4.6,.3,.12),0xd9a066,[0,0,0]],[rb(w-.5,4.1,.1,.04),0xeec48c,[0,0,.16]],
  /* anahtar, testere, tornavida, pense */[rb(.34,2.2,.16,.07),0x9aa3ad,[-w*.36,0,.32]],[tor(.36,.15),0x9aa3ad,[-w*.36,1.25,.32]],[tor(.36,.15),0x9aa3ad,[-w*.36,-1.25,.32]],[rb(2.4,.95,.1,.04),0xc9d1d8,[-w*.08,.5,.32],1,[0,0,-.1]],[rb(.85,1.15,.26,.12),0xf0563f,[-w*.08-1.5,.7,.34],1,[0,0,-.1]],[cyl,0xffc531,[w*.2,.85,.36],[.24,1.1,.24]],[cyl,0xaeb8c2,[w*.2,-.35,.36],[.09,1.4,.09]],[cyl,0xf0563f,[w*.3,.85,.36],[.24,1.1,.24]],[cyl,0xaeb8c2,[w*.3,-.35,.36],[.09,1.4,.09]],[tor(.62,.16),0x3d8fd0,[w*.41,.2,.36]],[rb(1.8,.3,.18,.08),0xa9683d,[-w*.08,-1.3,.32]],[rb(.4,.9,.35,.1),0x7d8894,[-w*.08+.8,-1.3,.36]]],
 /* --- mutfak ve bahçe --- */
 tezgah:(w,c=0xf3e6cc)=>[[rb(w,3.4,3.2,.15),c,[0,2,0]],[rb(w-.3,.5,2.9,.1),0x6a4630,[0,.25,-.1]],[rb(w+.3,.42,3.7,.14),0xb9753f,[0,3.9,.05]],...Array.from({length:Math.max(1,Math.round(w/2.6))},(_,i,n=Math.max(1,Math.round(w/2.6)))=>{const u=w/n,x=-w/2+u*(i+.5);return[[rb(u-.3,2.3,.16,.07),0xfffaee,[x,1.75,1.62]],[rb(u-.3,.6,.16,.07),0xfffaee,[x,3.3,1.62]],[SS,0xd9822b,[x+u*.28,2.4,1.78],.12],[SS,0xd9822b,[x,3.3,1.78],.12]]}).flat()],
 ocak:()=>[[rb(4.6,3.9,3.4,.22),0xf0563f,[0,2,0]],[rb(3.5,1.9,.16,.12),0x2a2028,[0,1.7,1.7]],[rb(2.9,1.3,.18,.1),0xffa53c,[0,1.65,1.72]],[cyl,0xe3ecf2,[0,2.95,1.92],[.09,3.2,.09],[0,0,PI/2]],...[-1.5,-.5,.5,1.5].map(x=>[cyl,0xfff0d2,[x,3.5,1.76],[.2,.18,.2],[PI/2,0,0]]),[rb(4.7,.25,3.5,.1),0x3a3f4a,[0,4.05,0]],...[[-1.1,-.75],[1.1,-.75],[-1.1,.8],[1.1,.8]].map(([x,z])=>[tor(.6,.08),0x15171c,[x,4.2,z],1,[PI/2,0,0]]),[taper(.95,.85,1.1),0x3d6fb4,[1.1,4.8,-.6]],[dome,0xdfe6ec,[1.1,5.35,-.6],[.95,.4,.95]],[SS,0x2a2028,[1.1,5.8,-.6],.16],...[-1,1].map(d=>[tor(.2,.06),0x2a2028,[1.1+d*1.05,5.05,-.6],1,[PI/2,0,0]]),[SS,0xf2f4f6,[-1.1,4.65,-.6],[.85,.6,.85]],[cyl,0xf2f4f6,[-.2,4.9,-.6],[.14,.7,.14],[0,0,-1]],[tor(.5,.08),0x2a2028,[-1.1,5.15,-.6]]],
 dolap:()=>[[rb(4.8,9.6,4,.5),0x8ed0c6,[0,4.95,0]],[rb(4.86,.12,4.06,.05),0x5fa89d,[0,6.4,0]],[rb(.24,2.2,.3,.1),0xf4f7f8,[-1.75,4.8,2.15]],[rb(.24,1.4,.3,.1),0xf4f7f8,[-1.75,7.5,2.15]],[rb(1,1.2,.08,.03),0xfffaee,[.5,4.9,2.03],1,[0,0,.08]],[SS,0xf0563f,[.5,5.45,2.1],.14],[SS,0xffc531,[1.4,7.8,2.05],[.3,.3,.08]],[cone,0x3d6fb4,[-.2,7.6,2.05],[.28,.4,.08]]],
 cop:()=>[[taper(1.35,1.1,3),0x7d8894,[0,1.5,0]],[tor(1.33,.12),0x5c6672,[0,3,0],1,[PI/2,0,0]],[dome,0x9aa5b1,[0,3.05,0],[1.32,.7,1.32]],[SS,0x2a2028,[0,3.8,0],[.26,.16,.26]],[SS,0xffc531,[.7,.25,1.5],[.7,.12,.22],[0,.6,0]],[SS,0xffc531,[1.1,.3,1.35],[.5,.12,.2],[0,1.5,0]]],
 sandalye:()=>[...[[-1,-1],[1,-1],[-1,1],[1,1]].map(([x,z])=>[taper(.2,.14,3),0xa9683d,[x*1.05,1.5,z*1.05]]),[rb(2.7,.4,2.7,.16),0xc98650,[0,3.1,0]],[rb(2.4,.3,2.4,.14),0xf0705a,[0,3.38,0]],...[-1,1].map(d=>[taper(.17,.2,3.4),0xa9683d,[d*1.05,4.8,-1.15]]),...[0,1].map(i=>[rb(2.3,.5,.2,.09),0xc98650,[0,5.2+i*.9,-1.15]])],
 elma:(c=0xe0382c)=>[[SS,c,[0,.62,0],[.72,.64,.72]],[cyl,0x5a3a26,[0,1.3,0],[.05,.4,.05],[0,0,.2]],[SS,0x4d9a4a,[.25,1.4,0],[.28,.06,.14],[0,0,.4]]],
 sut:()=>[[rb(1.5,2.4,1.5,.12),0xfffaee,[0,1.2,0]],[rb(1.52,.8,1.52,.1),0x3d8fd0,[0,.9,0]],[cone,0xfffaee,[0,2.75,0],[1.05,.8,1.05],[0,PI/4,0]],[rb(1.4,.4,.14,.05),0xf0563f,[0,3.2,0]]],
 oklava:()=>[[cyl,0xd9a066,[0,.42,0],[.42,3.4,.42],[0,0,PI/2]],...[-1,1].flatMap(d=>[[cyl,0xa9683d,[d*2.05,.42,0],[.16,.8,.16],[0,0,PI/2]],[SS,0xa9683d,[d*2.45,.42,0],.22]])],
 agac:()=>[[taper(.8,1.25,6),0x7a5233,[0,3,0]],[cyl,0x7a5233,[1.3,5.4,0],[.35,2.6,.35],[0,0,-.9]],...[[0,8.6,0,3.3],[2.4,7.4,.6,2.2],[-2.3,7.6,-.4,2.4],[.4,7,2,2.1],[-.4,10.2,-.6,2.2]].map(([x,y,z,r],i)=>[SS,[0x4d9a45,0x3f8a3d,0x5aa84e][i%3],[x,y,z],[r,r*.85,r]]),...[[1.6,7.6,2.4],[-1.8,7,1.8],[.4,8.6,3],[3.6,6.7,1.8],[-3,8.2,1.4]].map(([x,y,z])=>[SS,0xe0382c,[x,y,z],.34])],
 cali:()=>[...[[0,1.1,0,1.5],[1.4,.9,.3,1.1],[-1.4,.95,.1,1.2],[.4,1.7,-.4,1]].map(([x,y,z,r],i)=>[SS,i%2?0x3f8a3d:0x4d9a45,[x,y,z],[r,r*.9,r]]),...[0,1,2,3,4,5,6].map(i=>[SS,[0xf6a0b4,0xfff3dc,0xffc531][i%3],[Math.cos(i*2.1)*1.5,1+i%3*.5,1+Math.sin(i*1.7)*.4],.2])],
 cicek:(c=0xf0563f)=>[...[[0,0],[.8,.4],[-.7,.5],[.2,-.7],[-.5,-.5]].flatMap(([x,z],i)=>[[cyl,0x3f8a3d,[x,.6,z],[.06,1.2,.06]],...[0,1,2,3,4,5].map(j=>[SS,i%2?c:0xfff3dc,[x+Math.cos(j*1.047)*.26,1.25,z+Math.sin(j*1.047)*.26],[.19,.08,.19]]),[SS,0xffc531,[x,1.3,z],[.17,.12,.17]],[SS,0x4d9a45,[x+.2,.35,z],[.3,.06,.13],[0,i,.5]]])],
 cit:n=>[...Array.from({length:n},(_,i)=>{const x=(i-(n-1)/2)*1.55;return[[rb(1.2,4.2,.3,.1),i%5==2?0xf0dfbe:0xfff3dc,[x,2.1,0]],[cone,i%5==2?0xf0dfbe:0xfff3dc,[x,4.45,0],[.8,.6,.2],[0,PI/4,0]]]}).flat(),[rb(n*1.55,.4,.25,.08),0xe6d2ab,[0,1.1,-.25]],[rb(n*1.55,.4,.25,.08),0xe6d2ab,[0,3.2,-.25]]],
 kulube:()=>[[rb(4.4,3.2,4,.15),0xc98650,[0,1.6,0]],[SS,0x3a241a,[0,1.35,1.75],[1.05,1.35,.4]],[tor(1.08,.14),0xfff0d2,[0,1.4,2.02],[1,1.2,1]],...[-1,1].map(d=>[rb(3.4,.35,5,.12),0xd9533f,[d*1.25,4,0],1,[0,0,d*-.72]]),[rb(1.7,.5,.14,.06),0xfff0d2,[0,3.1,2.05]]],
 sulama:()=>[[taper(1.1,1.2,1.7),0x3d8fd0,[0,.9,0]],[tor(1.1,.1),0x2f6fa8,[0,1.75,0],1,[PI/2,0,0]],[cyl,0x3d8fd0,[1.7,1.4,0],[.18,2,.18],[0,0,-.95]],[cyl,0xffc531,[2.6,2.05,0],[.5,.3,.5],[0,0,-.95]],[tor(.85,.12),0x2f6fa8,[-.9,1.4,0]]],
 tas:()=>[...[[0,0,1.1],[1.6,.4,.8],[-1.3,.6,.7]].map(([x,z,r])=>[SS,0xa9b0b4,[x,r*.3,z],[r,r*.6,r*.85]])],
 mantar:()=>[...[[0,0,1],[1,.3,.65]].flatMap(([x,z,k])=>[[cyl,0xfff3dc,[x,.5*k,z],[.28*k,1*k,.28*k]],[dome,0xe0382c,[x,.9*k,z],[.85*k,.7*k,.85*k]],...[0,1,2,3].map(i=>[SS,0xfffaee,[x+Math.cos(i*1.6)*.5*k,1.38*k,z+Math.sin(i*1.6)*.5*k],.13*k])])]
};
const place=(o,parts,x,z,ry=0,k=1)=>{const m=mk(phys(geo(parts),'room'));m.position.set(x,0,z);m.rotation.y=ry;m.scale.setScalar(k);o.add(m);return m};
const duvar=(alt,ust,cizgi,h=5.6)=>[[cube,ust,[0,7,-19],[80,14,1]],[cube,alt,[0,h/2,-18.45],[80,h,.14]],[rb(80,.5,.5,.14),cizgi,[0,h,-18.35]],[cube,cizgi,[0,.35,-18.35],[80,.7,.3]]];
/* soluk halılar: her odada zemine yakın ton, geri planda */
const bPal=(i,n)=>i==n-1?0xdfe8e2:i==n-4?0xa9c8c8:i>5?0xbcd4d2:i==5?0xdfe8e2:0xaccbcb,cPal=(i,n)=>i==n-1?0xd9c9a4:i==n-4?0x7f9284:i>5?0x95a596:i==5?0xd9c9a4:0x8b9d8e,gPal=(i,n)=>i==n-1?0xd8cfbd:i==n-4?0x8f9aa6:i>5?0xa3adb6:i==5?0xd8cfbd:0x98a3ad;
const ROOM=[()=>SAL,
 /* banyo */
 ()=>{const o=new T.Group();o.add(plane(1,90,90,15));rug(o,0,0,14,bPal);
  place(o,[...duvar(0xa8d5d6,0xfbe6d4,0xfffaf0,6.2),...Array.from({length:78},(_,i)=>[rb(1.86,1.86,.12,.06),(i%26+(i/26|0))%5==0?0x7fbcc4:0xb9dfdf,[-25+(i%26)*2,1.75+(i/26|0)*1.98,-18.36]])],0,0);
  place(o,P.kuvet(),-1.6,-15.8);place(o,shift(P.ordek(),0,3.95,0),-.2,-15.6,.5,.75);place(o,P.lavabo(),7.4,-16.6);place(o,shift(P.ayna(),0,8.6,0),7.4,-18.1);place(o,P.klozet(),-9.6,-16.2,.12);
  place(o,P.havluluk(),-16.6,-8,.9);place(o,P.sepet(),15.4,-7.5);place(o,P.ordek(),14.6,6.8,-.6,1.3);place(o,P.kagit(),-14.6,3.8,.7,1.1);place(o,P.sabun(),14.4,-.8,.5,1.1);place(o,P.sampuan(),-14.2,9.6,.3,1.1);place(o,P.sampuan(),12.6,-12.2,-.4);return o},
 /* mutfak */
 ()=>{const o=new T.Group(),f=plane(2,90,90,18.4);o.add(f);rug(o,0,0,14,kPal);
  place(o,[[cube,0xfbe3b4,[0,7,-19],[80,14,1]],[cube,0xfffaee,[0,5.6,-18.45],[80,3.2,.1]],...Array.from({length:34},(_,i)=>[rb(1.9,1.4,.12,.05),i%2?0x8fc4b4:0xf7ead0,[-33+i*2,5,-18.35]]),...Array.from({length:34},(_,i)=>[rb(1.9,1.4,.12,.05),i%2?0xf7ead0:0x8fc4b4,[-33+i*2,6.5,-18.35]]),[cube,0xfffaee,[2,10,-18.3],[7,5,.4]],[cube,0x9edbe8,[2,10,-18.1],[6,4.2,.4]],[cube,0xfffaee,[2,10,-17.9],[.25,4.2,.3]],[rb(9,.4,1.6,.1),0xb9753f,[-9,9,-17.8]],...Array.from({length:6},(_,i)=>[taper(.5,.5,1.3),[0xf0563f,0xffc531,0x8fc4b4][i%3],[-12.4+i*1.4,9.8,-17.8]])],0,0);
  place(o,P.tezgah(10),-9.5,-16.6);place(o,P.ocak(),-1.6,-16.6);place(o,P.tezgah(9.6),6,-16.6);
  /* evye musluğu, ekmek */
  place(o,[[rb(3,.3,2.2,.12),0xaeb8c2,[0,4.12,0]],[cyl,0xe3ecf2,[0,5,-1],[.14,1.8,.14]],[tor(.6,.13),0xe3ecf2,[0,5.8,-.4],1,[0,PI/2,0]]],6.4,-16.5);place(o,shift(P.elma(),0,4.1,0),-11,-16.2);place(o,shift(P.elma(0xffc531),0,4.1,0),-9.6,-16.4);
  place(o,P.dolap(),-17.2,-7.5,PI/2-.25);place(o,P.cop(),15.6,-7);place(o,P.sandalye(),-16.6,4.5,.7);place(o,P.sut(),15.2,2.4,-.5);place(o,P.oklava(),14.2,8.4,.7);place(o,P.elma(),-13.6,9.6);place(o,P.elma(0x7fb84a),12.8,-11.6);return o},
 /* çalışma odası */
 ()=>{const o=new T.Group();o.add(plane(3,90,90,20));rug(o,0,0,14,cPal);
  place(o,[...duvar(0x8a4f2c,0x8fa893,0xa9683d,4.6),...Array.from({length:20},(_,i)=>[rb(3.2,3.1,.16,.08),0x9a5c34,[-34+i*3.6,2.4,-18.34]]),
   /* harita ve duvar saati */[rb(5.6,4,.3,.12),0xc98650,[7.6,9.4,-18.2]],[cube,0xf6e6c2,[7.6,9.4,-18.02],[5,3.4,.06]],...[[6.4,9.9,.9,.5],[7.9,9.2,.7,.75],[8.9,10,.6,.45],[6.9,8.6,.5,.35]].map(([x,y,a,b])=>[SS,0x7fae6a,[x,y,-18],[a,b,.05]]),[cyl,0x8a4f2c,[-.2,10.2,-18.2],[1.25,.3,1.25],[PI/2,0,0]],[cyl,0xfffaee,[-.2,10.2,-18.05],[1.02,.12,1.02],[PI/2,0,0]],[rb(.12,.8,.08,.03),0x2a2028,[-.2,10.5,-17.95]],[rb(.6,.12,.08,.03),0x2a2028,[.05,10.2,-17.95]]],0,0);
  place(o,P.raf(7.6),-10.2,-17);place(o,P.masa(),1.4,-15.8);place(o,P.kure(),9.8,-15.6,.3);place(o,P.raf(7),14.6,-17);place(o,P.raf(7.4),-17.6,-6,PI/2-.2);place(o,P.koltuk(),15.4,-6.6,-.7);
  place(o,P.kitaplar(5),-14.8,4.4,.4,1.15);place(o,P.copk(),15.4,2.4);place(o,P.kagitlar(),13,5.6,.4,1.1);place(o,P.kursunkalem(),-13.4,10.2,-.5);place(o,P.kitaplar(3),14.4,9.8,-.5);return o},
 /* garaj */
 ()=>{const o=new T.Group();o.add(plane(4,90,90,21));rug(o,0,0,14,gPal);
  place(o,[...duvar(0x9aa7ae,0xd9d4c6,0xf0ece0,4.4),
   /* yukarı katlanan garaj kapısı */[rb(12.6,11.4,.3,.1),0x7d8894,[-3.4,5.7,-18.3]],...[0,1,2,3].map(i=>[rb(11.8,2.55,.3,.12),0xfff6e2,[-3.4,1.6+i*2.7,-18.1]]),...[-4.2,-1.4,1.4,4.2].map(x=>[rb(2.2,1.5,.14,.07),0x9edbe8,[-3.4+x,9.7,-17.94]]),[rb(1.6,.3,.3,.1),0x5c6672,[-3.4,1.2,-17.85]]],0,0);
  place(o,P.araba(),-3.4,-15,.08,.92);place(o,shift(P.pano(8.6),0,8,0),8.2,-18);place(o,P.tezgah2(8),8.2,-16.2);place(o,shift(P.takim(),0,3.95,0),6.8,-16.3,0,.8);place(o,P.kutular(),-13.4,-16,.2,1.2);
  place(o,P.lastik(),-15.6,-6);place(o,P.koni(),15,-7.4);place(o,P.koni(),12.4,-11.6,0,.8);place(o,P.boya(),14.8,1.4,.3);place(o,P.takim(),-14.6,3,.6,1.1);place(o,P.lastik(1),-13.6,10,.4);place(o,P.kutular(),16,9,-.6);return o},
 /* bahçe */
 ()=>{const o=new T.Group(),f=plane(5,110,110,17);o.add(f);const b=blanket(16.4);b.rotation.y=.12;b.position.y=.0;o.add(b);
  place(o,P.cit(44),0,-17.4);place(o,P.agac(),-16.2,-10.5);place(o,P.kulube(),13.6,-13,-.45);place(o,P.cali(),-6.5,-15.2);place(o,P.cali(),3.5,-15.4,2);place(o,P.cicek(0xf6a0b4),-1.4,-14.4);place(o,P.cicek(),-15.2,-1.5);place(o,P.cicek(0x9a7ad0),15.6,-3);place(o,P.sulama(),15.4,3.6,2.4);place(o,P.tas(),-14.6,5.2,.8);place(o,P.mantar(),-13.2,10.2);place(o,P.cicek(0xffa53c),14,10.4);place(o,P.cali(),19,-7,-1);place(o,P.cali(),-20,2,1);return o}];
const rooms=[SAL];let reg=0;
const LOOK=[{bg:0xe2a562,sun:0xffe7bd,sky:0xfff4e0,gr:0xb87748,k:1},{bg:0xdfe8e4,sun:0xfff1dc,sky:0xf4fbff,gr:0x9fb8bc,k:.92},{bg:0xe8dcc0,sun:0xfff0d2,sky:0xfff8ec,gr:0x9aa890,k:.94},{bg:0x9f6b43,sun:0xffe2b0,sky:0xfff0dc,gr:0x8a5a3a,k:1.06},{bg:0xbdb9ae,sun:0xffedcc,sky:0xf2f4f6,gr:0x918a7c,k:.95},{bg:0x8fcf6a,sun:0xfff0c4,sky:0xe4f4ff,gr:0x6f9a48,k:1.02}],SUN=sun.intensity,HEM=hemi.intensity,RIM=rim.intensity;
/* yağmur çizgileri */
const RN=LITE?70:140,rainM=new T.InstancedMesh(new T.BoxGeometry(.045,.95,.045),new T.MeshBasicMaterial({color:0xd8eeff,transparent:true,opacity:.6,depthWrite:false}),RN),rp=Array.from({length:RN},()=>[rnd(-16,16),rnd(0,16),rnd(-15,13)]),M4=new T.Matrix4();rainM.frustumCulled=false;rainM.visible=false;S.add(rainM);
let mod={};
/* gece perdesi: sahnenin üstüne lacivert çarpım, göstergelerin altında kalır; menüde kapalı */
const dusk=document.createElement('div');dusk.hidden=true;dusk.setAttribute('aria-hidden','true');dusk.style.cssText='position:fixed;inset:0;pointer-events:none;mix-blend-mode:multiply;background:radial-gradient(ellipse at 50% 46%,#dfe5ff 0,#aab6f2 36%,#5c66b8 80%,#3d4590 100%)';document.getElementById('c').after(dusk);
const enter=L=>{const r=regOf(L);mod=LV[L-1].m||{};for(let i=0;i<ROOM.length;i++)if(rooms[i])rooms[i].visible=false;if(!rooms[r]){rooms[r]=ROOM[r]();if(!rooms[r].parent)S.add(rooms[r])}rooms[r].visible=true;reg=r;
 const q=LOOK[r],n=mod.gece,y=mod.yagmur;S.background.set(q.bg);sun.color.set(n?0x9db8ff:y?0xdfe8f0:q.sun);sun.intensity=SUN*q.k*(n?.3:y?.62:1);hemi.color.set(n?0x6f88e0:q.sky);hemi.groundColor.set(n?0x34386a:q.gr);hemi.intensity=HEM*(n?1.1:1);rim.intensity=RIM*(n?1.7:1);if(n)S.background.multiplyScalar(.35);rainM.visible=!!y;dusk.hidden=!n;C.shadow();
 G.mudK=1;G.gripK=1;G.two=false;wa=rnd(0,PI*2);putPatches()};

/* ---------- zemindeki tuzaklar ---------- */
let patches=[],mort=[],wa=0,windT=0;
const flatM=(c,o,e={})=>surf({color:c,transparent:true,opacity:o,depthWrite:false,roughness:.12,specular:0xffffff,shininess:90,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-6,...e}),blobG=(()=>{const g=new T.CircleGeometry(1,40),p=g.attributes.position;for(let i=1;i<p.count;i++){const a=Math.atan2(p.getY(i),p.getX(i)),k=.9+Math.sin(a*3)*.07+Math.sin(a*5+1)*.05;p.setXY(i,Math.cos(a)*k,Math.sin(a)*k)}g.rotateX(-PI/2);return g})();
const PM={yag:flatM(0xe0a21e,.74),camur:flatM(0x6b4327,.93,{roughness:.55})},glowM=c=>new T.MeshBasicMaterial({color:c,transparent:true,opacity:0,depthWrite:false});
const ocakG=geo([[cyl,0x2f333d,[0,.07,0],[1.7,.14,1.7]],[tor(1.62,.09),0x8a929c,[0,.13,0],1,[PI/2,0,0]]]),coilG=geo([.35,.75,1.15,1.5].map(r=>[tor(r,.085),0xffffff,[0,.17,0],1,[PI/2,0,0]]));
const shineM=new T.MeshBasicMaterial({color:0xfffbe0,transparent:true,opacity:.75,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-5,polygonOffsetUnits:-10}),shineG=new T.RingGeometry(.62,.72,24,1,1.9,1.1).rotateX(-PI/2);
const yerMat=k=>{const y=yer(k);if(!y)return PM[k];return PM[k+reg]||(PM[k+reg]=flatM(y[0],y[1],k=='camur'?{roughness:.7}:{}))};
const putPatches=()=>{for(const k of ['yag','ocak','camur'])for(let i=0;i<(mod[k]|0);i++){let x,z,t=0;do{const a=rnd(0,PI*2),r=rnd(5.2,9.4);x=Math.cos(a)*r;z=Math.sin(a)*r;if(innerWidth<innerHeight)x*=.72}while(t++<60&&(patches.some(p=>hyp(p.x-x,p.z-z)<3.9)||hyp(x,z)<4.8||hyp(x,z-4.2)<2.2));
 let m,c;if(k=='ocak'){m=new T.Group();m.add(mk(ocakG,false));c=new T.Mesh(coilG,new T.MeshBasicMaterial({color:0x4a4f5a}));m.add(c)}else{m=new T.Mesh(blobG,yerMat(k));m.rotation.y=rnd(0,6);m.scale.setScalar(E.patch.r*1.12);m.receiveShadow=true;m.position.y=.19;if(k=='yag'){const h=new T.Mesh(shineG,shineM);h.position.y=.02;m.add(h)}}
 m.position.x=x;m.position.z=z;S.add(m);patches.push({k,x,z,m,c,t:rnd(0,3),hot:0})}};
const clear=()=>{for(const q of gazlar)q.visible=false;for(const p of patches)S.remove(p.m);for(const q of mort)S.remove(q.r,q.m);for(const q of yag)S.remove(q.m);yag=[];iz.length=0;islak=0;patches=[];mort=[];strip.visible=false;dusk.hidden=true};
const inP=(x,z,k)=>patches.find(p=>p.k==k&&hyp(p.x-x,p.z-z)<E.patch.r);
const HOT=new T.Color(0xff4a1a).multiplyScalar(RICH?2.2:1),COLD=new T.Color(0x4a4f5a),WARM=new T.Color(0xffa53c);

/* ---------- düşen tostlar, kırmızı şerit ---------- */
const redM=new T.MeshBasicMaterial({color:0xff2a1a,transparent:true,opacity:.5,depthWrite:false}),redR=new T.RingGeometry(.86,1,40).rotateX(-PI/2),redD=new T.CircleGeometry(1,36).rotateX(-PI/2),stripM=new T.MeshBasicMaterial({color:0xff2a1a,transparent:true,opacity:.35,depthWrite:false}),strip=new T.Mesh(new T.PlaneGeometry(1,1).rotateX(-PI/2),stripM);strip.visible=false;strip.position.y=.24;S.add(strip);
const mortar=(e,x,z,T0=1.35)=>{const r=new T.Mesh(redR,redM),d=new T.Mesh(redD,stripM),m=mk(NG.ekmek());r.add(d);r.position.set(x,.23,z);r.scale.setScalar(E.boss.toast[0]);const p=e.m.position;m.position.set(p.x,2.6,p.z);S.add(r,m);mort.push({r,m,x,z,t:0,T:T0,sx:p.x,sz:p.z})};

/* ---------- dalga ---------- */
const wpick=(w,list)=>{const a=Object.entries(w).filter(q=>!list||list.includes(q[0]));let r=Math.random()*a.reduce((s,q)=>s+q[1],0);for(const [k,v] of a)if((r-=v)<=0)return k;return a[0][0]};
const theme=(L,w)=>E.TYPE[(LV[L-1].d||'')[w-1]]?(LV[L-1].d)[w-1]:'n';
/* tanıtımı olan yaratık, tanıtıldığı bölümden önce gelmez */
const ILK={};for(const [L,a] of Object.entries(E.NEW))for(const [k] of a)ILK[k]=+L;
/* 6. bölümden sonraki dalgalar; düşmanlar [ad, ayar] çiftidir */
const queue=(L,w,n,last,crowd)=>{const key=last&&!crowd?'n':theme(L,w),t=E.TYPE[key],mx=Object.fromEntries(Object.entries(E.MIX[L==31?1:tier(L)]) /* salonda bahçe yaratığı olmaz */.filter(([k])=>(ILK[k]||0)<=L)),q=[];n*=t.n*(last?crowd?1.45:L%5==0?.3:.6:1);
 for(let i=0;i<n;i++){let k;if(key=='s')k=wpick(mx,E.LIGHT);else if(key=='a')k=wpick(mx,E.HEAVY);else if(key=='u')k=Math.random()<.55?(mx.spray||mx.deodorant?wpick(mx,['spray','deodorant']):'spray'):wpick(mx,E.LIGHT);else if(key=='k')k=wpick(mx,['cuc','org','domates','balon']);else k=wpick(mx);
  /* ilk dalga yalnız kolay düşman */ if(w==1&&E.HEAVY.includes(k)&&k!='domates'&&Math.random()<.6)k='cuc';
  q.push([k,{hp:t.hp,sp:t.sp,el:t.big&&k!='org'?1:0}])}
 G.two=key=='i';G.gapK=t.g;G.wt=t.t||'';return q};

/* ---------- davranışlar ---------- */
const call=(e,list)=>{const p=e.m.position;burst(p.x,1.6,p.z,color(e),14);for(const k of list){spawn(k);const f=C.foes(),o=f[f.length-1].m.position;o.x=p.x+rnd(-2,2);o.z=p.z+rnd(-2,2)}};
/* can azaldıkça 1, 2, 3 */
const phase=(e,m2,m3)=>{const r=e.hp/e.mx,ph=r>.66?1:r>.33?2:3;if(ph>e.ph){e.ph=ph;C.shake(.6);sfx.boom();toast(ph==2?m2:m3,2.5)}return e.ph};
const jet=(p,a,y,sp,nd)=>{const m=mk(dropG,false);m.position.set(p.x+Math.sin(a)*1.1,y,p.z+Math.cos(a)*1.1);S.add(m);C.shot({m,water:1,vx:Math.sin(a)*sp,vz:Math.cos(a)*sp,l:9.5/sp,nd,fall:y/(9.5/sp)*.75})};
/* deodorantın önündeki kırmızı koni: içi dolunca pısslar. Yaratığa bağlıdır, onunla birlikte silinir */
const KG=new T.CircleGeometry(1,24,-PI/2-E.deo.aci,E.deo.aci*2).rotateX(-PI/2),KM=[.2,.34].map(o=>new T.MeshBasicMaterial({color:0xff2a1a,transparent:true,opacity:o,depthWrite:false}));
const koni=e=>{if(!e.kn){e.kn=KM.map((m,i)=>{const q=new T.Mesh(KG,m);q.userData.fx=1;q.position.y=.24+i*.01;q.scale.set(E.deo.menzil,1,E.deo.menzil);e.m.add(q);return q})}return e.kn};
const koniGor=(e,v)=>{if(e.kn)for(const q of e.kn)q.visible=v};
const aciFark=(a,b)=>Math.abs(Math.atan2(Math.sin(a-b),Math.cos(a-b)));
/* Bir düşmanın bu karedeki hareketi. Boş dönerse eski kural işler; {s,dx,dz,fx,fz,far} dönerse onlar kullanılır */
const act=(e,dt,cx,cz,cl,d,s)=>{const p=e.m.position,k=e.k,ph=()=>e.ph,down=G.down>0;
 if(k=='balon'){if(mod.ruzgar){p.x+=Math.cos(wa)*E.wind*.5*dt;p.z+=Math.sin(wa)*E.wind*.5*dt}return}
 if(k=='salyangoz'){e.sh=(e.sh??rnd(0,2))+dt;const c=e.sh%(E.shell[0]+E.shell[1])>E.shell[0];if(c!=e.in){e.in=c;e.m.children[1].visible=!c}return c?{s:0}:null}
 if(k=='deodorant'){const o=E.deo,R=o.menzil*(e.el?1.22:1),dur=()=>({s:0,fx:Math.sin(e.ga),fz:Math.cos(e.ga)});if(e.frz>0)return e.st?dur():null;e.g=(e.g??rnd(.3,1))-dt;
  if(!e.st){const at=cl<R*.85&&!down;if(e.g>0||!(at||d<=FOE.deodorant.stop+.3))return at?{s,fx:cx/cl,fz:cz/cl}:null;
   e.st=1;e.g=o.hazir;e.ga=at?Math.atan2(cx,cz):Math.atan2(-p.x,-p.z);e.vk=e.vy=false;koni(e);koniGor(e,true)}
  if(e.st==1){const q=o.menzil*clamp(1-e.g/o.hazir,.02,1);e.kn[1].scale.set(q,1,q);if(e.g<=0){e.st=2;e.g=o.sure;e.gz=0;e.kn[1].visible=false;sfx.pis()}return dur()}
  for(e.gz+=dt*(LITE?26:44);e.gz>1;e.gz--)gaz(e,e.ga);
  /* bulut kediye varınca vurur */if(!down&&!(G.shield>0)&&cl<R+.3&&cl<(o.sure-e.g)/.5*R+.8&&aciFark(Math.atan2(cx,cz),e.ga)<o.aci+.06){cat.position.x+=Math.sin(e.ga)*o.it*dt;cat.position.z+=Math.cos(e.ga)*o.it*dt;if(!e.vk){e.vk=true;hurtCat(o.dmg)}}
  if(!e.vy&&e.g<o.sure*.6&&d-2<R&&aciFark(Math.atan2(-p.x,-p.z),e.ga)<o.aci){e.vy=true;hurtNest(FOE.deodorant.dmg)}
  if(e.g<=0){e.st=0;e.g=o.ara*rnd(.85,1.15);koniGor(e,false)}return dur()}
 if(k=='kostebek'){if(e.up===undefined){e.up=0;e.hid=true;e.m.children[0].visible=false}
  if(!e.up){if(Math.random()<dt*9)burst(p.x,.3,p.z,0x6b4327,2,1.5);if(d<4.9){e.up=.001;C.shake(.12);burst(p.x,.6,p.z,0x6b4327,16,4);sfx.pop();e.m.children[0].visible=true}return}
  if(e.up<1){e.up=Math.min(1,e.up+dt*2.6);e.m.children[0].position.y=-1.5*(1-e.up);if(e.up>=1){e.hid=false;e.m.children[1].visible=false}return{s:0}}
  return{s:s*.45}}
 if(k=='ari'){if(down)return;e.a=(e.a??Math.atan2(-cz,-cx))+dt*1.5;
  if(!e.st){const tx=cat.position.x+Math.cos(e.a)*4.2-p.x,tz=cat.position.z+Math.sin(e.a)*4.2-p.z,l=hyp(tx,tz)||1;if(cl<5.2&&(e.wt=(e.wt??rnd(1,2.4))-dt)<=0){e.st=1;e.wt=.95;e.vx=cx/cl;e.vz=cz/cl}return{s:Math.min(s*1.25,l*3),dx:tx/l,dz:tz/l,fx:cx/cl,fz:cz/cl,far:true}}
  if((e.wt-=dt)<=0){e.st=0;e.wt=rnd(1.6,3);e.a=Math.atan2(p.z-cat.position.z,p.x-cat.position.x)}return{s:s*2.1,dx:e.vx,dz:e.vz,far:true}}
 if(k=='kurut'){const f=phase(e,'Balonları şişirmeye başladı!','Sıcak hava! Önünde durma.');if(f>1&&(e.call-=dt)<=0){e.call=E.boss.call;call(e,['balon','balon','balon'])}
  e.g=(e.g??3)-dt;if(!e.st){if(e.g<=0&&cl<9&&!down){e.st=1;e.g=.8;e.ga=Math.atan2(cx,cz)}return{s}}
  if(e.st==1){e.m.rotation.z=Math.sin(e.t*50)*.05;if(e.g<=0){e.st=2;e.g=f>2?2.4:1.9;e.m.rotation.z=0;sfx.wet()}return{s:0,fx:Math.sin(e.ga),fz:Math.cos(e.ga)}}
  let q=Math.atan2(cx,cz)-e.ga;q=Math.atan2(Math.sin(q),Math.cos(q));e.ga+=clamp(q,-.9*dt,.9*dt);for(let i=0;i<2;i++){const a=e.ga+rnd(-.35,.35),r=rnd(1.5,7);burst(p.x+Math.sin(a)*r,rnd(.6,2.2),p.z+Math.cos(a)*r,f>2?0xff9a3c:0xf4fbff,1,1.2)}
  if(cl<7.5&&Math.abs(q)<.62&&!down){cat.position.x+=cx/cl*E.boss.gust*dt;cat.position.z+=cz/cl*E.boss.gust*dt;if(f>2)hurtCat(E.boss.gustDmg)}if(e.g<=0){e.st=0;e.g=f>2?3:4}return{s:0,fx:Math.sin(e.ga),fz:Math.cos(e.ga)}}
 if(k=='blend'){const f=phase(e,'Blender meyve fırlatıyor!','Son hız! Çekime kapılma.');e.g=(e.g??3.5)-dt;if(f>1&&(e.call-=dt)<=0){e.call=E.boss.call;call(e,['ceri','ceri','org','ceri','org'])}
  if(!e.st){if(e.g<=0){e.st=1;e.g=f>2?3.4:2.6;sfx.boom();if(cl<8)toast('Seni içine çekiyor, kaç!',1.4)}return{s}}
  e.sp=(e.sp||0)+dt*(f>2?17:13);for(let i=0;i<2;i++){const a=rnd(0,6.28),r=rnd(3,6.5);burst(p.x+Math.cos(a)*r,.4,p.z+Math.sin(a)*r,0xf6b0c8,1,.8)}if(cl<7.5&&!down&&cl>1){const v=E.boss.pull*(f>2?1.18:1)*dt;cat.position.x-=cx/cl*v;cat.position.z-=cz/cl*v}
  if(e.g<=0){e.st=0;e.g=f>2?3.2:4.4}return{s:s*.45,fx:Math.sin(e.sp),fz:Math.cos(e.sp)}}
 if(k=='tost'){const f=phase(e,'Tostlar çoğaldı!','Her yere tost yağıyor!');e.oa=(e.oa??Math.atan2(p.z,p.x))+dt*.16;const tx=Math.cos(e.oa)*7-p.x,tz=Math.sin(e.oa)*7-p.z,l=hyp(tx,tz)||1;
  if(f>1&&(e.call-=dt)<=0){e.call=E.boss.call*1.3;call(e,['domates','cuc'])}
  if((e.g=(e.g??2.5)-dt)<=0&&d<9.5){e.g=f>2?2.5:3.1;e.sq=.4;sfx.pop();const c=cat.position;mortar(e,c.x+G.vx*.5,c.z+G.vz*.5);for(let i=0;i<f;i++){const a=rnd(0,6.28),r=rnd(2.2,4.4);mortar(e,c.x+Math.cos(a)*r,c.z+Math.sin(a)*r,1.35+i*.22)}e.n=(e.n|0)+1;if(e.n%3==0){const a=rnd(0,6.28);mortar(e,Math.cos(a)*1.2,Math.sin(a)*1.2,1.7)}}
  e.sq=Math.max(0,(e.sq||0)-dt);const q=Math.sin(e.sq/.4*PI)*.16;e.m.scale.set(1+q,1-q,1+q);return{s:Math.min(s,l*2),dx:tx/l,dz:tz/l,fx:cx/cl,fz:cz/cl,far:true}}
 if(k=='fisk'){const f=phase(e,'Hortumun yeni bir başı çıktı!','Hortum dört başlı oldu!');if(f>1&&(e.call-=dt)<=0){e.call=E.boss.call*1.2;call(e,['ari','ari','ari'])}
  e.oa=e.oa??Math.atan2(p.z,p.x);const tx=Math.cos(e.oa)*6.4-p.x,tz=Math.sin(e.oa)*6.4-p.z,l=hyp(tx,tz)||1;if(!e.st){if(l<.4){e.st=1;e.g=f>2?8:7;e.sp=0;e.js=0}return{s:Math.min(s,l*4),dx:tx/l,dz:tz/l,fx:tx/l,fz:tz/l,far:true}}
  e.sp+=dt*(f>2?1.15:.85)*(e.dir||1);e.m.children[1].rotation.y=e.sp-e.m.rotation.y;if((e.g-=dt)<=0){e.st=0;e.oa+=rnd(1.4,2.6);e.dir=-(e.dir||1)}
  if((e.js-=dt)<=0&&e.g<6.2){e.js=.15;for(let i=0;i<f+1;i++)jet(p,e.sp+i/(f+1)*PI*2,2,7,E.boss.jet);sfx.wet()}return{s:0,fx:cx/cl,fz:cz/cl,far:true}}
 if(k=='bicer'){const f=phase(e,'Motor ısındı! Peş peşe dalıyor.','Çim biçici çıldırdı!');e.g=(e.g??1.2)-dt;if(f>1&&(e.call-=dt)<=0){e.call=E.boss.call*1.2;call(e,f>2?['ari','cuc','cuc']:['cuc','cuc'])}
  if(!e.st){const R=9.2,l=d||1,o=(R-d);if(e.g<=0&&d<11.5){e.n=(e.n|0)+1;const nest=e.n%3==0||down;let x=nest?-p.x:cx+G.vx*.35,z=nest?-p.z:cz+G.vz*.35;const q=hyp(x,z)||1;e.vx=x/q;e.vz=z/q;e.st=1;e.g=f>2?.85:1.1;e.nh=false;e.many=(e.many||0)+1}return{s:Math.min(s,Math.abs(o)*3),dx:p.x/l*Math.sign(o),dz:p.z/l*Math.sign(o),fx:cx/cl,fz:cz/cl,far:true}}
  if(e.st==1){strip.visible=true;strip.scale.set(3.1,1,22);strip.rotation.y=Math.atan2(e.vx,e.vz);strip.position.x=p.x+e.vx*11;strip.position.z=p.z+e.vz*11;stripM.opacity=.25+.2*Math.abs(Math.sin(e.t*14));e.m.rotation.z=Math.sin(e.t*60)*.04;if(e.g<=0){e.st=2;e.g=1.6;e.m.rotation.z=0;strip.visible=false;sfx.boom()}return{s:0,fx:e.vx,fz:e.vz,far:true}}
  burst(p.x-e.vx*2,.4,p.z-e.vz*2,Math.random()<.5?0x6aa943:0x8cca5c,2,3);const out=d>10.6&&p.x*e.vx+p.z*e.vz>0;
  if(d<3.5&&!e.nh){e.nh=true;hurtNest(FOE.bicer.dmg);burst(p.x,1,p.z,0xc07a45,16);C.shake(.6);e.kx-=e.vx*30;e.kz-=e.vz*30;e.st=0;e.g=2}else if(out||e.g<=0){e.st=0;e.g=f>1&&e.many%(f+1)?.35:2.1}
  return{s:E.boss.dash*(f>2?1.12:1),dx:e.vx,dz:e.vz,far:true}}};
/* yürüyüş canlandırması; true dönerse eski adım kodu çalışmaz */
const stride=(e,v,dt)=>{const p=e.m.position,k=e.k,t=e.t;if(!FOE[k])return false;
 /* fısfısın ayağı yok: şişe gibi zıplar, yere inince basılır (pose, e.hq'yu ölçeğe çevirir) */
 if(k=='spray'){const a=e.wa=(e.wa||0)+((v>.15?1:0)-(e.wa||0))*Math.min(1,dt*9);e.wk=(e.wk||t*3)+Math.min(9,3.4+v*2.2)*dt*a;const h=Math.abs(Math.sin(e.wk));p.y=h*.34*a;e.hq=(h-.42)*.17*a;e.m.rotation.z=Math.sin(e.wk)*.09*a;return true}
 /* makas saplarının üstünde yürür: halkalar sırayla öne gider, ağzı açılıp kapanır */
 if(k=='clip'){const a=e.wa=(e.wa||0)+((v>.15?1:0)-(e.wa||0))*Math.min(1,dt*9);e.wk=(e.wk||t*3)+Math.min(11,4+v*3)*dt*a;const w=Math.sin(e.wk),[A,B]=e.m.children;A.rotation.x=w*.24*a;B.rotation.x=-w*.24*a;p.y=Math.abs(Math.cos(e.wk))*.07*a;e.m.rotation.z=w*.07*a;return true}
 if(!E.FOE[k])return false;
 if(k=='balon'){p.y=.25+Math.sin(t*2.6)*.18;e.m.rotation.z=Math.sin(t*1.9)*.1}
 else if(k=='ari'){p.y=.1+Math.sin(t*9)*.12;e.m.rotation.z=Math.sin(t*34)*.09}
 else if(k=='domates'||k=='ceri'){const h=Math.abs(Math.sin(t*(k=='ceri'?8:5.2))),b=k=='ceri'?.58:e.el?1.22:1;p.y=v>.1?h*.42*b:0;const q=v>.1?(h-.45)*.16:0;e.m.scale.set(b*(1-q),b*(1+q),b*(1-q))}
 else if(k=='tencere'||k=='blend'||k=='kurut'||k=='tost'||k=='fisk'){const w=t*(FOE[k].B?6:9),a=v>.1?1:0;p.y=Math.abs(Math.sin(w))*.1*a;if(!e.st||k=='fisk'||k=='tost')e.m.rotation.z=Math.sin(w)*.06*a}
 else if(k=='kostebek'){const [a,b]=e.m.children[0].children;
  /* kollar: çıkarken kazar, yürürken sallanır, yuvaya vururken yukarıdan indirir */
  if(!e.hid){p.y=Math.abs(Math.sin(t*8))*.07;e.m.rotation.z=Math.sin(t*8)*.08}if(b){const vu=e.cd>.75&&e.cd<=1.3&&!e.hid?1-(e.cd-.75)/.55:0,A=(q,d)=>{let x=v>.1?Math.sin(t*8)*d*.75:Math.sin(t*2.4+d)*.12,z=0;if(e.hid&&e.up>0||e.kaz){x=-1.5+Math.sin(t*26)*d*.8}else if(vu){x=-2.1*Math.sin(Math.min(1,vu*1.6)*PI);z=0}q.rotation.x=x;q.rotation.z=d*(.12+(vu?.1:0))};A(a,1);A(b,-1)}}
 /* diş fırçası: paytak yürür; yuvanın dibinde öne eğilip kıllarını sağa sola sürter */
 else if(k=='firca'){const f=v<.1&&hyp(p.x,p.z)<3.2&&!(e.frz>0);e.fr=(e.fr||0)+((f?1:0)-(e.fr||0))*Math.min(1,dt*10);const w=v>.1?1:0;p.y=Math.abs(Math.sin(t*9))*.09*w;e.m.rotation.x=e.fr*(.5+Math.sin(t*15.7)*.07);e.m.rotation.z=Math.sin(t*9)*.09*w+Math.sin(t*15.7)*.24*e.fr;
  if(f&&Math.random()<dt*9){const a=e.m.rotation.y;burst(p.x+Math.sin(a)*1.1,1.7,p.z+Math.cos(a)*1.1,Math.random()<.7?0xffffff:0xff8fa6,1,1.6)}}
 else if(k=='deodorant'){if(G.laser>0&&e.st){e.st=0;e.g=1;koniGor(e,false)}const w=v>.1?1:0;p.y=Math.abs(Math.sin(t*7))*.1*w;e.m.rotation.z=Math.sin(t*7)*.08*w}
 else if(k=='bicer'){const R=e.m.children;e.hz=(e.hz||0)+(v-(e.hz||0))*Math.min(1,dt*7);for(let i=0;i<4;i++)R[i].rotation.x+=e.hz*dt/TEKER[i][1];p.y=Math.abs(Math.sin(t*31))*.018;/* egzoz: hız arttıkça koyulaşır */if((e.dm=(e.dm||0)-dt)<=0){e.dm=v>5?.03:v>.2?.085:.26;duman(e,v)}}
 else if(k=='salyangoz'&&!e.in){e.m.children[1].scale.z=1+Math.sin(t*5)*.09;if(v>.1&&(e.iz=(e.iz||0)+v*dt)>E.iz[0]){e.iz=0;const a=e.m.rotation.y,s=e.m.scale.x;iz.push({x:p.x-Math.sin(a)*.8*s,z:p.z-Math.cos(a)*.8*s,l:E.iz[1],r:rnd(.85,1.12)*s,a:rnd(0,6)});if(iz.length>IN)iz.shift()}}
 return true};
/* ölünce: domates bölünür, balon patlar */
const dead=e=>{const p=e.m.position;if(e.k=='bicer')strip.visible=false;if(e.k=='domates')for(const d of [-1,1]){spawn(['ceri',{hp:e.hpk}]);const f=C.foes(),o=f[f.length-1];o.m.position.set(p.x+d*.5,0,p.z+d*.2);o.kx=d*6;o.kz=rnd(-3,3)}
 if(e.k=='balon'){burst(p.x,1.6,p.z,0xffd0da,12,6);if(hyp(cat.position.x-p.x,cat.position.z-p.z)<E.pop[0])hurtCat(E.pop[1])}};
const armor=e=>e.k=='salyangoz'&&e.in?E.shell[2]:1,yarn=e=>e.k=='tencere'?E.lid:1;
const ground=(p,e)=>patches.length&&!e.d.fly&&inP(p.x,p.z,'camur')?E.patch.mud:1;

/* makasın ağzı, fısfısın sıkılması (oyunun pose kuralı bunları çağırır) */
const pose=(e,dt)=>{/* hortum: evre kadar baş açılır (su kollarıyla aynı açılarda), başlar yılan gibi salınır */
 if(e.k=='fisk')e.m.children[1].children.forEach((q,i)=>{q.visible=i<=e.ph;q.rotation.y=i/(e.ph+1)*PI*2;q.position.y=Math.sin(e.t*4+i*2)*.1});
 if(e.k=='clip'){const [A,B]=e.m.children,k=e.cd>1.05&&e.cd<=1.3?-.05:.13+Math.sin(e.t*9)*.1;A.rotation.z=-k;B.rotation.z=k}
 else if(e.k=='spray'){e.sq=Math.max(0,(e.sq||0)-dt);const q=Math.sin(e.sq/.35*PI)*.2-(e.hq||0),z=(e.el?1.22:1)*1.1;e.m.scale.set((1+q)*z,(1-q)*z,(1+q)*z)}
 /* deodorant: sıkmadan önce şişip titrer, sıkarken bastırılmış gibi çöker */
 else if(e.k=='deodorant'){e.sq=Math.max(0,(e.sq||0)-dt);const z=e.el?1.22:1,q=e.st==1?-.05+Math.sin(e.t*55)*.045:e.st==2?.09+Math.sin(e.t*40)*.02:Math.sin(e.sq/.35*PI)*.14;e.m.scale.set((1+q)*z,(1-q)*z,(1+q)*z)}};
/* fısfıs su sıkar: 11. bölümden sonra çift ağız, iki ayrı damla */
const sik=(e,fx,fz)=>{if(e.k=='deodorant'){e.sq=.35;for(let i=0;i<16;i++)gaz(e,Math.atan2(fx,fz));sfx.pis();return}const p=e.m.position,n=tier(G.L)>=E.cift[0]?2:1,a0=Math.atan2(fx,fz),y=1.98*(e.el?1.22:1);e.sq=.35;for(let j=0;j<n;j++){const a=a0+(n>1?(j?1:-1)*E.cift[1]:0),x=Math.sin(a),z=Math.cos(a);for(let i=0;i<6;i++)burst(p.x+x*(.8+i*.13),y,p.z+z*(.8+i*.13),0xbdeaff,1,1.4);
  const m=mk(dropG);m.position.set(p.x+x*.8,y,p.z+z*.8);S.add(m);C.shot({m,water:1,vx:x*8,vz:z*8,l:1.6,nd:FOE.spray.dmg*(n>1?E.cift[2]:1)})}sfx.wet()};
/* salyangoz izi: parlak, yapışkan lekeler; küçülerek kaybolur */
const iz=[],IN=90,izM=new T.InstancedMesh(blobG,flatM(0x9dbb4e,.66),IN),izP=new T.InstancedMesh(new T.CircleGeometry(.16,10).rotateX(-PI/2).translate(-.3,.012,-.25),new T.MeshBasicMaterial({color:0xf4fbd0,transparent:true,opacity:.6,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-6,polygonOffsetUnits:-12}),IN);for(const m of [izM,izP]){m.frustumCulled=false;m.count=0;S.add(m)}
const Q4=new T.Quaternion(),V4=new T.Vector3(),W4=new T.Vector3(),UP=new T.Vector3(0,1,0);
const izCiz=dt=>{for(let i=iz.length;i--;)if((iz[i].l-=dt)<=0)iz.splice(i,1);iz.forEach((q,i)=>{const u=q.l/E.iz[1],k=E.iz[2]*q.r*Math.min(1,(1-u)*9+.3)*Math.min(1,u*1.8);M4.compose(V4.set(q.x,.2+i*.0004,q.z),Q4.setFromAxisAngle(UP,q.a),W4.set(k,1,k));izM.setMatrixAt(i,M4);Q4.identity();M4.compose(V4,Q4,W4);izP.setMatrixAt(i,M4)});for(const m of [izM,izP]){m.count=iz.length;m.instanceMatrix.needsUpdate=true}};
/* duman: büyüyüp dağılan gri bulutlar */
const DN=LITE?16:30,dumanlar=Array.from({length:DN},()=>{const q=new T.Sprite(new T.SpriteMaterial({map:C.puffT,color:0x6a6a70,transparent:true,opacity:0,depthWrite:false}));q.visible=false;S.add(q);return q});let dn=0;
const duman=(e,v)=>{const q=dumanlar[dn++%DN],p=e.m.position,a=e.m.rotation.y,x=.8,z=-1.05,hiz=v>5;q.position.set(p.x+x*Math.cos(a)+z*Math.sin(a),2.75,p.z-x*Math.sin(a)+z*Math.cos(a));q.userData={l:1,vx:-Math.sin(a)*(hiz?2.4:.9)+rnd(-.3,.3),vz:-Math.cos(a)*(hiz?2.4:.9)+rnd(-.3,.3),k:hiz?1.5:1};q.material.color.set(hiz?0x34343a:0x62626a);q.visible=true};
/* deodorantın pısslaması: koni içinde yayılıp dağılan lila bulutlar */
const GN=LITE?36:72,gazlar=Array.from({length:GN},()=>{const q=new T.Sprite(new T.SpriteMaterial({map:C.puffT,transparent:true,opacity:0,depthWrite:false}));q.visible=false;S.add(q);return q});let gn=0;
const gaz=(e,a0)=>{const q=gazlar[gn++%GN],p=e.m.position,z=e.el?1.22:1,a=a0+rnd(-1,1)*E.deo.aci*.85,x=Math.sin(a),y=Math.cos(a),h=E.deo.menzil*z/.5*rnd(.7,1);q.position.set(p.x+Math.sin(a0)*.35*z,1.9*z,p.z+Math.cos(a0)*.35*z);q.userData={l:1,vx:x*h,vz:y*h,vy:-1.9*z*rnd(.7,1.5)};q.material.color.set(Math.random()<.5?0xffffff:0xd9c2ff);q.visible=true};
const gazCiz=dt=>{for(const q of gazlar)if(q.visible){const d=q.userData;d.l-=dt/.5;if(d.l<=0){q.visible=false;continue}q.position.x+=d.vx*dt;q.position.z+=d.vz*dt;q.position.y=Math.max(.45,q.position.y+d.vy*dt);q.scale.setScalar(.3+(1-d.l)*1.7);q.material.opacity=.6*Math.min(1,d.l*2)}};
const dumanCiz=dt=>{for(const q of dumanlar)if(q.visible){const d=q.userData;d.l-=dt/(d.k*.95);if(d.l<=0){q.visible=false;continue}q.position.x+=d.vx*dt;q.position.z+=d.vz*dt;q.position.y+=dt*1.1;q.scale.setScalar((.55+(1-d.l)*1.7)*d.k);q.material.opacity=.85*Math.min(1,d.l*1.6)*Math.min(1,(1-d.l)*8)}};
/* yumak yağmuru: gökten gerçek yumaklar iner, her düşmanın tepesine bir tane; vurunca zıplayıp kaybolur */
let yag=[],yG=null;const YR=[null,[[8,30,205,.95,1]],[[8,30,45,1.1,1.15]],[[8,30,140,.7,.85]]],yumaklar=()=>yG||(yG=YR.map(q=>{const g=NG._yumak();if(!q)return g;const o=recolor(g.clone(),q);return o}));
const yagmurla=(l,vurus)=>{const G4=yumaklar(),koy=(x,z,t,e)=>{const m=mk(G4[Math.random()*4|0]);m.position.set(x,30,z);const r=e?.62:rnd(.38,.58);m.scale.setScalar(r);m.rotation.set(rnd(0,6),rnd(0,6),0);S.add(m);yag.push({m,x,z,t:-t,e,r,vurus,dx:rnd(-2,2),dz:rnd(-2,2),w:rnd(5,10)})};
 l.forEach((e,i)=>koy(e.m.position.x,e.m.position.z,Math.min(.7,i*.05),e));for(let i=0;i<(LITE?18:30);i++){const a=rnd(0,PI*2),r=rnd(2.8,10.5);koy(Math.cos(a)*r,Math.sin(a)*r,rnd(0,1.1))}};
const yagAdim=dt=>{const T0=.62;for(const q of [...yag]){q.t+=dt;const m=q.m,u=q.t/T0;if(u<0)continue;if(q.e&&!q.vurdu&&C.foes().includes(q.e)){q.x=q.e.m.position.x;q.z=q.e.m.position.z}m.rotation.x+=q.w*dt;m.rotation.z+=q.w*.4*dt;const yer=q.e?1.4:q.r;
  if(u<1){m.position.set(q.x-(1-u)*2.2,yer+(1-u)*17,q.z);continue}
  if(!q.vurdu){q.vurdu=1;if(q.e){if(C.foes().includes(q.e)){q.e.hp-=q.vurus;q.e.fl=.16;burst(q.x,1.5,q.z,0xf0563f,6)}}else burst(q.x,.3,q.z,0xffb8a8,3,2);C.shake(q.e?.3:.12);sfx.hit()}
  const s=q.t-T0;m.position.set(q.x+q.dx*s,Math.max(q.r*.9,yer+5.5*s-15*s*s),q.z+q.dz*s);m.scale.setScalar(q.r*Math.max(.01,1-Math.max(0,s-.45)/.35));if(s>.8){S.remove(m);yag.splice(yag.indexOf(q),1)}}};
/* rüzgâr çizgileri: ucu kıvrılan beyaz kuşaklar, yol boyunca akıp geçer */
const RZ=LITE?6:9,rzM=()=>new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.0,depthWrite:false,side:T.DoubleSide}),rzN=64,rzG=(()=>{const P=[],I=[],W=.17,yol=u=>{const L=7;if(u<.68){const k=u/.68;return[k*L-L/2,Math.sin(k*5)*.16]}const k=(u-.68)/.32,a=k*PI*2.15,R=.62*(1-k*.45);return[L/2+Math.sin(a)*R,.16*Math.sin(5)+.62-Math.cos(a)*R]};
 for(let i=0;i<=rzN;i++){const u=i/rzN,[x,y]=yol(u),[a,b]=yol(Math.min(1,u+.004)),[c,d]=yol(Math.max(0,u-.004)),l=hyp(a-c,b-d)||1,nx=-(b-d)/l,ny=(a-c)/l,w=W*Math.sin(PI*Math.min(1,.08+u*.92))**.6;P.push(x+nx*w,y+ny*w,0,x-nx*w,y-ny*w,0);if(i<rzN){const j=i*2;I.push(j,j+1,j+2,j+1,j+3,j+2)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);return g})();
const rz=Array.from({length:RZ},(_,i)=>{const m=new T.Mesh(rzG.clone(),rzM());m.frustumCulled=false;m.visible=false;m.userData={t:-i*.28};S.add(m);return m});
const ruzgarCiz=(dt,on)=>{for(const m of rz){const d=m.userData;if(!on&&!m.visible)continue;d.t+=dt;if(d.t<0)continue;if(!m.visible){if(!on)continue;m.visible=true;d.t=0;d.T=rnd(1.1,1.6);d.y=rnd(.7,3);d.x=cat.position.x*.35+rnd(-8,8)-Math.cos(wa)*3;d.z=cat.position.z*.35+rnd(-7,6)-Math.sin(wa)*3;d.a=wa;d.k=rnd(.85,1.3)}
  const u=d.t/d.T;if(u>=1){m.visible=false;d.t=-rnd(.05,.5);continue}const c=Math.cos(d.a),s=Math.sin(d.a);m.position.set(d.x+c*u*4.5,d.y,d.z+s*u*4.5);m.rotation.y=-d.a;/* yönü kameraya doğruysa kuşak yatık durur ki görünsün */m.rotation.x=0;m.scale.setScalar(d.k);m.rotateX(-.75);
  const b=Math.min(1,u*1.55),a=Math.max(0,(u-.35)/.65),n0=Math.floor(a*rzN),n1=Math.ceil(b*rzN);m.geometry.setDrawRange(n0*6,Math.max(0,n1-n0)*6);m.material.opacity=.85*Math.min(1,(1-u)*4)}};
/* ıslak kedi: altında büyüyen su birikintisi; tüy rengi index.html'deki uW ile koyulaşır */
let islak=0;const golM=flatM(0x4fb8ee,.0),gol=new T.Mesh(blobG,golM);gol.visible=false;gol.position.y=.205;S.add(gol);
const islakCiz=dt=>{const w=G.st!='menu'&&G.wet>0&&!(G.down>0)?1:0;islak=clamp(islak+(w?dt/.12:-dt/1.4),0,1);C.wetU.value=islak;gol.visible=islak>.01;if(!gol.visible)return;const c=cat.position;if(w){gol.position.x+=(c.x-gol.position.x)*Math.min(1,dt*14);gol.position.z+=(c.z-gol.position.z)*Math.min(1,dt*14)}gol.scale.setScalar(.35+1*islak);golM.opacity=.78*islak;
 if(w&&Math.random()<dt*34){const a=rnd(0,6.28);C.damla(c.x+Math.cos(a)*.55,rnd(1.1,2.6),c.z+Math.sin(a)*.55,Math.cos(a)*1.6,Math.sin(a)*1.6)}};

/* ---------- her adımda bir kez ---------- */
const step=dt=>{const c=cat.position,air=G.down>0;
 G.mudK=inP(c.x,c.z,'camur')?E.patch.mud:1;const yg=inP(c.x,c.z,'yag');G.gripK=yg?E.patch.oil:Math.min(1,(G.gripK||1)+dt*2.2);
 /* yapışkan iz: çamurla üst üste binmez, hangisi yavaşsa o geçerli */
 const yp=!air&&iz.some(q=>hyp(q.x-c.x,q.z-c.z)<E.iz[2]*q.r*Math.min(1,q.l/E.iz[1]*1.8)+.2);if(yp){G.mudK=Math.min(G.mudK,E.iz[3]);C.tip('iz','Yapışkan iz! Üstünden geçince yavaşlarsın.')}
 /* adım sesleri: ayak yere her değdiğinde */
 if(!air&&hyp(G.vx,G.vz)>.8&&(adim-=dt*hyp(G.vx,G.vz))<=0){adim=1.5;if(yg){sfx.oil();burst(c.x,.3,c.z,yer('yag')?yer('yag')[0]:0xf2c04a,3,1.6)}else if(yp||G.mudK<1){sfx.mud();burst(c.x,.3,c.z,yp?0xc8e06a:yer('camur')?yer('camur')[0]:0x6b4327,4,1.8)}}
 yagAdim(dt);
 if(mod.ruzgar){windT+=dt;wa+=Math.sin(windT*.23)*.22*dt;const g=E.wind*(.75+.45*Math.sin(windT*.9));if(!air){c.x+=Math.cos(wa)*g*dt;c.z+=Math.sin(wa)*g*dt}}
 const [a,b,h]=E.patch.cycle;for(const q of patches)if(q.k=='ocak'){q.t+=dt;const t=q.t%(a+b+h);q.hot=t>a+b?2:t>a?1:0;if(q.hot==2){if(!air&&hyp(c.x-q.x,c.z-q.z)<E.patch.r)hurtCat(E.patch.burn);for(const e of C.foes())if(!e.d.fly&&!e.hid&&hyp(e.m.position.x-q.x,e.m.position.z-q.z)<E.patch.r+e.d.r*.4){e.hp-=E.patch.heat*(e.d.B?.6:CFG.hp(G.L,1)*.5)*dt;if(Math.random()<dt*7)burst(e.m.position.x,.5,e.m.position.z,0xff7a2a,2,2)}if(Math.random()<dt*5)burst(q.x+rnd(-1,1),.3,q.z+rnd(-1,1),0xff8a2b,1,1)}}
 for(const q of [...mort]){q.t+=dt;const u=Math.min(1,q.t/q.T);q.m.position.set(q.sx+(q.x-q.sx)*u,2.6*(1-u)+Math.sin(u*PI)*6.5+.2,q.sz+(q.z-q.sz)*u);q.m.rotation.x+=dt*7;q.m.rotation.y+=dt*3;if(u>=1){S.remove(q.r,q.m);mort.splice(mort.indexOf(q),1);burst(q.x,.4,q.z,0xd99a52,14,4);C.shake(.15);sfx.nest();if(!air&&hyp(c.x-q.x,c.z-q.z)<E.boss.toast[0])hurtCat(E.boss.toast[1]);if(hyp(q.x,q.z)<2.6){hurtNest(E.boss.toast[2]);if(G.st!='play')return}}}};
/* yalnız görüntü */
let adim=0,dr=0;const draw=(dt,t)=>{izCiz(dt);dumanCiz(dt);gazCiz(dt);ruzgarCiz(dt,mod.ruzgar&&G.st=='play');islakCiz(dt);
 for(const q of patches)if(q.c)q.c.material.color.copy(q.hot==2?HOT:q.hot==1?(Math.sin(t*16)>0?WARM:COLD):COLD);redM.opacity=.55+.3*Math.sin(t*12);
 if(rainM.visible){const w=mod.ruzgar?1.6:.2;for(let i=0;i<RN;i++){const p=rp[i];p[1]-=dt*21;p[0]+=Math.cos(wa)*w*dt*4;if(p[1]<0){p[1]=16;p[0]=cat.position.x*.5+rnd(-16,16);p[2]=rnd(-15,13)}rainM.setMatrixAt(i,M4.makeTranslation(p[0],p[1],p[2]))}rainM.instanceMatrix.needsUpdate=true}
 if(mod.ruzgar&&G.st=='play'&&(dr-=dt)<=0){dr=.05;const x=rnd(-10,10)-Math.cos(wa)*4,z=rnd(-9,9)-Math.sin(wa)*4;C.leaf(x,rnd(.6,2.4),z,Math.cos(wa)*7,Math.sin(wa)*7,[0x8cca5c,0xffc531,0xf6a0b4][Math.random()*3|0])}};

/* hangi sürekli ses ne kadar açık: rüzgâr esintiyle, motor biçicinin hızıyla değişir */
const ortam=()=>{if(G.st!='play')return{};const b=C.foes().find(e=>e.k=='bicer');return{ruzgar:mod.ruzgar?.75+.35*Math.sin(windT*.9):0,yagmur:mod.yagmur?1:0,motor:b?b.st==2?1:.7:0,hiz:b?b.st==2?1.75:b.st==1?1.35:1:1}};

/* ---------- harita sayfası (3B) ---------- */
const mapScene=r=>{const s=new T.Scene();s.background=new T.Color([0,0xa9c0c6,0xb9a68c,0x7d5233,0xb0aca1,0x6aa943][r]);s.environment=ENV;s.add(new T.HemisphereLight(0xfff8ec,[0,0x9fb8bc,0x9aa890,0x8a5a3a,0x918a7c,0x6f9a48][r],RICH?.85:1.3));const q=new T.DirectionalLight(0xbfe0ff,.6);q.position.set(12,9,-14);s.add(q);
 const l=s.sun=new T.DirectionalLight(0xfff0d2,RICH?2:2.2);l.position.set(-38,66,30);l.castShadow=true;l.shadow.mapSize.setScalar(LITE?2048:4096);l.shadow.radius=2.4;l.shadow.bias=-.0008;l.shadow.normalBias=.05;Object.assign(l.shadow.camera,{left:-64,right:64,top:64,bottom:-64,near:1,far:180});s.add(l);
 const f=plane(r,150,150,[0,12,14,16,17,17][r]);s.add(f);const put=(parts,x,y,k=1,ry=0,tap='wob')=>{const [X,Z]=mp(x,y),m=place(s,parts,X,Z,ry,k);m.userData.tap=tap;return m},rg=(x,y,n,pal)=>{const [X,Z]=mp(x,y);rug(s,X,Z,n,pal)};
 const door=[[rb(5.6,8.6,.7,.25),0x8a4f2c,[4.6,4.3,.1]],[rb(4.4,7.9,.5,.2),0xffc24d,[4.6,4,.35]],[rb(3.2,2.6,.3,.12),0xf0a63a,[4.6,2,.55]],[rb(3.2,2.9,.3,.12),0xf0a63a,[4.6,5.8,.55]],[ball,0x8a4f2c,[6.3,3.9,.8],.26]];
 const duv=(u,a,c,h=5)=>[[cube,u,[0,7,-.6],[100,14,1]],[cube,a,[0,h/2,-.05],[100,h,.14]],[rb(100,.4,.4,.12),c,[0,h,0]],...door],orta=(i,n,a,b,c)=>i==n-1?a:i%3==2?b:c;
 if(r==1){put([...duv(0xfbe6d4,0xa8d5d6,0xfffaf0),...Array.from({length:44},(_,i)=>[rb(1.86,1.86,.1,.05),(i*7)%5==0?0x7fbcc4:0xb9dfdf,[-43+(i%22)*2+(i>21?0:0),1.35+(i/22|0)*2,.08]]).filter(q=>Math.abs(q[2][0]-4.6)>3.6)],195,150,1,0,0);nap(s,KO[1],334,905,-.25);
  put(P.kuvet(),86,212,.62);put(P.klozet(),344,430,.72,-.5);put(P.lavabo(),44,560,.66,.7);put(P.ordek(),322,640,.95,-.5,'spin');put(P.havluluk(),352,800,.72,-.5);put(P.sepet(),52,740,.8);put(P.kagit(),70,985,.85,.5);put(P.sabun(),312,1040,.85,.3);put(P.sampuan(),336,1180,.85,-.3);put(P.ordek(),70,1130,.7,.6,'spin');
  rg(205,815,11,bPal);rg(215,1235,8,(i,n)=>orta(i,n,0xdfe8e2,0xd8dcc8,0xb9cfca));rg(215,400,8,(i,n)=>orta(i,n,0xdfe8e2,0xb4cfd4,0xc6dad6));
  put(P.kuvet(),-190,420,1);put(P.lavabo(),-150,860,1,.8);put(P.klozet(),560,420,1,-.6);put(P.havluluk(),520,860,1,-.7);put(P.sepet(),-120,1180,1.1);put(P.ordek(),510,1180,1.6,-.4,'spin')}
 else if(r==3){put([...duv(0x8fa893,0x9a5c34,0xc98650,4.4)],195,150,1,0,0);nap(s,KO[3],336,900,-.25);
  put(P.raf(7),66,206,.66);put(P.masa(),66,470,.6,.5);put(P.koltuk(),340,420,.74,-.6);put(P.kure(),348,640,.8,.3,'spin');put(P.kitaplar(5),52,700,.85,.4);put(P.copk(),66,905,.8);put(P.kagitlar(),130,1085,.85,.3);put(P.kursunkalem(),84,1010,.75,.5,'roll');put(P.kitaplar(3),70,1160,.85,-.3);put(P.kitaplar(4),344,1225,.8,-.5);
  rg(205,815,11,cPal);rg(215,1235,8,(i,n)=>orta(i,n,0xd9c9a4,0xb98f78,0xa98270));rg(215,400,8,(i,n)=>orta(i,n,0xd9c9a4,0x94a0a8,0x86949c));
  put(P.raf(8),-200,300,1);put(P.masa(),-190,760,1,.5);put(P.kure(),-130,1130,1.2);put(P.raf(8),580,330,1);put(P.koltuk(),540,760,1.1,-.6);put(P.kitaplar(5),500,1160,1.2)}
 else if(r==4){put([...duv(0xd9d4c6,0x9aa7ae,0xf0ece0,4.4)],195,150,1,0,0);nap(s,KO[4],58,900,.25);
  put(P.araba(),78,250,.62,.2);put(P.tezgah2(6),338,440,.64,-.5);put(P.lastik(),346,620,.78);put(P.kutular(),52,560,.72,.3);put(P.koni(),60,720,.85);put(P.takim(),346,900,.8,-.4);put(P.boya(),160,1105,.75,.3);put(P.lastik(1),66,1040,.75,0,'spin');put(P.koni(),340,1190,.8);put(P.takim(),70,1180,.75,.5);
  rg(205,815,11,gPal);rg(215,1235,8,(i,n)=>orta(i,n,0xd8cfbd,0xc9b394,0xb09c84));rg(215,400,8,(i,n)=>orta(i,n,0xd8cfbd,0x9fae9c,0x8f9f90));
  put(P.araba(),-200,460,1.1,.4);put(P.lastik(),-130,900,1.1);put(P.kutular(),-150,1200,1);put(P.tezgah2(8),580,420,1,-.5);put(P.kutular(),540,820,1.1);put(P.koni(),500,1160,1.2)}
 else if(r==2){put([[cube,0xfbe3b4,[0,7,-.6],[100,14,1]],[cube,0xfffaee,[0,.5,0],[100,1,.4]],...door],195,150,1,0,0);nap(s,KO[2],332,900,-.25);put(P.tezgah(8),60,196,.72);put(P.ocak(),160,196,.72);put(P.dolap(),30,560,.62,.9);put(P.cop(),350,400,.8);put(P.sandalye(),352,770,.72,-.6);put(P.sut(),62,1090,.8,.4);put(P.oklava(),320,1010,.75,.5);put(P.elma(),345,1140,.8,0,'spin');put(P.elma(0x7fb84a),110,660,.7,0,'spin');put(P.elma(0xffc531),40,880,.75,0,'spin');
  rg(205,815,11,kPal);rg(215,1235,8,(i,n)=>i==n-1?0xd8c3a2:i%3==2?0xd6c09f:0xc49d85);rg(215,372,8,(i,n)=>i==n-1?0xd8c3a2:i%3==1?0xc4bb9c:0xaeaa8e);
  put(P.tezgah(10),-190,230,1);put(P.dolap(),-150,640,1,.8);put(P.sandalye(),-120,1080,1,.8);put(P.ocak(),560,300,1);put(P.cop(),520,760,1.1);put(P.sut(),500,1160,1.1)}
 else{put([...P.cit(60),...(E.REG[r+1]?door:[])],195,150,1,0,0);nap(s,KO[5],334,925,-.25);put(P.agac(),40,330,.62);put(P.kulube(),338,420,.72,-.4);put(P.cali(),356,640,.8);put(P.cicek(),70,560,1);put(P.cicek(0xf6a0b4),50,985,.9);put(P.sulama(),70,1085,.8,.5);put(P.mantar(),338,1120,1);put(P.tas(),52,880,.8);put(P.cicek(0x9a7ad0),318,1030,.9);put(P.cicek(0xffa53c),70,700,.9);
  for(const [x,y,w,a] of [[205,815,14,.2],[215,1235,10.5,-.15],[210,372,10,.1]]){const b=blanket(w);const [X,Z]=mp(x,y);b.position.set(X,0,Z);b.rotation.y=a;s.add(b)}
  put(P.agac(),-160,420,1);put(P.cali(),-120,800,1.2);put(P.kulube(),-180,1120,1,.5);put(P.agac(),580,700,1);put(P.cali(),500,1050,1.2);put(P.cicek(),500,430,1.3)}
 const paw=[];for(let i=0;i<E.BOY-1;i++){const [x,y]=mp(...at(i)),[u,v]=mp(...at(i+1)),a=Math.atan2(u-x,v-y),n=11;for(let j=2;j<n-1;j++){const t=j/n,sd=j%2?.32:-.32,X=x+(u-x)*t+Math.cos(a)*sd,Z=y+(v-y)*t-Math.sin(a)*sd,q=(dx,dz,R)=>paw.push([cyl,r==3?0x4a2814:0x7d4a2a,[X+dx*Math.cos(a)+dz*Math.sin(a),.2,Z-dx*Math.sin(a)+dz*Math.cos(a)],[R,.03,R]]);q(0,0,.27);q(-.3,.32,.13);q(0,.42,.13);q(.3,.32,.13)}}
 s.add(mk(phys(geo(paw),'room'),false));return s};
/* ---------- harita sayfası (düz çizim, ?gemini yokken) ---------- */
const mapSvg=(r,paws)=>{const top=(n)=>n?`<path d="M135 120V44q0-20 20-20h80q20 0 20 20v76z" fill="#8a4f2c"/><path d="M145 120V46q0-12 12-12h76q12 0 12 12v74z" fill="#ffc24d"/>`:'',R=(x,y,a,b)=>`<ellipse cx="${x+4}" cy="${y+12}" rx="${a+4}" ry="${b+2}" fill="#5a3a22" opacity=".22"/>`;
 const fl=(x,y,c)=>`<g transform="translate(${x} ${y})">${[0,1,2,3,4,5].map(i=>`<circle cx="${Math.cos(i*1.047)*13}" cy="${Math.sin(i*1.047)*13}" r="9" fill="${c}"/>`).join('')}<circle r="8" fill="#ffc531"/></g>`;
 return `<svg class="bg" viewBox="0 0 390 1120" aria-hidden="true">`+([1,3,4].includes(r)?`<rect width="390" height="1120" fill="${['','#e9efec','','#a67047','#bdb9ae'][r]}"/><ellipse cx="195" cy="640" rx="182" ry="140" fill="#ffffff" opacity=".3"/><rect width="390" height="120" fill="${['','#a8d5d6','','#8fa893','#d9d4c6'][r]}"/>`:r==2?`<rect width="390" height="1120" fill="#f7ead0"/>${Array.from({length:112},(_,i)=>(i+(i/7|0))%2?'':`<rect x="${(i%7)*56}" y="${120+(i/7|0)*63}" width="56" height="63" fill="#8fc4b4"/>`).join('')}
  ${R(195,800,182,140)}<ellipse cx="195" cy="800" rx="182" ry="140" fill="#fff0d2"/><ellipse cx="195" cy="800" rx="170" ry="130" fill="#f0b54a"/><ellipse cx="195" cy="800" rx="120" ry="90" fill="#e8705a"/><ellipse cx="195" cy="800" rx="108" ry="80" fill="#f2c56a"/>
  <rect x="6" y="330" width="70" height="150" rx="12" fill="#8ed0c6"/><path d="M6 385h70" stroke="#5fa89d" stroke-width="4"/><rect x="60" y="345" width="6" height="28" rx="3" fill="#fff"/><rect x="60" y="398" width="6" height="40" rx="3" fill="#fff"/><rect x="290" y="440" width="92" height="84" rx="10" fill="#f0563f"/><rect x="304" y="470" width="64" height="40" rx="6" fill="#2a2028"/><circle cx="312" cy="456" r="5" fill="#fff0d2"/><circle cx="336" cy="456" r="5" fill="#fff0d2"/><circle cx="360" cy="456" r="5" fill="#fff0d2"/><circle cx="70" cy="985" r="22" fill="#e0382c"/><path d="M70 965q4-14 14-16" stroke="#5a3a26" stroke-width="4" fill="none"/>
  <rect width="390" height="120" fill="#fbe3b4"/><rect y="112" width="390" height="12" fill="#fffaee"/>`:
  `<rect width="390" height="1120" fill="#6aa943"/>${[0,1,2,3,4,5,6].map(i=>`<rect y="${120+i*150}" width="390" height="75" fill="#79b84c"/>`).join('')}<g transform="rotate(-7 195 800)"><rect x="42" y="672" width="306" height="256" rx="12" fill="#fff3dc"/>${[0,1,2,3,4].map(i=>`<rect x="${72+i*56}" y="672" width="28" height="256" fill="#e8705a" opacity=".45"/><rect x="42" y="${692+i*48}" width="306" height="24" fill="#e8705a" opacity=".45"/>`).join('')}</g>
  <circle cx="40" cy="350" r="58" fill="#3f8a3d"/><circle cx="64" cy="326" r="40" fill="#4d9a45"/><circle cx="34" cy="352" r="8" fill="#e0382c"/><circle cx="72" cy="340" r="8" fill="#e0382c"/>${fl(330,1046,'#f6a0b4')}${fl(60,985,'#fff3dc')}${fl(350,650,'#f0563f')}${fl(48,560,'#9a7ad0')}${fl(346,300,'#ffa53c')}
  <rect width="390" height="120" fill="#9edbe8"/>${Array.from({length:13},(_,i)=>`<path d="M${i*30+2} 122V48l13-14 13 14v74z" fill="${i%4==2?'#f0dfbe':'#fff3dc'}" stroke="#d8c39c" stroke-width="2"/>`).join('')}`)+(E.REG[r+1]?top(1):'')+paws+`</svg>`};

/* bölüm penceresindeki tanıtım ve uyarı satırları */
const intro=(L,pic)=>{const m=LV[L-1].m||{},gi=k=>C.GEM?`<img src="ui/gemini/i_${{gece:'moon',yag:'oil',ocak:'burner',camur:'mud',ruzgar:'wind',yagmur:'rain'}[k]}.png" alt=""${(E.YER[regOf(L)]||{})[k]?.[3]?` style="filter:${E.YER[regOf(L)][k][3]}"`:''}>`:'',Y=E.YER[regOf(L)]||{},ds=Object.keys(m).filter(k=>m[k]&&E.MOD[k]).map(k=>{const t=Y[k]?Y[k][2]:E.MOD[k];return C.GEM?`<span>${gi(k)}${t}</span>`:t});return (E.NEW[L]||[]).map(([k,n,t])=>`<div class="yeni"><img src="${pic(k)}" alt=""><span><b>${n}</b>${t}</span></div>`).join('')+(ds.length?`<p class="hava">${ds.join(' ')}</p>`:'')};
/* tek model olarak portre (uyarı ve tanıtım) */
const bust=(k,L)=>{const m=make(k,tier(L),0,L);if(k=='clip'){m.children[0].rotation.z=-.1;m.children[1].rotation.z=.1}if(k=='kostebek')m.children[1].visible=false;return m};
const simge=r=>mk(phys(geo(r==1?P.ordek():r==3?P.kitaplar(4):P.takim()),'room'));
return{simge,yer,pose,sik,rengi,yagmurla,ortam,duman,iz,rz,NGP:NG,tier,regOf,make,tg,NG,color,bname,enter,clear,queue,act,stride,dead,armor,yarn,ground,step,draw,mapScene,mapSvg,intro,bust,theme,get mod(){return mod},get patches(){return patches},rooms}};
