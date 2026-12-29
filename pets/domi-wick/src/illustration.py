"""Wick the lantern moth. All components are paths in a 128-unit coordinate system."""

from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent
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


def group(name, art, transform=''):
    label = f' id="{name}"' if name else ''
    tf = f' transform="{transform}"' if transform else ''
    return f'<g{label}{tf}>{art}</g>\n'


def move(art, transform):
    return group('', art, transform)


def mirror(art):
    return move(art, 'translate(128 0) scale(-1 1)')


def pair(name, art):
    return group(name + '-l', art) + group(name + '-r', mirror(art))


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


def svg(art, size=128):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            'viewBox="0 0 128 128" stroke-linecap="round" stroke-linejoin="round">\n' + art + '</svg>\n')


def wick_wings():
    hind = p('M49 60C29 60 9 77 12 89Q13 96 21 94C24 101 20 106 16 109Q27 113 36 99Q50 101 55 74Z','19435a',2.4)
    hind += p('M47 66Q20 70 15 86Q16 91 24 88Q29 98 37 94Q47 92 50 78Z','28968a')
    hind += p('M48 66Q22 69 15 86Q23 81 33 81Q25 85 30 91C34 94 49 82 48 66','87e7bb')
    hind += p('M33 90Q32 99 23 105Q28 99 27 93Z','f3be56')
    hind += line('M21 84Q28 78 41 76M31 89Q38 79 45 74','145367',1.5)
    hind += dot(20,87,1.9,'ffed9a') + dot(35,89,2.2,'ffed9a')
    wing = p('M53 58C43 33 24 23 11 28Q3 34 12 51Q9 60 18 65Q18 74 31 73Q44 76 53 68Z','19344b',2.5)
    wing += p('M49 58C40 42 25 30 14 32Q10 35 16 47Q14 57 23 59Q20 69 34 68Q44 70 50 65Z','177a7f')
    wing += p('M50 58C42 43 26 31 14 32Q10 35 16 47C20 37 34 47 50 58','79e2bf')
    wing += p('M13 32Q26 29 42 48Q24 35 16 37Z','d4f7c3')
    wing += p('M48 63Q32 47 20 52Q19 57 25 59Q25 67 35 64Z','60d3ac')
    wing += line('M16 47Q27 41 46 59M23 59Q31 56 44 61M34 68Q36 64 45 63','163d54',1.6)
    wing += oval(26,50,8.1,9.1,'143848',1.4) + oval(26,49.5,6.6,7.6,'e18b49')
    wing += p('M26 43Q33 50 26 56Q19 51 26 43','fff09c',1.2,'7c503c')
    wing += p('M26 45L27.4 50L26 53L24 50Z','fffde6')
    wing += dot(16,38,1.6,MILK) + dot(18,42,1,'ffcb4f') + dot(28,63,1.9,'ffda73') + dot(33,64,1,'ffda73')
    wing += line('M14 55Q15 61 19 62M22 67Q23 70 27 70','eab05c',1.6)
    return pair('hindwing',hind) + pair('forewing',wing)


def wick_plumes():
    plume = line('M54 40Q50 21 37 14',INK,2.8)
    plume += p('M50 30Q31 26 32 11Q41 10 45 18L46 15Q53 21 50 30Z','d78345',2.1)
    plume += p('M49 28Q46 17 35 13Q35 20 49 28Z','ffe890')
    plume += line('M48 28L39 18M43 23L37 22','8d4536',1.15)
    return pair('plume',plume)


def wick_face():
    head = p('M40 52Q36 47 39 43L42 45Q42 35 56 33L53 29Q60 28 64 31Q69 27 75 30L72 33Q86 35 86 45L89 43Q92 47 88 52L92 57L87 58L89 62Q84 70 64 70Q44 70 39 62L41 58L36 57Z','e5a865',2.35)
    head += p('M40 53Q41 38 57 35L56 31Q64 35 70 31L69 35Q86 37 88 53L83 52Q85 62 64 67Q43 62 45 52Z','fff3be')
    head += p('M42 56Q43 45 50 42Q57 40 64 51Q71 40 78 42Q85 45 86 56L89 58L84 58L85 62Q64 73 43 62L44 58L39 58Z','fffbe3')
    head += p('M56 35Q64 42 72 35L64 48Z','ecb660') + p('M64 36L67 40L64 44L61 40Z','fffde5')
    head += line('M47 44Q50 41 54 42M74 42Q78 41 81 44','995434',1.55)
    return group('face',head)


def wick_eyes():
    art = eye(52,52,1.02,'24a18d','b5ffe0') + eye(76,52,1.02,'24a18d','b5ffe0')
    art += pair('lash',p('M48 48Q44 49 43 45Q43 51 47 52Z',INK))
    return group('eyes',art)


def wick_body():
    leg = p('M52 92Q45 100 48 107Q53 113 59 105L61 97Z','283c50',2.3)
    leg += p('M49 104Q54 101 57 104Q51 111 49 104Z','61b8a2')
    body = p('M45 78Q44 101 64 105Q84 101 83 78Q65 63 45 78Z','3c3042',2.3)
    body += p('M48 82Q53 92 64 82Q75 92 80 82L79 89Q69 97 64 90Q59 97 49 89Z','cb7648')
    body += p('M51 94Q61 99 64 94Q67 99 77 94Q64 109 51 94Z','ffca55')
    collar = p('M45 58Q35 59 37 69L33 72L42 74L42 79L49 77L54 82L64 78L74 82L79 77L86 79L86 74L95 72L91 69Q93 59 83 58Z','dd8e4b',2.2)
    collar += p('M41 64L39 69L45 68L45 74L52 72L55 78L64 74L73 78L76 72L83 74L83 68L89 69L85 64Z','ffde83')
    collar += p('M45 65L49 70L55 68L58 73L64 69L70 73L73 68L79 70L83 65Z',MILK)
    return pair('leg',leg) + group('body',body) + group('ruff',collar)


def wick_lamp():
    lamp = line('M58 81V77C58 69 70 69 70 77V81',INK,3.2)
    lamp += line('M58 80V77C58 69 70 69 70 77V80','fabe4a',1.15)
    lamp += p('M52 82L58 78H70L76 82L73 96L69 100H59L55 96Z','ffbd3a',2.25)
    lamp += p('M54 84H74L71 95L64 98L57 95Z','ffe55e')
    lamp += p('M60 82H68L67 95L64 97L61 95Z','fff49e')
    lamp += p('M64 82L68 90L64 95L60 90Z','fffde6')
    lamp += line('M57 82L59 96M71 82L69 96','be6730',1.4)
    lamp += p('M51 82L57 77H71L77 82L64 84Z','975132',1.9)
    lamp += p('M55 81L59 78H67L63 82Z','ffe79b')
    lamp += p('M55 96Q64 99 73 96L70 101L64 103L58 101Z','af5531',1.8)
    lamp += line('M59 99L64 100L68 99','ffde7e',1.5)
    return group('lamp',lamp)


def wick_arms():
    arm = p('M45 75Q35 83 46 89L54 88L53 80Z','196e6e',2.2)
    arm += p('M45 77Q40 82 43 84L48 82Z','84d5ae')
    arm += p('M50 79Q54 78 56 83L55 85Q56 90 50 90Q43 86 50 79Z','ffca75',1.8)
    arm += p('M50 81Q54 81 54 85L49 86Z',MILK)
    return pair('arm',arm)


def wick():
    cheeks = pair('cheek',blush(45,59,'f7ac79'))
    smile = line('M60 59Q64 64 68 59',INK,1.9)
    return (wick_wings()+wick_body()+wick_plumes()+wick_face()+cheeks+wick_eyes()
            +group('mouth',smile)+wick_lamp()+wick_arms())
