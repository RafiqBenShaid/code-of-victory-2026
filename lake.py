"""A lake between folded, forested hills. Each ridge has its own seeded skyline."""
from random import Random
from ink import circ, poly, path, box, group, clipped, gradient, line


def ridge(seed, heights, top, bottom, noise, trees, hatch):
    r = Random(seed)
    # Midpoint displacement adds finer and finer layers of roughness.
    def split(p, q, d):
        x, y = p
        u, v = q
        if u - x < 2.4:
            return [p]
        m = ((x + u) * 0.5, (y + v) * 0.5 + r.uniform(-d, d))
        return split(p, m, d * 0.58) + split(m, q, d * 0.58)

    edge = []
    for a, b in zip(heights, heights[1:]):
        edge += split(a, b, noise)
    base = 986
    zone = edge + [(heights[-1][0], base), (heights[0][0], base)]
    poly(zone, gradient(0, min(y for x, y in edge), 0, 976, top, bottom))
    for x, y in edge:
        radius = r.uniform(0.14, trees)
        circ(x, y, radius, top, alpha=0.64)
        if radius > 2:
            circ(x + radius, y - radius, 0.61 * radius, top)
    if hatch:
        with clipped(zone):
            for x, y in edge[::2]:
                length = r.uniform(8, 85)
                sign = -1 if x < 540 else 1
                if r.random() < 0.7:
                    poly([(x, y), (x + sign * length, y + length * 0.8), (x + 2, y)], 'ffdda4', alpha=0.18)
            for i in range(120):
                x = r.uniform(0, 1200)
                y = r.uniform(780, 960)
                box(x, y, r.uniform(4, 72), 0.86, 'ffefaa', 0.18)


def hills():
    # The gaps let the red sun and its reflection show through.
    ridge(71, [(0, 654), (146, 734), (288, 755), (505, 868), (705, 887), (877, 803), (957, 758), (1100, 743), (1200, 665)],
          'e99e5b', 'ffe29a', 14, 0.6, False)
    ridge(72, [(0, 734), (117, 752), (152, 778), (231, 745), (374, 826), (577, 890), (716, 847),
              (856, 834), (1018, 775), (1166, 733), (1200, 753)],
          'b88e57', 'fecc82', 10, 1, True)
    ridge(80, [(0, 752), (147, 828), (265, 789), (400, 851), (587, 910), (742, 887), (951, 861), (1098, 794), (1200, 784)],
          '648673', 'f4d184', 13, 1.5, True)
    ridge(81, [(0, 777), (157, 843), (336, 884), (564, 927), (696, 912), (896, 883), (994, 835), (1119, 819), (1200, 787)],
          '22766b', '92b27f', 17, 3.2, True)
    ridge(82, [(0, 853), (96, 841), (209, 896), (305, 903), (393, 897), (550, 937), (769, 926),
              (930, 875), (1057, 903), (1158, 897), (1200, 850)],
          '0a5850', '6c9270', 10, 4.6, True)
    ridge(83, [(0, 863), (101, 895), (181, 947), (534, 954), (716, 952), (942, 914),
              (1049, 948), (1090, 937), (1200, 902)], '084138', '348877', 7, 5, True)


def water():
    r = Random(16)
    box(0, 963, 1200, 300, gradient(0, 962, 0, 1176, 'fbe69f', '7eb99c', '267e75', '0a4e4b'))
    for x, length in [(0, 235), (835, 249), (1083, 155), (284, 404)]:
        poly([(x, 961), (x, 966), (x + length * 0.45, 972), (x + length, 967), (x + length, 962)], '0f574a')
        for i in range(76):
            y = 967 + r.random()**2 * 65
            box(x + r.uniform(-10, length), y, r.uniform(6, 48), r.uniform(0.3, 2.1), '0b635b', 0.33)
    for i in range(1580):
        x = r.uniform(-80, 1200)
        y = 965 + r.uniform(0, 224)
        w = r.uniform(4, 68)
        h = (y - 950) / 95 + 0.48
        colour = r.choice(['005b56', 'fff4c9', 'ffecab', '00473d', 'fff1bd'])
        poly([(x, y), (x + w * 0.4, y - h / 2), (x + w, y), (x + w * 0.73, y + h * 0.45)], colour, alpha=r.uniform(0.26, 0.82))
    crossing()


def crossing():
    """A distant impression of Rangamati's suspension footbridge."""
    # Project two parallel cable lines, with the far tower slightly higher.
    steel = '733e2b'
    sun = 'f0c577'
    vermilion = 'b95332'
    shadow = '0a3f37'

    def deck(t):
        return 935 - 7 * t + 13 * t * (1 - t)

    def cable(t):
        return 875 + 12 * t + 151 * t * (1 - t)

    def hangers(offset, dy):
        for i in range(1, 22):
            u = i / 22
            x = 23 + 152 * u + offset * (1 - 0.3 * u)
            line([(x, cable(u) + dy), (x, deck(u) + dy)], sun, 0.93, 0.91)
        top = [(23 + 152*i/44 + offset*(1-0.3*i/44), cable(i/44)+dy) for i in range(45)]
        line([(-13, 933), *top, (216, 928)], shadow, 2.6)
        line([(-13, 932), *top, (216, 927)], sun, 1.35)

    # Distant bank and narrow gap of water visible beneath the walkway.
    path('M15 941 Q114 952 190 942 L161 963 L130 966 L108 973 L60 969 L0 947Z',
         gradient(0, 943, 0, 968, '247462', 'aabe83', 'fbe69f'))
    r = Random(1952)
    for _ in range(64):
        x, y = r.uniform(30, 160), r.uniform(949, 972)
        box(x, y, r.uniform(3, 24), 0.8, r.choice([sun, shadow]), 0.44)
    hangers(6, -4)
    # The two portal towers frame the curved span.
    for x, y, h, w in [(23, 875, 81, 9), (175, 887, 57, 6.5)]:
        for u in (x+w, x):
            box(u-3, y-3, 5.3, h, steel)
            box(u-2, y-3, 2.9, h, vermilion)
            box(u-3, y-3, 1, h, sun)
            box(u-3.3, y-4, 6.1, 1.8, sun)
        for z in (0, 8, h*0.67):
            box(x-2, y+z, w+4.5, 3.2, steel)
            box(x-2, y+z, w+3, 1.6, vermilion)
            box(x-2, y+z, w+3, 0.85, sun)
        box(x-5, y+h-4, w+10, 6, shadow)

    # Tiny walkers for scale, lit from the centre of the illustration.
    for u in (0.20, 0.24, 0.58, 0.72):
        x, y = 23 + 152*u, deck(u) - 3
        circ(x, y-9, 1.45, shadow)
        line([(x, y-6.4), (x, y-2.8)], vermilion if u == 0.58 else shadow, 3.2)
        line([(x-1.8, y), (x, y-4), (x+1.5, y)], shadow, 1.25)

    def span(k):
        return [(-12, 939+k), *((23 + 152*i/42, deck(i/42) + k) for i in range(43)), (212, 924+k)]

    line(span(1.8), shadow, 5.7)
    line(span(0), vermilion, 3.8)
    line(span(-2), sun, 1.3)
    line(span(-6.9), shadow, 2.2)
    line(span(-7.6), sun, 0.95)
    hangers(0, 0)

    for bank in [
        [(0, 922), (15, 936), (32, 945), (48, 956), (75, 962), (0, 963)],
        [(247, 918), (211, 913), (195, 924), (175, 938), (156, 945),
         (145, 953), (117, 963), (249, 963)]
    ]:
        poly(bank, shadow)
        for (x,y),(u,v) in zip(bank[:-2],bank[1:-1]):
            for k in range(14):
                f = k / 14
                q = x + f * (u-x)
                p = y + f * (v-y)
                circ(q, p - 1, r.uniform(0.3, 4.4), '458963')
                circ(q, p + 1, r.uniform(1, 4.1), shadow)
                if r.random() < 0.41:
                    poly([(q - 2, p + 2), (q + 1, p - r.uniform(3, 8)),
                          (q+2, p+1)], '185842')
    for x, y, w in [(0, 962, 68), (18, 964, 65), (141, 962, 72), (121, 965, 58)]:
        poly([(x,y), (x+w,y-0.5), (x+w*0.4,y+1.8)], '0e5241')


def sampan(x, y, s, reverse=False):
    """Roofed wooden boat, boatman, pole and broken reflections."""
    dark = '062e2b'
    gold = 'ffd785'
    r = Random(x)
    with group(x, y, sx=-s if reverse else s, sy=s):
        for j in range(54):
            x0 = r.uniform(-60, 47)
            box(x0, 1 + r.random()**2 * 20, r.uniform(4, 29), r.uniform(0.8, 2), dark, 0.76)
        path('M-89 -32 Q-35 -2 91 -25 Q76 -8 53 -2 L-53 0 Q-76 -7 -89 -32 Z', dark)
        path('M-77 -22 Q-33 -4 75 -18 Q-22 -8 -58 -15Z', gold)
        path('M-19 -16 Q-18 -40 -7 -43 L27 -45 Q46 -46 50 -17Z', '946438', dark, 2)
        path('M-18 -15 Q-15 -44 -6 -43 Q4 -42 6 -15Z', dark)
        for i in range(5):
            path(f'M{-4 + 8 * i} -43 q11 -2 13 24', None, gold, 1.2)
        path('M10 -44 Q39 -50 43 -38 L37 -43Z', dark)
        circ(-54, -62, 4.5, dark)
        poly([(-66, -65), (-55, -71), (-44, -66)], dark)
        path('M-58 -56 Q-51 -61 -48 -54 L-41 -42 L-26 -52 L-25 -48 '
             'L-41 -36 L-52 -45 L-48 -22 L-61 -21 L-57 -40Z', dark)
        line([(-53, -54), (-36, -57), (-29, -61)], dark, 3)
        line([(-34, -72), (-11, 2)], dark, 2)


BOATS = [(1124, 1001, 0.49), (98, 994, 0.33), (37, 1008, 0.21)]


def paint():
    hills()
    water()
    for i, (x, y, scale) in enumerate(BOATS):
        sampan(x, y, scale, i == 0)
