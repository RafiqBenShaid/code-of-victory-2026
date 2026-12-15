"""Three illustrated vignettes for the story drawer and the repository.

The drawings use the same cloth, ridgelines, bridge and lettering as the
poster. They are original souvenir illustrations inspired by postage stamps.
"""
import argparse
from pathlib import Path
import sys

import cairo
import numpy as np
from PIL import Image

import dawn
import ink
import lake
import weave
from ink import box, circ, clipped, gradient, group, line, path, poly
from typecase import label
from wind import Cloth

PAPER, PINE, RED, GOLD = 'fff0c8', '003931', 'd52b20', 'f8b846'


def raised():
    box(0, 0, 400, 400, gradient(0, 32, 0, 363, 'ffeabc', 'f2b359'))
    with group(200, 238):
        for j in range(41):
            with group(angle=j * 360 / 41):
                poly([(-3, -93), (-7, -285), (6, -285), (3, -93)], 'fff3d2', alpha=.49)
    circ(200, 238, 158, None, RED, 1.4)
    circ(200, 238, 151, gradient(0, 88, 0, 381, 'd31e21', 'f5471f', 'ff9b2c'))
    with clipped((200, 238, 151)):
        for j in range(31):
            box(28, 228 + 5*j, 350, 0.3 + j/13, PAPER, 0.65)
    with group(-163, -204, sx=.583, sy=.598):
        Cloth(0.02).paint()
    for x, y, w, tilt, pose in [(282, 99, 39, -8, 0), (324, 80, 22, -7, 2),
                                (300, 71, 17, 5, 2), (87, 100, 21, -4, 1)]:
        dawn.bird(x, y, w, tilt, pose, PINE)
    lake.ridge(71, [(28,299),(83,307),(182,352),(272,334),(364,303)],
               'b85223','ba3524',6,.7,False)
    lake.ridge(26, [(28,321),(103,336),(192,366),(300,320),(368,298)],
               PINE,PINE,5,1,False)
    label('১৯৭১', 200, 58, 72, 25, PINE, 0.75)


def harbour():
    box(0, 0, 400, 400, gradient(0, 32, 0, 180, 'fff4d1', 'ffd578'))
    circ(245, 126, 64, gradient(0, 65, 0, 192, 'd51e23', 'ff6926'))
    for j in range(14):
        box(178, 120 + 4*j, 136, 0.4+j*0.18, 'ffdb83')
    for x, y, span, tilt, pose in [(120,75,48,0,0),(79,89,28,4,2),(106,102,16,4,1),
                                   (265,109,35,-5,2),(212,125,19,-10,0)]:
        dawn.bird(x,y,span,tilt,pose,PAPER if x>160 else PINE)
    # Reframe the lake and the bridge at a lower viewpoint.
    lake.ridge(12,[(21,87),(184,162),(296,111),(367,95)],
               'ed9f48','f8c773',9,.8,False)
    lake.ridge(18,[(21,103),(140,146),(205,183),(279,155),(370,115)],
               'a9874b','e29c40',7,.8,False)
    lake.ridge(9,[(24,189),(153,150),(225,191),(310,161),(370,149)],
               '3b8e6c','a8b767',9,1.1,False)
    lake.ridge(29,[(21,182),(93,222),(165,205),(270,240),(369,163)],
               '0c6457','35846c',8,1.2,False)
    with group(34, 277, sx=1.56, sy=1.38):
        with group(0, -963):
            lake.water()
            lake.sampan(94, 1007, 0.6)
            lake.sampan(172, 988, 0.25, True)
    path('M30 241L57 267L83 276L20 280Z', PINE)


def years():
    box(0, 0, 400, 400, gradient(0, 36, 0, 360, 'ffecc3', 'ffc567'))
    with group(200, 247):
        for j, year in enumerate(dawn.YEARS):
            with group(angle=dawn.ray_angle(j)):
                poly([(-2,-125), (-6,-300), (6,-300), (2,-125)], 'fff7db', alpha=.87)
                for k, bit in enumerate(f'{year:011b}'):
                    y = -139 - 3.7 * k
                    if bit == '1':
                        box(-1.64, y, 3.28, 1.7, 'ba5b2d', .87)
                    else:
                        circ(0, y+0.75, .81, 'ba5b2d', alpha=.82)
    circ(200,247,134,None,RED,1.3)
    circ(200,247,129,gradient(0,120,0,375,'c91b20','ee3623','fb8c2d'))
    label('৫৫', 200, 211, 133, 96, PAPER, 1.7)
    # The marks under the number are the 11 bits of the last anniversary.
    for j, b in enumerate(f'{2026:011b}'):
        x = 110 + j * 18
        if b == '1':
            box(x-5, 278, 10, 3.8, PAPER)
        else:
            circ(x, 280, 2.1, PAPER)
    label('11111101010',200,300,187,12,PAPER,face='Lato-Heavy',tracking=500)
    for x, y, w, a, k in [(296,106,52,-6,0),(324,80,27,5,1),(71,135,24,-5,0),
                          (99,97,46,-12,2),(125,112,19,2,1)]:
        dawn.bird(x, y, w, a, k, PINE)
    lake.ridge(96, [(24,265),(92,302),(176,363),(331,292),(365,255)],
               'ad6633','ba6225',6,0.55,False)
    lake.ridge(66, [(28,301),(119,330),(175,358),(282,316),(369,309)],
               '138158','136846',5,1,False)
    lake.ridge(11, [(22,326),(126,341),(241,366),(310,339),(379,310)],
               PINE,PINE,5,1.3,False)


def stamp(paint, caption, size, colour):
    # Tiny semi-circular cuts on all four edges of the paper.
    box(20, 16, 360, 448, PAPER)
    for x in range(30, 380, 20):
        for y in (16, 464):
            circ(x, y, 4.85, '072e29')
    for y in range(30, 455, 20):
        for x in (20,380):
            circ(x,y,4.85,'072e29')
    with clipped('M36 32 H364 V360 H36Z'):
        paint()
    box(36, 358, 328, 90, colour)
    box(36, 358, 328, 1.35, GOLD)
    label(caption, 200, 390, size, 34, PAPER, .86)
    for x in (57,343):
        weave.blossom(x, 389, .62)
    label('BANGLADESH    •    16 DECEMBER 2026',200,429,262,9.2,
          'ffda8e',face='Lato-Heavy',tracking=211)
    path('M36 32 H364 V448 H36Z', None, PINE, 1.45)


def render(target):
    scale = 2
    w,h = 1200 * scale, 480 * scale
    surface = cairo.ImageSurface(cairo.FORMAT_RGB24,w,h)
    ink.begin(surface, scale)
    box(0,0,1200,480,'072e29')
    for i, item in enumerate(((raised, 'একাত্তরের পতাকা', 216, PINE),
                              (harbour, 'কাপ্তাই হ্রদ', 150, '842821'),
                              (years, 'বিজয়ের পঞ্চান্ন বছর', 233, PINE))):
        with group(400*i,0):
            stamp(*item)
    surface.flush()
    image = Image.frombytes('RGB',(w,h),surface.get_data(),'raw',
                            'BGRX' if sys.byteorder == 'little' else 'XRGB')
    # Fine, fixed grain keeps the small captions sharp.
    rng = np.random.default_rng(1971)
    grain = rng.normal(0, 6, (h,w,1)).astype('int16')
    image = Image.fromarray(np.clip(np.asarray(image) + grain,0,255).astype('uint8'))
    image.save(target,quality=95,subsampling=0,optimize=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=Path(__file__).parent/'output')
    directory = parser.parse_args().out
    directory.mkdir(parents=True,exist_ok=True)
    render(directory / 'keepsakes.jpg')
