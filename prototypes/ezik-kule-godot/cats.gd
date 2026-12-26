# PROTOTYPE - NOT FOR PRODUCTION
# Kedi iskeletleri ve kodla yapılan animasyonlar.
class_name Cats

static func _at(node: Node3D, parent: Node3D, pos: Vector3) -> Node3D:
	node.position = pos
	node.rotation_order = EULER_ORDER_XYZ
	parent.add_child(node)
	return node

# ---------- küçük kedi (yavrular ve kule kedileri) ----------
class Kitten extends Node3D:
	var body: MeshInstance3D
	var head: MeshInstance3D
	var tail: MeshInstance3D
	var paws: Array[MeshInstance3D] = []

	func _init(c: int, b: int, s: float) -> void:
		var m := Models.cat_meshes(c, b)
		rotation_order = EULER_ORDER_XYZ
		body = Models.inst(m["body"])
		add_child(body)
		head = Models.inst(m["head"])
		Cats._at(head, self, Vector3(0, 1.12, 0.46))
		tail = Models.inst(m["tail"])
		Cats._at(tail, self, Vector3(0, 0.6, -0.58))
		for p in [Vector2(-0.24, 0.4), Vector2(0.24, 0.4), Vector2(-0.24, -0.36), Vector2(0.24, -0.36)]:
			var paw := Models.inst(m["paw"])
			Cats._at(paw, self, Vector3(p.x, 0, p.y))
			paws.append(paw)
		scale = Vector3.ONE * s

	func walk(t: float, v: float) -> void:
		for i in 4:
			var a := sin(t * 16 + (PI if i % 3 else 0.0)) * v
			paws[i].position.z = (0.4 if i < 2 else -0.36) + a * 0.2
			paws[i].position.y = maxf(0, a) * 0.16
		body.position.y = head.position.y - 1.12
		head.position.y = 1.12 + absf(sin(t * 16)) * 0.07 * v + sin(t * 2.4) * 0.018
		tail.rotation.z = sin(t * (9.0 if v else 2.6)) * 0.35

# ---------- savaşçı kedi: iki ayak üstünde, konserve zırhlı ----------
class Hero extends Node3D:
	const SIZE := 1.28
	const HIT := 0.3   # pati vuruşunun süresi
	const RUN := 13.0  # adım hızı

	var inner := Node3D.new()
	var top := Node3D.new()
	var head: Node3D
	var tail: Node3D
	var arms: Array[Node3D] = []
	var fores: Array[Node3D] = []
	var legs: Array[Node3D] = []
	var atk := 9.0
	var side := 0
	var aim := 0.0
	var spin := 0.0
	var fall := 0.0

	func _init() -> void:
		var m := Models.hero_meshes()
		rotation_order = EULER_ORDER_XYZ
		inner.rotation_order = EULER_ORDER_XYZ
		add_child(inner)
		Cats._at(top, inner, Vector3(0, 0.42, 0))
		top.add_child(Models.inst(m["body"]))
		head = Cats._at(Models.inst(m["head"]), top, Vector3(0, 0.7, 0))
		tail = Cats._at(Models.inst(m["tail"]), top, Vector3(0, 0.06, -0.27))
		for d in [-1, 1]:
			var arm := Cats._at(Models.inst(m["up"]), top, Vector3(d * 0.315, 0.465, 0))
			arm.rotation_order = EULER_ORDER_YXZ
			var fore := Cats._at(Models.inst(m["fore"]), arm, Vector3(0, -0.165, 0))
			fore.scale = Vector3.ONE * 1.17
			arms.append(arm)
			fores.append(fore)
			legs.append(Cats._at(Models.inst(m["leg"]), inner, Vector3(d * 0.165, 0.42, 0)))
		scale = Vector3.ONE * SIZE

	static func _ease(t: float) -> float:
		return t * t * (3 - 2 * t)

	# t: saat, v: koşma 0-1, dt: geçen süre, down: baygın mı
	func animate(t: float, v: float, dt: float, down: bool) -> void:
		var w := t * RUN
		var s := sin(w)
		var br := sin(t * 2.6)
		atk += dt
		fall = clampf(fall + (dt * 3.2 if down else -dt * 5), 0, 1)
		var f := _ease(fall)
		var p := clampf(atk / HIT, 0, 1)
		var on := p < 1.0
		for i in 2:
			var d := 1 if i else -1
			var l := legs[i]
			l.rotation.x = lerpf(s * d * 0.95 * v, -0.5 - i * 0.35, f)
			l.rotation.z = lerpf(d * 0.07, d * 0.3, f)
			l.position.y = 0.42 + maxf(0, s * d) * 0.05 * v * (1 - f)
		top.position.y = 0.42 + absf(cos(w)) * 0.07 * v + br * 0.012 * (1 - v)
		top.rotation.x = lerpf(0.16 * v, 0, f)
		# vuruş: önce geri çek, sonra öne savur
		var wind := sin(clampf(p / 0.25, 0, 1) * PI / 2) * (1 - clampf((p - 0.25) / 0.2, 0, 1)) if on else 0.0
		var sw := _ease(clampf((p - 0.2) / 0.28, 0, 1)) * (1 - _ease(clampf((p - 0.6) / 0.4, 0, 1))) if on else 0.0
		var h := 1 if side else -1
		top.rotation.y = (aim * (1 - _ease(p) if on else 0.0) + h * (wind * 0.45 - sw * 0.7) + s * 0.12 * v) * (1 - f)
		for i in 2:
			var d := 1 if i else -1
			var me := on and i == side
			var x := lerpf(-0.45 + br * 0.04, -s * d * 0.8 * v - 0.15, v)
			var y := d * -0.1
			var z := d * 0.32
			var e := lerpf(-1.75 + br * 0.06, -1.35, v)
			if me:
				x = lerpf(x + wind * 0.9, -1.5, sw)
				z = lerpf(z + d * wind * 0.45, 0, sw)
				y = y - d * sw * 0.3
				e = lerpf(e, -0.08, sw)
			arms[i].scale = Vector3.ONE * (1 + sw * 0.45 if me else 1.0)
			arms[i].rotation = Vector3(lerpf(x, -0.35, f), lerpf(y, 0, f), lerpf(z, d * 1.25, f))
			fores[i].rotation.x = lerpf(e, -0.3, f)
		head.rotation = Vector3(lerpf(-0.1 * v + br * 0.02, -0.12, f), lerpf(-top.rotation.y * 0.6, sin(t * 3) * 0.12, f), lerpf(sin(t * 1.3) * 0.035, 0.18, f))
		var tq := t * (9.0 if v else 2.4)
		tail.rotation = Vector3(0, sin(tq) * 0.3, sin(tq + 1) * 0.12)
		inner.rotation.x = -1.42 * f
		inner.position.y = 0.34 * f
		inner.position.z = 0.9 * f + sw * 0.28
		spin = maxf(0, spin - dt / 0.34)
		inner.rotation.y = _ease(spin) * PI * 2 if spin > 0 else 0.0
