# PROTOTYPE - NOT FOR PRODUCTION
# Blender içinde, ortak.py ve yavrular.py'den sonra çalışır: ana kedi, yavrularla aynı kafa ve boyama dilinde.
# Ölçü: oyundaki eski kahramanın 1,5 katı; eklem yerleri aynı orandadır (kalça .63, omuz 1.33, boyun 1.68).

ANA = dict(fur=0x79859a, dark=0x465066, belly=0xf6e6c8, brow=0x343b4c, iris=0x58c878, stripes=1, nose_up=.40, grumpy=1, tuft=1, whisker=0x343b4c, claw=0x7a6a5c, paw=0xf6e6c8, tip=0xf6e6c8)
KALCA, OMUZ, DIRSEK, BOYUN, KUYRUK = (.262, .63, 0), (.50, 1.35, 0), .25, 1.63, (0, .72, -.42)
ANA_KUYRUK = [(0, 0, .1), (-.10, -.04, -.20), (-.38, .08, -.40), (-.60, .36, -.42), (-.66, .70, -.38), (-.56, .98, -.34)]


def kahraman_yuzu(m):
    """Gülümseyen ağız ve tek diş."""
    once = set(parts())
    zf = lambda x: HC[2] + .945 - 1.1 * x * x
    bm = bmesh.new()
    tube(bm, [P(x, y, zf(x) - dz) for x, y, dz in ((-.235, 1.525, .0), (-.17, 1.462, -.004), (-.08, 1.462, .0), (0, 1.535, .01), (.08, 1.462, .0), (.17, 1.462, -.004), (.235, 1.525, .0))], .017, sides=10)
    part("agiz", bm, m['line'], low=140)
    bm = bmesh.new()
    tube(bm, [P(.135, 1.46, zf(.13) - .02), P(.135, 1.415, zf(.13) - .005), P(.13, 1.365, zf(.13) - .02)], .036, .008, 12)
    part("dis", bm, m['white'], low=50)
    shape_parts([q for q in parts() if q not in once])


def centik(eski):
    """Sol kulağın dış kenarında savaş çentiği."""
    def f(bm, d, fold=False):
        n0 = len(bm.verts)
        eski(bm, d, fold)
        if d < 0:
            return
        u = ET - EB
        det = u.x * EV.y - u.y * EV.x
        for v in list(bm.verts)[n0:]:
            q = Vector((v.co.x, v.co.z)) - EB
            s, t = (q.x * EV.y - q.y * EV.x) / det, (u.x * q.y - u.y * q.x) / det
            lim = ear_w(s) - .24 * max(0, 1 - abs(s - .50) / .13)
            if t > lim:
                k = lim - t
                v.co.x += EV.x * k
                v.co.z += EV.y * k
    return f


def yassi(o, k=.9):
    for v in o.data.vertices:
        v.co.y *= k
    return o


def zirh(m):
    # kalça ve boyun: zırhın altından görünen tüy
    bm = bmesh.new()
    ball(bm, P(0, .74, 0), .47, (1.02, .92, .62), 4)
    ball(bm, P(0, 1.56, 0), .30, (1, 1, .8), 4)
    part("govde", bm, m['gri'], low=260)
    # oluklu konserve göğüslük
    pr = [(.30, .90), (.55, .90), (.575, .925)]
    for i in range(61):
        t = i / 60
        pr.append((.575 - .055 * sm(t, .3, 1) + .020 * math.sin(t * 5 * 2 * math.pi - math.pi / 2), .93 + .44 * t))
    pr += [(.525, 1.385), (.545, 1.405), (.545, 1.43), (.52, 1.45), (.42, 1.51), (.28, 1.54)]
    bm = bmesh.new()
    lathe(bm, pr, sides=96)
    yassi(part("goguslu", bm, m['teneke'], low=1500))
    # balık arması
    bm = bmesh.new()
    zb = -.565
    ball(bm, Vector((-.045, zb, 1.17)), 1, (.175, .055, .108), 4)
    for k in range(8):
        ball(bm, Vector((.10 + k * .017, zb + .012 + k * .002, 1.17)), 1, (.022, .035, .022 + k * .014), 2)
    ball(bm, Vector((-.03, zb + .01, 1.275)), 1, (.07, .032, .045), 3)
    part("balik", bm, m['pirinc'], .011, 6, low=300)
    bm = bmesh.new()
    ball(bm, Vector((-.135, zb - .043, 1.195)), .021, (1, .6, 1), 2)
    part("balik_goz", bm, m['black'], low=24)
    # kemer ve düğme
    bm = bmesh.new()
    lathe(bm, [(.40, .775), (.595, .775), (.62, .795), (.62, .895), (.595, .915), (.40, .915)], sides=72)
    yassi(part("kemer", bm, m['deri_koyu'], low=260))
    bm = bmesh.new()
    lathe(bm, [(.001, 0), (.115, 0), (.138, .012), (.145, .035), (.132, .058), (.105, .058), (.092, .042), (.001, .040)], (0, .850, .600), 40, rot=Matrix.Rotation(math.pi / 2, 3, 'X'))
    part("dugme", bm, m['dugme'], low=240)
    bm = bmesh.new()
    for x in (-.034, .034):
        for y in (-.034, .034):
            ball(bm, P(x, .850 + y, .643), .017, (1, .5, 1), 2)
    part("dugme_delik", bm, m['black'], low=64)


def etek(m):
    """Sekiz tombul parça; kenarında krem biye."""
    N, w = 8, .80
    for i in range(N):
        a0, h = 2 * math.pi * i / N, .33 if i % 2 == 0 else .29
        lift = .012 if i % 2 == 0 else -.012
        bm = bmesh.new()
        G = 18

        def pt(u, t, k):
            hw = w / 2 * (1 if t < .68 else .30 + .70 * math.sqrt(max(0, 1 - ((t - .68) / .32) ** 2)))
            a, r = a0 + u * hw, .575 + .17 * t + lift + k
            return P(math.sin(a) * r, .84 - h * t, math.cos(a) * r * .92)
        A = [[bm.verts.new(pt(j / G * 2 - 1, q / G, .025)) for j in range(G + 1)] for q in range(G + 1)]
        B = [[bm.verts.new(pt(j / G * 2 - 1, q / G, -.025)) for j in range(G + 1)] for q in range(G + 1)]
        for q in range(G):
            for j in range(G):
                bm.faces.new((A[q][j], A[q][j + 1], A[q + 1][j + 1], A[q + 1][j]))
                bm.faces.new((B[q][j], B[q + 1][j], B[q + 1][j + 1], B[q][j + 1]))
            for j in (0, G):
                bm.faces.new((A[q][j], A[q + 1][j], B[q + 1][j], B[q][j]))
        for q in (0, G):
            for j in range(G):
                bm.faces.new((A[q][j], A[q][j + 1], B[q][j + 1], B[q][j]))
        part("etek", bm, m['emaye' if i % 2 == 0 else 'deri'], .012, 4, low=210)
        yol = [(-.86, .10), (-.86, .40), (-.86, .66), (-.80, .80), (-.55, .875), (0, .885), (.55, .875), (.80, .80), (.86, .66), (.86, .40), (.86, .10)]
        bm = bmesh.new()
        tube(bm, [pt(u, t, .024) for u, t in yol], .013, sides=6, caps=False, steps=2)
        part("etek_biye", bm, m['iplik'], low=250)


def atki(m):
    bm = bmesh.new()
    for y, r, k in ((1.575, .43, .105), (1.67, .37, .085)):
        n = 40
        ring = [P(math.sin(2 * math.pi * i / n) * r, y + .022 * math.sin(2 * math.pi * i / n * 3 + y * 9), math.cos(2 * math.pi * i / n) * r * .92) for i in range(n + 1)]
        tube(bm, ring, k, sides=14, caps=False, steps=2)
    ball(bm, P(.22, 1.58, -.42), .13, (1, .9, .95), 3)
    # arkada uçuşan iki uç
    for pts, w0, w1 in (([(.24, 1.58, -.45), (.48, 1.62, -.62), (.74, 1.55, -.74), (.98, 1.60, -.88)], .075, .135), ([(.22, 1.55, -.46), (.38, 1.42, -.62), (.56, 1.30, -.68), (.70, 1.14, -.78)], .065, .115)):
        path = catmull([P(*q) for q in pts], 14)
        for i, p in enumerate(path):
            t = i / (len(path) - 1)
            w = w0 + (w1 - w0) * t
            for j in range(-4, 5):
                ball(bm, p + Vector((0, .018 * math.sin(j * .9 + t * 5), w * j / 4)), .036, sub=1)
    part("atki", bm, m['atki'], .02, 7, low=1000)


def omuzluk(m, d):
    """Gazoz kapağı omuzluk ve pati damgası."""
    R = Matrix.Rotation(d * math.radians(48), 3, 'Y')
    c = P(d * .52, 1.44, 0)
    bm = bmesh.new()
    pr = [(.001, .115), (.10, .112), (.165, .095), (.205, .060), (.235, .010), (.252, -.045), (.238, -.055), (.20, -.03), (.001, -.02)]
    lathe(bm, pr, (0, 0, 0), 84, lambda a, y: 1 + .05 * math.cos(14 * a) * sm(-y, -.05, .03))
    for v in bm.verts:
        v.co = R @ v.co + c
    part("omuzluk_sag" if d > 0 else "omuzluk_sol", bm, m['emaye'], low=460)
    bm = bmesh.new()
    for x, y, r in ((0, -.035, .055), (-.075, .030, .026), (-.028, .068, .028), (.028, .068, .028), (.075, .030, .026)):
        rr = math.hypot(x, y)
        ball(bm, R @ Vector((x, y, .113 - 1.0 * rr * rr)) + c, 1, (r, r * .9, .014), 3, R.to_euler())
    part("damga", bm, m['iplik'], low=150)


def kol(m, d):
    """Üst kol omuzdan, ön kol dirsekten aşağı uzanır; ikisi de kendi ekleminin çevresinde kurulur."""
    ad = "sag" if d > 0 else "sol"
    bm = bmesh.new()
    tube(bm, [P(0, 0, 0), P(0, -DIRSEK / 2, 0), P(0, -DIRSEK, 0)], .14, .125, 24)
    ust = [part("ustkol_" + ad, bm, m['gri'], low=130)]
    bm = bmesh.new()
    tube(bm, [P(0, 0, 0), P(0, -.12, 0), P(0, -.24, 0)], .125, .125, 24)
    ball(bm, P(0, -.36, 0), .185, (1, .92, .92), 4)
    for q in (-.115, 0, .115):
        ball(bm, P(q, -.47 + abs(q) * .45, .02), .083, (.95, 1.1, 1), 3)
    o = part("onkol_" + ad, bm, m['fur'], .014, 4, low=620)
    g, k = lin(ANA['fur']), lin(ANA['paw'])
    paint(o, lambda x, y, z: (*mix(k, g, sm(y, -.235, -.215))[:3], 1))
    on = [o]
    bm = bmesh.new()
    lathe(bm, [(.10, -.215), (.150, -.215), (.168, -.195), (.168, -.055), (.150, -.035), (.10, -.035)], sides=40)
    on.append(part("kolluk_" + ad, bm, m['deri'], low=170))
    bm = bmesh.new()
    for y in (-.075, -.175):
        tube(bm, [P(math.sin(2 * math.pi * i / 24) * .168, y, math.cos(2 * math.pi * i / 24) * .168) for i in range(25)], .017, sides=8, caps=False, steps=1)
    on.append(part("kolbag_" + ad, bm, m['iplik'], low=190))
    bpy.context.view_layer.update()

    def yuzey(x, y, yon):
        hit, co, n, _ = o.ray_cast(P(x, y, yon), P(0, 0, -yon))
        return co, n
    bm = bmesh.new()  # avuç içi (önde) pembe yastıklar
    for x, y, a, b in ((0, -.335, .068, .052), (-.105, -.425, .034, .036), (0, -.462, .036, .038), (.105, -.425, .034, .036)):
        co, n = yuzey(x, y, 1)
        ball(bm, co, 1, (a, .024, b), 3)
    on.append(part("yastik_" + ad, bm, m['nose'], low=150))
    bm = bmesh.new()  # elin sırtında üç çizgi
    for q in (-.105, 0, .105):
        tube(bm, [yuzey(q * .62 + .0, y, -1)[0] for y in (-.36, -.40, -.44, -.48)], .013, .013, 5, caps=False, steps=1)
    on.append(part("pati_cizgi_" + ad, bm, m['claw'], low=110))
    bm = bmesh.new()
    for q in (-.115, 0, .115):
        y = -.535 + abs(q) * .45
        tube(bm, [P(q, y + .02, .035), P(q * 1.03, y - .03, .05), P(q * 1.05, y - .075, .075)], .028, .006, 10)
    on.append(part("tirnak_" + ad, bm, m['white'], low=100))
    return ust, on


def ana_kuyruk(m):
    bm = bmesh.new()
    path = [P(*q) + P(*KUYRUK) for q in ANA_KUYRUK]
    tube(bm, path, .135, .175, 32)
    o = part("kuyruk", bm, m['fur'], .018, 5, low=460)
    pa = catmull(path, 14)
    L = len(pa) - 1
    fur, dark, tip = lin(ANA['fur']), lin(ANA['dark']), lin(ANA['tip'])

    def fn(x, y, z):
        p = P(x, y, z)
        i = min(range(L + 1), key=lambda i: (pa[i] - p).length_squared)
        j = min(max(i, 1), L - 1)
        t = (i + (p - pa[i]).dot((pa[j + 1] - pa[j - 1]).normalized()) / (pa[j + 1] - pa[j]).length) / L
        q = list(fur)
        for a, b in ((.33, .43), (.54, .64)):
            q = mix(q, dark, sm(t, a - .008, a + .008) * (1 - sm(t, b - .008, b + .008)))
        return (*mix(q, tip, sm(t + .02 * math.sin(math.atan2(z - pa[i].y * -1, x - pa[i].x) * 5), .775, .795))[:3], 1)
    paint(o, fn)


POZ = {1: ((-25, 0, 38), (-95, 0, -10)), -1: ((-25, 62, 0), (-20, 62, 0))}  # d: (omuz, dirsek) dereceleri; Blender eksenleri


def ana_kedi(poz=True):
    global ear, HERO_M
    new_scene('ana_kedi')
    c, m = ANA, init_mats()
    m.update(claw=material("pati_cizgi", lin(c['claw']), .6), whisker=material("biyik", lin(c['whisker']), .5), fur=material("tuy", lin(c['fur']), .52, "Col", .07), rim=material("goz_cerceve", lin(0x1f1d26), .3), iris=material("goz_renk", lin(c['iris']), .3),
             brow=material("kas", lin(c['brow']), .5), nose=material("burun", lin(0xea8580), .38), muzzle=material("agiz_ustu", lin(c['belly']), .52, bump=.05), line=material("agiz", lin(0x2a2430), .5),
             gri=material("tuy_duz", lin(c['fur']), .52, bump=.07), teneke=material("teneke", lin(0xc4cbd6), .3, metal=.55), pirinc=material("pirinc", lin(0xf0b040), .3, metal=.35), emaye=material("emaye", lin(0x1c8f88), .3), atki=material("atki", lin(0xdf4a35), .75, bump=.08),
             deri=material("deri", lin(0x8f5733), .55, bump=.08), deri_koyu=material("deri_koyu", lin(0x5e3823), .55, bump=.08), iplik=material("iplik", lin(0xffe7be), .7), dugme=material("dugme", lin(0xffc247), .35))
    eski = ear
    ear = centik(eski)
    try:
        cat_head(c, m)
    finally:
        ear = eski
    for o in list(parts()):
        if o.name.split('.')[0] == "agiz":
            bpy.data.objects.remove(o, do_unlink=True)
    kahraman_yuzu(m)
    for o in parts():
        o.data.transform(Matrix.Translation(P(0, BOYUN - 1.13, -.47)))
        o["grup"] = "kafa"
    zirh(m)
    etek(m)
    atki(m)
    for d in (-1, 1):
        omuzluk(m, d)
    ana_kuyruk(m)
    LEGS["ana"] = (KALCA[0], KALCA[2])
    try:
        for d in (-1, 1):
            cat_leg(c, m, "ana", d)
    finally:
        del LEGS["ana"]
    rot = lambda e: Euler([math.radians(q) for q in e]).to_matrix().to_4x4()
    for d in (-1, 1):
        ust, on = kol(m, d)
        a, b = POZ[d] if poz else ((0, 0, 0), (0, 0, 0))
        M1 = Matrix.Translation(P(d * OMUZ[0], OMUZ[1], OMUZ[2])) @ rot(a)
        for o in ust:
            o.matrix_world = M1
        for o in on:
            o.matrix_world = M1 @ Matrix.Translation(P(0, -DIRSEK, 0)) @ rot(b)
    for o in parts():
        if o.name.split(".")[0].split("_")[0] in ("kafa", "kuyruk", "bacak", "onkol"):
            o["sinir"] = SINIR
    stage(1.72, 11.4, 22, 2.6)
