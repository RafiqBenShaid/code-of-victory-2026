"""A border for 16 December, in the colours of the hill and the lake.

Each four-petalled flower grows from one stepped quarter, reflected in
the two axes. The stem between neighbours follows the profile of a wave.
"""
from ink import box, group, line, poly

CENTRES = tuple(60 + 72 * i for i in range(16))
ROW = 1564


def lozenge(x, y, w, h, colour):
    poly([(x-w, y), (x, y-h), (x+w, y), (x, y+h)], colour)


def blossom(x, y, scale=1, dark=True):
    petal, edge, seed = ('eb4929', 'edb559', 'fff1bd') if dark else ('d6231b', '00513e', 'f5b344')
    with group(x, y, sx=scale):
        for turn in range(0, 360, 90):
            with group(angle=turn):
                # A stair-stepped edge at each petal tip suggests the warp.
                poly([(-2,-5), (-4,-5), (-4,-10), (-2,-10), (-2,-13),
                      (2,-13), (2,-10), (4,-10), (4,-5), (2,-5), (0,-3)], petal)
                poly([(5,-5), (5,-9), (8,-9), (8,-11), (11,-11), (11,-8),
                      (9,-8), (9,-5)], edge)
                box(-0.85, -11, 1.7, 4.8, edge)
            with group(angle=turn + 45):
                lozenge(0, -17, 1.9, 2.6, edge)
        lozenge(0, 0, 4.5, 4.5, seed)


def hem():
    for sign in (-1, 1):
        with group(0, ROW, sx=1, sy=sign):
            box(24, 18, 1152, 1.3, 'bb8d48')
            box(24, 21, 1152, 1.4, '9a4028')
            for k in range(16 * 6):
                box(26 + 12 * k, 15.4, 8, 0.9, '368369')
    for x in CENTRES:
        blossom(x, ROW)
        for sign in (-1, 1):
            with group(x, ROW, sx=sign, sy=1):
                for flip in (-1, 1):
                    with group(sx=1, sy=flip):
                        line([(10, 1), (14, 1), (14, 4), (17, 4), (17, 7),
                              (20, 7), (20, 10), (23, 10), (23, 13),
                              (31, 13), (31, 10), (34, 10), (34, 7), (36, 7)],
                             'd99847', 2)
                        lozenge(26, 8.8, 3, 2.3, 'e6b758')
                lozenge(24, 0, 6, 4.8, '429170')
                lozenge(24, 0, 2, 1.7, 'ffdf8f')
                poly([(31, 0), (36, -4.5), (36, 4.5)], 'db3c23')
