"""exports/ içindeki baskı STL'lerini aynı geometriyle 3MF'e çevirir ve geri okuyup doğrular."""
import sys
from pathlib import Path

import numpy as np
import trimesh
from lib3mf import Lib3MF

EXPORT_DIR = Path(__file__).resolve().parent.parent / "exports"
PARTS = ("tac_iskeleti", "sol_kutu", "kutu_kapagi", "sarj_surgusu", "sag_led_kolu",
         "direnc_kapagi", "ps3eye_tripod")
BED_CENTER = 110.0           # parça tablanın ortasına yakın açılsın (220 mm ve üstü tabla)
VOLUME_TOL = 1e-4            # STL'e göre bağıl hacim farkı
SIZE_TOL = 0.001             # mm


def write(name, mesh, path):
    wrapper = Lib3MF.Wrapper()
    model = wrapper.CreateModel()
    model.SetUnit(Lib3MF.ModelUnit.MilliMeter)
    obj = model.AddMeshObject()
    obj.SetName(name)
    obj.SetGeometry([Lib3MF.Position(tuple(map(float, v))) for v in mesh.vertices],
                    [Lib3MF.Triangle(tuple(map(int, f))) for f in mesh.faces])
    if not (obj.IsValid() and obj.IsManifoldAndOriented()):
        raise ValueError(f"{name}: 3MF ağı kapalı/yönlü değil")
    model.AddBuildItem(obj, wrapper.GetTranslationTransform(BED_CENTER, BED_CENTER, 0.0))
    model.QueryWriter("3mf").WriteToFile(str(path))


def read(path):
    """(ad, birim, dönüşümü uygulanmış ağ, uyarı sayısı)"""
    model = Lib3MF.Wrapper().CreateModel()
    reader = model.QueryReader("3mf")
    reader.SetStrictModeActive(True)
    reader.ReadFromFile(str(path))
    items = model.GetBuildItems()
    if items.Count() != 1:
        raise ValueError(f"{path.name}: {items.Count()} parça")
    items.MoveNext()
    item = items.GetCurrent()
    obj = model.GetMeshObjectByID(item.GetObjectResource().GetResourceID())
    move = np.array([list(r) for r in item.GetObjectTransform().Fields])
    pts = np.array([list(v.Coordinates) for v in obj.GetVertices()]) @ move[:3] + move[3]
    tri = np.array([list(t.Indices) for t in obj.GetTriangleIndices()])
    return (obj.GetName(), model.GetUnit(), trimesh.Trimesh(pts, tri, process=False),
            reader.GetWarningCount())


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    failed = 0
    for name in PARTS:
        src = trimesh.load(EXPORT_DIR / f"{name}.stl")
        path = EXPORT_DIR / f"{name}.3mf"
        write(name, src, path)
        got, unit, m, warnings = read(path)
        ok = (got == name and unit == Lib3MF.ModelUnit.MilliMeter and warnings == 0
              and m.is_watertight and m.is_winding_consistent and m.body_count == 1
              and len(m.faces) == len(src.faces)
              and abs(m.volume / src.volume - 1) < VOLUME_TOL
              and np.abs(m.extents - src.extents).max() < SIZE_TOL
              and abs(m.bounds[0][2]) < SIZE_TOL and m.bounds[0].min() > -SIZE_TOL)
        failed += not ok
        print(f"[{'OK  ' if ok else 'HATA'}] {path.name:20s} {m.extents.round(1)} mm  "
              f"{m.volume / 1000:.2f} cm3  {path.stat().st_size / 1e6:.2f} MB")
    sys.exit(bool(failed))


if __name__ == "__main__":
    main()
