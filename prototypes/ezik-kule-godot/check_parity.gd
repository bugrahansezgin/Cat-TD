# PROTOTYPE - NOT FOR PRODUCTION
# Zorluk karşılaştırması: aynı basit oyuncu her bölümü 20 kez oynar.
# godot --headless --path . --script res://check_parity.gd -- 3   (tek bölüm)
extends "res://check.gd"

func _run() -> void:
	game = load("res://main.gd").new()
	game.persist = false
	root.add_child(game)
	await process_frame
	game.set_process(false)
	game.sfx.muted = true
	var only := OS.get_cmdline_user_args()
	for l in ([int(only[0])] if only.size() else [1, 2, 3, 4, 7]):
		var wins := 0
		var stuck := 0
		var waves := 0
		var secs := 0.0
		for i in 20:
			game.start(l)
			_play(400)
			if game.state != "end":
				stuck += 1
				if stuck == 1:
					var c: Vector3 = game.world.hero.position
					print("  takıldı: kedi=%s dalga=%d kuyruk=%d kutu=%s" % [c, game.wave_i, game.queue.size(), game.box.get("held", "yok")])
					for e in game.foes:
						print("   ", e.k, " ", e.m.position, " can=", e.hp)
			elif game.hp > 0:
				wins += 1
			waves += game.wave_i
			secs += game.t
		await process_frame
		print("bölüm %d: kazanma=%d/20 takılma=%d ort.dalga=%.1f ort.süre=%.0f" % [l, wins, stuck, waves / 20.0, secs / 20])
	quit()
