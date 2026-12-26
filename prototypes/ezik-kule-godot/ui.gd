# PROTOTYPE - NOT FOR PRODUCTION
# Arayüz: harita, yetenek ağacı, HUD ve oyun içi ekranlar.
class_name Ui
extends CanvasLayer

const INK := Color("5a2a22")
const LINE := Color("9c4f3e")
const CREAM := Color("fffeea")
const CORAL := Color("f95f66")
const DEEP := Color("7d4336")
const HONEY := Color("ffc24d")

var game
var root := Control.new()
var menu := Control.new()
var hud := Control.new()
var overlay := Control.new()
var overlay_name := ""
var marks := Control.new()
var scroll: ScrollContainer
var pills: Array[Label] = []
var hp_bar: ProgressBar
var hp_text: Label
var boss_bar: ProgressBar
var boss_text: Label
var toast_box: PanelContainer
var toast_label: Label
var toast_t := 0.0
var faint_box: PanelContainer
var faint_text: Label
var faint_btn: Button
var selected := "claw"
var bold := SystemFont.new()

var joy_from := Vector2.ZERO
var joy_knob := Vector2.ZERO
var joy_on := false

func screen() -> Vector2:
	return root.get_viewport_rect().size

func _ready() -> void:
	bold.font_names = PackedStringArray(["Baloo 2", "Trebuchet MS", "Segoe UI", "sans-serif"])
	bold.font_weight = 800
	var theme := Theme.new()
	theme.default_font = bold
	theme.default_font_size = 16
	root.theme = theme
	root.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	add_child(root)
	_full(root)
	for c in [marks, hud, menu, overlay]:
		root.add_child(c)
		_full(c)
		c.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	marks.draw.connect(_draw_marks)
	_build_hud()
	get_viewport().size_changed.connect(func():
		if game.state == "menu":
			paint_menu())

# ---------- yapı taşları ----------
func _full(c: Control) -> void:
	c.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)

func _style(color: Color, radius := 16, pad := 10.0, shadow := Color.TRANSPARENT) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = color
	s.set_corner_radius_all(radius)
	s.content_margin_left = pad
	s.content_margin_right = pad
	s.content_margin_top = pad * 0.6
	s.content_margin_bottom = pad * 0.6
	if shadow.a > 0:
		s.shadow_color = shadow
		s.shadow_size = 1
		s.shadow_offset = Vector2(0, 4)
	return s

func _outlined(color: Color, radius: int, pad: float, width: int) -> StyleBoxFlat:
	var s := _style(color, radius, pad)
	s.set_border_width_all(width)
	s.border_color = LINE
	return s

func _label(text: String, size := 16, color := INK, center := true) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", color)
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	if center:
		l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return l

func _button(text: String, press: Callable, skin := "btn_red", ink := Color.WHITE, size := 20) -> Button:
	var b := Button.new()
	b.text = text
	b.focus_mode = Control.FOCUS_NONE
	b.custom_minimum_size.y = 52
	b.add_theme_font_size_override("font_size", size)
	for n in ["font_color", "font_hover_color", "font_pressed_color", "font_hover_pressed_color"]:
		b.add_theme_color_override(n, ink)
	b.add_theme_color_override("font_disabled_color", Color("6b5a58"))
	_skin(b, Nine.make(skin, 18, 4, 11))
	b.add_theme_stylebox_override("disabled", Nine.make("grey", 18, 4, 11, 0.27))
	b.pressed.connect(press)
	return b

func _skin(b: Button, s: Nine) -> void:
	b.add_theme_stylebox_override("normal", s)
	b.add_theme_stylebox_override("hover", s)
	b.add_theme_stylebox_override("pressed", s.pressed())
	b.add_theme_stylebox_override("hover_pressed", s.pressed())

func _link(text: String, press: Callable, skin := "btn_wood") -> Button:
	return _button(text, press, skin, INK, 16)

# düğme çevresindeki halka (seçili yetenek, sıradaki bölüm)
func _ring(b: Button, color: Color, grow: float, radius: int) -> void:
	var s := StyleBoxFlat.new()
	s.bg_color = color
	s.set_corner_radius_all(radius)
	var p := Panel.new()
	p.add_theme_stylebox_override("panel", s)
	p.show_behind_parent = true
	p.mouse_filter = Control.MOUSE_FILTER_IGNORE
	b.add_child(p)
	p.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT, Control.PRESET_MODE_MINSIZE, 0)
	p.offset_left = -grow
	p.offset_top = -grow
	p.offset_right = grow
	p.offset_bottom = grow

func _svg(body: String, box := "0 0 52 52", w := 52, h := 52) -> ImageTexture:
	var img := Image.new()
	img.load_svg_from_string('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="%s">%s</svg>' % [w, h, box, body], 2.0)
	return ImageTexture.create_from_image(img)

func _picture(tex: Texture2D, size: Vector2) -> TextureRect:
	var r := TextureRect.new()
	r.texture = tex
	r.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	r.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	r.custom_minimum_size = size
	r.size = size
	r.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return r

# ---------- ikonlar ----------
func _ic(bg: String, p: String) -> String:
	return '<rect width="52" height="52" rx="14" fill="%s"/>%s' % [bg, p]

func _yarn(x: float, y: float, r: float) -> String:
	return '<circle cx="%f" cy="%f" r="%f" fill="#fff3dc"/><path d="M%f %fq%f %f %f 0M%f %fq%f %f %f 0" stroke="#f0563f" stroke-width="2" fill="none"/>' % [x, y, r, x - r * .8, y, r * .8, -r, r * 1.6, x - r * .7, y + r * .4, r * .7, -r, r * 1.4]

const FACE := '<path d="M10 24L12 8L22 15H30L40 8L42 24Q42 42 26 42Q10 42 10 24Z" fill="#fff3dc"/><circle cx="19" cy="26" r="3.4" fill="#1d1a22"/><circle cx="33" cy="26" r="3.4" fill="#1d1a22"/>'

func icon(id: String) -> ImageTexture:
	var s := ""
	match id:
		"p0": s = _ic("#f0563f", '<path d="M14 40Q15 22 20 11M25 41Q26 22 30 11M36 40Q36 24 41 13" stroke="#fff3dc" stroke-width="5" stroke-linecap="round" fill="none"/>')
		"p1": s = _ic("#1c7f7c", '<rect x="19" y="24" width="14" height="28" fill="#fff3dc"/><circle cx="26" cy="21" r="12" fill="#fff3dc"/><circle cx="26" cy="24" r="5" fill="#f79a8c"/><circle cx="18" cy="16" r="3" fill="#f79a8c"/><circle cx="26" cy="13" r="3" fill="#f79a8c"/><circle cx="34" cy="16" r="3" fill="#f79a8c"/>')
		"p2": s = _ic("#4d9a4a", '<path d="M26 44V20M26 34Q12 34 11 20Q25 20 26 34M26 28Q40 28 41 13Q27 14 26 28" stroke="#fff3dc" stroke-width="2" fill="#c8e59a"/>')
		"p3": s = _ic("#1c7f7c", _yarn(19, 31, 11) + _yarn(35, 20, 9))
		"p4": s = _ic("#d9822b", _yarn(34, 26, 11) + '<path d="M6 18h12M4 26h13M6 34h12" stroke="#fff3dc" stroke-width="4" stroke-linecap="round"/>')
		"p5": s = _ic("#f0563f", _yarn(38, 15, 8) + '<path d="M8 14L20 40L32 22" stroke="#fff3dc" stroke-width="4" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
		"p6": s = _ic("#1c7f7c", '<ellipse cx="26" cy="37" rx="20" ry="8" fill="#fff"/><path d="M15 12h22l-4 20H19z" fill="#f79a8c"/><path d="M17 17h18l-1 5H18z" fill="#fff"/>')
		"p7": s = _ic("#f0563f", '<path d="M26 42L10 26a9 9 0 0 1 16-10a9 9 0 0 1 16 10z" fill="#fff3dc"/>')
		"p8": s = _ic("#d9822b", FACE)
		"face": s = _ic("#1c7f7c", FACE)
		"spin": s = _ic("#f0563f", '<path d="M26 8a18 18 0 1 1-17 12M26 17a9 9 0 1 1-8 6" stroke="#fff3dc" stroke-width="5" fill="none" stroke-linecap="round"/>')
		"nine": s = _ic("#d9822b", '<circle cx="26" cy="20" r="9" stroke="#fff3dc" stroke-width="6" fill="none"/><path d="M35 20Q35 40 20 42" stroke="#fff3dc" stroke-width="6" fill="none" stroke-linecap="round"/>')
		"bigyarn": s = _ic("#1c7f7c", _yarn(26, 26, 19))
		"purr": s = _ic("#4d9a4a", '<path d="M8 20q6-10 12 0t12 0t12 0M8 34q6-10 12 0t12 0t12 0" stroke="#fff3dc" stroke-width="5" fill="none" stroke-linecap="round"/>')
		"nose": s = _ic("#d9822b", '<ellipse cx="22" cy="26" rx="15" ry="9" fill="#fff3dc"/><path d="M34 26l12-9v18z" fill="#fff3dc"/><circle cx="15" cy="24" r="2.5" fill="#1d1a22"/>')
		"hiss": s = _ic("#f0563f", '<path d="M12 12L22 20M8 26H20M12 40L22 32M40 12L30 20M44 26H32M40 40L30 32" stroke="#fff3dc" stroke-width="5" stroke-linecap="round"/>')
	return _svg(s)

func _star(on: bool, size: float) -> TextureRect:
	return _picture(_svg('<path d="M15 2l4 8.6 9.4 1-7 6.3 2 9.3L15 22.5l-8.4 4.7 2-9.3-7-6.3 9.4-1z" fill="%s" stroke="#8a5a3c" stroke-width="1.5" stroke-linejoin="round"/>' % ("#ffb52e" if on else "#d8c39c"), "0 0 30 30", 30, 30), Vector2(size, size))

# ---------- durum ----------
func on_state(s: String) -> void:
	menu.visible = s == "menu"
	hud.visible = s != "menu"
	marks.visible = s == "play"
	_close()
	if s != "play":
		joy_on = false
		toast_t = 0
		toast_box.visible = false
		faint_box.visible = false
	if s == "menu":
		paint_menu()
	elif s == "pause":
		var v := _veil("pause")
		v.add_child(_label("Mola", 36, CREAM))
		v.add_child(_button("Devam et", func(): game.set_state("play")))
		v.add_child(_link("Turu bitir", func():
			game.state = "play"
			game.finish(false)))

func _close() -> void:
	overlay_name = ""
	for c in overlay.get_children():
		c.queue_free()

func _veil(id: String) -> VBoxContainer:
	_close()
	overlay_name = id
	var bg := ColorRect.new()
	bg.color = Color("3a1a14", 0.82)
	overlay.add_child(bg)
	_full(bg)
	var center := CenterContainer.new()
	overlay.add_child(center)
	_full(center)
	var v := VBoxContainer.new()
	v.custom_minimum_size.x = minf(440, screen().x - 32)
	v.add_theme_constant_override("separation", 12)
	center.add_child(v)
	return v

func _card() -> VBoxContainer:
	var p := PanelContainer.new()
	p.add_theme_stylebox_override("panel", Nine.make("btn_white", 20, 16, 26, 0.6))
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 8)
	p.add_child(v)
	return v

func _goals(parent: Container, level: int, bits: int) -> void:
	var l: Array = Data.LEVELS[level - 1]
	var texts := ["Bölümü bitir", "%s içinde bitir" % fmt(l[4]), Data.GOAL[l[3]]]
	for i in 3:
		var row := HBoxContainer.new()
		row.add_theme_constant_override("separation", 10)
		row.add_child(_star(bits >> i & 1 == 1, 30))
		var t := _label(texts[i], 16, INK, false)
		t.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		row.add_child(t)
		parent.add_child(row)

static func fmt(s: float) -> String:
	return "%d:%02d" % [int(s) / 60, int(s) % 60]

# ---------- harita ve yetenekler ----------
func paint_menu() -> void:
	var at_scroll := scroll.scroll_vertical if is_instance_valid(scroll) and game.tab == "tree" else -1
	for c in menu.get_children():
		c.queue_free()
	var sw := screen()
	var bg := ColorRect.new()
	bg.color = Color("dd9d5c") if game.tab == "map" else DEEP
	menu.add_child(bg)
	_full(bg)
	scroll = ScrollContainer.new()
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	menu.add_child(scroll)
	_full(scroll)
	scroll.offset_top = 60
	scroll.offset_bottom = -76
	if game.tab == "map":
		_paint_map(sw)
	else:
		_paint_tree(sw)
		if at_scroll > 0:
			scroll.set_deferred("scroll_vertical", at_scroll)

	var top := PanelContainer.new()
	top.add_theme_stylebox_override("panel", Nine.make("plank", 20, 9, 12, 0.3))
	menu.add_child(top)
	top.set_anchors_and_offsets_preset(Control.PRESET_TOP_WIDE)
	var row := HBoxContainer.new()
	top.add_child(row)
	var title := _label("Ezik Kule", 28, INK, false)
	title.autowrap_mode = TextServer.AUTOWRAP_OFF
	title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	row.add_child(title)
	var purse := _label("%d balık   %d/30 yıldız" % [int(game.save.fish), game.stars()], 16, INK, false)
	purse.autowrap_mode = TextServer.AUTOWRAP_OFF
	row.add_child(purse)

	var nav := PanelContainer.new()
	nav.add_theme_stylebox_override("panel", Nine.make("plank", 14, 12, 15, 0.3))
	menu.add_child(nav)
	nav.set_anchors_and_offsets_preset(Control.PRESET_BOTTOM_WIDE)
	nav.grow_vertical = Control.GROW_DIRECTION_BEGIN
	var tabs := HBoxContainer.new()
	tabs.alignment = BoxContainer.ALIGNMENT_CENTER
	nav.add_child(tabs)
	for q in [["map", "Harita"], ["tree", "Yetenekler"]]:
		var on: bool = game.tab == q[0]
		var b := _button(q[1], func():
			game.tab = q[0]
			paint_menu(), "btn_white" if on else "btn_wood", INK, 18)
		b.custom_minimum_size.x = minf(200, sw.x / 2 - 24)
		tabs.add_child(b)

func _node_at(i: int) -> Vector2:
	return Vector2(195 + sin(i * 1.15 + 0.4) * 112, 1010 - i * 88)

func _map_svg() -> String:
	var p := ""
	for i in 9:
		var a := _node_at(i)
		var b := _node_at(i + 1)
		var rot := rad_to_deg((b - a).angle()) + 90
		for j in range(1, 6):
			var q := a.lerp(b, j / 6.0)
			p += '<g transform="translate(%f %f) rotate(%f) translate(%d 0)" fill="#8a5a3c"><ellipse cx="0" cy="2" rx="4.5" ry="4"/><circle cx="-4.5" cy="-4" r="1.9"/><circle cx="0" cy="-5.5" r="1.9"/><circle cx="4.5" cy="-4" r="1.9"/></g>' % [q.x, q.y, rot, -6 if j % 2 else 6]
	var plant := ""
	for i in 8:
		plant += '<ellipse cx="0" cy="-30" rx="11" ry="32" fill="%s" transform="rotate(%d)"/>' % ["#3a8347" if i % 2 else "#4d9a4a", i * 45]
	var books := ""
	for i in 10:
		books += '<rect x="8" y="%f" width="%d" height="14" fill="%s"/>' % [8 + i * 17.5, 26 + i % 3 * 4, ["#f0563f", "#fff0d2", "#1c7f7c", "#f2c079"][i % 4]]
	return '<rect width="390" height="1120" fill="#dd9d5c"/><ellipse cx="195" cy="800" rx="182" ry="140" fill="#fff0d2"/><ellipse cx="195" cy="800" rx="174" ry="132" fill="#1c7f7c"/><ellipse cx="195" cy="800" rx="140" ry="102" fill="#f2c079"/><ellipse cx="195" cy="800" rx="132" ry="94" fill="#238f89"/>' \
		+ '<g transform="translate(18 545)"><rect width="120" height="112" rx="16" fill="#145f5e"/><rect x="24" y="14" width="88" height="84" rx="12" fill="#2a9088"/><rect x="24" y="55" width="88" height="4" fill="#145f5e"/><rect x="34" y="20" width="32" height="32" rx="8" fill="#f2c079" transform="rotate(12 50 36)"/></g>' \
		+ '<g transform="translate(268 455)"><rect x="5" y="7" width="104" height="70" rx="10" fill="#8a5a3c"/><rect width="104" height="70" rx="10" fill="#b0703f"/><rect x="14" y="14" width="34" height="42" fill="#fff0d2" transform="rotate(-9 30 34)"/><circle cx="78" cy="30" r="13" fill="#f0563f"/><circle cx="78" cy="30" r="8" fill="#6b3a20"/></g>' \
		+ '<g transform="translate(330 660)">%s<circle r="13" fill="#f0705a"/></g><g transform="translate(6 290)"><rect width="44" height="190" fill="#8a4f2c"/>%s</g>' % [plant, books] \
		+ '<rect width="390" height="120" fill="#f6d9a8"/><rect y="112" width="390" height="12" fill="#fff3dc"/><path d="M135 120V44q0-20 20-20h80q20 0 20 20v76z" fill="#8a4f2c"/><path d="M145 120V46q0-12 12-12h76q12 0 12 12v74z" fill="#ffc24d"/>' + p

func _paint_map(sw: Vector2) -> void:
	var w := minf(sw.x, 480)
	var k := w / 390.0
	var holder := Control.new()
	holder.custom_minimum_size = Vector2(sw.x, 1120 * k + 16)
	holder.mouse_filter = Control.MOUSE_FILTER_PASS
	scroll.add_child(holder)
	var map := Control.new()
	map.position.x = (sw.x - w) / 2
	map.mouse_filter = Control.MOUSE_FILTER_PASS
	holder.add_child(map)
	var art := _picture(_svg(_map_svg(), "0 0 390 1120", 390, 1120), Vector2(w, 1120 * k))
	map.add_child(art)
	for q in [["Mutfak", 56.0, 22], ["yakında", 82.0, 15]]:
		var l := _label(q[0], int(q[2] * k))
		l.position = Vector2(135 * k, q[1] * k)
		l.size = Vector2(120 * k, 30 * k)
		map.add_child(l)
	var current := 1
	for i in 10:
		if game.is_open(i + 1) and not game.level_stars(i + 1) & 1:
			current = i + 1
			break
	for i in 10:
		var lv := i + 1
		var p := _node_at(i) * k
		var now := lv == current
		var b := _button(str(lv), level_screen.bind(lv), "round_white", Color("c8283f") if now else INK, 26)
		_skin(b, Nine.make("round_white", 0, 0, 9))
		var locked := Nine.make("round_wood", 0, 0, 9)
		locked.tint = Color(0.86, 0.82, 0.82)
		b.add_theme_stylebox_override("disabled", locked)
		b.add_theme_color_override("font_disabled_color", DEEP)
		if now:
			_ring(b, HONEY, 7, 40)
		b.disabled = not game.is_open(lv)
		b.mouse_filter = Control.MOUSE_FILTER_PASS
		b.position = p - Vector2(33, 33)
		b.size = Vector2(66, 75)
		map.add_child(b)
		var bits: int = game.level_stars(lv)
		if bits:
			for j in 3:
				var st := _star(bits >> j & 1 == 1, 26)
				st.position = p + Vector2(-39 + j * 26, 36)
				map.add_child(st)
	scroll.set_deferred("scroll_vertical", int(maxf(0, _node_at(current - 1).y * k - (sw.y - 126) * 0.5)))

func _paint_tree(sw: Vector2) -> void:
	var v := VBoxContainer.new()
	v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	v.add_theme_constant_override("separation", 16)
	scroll.add_child(v)
	var cols := HBoxContainer.new()
	cols.alignment = BoxContainer.ALIGNMENT_CENTER
	cols.add_theme_constant_override("separation", int(minf(70, sw.x * 0.09)))
	v.add_child(cols)
	var picked: Array = []
	for col in Data.SKILLS:
		var c := VBoxContainer.new()
		c.add_theme_constant_override("separation", 18)
		c.add_child(_label(col[0], 22, CREAM))
		cols.add_child(c)
		for i in col[1].size():
			var q: Dictionary = col[1][i]
			if q.k == selected:
				picked = [col[1], i]
			var have: int = game.skill(q.k)
			var b := _button("", func():
				selected = q.k
				paint_menu(), "slot_on" if have else "slot", CREAM, 14)
			if q.k == selected:
				_ring(b, CREAM, 4, 20)
			b.custom_minimum_size = Vector2(76, 82)
			b.mouse_filter = Control.MOUSE_FILTER_PASS
			var pic := _picture(icon(q.i), Vector2(54, 54))
			pic.position = Vector2(11, 11)
			if not have and game.locked_reason(col[1], i) != "":
				pic.modulate.a = 0.35
			b.add_child(pic)
			var tag := PanelContainer.new()
			tag.add_theme_stylebox_override("panel", _outlined(CREAM, 9, 6, 2))
			tag.add_child(_label("%d/%d" % [have, q.m], 13))
			tag.get_child(0).autowrap_mode = TextServer.AUTOWRAP_OFF
			tag.position = Vector2(48, 62)
			tag.mouse_filter = Control.MOUSE_FILTER_IGNORE
			b.add_child(tag)
			c.add_child(b)
	var q: Dictionary = picked[0][picked[1]]
	var why: String = game.locked_reason(picked[0], picked[1])
	var full: bool = game.skill(q.k) >= q.m
	var det := _card()
	var holder := CenterContainer.new()
	holder.add_child(det.get_parent())
	det.get_parent().custom_minimum_size.x = minf(440, sw.x - 32)
	det.add_child(_label(q.n, 22))
	det.add_child(_label(q.d))
	var cost: int = game.price(q)
	var buy := _button("Tamamlandı" if full else (why if why != "" else "%d balık" % cost), func(): game.buy(q.k), "btn_red", Color.WHITE, 18)
	buy.disabled = full or why != "" or int(game.save.fish) < cost
	det.add_child(buy)
	v.add_child(holder)

# ---------- bölüm, güç seçimi, sonuç ----------
func level_screen(lv: int) -> void:
	game.pick_level = lv
	var l: Array = Data.LEVELS[lv - 1]
	var v := _veil("level")
	v.add_child(_label("%d. %s" % [lv, l[0]], 36, CREAM))
	var best := " En iyi süren %s." % fmt(game.save.bt[str(lv)]) if game.save.bt.has(str(lv)) else ""
	v.add_child(_label("%d dalga. Son dalgada: %s.%s" % [l[1], game.boss_names(lv), best], 16, CREAM))
	var card := _card()
	_goals(card, lv, game.level_stars(lv))
	card.add_child(_button("Oyna", func():
		game.sfx.mew()
		game.start(lv), "btn_red", Color.WHITE, 22))
	v.add_child(card.get_parent())
	v.add_child(_link("Haritaya dön", _close))

func pick_screen(note: String, cards: Array) -> void:
	var v := _veil("pick")
	v.add_child(_label("Bir güç seç", 36, CREAM))
	v.add_child(_label(note, 16, CREAM))
	for i in cards:
		var b := _button("", func(): game.choose(i), "btn_white", INK, 16)
		b.custom_minimum_size.y = 90
		var row := HBoxContainer.new()
		row.add_theme_constant_override("separation", 12)
		row.mouse_filter = Control.MOUSE_FILTER_IGNORE
		b.add_child(row)
		_full(row)
		row.offset_left = 16
		row.offset_right = -16
		row.offset_bottom = -9
		var pic := _picture(icon("p%d" % i), Vector2(52, 52))
		pic.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		row.add_child(pic)
		var text := VBoxContainer.new()
		text.alignment = BoxContainer.ALIGNMENT_CENTER
		text.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		text.mouse_filter = Control.MOUSE_FILTER_IGNORE
		text.add_child(_label(Data.POWERS[i][0], 20, INK, false))
		text.add_child(_label(Data.POWERS[i][1], 16, INK, false))
		row.add_child(text)
		v.add_child(b)

func end_screen(win: bool, fresh: int, bits: int) -> void:
	var v := _veil("end")
	var lv: int = game.level
	var next := win and lv < Data.LEVELS.size()
	v.add_child(_label("Yuva kurtuldu!" if win else "Yuva dağıldı", 36, CREAM))
	var note := "Balıklar sende kaldı. Yetenek alıp tekrar dene."
	if win:
		note = "%d yeni yıldız, %d balık ödül." % [fresh, fresh * 15] if fresh else "Bu turda yeni yıldız yok."
	v.add_child(_label(note, 16, CREAM))
	var card := _card()
	_goals(card, lv, bits)
	var stats := HBoxContainer.new()
	for q in [[fmt(game.t), "süre"], ["%d/%d" % [game.wave_i, game.waves], "dalga"], [str(game.fish_got), "balık"]]:
		var s := VBoxContainer.new()
		s.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		s.add_child(_label(q[0], 28))
		s.add_child(_label(q[1]))
		stats.add_child(s)
	card.add_child(stats)
	if next:
		card.add_child(_button("Sonraki bölüm", func():
			game.tab = "map"
			game.open_menu()
			level_screen(lv + 1)))
		card.add_child(_link("Tekrar oyna", func(): game.start(lv), "btn_white"))
	else:
		card.add_child(_button("Tekrar oyna", func(): game.start(lv)))
	v.add_child(card.get_parent())
	v.add_child(_link("Haritaya dön", func():
		game.tab = "map"
		game.open_menu()))

# ---------- HUD ----------
func _bar(color: Color, height: float) -> Array:
	var b := ProgressBar.new()
	b.show_percentage = false
	b.custom_minimum_size.y = height
	b.max_value = 1
	b.step = 0.001
	var bg := _outlined(INK, 13, 0, 3)
	var fill := _style(color, 13, 0)
	b.add_theme_stylebox_override("background", bg)
	b.add_theme_stylebox_override("fill", fill)
	b.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var l := _label("", 14, Color.WHITE)
	l.autowrap_mode = TextServer.AUTOWRAP_OFF
	l.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	b.add_child(l)
	_full(l)
	return [b, l]

func _build_hud() -> void:
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 8)
	v.mouse_filter = Control.MOUSE_FILTER_IGNORE
	hud.add_child(v)
	v.set_anchors_and_offsets_preset(Control.PRESET_TOP_WIDE, Control.PRESET_MODE_MINSIZE, 12)
	var row := HBoxContainer.new()
	row.add_theme_constant_override("separation", 8)
	row.mouse_filter = Control.MOUSE_FILTER_IGNORE
	v.add_child(row)
	for i in 3:
		var p := PanelContainer.new()
		p.add_theme_stylebox_override("panel", Nine.make("pill_white", 13, 5, 9, 0.24))
		p.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		p.mouse_filter = Control.MOUSE_FILTER_IGNORE
		var l := _label("")
		l.autowrap_mode = TextServer.AUTOWRAP_OFF
		p.add_child(l)
		row.add_child(p)
		pills.append(l)
	var space := Control.new()
	space.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	space.mouse_filter = Control.MOUSE_FILTER_IGNORE
	row.add_child(space)
	var mute := _button("Ses", func(): pass, "pill_white", INK, 15)
	mute.custom_minimum_size.y = 46
	mute.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	_skin(mute, Nine.make("pill_white", 12, 2, 8, 0.28))
	mute.pressed.connect(func():
		game.save.mute = not game.save.mute
		game.sfx.muted = game.save.mute
		mute.text = "Sessiz" if game.save.mute else "Ses"
		game.store())
	mute.text = "Sessiz" if game.save.mute else "Ses"
	row.add_child(mute)
	var pause := _button("II", func():
		if game.state == "play":
			game.set_state("pause"), "round_white", INK, 18)
	pause.custom_minimum_size = Vector2(44, 50)
	_skin(pause, Nine.make("round_white", 0, 0, 7))
	row.add_child(pause)
	var a := _bar(CORAL, 26)
	hp_bar = a[0]
	hp_text = a[1]
	v.add_child(hp_bar)
	var heart := _picture(Nine.texture("heart"), Vector2(38, 36))
	heart.position = Vector2(-7, -5)
	hp_bar.add_child(heart)
	var b := _bar(Color("a59a9c"), 22)
	boss_bar = b[0]
	boss_text = b[1]
	v.add_child(boss_bar)

	toast_box = PanelContainer.new()
	toast_box.add_theme_stylebox_override("panel", _outlined(INK, 14, 16, 3))
	toast_box.mouse_filter = Control.MOUSE_FILTER_IGNORE
	toast_label = _label("", 16, CREAM)
	toast_box.add_child(toast_label)
	root.add_child(toast_box)
	toast_box.visible = false

	faint_box = PanelContainer.new()
	faint_box.add_theme_stylebox_override("panel", Nine.make("btn_white", 16, 12, 22, 0.6))
	var f := VBoxContainer.new()
	faint_box.add_child(f)
	faint_text = _label("", 20)
	f.add_child(faint_text)
	faint_btn = _button("Reklam izle, hemen kalk", func():
		game.ad = 0
		game.wake(), "btn_red", Color.WHITE, 18)
	f.add_child(faint_btn)
	f.add_child(_label("Bu sürümde reklam yok, bölüm başına 1 hak", 13))
	root.add_child(faint_box)
	faint_box.visible = false

func toast(text: String, seconds := 2.6) -> void:
	toast_label.text = text
	toast_box.visible = true
	toast_t = seconds

func _place_bottom(c: Control, margin: float) -> void:
	var sw := screen()
	var w := minf(400, sw.x - 32)
	for l in c.find_children("*", "Label", true, false):
		l.custom_minimum_size.x = w - 32
		l.size = Vector2(w - 32, 0)
	c.size = Vector2(w, 0)
	c.position = Vector2((sw.x - w) / 2, sw.y - margin - c.size.y)
	# metin yüksekliği ilk karede henüz hesaplanmamış olur, o kareyi gösterme
	c.modulate.a = 1.0 if c.size.y < 250 else 0.0

func refresh(dt: float) -> void:
	if toast_t > 0:
		toast_t -= dt
		if toast_t <= 0:
			toast_box.visible = false
	if game.state == "menu":
		return
	pills[0].text = "Dalga %d/%d" % [game.wave_i, game.waves]
	pills[1].text = fmt(game.t)
	pills[2].text = "%d balık" % game.fish_got
	hp_bar.value = game.hp / game.max_hp
	hp_text.text = "Yuva %d/%d" % [ceili(game.hp), game.max_hp]
	boss_bar.visible = false
	for e in game.foes:
		if e.d.boss:
			boss_bar.visible = true
			boss_text.text = Data.BOSS_NAME[e.k]
			boss_bar.value = maxf(0, e.hp / e.mx)
			break
	var down: bool = game.state == "play" and game.down > 0
	faint_box.visible = down
	if down:
		faint_text.text = "Kedin bayıldı, %d sn sonra kalkıyor" % ceili(game.down)
		faint_btn.visible = game.ad == 1
		_place_bottom(faint_box, 24)
	if toast_box.visible:
		_place_bottom(toast_box, maxf(40, screen().y * 0.09) + (170 if down else 0))
	marks.queue_redraw()

# ---------- ekran üstü işaretler: joystick, can çubuğu, yavru oku ----------
func joystick(event: InputEvent) -> void:
	if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT:
		joy_on = event.pressed
		joy_from = event.position
		joy_knob = Vector2.ZERO
		game.input = Vector2.ZERO
	elif event is InputEventMouseMotion and joy_on:
		if not event.button_mask & MOUSE_BUTTON_MASK_LEFT:
			joy_on = false
			game.input = Vector2.ZERO
			return
		joy_knob = (event.position - joy_from).limit_length(44)
		game.input = Vector2.ZERO if joy_knob.length() < 6 else joy_knob / 44

func _draw_marks() -> void:
	if joy_on:
		marks.draw_arc(joy_from, 46, 0, TAU, 48, Color(CREAM, 0.67), 4, true)
		marks.draw_circle(joy_from + joy_knob, 20, CREAM)
	var cam: Camera3D = game.world.cam
	var sw := screen()
	if game.chp < game.cmax and game.down <= 0:
		var c: Vector3 = game.world.hero.position
		var p := cam.unproject_position(Vector3(c.x, Cats.Hero.SIZE * 2.4 + 0.45, c.z))
		marks.draw_rect(Rect2(p - Vector2(28, 4), Vector2(56, 9)), CREAM)
		marks.draw_rect(Rect2(p - Vector2(26, 2), Vector2(52, 5)), INK)
		marks.draw_rect(Rect2(p - Vector2(26, 2), Vector2(52 * maxf(0, game.chp / game.cmax), 5)), HONEY)
	if game.box.is_empty():
		return
	var at: Vector3 = Vector3.ZERO if game.box.held else game.box.node.position
	var s := cam.unproject_position(Vector3(at.x, 1, at.z))
	if s.x < 20 or s.x > sw.x - 20 or s.y < 110 or s.y > sw.y - 20:
		var p := Vector2(clampf(s.x, 40, sw.x - 40), clampf(s.y, 140, sw.y - 40))
		marks.draw_circle(p, 26, Color("ff9a2e"))
		var pts := PackedVector2Array([Vector2(-12, -4), Vector2(1, -4), Vector2(1, -11), Vector2(13, 0), Vector2(1, 11), Vector2(1, 4), Vector2(-12, 4)])
		var turn := Transform2D((s - sw / 2).angle(), p)
		marks.draw_colored_polygon(turn * pts, CREAM)
