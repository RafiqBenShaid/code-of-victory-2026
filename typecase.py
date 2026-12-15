"""Shape the smaller labels with HarfBuzz. The headline is drawn by hand in title.py."""
from functools import lru_cache
from io import BytesIO
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.pens.cairoPen import CairoPen
import uharfbuzz as hb
import ink


@lru_cache(maxsize=None)
def font(name):
    data = (Path(__file__).parent / 'fonts' / (name + '.ttf')).read_bytes()
    tt = TTFont(BytesIO(data))
    return hb.Font(hb.Face(data)), tt.getGlyphSet(), tt.getGlyphOrder()


def label(text, x, y, width, height, colour, weight=0, tracking=0,
          face='FreeSerif', angle=0, skew=0, outline=None, alpha=1):
    """Centre a whole shaped line in a given box. Weight is in artboard units."""
    f, glyphs, names = font(face)
    b = hb.Buffer()
    b.add_str(text)
    b.guess_segment_properties()
    hb.shape(f, b)
    with ink.group(x, y, angle):
        c = ink.ctx
        c.save()
        c.scale(0.1, -0.1)
        pen = CairoPen(glyphs, c)
        offset = 0
        for info, pos in zip(b.glyph_infos, b.glyph_positions):
            c.save()
            c.translate(offset + pos.x_offset, pos.y_offset)
            glyphs[names[info.codepoint]].draw(pen)
            c.restore()
            offset += pos.x_advance + tracking
        c.restore()
        x0, y0, x1, y1 = c.path_extents()
        shape = c.copy_path()
        c.new_path()
        c.save()
        c.transform(ink.cairo.Matrix(1, skew, 0, 1, 0, 0))
        c.scale(width / (x1 - x0), height / (y1 - y0))
        c.translate(-(x1 + x0) / 2, -(y1 + y0) / 2)
        c.append_path(shape)
        c.restore()
        ink.finish(colour, (outline or colour) if weight else None, weight, alpha)
