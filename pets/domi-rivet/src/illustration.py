"""Rivet the clockwork tortoise, drawn on a 128-unit grid."""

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


def place(art, x=0, y=0, angle=0, pivot=(0, 0), zoom=(1, 1)):
    a, b = pivot
    return move(art, f'translate({x:.2f} {y:.2f}) translate({a} {b}) rotate({angle:.2f}) '
                f'scale({zoom[0]:.3f} {zoom[1]:.3f}) translate({-a} {-b})')


def shell():
    # The brass spring and hour hand sit on the visible side of the shell.
    winding = p('M50 31L49 20Q42 21 42 15C42 8 50 8 53 13C56 8 64 8 64 15Q64 21 57 20L58 31Z','cd773d',2.5)
    winding += p('M45 12Q49 9 53 16Q57 10 61 13L60 16L54 17L54 24L51 24L51 17L46 16Z','fff29c')
    winding += dot(47,15,2,INK) + dot(59,15,2,INK)
    dome = p('M12 77Q14 24 54 24Q91 25 97 75Q81 91 43 88Q22 87 12 77Z','824247',2.9)
    dome += p('M18 65Q23 26 55 26Q78 27 89 54Q75 43 58 43Q45 40 18 65Z','d97a3f')
    dome += p('M27 42Q38 25 58 27L54 31L38 36Z','ffd077')
    dome += p('M18 69Q21 59 26 55L34 55L27 77L17 74Z','b95839')
    dome += p('M63 29L76 35L70 43L52 44L51 31Z','b55242',1.5,'562c35')
    dome += p('M64 31L72 35L68 39L56 39L54 33Z','db814d')
    dome += line('M22 49L36 46L41 33L56 29M34 31Q24 40 34 51M65 28Q79 42 78 57','592f37',2.1)
    dome += line('M22 52L37 49L44 34M65 27Q77 38 79 52','ffc564',1.75)
    rim = p('M14 69C22 80 71 86 91 69L94 84C76 98 19 96 11 80Z','c77d42',2.7)
    rim += p('M15 72Q41 90 77 80Q58 94 17 81Z','ffdb7e')
    rim += line('M14 79Q34 91 79 86','7c4240',1.6)
    brass = dot(43,60,23,'ad533c',2.3) + dot(43,60,20,'ffcf70',1.5,'58343b')
    brass += dot(43,60,16,'163640',1.7) + dot(43,60,12,'245362')
    brass += p('M35 47Q45 41 55 52Q46 48 35 47Z','5e9a84')
    for k in range(12):
        brass += move(line('M43 46L43 48.7','fbd682',1.65),f'rotate({k*30} 43 60)')
    for k in range(4):
        brass += move(dot(43,40,2,'fff3b0',1.2,'824247'),f'rotate({k*90+45} 43 60)')
    brass += p('M36 66Q43 70 50 66Q43 77 36 66Z','5bb7a5')
    return winding, dome + rim, brass


def rivet_legs():
    body = p('M18 79L8 75Q8 86 24 89Q49 103 82 91L89 74Z','368578',2.5)
    belly = p('M21 82Q49 87 83 80L80 95Q69 102 40 98L24 94Z','c87e4e',2.3)
    belly += p('M29 87L74 88L65 95L36 92Z','ffe4a0')
    near = p('M22 83Q23 93 18 101Q16 109 30 110L42 109Q47 106 42 100L42 88Z','277572',2.5)
    near += p('M26 88L41 91L40 102Q28 106 22 100Z','58b996')
    near += p('M22 103Q24 97 28 107Q32 98 35 108Q39 101 41 107L23 108Z','fff1ba',1.4)
    near += dot(29,95,3,'bceca8')+dot(35,97,1.4,'bceca8')
    far = p('M40 92L55 94L58 101Q61 108 44 108L40 105Z','20555e',2.3)
    return body + belly, near, far


def face():
    head = p('M72 47Q78 34 96 37Q111 38 115 55L119 60Q123 67 115 75Q104 87 83 83L76 89L65 83L68 70Q63 58 72 47Z','257178',2.7)
    head += p('M72 49Q78 38 95 39Q114 40 114 57Q118 66 103 73Q75 77 69 61Q68 56 72 49Z','65c39b')
    head += p('M72 51Q82 35 102 42Q89 42 80 52Z','b6ecab')
    head += p('M71 66Q80 68 90 66Q102 55 116 61Q123 65 113 75Q99 87 78 78L70 73Z','f4c771')
    head += p('M80 68Q91 69 99 62Q114 57 117 65Q116 75 99 77Q88 75 80 68Z','fff1b7')
    head += dot(101,64,1,INK)+dot(105,64,1,INK)+dot(75,56,2,'d6ec91')+dot(78,50,1.25,'d6ec91')
    head += blush(80,66,'ee9764')
    neck = p('M67 73Q71 84 87 81L88 88L80 92L69 87L65 82Z','853f38',2)
    neck += p('M70 81Q76 85 84 84L82 88L73 86Z','e69247')
    neck += dot(79,87,3.4,'ffce64',1.4)+dot(78,86,1.1,MILK)
    return head, neck


def expression(eyes, mouth, gaze):
    art = ''
    for i, (x, y, r) in enumerate(((86,57,1), (109,56,.78))):
        if eyes == 'shut' or (eyes == 'wink' and i == 0):
            lid = line('M-5 0Q0 6 6 0',INK,2.7)
        elif eyes == 'laugh':
            lid = line('M-6 2Q0 -7 6 2',INK,2.8)
        else:
            lid = eye(0,0,1,'ca743b','ffdf83',gaze)
            if eyes == 'cross':
                lid += line('M-6 -6L5 -2' if not i else 'M-6 -2L5 -6',INK,3.7)
            elif eyes == 'worry':
                lid += line('M-7 -8L2 -12' if not i else 'M-5 -12L4 -8','174d4e',2.5)
            else:
                lid += line('M-5 -9Q0 -12 5 -9','174d4e',1.9)
        art += place(lid,x,y,zoom=(r,r))
    return art + {
        'smile':line('M88 68Q97 75 108 68',INK,1.8),
        'small':oval(99,70,3,2.6,INK),
        'yawn':oval(98,71,6.4,5.7,'913c43',1.9)+oval(98,73,4,2.25,'ff9071'),
        'grin':p('M88 68Q98 70 108 67Q98 86 88 68Z','982f43',1.9)
               +p('M93 73Q98 70 103 73Q98 77 93 73Z','ff9480'),
        'frown':line('M91 73Q99 66 107 72',INK,2.3),
        'chew':line('M89 70Q94 66 98 70T107 70',INK,2.2)
    }[mouth]


def gear(x, y, turn, tint, zoom):
    # The hub has a dark recess so light and dark wallpaper show the same shape.
    brass = p('M-2 -10H2L3 -7L6 -6L8 -7L10 -3L8 -1V2L10 4L8 8L5 7L3 8L2 11H-2L-3 8L-5 7L-8 8L-10 4L-8 2V-1L-10 -3L-8 -7L-6 -6L-3 -7Z',tint,2)
    brass += dot(0,0,4.5,'165061',1.5) + line('M-6 -2Q-5 -5 -2 -6',MILK,1.6)
    return place(brass,x,y,turn,zoom=(zoom,zoom))


def bell(swing):
    brass = dot(0,25,4.5,'cf5246',1.8)
    brass += p('M-14 22L-10 16Q-10 6 0 6Q10 6 10 16L14 22Q0 27 -14 22Z','df8137',2.3)
    brass += p('M-12 21L-8 16Q-7 6 1 8L5 18L11 21Z','ffcf53')
    brass += line('M-5 15Q-5 12 -2 11M-11 20L2 20',MILK,2)
    brass += oval(0,4,3.6,4.2,'ffc754',1.8)
    brass += line('M-16 11Q-20 15 -18 21M16 11Q20 15 18 21','ffb43b',2.8)
    return place(brass,98,70,swing)


def broom(swing):
    brush = line('M83 70L98 93',INK,6) + line('M83 70L98 93','ce7941',2.7)
    brush += p('M91 95L103 88Q106 98 118 100L113 106L109 105L110 108L92 112Z','cc7037',2.2)
    brush += p('M94 96L101 91L114 101L97 107Z','ffcf66')
    brush += line('M96 97L99 108M100 95L106 105','9e4b34',1.4)
    brush += p('M88 91L101 84L105 90L91 97Z','75dbbe',2)
    return place(brush,0,0,swing,(93,94))


def strawberry(bite):
    fruit = p('M-14 0Q-17 -12 -3 -11L6 -10Q19 -9 13 3L6 13Q1 19 -5 13Z','aa3641',2)
    fruit += p('M-12 -3Q-11 -11 -1 -8Q13 -11 11 1L1 12Z','fc5a40')
    fruit += line('M-7 -2L-6 0M0 -2L1 0M7 -2L7 0M-2 5L0 7','fff7b5',1.7)
    fruit += p('M-3 -10L-10 -15L-2 -13L1 -18L4 -12L10 -14L4 -8L0 -6L-5 -8Z','8fc854',1.8)
    return place(fruit,105-6*bite,94-16*bite,-14*bite,zoom=(1-.16*bite,1-.16*bite))


def raindrop(x, y, size, frozen):
    blue = '71eddd' if frozen else '62b9f0'
    bead = p('M0 -11C-3 -5 -10 0 -7 6Q0 14 7 6C10 0 3 -5 0 -11Z',blue,2)
    bead += p('M-5 6Q3 10 6 0Q8 10 -5 6Z','367aae') + oval(-2,2,2,3.1,MILK)
    if frozen:
        bead = dot(0,0,12,'ffc457',2) + dot(0,0,10,'20566a') + bead
        bead += p('M8 -15L10 -10L15 -8L10 -6L8 -1L6 -6L1 -8L6 -10Z',MILK,1.5,'915338')
    return place(bead,x,y,zoom=(size,size))


def foreleg(lift, push):
    # Rounded shoulder and foreshortened toes for the front view of a raised foot.
    arm = p('M67 94C67 81 84 83 85 91L88 102Q87 110 76 109Q62 109 67 94Z','277572',2.4)
    arm += p('M69 96Q70 85 81 89L85 101Q77 104 69 100Z','58b996')
    arm += dot(74,94,2.8,'bceca8') + dot(80,96,1.5,'bceca8')
    arm += p('M67 105Q69 98 73 106Q76 98 80 105Q84 99 86 105Q76 110 67 105Z','fff1ba',1.45)
    return place(arm,push,0,-lift,(76,91))
