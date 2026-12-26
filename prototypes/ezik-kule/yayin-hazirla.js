// PROTOTYPE - NOT FOR PRODUCTION
// Telefona kurulacak sürümü build/ezik-kule-web klasörüne hazırlar:
// yalnızca oyunun kullandığı dosyalar + internetsiz çalışma (service worker).
// Kullanım: node prototypes/ezik-kule/yayin-hazirla.js
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const SRC = __dirname, OUT = path.resolve(SRC, '../../build/ezik-kule-web');

const html = fs.readFileSync(path.join(SRC, 'index.html'), 'utf8');
// index.html'in andığı yerel js/css (sürüm ekiyle) ve dış kütüphaneler
const refs = [...html.matchAll(/(?:src=|href=|\.src=)["']([^"']+?\.(?:js|css)(?:\?[^"']*)?)["']/g)].map(m => m[1]);
const fonts = [...html.matchAll(/href="(https:\/\/fonts\.googleapis\.com[^"]+)"/g)].map(m => m[1]);
const local = refs.filter(u => !/^https?:/.test(u)), remote = refs.filter(u => /^https?:/.test(u));

const walk = d => fs.readdirSync(path.join(SRC, d), { withFileTypes: true })
  .flatMap(e => e.isDirectory() ? walk(d + '/' + e.name) : [d + '/' + e.name]);
const assets = [...walk('ui'), ...walk('ikon'),
  // ses adları oyun kodunda uzantısız geçer ('aday/mini1'); aday klasöründen yalnızca anılanlar alınır
  ...walk('ses').filter(f => f.endsWith('.mp3') && f !== 'ses/muzik1.mp3' /* eski müzik, artık çalınmıyor */ && (!f.startsWith('ses/aday/') || html.includes(f.slice(4, -4))))];
const files = [...new Set(['index.html', 'manifest.webmanifest', ...local.map(u => u.split('?')[0]), ...assets])];

const hash = crypto.createHash('sha1');
for (const f of files) {
  const to = path.join(OUT, f);
  fs.mkdirSync(path.dirname(to), { recursive: true });
  fs.copyFileSync(path.join(SRC, f), to);
  hash.update(f).update(fs.readFileSync(to));
}
fs.writeFileSync(path.join(OUT, 'index.html'), html.replace('</body>',
  "<script>if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js')</script></body>"));

const precache = ['./', ...new Set([...local, ...files]), ...remote];
const sw = `// yayin-hazirla.js üretir, elle düzenleme
const CACHE='ezik-kule-${hash.digest('hex').slice(0, 10)}';
const FILES=${JSON.stringify(precache)},FONTS=${JSON.stringify(fonts)};
self.addEventListener('install',e=>e.waitUntil((async()=>{
  const c=await caches.open(CACHE);
  await c.addAll(FILES.map(u=>new Request(u,{cache:'reload'})));
  for(const u of FONTS){try{const r=await fetch(u);await c.put(u,r.clone());
    await c.addAll([...new Set([...(await r.text()).matchAll(/url\\((https:[^)]+)\\)/g)].map(m=>m[1]))])}catch(err){}}
  await self.skipWaiting()})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  for(const k of await caches.keys())if(k.startsWith('ezik-kule-')&&k!==CACHE)await caches.delete(k);
  await self.clients.claim()})()));
/* kendi dosyalarımız: önce ağ (güncelleme hemen görünsün), ağ yoksa telefondaki kopya.
   dış kütüphane ve yazı tipi: önce telefondaki kopya */
self.addEventListener('fetch',e=>{
  const q=e.request;if(q.method!=='GET')return;
  const own=new URL(q.url).origin===location.origin;
  e.respondWith((async()=>{
    const c=await caches.open(CACHE);
    const saved=async()=>await c.match(q)||await c.match(q,{ignoreSearch:own});
    if(!own){const hit=await saved();if(hit)return hit}
    try{const r=await fetch(q,own?{cache:'no-cache'}:undefined);if(r.ok)c.put(q,r.clone());return r}
    catch(err){const hit=await saved();if(hit)return hit;throw err}
  })());
});
`;
fs.writeFileSync(path.join(OUT, 'sw.js'), sw);
const size = files.reduce((n, f) => n + fs.statSync(path.join(OUT, f)).size, 0);
console.log(`${OUT}\n${files.length + 1} dosya, ${(size / 1048576).toFixed(1)} MB`);
