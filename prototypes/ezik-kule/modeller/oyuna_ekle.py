# PROTOTYPE - NOT FOR PRODUCTION
# <ad>_paket.json dosyasını index.html içindeki MODEL satırına yazar.
# Kullanım: python oyuna_ekle.py salatalik=cuc portakal=org
# Yavrular: python oyuna_ekle.py yavrular (yavrular_oyun.json dosyasını KITD satırına yazar)
# Ana kedi: python oyuna_ekle.py ana (ana_oyun.json dosyasını HEROD satırına yazar)
import io, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
page = os.path.join(here, '..', 'index.html')
s = io.open(page, encoding='utf-8', newline='').read()
m = re.search(r'^const MODEL=(\{.*\});\r?$', s, re.M)
assert m, 'MODEL satiri yok'
data = json.loads(m.group(1))
kits = hero = None
for a in sys.argv[1:]:
    if a == 'yavrular':
        kits = json.load(open(os.path.join(here, 'yavrular_oyun.json')))
        continue
    if a == 'ana':
        hero = json.load(open(os.path.join(here, 'ana_oyun.json')))
        continue
    name, key = a.split('=')
    data[key] = json.load(open(os.path.join(here, name + '_paket.json')))
s = s[:m.start(1)] + json.dumps(data, separators=(',', ':')) + s[m.end(1):]
if kits:
    k = re.search(r'^const KITD=(\[.*\]);\r?$', s, re.M)
    assert k, 'KITD satiri yok'
    s = s[:k.start(1)] + json.dumps(kits, separators=(',', ':')) + s[k.end(1):]
if hero:
    k = re.search(r'^const HEROD=(\{.*\});\r?$', s, re.M)
    assert k, 'HEROD satiri yok'
    s = s[:k.start(1)] + json.dumps(hero, separators=(',', ':')) + s[k.end(1):]
io.open(page, 'w', encoding='utf-8', newline='').write(s)
print({k: sum(map(len, v)) // 1024 for k, v in data.items()}, 'KB')
