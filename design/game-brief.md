# Game Brief: Ezik Kule

## In your words
> oyunun kapsamlı bir planını yapalım mı? Kaç seviye olmalı, her dalga kaç tane olacak belirli bir sayı mı olmalı yoksa farklı sayıda dalga olmalı mı. Boss fight her seviyede olmalı mı, yoksa her seviye sonunda 1 tane çok zorlu olmayan boss fight olmalı ama atıyorum her 5 seviyede bir 1 dalga boss fight mı olmalı. Skiller ne olmalı, seviye içerisindeki upgradeler ne olmalı artırmalıyız (magnet gibi şeyler de gelmeli bence) skill tree seviye içindeki upgradeleri etkilemeli mi? Ben oyun bilmiyorum özellikle bu tür oyunları, bana yol gösterir misin diğer steam oyunlarında nasıl yapılmış bunlar. Benim amacım toplamda 2-2,5 saat sürecek uzunlukta bir oyun ama arada günlük görevlerin olduğu bir yapı da kurmalı mıyız. coin sistemi mi olmalı özellikle mobil için düşünürsek tabi şimdilik steam diyoruz öncelik ama bunu da düşünmek lazım. Ana kedi karakterin üzerindeki kıyafetler değişmeli mi silahı değişmeli mi, sadece pati mi olmalı. Yavru kedilerin etkileri ne olmalı onlar da yükseltilebilmeli mesela. Yavru kediler dışında şeyler de olmalı mı bize fayda sağlayacak

**Pitch:** Savaşçı bir kedi ol, sokakta kalan yavruları yuvaya taşı, onların büyüttüğü eğri kedi ağacıyla evi salatalıklardan ve robot süpürgelerden koru.

**Genre:** roguelite tower defense / hayatta kalma

**Controls:** Sürükle (veya WASD / ok tuşları) ile koş; pati kendiliğinden vurur.

**Question:** İlk bölge (5 seviye, 1 büyük boss), 3-5 kişiye "bir seviye daha" dedirtiyor mu? *(provisional)*

**Hooks:** Kurtarılan her yavru yuvaya yeni bir kule katı olur.

## Look and references
- Look: sevimli, oyuncak gibi 3D figürler; sıcak ev renkleri; imza detay, gri tekir kedinin kot tulumu ve kırmızı atkısı.
- References: Kingdom Rush (seviye haritası, yıldızlar, yetenek ağacı), Brotato (dalga arası seçim), Thronefall (az ama elle yapılmış seviye).
- View: 2.5D · Camera: yukarıdan açılı.

## First minute
Oyuncu sürükler, kedi koşar; pati yaklaşan salatalığa kendiliğinden vurur. Kutuda bir yavru belirir, oyuncu onu yuvaya götürür, ağaç bir kat büyür ve yavru yumak atmaya başlar. Dalga biter, 3 karttan biri seçilir. *(inferred (strong))*

## Challenge
İlk zorluk 1. seviyenin son dalgasında gelir. Yuva dağılırsa seviye baştan oynanır, toplanan balıklar kalır. Sonraki bölgeler yeni düşman, yeni boss ve yeni eşya getirir.

## Core loop
- Dalgayı savun ve yavru kurtar → balık topla → 3 karttan birini seç.
- Seviyeyi bitir → yıldız ve balık kazan → yetenek ağacını ve yavruları yükselt → sıradaki seviye.

## Goal & fail state
- Hedef: 30 seviyeyi bitirmek (toplam 2-2,5 saat); isteyen için seviye başına 3 yıldız.
- Kayıp: yuvanın dayanıklılığı sıfırlanır. Kedinin bayılması turu bitirmez.

## Features
- [x] Tek parmakla hareket ve otomatik pati
- [x] Dalgalar, yavru kurtarma ve kule katları
- [x] Seviye haritası, 3 yıldız, dalga arası kartlar (9 kart), yetenek ağacı (10 seviyelik prototip)
- [x] Balık dalga içinde değerli: balık çubuğu dolunca ekstra kart; mıknatıs kartı
- [x] Her 5. seviyede aşamalı büyük boss; diğer seviyelerde güçlü düşman veya kalabalık son dalga
- [x] 5 seviyelik ilk bölge: 4-7 değişken dalga, seviye başına yaklaşık 4 dakika
- [x] Yaklaşık 20 kart, yerden düşen geçici güçler ve 3 seviyeli yavru yükseltmeleri

## Your systems
- Seviye ve dalga yapısı · in the slice
- Boss fight · in the slice
- Seviye içi yükseltmeler (mıknatıs dahil) · in the slice
- Yetenek ağacı · in the slice
- Yavru etkileri ve yükseltmeleri · in the slice
- Balık (tek para birimi) · in the slice
- Kedi kıyafetleri (yalnız görsel) · later
- Bölgeye özel yardımcı eşyalar · later
- Günlük görevler · later
- Mobil gelir modeli · later

## Content plan
| Bölge | Seviyeler | Büyük boss | Yeni yaratıklar |
|---|---|---|---|
| Salon | 1-5 | Robot süpürge (5) | temel dörtlü |
| Salon | 6-10 | Saç kurutma makinesi (10) | balon |
| Mutfak | 11-15 | Blender (15) | domates |
| Mutfak | 16-20 | Tost makinesi (20) | tencere |
| Bahçe | 21-25 | Fıskiye (25) | arı, salyangoz |
| Bahçe | 26-30 | Çim biçme makinesi (30) | köstebek |

2026-12-26 kararı: 25 seviye ve 5 bölge yerine 30 seviye ve 3 bölge. Harita her 10 seviyede, yaratıkların rengi ve başlığı her 5 seviyede değişir.

- **Bölge başına:** 1-2 yeni düşman, 1 büyük boss, 1-2 özel eşya (devrilen saksı, açılan musluk). Çizim yükü ağır gelirse ilk sürüm 3 bölge.
- **Dalgalar:** ilk seviyeler 4, sonrakiler 5-7. Büyük boss seviyesi: birkaç kısa dalga ve boss.
- **Yetenek ağacı:** kartları daha çok seçenek açarak etkiler: yeni kartlar, 1 kez yenileme, 3 yerine 4 kart.
- **Geçici güçler:** süt (yuvayı iyileştirir), lazer (düşmanları oyalar), yumak yağmuru.
- **Yavrular:** her birinin ayrı rolü, balıkla 3 seviye, 3. seviyede özel yetenek. Fındık: balık toplayan. Tarçın: alan hasarı.
- **Görünüm:** silah pati kalır; her büyük boss'tan sonra yeni zırh parçası veya kıyafet.
- **İlerleme ödülleri:** balık ve yıldız; ikinci para birimi yok. Başarımlar ve sonradan sonsuz mod.

## Avoid
- Steam sürümünde reklam (prototipteki "Reklam izle, hemen kalk" düğmesi çıkar).

## Out of scope
- Günlük görevler (Steam sürümünde).
- İkinci bir evcil hayvan sistemi ve silah değiştirme.
- Mobil sürüm ve gelir modeli (şimdilik; öncelik Steam).

## Build order
1. Balığı dalga içinde değerli yap, mıknatıs kartını ekle.
2. Büyük boss'u aşamalı yap ve salon bölgesinin 5 seviyesini yeni dalga sayılarıyla kur.
3. Kartları, geçici güçleri ve yavru yükseltmelerini ekle.
4. 3-5 kişiye oynat; eğlenceliyse diğer bölgeleri üret.

---
**Kill condition:** İlk bölge iki denge turundan sonra hâlâ tekrar oynama isteği vermiyorsa diğer bölgeler üretilmez. *(provisional)*

**Who it's for / what they feel:** Kedi seven, kısa ve rahat bir oyun arayan oyuncu; sevimli ama mücadeleli bir savunma. *(guessed)*

**Games you love / don't:** Henüz belirtilmedi.
