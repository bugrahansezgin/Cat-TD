# PROTOTYPE - NOT FOR PRODUCTION
# 3B modeller: basit şekillerden birleştirilenler ve Blender'da modellenen kediler.
class_name Models

static var _mat: StandardMaterial3D
static var _cache := {}

static func rgb(h: int) -> Color:
	return Color.hex((h << 8) | 0xff)

static func material() -> StandardMaterial3D:
	if _mat == null:
		_mat = StandardMaterial3D.new()
		_mat.vertex_color_use_as_albedo = true
		_mat.vertex_color_is_srgb = true
		_mat.diffuse_mode = BaseMaterial3D.DIFFUSE_LAMBERT
		_mat.specular_mode = BaseMaterial3D.SPECULAR_DISABLED
	return _mat

static func flat(color: Color, alpha := false) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.albedo_color = color
	m.cull_mode = BaseMaterial3D.CULL_DISABLED
	if alpha:
		m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	return m

static func inst(mesh: Mesh, shadow := true) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	m.mesh = mesh
	if not shadow:
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	return m

static func _commit(v: PackedVector3Array, n: PackedVector3Array, c: PackedColorArray, i: PackedInt32Array) -> ArrayMesh:
	var a := []
	a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX] = v
	a[Mesh.ARRAY_NORMAL] = n
	a[Mesh.ARRAY_COLOR] = c
	a[Mesh.ARRAY_INDEX] = i
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a)
	mesh.surface_set_material(0, material())
	return mesh

# parça: [şekil, renk, konum, ölçek, dönüş]
static func geo(parts: Array) -> ArrayMesh:
	var v := PackedVector3Array()
	var n := PackedVector3Array()
	var c := PackedColorArray()
	var idx := PackedInt32Array()
	for part: Array in parts:
		var shape: PrimitiveMesh = part[0]
		var color := rgb(part[1])
		var pos: Vector3 = part[2] if part.size() > 2 else Vector3.ZERO
		var sc := Vector3.ONE
		if part.size() > 3:
			sc = part[3] if part[3] is Vector3 else Vector3.ONE * float(part[3])
		var rot: Vector3 = part[4] if part.size() > 4 else Vector3.ZERO
		var basis := Basis.from_euler(rot, EULER_ORDER_XYZ) * Basis.from_scale(sc)
		if shape is TorusMesh:
			basis = basis * Basis(Vector3.RIGHT, PI / 2)
		var nb := basis.inverse().transposed()
		var a := shape.get_mesh_arrays()
		var base := v.size()
		for p: Vector3 in a[Mesh.ARRAY_VERTEX]:
			v.append(basis * p + pos)
			c.append(color)
		for p: Vector3 in a[Mesh.ARRAY_NORMAL]:
			n.append((nb * p).normalized())
		for k: int in a[Mesh.ARRAY_INDEX]:
			idx.append(base + k)
	return _commit(v, n, c, idx)

static func sphere(segments := 18, rings := 12, r := 1.0) -> SphereMesh:
	var m := SphereMesh.new()
	m.radius = r
	m.height = r * 2
	m.radial_segments = segments
	m.rings = rings
	return m

static func cylinder(top := 1.0, bottom := 1.0, h := 1.0, segments := 16) -> CylinderMesh:
	var m := CylinderMesh.new()
	m.top_radius = top
	m.bottom_radius = bottom
	m.height = h
	m.radial_segments = segments
	m.rings = 0
	return m

static func box(size := Vector3.ONE) -> BoxMesh:
	var m := BoxMesh.new()
	m.size = size
	return m

static func torus(r: float, t: float) -> TorusMesh:
	var m := TorusMesh.new()
	m.inner_radius = r - t
	m.outer_radius = r + t
	m.rings = 28
	m.ring_segments = 8
	return m

# ---------- Blender kedileri: paketlenmiş köşe verisi ----------
static func _json(path: String) -> Dictionary:
	if not _cache.has(path):
		_cache[path] = JSON.parse_string(FileAccess.get_file_as_string(path))
	return _cache[path]

static func _packed(entry: Array, colors: PackedColorArray) -> ArrayMesh:
	var p := Marshalls.base64_to_raw(entry[0])
	var nr := Marshalls.base64_to_raw(entry[1])
	var ib := Marshalls.base64_to_raw(entry[3])
	var v := PackedVector3Array()
	var n := PackedVector3Array()
	var idx := PackedInt32Array()
	for j in colors.size():
		v.append(Vector3(p.decode_s16(j * 6), p.decode_s16(j * 6 + 2), p.decode_s16(j * 6 + 4)) / 10000.0)
		n.append(Vector3(nr.decode_s8(j * 3), nr.decode_s8(j * 3 + 1), nr.decode_s8(j * 3 + 2)) / 127.0)
	# Godot'da ön yüz saat yönünde sarılır, three.js'te tersi
	for t in range(0, ib.size() / 2, 3):
		for k in [0, 2, 1]:
			idx.append(ib.decode_u16((t + k) * 2))
	return _commit(v, n, colors, idx)

static func cat_meshes(c: int, b: int) -> Dictionary:
	var key := "cat%d_%d" % [c, b]
	if not _cache.has(key):
		var main := rgb(c)
		var dark := Color(main.srgb_to_linear() * 0.6, 1.0).linear_to_srgb()
		var palette := [main, rgb(b), dark, rgb(0xf79a8c), rgb(0x1d1a22), rgb(0xffffff), rgb(0x6b4a2a)]
		var out := {}
		var data := _json("res://assets/catd.json")
		for part: String in data:
			var z := Marshalls.base64_to_raw(data[part][2])
			var colors := PackedColorArray()
			for q in z:
				colors.append(palette[q])
			out[part] = _packed(data[part], colors)
		_cache[key] = out
	return _cache[key]

static func hero_meshes() -> Dictionary:
	if not _cache.has("hero"):
		var out := {}
		var data := _json("res://assets/herod.json")
		for part: String in data:
			var z := Marshalls.base64_to_raw(data[part][2])
			var colors := PackedColorArray()
			for j in range(0, z.size(), 3):
				colors.append(Color8(z[j], z[j + 1], z[j + 2]))
			out[part] = _packed(data[part], colors)
		_cache["hero"] = out
	return _cache["hero"]
