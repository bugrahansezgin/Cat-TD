# PROTOTYPE - NOT FOR PRODUCTION
# Blender içinde, ortak.py ve yavrular.py'den sonra çalışır: ana kedi, yavrularla aynı kafa ve boyama dilinde.
# Ölçü: oyundaki eski kahramanın 1,5 katı; eklem yerleri aynı orandadır (kalça .63, omuz 1.33, boyun 1.68).

ANA = dict(fur=0x79859a, dark=0x465066, belly=0xf6e6c8, brow=0x343b4c, iris=0x58c878, stripes=1, nose_up=.40, grumpy=1, tuft=1, whisker=0x343b4c, claw=0x7a6a5c, paw=0xf6e6c8, tip=0xf6e6c8)
KALCA, OMUZ, DIRSEK, BOYUN, KUYRUK = (.262, .63, 0), (.44, 1.33, 0), .25, 1.63, (0, .72, -.42)
ANA_KAFA_BOY = .88  # yavru kafasına göre; büyürse oyun kamerasında tulumu kapatır
ANA_KUYRUK = [(0, 0, .1), (-.10, -.04, -.20), (-.38, .08, -.40), (-.60, .36, -.42), (-.66, .70, -.38), (-.56, .98, -.34)]


def kahraman_yuzu(m):
    """Gülümseyen ağız ve iki diş."""
    once = set(parts())
    zf = lambda x: HC[2] + .945 - 1.1 * x * x
    bm = bmesh.new()
    tube(bm, [P(x, y, zf(x) - dz) for x, y, dz in ((-.235, 1.525, .0), (-.17, 1.462, -.004), (-.08, 1.462, .0), (0, 1.535, .01), (.08, 1.462, .0), (.17, 1.462, -.004), (.235, 1.525, .0))], .017, sides=10)
    part("agiz", bm, m['line'], low=140)
    bm = bmesh.new()
    for d in (-1, 1):
        tube(bm, [P(d * .135, 1.46, zf(.13) - .02), P(d * .135, 1.415, zf(.13) - .005), P(d * .13, 1.365, zf(.13) - .02)], .036, .008, 12)
    part("dis", bm, m['white'], low=100)
    shape_parts([q for q in parts() if q not in once])


def yassi(o, k=.9):
    for v in o.data.vertices:
        v.co.y *= k
    return o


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


def kol(m, d, kiyafet):
    """Üst kol omuzdan, ön kol dirsekten aşağı uzanır; ikisi de kendi ekleminin çevresinde kurulur."""
    ad = "sag" if d > 0 else "sol"
    bm = bmesh.new()
    tube(bm, [P(0, 0, 0), P(0, -DIRSEK / 2, 0), P(0, -DIRSEK, 0)], .14, .125, 24)
    ust = [part("ustkol_" + ad, bm, m['kazak' if kiyafet == 'kazak' else 'gri'], low=130)]
    bm = bmesh.new()
    tube(bm, [P(0, 0, 0), P(0, -.12, 0), P(0, -.24, 0)], .125, .125, 24)
    ball(bm, P(0, -.36, 0), .185, (1, .92, .92), 4)
    for q in (-.115, 0, .115):
        ball(bm, P(q, -.47 + abs(q) * .45, .02), .083, (.95, 1.1, 1), 3)
    o = part("onkol_" + ad, bm, m['fur'], .014, 4, low=620)
    g, k = lin(ANA['fur']), lin(ANA['paw'])
    paint(o, lambda x, y, z: (*mix(k, g, sm(y, -.235, -.215))[:3], 1))
    on = [o]
    if kiyafet == 'kazak':  # kol ve katlı manşet
        bm = bmesh.new()
        tube(bm, [P(0, .02, 0), P(0, -.08, 0), P(0, -.15, 0)], .150, .150, 24)
        on.append(part("kol_" + ad, bm, m['kazak'], low=150))
        bm = bmesh.new()
        lathe(bm, [(.10, -.215), (.158, -.215), (.176, -.195), (.176, -.14), (.158, -.12), (.10, -.12)], sides=32)
        on.append(part("manset_" + ad, bm, m['iplik'], low=150))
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


def beden(y):
    """Zırhsız gövdenin yarıçapı."""
    pp = catmull([Vector(q) for q in BEDEN], 10)
    for a, b in zip(pp, pp[1:]):
        if y <= b.y:
            return a.x + (b.x - a.x) * min(1, max(0, (y - a.y) / ((b.y - a.y) or 1)))
    return pp[-1].x


BEDEN = [(.22, .47), (.40, .53), (.50, .66), (.535, .84), (.52, 1.04), (.47, 1.24), (.40, 1.42), (.31, 1.56), (.24, 1.64)]


def yuz(a, y, lift=0):
    r = beden(y) + lift
    return P(math.sin(a) * r, y, math.cos(a) * r * .92)


def kusak(ad, m, y0, y1, lift, low, kat=.02):
    """Gövdeyi saran, kenarı yuvarlak kumaş kuşağı."""
    bm = bmesh.new()
    n = 24
    pr = [(beden(y0) - .02, y0)]
    for i in range(n + 1):
        t = i / n
        y = y0 + (y1 - y0) * t
        e = min(t, 1 - t) * (y1 - y0)
        pr.append((beden(y) + lift - kat * (1 - sm(e, 0, .03)), y))
    pr.append((beden(y1) - .02, y1))
    lathe(bm, pr, sides=72)
    return yassi(part(ad, bm, m, low=low), .92)


def govde_tuy(m):
    bm = bmesh.new()
    lathe(bm, [(beden(.47 + 1.17 * i / 40), .47 + 1.17 * i / 40) for i in range(41)], sides=96)
    o = yassi(part("govde", bm, m['fur'], .018, 4, low=900), .92)
    fur, belly, dark = lin(ANA['fur']), lin(ANA['belly']), lin(ANA['dark'])

    def fn(x, y, z):
        q = list(fur)
        a = abs(math.atan2(x, z))
        for yc in (.86, 1.10):
            t = (a - 1.25) / .95
            if 0 < t < 1:
                q = mix(q, dark, sm(.055 * math.sqrt(math.sin(math.pi * t)) - abs(y - yc), -.011, .011))
        if z > 0:
            q = mix(q, belly, 1 - sm(math.hypot(x / .33, (y - 1.02) / .50), .97, 1.03))
        return (*q[:3], 1)
    paint(o, fn)
    return o


def balik(m, y, z, k, mat):
    """Balık arması; k boy çarpanı."""
    Q = lambda dx, dy, dz: Vector((dx * k, z + dy * k, y + dz * k))
    bm = bmesh.new()
    ball(bm, Q(-.045, 0, 0), k, (.175, .055, .108), 4)
    for i in range(8):
        ball(bm, Q(.10 + i * .017, .012 + i * .002, 0), k, (.022, .035, .022 + i * .014), 2)
    ball(bm, Q(-.03, .01, .105), k, (.07, .032, .045), 3)
    part("balik", bm, mat, .011 * k, 5, low=300)
    bm = bmesh.new()
    ball(bm, Q(-.135, -.043, .025), .021 * k, (1, .6, 1), 2)
    part("balik_goz", bm, m['black'], low=24)


def giy_sade(m):
    atki(m)
    balik(m, 1.40, -.50, .62, m['pirinc'])


def giy_kazak(m):
    """Örgü kazak: krem kuşaklar, balık deseni, atkı."""
    kusak("kazak", m['kazak'], .74, 1.50, .035, 900)
    kusak("kazak_etek", m['iplik'], .70, .80, .055, 380)
    kusak("kazak_serit", m['iplik'], .90, .955, .044, 380, .01)
    atki(m)
    balik(m, 1.165, -.500, .92, m['dugme'])


def giy_pelerin(m):
    """Kahraman pelerini: kısa, arkaya açılan; önde balık tokası."""
    G, H = 40, 26

    def pt(u, t, k):
        a = math.pi + u * (1.12 + .10 * t)
        r = .36 + .20 * sm(t, 0, .35) + .30 * t ** 1.4 + .030 * math.cos(u * 11) * t + k
        return P(math.sin(a) * r, 1.63 - .88 * t + .05 * math.cos(u * 3.1) * t, math.cos(a) * r * .95)
    bm = bmesh.new()
    A, B = ([[bm.verts.new(pt(j / G * 2 - 1, q / H, k)) for j in range(G + 1)] for q in range(H + 1)] for k in (.022, -.022))
    for q in range(H):
        for j in range(G):
            bm.faces.new((A[q][j], A[q][j + 1], A[q + 1][j + 1], A[q + 1][j]))
            bm.faces.new((B[q][j], B[q + 1][j], B[q + 1][j + 1], B[q][j + 1]))
        for j in (0, G):
            bm.faces.new((A[q][j], A[q + 1][j], B[q + 1][j], B[q][j]))
    for q in (0, H):
        for j in range(G):
            bm.faces.new((A[q][j], A[q][j + 1], B[q][j + 1], B[q][j]))
    part("pelerin", bm, m['atki'], .014, 4, low=900)
    bm = bmesh.new()
    tube(bm, [P(math.sin(2 * math.pi * i / 40) * .39, 1.605 + .02 * math.cos(2 * math.pi * i / 40) * -1, math.cos(2 * math.pi * i / 40) * .37) for i in range(41)], .105, sides=14, caps=False, steps=1)
    part("yaka", bm, m['atki'], low=420)
    balik(m, 1.47, -.475, .72, m['pirinc'])


def giy_tulum(m):
    """Kot tulum: önlük, cep, iki askı, sarı düğmeler, atkı."""
    kusak("tulum", m['kot'], .50, .98, .034, 700)
    G, H = 24, 16
    bm = bmesh.new()

    def pt(u, t, k):
        w = .60 * (1 - .18 * t) * (1 if t < .75 else .75 + .25 * math.sqrt(max(0, 1 - ((t - .75) / .25) ** 2)))
        return yuz(u * w, .92 + .40 * t, k)
    A, B = ([[bm.verts.new(pt(j / G * 2 - 1, q / H, k)) for j in range(G + 1)] for q in range(H + 1)] for k in (.050, -.01))
    for q in range(H):
        for j in range(G):
            bm.faces.new((A[q][j], A[q][j + 1], A[q + 1][j + 1], A[q + 1][j]))
            bm.faces.new((B[q][j], B[q + 1][j], B[q + 1][j + 1], B[q][j + 1]))
        for j in (0, G):
            bm.faces.new((A[q][j], A[q + 1][j], B[q + 1][j], B[q][j]))
    for q in (0, H):
        for j in range(G):
            bm.faces.new((A[q][j], A[q][j + 1], B[q][j + 1], B[q][j]))
    part("onluk", bm, m['kot'], .012, 4, low=420)
    bm = bmesh.new()  # cep ağzı ve paça dikişi
    tube(bm, [yuz(a, 1.10 - y, .054) for a, y in ((-.34, 0), (-.34, .10), (-.28, .185), (0, .20), (.28, .185), (.34, .10), (.34, 0), (0, -.004), (-.34, 0))], .013, sides=6, caps=False, steps=3)
    part("cep", bm, m['iplik'], low=260)
    for d in (-1, 1):
        bm = bmesh.new()
        tube(bm, [yuz(d * .43, 1.24, .05), yuz(d * .60, 1.36, .045), yuz(d * .95, 1.48, .05), yuz(d * 1.7, 1.50, .05), yuz(d * 2.4, 1.36, .035), yuz(d * 2.75, 1.10, .03), yuz(d * 2.85, .94, .03)], .062, sides=12, caps=False, flat=.55)
        part("aski", bm, m['kot'], low=260)
        bm = bmesh.new()
        ball(bm, yuz(d * .43, 1.235, .085), .062, (1, .55, 1), 3)
        part("dugme", bm, m['dugme'], low=90)
    atki(m)


KIYAFET = {'sade': giy_sade, 'kazak': giy_kazak, 'pelerin': giy_pelerin, 'tulum': giy_tulum}
POZ = {1: ((-25, 0, 38), (-95, 0, -10)), -1: ((-25, 62, 0), (-20, 62, 0))}  # d: (omuz, dirsek) dereceleri; Blender eksenleri


def ana_kedi(kiyafet='sade', poz=True):
    new_scene('ana_' + kiyafet)
    c, m = ANA, init_mats()
    m.update(claw=material("pati_cizgi", lin(c['claw']), .6), whisker=material("biyik", lin(c['whisker']), .5), fur=material("tuy", lin(c['fur']), .52, "Col", .07), rim=material("goz_cerceve", lin(0x1f1d26), .3), iris=material("goz_renk", lin(c['iris']), .3),
             brow=material("kas", lin(c['brow']), .5), nose=material("burun", lin(0xea8580), .38), muzzle=material("agiz_ustu", lin(c['belly']), .52, bump=.05), line=material("agiz", lin(0x2a2430), .5),
             gri=material("tuy_duz", lin(c['fur']), .52, bump=.07), teneke=material("teneke", lin(0xc4cbd6), .3, metal=.55), pirinc=material("pirinc", lin(0xf0b040), .3, metal=.35), emaye=material("emaye", lin(0x1c8f88), .3), atki=material("atki", lin(0xdf4a35), .75, bump=.08),
             deri=material("deri", lin(0x8f5733), .55, bump=.08), deri_koyu=material("deri_koyu", lin(0x5e3823), .55, bump=.08), iplik=material("iplik", lin(0xffe7be), .7), kazak=material("kazak", lin(0x23958d), .8, bump=.12), kot=material("kot", lin(0x3f6ea5), .75, bump=.1), dugme=material("dugme", lin(0xffc247), .35))
    cat_head(c, m)
    for o in list(parts()):
        if o.name.split('.')[0] == "agiz":
            bpy.data.objects.remove(o, do_unlink=True)
    kahraman_yuzu(m)
    for o in parts():
        o.data.transform(Matrix.Translation(P(0, BOYUN, 0)) @ Matrix.Scale(ANA_KAFA_BOY, 4) @ Matrix.Translation(P(0, -1.13, -.47)))
        o["grup"] = "kafa"
    govde_tuy(m)
    KIYAFET[kiyafet](m)
    ana_kuyruk(m)
    LEGS["ana"] = (KALCA[0], KALCA[2])
    try:
        for d in (-1, 1):
            cat_leg({**c, 'fur': 0x3f6ea5} if kiyafet == 'tulum' else c, m, "ana", d)
    finally:
        del LEGS["ana"]
    rot = lambda e: Euler([math.radians(q) for q in e]).to_matrix().to_4x4()
    for d in (-1, 1):
        ust, on = kol(m, d, kiyafet)
        a, b = POZ[d] if poz else ((0, 0, 0), (0, 0, 0))
        M1 = Matrix.Translation(P(d * OMUZ[0], OMUZ[1], OMUZ[2])) @ rot(a)
        for o in ust:
            o.matrix_world = M1
        for o in on:
            o.matrix_world = M1 @ Matrix.Translation(P(0, -DIRSEK, 0)) @ rot(b)
    for o in parts():
        if o.name.split(".")[0].split("_")[0] in ("kafa", "govde", "kuyruk", "bacak", "onkol"):
            o["sinir"] = SINIR
    stage(1.72, 11.4, 22, 2.6)


# ---------- oyun paketi ----------
ANA_LOW = dict(kafa=2100, govde=620, kuyruk=300, bacak_ana_sag=320, goz_cerceve=180, goz_renk=180, goz_bebek=180, parilti=32, kas=80, burun=110, agiz_ustu=220, agiz=120, dis=60, biyik=360,
               atki=800, tulum=560, onluk=300, aski=170, dugme=60, cep=180, ustkol_sag=110, onkol_sag=420, yastik_sag=120, pati_cizgi_sag=90, tirnak_sag=80, pati_cizgi_ana_sag=100)
ANA_KAFA = EKLEM['head'][0] + ('dis',)


def ana_oyun_paketi(kiyafet):
    """Kediyi eklemlerinden ayırıp eski kahramanın ölçüsünde ana_oyun.json dosyasına yazar. Sol kol ve bacak sağdakinin aynısıdır."""
    ana_kedi(kiyafet, poz=False)
    for o in parts():
        if o.get("sinir"):
            o["sinir"] = .065
    kol_ad = {o.name.split('.')[0] for o in parts() if o.name.split('.')[0].endswith(('_sag', '_sol'))}
    fore = tuple(k + '_sag' for k in ('onkol', 'kol', 'manset', 'yastik', 'pati_cizgi', 'tirnak'))
    E = {'head': (ANA_KAFA, (0, 1.68, 0)), 'body': (None, (0, .63, 0)), 'tail': (('kuyruk',), KUYRUK), 'up': (('ustkol_sag',), OMUZ),
         'fore': (fore, (OMUZ[0], OMUZ[1] - DIRSEK, 0)), 'leg': (('bacak_ana_sag', 'pati_cizgi_ana_sag'), KALCA)}
    d, rep = {}, {}
    tmp = os.path.join(OUT, "_eklem_paket.json")
    for k, (only, piv) in E.items():
        r = pack("_eklem", 1 / 1.5, lows=ANA_LOW, gain=1.05, only=only, skip=ANA_KAFA + ('kuyruk',) + tuple(kol_ad) if only is None else (), pivot=piv)
        with open(tmp) as f:
            d[k] = json.load(f)
        rep[k] = [r['tris'], r['y'], r['x']]
    os.remove(tmp)
    with open(os.path.join(OUT, "ana_oyun.json"), "w") as f:
        json.dump(d, f, separators=(',', ':'))
    rep['toplam'] = sum(rep[k][0] * (2 if k in ('up', 'fore', 'leg') else 1) for k in E)
    return rep
