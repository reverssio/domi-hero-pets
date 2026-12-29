"""Draw Nori and print a Domi Pets request. No external SVG assets are needed."""
import json
from math import cos, sin, pi
import sys
from xml.etree import ElementTree as ET

from illustration import nori, p, line, oval, dot, move, eye, blush, bubble, svg, INK, MILK

art = {g.attrib['id']: ET.tostring(g, encoding='unicode')
       for g in ET.fromstring('<g>' + nori() + '</g>')}
SEA, MINT, FOAM = '167a9b', '56dfd2', 'c9fff2'
CORAL, GOLD = 'f67b70', 'ffce67'


def at(shape, x=0, y=0, tilt=0, pivot=(0, 0), size=1):
    a, b = pivot
    return move(shape, f'translate({x+a:.2f} {y+b:.2f}) rotate({tilt:.2f}) '
                f'scale({size:.3f}) translate({-a} {-b})')


def rim(d, color, width=2, edge=INK):
    return line(d, edge, width+2.7) + line(d, color, width)


def glint(x, y, size=1, color=GOLD):
    shape = p('M0 -8Q1 -1 7 0Q1 1 0 8Q-1 1 -7 0Q-1 -1 0 -8Z', color, 1.6)
    return at(shape, x, y, size=size)


def face(mood, gaze):
    if mood == 'idle':
        return art['smile']
    s = blush(32, 57, 'ec8e69')+blush(80, 56, 'ec8e69')
    for x, y, scale in ((39, 50, .86), (71, 48, 1)):
        if mood in ('nap', 'yawn', 'blink'):
            s += line(f'M{x-5} {y}q5 6 10 0', INK, 2.6)
        elif (mood in ('laugh', 'hum') or (mood == 'winkL' and x == 39)
              or (mood == 'winkR' and x == 71)):
            s += line(f'M{x-5} {y+2}q5 -9 10 0', INK, 2.6)
        else:
            s += eye(x, y, scale, '348999', 'b2ffdf', gaze)
    if mood == 'frown':
        s += line('M30 43L44 47M65 45L78 39', INK, 3.3)
    elif mood == 'sad':
        s += line('M32 41Q40 41 43 36M66 34Q71 40 78 39', '562832', 2.6)
    elif mood == 'listen':
        s += line('M32 42Q36 37 42 40M65 35Q71 29 78 35', '562832', 2.3)
    else:
        s += line('M33 42Q35 39 40 40M67 38Q73 36 77 39', '542732', 1.8)
    if mood in ('laugh', 'winkL', 'winkR'):
        s += p('M47 63Q55 65 62 62Q57 76 47 63Z', 'bd4955', 1.9)
        s += line('M52 67Q54 65 57 67', 'ffb59d', 1.6)
    elif mood in ('gasp', 'yawn'):
        s += oval(54, 65, 4.5, 4.6, 'a83b42', 2)
        s += line('M53 67H55', 'ffb59d', 1.6)
    elif mood in ('listen', 'hum', 'puzzle'):
        s += oval(54, 64, 2.6, 2.3, INK)
    elif mood in ('frown', 'sad'):
        s += line('M48 66Q54 60 61 66', INK, 2.2)
    else:
        s += line('M54 60Q54 65 49 64M54 60Q55 66 60 63', INK, 1.8)
    return s


def paw(side, x, y, turn=0, reach=True):
    # Reuse the painted paws. Arms bend from below the shawl to their centres.
    left = side == 'left'
    a, b = (35, 84) if left else (68, 87)
    shoulder = 39 if left else 79
    elbow = shoulder + (-7 if left else 7)
    arm = rim(f'M{shoulder} 82Q{elbow} 87 {x:.2f} {y:.2f}', '9d4f3d', 10) if reach else ''
    if reach and abs(y-82) > 14:
        accent = f'M{elbow} 81Q{elbow} 80 {(x+elbow)/2:.1f} {(y+81)/2:.1f}'
        arm += line(accent, 'cc7650', 1.8)
    return arm + at(art[side+'-paw'], x-a, y-b, turn, (a, b))


def conch():
    s = p('M-17 12L-13 1C-18 -8 -8 -19 2 -14Q14 -15 15 -5L18 1L13 3'
          'Q14 9 6 11L1 16L-6 11Z', CORAL, 2.4)
    s += p('M-13 -6Q-8 -17 4 -12Q12 -10 11 0Q7 -7 -3 -2L-9 4Z', 'ffc083')
    s += p('M-4 9Q-10 0 -2 -5C9 -11 15 7 2 7Q-5 6 0 0Q3 -2 5 2',
           'ffe5b6', 2.1, '843d49')
    s += line('M-10 -6Q-8 -11 -2 -11M-13 9L-9 6', MILK, 1.9)
    return s


def mortar():
    s = p('M29 85Q55 72 82 84Q80 104 66 105L67 110H46L47 105Q32 102 29 85Z', SEA, 2.3)
    s += p('M33 89Q52 95 79 88Q74 97 68 99L44 97Z', MINT)
    s += oval(55, 85, 26, 6.2, FOAM, 1.9)
    s += oval(55, 85, 21, 3.4, '395364')
    s += p('M37 87Q43 72 53 86Q60 74 67 86Q54 90 37 87Z', '92d980', 1.3)
    s += line('M47 103H65M50 107H62', GOLD, 2)
    return s


def shell_broom():
    s = rim('M4 -10L0 16', 'bf703a', 4)
    s += p('M-5 10L5 10Q18 18 13 26L-17 26Q-17 16 -5 10Z', GOLD, 2.2)
    s += p('M-8 14L-7 9H7L9 15Z', SEA, 1.9)
    s += line('M-6 18L-9 24M-1 18L-3 25M4 18L6 24', 'b25b34', 1.6)
    return s


def shell_treat():
    s = p('M-15 2C-17 -5 -11 -12 -7 -8Q-4 -16 3 -10Q10 -12 12 -5Q20 -2 11 5'
          'L6 10H-7Z', 'f99572', 2.2)
    s += p('M-12 1Q-9 -9 -5 -5Q-2 -13 4 -6Q9 -8 12 0L3 6H-5Z', 'ffcf88')
    s += line('M-9 -4L-4 5M-2 -8L-1 5M5 -7L2 5M11 -2L6 5', 'a34e45', 1.6)
    s += line('M-5 7H4', MILK, 1.7)
    return s


def sea_stitch(t):
    # A ring grows from the lower pole. A seam runs up the glass as the rims meet.
    hold = min(1, 4*t, 4*(1-t))
    radius = 26
    spread = max(0, min(1, (t-.12)*2.1, (1-t)*4))
    x, y = 51+6*hold, 86-2*hold
    size = 1+.24*hold
    gem = at(art['glass'], -51, -86)
    if .03 < t < .8:
        seam = 'M2 -15L-5 -5L3 0L-3 7L1 14'
        gem += rim(seam, INK, 2.5, 'ffcc81')
        if t > .38:
            count = min(4, round((t-.38)*11))
            for d in ('M-3 9L3 8', 'M-4 4L4 3', 'M-6 -2L1 -4', 'M-5 -10L2 -8')[:count]:
                gem += rim(d, MILK, 2.6, SEA)
    shape = at(gem, x, y, size=size)
    if spread > .05:
        # Use ordinary paths for the glass rim so no mask, filter or gradient is needed.
        for side in (-1, 1):
            a = pi*spread
            points = [(radius*sin(a*i/16)*side, radius*cos(a*i/16)) for i in range(17)]
            arc = 'M' + 'L'.join(f'{u:.2f} {v:.2f}' for u, v in points)
            ring = rim(arc, MINT, 4, INK)+line(arc, FOAM, 1.5)
            u, v = points[-1]
            ring += bubble(u, v, 3.2)
            shape += at(ring, x, y)
        if spread > .64:
            shape += at(line('M-23 -6Q-20 -16 -11 -20M13 19L18 15', MILK, 2.7), x, y)
    if .72 < t < .98:
        shine = sin(pi*(t-.72)/.26)
        shape += glint(x, y, 1.7*shine, MILK)
        shape += glint(x+24, y-22, shine) + glint(x-23, y+18, shine)
    return shape


def pose(name, t):
    wave, beat, lift = sin(2*pi*t), cos(2*pi*t), sin(pi*t)
    turn = pitch = sweep = leg_l = leg_r = rise = 0
    hx = gy = gx = spin = 0
    tilt, gaze, mood = -5, -.5, 'idle'
    gem = art['glass']
    hold = True
    arms = fore = behind = ''
    feet = None

    if name == 'idle':
        tilt = [-5, -2, 1, 0, -4][t]
        pitch = [0, -1, -2, -1, 0][t]
        sweep = [0, 5, 9, 4, -3][t]
        gy = [0, -1, -2, -1, 0][t]
        mood = 'blink' if t == 3 else 'idle'
        if t == 0:
            fore = art['bubbles']
        else:
            fore = bubble(98+2*t, 20-t*2, 5-t*.45)+bubble(109+t, 37-2*t, 3)
            fore += bubble(13, 47-2*t, 3+.3*t)
    elif name == 'thinking':
        tilt, pitch, hx, sweep, gaze = 12+3*wave, 1, 2, -15+7*wave, 1.4
        mood, hold, gx, gy, spin = 'puzzle', False, -10, 6, -14
        arms = paw('left', 30, 91, -18, False)+paw('right', 61, 72+wave, 46)
        fore = bubble(93, 34, 3.3)+bubble(104, 25-wave*2, 4.3)+bubble(113, 13-wave, 6)
    elif name == 'working':
        mood, hold, gem, tilt, pitch, sweep = 'focus', False, '', -9+4*wave, 2+beat, 5+3*wave
        leg_l = 3
        # Grind a few leaves in a blue ceramic mortar.
        pestle = p('M-4 2L-6 -30Q-6 -36 0 -36Q6 -36 6 -30L4 2Z', 'e29354', 2)
        pestle += line('M-2 -31V-22', GOLD, 1.9)
        fore = mortar()+at(pestle, 54+7*wave, 86, 59+8*beat)
        arms = paw('left', 33, 90, -18, False)+paw('right', 69+7*wave, 80+3*beat, -20)
        if beat > .4:
            fore += p('M93 62Q94 52 105 55Q103 63 93 62Z', '98dc75', 1.7)
    elif name == 'juggling':
        mood, hold, gem, tilt, pitch, sweep = 'smile', False, '', 6*wave, 6, -8+8*wave
        gaze = -1.2*wave
        arms = paw('left', 20, 75+6*wave, -30)+paw('right', 98, 75-6*wave, 30)
        for i, color in enumerate((MINT, CORAL, GOLD)):
            a = 2*pi*(t+i/3)
            x, y = 62+46*cos(a), 46+33*sin(a)
            orb = dot(x, y, 7.3, color, 2)+dot(x-2.6, y-2.1, 2.6, MILK)
            orb += at(line('M-2 4Q2 5 4 2', '8d5250' if i else SEA, 1.5), x, y)
            if y < 62:
                behind += orb
            else:
                fore += orb
    elif name == 'sweeping':
        hold, gem, mood, gaze = False, '', 'focus', -1.2
        tilt, pitch, turn, sweep = -14+3*wave, 3, -4+3*wave, -8+7*wave
        fore = at(shell_broom(), 32, 83, 18*wave)
        arms = paw('left', 33, 81, 23) + paw('right', 49, 86, 8)
        fore += bubble(13+4*wave, 104-4*beat, 4)+bubble(22+4*wave, 109, 2.2)
    elif name == 'notification':
        hold, gem, mood, gaze = False, '', 'listen', 1.4
        tilt, hx, pitch, sweep = 12+3*wave, 2, 1, 10
        fore = at(conch(), 99, 55+wave, 11-4*wave)
        arms = paw('right', 94, 68+wave, -33) + paw('left', 41, 81, 14)
        fore += at(rim('M106 33L111 26M112 40L119 37', GOLD, 2.5), wave, 2*wave)
    elif name == 'attention':
        hold, gem, mood = False, '', 'laugh'
        tilt, sweep, rise, leg_l, leg_r = -9*lift, -18*lift, -7*lift, 22*lift, -22*lift
        arms = paw('left', 38-15*lift, 85-28*lift, -55*lift)
        arms += paw('right', 81+15*lift, 84-27*lift, 60*lift)
        heart = p('M0 11Q-18 0 -11 -8Q-5 -14 0 -7Q6 -14 12 -7Q17 1 0 11Z', CORAL, 2)
        heart += line('M-9 -4Q-8 -8 -5 -8', MILK, 2)
        fore = at(heart, 60, 86-5*lift, 0, size=.7+.45*lift)
        if lift > .1:
            fore += glint(14, 48-16*lift, lift)+glint(107, 42-17*lift, lift, MINT)
    elif name == 'error':
        mood, hold, gaze, tilt = 'sad', False, .8, -7+3*wave
        pitch, sweep, hx = 4, 15, -2
        gem = at(art['glass']+rim('M58 72L49 82L56 86L46 97', INK, 2.6, GOLD), 1, 8, 18, (51, 86))
        arms = paw('left', 30, 81, -47) + paw('right', 82, 76, 53)
        tear = p('M0 -5Q10 4 0 7Q-9 5 0 -5Z', MINT, 1.3) + dot(-1, 2, 1.7, FOAM)
        fore = at(tear, 76, 60+2*wave)+at(rim('M101 17L114 30M114 17L101 30', CORAL, 4.3), 0, 2*wave)
    elif name in ('sleeping', 'waking'):
        asleep = 1 if name == 'sleeping' else 1-t
        tilt, pitch, hx, sweep = -5-14*asleep, 10*asleep, -3*asleep, 18*asleep
        turn, spin, gy, gx = -6*asleep, 17*asleep, 7*asleep, 5*asleep
        if name == 'sleeping':
            pitch += 1.4*wave
            mood = 'nap'
            fore = at(rim('M92 24h8l-8 8h8M103 9h11l-11 11h12', FOAM), 0, 2*wave)
            fore += at(line('M20 109Q41 115 68 112T108 109', SEA, 3.7)
                       + line('M36 112L54 113M80 111L90 110', FOAM, 1.6), 3*beat, 0)
        elif .2 < t < .9:
            hold = False
            mood, pitch = 'yawn', 9*asleep-6*lift
            arms = paw('left', 37-14*lift, 81-32*lift, -52*lift)
            arms += paw('right', 80+17*lift, 83-34*lift, 59*lift)
        else:
            mood = 'nap' if t < .2 else 'idle'
    elif name in ('tapLeft', 'tapRight'):
        side = 1 if name == 'tapLeft' else -1
        turn, tilt, hx, pitch = side*5*lift, -5+side*14*lift, side*5*lift, 2*lift
        sweep, gx, spin = -18*side*lift, 6*side*lift, 22*side*lift
        if lift > .1:
            mood = 'winkL' if side == 1 else 'winkR'
            fore = bubble(21 if side == 1 else 101, 52-12*lift, 6*lift)
            fore += glint(13 if side == 1 else 113, 43-19*lift, lift, MINT)
    elif name == 'tickle':
        hold, mood, tilt, pitch = False, 'laugh', 11*wave, 2*beat
        sweep, gy, gx, rise = -9+8*beat, 7, 6, -3*abs(wave)
        arms = paw('left', 41, 69+5*wave, -35)+paw('right', 74, 68-5*wave, 38)
        leg_l, leg_r = 12+11*wave, -12+11*wave
        fore = at(rim('M15 73L8 68M16 79L9 81M101 45L108 39M105 50L113 49', GOLD), 0, 3*wave)
    elif name == 'annoyed':
        hold, mood, tilt, gaze = False, 'frown', 6, 1.5
        sweep, hx, gy, spin = 6+14*wave, 2, 8, -10
        arms = paw('right', 50, 85, -5)+paw('left', 72, 81, 9)
        fore = at(rim('M93 15q5 4 9 0M93 25q5-4 9 0M91 14q4-4 0-8M104 14q-4-4 0-8', CORAL, 2.8), 3*wave, 4)
    elif name == 'drag':
        hold, mood, tilt, pitch, sweep = False, 'gasp', -6+5*wave, -5, 15
        rise, turn, gx, gy, spin = -5, 6*wave, 7-4*wave, 12, 13*wave
        feet = at(art['feet-l'], 5, 8, -23+13*wave, (44, 98))
        feet += at(art['feet-r'], -5, 8, 23+13*wave, (84, 98))
        arms = paw('left', 41-3*wave, 99, 37)+paw('right', 77-3*wave, 99, -45)
        fore = bubble(105, 38+5*wave, 4.5)
    elif name == 'walk':
        mood, gaze = 'smile', -1.2
        rise, tilt, turn, sweep = -8-2*abs(wave), -7+5*beat, -4*wave, 14+6*wave
        spin, gy = -7*wave, -1+beat
        # A waddle, with the toes of the supporting foot fixed at y=111.
        feet = ''
        for side in (-1, 1):
            x = 61+side*11-9*side*wave
            y = 104-6*max(0, side*beat)
            step = p('M-8 -9L8 -9L8 2Q6 9 -10 6Q-18 4 -8 -3Z', '944332', 2.5)
            step += p('M-9 0Q-4 -5 4 -4L5 1L-10 3Z', 'd17a56')
            step += line('M-8 4L-6 2M-3 5L-2 2', 'ffd48a', 1.6)
            feet += at(step, x, y-rise, 0)
    elif name == 'dance':
        hold, gem, mood, tilt = False, '', 'hum', -4+11*wave
        turn, sweep, rise = 7*wave, -10+13*beat, -3*abs(wave)
        leg_l, leg_r = 14+13*wave, -14+13*wave
        arms = paw('left', 29, 70+16*wave, -45)+paw('right', 87, 70-16*wave, 55)
        note = rim('M0 0V-14L8 -11', MINT, 2.4) + oval(-3, 0, 5, 3.8, MINT, 1.6)
        fore = at(note, 106, 37-7*wave, 12)+at(note, 20, 29+6*wave, -17, size=.75)
    elif name == 'eat':
        hold, mood, tilt = False, 'laugh' if lift > .85 else 'smile', -3+3*wave
        pitch, sweep = 5*lift, 6-9*wave
        gem = at(shell_treat(), 54, 87-14*lift, 3*wave) if t <= .5 else ''
        if .5 < t < 1:
            gem = at(p('M-10 -1Q-3 4 1 -2Q3 3 10 -2L6 7H-6Z', CORAL, 2), 54, 87-14*lift)
        arms = paw('left', 41, 89-14*lift, -25)+paw('right', 68, 88-14*lift, 25)
    elif name == 'special':
        hold, gem = False, ''
        amount = min(1, t*4, 4*(1-t))
        tilt, pitch, hx = -5+5*amount, -12*amount, amount
        sweep, turn = -20*amount, 0
        mood = 'hum' if .22 < t < .75 else ('laugh' if .75 <= t < .9 else 'idle')
        # Nori opens her paws and sends a curved stream of bubbles around the stone.
        fore = sea_stitch(t)
        arms = paw('left', 35-16*amount, 84-5*amount, -42*amount)
        arms += paw('right', 68+27*amount, 87-8*amount, 49*amount)
        if amount > .05:
            for i in range(3):
                a = 2*pi*(t+i/3)
                behind += bubble(62+49*cos(a), 55+42*sin(a), (4.5+i*.56)*amount)
    else:
        raise ValueError(name)

    if feet is None:
        feet = at(art['feet-l'], 0, 0, leg_l, (43, 101)) + at(art['feet-r'], 0, 0, leg_r, (85, 101))
    tail = at(art['tail'], 0, 0, sweep, (86, 89))
    head = at(art['head']+face(mood, gaze), hx, pitch, tilt, (58, 54))
    torso = art['body'] + art['shawl']
    if hold:
        gem += art['left-paw']+art['right-paw']
    prop = at(gem, gx, gy, spin, (51, 86))
    chest = at(torso+head, 0, 0, turn, (60, 89))
    body = tail+chest+feet+prop
    if name == 'special':
        body += arms+fore
    else:
        body += fore+arms
    return svg(behind + at(body, 0, rise), 160)


def request():
    clips = {}

    def clip(name, steps, ms, order=None, loop=True):
        if isinstance(steps, int):
            steps = [i/steps for i in range(steps)]
        clips[name] = dict(svg=[pose(name, t) for t in steps], ms=ms, loop=loop)
        if order:
            clips[name]['order'] = order

    clip('idle', range(5), [1200, 390, 440, 105, 620, 760], [0, 1, 2, 3, 4, 1])
    clip('thinking', 4, [510, 350, 600, 320])
    clip('working', 6, 155)
    clip('juggling', 12, 120)
    clip('sweeping', 8, 142)
    clip('notification', 4, [460, 550, 320, 610])
    clip('attention', [0, .21, .5, .79], [120, 140, 670, 145, 270], [0, 1, 2, 3, 0], False)
    clip('error', 4, [125, 165, 120, 195, 680], [0, 1, 2, 3, 0], False)
    clip('sleeping', 4, [820, 650, 850, 690])
    clip('waking', [0, .16, .36, .52, .71, 1], [190, 140, 165, 310, 170, 235], loop=False)
    for tap in ('tapLeft', 'tapRight'):
        clip(tap, [0, .21, .5, .8], [90, 100, 185, 125, 110], [0, 1, 2, 3, 0], False)
    clip('tickle', 6, 110, [0, 1, 2, 3, 4, 5, 0], False)
    clip('annoyed', 4, [120, 175, 150, 240, 410], [0, 1, 2, 3, 0], False)
    clip('drag', 6, 165)
    clip('walk', 8, 130)
    clip('dance', 8, 144)
    clip('eat', [0, .24, .4, .5, .61, .83, 1], [240, 115, 135, 160, 195, 150, 330], loop=False)
    clip('special', [i/14 for i in range(15)],
         [140, 180, 190, 130, 110, 115, 145, 155, 170, 170, 210, 180, 280, 180, 190], loop=False)

    return dict(id='domi-nori', name='Nori', width=160, height=160, scale=1, pixel_art=False,
                anchor={'x': 80, 'baseline': 140}, contentBox={'x': 19, 'y': 27, 'w': 126, 'h': 114},
                animations=clips, roam={'anim': 'walk', 'faces': 'left'}, apply=False,
                antigem=dict(emoji='🦦', tag='Tide-glass otter', treat='🐚',
                    about="Nori learned to mend tide glass by humming into it. Sometimes it hums back.",
                    special=dict(name='Sea Stitch', anim='special', emoji='🫧', line='Hold still, little crack.'),
                    moves=dict(dance='dance', eat='eat', special='special'),
                    motion=dict(bob=0, breathe=0, tilt=.13, squash=.12, spin=False, shadow=.18, size=1),
                    lines=dict(hello=['Come sit by the water.'], name=["I'm Nori. I patch things up for Domi."],
                               work=['Let me grind these leaves.'], waiting=['I hear {chat} in my shell. Can you answer?'],
                               done=['All done. How does it look?'], error=['Oh dear. I found a crack.'],
                               wake=['Was I humming in my sleep?'], nap=['Just floating for a bit.'],
                               bye=['See you at low tide.'], eat=['A shell biscuit! Did you bake it?'],
                               dance=['You know this tune?'])))


if __name__ == '__main__':
    json.dump(request(), sys.stdout, ensure_ascii=False)
