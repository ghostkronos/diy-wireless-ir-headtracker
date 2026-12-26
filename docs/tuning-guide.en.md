# OpenTrack tuning guide: find your own values

[← README](../README.en.md) · [Türkçe](tuning-guide.md)

The profiles here are starting points. LED brightness, distance to the camera, room light and how you move your head all differ, so your best values will too.

**Three rules**

1. **Keep the order:** image, then model, then filter, then curves. Hiding a bad image with filtering only adds latency.
2. **Change one setting at a time**, then test.
3. Save a copy of the profile first, and save every version you like under its own name.

## All options

**My setup** is the `user.ini` I actually use, included as [`pointtracker-320x240-150fps.ini`](../opentrack-profiles/pointtracker-320x240-150fps.ini). The **alternative** is [`pointtracker-640x480-75fps.ini`](../opentrack-profiles/pointtracker-640x480-75fps.ini).

| Setting | Range | OpenTrack default | **My setup** | Alternative | Raising it |
| :-- | :-: | :-: | :-: | :-: | :-- |
| Resolution | 320×240 / 640×480 | 640×480 | **320×240** | 640×480 | Finer angles, less jitter, lower max FPS |
| FPS | Up to 187 at 320×240, 75 at 640×480 | 30 | **150** | 75 | Less frame delay, darker image |
| Diagonal FOV | 56° / 76°, must match the lens | 56° | **56°** | 56° | Not a preference |
| Exposure | 0–255 | 255 | **120** | 70 | Brighter LEDs and background |
| Gain | 0–63 | 30 | **0** | 0 | Brighter but noisier |
| Automatic threshold | On / off | On | **Off** | Off | — |
| Threshold | 0–255 | 128 | **120** | 120 | Only bright pixels count, blobs shrink |
| Min size | px | 2.5 | **2** | 3 | Rejects specks, may lose distant LEDs |
| Max size | px | 50 | **50** | 20 | Accepts larger lights as points |
| Clip Top-Mid Y / Z | mm | 40 / 30 | **43 / 27** | 43 / 27 | Fixed by the print |
| Clip Mid-Bottom Y / Z | mm | 70 / 80 | **62 / 74** | 62 / 74 | Fixed by the print |
| Model position X / Y / Z | mm | 0 / 0 / 0 | **107 / −88 / 32** | 106 / −81 / 57 | Personal, found by Calibrate |
| Rotation Smoothing | 0.05–2.5° | 1.5° | **0.90°** | 0.40° | Less jitter, more latency |
| Rotation Deadzone | 0–0.2° | 0.03° | **0.01°** | 0.03° | Calmer centre, small moves are lost |
| Position Smoothing | 0.05–1.5 mm | 1.0 mm | **0.50 mm** | 0.70 mm | Less jitter, more latency |
| Position Deadzone | 0–1 mm | 0.1 mm | **0.05 mm** | 0.05 mm | Calmer centre, small moves are lost |
| Yaw max input → output | 10–180° | 180 → 180° | **90 → 180° (2×)** | 180 → 180° (1×) | A smaller input turns the view faster |
| Pitch max input → output | 10–180° | 90 → 90° | **45 → 90° (2×)** | 90 → 90° (1×) | A smaller input turns the view faster |
| Roll max input → output | 10–180° | 180 → 180° | **180 → 180° (1×)** | 180 → 180° (1×) | — |
| X / Y / Z max input → output | 10–600 cm | 30 → 75 cm | **30 → 75 cm (2.5×)** | 30 → 75 cm (2.5×) | — |
| Center key | Any key | — | **Home** | Home | — |

Defaults and ranges come from the OpenTrack source code and may differ slightly between versions. Keep `Dynamic pose` **off**; OpenTrack recommends it only for the Cap model.

## 1. Pick a camera mode

| Mode | Frame time | Best for |
| :-- | :-: | :-- |
| **320×240 @ 150** (my setup) | 6.7 ms | Fast head movement; needs more filtering at the centre |
| 320×240 @ 187 | 5.3 ms | Fastest; darker, go back to 150 if USB drops frames |
| **640×480 @ 75** | 13.3 ms | Sitting far away, or jitter at the centre |
| 640×480 @ 60 | 16.7 ms | If 75 FPS is unstable |

Play 5–10 minutes with each profile. If jitter bothers you, choose 640×480; if lag bothers you, choose 320×240. Repeat steps 2, 3 and 5 after switching.

## 2. Clean up the image

> **Video:** [Using a 3-point IR model with OpenTrack](https://www.youtube.com/watch?v=t2QegldGG4A) (6 min): point size, threshold, filter and curves. It is from 2015, so the filter window looks different, but the logic is the same.

Sit as you do when playing and watch the PointTracker preview.

1. Turn off auto exposure, gain and white balance. **Set Gain to 0.**
2. **Exposure:** start high and drop in steps of 10 until the background is black and the three LEDs are clean circles. Aim for 5–8 px at 640×480, about half that at 320×240. If the LEDs are dim even at 255, check the battery and film filter first, then raise Gain in steps of 5.
3. **Automatic threshold off, Threshold 120.** Raise by 10 if extra points appear, lower by 10 if an LED drops out when you turn.
4. **Min / Max size:** set Min as high as possible while the farthest, most turned LED is still seen. Set Max slightly above the size of the closest LED.

**Check:** move your head to the most extreme angles you use. There must always be **exactly three points**. If not, fix the LED frosting, camera position or threshold before going on.

## 3. Set up the model and your head

> **Video:** [Model position calibration](https://www.youtube.com/watch?v=U-7gnucEIKg) (6 min): how to move your head, and why the camera should sit slightly toward the clip side.

1. Enter the **Model → Clip** dimensions: 43 / 27 / 62 / 74. For your own design, measure the **perpendicular** distances between LED tips.
2. **Model position → Calibrate:** start, turn slowly left-right and up-down without shifting your head, then stop. Do not copy my values.
3. **Check:** turn your head in place. X, Y and Z should barely move. If they do, calibrate again.

## 4. Make the curves straight for now

A 2× curve also doubles jitter. Set yaw to 180 → 180 and pitch to 90 → 90, and delete any points. You will build the final curve in step 6.

## 5. Tune the filter (Accela)

Find the **lowest** values that hide jitter.

1. Set both Deadzones to 0, Rotation Smoothing to 0.30° and Position Smoothing to 0.30 mm.
2. In game, look at a distant fixed point and hold still.
3. If it jitters, **raise Rotation Smoothing by 0.05°**. When it stops, add one more step.
4. If a tiny shimmer remains, **raise Rotation Deadzone by 0.01°**. Stay at or below 0.05°, or slow movement feels stepped.
5. Do the same for position, with 0.1 mm smoothing steps and 0.05 mm deadzone steps.
6. Turn quickly and stop. If the view trails behind, go back one step.

| Mode | Rotation Smoothing | Rotation Deadzone | Position Smoothing | Position Deadzone |
| :-- | :-: | :-: | :-: | :-: |
| 320×240 | 0.85–0.95° | 0.01–0.10° | 0.50–0.80 mm | 0.05–0.10 mm |
| 640×480 | 0.35–0.50° | 0.03–0.05° | 0.60–1.00 mm | 0.05–0.10 mm |

If you need far more than this, the problem is the image. Go back to step 2.

## 6. Build your curve (Mapping)

> **Video:** [Using the mapping window](https://www.youtube.com/watch?v=u0TBI7SoGkc) (2 min): what the axes mean, and points that soften the centre.

With no points, OpenTrack draws a straight line from zero to the max input and output. That is why my yaw of 90 → 180 runs at **2×**: turning 20° moves the view 40°.

1. **Measure your comfortable angle:** how far can you turn while still looking at the screen? Read the raw yaw value. With one monitor it is usually 15–25°.
2. **Pick a target:** about 60–70° in game for a side mirror, 120° or more for looking behind.
3. Add those two numbers as a point.
4. **Keep the centre calm:** leave 0–2° at 1×.
5. Do the same for pitch, then check the filter again. A steeper curve magnifies jitter, so you may need 0.05–0.10° more Rotation Smoothing.

| Option | Yaw (head → game) | Pitch (head → game) | Best for |
| :-- | :-- | :-- | :-- |
| One to one | 180 → 180 (1×) | 90 → 90 (1×) | Triple monitors, testing |
| **Linear 2×** (my setup) | 90 → 180 | 45 → 90 | Predictable, easy to get used to |
| Calm centre, racing | 0→0, 2→2, 15→65, 25→120 | 0→0, 2→2, 15→50, 25→85 | Single monitor, mirrors and apexes |
| Calm centre, flight | 0→0, 2→2, 15→65, 25→140 | Same, with Asymmetric mapping for lower panels | MSFS, DCS |

- **Roll:** 15 → 8–10°, or off for racing.
- **X / Y / Z:** the default 30 → 75 cm is 2.5×. If that is too much, try 10 → 15–20 cm.
- **Centering method:** `Point`. **Relative translation** off, **Neck** 0 cm.

## 7. Test in a real game

Check looking straight ahead, a slow mirror glance, fast left-right looks and leaning in. Decide after 20–30 minutes, because every new curve feels odd at first. Then save the profile.

## What to change for each symptom

| Symptom | First | Then |
| :-- | :-- | :-- |
| Jitter looking straight ahead | Gain 0, automatic threshold off, exposure | Rotation Smoothing +0.05°, or 640×480 |
| Lag when turning | Rotation Smoothing −0.05° | 320×240 @ 150 |
| Slow movement feels stepped | Rotation Deadzone −0.01° | Rotation Smoothing −0.05° |
| Tracking drops when turning | Threshold −10, Exposure +10 | Move the camera slightly right, check LED frosting |
| A fourth point appears | Cover windows, lamps and reflections | Threshold +10, Min size +1, lower Max size |
| Cockpit slides when turning | Clip dimensions | Calibrate again |
| Centre drifts over time | Press the Center key | Check that the headband is not slipping |
| Centre is too sensitive | Make 0–2° of the curve 1× | Rotation Deadzone +0.01° |
| Looking at mirrors is tiring | Raise the curve at 15° | Lower the max input |

If you want to help others, open an issue with your distance, resolution, exposure, threshold, filter values, curves and game.
