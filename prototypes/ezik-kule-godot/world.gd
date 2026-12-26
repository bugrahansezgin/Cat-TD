# PROTOTYPE - NOT FOR PRODUCTION
# Sahne: oda, kule, düşman modelleri, ışık, kamera ve efektler.
class_name World
extends Node3D

const PN := 140
const FH := 1.02

var cam := Camera3D.new()
var hero := Cats.Hero.new()
var tower := Node3D.new()
var nest_cats: Array[Cats.Kitten] = []
var foe_mesh := {}
var fish_mesh: ArrayMesh
var yarn_mesh: ArrayMesh
var drop_mesh: ArrayMesh
var box_mesh: ArrayMesh
var floor_mesh: Array[ArrayMesh] = []
var flash := Models.flat(Color.WHITE)
var milk: MeshInstance3D
var ring: MeshInstance3D
var beam: MeshInstance3D
var swipe: MeshInstance3D
var swipe_life := 0.0
var particles := MultiMesh.new()
var bits: Array = []
var bit_i := 0

func _ready() -> void:
	_lights()
	_ground()
	_room()
	_tower()
	_meshes()
	_effects()
	add_child(hero)
	cam.fov = 36
	cam.near = 1
	cam.far = 150
	add_child(cam)

func _lights() -> void:
	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Models.rgb(0xe2a562)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Models.rgb(0xfff0dc)
	e.ambient_light_energy = 0.67
	env.environment = e
	add_child(env)
	var sun := DirectionalLight3D.new()
	sun.light_color = Models.rgb(0xffe7bd)
	sun.light_energy = 0.83
	sun.shadow_enabled = true
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	sun.directional_shadow_max_distance = 60
	add_child(sun)
	sun.look_at_from_position(Vector3(-11, 22, 9), Vector3.ZERO)

func _ground() -> void:
	var img := Image.create(512, 512, false, Image.FORMAT_RGB8)
	var cols := [0xe0a263, 0xd99958, 0xe6ab6d, 0xdc9f5f]
	var line := Models.rgb(0xb97a42)
	for i in 8:
		var o := -(i % 3) * 70
		while o < 512:
			img.fill_rect(Rect2i(o, i * 64, 210, 64), Models.rgb(cols[posmod(i * 3 + roundi(o / 70.0) + 9, 4)]))
			img.fill_rect(Rect2i(o, i * 64, 3, 64), line)
			o += 210
		img.fill_rect(Rect2i(0, i * 64, 512, 3), line)
	img.generate_mipmaps()
	var m := StandardMaterial3D.new()
	m.albedo_texture = ImageTexture.create_from_image(img)
	m.uv1_scale = Vector3(9, 9, 1)
	m.diffuse_mode = BaseMaterial3D.DIFFUSE_LAMBERT
	m.specular_mode = BaseMaterial3D.SPECULAR_DISABLED
	m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC
	var plane := PlaneMesh.new()
	plane.size = Vector2(90, 90)
	plane.material = m
	add_child(Models.inst(plane, false))
	var discs: Array = []
	for d in [[9.6, 0xfff0d2, 0.03], [9.2, 0x1c7f7c, 0.05], [7.4, 0xf2c079, 0.07], [7.0, 0x238f89, 0.09], [4.3, 0x3aa39b, 0.11], [4.0, 0x1c7f7c, 0.13]]:
		discs.append([Models.cylinder(d[0], d[0], 0.06, 56), d[1], Vector3(0, d[2], 0)])
	add_child(Models.inst(Models.geo(discs), false))

func _room() -> void:
	var cube := Models.box()
	var sph := Models.sphere()
	var cyl := Models.cylinder()
	var ball := Models.sphere(12, 6)
	var room: Array = []
	for q in [
		[0xf6d9a8, 0, 7, -19, 80, 14, 1], [0xfff3dc, 0, 0.7, -18.4, 80, 1.4, 0.4],
		[0xfff3dc, 7, 8, -18.3, 9, 8, 0.4], [0x9edbe8, 7, 8, -18.1, 8, 7, 0.4], [0xfff3dc, 7, 8, -17.9, 0.3, 7, 0.3],
		[0xfff3dc, 7, 8, -17.9, 8, 0.3, 0.3], [0xf0563f, 1.7, 8, -17.8, 1.8, 9, 0.5], [0xf0563f, 12.3, 8, -17.8, 1.8, 9, 0.5],
		# koltuk
		[0x2a9088, -9, 1.6, -15.6, 11, 2.2, 4], [0x1c7f7c, -9, 3.6, -17, 11, 3.6, 1.6], [0x1c7f7c, -14.6, 2.5, -15.4, 1.6, 3.4, 4.4],
		[0x1c7f7c, -3.4, 2.5, -15.4, 1.6, 3.4, 4.4],
		# kitaplık
		[0x9a5f38, -17.5, 5, -4, 2.4, 10, 8]]:
		room.append([cube, q[0], Vector3(q[1], q[2], q[3]), Vector3(q[4], q[5], q[6])])
	room.append([cube, 0xf2c079, Vector3(-12, 3.7, -15.6), Vector3(2.2, 2.2, 0.8), Vector3(-0.3, 0, 0.2)])
	# bitki
	room.append([cyl, 0xf0705a, Vector3(15.5, 1.4, -6), Vector3(1.6, 2.8, 1.6)])
	for i in 7:
		room.append([sph, 0x4d9a4a if i % 2 else 0x3a8347, Vector3(15.5 + cos(i * 0.9) * 1.6, 4.6 + (i % 3) * 0.9, -6 + sin(i * 0.9) * 1.6), Vector3(0.6, 1.9, 0.35), Vector3(sin(i) * 0.5, i * 0.9, cos(i * 0.9) * -0.6)])
	for i in 18:
		room.append([cube, [0xf0563f, 0xfff0d2, 0x1c7f7c, 0xf2c079][i % 4], Vector3(-16.2, 1.8 + (i / 6) * 3, -7 + (i % 6) * 1.15), Vector3(0.7, 2 + (i % 3) * 0.2, 0.8)])
	# dev terlik ve top
	room.append([sph, 0xf0705a, Vector3(14.5, 0.6, 7), Vector3(1.5, 0.7, 2.8), Vector3(0, 0.5, 0)])
	room.append([sph, 0xfff0d2, Vector3(14.1, 1, 6.2), Vector3(1.2, 0.8, 1.4), Vector3(0, 0.5, 0)])
	room.append([ball, 0xf2c079, Vector3(-14, 1.2, 8), 1.2])
	add_child(Models.inst(Models.geo(room)))

func _tower() -> void:
	var cube := Models.box()
	var cyl := Models.cylinder()
	var flat := Vector3(PI / 2, 0, 0)
	add_child(tower)
	tower.add_child(Models.inst(Models.geo([
		[Models.torus(1.75, 0.42), 0xc07a45, Vector3(0, 0.35, 0), 1, flat], [Models.torus(1.75, 0.3), 0xd8935a, Vector3(0, 0.72, 0), 1, flat],
		[cyl, 0xf79a8c, Vector3(0, 0.4, 0), Vector3(1.6, 0.3, 1.6)],
		# yamalı koli
		[cube, 0xd2a06a, Vector3(0, 1.15, -0.35), Vector3(1.7, 1.5, 1.5), Vector3(0, 0.12, 0.04)],
		[cube, 0xf0705a, Vector3(0.35, 1.15, 0.44), Vector3(0.5, 0.45, 0.06), Vector3(0, 0.12, 0.3)],
		[cube, 0xfff0d2, Vector3(-0.4, 1.5, 0.5), Vector3(0.5, 0.12, 0.05), Vector3(0, 0.12, -0.2)]])))
	for q in [[0xf08a35, -0.75], [0xfdf8ee, 0.05], [0x8e98a8, 0.85]]:
		var k := Cats.Kitten.new(q[0], 0xfff0d8, 0.62)
		k.position = Vector3(q[1], 0.12, 1.12)
		tower.add_child(k)
		nest_cats.append(k)

func _eye(out: Array, x: float, y: float, z: float, s := 1.0) -> void:
	var sph := Models.sphere()
	out.append([sph, 0xffffff, Vector3(x, y, z), Vector3(0.15, 0.18, 0.08) * s])
	out.append([sph, 0x1d1a22, Vector3(x * 0.88, y - 0.02, z + 0.055 * s), Vector3(0.075, 0.1, 0.05) * s])

func _brow(x: float, y: float, z: float, s := 1.0) -> Array:
	return [Models.box(), 0x1d1a22, Vector3(x, y, z), Vector3(0.26, 0.06, 0.08) * s, Vector3(0, 0, 0.45 if x > 0 else -0.45)]

func _meshes() -> void:
	var sph := Models.sphere()
	var ball := Models.sphere(12, 6)
	var cyl := Models.cylinder()
	var cone := Models.cylinder(0, 1, 1, 4)
	var cube := Models.box()
	var feet := [[sph, 0x1d1a22, Vector3(-0.2, 0.1, 0.05), Vector3(0.14, 0.1, 0.2)], [sph, 0x1d1a22, Vector3(0.2, 0.1, 0.05), Vector3(0.14, 0.1, 0.2)]]

	var p: Array = [[sph, 0x3f8f3e, Vector3(0, 0.85, 0), Vector3(0.4, 0.8, 0.4)], [sph, 0xf2c93d, Vector3(0, 1.66, 0), Vector3(0.12, 0.09, 0.12)],
		_brow(-0.17, 1.3, 0.38), _brow(0.17, 1.3, 0.38), [sph, 0x1d1a22, Vector3(0, 0.78, 0.39), Vector3(0.13, 0.05, 0.03)]] + feet
	for i in 9:
		p.append([sph, 0x9cd163, Vector3(cos(i * 2.4) * 0.36, 0.45 + (i % 4) * 0.27, sin(i * 2.4) * 0.36), 0.055])
	_eye(p, -0.15, 1.08, 0.36)
	_eye(p, 0.15, 1.08, 0.36)
	foe_mesh["cuc"] = Models.geo(p)
	foe_mesh["bcuc"] = foe_mesh["cuc"]

	p = [[cyl, 0x4fb3dc, Vector3(0, 0.62, 0), Vector3(0.44, 0.9, 0.36)], [sph, 0x4fb3dc, Vector3(0, 1.05, 0), Vector3(0.44, 0.25, 0.36)],
		[cyl, 0xfff3dc, Vector3(0, 0.62, 0), Vector3(0.455, 0.36, 0.37)], [cyl, 0xffffff, Vector3(0, 1.3, 0), Vector3(0.13, 0.25, 0.13)],
		[cube, 0xf0563f, Vector3(0, 1.52, 0.14), Vector3(0.32, 0.26, 0.75)], [cyl, 0xfff3dc, Vector3(0, 1.52, 0.57), Vector3(0.08, 0.14, 0.08), Vector3(PI / 2, 0, 0)],
		[cube, 0xf0563f, Vector3(0, 1.28, 0.3), Vector3(0.1, 0.32, 0.1), Vector3(0.4, 0, 0)], _brow(-0.18, 1.04, 0.37), _brow(0.18, 1.04, 0.37)] + feet
	_eye(p, -0.17, 0.82, 0.35)
	_eye(p, 0.17, 0.82, 0.35)
	foe_mesh["spray"] = Models.geo(p)

	p = [_brow(-0.27, 1.38, 0.27, 1.2), _brow(0.27, 1.38, 0.27, 1.2), [cyl, 0xf2c93d, Vector3(0, 0.7, 0), Vector3(0.2, 0.6, 0.2), Vector3(PI / 2, 0, 0)]]
	for d in [-1.0, 1.0]:
		p.append([cube, 0xcfd8df if d < 0 else 0xb3bfc8, Vector3(0.32 * d, 0.75, 0), Vector3(0.2, 1.3, 0.42), Vector3(0, 0, -0.22 * d)])
		p.append([cone, 0xeaf0f3, Vector3(0.16 * d, 1.6, 0), Vector3(0.26, 0.6, 0.3), Vector3(0, 0.78, 0.35 * d)])
		p.append([cube, 0xf0563f, Vector3(0.5 * d, 0.3, 0), Vector3(0.28, 0.55, 0.48), Vector3(0, 0, -0.22 * d)])
		_eye(p, 0.27 * d, 1.12, 0.24, 1.15)
	foe_mesh["clip"] = Models.geo(p)

	p = [[cyl, 0x3d4754, Vector3(0, 0.45, 0), Vector3(1.5, 0.6, 1.5)], [cyl, 0x5c6b7c, Vector3(0, 0.8, 0), Vector3(1.42, 0.16, 1.42)],
		[cyl, 0x3d4754, Vector3(0, 0.95, -0.2), Vector3(0.5, 0.26, 0.5)], [cyl, 0xf0563f, Vector3(0, 1.1, -0.2), Vector3(0.36, 0.06, 0.36)],
		[cube, 0x222a33, Vector3(0, 0.4, 1.35), Vector3(1.9, 0.4, 0.5)], _brow(-0.52, 1.42, 1, 2.1), _brow(0.52, 1.42, 1, 2.1)]
	for x in [-0.8, -0.4, 0.0, 0.4, 0.8]:
		p.append([cone, 0xffffff, Vector3(x, 0.33, 1.62), Vector3(0.15, 0.3, 0.1), Vector3(PI, 0.78, 0)])
	for d in [-1.0, 1.0]:
		_eye(p, 0.5 * d, 0.98, 0.95, 2)
		p.append([cyl, 0xf2c93d, Vector3(d * 1.25, 0.12, 0.95), Vector3(0.6, 0.05, 0.12), Vector3(0, d * 0.6, 0)])
	foe_mesh["boss"] = Models.geo(p)

	p = [[cube, 0x2f6fa8, Vector3(0, 0.95, 0), Vector3(2.5, 1.5, 1.5)], [cube, 0x245a8a, Vector3(0, 1.75, 0), Vector3(2.3, 0.2, 1.3)],
		[Models.torus(0.5, 0.09), 0x1d3f5e, Vector3(0, 1.95, 0)], [cube, 0xffffff, Vector3(0, 0.62, 0.77), Vector3(0.7, 0.22, 0.06)],
		[cube, 0xffffff, Vector3(0, 0.62, 0.77), Vector3(0.22, 0.7, 0.06)], _brow(-0.52, 1.65, 0.82, 1.9), _brow(0.52, 1.65, 0.82, 1.9)]
	for d in [-1.0, 1.0]:
		p.append([cube, 0xf2c93d, Vector3(0.95 * d, 1.62, 0.72), Vector3(0.25, 0.3, 0.15)])
		p.append([sph, 0x1d1a22, Vector3(0.8 * d, 0.12, 0.2), Vector3(0.3, 0.14, 0.45)])
		_eye(p, 0.5 * d, 1.25, 0.78, 1.8)
	foe_mesh["bag"] = Models.geo(p)

	fish_mesh = Models.geo([[sph, 0x8fd0de, Vector3.ZERO, Vector3(0.28, 0.16, 0.09)], [cone, 0x5fb0c4, Vector3(-0.33, 0, 0), Vector3(0.17, 0.22, 0.06), Vector3(0, 0.78, -PI / 2)], [sph, 0x1d1a22, Vector3(0.15, 0.04, 0.08), 0.03]])
	yarn_mesh = Models.geo([[ball, 0xf0563f, Vector3.ZERO, 0.24], [Models.torus(0.24, 0.035), 0xffb8a8, Vector3.ZERO, 1, Vector3(0.5, 0.4, 0)], [Models.torus(0.24, 0.035), 0xffb8a8, Vector3.ZERO, 1, Vector3(1.6, 0.9, 0)]])
	drop_mesh = Models.geo([[ball, 0x6cc6ee, Vector3.ZERO, 0.2]])
	var bx: Array = []
	for q in [[0xd2a06a, 0, 0.08, 0, 1.3, 0.1, 1.1, 0], [0xc08e58, -0.62, 0.4, 0, 0.08, 0.7, 1.1, 0], [0xc08e58, 0.62, 0.4, 0, 0.08, 0.7, 1.1, 0],
		[0xc08e58, 0, 0.4, -0.52, 1.3, 0.7, 0.08, 0], [0xdcae7a, 0, 0.3, 0.52, 1.3, 0.5, 0.08, 0],
		[0xdcae7a, -0.85, 0.7, 0, 0.5, 0.06, 1.1, 0.5], [0xdcae7a, 0.85, 0.7, 0, 0.5, 0.06, 1.1, -0.5]]:
		bx.append([cube, q[0], Vector3(q[1], q[2], q[3]), Vector3(q[4], q[5], q[6]), Vector3(0, 0, q[7])])
	box_mesh = Models.geo(bx)
	for c in [0x238f89, 0xf0705a, 0xf2c079]:
		var f: Array = [[cyl, 0xe0c296, Vector3(0, -0.42, 0), Vector3(0.22, 0.85, 0.22)], [cyl, c, Vector3(0, 0.06, 0), Vector3(0.82, 0.2, 0.82)], [cyl, 0xfff0d2, Vector3(0, 0.17, 0), Vector3(0.72, 0.04, 0.72)]]
		for i in 4:
			f.append([Models.torus(0.225, 0.025), 0xb98f5c, Vector3(0, -0.72 + i * 0.2, 0), 1, Vector3(PI / 2, 0, 0)])
		floor_mesh.append(Models.geo(f))

func _gradient(offsets: PackedFloat32Array, colors: PackedColorArray, radial: bool) -> StandardMaterial3D:
	var g := Gradient.new()
	g.offsets = offsets
	g.colors = colors
	var t := GradientTexture2D.new()
	t.gradient = g
	t.width = 256
	t.height = 256
	if radial:
		t.fill = GradientTexture2D.FILL_RADIAL
		t.fill_from = Vector2(0.5, 0.5)
		t.fill_to = Vector2(1.0, 0.5)
	else:
		t.fill_to = Vector2(0, 1)
	var m := Models.flat(Color.WHITE, true)
	m.albedo_texture = t
	return m

func _effects() -> void:
	var disc := Models.cylinder(1, 1, 0.01, 40)
	disc.material = Models.flat(Color(1, 1, 1, 0.6), true)
	milk = Models.inst(disc, false)
	milk.position.y = 0.2
	milk.scale = Vector3(5.5, 1, 5.5)
	milk.visible = false
	add_child(milk)

	var plane := PlaneMesh.new()
	plane.size = Vector2(4.4, 4.4)
	plane.material = _gradient([0.0, 0.16, 0.42, 0.56, 0.68, 1.0], [Color(1, 0.84, 0.35, 0), Color(1, 0.84, 0.35, 0.25), Color(1, 0.81, 0.31, 0.55), Color(1, 0.87, 0.43, 1), Color(1, 0.59, 0.16, 0.8), Color(1, 0.43, 0.08, 0)], true)
	ring = Models.inst(plane, false)
	ring.position.y = 0.22
	add_child(ring)

	var tube := Models.cylinder(1.15, 0.95, 3.4, 28)
	tube.cap_top = false
	tube.cap_bottom = false
	tube.material = _gradient([0.0, 0.5], [Color(1, 0.71, 0.24, 0), Color(1, 0.77, 0.27, 0.38)], false)
	beam = Models.inst(tube, false)
	beam.position.y = 1.9
	add_child(beam)

	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for i in 28:
		var a := PI * 1.1 * i / 28.0
		var b := PI * 1.1 * (i + 1) / 28.0
		var u := Vector3(cos(a), 0, -sin(a))
		var v := Vector3(cos(b), 0, -sin(b))
		for q in [u * 0.6, u, v, u * 0.6, v, v * 0.6]:
			st.add_vertex(q)
	var arc := st.commit()
	arc.surface_set_material(0, Models.flat(Models.rgb(0xfff3dc), true))
	swipe = Models.inst(arc, false)
	swipe.position.y = 1
	swipe.visible = false
	add_child(swipe)

	var bit := Models.box(Vector3.ONE * 0.16)
	var bm := StandardMaterial3D.new()
	bm.vertex_color_use_as_albedo = true
	bm.vertex_color_is_srgb = true
	bit.material = bm
	particles.transform_format = MultiMesh.TRANSFORM_3D
	particles.use_colors = true
	particles.mesh = bit
	particles.instance_count = PN
	var mi := MultiMeshInstance3D.new()
	mi.multimesh = particles
	mi.custom_aabb = AABB(Vector3(-30, -1, -30), Vector3(60, 20, 60))
	add_child(mi)
	for i in PN:
		bits.append({"l": 0.0, "p": Vector3.ZERO, "v": Vector3.ZERO})
		particles.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ZERO), Vector3.ZERO))

func burst(at: Vector3, color: int, n: int, v := 4.0) -> void:
	for i in n:
		var p: Dictionary = bits[bit_i]
		p.l = 0.6
		p.p = at
		p.v = Vector3(randf_range(-v, v), randf_range(2, v + 2), randf_range(-v, v))
		particles.set_instance_color(bit_i, Models.rgb(color))
		bit_i = (bit_i + 1) % PN

func step_particles(dt: float) -> void:
	for i in PN:
		var p: Dictionary = bits[i]
		if p.l > 0:
			p.l -= dt
			p.v.y -= 14 * dt
			p.p += p.v * dt
			p.p.y = maxf(0.15, p.p.y)
		var s := maxf(0, p.l / 0.6)
		particles.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * s), p.p))
