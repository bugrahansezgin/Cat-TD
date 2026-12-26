# PROTOTYPE - NOT FOR PRODUCTION
# Fare/dokunma kontrolü: haritadan bölüme gir, sürükle, duraklat.
extends SceneTree

func _initialize() -> void:
	_run()

func _mouse(at: Vector2, down: bool) -> void:
	var e := InputEventMouseButton.new()
	e.button_index = MOUSE_BUTTON_LEFT
	e.pressed = down
	e.position = at
	root.push_input(e, true)

func _click(at: Vector2) -> void:
	_mouse(at, true)
	await process_frame
	_mouse(at, false)
	for i in 5:
		await process_frame

func _run() -> void:
	var game: Node3D = load("res://main.gd").new()
	game.persist = false
	root.add_child(game)
	for i in 10:
		await process_frame
	await _click(Vector2(257, 578))
	print("bölüm ekranı: ", game.ui.overlay_name)
	await _click(Vector2(210, 462))
	print("oyna: ", game.state)
	var from: Vector3 = game.world.hero.position
	_mouse(Vector2(210, 600), true)
	var m := InputEventMouseMotion.new()
	m.position = Vector2(260, 600)
	m.button_mask = MOUSE_BUTTON_MASK_LEFT
	root.push_input(m, true)
	await create_timer(0.7).timeout
	print("sürükleme: ", from, " -> ", game.world.hero.position)
	_mouse(Vector2(260, 600), false)
	print("bırakınca girdi: ", game.input)
	await _click(Vector2(388, 34))
	print("duraklat: ", game.state)
	await _click(Vector2(210, 390))
	print("devam: ", game.state)
	quit()
