# PROTOTYPE - NOT FOR PRODUCTION
# Kendi kendine oynayan kontrol: ekran görüntüleri alır ve bölümleri hızlı oynatır.
# godot --path . --script res://check.gd
extends SceneTree

var game: Node3D

func _initialize() -> void:
	_run()

func _shot(id: String) -> void:
	for i in 4:
		await process_frame
		game.ui.refresh(0)
	await RenderingServer.frame_post_draw
	root.get_texture().get_image().save_png("res://screens/%s.png" % id)

# basit oyuncu: yavruyu topla, yoksa en yakın düşmana git
func _bot() -> void:
	var c: Vector3 = game.world.hero.position
	var goal := Vector3(0, 0, 4)
	if not game.box.is_empty():
		goal = Vector3.ZERO if game.box.held else game.box.node.position
	elif game.foes.size():
		goal = game.foes[0].m.position
	game.input = Vector2(goal.x - c.x, goal.z - c.z).limit_length(1)

func _play(seconds: float) -> void:
	var left := seconds
	while left > 0 and game.state != "end":
		if game.state == "pick":
			game.lock_until = 0
			game.choose(game.cards[0])
		_bot()
		game.step(0.033)
		game.animate(0.033)
		left -= 0.033

func _run() -> void:
	game = load("res://main.gd").new()
	game.persist = false
	root.add_child(game)
	await process_frame
	game.set_process(false)
	await _shot("1-harita")
	game.ui.level_screen(1)
	await _shot("2-bolum")
	game.tab = "tree"
	game.open_menu()
	await _shot("3-yetenekler")
	seed(1)
	game.start(1)
	for i in 150:
		game.step(0.033)
		game.animate(0.033)
	game.ui.refresh(0)
	await _shot("4-oyun")
	while game.state == "play":
		_play(0.1)
	await _shot("5-guc-secimi")
	for l in range(1, 11):
		game.start(l)
		_play(400)
		print("bölüm %d: durum=%s dalga=%d/%d yuva=%d süre=%d" % [l, game.state, game.wave_i, game.waves, game.hp, game.t])
	await _shot("6-sonuc")
	game.start(7)
	game.hp = 9999
	game.max_hp = 9999
	game.wave_i = game.waves - 1
	game.queue.clear()
	game._wave()
	game.multi = 3
	game.milk = 1
	for k in Data.KIT.slice(0, 4):
		game._add_floor(k)
	_play(14)
	game.ui.refresh(0)
	await _shot("7-boss")
	print("BITTI")
	quit()
