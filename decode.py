"""Read the eleven marks on each sunray from the final print-resolution JPEG.

The reader uses just the pixels and the geometry of the sun. It runs
independently of the program that drew the scene.
"""
import argparse
import json
from math import cos, radians, sin
from pathlib import Path

from PIL import Image


THRESHOLD = 28


def measure(image):
    """Sample the 11 contrasts on each ray, starting at the left edge."""
    if image.size != (3600, 4800):
        raise ValueError("Use the original 3600 × 4800 JPEG for decoding.")
    green = image.getchannel("G")
    rows = []
    for index in range(55):
        angle = radians(-73 + 146 * index / 54)
        dx, dy = sin(angle), -cos(angle)

        def intensity(radius):
            # Sample either side of the centre, where a bar leaves ink
            # but a dot does not. Average to reduce the effect of grain.
            values = []
            for along in (-0.35, 0, 0.35):
                for across in (-1.16, -1, -0.94, 0.94, 1, 1.16):
                    x = 600 + (radius + along) * dx - across * dy
                    y = 824 + (radius + along) * dy + across * dx
                    values.append(green.getpixel((int(3 * x), int(3 * y))))
            return sum(values) / len(values)

        row = []
        for bit in range(11):
            radius = 364.2 + 3.45 * bit
            paper = intensity(radius + 1.7)
            if bit > 0:  # The inner edge of the first mark borders the sun.
                paper = (paper + intensity(radius - 1.7)) / 2
            row.append(round(paper - intensity(radius), 2))
        rows.append(row)
    return rows


def to_year(row):
    return int(''.join('1' if sample > THRESHOLD else '0' for sample in row), 2)


def decode(image):
    return [to_year(row) for row in measure(image)]


def export(photo, dest):
    """Save only the measured contrast values for the offline viewer."""
    with Image.open(photo) as image:
        rows = measure(image)
    if list(map(to_year, rows)) != list(range(1972, 2027)):
        raise ValueError('The anniversary marks could not all be read.')
    data = json.dumps({'threshold': THRESHOLD, 'rows': rows}, separators=(',', ':'))
    dest.write_text('// Measured from the full-resolution JPEG by decode.py.\n'
                    + 'const readings = ' + data + ';\n', encoding='utf-8')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("photo", nargs="?", type=Path,
                        default=Path(__file__).parent / "output" / "Victory-Day-2026.jpg")
    with Image.open(parser.parse_args().photo) as image:
        decoded = decode(image)
    for start in range(0, len(decoded), 11):
        print("  ".join(map(str, decoded[start:start + 11])))
    if decoded != list(range(1972, 2027)):
        raise SystemExit("The decoded years differ from the anniversary sequence.")
    print("55 years of Victory • 605 marks read from the poster")
