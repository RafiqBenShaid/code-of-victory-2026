"""Two imagined freedom fighters, drawn in profile with carved lines of light.

The shared coordinate system starts 1000 points below the top of the sheet.
The profiles are original, symbolic figures, not portraits of named people.
"""
from math import sin

import ink
from ink import path, circ, line, group

INK = '042a28'
NIGHT = '022421'
JADE = '0e5341'
GOLD = 'f1b85b'
SUN = 'ffe296'
RED = 'e8261d'
RUST = '95291c'
WARM = 'b66a36'


def raised_silhouette():
    """A single dark cutout in the style of a commemorative woodcut."""
    with group(230, -128, -29):
        path('M-6 -253 H6 V-240 L12 -235 V-227 L7 -225 V-179 '
             'L14 -174 L16 -76 L26 -59 L36 -20 L20 -15 L14 -29 '
             'L12 15 L19 21 L20 43 L11 45 L10 54 L18 62 L23 110 '
             'L28 142 L-17 146 L-17 132 L-12 72 L-9 48 L-15 35 '
             'L-16 -81 L-11 -179 L-6 -181 Z', NIGHT, SUN, 2.6)
        path('M-7 -176 L10 -175 L11 -145 L-12 -92 L-11 -143Z '
             'M-13 13 H10 L9 42 L-6 58 L-10 133 L-15 138Z', JADE)
        path('M4 -251 L5 -234 L10 -232 L6 -229 L4 -185 L1 -242Z '
             'M6 -174 L12 -173 L14 -90 L9 -117Z '
             'M12 -71 L23 -60 L30 -29 L20 -49Z '
             'M9 57 L15 64 L25 138 L18 138 L14 108 Z', GOLD)
        path('M-6 68 L4 56 L13 134 L-10 138Z', '86422a')
        path('M0 74 L6 127 L-6 132 Z', 'bd6937')


def ribbons(t=0):
    """Two strips of red cloth echo the headband and lift in the breeze."""
    with group(230, 872, -29):
        a = 10 * sin(4 * t) + 4 * sin(7 * t)
        b = 11 * sin(4 * t - 0.5) + 5 * sin(7 * t + 0.4)
        path(f'M-10 -110 Q-33 -117 -44 {-139+a*0.35} Q-62 {-165+a} -82 {-161+b} '
             f'Q-64 {-151+b} -60 {-133+a*0.6} Q-53 -107 -12 -98Z', RUST, NIGHT, 1.6)
        path(f'M-12 -103 Q-50 {-116+a*0.5} -70 {-99+b} Q-85 {-86+b} -98 {-95+b*1.45} '
             f'Q-79 {-70+b} -59 {-83+a*0.5} Q-39 -97 -10 -93Z', RED, NIGHT, 1.6)
        path(f'M-64 {-142+a*0.76} Q-45 -114 -31 -116 L-45 -121 L-63 {-149+a*0.76}Z '
             f'M-76 {-91+b} Q-56 {-111+a*0.6} -26 -102 Q-52 {-103+a*0.6} -76 {-91+b}Z', GOLD)
        path('M-18 -111 L16 -105 L15 -91 L-17 -95 L-22 -99Z', RED, NIGHT, 2)
        path('M-16 -110 L16 -105 L16 -102 L-15 -106Z', 'ffb039')


def raised_hand():
    # Angular highlights define the fingers against the dark silhouette.
    path('M-18 6 Q-17 -7 -28 -17 L-32 -33 Q-34 -43 -29 -44 '
         'Q-30 -53 -22 -54 Q-22 -60 -13 -59 Q-9 -66 -3 -64 '
         'L16 -49 Q28 -48 30 -39 L31 -28 Q31 -20 24 -14 '
         'L16 6Z', INK, SUN, 2.6)
    path('M-31 -39 L-22 -34 L-15 -21 L-20 -23 L-12 -10 L-13 2 L-21 -10 L-30 -23Z', JADE)
    path('M-28 -47 L-23 -51 L-10 -37 L-13 -31Z '
         'M-20 -55 L-14 -57 L-2 -43 L-5 -37Z '
         'M-11 -59 L-6 -63 L10 -48 L5 -42Z', WARM)
    path('M-32 -41 L-31 -46 L-28 -45 L-26 -52 L-20 -53 L-19 -58 L-13 -58 '
         'L-10 -62 L-4 -65 L10 -54 L13 -49 L-4 -59 L-10 -58 '
         'L-1 -49 L-12 -55 L-18 -53 L-10 -43 L-21 -49 L-26 -45 L-17 -36Z', SUN)
    path('M27 -44 Q34 -37 30 -22 L19 -9 L12 3 H6 L12 -18 L22 -33 '
         'L15 -39 L-1 -38 Q-4 -43 2 -48 L17 -49Z', GOLD)
    path('M29 -41 L20 -49 L4 -49 L-2 -43 L13 -45 L24 -40 '
         'L27 -30 L25 -21 L30 -26Z', SUN)
    path('M-11 -29 L10 -34 L3 -29 L12 -25 L-2 -26 L-10 -23Z '
         'M-11 -16 L-2 -14 L9 -19 L0 -8 Z', JADE)


def rising_arm():
    with group(218, -85, 9, 0.97):
        raised_hand()
    path('M201 -87 L232 -77 Q228 -19 222 9 Q220 33 218 52 '
         'Q216 65 208 80 L156 178 L122 156 L160 31 L182 -28 Z',
         INK, SUN, 2.8)
    path('M199 -91 L233 -81 L227 -57 L193 -70 Z', INK)
    path('M225 -88 Q223 -36 198 32 L182 53 L196 47 L174 80 '
         'L203 67 L216 48 L221 4 L232 -79Z', WARM)
    path('M230 -81 L225 -10 L217 27 L214 6 L222 -33 L216 -22 L225 -74Z '
         'M213 39 L210 62 L194 82 L184 73 Z', SUN)
    path('M202 -81 L194 -25 Q180 -3 171 37 L150 63 L144 54 '
         'L165 23 L182 -31Z M168 54 L199 -35 L187 20Z', JADE)
    path('M208 -62 Q187 22 180 32 L191 2Z M202 11 L216 -41 L208 3Z', GOLD)
    path('M198 -71 L231 -62 L230 -55 L195 -65 Z', RED)
    path('M150 46 Q163 64 207 76 L203 89 L205 96 L180 137 '
         'L161 185 L115 166 L138 98Z', '115340', INK, 3)
    path('M149 48 L177 62 L207 75 L202 81 L160 67 L150 60 Z '
         'M199 86 L202 96 L180 129 L182 110 L164 112 L191 100Z', GOLD)
    path('M156 75 L194 88 L165 89 L189 94 L151 103 L167 120 '
         'L160 155 L126 153Z', INK)
    for i in range(5):
        line([(165 + 5*i, 67 + 2*i), (160 + 5*i, 76 + 2*i)], NIGHT, 1.2)


def man():
    raised_silhouette()
    with group(20, -8):
        ink.ctx.transform(ink.cairo.Matrix(1, 0, 0.11, 1, 0, 0))
        rising_arm()
    # Open shirt, turned collar, loose cloth and a cross-body strap.
    path('M-8 196 Q-3 173 16 161 L60 141 L95 126 L152 114 '
         'Q182 143 189 176 L202 211 L158 349 L-8 343Z', INK)
    path('M-8 196 Q-3 173 16 161 L60 141 M164 131 L189 176 L202 211', None, GOLD, 2)
    path('M125 136 L158 116 L181 159 L194 200 L181 188 L174 161 '
         'L148 154 L159 165 L150 182 L153 235Z', '18644c')
    path('M-2 185 L34 168 L81 174 L113 234 L83 204 L79 217 L63 197 '
         'L67 216 L26 191 L10 210 L-7 227Z', JADE)
    path('M-5 187 Q38 161 61 177 L35 175 L17 184 L8 181 Z '
         'M148 120 L165 121 L183 160 L165 146Z', GOLD)
    path('M-3 247 Q50 194 127 150 L133 157 Q74 213 -5 307Z', 'be8c4f', NIGHT, 3)
    path('M-4 242 Q52 189 131 150 L24 232Z', SUN)
    for i in range(6):
        line([(28 + i*12, 227 - 9*i), (34 + i*12, 234 - 9*i)], INK, 1.6)
    # Profile tilted upwards, with a dark beard and wind-swept hair.
    with group(81, 88, -19):
        with group(-91, -79):
            path('M51 87 L43 62 Q50 17 101 21 Q143 22 145 52 '
                 'L149 65 L145 71 L157 87 Q159 91 147 93 L147 97 '
                 'L152 101 L148 104 Q152 109 148 111 L149 119 Q146 130 120 130 '
                 'L108 146 L103 183 L50 161 L36 131 L51 115Z', INK, SUN, 2.6)
            path('M125 49 L143 41 L148 65 L139 64 L129 59 L134 55Z '
                 'M144 70 L156 88 L147 91 L137 87 L142 86 L147 87 L133 76Z '
                 'M110 84 L133 78 L137 87 L126 86 L120 97 Z', GOLD)
            path('M139 42 L144 47 L148 63 L141 57 Z M145 73 L156 87 L151 88 Z '
                 'M122 68 L142 68 L138 72 L133 71Z M144 96 L151 101 L144 101 L138 99Z '
                 'M146 105 L150 107 L145 109 L139 106Z M145 112 L148 114 L146 120 '
                 'L138 123 L132 117 L141 117Z', SUN)
            path('M107 71 Q116 58 135 62 L143 65 L130 64Z M119 98 Q132 86 146 95 '
                 'L151 100 L143 98 L139 95 L135 99Z', NIGHT)
            path('M97 89 L113 114 L127 123 L115 121 L104 111 L110 122 '
                 'L82 109 L99 128 L89 127 L104 134 L108 144 L99 161 L70 141 L56 116Z', JADE)
            path('M128 126 L117 132 L103 154 L105 130 L93 122 L113 129Z', GOLD)
            for i in range(6):
                line([(111 + 4*i, 109 + i), (115 + 4*i, 116 + i)], WARM, 1.1)
            path('M89 112 L84 103 L80 112 L65 105 Q53 123 25 118 L32 110 '
                 'Q17 113 9 98 L24 100 L16 85 L28 88 Q9 74 20 53 L22 61 '
                 'Q24 29 54 21 L43 20 L60 12 L56 9 L78 12 L91 5 L86 12 '
                 'Q107 15 130 10 L122 16 L138 19 L133 21 Q152 25 141 42 '
                 'L134 36 L105 47 L99 66 L85 72Z', NIGHT, INK, 1.8)
            path('M29 45 Q67 3 130 21 Q103 20 86 29 L91 20 Q49 39 29 45Z '
                 'M16 93 L43 101 L57 90 L54 101 L78 95 Q63 115 36 112 L44 108Z', JADE)
            path('M59 17 L100 10 L86 18Z M98 19 L128 12 L117 18 L142 23 '
                 'L130 24 L118 21Z', GOLD)
            path('M72 85 Q64 64 80 69 Q91 70 92 91 L87 96 L80 93Z', '986034', INK, 2)
            path('M75 82 Q70 71 80 73 L87 82 L81 79 L80 87 L85 92Z', INK)
            path('M19 69 C56 39 93 28 139 33 L146 48 Q83 47 25 83Z', RED, INK, 2)
            path('M28 69 Q78 28 139 35 L140 39 Q87 38 28 69Z', 'ff9035')
            path('M41 72 Q109 37 143 43 L141 48Z', RUST)
    path('M55 140 L88 149 L122 132 L137 146 L115 182 L70 174Z', INK)
    path('M29 138 L46 127 L99 160 L115 145 L130 122 L159 135 L136 143 '
         'L124 184 L100 166 L58 166Z', 'e1af64', INK, 2.7)
    path('M30 139 L86 159 L60 163Z M129 145 L123 181 L103 161 L120 169Z', JADE)
    path('M26 88 Q16 88 1 79 L-16 77 L-15 94 Q12 110 31 94Z '
         'M28 92 Q12 121 -11 119 L-14 140 Q18 145 34 99Z', RED, RUST, 1)
    path('M27 85 L17 89 L16 100 L26 106 L34 99Z', RED)


def victory():
    # Palm facing the viewer with index and middle fingers extended.
    with group(177, -57, 14):
        path('M-16 5 L-20 -11 Q-30 -22 -30 -31 L-30 -41 Q-28 -48 -22 -46 '
             'L-21 -49 Q-19 -53 -13 -51 L-21 -93 Q-20 -103 -14 -98 '
             'L1 -54 Q3 -50 6 -55 L19 -93 C22 -100 30 -97 28 -89 L18 -47 '
             'L23 -30 L24 -20 Q24 -12 16 -3 L14 12 Z', INK, SUN, 2.5)
        path('M-17 -94 L-6 -50 L-9 -46 L-4 -32 L-1 -37 L-4 -48 L-5 -57 Z '
             'M3 -42 L20 -90 Q23 -97 26 -92 L12 -43 L17 -37 L13 -32 Z', WARM)
        path('M26 -92 L17 -46 L20 -38 L14 -41 L14 -47Z M-13 -97 L0 -54 L-3 -58Z', SUN)
        # Curled fingertips and the thumb crossing the palm.
        path('M-25 -46 L-19 -43 L-14 -30 L-18 -29 L-23 -39 L-28 -39 Z '
             'M-20 -46 L-16 -50 L-11 -49 L-5 -32 L-9 -29 L-15 -43 Z', GOLD)
        path('M-14 -25 Q-13 -32 -5 -32 L12 -35 Q19 -35 22 -26 L23 -17 L14 -3 '
             'L12 6 L5 2 L8 -7 L15 -18 L10 -27 L-3 -23Z', WARM)
        path('M-11 -28 L-2 -31 L12 -34 L20 -30 L23 -20 L16 -25 L10 -29Z '
             'M20 -14 L14 -2 L11 7 L8 1 Z', SUN)
        path('M-14 -20 L0 -19 L-5 -12 L-4 -3 L-15 -13 Z M-25 -36 L-19 -29 '
             'L-21 -22 L-26 -30 Z', JADE)
    # The bangle and cuff turn with the extended arm.
    path('M162 -59 L190 -50 L191 3 L187 73 Q182 99 162 135 '
         'L132 129 L145 62 Q150 -1 162 -59Z', INK, SUN, 2.1)
    path('M164 -64 L189 -60 L188 -42 L161 -47 Z', INK)
    path('M184 -59 L191 -49 L191 6 L184 73 L162 116 L157 101 '
         'L175 62 L180 -1 L173 -28Z', WARM)
    path('M187 -56 L190 3 L184 60 L179 62 L184 -2 L180 -18 Z '
         'M179 79 L164 109 L156 114Z', SUN)
    path('M164 -46 L166 -38 L153 28 L143 54 L151 19 Z M151 70 L164 31 '
         'L163 66 L154 95 L138 105Z', JADE)
    for i, c in enumerate((RED, GOLD, RED)):
        line([(156 - i, -36 + i * 5), (191, -28 + i * 5)], c, 4.5)


def woman():
    with group(17, -8):
        victory()
    # The sari border curves over the shoulder.
    path('M-4 171 L45 133 L107 130 L155 117 L171 68 Q181 86 200 93 '
         'L183 144 L185 193 L208 250 L174 312 L-16 302 Z', INK)
    path('M149 131 L167 74 L198 95 L175 150 L148 177 L147 152 '
         'L138 140 L123 157Z M50 155 L4 200 L13 233 L61 219 L33 211 L61 187Z', JADE)
    path('M165 66 L186 81 L200 88 L196 103 L177 94 L158 81 Z', RUST)
    path('M165 69 L199 90 L196 94 L161 74Z M196 102 L190 157 L179 168 L185 136Z', GOLD)
    with group(71, 85, -15):
        with group(-83, -77):
            # Knotted hair and the swept fringe.
            path('M64 104 C48 147 9 137 -3 114 C-17 86 11 74 27 81 '
                 'Q9 41 35 26 Q78 -9 124 23 Q137 35 135 53 L93 109Z', NIGHT, GOLD, 2.1)
            path('M21 86 C6 71 -8 77 -13 101 Q-6 82 21 86Z '
                 'M44 108 Q3 137 -12 100 Q-3 150 44 108Z', NIGHT)
            path('M-1 105 Q6 78 30 94 Q9 90 -1 105Z M13 124 Q38 125 44 97 '
                 'Q44 132 13 124Z M26 60 Q32 14 90 17 Q49 21 26 60Z', JADE)
            path('M61 109 L87 57 L125 36 Q130 39 135 63 L132 68 '
                 'Q135 76 145 84 Q148 87 136 89 L136 93 L141 97 L137 100 '
                 'L139 103 L136 107 Q141 117 129 119 L107 119 Q100 132 106 149 '
                 'L129 167 L60 196 L35 147 Q63 133 61 109Z', INK, SUN, 2.3)
            path('M117 43 L126 42 L134 62 L115 56 L103 61Z M131 68 L146 86 '
                 'L135 88 L129 83 L136 84 L125 73 L118 76 L110 74Z '
                 'M107 79 L123 76 L127 81 L117 95Z', GOLD)
            path('M128 66 L120 70 L113 68 L106 64 L114 66Z '
                 'M130 94 L136 92 L141 97 L129 96 L126 98Z M131 101 L139 100 L136 104Z '
                 'M135 108 L137 112 L135 116 L126 117 L118 112 L130 113Z', SUN)
            path('M80 90 L101 108 L114 115 L105 114 L97 137 L101 149 '
                 'L74 135 L61 145 L66 115Z', JADE)
            path('M77 99 Q82 116 104 118 L99 135 L98 122Z M86 129 L96 148 L85 154Z', WARM)
            path('M44 131 Q50 114 37 96 L36 68 Q103 50 111 24 L128 34 '
                 'L95 62 L84 87 L76 77 Q63 82 69 95 L61 126Z', NIGHT)
            path('M76 80 Q63 73 65 86 L71 94 L77 94 L73 90 L68 85 L70 81 L77 85Z', GOLD)
            circ(74, 96, 3, GOLD)
            circ(74, 96, 1.5, SUN)
            path('M22 63 Q69 19 124 19 L130 31 Q76 39 25 79Z', '00875c', INK, 2)
            path('M27 60 Q73 22 124 20 L125 24 Q77 28 27 65Z', '7fb66e')
            path('M23 77 Q68 39 127 28 L127 33 Q72 42 26 82Z', JADE)
            circ(111, 29, 7, RED)
    path('M15 138 Q40 168 100 164 L135 132 Q140 158 171 198 L199 227 L161 283 '
         'L106 238 L63 206 L24 189 L-8 182Z', '0e684d', NIGHT, 2)
    path('M13 130 Q49 179 104 155 L134 128 L147 150 Q119 187 78 182 '
         'Q22 175 5 147Z', 'bc1e1b', INK, 2)
    path('M11 133 Q64 204 135 132 L139 137 Q69 210 9 139Z M14 150 Q61 205 128 168 '
         'Q71 210 14 150Z', GOLD)
    path('M22 179 L89 193 L159 167 L178 190 L181 215 L157 189 L115 201 L136 208 '
         'L103 207 L147 244 L98 210 L51 201Z', JADE)
    path('M117 195 Q161 181 146 153 L182 204 L158 190 L121 204Z', GOLD)
    for i in range(6):
        line([(105 + 7*i, 205 - 2*i), (144 + 6*i, 244 - 3*i)], INK, 1.5)


def leaves():
    # A last band of reeds in front of the two torsos.
    from garland import frond, lance
    for side in (1, -1):
        with group(0 if side == 1 else 1200, 0, sx=side, sy=1):
            frond(76, 1376, 24, 0.69, '115643')
            frond(22, 1370, -43, 0.56, '36774a')
            for i in range(9):
                lance(216 - 17 * i, 1353, (i * 47) % 97 - 49, 68 + (i * 31) % 68,
                      22 + (i * 7) % 20, (INK, JADE, '076347')[i % 3], '8b9741')


def paint():
    with group(0, 1000):
        man()
    with group(1200, 1000, sx=-1, sy=1):
        woman()
    leaves()
