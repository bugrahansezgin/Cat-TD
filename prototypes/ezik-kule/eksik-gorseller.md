<!-- PROTOTYPE - NOT FOR PRODUCTION -->
# Eksik arayüz görselleri

**Durum (26 Aralık 2026):** Sayfa 8, 9 ve 10 çizildi, kesildi ve oyuna yerleşti (`ui/gemini/`). Aşağıdaki liste kayıt için duruyor, o listede eksik kalmadı.

**27 Aralık 2026:** Üç yeni haritanın sekme simgesi eksik. Aşağıdaki Sayfa 11.

## Sayfa 11: harita simgeleri (3 simge)

Şimdilik odadaki bir eşyanın 3B resmi kullanılıyor. Çizim gelince `bolgeler.js` içindeki `RIK` listesine adı yazılır.

| # | Simge | Nerede | Şu an ne var |
|---|---|---|---|
| 1 | Banyo (küvet ve ördek) | Harita sekmesi | Ördeğin 3B resmi |
| 2 | Çalışma odası (masa lambası ve kitaplar) | Harita sekmesi | Kitapların 3B resmi |
| 3 | Garaj (takım çantası ve anahtar) | Harita sekmesi | Takım çantasının 3B resmi |

```text
Create one wide 2048x1024 icon sheet for a cozy cat mobile game. Match the attached sheets exactly: same dark brown outline (#5a2a22), same thickness, same soft cel shading, same warm cream, coral, teal and gold palette.
Layout: one row of 3 separate icons, evenly spaced, each centered in its own equal cell and filling about 75% of it, wide empty space between them, nothing touching or overlapping.
Background: flat solid magenta #FF00FF everywhere, no gradient, no shadow on the background, no glow, no frames around the icons, no text, no numbers. Do not use magenta or pink-purple inside the icons.
Each icon must stay readable at 30 pixels: simple bold shapes, few details.
Icons, left to right:
1. small cream bathtub with gold feet, white foam and a yellow rubber duck
2. teal desk lamp standing next to a stack of three books
3. red toolbox with a grey wrench leaning on it
```

Oyunda hâlâ kodla çizilen ya da başka bir şeyin görselini ödünç alan her şey burada.
Her sayfa için `stil ve düğmeler.jpeg` ve `7. Eksik güç ve yetenek simgeleri.jpeg` dosyalarını Gemini'ye ekle,
altındaki metni yapıştır. Çıkan resmi `cat game UI assets-gemini/` klasörüne koy; kesip oyuna ben yerleştiririm.

## Sayfa 8: önce bu (16 simge)

| # | Simge | Nerede | Şu an ne var |
|---|---|---|---|
| 1 | Kalkan | Sol alt etki kutusu | Kodla çizildi |
| 2 | Su damlası | Sol alt etki kutusu (ıslandın) | Kodla çizildi |
| 3 | Lazer kalemi | Sol alt etki kutusu | Kodla çizildi |
| 4 | Çift altın balık | "Altın balık" kartı | Para simgesi + x2 |
| 5 | Fitili yanan yumak | "Kısa fitil" kartı | Şimşek + artı |
| 6 | Kalpli mutlu kedi | "Av sevinci" kartı | Kalp + 5 |
| 7 | Çelik tırnak | Yetenek ağacı | "Çifte tırmalama" ile aynı |
| 8 | Taçlı yumak | Yetenek ağacı (Usta yumakçı) | "Ağır yumak" ile aynı |
| 9 | Meşe yuva | Yetenek ağacı | "Sıcak battaniye" ile aynı |
| 10 | Harita | Alt menü | İnce çizgi simge |
| 11 | Yetenek ağacı | Alt menü | İnce çizgi simge |
| 12 | Yavru kedi | Alt menü | İnce çizgi simge |
| 13 | Onay işareti | Alınan kart, biten yetenek | Kodla çizildi |
| 14 | Reklam (oynat) | "Reklam izle" düğmeleri | Simge yok |
| 15 | Gri kedi kafası | Haritada bulunduğun bölüm | Kodla çizildi |
| 16 | Küçük boş tabela | Etki kutusundaki "8 sn" | Düz krem kutu |

```text
Create one square 2048x2048 icon sheet for a cozy cat mobile game. Match the attached sheets exactly: same dark brown outline (#5a2a22), same thickness, same soft cel shading, same warm cream, coral, teal and gold palette.
Layout: a strict 4x4 grid, 16 separate icons, one centered in each equal cell, each filling about 75% of its cell, wide empty space between them, nothing touching or overlapping.
Background: flat solid magenta #FF00FF everywhere, no gradient, no shadow on the background, no glow, no frames around the icons, no text, no numbers. Do not use magenta or pink-purple inside the icons.
Each icon must stay readable at 26 pixels: simple bold shapes, few details.
Icons, left to right, top to bottom:
1. sturdy blue shield with a cream paw print and gold rim
2. single glossy blue water drop
3. small grey laser pointer pen with a bright red light dot at its tip
4. two shiny golden fish side by side
5. coral yarn ball with a short lit fuse and a small spark
6. happy closed-eyes cream kitten face with one red heart above it
7. cat paw with shiny steel metal claws
8. teal yarn ball wearing a small gold crown
9. round cat nest carved from solid oak wood with a cream cushion
10. folded paper map with a dotted path and a red paw mark
11. small tree whose three branches end in gold stars
12. smiling orange kitten head, front view
13. thick green check mark with dark brown outline
14. wooden film clapper with a cream play triangle in the middle
15. grey tabby cat head with dark stripes and golden eyes, front view
16. small empty cream wooden name plate, wide rectangle, rounded corners, dark brown outline
```

## Sayfa 10: efsanevi kart (5 parça)

Şimdilik altın kart mora boyandı (`card_legend.png`), dört gücün simgesi de başka güçlerden ödünç.

```text
Create one square 2048x2048 sheet for a cozy cat mobile game. Match the attached sheets exactly: same dark brown outline (#5a2a22), same thickness, same soft cel shading.
Background: flat solid green #00FF00 everywhere, no gradient, no shadow on the background, no glow, no text, no numbers. Do not use bright green inside the drawings.
Top half: one empty wide rectangular card panel, centered, about 1600x700 pixels, plain flat royal purple inside (#8a5cb8) with nothing drawn on it, gold frame, four ornate gold corner brackets with a tiny paw print rivet. The middle of every side must be plain and straight so it can be stretched.
Bottom half: four separate icons in one row, equal spacing, each about 380 pixels, nothing touching. Each must stay readable at 60 pixels.
1. golden lion paw with big claws and a small spark burst
2. five yarn balls (coral, teal, gold) swirling in a small whirlwind
3. roaring orange tiger head with black stripes, front view
4. cozy round cat nest made of shiny gold with a cream cushion
```

## Sayfa 9: olsa güzel olur (9 simge)

Bölge sekmelerinde ve bölüm penceresindeki hava/zemin uyarılarında şu an yalnız yazı var.

| # | Simge | Nerede |
|---|---|---|
| 1-3 | Koltuk, ocak, çiçek | Salon, Mutfak, Bahçe sekmeleri |
| 4-9 | Ay, yağmur bulutu, rüzgâr, yağ lekesi, kızgın ocak gözü, çamur | Bölüm penceresindeki uyarılar |

```text
Create one square 2048x2048 icon sheet for a cozy cat mobile game. Match the attached sheets exactly: same dark brown outline (#5a2a22), same thickness, same soft cel shading, same warm cream, coral, teal and gold palette.
Layout: a strict 3x3 grid, 9 separate icons, one centered in each equal cell, each filling about 70% of its cell, wide empty space between them, nothing touching or overlapping.
Background: flat solid magenta #FF00FF everywhere, no gradient, no shadow on the background, no glow, no frames around the icons, no text. Do not use magenta or pink-purple inside the icons.
Each icon must stay readable at 26 pixels: simple bold shapes, few details.
Icons, left to right, top to bottom:
1. teal sofa with one coral cushion
2. red kitchen stove with a small pot on top
3. white and yellow daisy with two green leaves
4. cream crescent moon with two small gold stars
5. grey-blue rain cloud with three drops
6. three curling wind lines in pale teal with one small leaf
7. shiny golden cooking oil puddle
8. round stove burner glowing red-hot
9. brown mud puddle with two small splashes
```
