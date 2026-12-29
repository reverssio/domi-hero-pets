"""Ochre the compass hoopoe. The bill points right in a 128-unit square."""

from math import cos, radians, sin

INK = '291e33'
MILK = 'fff9df'


def paint(c):
    return 'none' if not c else '#' + c


def element(kind, attr, c=None, w=0, ink=INK):
    border = f' stroke="#{ink}" stroke-width="{w}"' if w else ''
    return f'<{kind} {attr} fill="{paint(c)}"{border}/>'


def p(d, c=None, w=0, ink=INK):
    return element('path', f'd="{d}"', c, w, ink)


def line(d, ink=INK, w=1.5):
    return p(d, None, w, ink)


def oval(x, y, a, b, c, w=0, ink=INK):
    return element('ellipse', f'cx="{x}" cy="{y}" rx="{a}" ry="{b}"', c, w, ink)


def dot(x, y, a, c, w=0, ink=INK):
    return oval(x, y, a, a, c, w, ink)


def move(art, transform):
    return f'<g transform="{transform}">{art}</g>'


def place(art, x=0, y=0, angle=0, pivot=(0, 0), scale=1):
    a,b = pivot
    return move(art, f'translate({x+a:.2f} {y+b:.2f}) rotate({angle:.2f}) '
                     f'scale({scale:.3f}) translate({-a} {-b})')


def rotate_point(x, y, angle, cx, cy):
    a = radians(angle)
    return (cx + (x-cx)*cos(a) - (y-cy)*sin(a),
            cy + (x-cx)*sin(a) + (y-cy)*cos(a))


def eye(x, y, r=1, iris='639e98', gleam='ceffe4', gaze=0):
    # Each iris has a crescent of reflected light beneath a dark pupil.
    art = oval(0, .4, 6.3, 7.6, INK)
    art += oval(0, 1.1, 5, 5.6, iris)
    art += oval(gaze, -.7, 4.7, 5.4, '251c32')
    art += p('M-3 4 Q-.6 6.4 3.5 4.2 Q.4 8 -3 4', gleam)
    art += dot(-2, -2.5, 2.1, 'ffffff') + dot(2.4, .5, .85, MILK)
    return move(art, f'translate({x} {y}) scale({r})')


def blush(x, y, c='f69b82'):
    return oval(x, y, 4.8, 2.4, c) + line(f'M{x-2} {y+.6}l1-1.4m1.4 1.4l1-1.4', MILK, .8)


def svg(art, size=160):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            'viewBox="0 0 128 128" stroke-linecap="round" stroke-linejoin="round">\n' + art + '</svg>\n')


# Each feather hinges at the same point under the orange crown.
feather = p('M59 52 Q56 39 53 23 Q50 8 58 7 Q66 6 65 22 L64 50Z','e68a49',2.2)
feather += p('M53 14 Q54 6 60 7 Q65 8 65 15 L59 18Z','342338')
feather += p('M54 16L59 19L64 16L64 21L59 23L54 21Z','fff2b3')
feather += line('M59 23L62 42','ffbe59',1.6)

tail = p('M35 76 Q11 72 8 87L18 87L9 97Q24 103 46 91Z','362640',2.4)
tail += p('M12 86L23 78L29 81L19 88ZM14 96L22 88L31 90L24 97Z','fcdfbc')

foot = p('M46 93L49 104Q35 109 45 111L59 111Q64 106 55 103L55 94Z','df7934',2.1)
foot += line('M44 108L52 106','ffce83',1.2)

torso = p('M39 56C16 81 30 104 58 104Q87 109 91 85L82 59Z','ae4f3f',2.5)
torso += p('M52 74Q87 49 87 84Q82 107 60 101Q46 96 52 74','ffe5ad')
torso += p('M55 83L65 91L72 86L83 90L76 98L65 95L58 97Z','fbb05b')

head = p('M33 48C32 30 77 18 90 43L97 45L92 50Q98 77 65 76Q39 76 27 62L32 58L25 55Z','e5853d',2.6)
head += p('M36 48C42 29 76 26 87 44Q70 35 62 49Q45 40 36 48','ffc666')
head += p('M37 56Q39 41 58 46Q70 51 72 67Q57 76 35 62L41 62Z','ffe8b7')

bill = p('M69 57Q73 53 79 55Q107 57 117 82Q99 68 76 66L68 62Z','382238',2)
bill += p('M71 58Q79 52 99 64Q91 60 73 61Z','f0a153')
bill += line('M73 62Q89 62 107 72','f4b760',1.2)

wing = p('M44 70Q22 64 25 82Q25 91 34 90Q31 97 42 96Q58 96 68 83L59 74Z','422d52',2.5)
wing += p('M31 70Q44 65 58 76L54 85L40 79L29 81Z','735685')
wing += p('M26 78Q43 71 58 83L54 87Q43 78 28 84ZM34 90Q44 81 53 89L47 93Q42 89 34 94Z','ffeeca')

scarf = p('M34 64Q57 74 82 68L83 76Q50 87 32 70Z','417b95',2.2)
scarf += line('M37 69Q61 79 78 72','84dccb',1.8)

glass = dot(74,84,14,'ac583d',2.4)+dot(74,84,11.2,'fcc95d',1.2)+dot(74,84,8.7,'265367',1.2)

needle = p('M69 90L72 82L80 77L76 86Z','fff3c6')+p('M80 77L76 86L72 82Z','f77950')
glass += line('M66 81Q67 76 73 76','7fddda',1.5)


def compass(bearing=0, broken=False):
    face = glass
    if broken:
        face += line('M76 77L72 83L77 85L71 91','ff755c',2.6)
    else:
        face += place(needle, angle=bearing, pivot=(74,84))
        face += dot(74,84,1.8,'ef984b')
    return face


def crest(sweep, spread):
    return ''.join(place(feather, angle=-15+sweep+22*i*spread, pivot=(62,49))
                   for i in range(-2,3))


def face(look, gaze, gape):
    plumage = head + blush(44,61)
    for i,(x,y,r,iris,gleam) in enumerate(((54,54,1.14,'6c5396','fec5d9'),
                                          (84,53,.77,'70497e','efabe0'))):
        shut = look == 'shut' or (look == 'peek' and i == 1)
        smile = look == 'laugh' or look == ('winkL','winkR')[i]
        if shut or smile:
            pupil = line('M-6 0Q0 6 6 0' if shut else 'M-6 1Q0 -8 6 1', INK, 2.8)
            plumage += place(pupil,x,y,scale=r)
        else:
            plumage += eye(x,y,r,iris,gleam,gaze)
    if look == 'angry':
        plumage += line('M44 44L62 52M89 45L79 50',INK,3.8)
    elif look == 'worried':
        plumage += line('M45 45Q54 44 58 38M81 40Q84 44 89 45','823336',2.5)
    else:
        plumage += line('M46 43Q51 39 57 41','8c393a',1.9)
    if gape > 0:
        # The top mandible lifts off a lower one hinged by the cheek.
        plumage += p('M70 59Q89 56 113 82Q88 69 74 67Z','aa384f',2)
        plumage += p('M72 61Q80 57 95 71L74 65Z','ffac88')
        plumage += line('M73 66Q92 71 113 82',INK,3.5)
    return plumage + place(bill,angle=-gape,pivot=(72,60))


# A fan of barred flight feathers unfolds from behind the shoulder.
flight = p('M53 78Q32 82 9 60C4 72 10 82 18 83Q10 93 27 94Q25 102 42 99Q52 94 54 87Z','422d52',2.4)
flight += p('M51 80Q32 85 13 67Q18 81 35 85L47 89L53 85Z','735685')
flight += p('M11 66Q19 75 28 76L23 84Q12 78 11 66ZM19 84L24 85L32 88L29 94Q15 91 19 84ZM32 93L37 93L40 97L33 98Z','ffeeca')
flight += line('M27 85Q38 89 43 88M31 93L42 93','2c1d36',1.9)

letter = p('M-26 0H5V22H-26Z','ffcd7a',2.2)
letter += p('M-26 22L-10 9L5 22Z','fff0ba',1.25)
letter += p('M-26 0L-10 13L5 0Z',MILK,1.7)
letter += dot(-10,12,4.5,'e95b54',1.5) + dot(-11,11,1.5,MILK)

chart = p('M48 78L70 83L93 78L118 85L113 110L87 104L63 110L43 105Z','d19b55',2.3)
chart += p('M50 80L70 85L92 80L115 86L112 107L86 102L63 107L46 103Z','ffefb5')
chart += p('M70 84L92 80L86 102L63 108Z','f7c073')
chart += line('M63 108L70 84M86 102L92 80','9a502c',1.5)
chart += line('M90 84Q83 91 76 89T53 99','499c9d',3.5)
chart += p('M73 100L80 92L85 98Z','c95139',1.4)

broom = line('M5 -16L-8 18',INK,6) + line('M5 -16L-8 18','c87540',2.7)
broom += p('M-13 13L-2 15L0 30L-27 30Z','e19a3e',2.2)
broom += p('M-12 15L-6 17L-13 28L-22 28Z','ffdb6d')
broom += line('M-11 21L-17 29M-6 22L-9 29','a04a3a',1.6)
broom += p('M-13 12L-1 15L-3 20L-16 17Z','65c9bb',1.9)

berry = dot(0,0,7.6,'a92546',1.9)+dot(-1,-1,5.9,'ec5058')+dot(-3,-3,1.9,'ffdfca')
berry += p('M1 -5Q1 -13 10 -11Q8 -4 1 -5Z','a4d467',1.4)


def star(x,y,scale,color):
    art = p('M0 -9L3 -3L9 0L3 3L0 9L-3 3L-9 0L-3 -3Z',color,1.8)
    art += p('M0 -5L1 0L0 5L-1 0Z',MILK)
    return place(art,x,y,scale=scale)
