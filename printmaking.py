"""A procedural paper surface. No samples or texture files are read."""
import sys
from PIL import Image
import numpy as np


def finish(sheet):
    sheet.flush()
    order = 'BGRX' if sys.byteorder == 'little' else 'XRGB'
    w, h = sheet.get_width(), sheet.get_height()
    art = Image.frombytes('RGB', (w, h), sheet.get_data(), 'raw', order)
    rng = np.random.default_rng(16121971)

    def noise(cell_w, cell_h):
        size = (max(1, int(1600 / cell_h)), max(1, int(1200 / cell_w)))
        samples = rng.standard_normal(size, dtype='f')
        field = Image.fromarray(samples).resize((w, h), Image.Resampling.BILINEAR)
        return np.asarray(field)

    # Combine large, faint washes with short horizontal paper fibres.
    grain = noise(32, 31) * 2.5
    grain += noise(4.5, 4.1) * 2.65
    grain += noise(2, 0.39) * 5.1
    grain += noise(0.78, 0.72) * 7.2
    grain += rng.standard_normal((h, w), dtype='f') * 3.7
    # Pinholes where ink doesn't reach the bottom of a pit in the paper.
    voids = noise(0.62, 0.62)
    voids = np.clip((voids - 1.52) * 0.69, 0, 0.68)
    voids += np.clip((noise(1.55, 1.4) - 1.94) * 0.47, 0, 0.55)
    # Ink darkens and warms slightly towards the outside edge.
    x = np.linspace(-1, 1, w, dtype='f')**4
    y = np.linspace(-1, 1, h, dtype='f')[:, None]**4
    edge = x + y
    # Use a common two-level step across the colour plates for a compact PNG.
    grain = 2 * np.rint(grain * 0.5)
    plates = []
    for channel, paper, falloff in zip(art.split(), (252, 233, 187), (6, 11, 14)):
        plate = np.asarray(channel, dtype='f')
        plate += (paper - plate) * voids
        plate += grain - edge * falloff * np.minimum(plate * 0.009, 1)
        plates.append(Image.fromarray(np.clip(plate + 0.5, 0, 255).astype('uint8')))
    return Image.merge('RGB', plates)
