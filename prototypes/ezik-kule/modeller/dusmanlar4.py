# PROTOTYPE - NOT FOR PRODUCTION
# Diş fırçası ve deodorant. Ölçüler oyun ölçüsüdür: y yukarı, z ön.
# Arka planda çalışır, açık Blender'a dokunmaz:
#   blender -b --factory-startup --python modeller/dusmanlar4.py -- firca deodorant
# Sonra paketleri yaratiklar.js dosyasına ekler: python modeller/yaratik_yaz.py firca deodorant
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
for _f in ('ortak.py', 'dusmanlar.py', 'dusmanlar2.py'):
    exec(compile(open(os.path.join(_d, _f), encoding='utf8').read(), _f, 'exec'), globals())
OUT = _d


def kollar(y, x, hx, mat, r=.095):
    """İki yana açık, tombul kollar."""
    for d in (-1, 1):
        koy("kol", lambda q: (tube(q, [P(d * x, y, .04), P(d * (x + .16), y - .10, .10), P(d * hx, y - .28, .18)], r, r * 1.2, steps=5), ball(q, P(d * (hx - .07), y - .27, .27), r * .55)), mat, 170, .018, 5)


def kusak(q, R, alt, ust, n=60, m=5):
    """Gövdeyi saran renkli kuşak; alt ve ust açıya göre yükseklik. Kenarı boyadan net durur, hafif ağda da bozulmaz."""
    rows = []
    for j in range(m + 1):
        ring = []
        for i in range(n):
            a = PI2 * i / n
            y = alt(a) + (ust(a) - alt(a)) * j / m
            k = R(y) - (.02 if j in (0, m) else 0)
            ring.append(q.verts.new(P(math.sin(a) * k, y, math.cos(a) * k)))
        rows.append(ring)
    for u, v in zip(rows, rows[1:]):
        for i in range(n):
            q.faces.new((u[i], u[(i + 1) % n], v[(i + 1) % n], v[i]))


def firca():
    """Diş fırçası: gövdesi sap, kafası öne bakan kıllar; kılların üstünde macun."""
    new_scene("Firca"); init_mats()
    tl = 0x12a89c
    b = Body([(.01, .20), (.24, .21), (.37, .30), (.43, .52), (.44, .80), (.41, 1.05), (.32, 1.26), (.20, 1.42), (.145, 1.54), (.14, 1.70), (.01, 1.72)], cheek=.03, cheek_y=.72, cheek_a=.7, frown=.01, frown_y=1.0)
    bm = bmesh.new(); b.add(bm, 96, 80)
    o = part("sap", bm, mt("sap", tl, .25, attr="Col"), low=760)
    boya(o, tl, 0x4fd6c8, 0x0c756e, .2, 1.6, .06)
    # sapın altındaki beyaz lastik şeritler
    for y in (.33, .46):
        koy("serit", lambda q: kusak(q, lambda t: b.radius(t) + .014, lambda a: y - .035, lambda a: y + .035, 40, 3), mt("serit", 0xf7fbfa, .4), 240)
    yuz(o, .92, .185, .115, .665, .11, mt("kas", 0x0a4f4a), mt("agiz", 0x073a37))
    # kafa plakası, kıl demetleri, macun
    koy("plaka", lambda q: rbox(q, P(0, 2.02, -.02), (.50, .86, .17), .08), mt("plaka", tl, .25), 200)
    ak, mv = mt("kil", 0xffffff, .6), mt("kilmavi", 0x3f8fe8, .6)
    for i in range(6):
        for j in range(4):
            x, y = (j - 1.5) * .112, 1.69 + i * .132
            dis = i in (0, 5) or j in (0, 3)
            koy("kil", lambda q: tube(q, [P(x, y, .05), P(x * 1.12, y + (y - 2.02) * .05, .40 if dis else .36)], .052, .060, sides=8, steps=1, caps=False), ak if dis else mv, 28)
    m = koy("macun", lambda q: (tube(q, [P(.0, 1.72, .43), P(-.09, 1.84, .47), P(.09, 1.98, .48), P(-.09, 2.12, .48), P(.07, 2.26, .49), P(.0, 2.38, .56), P(-.02, 2.44, .66)], .115, .055, steps=7, sides=14)), mt("macun", 0xffffff, .15, attr="Col"), 620)
    paint(m, lambda x, y, z: mix(lin(0xffffff), lin(0xff4f6e), sm(math.sin(y * 24 + x * 9), .35, .7)))
    g = mt("kol", tl, .3)
    kollar(.80, .38, .66, g)
    koy("ayak", lambda q: ayak(q, .20, .165, .09), mt("ayak", 0x0c756e, .35), 220)
    stage(1.2, 7)


def deodorant():
    """Sprey deodorant: beyaz kutu, mor dalga, gümüş omuz; başlığın deliği öne bakar."""
    new_scene("Deodorant"); init_mats()
    b = Body([(.01, .20), (.44, .20), (.505, .25), (.51, .34), (.51, .80), (.51, 1.30), (.50, 1.38), (.01, 1.40)], cheek=0, frown=0)
    bm = bmesh.new(); b.add(bm, 120, 90)
    o = part("kutu", bm, mt("kutu", 0xffffff, .2, attr="Col"), low=420)
    paint(o, lambda x, y, z: mix(lin(0xe4e2f2), lin(0xffffff), sm(y, .5, 1.0)))
    dalga = lambda a: .54 + .07 * math.sin(a * 3 + .6)
    koy("dalga2", lambda q: kusak(q, lambda t: .522, lambda a: .30, lambda a: dalga(a) + .075, 60, 3), mt("dalga2", 0xc79af5, .25), 360)
    koy("dalga", lambda q: kusak(q, lambda t: .530, lambda a: .24, dalga, 60, 3), mt("dalga", 0x7a45cc, .25), 360)
    koy("ustserit", lambda q: kusak(q, lambda t: .524, lambda a: 1.28, lambda a: 1.38, 40, 3), mt("ustserit", 0x8a55dc, .25), 240)
    yuz(o, .98, .215, .13, .735, .13, mt("kas", 0x4a2a86), mt("agiz", 0x3a1f6e))
    st, pr, wh = mt("gumus", 0xc4ccd6, .2), mt("mor", 0x7a45cc, .25), mt("beyaz", 0xf6f6fa, .3)
    koy("dip", lambda q: lathe(q, [(.01, .15), (.48, .15), (.53, .19), (.53, .25), (.49, .28), (.01, .28)], sides=48), st, 180)
    koy("omuz", lambda q: lathe(q, [(.01, 1.36), (.52, 1.36), (.545, 1.40), (.52, 1.45), (.46, 1.53), (.34, 1.61), (.24, 1.65), (.01, 1.66)], sides=48), st, 260)
    koy("bilezik", lambda q: lathe(q, rounded_disc(.25, .10, .03, 1.62), sides=36), wh, 110)
    koy("baslik", lambda q: lathe(q, [(.01, 1.70), (.215, 1.70), (.225, 1.76), (.22, 1.98), (.19, 2.05), (.10, 2.06), (.01, 2.03)], sides=36), pr, 220)
    koy("agizlik", lambda q: zs(q, [(.10, .16), (.105, .25), (.085, .285), (.01, .285)], 0, 1.90, sides=20), st, 90)
    koy("delik", lambda q: rbox(q, P(0, 1.90, .285), (.11, .035, .02), .009, seg=2), MAT['black'], 40)
    kollar(.86, .47, .74, pr)
    koy("ayak", lambda q: ayak(q, .27, .20, .22), mt("ayak", 0x5b31a8, .35), 220)
    stage(1.05, 6.4)


YENI4 = ['firca', 'deodorant']


if bpy.app.background:
    for k in [a for a in sys.argv if a in YENI4] or YENI4:
        globals()[k]()
        print("PAKET", k, cek(k))
