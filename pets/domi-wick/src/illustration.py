"""Wick • a little lantern moth.

The upper wings are two lit windows. Lower tails and feelers follow the
beat a moment later. Tiny hands are drawn around their actual grip points.
"""

from math import pi, sin, cos

FIXED = ['#302137', '#1E192C', '#614358', '#FFFFF2', '#FF8B7B', '#F55557']
SKINS = [
    ('Glasswing', ['#36BBA9','#155A69','#87EBC8','#D1FFD6','#FFAE43','#AF5132','#FFE67A','#FFF6D6','#F5C189','#B16A5A']),
    ('Plum dusk', ['#AF80CD','#543F79','#ECBFE0','#FFD8BD','#F97B75','#AC3B55','#FFC59C','#FFF0DE','#EABFAC','#AE7387']),
    ('Cornflower', ['#5498E2','#2F4886','#8CDFF2','#D8FFFA','#8AE7DB','#268FAB','#E5FFCE','#FFF9E2','#D2C8E1','#837BB7']),
    ('Apricot', ['#FF9373','#923E53','#FFC585','#FFF0B3','#FFE560','#E16938','#FFFFBA','#FFEDD4','#EBAC83','#B26070']),
]
INK, PUPIL, IRIS, SHINE, ROSE, BERRY = FIXED
JADE, DEEP, MINT, DEW, AMBER, RUST, LEMON, IVORY, BUTTER, CINNAMON = SKINS[0][1]
TAU = 2*pi


def g(art,x=0,y=0,a=0,sx=1,sy=1,cx=0,cy=0):
    return (f'<g transform="translate({x+cx:.3f} {y+cy:.3f}) rotate({a:.3f}) '
            f'scale({sx:.4f} {sy:.4f}) translate({-cx} {-cy})">{art}</g>')


def pen(d,fill,w=0,stroke=INK):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke if w else "none"}" stroke-width="{w}"/>'


def line(d,w=2.7,c=INK):
    return pen(d,'none',w,c)


def dot(x,y,rx,ry,c):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx}" ry="{ry}" fill="{c}"/>'


def pair(art):
    return art+g(art,200,sx=-1)


def spark(x,y,s,a=0):
    shape=pen('M0 -12Q2 -3 10 0Q1 2 0 13Q-2 3 -10 0Q-2 -2 0 -12Z',LEMON,2.6)
    shape+=line('M0 -5L-1 1',1.9,SHINE)
    return g(shape,x,y,a,s,s)


def spans(opening,flutter=0,lift=0):
    # Left forewing: crescent edging and a flame-shaped ocellus.
    fore=pen('M85 132C65 134 50 120 37 115C16 108 9 77 11 57Q12 37 28 40C49 42 67 70 82 94Q88 116 85 132Z',DEEP,4.4)
    fore+=pen('M76 112Q58 99 40 102Q50 91 68 92Q38 89 24 69Q17 58 20 45Q42 40 72 85Z',JADE)
    fore+=pen('M65 91Q49 78 30 69Q19 60 24 46C36 44 48 55 55 69Q54 65 61 60Z',MINT)
    fore+=pen('M22 50Q35 48 46 60Q34 56 27 64Q21 59 22 50',DEW)
    fore+=pen('M26 75Q22 81 29 94Q35 101 40 100Q50 95 53 89Q44 90 42 83Z',INK)
    fore+=pen('M31 97C19 87 22 70 31 62C42 64 56 78 46 93Q41 101 31 97Z',AMBER,3)
    fore+=pen('M32 91Q24 83 31 68C32 77 41 73 43 85Q41 96 32 91Z',LEMON)
    fore+=pen('M34 89Q30 84 33 80L37 86L35 90Z',SHINE)
    fore+=line('M16 58Q16 48 21 46M42 104Q32 105 25 99',2.6,MINT)
    fore+=dot(48,109,3,3,LEMON)+dot(17,69,1.9,2.1,DEW)
    hind=pen('M81 100Q44 111 25 132C16 146 26 157 37 153Q45 164 54 152Q54 170 38 180C63 182 69 163 76 148Q89 133 81 100Z',DEEP,4.1)
    hind+=pen('M28 143Q34 120 73 114Q50 119 43 141Q39 133 28 143M64 123Q52 139 60 158Q59 139 71 132L72 121Z',MINT)
    hind+=pen('M43 144Q48 122 72 119Q56 124 53 145L48 142Z',JADE)
    hind+=line('M33 134Q36 130 40 128',2.5,DEW)
    hind+=dot(34,146,4,3,AMBER)+dot(47,149,2.8,2.8,LEMON)
    hind+=pen('M50 173Q59 166 60 156Q63 166 50 173Z',MINT)
    return g(hind,0,0,-flutter*.35+lift*.55,.59+.41*opening,.95,78,115)+g(fore,0,0,flutter-lift,.54+.46*opening,1,78,115)


def feeler(a):
    root=line('M90 70Q80 40 58 28',6)+line('M90 70Q80 40 58 28',2,AMBER)
    tip=pen('M73 42C62 45 40 35 39 14Q40 9 48 12Q61 15 65 26L68 21Q76 30 73 42Z',AMBER,3.6)
    tip+=pen('M43 15Q51 15 58 25L54 26L66 35Q50 32 43 15Z',LEMON)
    tip+=line('M48 19L51 21',2,SHINE)+line('M56 28L70 39',2.1,RUST)
    return g(root+tip,0,0,a,1,1,81,58)


def lens(mood,x,y,blink,side):
    if mood=='dizzy':
        return line('M-2 0C-2 -6 6 -4 5 2C4 11 -10 9 -10 -1C-10 -15 12 -16 12 -1Q12 9 3 13',4)
    if mood in ('giggle','pinch'):
        return line('M-10 -6L4 0L-10 6M-13 1L-9 1',4)
    if mood=='sleep' or blink>=.9:
        return line('M-12 -1Q-2 8 11 0M-8 2L-12 5',3.8)
    if mood=='happy' or (mood=='wink' and side>0) or (mood=='rightWink' and side<0):
        return line('M-12 3Q-2 -13 11 2M-8 0L-13 -4',3.9)
    eye=pen('M-13 -6C-9 -24 14 -19 14 -2C16 19 -11 22 -14 4L-15 -3L-19 -8Q-15 -6 -13 -6Z',INK)
    eye+=pen('M-11 -3C-10 -16 10 -19 11 -1Q13 10 1 12Q-11 13 -11 -3Z',IRIS)
    eye+=pen('M-10 3Q0 8 11 1Q4 20 -10 3Z',JADE)
    eye+=dot(side*x,-3+y,9.75,11,PUPIL)
    eye+=dot(side*(x-4),y-7,4.6,4.6,SHINE)+dot(side*(x+4),y,2.2,2.2,SHINE)
    eye+=line('M-4 9L1 10',2.1,DEW)
    if mood=='sad':
        eye+=pen('M-15 -11Q-2 -7 12 -18Q-3 -21 -15 -17Z',IVORY)
        eye+=line('M-15 -11Q-2 -7 12 -18',3.4)
        eye+=pen('M-12 4Q-19 12 -15 16Q-9 21 -7 14Q-6 10 -12 4Z',DEW,1.9,DEEP)
    elif mood=='grump':
        eye+=pen('M-15 -22L16 -22L16 -3Q7 -5 -15 -16Z',IVORY)
        eye+=line('M-16 -17Q2 -7 14 -4',4)
    elif mood=='wide':
        eye=dot(0,0,13.5,15.9,INK)+dot(0,0,10.6,13,SHINE)
        eye+=dot(side*x,y,7,8,PUPIL)+dot(side*(x-2),y-4,2.7,2.7,SHINE)
    return g(eye,sy=1-blink)


def head(mood='',dx=0,dy=0,blink=0,plumes=0,wind=0):
    a=feeler(plumes+wind)+g(feeler(plumes-wind),200,sx=-1)
    a+=pen('M98 45Q108 37 126 42L121 47C144 53 153 71 152 87L159 82Q160 94 154 98L161 99Q157 109 145 114Q150 114 153 118C127 132 73 132 47 118Q50 114 55 114Q43 109 39 99L46 98Q40 94 41 82L48 87C46 63 63 54 74 48L70 41Q85 40 89 44L91 36Q98 39 98 45Z',IVORY,4.6)
    a+=pen('M46 92Q55 94 59 91Q56 107 77 112Q94 109 100 116Q108 110 135 110Q145 107 155 102L139 114L145 117Q106 133 55 117L63 113L45 101L52 100Z',BUTTER)
    a+=pen('M63 95C73 84 84 85 99 91Q121 82 136 96Q132 117 100 120Q72 118 63 95Z',IVORY)
    a+=pair(pen('M58 76Q65 52 87 62Q78 64 80 69Q68 64 58 76',BUTTER))
    a+=pen('M83 47Q94 48 99 53Q111 45 118 46C108 50 110 66 100 69Q94 63 92 57Z',BUTTER)
    a+=pen('M100 57Q105 52 108 53Q107 61 100 68Q95 61 93 54Z',AMBER)
    a+=line('M99 57L100 60',2,SHINE)
    a+=pair(dot(58,101,8,5,ROSE)+line('M54 101L56 99M59 102L61 100',1.6,SHINE))
    for side in (1,-1):
        a+=g(lens(mood,dx,dy,blink,side),100-side*24+dx*.52,88+dy*.36,0,side,1)
    if mood in ('wide','dizzy'):
        a+=dot(100,105,5.8,6.5,INK)+dot(100,108,3.5,2.4,ROSE)
    elif mood in ('happy','giggle','open'):
        a+=pen('M91 101Q100 105 109 101Q108 113 100 113Q93 113 91 101',INK,1.7)
        a+=pen('M95 109Q100 105 105 109Q100 115 95 109Z',ROSE)
    elif mood=='sad':
        a+=line('M94 107Q99 99 106 106',3.6)
    elif mood=='grump' or mood=='pinch':
        a+=line('M94 105L98 102L102 106L106 103',3.2)
    else:
        a+=line('M92 101Q99 110 108 101',3.4)
    return a


def lantern(flame=1):
    a=line('M-11 -19C-14 -37 14 -37 11 -19',6)+line('M-11 -19C-14 -37 14 -37 11 -19',1.7,AMBER)
    a+=pen('M-20 -15L19 -15L15 15L0 22L-16 16Z',AMBER if flame else DEEP,4)
    if flame:
        a+=pen('M-11 -12L10 -12L7 13L1 17L-8 13Z',LEMON)
        a+=g(pen('M-2 12Q-9 8 -5 1L-3 3Q1 -2 0 -9Q12 5 4 11Q1 13 -2 12Z',SHINE),0,11*(1-flame),0,1,flame)
    a+=line('M-12 -13L-8 14M11 -14L8 14',2.3,RUST if flame else INK)
    a+=pen('M-21 -12Q-17 -20 -7 -21L0 -25L8 -21Q17 -20 21 -12Q-4 -9 -21 -12Z',RUST,3)
    a+=pen('M-13 -15L0 -21L11 -14Z',AMBER)
    a+=pen('M-16 14L-1 17L16 13L14 20L1 24L-15 21Z',RUST,3.6)+line('M-10 18L-1 20L5 19',2.2,AMBER)
    return a


def hug(x,y,angle=0):
    a=pen('M-11 -3C-8 -12 3 -12 5 -6Q12 -6 9 1Q11 8 3 9Q-10 11 -11 -3Z',IVORY,3.2)
    a+=pen('M-9 -2Q-3 7 7 4Q-1 11 -7 5Z',BUTTER)
    return g(a,x,y,angle)


def foot(x,y,a):
    return g(pen('M-9 -9C-14 -1 -10 9 -1 9Q6 9 12 1L7 -9Z',DEEP,3.8)
             +pen('M-6 -2Q-4 6 6 2L3 -6Z',JADE),x,y,a)


def chest():
    a=pen('M81 114Q58 141 78 163Q85 173 100 175C117 173 143 154 119 115Z',DEEP,4.1)
    a+=pen('M72 131Q65 154 101 162Q125 154 128 132Z',JADE)
    a+=pen('M65 109C55 118 60 128 68 129L62 136Q67 141 77 139L75 144Q99 154 122 144L120 139Q130 141 137 136L131 130Q145 127 134 112Z',BUTTER,3.5)
    a+=pen('M67 120Q98 131 136 120Q121 137 108 134L103 140L97 135Q78 139 67 120Z',IVORY)
    return a



def note():
    return (pen('M-26 -17H26V17H-26Z',IVORY,4)+line('M-24 15L-5 -3M4 -3L24 15',2.5,CINNAMON)
            +pen('M-24 -15L-1 5L25 -15Z',LEMON,2.9)+dot(0,4,5,5,BERRY))


def puff():
    return pen('M-8 -3Q-13 -11 -3 -9Q1 -15 6 -6Q14 -6 10 3Q7 9 1 6Q-11 15 -11 3Z',IVORY,2.5)


def mote():
    return (pen('M-8 -5Q-13 -14 -4 -11L0 -4Q10 -17 10 -6L7 2',DEW,2.5)
            +pen('M-8 2Q-6 -7 4 -5Q12 0 6 8C2 12 -9 10 -8 2Z',AMBER,2.8)
            +dot(-2,2,4,4,LEMON)+dot(-3,1,2.2,2.2,SHINE))


def meal():
    return (pen('M-17 0Q-20 -15 -8 -12Q-3 -22 6 -13Q21 -16 17 0Q8 13 -15 10Z',AMBER,3)
            +pen('M-15 -3Q-17 -10 -8 -9Q-2 -18 5 -11Q7 -9 14 -10Q15 -2 10 -4Q3 1 6 7Q2 10 -2 4Q-5 -6 -9 -1Z',LEMON)
            +line('M-2 -9L2 -8',2.5,SHINE)+pen('M-24 1Q0 12 24 1Q19 20 0 19Q-19 19 -24 1Z',JADE,3.4)
            +line('M-13 10Q-8 14 -1 14',2.2,DEW))


def flight(wave,lift):
    # The thorax points into the wind, with both wings swept behind it.
    wing=g(spans(1,0,4),-3,-4,4+11*wave,1,.88,60,116)
    body=g(foot(83,172,-18)+foot(117,172,11)+chest(),-10,-2,48,1,1,100,128)
    face=g(head('open',2.3,0,0,-7,-27+wave*4),24,13,8,1,.97,100,95)
    paws=g(lantern(),121,156,-24+9*lift,.82,.82)+hug(101,142,-15)+hug(141,145,32)
    speed=line('M9 95H29M14 87H35M11 145H23M24 145H26',3.9,DEEP)
    speed+=line('M13 95H23M17 87H33M12 145H20',1.6,DEW)
    return speed+g(wing+body+face+paws,6,-3+4*wave,0,.93,.95,100,110)


def trail(t):
    # Bring the lantern's flame to life and lead the scouts round a lit arc.
    front=''
    reach=min(1,max(0,(t-.16)*1.75))
    tail=max(0,(t-.54)/.46)
    if reach<=tail: return '',''
    def place(v):
        a=v*pi*1.64-.97
        return (100+75*cos(a),88-67*sin(a))
    pts=[place(tail+j*(reach-tail)/22) for j in range(23)]
    route='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
    power=min(1,(reach-tail)*3)
    front=line(route,9*power,DEEP)+line(route,5.5*power,AMBER)+line(route,2*power,SHINE)
    for j in range(1,6):
        x,y=pts[3*j]
        front+=spark(x,y,(.5+.25*sin(t*11+j))*power,t*65)
    x,y=pts[-1]
    front+=g(mote(),x,y,25*sin(t*11),1.2*power,1.2*power)
    return '',front


def draw(state,i,t):
    p=t*TAU
    wave=sin(p)
    lift=cos(p)
    push=sin(pi*t)
    if state=='thrown':
        return flight(wave,lift)
    back=under=front=''
    mood=''
    tilt=turn=bx=dx=dy=lean=face_y=wind=plumes=0
    by=0
    stretch=1
    swell=1
    blink=0
    legs=kick=0
    wing=.9
    flap=bevel=0
    flame=1
    hold_x,hold_y,angle=100,150,0
    hands=22
    prop=None
    near=False
    if state=='idle':
        wing=.81+.10*lift
        flap=2.7*wave
        plumes=-3+2.3*wave
        face_y=-1.3*wave
        tilt=-1.6*wave
        dx=[0,0,-.6,-1.6,-1.9,-1.9,-1.2,0,0,0,0,.9,1.4,1,.2,0][i]
        blink={7:.46,8:1,9:.32}.get(i,0)
        flame=.79+.2*sin(2*p)
        turn=2*dx
        hold_y+=1.5*sin(p+.5)
    elif state=='look':
        wing=.88-.46*push
        tilt=8*push
        dx=1.6*push
        dy=2.2*push
        face_y=3*push
        wind=-12*push
        plumes=-14*push
        hold_x+=14*push
        hold_y+=8*push
        angle=14*wave
        if i in (2,3,4): front=spark(143,132,push*.67,t*89)
    elif state=='thinking':
        tilt=-9+2.6*wave
        face_y=2+wave
        dx,dy=-2,-2
        plumes=-9-3*wave
        wind=12
        wing=.64+.10*lift
        hands=16
        hold_x,hold_y,angle=111,154,13
        near=True
        for j in range(3):
            r=(t-j*.22)%1
            front+=g(mote(),51-28*r,67-42*r,25*lift,.78*sin(pi*r),.78*sin(pi*r))
    elif state=='working':
        # Turn the lamp key, using the far hand to steady the handle.
        wing=.93-.16*wave
        dx,dy=1.1,2
        face_y=3+2.8*lift
        tilt=6+3*wave
        plumes=-5+5*lift
        hold_x=111+3*wave
        hold_y=149-3*lift
        angle=-9+6*wave
        key=pen('M-4 -5Q-15 2 -18 -5Q-26 -1 -27 -8Q-30 -16 -19 -16Q-15 -24 -9 -17Q-7 -13 -10 -10L4 -11Z',AMBER,3)
        key+=dot(-19,-10,4,3,INK)
        prop=g(lantern(),0,0)+g(key,-12,2,20*wave)
        hands=26
        if lift<.4: front=spark(151,132,.65*(1-lift)*.75,25*wave)
    elif state=='juggling':
        wing=.63+.29*abs(lift)
        flap=4*wave
        tilt=7*wave
        face_y=6
        plumes=-19
        dx=2.3*wave
        dy=-1.9
        hands=38
        angle=9*wave
        for j in range(3):
            r=(p+j*TAU/3)%TAU
            x=100-70*cos(r)
            y=109-84*sin(r) if r<pi else 109-41*sin(r)
            ball=g(mote(),x,y,23*cos(r),1,1)
            if r<pi: front+=ball
            else: under+=ball
    elif state=='sweeping':
        # Fold the wings in, sweeping the stray sparks into one lamp.
        close=(1-lift)*.5
        wing=.94-.80*close
        face_y=3+5*close
        dx,dy=1.7*wave,1.9
        plumes=-19*close
        angle=22*wave
        hold_x=97+20*wave
        hold_y=150+6*close
        broom=pen('M-2 -28H3L2 13H-3Z',AMBER,2.6)+pen('M-6 4L7 5Q8 17 23 24Q5 30 -19 23Q-6 16 -6 4Z',BUTTER,3)
        broom+=line('M1 13L-1 21M6 14L12 22',2,CINNAMON)+line('M-5 9L7 10',3.6,JADE)
        prop=g(lantern(.75),-16,1,-6,.84,.84)+g(broom,27,-3,26-31*lift)
        hands=23
        for j in (0,1,2):
            front+=spark(145+8*j+13*wave,173-7*j, .18+.29*close,70*wave)
    elif state=='notification':
        mood='wide'
        dx=1.4*wave
        tilt=4*wave
        plumes=-5*lift
        wing=.53+.32*lift
        hold_y=147-5*lift
        angle=-4*wave
        prop=note()
        hands=25
        if i in (0,1,6,7):
            front+=line('M157 44L165 32M162 49L177 45',5)
            front+=line('M157 44L165 32M162 49L177 45',2.7,LEMON)
    elif state=='attention':
        mood='happy' if 2<=i<=6 else 'open'
        wing=.83+.11*push
        flap=4*wave
        plumes=-10*push
        by=-8*push
        face_y=2*push
        hold_y-=7*push
        hands+=20*push
        kick=9*push
        angle=7*wave
        if push>.08:
            for j in (-1,1):
                front+=spark(100+j*63,121-75*t,push,35*wave)+spark(100+j*77,110-29*t,.53*push,-31*wave)
    elif state=='error':
        # The extinguished flame leaves only one wisp.
        mood='sad' if i>0 else 'wide'
        flame=max(0,1-5*t)
        wing=.91-.75*min(t*2,1)
        face_y=9*min(1,t*3)
        plumes=-27*min(1,t*3)
        tilt=7*push
        hold_y+=8*t
        angle=11*push
        if 0<i<7:
            front+=g(puff(),128+9*wave,131-32*t,17*wave,.66*push,.66*push)
    elif state=='sleeping':
        mood='sleep'
        wing=.16+.08*wave
        tilt=10+1.7*lift
        plumes=-32+2*wave
        face_y=17+2*lift
        by=2
        stretch=.92
        hold_y=160+1.3*lift
        hold_x=93
        angle=-13
        flame=.45+.13*wave
        hands=17
        front+=g(dot(0,0,8,8,DEW)+dot(0,-3,3,2,SHINE),150+3*wave,94-5*lift,0,.89+.22*wave,.89+.22*wave)
    elif state=='waking':
        mood='sleep' if i<3 else 'open' if i<6 else ''
        wing=.18+.74*min(1,2*t)
        tilt=10*(1-t)
        plumes=-29*(1-t)
        face_y=17*(1-t)-6*push
        hands+=23*push
        hold_y+=10*(1-t)
        flame=.45+.55*t
        by=-3*push
        kick=-8*push
        wrap=1-.08*(1-t)
        stretch=wrap
    elif state in ('tapLeft','tapRight'):
        side=1 if state=='tapLeft' else -1
        tilt=side*7*push
        mood=('wink' if side==1 else 'rightWink') if 0<i<4 else ''
        plumes=-7*push
        flap=side*3*push
        dx=side*-2*push
        hold_x+=side*-9*push
        angle=side*11*push
        kick=side*7*push
        hands+=6*push
        if push>.1: front+=spark(100-67*side,107-57*t,.9*push,31*wave)
    elif state=='tickle':
        mood='giggle' if 0<i<6 else ''
        tilt=9*sin(2*p)*push
        wing=.9-.38*push
        face_y=5*push
        plumes=-14*push
        angle=19*wave
        hold_y-=6*push
        hands=22+9*push
        if i in (2,3,4): front+=pair(line('M30 108L36 103M28 118L37 115',3,DEEP))
    elif state=='annoyed':
        mood='grump' if i<6 else ''
        wing=.73+.23*abs(wave)
        face_y=10*push
        plumes=-40*push
        hold_y+=8*push
        tilt=7*wave
        flame=.7+.3*lift
        hands-=4*push
        front+=g(puff(),167,76-28*t,28*wave,.84*push,.84*push)
    elif state in ('grab','drag','shake'):
        mood='wide'
        k=min(1,t*2) if state=='grab' else 1
        lean=6*wave*k if state=='drag' else 0
        tilt=-lean
        wing=.9-.64*k
        plumes=-4-13*k
        kick=6*wave
        angle=17*wave
        hold_y=150+5*k
        dx=-1.6*wave
        if state=='shake':
            lean=5*sin(2*p)
            tilt=-9*wave
            plumes=-19
            wing=.56+.19*wave
            bevel=2*lift
            front+=pair(line('M22 67L16 81M29 69L23 85',3.8,AMBER))
        elif state=='grab':
            by=-4*k
            dy=-2*k
            hands+=7*push
            front+=pair(line('M34 38L22 25M28 48L12 42',4.6,AMBER))
    elif state=='walk':
        tilt=4*wave
        dx=1.7
        wing=.76+.13*wave
        kick=11*wave
        by=-3*abs(wave)
        legs=wave
        hold_x=105
        angle=-8*wave
        plumes=-8
        wind=-3
    elif state=='dance':
        tilt=6*wave
        dx=1.6*wave
        wing=.91-.23*abs(wave)
        mood='happy' if lift<0 else 'open'
        kick=15*wave
        angle=28*wave
        hold_x=100+17*wave
        by=-6*abs(wave)
        plumes=-11
        flap=4*wave
        front+=spark(100+69*wave,33-9*lift,.72,58*wave)
    elif state=='eat':
        prop=meal()
        mood='open' if i<3 else 'happy' if i==4 else ''
        dy=2
        face_y=5*push
        plumes=-6*push
        hold_y-=27*push
        angle=4*wave
        wing=.82+.12*wave
        blink=1 if i==3 else 0
    elif state=='special':
        b,f=trail(t)
        back+=b
        front+=f
        wing=.87-.59*max(0,wave)
        plumes=-25*push
        tilt=-7*wave
        dy=-2*push
        dx=2.3*wave
        face_y=8*wave
        hold_y-=11*push
        mood='sleep' if i in (2,3) else 'open' if i>=4 and i<12 else ''
        hands+=17*push
        flame=.65+.35*sin(4*p)
    elif state=='impact':
        mood='pinch'
        stretch=(.85,.64,.80,1.012,.97)[i]
        swell=1+(1-stretch)*.14
        wing=.63
        tilt=-9*wave
        face_y=8*push
        plumes=-24*push
        if 0<i<3: front+=pair(line('M33 175L14 167M30 181H21',4.3,AMBER))
    elif state=='dizzy':
        strength=min(1,2.8*(1-t))
        swing=sin(2.3*p)*strength
        tilt=12*swing
        kick=12*swing
        mood='dizzy' if i<16 else 'sleep' if i<18 else ''
        plumes=-24*strength
        wing=.9-.37*strength
        bevel=6*swing
        face_y=9*strength
        hold_x+=13*swing
        angle=-22*swing
        for j in range(3):
            w=p*1.6+j*TAU/3
            star=spark(100+61*cos(w),39+22*sin(w),strength*(.88+.26*sin(w)),w*56)
            if sin(w)<0:back+=star
            else:front+=star
    elif state=='doubleTap':
        mood='open' if i in (1,4) else 'happy' if i in (2,3) else ''
        by=-10*push
        wing=.94-.37*abs(wave)
        plumes=-15*push
        face_y=5*push
        hold_y-=6*push
        angle=12*wave
        hands+=17*push
        if push>.1:
            heart=pen('M0 -7C-11 -21 -24 -5 0 10C23 -5 11 -21 0 -7Z',BERRY,3)+line('M-7 -6L-6 -7',2.2,SHINE)
            front+=g(heart,100,70-40*t,6*wave,push,push)
    left=spans(wing,flap,bevel)
    right=g(spans(wing,flap,-bevel),200,sx=-1)
    feet=foot(83+legs*7,172-max(0,kick),kick)+foot(117-legs*7,172+min(0,kick),-kick)
    hood=g(head(mood,dx,dy,blink,plumes,wind),turn,face_y,tilt,1,1,100,107)
    if prop is None: prop=lantern(flame)
    elbows=''
    if hands>25:
        forearm=line(f'M-17 7L{-hands} -5M17 7L{hands} -5',15)
        elbows=forearm+line(f'M-17 7L{-hands} -5M17 7L{hands} -5',8,JADE)
    paws=g(elbows+prop+hug(-hands,-6,-17)+(hug(hands,-6,15) if not near else hug(-17,-31,15)),hold_x,hold_y,angle)
    body=back+left+right+feet+chest()+under+hood+paws
    return g(body,bx,by,lean,swell,stretch,100,182)+front
