# Wireless DIY IR Head Tracker

[Türkçe](README.md) · **English**

A wireless 6-DOF infrared head tracking headband for sim games, plus a tripod adapter for the Sony PS3 Eye. It leaves your ears free, so it works well with in-ear monitors (IEMs). Through OpenTrack it works with games that support TrackIR/FreeTrack: Assetto Corsa, ACC, MSFS 2020, DCS World, iRacing, BeamNG.drive and others.

![Finished head tracker](docs/build-photos/front.jpg)

| Rear | Inside the box | 3D model |
| :-: | :-: | :-: |
| <img src="docs/build-photos/rear.jpg" width="280" alt="Headband and left box"> | <img src="docs/build-photos/battery-box-inside.jpg" width="280" alt="Battery, TP4056 and wiring"> | <img src="3d-models/previews/assembly.png" width="280" alt="Assembled 3D model"> |

## 3D preview

[![Inspect the model in 3D in your browser](docs/3d-viewer.png)](https://htmlpreview.github.io/?https://github.com/ghostkronos/diy-wireless-ir-headtracker/blob/main/docs/3d-viewer.html)

**[Open the model in your browser](https://htmlpreview.github.io/?https://github.com/ghostkronos/diy-wireless-ir-headtracker/blob/main/docs/3d-viewer.html)** or click the image. Drag to rotate, pull the parts apart ("Parçalara ayır"), move the charge slider ("Şarj sürgüsü") and show the internals ("İç bileşenler"). The viewer's labels are in Turkish. It is about 4 MB, so it may take a few seconds to load.

## Demo video

[![Watch the demo on YouTube](docs/demo-video.jpg)](https://youtu.be/7P5NgwGz_m0)

In-game test. Click the image to watch on YouTube.

| | This project | TrackIR 5 |
| :-- | :-- | :-- |
| Approximate cost (Türkiye) | **~1,450 TL** without spares, ~1,700 TL with spares (including ~110 g of filament) | ~7,000–8,500 TL |
| On your head | Wireless, 14500 Li-ion cell | Wired |
| Frame rate | 320×240 @ 150 FPS or 640×480 @ 75 FPS | 120 FPS |
| Battery life | ~6–7.5 h (calculated) | — |

> [!WARNING]
> This project contains a Li-ion cell. Use only a TP4056 board with protection (DW01A + 8205A), never insert the cell backwards, and read the [safety rules](#safety-rules) first.

## How it works

Three 880 nm IR LEDs sit on an arm on the right side of the headband. A PS3 Eye with a visible-light-blocking film filter sees only those three points, and OpenTrack works out the head's rotation and position from them.

- **Why not AI face tracking?** With a 1080p 30 FPS webcam, frame time, the neural network and heavy smoothing add up to roughly 70–110 ms. IR point tracking takes about 10–25 ms and is not affected by facial expressions or room light.
- **Why the PS3 Eye?** Most modern webcams compress video with MJPEG/H.264, which adds latency. The PS3 Eye streams raw frames.

Latency figures are estimates and have not been measured with instruments.

## Parts

| Part | Notes | Qty |
| :-- | :-- | :-: |
| Sony PS3 Eye (SLEH-00448) | **Convex** lens version, usually made by Namtai | 1 |
| Excelitas VTE1291-1H IR LED | 880 nm, 5 mm, V<sub>f</sub> 1.5 V, 100 mA max, ±12° | 3 |
| 14500 Li-ion cell | 3.7 V, 900 mAh, button top | 1 |
| Single AA holder | Wired, ~58 × 17 × 16 mm | 1 |
| TP4056 USB-C board | **With DW01A + 8205A**, `B+ B- OUT+ OUT-` pads | 1 |
| IC205 mini slide switch | Straight 180° pins | 1 |
| 56 Ω 1/4 W resistor | One per LED | 3 |
| Wire and heat-shrink | 26–28 AWG or jumper wire | 1 set |
| Developed C-41 negative film leader | The black end, **2 layers** | 1 strip |
| Printing and hardware | PLA/PETG, 1/4"-20 hex nut, 2.5 mm foam tape, 4 zip ties | 1 set |

On flat-lens (Foxconn) cameras the IR-cut filter is coated onto the lens. It [can be sanded off](https://www.youtube.com/watch?v=ptKp1YRhF0g), but that is harder and riskier.

## PS3 Eye modification

1. Unplug the camera, remove the 4 rear screws and open the case.
2. On the **sensor side** of the lens block, find the small square glass with a pink/purple reflection. Pry it off gently from the edge with a craft knife. Wear eye protection and do not touch the main lens.
3. Cut two 10–12 mm pieces from the black leader of developed colour negative film. Stack them and fix them in front of the lens, with no light leaking around the edge.
4. Set the lens ring to the **blue dot (56°)**.
5. **Test at maximum exposure:** a lit monitor should look completely black, and the LED of a TV remote should look bright.

A slightly blurry image helps: a 5–8 pixel blob gives OpenTrack a better sub-pixel centre.

## Widening the LEDs

The LEDs have a narrow ±12° beam, so the dome must be sanded for tracking to hold when you turn your head.

1. Sand the dome **completely flat** (~1.5–2 mm) with 400–600 grit on a flat surface.
2. Stop at least **1–1.5 mm** before the internal metal cup and bond wire. Do not cut the dome off with pliers.
3. Frost the flat end with 600–800 grit. Do not use 2500 grit, which polishes instead of diffusing. Wear a dust mask.

## Electronics

![Wiring diagram](docs/wiring-diagram.svg)

The LEDs are wired in **parallel**, each with its own resistor. Three in series would need 4.5 V, more than the cell supplies.

| Resistor | LED current (3.7 / 4.2 V) | Total | Battery life (900 mAh) |
| :-- | :-: | :-: | :-: |
| 82 Ω | 27 / 33 mA | 80–99 mA | ~9–11 h |
| 68 Ω | 32 / 40 mA | 97–119 mA | ~7.5–9 h |
| **56 Ω (used)** | **39 / 48 mA** | **118–145 mA** | **~6–7.5 h** |
| 47 Ω | 47 / 57 mA | 140–172 mA | ~5–6.5 h |

### Safety rules

1. **Solder with the cell removed.** The flat contact is positive (`B+`), the spring is negative (`B-`). Reversed polarity destroys the TP4056.
2. **Check the charge current.** TP4056 boards usually ship set to 1 A (R<sub>prog</sub> 1.2 kΩ), which is high for a 900 mAh cell. Check your cell's limit; 2.4 kΩ gives about 500 mA.
3. **Charge with the switch off.** The slider on the box enforces this: the port opens only when the switch is off.
4. **Never put a regular AA battery in the holder.** The TP4056 would try to charge it.
5. Insulate every joint, and **test before closing the box**. 880 nm light is invisible, so check with a phone's front camera.

## 3D printed parts

![Exploded view](3d-models/previews/exploded.png)

| | File | Part | Material | Walls | Infill |
| :-: | :-- | :-- | :-- | :-: | :-: |
| <img src="3d-models/previews/tac_iskeleti.png" width="150" alt="Headband"> | [`tac_iskeleti`](3d-models/stl/tac_iskeleti.stl) | Headband | PETG | 5 | 100% |
| <img src="3d-models/previews/sol_kutu.png" width="150" alt="Left box"> | [`sol_kutu`](3d-models/stl/sol_kutu.stl) | Left battery box | PETG/PLA | 3 | 20% |
| <img src="3d-models/previews/kutu_kapagi.png" width="150" alt="Box lid"> | [`kutu_kapagi`](3d-models/stl/kutu_kapagi.stl) | Box lid | Same as box | 3 | 100% |
| <img src="3d-models/previews/sarj_surgusu.png" width="150" alt="Charge slider"> | [`sarj_surgusu`](3d-models/stl/sarj_surgusu.stl) | Charge interlock slider | PETG | 3 | 100% |
| <img src="3d-models/previews/sag_led_kolu.png" width="150" alt="Right LED arm"> | [`sag_led_kolu`](3d-models/stl/sag_led_kolu.stl) | Right LED arm | PLA/PETG | 4 | 100% |
| <img src="3d-models/previews/direnc_kapagi.png" width="150" alt="Resistor cover"> | [`direnc_kapagi`](3d-models/stl/direnc_kapagi.stl) | Resistor cover | Same as arm | 3 | 100% |
| <img src="3d-models/previews/ps3eye_tripod.png" width="150" alt="Tripod adapter"> | [`ps3eye_tripod`](3d-models/stl/ps3eye_tripod.stl) | PS3 Eye 1/4"-20 tripod adapter | PLA/PETG | 4 | 30% |

0.4 mm nozzle, 0.2 mm layers, one of each. **No supports, and do not rotate the parts.** The same parts are available as [STL](3d-models/stl), [3MF](3d-models/3mf) and [STEP](3d-models/step).

- [Print and assembly guide](docs/build-guide.md) (Turkish)
- [Interactive 3D viewer](https://htmlpreview.github.io/?https://github.com/ghostkronos/diy-wireless-ir-headtracker/blob/main/docs/3d-viewer.html) (Turkish): opens in your browser. For offline use, download the [HTML file](docs/3d-viewer.html).
- [Parametric source](3d-models/source): build123d (Python). Change `BAND_INNER_WIDTH` if the band is too tight or too loose.

Calculated weight is about 99 g (left ~54 g, band ~29 g, right ~16 g). The centre of mass sits about 37 mm left of centre.

## OpenTrack setup

1. Install the PS3 Eye driver. The profiles here use the camera name `PS3 Eye open driver`; with CL-Eye Driver, select the camera again.
2. In [OpenTrack](https://github.com/opentrack/opentrack/releases), choose **Input** `PointTracker 1.1`, **Output** `freetrack 2.0 Enhanced` (`Enable both`) and **Filter** `Accela`.
3. Load a [profile](opentrack-profiles), then run **Model Position → Calibrate** for your own head.

![LED geometry](3d-models/previews/led-geometry.png)

PointTracker 1.1 → **Model → Clip**, all values positive:

| | Y | Z |
| :-- | :-: | :-: |
| Top-Mid | **43 mm** | **27 mm** |
| Mid-Bottom | **62 mm** | **74 mm** |

**I use 320×240 @ 150 FPS.** That profile is a copy of my own OpenTrack `user.ini`.

| Setting | [**My setup**](opentrack-profiles/pointtracker-320x240-150fps.ini) | [Alternative](opentrack-profiles/pointtracker-640x480-75fps.ini) |
| :-- | :-: | :-: |
| Resolution and FPS | **320×240 @ 150** | 640×480 @ 75 |
| Diagonal FOV | 56° | 56° |
| Exposure / Gain | 120 / 0 | 70 / 0 |
| Threshold (automatic off) | 120 | 120 |
| Min / Max size | 2 / 50 px | 3 / 20 px |
| Rotation Smoothing / Deadzone | 0.90° / 0.01° | 0.40° / 0.03° |
| Position Smoothing / Deadzone | 0.50 / 0.05 mm | 0.70 / 0.05 mm |
| Yaw / Pitch curve | Linear, 2× | Linear, 1× |
| Center key | `Home` | `Home` |

At 320×240 the centre jitters once Rotation Smoothing drops below 0.9°. 640×480 needs less filtering, but each frame takes twice as long.

**[OpenTrack tuning guide →](docs/tuning-guide.en.md)** lists every option with its range and default, and walks you through finding your own best values.

## Helpful videos

Videos by other creators for the harder steps.

| Topic | Channel | Length |
| :-- | :-- | :-: |
| [PS3 Eye: opening the case](https://www.youtube.com/watch?v=GSLSMJFv-m4) | DelanClip | 5:02 |
| [PS3 Eye: convex lens modification](https://www.youtube.com/watch?v=TIUhN7LTSf8) | Grass Monkey | 25:51 |
| [PS3 Eye: flat lens modification](https://www.youtube.com/watch?v=ptKp1YRhF0g) | DelanClip | 8:43 |
| [Frosting an LED with sandpaper](https://www.youtube.com/watch?v=QzpzEunMxT0) | Food for Dude | 1:23 |
| [How sanding changes the LED angle](https://www.youtube.com/watch?v=kz-H-ogm8os) | Tomislav Mijic | 0:21 |
| [Wiring a TP4056](https://www.youtube.com/watch?v=9dXDYr-4kTw) | Just Botond | 4:30 |
| [OpenTrack: 3-point IR setup](https://www.youtube.com/watch?v=t2QegldGG4A) | oxydanyl | 6:13 |
| [OpenTrack: calibration](https://www.youtube.com/watch?v=U-7gnucEIKg) | DelanClip | 5:47 |
| [OpenTrack: mapping curves](https://www.youtube.com/watch?v=u0TBI7SoGkc) | Trackhat | 1:43 |

- The convex lens video fits a floppy disk filter **behind** the lens and stays on the red dot. This build uses two layers of film **in front of** the lens and the blue dot.
- The LED videos spin the LED in a drill. Sanding by hand is slower but makes it easier to stop before the bond wire.
- DelanClip, Grass Monkey and Trackhat sell their own head trackers and are not affiliated with this project.

## Troubleshooting

| Symptom | Fix |
| :-- | :-- |
| Jitter when looking straight ahead | Gain 0, automatic threshold off, lens on the blue dot. If it persists, [tune the filter](docs/tuning-guide.en.md#5-tune-the-filter-accela) or switch to 640×480 @ 75 FPS. |
| Cockpit shifts or jumps when you turn | Check the LED dimensions (43 / 27 / 62 / 74) and repeat Model Position → Calibrate. |
| Tracking drops at large angles | Check that the LED ends are flat and frosted, move the camera slightly **right** of centre, and lower the threshold by 15–20. |
| LEDs do not light | Check with a phone's front camera first, then LED polarity (long leg +), switch pins and parallel wiring. After a cell swap, plug in USB-C for a few seconds to wake the protection circuit. |

## License

[MIT](LICENSE). The 3D viewer bundles three.js, see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

TrackIR and TrackClip Pro are trademarks of NaturalPoint, PlayStation Eye is a trademark of Sony. This project is not affiliated with either company.
