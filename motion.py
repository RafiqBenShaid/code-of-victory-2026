"""A seamless 12-second cycle. All motion uses one shared angular clock."""
from math import sin, cos, tau, radians, exp
from random import Random

import cairo
import numpy as np
from PIL import Image

import campus
import dawn
import garland
import ink
import lake
import title
import tribute
import weave
from ink import box, line, path, circ, poly, group, gradient, clipped
from wind import Cloth


def glint(x, y, radius, opacity):
    with group(x, y, sx=radius):
        poly([(0, -1), (0.18, -0.18), (1.3, 0), (0.18, 0.18), (0, 1),
              (-0.18, 0.18), (-1.3, 0), (-0.18, -0.18)], 'fffed6', alpha=opacity)


def illuminate(t):
    """Light travels in chronological order through all 55 rays."""
    # Begin the sweep as the golden map gives way to the modern flag.
    sweep = (t / tau * 12 - 2.75) * (54 / 7.75)
    with group(600, 824):
        for i in range(55):
            intensity = exp(-0.21 * (i - sweep) ** 2)
            if intensity < 0.002:
                continue
            with group(angle=dawn.ray_angle(i)):
                end = min(675, 415 / cos(radians(dawn.ray_angle(i))))
                shaft = gradient(0, -359, 0, -end,
                                 'ffe590' + f'{round(250 * intensity):02x}', 'fffabc00')
                poly([(-3.1, -359), (-11, -end), (11, -end), (3.1, -359)], shaft)
                line([(0, -359), (0, -395)], 'ffef97', 2.7, intensity * 0.66)
        if -1.8 < sweep < 55.8:
            with group(angle=dawn.ray_angle(sweep)):
                a = min(1, (sweep + 1.8) / 2, (55.8 - sweep) / 2)
                g = cairo.RadialGradient(0, -359, 0, 0, -359, 37)
                g.add_color_stop_rgba(0, 1, 1, 0.92, a)
                g.add_color_stop_rgba(0.4, 1, 0.72, 0.24, 0.57 * a)
                g.add_color_stop_rgba(1, 1, 0.72, 0.24, 0)
                circ(0, -359, 37, g)
                glint(0, -359, 15 + 3 * sin(t * 12), a)


def accents(t):
    """Every pluck in the sixteen-beat ground lights another woven flower."""
    beat = (t / tau) * len(weave.CENTRES)
    for i, x in enumerate(weave.CENTRES):
        age = (beat - i + 0.12) % len(weave.CENTRES)
        if age > 1.65:
            continue
        level = min(1.0, age / 0.17) * exp(-2.4 * max(0, age - 0.17))
        y = weave.ROW
        aura = cairo.RadialGradient(x, y, 2, x, y, 27)
        aura.add_color_stop_rgba(0, 1, 0.92, 0.51, level * 0.89)
        aura.add_color_stop_rgba(1, 1, 0.64, 0.16, 0)
        circ(x, y, 27, aura)
        glint(x, y, 5 + 9 * level, level)


def swallow(x, y, span, roll, beat, colour):
    """Two articulated wings. Wrist rotation follows the shoulder."""
    with group(x, y, roll, span / 100):
        for side in (-1, 1):
            with group(sx=side, sy=1):
                wrist = -12 - 14 * sin(beat + 0.12 * side)
                tip = wrist - 8 - 22 * sin(beat - 0.71 + 0.19 * side)
                reach = 51 - 8 * sin(beat) ** 2
                c = ink.ctx
                c.move_to(-1, 0)
                c.curve_to(6, wrist * 0.7, 13, wrist - 2, 22, wrist - 2)
                c.curve_to(30, wrist - 3, reach - 8, tip + 1, reach, tip)
                c.line_to(reach - 9, tip + (wrist - tip) * 0.4 + 3)
                c.line_to(reach - 6, tip + (wrist - tip) * 0.3 + 4)
                c.curve_to(reach - 20, tip + (wrist - tip) * 0.85 + 6, 26, wrist + 7, 19, wrist + 6)
                c.curve_to(13, wrist + 5, 5, 7, -1, 6)
                c.close_path()
                ink.finish(colour)
        poly([(-7, -1), (6, -1), (12, 1), (6, 3), (0, 9), (-10, 12), (-6, 6)], colour)
        circ(4, 0, 3.6, colour)


def birds(t):
    r = Random(16)
    for flock in range(6):
        height = r.uniform(-45, 15)
        for j in range(4):
            start = flock / 6 - j * 0.033 + r.uniform(-0.008, 0.008)
            x = ((start + t / tau) % 1) * 1360 - 80
            arc = 118 * exp(-((x - 600) / 278) ** 2)
            y = (580 + arc + height + j * 23 + 13 * sin(3 * t + flock + 0.3 * j)
                 - 67 * exp(-((x - 1080) / 162) ** 2))
            span = r.uniform(0.81, 1.15) * [63, 33, 43, 22][j] * (0.82 if flock % 2 else 1)
            phase = 0.9 * flock + 2.17 * j
            beat = (13 + 2 * j) * t + phase + 1.6 * sin(t * 4 + phase)
            roll = -6 + 13 * sin(phase + 2 * t)
            if -45 < x < 1245:
                swallow(x, y + 1.6 * sin(beat - 1), span, roll, beat, dawn.DEEP)
                distance = (x - 600) ** 2 + (y - 824) ** 2
                if distance < 396 ** 2:
                    with clipped((600, 824, 355)):
                        swallow(x, y + 1.6 * sin(beat - 1), span, roll, beat, dawn.CREAM)


def river(t):
    r = Random(26)
    # Stagger specular highlights between the ripples.
    for j in range(138):
        x = r.uniform(-20, 240) + (960 if j % 2 else 0)
        y = r.uniform(971, 1102)
        offset = r.random() * tau
        x += 11 * sin(2 * t + offset)
        strength = (0.5 + 0.5 * cos((4 + j % 4) * t + offset)) ** 3
        length = strength * r.uniform(10, 47)
        if strength > 0.015:
            line([(x, y), (x + length, y)], 'fff8b5', 1.4, strength * 0.84)
            if j % 9 == 0:
                glint(x, y, 1 + 4 * strength, strength)

    # The moored boats rock at different frequencies at the waterline.
    for i, (x, y, s) in enumerate(lake.BOATS):
        roll = 1.4 * sin(5 * t + i) + 0.6 * sin(7 * t)
        with group(x + (10 - i) * sin(t + 1.9 * i), y + s * 2.4 * cos(5 * t + i), roll):
            with group(-x, -y):
                lake.sampan(x, y, s, i == 0)


def petals(t):
    """Red and gold petals turn as a breeze carries them down to the steps."""
    r = Random(1971)
    for i in range(22):
        p = (r.random() + t / tau) % 1
        x = r.uniform(-235, 1100) + 399 * p + 50 * cos(t * 3 + i)
        y = 616 + 732 * p + 16 * sin(i + 4 * t)
        size = r.uniform(0.38, 1.06)
        fold = 0.63 + 0.35 * sin(8 * t + i * 1.77)
        a = min(1, p * 6, (1 - p) * 13)
        a *= min(1, max(0, (abs(x - 612) - 238) / 40, (y - 830) / 40))
        # Keep the faces clear as petals pass the foreground.
        near_profile = min(x, 1200 - x) < 180
        if near_profile:
            a *= min(1, max(0, (abs(y - 1078) - 64) / 22))
        if a < 0.003:
            continue
        with group(x, y, i * 54 + 41 * sin(t * 3 + i) + 720 * p, size, size * fold):
            path('M-10 2 Q-2 -10 9 -3 Q7 6 -10 2', 'fbaf2a' if i % 4 == 0 else 'e62818',
                 '912419', 0.55, a)
            path('M-10 2 Q-1 -1 9 -3 Q8 5 -10 2', 'ffb23c', alpha=a * 0.64)


def paper():
    box(0, 0, 1200, 1600, gradient(0, 0, 0, 980, 'f5e5bf', 'fff4d6', 'ffdb91'))
    title.headings()
    dawn.sun()


def landscape():
    lake.hills()
    lake.water()


def memorial():
    garland.bank()
    campus.paint()
    garland.wreath()
    garland.edges("far")
    tribute.paint()


def front():
    garland.edges("near")
    title.signature()


class Film:
    """Cache only the stationary paper, landscape and architecture."""
    def __init__(self, width=1080):
        self.w, self.h = width, width * 4 // 3
        self.scale = width / 1200
        self.sky = self.render(paper)
        self.lake = self.render(landscape)
        self.campus = self.render(memorial)
        self.frame = self.render(front)
        self.lilies = [self.render(lambda: garland.flower(i)) for i in range(4)]
        self.texture = self.grain()
        self.canvas = cairo.ImageSurface(cairo.FORMAT_RGB24, self.w, self.h)

    def render(self, paint):
        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.w, self.h)
        ink.begin(surface, self.scale)
        paint()
        return surface

    def grain(self):
        """Fixed grain in paper coordinates to avoid flicker."""
        rng = np.random.default_rng(19711216)
        a = rng.standard_normal((self.h, self.w), dtype='f') * 0.65
        for size, weight in ((3, 0.34), (35, 0.24)):
            field = rng.standard_normal((self.h // size, self.w // size), dtype='f')
            a += np.asarray(Image.fromarray(field).resize((self.w, self.h))) * weight
        alpha = np.minimum(105, np.abs(a * 13)).astype('uint32')
        pixels = alpha << 24
        for channel, value in enumerate([201, 231, 252]):
            pixels |= np.where(a > 0, alpha * value // 255, 0) << (channel * 8)
        return cairo.ImageSurface.create_for_data(pixels, cairo.FORMAT_ARGB32, self.w, self.h)

    def layer(self, surface):
        with group(sx=1 / self.scale):
            ink.ctx.set_source_surface(surface)
            ink.ctx.paint()

    def at(self, fraction):
        t = fraction * tau
        ink.begin(self.canvas, self.scale)
        self.layer(self.sky)
        illuminate(t)
        birds(t)
        self.layer(self.lake)
        river(t)
        Cloth(t).paint()
        self.layer(self.campus)
        tribute.ribbons(t)
        for i, (x, y, _, size) in enumerate(garland.FLOWERS):
            hinge = y + size * 96
            with group(x, hinge, 2.9 * sin(3 * t + i * 0.9) + 1.3 * sin(5 * t + i)):
                with group(-x, -hinge):
                    self.layer(self.lilies[i])
        self.layer(self.frame)
        accents(t)
        petals(t)
        self.layer(self.texture)
        self.canvas.flush()
        return self.canvas
