"""Burr the moss badger, drawn on a 128-unit grid."""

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


def svg(art, size=128):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            'viewBox="0 0 128 128" stroke-linecap="round" stroke-linejoin="round">\n' + art + '</svg>\n')


def place(art, x=0, y=0, angle=0, pivot=(0, 0), zoom=(1, 1)):
    a, b = pivot
    return move(art, f'translate({x:.2f} {y:.2f}) translate({a} {b}) rotate({angle:.2f}) '
                f'scale({zoom[0]:.3f} {zoom[1]:.3f}) translate({-a} {-b})')


def mirror(art):
    return move(art, 'translate(128 0) scale(-1 1)')


def burr_sprout():
    sprout = p('M64 32Q61 21 45 15Q56 10 64 18Q72 6 87 11Q82 23 67 24L66 31Z','638b3a',2.3)
    sprout += p('M49 15Q59 12 64 20Q78 10 84 12Q75 12 67 19L64 23Z','d5e263')
    sprout += line('M65 28Q66 19 79 14','315537',1.4)
    return sprout


def burr_face():
    ear = dot(38,37,12,'36314a',2.45)+dot(38,37,8.5,'eee1bb')+dot(38,38,5.5,'725466')
    head = p('M32 47C39 19 90 19 96 47L102 57L96 56L104 66L94 66L96 71Q78 80 64 78Q50 80 32 71L34 66L24 66L32 56L26 57Z','c6b89d',2.6)
    half = p('M30 63L38 51Q35 39 48 34Q55 27 64 29L64 74Q47 74 38 67Z','fff0ce')
    half += p('M47 33Q55 32 58 50L60 66L44 70L34 64L40 57L36 55Q37 40 47 33Z','312a40')
    half += p('M39 51L45 38Q51 34 54 45L51 42L48 46Z','564b5b')
    half += p('M38 48L54 44L54 47L43 50Z','d3b28d')
    half += line('M43 61L39 63M47 62L44 65','bd7b60',1.4)
    tuft = p('M51 31Q61 29 59 26L56 23L66 26L73 23L71 28L79 31L72 34L64 32L58 36Z','fbe9b7')
    blushes = oval(64,66,16,10,'bea891')+oval(64,64,15,9,'fff4d8')
    blushes += p('M55 60Q64 57 73 60Q73 66 64 67Q55 66 55 60Z','30273a',1.3)
    blushes += oval(62,61,4,1.4,'877082')
    return ear, head + half + mirror(half) + tuft, blushes


def burr_body():
    body = p('M36 58Q18 85 41 102L87 102Q107 91 92 58Z','304b42',2.6)
    body += p('M43 82L64 78L85 82L81 94L64 102L47 94Z','62823c',2.15)
    body += p('M47 88L64 94L81 88L80 94L64 98L48 94Z','263c37')
    body += p('M49 78L64 82L79 78L76 86L64 90L52 86Z','a0bc48',1.8)
    body += p('M64 80L68 85L64 90L60 85Z','ffe88e',1.55)
    boot = p('M42 90Q28 99 31 107Q34 113 54 110Q60 108 58 99Z','302d3e',2.5)
    boot += p('M35 104L42 95L50 101L42 100Z','655262')
    boot += p('M36 107Q41 100 43 108L47 104L50 109Z','f7dc99')
    return boot, body


def burr_gauntlet():
    fore = p('M30 66Q17 77 19 92Q20 104 38 102Q49 101 46 80Z','46404b',2.55)
    fore += p('M22 90Q31 79 41 88L41 93L29 90L24 94Z','70535a')
    fore += p('M21 88L30 83L43 87L43 81L24 77Z','be813f',2)
    fore += p('M22 94Q30 90 31 97L27 103Z','ffe6b0',1.5)
    fore += p('M30 95Q37 92 38 97L35 104Z','ffe6b0',1.5)
    fore += p('M38 94Q42 91 44 96L42 102Z','ffe6b0',1.5)
    moss = p('M12 79Q8 73 15 69Q13 59 23 60Q26 49 35 54Q43 56 43 65Q50 65 49 73L45 81L38 79L29 85L24 80L15 84Z','236243',2.6)
    moss += p('M14 74Q15 69 21 70Q14 60 26 63Q24 56 33 55Q42 55 40 66Q47 65 46 72Q43 76 36 74Q36 81 24 76Z','72a83f')
    moss += p('M17 69Q14 61 25 62Q29 50 39 61Q30 59 29 65Q21 64 20 69Z','c9df63')
    moss += p('M18 78Q24 65 36 68Q30 80 18 78Z','b0c641',1.45,'214130')
    moss += line('M16 79L30 71','395330',1.15)
    moss += dot(37,68,4,'db5242',1.6)+dot(36,67,1.4,'fff4c8')
    moss += dot(42,73,3,'e78f39',1.3)+dot(41,72,1,MILK)
    return fore, moss


def expression(look, gaze, mouth):
    # Preserve the light edge around the eyes on the badger's dark stripes.
    art = ''
    for side in (-1, 1):
        lid = ''
        if look == 'sleep' or (look == 'winkL' and side < 0) or (look == 'winkR' and side > 0):
            lid += line('M42 53Q48 61 55 53','fff0c7',2.9)
        elif look == 'laugh':
            lid += line('M42 56Q48 45 55 56','fff0c7',3)
        else:
            lid += oval(48,54,6.4,6.7,'fff5cb') + eye(49,53,.74,'db8440','ffe678',.7-side*gaze)
            if look in ('guard','cross'):
                brow = p('M39 45L58 51L58 54L40 49Z',INK)
                brow += p('M42 44L48 43L57 49L48 47Z','fff2c8')
                lid += place(brow,0,2,8,(48,46)) if look == 'cross' else brow
            elif look == 'sad':
                lid += line('M41 48L54 42','fff1c7',3)
            else:
                lid += line('M42 45Q48 41 54 45','fff1c7',2.5)
        art += lid if side < 0 else mirror(lid)
    lip = {
        'smile':line('M64 67L64 69Q68 71 71 68M64 69Q60 71 57 68',INK,1.8),
        'grin':p('M57 68Q64 70 71 68Q65 79 57 68Z','b74150',1.75),
        'yawn':oval(64,70,4.8,4.2,'8b3545',1.7)+oval(64,72,2.8,1.1,'fba073'),
        'pout':line('M57 71Q64 66 71 71',INK,2.1),
        'small':oval(64,70,2.7,2.2,INK),
        'chew':line('M57 69Q60 66 64 69T71 69',INK,1.9)
    }[mouth]
    return art, lip


def leaf(x,y,angle,scale):
    blade = p('M0 0Q-11 -10 0 -20Q11 -9 0 0Z','8fbe44',1.8)
    blade += p('M-4 -9L0 -18L0 -6Z','d9eb78') + line('M0 1V-11','3d5e30',1.5)
    return place(blade,x,y,angle,zoom=(scale,scale))


def blossom(x,y,scale,petal):
    flower = p('M0 -9C5 -18 13 -12 10 -5C21 -2 16 8 8 6C10 17 1 17 -2 10C-9 16 -16 10 -11 3C-21 -1 -15 -10 -8 -7C-9 -15 -2 -16 0 -9Z',petal,2.3)
    flower += dot(0,0,6,'ffbc46',1.9) + dot(-2,-2,2,MILK)
    return place(flower,x,y,zoom=(scale,scale))


def firefly(x,y,angle):
    bug = oval(-5,-5,5.2,7,'ffeebe',1.9) + oval(5,-6,5.2,7,'ffeebe',1.9)
    bug += dot(0,2,8,'f8b640',2.1) + dot(0,3,6.4,'fff575')
    bug += p('M-8 1Q-8 -13 3 -7Q7 -6 8 1Z',INK) + dot(-3,-3,1.6,MILK)
    return place(bug,x,y,angle,zoom=(.81,.81))


def berry(x,y,angle,tint):
    apple = dot(0,0,8.5,tint,2)
    apple += p('M-7 2Q-3 9 6 3Q1 10 -7 2Z','802c46') + dot(-3,-2,2.6,MILK)
    apple += p('M0 -6Q-1 -13 9 -12Q8 -5 0 -6Z','a3d759',1.65)
    return place(apple,x,y,angle,zoom=(.91,.91))


def seedling(x,y,scale):
    herb = line('M0 1L0 -11','244533',4.5) + line('M0 1L0 -11','b7d34f',1.8)
    herb += leaf(0,-4,-51,.78) + leaf(0,-7,43,.86)
    return place(herb,x,y,zoom=(scale,scale))


def letter():
    envelope = p('M41 76H87V104H41Z','edb152',2.5)
    envelope += p('M43 102L63 84L85 102Z','ffefba')
    envelope += p('M41 76Q53 74 64 77Q75 74 87 76L64 94Z','fff7df',1.9)
    envelope += dot(64,91,7,'ab323f',1.8) + dot(64,90,5,'ff6350')
    envelope += leaf(64,91,41,.53)
    return envelope


def rake(turn):
    handle = line('M44 78L92 97',INK,6) + line('M44 78L92 97','ffba55',2.8)
    handle += p('M83 96L111 92L112 99L84 103Z','b35b39',2)
    teeth = 'M87 103L89 111M94 102L96 110M101 101L103 109M108 100L110 108'
    handle += line(teeth,INK,4.7) + line(teeth,'f7dc94',1.8)
    return place(handle,0,0,turn,(95,103))


def carrot(bite):
    root = p('M-21 1Q-23 -3 9 -10Q20 -12 20 -2Q22 12 7 9Z','dc5e26',2.35)
    root += p('M-16 0Q17 -15 17 -2L12 2Z','ffab31')
    root += line('M-6 -3L-5 0M3 6L4 2M8 -8L9 -4','964129',1.8)
    root += line('M-2 -3L4 -5',MILK,2.2)
    root += leaf(18,-3,52,.87) + leaf(18,-2,96,.72)
    return place(root,71+5*bite,91-14*bite,8+16*bite,zoom=(1-.35*bite,1-.12*bite))


def root(path, bark='ad6333', glint='ffc464'):
    return line(path,INK,8) + line(path,bark,5.4) + line(path,glint,1.8)


def bramble(progress, glow):
    """Two runners curl up from the soil and weave across a bud."""
    runner = root('M14 112Q32 117 37 96Q39 88 48 89')
    runner += leaf(23,113,-58,.8) + leaf(33,105,-32,.7)
    runner = place(runner,pivot=(23,113),zoom=(progress,progress))
    art = runner + mirror(runner)
    if progress <= .32:
        return art
    wood = p('M64 72Q78 81 99 79Q97 105 64 117Q31 105 29 79Q50 81 64 72Z','315537',2.5)
    wood += p('M34 83Q51 85 64 75Q77 85 94 83L91 90Q78 89 64 85Q53 90 37 90Z','82aa37')
    # Alternating short segments hide the joints where the two vines cross.
    for side in (-1, 1):
        woven = root('M64 114Q34 105 30 81Q49 85 64 74')
        woven += root('M38 101C34 85 56 97 57 80','864835','eba352')
        woven += root('M44 84Q42 99 61 103')
        woven += root('M34 91Q37 96 43 101')
        woven += leaf(41,84,-58,.95) + leaf(46,103,-66,.87)
        wood += woven if side < 0 else mirror(woven)
    # One unbroken leaf sits over the intertwined tips, with a vein and bud.
    wood += p('M64 73Q89 94 64 113Q39 94 64 73Z','6eac44',2.5)
    wood += p('M64 77Q46 96 64 107Z','c0dd4d')
    wood += line('M64 112V87M64 104L73 96M64 104L55 96','2d533a',2.25)
    wood += dot(64,91,6.5,'ee643b',2) + dot(62,89,2.3,MILK)
    if glow > 0:
        wood += blossom(64,91,.77*glow,'fff095')
        for x in (22,106):
            spark = p('M-7 0L-2 -2L0 -9L2 -2L7 0L2 2L0 9L-2 2Z','fff9ab',1.6,'885230')
            wood += place(spark,x,72,zoom=(glow,glow))
    return art + place(wood,pivot=(64,115),zoom=(.3+.7*progress,(progress-.22)/.78))
