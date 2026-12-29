"""Draw Tavi's courier run and print a Domi Pets request."""
import json
from math import cos, sin, pi
import sys
from xml.etree import ElementTree as ET

from illustration import tavi, p, line, oval, dot, move, eye, blush, svg, INK, MILK

art = {g.attrib['id']: ET.tostring(g, encoding='unicode')
       for g in ET.fromstring('<g>' + tavi() + '</g>')}
GOLD, LILAC, SKY, PAPER, RED = 'ffca56', 'a695ff', '91f2f1', 'ffe39b', 'f35a48'


def at(shape, x=0, y=0, angle=0, pivot=(0, 0), sx=1, sy=1):
    a, b = pivot
    return move(shape, f'translate({x+a:.2f} {y+b:.2f}) rotate({angle:.2f}) '
                f'scale({sx:.3f} {sy:.3f}) translate({-a} {-b})')


def edged(d, color, w=2.2, edge=INK):
    return line(d, edge, w+2.8) + line(d, color, w)


def face(expression, gaze):
    if expression == 'wink':
        return art['grin']
    s = blush(62, 58, 'ff965d')
    s += p('M84 59Q85 56 93 59Q91 64 87 63Z', INK)
    for x, scale in ((72, 1.06), (97, .79)):
        if expression in ('doze', 'yawn'):
            s += line(f'M{x-5} 52q5 6 10 0', INK, 2.7)
        elif expression == 'laugh' or (expression == 'squint' and x == 72):
            s += line(f'M{x-5} 54q5-9 10 0', INK, 2.8)
        else:
            s += eye(x, 52, scale, '6186d3', 'affaff', gaze)
    if expression == 'huff':
        s += line('M64 43L79 49M92 49L101 45', INK, 3.4)
    elif expression == 'worry':
        s += line('M64 44Q73 44 77 39M92 41L100 45', '6c2833', 2.6)
    elif expression == 'hmm':
        s += line('M64 40Q69 35 76 40M92 46L100 44', '842533', 2.1)
    else:
        s += line('M64 43Q69 40 74 43M94 44L99 45', '842533', 1.7)
    if expression in ('laugh', 'squint', 'smile'):
        s += p('M79 62Q86 64 93 63Q84 76 79 62Z', '722643', 1.5)
        s += p('M82 66Q86 64 89 66Q86 69 82 66Z', 'ff98a1')
    elif expression in ('worry', 'huff'):
        s += line('M81 67Q85 62 91 66', INK, 2)
    elif expression in ('yawn', 'gasp'):
        s += oval(85, 66, 3.9, 3.6, 'a74249', 1.8)
    elif expression == 'hmm':
        s += oval(85, 65, 2.6, 2, INK)
    else:
        s += line('M80 63Q85 68 90 63', INK, 1.9)
    return s


def paw(x, y, left=False, grip=False):
    # Draw the forearm to the hand so held objects never float away from the wrist.
    shoulder = 54 if left else 82
    elbow = shoulder + (-8 if left else 8)
    arm = edged(f'M{shoulder} 84Q{elbow} 90 {x:.1f} {y:.1f}', 'ed5d34', 9.5)
    hand = oval(0, 0, 7.1, 6, '602945', 2)
    hand += line('M0 -4L1 -1M3 -3L4 0', 'd27e74', 1.4)
    return ('' if grip else arm) + at(hand, x, y, -25 if left else 25)


def letter(color, seal):
    s = p('M-15 -10H15V10H-15Z', color, 2.2)
    s += p('M-14 -9L0 2L14 -9Z', MILK, 1.6)
    s += line('M-13 8L-5 -1M13 8L5 -1', 'ac633b', 1.3)
    s += dot(0, 1, 4.3, seal, 1.45) + dot(-1, -.3, 1.25, MILK)
    return s


def glint(x, y, size, color=GOLD):
    return at(p('M0 -7L2 -2L6 0L2 2L0 7L-2 2L-6 0L-2 -2Z', color, 1.7),
              x, y, 0, sx=size, sy=size)


def kite(x, y, turn, fold, wave):
    # A fresh crease opens down the middle. Each panel has its own highlight.
    top = p('M0 -19L16 -3L0 20L-16 -3Z', '6748b3', 2.6)
    top += p('M0 -17L14 -3H0ZM0 -3V18L-14 -3Z', '55cede')
    top += p('M0 -17V-3H-14Z', PAPER)
    top += p('M2 0L12 -2L3 11Z', LILAC)
    top += line('M-14 -3H14M0 -16V17', INK, 1.6)
    top += line('M1 -14L11 -5M-10 -1L-4 8', MILK, 1.6)
    top += dot(0, -3, 3.1, GOLD, 1.4)
    tail = edged(f'M0 19Q{-6+wave:.1f} 27 0 31T{3+wave:.1f} 42', GOLD, 1.6)
    tail += p('M-8 25L-3 27L2 24L3 31L-2 29L-7 32Z', RED, 1.5)
    tail += p('M-4 34L1 36L6 33L7 39L2 38L-3 41Z', SKY, 1.5)
    return at(at(tail, 0, 0, -36, (0, 19))+top, x, y, turn, sx=fold, sy=.6+.4*fold)


def curled_tail():
    s = p('M28 73C10 80 11 108 44 111Q70 114 90 104L88 109Q104 107 113 94'
          'Q96 99 82 87Q71 85 53 91Q30 93 28 73Z', 'bd3f38', 2.6)
    s += p('M20 88Q32 101 58 94L82 96L73 106Q24 114 20 88Z', 'fb7639')
    s += p('M60 91L72 95L68 89Q84 86 91 94L108 96L96 103L90 102L92 106L67 109L74 103L62 104L68 99Z', 'ffe1a2')
    s += p('M74 91Q84 89 90 95L106 97L93 100L80 97L80 101Z', MILK)
    return s + line('M28 97L38 102M44 103L54 102', GOLD, 2)


def pose(name, t):
    wave, beat, lift = sin(2*pi*t), cos(2*pi*t), sin(pi*t)
    dx = dy = rise = roll = pitch = tilt = fold = 0
    wag = flutter = kick = swing = droop = 0
    gaze, mood = .8, 'wink'
    holding = art['letter']
    front = back = near = fore = ''
    feet = None
    arm = None

    if name == 'idle':
        wag = [0, 6, 11, 4, 0][t]
        flutter = [0, -7, -3, 4, -2][t]
        droop = [0, 0, 8, 13, 4][t]
        tilt = [0, -2, 0, 2, 1][t]
        swing = [0, 4, 7, 5, 3][t]
        mood = ['wink', 'smile', 'smile', 'doze', 'wink'][t]
    elif name == 'thinking':
        holding, mood, gaze = '', 'hmm', -1.4
        droop, tilt, dx, dy = 19+6*wave, -11+3*wave, -4, 2
        wag, flutter, kick = 15+7*wave, -18, -8
        arm = paw(84+wave, 71+wave)
        near = paw(66, 88, True)
        for i in range(3):
            back += dot(18+5*i, 28-9*i, 2.4+i+.6*sin(2*pi*t+i), SKY, 1.9)
    elif name == 'working':
        holding, mood = '', 'focus'
        tilt, pitch, droop, wag = 7+4*beat, 2+2*beat, 28, 9-5*beat
        swing, dx, dy, flutter = 0, 0, 3+beat, -8+7*beat
        kick = -10
        sheet = p('M51 92H112L119 105H54Z', PAPER, 2.4)
        sheet += p('M53 93H110L114 100H58Z', MILK)
        sheet += line('M61 96H77M65 100H74', 'b76d38', 1.7)
        sheet += oval(97, 99, 10, 3.7, RED, 1.3)
        press = 5*beat-5
        stamp = p('M93 93V87Q84 81 89 76Q95 71 103 75Q110 81 101 87V93Z', '844438', 2.2)
        stamp += line('M92 78Q96 75 100 78', GOLD, 2)
        stamp += p('M87 90H107L109 97H85Z', GOLD, 2.1)
        stamp += line('M88 96H106', RED, 2.3)
        arm = sheet + at(stamp, 3, press) + paw(94, 87+press)
        arm += paw(57, 92, True)
        if beat > .8:
            arm += edged('M110 90L114 85M114 95L118 93', GOLD)
    elif name == 'juggling':
        holding, mood, gaze = '', 'smile', -wave
        droop, tilt, pitch, flutter = 35, -4+4*wave, 4, -28
        wag, kick = 10+7*wave, -9
        left = 74+6*wave
        right = 74-6*wave
        arm = paw(37, left, True) + paw(100, right)
        # Three letters travel up the outside of each paw, then over the ears.
        for i, color in enumerate((PAPER, SKY, LILAC)):
            a = 2*pi*(t+i/3)
            x, y = 67+44*cos(a), 46+34*sin(a)
            token = at(letter(color, RED), x, y, 19*sin(a*2), sx=.68, sy=.68)
            if y < 58:
                back += token
            else:
                front += token
    elif name == 'sweeping':
        holding, mood, gaze = '', 'focus', 1.4
        droop, tilt, pitch, roll, wag = 19, 10+4*wave, 6, 2*wave, 13+6*wave
        flutter, kick = -24, -11
        broom = edged('M91 66L96 100', 'dc8442', 3.6)
        broom += p('M88 91H100L112 109L84 111Z', GOLD, 2.2)
        broom += line('M92 99L90 107M97 98L99 106M101 100L105 106', 'b35c2b', 1.6)
        broom += p('M87 90L100 88L102 94L87 96Z', LILAC, 2)
        arm = at(broom, 0, -2, 15*wave, (94, 80)) + paw(94, 80)
        near = paw(77, 88, True)
        front = at(p('M-5 3L-3 -4L5 -1L2 3Z', PAPER, 1.6), 113-3*wave, 105-4*abs(beat), 58*beat)
        front += dot(106-5*wave, 110, 2, GOLD, 1.3)
    elif name == 'notification':
        holding, mood, gaze = '', 'hmm', -.5
        tilt, dx, droop, wag, kick = -8+3*wave, -5, 15+4*wave, 14-4*wave, -11
        flutter = -17
        fore = at(letter(PAPER, RED), 78, 86-3*wave, -6+3*wave, sx=1.43, sy=1.43)
        arm = paw(98, 85-2*wave, grip=True)+paw(58, 88-3*wave, True, grip=True)
        front += edged('M107 69l4-7M113 74l7-3', GOLD, 2.4)
    elif name == 'attention':
        holding, mood = '', 'laugh'
        tilt, droop, rise, kick, wag = -7*lift, 18, -8*lift, 28*lift, 13+7*lift
        flutter = 8*lift
        arm = paw(101+6*lift, 78-28*lift) + paw(44-13*lift, 82-29*lift, True)
        front = edged('M91 82l7 6l15-17', '89f3b3', 4.5)
        if lift > 0:
            front += glint(18, 49-20*lift, .9*lift) + glint(116, 52-23*lift, lift)
    elif name == 'error':
        holding, mood, gaze = '', 'worry', -1
        droop, tilt, pitch, dx, dy, kick = 45, 5, 6, -3+2*wave, 4, -8
        wag, flutter = -13, -30
        arm = paw(59, 86, True, grip=True) + paw(102, 86, grip=True)
        fore = at(p('M59 76H78L73 82L79 86L72 96H59Z', PAPER, 2)
                  + p('M85 76H102V96H79L87 86L81 82Z', MILK, 2)
                  + line('M62 78L74 86M99 78L88 86', 'ae5337', 2.2), 0, 1, 0)
        front += at(edged('M101 13L114 28M115 14L100 28', RED, 4.7), 0, wave*3)
    elif name in ('sleeping', 'waking'):
        # Fold into the crook of the brush. The ears perk up before the paws do.
        rest = 1 if name == 'sleeping' else 1-t
        holding = ''
        pitch, tilt = 11*rest, 11*rest
        droop, wag, flutter = 53*rest, -21*rest, -30*rest
        dx, dy, kick, swing = -6*rest, 10*rest, 16*rest, 35*rest
        mood = 'doze' if rest > .65 else ('yawn' if rest > .12 else 'smile')
        if name == 'sleeping':
            pitch += 1.3*wave
            front = at(edged('M92 37h9l-9 10h10M102 20h12l-12 13h13', MILK), 0, wave*2)
        else:
            arm = paw(96+12*lift, 81-30*lift) + paw(48-20*lift, 83-28*lift, True)
        if rest > .45:
            front += at(curled_tail(), -4*(1-rest), -1, -13*(1-rest), (32, 92))
    elif name in ('tapLeft', 'tapRight'):
        side = 1 if name == 'tapLeft' else -1
        tilt, dx, pitch, droop = side*12*lift, 1*side*lift, 4*lift, 22*lift
        wag, flutter, kick = 14*lift, 7*side*lift, 26*lift
        swing = (38 if side == 1 else 11)*lift
        holding = at(art['letter'], -3*lift, 0, -12*lift, (97, 73), sx=1-.32*lift)
        if lift > .05:
            mood = 'squint' if side == 1 else 'wink'
            front = glint(24 if side == 1 else 111, 37-11*lift, lift, SKY)
    elif name == 'tickle':
        holding, mood = '', 'laugh'
        tilt, pitch, droop, rise = 8*wave, 3-abs(wave), 21-4*beat, -4*abs(wave)
        kick, wag, flutter = 12-14*wave, 9+7*beat, -16+6*wave
        arm = paw(69, 73+5*wave, True)+paw(90, 73-5*wave)
        front = at(edged('M109 81l6-5M110 87l8 1M32 69l-5-5M29 75h-6', GOLD), 0, 4*wave)
    elif name == 'annoyed':
        holding, mood, gaze = '', 'huff', -1.5
        tilt, dx, droop, wag, flutter, kick = -7, -3, 41, 17+11*wave, -26, -10
        arm = paw(67, 88) + paw(84, 84, True)
        front = at(edged('M27 18q5 4 9 0M27 26q5-4 9 0M25 16q4-5 0-9M38 16q-4-5 0-9', RED, 2.8), wave*3, 4)
    elif name == 'drag':
        holding, mood = '', 'gasp'
        droop, pitch, tilt, flutter = 13, -2, -3+4*wave, -37
        wag, kick, roll, rise = -24+6*beat, -30+12*wave, 5*wave, -2
        feet = at(art['leg'], 0, 4, -9*wave, (68, 90)) + at(art['kick'], 0, 2, kick, (58, 89))
        arm = paw(104, 70+5*wave) + paw(36, 71-5*wave, True)
    elif name == 'walk':
        mood = 'smile'
        dy, tilt, droop, wag, flutter = -2*abs(wave), 4+2*beat, 15, 10+8*wave, -14+7*wave
        swing = 18+16*wave
        holding = at(art['letter'], -2, 0, -6, (97, 73), sx=.8)
        # Keep the stance boot on the ground, then bend the other knee through the pass.
        feet = ''
        for side in (-1, 1):
            step = side*wave
            bend = max(0, side*beat)
            feet += at(art['leg'], -7+14*step, -8*bend, -18*bend, (75, 110))
    elif name == 'dance':
        holding, mood = '', 'laugh'
        droop, tilt, dx, rise, wag = 21, 9*wave, 4*wave, -4*abs(wave), 15+11*wave
        flutter, kick = 13*wave, 12+27*wave
        arm = paw(102, 71+18*wave)+paw(36, 71-18*wave, True)
        front = at(glint(23, 29, .83)+glint(114, 84, .7, SKY), 0, 5*wave, 0)
    elif name == 'eat':
        holding, mood = '', 'laugh' if lift > .8 else 'focus'
        droop, tilt, pitch, wag, kick = 16, 5*lift, 5*lift, 9+6*wave, -9
        apple = p('M0 -8C-15 -16 -16 5 -7 10Q-3 12 0 10Q9 15 13 0Q14 -12 0 -8Z', RED, 2.2)
        apple += p('M-1 -8Q-1 -17 9 -15Q6 -8 -1 -8Z', '9cd97b', 1.7)
        apple += line('M-8 -3Q-8 -6 -5 -6', MILK, 2.2)
        if t > .5:
            apple = p('M-9 -4Q-6 1 0 -3Q4 2 10 -4Q10 15 0 10Q-9 13 -9 -4Z', RED, 2.1)
            apple += p('M-7 -1Q-5 1 0 -1Q4 2 8 -1Q2 5 -7 -1Z', PAPER)
        if t < 1:
            fore = at(apple, 82, 85-13*lift, 8*wave)
        arm = paw(71, 89-13*lift, True, grip=True)+paw(92, 87-13*lift, grip=True)
    elif name == 'special':
        # Anticipate low, then snap the brush up. Wind turns the folded letter into a kite.
        pull = min(1, t*4, (1-t)*4)
        snap = sin(pi*min(1, t*2.7))
        dx, dy, tilt, pitch = -11*pull, 5*snap, -10*pull, 4*snap
        droop, wag, flutter, kick = 27*pull, -31*snap+20*pull, 10*pull, 17*pull
        mood = 'smile' if pull > .1 else 'wink'
        if .1 < t < .88:
            wind = 'M23 74C5 42 45 16 56 39Q60 51 43 49M22 60Q20 31 46 26'
            back += edged(wind, SKY, 2.4, '534378')
            front += at(edged('M17 77Q34 100 76 96Q110 94 111 83M25 95Q51 108 86 102', SKY, 2.5, '534378'),
                        0, 4*wave)
        if .2 <= t <= .85:
            holding = ''
            open_fold = min(1, (t-.14)*5, (.91-t)*5)
            x, y = 105+1.5*wave, 60-31*open_fold+3*beat
            hand_x = 95
            hand_y = 78-5*open_fold
            front += edged(f'M{hand_x+dx:.1f} {hand_y+dy:.1f} Q{x-8:.1f} 47 {x:.1f} {y:.1f}', PAPER, 1.55)
            front += kite(x, y, 8+12*wave, open_fold, 4*beat)
            arm = paw(hand_x, hand_y)
            front += glint(84, y-8, .78*open_fold, SKY)
    else:
        raise ValueError(name)

    # Only the torso rocks above the hips. The feet stay on the y=111 baseline.
    if feet is None:
        feet = art['leg'] + at(art['kick'], 0, 0, kick, (58, 90))
    tail = at(art['tail'], 0, max(0, -dy), wag, (57, 85),
              sx=1-min(.42, max(0, -wag*.016)+max(0, -dx*.024)))
    if name == 'sleeping' or (name == 'waking' and t < .55):
        tail = ''
    scarf = at(art['scarf'], 0, 0, flutter, (62, 68))
    body = art['coat'] + art['satchel']
    ears = at(art['near-ear'], 0, 0, -droop, (57, 41))
    ears += at(art['far-ear'], 0, 0, droop*.86, (91, 38))
    head = at(ears+art['head']+face(mood, gaze), 0, pitch, tilt, (75, 62))
    if arm is None:
        arm = at(art['arm']+holding, 0, 0, swing, (82, 84))
    upper = body+art['clasp']+head if pitch > 6 else body+head+art['clasp']
    torso = at(upper+near+fore+arm, 0, 0, roll, (66, 90))
    full = feet + at(tail+scarf+torso, dx, dy)
    return svg(back + at(full, 0, rise) + front, 160)


def request():
    clips = {}

    def clip(name, steps, ms, order=None, loop=True):
        if isinstance(steps, int):
            steps = [i/steps for i in range(steps)]
        clips[name] = dict(svg=[pose(name, t) for t in steps], ms=ms, loop=loop)
        if order:
            clips[name]['order'] = order

    clip('idle', range(5), [1180, 570, 420, 105, 460, 810], [0, 1, 2, 3, 4, 1])
    clip('thinking', 4, [520, 360, 590, 240])
    clip('working', 6, [260, 125, 145, 215, 145, 105])
    clip('juggling', 12, 114)
    clip('sweeping', 8, 138)
    clip('notification', 4, [600, 360, 490, 300])
    clip('attention', [0, .25, .5, .75, 1], [110, 145, 610, 180, 230], loop=False)
    clip('error', 4, [170, 130, 140, 190, 620], [0, 1, 2, 3, 0], False)
    clip('sleeping', 4, [870, 650, 990, 750])
    clip('waking', [0, .18, .35, .58, .76, 1], [190, 140, 100, 280, 170, 180], loop=False)
    for tap in ('tapLeft', 'tapRight'):
        clip(tap, [0, .25, .5, .78], [80, 100, 210, 115, 100], [0, 1, 2, 3, 0], False)
    clip('tickle', 6, 108, [0, 1, 2, 3, 4, 5, 0], False)
    clip('annoyed', 4, [125, 165, 120, 215, 425], [0, 1, 2, 3, 0], False)
    clip('drag', 6, 158)
    clip('walk', 8, 116)
    clip('dance', 8, 138)
    clip('eat', [0, .2, .38, .5, .62, .8, 1], [320, 125, 100, 190, 175, 120, 350], loop=False)
    clip('special', [i/12 for i in range(13)],
         [160, 125, 120, 115, 130, 185, 260, 190, 185, 155, 140, 120, 200], loop=False)

    return dict(id='domi-tavi', name='Tavi', width=160, height=160, scale=1, pixel_art=False,
                anchor={'x': 80, 'baseline': 139}, contentBox={'x': 5, 'y': 10, 'w': 147, 'h': 130},
                animations=clips, roam={'anim': 'walk', 'faces': 'right'}, apply=False,
                antigem=dict(emoji='🦊', tag='Storm-kite fox', treat='🍎',
                    about="Tavi carries Domi's mail. One pocket in that satchel is just for apple cores.",
                    special=dict(name='Tailwind', anim='special', emoji='🪁', line='Hold the string. Here comes a gust!'),
                    moves=dict(dance='dance', eat='eat', special='special'),
                    motion=dict(bob=0, breathe=0, tilt=.15, squash=.13, spin=False, shadow=.18, size=1),
                    lines=dict(hello=['Did I beat the rain?'], name=["Tavi. I run the mail route for Domi."],
                               work=['Where did I put that stamp?'], waiting=['Letter from {chat}. Sign here?'],
                               done=['Delivered! Still dry.'], error=['Oh, the envelope tore.'],
                               wake=['Was that thunder?'], nap=['Wake me before the next pickup.'],
                               bye=['See you on my next round.'], eat=['Mind if I take one for the road?'],
                               dance=['Left paw, right paw, mind the tail.'])))


if __name__ == '__main__':
    json.dump(request(), sys.stdout, ensure_ascii=False)
