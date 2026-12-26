# PROTOTYPE - NOT FOR PRODUCTION
# Ses dosyası yok: bütün efektler çalışırken üretilir.
class_name Sfx
extends Node

const RATE := 22050
var muted := false
var _cache := {}
var _players: Array[AudioStreamPlayer] = []
var _next := 0
var _last_hit := 0

func _ready() -> void:
	for i in 10:
		var p := AudioStreamPlayer.new()
		add_child(p)
		_players.append(p)

func tone(f0: float, f1: float, d: float, type := "sine", vol := 0.12) -> void:
	if muted:
		return
	var key := "%d_%d_%s_%d" % [f0, f1, type, d * 1000]
	if not _cache.has(key):
		var data := PackedByteArray()
		data.resize(int(d * RATE) * 2)
		var phase := 0.0
		for i in int(d * RATE):
			var t := i / float(RATE) / d
			phase = fmod(phase + f0 * pow(f1 / f0, t) / RATE, 1.0)
			var s := sin(phase * TAU)
			match type:
				"square":
					s = 1.0 if phase < 0.5 else -1.0
				"sawtooth":
					s = 2.0 * phase - 1.0
				"triangle":
					s = 4.0 * absf(phase - 0.5) - 1.0
			data.encode_s16(i * 2, int(s * vol * pow(0.001 / vol, t) * 32000))
		var w := AudioStreamWAV.new()
		w.format = AudioStreamWAV.FORMAT_16_BITS
		w.mix_rate = RATE
		w.data = data
		_cache[key] = w
	_players[_next].stream = _cache[key]
	_players[_next].play()
	_next = (_next + 1) % _players.size()

func _later(sec: float, f: Callable) -> void:
	get_tree().create_timer(sec).timeout.connect(f)

func hit() -> void:
	var n := Time.get_ticks_msec()
	if n - _last_hit > 50:
		_last_hit = n
		tone(320, 140, 0.08, "square", 0.04)

func pop() -> void:
	tone(500, 900, 0.09, "triangle", 0.08)

func fish() -> void:
	tone(900, 1400, 0.07, "sine", 0.05)

func mew() -> void:
	tone(650, 980, 0.12, "triangle", 0.12)
	_later(0.11, tone.bind(980, 560, 0.22, "triangle", 0.12))

func hurt() -> void:
	tone(180, 70, 0.25, "sawtooth", 0.1)

func win() -> void:
	var notes := [523, 659, 784, 1046]
	for i in 4:
		_later(i * 0.12 + 0.01, tone.bind(notes[i], notes[i], 0.2, "triangle", 0.12))

func wet() -> void:
	tone(1200, 300, 0.2, "sine", 0.07)
