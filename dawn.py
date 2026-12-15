"""Sun, birds and a rippling flag. All coordinates are original drawing paths."""
from math import cos, radians
from random import Random
from typecase import label
from ink import path, poly, line, circ, box, group, gradient, clipped

CREAM = 'fff4ce'
DEEP = '002f2b'


YEARS = range(1972, 2027)


def ray_angle(index):
    return -73 + index * 146 / (len(YEARS) - 1)


def sun():
    r = Random(1971)
    # Fifty-five wedges of sunlight fan over the lake.
    with group(600, 824):
        for n in range(len(YEARS)):
            angle = ray_angle(n)
            with group(angle=angle):
                dy = 1 / max(0.64, cos(radians(angle)))
                end = min(800, (409 + r.uniform(-10, 6)) * dy)
                colour = gradient(0, -end, 0, -350, 'de8b4000', 'f0aa434f', 'f29643b5')
                poly([(-2, -330), (-end * 0.016, -end), (end * 0.016, -end), (2, -330)], colour)
                line([(7.5, -344), (end * 0.022, -end)], colour, 1)
        # Each dotted inlay encodes its year, read from sun to sky.
        for n, year in enumerate(YEARS):
            with group(angle=ray_angle(n)):
                for j, bit in enumerate(f'{year:011b}'):
                    y = -365 - 3.45 * j
                    if bit == '1':
                        box(-1.45, y, 2.9, 1.65, 'ba4f21', 0.76)
                    else:
                        circ(0, y + 0.7, 0.65, 'ba4f21', alpha=0.74)
        circ(0, 0, 362, None, 'd45228', 1.1)
        circ(0, 0, 355, gradient(0, -355, 0, 130, 'e52625', 'f1401e', 'ff7930'))
        # Engraved horizon and fine linear highlights.
        with clipped((0, 0, 355)):
            for i in range(106):
                y = -202 + 3.4 * i
                box(-362, y, 724, 0.15 + 2.9 * (i / 106)**2, 'ffd271', 0.64)
            for i in range(130):
                x, y = r.uniform(-355, 355), r.uniform(-305, 115)
                poly([(x, y), (x + r.uniform(24, 194), y + 0.6), (x + r.uniform(0, 20), y + 1.2)], 'ffbc4e', alpha=0.31)

    # The inscription follows the sun's circumference.
    with group(600, 824):
        sequence = '1971   •   55 YEARS OF VICTORY   •   2026'
        for i, g in enumerate(sequence):
            if g == ' ':
                continue
            with group(angle=(i - len(sequence) / 2 + 0.5) * 1.71):
                if g == '•':
                    circ(0, -331, 2.5, CREAM)
                    continue
                w = {'I':1.98, '1':4.8, 'Y':7.4, 'R':6.5, 'S':6.2, 'T':6.5}.get(g, 7.15)
                label(g, 0, -331, w * 1.19, 12.6, CREAM, face='Lato-Heavy')


def bird(x, y, w, tilt, pose, colour=DEEP, reverse=False):
    wings = [
        'M-49 -24 Q-31 -23 -19 -14 L-22 -19 Q-4 -9 0 -2 Q9 -19 24 -29 '
        'L20 -22 Q31 -30 50 -34 Q33 -27 22 -14 Q12 -4 7 3 L11 6 L3 6 '
        'Q-1 10 -6 8 L-12 11 L-9 4 Q-25 -17 -49 -24Z',
        'M-49 -6 Q-19 -10 -4 1 C-1 -6 8 -15 21 -18 L17 -14 Q29 -18 50 -15 '
        'C24 -13 16 -10 5 5 L10 7 L2 8 L-8 12 L-6 8 Q-18 -3 -49 -6 Z',
        'M-46 -32 L-22 -27 L-28 -32 Q-2 -27 5 0 Q10 -6 19 -9 '
        'Q27 -10 47 -3 Q22 -8 11 5 L14 7 L4 7 L-12 12 L-7 5 Q-17 -24 -46 -32Z'
    ]
    with group(x, y, tilt, (-1 if reverse else 1) * w / 100, w / 100):
        path(wings[pose], colour)


def flock():
    for i, (x, y, w, a, p) in enumerate([
        (68, 649, 28, 7, 0), (113, 622, 43, -12, 2), (155, 656, 17, -5, 1),
        (189, 570, 66, -13, 0), (212, 609, 29, 4, 2), (261, 540, 32, -8, 1),
        (326, 517, 22, -19, 0), (102, 706, 14, 8, 1), (189, 703, 23, 12, 1),
        (302, 665, 43, -8, 0), (318, 691, 23, -5, 1), (332, 652, 21, 10, 2),
        (893, 509, 30, -5, 1), (943, 525, 58, 6, 2), (990, 489, 39, -6, 1),
        (1034, 550, 27, 4, 0), (1081, 492, 90, -12, 0), (1124, 573, 48, 24, 2),
        (1155, 530, 26, -5, 1), (994, 603, 15, 9, 0), (1036, 628, 31, -2, 2)
    ]):
        bird(x, y, w, a, p, CREAM if 9 <= i <= 11 else DEEP, i > 11)


def pole():
    with group(373, 558, -9):
        box(-6, 0, 12, 615, gradient(-6, 0, 6, 0, '032b28', 'a3713e', 'f4ca7a', '67462d', '092e29'))
        for j in (13, 30, 79, 207, 272, 386, 533):
            box(-7, j, 14, 6, '193931')
            for k in range(3):
                line([(-6, j + 2 * k), (6, j - 2 + 2 * k)], 'fbd68a', 1)
        circ(0, 0, 9, '59442d', CREAM, 1.7)
        circ(-2, -2, 5, 'dc9950')
        circ(-4, -4, 2, CREAM)
        for y in (33, 270):
            path(f'M-5 {y} q-23 12 -18 28 q5 -17 20 -21 l20 -4 -1 -6z', DEEP)
            path(f'M-5 {y} q-10 22 -34 20 q22 9 37 -16z', DEEP)


def flag():
    with group(50, 60, sx=0.875, sy=0.91):
        fabric()


def fabric():
    pole()
    # Backlit flag. A dark fold follows each crest in the cloth.
    cloth = ('M376 586 C478 595 534 484 684 557 '
             'C797 612 823 551 900 568 '
             'C883 596 918 625 883 677 C847 728 918 754 917 803 '
             'C821 767 780 888 655 821 '
             'C550 765 503 864 416 834 Z')
    jade = gradient(378, 650, 916, 682, '003b30', (0.1, '007957'), (0.31, '009367'),
                    (0.42, '007956'), (0.54, '00513d'), (0.71, '00312b'), (0.92, '007254'), '00452f')
    path(cloth, jade, CREAM, 6)
    with clipped(cloth):
        # Wind bends the red disc in the same direction as the top hem.
        path('M611 581 C668 585 710 636 710 690 '
             'C710 749 663 785 609 778 C552 771 512 724 512 671 '
             'C512 617 555 576 611 581 Z',
             gradient(516, 612, 702, 681, 'ff4830', 'fa201d', 'dc101f', 'aa0d1f'))
        dark = '001e23'
        light = 'a8ed91'
        folds = [
            ('M373 590 Q508 581 589 540 Q506 574 430 599 Z', light, 0.27),
            ('M372 578 Q473 632 540 589 Q480 642 372 605Z', dark, 0.37),
            ('M373 601 Q420 628 443 663 Q416 637 373 627Z', light, 0.18),
            ('M385 665 Q483 615 521 622 Q480 623 394 707Z', dark, 0.26),
            ('M390 704 Q452 654 483 646 Q424 672 396 732Z', light, 0.15),
            ('M411 819 C487 852 537 760 635 796 C547 736 484 816 411 783Z', dark, 0.38),
            ('M406 827 Q468 800 495 761 Q436 810 406 788 Z', light, 0.25),
            ('M400 807 Q418 742 546 708 Q438 753 400 829Z', dark, 0.26),
            ('M575 526 C714 528 717 671 892 544 C740 627 682 476 575 526Z', dark, 0.41),
            ('M661 587 C738 638 779 650 884 594 C777 663 702 632 661 587Z', light, 0.16),
            ('M928 545 Q843 566 796 651 Q838 596 915 591Z', dark, 0.54),
            ('M914 599 Q815 699 693 654 Q840 715 914 646Z', dark, 0.3),
            ('M904 648 Q851 662 833 719 Q868 670 905 681Z', light, 0.19),
            ('M901 673 Q843 692 778 777 Q848 717 896 725Z', dark, 0.54),
            ('M917 798 C835 694 793 874 632 789 C780 903 811 743 917 798Z', light, 0.21),
            ('M932 759 Q854 690 799 771 Q861 716 932 785Z', light, 0.28)
        ]
        for shape, c, a in folds:
            path(shape, c, alpha=a)
        # Long, tapered ink marks follow the moving sections of the fabric.
        for j in range(11):
            t = j * 2
            path(f'M{410 + t * 0.14} {831 - t} q50 10 {104 + j * 3} -28', None, CREAM, 0.7, 0.46 - j * 0.029)
            path(f'M{670 + t} {556 + t * 1.4} q74 55 {126 + j * 4} -1', None, DEEP, 0.8, 0.54)
            path(f'M844 {753 + t} q32 -29 {62 + t} 11', None, DEEP, 0.85, 0.5)
        path('M381 588 L421 832 M386 584 L426 837', None, 'ffe692', 1.6, 0.53)
        path('M399 590 C474 593 534 487 682 562 C794 616 823 560 896 572',
             None, 'cae883', 1.1, 0.82)
        path('M418 830 C503 859 552 757 655 815 C780 882 818 763 918 795',
             None, '88c472', 1, 0.84)
    path(cloth, None, DEEP, 1.7)
