# OpenTrack ayar rehberi: kendi değerlerini bul

[← README](../README.md) · [English](tuning-guide.en.md)

Buradaki profiller bir başlangıç noktasıdır. LED'lerinin parlaklığı, kameraya uzaklığın, odanın ışığı ve başının hareket alışkanlığı farklı olduğu için en iyi değerler sende biraz değişir. Bu rehber onları sırayla bulman içindir.

**Üç kural**

1. **Sırayı bozma.** Önce görüntü, sonra model, sonra filtre, en son eğri. Kötü görüntüyü filtreyle düzeltmeye çalışırsan gecikme eklersin.
2. **Her seferinde tek ayar değiştir**, dene, sonra devam et.
3. Başlamadan profilin bir kopyasını kaydet. Beğendiğin her hâli ayrı adla sakla.

## Bütün seçenekler

**Kendi ayarım**, benim kullandığım `user.ini` dosyasıdır. Repodaki adı: [`pointtracker-320x240-150fps.ini`](../opentrack-profiles/pointtracker-320x240-150fps.ini). **Alternatif**, [`pointtracker-640x480-75fps.ini`](../opentrack-profiles/pointtracker-640x480-75fps.ini) dosyasıdır.

| Ayar | Seçilebilen aralık | OpenTrack varsayılanı | **Kendi ayarım** | Alternatif | Artırınca ne olur |
| :-- | :-: | :-: | :-: | :-: | :-- |
| Çözünürlük | 320×240 / 640×480 | 640×480 | **320×240** | 640×480 | Açı hassaslaşır, titreme azalır; en yüksek FPS düşer |
| FPS | 320×240'ta 187'ye, 640×480'de 75'e kadar | 30 | **150** | 75 | Kare gecikmesi azalır, görüntü kararır |
| Diagonal FOV | Lense göre 56° / 76° | 56° | **56°** | 56° | Lensle aynı olmalı, zevke göre değişmez |
| Exposure | 0–255 | 255 | **120** | 70 | LED'ler ve arka plan parlar |
| Gain | 0–63 | 30 | **0** | 0 | Parlaklıkla birlikte gürültü de artar |
| Automatic threshold | Açık / kapalı | Açık | **Kapalı** | Kapalı | — |
| Threshold | 0–255 | 128 | **120** | 120 | Yalnız parlak pikseller sayılır, nokta küçülür |
| Min size | px | 2,5 | **2** | 3 | Küçük parazitler elenir, uzaktaki LED de kaybolabilir |
| Max size | px | 50 | **50** | 20 | Daha büyük ışıklar nokta sayılır |
| Clip Top-Mid Y / Z | mm | 40 / 30 | **43 / 27** | 43 / 27 | Baskının ölçüsü, zevke göre değişmez |
| Clip Mid-Bottom Y / Z | mm | 70 / 80 | **62 / 74** | 62 / 74 | Baskının ölçüsü, zevke göre değişmez |
| Model position X / Y / Z | mm | 0 / 0 / 0 | **107 / −88 / 32** | 106 / −81 / 57 | Kişiye özel, Calibrate bulur |
| Rotation Smoothing | 0,05–2,5° | 1,5° | **0,90°** | 0,40° | Titreme azalır, gecikme artar |
| Rotation Deadzone | 0–0,2° | 0,03° | **0,01°** | 0,03° | Merkez sakinleşir, küçük hareketler kaybolur |
| Position Smoothing | 0,05–1,5 mm | 1,0 mm | **0,50 mm** | 0,70 mm | Titreme azalır, gecikme artar |
| Position Deadzone | 0–1 mm | 0,1 mm | **0,05 mm** | 0,05 mm | Merkez sakinleşir, küçük hareketler kaybolur |
| Yaw azami giriş → çıkış | 10–180° | 180 → 180° | **90 → 180° (2×)** | 180 → 180° (1×) | Giriş küçüldükçe oyun daha hızlı döner |
| Pitch azami giriş → çıkış | 10–180° | 90 → 90° | **45 → 90° (2×)** | 90 → 90° (1×) | Giriş küçüldükçe oyun daha hızlı döner |
| Roll azami giriş → çıkış | 10–180° | 180 → 180° | **180 → 180° (1×)** | 180 → 180° (1×) | — |
| X / Y / Z azami giriş → çıkış | 10–600 cm | 30 → 75 cm | **30 → 75 cm (2,5×)** | 30 → 75 cm (2,5×) | — |
| Center tuşu | Herhangi bir tuş | — | **Home** | Home | — |

Varsayılanlar ve aralıklar OpenTrack'in kaynak kodundan alınmıştır; sürümüne göre küçük farklar olabilir.

> `Dynamic pose` **kapalı** kalsın, OpenTrack bunu yalnız Cap modeli için önerir.

## 1. Kamera modunu seç

| Mod | Kare süresi | Kime uygun |
| :-- | :-: | :-- |
| **320×240 @ 150** (kendi ayarım) | 6,7 ms | Hızlı baş hareketi; merkez için daha çok filtre ister |
| 320×240 @ 187 | 5,3 ms | En hızlısı; görüntü kararır, USB'de kare düşerse 150'ye dön |
| **640×480 @ 75** | 13,3 ms | Kameradan uzak oturan veya merkezde titreme yaşayan |
| 640×480 @ 60 | 16,7 ms | 75 FPS kararsızsa |

**Nasıl karar verirsin:** İki hazır profille de 5–10 dakika oyna. Düz bakarken titreme rahatsız ediyorsa 640×480'i, dönüşlerde gecikme rahatsız ediyorsa 320×240'ı seç. Modu değiştirince 2, 3 ve 5. adımları yeniden yap.

## 2. Görüntüyü temizle

> **Yardımcı video (İngilizce):** [3 noktalı IR modelle OpenTrack](https://www.youtube.com/watch?v=t2QegldGG4A) (6 dk): nokta boyutu, threshold, filtre ve eğri. 2015'ten kaldığı için filtre penceresi farklı görünür, mantığı aynıdır.

Oyundaki gibi otur, LED'leri aç ve PointTracker önizlemesine bak.

1. Auto Exposure, Auto Gain ve Auto White Balance'ı kapat. **Gain'i 0 yap.**
2. **Exposure:** Yüksekten başla ve 10'ar düşür. Arka plan siyah, üç LED ise net daire olunca dur.
   - LED çapı 640×480'de yaklaşık 5–8 piksel olsun. 320×240'ta aynı daire bunun yaklaşık yarısıdır.
   - Exposure 255'te bile LED sönükse önce pil ve film filtresine bak. Son çare Gain'i 5'er artır.
3. **Automatic threshold'u kapat**, Threshold'u 120 yap.
   - Fazladan nokta çıkıyorsa 10'ar artır.
   - Başını çevirince bir LED kayboluyorsa 10'ar azalt.
4. **Min / Max size:** Min'i en uzaktaki ve en yana dönük LED'in hâlâ görüldüğü en yüksek değere, Max'ı kameraya en yakın hâlinden biraz büyüğe ayarla.

**Geçti mi?** Başını oyunda kullandığın en uç açılara götür: hep **tam üç nokta** görünmeli. Görünmüyorsa filtreye geçme. LED zımparasını, kameranın yerini ve Threshold'u düzelt.

## 3. Modeli ve başını tanıt

> **Yardımcı video (İngilizce):** [Model position kalibrasyonu](https://www.youtube.com/watch?v=U-7gnucEIKg) (6 dk): başı nasıl çevireceğini ve kamerayı neden klipsin tarafına kaydırmak gerektiğini gösterir.

1. **Model → Clip** ölçülerini gir: 43 / 27 / 62 / 74. Kendi tasarımını bastıysan LED uçları arasındaki **dik** mesafeleri kumpasla ölç.
2. **Model position → Calibrate:** Başlat, başını yerinden kaydırmadan yavaşça sağa-sola ve yukarı-aşağı çevir, durdur. Benim 107 / −88 / 32 değerlerimi kopyalama, senin başına uymaz.
3. **Geçti mi?** Başını olduğun yerde sağa-sola çevir. X, Y ve Z değerleri az oynamalı. Çok oynuyorsa kalibrasyonu tekrarla.

## 4. Eğrileri geçici olarak düz yap

Filtreyi ayarlarken eğri işi karıştırır, çünkü 2× eğri titremeyi de 2× büyütür. Yaw'ı 180 → 180, pitch'i 90 → 90 yap ve noktaları sil. Son eğrini 6. adımda kuracaksın.

## 5. Filtreyi ayarla (Accela)

Amaç titremeyi gizleyen **en düşük** değeri bulmak.

1. Bütün Deadzone'ları 0, Rotation Smoothing'i 0,30°, Position Smoothing'i 0,30 mm yap.
2. Oyunda uzaktaki sabit bir noktaya bak ve kıpırdama.
3. Görüntü titriyorsa **Rotation Smoothing'i 0,05° artır**. Titreme durunca bir adım daha at ve bırak.
4. Hâlâ çok ince bir kıpırtı varsa **Rotation Deadzone'u 0,01° artır**. 0,05°'yi geçme, yoksa yavaş hareket basamaklı hissedilir.
5. Aynısını konum için yap: Smoothing 0,1 mm, Deadzone 0,05 mm adımla.
6. Başını hızla çevirip dur. Görüntü arkadan geliyorsa fazla filtre vardır, bir adım geri al.

| Mod | Rotation Smoothing | Rotation Deadzone | Position Smoothing | Position Deadzone |
| :-- | :-: | :-: | :-: | :-: |
| 320×240 | 0,85–0,95° | 0,01–0,10° | 0,50–0,80 mm | 0,05–0,10 mm |
| 640×480 | 0,35–0,50° | 0,03–0,05° | 0,60–1,00 mm | 0,05–0,10 mm |

Değerin bu aralıkların çok üstüne çıkıyorsa sorun filtrede değil, görüntüdedir. 2. adıma dön.

## 6. Eğrini kur (Mapping)

> **Yardımcı video (İngilizce):** [Mapping penceresini kullanma](https://www.youtube.com/watch?v=u0TBI7SoGkc) (2 dk): eksenlerin anlamı ve merkezi yumuşatan noktalar.

Eğri boşken OpenTrack, sıfırdan azami giriş ve çıkışa düz bir çizgi çeker. Bendeki yaw 90 → 180 bu yüzden **2×** çalışır: baş 20° dönünce oyun 40° döner.

**Kendi eğrini bulmak için:**

1. **Rahat açını ölç.** Gözün ekrandayken başını en fazla ne kadar rahat çevirebiliyorsun? OpenTrack'teki ham yaw değerini oku. Çoğu tek monitörde 15–25° çıkar.
2. **Hedefini seç.** O açıda oyunda nereye bakmak istiyorsun? Yan ayna için yaklaşık 60–70°, arka için 120° ve üzeri.
3. Bu iki sayıyı nokta olarak ekle.
4. **Merkezi sakin tut:** 0–2° arasını 1× bırak.
5. Pitch'i aynı yolla yap, sonra filtreyi bir kez daha kontrol et. Eğri dikleştikçe titreme büyür; gerekirse Rotation Smoothing'i 0,05–0,10° artır.

| Seçenek | Yaw (baş → oyun) | Pitch (baş → oyun) | Kime uygun |
| :-- | :-- | :-- | :-- |
| Birebir | 180 → 180 (1×) | 90 → 90 (1×) | Üçlü monitör, test |
| **Doğrusal 2×** (kendi ayarım) | 90 → 180 | 45 → 90 | Tahmin edilebilir, alışması kolay |
| Sakin merkez, yarış | 0→0, 2→2, 15→65, 25→120 | 0→0, 2→2, 15→50, 25→85 | Tek monitör, ayna ve apeks |
| Sakin merkez, uçuş | 0→0, 2→2, 15→65, 25→140 | Aynısı; alt paneller için Asymmetric mapping | MSFS, DCS |

- **Roll:** 15 → 8–10°. Yarışta kapatabilirsin.
- **X / Y / Z:** Varsayılan 30 → 75 cm 2,5× demektir. Fazla geliyorsa 10 → 15–20 cm dene.
- **Centering method:** `Point`. **Relative translation** kapalı, **Neck** 0 cm.

## 7. Gerçek oyunda dene

Sırayla kontrol et: düz bakış, yavaş ayna bakışı, hızlı sağa-sola bakış, öne eğilme. 20–30 dakika oynadıktan sonra karar ver, ilk dakikalarda her yeni eğri garip gelir. Sonra profili kaydet.

## Belirtiye göre ne değişir?

| Belirti | Önce | Sonra |
| :-- | :-- | :-- |
| Düz bakarken titreme | Gain 0, Automatic threshold kapalı, Exposure | Rotation Smoothing +0,05°; olmazsa 640×480 |
| Dönüşte gecikme | Rotation Smoothing −0,05° | 320×240 @ 150 |
| Yavaş hareket basamaklı | Rotation Deadzone −0,01° | Rotation Smoothing −0,05° |
| Çevirince takip kopuyor | Threshold −10, Exposure +10 | Kamerayı biraz sağa al, LED zımparasını kontrol et |
| Dördüncü nokta görünüyor | Pencere, lamba ve yansımayı kapat | Threshold +10, Min size +1, Max size'ı düşür |
| Dönünce kokpit yana kayıyor | Clip ölçüleri | Calibrate'i tekrarla |
| Merkez zamanla kayıyor | Center tuşuna bas | Tacın kayıp kaymadığına bak |
| Merkez çok hassas | Eğride 0–2° arasını 1× yap | Rotation Deadzone +0,01° |
| Aynaya bakmak yoruyor | Eğride 15° noktasını yükselt | Azami girişi düşür |

## Kendi değerlerini not et

Sonucunu paylaşmak istersen bu tabloyu doldurup bir issue aç, başkalarına da yardımı olur.

| | Değerim |
| :-- | :-- |
| Kameraya uzaklık / LED direnci | |
| Çözünürlük @ FPS | |
| Exposure / Gain / Threshold | |
| Min / Max size | |
| Rotation Smoothing / Deadzone | |
| Position Smoothing / Deadzone | |
| Yaw eğrisi | |
| Pitch eğrisi | |
| Oyun | |
