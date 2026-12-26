# Kablosuz DIY IR Kafa Takip Sistemi

**Türkçe** · [English](README.en.md)

Simülasyon oyunları için kablosuz, 6 serbestlik dereceli (6-DOF) kızılötesi kafa takip tacı ve Sony PS3 Eye tripod adaptörü. Kulak çevresini boş bırakır, bu yüzden kulak içi kulaklıkla (IEM) rahat kullanılır. OpenTrack üzerinden TrackIR/FreeTrack destekleyen oyunlarla çalışır: Assetto Corsa, ACC, MSFS 2020, DCS World, iRacing, BeamNG.drive ve benzerleri.

![Bitmiş kafa takip tacı](docs/build-photos/front.jpg)

| Arkadan | Kutunun içi | 3D model |
| :-: | :-: | :-: |
| <img src="docs/build-photos/rear.jpg" width="280" alt="Taç ve sol kutu"> | <img src="docs/build-photos/battery-box-inside.jpg" width="280" alt="Pil, TP4056 ve kablolar"> | <img src="3d-models/previews/assembly.png" width="280" alt="Montajlı 3D model"> |

| | Bu proje | TrackIR 5 |
| :-- | :-- | :-- |
| Yaklaşık maliyet | **~1.700 TL** | ~7.000–8.500 TL |
| Kafadaki bağlantı | Kablosuz, 14500 Li-ion pil | Kablolu |
| Kare hızı | 640×480 @ 75 FPS veya 320×240 @ 150 FPS | 120 FPS |
| Pil ömrü | ~6–7,5 saat (hesap) | — |

**İçindekiler:** [Nasıl çalışır](#nasıl-çalışır) · [Malzemeler](#malzemeler) · [Optik](#optik-modifikasyonlar) · [Elektronik](#elektronik) · [3D parçalar](#3d-parçalar) · [OpenTrack](#opentrack-ayarları) · [Sorun giderme](#sorun-giderme)

> [!WARNING]
> Projede Li-ion pil var. Yalnız koruma devreli (DW01A + 8205A) TP4056 kartı kullanın, pili ters takmayın ve ilk kullanımdan önce [güvenlik kurallarını](#güvenlik-kuralları) okuyun.

## Nasıl çalışır

Tacın sağındaki kolda üç adet 880 nm IR LED bulunur. Görünür ışığı film filtresiyle kesilmiş bir PS3 Eye yalnız bu üç noktayı görür. OpenTrack da noktaların konumundan başın yönünü ve yerini hesaplar.

- **Neden yapay zekâ ile yüz takibi değil?** 1080p 30 FPS bir web kamerasında kare süresi, sinir ağı ve titremeyi gizleyen ağır filtreler toplamda yaklaşık 70–110 ms gecikme yapar. Mimikler ve oda ışığı da takibi bozar. IR nokta takibinde bu süre yaklaşık 10–25 ms'dir.
- **Neden PS3 Eye?** Çoğu modern web kamerası görüntüyü MJPEG/H.264 ile sıkıştırır ve gecikme ekler. PS3 Eye (OV534 + OV7720) ham görüntü aktarır.
- **Neden taç?** IEM kullanınca klipsin takılacağı bir kulaklık gövdesi olmaz. Pil ve elektronik solda, LED kolu sağda durur.

Gecikme değerleri tahminidir, ölçüm cihazıyla doğrulanmamıştır.

## Malzemeler

| Bileşen | Özellik | Adet | Yaklaşık maliyet |
| :-- | :-- | :-: | :-: |
| **Sony PS3 Eye (SLEH-00448)** | Namtai üretimi, **bombeli** lensli | 1 | ~690 TL |
| **Excelitas VTE1291-1H IR LED** | 880 nm, 5 mm, V<sub>f</sub> 1,5 V, en çok 100 mA, ±12° | 3 (+3 yedek) | ~512 TL (6'lı + kargo) |
| **Supex 14500-900 Li-ion** | 3,7 V, 900 mAh, kutup başlı, Ø14 × 50,5 mm | 1 | ↓ |
| **Tekli AA pil yuvası** | Kablolu, yaylı, ~58 × 17 × 16 mm | 1 | |
| **TP4056 Type-C** | **DW01A + 8205A korumalı**, `B+ B- OUT+ OUT-` pedli | 1 | |
| **IC205 mini sürgülü anahtar** | 180° düz bacaklı | 1 (+1 yedek) | |
| **56 Ω 1/4 W direnç** | Her LED'e bir tane | 3 | |
| **Kablo ve makaron** | 26–28 AWG veya jumper kablo; 2 ve 2,5 mm makaron | 1 set | Elektronik toplamı ~419 TL |
| **C-41 negatif film ucu** | Banyo edilmiş renkli filmin siyah ucu, **2 kat** | 1 şerit | 0–100 TL |
| **Baskı ve bağlantı** | PLA/PETG, 1/4"-20 altıgen somun, 2,5 mm sünger bant, 4 kablo bağı | 1 set | — |
| **Toplam** | | | **~1.650–1.750 TL** |

**Seçerken dikkat edin**

- **Lens:** Bombeli (çoğunlukla Namtai) lenste IR-cut filtre ayrı bir cam plakadır ve kolay sökülür. Düz (Foxconn) lenste filtre merceğe kaplıdır, sökmesi risklidir.
- **Şarj kartı:** Hücrenin kendi koruması yoktur. Kartta DW01A ve 8205A entegreleriyle ayrı `OUT` pedleri bulunmalıdır.
- **Pil:** Yaylı AA yuvalarda düz başlı piller temassızlık yapabilir. Kutup başlı model alın.
- **Filtre alternatifi:** 850 nm IR-pass akrilik veya cam filtre de olur. 3,5" disket bandını önermiyoruz: ışığı dağıtır ve az geçirir.

## Optik modifikasyonlar

### PS3 Eye

1. Lens bloğunun arkasındaki **IR-cut camını** çıkarın.
2. Lensin önüne **2 kat** banyo edilmiş negatif film ucu takın.
3. Lens halkasını **mavi noktaya (56°)** getirin.

**[Adım adım PS3 Eye modifikasyonu →](docs/build-guide.md#3-ps3-eye-modifikasyonu)**

Renkli filmin banyosunda gümüş temizlenir, geriye organik boyalar kalır. Bu boyalar görünür ışığı keser, 880 nm'yi geçirir. Filmin kenarında keskin baskılı yazılar görünüyor ve siyah ucu parlaksa film banyo edilmiştir.

**Test sonucu:** Pozlama en yüksekteyken bile monitör tamamen siyah göründü, klima kumandasının IR LED'i ise çok parlak yakalandı.

> [!TIP]
> Görüntünün hafif bulanık olması işe yarar. Işık 5–8 piksellik bir daireye yayılınca OpenTrack ağırlık merkezini piksel altı hassasiyetle bulur.

### LED'leri zımparalama

LED'ler ±12° dar açılıdır. Baş 40° ve üzeri dönünce takibin kopmaması için ışığı yaymak gerekir.

1. 400–600 kum zımparayı düz bir yüzeye koyun, LED'i dik tutup kubbe **tamamen düzleşene** kadar (~1,5–2 mm) dairesel hareketlerle zımparalayın.
2. İçteki metal çanağa ve ince tele **en az 1–1,5 mm** kala durun. Tele değerseniz LED bozulur. Kubbeyi yan keskiyle kesmeyin.
3. 600–800 kum ile düz ucu ve üst kenarları matlaştırın.

**[Ayrıntılı zımparalama adımları →](docs/build-guide.md#4-ledleri-zımparalama)**

2500 kum su zımparası kullanmayın, yüzeyi matlaştırmak yerine parlatır. Epoksi tozunu solumamak için maske takın.

## Elektronik

![Bağlantı şeması](docs/wiring-diagram.svg)

LED'ler **paraleldir**, çünkü üçü seri bağlansa 4,5 V gerekir, pil ise 3,7 V verir. Her LED'in kendi direnci vardır.

### Direnç seçimi

I = (V<sub>pil</sub> − 1,5 V) / R. Pil ömrü 900 mAh için hesaplanmıştır.

| Direnç | LED akımı (3,7 / 4,2 V) | Dirençteki güç (4,2 V) | Toplam akım | Pil ömrü | Kullanım |
| :-- | :-: | :-: | :-: | :-: | :-- |
| 82 Ω | 27 / 33 mA | 0,09 W | 80–99 mA | ~9–11 saat | Karanlık oda |
| 68 Ω | 32 / 40 mA | 0,11 W | 97–119 mA | ~7,5–9 saat | Dengeli |
| **56 Ω (seçilen)** | **39 / 48 mA** | **0,13 W** | **118–145 mA** | **~6–7,5 saat** | **Zımparalanmış LED'de net nokta** |
| 47 Ω | 47 / 57 mA | 0,16 W | 140–172 mA | ~5–6,5 saat | Çok aydınlık ortam |

### Güvenlik kuralları

1. **Pil yuvada değilken lehimleyin.** Düz plaka artıdır (`B+`), yaylı taraf eksidir (`B-`). Ters bağlantı TP4056'yı yakar.
2. **Şarj akımını kontrol edin.** TP4056 kartları genellikle 1 A'ya ayarlı gelir (R<sub>prog</sub> 1,2 kΩ). Bu, 900 mAh pil için yüksektir. Pilin izin verdiği akıma bakın; 2,4 kΩ direnç akımı yaklaşık 500 mA'ya indirir.
3. **Şarj ederken anahtar kapalı olsun.** Yük çekilirken kart şarjın bittiğini doğru algılayamaz. Kutudaki sürgü bunu mekanik olarak zorunlu kılar: port ancak anahtar kapanınca açılır.
4. **Yuvaya normal AA pil takmayın.** TP4056 onu da şarj etmeye çalışır.
5. Bütün ekleri makaronla kapatın.
6. **Kutuyu kapatmadan test edin.** 880 nm ışık gözle görünmez. Telefonun ön kamerasıyla veya PS3 Eye ile bakın.

DW01A yalnız son emniyettir: aşırı deşarjda tipik olarak 2,4 V civarında keser. LED'ler zayıflayınca pili boşalana kadar zorlamadan şarj edin.

## 3D parçalar

![Patlatılmış görünüm](3d-models/previews/exploded.png)

| | Parça | Ne işe yarar | Malzeme | Duvar | Doluluk |
| :-: | :-- | :-- | :-- | :-: | :-: |
| <img src="3d-models/previews/tac_iskeleti.png" width="150" alt="Taç iskeleti"> | [`tac_iskeleti`](3d-models/stl/tac_iskeleti.stl) | Taç, gömülü kablo kanalı | PETG | 5 | %100 |
| <img src="3d-models/previews/sol_kutu.png" width="150" alt="Sol kutu"> | [`sol_kutu`](3d-models/stl/sol_kutu.stl) | Pil, şarj kartı ve anahtar | PETG/PLA | 3 | %20 |
| <img src="3d-models/previews/kutu_kapagi.png" width="150" alt="Kutu kapağı"> | [`kutu_kapagi`](3d-models/stl/kutu_kapagi.stl) | Sürgülü kapak, pil yönü işaretli | Kutuyla aynı | 3 | %100 |
| <img src="3d-models/previews/sarj_surgusu.png" width="150" alt="Şarj sürgüsü"> | [`sarj_surgusu`](3d-models/stl/sarj_surgusu.stl) | LED'ler açıkken Type-C portunu kapatır | PETG | 3 | %100 |
| <img src="3d-models/previews/sag_led_kolu.png" width="150" alt="Sağ LED kolu"> | [`sag_led_kolu`](3d-models/stl/sag_led_kolu.stl) | 3 LED ve dirençler | PLA/PETG | 4 | %100 |
| <img src="3d-models/previews/direnc_kapagi.png" width="150" alt="Direnç kapağı"> | [`direnc_kapagi`](3d-models/stl/direnc_kapagi.stl) | Direnç haznesinin kapağı | Kolla aynı | 3 | %100 |
| <img src="3d-models/previews/ps3eye_tripod.png" width="150" alt="Tripod adaptörü"> | [`ps3eye_tripod`](3d-models/stl/ps3eye_tripod.stl) | PS3 Eye için 1/4"-20 platform | PLA/PETG | 4 | %30 |

0,4 mm nozul, 0,2 mm katman. Her parçadan 1 adet basılır, **destek gerekmez ve parçaları döndürmeyin**. Aynı parçalar [STL](3d-models/stl), [3MF](3d-models/3mf) ve [STEP](3d-models/step) olarak var, birini kullanın.

- **[Baskı ve montaj kılavuzu](docs/build-guide.md):** ölçüler, deneme baskıları, PS3 Eye modifikasyonu, LED zımparalama, adım adım montaj
- **[Döndürülebilir 3D önizleme](docs/3d-viewer.html):** dosyayı indirip tarayıcıda açın, internetsiz çalışır
- **[Parametrik kaynak](3d-models/source):** build123d (Python). Taç dar ya da geniş gelirse `BAND_INNER_WIDTH` değerini değiştirin.

### Ağırlık

Sol taraf ~54 g, taç ~29 g, sağ taraf ~16 g, toplam **~99 g**. Bu değerler hesaptır, tartılmamıştır. Ağırlık merkezi orta çizginin yaklaşık 37 mm solunda kalır; sağ kol ağırlığı azaltır ama tam dengelemez.

## OpenTrack ayarları

### Kurulum

1. PS3 Eye sürücüsünü kurun. Buradaki profiller kamerayı `PS3 Eye open driver` adıyla kullanır. CL-Eye Driver kullanıyorsanız kamerayı listeden yeniden seçin.
2. [OpenTrack](https://github.com/opentrack/opentrack/releases)'i kurun ve seçin:
   - **Input:** `PointTracker 1.1`
   - **Output:** `freetrack 2.0 Enhanced`, ayarında `Enable both`
   - **Filter:** `Accela`
3. [Hazır profillerden](opentrack-profiles) birini yükleyin, sonra **Model Position → Calibrate** ile kendi başınıza göre kalibre edin.

### LED ölçüleri

![LED geometrisi](3d-models/previews/led-geometry.png)

PointTracker 1.1 → **Model → Clip**. Hepsi pozitif girilir.

| OpenTrack alanı | Bu proje | TrackClip Pro (varsayılan) |
| :-- | :-: | :-: |
| Top-Mid **Y** (üst ↔ orta, dikey) | **43 mm** | 40 mm |
| Top-Mid **Z** (üst ↔ orta, ileri-geri) | **27 mm** | 30 mm |
| Mid-Bottom **Y** (orta ↔ alt, dikey) | **62 mm** | 70 mm |
| Mid-Bottom **Z** (orta ↔ alt, ileri-geri) | **74 mm** | 80 mm |

Bunlar kolların çapraz uzunluğu değil, dik mesafelerdir. Orta LED en geridedir, üst ve alt LED kameraya daha yakındır.

### Hangi mod?

| | 640×480 @ 75 FPS **(önerilen)** | 320×240 @ 150 FPS |
| :-- | :-: | :-: |
| Kare süresi | 13,3 ms | 6,7 ms |
| Tahmini toplam gecikme | ~18–25 ms | ~18–25 ms (hızlı), ~38–58 ms (yavaş hareket) |
| Profil | [`640x480-75fps.ini`](opentrack-profiles/pointtracker-640x480-75fps.ini) | [`320x240-150fps.ini`](opentrack-profiles/pointtracker-320x240-150fps.ini) |

320×240'ta piksel az olduğu için Rotation Smoothing 0,9° altına inince merkezde titreme görüldü. 640×480'de çok daha düşük filtre yeterli oluyor.

### Kamera, nokta ve filtre değerleri

"Profil" sütunu dosyalardaki değerdir, parantez içi ise denenebilecek aralıktır.

| Ayar | 640×480 profili | 320×240 profili |
| :-- | :-: | :-: |
| Diagonal FOV | 56° | 56° |
| Gain | 0 | 0 |
| Exposure (0–255) | 70 | 120 |
| Automatic threshold | Kapalı | Kapalı |
| Threshold | 120 (100–160) | 120 (100–160) |
| Min / Max nokta çapı | 3 / 20 px | 2 px / (12 px) |
| Rotation Smoothing | 0,40° (0,35–0,50) | 0,90° (0,85–0,95) |
| Rotation Deadzone | 0,03° (0,03–0,05) | 0,01° (0,01–0,10) |
| Position Smoothing | 0,70 mm (0,60–1,00) | 0,50 mm (0,50–0,80) |
| Position Deadzone | 0,05 mm (0,05–0,10) | 0,05 mm (0,05–0,10) |

- Sürücüde Auto Exposure, Auto Gain ve Auto White Balance **kapalı** olsun.
- Exposure'ı arka plan siyah, LED'ler 5–8 piksellik net daireler olacak şekilde ayarlayın.
- Automatic threshold açıkken kenar pikselleri her karede değişir ve titreme yapar.

### Eğriler ve kısayollar

Profillerdeki eğriler boştur, yani 1:1 çalışır. Başlangıç için önerilen değerler:

| Eksen | Noktalar (baş → oyun) |
| :-- | :-- |
| Yaw | 0→0°, 2→2°, 15→65°, 25→120–140° |
| Pitch | 0→0°, 2→2°, 15→50°, 25→85° (MSFS'te alt paneller için Asymmetric mapping) |
| Roll | 15→8–10°, yarışta kapatılabilir |
| X / Y / Z | 10 cm → 15–20 cm, doğrusal |

- **Ortalama tuşu:** profillerde `Home`. İsterseniz `F12` veya bir direksiyon tuşu atayın.
- **Centering method:** `Point`
- **Relative translation** kapalı, **Neck** 0 cm. Model Position kalibrasyonu yeterlidir.

## Sorun giderme

| Belirti | Çözüm |
| :-- | :-- |
| Düz bakarken titreme | 640×480 @ 75 FPS'e geçin, lens mavi noktada mı bakın, Gain'i 0 yapın, Automatic threshold'u kapatın, eğrinin 0–2° kısmını yatıklaştırın. |
| Başı çevirince kokpit kayıyor veya zıplıyor | LED ölçülerinin 43 / 27 / 62 / 74 olduğunu kontrol edin, Model Position → Calibrate'i tekrarlayın. |
| Başı çok çevirince takip kopuyor | LED uçları düz ve mat mı bakın. Kamerayı monitörün ortasından biraz **sağa** alın. Threshold'u 15–20 düşürün. |
| LED'ler yanmıyor | Önce telefonun ön kamerasıyla bakın. Sonra LED yönünü (uzun bacak +), anahtarın orta ve yan bacağını, bağlantının paralel olduğunu kontrol edin. Pil değiştiyse Type-C'yi birkaç saniye takıp çıkarın, koruma devresi uyanır. |

## Klasör yapısı

```text
├── 3d-models/
│   ├── stl/  3mf/  step/     7 parça + STEP montaj
│   ├── previews/             Görseller
│   └── source/               Parametrik model (build123d)
├── docs/
│   ├── build-guide.md        Baskı, PS3 Eye, LED zımparalama, montaj
│   ├── wiring-diagram.svg    Bağlantı şeması
│   ├── 3d-viewer.html        Döndürülebilir önizleme
│   └── build-photos/
└── opentrack-profiles/
```

## Lisans

[MIT](LICENSE). 3D önizleme three.js içerir, bkz. [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

TrackIR ve TrackClip Pro NaturalPoint'in, PlayStation Eye Sony'nin markasıdır. Bu proje bu şirketlerle bağlantılı değildir.
