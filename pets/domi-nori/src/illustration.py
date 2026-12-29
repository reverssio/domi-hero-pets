"""Nori the tide-glass otter. Each drawing uses a 128-unit grid."""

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


def nori_tail():
    tail = p('M79 78Q102 90 108 68C125 77 113 101 88 102Q70 98 79 78Z','6a3441',2.5)
    tail += p('M90 85Q103 87 109 72Q118 86 96 96Z','ad5841')
    tail += p('M91 82C106 73 91 64 98 54Q105 47 112 57Q105 54 105 60C121 66 115 81 107 85L109 78Q102 85 91 82Z','157995',2.15)
    tail += p('M96 80Q107 71 102 62Q110 60 112 72L108 69L107 75Z','56dfdb')
    tail += p('M101 79Q107 75 105 67Q109 75 101 79Z','e4ffeb')
    return group('tail',tail)


def nori_face():
    left = oval(29,38,9.6,9.5,'89423d',2.3)+dot(29,39,6,'ed9279',1.2)
    right = oval(87,34,10,9.5,'a8553f',2.3)+dot(87,35,6,'ef9071',1.3)
    fur = p('M24 56Q24 32 52 28L48 23Q55 23 60 28L64 24L67 29Q90 29 95 52Q99 68 83 75Q61 86 37 75Q20 71 24 56Z','86403c',2.55)
    fur += p('M26 55Q28 34 56 30L53 26L60 31L64 27L65 32Q91 33 92 55Q73 74 44 69Z','bd6645')
    fur += p('M34 42Q42 33 57 33L48 36L51 37Z','f6a653')
    muzzle = p('M26 54C34 48 40 53 49 55C57 49 66 50 73 54Q81 47 91 55Q96 74 67 77Q24 79 26 54Z','f9be75')
    muzzle += p('M31 63Q34 54 48 60Q57 49 68 59Q81 55 84 64Q79 73 64 74L49 74Q36 73 31 63Z','fff0c1')
    muzzle += p('M42 63C39 55 51 53 55 57C63 51 73 55 69 63C66 67 60 67 54 64Q45 68 42 63Z',MILK)
    muzzle += p('M47 56C47 51 61 50 62 55Q56 66 47 56Z',INK)
    muzzle += oval(52,54,3,1.25,'c6a1a0')
    muzzle += line('M35 61L16 58M36 65L19 68M74 60L99 55M74 64L99 66','552836',1.65)
    muzzle += dot(45,59,1,'90503a')+dot(48,61,1,'90503a')+dot(63,60,1,'90503a')+dot(66,58,1,'90503a')
    return group('head',left+right+fur+muzzle)


def nori_smile():
    eyes = eye(39,50,.85,'348999','b2ffdf',-.5)+eye(71,48,.99,'348999','b2ffdf',-.5)
    eyes += line('M33 42Q35 39 40 40M67 38Q73 36 77 39','542732',1.8)
    eyes += blush(32,57,'ec8e69')+blush(80,56,'ec8e69')
    eyes += line('M54 60Q54 65 49 64M54 60Q55 66 60 63',INK,1.55)
    return group('smile',eyes)


def nori_body():
    body = p('M38 69Q28 77 33 97Q44 112 75 108Q108 103 87 71Z','773041',2.5)
    body += p('M43 68Q40 96 49 103Q72 111 87 97L90 79Z','b75738')
    body += p('M47 74Q38 82 49 99Q65 107 80 99Q87 93 72 74Z','ffcd87')
    leg = p('M42 91Q36 85 30 90Q23 96 38 109Q46 114 52 107Q54 100 42 91Z','a35643',2.4)
    leg += p('M37 96Q41 92 45 98Q53 105 46 107Q40 108 37 96Z','e08d76')
    leg += dot(35,93,1.95,'ffe4a0')+dot(31,96,1.4,'ffe4a0')+dot(39,92,1.5,'ffe4a0')
    kerchief = p('M30 69Q68 82 88 67L96 75L85 83L88 94L78 88L76 91L62 78Q44 86 34 79Z','1e8b9b',2.15)
    kerchief += p('M41 77Q67 82 91 71L84 79L72 78L80 86L68 80Z','70dcd4')
    kerchief += dot(78,77,4,'ee9079',1.3)+dot(77,76,1.5,MILK)
    return group('body',body)+pair('feet',leg)+group('shawl',kerchief)


def nori_glass():
    gem = p('M37 76L46 70L61 71L68 78L65 95L56 102L42 98L33 89Z','185279',2.25)
    gem += p('M38 77L46 71L60 72L65 78L63 93L56 100L43 96L35 89Z','38bcc5')
    gem += p('M38 78L44 83L59 82L64 78L60 73L46 72Z','c0ffeb')
    gem += p('M44 83L59 82L63 93L55 95L46 94Z','298db2')
    gem += p('M44 83L39 87L46 94L42 95L36 88L38 79Z','f0ffec')
    gem += p('M45 95L55 95L62 93L56 99Z','71efd3')
    gem += p('M47 90Q43 84 52 76Q66 89 54 92Z','81ffda',1.4,'15608a')
    gem += p('M49 89Q47 86 52 81Q56 88 49 89Z',MILK)
    gem += line('M39 77L46 73L51 73','ffffff',1.8)
    paw = p('M37 76Q26 78 27 85Q29 93 41 89Q45 81 37 76Z','934639',2.1)
    paw += p('M29 85Q34 79 37 81L40 86Z','da7648')
    paw += line('M39 81L36 83M41 85L38 86','633543',1.3)
    other = p('M78 81Q81 89 69 93Q61 95 59 90Q58 85 65 84Q73 79 78 81Z','9b473f',2.15)
    other += p('M62 88Q65 85 75 82Q73 88 62 88Z','ea8950')
    other += line('M62 86L65 88M60 89L63 91','57263c',1.4)
    return group('glass',gem)+group('left-paw',paw)+group('right-paw',other)


def bubble(x,y,r):
    return dot(x,y,r,'6de3d8',1.6)+dot(x-.27*r,y-.39*r,.38*r,'effff7')+oval(x+.2*r,y+.65*r,.39*r,.11*r,'226b98')


def nori():
    return nori_tail()+nori_body()+nori_face()+nori_smile()+nori_glass()+group('bubbles',bubble(98,20,5)+bubble(109,37,3)+bubble(13,47,3))
