# PROTOTYPE - NOT FOR PRODUCTION
# Denge ayarları ve içerik tabloları. Oyunun zorluğu buradan değişir.
class_name Data

const NEST := 100.0
const CAT_HP := 60.0
const FAINT := 6.0
const CAT_SPEED := 6.2
const CAT_DMG := 10.0
const CAT_RANGE := 2.1
const CAT_RATE := 0.45
const TOWER_DMG := 7.0
const TOWER_RATE := 1.15
const TOWER_RANGE := 8.5
const SPAWN_R := 13.5

static func foe_hp(level: int, wave: int) -> float:
	return (1.0 + (level - 1) * 0.25) * (1.0 + (wave - 1) * 0.2)

static func dmg_mul(level: int) -> float:
	return 1.0 + (level - 1) * 0.08

static func wave_count(level: int, wave: int) -> int:
	return roundi(5 + wave * 2 + level * 1.4)

static func boss_hp(level: int) -> float:
	return 0.75 + level * 0.27

const FOE := {
	"cuc": {"hp": 15.0, "sp": 2.0, "dmg": 7.0, "r": 0.55, "fish": 1, "boss": false},
	"spray": {"hp": 24.0, "sp": 1.5, "dmg": 4.0, "r": 0.6, "fish": 2, "boss": false},
	"clip": {"hp": 52.0, "sp": 1.15, "dmg": 8.0, "r": 0.8, "fish": 3, "boss": false},
	"boss": {"hp": 430.0, "sp": 1.5, "dmg": 14.0, "r": 1.5, "fish": 25, "boss": true},
	"bcuc": {"hp": 380.0, "sp": 1.0, "dmg": 22.0, "r": 1.4, "fish": 25, "boss": true},
	"bag": {"hp": 460.0, "sp": 0.8, "dmg": 18.0, "r": 1.4, "fish": 25, "boss": true},
}

const KIT := [
	{"n": "Portakal", "c": 0xf08a35, "b": 0xfff0d8, "rate": 0.6, "dmg": 0.6, "slow": false, "heal": 0.0, "t": "çok hızlı yumak atıyor"},
	{"n": "Pamuk", "c": 0xfdf8ee, "b": 0xffffff, "rate": 1.2, "dmg": 0.8, "slow": true, "heal": 0.0, "t": "vurduğunu yavaşlatıyor"},
	{"n": "Kömür", "c": 0x3a3440, "b": 0x6a6070, "rate": 1.7, "dmg": 2.6, "slow": false, "heal": 0.0, "t": "ağır yumak atıyor"},
	{"n": "Benek", "c": 0xd9a066, "b": 0xfff0d8, "rate": 1.2, "dmg": 0.8, "slow": false, "heal": 0.7, "t": "yuvayı iyileştiriyor"},
	{"n": "Fındık", "c": 0x8a5a3c, "b": 0xf0d5b0, "rate": 0.8, "dmg": 0.9, "slow": false, "heal": 0.0, "t": "hızlı yumak atıyor"},
	{"n": "Tarçın", "c": 0xc9653a, "b": 0xfff0d8, "rate": 1.1, "dmg": 1.4, "slow": false, "heal": 0.0, "t": "güçlü yumak atıyor"},
]

# ad, dalga sayısı, boss, üçüncü yıldız koşulu, süre hedefi (sn)
const LEVELS := [
	["Kapı önü", 4, ["bcuc"], "nest", 52], ["Halı kenarı", 5, ["boss"], "kit", 76],
	["Koltuk altı", 5, ["bag"], "cat", 92], ["Sehpa", 6, ["bcuc"], "nest", 116],
	["Saksı arkası", 6, ["boss"], "kit", 118], ["Kitaplık", 6, ["bag"], "cat", 125],
	["Perde dibi", 6, ["bcuc", "boss"], "nest", 130], ["TV ünitesi", 6, ["boss"], "kit", 125],
	["Cam önü", 6, ["bag", "bcuc"], "cat", 138], ["Gece baskını", 7, ["boss", "bag"], "nest", 150],
]
const BOSS_NAME := {"bcuc": "Dev salatalık", "boss": "Robot süpürge", "bag": "Veteriner çantası"}
const GOAL := {"nest": "Yuva yarının altına hiç düşmesin", "kit": "Bütün yavruları kurtar", "cat": "Kedin hiç bayılmasın"}

const POWERS := [
	["Keskin pati", "Pati hasarı %40 artar"], ["Uzun kol", "Pati %25 daha uzağa yetişir"],
	["Kedi otu", "%18 daha hızlı koşarsın"], ["Çift yumak", "Kule her atışta 1 yumak fazla atar"],
	["Telaşlı kule", "Kule %25 daha sık atar"], ["Seken yumak", "Yumak bir düşmana daha seker"],
	["Dökülen süt", "Yuva çevresinde düşmanlar yavaşlar"], ["Sıcak battaniye", "Yuva +20 dayanıklılık alır, 40 iyileşir"],
	["Kalın kürk", "Kedi +30 can alır ve iyileşir"],
]

# yetenek: k anahtar, n ad, d açıklama, m en yüksek seviye, c fiyat, s gereken yıldız, i ikon
const SKILLS := [
	["Pati", [
		{"k": "claw", "n": "Keskin tırnak", "d": "Her seviye pati hasarını %15 artırır", "m": 3, "c": 50, "s": 0, "i": "p0"},
		{"k": "fur", "n": "Sağlam post", "d": "Her seviye kediye 20 can ekler", "m": 3, "c": 70, "s": 0, "i": "p8"},
		{"k": "spin", "n": "Fırıl pati", "d": "Her 4. vuruş geniş alana 2,5 kat hasar verir", "m": 1, "c": 260, "s": 8, "i": "spin"},
		{"k": "nine", "n": "Dokuz can", "d": "Bölümde ilk bayılışta anında ayağa kalkarsın", "m": 1, "c": 420, "s": 16, "i": "nine"},
	]],
	["Kule", [
		{"k": "yarn", "n": "Sıkı yumak", "d": "Her seviye kule hasarını %15 artırır", "m": 3, "c": 50, "s": 0, "i": "p3"},
		{"k": "fast", "n": "Çabuk pençe", "d": "Her seviye kuleyi %10 hızlandırır", "m": 3, "c": 70, "s": 0, "i": "p4"},
		{"k": "pal", "n": "Hazır yavru", "d": "Bölüme bir kat fazla kuleyle başlarsın", "m": 1, "c": 260, "s": 8, "i": "face"},
		{"k": "big", "n": "Dev yumak", "d": "Her 5. yumak 4 kat hasar verir", "m": 1, "c": 420, "s": 16, "i": "bigyarn"},
	]],
	["Yuva", [
		{"k": "nest", "n": "Kalın sepet", "d": "Her seviye yuvaya 15 dayanıklılık ekler", "m": 3, "c": 50, "s": 0, "i": "p7"},
		{"k": "purr", "n": "Mırıltı", "d": "Her seviye yuva saniyede 0,3 iyileşir", "m": 3, "c": 70, "s": 0, "i": "purr"},
		{"k": "nose", "n": "Balık burnu", "d": "%25 daha fazla balık kazanırsın", "m": 1, "c": 260, "s": 8, "i": "nose"},
		{"k": "hiss", "n": "Büyük tıslama", "d": "Yuva %30 altına inince herkes geri savrulur", "m": 1, "c": 420, "s": 16, "i": "hiss"},
	]],
]
