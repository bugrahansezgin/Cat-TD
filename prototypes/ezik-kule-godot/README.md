# Ezik Kule, Godot sürümü

PROTOTYPE - NOT FOR PRODUCTION

- **Hipotez:** `prototypes/ezik-kule` içindeki Three.js oyunu, his ve zorluk değişmeden Godot 4'e taşınabilir.
- **Çalıştırma:** Godot 4.8 ile bu klasördeki `project.godot` dosyasını aç, F5'e bas.
- **Kontroller:** Sürükle (veya WASD / ok tuşları), Esc ya da P duraklatır, 1-3 güç seçer.
- **Durum:** in-progress

## Dosyalar

- `data.gd`: denge ayarları, bölümler, güçler, yetenekler
- `main.gd`: oyun kuralları, kayıt, kamera
- `world.gd`, `models.gd`, `cats.gd`: sahne, modeller, kedi animasyonları
- `ui.gd`, `sfx.gd`: arayüz ve sesler
- `nine.gd`, `assets/ui/`: arayüz görselleri (Cozy UI Pack DEMO, dobo_ui) ve onları 9 parçalı çizen stil
- `check.gd`: kendi kendine oynar, `screens/` içine görüntü alır
- `check_parity.gd`: basit bir oyuncuyla kazanma oranını ölçer
- `check_input.gd`: tıklama ve sürüklemeyi dener
- `assets/*.json`: Three.js sürümünden alınan paketlenmiş kedi modelleri

## Bulgular

Aynı basit test oyuncusu, bölüm başına 20 oyun (yetenek alınmadan), kazanma sayısı:

| Bölüm | Three.js | Godot |
|---|---|---|
| 1 | 20 | 19 |
| 2 | 7 | 6 |
| 3 | 1 | 0 |
| 4 | 0 | 0 |
| 7 | 0 | 0 |

- Compatibility çizicisi sahneyi fazla parlak gösterdi, proje Mobile çizicisini kullanıyor. Web çıktısı Compatibility kullanır, orada ışık ayrıca ayarlanmalı.
- Tarayıcıdaki kayıt buraya taşınmaz.
