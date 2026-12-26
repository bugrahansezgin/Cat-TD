# Cat TD

Savaşçı bir kedi ol, sokakta kalan yavruları yuvaya taşı ve onların büyüttüğü eğri
kedi ağacıyla evi salatalıklardan ve robot süpürgelerden koru.

**Oyna:** https://www.bugrahansezgin.com/Cat-TD/

Telefonda bu adresi açıp "Ana ekrana ekle" ile uygulama gibi kurabilirsin.

## Proje yapısı

| Yol | İçerik |
| --- | --- |
| `prototypes/ezik-kule/` | Oyun (Three.js, tarayıcıda çalışır) |
| `prototypes/ezik-kule-godot/` | Godot 4 taşıma denemesi |
| `design/game-brief.md` | Oyun tasarımı |
| `production/` | Oynatma rehberi ve test kayıtları |

Klasör adlarında eski çalışma adı `ezik-kule` kullanılıyor.

## Yayın

`main` dalına her gönderimde GitHub Actions oyunu GitHub Pages'e yayınlar.
Yayın paketini elle hazırlamak için:

```
node prototypes/ezik-kule/yayin-hazirla.js
```

## Altyapı

Proje, [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)
şablonu üzerine kuruldu (MIT lisansı, bkz. `LICENSE`).
