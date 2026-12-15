"""Draw the foreground bank, curling foliage and red water lilies."""
from math import sin, cos, tau
from random import Random
import ink
from ink import path, poly, group, gradient, circ, line, box, mix

DARK = '032d29'
GOLD = 'efb645'
MOSS = '598440'


def lance(x, y, angle, length, width, c, vein):
    with group(x, y, angle, width / 40, length / 150):
        path('M0 0 Q-46 -36 -1 -150 Q-2 -113 11 -68 Q25 -25 0 0', c)
        path('M0 0 Q-46 -36 -1 -150 Q-21 -42 0 0', DARK, alpha=0.37)
        if vein:
            path('M1 -6 Q-13 -60 -3 -118 Q-8 -41 1 -6', vein)
            for j in range(10):
                t = j * 7
                x1 = -2 - 5 * sin(j * 0.203)
                path(f'M{x1} {-13 - t} l{12 - j * 0.1} {-11 - j} l{-12 + j * 0.1} {8 + j}', vein, alpha=0.48)


def frond(x, y, angle, size, colour, underside=DARK, flip=1):
    """Paired leaflets carried along a quadratic stem."""
    with group(x, y, angle, size * flip, size):
        path('M-2 0 Q27 -170 137 -203 Q27 -164 2 0Z', colour)
        for j in range(19):
            t = 0.14 + j * 0.044
            x = 54 * t + 83 * t * t
            y = -337 * t + 134 * t * t
            a = t * 57
            w = 1.05 - t * t * 0.72
            for d in (-1, 1):
                with group(x, y, a + d * (63 - 23 * t), w * d, w * 1.18):
                    path('M0 0 C-17 -16 -7 -36 10 -51 C-2 -28 19 -19 0 0Z', colour)
                    path('M0 0 C-17 -16 -7 -36 10 -51 Q-4 -33 0 0Z', underside, alpha=0.61)
                    path('M0 0 Q-4 -22 2 -32 Q-2 -22 0 0Z', 'fddd85', alpha=0.54)


def lotus_petal(x, y, angle, length, width, base, tip):
    with group(x, y, angle, width / 30, length / 80):
        path('M0 0 Q-30 -13 -1 -80 C3 -62 33 -19 0 0Z',
             gradient(0, -75, 0, -2, tip, base), DARK, 0.94)
        path('M0 -1 Q-30 -13 -1 -80 Q-16 -26 0 -1Z', 'ffbe55', alpha=0.67)
        path('M-1 -7 Q-4 -26 -1 -60 Q0 -25 -1 -7Z', 'ffad53', alpha=0.78)
        path('M3 -11 Q8 -27 2 -49 Q12 -28 3 -11Z', '8f111a', alpha=0.54)


def lily(x, y, rotation, scale):
    with group(x, y, rotation, scale):
        path('M0 -3 Q-3 70 -25 136', None, '95a24b', 5)
        for i in range(-3, 4):
            lotus_petal(i * 2, 0, i * 19, 100 - abs(i) * 4, 36, 'a0091b', 'ed2820')
        for i in range(-6, 7):
            a = i * 9
            with group(i, 0, a):
                line([(0, 0), (0, -48)], 'ffb337', 3)
                circ(0, -48, 2.1, 'ffe686')
        for i in (-1, 1):
            lotus_petal(i * 2, 3, i * 79, 94, 34, 'ba0e16', 'ff632e')
            lotus_petal(0, 3, i * 54, 75, 31, 'd2111c', 'ff4928')
            lotus_petal(0, 5, i * 32, 57, 32, 'a10c1d', 'ff4020')
        lotus_petal(0, 8, -6, 43, 30, 'ab1022', 'f42219')
        path('M-72 -1 Q-57 16 -3 12 L53 3 Q12 2 -14 8Z', '31724d')


def bank():
    r = Random(26)
    path('M0 1099 Q331 1190 386 1242 L916 1231 Q1061 1116 1200 1108 V1400 H0Z',
         gradient(0, 1122, 0, 1347, '07534a', '042522', '052c26'))
    for side in (-1, 1):
        with group(0 if side == 1 else 1200, 0, sx=side, sy=1):
            # Reeds and grasses on the near shore.
            for n in range(220):
                x = r.uniform(-12, 295)
                y = 1184 + x * 0.46
                h = r.uniform(59, 121)
                w = r.uniform(-60, 65)
                poly([(x, y), (x + w * 0.37, y - h * 0.68), (x + w, y - h), (x + w * 0.37 + 4, y - h * 0.68), (x + 7, y)],
                     r.choice([MOSS, '074335', '126951', '245635', '0c6050', DARK]))
            for i in range(7):
                frond(r.randint(-75, 85), r.randint(1284, 1365),
                      r.uniform(-22, 21), r.uniform(0.4, 0.84), '155c43', flip=1)
    # Alternating sunlit bands of grass and long evening shadows.
    path('M52 1279 L419 1233 L987 1303 L780 1370 L209 1369Z', '8f853d')
    path('M117 1297 L356 1285 L900 1323 L602 1378Z', 'd19445')
    path('M83 1292 L210 1297 L572 1353 L939 1318 L1013 1371 L472 1394Z', '1e4a30')


FLOWERS = [(164, 1273, 16, 0.82), (47, 1320, -12, 0.59),
           (980, 1310, -14, 0.80), (1122, 1282, 17, 0.93)]


def flower(index):
    x, y, rotation, size = FLOWERS[index]
    side = 1 if index < 2 else -1
    with group(x, y, sx=side, sy=1):
        lily(0, 0, rotation * side, size)


def edges(layer="all"):
    """The film sandwiches moving flowers between two layers of leaves."""
    if layer == "all":
        edges("far")
        for i in range(len(FLOWERS)):
            flower(i)
        edges("near")
        return

    r = Random(1952)
    if layer == "far":
        box(0, 1364, 1200, 240, DARK)
        path('M0 1165 Q158 1225 227 1313 C379 1349 440 1352 592 1358 '
         'Q813 1346 953 1291 Q1074 1153 1200 1151 V1390 H0Z', DARK)
    for side in [1, -1]:
        with group(0 if side == 1 else 1200, 0, sx=side, sy=1):
            if layer == "near":
                ink.ctx.push_group()
            for j in range(118):
                x = r.random() * 620
                y = 1374 - 132 * ((620 - x) / 620)**2
                w = max(28, 100 - x * 0.32)
                lance(x, y, r.uniform(-65, 72), r.uniform(12, w), r.uniform(7, 20),
                      r.choice([DARK, '005344', '1d684d', '41663c', '627d3f']), None)
            frond(170, 1374, -54, 0.78, '36774a')
            frond(51, 1362, 1, 0.84, '4d8043')
            frond(232, 1390, 32, 0.59, '678441')
            for i in range(20):
                x = r.uniform(0, 209)
                size = r.uniform(115, 253)
                lance(x, 1364, r.uniform(-60, 66), size, r.uniform(27, 62),
                      r.choice(['206640', '196245', '084b36', '036349']), 'adac52')
            if layer == "near":
                ink.ctx.pop_group()
            else:
                ink.ctx.push_group()
            for j in range(19):
                x = r.uniform(0, 224)
                lance(x, 1393, r.uniform(-70, 75), r.uniform(40, 120), r.uniform(14, 43),
                      r.choice(['084838', '005042', DARK, '063d31']), '779545')
            frond(13, 1434, 33, 0.79, DARK, '0b5441')
            frond(234, 1411, 22, 0.52, '105138', DARK)
            if layer == "far":
                ink.ctx.pop_group()
    if layer == "near":
        box(0, 1358, 1200, 85, gradient(0, 1358, 0, 1391, '032d2900', DARK))


def wreath():
    """A circle of flowers set against the bricks."""
    r = Random(1971)
    with group(512, 1205, -3, 1, 0.97):
        for i in range(25):
            with group(0, 0, i * 360 / 25):
                lance(0, -40, r.uniform(-28, 25), r.uniform(25, 34), 12, '073c2b', '928940')
        circ(5, 6, 49, None, '331f14', 34, 0.58)
        circ(0, 0, 47, None, '042f23', 34)
        for j in range(88):
            with group(0, 0, j * 360 / 88):
                lance(0, -50, r.uniform(12, 47), r.uniform(12, 21), 9,
                      r.choice(['117245', '086942', '236837']), '78913a')
        for k, (rad, n, c) in enumerate([(57, 55, 'ffcc56'), (52, 53, 'fff2c1'), (47, 50, 'ee1d1a'),
                                      (42, 48, 'ff2f20'), (36, 43, 'f9e6b1')]):
            for j in range(n):
                a = (j + r.uniform(-0.2, 0.2)) * tau / n
                d = rad + r.uniform(-1, 1)
                x, y = d * cos(a), d * sin(a)
                size = r.uniform(2.8, 4)
                colour = mix(c, '890916', r.uniform(0, 0.26))
                circ(x, y + 0.8, size + 1.3, '331b13', alpha=0.69)
                for i in range(6):
                    t = i * tau / 6
                    circ(x + size * 0.56 * sin(t), y + size * 0.56 * cos(t), size * 0.62, colour)
                circ(x -0.88, y - 1, size * 0.48, 'ffdd70', alpha=0.7)
                circ(x, y, size * 0.39, 'ac5017')
        # Deep green leaves and a centre of red blossoms.
        circ(0, 0, 33, '053929')
        for i in range(37):
            with group(0, 0, i * 360 / 37):
                lance(0, -12, 12, 21, 9, '117046', 'c4cc64')
        for j in range(119):
            t = j * 2.39996
            d = 20 * (j / 119)** 0.5
            x, y = d * cos(t), d * sin(t)
            circ(x, y, 2.67, '8b1910')
            circ(x -0.45, y -0.45, 2.09, r.choice(['f62917', 'f4491e', 'e2111c']))
        for i in (-1, 1):
            with group(0, 0, sx=i, sy=1):
                for j in range(6):
                    lance(0, 54, 54 + j * 14, 41 + j * 2, 10, '096046', '87a832')
        for i in (-1, 1, 0):
            with group(i * 13, 58 + abs(i) * 2, i * 49):
                for angle in range(-64, 70, 32):
                    lotus_petal(0, 4, angle, 20, 8, 'e3ac41', 'fffdcc')
                circ(0, 0, 3, GOLD)
    for i in range(95):
        x, y = r.uniform(318, 710), r.uniform(0, 1)
        a = 1259 + (x - 300) * 0.095 + y * 5 if x < 560 else 1283 - (x - 560) * 0.07 + y * 4
        b = 1291 + (x - 340) * 0.14 + y * 4 if x < 540 else 1318 - (x - 540) * 0.074 + y * 4
        with group(x, a if i % 2 == 0 else b,
                   r.uniform(-15, 10), r.uniform(0.3, 1.05)):
            path('M-4 0 Q-1 -4 6 1 Q4 3 -4 0Z', r.choice(['fa2318', 'ffe284', 'ae1e12', 'ff8b1a']))
