"""Headtracker montaj testi: sanal bileşenlerle geçme, çakışma, kilit ve LED konumu.

Kullanım: .venv/Scripts/python.exe scripts/check_headtracker.py   (0 = hepsi geçti)
"""

import math
import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "models"))
sys.stdout.reconfigure(encoding="utf-8")

from build123d import Cylinder, GeomType, Pos, Rectangle, Rot, SlotOverall, Plane, extrude  # noqa: E402

import headtracker_taci as h  # noqa: E402
from components import (  # noqa: E402
    LARGE, PHOTO, SMALL, balance, band_wires, battery_holder, charger, make_components, switch,
)

F = h.PRINT_FLOOR
TOUCH = 0.02  # mm³; bunun altı yüzey teması sayılır
failures = 0


def check(name, ok, detail=""):
    global failures
    failures += not ok
    print(f"[{'OK  ' if ok else 'HATA'}] {name}{'  ' + detail if detail else ''}")


def overlap(a, b):
    common = a & b
    if common is None:
        return 0.0
    return sum(s.volume for s in common.solids())


def on_offset(dim):
    """Mandalı AÇIK'a tam ittiğinde sürgünün durduğu yer (0 = en alt)."""
    return max(0.0, dim[3] - dim[6] - (h.KNOB_W - h.SWITCH_TRAVEL)) + 0.02


def usb_plug(gap=0.0):
    """USB-IF azami gövde 12.35 x 6.5; gap = tam oturmaya kalan mesafe."""
    z = F + h.USB_W_AXIS
    face = h.U_WALL0 - gap
    plane = Plane.YZ.offset(face - 20)
    mold = extrude(plane * Pos(0, z) * SlotOverall(12.35, 6.5, rotation=90), amount=20, dir=(1, 0, 0))
    return mold


box, lid, band, clip = h.make_box(), h.make_lid(), h.make_band(), h.make_clip()
cover = h.make_res_cover()

print("== Bileşen geçmeleri (en büyük datasheet ölçüleri)")
for name, part in {
    "AA pil yuvası 58x17.7x16.5": battery_holder(),
    "TP4056 HW-373 28x17.6": charger(),
    "TP4056 takılırken (0.6 mm önde)": charger(0.6),
    "Anahtar küçük uç AÇIK": switch(True, SMALL),
    "Anahtar küçük uç KAPALI": switch(False, SMALL),
    "Anahtar fotoğraf ölçüsü AÇIK": switch(True, PHOTO),
    "Anahtar fotoğraf ölçüsü KAPALI": switch(False, PHOTO),
    "Anahtar büyük uç AÇIK": switch(True, LARGE),
    "Anahtar büyük uç KAPALI": switch(False, LARGE),
}.items():
    v = overlap(box, part) + overlap(lid, part)
    check(name, v < TOUCH, f"çakışma {v:.3f} mm³")
for a, b, pa, pb in (("Kart", "anahtar", charger(), switch(True, LARGE) + switch(False, LARGE)),
                     ("Kart", "pil yuvası", charger(), battery_holder()),
                     ("Anahtar", "pil yuvası", switch(True, LARGE), battery_holder())):
    check(f"{a} ile {b}", overlap(pa, pb) < TOUCH)
out = extrude(Plane.XY.offset(h.DT_FLOOR + 1) * Pos(h.U_BAT0 + 29, h.Y_BAT0 + 9) * Rectangle(50, 14.2),
              amount=40)
check("Kapak açıkken pil dışa doğru çıkar", overlap(box, out) < TOUCH)
drop = h.box(h.U_PCB0 + 0.6, h.U_PCB0 + 28.6, h.PCB_Y, h.PCB_Y + 1.6, F + 2, F + 40)
check("Kart yukarıdan yuvasına iner", overlap(box, drop) < TOUCH)

v = overlap(band, band_wires(-2))
check("İki Ø1.6 kablo taç kanalına sığıyor", v < TOUCH, f"çakışma {v:.3f} mm³")
ends = [f.center() for f in lid.faces() if f.geom_type == GeomType.CYLINDER
         and abs(f.radius - h.LED_WINDOW_D / 2) < 1e-6]
leds = [h.U_PCB0 + u for u in h.LED_WINDOW_U]
check("Pencere iki şarj LED'ini de gösteriyor",
      min(c.X for c in ends) < leds[0] and max(c.X for c in ends) > leds[1])

print("== Şarj kilidi")
worst = 0.0
for i in range(0, int(h.SHUTTER_TRAVEL) + 1):
    s = h.make_shutter(float(i))
    worst = max(worst, overlap(s, box), overlap(s, lid))
check("Sürgü tüm strokta serbest", worst < TOUCH, f"en kötü {worst:.3f} mm³")
s_on, s_open = h.make_shutter(0.0), h.make_shutter(h.SHUTTER_TRAVEL)
for label, dim in (("küçük", SMALL), ("fotoğraf", PHOTO), ("büyük", LARGE)):
    at = on_offset(dim)
    s = h.make_shutter(at)
    check(f"{label}: LED AÇIK konumunda ({at:.1f} mm) mandal AÇIK'a uyuyor",
          overlap(s, switch(True, dim)) < TOUCH)
    check(f"{label}: LED AÇIK iken fiş giremez", overlap(s, usb_plug()) > 10)
    check(f"{label}: ŞARJ konumunda mandal KAPALI'ya uyuyor",
          overlap(s_open, switch(False, dim)) < TOUCH)
    check(f"{label}: ŞARJ konumunda anahtar AÇIK kalamaz", overlap(s_open, switch(True, dim)) > 1)
check("ŞARJ konumunda 12.35x6.5 fiş tam oturur",
      overlap(s_open, usb_plug()) + overlap(box, usb_plug()) + overlap(lid, usb_plug()) < TOUCH)
fits_at = next(x / 10 for x in range(int(h.SHUTTER_TRAVEL * 10) + 1)
               if overlap(h.make_shutter(x / 10), usb_plug()) < TOUCH)
off_at = h.SHUTTER_TRAVEL - h.SWITCH_TRAVEL / 2
check("Fiş tam oturmadan anahtar yarı strokunu geçer", fits_at >= off_at,
      f"fiş {fits_at:.1f} mm, anahtar ~{off_at:.1f} mm")

outer = h._box_outer()
t = 0.8   # sürgü yuvasının çevresinde kalması gereken en az et
zone = h.box(h.U_CAV0, h.U_WALL0, h.CAV_Y0 - t, h.CAV_Y1 + t,
             F, F + h.W_LID0 - 4)
check(f"Sürgü yuvasının çevresinde en az {t} mm duvar var",
      zone.volume - overlap(zone, outer) < TOUCH)

print("== Kapak")
v = overlap(lid, box)
check("Kapak kapalıyken çakışmıyor", v < TOUCH, f"{v:.3f} mm³")
for d in (-60, -30, -8):
    v = overlap(Pos(d, 0, 0) * lid, box) + overlap(Pos(d, 0, 0) * lid, s_on)
    # Yalnız geçme çıkıntısı (kapağın esneyerek aştığı) temas edebilir
    check(f"Kapak {-d} mm açıkken yalnız geçme çıkıntısı değiyor", v < 2.5, f"{v:.3f} mm³")

print("== Montaj")
asm = h.make_assembly()
for a, b in combinations(asm, 2):
    v = overlap(asm[a], asm[b])
    if v > TOUCH or {a, b} & {"tac_iskeleti"}:
        check(f"{a} / {b}", v < TOUCH, f"{v:.3f} mm³")

pin = Pos(h.LOCK_PIN_U, 0, h.LOCK_PIN_Z) * Rot(90, 0, 0) * Cylinder(0.875, 24)
pin = h.BOX_PLACE * h.flip(pin)
check("Kilit pimi yerinde taca değmiyor", overlap(pin, asm["tac_iskeleti"]) < TOUCH)
check("Kilit pimi kutunun çıkmasını engelliyor",
      overlap(Pos(0, 1, 0) * asm["tac_iskeleti"], pin) > 1)

print("== LED konumları (üretilen geometriden ölçülür)")
bores = [f for f in clip.faces().filter_by(GeomType.CYLINDER)
         if abs(f.radius - h.LED_HOLE_D / 2) < 1e-6]
pts = []
for f in bores:
    ax = f.axis_of_rotation
    d = ax.direction if ax.direction.X > 0 else ax.direction * -1
    # Deliğin ön ağzı: en ilerideki kenarın eksen üzerindeki ortalama konumu
    rim = max((e for e in f.edges() if e.geom_type != GeomType.LINE),
              key=lambda e: e.center().X)
    samples = [rim.position_at(i / 24) for i in range(24)]
    front = sum((p - ax.position).dot(d) for p in samples) / len(samples)
    pts.append((ax.position + d * (front + h.LED_PROTRUSION / 2), d))
pts = sorted(pts, key=lambda p: -p[0].Y)
check("3 LED deliği bulundu", len(pts) == 3, str(len(pts)))
for (p, d), want, label in zip(pts, (h.LED_TOP, h.LED_MID, h.LED_BOTTOM),
                               ("Üst", "Orta", "Alt")):
    err = math.dist((p.X, p.Y, p.Z), (want[0], want[1], h.LED_AXIS_H))
    tilt = math.degrees(math.acos(min(1, d.X)))
    check(f"{label} LED: Z={p.X:.2f} Y={p.Y:.2f} açı={tilt:.1f}°", err < 0.1,
          f"sapma {err:.2f} mm")
for led, label in zip((h.LED_TOP, h.LED_MID, h.LED_BOTTOM), ("üst", "orta", "alt")):
    fr = -h.LED_PROTRUSION / 2
    dummy = h._led_frame(led) * Rot(0, 90, 0) * (
        Pos(0, 0, fr - 2.55) * Cylinder(2.5, 7.6)
        + Pos(0, 0, fr - h.LED_HOLE_L - 0.8) * Cylinder(2.95, 1.0))
    v = overlap(clip, dummy)
    check(f"Ø5.0 / Ø5.9 flanşlı LED ({label}) yuvaya giriyor", v < TOUCH, f"{v:.3f} mm³")
wd = h.WIRE_D
for led, curve, label in ((h.LED_TOP, h.ARM_TOP_CURVE, "üst"), (h.LED_BOTTOM, h.ARM_BOTTOM_CURVE, "alt")):
    pair = h._up(h._arm(led, curve)[1], h.ARM_PLATE_T + 0.02, h.ARM_PLATE_T + 0.02 + 2 * wd)
    v = overlap(clip, pair)
    check(f"İki kablo {label} kol kanalına giriyor ve taşmıyor",
          v < TOUCH and h.ARM_PLATE_T + 2 * wd < h.BODY_H - h.RES_COVER_T - 0.1, f"{v:.3f} mm³")
x0, x1, y0, y1 = h._res_bounds()
cross = h.box(-13.5 - wd, -13.5 + wd, 2, y0 + 2, h.ARM_PLATE_T + 0.02, h.ARM_PLATE_T + 2 * wd)
check("Dört kablo orta cepten hazneye geçiyor", overlap(clip, cross) < TOUCH
      and h.ARM_PLATE_T + 2 * wd < h.BODY_H - h.RES_COVER_T)
zr = h.BODY_H - h.RES_COVER_T - 0.1 - h.RES_D
res = h.box(x0 + 4.1, x0 + 10.9, y0 + 0.7, y0 + 0.7 + 3 * 2.6, zr + 0.02, zr + 2.7)
check("Üç direnç yan yana, kapak altında sığıyor",
      overlap(clip, res) < TOUCH and overlap(h.make_res_cover(), res) < TOUCH)
trough = h.box(h.MOUNT_Z + 10, x0 + 2, h.TROUGH_Y - 0.8, h.TROUGH_Y + 0.8,
               h.BODY_H - h.TROUGH_D + 0.02, h.BODY_H - h.TROUGH_D + 2 * wd)
check("Taç kablosu oluktan hazneye, kapağın altından geçiyor",
      overlap(clip, trough) < TOUCH and overlap(h.make_res_cover(), trough) < TOUCH)
check("Orta/uç yuvalar tacın iç yüzünü geçmiyor (başa değmez)",
      h.CLIP_H - h.BODY_H < h.BAND_THICKNESS, f"{h.CLIP_H - h.BODY_H:.1f} < {h.BAND_THICKNESS} mm")
# En ince et: duvar kalınlığı, yüzeyden içe ışınla örneklenir
import numpy as np, pyvista as pv, tempfile
from build123d import export_stl
with tempfile.TemporaryDirectory() as tmp:
    export_stl(clip, tmp + "/kol.stl", 0.05, 0.2)
    m = pv.read(tmp + "/kol.stl").compute_normals(cell_normals=True, point_normals=False,
                                                  consistent_normals=False)
area = m.compute_cell_sizes()["Area"]
pick = np.random.default_rng(0).choice(m.n_cells, 3000, p=area / area.sum())
cen, nor = m.cell_centers().points[pick], m["Normals"][pick]
thick = []
for c, n in zip(cen, nor):
    hit, _ = m.ray_trace(c - n * 0.01, c - n * 60)
    if len(hit):
        thick.append((np.linalg.norm(hit - c, axis=1).min(), *c))
thick.sort()
low = [t for t in thick if t[0] < 0.8]
check("Kolda 0.8 mm'den ince et yok", len(low) <= 0.005 * len(thick),
      f"{len(low)}/{len(thick)} nokta; en ince " + ", ".join(
          f"{t[0]:.2f}@({t[1]:.0f},{t[2]:.0f},{t[3]:.1f})" for t in thick[:5]))
# Dünya çerçevesinde (Y = kameraya doğru, Z = yukarı) orta LED'e göre OpenTrack alanları
world = [(h.CLIP_PLACE * h.flip(Pos(p.X, p.Y, p.Z) * h.Box(0.1, 0.1, 0.1))).center()
         for p, _ in pts]
top, mid, bot = world
got = (top.Z - mid.Z, top.Y - mid.Y, mid.Z - bot.Z, bot.Y - mid.Y)
want = (h.LED_TOP[1], h.LED_TOP[0], -h.LED_BOTTOM[1], h.LED_BOTTOM[0])
check("OpenTrack Clip (montajda, kameraya doğru +): "
      f"Top Y={got[0]:.1f} Z={got[1]:.1f} | Bottom Y={got[2]:.1f} Z={got[3]:.1f}",
      max(abs(a - b) for a, b in zip(got, want)) < 0.1)
half = h.LED_HOLDER_W / 2
up = math.degrees(math.atan2(h.LED_TOP[1] - half, h.LED_TOP[0]))
dn = math.degrees(math.atan2(-h.LED_BOTTOM[1] - half, h.LED_BOTTOM[0]))
print(f"     Orta LED'i üst yuva ~{up:.0f}°, alt yuva ~{dn:.0f}° bakış açısında perdeler")

print("== Ağırlık ve denge (PLA, %100 dolu üst sınır)")
bal = balance(asm, make_components())
for n, m in bal["printed"].items():
    print(f"     {n:14s} {m:5.1f} g")
side, com = bal["side"], bal["com"]
print(f"     Sol taraf ~{side['sol']:.0f} g, sağ taraf ~{side['sag']:.0f} g, "
      f"toplam ~{bal['total']:.0f} g")
print(f"     Ağırlık merkezi: sağ {com[0]:.1f}, ileri {com[1]:.1f}, yukarı {com[2]:.1f} mm")
print(f"\nSonuç: {'TÜM TESTLER GEÇTİ' if not failures else f'{failures} HATA'}")
sys.exit(bool(failures))
