"""RMSTU's Victory Monument, drafted from the campus photograph.

The drawing uses coordinates on the photograph's 1536 x 2048 grid. UV coordinates
on individual faces keep the masonry, joints and shadows in perspective.
"""
from random import Random
from ink import group, gradient, clipped, line, poly, mix, circ
from typecase import label

KEY = '082f2b'
LIT = 'fff2bd'
INK = '193c31'


def lerp(a, b, t):
    return (1 - t) * a + t * b


def face(corners):
    a, b, c, d = corners
    def pt(u, v):
        return tuple(lerp(lerp(a[i], b[i], u), lerp(d[i], c[i], u), v) for i in range(2))
    return pt


def hatching(shape, colour, spacing=6, width=1, alpha=0.5, slope=0.45):
    with clipped(shape):
        x0 = min(x for x, y in shape)
        x1 = max(x for x, y in shape)
        y0 = min(y for x, y in shape)
        y1 = max(y for x, y in shape)
        h = (y1 - y0) * slope
        x = x0 - max(0, h)
        while x < x1 - min(h, 0):
            line([(x, y0), (x + h, y1)], colour, width, alpha)
            x += spacing


def cast_stone(shape, colour, seed, joints=0):
    pt = face(shape)
    poly(shape, colour, KEY, 2)
    r = Random(seed)
    with clipped(shape):
        for i in range(seed % 35 + 48):
            u, v = r.random(), r.random()
            w, h = r.random() * 0.085, r.uniform(0.03, 0.42)
            poly([pt(u, v), pt(u + w, v), pt(u + w * 0.75, v + h * 0.86), pt(u, v + h)],
                 r.choice([KEY, LIT]), alpha=r.uniform(0.012, 0.1))
        for j in range(1, joints):
            v = j / joints
            line([pt(0, v), pt(1, v)], KEY, 0.95, 0.74)
            line([pt(0, v + 0.004), pt(1, v + 0.004)], LIT, 0.85, 0.52)
            for u in (0.13, 0.52, 0.91):
                circ(*pt(u, v -0.045), 1.2, KEY, alpha=0.48)
    line(shape[:2], LIT, 2)


def letters(text, x, y, w, h, skew=0, colour=LIT, weight=1, shadow=INK, depth=4):
    for n in range(depth, 0, -1):
        label(text, x + n * 0.82, y + n, w, h, shadow, weight + 0.75, skew=skew)
    label(text, x, y, w, h, colour, weight, skew=skew)


def tower():
    side = [(315, 1055), (335, 1043), (266, 1720), (238, 1717)]
    front = [(335, 1043), (607, 1104), (575, 1698), (266, 1720)]
    cast_stone(side, gradient(300, 1060, 266, 1716, '90a681', '407568', '0a403b'), 11, 17)
    hatching(side, KEY, 4, 1.3, 0.68)
    cast_stone(front, gradient(389, 1030, 336, 1710, 'fff4c4', 'f6d097', 'c19868', '497364'), 22, 17)
    # Return wall casts a long narrow shadow.
    poly([(432, 1692), (465, 1426), (489, 1417), (478, 1695)], '71472c', alpha=0.65)
    poly([(336, 1046), (327, 1134), (550, 1095)], LIT, alpha=0.38)
    hatching([(328, 1097), (466, 1074), (604, 1104), (603, 1155)], 'ae6c41', 5, 0.85, 0.48, -0.45)
    hatching([(269, 1699), (453, 1460), (512, 1452), (491, 1699)], KEY, 5, 1, 0.5, -0.45)
    line([(238, 1714), (315, 1054), (335, 1042), (608, 1103)], LIT, 4)
    line([(335, 1043), (266, 1719)], LIT, 2.2)
    letters('বাংলাদেশ ২.০', 440, 1125, 175, 29, 0.194, '23443b', 0.92, 'ffebb5', 2)
    letters('২০২৪', 464, 1274, 102, 31, 0.115, '19423a', 1.45, 'ffebb5', 2)


def brickwork(shape, rows, cols, seed, vents, shade=False):
    pt = face(shape)
    r = Random(seed)
    poly(shape, '552f23' if shade else '864231', KEY, 2)
    def quad(j, k, w, h):
        return [pt(j / cols, k / rows), pt((j + w) / cols, k / rows),
                pt((j + w) / cols, (k + h) / rows), pt(j / cols, (k + h) / rows)]
    with clipped(shape):
        for row in range(rows):
            for col in range(-1, cols + 1):
                x = col + (row % 2) * 0.5
                t = row / rows + r.uniform(-0.15, 0.15)
                colour = mix('f39652', 'a7422f', t * 1.1)
                colour = mix(colour, KEY, (t**3) * 0.63)
                if shade:
                    colour = mix(colour, '3e291f', 0.53)
                edges = quad(x + 0.02, row + 0.045, 0.96, 0.91)
                poly(edges, colour)
                line(edges[:2], LIT, 0.87, 0.38)
                if r.random() < 0.5:
                    u, v = x + r.random() * 0.7, row + r.uniform(0.1, 0.9)
                    poly(quad(u, v, 0.28, 0.16), r.choice([LIT, KEY]), alpha=0.17)
    for x, y in vents:
        cell = quad(x, y, 1.14, 1.9)
        poly(cell, KEY, KEY, 1.5)
        poly([cell[1], cell[2], cell[3], pt((x + 0.78) / cols, (y + 1.53) / rows)], '6a402e')
        line(cell[1:], LIT, 1.1, 0.68)
    line(shape[:2], LIT, 3)


def walls():
    left = [(488, 1418), (759, 1370), (758, 1716), (469, 1699)]
    right = [(944, 1336), (1204, 1291), (1256, 1811), (955, 1763)]
    brickwork(left, 31, 17, 2, [(7, 4), (13, 2), (1.5, 13), (9, 11), (11.5, 14),
                              (8, 18), (15, 18), (6, 22), (3.5, 26), (10.5, 25)])
    brickwork(right, 42, 11, 5, [(6.55, 7), (1.5, 11), (4.5, 14), (7.5, 23), (1, 26), (5, 31)])
    brickwork([(1204, 1291), (1249, 1299), (1301, 1814), (1256, 1811)], 42, 2, 4, [], True)
    hatching([(657, 1710), (758, 1370), (758, 1715)], KEY, 4, 1.55, 0.56)
    hatching([(954, 1337), (970, 1332), (1072, 1790), (946, 1765)], '4a281c', 4, 1.6, 0.72)
    hatching([(1204, 1292), (1249, 1299), (1299, 1810), (1256, 1811)], KEY, 5, 1, 0.72)
    line([(488, 1419), (758, 1370)], LIT, 3)
    letters('অমর একুশে', 1121, 1345, 141, 32, -0.158, LIT, 1.15, '633629', 4)
    letters('১৯৫২', 1174, 1381, 65, 28, -0.125, LIT, 1.12, '633629', 3)
    letters('মাতৃভাষা', 1023, 1412, 86, 30, -0.12, LIT, 1.25, '633629', 4)
    for t, x, y, w, h in [('অ', 1110, 1436, 27, 26), ('ক', 1002, 1498, 25, 23), ('বাংলা', 1145, 1506, 87, 43)]:
        letters(t, x, y, w, h, -0.07, LIT, 2, '633629', 4)


def spires():
    # Three rising fins interlock with four sloping ones.
    for i in range(3):
        x, y = 778 + i * 45, 1239 - i * 13
        dx = -3 + i * 4
        plane = [(x + 12, y), (x + 76, y + 13), (x + 79 + dx, 1744), (x + 12 + dx, 1729)]
        cast_stone(plane, gradient(x, y, x + 34, 1728, '8aa888', '346657', '0a3f3a'), 49 + i, 10)
        hatching(plane, KEY, 5, 1, 0.51)
        poly([(x, y + 4), (x + 12, y), (x + 12 + dx, 1730), (x + dx, 1733)], 'd6c693', KEY, 1.25)
        line([(x, y + 4), (x + 12, y), (x + 76, y + 13)], LIT, 2.35)
    for i in range(3, -1, -1):
        x, y = 755 + i * 46, 1315 - i * 10
        u, v = 799 + i * 56, 1277 - i * 19
        dx = -3 + i * 3.3
        h = 1720 + i * 4
        side = [(x + 16, y), (u, v), (u + dx + 2, 1756), (x + 17 + dx, h)]
        cast_stone(side, gradient(x, y, u, 1710, '9fb292', '61897a', '103f37'), 65 + i, 10)
        hatching(side, KEY, 5, 1.35, 0.54, 0.42)
        poly([(x + 16, y), (u, v), (u, v + 14), (x + 16, y + 98)], 'fff2bd', alpha=0.23)
        if i < 3:
            poly([(x + 27, y + 6), (u + 2, v + 9), (u + 7, 1744), (x + 27 + dx, h)], KEY, alpha=0.84)
        face_shape = [(x, y - 3), (x + 16, y), (x + 17 + dx, h), (x + dx, h + 4)]
        cast_stone(face_shape, gradient(x, y, x, h, 'fff4c4', 'f8ce8b', 'b19768'), 77 + i, 9)
        poly([(x, y - 3), (x + 16, y), (u, v), (u - 6, v - 1)], LIT)
        line([(x + 16, y), (u, v), (u + dx + 2, 1756)], 'ffedb8', 1.7)
    for i, c in enumerate('১৯৭১'):
        letters(c, 782 + 29 * i, 1352 - i * 5.1, 21 if i in (0, 3) else 26, 41, -0.08,
                '009053' if i in (0, 3) else 'f52621', 2, '052823', 4)
    letters('১৯৭১', 829, 1689, 101, 49, 0.04, LIT, 2.4, '041e20', 6)


def step(top, depth):
    far, left, middle, right, back = top
    def low(p): return p[0], p[1] + depth
    poly(top, gradient(200, 1645, 914, 1773, 'c69b64', 'fff1c0', 'c09767', '42665a'), KEY, 2)
    vertical = [left, middle, low(middle), low(left)]
    poly(vertical, '9b774d', KEY, 2)
    hatching(vertical, KEY, 4, 1.1, 0.68)
    poly([middle, right, low(right), low(middle)], '184337', KEY, 2)
    line([left, middle, right], LIT, 3)
    line([low(left), low(middle), low(right)], '092a25', 6)


def stairs():
    step([(396, 1701), (153, 1716), (663, 1793), (1047, 1764), (930, 1728)], 19)
    poly([(291, 1724), (627, 1778), (910, 1780), (990, 1763), (867, 1740)], KEY, alpha=0.65)
    step([(467, 1688), (258, 1696), (692, 1742), (912, 1729), (762, 1718)], 18)
    poly([(466, 1688), (260, 1696), (513, 1704), (690, 1739), (906, 1729)], KEY, alpha=0.36)
    for i in range(5):
        line([(282 + i * 82, 1735 + i * 12.4), (298 + i * 82, 1737 + i * 12.4)], LIT, 1.4)


def paint():
    with group(61, 10, sx=0.735):
        tower()
        walls()
        spires()
        stairs()
