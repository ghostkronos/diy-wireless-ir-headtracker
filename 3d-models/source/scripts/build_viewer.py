"""Tüm parçaları tek dosyalık, internetsiz çalışan 3B HTML önizlemesine gömer.

Kullanım: .venv/Scripts/python.exe scripts/build_viewer.py  ->  previews/headtracker_3d.html
viewer_bundle.js: three.js (MIT) + görüntüleyici kodu, önceden paketlenmiş.
"""

import base64
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "models"))

import headtracker_taci as h  # noqa: E402
import ps3eye_tripod as t  # noqa: E402
from components import balance, led_world, make_components  # noqa: E402

# id: (ad, renk, görünüm, tam açılımdaki kayma [sağ, ileri, yukarı] mm)
INFO = {
    "tac_iskeleti": ("Taç iskeleti", "#4b5865", "tac", (0, 0, 0)),
    "sol_kutu": ("Sol elektronik kutusu", "#3f7fb5", "tac", (-45, 0, 0)),
    "kutu_kapagi": ("Kutu kapağı", "#8fb9d8", "tac", (-90, 0, 0)),
    "sarj_surgusu": ("Şarj sürgüsü", "#e08a2c", "tac", (-45, -35, 0)),
    "sag_led_kolu": ("Sağ LED kolu", "#4f9a78", "tac", (70, 0, 0)),
    "direnc_kapagi": ("Direnç kapağı", "#a9d0bd", "tac", (38, 0, 0)),
    "ps3eye_tripod": ("Tripod adaptörü", "#5f7f9c", "tripod", (0, 0, 0)),
}


def mesh_b64(shape):
    verts, tris = shape.tessellate(0.06, 0.15)
    v = np.array([(p.X, p.Y, p.Z) for p in verts], dtype="<f4")
    return base64.b64encode(v[np.array(tris)].tobytes()).decode()


assembly, comps = h.make_assembly(), make_components()
bal = balance(assembly, comps)
shapes = {**assembly, "ps3eye_tripod": t.build()}
printed = {**h.make_parts(), "ps3eye_tripod": shapes["ps3eye_tripod"]}
parts = []
for pid, shape in shapes.items():
    name, color, view, explode = INFO[pid]
    s = printed[pid].bounding_box().size
    parts.append({"id": pid, "name": name, "color": color, "view": view, "explode": explode,
                  "dims": f"{s.X:.0f} × {s.Y:.0f} × {s.Z:.1f} mm".replace(".", ","),
                  "mesh": mesh_b64(shape)})
data = {"parts": parts, "leds": [{"pos": list(p), "dir": list(d)} for p, d in
                                  map(led_world, (h.LED_TOP, h.LED_MID, h.LED_BOTTOM))],
        "components": [{"parent": parent, "color": color, "mesh": mesh_b64(shape)}
                       for _, _, parent, color, shape, _ in comps if shape is not None],
        "travel": h.SHUTTER_TRAVEL,
        "balance": {**bal, "top": h.R_OUT, "weights":
                    [[INFO[n][0], m] for n, m in bal["printed"].items()]
                    + [[c[0], c[1]] for c in comps]}}

here = Path(__file__).parent
html = (here / "viewer_template.html").read_text(encoding="utf-8")
html = html.replace("__MODEL__", json.dumps(data, ensure_ascii=False))
html = html.replace("__SCRIPT__", (here / "viewer_bundle.js").read_text(encoding="utf-8"))
out = ROOT / "previews" / "headtracker_3d.html"
out.write_text(html, encoding="utf-8")
print(f"{out.relative_to(ROOT).as_posix()}  {out.stat().st_size / 1e6:.1f} MB")
for led in data["leds"]:
    print([round(x, 2) for x in led["pos"]], [round(x, 2) for x in led["dir"]])
