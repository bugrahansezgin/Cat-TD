# PROTOTYPE - NOT FOR PRODUCTION
# Yere düşen süt gücü: çatılı süt kutusu. Ölçüler oyun ölçüsüdür: y yukarı, z ön.
#   blender -b --factory-startup --python modeller/sut.py
# Sonra: python modeller/yaratik_yaz.py sut
import os
_d = os.path.dirname(os.path.abspath(__file__))
for _f in ('ortak.py', 'dusmanlar.py', 'dusmanlar2.py'):
    exec(compile(open(os.path.join(_d, _f), encoding='utf8').read(), _f, 'exec'), globals())
OUT = _d
H, R, UST, SIRT = .45, .05, 1.30, 1.72   # yarı en, köşe yuvarlağı, gövde üstü, çatı sırtı


def yuzeyler(name, F, mat):
    """F: [(noktalar, dışa bakan yön)]. Her yüzey kendi köşelerini taşır, kenarlar keskin kalır."""
    me = bpy.data.meshes.new(name); V, Q = [], []
    for p, n in F:
        p = [Vector(P(*q)) for q in p]; m = Vector((0, 0, 0))
        for a, b in zip(p, p[1:] + p[:1]):
            m += a.cross(b)
        if m.dot(Vector(P(*n))) < 0:
            p.reverse()
        Q.append(range(len(V), len(V) + len(p))); V += p
    me.from_pydata(V, [], [list(q) for q in Q]); me.materials.append(mat); me.update()
    o = bpy.data.objects.new(name, me); scene().collection.objects.link(o); o["low"] = 9999
    return o


def cevre(n=16, k=3):
    """Yuvarlak köşeli karenin çevresi: [(x, z, yüz, u)], yüz 0 ön; u yüz içinde -1..1."""
    L, d = [], H - R
    for f in range(4):
        a = f * PI2 / 4; c, s = math.cos(a), math.sin(a)
        for i in range(n + 1):
            u = -1 + 2 * i / n; x, z = u * d, H
            L.append((x * c + z * s, z * c - x * s, f, u))
        for i in range(1, k):
            b = i / k * PI2 / 4; x, z = d + R * math.sin(b), d + R * math.cos(b)
            L.append((x * c + z * s, z * c - x * s, f, 1 + i / k * .12))
    return L


def bant(name, alt, ust, mat):
    """Kutuyu saran renkli kuşak; üst üste binmediği için titreşmez."""
    C = cevre(); n = len(C); me = bpy.data.meshes.new(name)
    V = [P(x, g(f, u), z) for g in (alt, ust) for x, z, f, u in C]
    me.from_pydata(V, [], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]); me.materials.append(mat); me.update()
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(name, me); scene().collection.objects.link(o); o["low"] = 9999


def yuze(f, pts, e):
    """Yüz üstündeki (x, y) çizimini f numaralı yüze, e kadar dışarı koyar."""
    a = f * PI2 / 4; c, s = math.cos(a), math.sin(a); z = H + e
    return [(x * c + z * s, y, z * c - x * s) for x, y in pts], (s, 0, c)


daire = lambda x, y, a, b, n=14: [(x + math.cos(i * PI2 / n) * a, y + math.sin(i * PI2 / n) * b) for i in range(n)]
kutu = lambda x, y, w, h: [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
# kalın, tırnaklı harfler; her biri 0..en, 0..1
HARF = {
    'M': (1.16, [kutu(0, 0, .40, .17), kutu(.76, 0, .40, .17), kutu(.09, 0, .22, 1), kutu(.85, 0, .22, 1), kutu(0, .83, .30, .17), kutu(.86, .83, .30, .17), [(.12, 1), (.36, 1), (.69, .22), (.47, .22)], [(1.04, 1), (.80, 1), (.47, .22), (.69, .22)]]),
    'I': (.46, [kutu(0, 0, .46, .17), kutu(0, .83, .46, .17), kutu(.11, 0, .24, 1)]),
    'L': (.76, [kutu(0, 0, .76, .19), kutu(0, .83, .46, .17), kutu(.11, 0, .24, 1), kutu(.57, 0, .19, .40)]),
    'K': (.96, [kutu(0, 0, .44, .17), kutu(0, .83, .44, .17), kutu(.10, 0, .24, 1), kutu(.58, 0, .38, .17), kutu(.56, .83, .36, .17), [(.30, .36), (.30, .64), (.62, 1), (.88, 1)], [(.36, .56), (.54, .72), (.94, 0), (.66, 0)]])}


def yazi(s, cx, y, h):
    ara = .07; en = sum(HARF[c][0] for c in s) + ara * (len(s) - 1); x = cx - en * h / 2
    for c in s:
        for q in HARF[c][1]:
            yield [(x + a * h, y + b * h) for a, b in q]
        x += (HARF[c][0] + ara) * h


def sut():
    new_scene("Sut"); init_mats()
    ak, gok, mavi = mt("ak", 0xfcfdff, .3), mt("gok", 0x5fb8f7, .3), mt("mavi", 0x0f86e0, .3)
    koyu, acik, yol = mt("koyuyesil", 0x2f7d12, .4), mt("acikyesil", 0x5cab22, .4), mt("yol", 0xd9a066, .5)
    W = lambda f, u: f + (u + 1) / 2.12            # çevre boyunca 0..4, kesintisiz
    dalga = lambda f, u: .20 + .035 * math.sin(W(f, u) * PI2 / 2 * 2)
    sicra = lambda f, u: .72 + .075 * abs(math.sin(W(f, u) * math.pi * 4)) ** .8
    tepe = lambda f, u: .97 + .085 * math.cos(W(f, u) * PI2 - 1.2)
    bant("alt", lambda f, u: .04, dalga, mavi); bant("sut", dalga, sicra, ak); bant("tepeler", sicra, tepe, koyu); bant("gokyuzu", tepe, lambda f, u: UST, gok)
    yuzeyler("taban", [([(-H, .04, -H), (H, .04, -H), (H, .04, H), (-H, .04, H)], (0, -1, 0))], mavi)
    E = .012; bulut, sut_, tp, yl, yz, cz = [], [], [], [], [], []
    for f in range(4):
        # soldaki açık tepe ve üstünden geçen patika
        A = [(-.40 + .62 * i / 14, 0) for i in range(15)]
        tp.append(yuze(f, [(x, .80 + .15 * math.cos((x + .20) / .42 * math.pi / 2)) for x, _ in A] + [(.22, .79), (-.40, .79)], E * .7))
        yl.append(yuze(f, [(-.36, .80), (-.25, .80), (-.17, .87), (-.04, .925), (-.09, .945), (-.24, .90)], E * 1.2))
        for x, y, k in ((-.22, 1.17, 1), (.20, 1.12, .8)):
            bulut += [yuze(f, daire(x + a * k, y + b * k, r * k, r * k * .85, 12), E + i * .002) for i, (a, b, r) in enumerate(((-.075, 0, .05), (0, .02, .068), (.08, 0, .05)))]
            bulut.append(yuze(f, kutu(x - .075 * k, y - .044 * k, .155 * k, .05 * k), E + .007))
        sut_ += [yuze(f, daire(x, y, r, r * 1.35, 10), E * 1.6) for x, y, r in ((-.30, .84, .022), (.05, .85, .026), (.31, .85, .020))]
        if f % 2 == 0:
            yz += [yuze(f, q, E + i * .0004) for i, q in enumerate(yazi("MILK", 0, .42, .222))]
            yz.append(yuze(f, daire(0, .335, .055, .055, 18), E))
        else:   # yan yüz: besin tablosu
            cz += [yuze(f, q, E + i * .0004) for i, q in enumerate((kutu(-.25, .30, .02, .38), kutu(.23, .30, .02, .38), kutu(-.25, .30, .50, .02), kutu(-.25, .66, .50, .02), kutu(-.01, .30, .02, .38)))]
            cz += [yuze(f, kutu(x, .36 + i * .058, w - (i % 2) * .04, .018), E) for x, w in ((-.205, .16), (.04, .16)) for i in range(5)]
    for ad, l, m in (("tepe2", tp, acik), ("yol", yl, yol), ("bulut", bulut, ak), ("damla", sut_, ak), ("yazi", yz, mavi), ("cizgi", cz, mt("cizgi", 0x8b98a6, .5))):
        yuzeyler(ad, l, m)
    # çatı: iki eğik yüz, içe katlanan yanlar, üstte yapışık sırt
    F, K, U, t = [], [], [], .03
    for d in (-1, 1):
        F.append(([(-H, UST, d * H), (H, UST, d * H), (H, SIRT, d * t), (-H, SIRT, d * t)], (0, 1, d)))
        a = (d * .20, SIRT - .03, 0)
        U.append(([(d * H, UST, -H), (d * H, UST, H), a], (d, .5, 0)))
        for z in (-1, 1):
            K.append(([(d * H, UST, z * H), (d * H, SIRT, z * t), a], (d, -.4, -z)))
    yuzeyler("cati", F, mt("cati", 0x4aa9f2, .3)); yuzeyler("yan", U, mt("yan", 0x3a92dc, .4)); yuzeyler("kat", K, mt("kat", 0x2b76bd, .5))
    koy("sirt", lambda q: rbox(q, P(0, SIRT + .075, 0), (2 * H + .01, .20, .075), .03, seg=2), mt("sirt", 0x56b2f6, .3), 120)
    # beyaz tırtıklı kapak, ön eğimin ortasında
    r45 = Euler((math.radians(45), 0, 0)); m = (0, (UST + SIRT) / 2 - .01, (H + t) / 2 - .01)
    koy("kapakdip", lambda q: lathe(q, [(.01, 0), (.185, 0), (.185, .035), (.01, .035)], m, 24, None, r45), mt("kapakdip", 0xd5dde6, .4), 100)
    koy("kapak", lambda q: lathe(q, [(.01, .03), (.158, .03), (.158, .13), (.135, .158), (.01, .162)], m, 40, lambda a, y: 1 + (.035 * math.cos(a * 20) if y < .14 else 0), r45), mt("kapak", 0xffffff, .3), 330)
    stage(.95, 5.6, 28, 2.6)


if bpy.app.background:
    sut()
    print("PAKET sut", cek("sut"))
