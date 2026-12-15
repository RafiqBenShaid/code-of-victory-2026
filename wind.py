"""Flag in a rising breeze, parametrised in material coordinates.

u runs from hoist to fly, v from top to bottom. Map the hems, emblem and
illumination through this surface so the artwork follows the cloth.
"""
from math import cos, sin, exp, pi, tau
import cairo
from ink import poly, line, group, clipped
import dawn
from memory import emblem, memory


class Cloth:
    def __init__(self, t):
        self.time = t
        self.phase = 4 * t + 0.44 * sin(t) - 1.3
        self.gust = 0.9 + 0.1 * cos(2 * t)

    def surface(self, u, v):
        """Return the projected point and the local light reaching the cloth."""
        # A slow billow drives a shorter travelling ripple towards the free end.
        p = 7.1 * u - self.phase + 0.77 * v + 0.32 * sin(4 * v - self.time * 2)
        q = 14 * u - 7 * self.time - 1.7 * v + 1.8
        r = 6 * u + 10 * v - 3 * self.time
        strength = (0.18 + u * 0.82) * self.gust * (1 - exp(-11 * u))
        roll = 1.3 * sin(p) + 0.32 * sin(q) + 0.16 * cos(r)
        x = 380 + 435 * u + (35 - 18 * u) * v
        x += strength * (8 * cos(p) + 3 * sin(q) + 4 * cos(9 * v - 3 * self.time))
        y = 593 + 228 * v - (30 - 27 * v) * sin(pi * u) - 3 * u
        y += 21 * (1 - v) * u ** 2
        y += strength * (16 * roll + 3 * sin(11 * v - self.time * 4))
        # Alternating diffuse and narrow specular bands describe curved folds.
        facing = 0.63 * cos(p - 0.7) + 0.32 * cos(q - 0.6) + 0.19 * sin(r)
        specular = 0.15 * max(0, cos(p - 0.18)) ** 10
        light = 0.47 + 0.38 * facing + specular - 0.12 * v
        return (x, y), max(0, min(1, light))

    def point(self, u, v):
        return self.surface(u, v)[0]

    def shades(self):
        green, red = cairo.MeshPattern(), cairo.MeshPattern()
        gold = cairo.MeshPattern() if memory(self.time) > 0.0001 else None
        cols, rows = 44, 12
        for j in range(rows + 1):
            row = [self.surface(i / cols, j / rows) for i in range(cols + 1)]
            if j:
                for i in range(cols):
                    patch = (last[i], last[i + 1], row[i + 1], row[i])
                    # The historical emblem occupies only the middle of the sheet.
                    in_map = gold and 0.3 < i / cols < 0.61 and 0.21 < j / rows < 0.9
                    for pattern in ((green, red, gold) if in_map else (green, red)):
                        pattern.begin_patch()
                        for k, (point, light) in enumerate(patch):
                            if k == 0:
                                pattern.move_to(*point)
                            else:
                                pattern.line_to(*point)
                            if pattern is green:
                                pattern.set_corner_color_rgb(k, 0.008, 0.154 + 0.48 * light,
                                                             0.133 + 0.31 * light)
                            elif pattern is gold:
                                pattern.set_corner_color_rgb(k, 1.0, 0.69 + 0.28 * light,
                                                             0.09 + 0.26 * light)
                            else:
                                pattern.set_corner_color_rgb(k, min(1, 0.61 + 0.57 * light),
                                                             0.024 + 0.20 * light, 0.085 + 0.09 * light)
                        pattern.end_patch()
            last = row
        return green, red, gold

    def paint(self):
        with group(50, 60, sx=0.875, sy=0.91):
            dawn.pole()
        green, red, gold = self.shades()
        us = [i / 88 for i in range(89)]
        vs = [i / 32 for i in range(1, 32)]
        edge = ([self.point(u, 0) for u in us] + [self.point(1, v) for v in vs]
                + [self.point(u, 1) for u in reversed(us)] + [self.point(0, v) for v in reversed(vs)])
        poly(edge, '00523f', 'fff5d5', 5.5)
        poly(edge, green)
        # Sample a circle on the sheet before the cloth is projected.
        disc = []
        for i in range(112):
            a = tau * i / 112
            disc.append(self.point(0.45 + 0.2 * cos(a), 0.5 + sin(a) / 3))
        # Decorative screen-printed creases and sewing lines.
        with clipped(edge):
            for j in range(4):
                start = [0, 0.01, 0.66, 0.58][j]
                length = [0.36, 0.29, 0.34, 0.42][j]
                shade = ['002420', 'a2f6a3', '002924', '8bffb5'][j]
                curve = []
                for i in range(31):
                    f = i / 30
                    u = start + f * length
                    h = 0.095 * cos(6 * u - self.phase) + 0.028 * sin(3 * f)
                    v = [0.1 + 0.3 * f, 0.82 - 0.24 * f, 0.34 - 0.29 * f, 0.83 - 0.16 * f][j] + h
                    curve.append((u, v, sin(pi * f)))
                strip = [self.point(u, v) for u, v, _ in curve]
                strip += [self.point(u, v + 0.065 * w) for u, v, w in reversed(curve)]
                poly(strip, shade, alpha=0.27 if j % 2 == 0 else 0.12)
                for k in range(6):
                    line([self.point(u, v + (0.07 + 0.009 * k) * w)
                          for u, v, w in curve], shade, 0.68, 0.23 - k * 0.024)
            for v in (0.016, 0.983):
                line([self.point(u, v) for u in us], 'd1eb98', 1.05, 0.65)
            for u in (0.009, 0.019, 0.992):
                line([self.point(u, v) for v in [0, *vs, 1]], 'ffe695', 1.25, 0.65)
        poly(disc, red)
        emblem(self, gold)
        poly(edge, None, '032b28', 1.5)
