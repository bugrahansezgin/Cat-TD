# PROTOTYPE - NOT FOR PRODUCTION
# Oyun kuralları: dalgalar, savaş, yavrular, kule, kayıt ve kamera.
extends Node3D

class Foe:
	var k: String
	var d: Dictionary
	var m: MeshInstance3D
	var hp: float
	var mx: float
	var t: float
	var cd := 1.5
	var slow := 0.0
	var fl := 0.0
	var kx := 0.0
	var kz := 0.0
	var st := 0

var world := World.new()
var ui := Ui.new()
var sfx := Sfx.new()

var persist := true
var save := {"fish": 0, "mute": false, "st": {}, "bt": {}, "sk": {}}
var state := "menu"
var tab := "map"
var pick_level := 1
var rng_clock := 0.0

# tur durumu
var t := 0.0
var wave_i := 0
var level := 1
var waves := 4
var fish_got := 0
var saved := 0
var lost := 0
var faints := 0
var low := 1.0
var max_hp := 100.0
var hp := 100.0
var cat_dmg := 0.0
var cat_range := 0.0
var cat_speed := 0.0
var tower_dmg := 0.0
var tower_rate := 1.0
var multi := 1
var bounce := 0
var milk := 0
var wet := 0.0
var atk := 0.0
var vel := Vector2.ZERO
var hurt_t := 0.0
var cmax := 60.0
var chp := 60.0
var inv := 0.0
var down := 0.0
var rest := 0.0
var nine := 0
var ad := 1
var hiss := 0
var swings := 0
var shots_fired := 0
var queue: Array = []
var gap := 1.0
var next_spawn := 0.0
var side := 0.0
var lock_until := 0
var cards: Array = []

var foes: Array[Foe] = []
var shots: Array = []
var fishes: Array = []
var box := {}
var floors: Array = []

var input := Vector2.ZERO
var shake := 0.0
var clock := 0.0
var cam_d := 30.0
var cam_look := Vector3(0, 2, 0)

func _ready() -> void:
	_load()
	add_child(world)
	add_child(sfx)
	sfx.muted = save.mute
	ui.game = self
	add_child(ui)
	open_menu()

# ---------- kayıt ----------
func _load() -> void:
	if not persist or not FileAccess.file_exists("user://save.json"):
		return
	var d: Variant = JSON.parse_string(FileAccess.get_file_as_string("user://save.json"))
	if d is Dictionary:
		save.merge(d, true)

func store() -> void:
	if persist:
		var f := FileAccess.open("user://save.json", FileAccess.WRITE)
		f.store_string(JSON.stringify(save))

func skill(k: String) -> int:
	return int(save.sk.get(k, 0))

func level_stars(l: int) -> int:
	return int(save.st.get(str(l), 0))

func stars() -> int:
	var n := 0
	for k in save.st:
		var b := int(save.st[k])
		n += (b & 1) + (b >> 1 & 1) + (b >> 2 & 1)
	return n

func is_open(l: int) -> bool:
	return l == 1 or level_stars(l - 1) & 1 == 1

func price(q: Dictionary) -> int:
	return q.c * (skill(q.k) + 1)

# boş metin: alınabilir; yoksa neden kilitli olduğu
func locked_reason(column: Array, i: int) -> String:
	var q: Dictionary = column[i]
	if i > 0 and skill(column[i - 1].k) == 0:
		return "Önce " + column[i - 1].n
	if q.s > stars():
		return "%d yıldız gerekli" % q.s
	return ""

func buy(k: String) -> void:
	for col in Data.SKILLS:
		for i in col[1].size():
			var q: Dictionary = col[1][i]
			if q.k == k and locked_reason(col[1], i) == "" and skill(k) < q.m and save.fish >= price(q):
				save.fish = int(save.fish) - price(q)
				save.sk[k] = skill(k) + 1
				store()
				sfx.pop()
				ui.paint_menu()
				return

# ---------- durum ----------
func set_state(s: String) -> void:
	state = s
	if s != "play":
		input = Vector2.ZERO
	ui.on_state(s)

func _clear() -> void:
	for f in foes:
		f.m.queue_free()
	for s in shots:
		s.m.queue_free()
	for f in fishes:
		f.m.queue_free()
	foes.clear()
	shots.clear()
	fishes.clear()
	if not box.is_empty():
		box.node.queue_free()
		box = {}
	for f in floors:
		f.node.queue_free()
	floors.clear()

func open_menu() -> void:
	_clear()
	set_state("menu")

func start(l: int) -> void:
	_clear()
	level = l
	pick_level = l
	waves = Data.LEVELS[l - 1][1]
	t = 0
	wave_i = 0
	fish_got = 0
	saved = 0
	lost = 0
	faints = 0
	low = 1
	max_hp = Data.NEST + skill("nest") * 15
	hp = max_hp
	cat_dmg = Data.CAT_DMG * (1 + skill("claw") * 0.15)
	cat_range = Data.CAT_RANGE
	cat_speed = Data.CAT_SPEED
	tower_dmg = Data.TOWER_DMG * (1 + skill("yarn") * 0.15)
	tower_rate = 1 + skill("fast") * 0.1
	multi = 1
	bounce = 0
	milk = 0
	wet = 0
	atk = 0
	vel = Vector2.ZERO
	hurt_t = 0
	cmax = Data.CAT_HP + skill("fur") * 20
	chp = cmax
	inv = 0
	down = 0
	rest = 0
	nine = skill("nine")
	ad = 1
	hiss = skill("hiss")
	swings = 0
	shots_fired = 0
	_add_floor(Data.KIT[5], true)
	if skill("pal"):
		_add_floor(Data.KIT[4], true)
	world.hero.position = Vector3(0, 0, 4.2)
	world.hero.rotation = Vector3.ZERO
	set_state("play")
	_wave()

func _add_floor(k: Dictionary, first := false) -> void:
	var i := floors.size()
	var f := Node3D.new()
	f.rotation_order = EULER_ORDER_XYZ
	f.add_child(Models.inst(world.floor_mesh[i % 3]))
	var c := Cats.Kitten.new(k.c, k.b, 0.6)
	c.position.y = 0.18
	f.add_child(c)
	f.position = Vector3(sin(i * 2.1) * 0.3, 2.75 + i * World.FH, -0.35 + cos(i * 1.7) * 0.14)
	f.rotation.z = sin(i * 2.3 + 0.6) * 0.09
	world.tower.add_child(f)
	floors.append({"node": f, "cat": c, "k": k, "cd": randf_range(0, 0.5), "pop": 1.0 if first else 0.0})

func _put_box(k: Dictionary, x: float, z: float) -> void:
	var m := Node3D.new()
	m.add_child(Models.inst(world.box_mesh))
	var c := Cats.Kitten.new(k.c, k.b, 0.62)
	c.position.y = 0.12
	m.add_child(c)
	m.position = Vector3(x, 0.1, z)
	world.add_child(m)
	box = {"node": m, "cat": c, "k": k, "held": false}

func _wave() -> void:
	wave_i += 1
	var w := wave_i
	var l := level
	var q: Array = []
	var n := Data.wave_count(l, w)
	var boss := w == waves
	for i in int(ceil(n * 0.6 if boss else float(n))):
		var r := randf()
		if ((l > 1 and w > 1) or l > 2) and r < 0.08 + w * 0.02 + l * 0.012:
			q.append("clip")
		elif (l > 1 or w > 2) and r < 0.42:
			q.append("spray")
		else:
			q.append("cuc")
	var bosses: Array = Data.LEVELS[l - 1][2]
	if boss:
		for i in bosses.size():
			q.insert(mini(3 + i * 7, q.size()), bosses[i])
	queue = q
	gap = maxf(0.38, 1.15 - w * 0.07 - l * 0.035)
	next_spawn = 0.8
	side = randf_range(0, TAU)
	if not boss and saved + lost < 5:
		var a := side + randf_range(1.5, 4.5)
		var size := ui.screen()
		_put_box(Data.KIT[saved % 5], cos(a) * (5.6 if size.x < size.y else 9.0), sin(a) * 9.4)
	if w == 1 and l == 1:
		ui.toast("Sürükle, kedi koşsun. Pati kendiliğinden vurur.", 4)
	elif boss:
		ui.toast("Son dalga: %s!" % boss_names(l))
	else:
		ui.toast("Dalga %d" % w)

func boss_names(l: int) -> String:
	var names: Array = []
	for b in Data.LEVELS[l - 1][2]:
		names.append(Data.BOSS_NAME[b])
	return " ve ".join(names)

func _spawn(k: String) -> Foe:
	var d: Dictionary = Data.FOE[k]
	var a := side + randf_range(-1, 1) * (0.5 + wave_i * 0.35)
	var e := Foe.new()
	e.k = k
	e.d = d
	e.m = Models.inst(world.foe_mesh[k])
	e.m.rotation_order = EULER_ORDER_XYZ
	e.m.position = Vector3(cos(a) * Data.SPAWN_R, 0, sin(a) * Data.SPAWN_R)
	world.add_child(e.m)
	e.hp = d.hp * (Data.boss_hp(level) if d.boss else Data.foe_hp(level, wave_i))
	e.mx = e.hp
	e.t = randf_range(0, 3)
	if k == "bcuc":
		e.m.scale = Vector3.ONE * 2.5
	foes.append(e)
	return e

func _hurt_cat(d: float) -> void:
	if inv > 0 or down > 0:
		return
	var c := world.hero.position
	chp -= d * Data.dmg_mul(level)
	inv = 0.75
	rest = 4
	shake = minf(0.4, shake + 0.15)
	sfx.hurt()
	world.burst(Vector3(c.x, 1, c.z), 0x8e98a8, 8)
	if chp > 0:
		return
	if nine:
		nine = 0
		chp = cmax * 0.6
		inv = 2
		ui.toast("Dokuz can! Hemen ayağa kalktın.")
		return
	down = Data.FAINT
	faints += 1
	vel = Vector2.ZERO
	if not box.is_empty() and box.held:
		var k: Dictionary = box.k
		box.node.queue_free()
		_put_box(k, c.x, c.z)

func wake() -> void:
	down = 0
	chp = cmax
	inv = 2
	world.hero.position = Vector3(0, 0, 3.2)
	world.hero.rotation = Vector3.ZERO
	sfx.mew()
	world.burst(Vector3(0, 1, 3.2), 0xffc24d, 20)

func _hurt_nest(d: float) -> void:
	hp -= d * Data.dmg_mul(level)
	low = minf(low, hp / max_hp)
	if hiss and hp > 0 and hp < max_hp * 0.3:
		hiss = 0
		ui.toast("Büyük tıslama!")
		sfx.wet()
		shake = 0.6
		for e in foes:
			var p := e.m.position
			var l := maxf(Vector2(p.x, p.z).length(), 0.001)
			e.kx += p.x / l * 45
			e.kz += p.z / l * 45
			e.hp -= 20
	hurt_t = 0.3
	shake = minf(0.5, shake + d * 0.03)
	sfx.hurt()
	if hp <= 0:
		hp = 0
		finish(false)

func _hit(e: Foe, d: float, x: float, z: float, kb: float) -> void:
	e.hp -= d
	e.fl = 0.07
	var l := maxf(Vector2(x, z).length(), 0.001)
	var b := 0.1 if e.d.boss else (0.5 if e.k == "clip" else 1.0)
	e.kx += x / l * kb * b
	e.kz += z / l * kb * b
	sfx.hit()

func finish(win: bool) -> void:
	if state == "end":
		return
	var l: Array = Data.LEVELS[level - 1]
	var bits := 0
	if win:
		var third: bool = low >= 0.5 if l[3] == "nest" else (lost == 0 if l[3] == "kit" else faints == 0)
		bits = 1 | (2 if t <= l[4] else 0) | (4 if third else 0)
	var old := level_stars(level)
	var fresh := 0
	for i in [1, 2, 4]:
		if bits & i and not old & i:
			fresh += 1
	fish_got = roundi(fish_got * (1.25 if skill("nose") else 1.0)) + fresh * 15
	save.fish = int(save.fish) + fish_got
	if win:
		save.st[str(level)] = old | bits
		if not save.bt.has(str(level)) or t < save.bt[str(level)]:
			save.bt[str(level)] = t
	store()
	if win:
		sfx.win()
	set_state("end")
	ui.end_screen(win, fresh, bits)

func _end_wave() -> void:
	for f in fishes:
		fish_got += f.v
		f.m.queue_free()
	fishes.clear()
	for s in shots:
		s.m.queue_free()
	shots.clear()
	var note := "Dalga %d bitti." % wave_i
	if not box.is_empty() and not box.held:
		box.node.queue_free()
		box = {}
		lost += 1
		note += " Kutudaki yavru korkup kaçtı."
	if wave_i >= waves:
		finish(true)
		return
	sfx.pop()
	var all := range(Data.POWERS.size())
	all.shuffle()
	cards = all.slice(0, 3)
	lock_until = Time.get_ticks_msec() + 350
	set_state("pick")
	ui.pick_screen(note, cards)

func choose(i: int) -> void:
	if Time.get_ticks_msec() < lock_until:
		return
	match i:
		0: cat_dmg *= 1.4
		1: cat_range *= 1.25
		2: cat_speed *= 1.18
		3: multi += 1
		4: tower_rate *= 1.25
		5: bounce += 1
		6: milk += 1
		7:
			max_hp += 20
			hp = minf(max_hp, hp + 40)
		8:
			cmax += 30
			chp = cmax
	set_state("play")
	_wave()

func _shoot(f: Dictionary, e: Foe, off: float) -> void:
	var m := Models.inst(world.yarn_mesh)
	var p: Vector3 = f.cat.global_position
	m.position = Vector3(p.x + off, p.y + 0.7, p.z)
	world.add_child(m)
	var mul := 1.0
	if skill("big"):
		shots_fired += 1
		if shots_fired % 5 == 0:
			mul = 4.0
			m.scale = Vector3.ONE * 2.2
	shots.append({"m": m, "water": false, "e": e, "dmg": tower_dmg * f.k.dmg * mul, "slow": f.k.slow, "b": bounce, "l": 2.5, "done": []})

func _near(x: float, z: float, r: float, skip: Array = []) -> Foe:
	var best: Foe = null
	var bd := r
	for e in foes:
		if skip.has(e):
			continue
		var d: float = Vector2(e.m.position.x - x, e.m.position.z - z).length() - e.d.r
		if d < bd:
			bd = d
			best = e
	return best

func _drop(list: Array, o: Variant) -> void:
	o.m.queue_free()
	list.erase(o)

# ---------- oyun adımı ----------
func step(dt: float) -> void:
	t += dt
	_step_cat(dt)
	_step_kitten(dt)
	# düşman çıkışı
	next_spawn -= dt
	if queue.size() and (next_spawn <= 0 or (foes.is_empty() and next_spawn < gap * 0.6)):
		_spawn(queue.pop_front())
		next_spawn = gap * randf_range(0.7, 1.3)
		if randf() < 0.18:
			side += randf_range(1, 3)
	_step_foes(dt)
	if state != "play":
		return
	_step_tower(dt)
	_step_shots(dt)
	if state != "play":
		return
	_step_fish(dt)
	if queue.is_empty() and foes.is_empty() and not (not box.is_empty() and box.held):
		_end_wave()

func _step_cat(dt: float) -> void:
	var cat := world.hero
	var c := cat.position
	inv -= dt
	rest -= dt
	if down > 0:
		down -= dt
		if down <= 0:
			wake()
			c = cat.position
	elif rest <= 0:
		chp = minf(cmax, chp + 3 * dt)
	var i := input + Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	i.x += float(Input.is_physical_key_pressed(KEY_D)) - float(Input.is_physical_key_pressed(KEY_A))
	i.y += float(Input.is_physical_key_pressed(KEY_S)) - float(Input.is_physical_key_pressed(KEY_W))
	i = i.limit_length(1)
	if down > 0:
		i = Vector2.ZERO
	wet -= dt
	var v := cat_speed * (0.5 if wet > 0 else 1.0)
	vel = vel.lerp(i * v, 1 - exp(-dt * 14))
	var p := Vector2(c.x, c.z) + vel * dt
	var r := p.length()
	if r < 2.5:
		p = p / r * 2.5 if r > 0 else Vector2(0, 2.5)
	if r > 11.5:
		p *= 11.5 / r
	c = Vector3(p.x, 0, p.y)
	cat.position = c
	var sp := vel.length()
	if sp > 0.5:
		cat.rotation.y = lerp_angle(cat.rotation.y, atan2(vel.x, vel.y), minf(1, dt * 14))
	atk -= dt
	if atk > 0 or down > 0:
		return
	var any := false
	var bd := 99.0
	var ba := 0.0
	var spin: bool = skill("spin") > 0 and swings % 4 == 3
	var reach := cat_range * (1.6 if spin else 1.0)
	for e in foes:
		var x := e.m.position.x - c.x
		var z := e.m.position.z - c.z
		var l: float = Vector2(x, z).length() - e.d.r
		if l < reach:
			if l < bd:
				bd = l
				ba = atan2(x, z)
			_hit(e, cat_dmg * (2.5 if spin else 1.0), x, z, 5)
			any = true
	if any:
		swings += 1
		var q := angle_difference(cat.rotation.y, ba)
		if sp <= 0.5:
			cat.rotation.y += q
			q = 0
		cat.aim = clampf(q, -1.3, 1.3)
		cat.atk = 0
		cat.side ^= 1
		if spin:
			cat.spin = 1
		atk = Data.CAT_RATE
		world.swipe.visible = true
		world.swipe_life = 0.18
		world.swipe.scale = Vector3.ONE * (reach + 0.3)
		world.swipe.rotation.y = randf_range(0, 6)

func _step_kitten(dt: float) -> void:
	if box.is_empty():
		return
	var c := world.hero.position
	var o: Cats.Kitten = box.cat
	if not box.held:
		var m: Vector3 = box.node.position
		if down <= 0 and Vector2(m.x - c.x, m.z - c.z).length() < 1.7:
			# kutu gider, yavru serbest kalır
			var carton: Node3D = box.node
			carton.remove_child(o)
			world.add_child(o)
			o.position = Vector3(m.x, 0, m.z)
			carton.queue_free()
			box.node = o
			box.held = true
			sfx.mew()
			ui.toast("Yavru peşinde. Onu yuvaya götür!")
		return
	var dx := c.x - o.position.x
	var dz := c.z - o.position.z
	var d := Vector2(dx, dz).length()
	if d > 1.3:
		var q := minf(d - 1.3, cat_speed * 1.1 * dt)
		o.position.x += dx / d * q
		o.position.z += dz / d * q
		o.rotation.y = atan2(dx, dz)
	o.walk(t, 1.0 if d > 1.35 else 0.0)
	if Vector2(o.position.x, o.position.z).length() < 4.1:
		var k: Dictionary = box.k
		o.queue_free()
		box = {}
		_add_floor(k)
		saved += 1
		hp = minf(max_hp, hp + 10)
		ui.toast("%s yuvada! Kule büyüdü: %s." % [k.n, k.t], 3.2)
		sfx.mew()
		world.burst(Vector3(0, 3 + floors.size(), 0), 0xf2c079, 24, 5)

func _step_foes(dt: float) -> void:
	var c := world.hero.position
	for e: Foe in foes.duplicate():
		if state != "play":
			return
		var p := e.m.position
		var d := maxf(Vector2(p.x, p.z).length(), 0.001)
		var data := e.d
		var boss: bool = data.boss
		e.t += dt
		e.cd -= dt
		e.slow -= dt
		e.fl -= dt
		e.m.material_override = world.flash if e.fl > 0 else null
		var s: float = data.sp * (0.5 if e.slow > 0 else 1.0)
		if milk and d < 5.5 and not boss:
			s *= maxf(0.35, 1 - 0.25 * milk)
		var dx := -p.x / d
		var dz := -p.z / d
		var stop: float = 6.0 if e.k == "spray" else 2.1 + data.r * 0.6
		var mv := 1.0
		var cx := c.x - p.x
		var cz := c.z - p.z
		var cl := maxf(Vector2(cx, cz).length(), 0.001)
		var far := d > stop
		if down <= 0:
			if cl < data.r + 0.75:
				_hurt_cat(16 if boss else (11 if e.k == "clip" else 6))
			if e.k == "clip" and cl < 4.5:
				dx = cx / cl
				dz = cz / cl
				far = cl > 0.6
		if e.k == "bag" and e.cd <= 0:
			e.cd = 4.5
			world.burst(Vector3(p.x, 1.6, p.z), 0x2f6fa8, 14)
			for i in 2:
				var kid := _spawn("clip" if level > 5 and i else "cuc")
				kid.m.position.x = p.x + randf_range(-1.5, 1.5)
				kid.m.position.z = p.z + randf_range(-1.5, 1.5)
		if e.k == "bcuc":
			var j := sin(e.t * 3.2)
			s *= 2.4 if j > 0 else 0.0
		if e.k == "boss":  # yaklaş, titre, hızla dal, geri sek
			if e.st == 0:
				s *= 0.9
				if e.cd <= 0 and d < 9:
					e.st = 1
					e.cd = 0.9
			elif e.st == 1:
				mv = 0
				e.m.rotation.z = sin(e.t * 50) * 0.05
				if e.cd <= 0:
					e.st = 2
					e.cd = 2
					e.m.rotation.z = 0
			else:
				s *= 5
		if far:
			p.x += dx * s * mv * dt
			p.z += dz * s * mv * dt
		elif e.k == "cuc":
			world.burst(Vector3(p.x, 1, p.z), 0x9cd163, 8)
			_drop(foes, e)
			_hurt_nest(data.dmg)
			continue
		elif boss:
			_hurt_nest(data.dmg)
			if e.k == "boss":
				e.st = 0
				e.cd = 3.2
			e.kx = -dx * 16
			e.kz = -dz * 16
			world.burst(Vector3(p.x, 1, p.z), 0xc07a45, 14)
		elif e.k == "clip" and e.cd <= 0:
			e.cd = 1.3
			_hurt_nest(data.dmg)
			e.kx -= dx * 2
			e.kz -= dz * 2
		var fx := dx
		var fz := dz
		if e.k == "spray" and d < 9:
			var qx := c.x - p.x
			var qz := c.z - p.z
			var ql := maxf(Vector2(qx, qz).length(), 0.001)
			var at := ql < 5 and down <= 0
			if at:
				fx = qx / ql
				fz = qz / ql
			if e.cd <= 0 and (at or d <= stop + 0.2):
				e.cd = 2.6
				var m := Models.inst(world.drop_mesh)
				m.position = Vector3(p.x + fx * 0.7, 1.5, p.z + fz * 0.7)
				world.add_child(m)
				shots.append({"m": m, "water": true, "vx": fx * 8, "vz": fz * 8, "l": 1.6})
				sfx.wet()
		p.x += e.kx * dt
		p.z += e.kz * dt
		var kk := exp(-dt * 7)
		e.kx *= kk
		e.kz *= kk
		for o in foes:
			if o != e:
				var x := p.x - o.m.position.x
				var z := p.z - o.m.position.z
				var l := Vector2(x, z).length()
				var rr: float = (data.r + o.d.r) * 0.85
				if l < rr and l > 0.001:
					p.x += x / l * (rr - l) * 0.3
					p.z += z / l * (rr - l) * 0.3
		e.m.rotation.y = atan2(fx, fz)
		match e.k:
			"bcuc":
				p.y = maxf(0, sin(e.t * 3.2)) * 1.3
			"bag":
				e.m.rotation.z = sin(e.t * 4) * 0.06
			"cuc":
				p.y = absf(sin(e.t * 7)) * 0.35
				e.m.rotation.z = sin(e.t * 7) * 0.16
			"clip":
				p.y = absf(sin(e.t * 5)) * 0.4
				e.m.scale.x = 1 + sin(e.t * 10) * 0.12
			"spray":
				e.m.rotation.z = sin(e.t * 8) * 0.09
		e.m.position = p
		if e.hp <= 0:
			var col: int = {"cuc": 0x5fae4d, "spray": 0x4fb3dc, "clip": 0xcfd8df, "boss": 0xf0563f, "bcuc": 0x5fae4d, "bag": 0x2f6fa8}[e.k]
			world.burst(Vector3(p.x, 1, p.z), col, 50 if boss else 10, 8 if boss else 4)
			_drop(foes, e)
			sfx.pop()
			if boss:
				shake = 0.6
			var m := Models.inst(world.fish_mesh)
			m.position = Vector3(p.x, 0.7, p.z)
			if boss:
				m.scale = Vector3.ONE * 2.2
			world.add_child(m)
			fishes.append({"m": m, "v": data.fish, "t": 0.0})

func _step_tower(dt: float) -> void:
	var heal := skill("purr") * 0.3
	for f in floors:
		if f.pop < 1:
			f.pop = minf(1, f.pop + dt * 2.5)
			var q: float = f.pop - 1
			f.node.scale = Vector3.ONE * maxf(0.01, 1 + 2.7 * q * q * q + 1.7 * q * q)
		heal += f.k.heal
		f.cd -= dt * tower_rate
		f.cat.position.y = 0.18 + maxf(0, f.cd - Data.TOWER_RATE * f.k.rate + 0.2) * 0.8
		if f.cd <= 0:
			var used: Array = []
			for i in multi:
				var e := _near(0, 0, Data.TOWER_RANGE, used)
				if e == null:
					if used.is_empty():
						break
					e = used[0]
				used.append(e)
				_shoot(f, e, i * 0.3)
				f.cat.rotation.y = atan2(e.m.position.x, e.m.position.z)
			f.cd = Data.TOWER_RATE * f.k.rate if used.size() else 0.15
	if heal:
		hp = minf(max_hp, hp + heal * dt)

func _step_shots(dt: float) -> void:
	var c := world.hero.position
	for s: Dictionary in shots.duplicate():
		var m: MeshInstance3D = s.m
		var p := m.position
		s.l -= dt
		if s.water:
			p.x += s.vx * dt
			p.z += s.vz * dt
			p.y -= dt * 0.7
			m.position = p
			if down <= 0 and Vector2(p.x - c.x, p.z - c.z).length() < 0.9:
				wet = 1.4
				_hurt_cat(5)
				world.burst(Vector3(c.x, 1, c.z), 0x6cc6ee, 8)
				ui.toast("Kedi ıslandı!", 1)
				_drop(shots, s)
			elif Vector2(p.x, p.z).length() < 2:
				world.burst(Vector3(p.x, 1, p.z), 0x6cc6ee, 6)
				_drop(shots, s)
				_hurt_nest(Data.FOE.spray.dmg)
				if state != "play":
					return
			elif s.l < 0:
				_drop(shots, s)
			continue
		var target: Variant = s.e
		if not foes.has(target):
			target = _near(p.x, p.z, 6, s.done)
			s.e = target
			if target == null:
				_drop(shots, s)
				continue
		var q: Vector3 = target.m.position
		var to := q + Vector3(0, 0.8, 0) - p
		var l := to.length()
		var v := 17 * dt
		m.rotation.x += dt * 14
		if l < v + 0.4:
			_hit(target, s.dmg, to.x, to.z, 1.6)
			if s.slow:
				target.slow = 1.6
			s.done.append(target)
			var n: Foe = _near(q.x, q.z, 5, s.done) if s.b > 0 else null
			if n:
				s.b -= 1
				s.e = n
			else:
				_drop(shots, s)
		else:
			m.position = p + to / l * v
			if s.l < 0:
				_drop(shots, s)

func _step_fish(dt: float) -> void:
	var c := world.hero.position
	for f: Dictionary in fishes.duplicate():
		var m: MeshInstance3D = f.m
		var p := m.position
		var x := c.x - p.x
		var z := c.z - p.z
		var l := maxf(Vector2(x, z).length(), 0.001)
		f.t += dt
		m.rotation.y += dt * 3
		p.y = 0.7 + sin(f.t * 4) * 0.12
		if l < 3.2:
			var v := (4 - l) * 6 * dt
			p.x += x / l * minf(l, v)
			p.z += z / l * minf(l, v)
		m.position = p
		if l < 0.7:
			fish_got += f.v
			_drop(fishes, f)
			sfx.fish()

# ---------- çizim ----------
func animate(dt: float) -> void:
	clock += dt
	var cat := world.hero
	var c := cat.position
	var size := ui.screen()
	var half := tan(deg_to_rad(world.cam.fov) / 2)
	var k := 1 - exp(-dt * 4)
	var d := maxf(25, 7 / (half * size.x / size.y))
	cam_d += (d - cam_d) * k
	cam_look = cam_look.lerp(Vector3(c.x * 0.45, 1.2, c.z * 0.4 - 0.6), k)
	var pos := cam_look + Vector3(0, sin(0.86), cos(0.86)) * cam_d
	shake = maxf(0, shake - dt * 1.6)
	var jitter := Vector3(randf_range(-1, 1), randf_range(-1, 1), 0) * shake * 0.5
	world.cam.look_at_from_position(pos, cam_look)
	world.cam.position += jitter

	var moving := clampf(vel.length() / 4, 0, 1) if state == "play" else 0.0
	cat.animate(clock, moving, dt, down > 0)
	cat.visible = not (inv > 0 and down <= 0 and sin(clock * 40) > 0.3)
	for i in world.nest_cats.size():
		world.nest_cats[i].walk(clock + i * 1.3, 0)
		world.nest_cats[i].head.rotation.z = sin(clock * 1.3 + i * 2) * 0.12

	world.ring.visible = not box.is_empty()
	world.beam.visible = not box.is_empty()
	if not box.is_empty():
		var at := Vector3.ZERO
		var s := 2.5 + sin(clock * 4) * 0.14
		if not box.held:
			box.cat.position.y = 0.12 + absf(sin(clock * 5)) * 0.25
			at = box.node.position
			s = 1 + sin(clock * 4) * 0.1
		world.ring.position = Vector3(at.x, 0.22, at.z)
		world.beam.position = Vector3(at.x, 1.9, at.z)
		world.ring.scale = Vector3.ONE * s
		world.beam.scale = Vector3(2.6, 1, 2.6) if box.held else Vector3.ONE
	world.milk.visible = milk > 0
	if world.swipe.visible:
		world.swipe_life -= dt
		world.swipe.position = Vector3(c.x, 1, c.z)
		world.swipe.rotation.y -= dt * 16
		world.swipe.mesh.surface_get_material(0).albedo_color.a = clampf(world.swipe_life / 0.18, 0, 1)
		if world.swipe_life <= 0:
			world.swipe.visible = false
	world.tower.rotation.z = sin(clock * 50) * 0.03 if hurt_t > 0 else sin(clock * 1.1) * 0.008
	hurt_t -= dt
	world.step_particles(dt)

func _process(delta: float) -> void:
	var dt := minf(0.05, delta)
	if state == "play":
		step(dt)
	if state != "menu":
		animate(0 if state == "pause" else dt)
	ui.refresh(dt)

func _notification(what: int) -> void:
	if (what == NOTIFICATION_APPLICATION_FOCUS_OUT or what == NOTIFICATION_APPLICATION_PAUSED) and state == "play" and persist:
		set_state("pause")

func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo:
		if event.physical_keycode in [KEY_ESCAPE, KEY_P]:
			if state == "play":
				set_state("pause")
			elif state == "pause":
				set_state("play")
		elif state == "pick" and event.physical_keycode in [KEY_1, KEY_2, KEY_3]:
			choose(cards[event.physical_keycode - KEY_1])
	elif state == "play":
		ui.joystick(event)
