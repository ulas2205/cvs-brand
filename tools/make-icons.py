#!/usr/bin/env python3
"""CvS Software - marka gorsellerini uretir.

Uretilenler:
  1) Perde urun ikonu (perde + isik):
     - adaptive foreground (saydam, 108dp kare)
     - eski surum mipmap'leri (kare + yuvarlak)
  2) CvS Software cati logosu (monogram) -> PNG (GitHub, README)

Girdi: bu klasordeki SVG dosyalari. Cikti: assets/ ve verilen hedef klasoru.
"""
import os
import shutil
import subprocess
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")

MARK_SVG = os.path.join(ROOT, "cvs-mark.svg")
LOGO_SVG = os.path.join(ROOT, "cvs-logo.svg")
BRAND_SVG = os.path.join(ROOT, "cvs-software-logo.svg")

# Adaptive icon: 108dp tuval, guvenli alan merkezde 72dp.
# Isaret 512 tuvalde 77..435 x 108..405 (genislik 358) -> 66dp'ye olceklenir.
FG_SCALE = 66.0 / 358.0
FG_CX, FG_CY = 256.0, 256.5

ADAPTIVE_SIZES = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}
LEGACY_SIZES = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}


def render(svg_path: str, size: int, out_path: str) -> None:
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    subprocess.run(
        ["rsvg-convert", "-w", str(size), "-h", str(size), svg_path, "-o", out_path],
        check=True,
    )


def make_foreground_svg() -> str:
    """Isaret SVG'sini adaptive foreground icin 108x108 tuvale donusturur."""
    with open(MARK_SVG, encoding="utf-8") as fh:
        svg = fh.read()
    svg = svg.replace('width="512" height="512" viewBox="0 0 512 512"',
                      'width="108" height="108" viewBox="0 0 108 108"')
    transform = (f'<g transform="translate(54,54) scale({FG_SCALE:.6f}) '
                 f'translate({-FG_CX},{-FG_CY})">')
    svg = svg.replace("</defs>", "</defs>\n  " + transform, 1)
    svg = svg.replace("</svg>", "  </g>\n</svg>", 1)
    out = os.path.join(ASSETS, "cvs-foreground.svg")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(svg)
    return out


def make_adaptive(res_dir: str) -> None:
    fg_svg = make_foreground_svg()
    for density, px in ADAPTIVE_SIZES.items():
        render(fg_svg, px, os.path.join(res_dir, f"mipmap-{density}", "ic_launcher_foreground.png"))
    # Adaptive tanimlari
    anydpi = os.path.join(res_dir, "mipmap-anydpi-v26")
    os.makedirs(anydpi, exist_ok=True)
    for name in ("ic_launcher.xml", "ic_launcher_round.xml"):
        with open(os.path.join(anydpi, name), "w", encoding="utf-8") as fh:
            fh.write(
                '<?xml version="1.0" encoding="utf-8"?>\n'
                '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
                '    <background android:drawable="@drawable/ic_launcher_background" />\n'
                '    <foreground android:drawable="@mipmap/ic_launcher_foreground" />\n'
                '    <monochrome android:drawable="@mipmap/ic_launcher_foreground" />\n'
                '</adaptive-icon>\n'
            )
    # Zemin (gradyan)
    draw_dir = os.path.join(res_dir, "drawable")
    os.makedirs(draw_dir, exist_ok=True)
    with open(os.path.join(draw_dir, "ic_launcher_background.xml"), "w", encoding="utf-8") as fh:
        fh.write(
            '<?xml version="1.0" encoding="utf-8"?>\n'
            '<shape xmlns:android="http://schemas.android.com/apk/res/android"\n'
            '    android:shape="rectangle">\n'
            '    <gradient\n'
            '        android:angle="270"\n'
            '        android:startColor="#1E2866"\n'
            '        android:centerColor="#121940"\n'
            '        android:endColor="#070A1C"\n'
            '        android:type="linear" />\n'
            '</shape>\n'
        )


def make_legacy(res_dir: str) -> None:
    """Eski surum mipmap'leri: kare (yuvarlatilmis zemin) + yuvarlak."""
    for density, px in LEGACY_SIZES.items():
        tmp = os.path.join(ASSETS, f"_tmp_{px}.png")
        render(LOGO_SVG, px, tmp)
        im = Image.open(tmp).convert("RGBA")
        # Kare ikon: SVG'de zemin zaten yuvarlak kose, ek islem gerekmez.
        out_dir = os.path.join(res_dir, f"mipmap-{density}")
        os.makedirs(out_dir, exist_ok=True)
        im.save(os.path.join(out_dir, "ic_launcher.png"))
        # Yuvarlak ikon: daire maskesi
        circle = Image.new("L", (px, px), 0)
        ImageDraw.Draw(circle).ellipse((0, 0, px - 1, px - 1), fill=255)
        rnd = Image.new("RGBA", (px, px), (0, 0, 0, 0))
        rnd.paste(im, (0, 0), circle)
        rnd.save(os.path.join(out_dir, "ic_launcher_round.png"))
        os.remove(tmp)


def make_brand_pngs() -> None:
    for size, name in ((512, "cvs-software-logo-512.png"), (1024, "cvs-software-logo-1024.png"),
                       (256, "cvs-software-logo-256.png")):
        render(BRAND_SVG, size, os.path.join(ASSETS, name))
    render(LOGO_SVG, 512, os.path.join(ASSETS, "perde-logo-512.png"))
    render(LOGO_SVG, 1024, os.path.join(ASSETS, "perde-logo-1024.png"))


def main() -> None:
    os.makedirs(ASSETS, exist_ok=True)
    make_brand_pngs()
    print("[marka] cati logo PNG'leri hazir:", ASSETS)

    for target in sys.argv[1:]:
        res_dir = target
        if not res_dir.endswith("/res"):
            res_dir = os.path.join(res_dir, "res")
        if not os.path.isdir(res_dir):
            print(f"[marka] ATLANDI (res yok): {target}")
            continue
        make_adaptive(res_dir)
        make_legacy(res_dir)
        print(f"[marka] ikonlar yazildi: {res_dir}")


if __name__ == "__main__":
    main()
