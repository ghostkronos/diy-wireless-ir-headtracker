"""Satın alınan bileşenler: sanal gövdeler, ağırlıklar ve montajın ağırlık merkezi.

Kullanım: .venv/Scripts/python.exe scripts/components.py   (ağırlık tablosu)
Elektronikleri tarttıysan aşağıdaki gram değerlerini değiştirip build_viewer.py'yi çalıştır.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "models"))

from build123d import Box, Circle, Cylinder, Plane, Pos, Rectangle, Rot, SlotOverall, Vector, extrude  # noqa: E402

import headtracker_taci as h  # noqa: E402

# --- Ağırlıklar (g). Satıcı/datasheet değerleri; (t) = tahmin ---
G_CELL = 20.0                # 14500 pil (satıcılarda 19-23)
G_HOLDER = 5.0               # kablolu AA yuvası (4-5)
G_CHARGER = 1.8              # TP4056 Type-C (1.7-2.5)
G_SWITCH = 0.8               # (t) sürgülü anahtar
G_LED = 0.3                  # (t) 5 mm LED, adet
G_RESISTOR = 0.2             # (t) 1/4 W direnç, adet
G_CABLE_BAND = 2.0           # (t) taç kanalı, 2 jumper kablo
G_CABLE_ARM = 1.6            # (t) LED kolu
G_CABLE_BOX = 1.0            # (t) kutu içi kablo + lehim
G_FOAM = 1.2                 # (t) 2.5 mm sünger, ~0.1 g/cm³
PLA_DENSITY = 1.24           # g/cm³

# --- Belirsizlik uçları: (pil, yuva, baskı doluluk çarpanı) ---
CASES = ((19.0, 4.0, 1.0), (23.0, 6.0, 0.75))

# --- Görünüm ölçüleri (mm) ---
CELL_D, CELL_L = 14.0, 50.0
HOLDER_WALL = 1.2
RES_BODY_D, RES_BODY_L = 2.3, 6.3
CABLE_D = h.WIRE_D

F = h.PRINT_FLOOR


def battery_holder():
    """AA yuvası: fotoğraf ölçüsünün üst ucu (58 x 17.7 x 16.5)."""
    z = h.DT_FLOOR
    return h.box(h.U_BAT0 + 0.3, h.U_BAT0 + 58.3, h.Y_BAT0 + 0.15, h.Y_BAT0 + 17.85, z, z + 16.5)


PCB_SIZE = (28.0, 17.6)      # HW-373, fotoğraf ölçüsünün üst ucu
USB_OVERHANG = 0.5


def charger(du=0.05, size=PCB_SIZE):
    """Yatık kart: bileşenler yukarı (+y), şarj LED'leri dış kenarda. du: duvardan uzaklık."""
    u, y, w0 = h.U_PCB0 + du, h.PCB_Y, F + h.PCB_SEAT_W + 0.02
    length, width = size
    pcb = h.box(u, u + length, y, y + 1.6, w0, w0 + width)
    tails = h.box(u + 0.8, u + 7, y - 1.5, y, w0 + 1, w0 + width - 1)
    parts = h.box(u + 7.4, u + 21, y + 1.6, y + 4.0, w0 + 1, w0 + width - 0.8)
    usb = extrude(Plane.YZ.offset(u - USB_OVERHANG) * Pos(0, w0 + width / 2)
                  * SlotOverall(9.0, 3.2, rotation=90), amount=7.3, dir=(1, 0, 0))
    return pcb + tails + parts + usb


# Anahtar: (gövde L, W, H, mandal boyu, eni, yüksekliği, strok). Metreli fotoğraftan;
# ölçüm payının iki ucu da denenir.
SMALL = (10.0, 4.5, 5.0, 2.7, 2.4, 4.6, 2.0)
PHOTO = (10.5, 4.9, 5.5, 3.0, 2.7, 5.0, 2.4)
LARGE = (11.0, 5.4, 5.7, 3.2, 2.8, 5.4, 2.8)


def slot_low(offset):
    """Sürgü yarığının mandalı yukarı iten alt kenarı."""
    return h.SHUTTER_SLOT0 + offset


def switch(on, dim=SMALL):
    """Gövde + bacak + mandal. AÇIK = porta yakın uç (-Y).

    Kılavuzdaki ayar: sürgü ŞARJ'da, mandal KAPALI'da ve yarığın alt kenarına değiyor.
    """
    length, width, height, kl, kw, kh, stroke = dim
    off_y = slot_low(h.SHUTTER_TRAVEL) + kl / 2 + 0.01
    y, w, u = off_y - stroke / 2, F + h.SW_SEAT + width / 2 + 0.02, h.U_IN0
    ky = off_y - (stroke if on else 0)
    body = h.box(u, u + height, y - length / 2, y + length / 2, w - width / 2, w + width / 2)
    pins = h.box(u + height, u + height + 4.2, y - 3.2, y + 3.2, w - 0.4, w + 0.4)
    knob = h.box(u - kh, u, ky - kl / 2, ky + kl / 2, w - kw / 2, w + kw / 2)
    return body + pins + knob


def band_wires(leg):
    """Taç kanalında yan yana iki kablo (taç çerçevesi)."""
    s = 2 ** 0.5
    d, w = h.CABLE_SLOT_D, CABLE_D
    z0 = h.BAND_WIDTH / 2 - (h.CABLE_SLOT_W * s + d) / 2
    out = None
    for k in (0.5, 1.5):          # kanal dibine dayalı, alt duvardan k çap yukarıda
        r = h.R_OUT - d + w / 2 + 0.02
        z = z0 + w / 2 + (k * w + 0.05) * s
        wire = h._along_band(Pos(r, z) * Circle(w / 2), leg)
        out = wire if out is None else out + wire
    return out


def led_world(led):
    """LED'in montajdaki ışık noktası ve yönü."""
    def point(x):
        local = (h._led_frame(led) * Pos(x, 0, 0)).position
        return (h.CLIP_PLACE * Pos(-local.X, local.Y, local.Z)).position  # -X: h.flip
    p0, p1 = point(0), point(1)
    return p0, Vector(p1 - p0).normalized()


def in_box(part):
    return h.BOX_PLACE * h.flip(part)


def in_clip(part):
    return h.CLIP_PLACE * h.flip(part)


def center(shape):
    """Hacim merkezi (çok gövdeli şekillerde de)."""
    solids = shape.solids()
    total = sum(s.volume for s in solids)
    return sum((Vector(s.center()) * s.volume for s in solids), Vector()) / total


def make_components():
    """[(ad, gram, bağlı parça, renk, şekil veya None, merkez)] montaj çerçevesinde."""
    env = battery_holder().bounding_box()
    c = env.center()
    cell = Pos(c.X, c.Y, env.max.Z - CELL_D / 2) * Rot(0, 90, 0) * Cylinder(CELL_D / 2, CELL_L)
    tray = battery_holder() - h.box(
        env.min.X + HOLDER_WALL, env.max.X - HOLDER_WALL, env.min.Y + HOLDER_WALL,
        env.max.Y - HOLDER_WALL, env.max.Z - CELL_D, env.max.Z + 1)
    x0, x1, y0, y1 = h._res_bounds()
    res_z = h.BODY_H - h.RES_COVER_T - h.RES_D / 2
    res = [Pos((x0 + x1) / 2, (y0 + y1) / 2 + d, res_z) * Rot(0, 90, 0)
           * Cylinder(RES_BODY_D / 2, RES_BODY_L) for d in (-2.9, 0, 2.9)]
    arm_z = h.ARM_PLATE_T + 0.2
    arm_cable = [h._up(h._arm(led, curve)[1], arm_z, arm_z + CABLE_D) for led, curve in
                 ((h.LED_TOP, h.ARM_TOP_CURVE), (h.LED_BOTTOM, h.ARM_BOTTOM_CURVE))]
    band_cable = band_wires(4.0)
    foam = h._along_band(Pos(h.R_IN - h.FOAM_THICKNESS / 2, h.BAND_WIDTH / 2) * Rectangle(
        h.FOAM_THICKNESS, h.BAND_WIDTH), h.BAND_LEG)
    hole = in_box(Pos(h.U_BAT0 - 2, 2, h.BAT_H / 2) * Box(1, 1, 1)).center()

    def item(name, grams, parent, color, shape):
        return name, grams, parent, color, shape, center(shape)

    out = [
        item("14500 pil", G_CELL, "sol_kutu", "#c0392b", in_box(cell)),
        item("AA pil yuvası", G_HOLDER, "sol_kutu", "#2c3036", in_box(tray)),
        item("TP4056 şarj kartı", G_CHARGER, "sol_kutu", "#2563c9", in_box(charger())),
        item("Anahtar", G_SWITCH, "sol_kutu", "#a7adb3", in_box(switch(True, PHOTO))),
        ("Kutu içi kablo ve lehim", G_CABLE_BOX, "sol_kutu", "", None, hole),
        item("Taç kablosu", G_CABLE_BAND, "tac_iskeleti", "#d4a017", h.BAND_PLACE * band_cable),
        item("Sünger", G_FOAM, "tac_iskeleti", "#8a8f94", h.BAND_PLACE * foam),
        item("3 direnç", 3 * G_RESISTOR, "sag_led_kolu", "#c9a66b",
             in_clip(res[0] + res[1] + res[2])),
        item("LED kablosu", G_CABLE_ARM, "sag_led_kolu", "#d4a017",
             in_clip(arm_cable[0] + arm_cable[1])),
    ]
    leds = [led_world(x) for x in (h.LED_TOP, h.LED_MID, h.LED_BOTTOM)]
    mid = sum((p - d * 4 for p, d in leds), Vector()) / 3
    out.append(("3 IR LED", 3 * G_LED, "sag_led_kolu", "", None, mid))
    return out


def balance(assembly, components):
    """Toplam kütle, ağırlık merkezi ve sol/sağ dağılım; x aralığı CASES'ten."""
    printed = [(n, p.volume / 1000 * PLA_DENSITY, center(p)) for n, p in assembly.items()]

    def com(items):
        total = sum(m for m, _ in items)
        return total, sum((c * m for m, c in items), Vector()) / total

    total, at = com([(m, c) for _, m, c in printed] + [(x[1], x[5]) for x in components])
    spread = []
    for cell, holder, fill in CASES:
        swap = {"14500 pil": cell, "AA pil yuvası": holder}
        spread.append(com([(m * fill, c) for _, m, c in printed]
                          + [(swap.get(x[0], x[1]), x[5]) for x in components])[1].X)
    side = {"sol": 0.0, "sag": 0.0, "tac": 0.0}
    place = {"tac_iskeleti": "tac", "sag_led_kolu": "sag", "direnc_kapagi": "sag"}
    for n, m, _ in printed:
        side[place.get(n, "sol")] += m
    for x in components:
        side[place.get(x[2], "sol")] += x[1]
    # Sağ kolun ağırlık merkezine eklenince x'i sıfırlayan denge ağırlığı
    arm_x = next(c.X for n, _, c in printed if n == "sag_led_kolu")
    return {"total": total, "com": [at.X, at.Y, at.Z], "range_x": sorted([*spread, at.X]),
            "side": side, "counter": -total * at.X / arm_x,
            "printed": {n: m for n, m, _ in printed}}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    comps = make_components()
    b = balance(h.make_assembly(), comps)
    for n, m in b["printed"].items():
        print(f"{n:26s} {m:5.1f} g")
    for n, m, *_, c in comps:
        print(f"{n:26s} {m:5.1f} g   ({c.X:6.1f}, {c.Y:6.1f}, {c.Z:6.1f})")
    print(f"Toplam {b['total']:.1f} g; sol {b['side']['sol']:.1f}, sağ {b['side']['sag']:.1f}, "
          f"taç {b['side']['tac']:.1f}")
    print("Ağırlık merkezi (sağ, ileri, yukarı):", [round(v, 1) for v in b["com"]],
          "x aralığı:", [round(b["range_x"][0], 1), round(b["range_x"][-1], 1)])
    print(f"Sağ kola eklenecek denge ağırlığı: {b['counter']:.0f} g")
