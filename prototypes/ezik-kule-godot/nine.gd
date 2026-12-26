# PROTOTYPE - NOT FOR PRODUCTION
# Cozy UI Pack görsellerini 9 parçaya bölerek çizer: köşeler küçülür ama bozulmaz, yalnız orta uzar.
class_name Nine
extends StyleBox

# kaynak görselde sol, üst, sağ, alt kesim (piksel); listede yoksa görsel bütün olarak gerilir
const CUT := {
	"btn_red": [76, 24, 56, 34], "btn_white": [76, 24, 56, 34], "btn_wood": [76, 24, 56, 34],
	"pill_white": [104, 70, 94, 80], "grey": [110, 60, 100, 64], "plank": [300, 36, 300, 40],
}
static var _tex := {}

var id := ""
var k := 0.5
var dy := 0.0
var tint := Color.WHITE

static func texture(name: String) -> Texture2D:
	if not _tex.has(name):
		var img: Image = load("res://assets/ui/%s.png" % name).get_image()
		img.generate_mipmaps()
		_tex[name] = ImageTexture.create_from_image(img)
	return _tex[name]

static func make(name: String, x := 0.0, top := 0.0, bottom := 0.0, size := 0.5) -> Nine:
	var s := Nine.new()
	s.id = name
	s.k = size
	s.content_margin_left = x
	s.content_margin_right = x
	s.content_margin_top = top
	s.content_margin_bottom = bottom
	return s

# basılı hali: aşağı iner ve biraz koyulaşır
func pressed() -> Nine:
	var s := Nine.make(id, content_margin_left, content_margin_top + 3, maxf(0, content_margin_bottom - 3), k)
	s.dy = 3
	s.tint = Color(0.93, 0.93, 0.93)
	return s

func _draw(item: RID, rect: Rect2) -> void:
	var t := Nine.texture(id)
	var src := t.get_size()
	var c: Array = CUT.get(id, [0, 0, 0, 0])
	var q := k
	if c[0] > 0:
		q = minf(k, minf(rect.size.x / (c[0] + c[2]), rect.size.y / (c[1] + c[3])))
	var o := rect.position + Vector2(0, dy)
	var u := [0.0, float(c[0]), src.x - c[2], src.x]
	var v := [0.0, float(c[1]), src.y - c[3], src.y]
	var x := [0.0, c[0] * q, rect.size.x - c[2] * q, rect.size.x]
	var y := [0.0, c[1] * q, rect.size.y - c[3] * q, rect.size.y]
	for i in 3:
		for j in 3:
			var to := Rect2(o.x + x[i], o.y + y[j], x[i + 1] - x[i], y[j + 1] - y[j])
			var from := Rect2(u[i], v[j], u[i + 1] - u[i], v[j + 1] - v[j])
			if to.size.x > 0.01 and to.size.y > 0.01:
				RenderingServer.canvas_item_add_texture_rect_region(item, to, t.get_rid(), from, tint)
