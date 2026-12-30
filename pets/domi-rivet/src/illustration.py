"""Rivet, keeper of the Borrowed Second. Drawings in a 200 by 200 view box."""
from math import cos, pi, sin

# Outline, pupil, reflected light, iris, lashes, cheek, tongue, cream specular, drop.
FIXED = ['#302336', '#181B29', '#FFFEF3', '#795044', '#E99A56', '#FF9081', '#EA5653',
         '#FFF4BE', '#73DCEE', '#397DA2']
INK, PUPIL, PEARL, IRIS, LASH, BLUSH, PINK, SHINE, DROP, BLUE = FIXED

# Carapace / scales / neckerchief / dial / brass / muzzle.
SKINS = [
    ('Chestnut', ['#BC5631', '#793437', '#FF9251',
                  '#71D9A6', '#25967E', '#145564', '#CEF797',
                  '#F24445', '#9C2845', '#184454', '#FFBB48', '#DF732C', '#FFF2C9', '#F3C578']),
    ('Gloaming', ['#535CA3', '#303268', '#9E97E9',
                  '#85DBDC', '#4494BB', '#384F8B', '#D9FFEF',
                  '#FC8A7C', '#CA455E', '#2B305C', '#FFCB72', '#DB7F54', '#FFF4DB', '#E8B491']),
    ('Strawberry', ['#D25167', '#853554', '#FF9594',
                    '#FFBE9C', '#E58770', '#96495C', '#FFEDB1',
                    '#489984', '#205D64', '#632A4D', '#F7CC6B', '#D77652', '#FFF6DB', '#FFCE9B']),
    ('Juniper', ['#3B9587', '#255063', '#8BDFB8',
                 '#D7DB78', '#91A547', '#436354', '#FFF6AF',
                 '#9154AA', '#552D70', '#153C49', '#FFC364', '#D57A2D', '#FFF1BC', '#E2BD72'])
]
(SHELL, BARK, AMBER, JADE, MOSS, FIR, MINT, RED, PORT, DIAL,
 GOLD, COPPER, CREAM, HONEY) = SKINS[0][1]
TURN = 2*pi


def p(d, color, w=3.7, edge=INK):
    return f'<path d="{d}" fill="{color}" stroke="{edge}" stroke-width="{w}"/>'


def fill(d, color):
    return f'<path d="{d}" fill="{color}"/>'


def line(d, color=INK, w=2.4):
    return p(d, "none", w, color)


def drop(x, y, rx, ry, color, w=0, edge=INK):
    return (f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" '
            f'fill="{color}" stroke="{edge}" stroke-width="{w}"/>')


def move(a, x=0, y=0, tilt=0, sx=1, sy=1, pivot=(0, 0)):
    px, py = pivot
    return (f'<g transform="translate({px+x:.3f} {py+y:.3f}) rotate({tilt:.3f}) '
            f'scale({sx:.4f} {sy:.4f}) translate({-px} {-py})">{a}</g>')


def winding(angle, width):
    # The wide winding bow turns edge-on, with a solid stem behind it.
    key = p('M55 57V34C39 40 30 28 35 19C40 9 54 12 60 22C68 10 82 9 86 19'
            'C91 30 80 40 66 34L67 57Z', GOLD, 4)
    key += fill('M57 24Q42 11 37 25Q42 5 57 24M65 22Q75 10 83 20Q74 16 65 22', PEARL)
    key += fill('M57 34Q42 38 38 30Q46 34 64 28Q74 34 84 27Q78 37 65 32L65 47H58Z', COPPER)
    key += p('M54 28C43 30 39 23 45 21Q50 20 54 28M66 28C71 19 79 18 79 24Q78 30 66 28', INK, 1.2)
    key += line('M59 33L59 39', SHINE, 2.8)
    return move(key, tilt=angle, sx=width, pivot=(60, 50))


def timepiece(hand, badge):
    # Domed crystal catches two highlights. The hands turn under the glass.
    a = drop(56, 102, 37, 39, BARK, 3.5)
    a += drop(56, 100, 34, 36, GOLD, 2.3)
    a += fill('M24 101Q26 127 52 130Q77 134 88 104Q86 133 56 135Q26 132 24 101', COPPER)
    a += drop(56, 100, 27.5, 29.4, DIAL, 3.2)
    a += fill('M30 102Q31 73 57 72Q78 73 81 94Q74 81 61 86Q38 103 30 102', FIR)
    for j in range(12):
        a += move(line('M56 75V79' if j % 3 else 'M56 75V81', SHINE, 2.5 if j % 3 else 3.8),
                  tilt=30*j, pivot=(56, 100))
    if badge == 'done':
        a += line('M39 99L52 112L73 87', MINT, 7)
    elif badge == 'oops':
        a += line('M45 88L67 112M67 88L45 112', BLUSH, 7)
    elif badge == 'pause':
        a += line('M49 89V111M63 89V111', SHINE, 7)
    else:
        a += move(line('M56 101L45 91', GOLD, 5.4), tilt=11*sin(hand*pi/180), pivot=(56, 100))
        a += move(line('M56 100L70 86', PEARL, 4.1), tilt=hand, pivot=(56, 100))
        a += drop(56, 100, 4.6, 5, AMBER, 2)
    a += line('M29 87Q34 76 43 72M49 69L52 68', SHINE, 2.8)
    return a


def shell(key, width, hand, badge):
    a = winding(key, width)
    a += p('M18 116C16 64 46 36 88 38C129 38 153 75 145 124L124 146'
           'Q70 160 21 137Z', SHELL, 4.7)
    a += fill('M24 91Q28 54 67 44Q87 38 104 44Q80 42 62 61Q33 70 24 91', AMBER)
    a += fill('M32 124Q103 99 96 59Q126 84 120 113L98 139L52 145Z', BARK)
    a += line('M26 78L49 65L60 46M61 46L88 54L100 42M88 54L79 77M81 118L104 127', INK, 3.8)
    a += line('M30 71Q32 65 41 59M46 55L49 53M66 44L73 43', SHINE, 3)
    a += p('M20 116Q10 124 15 134C23 151 81 160 124 145L137 125'
           'C88 146 38 134 20 116Z', GOLD, 4.2)
    a += fill('M17 128C42 145 92 151 120 135L119 144Q51 160 17 133Z', COPPER)
    a += line('M18 127Q24 134 34 137M39 140L44 141', SHINE, 3.1)
    return a + move(timepiece(hand, badge), -3, -1, 0, .94, .94, (56, 100))


def eye(mood, near, gaze, blink):
    if mood == 'dizzy':
        a = drop(0, 0, 14.2, 15.1, CREAM, 3)
        a += line('M-1 0Q-1 3 2 2C8 1 5 -7 0 -7C-10 -7 -11 7 -3 9C8 13 16 -1 7 -11', INK, 3.5)
    elif mood == 'ouch':
        a = line('M-9 -8L7 0L-10 6M-10 -1L-5 0', INK, 4.1)
        if not near:
            a = move(a, sx=-1)
    elif mood == 'laugh' or (mood == 'wink' and near):
        a = line('M-12 2Q-1 -12 11 0', INK, 4.6)
    elif blink >= .9 or mood == 'sleep':
        a = line('M-13 -2Q-4 8 12 0M-9 1L-11 4', INK, 3.6)
    else:
        x, y = gaze
        a = fill('M-15 0C-15 -25 16 -25 15 -1C15 20 -15 21 -15 0Z', INK)
        a += fill('M-12 2Q-3 8 12 1C10 18 -12 18 -12 2Z', IRIS)
        a += fill('M-8 8Q0 12 9 6Q1 17 -8 8', LASH)
        a += move(drop(0, -3, 10, 11.3, PUPIL) + drop(-4.5, -7.6, 5.1, 5.2, PEARL)
                  + drop(5.5, -1, 2.2, 2.2, PEARL), x, y)
        a += line('M-5 9L-2 10', SHINE, 2)
        if mood in ('grump', 'cross'):
            a += fill('M-18 -21H18V-1L-18 -9Z', JADE)
            a += line('M-15 -10Q-10 -7 15 -2', INK, 4.2)
            if not near:
                a = move(a, sx=-1)
        if blink:
            a = move(a, sy=1-blink)
    return move(a, 112, 85) if near else move(a, 164, 81, sx=.78, sy=.85)


def smile(mouth):
    if mouth == 'grin':
        return (p('M126 105Q139 109 156 103C154 122 132 124 126 105Z', INK, 2.8)
                + fill('M131 112Q141 107 151 111Q141 124 131 112', PINK)
                + line('M136 112L140 111', BLUSH, 2))
    if mouth == 'pout':
        return line('M129 112Q141 102 152 109', INK, 3.5)
    if mouth == 'round':
        return drop(141, 111, 5.5, 6.6, INK) + drop(141, 113.8, 3.5, 2.2, PINK)
    if mouth == 'chew':
        return line('M131 107Q135 114 141 108Q147 113 150 106', INK, 3.1)
    if mouth == 'squiggle':
        return line('M126 111Q129 106 135 111T145 110T156 109', INK, 3.4)
    return line('M125 105Q136 117 156 102', INK, 3.5)


def face(mood, mouth, gaze, blink, tear):
    # A heart-shaped crown, puffy cheek pouches and a butter-yellow lower beak.
    a = p('M78 88C74 59 92 33 122 34C143 26 168 37 177 57Q185 71 182 87'
          'C192 100 180 115 161 122C143 130 112 131 92 119C79 112 73 99 78 88Z', JADE, 4.7)
    a += fill('M80 86Q79 61 95 49Q86 82 101 101L93 116Q72 103 80 86Z', MOSS)
    a += fill('M83 103Q91 117 117 120Q155 125 181 105C163 134 99 134 83 103Z', FIR)
    a += fill('M101 45Q115 34 130 37C138 30 160 36 169 51Q155 40 143 46'
              'Q144 55 136 60Q125 56 124 46Q112 41 101 45Z', MINT)
    a += line('M86 66Q90 56 97 51M102 47L105 45', SHINE, 3)
    a += fill('M100 107C113 100 123 101 131 93Q141 84 153 93Q159 98 174 98Q186 102 175 111'
              'C153 130 109 129 93 112Z', CREAM)
    a += fill('M106 116Q142 126 173 111C156 127 121 128 106 116Z', HONEY)
    a += drop(95, 102, 10, 6, BLUSH) + drop(173, 98, 6.8, 4.5, BLUSH)
    a += line('M92 101L90 104M99 101L97 104', SHINE, 1.9)
    a += drop(87, 88, 2.7, 2.5, MINT) + drop(90, 81, 2, 2, MINT)
    a += drop(138, 95, 1.8, 2.1, FIR) + drop(146, 94.5, 1.8, 2.1, FIR)
    if mood not in ('grump', 'cross'):
        brow = 'M100 59Q105 61 114 53M158 53Q161 57 169 57' if mood in ('sad', 'ouch') else 'M101 62Q108 56 116 60M159 58Q164 55 170 58'
        a += line(brow, FIR, 3.2)
    a += eye(mood, True, gaze, blink) + eye(mood, False, gaze, blink)
    if tear > 0:
        a += move(p('M-6 -2Q-4 -7 0 -10Q2 -7 5 -3Q9 6 1 7Q-7 7 -6 -2Z', DROP, 2.4, BLUE)
                  + drop(-2, 1, 2, 2.2, PEARL), 109, 100+7*tear, 10, tear, tear)
    return a + smile(mouth)


def limb(far=False):
    base, shadow = (MOSS, FIR) if far else (JADE, MOSS)
    a = p('M-14 3C-18 -16 11 -27 15 -7Q16 6 21 16Q27 31 10 33L-10 32'
          'Q-20 31 -16 18Q-12 10 -14 3Z', base, 4)
    a += fill('M-14 19Q-7 23 1 18Q10 11 15 4Q15 16 21 21Q26 30 8 31L-11 30Z', shadow)
    a += fill('M-10 6Q-4 2 0 9Q-7 14 -10 6M4 5Q9 1 11 6Q9 11 4 5M-7 -5Q-4 -9 1 -8Q1 -2 -7 -5', JADE if far else MINT)
    a += p('M-11 31Q-7 18 0 30Q4 18 10 30Q14 20 19 29Q14 33 -11 31Z', CREAM, 1.9)
    return a


def collar():
    a = p('M85 113Q108 128 154 115L157 133Q148 141 136 140L117 158L99 137Q80 129 85 113Z', RED)
    a += fill('M88 119Q110 135 153 122L153 130Q120 144 91 128Z', PORT)
    a += line('M109 139L117 147L131 135', AMBER, 2.6)
    a += p('M103 126Q89 121 80 115Q84 129 101 134L106 134Z', RED, 2.8)
    a += drop(110, 133, 7.4, 7.4, GOLD, 2.8) + drop(108, 131, 2.7, 2.7, PEARL)
    return a


def torso():
    a = p('M39 114Q66 127 130 105C165 127 162 168 111 169C64 172 23 155 39 114Z', MOSS, 4)
    a += fill('M77 149Q129 141 152 125Q155 152 131 161Q112 171 89 166Z', HONEY)
    a += line('M86 155Q117 161 148 144M125 155L128 163', COPPER, 2.4)
    a += p('M39 139Q20 148 10 133Q11 157 47 151Z', MOSS)
    return a


def guardian(dx=0, dy=0, nod=0, tilt=0, rise=0, key=0, width=1, hand=0, badge='',
             mood='', mouth='', gaze=(1, 0), blink=0, tear=0, arms=(0, 0), shins=(0, 0),
             lift=(0, 0, 0, 0), stride=0, spread=0, tuck=0, back='', held='', front=''):
    # The near forefoot moves ahead of the chin. Both back feet start behind the plastron.
    rear = move(limb(True), 75+stride, 149-lift[1], shins[1], .78, .89)
    rear += move(limb(), 46-stride, 147-lift[0], shins[0], .92, 1.02)
    far = move(limb(True), 136-stride+spread, 145-lift[3], arms[1], .86, 1.01)
    leg = move(limb(), 90+stride+spread, 147-lift[2], arms[0], 1, 1.03)
    upper = torso() + shell(key, width, hand, badge)
    upper += move(collar(), dx*.36, dy*.42)
    upper += move(face(mood, mouth, gaze, blink, tear), dx, dy, nod, 1-.04*tuck, 1-.05*tuck, (128, 110))
    return back + rear + far + move(upper, 0, -rise, tilt, 1, 1-.09*tuck, (87, 150)) + leg + held + front


def raised(text, color=GOLD):
    return line(text, INK, 7) + line(text, color, 3.4)


def gear(x, y, scale, angle, color):
    a = p('M-5 -12L-4 -17L4 -17L5 -12L10 -9L15 -10L18 -4L13 0L14 5L17 10L11 15L6 12'
          'L2 14L1 18L-6 17L-7 12L-11 9L-16 10L-18 3L-14 0L-13 -5L-15 -10L-10 -14Z', color, 3.6)
    a += drop(0, 0, 6.4, 6.4, INK)
    a += line('M-9 -4Q-8 -10 -1 -10', SHINE, 2.3)
    return move(a, x, y, angle, scale, scale)


def heart(x, y, scale, angle):
    a = p('M1 14C-4 13 -20 -2 -11 -10Q-6 -14 1 -7C8 -16 19 -10 14 -1Q12 6 1 14Z', RED, 3)
    a += line('M-9 -4Q-8 -7 -5 -7', PEARL, 2.5)
    return move(a, x, y, angle, scale, scale)


def spark(x, y, scale, angle):
    a = p('M0 -15Q3 -4 13 -2Q17 0 11 2Q4 4 0 14Q-2 17 -3 11Q-4 5 -13 2Q-17 0 -12 -2'
          'Q-3 -4 -2 -13Q-1 -17 0 -15Z', GOLD, 2.8)
    a += fill('M-1 -9Q0 0 7 -1Q0 1 -1 7Q-3 1 -9 0Q-3 -1 -1 -9Z', PEARL)
    return move(a, x, y, angle, scale, scale)


def chime(turn):
    a = drop(0, -19, 5, 6, RED, 2.9)
    a += move(drop(1, 16, 6, 6, COPPER, 3), tilt=-turn*1.4)
    a += p('M-14 0C-13 -22 13 -22 14 -1Q15 6 19 10Q21 16 13 16L-14 16Q-21 16 -19 11Q-14 5 -14 0Z', GOLD)
    a += fill('M7 -12Q14 -5 10 1Q8 9 14 13H-14L-12 8C7 10 10 -5 7 -12Z', COPPER)
    a += line('M-16 10H14', INK, 2.6) + line('M-10 2Q-9 -8 -5 -9', SHINE, 4)
    return move(a, 145, 149, turn)


def spanner(angle):
    a = p('M-43 -8L-10 -5Q-4 -17 9 -12L-2 -4L1 3L12 5Q7 17 -6 10L-43 1Q-50 -3 -41 -8Z', DROP, 3.1)
    a += fill('M-43 -4L-5 3Q1 10 9 6Q3 15 -7 8L-43 0Z', BLUE)
    a += line('M-32 -5L-11 -2', PEARL, 2.4)
    return move(a, 153, 155, angle)


def sweep(turn):
    a = p('M-4 -20Q-3 -27 4 -21L3 3H-4Z', COPPER, 3.1)
    a += line('M0 -19V-1', GOLD, 2.1)
    a += p('M-7 1Q-10 14 -23 22Q-18 29 -3 29L2 24L2 29Q10 31 18 26Q8 16 7 1Z', GOLD)
    a += fill('M-9 13Q-14 21 -19 22L-13 25Q-7 23 -9 13M5 12L12 25L5 26Z', COPPER)
    a += p('M-10 0Q0 -4 10 -1L11 6L-10 6Z', RED, 2.8)
    return move(a, 137, 151, turn)


def berry(x, y, size, bite):
    if size <= 0:
        return ''
    top = 'M-18 0Q-20 -14 -6 -15Q16 -21 18 -3' if not bite else 'M-18 0Q-20 -13 -9 -13Q-6 -5 4 -7Q7 -1 18 -3'
    a = p(top+'C17 9 8 22 1 22Q-10 20 -18 0Z', RED, 3.4)
    if not bite:
        a += p('M-11 -13L-19 -21Q-8 -22 -4 -19L-1 -27L5 -19Q14 -23 18 -18L7 -11L6 -6L-3 -10L-12 -6Z', JADE, 2.7)
    a += line('M-11 -3L-10 0M-2 -2L-1 1M8 1L7 4M-4 8L-3 11', SHINE, 2.1)
    a += fill('M7 10Q11 6 15 1Q10 16 2 19Z', PORT)
    return move(a, x, y, -18, size, size)


def rain(x, y, size, frozen):
    a = p('M0 -13C-2 -7 -12 1 -6 7Q-1 14 6 8C11 3 4 -5 0 -13Z', DROP, 2.8)
    a += fill('M6 1C9 9 1 12 -4 6Q2 8 6 1', BLUE)
    a += line('M-4 4Q-5 2 -2 -2', PEARL, 2.5)
    if frozen:
        a += line('M-11 5Q-15 1 -11 -6M9 -8Q14 -6 13 -2', GOLD, 3)
    return move(a, x, y, -8, size, size)


def borrowed_second(i):
    # Crouch, stop three falling raindrops, wink, then release them in one splash.
    lift = [0, .08, .19, .41, .78, 1, 1, 1, 1, 1, .84, .58, .28, 0][i]
    charge = [0, .32, .78, 1, .38, 0, 0, 0, 0, 0, 0, .3, .25, 0][i]
    fall = [0, .06, .13, .22, .32, .40, .40, .40, .40, .40, .57, .80, 1, 1][i]
    freeze = 5 <= i <= 9
    front = back = ''
    if freeze:
        # A narrow orbit around the whole scene. The top and bottom cross behind the head.
        back = raised('M12 110C8 55 47 14 105 14Q158 14 183 59M186 133Q165 181 105 186', SHINE)
        front = line('M28 132C15 117 15 96 22 80M36 66Q58 54 74 68', GOLD, 3.8)
        front += spark(27, 75, .71, 12*i)
    if i < 12:
        for x, peak, scale in [(21, 30, .93), (88, 20, .72), (177, 26, .91)]:
            y = peak + (175-peak)*fall*fall
            # A drop level with the shell is behind the near hand once time flows.
            bead = rain(x, y, scale, freeze)
            if (x == 88 and (i < 5 or i > 9)) or (x == 177 and i == 10):
                back += bead
            else:
                front += bead
    else:
        for x in [23, 151]:
            front += move(raised('M-5 -2L-12 -7M-1 -6V-16M6 -5L13 -11', DROP),
                          x, 174 - 6*(i-12), sx=1-.4*(i-12), sy=1-.4*(i-12))
    return guardian(dx=-7*lift, dy=7*charge-4*lift, nod=-12*lift, rise=-5*charge,
                    hand=360*fall, key=18*charge-10*lift, width=1-.45*charge,
                    mood='wink' if i in (7, 8) else '', blink=.6 if i == 3 else 0,
                    mouth='grin' if freeze else '', gaze=(1, -2*lift), badge='pause' if freeze else '',
                    arms=(85*lift, -65*lift), lift=(0, 0, 3*lift, 0), tuck=charge, front=front, back=back)


def dizzy(i, t):
    recovery = min(1, (1-t)*3.2)
    stride = sin(2.5*TURN*t)*recovery
    # Clock works backwards, eyes and feet catching up with the hands.
    front = back = ''
    for j in range(3):
        angle = 2*t*TURN+j*TURN/3
        x = 122+53*cos(angle)
        y = 35+16*sin(angle)+5*cos(angle)
        if i < 19:
            star = spark(x, y, (.72+.2*sin(angle))*recovery, -110*t+j*28)
            if sin(angle) < -.41:
                back += star
            else:
                front += star
    return guardian(dx=-6*recovery, dy=5*recovery, nod=13*stride, tilt=-2.4*stride,
                    key=-16*stride, hand=-1080*t, tuck=.63*recovery,
                    mood='dizzy' if i < 16 else 'sleep' if i < 18 else '',
                    mouth='squiggle' if i < 17 else '', lift=(8*max(0, stride), 0, 8*max(0, -stride), 0),
                    arms=(29*stride, -37*stride), shins=(18*stride, -9*stride),
                    front=front, back=back)


def airborne(t):
    # The hind legs trail, the forefeet paddle, and the bow spins in the slipstream.
    a = sin(TURN*t)
    b = cos(TURN*t)
    front = move(raised('M14 56H35M24 48H47M14 143H32M36 143H42', DROP),
                 3*b, a)
    front += move(line('M21 58H30M14 112H21M17 134H26', PEARL, 2.4), -4*a, 3*b)
    speed = guardian(dx=2, dy=4+a*2, nod=-6+4*a, tilt=3*b, key=-31+5*b,
                     hand=360*t, width=.85+.14*b, arms=(64+11*a, -49+17*b),
                     shins=(66+13*b, 86+7*a), lift=(2, 10, 4, 6), mouth='grin', gaze=(2.6, -.8))
    return move(speed, 3, -2+3*b, 4+2*a, .965, .87, (103, 108)) + front


def draw(state, i, t):
    a, b = sin(t*TURN), cos(t*TURN)
    u = sin(t*pi)
    if state == 'idle':
        glance = [0, 0, 0, 0, 0, 0, 0, .35, .82, 1, 1, .85, .41, 0, 0, 0][i]
        return guardian(dy=-1.9*a, dx=-2*glance, nod=-6*glance+a, rise=1.3*a,
                        hand=13*a, key=4*a+5*glance, width=1-.18*glance,
                        gaze=(1-3.1*glance, -2*glance), blink=.96 if i == 5 else .26 if i in (4, 6) else 0,
                        arms=(1.3*a, -1.5*a))
    if state == 'thinking':
        idea = gear(137+3*a, 22+2*b, .7, 360*t, GOLD)
        idea += drop(116, 26, 3.4, 3.5, SHINE, 1.8) + drop(109, 35, 2, 2.1, CREAM, 1.4)
        return guardian(mouth='round', dx=-6, dy=5+2*b, nod=-13+4*a, key=16*a,
                        hand=-29-32*b, arms=(-98-6*b, 0), lift=(0, 0, 10+3*a, 0),
                        gaze=(-1.8, -2.3), tilt=-1, front=idea)
    if state == 'working':
        wheel = gear(153, 155, 1.17, 34*a, GOLD)
        hand = spanner(14*a)
        return guardian(nod=10+3*b, dx=-3, dy=2+2*a, tilt=1.6*a,
                        width=.35+.65*abs(a), hand=360*t, arms=(-74+14*a, 4),
                        mouth='chew', gaze=(1, 2), held=wheel+hand)
    if state == 'juggling':
        high = low = ''
        for j, pigment in enumerate((GOLD, DROP, RED)):
            ang = TURN*(t+j/3)
            token = gear(117+49*cos(ang), 35+15*sin(ang), .74+.1*sin(ang), 360*t+j*54, pigment)
            if sin(ang) < -.31:
                low += token
            else:
                high += token
        return guardian(dx=-5, dy=5, nod=-7+5*a, rise=-4, tuck=.52, tilt=1.5*b,
                        key=13*a, hand=360*t, arms=(52+26*a, -45+25*a), gaze=(2.7*b, -1.9),
                        mouth='grin', front=high, back=low)
    if state == 'sweeping':
        dust = drop(162-5*a, 178-6*b, 4, 3, HONEY, 2) + drop(174-3*a, 181-4*b, 2, 2, COPPER, 1.6)
        tool = move(sweep(-23*a), 10*a-11, -1, 0, 1, .98, (137, 152))
        return guardian(dx=-5+3*a, dy=3, nod=6, key=10*b, hand=-22*a, tilt=1.8*a,
                        arms=(-68-10*b, 18), spread=7*a, mouth='round', gaze=(.8, 2),
                        held=dust+tool)
    if state == 'notification':
        sound = move(raised('M135 16L139 28M155 25L165 16M168 38L181 34'), -2, 3*a)
        return guardian(dx=-3, dy=-4+2*a, nod=-7, key=9*a, hand=17*b, gaze=(1.5, 0),
                        arms=(-71-7*a, 0), mouth='round', blink=i == 5, held=chime(25*a),
                        front=sound)
    if state == 'attention':
        sparks = ''
        if .07 < t < .98:
            sparks = spark(161, 27, 1.07*u, 90*t) + spark(118, 19, .72*u, 90*t+15)
            sparks += spark(22, 55, .9*u, -120*t)
        return guardian(dx=-5*u, dy=-6*u, nod=-13*u, tilt=-2*u, rise=2.1*u, key=9*a, hand=180*u,
                        badge='done' if .09 < t < .88 else '',
                        arms=(106*u, -82*u), shins=(-19*u, 6*u),
                        mouth='grin' if u>.15 else '', mood='laugh' if u>.4 else '', front=sparks)
    if state == 'error':
        sag = [0, .27, .66, .92, 1, .9, .75, .6][i]
        return guardian(dx=-9*sag, dy=10*sag, nod=11*sag, tuck=.75*sag, key=-24*sag,
                        hand=-90*sag, badge='oops' if sag > .5 else '', gaze=(-2.1, 1.6),
                        mood='sad', mouth='pout', tear=[0, 0, .28, .62, .91, 1, .45, 0][i],
                        arms=(9*sag, 18*sag), rise=-6*sag)
    if state in ('sleeping', 'waking'):
        sleep = state == 'sleeping'
        rest = 1 if sleep else 1-t
        stretch = 0 if sleep else u
        puff = 1.3*a if sleep else 0
        snores = ''
        if sleep:
            snores = move(raised('M135 53H149L136 64H151M151 25H169L151 41H170', SHINE), 2*a, -4*b)
        return guardian(dx=-13*rest-4*stretch, dy=13*rest-9*stretch+puff,
                        nod=11*rest-20*stretch, rise=-6*rest+2*stretch-puff,
                        tilt=2*rest, tuck=rest, key=-21*rest+12*stretch, hand=100*rest,
                        width=1-.39*rest, mood='sleep' if sleep or i < 5 else '',
                        mouth='round' if stretch > .43 else '', arms=(-10*rest-63*stretch, -42*stretch),
                        shins=(8*rest+55*stretch, 43*stretch), lift=(7*rest, 5*rest, 4*rest, 5*rest),
                        front=snores)
    if state in ('tapLeft', 'tapRight'):
        side = -1 if state == 'tapLeft' else 1
        shine = heart(129+27*side, 45-23*u, .85*u, 15*side) if .01 < t < .99 else ''
        return guardian(dx=-5*u, dy=-4*u, nod=8*side*u, arms=((-73 if side>0 else 61)*u, -13*u),
                        key=15*side*u, hand=75*side*u, mood=('wink' if side<0 else 'laugh') if u>.5 else '',
                        mouth='grin' if u>.5 else '', gaze=(side*2*u, 0), front=shine)
    if state == 'tickle':
        laugh = move(raised('M142 28Q150 18 153 29M158 19Q166 9 169 20'),0,3*b)
        return guardian(dx=-4, dy=-3*u+3*b, nod=-9*u+8*sin(2*TURN*t), key=-12*a,
                        hand=-55*a, tilt=1.4*b, mood='laugh' if u>.12 else '',
                        mouth='grin' if u>.12 else '', arms=(-48*u+24*a, 36*a),
                        shins=(24*a, 4), front=laugh if u>.12 else '')
    if state == 'annoyed':
        mark = move(raised('M156 22Q164 24 164 15M172 16Q172 24 182 23M180 31Q170 31 170 39M163 38Q163 30 155 30',RED),
                    3*a, 2*b)
        return guardian(dx=-5, dy=5+2*a, nod=3*b, hand=-32+7*a, key=17*a, tuck=.41,
                        mood='grump' if i != 0 else '', mouth='pout', arms=(-30+14*a, 26),
                        lift=(0, 0, 10*max(a, 0), 0), front=mark if i else '')
    if state == 'grab':
        pull = [0, .82, 1, .77][i]
        rays = move(raised('M99 24L94 14M111 22L115 12M122 25L130 17'), 2*b, 3*a)
        return guardian(dy=-5*pull, nod=-8*pull, dx=-3, rise=2*pull, key=-9*pull, hand=-46*pull,
                        mouth='round', arms=(39*pull, -39*pull), shins=(-30*pull, 12),
                        lift=(3, 0, 0, 0), gaze=(0, -1.5), front=rays if i else '')
    if state in ('drag', 'shake'):
        shake = state == 'shake'
        swing = 1 if shake else .32
        rays = move(raised('M101 25Q123 11 142 24M115 13Q132 8 138 12', BLUSH), 4*a) if shake else ''
        body = guardian(dx=-3, dy=5-3*a, nod=6+10*swing*b, key=-15*a, hand=-43*a,
                        mood='ouch' if shake else 'sad', mouth='squiggle' if shake else 'round',
                        arms=(-15+25*a, 9-27*a), shins=(17+25*b, -3+16*a), gaze=(0, 2.2),
                        lift=(1, 6, -3, 3))
        return move(body, -3*swing*a, -2, swing*4*a, .975, .958, (100, 106)) + rays
    if state == 'walk':
        step = max(0, a)
        push = max(0, -a)
        return guardian(dy=2*a, nod=3*a, rise=1.2*abs(a), tilt=1.4*a,
                        key=7*a, hand=360*t, arms=(-12*b, 9*b), shins=(12*b, -11*b),
                        stride=4*b, lift=(9*step, 8*push, 9*push, 8*step))
    if state == 'dance':
        notes = move(raised('M126 29V14L144 12V26') + drop(120, 30, 7, 4.7, RED, 2)
                     + drop(139, 27, 6, 4, RED, 2), 8*b, 4+3*a)
        return guardian(dy=-3+3*a, nod=9*a-9, tilt=2*a, key=10*b, hand=34*b, dx=-3,
                        mood='laugh', mouth='grin', arms=(80*max(a, 0), 61*min(0, a)),
                        shins=(54*max(0, -a), 12*a), lift=(9*max(0, -a), 0, 5*max(0, a), 0),
                        front=notes)
    if state == 'eat':
        snack = berry(128+12*u, 153-34*u, [0, .77, 1, 1, .72, 0, 0][i], i == 4)
        if i in (4, 5):
            snack += drop(162, 121+7*a, 3.1, 3.1, RED, 1.9) + drop(170, 123+6*a, 2, 2, GOLD, 1.5)
        return guardian(dx=-4*u, nod=7*u, dy=4*u, key=11*u, hand=42*u,
                        mood='laugh' if i in (3, 4, 5) else '',
                        mouth='round' if i in (1, 2) else 'chew' if i in (3, 4, 5) else '',
                        arms=(-91*u, 38*u), lift=(0, 0, 11*u, 0), held=snack)
    if state == 'special':
        return borrowed_second(i)
    if state == 'thrown':
        return airborne(t)
    if state == 'impact':
        squash = [.9, .71, .79, 1.003, .94][i]
        body = guardian(dx=-6, dy=6, nod=12*a, key=-19*a, hand=180*t,
                        mood='ouch', mouth='squiggle', arms=(-31*u, 14*u))
        burst = move(raised('M154 161L169 146M162 166L185 162M160 175L177 180'), 0, 2*b) if i in (1,2) else ''
        return move(body, sy=squash, sx=1+.055*(1-squash), pivot=(100, 181)) + burst
    if state == 'dizzy':
        return dizzy(i, t)
    if state == 'doubleTap':
        return guardian(dx=-5*u, dy=-3*u, nod=-11*u, tilt=-3*u, key=16*a, hand=360*t,
                        mood='wink' if u>.3 else '', mouth='grin' if u>.3 else '',
                        arms=(-128*u, -42*u), lift=(0, 0, 2*u, 0),
                        front=heart(119+23*a, 39-17*u, .91*u, 28*a) if u>.1 else '')
    if state == 'look':
        # Rivet glances back as the last tooth catches. The head follows the wind-up a beat late.
        return guardian(dx=-7*u, dy=-3*u, nod=-14*u, tilt=2*u, gaze=(1-4*u, -2*u),
                        hand=360*t, key=17*a, width=1-.73*u, mouth='round' if u>.7 else '',
                        arms=(46*u, 3*u), blink=.68 if i == 5 else 0)
    raise ValueError(f'Unknown Rivet pose: {state}')
