"""Tavi • a fox who delivers letters by kite.

The shape of a folded letter repeats in the mask, collar, satchel and tail.
Ears swivel independently. The paws meet the paper at its two dry corners.
"""

from math import pi, sin, cos

FIXED = ['#322137','#211929','#64405B','#FFFFF2','#FA7868','#F8405B','#8E3144','#62C395']
SKINS = [
    ('Rowan', ['#FF7639','#CB4138','#FFBA5B','#FFE891','#FFF5D4','#FFCA8D','#793D50','#DF6856','#6462BD','#353872','#A9B4FF','#BA6545','#FFAE3E']),
    ('Snowcap', ['#99CDE5','#688AC2','#C1E7F0','#D8FFFF','#FFFAF1','#B5D6F2','#484977','#CF8288','#ED6952','#A13754','#FFD086','#735070','#E5A751']),
    ('Blackberry', ['#71557D','#483553','#B89AB1','#F2C2BE','#FFEACD','#E3AD90','#4A3046','#DE907B','#2FAA99','#176173','#A7EED8','#885058','#FFCA50']),
    ('Rose tea', ['#F990A0','#C45578','#FFBEAE','#FFDDC2','#FFF1DE','#F9B893','#73375C','#F37977','#5491A1','#274865','#98E2DC','#B15063','#FDC346']),
]
INK, PUPIL, IRIS, SHINE, ROSE, RED, WINE, LEAF = FIXED
FUR, SHADE, LIGHT, GLINT, MILK, BUTTER, SOCK, EAR, WRAP, NIGHT, SILK, LEATHER, GOLD = SKINS[0][1]
TAU=2*pi


def g(art,x=0,y=0,a=0,sx=1,sy=1,cx=0,cy=0):
    return (f'<g transform="translate({x+cx:.3f} {y+cy:.3f}) rotate({a:.3f}) '
            f'scale({sx:.4f} {sy:.4f}) translate({-cx} {-cy})">{art}</g>')


def pen(d,fill,w=0,stroke=INK):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke if w else "none"}" stroke-width="{w}"/>'


def line(d,w=2.7,c=INK):
    return pen(d,'none',w,c)


def dot(x,y,rx,ry,c):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx}" ry="{ry}" fill="{c}"/>'


def spark(x,y,s,a=0):
    star=pen('M-1 -12L3 -4L11 -5L5 2L7 11L-1 6L-8 11L-7 2L-13 -4L-5 -4Z',GOLD,2.8)
    star+=pen('M-1 -7L1 -1L6 -2L1 2L-1 1L-4 3L-3 -2Z',SHINE)
    return g(star,x,y,a,s,s)


def tail(air=0):
    base=pen('M104 164C85 180 34 166 20 133Q9 114 10 88L17 93C11 64 25 46 37 41Q27 63 49 76L47 66Q67 77 67 101L74 94Q72 113 92 125Z',FUR,4.6)
    base+=pen('M12 94L19 98C15 73 22 53 33 47Q26 68 50 79Q54 84 53 99L59 95L57 123L43 109L43 117L27 101L28 114Q14 99 12 94Z',MILK)
    base+=pen('M17 90Q17 66 26 57Q21 81 33 94L31 87L48 104Q39 101 37 94L36 103Q25 96 20 83L21 94Z',GLINT)
    base+=pen('M15 107Q20 129 39 141L35 132Q50 149 70 148L58 143L85 147L91 164Q32 161 15 107Z',SHADE)
    base+=pen('M50 74Q66 89 61 110L57 104L54 113Q57 91 50 74M46 123L55 127L54 116Q60 128 69 133L64 134L75 139L55 134Z',LIGHT)
    base+=line('M19 74Q20 67 23 64M22 98L23 100',2.8,SHINE)
    return g(base,a=air,cx=80,cy=151)


def blanket(curl):
    # Continue the tail round from behind the hip, crossing the paws.
    tuft=pen('M12 104Q21 148 77 147Q111 147 129 124L128 136Q160 123 181 106Q187 132 174 148L184 145C169 180 104 194 47 175Q12 164 12 104Z',FUR,4.4)
    tuft+=pen('M111 145Q125 143 129 131L126 141Q158 129 180 111Q182 137 167 152L178 149Q161 174 119 178L130 168L111 169L126 158L104 160L119 150Z',MILK)
    tuft+=pen('M36 143Q76 158 110 146L93 156L111 157L82 165L105 165Q55 175 36 143Z',LIGHT)
    tuft+=pen('M22 144Q46 176 128 173L115 179Q32 183 22 144Z',SHADE)
    tuft+=line('M139 143Q152 137 166 126',3.8,BUTTER)
    return g(tuft,0,-curl,cx=90,cy=145)


def ear(swivel):
    outside=pen('M72 83Q54 73 55 50L48 53Q44 33 50 16Q54 10 63 14Q89 25 99 55L86 77Z',FUR,4.4)
    outside+=pen('M50 37Q49 14 56 15Q68 18 81 32Q72 28 68 32L61 28Q55 37 57 45Z',SOCK)
    outside+=pen('M62 61Q53 40 60 25C68 27 84 46 85 59L82 72Z',EAR,3.3)
    outside+=pen('M63 47L72 49L63 36Q73 43 74 55L78 53L76 67L71 70Z',BUTTER)
    outside+=line('M54 23L56 19',2.4,LIGHT)
    return g(outside,a=swivel,cx=78,cy=69)


def mask():
    fur=pen('M59 76Q61 59 76 48L66 40Q77 36 96 41L91 30Q106 30 120 39Q135 35 142 45C157 48 171 64 172 83L181 80Q178 91 170 95L182 98Q174 107 165 108L169 112C155 121 139 127 115 127Q90 128 77 117L75 121Q56 115 48 103L57 104L45 92Q56 94 59 88Z',FUR,4.6)
    fur+=pen('M59 95Q72 86 93 100Q107 86 124 82Q143 82 154 96L174 100L160 107L165 111Q140 128 115 125Q93 124 75 112L76 115Q65 114 56 106L63 106Z',MILK)
    fur+=pen('M52 96L60 97L69 99L91 108Q103 120 142 119Q125 129 100 121Q86 118 75 111L77 114L63 109L65 108Z',BUTTER)
    fur+=pen('M59 95Q67 73 64 65Q71 67 80 66Q69 78 72 90L62 86L65 92ZM75 41Q91 39 101 47L95 33Q115 38 117 54Q93 43 91 51Z',LIGHT)
    fur+=pen('M104 56Q120 51 128 66Q119 56 116 61L110 55ZM143 45Q161 55 161 65L156 62L151 68L147 57Z',SHADE)
    fur+=line('M83 47L88 47M103 38L106 39',2.5,GLINT)
    fur+=pen('M76 65Q82 51 99 60L91 61Q89 65 76 65M137 62Q143 53 156 63Q149 64 146 62L144 65Z',MILK)
    fur+=dot(75,99,9.1,5.5,ROSE)+dot(161,96,7.2,4.2,ROSE)+line('M72 97L70 100M78 98L76 101M161 95L159 97',1.75,SHINE)
    return fur


def eye(mood,blink,dx,dy,side):
    if mood=='dizzy':
        return dot(0,0,14,15,MILK)+line('M-2 0C-2 -6 6 -5 6 1C6 11 -10 10 -10 -2C-10 -16 13 -16 13 -1Q13 8 5 12',4)
    if blink>.9 or mood=='sleep':
        return line('M-13 -2Q-4 9 10 0M-11 0L-15 2',3.9)
    if mood=='joy' or (mood=='wink' and side>0) or (mood=='wink2' and side<0):
        return line('M-12 2Q-1 -11 11 2M-9 -1L-14 -4',3.9)
    if mood=='squeeze':
        return line('M-11 -7L5 1L-10 7M-12 0L-7 0',4)
    outer=pen('M-16 -4L-20 -10L-11 -8C-3 -22 12 -16 14 -2C17 18 -13 21 -14 2Z',INK)
    outer+=pen('M-11 -5Q-4 -16 8 -9C17 0 6 18 -8 9Q-13 5 -11 -5Z',IRIS)
    outer+=pen('M-10 1Q1 6 11 1Q7 16 -7 9Z',WRAP)
    outer+=dot(dx*side,dy-3,9.25,10.5,PUPIL)
    outer+=dot((dx-4)*side,dy-6,4.8,4.4,SHINE)+dot((dx+4)*side,dy-.4,2.1,2.2,SHINE)
    outer+=line('M-2 9L3 8',2.35,SILK)
    if mood=='sad':
        outer+=pen('M-15 -17H14Q14 -10 -16 -9Z',FUR)
        outer+=line('M-15 -9Q6 -7 13 -17',3.6)
        outer+=pen('M-11 5Q-23 17 -13 18Q-6 17 -11 5Z',SILK,2.1,NIGHT)
    elif mood=='cross':
        outer+=pen('M-17 -17H15V-4Z',FUR)
        outer+=line('M-15 -17Q-7 -10 12 -5',4.6)
    elif mood=='wide':
        outer=dot(0,0,14.3,15.3,INK)+dot(0,0,11.6,12.6,SHINE)
        outer+=dot(dx*side,dy-1,7.3,8.3,PUPIL)+dot((dx-2)*side,dy-4,2.9,2.9,SHINE)
    return g(outer,sy=1-blink)


def face(mood='',dx=0,dy=0,blink=0,listen=0,wind=0):
    a=ear(listen+wind)+g(ear(listen-wind+3),225,4,0,-.965,.94)+mask()
    a+=g(eye(mood,blink,dx,dy,1),91+dx*.64,83+dy*.43,0,1.12,1.1)
    a+=g(eye(mood,blink,dx,dy,-1),147+dx*.43,81+dy*.43,0,-.88,.94)
    a+=pen('M115 93C113 86 133 86 132 92Q128 99 124 99Q116 97 115 93Z',INK,1.4)
    a+=line('M119 91L123 91',2,SHINE)
    if mood in ('wide','dizzy'):
        a+=dot(123,105,5.2,5.4,INK)+dot(123,107,3.2,2,ROSE)
    elif mood in ('joy','open'):
        a+=pen('M112 100Q119 104 124 99Q129 103 134 99Q132 114 123 115Z',INK,1.9)
        a+=pen('M117 110Q122 105 129 110Q123 118 117 110Z',ROSE)
    elif mood in ('sad','cross'):
        a+=line('M116 107Q124 101 131 106',3.3)
    elif mood=='squeeze':
        a+=line('M117 106L120 103L125 107L130 104',3)
    else:
        a+=line('M112 101Q117 108 124 99Q130 106 134 100',3)
    return a


def torso():
    a=pen('M82 114C54 130 68 169 99 172Q137 178 146 154Q149 127 132 116Z',FUR,4.5)
    a+=pen('M92 151Q102 123 136 136C154 168 106 181 97 163Z',MILK)
    a+=line('M98 163Q117 172 132 162',3.1,BUTTER)
    a+=pen('M84 114L77 133L131 163L139 148L95 118Z',LEATHER,3.2)
    return a


def scarf(flutter):
    ribbon=pen('M90 115C66 126 53 123 33 104Q39 112 36 119L20 122C45 140 64 147 85 136Z',WRAP,3.7)
    ribbon+=pen('M78 126Q54 135 38 122L31 125Q51 138 79 135Z',NIGHT)
    ribbon+=line('M43 119L39 129M49 122L45 131',2.3,SILK)
    band=pen('M70 109Q91 127 150 108L145 132Q133 142 123 141L116 155L102 143Q76 141 70 127Z',WRAP,4)
    band+=pen('M74 123Q109 138 144 121L139 132L120 137L116 146L105 138Q90 138 76 129Z',NIGHT)
    band+=line('M85 129L107 133M114 134L120 133',2.6,SILK)
    return g(ribbon,a=flutter,cx=78,cy=124),band


def satchel(lag):
    a=pen('M-16 -18H19Q23 -2 17 14L-18 14Q-23 9 -16 -4Z',LEATHER,3.3)
    a+=pen('M-18 -13H20L17 0L0 6L-20 -4Z',GOLD,3.3)
    a+=pen('M-12 -9L11 -8L0 -1Z',LIGHT)
    a+=dot(1,3,4.5,5,INK)+dot(1,3,2.6,2.7,GLINT)
    return g(a,77,151,lag-11)


def paw(x,y,angle=0,foot=False):
    a=pen('M-11 -8L5 -12Q14 -3 13 3Q13 10 0 10Q-12 10 -11 -8Z',SOCK,3.7)
    a+=pen('M-7 -3Q-4 5 7 6Q-9 10 -7 -3Z',SHADE)
    a+=line('M7 3L7 6M0 4V7',2.2,INK)
    return g(a,x,y,angle,.93 if foot else .87,1 if foot else .89)


def reach(x,y,side=1):
    base=94 if side>0 else 137
    mid=(base+x)/2
    route=f'M{base} 135Q{mid+side:.2f} {y+10:.2f} {x:.2f} {y:.2f}'
    return line(route,19)+line(route,11.5,FUR)+paw(x,y,32*side)


def letter():
    return (pen('M-24 -14H24V14H-24Z',MILK,3.8)+line('M-23 12L-6 -3M5 -3L22 12',2.4,LEATHER)
            +pen('M-23 -13L-1 3L23 -13Z',GLINT,2.6)
            +dot(0,3,5,5,RED)+line('M-1 1H1',1.5,SHINE))



def plane():
    return (pen('M-24 -6L29 -14L1 17L-8 6L-20 10L-17 1Z',MILK,3.6)
            +pen('M-8 6L25 -12L-17 1L-20 10Z',GLINT,2.6)
            +line('M-2 10L12 0',2.6,BUTTER))


def snack():
    apple=pen('M-1 -11Q-12 -20 -19 -9Q-24 1 -12 13Q-8 17 0 14Q9 17 16 9Q24 -4 16 -11Q8 -19 -1 -11Z',RED,4)
    apple+=pen('M-17 0Q-12 12 1 7Q10 11 17 0Q12 15 0 11Q-10 16 -17 0Z',WINE)
    apple+=pen('M0 -12Q-13 -10 -13 -24Q-2 -24 0 -12Z',LEAF,2.6)+line('M-2 -10L5 -20',3.3)
    return apple+line('M-12 -4Q-11 -8 -8 -8',3,SHINE)


def windmill():
    wing=pen('M0 0L-18 -8L-19 -19L0 -19Z',SILK,2.7)+pen('M0 0L-19 -19L-17 -5Z',WRAP,2.5)
    return ''.join(g(wing,a=j*90) for j in range(4))+dot(0,0,5,5,INK)+dot(0,0,3,3,GOLD)


def kite(p):
    # A red paper seal and gold string connect three folded panels.
    body=pen('M0 -25L25 -4L0 30L-25 -4Z',MILK,3.6)
    body+=pen('M0 -25V-5L25 -4ZM0 30V-5L-25 -4Z',GOLD,2.3)
    body+=pen('M0 -25L-23 -4L-3 -13Z',SILK)
    body+=dot(0,-4,5,5,INK)+dot(0,-4,3,3,RED)
    body+=line('M0 29Q11 32 6 40',3,INK)
    body+=g(pen('M-9 -6L0 -1L9 -7V6L1 1L-9 7Z',WRAP,2.4),6,40,14*sin(p))
    return body


def thrown(wave,lift):
    # Legs stream behind the belly while one paw reaches toward the next roof.
    brush=pen('M112 127C73 141 30 139 9 91L27 96Q15 81 16 59Q38 82 62 78L55 70Q87 74 109 96Z',FUR,4.6)
    brush+=pen('M19 66Q45 85 63 82L77 101L58 96L65 108L34 92L41 102L16 95L23 104Q48 128 73 123L54 110L60 117L75 117Z',MILK)
    brush+=pen('M36 106Q65 126 99 112L98 124Q60 136 36 106Z',SHADE)
    brush+=line('M31 79L46 86',3.1,GLINT)
    ribbon,band=scarf(17+5*wave)
    a=g(brush,3,0,4*wave,1,1,94,110)
    a+=g(ribbon,1,-4,8,1,1,77,124)
    a+=g(paw(86,172,-2,True)+paw(119,172,-6,True)+torso()+satchel(6)+band,-18,0,59,1,1,100,126)
    a+=g(face('open',3,-1,0,-6,-21+4*lift),10,10,1+2*lift,.96,.92,113,94)
    a+=reach(166,133+4*wave,-1)+reach(111,150)
    a+=g(plane(),142,146+5*wave,-13)
    a+=paw(121,151,-15)
    a+=line('M14 152H40M20 161H52M21 35H52M55 35H60',3.8,NIGHT)
    a+=line('M24 161H41M27 35H52',1.9,SILK)
    return g(a,1,5*wave)


def draw(state,i,t):
    p=TAU*t
    push=sin(pi*t)
    w=sin(p)
    h=cos(p)
    if state=='thrown': return thrown(w,h)
    mood=''
    dx=dy=blink=swivel=wind=0
    tilt=hx=hy=rise=lean=0
    step=kick=swish=flutter=lag=0
    width=height=1
    back=top=backhand=''
    item=plane()
    x,y,angle,size=148,143,-16,.96
    hands=20
    fore=None
    far=None
    if state=='idle':
        dx=[0,0,0,1,2,2.3,2,.9,0,0,0,0,-1.3,-1.6,-.9,0][i]
        dy=-.76*w
        blink={8:.4,9:1,10:.2}.get(i,0)
        hy=-1.6*w
        tilt=1.8*w
        swivel=-1.9-2.7*w
        wind=-2.1*h-6.5*max(0,sin(2*p))**4
        swish=2.5*w
        flutter=7+4*sin(p-.32)
        lag=-1.5*w
        y+=2.3*h
        angle-=2.2*w
    elif state=='look':
        # Sniff the paper nose and twitch the listening ear.
        dx,dy=2*push,1.6*push
        tilt=6*push
        swivel=-15*push
        wind=10*w
        y-=24*push
        angle-=8*push
        x-=4*push
        hy=4*push
        blink=1 if i==3 else 0
        swish=2*w
        if i in (2,3,4):
            top+=line('M163 104L174 99M167 111L181 112',3.2,SILK)
    elif state=='thinking':
        item=letter()
        x,y=109,148
        angle=12
        fore=(111,114+3*w)
        far=(132,151)
        tilt=-9+3*w
        hy=5+1.7*h
        swivel=-17
        dx,dy=-2.2,-2.4
        blink=1 if i==6 else 0
        swish=2.5*w
        top+=g(windmill(),36,39+5*w,t*90,.65,.65)
    elif state=='working':
        # Consecutive impressions of the postal stamp.
        item=letter()
        x,y,angle,size=136,162,-3,1.14
        shift=20*(1+h)*.5
        fore=(111,156)
        far=(164,131-shift)
        dx,dy=2.1,2.3
        swivel=-9
        tilt=5-4*h
        hy=5-4*h
        lag=3*w
        stamp=pen('M-13 0L-12 -6L-6 -9Q-3 -12 -7 -19C-13 -34 13 -34 7 -19Q4 -13 6 -10L12 -7L13 0Z',LEATHER,3.3)
        stamp+=line('M-8 -4H9',2.7,GOLD)
        top+=g(stamp,149,156-shift,-5+6*w)
        if h<-.6: top+=line('M171 149L182 141M175 158H187',3.6,GOLD)
    elif state=='juggling':
        swivel=-19
        hy=11
        tilt=7*w
        dx,dy=-2*w,-2
        swish=2*w
        item=''
        fore=(75,138+11*h)
        far=(156,136-11*h)
        blink=.2 if i==5 else 0
        for j in range(3):
            u=(p+j*TAU/3)%TAU
            xx,yy=107-66*cos(u),127-103*sin(u) if u<pi else 127-30*sin(u)
            card=g(letter(),xx,yy,25*cos(u),.58,.58)
            if u<pi:top+=card
            else:backhand+=card
    elif state=='sweeping':
        # Press scattered post into one bundle and draw the ribbon tight.
        swivel=-16
        hy=8+6*h
        tilt=4*w
        dx,dy=1.3*w,2
        blink=.55 if i==0 else 0
        spread=(1-h)*.5
        flutter=-6+9*w
        swish=2.7*w
        item=g(letter(),-26*spread,8*spread,-28*spread)+g(letter(),29*spread,6*spread,34*spread)+letter()
        if spread<.5:
            item+=line('M-9 -14V14M12 -14V14',4,WRAP)
        x,y,angle,size=120,151,0,.93
        fore=(99-23*spread,152+2*h)
        far=(143+24*spread,153-2*h)
    elif state=='notification':
        # Both paws hold the address in front of the chest.
        item=letter()
        mood='wide'
        x,y,angle,size=119+6*w,143+4*h,9*w,1.27
        hands=31
        swivel=-9+4*w
        tilt=4*w
        dx=1.7*w
        hy=2
        swish=2.8*w
        if h>0:
            top+=line('M43 50L29 44M40 60L23 59',6,INK)+line('M43 50L29 44M40 60L23 59',2.8,GOLD)
    elif state=='attention':
        swivel=-17*push
        hy=4*push
        mood='joy' if i in (2,3,4,5,6) else 'open'
        rise=10*push
        tilt=8*w
        kick=14*push
        lag=8*w
        swish=2*w
        x+=9*push
        y-=58*push
        angle-=23*push
        fore=(114-44*push,154-45*push)
        far=(151+12*push,143-27*push)
        if push>.1:
            top+=spark(56,123-77*t,push,80*t)+spark(149,128-95*t,.72*push,25*w)
    elif state=='error':
        # Torn edges pull apart as both ears sink.
        split=min(t*2,1)
        mood='sad' if i else 'wide'
        swivel=-22*split
        hy=9*split
        dx,dy=1,2.4
        tilt=7*push
        flutter=-19*split
        item=g(pen('M-22 -14H3L-3 -3L3 3L-4 14H-22Z',MILK,3)+line('M-20 -12L-5 1',2),-11*split,0,-9*split)
        item+=g(pen('M3 -14H22V14H-4L3 3L-3 -3Z',MILK,3)+line('M21 -12L4 0',2),11*split,0,11*split)
        x,y,angle=121,149+7*split,1
        hands=24+12*split
    elif state=='sleeping':
        mood='sleep'
        swivel=-28
        wind=2.3*h
        tilt=9+2*w
        hy=14-2*w
        item=''
        fore=(108,151)
        far=(135,150)
        height=.91+.012*w
        swish=1+w
        # Pull the tail round as a blanket.
        top+=blanket(1.8*w)
    elif state=='waking':
        mood='sleep' if i<3 else 'open' if i<6 else ''
        swivel=-28*(1-t)
        tilt=9*(1-t)
        wind=6*w
        hy=14*(1-t)-5*push
        height=.91+.09*t
        flutter=14*push
        item=''
        fore=(108-33*push,151-35*push)
        far=(135+29*push,150-42*push)
        if i<4:
            r=1-min(1,t*2.4)
            top+=g(blanket(0),0,0,0,r,r,14,116)
    elif state in ('tapLeft','tapRight'):
        side=1 if state=='tapLeft' else -1
        mood=('wink' if side==1 else 'wink2') if 0<i<4 else ''
        swivel=-11*push
        wind=-8*side*push
        tilt=6*side*push
        dx=-2*side*push
        hy=3*push
        swish=2*w
        y-=9*push
        fore=(120-49*push,148-22*push) if side==1 else None
        if i in (1,2,3):
            top+=spark(108-side*66,113-56*t,push,28*w)
    elif state=='tickle':
        mood='joy' if i not in (0,6) else ''
        swivel=-20*push
        tilt=9*push*sin(2*p)
        hy=6*push
        swish=2.5*sin(2*p)
        lag=11*w
        item=''
        flutter=11*w
        fore=(98,144-28*push)
        far=(139,141-26*push)
        kick=8*push
    elif state=='annoyed':
        mood='cross' if i<6 else ''
        swivel=-21*push
        tilt=4*push*w
        hy=7*push
        item=''
        fore=(99+40*push,145)
        far=(141-37*push,147)
        swish=2*w
        flutter=12*w
        top+=g(line('M-6 -1Q-1 -1 -1 -7M5 -6Q4 -2 9 -2M-7 4Q-1 4 -1 8M4 9Q4 4 9 3',4,RED),57,72,15*w,push,push)
    elif state=='grab':
        mood='wide'
        hy=6*push
        swivel=-8
        wind=5*w
        x,y=142,142
        fore=(106-20*push,150-17*push)
        kick=6*push
        dy=-2
        top+=line('M37 39L27 23M30 46L14 39',4.3,GOLD)
    elif state in ('shake','drag'):
        fast=state=='shake'
        mood='wide'
        item=''
        lean=(5 if fast else 3)*w
        swivel=-13
        wind=-12*h
        tilt=-lean-4*h
        hy=7
        kick=11*w
        lag=13*h
        flutter=16*w
        fore=(89+7*w,155+5*h)
        far=(144+11*w,156-4*h)
        dx=-2*w
        swish=2.3*h
        if fast:
            top+=line('M45 79Q39 91 42 99M37 80Q30 90 34 99',3.7,NIGHT)
    elif state=='walk':
        kick=12*w
        step=w
        dx=2
        rise=3*abs(w)
        swivel=-9
        wind=-8
        swish=2.8*w
        tilt=3*w
        lag=6*w
        flutter=11+6*w
        angle-=7*w
        x+=5*w
        y+=4*h
        fore=(115+17*w,151+6*h)
    elif state=='dance':
        mood='joy' if h>0 else 'open'
        kick=16*w
        swivel=-14
        wind=-7*h
        tilt=6*w
        flutter=14*h
        lag=13*w
        rise=5*abs(w)
        item=''
        fore=(82+13*w,127+17*h)
        far=(155-12*w,127-17*h)
        top+=g(windmill(),55,76+21*h,t*180,.73,.73)
    elif state=='eat':
        item=snack()
        mood='open' if i<3 else 'joy' if i==4 else ''
        dy=1.9
        blink=1 if i==3 else 0
        swivel=-7*push
        hy=5*push
        x,y,angle=121,150-24*push,7*w
        hands=20
        flutter=6*w
        swish=2*w
    elif state=='special':
        # Fold, launch, and reel a paper kite in on a gust.
        take=max(0,min(1,(t-.16)*2.2))
        air=min(1,5*t,6*(1-t))
        x=125+29*sin(pi*t)
        y=150-21*push
        tilt=-6*w
        hy=5*push
        swivel=-12*push
        dx=-2.1*push
        dy=-2.2*push
        wind=5*w
        mood='open' if 2<i<12 else ''
        swish=2*w
        lag=10*w
        flutter=15*push
        if i<=2:
            angle=-48*t
            item=g(letter(),0,0,angle,1,1-2*t)
        elif i==13:
            item=plane()
        else:
            item=''
            kx=120-81*sin(pi*t)
            ky=130-95*air+17*sin(p+1)
            kt=44*air-13
            size=.86*air
            route=f'M{x:.2f} {y:.2f}Q78 {149-40*air:.2f} {kx:.2f} {ky:.2f}'
            top+=line(route,4,INK)+line(route,1.8,GLINT)
            top+=g(kite(p),kx,ky,kt,size,size)
            top+=line('M9 72Q31 79 60 69M23 83Q36 88 55 78',2.9,SILK)
            fore=(102,151)
            far=(x,y)
    elif state=='impact':
        mood='squeeze'
        height=(.86,.68,.77,1.015,.98)[i]
        width=1+(1-height)*.10
        swivel=-23*push
        hy=7*push
        flutter=-24*push
        if 0<i<3: top+=line('M52 179L41 170M159 176L173 168M162 181L179 179',4.1,GOLD)
    elif state=='dizzy':
        rem=min(1,(1-t)*3)
        sway=sin(2.4*p)*rem
        mood='dizzy' if i<16 else 'sleep' if i<18 else ''
        tilt=11*sway
        swivel=-19*rem
        wind=-10*sway
        hy=12*rem
        hx=-4*sway
        lag=14*sway
        swish=2.8*sway
        kick=12*sway
        angle=24*sway
        x=130+13*sway
        y=150
        for j in range(3):
            v=p*1.66+j*TAU/3
            s=spark(109+62*cos(v),38+21*sin(v),rem*(.9+.27*sin(v)),v*36)
            if sin(v)<-.2: back+=s
            else: top+=s
    elif state=='doubleTap':
        mood='joy' if 0<i<5 else ''
        swivel=-17*push
        rise=9*push
        hy=5*push
        flutter=9*push
        kick=8*push
        angle+=15*push
        x-=18*push
        y-=5*push
        if 0<i<5:
            heart=pen('M0 10C-25 -7 -8 -20 0 -7C10 -19 22 -5 0 10Z',RED,3)+line('M-7 -6L-5 -8',2,SHINE)
            top+=g(heart,117,75-42*t,11*w,push,push)
    fore=fore or (x-hands,y+3)
    far=far or (x+hands,y-2)
    toes=paw(89+9*step,172-max(kick,0),-10+kick,True)+paw(131-9*step,172+min(kick,0),7-kick,True)
    ribbon,band=scarf(flutter)
    base=back+tail(swish)+ribbon+toes+torso()+satchel(lag)+band+backhand
    fur=g(face(mood,dx,dy,blink,swivel,wind),hx-3-max(0,-swivel)*.23,hy,tilt,.986,1,113,104)
    props=reach(*far,-1)+g(item,x,y,angle,size,size)+reach(*fore)
    return g(g(base+fur+props,0,-rise,lean,width,height,100,180)+top,-2,0,0,.932,.965,100,180)
