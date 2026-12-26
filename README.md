# Kablosuz DIY IR Kafa Takip Sistemi

**Türkçe** · [English](README.en.md)

Simülasyon oyunları için kablosuz, 6 serbestlik dereceli (6-DOF) kızılötesi kafa takip tacı ve Sony PS3 Eye tripod adaptörü. Kulak çevresini boş bırakır, bu yüzden kulak içi kulaklıkla (IEM) rahat kullanılır. OpenTrack üzerinden TrackIR/FreeTrack destekleyen oyunlarla çalışır: Assetto Corsa, ACC, MSFS 2020, DCS World, iRacing, BeamNG.drive ve benzerleri.

![Bitmiş kafa takip tacı](docs/build-photos/front.jpg)

| Arkadan | Kutunun içi | 3D model |
| :-: | :-: | :-: |
| <img src="docs/build-photos/rear.jpg" width="280" alt="Taç ve sol kutu"> | <img src="docs/build-photos/battery-box-inside.jpg" width="280" alt="Pil, TP4056 ve kablolar"> | <img src="3d-models/previews/assembly.png" width="280" alt="Montajlı 3D model"> |

## 3D önizleme

[![Modeli tarayıcıda 3D incele](docs/3d-viewer.png)](https://htmlpreview.github.io/?https://github.com/ghostkronos/diy-wireless-ir-headtracker/blob/main/docs/3d-viewer.html)

**[Modeli tarayıcıda aç](https://htmlpreview.github.io/?https://github.com/ghostkronos/diy-wireless-ir-headtracker/blob/main/docs/3d-viewer.html)** ya da görsele tıklayın. Sürükleyerek döndürebilir, parçalara ayırabilir, şarj sürgüsünü hareket ettirebilir ve iç bileşenleri görebilirsiniz. Dosya yaklaşık 4 MB'tır, açılması birkaç saniye sürebilir.

## Test videosu

[![Test videosunu YouTube'da izle](docs/demo-video.jpg)](https://youtu.be/7P5NgwGz_m0)

Oyun içi test. Görsele tıklayınca YouTube'da açılır.

| | Bu proje | TrackIR 5 |
| :-- | :-- | :-- |
| Yaklaşık maliyet | **~1.450 TL** (yedeksiz), ~1.700 TL (yedeklerle) | ~7.000–8.500 TL |
| Kafadaki bağlantı | Kablosuz, 14500 Li-ion pil | Kablolu |
| Kare hızı | 320×240 @ 150 FPS veya 640×480 @ 75 FPS | 120 FPS |
| Pil ömrü | ~6–7,5 saat (hesap) | — |

**İçindekiler:** [3D önizleme](#3d-önizleme) · [Test videosu](#test-videosu) · [Nasıl çalışır](#nasıl-çalışır) · [Malzemeler](#malzemeler) · [Optik](#optik-modifikasyonlar) · [Elektronik](#elektronik) · [3D parçalar](#3d-parçalar) · [OpenTrack](#opentrack-ayarları) · [Yardımcı videolar](#yardımcı-videolar) · [Sorun giderme](#sorun-giderme)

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
| **Sony PS3 Eye (SLEH-00448)** | Namtai üretimi, **bombeli** lensli | 1 | ~600 TL |
| **Excelitas VTE1291-1H IR LED** | 880 nm, 5 mm, V<sub>f</sub> 1,5 V, en çok 100 mA, ±12° | 3 (+3 yedek) | ~512 TL (6'lı + kargo) |
| **Supex 14500-900 Li-ion** | 3,7 V, 900 mAh, kutup başlı, Ø14 × 50,5 mm | 1 | ↓ |
| **Tekli AA pil yuvası** | Kablolu, yaylı, ~58 × 17 × 16 mm | 1 | |
| **TP4056 Type-C** | **DW01A + 8205A korumalı**, `B+ B- OUT+ OUT-` pedli | 1 | |
| **IC205 mini sürgülü anahtar** | 180° düz bacaklı | 1 (+1 yedek) | |
| **56 Ω 1/4 W direnç** | Her LED'e bir tane | 3 | |
| **Kablo ve makaron** | 26–28 AWG veya jumper kablo; 2 ve 2,5 mm makaron | 1 set | Elektronik toplamı ~419 TL |
| **C-41 negatif film ucu** | Banyo edilmiş renkli filmin siyah ucu, **2 kat** | 1 şerit | 0–100 TL |
| **3D baskı** | 7 parça, ~110 g PLA/PETG (fire dahil) | 1 set | ~100–120 TL (tahmini) |
| **Bağlantı malzemesi** | 1/4"-20 altıgen somun, 2,5 mm sünger bant, 4 kablo bağı | 1 set | — |
| **Toplam, yedeklerle** | 6 LED ve yedek anahtarla | | **~1.630–1.750 TL** |
| **Toplam, yedeksiz** | Yalnız cihaza giren 3 LED | | **~1.375–1.495 TL** |

Yedeksiz toplamda 6'lı LED paketinin yarısı (~256 TL) sayılmıştır. Yedek anahtar ve artan dirençler elektronik toplamının içindedir, ayrıca düşülmemiştir. LED'leri 3 adet alırsanız kargo yarıya inmeyeceği için biraz daha fazla tutabilir. Somun, sünger ve kablo bağı dahil değildir.

3D baskı tutarı yalnız malzemedir: STL hacminden hesaplanan gram, kilosu 900–1.100 TL'lik PETG ile çarpılmıştır. Baskıyı bir servise yaptırırsanız işçilik eklenir ve daha fazla tutar.

**Seçerken dikkat edin**

- **Lens:** Bombeli (çoğunlukla Namtai) lenste IR-cut filtre ayrı bir cam plakadır ve kolay sökülür. Düz (Foxconn) lenste filtre merceğe kaplıdır. [Zımparayla alınabiliyor](https://www.youtube.com/watch?v=ptKp1YRhF0g) ama daha zor ve risklidir.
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
- **[Döndürülebilir 3D önizleme](https://htmlpreview.github.io/?https://github.com/ghostkronos/diy-wireless-ir-headtracker/blob/main/docs/3d-viewer.html):** tarayıcıda açılır. İnternetsiz kullanmak için [HTML dosyasını](docs/3d-viewer.html) indirin.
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

### Ayarlar

**Kendi kullandığım ayar 320×240 @ 150 FPS'tir.** Repodaki [`pointtracker-320x240-150fps.ini`](opentrack-profiles/pointtracker-320x240-150fps.ini), OpenTrack'teki `user.ini` dosyamın kendisidir. Daha az filtre isteyenler için [`pointtracker-640x480-75fps.ini`](opentrack-profiles/pointtracker-640x480-75fps.ini) de var.

| Ayar | **Kendi ayarım** | Alternatif |
| :-- | :-: | :-: |
| Çözünürlük ve FPS | **320×240 @ 150** | 640×480 @ 75 |
| Kare süresi | 6,7 ms | 13,3 ms |
| Tahmini toplam gecikme | ~18–25 ms (hızlı), ~38–58 ms (yavaş hareket) | ~18–25 ms |
| Diagonal FOV | 56° | 56° |
| Exposure / Gain | 120 / 0 | 70 / 0 |
| Threshold (otomatik kapalı) | 120 | 120 |
| Min / Max size | 2 / 50 px | 3 / 20 px |
| Rotation Smoothing / Deadzone | 0,90° / 0,01° | 0,40° / 0,03° |
| Position Smoothing / Deadzone | 0,50 / 0,05 mm | 0,70 / 0,05 mm |
| Yaw / Pitch eğrisi | Doğrusal, 2× | Doğrusal, 1× |
| Center tuşu | `Home` | `Home` |

320×240'ta piksel az olduğu için Rotation Smoothing 0,9° altına inince merkezde titreme görüldü. 640×480 daha düşük filtreyle yetinir, ama kare süresi iki kattır.

### Kendi değerlerini bul

En iyi değerler kişiye, odaya ve oturma mesafesine göre değişir. **[OpenTrack ayar rehberi →](docs/tuning-guide.md)** bütün seçenekleri aralıkları ve varsayılanlarıyla listeler. Görüntüden filtreye, filtreden eğriye adım adım kendi ayarını buldurur, belirtiye göre neyi değiştireceğini söyler.

## Yardımcı videolar

Yapımın zor adımları için başkalarının hazırladığı videolar. Bu rehberden ayrıldıkları yerler ilgili adımda yazıyor.

| Konu | Kanal | Süre |
| :-- | :-- | :-: |
| [PS3 Eye: gövdeyi açma](https://www.youtube.com/watch?v=GSLSMJFv-m4) | DelanClip | 5:02 |
| [PS3 Eye: bombeli lens modifikasyonu](https://www.youtube.com/watch?v=TIUhN7LTSf8) | Grass Monkey | 25:51 |
| [PS3 Eye: düz lens modifikasyonu](https://www.youtube.com/watch?v=ptKp1YRhF0g) | DelanClip | 8:43 |
| [LED'i zımparayla matlaştırma](https://www.youtube.com/watch?v=QzpzEunMxT0) | Food for Dude | 1:23 |
| [Zımparanın LED açısına etkisi](https://www.youtube.com/watch?v=kz-H-ogm8os) | Tomislav Mijic | 0:21 |
| [TP4056 bağlantısı](https://www.youtube.com/watch?v=9dXDYr-4kTw) | Just Botond | 4:30 |
| [OpenTrack: 3 noktalı IR kurulumu](https://www.youtube.com/watch?v=t2QegldGG4A) | oxydanyl | 6:13 |
| [OpenTrack: kalibrasyon](https://www.youtube.com/watch?v=U-7gnucEIKg) | DelanClip | 5:47 |
| [OpenTrack: eğriler (Mapping)](https://www.youtube.com/watch?v=u0TBI7SoGkc) | Trackhat | 1:43 |

Anlatımlar İngilizcedir. YouTube'da altyazıyı açıp **Ayarlar → Altyazılar → Otomatik çevir → Türkçe** seçebilirsiniz (altyazısı olan videolarda). DelanClip, Grass Monkey ve Trackhat kendi kafa takip ürünlerini satar; bu projeyle bağlantıları yoktur.

## Sorun giderme

| Belirti | Çözüm |
| :-- | :-- |
| Düz bakarken titreme | Gain'i 0 yapın, Automatic threshold'u kapatın, lens mavi noktada mı bakın. Sürerse [filtreyi ayarlayın](docs/tuning-guide.md#5-filtreyi-ayarla-accela) veya 640×480 @ 75 FPS'e geçin. |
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
│   ├── tuning-guide.md       OpenTrack ayar rehberi
│   ├── wiring-diagram.svg    Bağlantı şeması
│   ├── 3d-viewer.html        Döndürülebilir önizleme
│   └── build-photos/
└── opentrack-profiles/
```

## Lisans

[MIT](LICENSE). 3D önizleme three.js içerir, bkz. [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

TrackIR ve TrackClip Pro NaturalPoint'in, PlayStation Eye Sony'nin markasıdır. Bu proje bu şirketlerle bağlantılı değildir.
