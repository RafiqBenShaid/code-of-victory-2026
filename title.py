"""Large Bengali display lettering and small woven borders."""
import ink
import emblems
import weave
from ink import group, line, path, poly, circ, gradient
from typecase import label

PINE = '004336'
VERMILION = 'd72622'
SAFFRON = 'd69a48'
PAPER = 'fff2cb'


def i_mark(colour):
    # Swept pre-base vowel and the long, tapering downstroke.
    path('M32 112 C18 95 4 88 4 73 C9 23 57 -7 117 3 '
         'C156 8 201 34 223 70 C156 30 78 22 40 63 '
         'Q24 79 51 108 Z', colour)
    path('M31 105 L75 104 C66 175 74 247 83 299 '
         'Q48 285 28 255 C26 221 35 140 31 105Z', colour)


def ba(x, colour):
    with group(x, 0):
        path('M124 101 L166 102 C160 195 166 241 175 298 '
             'C148 286 131 270 124 242 L124 121 Z', colour)
        path('M137 121 Q74 144 11 188 L37 227 Q103 222 141 270 L145 250 '
             'Q129 209 69 185 L141 149Z', colour)


def joy(colour):
    # জ
    path('M245 135 Q240 211 268 250 C300 282 357 279 361 230 '
         'C364 204 344 180 324 164 Q302 188 291 180 '
         'C280 170 299 137 327 117 L292 110 '
         'C245 155 265 241 324 207 Q337 200 341 196 '
         'C354 229 299 246 268 200 Q261 184 258 142 Z', colour)
    path('M302 111 Q326 168 379 166 C366 193 365 244 396 284 '
         'L420 298 C399 227 401 188 422 155 L391 126 '
         'Q341 143 324 108 Z', colour)
    # য় and the red, round bindu
    path('M419 110 Q459 129 469 146 L430 185 L458 224 '
         'Q526 218 550 278 L582 297 C571 246 571 163 576 103 L534 103 '
         'L534 223 Q510 193 474 184 L514 154 Q498 123 461 104Z', colour)
    circ(478, 257, 22, VERMILION)


def dibosh(colour):
    i_mark(colour)
    path('M91 96 L137 100 Q130 138 133 172 Q151 150 181 135 L216 155 '
         'C194 200 201 253 226 307 C179 282 165 228 173 178 '
         'Q152 193 124 233 L92 205 Z', colour)
    ba(218, colour)
    path('M399 113 L447 104 Q480 131 468 166 '
         'Q499 136 530 185 L529 107 L570 106 '
         'C561 203 566 263 578 297 Q540 283 530 251 '
         'C525 205 512 191 496 209 C451 263 430 267 397 193 '
         'L407 192 C423 211 427 209 456 178 Q456 141 417 143 Z', colour)


def headline():
    with group(91, 173, -2.9, 0.865, 0.873):
        ink.ctx.transform(ink.cairo.Matrix(1, 0, -0.073, 1, 0, 0))
        green = gradient(0, 30, 0, 298, '00604a', '00372f')
        red = gradient(0, 25, 0, 300, 'f13621', 'bd131e')
        i_mark(green)
        ba(68, green)
        joy(green)
        path('M-45 80 Q-6 87 114 88 L559 88 L604 121 '
             'Q520 116 436 120 L-10 120 Z', green)
        with group(620, 0):
            dibosh(red)
            path('M-36 87 L431 87 Q556 88 615 61 Q581 121 501 120 '
                 'L-5 120 Z', red)


def diamond(x, y, sz, c):
    poly([(x - sz, y), (x, y - sz), (x + sz, y), (x, y + sz)], c)


def band(y, a, b, colour):
    length = b - a
    x = (a + b) / 2
    for side in (-1, 1):
        with group(x, y, sx=side, sy=1):
            line([(38, 0), (length / 2, 0)], colour, 1.55)
            line([(51, 4), (length / 2, 4)], colour, 0.7)
            for j in range(3):
                diamond(19 + 9 * j, 0, 6 - j, colour)
    weave.blossom(x, y, 1.02, dark=False)


def headings():
    emblems.draw()
    for x in (237, 778):
        band(87, x, x + 185, PINE)
    label('১৬ ডিসেম্বর ২০২৬', 600, 86, 282, 54, PINE, 1.5)
    headline()


def signature():
    label('সকল শহিদ ও বীর মুক্তিযোদ্ধার প্রতি বিনম্র শ্রদ্ধা', 600, 1445, 887, 53, PAPER, 1.0)
    for x in (87, 1113):
        weave.blossom(x, 1445, 0.95)
        for side in (-1, 1):
            for j in range(3):
                diamond(x + side * (18 + 9*j), 1445, 6 - j, SAFFRON)
    label('RANGAMATI SCIENCE AND TECHNOLOGY UNIVERSITY', 600, 1509, 878, 17,
          'eeca85', tracking=490, face='Lato-Heavy')
    weave.hem()
