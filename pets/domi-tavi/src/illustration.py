"""Tavi the storm-kite fox. Each drawing uses a 128-unit grid."""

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


def tavi_tail():
    tail = p('M63 80Q49 68 34 61C16 56 13 46 19 32Q6 40 10 55L6 52C3 78 26 96 60 93Z','c13f36',2.5)
    tail += p('M58 82C47 70 15 72 13 50Q4 75 47 87Z','fe793e')
    tail += p('M39 64C18 57 13 47 18 34Q7 41 11 56L8 55Q6 72 22 81L18 73L27 75L23 68L33 70L31 65Z','ffe5a0')
    tail += p('M21 58Q12 49 17 37Q3 57 22 70L19 61L26 63Z','fff9de')
    tail += line('M15 71Q13 69 12 65M30 77L37 80','ffae55',1.3)
    return group('tail',tail)


def tavi_ears():
    ear = p('M54 53C39 43 35 19 35 12Q36 7 44 12Q59 20 68 38Z','9f353b',2.5)
    ear += p('M39 15Q55 22 65 36L53 47L47 42Z','fb7639')
    ear += p('M42 20Q55 25 59 40L51 44Q45 39 42 20Z','813045',1.65)
    ear += p('M46 34Q49 37 52 39L52 34L55 39L58 36L58 43L51 46Z','ffdb87')
    ear += p('M36 13Q39 9 47 16L41 15L39 26Z','442339')
    back = p('M79 33Q93 11 105 13Q110 17 100 46Z','da4c36',2.5)
    back += p('M89 31L102 19L99 40Z','6a2c42',1.5)
    back += p('M99 15L105 14L105 24L102 19L96 20Z','442339')
    return group('far-ear',back)+group('near-ear',ear)


def tavi_face():
    head = p('M48 46Q52 31 68 31L63 26Q71 25 75 30L74 26Q85 29 87 34Q101 35 105 52L111 54L106 58L112 61Q100 76 76 73Q50 72 43 59L48 56L40 51L47 50Z','cb4837',2.55)
    head += p('M49 46Q51 37 61 35L71 33L68 28Q83 35 92 37Q101 40 103 51L92 62L71 69L49 55Z','ff7b39')
    head += p('M56 39Q62 35 71 35L65 38L78 36L69 41Z','ffc15a')
    head += p('M49 54Q61 60 75 61Q82 59 86 55Q95 53 101 58L107 57L104 61L109 61Q96 75 78 71Q58 71 45 60L54 58Z','ffdca1')
    head += p('M65 63Q79 65 84 58Q91 54 99 60L104 60Q96 72 80 69Z','fff9e2')
    head += p('M80 40Q85 44 86 58L94 56Q91 45 80 40Z','ffd899')
    return group('head',head)


def tavi_grin():
    head = eye(72,52,1.06,'6186d3','a9f3fa',.9)
    head += p('M92 54Q96 46 102 54Q97 52 92 56Z',INK)
    head += line('M64 43Q69 40 74 43M94 45L98 46','842533',1.7)
    head += p('M84 59Q85 56 93 59Q91 64 87 63Z',INK)
    head += p('M80 62Q86 64 93 63Q84 75 80 62Z','6f2a41',1.5)
    head += p('M83 66Q86 64 89 66Q86 68 83 66Z','fb98a1')
    head += blush(62,58,'ff965d')
    return group('grin',head)


def tavi_cloak():
    scarf = p('M73 67Q54 60 41 42Q35 32 24 32L30 39L21 42L33 47Q41 66 60 72Z','40316c',2.3)
    scarf += p('M57 65Q39 45 37 41L29 37L34 43L29 43L36 45Q43 61 57 65Z','9a84ed')
    scarf += p('M40 48L48 53L45 55L52 62L42 55L44 53Z','a2f1f0')
    hood = p('M53 65Q65 75 93 69L87 77L74 82L55 75Z','493688',2.3)
    hood += p('M57 69Q73 75 89 72L81 76Q65 78 57 69Z','948aea')
    hood += p('M70 77L77 71L81 78L75 83Z','ffc55e',1.7)
    hood += p('M73 77L76 74L78 78Z',MILK)
    return group('scarf',scarf),group('clasp',hood)


def tavi_body():
    leg = p('M69 88Q80 93 77 101Q89 102 86 108C83 112 71 111 67 108L61 91Z','5d2a39',2.35)
    leg += p('M64 92L73 94L74 101L67 99Z','fe7339')
    leg += line('M82 109L80 106M76 109L74 106','cc7153',1.4)
    kick = p('M65 90L62 98L47 103C41 111 33 104 36 99Q38 93 43 94L54 83Z','632435',2.3)
    kick += p('M45 95L57 85L62 94L48 100Z','f07834')
    kick += p('M46 95L52 98L46 100L43 96Z','ffc865')
    body = p('M55 66Q42 74 50 91Q55 100 70 98Q87 96 88 73Z','ce4434',2.3)
    body += p('M64 75L83 76Q84 91 72 92Q66 87 64 75Z','ffe3a9')
    bag = p('M50 72L70 77L66 93L46 88Z','ad4f31',2.25)
    bag += p('M50 73L70 76L57 84L48 79Z','f79947',1.55)
    bag += p('M50 75L66 78L57 82Z','ffe9a7') + dot(57,84,2,'ffde6c',1)
    fore = p('M81 80Q88 78 94 73L99 77Q95 91 80 90Z','ee5c33',2.4)
    fore += p('M89 75Q99 68 102 74Q105 79 95 85Z','582b44',1.8)
    fore += line('M98 74L99 76M96 77L98 80','b87576',1.1)
    dart = p('M98 75L97 67L120 59L108 80L103 76L99 79Z','fff7cc',2.15)
    dart += p('M100 73L117 62L103 76L99 78Z','8d87d2')
    dart += line('M99 77L101 73L117 62L103 76','443968',1.15)
    return group('leg',leg)+group('kick',kick)+group('coat',body)+group('satchel',bag)+group('arm',fore)+group('letter',dart)


def tavi():
    scarf, clasp = tavi_cloak()
    return tavi_tail()+scarf+tavi_body()+tavi_ears()+tavi_face()+tavi_grin()+clasp
