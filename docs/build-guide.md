# Baskı ve montaj kılavuzu

[← README](../README.md)

Genel bakış, malzeme listesi ve OpenTrack ayarları README'dedir. LED ölçüleri: Top-Mid Y **43**, Z **27**; Mid-Bottom Y **62**, Z **74** mm.

> [!WARNING]
> Bu yapımda Li-ion pil, lehim ve zımpara var. Başlamadan önce [güvenlik kurallarını](../README.md#güvenlik-kuralları) ve
> [sorumluluk reddini](../README.md#sorumluluk-reddi) oku. Yapım ve kullanım kendi sorumluluğundadır.

Bu ölçülerin tutması için LED flanşını deliğin arkasına tam dayayın. Referans nokta, LED ucunun gövdeden çıkan kısmıdır. Orta LED'i üst yuva yaklaşık 55°, alt yuva yaklaşık 38° bakış açısında perdeler.

## 1. Baskı (0.4 mm nozul, 0.2 mm katman)

STL'ler `3d-models/stl/` içinde doğru yönde duruyor; **döndürme**. Hiçbirinde destek gerekmiyor.
Aynı parçaların 3MF'leri de var: ikisinden **birini** kullan. 3MF'de yalnız geometri, ad ve mm birimi
kayıtlıdır; duvar, doluluk ve malzemeyi aşağıdaki tablodan sen ayarla.

| STL | Tablaya oturan yüz | Malzeme | Duvar | Doluluk | Not |
|---|---|---|---|---|---|
| `tac_iskeleti` | Yan yüz (yatık) | PETG | 5 | %100 | Katmanlar kavis boyunca: esnerken ayrılmaz. 5 mm brim |
| `sol_kutu` | Kafaya bakan sırt | PETG/PLA | 3 | %20 | Kırlangıç tavanında 17 mm köprü var: köprü hızı düşük, fan %100 |
| `kutu_kapagi` | Dış yüz | Kutuyla aynı | 3 | %100 | Dudak yukarı bakar |
| `sarj_surgusu` | Düz arka yüz | PETG | 3 | %100 | Küçük: 3 mm brim, yavaş ilk katman |
| `sag_led_kolu` | Düz dış yüz | PLA (daha rijit) veya PETG | 4 | %100 | Gövde 5.6 mm, yalnız LED yuvaları 8.4 mm. İnce olduğu için mutlaka dolu bas. Kablo kanalı yukarı bakar |
| `direnc_kapagi` | Düz yüz | Kolla aynı | 3 | %100 | |
| `ps3eye_tripod` | Küçük alt yüz | PLA/PETG | 4 | %30 | 45° etek, desteksiz |

Hepsinde "elephant foot" telafisi 0.15–0.2 mm açık olsun; geçmelerin sıkışmasını önler.

### PETG notları

- Bant PLA'ya göre kabaca üçte bir daha az sıkar. Bol gelirse `BAND_INNER_WIDTH` değerini 148'den 144'e indir.
- İplik atıyorsa filamenti kurut; sürgü ve kırlangıç geçmelerindeki iplikleri temizle.
- Düz PEI veya cama fazla yapışabilir: pütürlü PEI ya da ince bir kat yapıştırıcı kullan.
- Fan genelde %30–50, kutudaki 17 mm köprüde %100.
- Sıcaklık ve hız için filamentin kendi profilini kullan.

**Önce ucuz denemeler (kumpas yerine):**
1. Dilimleyicide `tac_iskeleti`ni 3 mm yükseklikte kesip bas, başında dene. Dar veya genişse
   `3d-models/source/models/headtracker_taci.py` içinde `BAND_INNER_WIDTH` değerini değiştir.
2. 62 × 55 mm kâğıt kes, PS3 Eye'ı üzerine koy. Ayak yanlardan taşıyorsa
   `3d-models/source/models/ps3eye_tripod.py` içinde `PLATFORM_X` değerini büyüt. Öne taşması sorun değil.
3. `sarj_surgusu` ve `sol_kutu`yu bas. Sürgünün rahat kaydığını, anahtarın ve pil yuvasının
   oturduğunu gör; sonra kalanları bas. Ölçüler fotoğraftan alındı (aşağıdaki tablo).

### Haznelerin dayandığı ölçüler (eldeki parçaların metreli fotoğrafı, ±0.5 mm)

| Parça | Ölçülen | Haznedeki yer |
|---|---|---|
| TP4056 Type-C (HW-373 V1.2.1) | ~27–28 × 17.5 mm | 28.8 mm uzun, yatık |
| AA yuvası | ~57.5 × 17.3 mm; **yükseklik net değil (14–16.5)** | 60 × 18 × 16.8 |
| Sürgülü anahtar (180°) | ~10.5 × 5 × 5.5, mandal ~3 × 2.7 × 5 | 11.8 × 5.8 × 5.9 |
| Jumper kablo (24026) | ~Ø1.6 | Taç kanalı 3.6 × 2.3, iki kablo yan yana |
| 14500 pil, 5 mm LED, 1/4 W direnç | Standart | Aynı |

## 2. Bağlantı şeması

> **Yardımcı video (İngilizce):** [TP4056'yı bağlama](https://www.youtube.com/watch?v=9dXDYr-4kTw) (5 dk): B ve OUT pedleri, pili lehimleme, şarj ışıklarının anlamı.

```
14500 (AA yuvası)  +/-  ->  TP4056 B+ / B-
TP4056 OUT+  ->  anahtar orta bacak;  anahtar uç bacak  ->  taç kablosu (+)
Taç kablosu (+)  ->  3 x 56R (her LED'e ayrı)  ->  LED anot (uzun bacak)
LED katotları (3 adet)  ->  ortak  ->  taç kablosu (-)  ->  TP4056 OUT-
```

- 56R ile LED başına yaklaşık 39–48 mA, toplam 118–145 mA; 900 mAh ile kabaca 6–7,5 saat.
  Daha uzun pil ömrü istersen 68R kullan (32–40 mA).
- **Şarj akımı:** TP4056 kartları genellikle 1 A'e ayarlı gelir, 900 mAh pil için bu yüksektir.
  Kartı takmadan önce [500 mA'e düşür](#şarj-akımını-düşürme).
- Anahtarın kullanılacak uç bacağı alttakidir (port tarafı). Sürgü yukarıdayken LED yanıyorsa diğer uç
  bacağa al. IR ışığı telefonun ön kamerasıyla görebilirsin. Kapatmadan önce bunu mutlaka dene.
- Bu yuvaya **normal AA pil takma**, TP4056 onu şarj etmeye çalışır.

### Şarj akımını düşürme

14500 pillerde yaygın değerler 0,5C normal, 1C en yüksek şarj akımıdır: 900 mAh için 450 ve 900 mA. 1 A bunun
üstündedir; pil ve kart fazla ısınır, pil daha çabuk eskir. Satıcı pilin şarj sınırını yazmıyorsa **500 mA** hedefle.
Karttaki koruma devresi bunu engellemez, çünkü 1 A onun için normal bir akımdır.

Akımı karttaki küçük Rprog direnci belirler:

| Rprog | Şarj akımı |
|---|---|
| 1.2 kΩ (genelde takılı gelen) | ~1000 mA |
| 2 kΩ | ~580 mA |
| **2.4 kΩ (önerilen)** | **~500 mA** |

1. Pili yuvadan çıkar, USB'yi sök.
2. Rprog'u bul. Bu projedeki kart tipinde büyük ihtimalle `R3`'tür: 8 bacaklı TP4056 çipinin yanında, `C4` ile `R4`
   arasında. Yeri karttan karta değişebilir.
3. Sökmeden önce multimetreyle ölç. **~1.2 kΩ** okumuyorsan yanlış dirence bakıyor olabilirsin, sökme.
4. Direnci söküp yerine 2.4 kΩ tak. SMD bulamazsan bacaklı 1/4 W direnç de olur: bacaklarını kısa kes, aynı iki
   pede lehimle ve yalıt.
5. **USB akım ölçerle kontrol et.** Pil yarıya yakın boşken şarja tak; USB'den çekilen akım pile giden akımla
   neredeyse aynıdır. Dolmaya yakın ölçersen düşük çıkar ve yanıltır.

Lehimlerin veya yuvanın direncine güvenme: TP4056 sabit akım verir, fazladan direnç akımı güvenli biçimde
sınırlamaz, yalnız o noktayı ısıtır.

> [!WARNING]
> **Akımı düşürene kadar** tacı kafandan çıkarıp yanmaz bir yüzeyde ve başındayken şarj et, yeşil ışık yanınca fişi çek.
> Kutu elini üstünde tutamayacağın kadar ısınırsa hemen çek. Şişen, kokan, sızdıran veya ezilen pili bir daha kullanma.

## 3. PS3 Eye modifikasyonu

Amaç: kameranın görünür ışığı görmemesi, yalnız 880 nm LED'leri görmesi. Fabrika çıkışı kamera
bunun tersini yapar, çünkü lensin arkasındaki IR-cut camı kızılötesini keser.

**Gerekenler:** küçük tornavida, maket bıçağı, C-41 banyolu renkli negatif filmin siyah ucu, makas, bant.

**Başlamadan önce lense bak.** Bombeli (çoğunlukla Namtai) lenste filtre ayrı bir cam plakadır ve
sökülür. Düz (Foxconn) lenste filtre merceğe kaplıdır, aşağıdaki adımlar onda işe yaramaz. Kaplamayı
zımparayla almak gerekir; bu daha zordur ve merceği bozabilir.

> **Yardımcı videolar (İngilizce)**
> - [Gövdeyi açma](https://www.youtube.com/watch?v=GSLSMJFv-m4) (5 dk): vidalar, ayak, anakart ve lensin sökülmesi. İki lens tipinde de aynıdır.
> - [Bombeli lensin baştan sona modifikasyonu](https://www.youtube.com/watch?v=TIUhN7LTSf8) (26 dk): IR-cut camını sökme, filtre takma, toplama.
>   Videoda disket filtresi lensin **arkasına** takılıyor ve lens kırmızı noktada kalıyor. Burada iki kat film lensin
>   **önünde**, lens mavi noktada.
> - [Düz lensin modifikasyonu](https://www.youtube.com/watch?v=ptKp1YRhF0g) (9 dk): kaplamayı 1500, 2000 ve 2500 kumla alma.

### Gövdeyi aç ve IR-cut camını çıkar

1. Kamerayı USB'den çıkar. Arkadaki 4 vidayı söküp gövdeyi aç.
2. Lens bloğunu sensörden ayır. Sensöre dokunma, tozdan koru.
3. Lens bloğunun **sensöre bakan** yüzünde pembe/mor yansıyan küçük kare camı bul. Bu IR-cut filtredir.
4. Maket bıçağının ucunu camın kenarına sok ve yavaşça kanırtarak kaldır. Cam çatlayabilir; gözlük
   tak ve kırıntıları lensin içine düşürme. Ana merceğe dokunma.
5. Lens bloğunu yerine tak.

### Negatif film filtresini tak

6. Filmin gün ışığı görmüş, simsiyah başlangıç ucundan lens çapında (~10–12 mm) **2 parça** kes.
7. İki parçayı üst üste koy ve lensin **önüne** sabitle. Lensin tamamını örtsün, kenardan ışık sızmasın.
8. Gövdeyi kapat.

Film banyo edilmiş olmalı. Turuncu kısımda keskin kenar yazıları (`200-8 KODAK`, `00` gibi) görünüyorsa
ve siyah uç mat değil parlaksa banyo edilmiştir. Banyosuz filmde metalik gümüş durur ve IR'yi de keser.
Film yerine 850 nm IR-pass akrilik veya cam filtre de kullanabilirsin.

### Lensi ayarla ve dene

9. Lens halkasını **mavi noktaya (56°)** çevir. OpenTrack'te Diagonal FOV da 56° olmalı.
10. Kamerayı bağla, pozlamayı en yükseğe al:
    - Açık bir monitöre tut: görüntü **tamamen siyah** olmalı. Işık görünüyorsa film tek kattır,
      banyosuzdur ya da kenardan sızdırıyordur.
    - TV veya klima kumandasını tut, bir tuşa bas: LED **parlak** yanıp sönmeli. Görünmüyorsa IR-cut camı
      hâlâ yerindedir.
11. Görüntü hafif bulanıksa düzeltmeye çalışma. LED'in 5–8 piksellik bir daire olması takibi iyileştirir.

## 4. LED'leri zımparalama

VTE1291-1H'nin ışını ±12° ile dardır; baş dönünce kamera LED'i göremez. Kubbeyi düzleştirip
matlaştırmak ışığı geniş açıya yayar. **Bunu LED'leri kola takmadan ve lehimlemeden önce yap.**

**Gerekenler:** 400–600 kum ve 600–800 kum zımpara, düz bir yüzey, toz maskesi. Yedek LED bulundur.

> **Yardımcı videolar**
> - [Şeffaf LED'i zımparayla matlaştırma](https://www.youtube.com/watch?v=QzpzEunMxT0) (1 dk)
> - [Zımparanın ışık açısına etkisi](https://www.youtube.com/shorts/kz-H-ogm8os) (21 sn): farklı kumların karşılaştırması
>
> İkisinde de LED matkapla döndürülüyor. Elle yapmak daha yavaştır ama tele fazla yaklaşmayı önler. Matkap
> kullanırsan düşük devirde çalış ve sık sık dur.

1. **Sınırı belirle.** LED'e yandan bak: içteki metal çanağı ve ince altın teli bul. Zımpara bunlara
   **en az 1–1,5 mm** kala durmalı. Tele değerse LED bozulur.
2. **Düzleştir.** 400–600 kum zımparayı düz yüzeye koy. LED'i dik tut, dairesel hareketlerle kubbe
   tamamen düz olana kadar zımparala (~1,5–2 mm). Sık sık durup yandan mesafeye bak.
3. **Matlaştır.** 600–800 kum veya tırnak törpüsüyle düz ucu ve üst yan kenarları buzlu cam gibi yap.
4. **Dene.** LED'i **56 Ω dirençle** besle, telefonun ön kamerasıyla bak. Yandan bakınca da parlak görünmeli.
   Üçünün parlaklığı birbirine yakın olsun.

Kubbeyi yan keskiyle kesme, LED çatlar. 2500 kum su zımparası kullanma; yüzeyi matlaştırmaz, parlatır.

## 5. Montaj

### Sol kutu
Düzen: kart altta yatık, pil üstünde, anahtar arkada. Önce kabloları lehimle, sonra yerleştir.

1. `sarj_surgusu`nu kutunun arka duvarındaki yuvaya açık yüzden indir. Tutamak pencereden dışarı bakar.
2. Anahtarı portun üstündeki yuvaya koy: mandal duvardaki yarıktan ve sürgünün yarığından geçsin
   (180° düz bacaklı model). Arkadaki ince yarıktan mandalı görürsün.
3. **Ölçüsüz ayar:** Sürgüyü ŞARJ konumuna (yukarı, port açık) sonuna kadar it, mandal da KAPALI'da
   (yukarı) olsun. Anahtarı, mandal sürgü yarığının alt kenarına değene kadar kaydır ve sıcak
   silikonla sabitle.
4. TP4056'yı bileşenleri **yukarı** (pile doğru), şarj LED'leri **dışa** (kapağa) gelecek şekilde dik
   indir: USB duvardaki oluğa, öteki uç öndeki oluklu dayamaya girer. USB'ye doğru it, sonra ön
   dayamadaki boşluğu küçük bir karton ya da silikonla doldur; fiş takarken kart geri kaçmasın.
5. AA yuvasını çift taraflı bantla üst bölmeye yapıştır, açık yüzü dışa baksın. **Kırmızı (+) kablolu
   uç arkaya (porta yakın)** gelsin. Siyah kablo yuvanın altındaki boşluktan arkaya döner.
![Kutunun içi: pil, TP4056 ve kablolar](build-photos/battery-box-inside.jpg)

> **Dikkat:** Fotoğraftaki yapımda pil yuvası ters yöndedir, pilin **−** ucu porta yakındır. Tasarımda ve
> kapağın iç yüzündeki işaretlerde ise **+** ucu porta yakındır. Yuvayı fotoğraftaki gibi takarsan
> kapaktaki işaretlere uyma, pili yuvanın kendi +/− yönüne göre tak.

6. Kapağı arkadan öne sür; sonunda küçük çıkıntıya oturur. İç yüzündeki + ve - pilin yönünü gösterir.

### Pili değiştirme
1. Sürgüyü ŞARJ konumuna al (LED kapalı), kapağı arkaya çekip çıkar, pili dışa doğru al.
2. Yeni pili kapaktaki + / - yönünde tak. Ters takma: kart bozulabilir, pil tehlikeli biçimde ısınabilir.
3. LED'ler yanmazsa Type-C'yi birkaç saniye takıp çıkar; koruma devresi uyanır.
4. Pili ayrı şarj edeceksen yalnız 3.7 V Li-ion (4.2 V'ta biten) ve 14500 destekleyen, akımı 500 mA veya altında olan
   alet kullan.

### Sağ kol
1. LED'i arkadaki cepten öne doğru it, flanşı dayanana kadar. Arkadan bir damla yapıştırıcı.
2. Her LED'in iki kablosunu kol kanalından hazneye getir (jumper kablonun uçlarındaki soketleri kes). Dirençleri haznede
   lehimle, makaronla (alt LED'in kabloları orta LED'in cebinden geçer), kapağı bir damla silikonla kapat. Bunu taca takmadan önce yap:
   kablo oluğu taç bandının altında kalır. Kanalda iki kablo **üst üste** durur; birkaç noktada
   silikonla sabitle. Üç direnç haznede **yan yana** dizilir, üst üste binerse kapak kapanmaz.

### Taç
1. 2.5 mm süngeri iç yüze yapıştır.
2. Kutuyu taç bacağına **arkadan öne**, LED kolunu **önden arkaya** sürerek kırlangıçlara
   dayanana kadar geçir. Kutunun altındaki deliğe ~25 mm uzunlukta 1.75 mm filament sok: kutuyu
   kilitler, çekince kutu sökülür. LED kolunu bir damla yapıştırıcıyla sabitle.
3. Kırmızı ve siyah kabloyu dış yüzdeki eğik kanala **tek tek** bastır; tırnakların altında yan yana dururlar. Sol ucu kutunun sırtındaki deliğe, sağ ucu kolun
   üst oluğundan hazneye girer. Kabloyu lehimlemeden önce bu yoldan geçir.

### Tripod adaptörü
1. 1/4"-20 somunu **üstten** altıgen yuvaya bırak, dibe otursun; kenarına bir damla yapıştır.
2. Kamerayı ayağıyla platforma koy, açık kenar öne baksın.
3. Kablo bağlarını boynun iki yanından, karşılıklı yarıklardan geçir; alttaki oluklara gömülür.

## 6. Şarj kilidi nasıl çalışır?

| Şarj: port açık, LED'ler kapalı | Kullanım: port kapalı, LED'ler açık |
|:-:|:-:|
| <img src="build-photos/charging-position.jpg" width="380" alt="Sürgü yukarıda, Type-C açık"> | <img src="build-photos/on-position.jpg" width="380" alt="Sürgü aşağıda, Type-C kapalı"> |

Anahtarı yalnız sürgü hareket ettirir:

| Sürgü | Type-C | LED'ler |
|---|---|---|
| Aşağı (sonuna kadar; iri mandalda ~1 mm yukarıda durabilir) | Kapalı | **AÇIK** |
| Ortada | Kısmen/tamamen örtülü | Son konumunda kalır |
| Yukarı (sonuna kadar) | **Açık** | **KAPALI** |

Anahtar, yukarı hareketin son 2–3 mm'sinde kapanır. En büyük standart fiş gövdesi ancak son
0.3 mm'de tam oturabildiği için o noktada anahtar yarı strokunu geçmiş olur. İnce gövdeli
fişlerde bu pay daha küçüktür: sürgüyü her zaman sonuna kadar it.

## 7. Şartnameden bilinçli sapmalar

| Konu | İstenen | Yapılan | Neden |
|---|---|---|---|
| LED düzeni | Üst (0, 40), ön (72, 5), alt (0, -40) | Üst (27, 43), orta (0, 0), alt (74, -62) | Gerçek TrackClip Pro düzeni ve OpenTrack Clip modeli |
| Tripod somunu | Alttan giren yuva, üstte Ø7.5 kör delik | Üstten giren yuva, altta 1.6 mm omuz, üstte 6 mm boşluk | Vida sıkılınca somunu aşağı çeker; alttan giren somun yuvadan çıkar |
| Kablo bağı yarığı | 4 | 8 | Merkezdeki bağ kameranın boynuna çarpar; çiftler iki yandan geçer |
| Platform dudağı | Çepeçevre | Ön kenar açık | Ayak 55 mm'den derinse yine oturur |
| Kablo kanalı | 2.2 × 2.0 mm | 3.6 × 2.3 mm, 45° eğik | Ø1.6 iki jumper kablo sığsın; düz kanalın tavanı havada basılırdı |
| Sol taraf ağırlığı | 35–40 g | ~54 g | Pil, yuva ve kartlar tek başına ~28 g; istenen hazneler kutuyu büyütüyor |
| Sağ taraf ağırlığı | 10–15 g | ~16 g (%100 dolu hesap) | Kol inceltildi; dolu bas |
| CAD dili | OpenSCAD / CadQuery | build123d | Proje ortamı bu; CadQuery ile aynı çekirdek |

## 8. Ağırlık merkezi

Her şey takılıyken (hesap, tartılmadı): toplam ~99 g, merkez orta çizginin **~37 mm solunda**,
bandın 2 mm önünde, tepesinin 72 mm altında. Tam ortalamak için sağ kola ~45 g gerekir.
Parçaları tartarsan gramları `3d-models/source/scripts/components.py` başında değiştirip çalıştır:

(bkz. bölüm 9)

## 9. Modeli değiştirmek

Komutları `3d-models/source` klasöründe çalıştır. Kurulum:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

STL ve STEP üret (`exports/` klasörüne yazar), sonra geçme ve çakışma testini çalıştır:

```powershell
.\.venv\Scripts\python.exe models\headtracker_taci.py
.\.venv\Scripts\python.exe models\ps3eye_tripod.py
.\.venv\Scripts\python.exe scripts\check_headtracker.py
```

3MF'leri ve 3B önizlemeyi (`previews/headtracker_3d.html`) yenile:

```powershell
.\.venv\Scripts\python.exe scripts\export_3mf.py
.\.venv\Scripts\python.exe scripts\build_viewer.py
```
