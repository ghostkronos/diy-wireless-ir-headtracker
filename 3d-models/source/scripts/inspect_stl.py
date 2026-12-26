"""STL denetim aracı: teknik kontroller + 4 açılı (2x2) PNG önizleme.

Kullanım:  .venv/Scripts/python.exe scripts/inspect_stl.py exports/parca.stl
Çıkış kodu: 0 = tek parça ve su geçirmez, 1 = geometri sorunlu, 2 = dosya okunamadı.
"""

import argparse
import sys
from pathlib import Path

import matplotlib
import numpy as np
import pyvista as pv
import trimesh

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PREVIEW_DIR = PROJECT_ROOT / "previews"
# VTK'nin gömülü fontunda "İ" gibi harfler yok; matplotlib ile gelen DejaVu kullanılır.
FONT = str(Path(matplotlib.get_data_path()) / "fonts" / "ttf" / "DejaVuSans.ttf")

WINDOW_SIZE = (1800, 1600)
FEATURE_ANGLE = 20.0  # derece; bundan keskin kenarlar çizilir
OVERHANG_LIMIT = 45.0  # derece; dikeyden bu kadar fazla yatan alt yüzeyler destek ister
BED_TOLERANCE = 0.05  # mm; bu yükseklik altındaki yüzey tablaya oturuyor sayılır

# (başlık, kamera yönü, yukarı vektörü, gösterilecek eksenler)
VIEWS = [
    ("Ön (-Y'den bakış)", (0, -1, 0), (0, 0, 1), "xz"),
    ("Sağ Yan (+X'ten bakış)", (1, 0, 0), (0, 0, 1), "yz"),
    ("Üst (+Z'den bakış)", (0, 0, 1), (0, 1, 0), "xy"),
    ("İzometrik", (1, -1, 0.8), (0, 0, 1), "xyz"),
]


def load_mesh(path: Path) -> trimesh.Trimesh:
    mesh = trimesh.load(path, force="mesh")
    if len(mesh.faces) == 0:
        raise ValueError("dosyada üçgen yok")
    return mesh


def report(mesh: trimesh.Trimesh, path: Path) -> bool:
    """Kontrolleri yazdırır; parça tek gövde ve su geçirmezse True döner."""
    size = mesh.extents
    components = mesh.body_count
    watertight = bool(mesh.is_watertight)

    normals, areas = mesh.face_normals, mesh.area_faces
    top_of_face = mesh.triangles[:, :, 2].max(axis=1)
    on_bed = (top_of_face < mesh.bounds[0][2] + BED_TOLERANCE) & (normals[:, 2] < -0.99)
    # Aşağı bakan yüzey: dikey duvar 0°, yatay tavan 90°.
    lean = np.degrees(np.arcsin(np.clip(-normals[:, 2], -1, 1)))
    overhang = (lean > OVERHANG_LIMIT + 0.5) & ~on_bed

    def mark(ok: bool) -> str:
        return "OK  " if ok else "HATA"

    print(f"Dosya          : {path.name} ({len(mesh.faces)} üçgen)")
    print(f"Bounding box   : X {size[0]:.2f}  Y {size[1]:.2f}  Z {size[2]:.2f} mm")
    print(f"[{mark(components == 1)}] Parça sayısı : {components}")
    print(f"[{mark(watertight)}] Su geçirmez   : {'evet' if watertight else 'hayır'}")
    note = "" if watertight else "  (su geçirmez değil, güvenilmez)"
    print(f"Hacim          : {mesh.volume / 1000:.3f} cm³{note}")
    print(f"Tabla teması   : {areas[on_bed].sum():.1f} mm²")
    print(f"Destek gereken : {areas[overhang].sum():.1f} mm² (>{OVERHANG_LIMIT:.0f}° sarkma)")
    return components == 1 and watertight


def fit_scale(mesh: pv.PolyData, direction: np.ndarray, up: np.ndarray) -> float:
    """Parçayı, eksen yazılarına pay bırakarak kadraja sığdıran ortografik ölçek."""
    right = np.cross(up, direction)
    right /= np.linalg.norm(right)
    screen_up = np.cross(direction, right)
    half = np.array(mesh.bounds_size) / 2
    aspect = WINDOW_SIZE[0] / WINDOW_SIZE[1]
    return 1.6 * max(half @ np.abs(screen_up), half @ np.abs(right) / aspect)


def render(path: Path, size_mm: np.ndarray, out: Path) -> None:
    mesh = pv.read(path).clean()
    edges = mesh.extract_feature_edges(
        feature_angle=FEATURE_ANGLE,
        boundary_edges=True,
        non_manifold_edges=True,
        manifold_edges=False,
    )
    plotter = pv.Plotter(
        off_screen=True, shape=(2, 2), window_size=WINDOW_SIZE, border=True
    )
    center = np.array(mesh.center)
    distance = mesh.length * 3
    # İnce boyutlarda yazılar üst üste binmesin
    labels = [5 if s > 0.3 * max(size_mm) else 2 for s in size_mm]

    for i, (title, direction, up, axes) in enumerate(VIEWS):
        plotter.subplot(i // 2, i % 2)
        plotter.set_background("white")
        surface = plotter.add_mesh(mesh, color="#8fb4d9", ambient=0.25, diffuse=0.75)
        # Yüzeyi hafifçe geri iter; kenar çizgileri yüzeyin içinde kaybolmaz.
        surface.mapper.SetResolveCoincidentTopologyToPolygonOffset()
        if edges.n_points:
            plotter.add_mesh(edges, color="black", line_width=3)

        plotter.enable_parallel_projection()
        unit = np.array(direction, float) / np.linalg.norm(direction)
        plotter.camera_position = [center + unit * distance, center, up]
        plotter.add_silhouette(mesh, color="black", line_width=3)
        plotter.show_bounds(
            show_xaxis="x" in axes,
            show_yaxis="y" in axes,
            show_zaxis="z" in axes,
            show_xlabels="x" in axes,
            show_ylabels="y" in axes,
            show_zlabels="z" in axes,
            xtitle="X (mm)",
            ytitle="Y (mm)",
            ztitle="Z (mm)",
            n_xlabels=labels[0],
            n_ylabels=labels[1],
            n_zlabels=labels[2],
            fmt="%.1f",
            font_size=14,
            color="#333333",
            location="outer",
            ticks="outside",
            padding=0.0,
        )
        plotter.add_axes(line_width=3, color="black")
        plotter.add_text(
            title, position=(0.03, 0.93), viewport=True, font_size=15,
            color="black", font_file=FONT,
        )
        if i == len(VIEWS) - 1:
            dims = " x ".join(f"{v:.1f}" for v in size_mm)
            plotter.add_text(
                f"{path.stem}: {dims} mm", position=(0.03, 0.88), viewport=True,
                font_size=10, color="#333333", font_file=FONT,
            )
        plotter.reset_camera()
        plotter.camera.parallel_scale = fit_scale(mesh, unit, np.array(up, float))

    out.parent.mkdir(parents=True, exist_ok=True)
    plotter.screenshot(str(out))
    plotter.close()


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="STL denetimi ve 4 açılı önizleme")
    parser.add_argument("stl", type=Path, help="denetlenecek .stl dosyası")
    path = parser.parse_args().stl

    if path.suffix.lower() != ".stl" or not path.is_file():
        print(f"HATA: .stl dosyası bulunamadı: {path}", file=sys.stderr)
        return 2
    try:
        mesh = load_mesh(path)
    except Exception as exc:
        print(f"HATA: {path} okunamadı: {exc}", file=sys.stderr)
        return 2

    ok = report(mesh, path)
    out = PREVIEW_DIR / f"{path.stem}_views.png"
    render(path, mesh.extents, out)
    print(f"Önizleme       : {out.relative_to(PROJECT_ROOT).as_posix()}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
