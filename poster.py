"""পাহাড়ে বিজয়ের আলো  •  Victory Day 2026, Rangamati."""
import argparse
from pathlib import Path

import cairo
from PIL import Image


import campus
import dawn
import decode
import garland
import ink
import lake
import printmaking
import title
import tribute

HERE = Path(__file__).resolve().parent
NAME = "Victory-Day-2026"
WIDTH, HEIGHT = 1200, 1600
SCALE = 3


def draw():
    """Paint both editions with the same geometry, from paper to foreground."""
    paper = ink.gradient(0, 0, 0, 980, "f5e5bf", "fff4d6", "ffdb91")
    ink.box(0, 0, WIDTH, HEIGHT, paper)
    title.headings()
    dawn.sun()
    dawn.flock()
    lake.paint()
    dawn.flag()
    garland.bank()
    campus.paint()
    garland.wreath()
    garland.edges('far')
    tribute.paint()
    tribute.ribbons()
    for index in range(len(garland.FLOWERS)):
        garland.flower(index)
    garland.edges('near')
    title.signature()


def raster(directory):
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, WIDTH * SCALE, HEIGHT * SCALE)
    ink.begin(sheet, SCALE)
    draw()
    image = printmaking.finish(sheet)
    image.save(directory / f"{NAME}.jpg", quality=90, subsampling=0,
               optimize=True, dpi=(300, 300))
    small = image.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    small.save(directory / "preview.jpg", quality=94, subsampling=0, optimize=True)


def vector(directory):
    # 12 × 16 inches at 72 PDF points per inch. Every letter is a path.
    page = cairo.PDFSurface(str(directory / f"{NAME}.pdf"), 12 * 72, 16 * 72)
    page.set_metadata(cairo.PDF_METADATA_TITLE, "Victory Day 2026 • Rangamati")
    ink.begin(page, 72 / 100)
    draw()
    page.finish()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE / "output",
                        help="Output directory for the poster and preview")
    target = parser.parse_args().out
    target.mkdir(exist_ok=True, parents=True)
    raster(target)
    decode.export(target / f"{NAME}.jpg", target / 'rays.js')
    vector(target)
    print(f"Poster, preview and vector PDF written to {target}")


if __name__ == "__main__":
    main()
