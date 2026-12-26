# PROTOTYPE - NOT FOR PRODUCTION
# ortak.py, dusmanlar.py ve dusmanlar2.py'den sonra Blender'da çalışır: kullanıcı notlarıyla yenilenen modeller.
# Ölçüler oyun ölçüsüdür: y yukarı, z ön.


def levha3(bm, poly, z0, z1, bev=.03):
    """Düz levha: önden görünüşü (x, y) verilen, kenarı yuvarlatılmış parça."""
    t = bmesh.new()
    f = t.faces.new([t.verts.new(P(x, y, z0)) for x, y in poly])
    r = bmesh.ops.extrude_face_region(t, geom=[f])
    for v in r['geom']:
        if isinstance(v, bmesh.types.BMVert):
            v.co += P(0, 0, z1 - z0)
    if bev:
        bmesh.ops.bevel(t, geom=[e for e in t.edges if abs(e.verts[0].co.y - e.verts[1].co.y) < 1e-5], offset=bev, segments=3, profile=.5, affect='EDGES')
    m = bpy.data.meshes.new("t"); t.to_mesh(m); t.free(); bm.from_mesh(m); bpy.data.meshes.remove(m)


def halka2(bm, cx, cy, rx, ry, r, z=0, rot=0, n=40, flat=1.0):
    pts = []
    for i in range(n + 1):
        a = PI2 * i / n
        x, y = math.sin(a) * rx, math.cos(a) * ry
        pts.append(P(cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot), z))
    tube(bm, pts, r, sides=12, caps=False, steps=1, flat=flat)


def makas(d):
    """Kedi tırnak makasının bir yarısı; mil (0, 0) noktasında. d: sapın yanı. Bıçağı karşı yandadır."""
    new_scene("Makas" + ("A" if d < 0 else "B")); init_mats()
    b, z = -d, d * .055
    st = mt("celik", 0xc9d0d4, .25)
    # bıçak: yuvarlak uç, iç kenarda tırnağın girdiği yarım ay
    poly = [(b * -.17, -.22), (b * .20, -.24), (b * .36, .10), (b * .46, .50), (b * .47, .80), (b * .36, .98), (b * .20, 1.02), (b * .08, .94), (b * .05, .86)]
    for i in range(1, 8):
        a = math.pi * i / 8
        poly.append((b * (.05 + .19 * math.sin(a)), .66 + .20 * math.cos(a)))
    poly += [(b * .03, .46), (b * .0, .30), (b * -.14, .12)]
    if d > 0:
        poly = poly[::-1]
    koy("bicak", lambda q: levha3(q, poly, z - .06, z + .06, .022), st, 420)
    # beyaz boyun, önünde yeşil tutamak ve tırtıklar
    wh, gr = mt("beyaz", 0xf6f6f2, .3), mt("yesil", 0x6cab2c, .35)
    koy("boyun", lambda q: tube(q, [P(d * .06, -.10, z), P(d * .22, -.32, z), P(d * .33, -.52, z)], .16, .14, steps=5, flat=.8), wh, 170)
    koy("halka_beyaz", lambda q: halka2(q, d * .56, -.93, .40, .50, .125, z - .02, d * .16, flat=1.15), wh, 420)
    koy("halka_yesil", lambda q: halka2(q, d * .575, -.93, .41, .51, .115, z + .05, d * .16, flat=1.15), gr, 420)
    koy("tirtik", lambda q: [tube(q, [P(d * (.23 + i * .055) - .09, -.36 - i * .10, z + .15), P(d * (.23 + i * .055) + .09, -.34 - i * .10, z + .15)], .032, steps=2, sides=8) for i in range(3)], gr, 120)
    # göz ve kaş bıçağın üstünde
    ex, ey = b * .21, .26
    eye_black(P(ex, ey, z + .075 if d > 0 else z + .17), 0, .135)
    zf = z + .10 if d > 0 else z + .19
    koy("kas", lambda q: tube(q, [P(ex - b * .16, ey + .13, zf + .07), P(ex, ey + .19, zf + .07), P(ex + b * .17, ey + .27, zf + .04)], .045, .058, steps=4), MAT['brow'], 80)
    if d < 0:  # göz yuvası önde kalsın diye arka bıçağın gözü ince bir çıkıntıda durur
        koy("yuva", lambda q: ball(q, P(ex, ey, z + .09), .13, (1, .8, 1)), st, 60)
    else:
        koy("mil", lambda q: (tube(q, [P(0, 0, .02), P(0, 0, .15)], .15, caps=False, steps=2, sides=24), ball(q, P(0, 0, .15), .12, (1, .45, 1))), mt("mil", 0x9aa1a6, .3), 130)
        koy("agiz", lambda q: tube(q, [P(-.12, -.235, .19), P(0, -.19, .21), P(.12, -.235, .19)], .024, steps=4, sides=8), MAT['black'], 40)
    stage(0, 5, height=.6)


def sise():
    """Fısfıs gövdesi: kolsuz, bacaksız, düz dipli sprey şişesi. Karnı etiket için düz silindirdir."""
    new_scene("Sise"); m = init_mats()
    b = Body([(.01, .0), (.52, .01), (.64, .07), (.68, .20), (.685, .60), (.685, 1.05), (.68, 1.30), (.655, 1.52), (.58, 1.74), (.45, 1.93), (.33, 2.06), (.28, 2.14), (.27, 2.22), (.01, 2.24)], cheek=0, frown=0)
    bm = bmesh.new(); b.add(bm, 96, 80)
    o = part("sise", bm, mt("sise", 0x9bdbe5, .16, attr="Col"), low=900)
    def su(x, y, z):
        c = mix(lin(0x3f9fc4), lin(0x7fcfe6), sm(y, .0, 1.5))
        c = mix(c, lin(0xd6f0f6), sm(y, 1.72, 1.76))
        c = mix(c, lin(0xffffff), .8 * math.exp(-((y - 1.74) / .02) ** 2))
        # camın yan parlaması
        a = math.atan2(x, z)
        return mix(c, lin(0xe6f8fc), .75 * math.exp(-((a + .95) / .10) ** 2) * sm(y, .3, .5) * (1 - sm(y, 1.5, 1.7)))
    paint(o, su); o["sinir"] = .06
    yuz(o, 1.46, .27, .15, 1.17, .13, mt("kas", 0x1f4f66), mt("agiz", 0x1f4f66))
    koy("dip", lambda q: lathe(q, [(.01, -.0), (.60, .0), (.70, .05), (.70, .13), (.66, .17), (.01, .17)], sides=48), mt("dip", 0x3f9fc4, .3), 150)
    stage(1.2, 7)


def siskafa(n):
    """Sprey başlığı; n: ağızlık sayısı."""
    new_scene("SisKafa%d" % n); m = init_mats()
    red, wh = mt("kirmizi", 0xe23b32, .3), mt("beyaz", 0xf4f4f0, .3)
    koy("halka", lambda q: lathe(q, rounded_disc(.36, .27, .04, 2.12), sides=120, mod=lambda a, y: 1 - .07 * sm(math.cos(a * 20), .2, .8)), red, 300)
    koy("pompa", lambda q: lathe(q, rounded_disc(.17, .28, .02, 2.36), sides=28), wh, 70)
    koy("kafa", lambda q: slab(q, dense([(.62, 3.16), (.05, 3.14), (-.22, 3.04), (-.42, 2.84), (-.52, 2.64), (-.50, 2.54), (-.42, 2.52), (-.24, 2.54), (-.19, 2.46), (.10, 2.46), (.18, 2.62), (.34, 2.78), (.62, 2.82)]), -.21 * (1 + .5 * (n - 1)), .21 * (1 + .5 * (n - 1)), 8, lambda x, y, z: (x * (1 - .25 * sm(y, 2.85, 3.16)) * (1 if z > 0 else .75), y, z)), red, 330, .02, 10)
    for x in ([0] if n == 1 else [-.21, .21]):
        rot = Euler((0, 0, 0 if n == 1 else math.radians(9 if x > 0 else -9)))
        koy("bilezik", lambda q: rbox(q, P(x, 2.99, .66), (.40, .38, .14), .05, rot), wh, 90)
        koy("agizlik", lambda q: rbox(q, P(x * 1.12, 2.99, .84), (.29, .28, .28), .06, rot), red, 100)
        koy("delik", lambda q: ball(q, P(x * 1.22, 2.99, .985), .075, (1, .4, 1), 2), m['black'], 50)
    koy("tetik", lambda q: slab(q, dense([(.34, 2.82), (.58, 2.82), (.62, 2.62), (.72, 2.40), (.88, 2.22), (.86, 2.14), (.76, 2.13), (.60, 2.32), (.44, 2.56)]), -.13, .13, 4), wh, 150, .018, 5)
    stage(2.6, 5, height=3)


def tac():
    """Taç: iç yarıçapı 1, tabanı y=0. Oyunda kafaya göre küçültülür."""
    new_scene("Tac"); init_mats()
    N, W = 6, 144
    top = lambda a: .42 + .78 * (.5 + .5 * math.cos(a * N)) ** 1.7
    R = lambda y: 1.04 + .20 * (y / 1.2) ** 1.4
    def govde(q):
        rows = []
        for r0, ys in ((.0, [0, .2, .4, .6, .8, .93, 1.0]), (-.11, [1.0, .93, .8, .6, .4, .2, 0])):
            for t in ys:
                ring = []
                for i in range(W):
                    a = PI2 * i / W
                    y = top(a) * t
                    r = R(y) + r0
                    ring.append(q.verts.new(P(math.sin(a) * r, y, math.cos(a) * r)))
                rows.append(ring)
        for u, v in zip(rows, rows[1:] + rows[:1]):
            for i in range(W):
                q.faces.new((u[i], u[(i + 1) % W], v[(i + 1) % W], v[i]))
    o = koy("tac", govde, mt("altin", 0xffc22e, .25, attr="Col"), 900)
    paint(o, lambda x, y, z: mix(lin(0xe8960f), lin(0xffd95a), sm(y, .05, 1.0)))
    g2 = mt("altin2", 0xffd34a, .25)
    koy("bant", lambda q: (torus(q, (0, .04, 0), 1.05, .10, 10, 48), torus(q, (0, .40, 0), 1.09, .045, 8, 48)), g2, 620)
    for i in range(N):
        a = PI2 * i / N
        s, c = math.sin(a), math.cos(a)
        koy("uc", lambda q: ball(q, P(s * R(1.2) * .98, 1.27, c * R(1.2) * .98), .15, sub=2), g2, 70)
        koy("tas", lambda q: ball(q, P(s * 1.09, .22, c * 1.09), .13, (1.0, 1.0, 1.0), 2), mt("tas", (0xe0263c, 0x2f8fe0)[i % 2], .1), 60)
        b = a + PI2 / N / 2
        koy("inci", lambda q: ball(q, P(math.sin(b) * 1.10, .22, math.cos(b) * 1.10), .065, sub=1), mt("inci", 0xfff6e0, .2), 20)
    k = koy("kadife", lambda q: lathe(q, [(.01, .02), (.96, .02), (.97, .20), (.90, .42), (.70, .60), (.40, .70), (.01, .73)], sides=36, mod=lambda a, y: 1 - .06 * abs(math.sin(a * 3)) * sm(y, .2, .6)), mt("kadife", 0xc02a48, .9, attr="Col"), 220)
    paint(k, lambda x, y, z: mix(lin(0x8a1730), lin(0xd8405c), sm(y, .1, .7)))
    stage(.6, 6.5, height=3.2)


def fisk2():
    """Bahçe fıskiyesi: geniş su çanağını kafasında taşıyan taş ayak; yüz ayakta."""
    new_scene("Fisk"); m = init_mats()
    st = mt("tas", 0xe6dcc6, .6, attr="Col")
    o = koy("govde", lambda q: lathe(q, [(.01, .22), (.74, .22), (.90, .34), (1.02, .60), (1.04, .92), (.96, 1.22), (.80, 1.46), (.66, 1.62), (.62, 1.78), (.01, 1.80)], sides=72), st, 800, .03, 2)
    boya(o, 0xe6dcc6, 0xfffaec, 0xb09f84, .2, 1.8, .18)
    koy("etek", lambda q: lathe(q, [(.01, .10), (1.10, .10), (1.16, .16), (1.14, .28), (1.0, .36), (.01, .36)], sides=48), mt("etek", 0xc9b898, .6), 180)
    c = koy("canak", lambda q: lathe(q, [(.01, 1.62), (.62, 1.62), (1.05, 1.72), (1.42, 1.92), (1.62, 2.16), (1.72, 2.22), (1.72, 2.34), (1.60, 2.38), (1.50, 2.32), (1.46, 2.22), (.01, 2.20)], sides=84, mod=lambda a, y: 1 + .035 * math.cos(a * 12) * sm(y, 1.65, 1.95)), mt("canak", 0xe6dcc6, .6, attr="Col"), 760)
    paint(c, lambda x, y, z: mix(mix(lin(0xa8967a), lin(0xf2e9d6), sm(y, 1.6, 2.2)), lin(0x3f9fd0), .9 * sm(math.cos(math.atan2(x, z) * 12), .55, .8) * sm(y, 1.78, 1.86) * (1 - sm(y, 2.06, 2.14))))
    su = koy("su", lambda q: lathe(q, [(.01, 2.20), (1.50, 2.20), (1.50, 2.27), (.9, 2.29), (.01, 2.29)], sides=60), mt("su", 0x49b4ea, .08, attr="Col"), 420)
    paint(su, lambda x, y, z: mix(lin(0x3aa6e4), lin(0xd4f3ff), .85 * sm(math.sin(math.hypot(x, z) * 17), .55, .9)))
    yuz(o, 1.02, .36, .20, .62, .2, mt("kas", 0x7a6446), mt("agiz", 0x5a4830))
    for d in (-1, 1):
        p, n = ray(o, d * .70, .76)
        koy("yanak", lambda q: ball(q, p - n * .03, .13, (1, .35, .7)), mt("yanak", 0xf0a08a, .6), 40)
    koy("ayak", lambda q: [ball(q, P(d * .55, .16, z), .27, (1.05, 1.2, .7)) for d in (-1, 1) for z in (-.45, .5)], mt("ayak", 0xb09f84, .6), 300)
    stage(1.6, 11, height=5)


def fiskbas2():
    """Fıskiyenin dönen üstü: küçük çanak, dört sarı meme ve çanağa dökülen su yayları."""
    new_scene("FiskBas"); m = init_mats()
    b = koy("sutun", lambda q: lathe(q, [(.01, 2.22), (.34, 2.22), (.24, 2.36), (.20, 2.60), (.30, 2.78), (.62, 2.90), (.80, 3.04), (.84, 3.10), (.80, 3.16), (.70, 3.13), (.01, 3.12)], sides=56), mt("tas", 0xf2e9d6, .6, attr="Col"), 420)
    paint(b, lambda x, y, z: mix(lin(0xb8a688), lin(0xfffaec), sm(y, 2.3, 3.1)))
    koy("su", lambda q: lathe(q, [(.01, 3.12), (.72, 3.12), (.70, 3.17), (.01, 3.18)], sides=36), mt("su", 0x5cc0f0, .08), 90)
    koy("tepe", lambda q: lathe(q, [(.01, 3.14), (.20, 3.14), (.13, 3.30), (.22, 3.42), (.24, 3.54), (.14, 3.66), (.01, 3.70)], sides=28), mt("sari", 0xffc531, .2), 170)
    for i in range(4):
        a = i * math.pi / 2
        c, s = math.sin(a), math.cos(a)
        A = lambda r, y: P(c * r, y, s * r)
        koy("meme", lambda q: tube(q, [A(.16, 3.42), A(.36, 3.52)], .10, .13, caps=False, steps=2, sides=16), mt("meme", 0xffc531, .2), 60)
        w = koy("yay", lambda q: tube(q, [A(.36, 3.52), A(.62, 3.72), A(.92, 3.60), A(1.14, 3.10), A(1.24, 2.32)], .085, .13, steps=5, sides=10), mt("yay", 0x8fdcff, .06, attr="Col"), 170)
        paint(w, lambda x, y, z: mix(lin(0x6fcaf6), lin(0xeafaff), .5 + .5 * math.sin(math.hypot(x, z) * 16)))
        koy("sicrama", lambda q: [ball(q, A(1.24, 2.32) + Vector((math.cos(k * 1.57) * .15, math.sin(k * 1.57) * .15, .04)), .075, sub=1) for k in range(4)], mt("sicrama", 0xeafaff, .1), 80)
    stage(3, 8, height=5)


def kurut2():
    kurut()
    ps = {}
    for o in parts():
        ps.setdefault(o.name.split('.')[0], []).append(o)
    g = ps['kurut'][0]
    boya(g, 0x30313a, 0x4c4e5a, 0x222229, .1, 3.2, .05)
    def renk(k, h):
        for o in ps.get(k, []):
            o.data.materials[0].diffuse_color = lin(h)
            o.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = lin(h)
    for k, h in dict(huni=0x3c3e49, arka=0xaab0b8, tetik=0xe23b32, ayak=0x3c3e49, kablo=0x9aa0a8, kas=0xe23b32).items():
        renk(k, h)
    # arkadaki gri ızgara: gövde üstünde belirgin kapak
    koy("arkakapak", lambda q: zs(q, [(.01, -1.40), (.50, -1.39), (.74, -1.30), (.86, -1.14), (.88, -1.02), (.01, -1.0)], 0, 2.12), mt("arkakapak", 0x9aa0a8, .35), 200)
    for o in ps['arka']:
        o.location.y += .11
        renk('arka', 0x5c616a)
    koy("serit", lambda q: zs(q, [(1.075, -.36), (1.12, -.33), (1.12, -.22), (1.07, -.19)], 0, 2.12), mt("serit", 0xaab0b8, .3), 260)
    # siyah gövdede göz kaybolmasın: sarı göz akı
    for e in ps['goz']:
        n = Vector((math.sin(e.rotation_euler.z), -math.cos(e.rotation_euler.z), 0))
        koy("gozak", lambda q: ball(q, Vector(e.location) - n * .055, .37, (1, 1, 1.0), 4), mt("gozak", 0xffd84a, .2), 170)
        e.scale = (.8, .8, .8)
        e.location = Vector(e.location) + n * .235 + Vector((0, 0, .05))
    for e in ps['parilti']:
        e.location = Vector(e.location) + Vector((0, -.21, .05))
    for e in ps['kas']:
        e.location = Vector(e.location) + Vector((0, -.15, -.05))


def bicer2():
    """Tekerleksiz gövde; tekerlekler oyunda ayrı döner."""
    bicer()
    for o in parts():
        if o.name.split('.')[0] in ('teker', 'jant', 'gobek'):
            bpy.data.objects.remove(o, do_unlink=True)
    koy("dingil", lambda q: [tube(q, [P(-1.35, y, z), P(1.35, y, z)], .09, steps=2, sides=10) for y, z in ((.50, .95), (.56, -1.05))], mt("dingil", 0x4a4f58, .4), 90)
    koy("egzoz", lambda q: tube(q, [P(.62, 2.2, -.55), P(.80, 2.45, -.75), P(.80, 2.75, -.95)], .13, .16, steps=4, sides=14), mt("egzoz", 0xb4bac2, .3), 110)


def teker():
    """Tekerlek: ekseni x, merkezi sıfırda, yarıçapı .5. Beş kollu jant dönüşü belli eder."""
    new_scene("Teker"); init_mats(); r = .5
    def lastik(q):
        lathe(q, [(.01, -.19), (r * .60, -.19), (r * .90, -.18), (r, -.10), (r, .10), (r * .90, .18), (r * .60, .19), (.01, .19)], sides=72, mod=lambda a, y: 1 + .05 * sm(math.cos(a * 12), .1, .5) if abs(y) < .15 else 1)
        for v in q.verts[:]:
            v.co = P(v.co.z, v.co.x, -v.co.y)
    koy("lastik", lastik, mt("lastik", 0x2b2b33, .7), 420)
    for s in (-1, 1):
        koy("jant", lambda q: [tube(q, [P(s * .20, 0, 0), P(s * .20, math.cos(k * PI2 / 5) * .27, math.sin(k * PI2 / 5) * .27)], .06, steps=2, sides=8) for k in range(5)], mt("jant", 0xe8ecf0, .25), 180)
        koy("cember", lambda q: tube(q, [P(s * .195, math.cos(k * PI2 / 24) * .29, math.sin(k * PI2 / 24) * .29) for k in range(25)], .035, caps=False, steps=1, sides=8), mt("cember", 0xaab4c0, .25), 200)
        koy("gobek", lambda q: ball(q, P(s * .22, 0, 0), .10, sub=2), mt("gobek", 0xffc531, .2), 40)
    stage(0, 3, height=.6, az=60)


def tencere2():
    tencere()
    for o in parts():
        k = o.name.split('.')[0]
        if k == 'govde':
            boya(o, 0x2f6fc0, 0x4f8fdc, 0x235596, .28, 1.3, .05)
        if k == 'kapak':
            paint(o, lambda x, y, z: mix(lin(0x2a63b0), lin(0x5a9ae6), sm(y, 1.3, 1.68)))
        if k in ('agiz_halka', 'topuz', 'kulp'):
            h = 0x16264e
            o.data.materials.clear(); o.data.materials.append(mt(k, h, .15))


def ari2():
    ari()
    for o in parts():
        if o.name.split('.')[0] == 'igne':
            bpy.data.objects.remove(o, do_unlink=True)
    # iğne: çelik, aşağı doğru kıvrık, sivri
    koy("igne", lambda q: (tube(q, [P(0, 1.47, -.70), P(0, 1.44, -.92), P(0, 1.33, -1.16), P(0, 1.12, -1.36)], .135, .004, steps=6, sides=14, caps=False), ball(q, P(0, 1.47, -.70), .135)), mt("igne", 0xb4b6b8, .2), 200)
    koy("bilezik", lambda q: tube(q, [P(math.sin(a) * .15, 1.465 + math.cos(a) * .15, -.76) for a in np.linspace(0, PI2, 19)], .035, caps=False, steps=1, sides=8), mt("bilezik", 0x86888c, .3), 130)


def kostebekkol():
    """Sağ kol, omuzu (.50, .86, .10); oyunda aynalanıp iki yana takılır."""
    new_scene("KostebekKol"); init_mats()
    koy("kol", lambda q: (tube(q, [P(.46, .88, .08), P(.72, .74, .26), P(.74, .52, .46)], .19, .20, steps=5), ball(q, P(.74, .48, .52), .23, (1.1, 1.0, .8))), mt("kol", 0x6b4a38, .85), 260, .02, 5)
    koy("avuc", lambda q: ball(q, P(.74, .47, .60), .17, (1.1, .9, .7)), mt("avuc", 0xf0a090, .6), 60)
    koy("pence", lambda q: [tube(q, [P(.74 + i * .13, .46, .66), P(.74 + i * .15, .38, .86), P(.74 + i * .155, .22, .97)], .066, .012, steps=4, sides=8) for i in (-1, 0, 1)], mt("pence", 0xfff0d2, .3), 170)
    stage(.7, 5)


def sarim(q, c, r, n=5, kalin=.13, seed=1):
    """Yumağın üstüne sarılı ipler: değişik eksenlerde demetler, sonraki demet öncekinin üstünde."""
    e = Euler((seed * 1.3, seed * .7, seed * 2.1))
    for i, (ax, m) in enumerate((((0, 0, 1), 2), ((1, 0, .1), 2), ((.1, 1, 0), 1), ((1, 1, .8), 1))[:n]):
        ax = Vector(ax).normalized(); ax.rotate(e)
        u = ax.orthogonal().normalized(); v = ax.cross(u)
        for k in range(-m, m + 1):
            h = k * kalin * 1.8
            w = math.sqrt(max(0, 1 - h * h)) + .02 * i
            tube(q, [Vector(c) + (ax * h + (u * math.cos(t) + v * math.sin(t)) * w) * r for t in np.linspace(0, PI2, 14)], r * kalin, sides=4, caps=False, steps=1)


def yumak_bir(c, r, koyu, acik, low, n=5, seed=1, kuyruk=True):
    k = koy("oz", lambda q: ball(q, Vector(c), r * .99, sub=3), mt("oz", koyu, .9), int(low * .18))
    i = koy("ip", lambda q: sarim(q, c, r, n, .165, seed), mt("ip", acik, .9, attr="Col"), 9999)
    a, b = lin(koyu), lin(acik)
    paint(i, lambda x, y, z: mix(a, b, sm(((x - c[0]) ** 2 + (y - c[2]) ** 2 + (z + c[1]) ** 2) ** .5 / r, 1.0, 1.12)))
    if kuyruk:
        koy("kuyruk", lambda q: tube(q, [Vector(c) + P(r * .5, -r * .8, r * .5), Vector(c) + P(r * 1.1, -r * 1.05, r * .7), Vector(c) + P(r * 1.6, -r * .85, r * .35), Vector(c) + P(r * 1.95, -r * 1.1, r * .6)], r * .11, steps=4, sides=6), mt("kuyruk", acik, .9), int(low * .12))


def yumak():
    new_scene("Yumak"); init_mats()
    yumak_bir((0, 0, 0), .86, 0xb8301f, 0xf4694f, 900, 5, 3, False)
    stage(0, 4, height=1)


def yagmurguc():
    """Yumak yağmuru gücü: bulut ve altından düşen üç yumak."""
    new_scene("YagmurGuc"); init_mats()
    c = koy("bulut", lambda q: [ball(q, P(x, y, z), r, (1, .9, .85), 4) for x, y, z, r in ((0, 1.62, 0, .40), (-.42, 1.50, .02, .31), (.42, 1.50, .02, .32), (-.2, 1.48, .2, .26), (.22, 1.46, .2, .26))], mt("bulut", 0xffffff, .8, attr="Col"), 420, .03, 6)
    paint(c, lambda x, y, z: mix(lin(0xa9cdea), lin(0xffffff), sm(y, 1.22, 1.55)))
    for i, (x, y, z, r, k, a) in enumerate(((-.42, .74, .08, .27, 0xb8301f, 0xff6a50), (.40, .86, .02, .25, 0xc98a10, 0xffd24a), (.02, .32, .16, .29, 0x1f6fa8, 0x5cc0f0))):
        yumak_bir(tuple(P(x, y, z)), r, k, a, 700, 5, 5 + i, False)
        koy("iz", lambda q: [tube(q, [P(x + u, y + r + .10, z), P(x + u, y + r + .10 + h, z)], .022, steps=2, sides=6) for u, h in ((-.10, .16), (.10, .12))], mt("iz", 0xfff3dc, .6), 40)
    stage(1, 5)


def lazerguc():
    """Lazer gücü: eğik duran lazer kalemi, ucundan kırmızı ışın çıkar."""
    new_scene("LazerGuc"); init_mats()
    d = Vector((.62, 0, .78)).normalized(); o0 = P(-.34, .42, 0)
    A = lambda t: o0 + d * t
    B = lambda q, a, b, r0, r1: tube(q, [A(a), A(b)], r0, r1, caps=False, steps=2, sides=28)
    koy("govde", lambda q: (B(q, .10, .92, .20, .20), ball(q, A(.10), .197)), mt("govde", 0x2f4a78, .25), 220)
    koy("halkalar", lambda q: (B(q, .22, .28, .222, .222), B(q, .80, .88, .222, .222)), mt("altin", 0xffc531, .2), 200)
    koy("burun", lambda q: (B(q, .90, 1.05, .205, .15), B(q, 1.03, 1.12, .165, .165)), mt("celik", 0xc9d0d4, .2), 170)
    koy("cam", lambda q: ball(q, A(1.12), .115), mt("cam", 0xff2b2b, .05), 80)
    n = Vector((-d.z, 0, d.x))
    koy("yuvasi", lambda q: ball(q, A(.56) + n * .185, .105, (1, 1, .7)), mt("yuvasi", 0xc9d0d4, .2), 60)
    koy("dugme", lambda q: ball(q, A(.56) + n * .225, .085), mt("dugme", 0xf0402c, .15), 70)
    koy("klips", lambda q: tube(q, [A(.16) - n * .20, A(.18) - n * .29, A(.62) - n * .27], .035, steps=4, sides=8), mt("klips", 0xc9d0d4, .2), 60)
    koy("isin", lambda q: B(q, 1.18, 1.62, .045, .03), mt("isin", 0xff3a28, .1), 60)
    def yildiz(q):
        p = A(1.74)
        ball(q, p, .11)
        for i in range(8):
            a = i * PI2 / 8
            v = Vector((math.cos(a), 0, math.sin(a)))
            tube(q, [p, p + v * (.30 if i % 2 == 0 else .20)], .05, .006, steps=2, sides=6, caps=False)
    koy("yildiz", yildiz, mt("yildiz", 0xff5a3c, .1), 220)
    stage(1, 5)


def makas_tam():
    """Kontrol görüntüsü: iki yarı bir arada."""
    makas(-1); a = [o for o in parts()]; me = []
    for o in a:
        me.append((o.data.copy(), o.matrix_world.copy()))
    makas(1)
    for d, w in me:
        q = bpy.data.objects.new("a", d); scene().collection.objects.link(q); q.matrix_world = w
    for o in parts():
        o.location.z += 1.57
    stage(1.3, 7.5, az=12)


YENI = ['makasA', 'makasB', 'sise', 'siskafa1', 'siskafa2', 'tac', 'teker', 'kostebekkol', 'yumak', 'yagmurguc', 'lazerguc']
