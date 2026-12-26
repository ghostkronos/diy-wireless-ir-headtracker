"""IEM uyumlu, kablosuz 3-LED IR kafa takip tacı (OpenTrack PointTracker 1.1, Clip).

Çıktılar (exports/): tac_iskeleti, sol_kutu, kutu_kapagi, sarj_surgusu, sag_led_kolu,
direnc_kapagi (.stl + .step, baskı yönünde, taban Z=0) ve headtracker_montaj.step.
"""

import math
from pathlib import Path

from build123d import (
    Axis, Bezier, Box, Compound, Cylinder, Line, Plane, Polygon, Pos, Rectangle,
    RectangleRounded, Rot, SlotOverall, Spline, ThreePointArc, Vector, chamfer, export_step,
    export_stl, extrude, fillet, loft, make_face, mirror, revolve,
)

# =====================================================================
# PARAMETRELER  (mm ve derece)
# =====================================================================

# --- Genel ---
EPS = 0.01
PRINT_FLOOR = 1.6            # kutu/kol taban kalınlığı
SLIDE_CLEARANCE = 0.35       # sürgülü kapak boşluğu (kenar başına)

# --- Taç iskeleti ---
BAND_INNER_WIDTH = 148.0     # kulak üstü iç genişlik: DAR/GENİŞ gelirse bunu değiştir
BAND_THICKNESS = 4.6         # esneklik: ince = yumuşak, kalın = sıkı
BAND_WIDTH = 18.0            # ön-arka genişlik (baskıda yükseklik)
BAND_LEG = 20.0              # yarım dairenin altındaki düz bacak
BAND_EDGE_FILLET = 1.8       # tabla karşısındaki kenarlar: tam yumuşak
BAND_BED_CHAMFER = 0.9       # tabladaki kenarlar: 45° (desteksiz yumuşatma)
BAND_TIP_FILLET = 2.0        # bacak ucu yuvarlaması
FOAM_THICKNESS = 2.5         # (bilgi) yapıştırılacak sünger

# --- Taçtaki kablo kanalı (dış yüzde, 45° eğik: desteksiz basılır) ---
WIRE_D = 1.6                 # eldeki jumper kablonun dış çapı (fotoğraftan ~1.6)
CABLE_SLOT_W = 3.6           # iki kablo yan yana + pay
CABLE_SLOT_D = 2.3           # yüzeye dik derinlik (altında 2.3 mm et kalır)
CABLE_TAB_BITE = 1.9         # tırnağın ağzı daraltması (3.6 -> 1.7: kablolar tek tek girer)
CABLE_TAB_T = 0.6            # tırnak kalınlığı; altında kabloya yer kalır
CABLE_TAB_LEN = 3.0
CABLE_TAB_ANGLES = (15, 40, 65, 90, 115, 140, 165)

# --- Kırlangıç kuyruğu bağlantı (taç bacağı <-> kutu / LED kolu) ---
DT_NECK = 9.6                # dar taraf (taç yüzeyinde)
DT_DEPTH = 3.2               # 45° yanaklı
DT_CLEARANCE = 0.25          # her yüzde
DT_CENTER_Y = -11.0          # taç koordinatında merkez yüksekliği

# --- Sol kutu: bileşen hazneleri (eldeki parçaların metreli fotoğrafı, ±0.5 mm, + pay) ---
# Düzen: kart altta YATIK (bileşenler yukarı, şarj LED'leri dışa), pil üstünde, anahtar arkada.
# AA yuvası: ~57.5 x 17.3; yüksekliği fotoğrafta net değil (14-16.5), üst sınır alındı
BAT_L, BAT_W, BAT_H = 60.0, 18.0, 16.8
SW_BAY = 11.2                # pilin arkasında anahtar + bacak + lehim payı (u)
# TP4056 Type-C (HW-373 V1.2.1): ~27-28 x 17.5; USB ekseni kart altından 3.2 mm yukarıda
PCB_L, PCB_T = 28.8, 1.6     # PCB_L: port duvarındaki girintinin dibinden ön dayamaya
USB_AXIS_ABOVE_PCB = 3.2
PCB_EDGE_RELIEF = 0.6        # kart kenarı port duvarına bu kadar girer
PCB_SEAT_W = 1.8             # kartın alt uzun kenarının oturduğu yükseklik
USB_W_AXIS = 10.6            # port ekseninin kutu tabanından uzaklığı
PCB_SOLDER_GAP = 2.0         # kart altında lehim payı
PCB_AIR_GAP = 1.8            # bileşenlerle pil bölmesi arasında hava
PCB_GROOVE = 1.4             # ön dayamanın kartı tutma payı
USB_W, USB_H = 11.0, 5.5     # Type-C açıklığı (oval)
USB_CHAMFER = 0.6
PLUG_W, PLUG_H = 12.8, 7.2   # fiş gövdesi için dış yüzde bırakılan yer (USB-IF: 12.35 x 6.5)
# IC205/IC206 180° sürgülü anahtar: gövde ~10.5 x 5 x 5.5, mandal ~3 x 2.7 x 5
SW_L, SW_D = 11.8, 5.9
SW_SEAT = 0.4                # anahtarın altındaki yükseltme
SW_W_AXIS = 2.95             # mandal ekseninin tabandan yüksekliği
SW_CENTER_Y = 8.5            # anahtar ekseni (port eksenine göre, yukarıda)
SW_SLIT_L, SW_SLIT_W = 7.5, 3.2
LED_WINDOW_D = 3.0           # şarj LED penceresi (kapakta, oval)
LED_WINDOW_U = (8.0, 13.0)   # iki LED'in kart kenarından uzaklığı
LED_WINDOW_Y = -0.5          # kartın üst yüzü hizası
POLARITY_SIZE, POLARITY_LINE = 8.0, 1.8   # kapak içindeki + / - işaretleri

# --- Sol kutu: gövde (çakıl taşı hattı) ---
BOX_SIDE_WALL = 2.8          # kapak rayını ve yuvarlak sırtı taşıyan uzun duvarlar
BOX_FRONT_WALL = 2.2
BOX_DIVIDER = 1.4
BOX_R_REAR_LOW, BOX_R_FRONT_LOW = 5.0, 15.0     # dört köşe farklı: organik hat
BOX_R_FRONT_HIGH, BOX_R_REAR_HIGH = 6.5, 7.0
BOX_TOP_FILLET = 3.0         # dışa bakan kenar
BOX_BED_CHAMFER = 1.5        # tabla kenarı 45° ...
BOX_BED_SOFTEN = 3.0         # ... ve duvara yuvarlanarak bağlanır
PORT_WALL = 1.2              # portun/mandalın geçtiği iç duvar
LID_T = 1.8
LID_RAIL = 1.4               # kapağın yan duvara girme payı
LID_SNAP_H = 0.45            # geçme çıkıntısı
LID_SNAP_L = 2.4
LID_SNAP_OFFSET = 1.9        # sürgü yuvasının üstünden çıkıntı merkezine
WIRE_HOLE_U, WIRE_HOLE_Y = 8.0, 2.7   # taçtan gelen kablo deliği
LOCK_PIN_D = 2.0             # kutuyu taca kilitleyen 1.75 mm filament parçası

# --- Şarj kilidi (shutter) ---
SHUTTER_T = 1.5
SHUTTER_GAP = 2.1            # SHUTTER_T + 0.6 tolerans
SKIN_T = 1.5                 # sürgüyü tutan dış yüz
SHUTTER_TRAVEL = 8.0
SWITCH_TRAVEL = 2.3          # anahtarın stroku (fotoğraftan 2-2.8) ...
KNOB_W = 2.8                 # ... ve mandal boyu (~3)
SHUTTER_SLOT_W = 3.3
COVER_Y0, COVER_Y1 = -4.4, 11.0         # sürgü (LED AÇIK konumunda)
GRIP_N, GRIP_PITCH, GRIP_W = 3, 2.2, 1.3
GRIP_Y0 = -3.6
GRIP_FILLET = 0.5            # parmak tutamağı yumuşatması

# --- LED noktaları: (Z kameraya doğru, Y yukarı, düzlem içi açı, dışa açı) ---
# TrackClip Pro düzeni: ORTA LED en geride (orijin), üst ve alt LED öne çıkar.
LED_TOP = (27.0, 43.0, 6.0, 0.0)
LED_MID = (0.0, 0.0, 0.0, 6.0)
LED_BOTTOM = (74.0, -62.0, -6.0, 0.0)

# --- LED yuvası (5 mm / T-1 3/4) ---
LED_HOLE_D = 5.35
LED_PROTRUSION = 2.5         # kubbenin gövdeden çıkması; hedef nokta bunun ortası
LED_HOLE_L = 5.0             # flanş arkada dayanır
LED_POCKET_L = 10.5          # lehim/yapıştırma cebi
LED_POCKET_W = 6.8
LED_HOLDER_W = 9.0
LED_POCKET_FLOOR = 1.0
LED_HOLDER_BACK = 1.3

# --- Sağ LED kolu: tek parça, dal gibi incelip uçta kalınlaşan hat ---
BODY_H = 5.6                 # gövde ve dalların kalınlığı
CLIP_H = 8.4                 # yalnız LED yuvalarının kalınlığı
PAD_SLOPE = 2.8              # yuvadan gövdeye iniş (45°)
PAD_SLOPE_BACK = 5.0         # dal yönünde daha yumuşak iniş
LED_AXIS_H = 4.2             # LED ekseninin dış yüzden yüksekliği
ARM_PLATE_T = 1.2            # kablo kanalının tabanı
ARM_CHANNEL_W = 2.2          # iki kablo üst üste
CROSS_CHANNEL_W = 3.8        # orta cep -> hazne: dört kablo (2 x 2)
TROUGH_D = 4.4               # taç kablosu oluğunun derinliği
ARM_W_BASE, ARM_W_WAIST = 9.6, 7.2   # dal kökü ve bel genişliği (uç = LED_HOLDER_W)
ARM_WAIST_AT = 0.6           # belin dal üzerindeki yeri (0 kök, 1 uç)
# Dalların Bezier noktaları (kök, kök kolu, uç kolu); uç noktası LED yuvasından gelir
ARM_TOP_CURVE = ((-11.0, 13.0), (-10.5, 29.0), 13.0)
ARM_BOTTOM_CURVE = ((-13.9, -2.2), (-3.0, -24.0), 26.0)
ARM_FREE_FROM = 0.42         # dalın bu oranından önceki kısmı gövdeye akan eğridir
CLIP_NOSE_R = 2.1            # LED yuvası ön köşeleri (delik ağzı düz kalmalı)
CLIP_TOP_FILLET = 1.4        # kafaya bakan kenarlar
CLIP_BED_CHAMFER = 1.0       # dışarıdan görünen yüz tabladadır: 45° ...
CLIP_BED_SOFTEN = 1.6        # ... ve yuvarlak
RES_L, RES_W, RES_D = 15.0, 9.2, 3.3   # 3 x 56 ohm 1/4 W (gövde ~6.3 x 2.3)
RES_COVER_T = 1.0
RES_COVER_STEP = 0.8
RES_COVER_CLEARANCE = 0.2
RES_WALL = 1.6
RES_Y0 = 7.4                 # haznenin alt kenarı (orta LED'in üstünde)
MOUNT_Z, MOUNT_Y = -29.0, -8.0   # kırlangıç merkezi, LED koordinatında
MOUNT_WALL = 2.8
MOUNT_R = 3.0
RES_SHOULDER_X = -22.0       # hazne arkasındaki omuz (üst dalın sırtı buraya iner)
TROUGH_Y = 12.0              # taçtan hazneye kablo oluğu

# =====================================================================
# TÜRETİLEN DEĞERLER
# =====================================================================
R_IN = BAND_INNER_WIDTH / 2
R_OUT = R_IN + BAND_THICKNESS

# Kutu çerçevesi: u = arkadan öne, y = yukarı (0 = port ekseni), w = kafadan dışa
U_CAV0 = SKIN_T
U_WALL0 = U_CAV0 + SHUTTER_GAP
U_IN0 = U_WALL0 + PORT_WALL
U_BAT0 = U_IN0 + SW_BAY
U_IN1 = U_BAT0 + BAT_L
U_END = U_IN1 + BOX_FRONT_WALL
U_PCB0 = U_IN0 - PCB_EDGE_RELIEF
U_PCB1 = U_PCB0 + PCB_L
PCB_Y = -USB_AXIS_ABOVE_PCB              # kartın alt yüzü
Y_IN0 = PCB_Y - PCB_SOLDER_GAP
ROW_HIGH = 1.6 + PCB_AIR_GAP             # USB gövdesinin üstü 1.6
Y_BAT0 = ROW_HIGH + BOX_DIVIDER
Y_IN1 = Y_BAT0 + BAT_W
Y_OUT0, Y_OUT1 = Y_IN0 - BOX_SIDE_WALL, Y_IN1 + BOX_SIDE_WALL
DT_ROOF = 1.6                            # kırlangıç boşluğunun üstündeki et
SHUTTER_SLOT1 = SW_CENTER_Y - SWITCH_TRAVEL / 2 + KNOB_W / 2
SHUTTER_SLOT0 = SHUTTER_SLOT1 - (KNOB_W + SHUTTER_TRAVEL - SWITCH_TRAVEL)
CAV_Y0, CAV_Y1 = COVER_Y0 - 0.3, COVER_Y1 + SHUTTER_TRAVEL + 0.3   # sürgü yuvası
WIN_Y0 = COVER_Y0 + 0.4
WIN_Y1 = GRIP_Y0 + (GRIP_N - 1) * GRIP_PITCH + GRIP_W + SHUTTER_TRAVEL + 0.4
WIN_W0 = USB_W_AXIS - PLUG_W / 2         # port önünde
WIN_W_GRIP = SW_W_AXIS + SW_SLIT_W / 2 + 1.0   # tutamak bölümünde (mandal yarığının üstü)
WIN_W1 = USB_W_AXIS + PLUG_W / 2         # kapak dudağının alt kenarı
BOX_DT_Y = 4.5                           # kırlangıç merkezi (kutu)
DT_FEMALE_D = DT_DEPTH + DT_CLEARANCE
DT_FEMALE_NECK = DT_NECK / 2 + DT_CLEARANCE * math.sqrt(2)
DT_FEMALE_WIDE = DT_FEMALE_NECK + DT_FEMALE_D
DT_FLOOR = DT_FEMALE_D + DT_ROOF         # kırlangıç üstündeki taban (baskı tablasından)
W_BAT0 = DT_FLOOR - PRINT_FLOOR          # pil yuvasının oturduğu yükseklik
W_LID0 = W_BAT0 + BAT_H
W_TOP = W_LID0 + LID_T
SHUTTER_H = W_LID0 - 0.4
BOX_DT_STOP = U_PCB1 + PCB_GROOVE + DT_ROOF
BOX_BAND_U = BOX_DT_STOP + 0.2 + BAND_WIDTH / 2
LOCK_PIN_U = BOX_DT_STOP + 0.2 + BAND_WIDTH + 0.15 + LOCK_PIN_D / 2
LOCK_PIN_Z = 1.9

EXPORT_DIR = Path(__file__).resolve().parent.parent / "exports"


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def prism_x(points_yz, x0, x1):
    """YZ düzlemindeki çokgeni x0..x1 boyunca uzatır."""
    # dir şart: yoksa uzatma yönü çokgenin sarım yönüne göre ters dönebilir
    return extrude(Plane.YZ.offset(x0) * Polygon(*points_yz, align=None),
                   amount=x1 - x0, dir=(1, 0, 0))


def soft_rect(x0, x1, y0, y1, radii):
    """Köşeleri ayrı yarıçaplı dikdörtgen: (x0y0, x1y0, x1y1, x0y1)."""
    sk = Pos((x0 + x1) / 2, (y0 + y1) / 2) * Rectangle(x1 - x0, y1 - y0)
    for (x, y), rad in zip(((x0, y0), (x1, y0), (x1, y1), (x0, y1)), radii):
        if rad > 0:
            v = min(sk.vertices(), key=lambda q: math.hypot(q.X - x, q.Y - y))
            sk = fillet(v, rad)
    return sk


def soften_bed(solid, c, rad):
    """Tabla kenarını desteksiz yumuşatır: 45° pah + duvara yuvarlanan geçiş."""
    solid = chamfer(solid.faces().sort_by(Axis.Z)[0].outer_wire().edges(), c)
    edges = [e for e in solid.edges() if abs(e.bounding_box().min.Z - c) < 1e-3
             and abs(e.bounding_box().max.Z - c) < 1e-3]
    return fillet(edges, rad)


# =====================================================================
# 1) TAÇ İSKELETİ: yan yatık basılır (X sağ, Y yukarı, Z ön-arka)
# =====================================================================
def _along_band(section, leg):
    """(r, z) kesitini yarım daire + iki düz bacak boyunca süpürür."""
    face = Plane.XZ * section
    right = extrude(face, amount=leg, dir=(0, -1, 0))
    return revolve(face, Axis.Z, 180) + right + mirror(right, Plane.YZ)


def make_band():
    c, rim = BAND_BED_CHAMFER, BAND_EDGE_FILLET
    section = Polygon(
        (R_IN + c, 0), (R_OUT - c, 0), (R_OUT, c), (R_OUT, BAND_WIDTH),
        (R_IN, BAND_WIDTH), (R_IN, c), align=None)
    section = fillet(section.vertices().group_by(Axis.Y)[-1], rim)
    section = fillet(section.vertices().group_by(Axis.Y)[1], rim)
    body = _along_band(section, BAND_LEG)
    # Bacak uçları: tam kesiti saran yuvarlak uçla kesiştirilir
    tip = extrude(Pos(R_IN + BAND_THICKNESS / 2, 0) * RectangleRounded(
        BAND_THICKNESS, 2 * BAND_LEG, BAND_TIP_FILLET), amount=BAND_WIDTH)
    keep = box(-300, 300, -BAND_LEG / 2, 300, -1, BAND_WIDTH + 1)
    body &= keep + tip + mirror(tip, Plane.YZ)

    # Kırlangıç kuyruğunun erkek tarafı, iki bacağın dışında
    n, w, c = DT_NECK / 2, DT_NECK / 2 + DT_DEPTH, DT_CENTER_Y
    male = extrude(
        Polygon(
            (R_OUT - 1, c - n), (R_OUT, c - n), (R_OUT + DT_DEPTH, c - w),
            (R_OUT + DT_DEPTH, c + w), (R_OUT, c + n), (R_OUT - 1, c + n), align=None,
        ),
        amount=BAND_WIDTH, dir=(0, 0, 1),
    )
    body += male + mirror(male, Plane.YZ)

    # 45° eğik kablo kanalı; kırlangıcın hemen üstünde biter
    d, h = CABLE_SLOT_D, CABLE_SLOT_W * math.sqrt(2)
    z0, o = BAND_WIDTH / 2 - (h + d) / 2, 0.5
    slot = Polygon(
        (R_OUT - d, z0), (R_OUT + o, z0 + d + o),
        (R_OUT + o, z0 + d + o + h), (R_OUT - d, z0 + h), align=None,
    )
    slot_leg = -(DT_CENTER_Y + DT_NECK / 2 + 4.2)
    body -= _along_band(slot, slot_leg)

    # Tutucu tırnaklar: kanalın alt dudağında
    t, b = CABLE_TAB_T, CABLE_TAB_BITE * math.sqrt(2)
    tab = Polygon(
        (R_OUT - t, z0 + d - t - 0.4), (R_OUT, z0 + d - 0.4),
        (R_OUT, z0 + d + b), (R_OUT - t, z0 + d - t + b), align=None,
    )
    span = math.degrees(CABLE_TAB_LEN / R_OUT)
    for a in CABLE_TAB_ANGLES:
        body += Rot(0, 0, a - span / 2) * revolve(Plane.XZ * tab, Axis.Z, span)
    return body


# =====================================================================
# 2) SOL KUTU (u, y, w + taban) : sırtı tablada basılır
# =====================================================================
def _female_dovetail(x0, x1, yc, z_face, up):
    """Dişi kırlangıç boşluğu. up=+1: yüzey altta, boşluk yukarı; -1: tersi."""
    n, w, dz = DT_FEMALE_NECK, DT_FEMALE_WIDE, DT_FEMALE_D
    o = 0.1
    return prism_x(
        [
            (yc - n + o, z_face - up * o), (yc - w, z_face + up * dz),
            (yc + w, z_face + up * dz), (yc + n - o, z_face - up * o),
        ],
        x0, x1,
    )


def _slot_x(length, width, yc, zc, x0, x1):
    """X yönünde delinen, Y'de uzun oval delik."""
    return extrude(Plane.YZ.offset(x0) * Pos(yc, zc) * SlotOverall(length, width),
                   amount=x1 - x0)


def _lid_section(inset):
    y0, y1 = Y_IN0 - LID_RAIL + inset, Y_IN1 + LID_RAIL - inset
    return y0, y1


def _box_outline(inset=0.0):
    i = inset
    return soft_rect(i, U_END - i, Y_OUT0 + i, Y_OUT1 - i, [q - i for q in (
        BOX_R_REAR_LOW, BOX_R_FRONT_LOW, BOX_R_FRONT_HIGH, BOX_R_REAR_HIGH)])


def _box_outer(for_lid=False):
    """Dış kabuk. Kapak dış yüzü tablada basıldığı için onun kenarı 45° pahlıdır."""
    b = extrude(_box_outline(), amount=PRINT_FLOOR + W_TOP)
    top = b.faces().sort_by(Axis.Z)[-1].outer_wire().edges()
    if for_lid:
        return chamfer(top, BOX_TOP_FILLET * (2 - math.sqrt(2)))
    return soften_bed(fillet(top, BOX_TOP_FILLET), BOX_BED_CHAMFER, BOX_BED_SOFTEN)


def _lid_envelope(gap):
    """Ray oluğunun yuvarlak ön köşeleri; arka taraf (giriş) açıktır."""
    i = 1.0 + gap
    return extrude(soft_rect(-2, U_END - i, Y_OUT0 + i, Y_OUT1 - i,
                             (0, BOX_R_FRONT_LOW - i, BOX_R_FRONT_HIGH - i, 0)), amount=60)


def _port(length, width, u):
    """Port kesiti: uzun ekseni w (kutu kalınlığı) yönünde."""
    return Plane.YZ.offset(u) * Pos(0, PRINT_FLOOR + USB_W_AXIS) * SlotOverall(
        length, width, rotation=90)


def make_box():
    f = PRINT_FLOOR
    top = f + W_TOP + 1
    b = _box_outer()
    inner = extrude(_box_outline(1.4), amount=60)
    b -= box(U_IN0, U_IN1, Y_IN0, Y_IN1, f, top) & inner               # iç hacim
    b -= box(U_CAV0, U_WALL0, CAV_Y0, CAV_Y1, f, top)                  # sürgü yuvası
    # Kapak rayı: arkadan (u=0) girer, ön duvarda durur
    y0, y1 = _lid_section(0)
    b -= prism_x(
        [(y0, f + W_LID0), (y1, f + W_LID0),
         (y1 - LID_T - 0.1, f + W_TOP + 0.1), (y0 + LID_T + 0.1, f + W_TOP + 0.1)],
        -1, U_IN1,
    ) & _lid_envelope(0)

    parts = []
    # Pil ile kart arasındaki ısı/yalıtım bölmesi
    parts.append(box(U_BAT0, U_IN1 + EPS, ROW_HIGH, Y_BAT0, f - EPS, f + W_BAT0 + 10))
    # Pil yuvasının arka bölümünü taşıyan kaburgalar (kablo için y üstü boş)
    for u in (U_BAT0 + 1, U_BAT0 + 9):
        parts.append(box(u, u + 1.6, ROW_HIGH, Y_IN1 - 6, f - EPS, f + W_BAT0))
    # Kart: altında ayaklar, alt yüzünde dikey kaburgalar, önünde oluklu dayama
    for u in (U_PCB0 + 8.5, U_PCB0 + 18):   # USB ayakları (~5 mm) ve pedler boşta
        parts.append(box(u, u + 2, Y_IN0 - EPS, ROW_HIGH - 1.2, f - EPS, f + PCB_SEAT_W))
        parts.append(box(u, u + 2, Y_IN0 - EPS, PCB_Y - 0.1, f - EPS, f + PCB_SEAT_W + 14))
    parts.append(box(U_PCB1 - PCB_GROOVE, U_PCB1 + PCB_GROOVE, Y_IN0 - EPS, PCB_Y + PCB_T + 1.4,
                     f - EPS, f + PCB_SEAT_W + 12))
    # Anahtar yuvası
    s0, s1 = SW_CENTER_Y - SW_L / 2, SW_CENTER_Y + SW_L / 2
    parts.append(box(U_IN0 - EPS, U_IN0 + SW_D, s0 - 1.2, s0, f - EPS, f + 6))
    parts.append(box(U_IN0 - EPS, U_IN0 + SW_D, s1, s1 + 1.2, f - EPS, f + 6))
    parts.append(box(U_IN0 - EPS, U_IN0 + SW_D, s0, s1, f - EPS, f + SW_SEAT))
    # Taç bağlantısının yükseltilmiş tabanı
    parts.append(box(BOX_DT_STOP - DT_ROOF, U_END, Y_IN0 - 1, BOX_DT_Y + DT_FEMALE_WIDE + 1.2,
                     f - EPS, DT_FLOOR) & extrude(_box_outline(1.0), amount=60))
    for q in parts:
        b += q
    b -= box(U_PCB0, U_PCB1, PCB_Y - 0.1, PCB_Y + PCB_T + 0.1, f + PCB_SEAT_W, top)  # kart oluğu
    b -= box(U_PCB0, U_IN0 + EPS, PCB_Y - 0.1, 1.8, f + PCB_SEAT_W, f + W_LID0 + EPS)  # soket payı
    # Kırlangıç (önden açık), kilit pimi, kablo deliği
    b -= _female_dovetail(BOX_DT_STOP, U_END + 1, BOX_DT_Y, 0, +1)
    pin_y1 = BOX_DT_Y + DT_FEMALE_NECK + LOCK_PIN_Z + 2.5
    b -= Pos(LOCK_PIN_U, (Y_OUT0 - 1 + pin_y1) / 2, LOCK_PIN_Z) * Rot(90, 0, 0) * Cylinder(
        LOCK_PIN_D / 2, pin_y1 - Y_OUT0 + 1)
    wire_y0 = BOX_DT_Y + DT_FEMALE_WIDE + 1.4
    b -= box(BOX_BAND_U - WIRE_HOLE_U / 2, BOX_BAND_U + WIRE_HOLE_U / 2,
             wire_y0, wire_y0 + WIRE_HOLE_Y, -1, f + 1)
    # Port duvarı açıklıkları
    b -= extrude(_port(USB_W, USB_H, U_WALL0 - 1), amount=PORT_WALL + 1.5, dir=(1, 0, 0))
    b -= loft([_port(USB_W + 2 * USB_CHAMFER, USB_H + 2 * USB_CHAMFER, U_WALL0 - EPS),
               _port(USB_W, USB_H, U_WALL0 + USB_CHAMFER)])
    # Mandal yarığı dış yüzden de geçer: montajda mandal görülerek hizalanır
    b -= box(-1, U_IN0 + 0.5, SW_CENTER_Y - SW_SLIT_L / 2, SW_CENTER_Y + SW_SLIT_L / 2,
             f + SW_W_AXIS - SW_SLIT_W / 2, f + SW_W_AXIS + SW_SLIT_W / 2)
    # Dış yüz penceresi: üstü açık (desteksiz), kapağın dudağı kapatır
    b -= box(-1, U_CAV0 + EPS, WIN_Y0, PLUG_H / 2, f + WIN_W0, top)
    b -= box(-1, U_CAV0 + EPS, WIN_Y0, WIN_Y1, f + WIN_W_GRIP, top)
    # Kapak geçme çıkıntısı
    b += Pos(U_WALL0 - 1, CAV_Y1 + LID_SNAP_OFFSET, f + W_LID0) * Rot(90, 0, 0) * (
        Cylinder(LID_SNAP_H, LID_SNAP_L))
    return b


# =====================================================================
# 3) KUTU KAPAĞI (kutu çerçevesinde)
# =====================================================================
def make_lid():
    f, c = PRINT_FLOOR, SLIDE_CLEARANCE
    z0, z1 = f + W_LID0 + 0.1, f + W_TOP
    y0, y1 = _lid_section(c)
    lid = prism_x([(y0, z0), (y1, z0), (y1 - (z1 - z0), z1), (y0 + (z1 - z0), z1)],
                  0, U_IN1 - 0.3)
    lid = lid & _lid_envelope(c) & _box_outer(for_lid=True)
    # Sürgünün üstünü tutan dudak
    lid += box(0, SKIN_T, WIN_Y0 + c, WIN_Y1 - c, f + WIN_W1, z0 + 0.5)
    # Şarj ışığı penceresi, içe doğru genişleyen huni
    u0, u1 = (U_PCB0 + x for x in LED_WINDOW_U)
    u, long = (u0 + u1) / 2, u1 - u0 + LED_WINDOW_D
    lid -= extrude(Pos(u, LED_WINDOW_Y, z0 - 1) * SlotOverall(long, LED_WINDOW_D), amount=10)
    lid -= loft([
        Pos(u, LED_WINDOW_Y, z0 - EPS) * Rectangle(long + 3, LED_WINDOW_D + 3),
        Pos(u, LED_WINDOW_Y, z0 + 1.0) * Rectangle(long, LED_WINDOW_D),
    ])
    # İç yüzde pil yönü: + arkada (porta yakın), - önde
    n, t, yb = POLARITY_SIZE / 2, POLARITY_LINE / 2, (Y_BAT0 + Y_IN1) / 2
    up, um = U_BAT0 + 9, U_IN1 - 9
    lid -= box(up - n, up + n, yb - t, yb + t, z0 - 1, z0 + 0.6)
    lid -= box(up - t, up + t, yb - n, yb + n, z0 - 1, z0 + 0.6)
    lid -= box(um - n, um + n, yb - t, yb + t, z0 - 1, z0 + 0.6)
    # Geçme oluğu
    lid -= Pos(U_WALL0 - 1, CAV_Y1 + LID_SNAP_OFFSET, z0 - 0.1) * Rot(90, 0, 0) * (
        Cylinder(LID_SNAP_H + 0.25, LID_SNAP_L + 0.8))
    # Tırnak/parmak olukları
    for i in range(4):
        lid -= Pos(48 + 3.2 * i, (Y_IN0 + Y_IN1) / 2, z1 - 0.6) * extrude(
            SlotOverall(16 - 3 * abs(i - 1.5), 1.3, rotation=90), amount=2)
    return lid


# =====================================================================
# 4) ŞARJ SÜRGÜSÜ (kutu çerçevesinde; offset 0 = LED AÇIK, TRAVEL = ŞARJ)
# =====================================================================
def make_shutter(offset=0.0):
    f = PRINT_FLOOR
    u0, u1 = U_WALL0 - SHUTTER_T - 0.3, U_WALL0 - 0.3
    s = box(u0, u1, COVER_Y0, COVER_Y1, f + 0.2, f + SHUTTER_H)
    s -= box(u0 - 1, u1 + 1, SHUTTER_SLOT0, SHUTTER_SLOT1,
             f + SW_W_AXIS - SHUTTER_SLOT_W / 2, f + SW_W_AXIS + SHUTTER_SLOT_W / 2)
    # Parmak tutamağı: kaburgalar
    for i in range(GRIP_N):
        y = GRIP_Y0 + GRIP_PITCH * i
        rib = box(-1.2, u0 + 0.5, y, y + GRIP_W, f + WIN_W_GRIP + 0.6, f + WIN_W1 - 0.6)
        s += fillet(rib.faces().sort_by(Axis.X)[0].edges(), GRIP_FILLET)
    return Pos(0, offset, 0) * s


# =====================================================================
# 5) SAĞ LED KOLU (x = Z ileri, y = Y yukarı, z = dış yüzden kafaya)
# =====================================================================
def _led_frame(led):
    """Yerel +X = ışık yönü, orijin = hedef ışık noktası."""
    z, y, in_plane, outward = led
    return Pos(z, y, LED_AXIS_H) * Rot(0, 0, in_plane) * Rot(0, outward, 0)


def _holder_cut(led):
    """LED deliği + arkasındaki lehim cebi."""
    z, y, in_plane, _ = led
    front = -LED_PROTRUSION / 2
    back = front - LED_HOLE_L - LED_POCKET_L
    pocket = box(back, front - LED_HOLE_L, -LED_POCKET_W / 2, LED_POCKET_W / 2, LED_POCKET_FLOOR, CLIP_H + 1)
    pocket = fillet(pocket.edges().filter_by(Axis.Z).group_by(Axis.X)[0], 2.0)
    bore = _led_frame(led) * Pos(front - LED_HOLE_L / 2, 0, 0) * Rot(0, 90, 0) * Cylinder(
        LED_HOLE_D / 2, LED_HOLE_L + 1.5)
    return Pos(z, y, 0) * Rot(0, 0, in_plane) * pocket + bore


def _smooth(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def _arm_width(t):
    if t < ARM_WAIST_AT:
        return ARM_W_BASE + (ARM_W_WAIST - ARM_W_BASE) * _smooth(t / ARM_WAIST_AT)
    return ARM_W_WAIST + (LED_HOLDER_W - ARM_W_WAIST) * _smooth(
        (t - ARM_WAIST_AT) / (1 - ARM_WAIST_AT))


def _arm(led, curve):
    """Kökten LED yuvasına tek eğri: (iki kenar + burun köşeleri, yön, kablo kanalı)."""
    z, y, in_plane, _ = led
    a = math.radians(in_plane)
    d = Vector(math.cos(a), math.sin(a))
    nose = Vector(z, y) - d * (LED_PROTRUSION / 2)
    end = nose - d * (LED_HOLE_L + LED_POCKET_L + LED_HOLDER_BACK)
    p0, p1, reach = Vector(*curve[0]), Vector(*curve[1]), curve[2]
    p2 = end - d * reach

    def at(t):
        u = 1 - t
        p = p0 * u**3 + p1 * (3 * u * u * t) + p2 * (3 * u * t * t) + end * t**3
        g = (p1 - p0) * (u * u) + (p2 - p1) * (2 * u * t) + (end - p2) * (t * t)
        g = g.normalized()
        return p, g, Vector(-g.Y, g.X)

    n = 12
    samples = [at(i / n) for i in range(n + 1)]
    w = ARM_CHANNEL_W / 2
    left = [p + side * w for p, _, side in samples]
    right = [p - side * w for p, _, side in samples]
    t0, beyond = samples[0][1], d * (LED_HOLDER_BACK + 1.0)
    channel = make_face([
        Spline(*left, tangents=(t0, d)), Line(left[-1], left[-1] + beyond),
        Line(left[-1] + beyond, right[-1] + beyond), Line(right[-1] + beyond, right[-1]),
        Spline(*right, tangents=(t0, d)), Line(right[0], left[0]),
    ])
    # Dalın serbest kısmı: her kenar için (eğri, baş noktası, baş teğeti, son nokta, burun köşesi)
    def edge_point(t, sign):
        p, _, side = at(t)
        return p + side * (sign * _arm_width(t) / 2)

    sides = []
    for sign in (1, -1):
        pts = [edge_point(ARM_FREE_FROM + (1 - ARM_FREE_FROM) * i / 5, sign) for i in range(6)]
        tan = (edge_point(ARM_FREE_FROM + 1e-3, sign) - pts[0]).normalized()
        corner = nose + Vector(-d.Y, d.X) * (sign * LED_HOLDER_W / 2)
        sides.append((Spline(*pts, tangents=(tan, d)), pts[0], tan, pts[-1], corner))
    return sides, channel


def _up(face, z0, z1):
    return Pos(0, 0, z0) * extrude(face, amount=z1 - z0, dir=(0, 0, 1))


def _res_bounds():
    x1 = -LED_PROTRUSION / 2 - RES_WALL - RES_COVER_STEP   # dış yüz orta LED'le aynı hizada
    return x1 - RES_L, x1, RES_Y0, RES_Y0 + RES_W


def _clip_outline(rear, mount_y0, top_y, arms):
    """Tek parça kapalı siluet: gövde, orta LED burnu ve iki dal birbirine teğet akar."""
    front, half = -LED_PROTRUSION / 2, LED_HOLDER_W / 2
    up, right = Vector(0, 1), Vector(1, 0)

    def bridge(p, p_dir, q, q_dir, k0, k1):
        return Bezier(p, p + p_dir * k0, q - q_dir * k1, q)

    (t_up, t_low), (b_up, b_low) = arms[0][0], arms[1][0]
    heel, r = Vector(rear, mount_y0), MOUNT_R
    shoulder, back = Vector(RES_SHOULDER_X, top_y), Vector(rear, 6.0)
    belly, chin = Vector(-21.0, mount_y0), Vector(front - 3.6, -half)
    brow = Vector(front, 12.0)
    edges = [
        # sırt: üst dal -> omuz -> topuk
        bridge(t_up[1], t_up[2] * -1, shoulder, right * -1, 9, 7),
        bridge(shoulder, right * -1, back, up * -1, 8, 9),
        Line(back, heel + up * r),
        ThreePointArc(heel + up * r, heel + Vector(r, r) * (1 - math.sqrt(0.5)), heel + right * r),
        Line(heel + right * r, belly),
        # karın -> alt dal -> çene -> orta LED burnu -> üst dal
        bridge(belly, right, b_low[1], b_low[2], 16, 14),
        bridge(b_up[1], b_up[2] * -1, chin, right, 17, 9),
        Line(chin, Vector(front, -half)), Line(Vector(front, -half), brow),
        bridge(brow, up, t_low[1], t_low[2], 7, 7),
    ]
    for high, low in ((t_up, t_low), (b_up, b_low)):
        edges += [high[0], low[0], Line(high[3], high[4]), Line(low[3], low[4]),
                  Line(high[4], low[4])]
    face = make_face(edges)
    noses = (t_up[4], t_low[4], b_up[4], b_low[4], Vector(front, -half))
    return fillet([v for v in face.vertices()
                   if any((Vector(v.X, v.Y) - q).length < 1e-3 for q in noses)], CLIP_NOSE_R)


def _led_pad(led):
    """LED yuvasının gövdeden yükselen kısmı: her yana eğimle iner (desteksiz)."""
    z, y, in_plane, _ = led
    x1 = 1.0
    x0 = -LED_PROTRUSION / 2 - LED_HOLE_L - LED_POCKET_L - LED_HOLDER_BACK
    back = PAD_SLOPE_BACK if led is not LED_MID else 1.2   # ortada arkası taç bağlantısı
    w = LED_HOLDER_W
    top = Pos((x0 + x1) / 2, 0, CLIP_H) * Rectangle(x1 - x0, w)
    foot = Pos((x0 - back + x1) / 2, 0, BODY_H) * Rectangle(x1 - x0 + back, w + 2 * PAD_SLOPE)
    pad = loft([foot, top]) + extrude(foot, amount=BODY_H - 3.5, dir=(0, 0, -1))
    return Pos(z, y, 0) * Rot(0, 0, in_plane) * pad


def make_clip():
    x0, x1, y0, y1 = _res_bounds()
    step = RES_COVER_STEP
    cross_z = -13.5                      # kabloların orta cepten geçtiği hat
    stop = MOUNT_Z + BAND_WIDTH / 2 + 0.2
    rear = MOUNT_Z - BAND_WIDTH / 2 - 0.3
    mount_y0 = MOUNT_Y - DT_FEMALE_WIDE - MOUNT_WALL
    arms = [_arm(LED_TOP, ARM_TOP_CURVE), _arm(LED_BOTTOM, ARM_BOTTOM_CURVE)]
    outline = _clip_outline(rear, mount_y0, y1 + step + RES_WALL, arms)

    def plate(height):
        p = extrude(outline, amount=height, dir=(0, 0, 1))
        return fillet(p.faces().sort_by(Axis.Z)[-1].outer_wire().edges(), CLIP_TOP_FILLET)

    body, tall = plate(BODY_H), plate(CLIP_H)
    for led in (LED_TOP, LED_MID, LED_BOTTOM):
        body += tall & _led_pad(led)
    body = soften_bed(body, CLIP_BED_CHAMFER, CLIP_BED_SOFTEN)

    # Hazne, kapak yuvası, kırlangıç, kablo yolları
    floor = BODY_H - RES_COVER_T - 0.1 - RES_D
    body -= _up(soft_rect(x0, x1, y0, y1, (2,) * 4), floor, CLIP_H + 1)
    body -= _up(soft_rect(x0 - step, x1 + step, y0 - step, y1 + step, (2.5,) * 4),
                BODY_H - RES_COVER_T - 0.1, CLIP_H + 1)
    body -= _female_dovetail(rear - 1, stop, MOUNT_Y, BODY_H, -1)
    body -= box(MOUNT_Z - 5.0, x0 + 1, TROUGH_Y - 1.1, TROUGH_Y + 1.1, BODY_H - TROUGH_D, CLIP_H + 1)
    w = CROSS_CHANNEL_W / 2
    body -= box(cross_z - w, cross_z + w, 0, y0 + 1, ARM_PLATE_T, CLIP_H + 1)
    for led in (LED_TOP, LED_MID, LED_BOTTOM):
        body -= _holder_cut(led)
    for _, channel in arms:
        body -= _up(channel, ARM_PLATE_T, CLIP_H + 1)
    return body


def make_res_cover():
    x0, x1, y0, y1 = _res_bounds()
    e = RES_COVER_STEP - RES_COVER_CLEARANCE
    return _up(soft_rect(x0 - e, x1 + e, y0 - e, y1 + e, (2.3,) * 4),
               BODY_H - RES_COVER_T, BODY_H)


# =====================================================================
# BASKI YÖNÜ, MONTAJ, DIŞA AKTARMA
# =====================================================================
def on_bed(part):
    bb = part.bounding_box()
    return Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, -bb.min.Z) * part


def flip(part):
    """Çalışma çerçevesi sol-elli; gerçek parça aynalanarak elde edilir."""
    return mirror(part, Plane.YZ)


def make_parts():
    """Baskı yönünde parçalar."""
    return {
        "tac_iskeleti": on_bed(make_band()),
        "sol_kutu": on_bed(flip(make_box())),
        "kutu_kapagi": on_bed(Rot(180, 0, 0) * flip(make_lid())),
        "sarj_surgusu": on_bed(Rot(0, -90, 0) * flip(make_shutter())),
        "sag_led_kolu": on_bed(flip(make_clip())),
        "direnc_kapagi": on_bed(flip(make_res_cover())),
    }


# Dünya çerçevesi: X = sağ, Y = ileri, Z = yukarı (taç yarım dairesinin merkezi = 0)
BAND_PLACE = Plane((0, BAND_WIDTH / 2, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)).location
BOX_PLACE = Plane((-R_OUT, -BOX_BAND_U, DT_CENTER_Y - BOX_DT_Y),
                  x_dir=(0, -1, 0), z_dir=(-1, 0, 0)).location
CLIP_PLACE = Plane((R_OUT + BODY_H, -MOUNT_Z, DT_CENTER_Y - MOUNT_Y),
                   x_dir=(0, -1, 0), z_dir=(-1, 0, 0)).location


def make_assembly(shutter_offset=0.0):
    return {
        "tac_iskeleti": BAND_PLACE * make_band(),
        "sol_kutu": BOX_PLACE * flip(make_box()),
        "kutu_kapagi": BOX_PLACE * flip(make_lid()),
        "sarj_surgusu": BOX_PLACE * flip(make_shutter(shutter_offset)),
        "sag_led_kolu": CLIP_PLACE * flip(make_clip()),
        "direnc_kapagi": CLIP_PLACE * flip(make_res_cover()),
    }


if __name__ == "__main__":
    EXPORT_DIR.mkdir(exist_ok=True)
    for name, part in make_parts().items():
        export_stl(part, str(EXPORT_DIR / f"{name}.stl"))
        export_step(part, str(EXPORT_DIR / f"{name}.step"))
        print(f"{name:14s} {part.volume / 1000:6.2f} cm3  kati={len(part.solids())}")

    asm = make_assembly()
    for name, part in asm.items():
        part.label = name
    compound = Compound(label="headtracker_montaj", children=list(asm.values()))
    export_step(compound, str(EXPORT_DIR / "headtracker_montaj.step"))
    export_stl(compound, str(EXPORT_DIR / "headtracker_montaj.stl"))

    try:
        from ocp_vscode import get_port, show

        if get_port() is None:
            raise RuntimeError("OCP CAD Viewer acik degil")
        show(*asm.values(), names=list(asm))
    except Exception as exc:  # viewer kapalıyken betik çökmemeli
        print(f"Canli onizleme atlandi: {exc}")
