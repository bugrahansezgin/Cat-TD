# PROTOTYPE - NOT FOR PRODUCTION
# <ad>_paket.json dosyalarını yaratiklar.js listesine ekler ya da yeniler; öbür modellere dokunmaz.
# Kullanım: python yaratik_yaz.py firca deodorant
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, '..', 'yaratiklar.js')
s = open(p, encoding='utf8', newline='').read()
i, j = s.index('window.EK_MODEL=') + 16, s.rindex('}') + 1
d = json.loads(s[i:j])
for n in sys.argv[1:]:
    d[n] = [1] + json.load(open(os.path.join(here, n + '_paket.json')))
open(p, 'w', encoding='utf8', newline='').write(s[:i] + json.dumps(d, separators=(',', ':')) + s[j:])
print({n: sum(map(len, d[n][1:])) // 1024 for n in sys.argv[1:]}, 'KB')
