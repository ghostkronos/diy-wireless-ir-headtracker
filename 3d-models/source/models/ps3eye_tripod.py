"""Sony PS3 Eye için ölçüsüz (kablo bağlı) 1/4"-20 UNC tripod adaptörü."""

from pathlib import Path

from build123d import (
    Axis, Box, Circle, Pos, RectangleRounded, RegularPolygon, export_step,
    export_stl, extrude, fillet, loft,
)

# =====================================================================
# PARAMETRELER (mm)
# =====================================================================
PLATFORM_X, PLATFORM_Y = 62.0, 55.0   # kamera ayağının oturduğu net alan
LIP_H = 3.0                           # dudak: sol, sağ ve arka; ön açık
LIP_T = 2.0
RIM = 5.5                             # net alanın dışındaki çerçeve
PLATFORM_T = 3.0                      # dik kenar kalınlığı
CORNER_R = 12.0                       # dış köşe
INNER_R = 6.0                         # net alanın köşesi
RIM_FILLET = 1.6                      # üst dış kenar
WAIST_FILLET = 6.0                    # etek ile dik kenar arasındaki geçiş
LIP_FILLET = 0.9                      # dudağın üstü: tam yuvarlak

NUT_AF = 11.5                         # 1/4"-20 somun anahtar ağzı (11.11 + tolerans)
NUT_DEPTH = 6.0
NUT_SHOULDER = 1.6                    # somunu aşağı kaçırmayan omuz
SCREW_HOLE_D = 7.0                    # omuzdaki vida geçişi (1/4" = 6.35)
SCREW_RELIEF = 6.0                    # somun üstü boşluk (altıgen üstten açık)

TIE_SLOT_L, TIE_SLOT_W = 5.0, 2.5     # 3-4 mm kablo bağı
TIE_OFFSET_X, TIE_OFFSET_Y = 19.0, 17.0   # bağlar kamera boynunun iki yanından geçer
TIE_GROOVE_W, TIE_GROOVE_D = 6.0, 2.2     # alt yüzde bağın gömüldüğü oluk

NAME = Path(__file__).stem
EXPORT_DIR = Path(__file__).resolve().parent.parent / "exports"

HEIGHT = NUT_SHOULDER + NUT_DEPTH + SCREW_RELIEF
CONE_H = HEIGHT - PLATFORM_T          # 45° etek: desteksiz
OUT_X, OUT_Y = PLATFORM_X + 2 * RIM, PLATFORM_Y + 2 * RIM


def build():
    rect = RectangleRounded
    # Alt köşe yarıçapı eşmerkezli küçülür: köşelerde de eğim tam 45° kalır
    body = loft([
        rect(OUT_X - 2 * CONE_H, OUT_Y - 2 * CONE_H, CORNER_R - CONE_H),
        Pos(0, 0, CONE_H) * rect(OUT_X, OUT_Y, CORNER_R),
    ])
    body += Pos(0, 0, CONE_H) * extrude(rect(OUT_X, OUT_Y, CORNER_R), amount=PLATFORM_T)
    waist = [e for e in body.edges() if abs(e.bounding_box().min.Z - CONE_H) < 1e-3
             and abs(e.bounding_box().max.Z - CONE_H) < 1e-3]
    body = fillet(waist, WAIST_FILLET)
    body = fillet(body.faces().sort_by(Axis.Z)[-1].outer_wire().edges(), RIM_FILLET)

    # Dudak: ön (-Y) kenar açık, derin ayaklar öne taşabilir
    lip = extrude(rect(PLATFORM_X + 2 * LIP_T, PLATFORM_Y + 2 * LIP_T, INNER_R + LIP_T), amount=LIP_H)
    lip -= extrude(rect(PLATFORM_X, PLATFORM_Y, INNER_R), amount=LIP_H)
    lip -= Pos(0, -PLATFORM_Y / 2 - 5, LIP_H / 2) * Box(200, 20, LIP_H + 1)
    lip = fillet(lip.faces().sort_by(Axis.Z)[-1].edges(), LIP_FILLET)
    body += Pos(0, 0, HEIGHT) * lip

    # Somun yukarıdan girer, alttaki omuza dayanır
    body -= extrude(Circle(SCREW_HOLE_D / 2), amount=HEIGHT)
    body -= Pos(0, 0, NUT_SHOULDER) * extrude(
        RegularPolygon(NUT_AF / 2, 6, major_radius=False), amount=HEIGHT)

    # 8 kablo bağı yarığı (her kenarda 2) + alt oluklar
    sx = PLATFORM_X / 2 + TIE_SLOT_W / 2 + 0.2
    sy = PLATFORM_Y / 2 + TIE_SLOT_W / 2 + 0.2
    for s in (-1, 1):
        for e in (-1, 1):
            body -= Pos(e * sx, s * TIE_OFFSET_Y, HEIGHT / 2) * Box(
                TIE_SLOT_W, TIE_SLOT_L, 2 * HEIGHT)
            body -= Pos(s * TIE_OFFSET_X, e * sy, HEIGHT / 2) * Box(
                TIE_SLOT_L, TIE_SLOT_W, 2 * HEIGHT)
        body -= Pos(0, s * TIE_OFFSET_Y, TIE_GROOVE_D / 2) * Box(
            OUT_X, TIE_GROOVE_W, TIE_GROOVE_D)
        body -= Pos(s * TIE_OFFSET_X, 0, TIE_GROOVE_D / 2) * Box(
            TIE_GROOVE_W, OUT_Y, TIE_GROOVE_D)
    return body


if __name__ == "__main__":
    model = build()
    EXPORT_DIR.mkdir(exist_ok=True)
    export_stl(model, str(EXPORT_DIR / f"{NAME}.stl"))
    export_step(model, str(EXPORT_DIR / f"{NAME}.step"))
    print(f"{NAME}: {model.volume / 1000:.2f} cm3  kati={len(model.solids())}")

    try:
        from ocp_vscode import get_port, show

        if get_port() is None:
            raise RuntimeError("OCP CAD Viewer acik degil")
        show(model, names=[NAME])
    except Exception as exc:  # viewer kapalıyken betik çökmemeli
        print(f"Canli onizleme atlandi: {exc}")
