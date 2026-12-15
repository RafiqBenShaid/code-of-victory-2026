"""A small drawing kit. Coordinates are in points on a 1200 × 1600 artboard."""
import math
from contextlib import contextmanager
from functools import lru_cache

import cairo
from fontTools.pens.cairoPen import CairoPen
from fontTools.svgLib.path import parse_path


@lru_cache(maxsize=None)
def rgb(colour):
    return tuple(int(colour[i:i + 2], 16) / 255 for i in (0, 2, 4))


def mix(a, b, t):
    t = max(0, min(1, t))
    return ''.join(f'{round((x * (1 - t) + y * t) * 255):02x}' for x, y in zip(rgb(a), rgb(b)))


def gradient(x1, y1, x2, y2, *stops):
    g = cairo.LinearGradient(x1, y1, x2, y2)
    for i, pair in enumerate(stops):
        t, c = pair if isinstance(pair, tuple) else (i / (len(stops) - 1), pair)
        g.add_color_stop_rgba(t, *rgb(c[:6]), int(c[6:], 16) / 255 if c[6:] else 1)
    return g


def begin(surface, scale=1):
    global ctx, pen
    ctx = cairo.Context(surface)
    ctx.scale(scale, scale)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    pen = CairoPen(None, ctx)


@contextmanager
def group(x=0, y=0, angle=0, sx=1, sy=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(angle))
    ctx.scale(sx, sx if sy is None else sy)
    try:
        yield
    finally:
        ctx.restore()


def paint(c, alpha):
    if isinstance(c, str):
        ctx.set_source_rgba(*rgb(c), alpha)
    else:
        ctx.set_source(c)


def finish(fill=None, stroke=None, size=1, alpha=1):
    if fill:
        paint(fill, alpha)
        ctx.fill_preserve()
    if stroke:
        paint(stroke, alpha)
        ctx.set_line_width(size)
        ctx.stroke()
    ctx.new_path()


def path(d, fill=None, stroke=None, size=1, alpha=1):
    parse_path(d, pen)
    finish(fill, stroke, size, alpha)


def points(pts, close=True):
    ctx.move_to(*pts[0])
    for xy in pts[1:]:
        ctx.line_to(*xy)
    if close:
        ctx.close_path()


def poly(pts, fill=None, stroke=None, size=1, alpha=1):
    points(pts)
    finish(fill, stroke, size, alpha)


def line(pts, colour, width=1, alpha=1):
    points(pts, False)
    finish(None, colour, width, alpha)


def box(x, y, w, h, colour, alpha=1):
    ctx.rectangle(x, y, w, h)
    finish(colour, alpha=alpha)


def circ(x, y, r, fill=None, stroke=None, size=1, alpha=1):
    ctx.arc(x, y, r, 0, math.tau)
    finish(fill, stroke, size, alpha)


@contextmanager
def clipped(shape):
    with group():
        if isinstance(shape, str):
            parse_path(shape, pen)
        elif isinstance(shape, tuple):
            ctx.arc(*shape, 0, math.tau)
        else:
            points(shape)
        ctx.clip()
        yield
