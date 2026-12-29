"""Draw Wick's original SVG poses. Run from any folder with Python 3.10+."""
from math import pi, sin, cos
import json
from xml.etree import ElementTree as ET
from illustration import wick, p, line, oval, dot, move, mirror, eye, group, OUT, INK, MILK, svg

# The same skeleton and neutral pose are shared by every clip. Keep the feet
# on y=110 unless Wick deliberately takes flight or steps forward.
parts = {g.attrib['id']: ET.tostring(g, encoding='unicode')
         for g in ET.fromstring('<g>' + wick() + '</g>')}
GOLD, SEA, RED, PAPER = 'ffcb54', '43beaa', 'e85d53', 'fff0b8'
def place(art, x=0, y=0, angle=0, pivot=(64, 64), zoom=(1, 1)):
    a, b = pivot
    return move(art, f'translate({x:.2f} {y:.2f}) translate({a} {b}) rotate({angle:.2f}) '
                f'scale({zoom[0]:.3f} {zoom[1]:.3f}) translate({-a} {-b})')

def mote(x,y,r):
    return dot(x,y,r,GOLD,1.7) + dot(x-r*.19,y-r*.19,r*.55,MILK)

def pose(name, phase):
    k = phase
    a, v = sin(2*pi*k), sin(pi*k)
    fold = .03
    rise = turn = tip = pitch = spread = gaze = drop = 0
    left = right = foot = walk = 0
    head = 'bright'
    mouth = 'smile'
    lamp = parts['lamp']
    foreground = background = ''
    lx, ly, la = 0, 0, 0
    if name == 'idle':
        fold = [0,.09,.14,.1,.04][k]
        pitch = [0,1,2,1,0][k]
        tip = [0,-3,-4,-1,0][k]
        if k == 3: head = 'blink'
    elif name == 'thinking':
        turn, gaze, tip = -8+4*a, -1.5, 12-5*a
        fold, left, right, mouth = .29+.09*a, -41+6*a, 14, 'small'
        lx, ly, la = 7, 2, 8
        foreground = mote(95,36,2.9)+mote(102,25,4+a)+mote(110,13,5.5)
        if k == .5: head = 'blink'
    elif name == 'working':
        fold, turn, pitch, gaze, mouth = .31+.1*a, 4*a, 4+2*a, .6, 'small'
        left, right, lamp = -16+22*a, 12-21*a, ''
        desk = p('M37 80H91L87 103H41Z','153e50',2.5)
        desk += p('M40 83H88L85 98H43Z','20645e')+line('M47 88L51 91L47 94M55 94H60','caffbb',2.1)
        desk += p('M32 101H96L92 106H36Z',GOLD,2.1)
        foreground = desk+line(f'M{65+6*a} 90h5',GOLD,2)
    elif name == 'notification':
        turn, fold, gaze, tip = -7+4*a, .42+.08*a, 1, -8
        mouth, lamp = 'small', p('M44 74H84V99H44Z',PAPER,2.6)
        lamp += p('M44 74L64 89L84 74Z','fffbdf',1.6)+dot(64,88,5,RED,1.5)+dot(63,87,1.7,MILK)
        ly=la=-2*a
        left, right = -6, 6
    elif name == 'attention':
        turn, rise, fold, head, mouth = -4*v, -4*v, .35*(1-v), 'laugh', 'grin'
        left,right=-126*v,126*v
        ly=-7*v
        for side in (-1,1):
            for j in range(3):
                foreground+=mote(round(64+side*(34+11*v+5*j),1),round(62-v*24+11*j,1),1.6+v)
    elif name == 'error':
        turn, pitch, tip, fold, head, mouth = 6+3*a,6,18,.43,'worry','frown'
        lx,ly,la=-5+2*a,4,-14
        lamp += p('M58 84H71L69 94H59Z','5d4750')+line('M65 84L62 88L66 91L64 94',RED,1.5)
        right=50
        foreground=move(p('M91 21Q92 15 101 18L98 35L92 35Z',RED,2)+dot(94,41,3.5,GOLD,1.7),f'translate(0 {a*3:.2f})')
    elif name in ('sleeping','waking'):
        asleep = 1 if name=='sleeping' else 1-k
        fold, drop, pitch, turn, tip = .58*asleep, 9*asleep, 12*asleep, -14*asleep, 30*asleep
        if asleep > .2: head = 'blink'
        if name=='sleeping':
            mouth, pitch, ly = 'small', 12+a*1.5,2
            foreground=move(line('M90 56h8l-8 9h9M102 40h11l-11 12h11',INK,4.5)+line('M90 56h8l-8 9h9M102 40h11l-11 12h11',PAPER,2), f'translate(0 {2*a:.1f})')
        else:
            left, right = -94*v,94*v
            mouth='yawn' if v>.5 else 'smile'
    elif name in ('tapLeft','tapRight'):
        side=1 if name=='tapLeft' else -1
        turn, tip, fold, spread = 11*v*side, 8*v, .12*v, 6*v*side
        left, right = (-66*v,0) if side>0 else (0,66*v)
        head='winkL' if side>0 else 'winkR'
        if k==0 or k==1: head='bright'
        ly,la=-1,side*9*v
        mouth='grin'
    elif name == 'tickle':
        head,mouth,turn,rise,fold='laugh','grin',7*a,-abs(a)*3,.1+.22*abs(a)
        left,right=-48-23*a,48-23*a
        ly=-3
    elif name == 'annoyed':
        fold,tip,head,mouth,turn=.47,26,'stern','frown',-4+3*a
        left,right,la,ly=-13,13,-7,4
        foreground=move(line('M91 25q4 4 8 0m-5 4q3 4 0 7m5-7q4-4 8 0m-5-5q-3-4 0-7', RED,3),f'translate({a*2:.2f} 0)')
    elif name == 'drag':
        turn, pitch, tip, head, mouth, fold=4*a,2,-12,'bright','yawn',.36+.1*a
        left,right,foot=-112,112,6*a
        lx,ly,la=5*a,5,-14*a
    elif name == 'walk':
        foot, walk, fold, turn, gaze=13*a,6*a,.27+.05*a,3*a,1
        rise=-2*abs(a)
        lx,ly,la=3*a,-abs(a),6*a
    elif name == 'juggling':
        lamp,turn,gaze,mouth,fold='',-4*a,-a,'grin',.25+.08*a
        left,right=-52-28*a,52-28*a
        for i in range(3):
            q=(k+i/3)%1
            xx=64-42*cos(2*pi*q)
            yy=72-59*max(0,sin(2*pi*q))
            ball=dot(0,0,6.7,[GOLD,SEA,RED][i],1.9)+line('M-5 0Q0 -4 5 0',MILK,1.6)+dot(-1,-3,1.45,MILK)
            ornament=place(ball,xx,yy,q*360,(0,0))
            if yy<69: background+=ornament
            else: foreground+=ornament
    elif name == 'sweeping':
        fold, gaze, turn, lx, la, lamp=.38,1.5,6+5*a,0,0,''
        left,right=-9,32+a*10
        broom=line('M90 60L94 95',INK,6)+line('M90 60L94 95','c7763f',2.5)
        broom+=p('M89 91L100 89L111 103L88 110Z',GOLD,2.2)+p('M88 90L99 87L101 92L90 95Z',SEA,1.9)
        broom+=line('M95 99L96 107M99 97L104 104','bb612e',1.5)
        foreground=place(broom,0,0,17*a,(90,77))
        foreground+=mote(113+4*a,104-abs(a)*5,2.1)+mote(118+3*a,108,1.5)
    elif name == 'dance':
        turn, spread, head, mouth, rise=-9*a,4*a,'laugh','grin',-4*abs(a)
        left,right,foot=-50+49*a,50+49*a,14*a
        fold, la=.19+.12*a,12*a
    elif name == 'eat':
        turn, pitch, fold, tip = 3*a, 6*v, .24, 10
        head='laugh' if v>.82 else 'bright'
        mouth='small'
        lamp = p('M52 87Q50 78 60 76H68Q78 78 76 87Q76 97 64 97Q52 97 52 87Z','bf6634',2.1)
        lamp += p('M53 82Q61 74 74 81L73 86L69 85L67 91L61 86L56 88Z',GOLD,1.3)
        lamp += line('M56 82Q61 79 65 81',MILK,1.4)
        ly, left, right=-12*v,-28*v,28*v
        if k>.5: lamp=place(lamp,0,0,0,(64,87),(.8,.74))
    elif name=='special':
        fly = sin(pi*k)
        fold=.15+.14*sin(k*4*pi)
        turn, gaze, rise, tip=-4*fly,1.2*fly,-5*fly,3*fly
        lx,ly,la=14*fly,-4*fly,-10*fly
        left,right=12*fly,26*fly
        mouth='grin'
        for j in range(4):
            t=min(1,max(0,(k-.08*j)*4))*min(1,4*(1-k))
            if t<.08: continue
            stone = p('M-12 0L0 -5L12 0L0 6Z','cc7036',1.5)+p('M-12 -1L0 -6L12 -1L0 3Z','ffdc66',1.6)+line('M-6 -2L0 -4L6 -2',MILK,1.4)
            foreground+=place(stone,28+j*24,116-j*3,0,(0,0),(t,t))
            foreground+=mote(29+24*j,107-4*j-7*fly,2.4*t)
    else:
        raise ValueError(name)

    # Mirrored geometry hinges about the thorax, with a separate joint for each plume and foot.
    wings=feet=arms=plumes=''
    for side,suffix in ((-1,'-l'),(1,'-r')):
        for kind,deg in [('hindwing',-6),('forewing',10)]:
            joint = (64+side*13,65)
            wings += place(parts[kind+suffix], 0, 0, side*deg*fold, joint, (1-fold,.99))
        feet += place(parts['leg'+suffix],-side*walk, -max(0,side*foot*.56), -side*foot, (64+side*9,96))
        plumes += place(parts['plume'+suffix],0,0,side*tip,(64+side*11,37))
        arms += place(parts['arm'+suffix],0,0,left if side<0 else right,(64+side*19,78))
    face=plumes+parts['face']+parts['cheek-l']+parts['cheek-r']
    for side in (-1,1):
        x=64+side*12
        if head=='blink' or (head=='winkL' and side==-1) or (head=='winkR' and side==1):
            face+=line(f'M{x-5} 52q5 6 10 0',INK,2.5)
        elif head=='laugh':
            face+=line(f'M{x-5} 54q5-9 10 0',INK,2.8)
        else:
            face+=eye(x,52,1.02,'24a18d','b5ffe0',gaze)
            if head=='stern':
                face+=line(f'M{x} 45l{-side*7} 5',INK,3.3)
            elif head=='worry':
                face+=line(f'M{x} 44l{-side*5} -3',INK,2.2)
            else:
                lash=p('M48 48Q44 49 43 45Q43 51 47 52Z',INK)
                face+=lash if side<0 else mirror(lash)
    face+={'smile':line('M60 59Q64 64 68 59',INK,1.9),
           'grin':p('M59 59Q64 61 69 59Q65 70 59 59Z','d45561',1.6),
           'small':oval(64,61,2.4,1.9,INK),
           'yawn':oval(64,61,4,4.5,'b64755',1.8),
           'frown':line('M60 62Q64 57 68 62',INK,2)}[mouth]
    core=wings+feet+parts['body']+parts['ruff']
    lamp=place(lamp,lx,ly,la,(64,87))
    face=place(face,0,pitch,turn,(64,59))
    core += (lamp+arms+face if drop>3 else face+lamp+arms)
    core = place(core,0,rise,spread,(64,110),(1,1-drop*.019))
    return svg(background+core+foreground,160)

# Animation timing in milliseconds. Repeat a pose with order instead of redrawing it.
clips={}
def clip(name, steps, ms, order=None, loop=True):
    if isinstance(steps,int): steps=[i/steps for i in range(steps)]
    clips[name]=dict(svg=[pose(name,t) for t in steps],ms=ms,loop=loop)
    if order: clips[name]['order']=order

clip('idle',range(5),[1240,380,420,100,470,700],[0,1,2,3,4,1])
clip('thinking',4,[500,460,130,470,410,160],[0,1,2,1,3,0])
clip('working',6,155)
clip('juggling',9,115)
clip('sweeping',6,160)
clip('notification',4,[600,400,620,400])
clip('attention',[0,.25,.5,.75,1],[125,160,740,220,460],loop=False)
clip('error',4,[220,185,145,630,180],[0,1,3,1,0],False)
clip('sleeping',4,[990,680,950,700])
clip('waking',[0,.2,.45,.7,1],[260,150,370,180,380],loop=False)
for side in ('tapLeft','tapRight'):
    clip(side,[0,.22,.5,.8,1],[100,115,210,130,160],loop=False)
clip('tickle',6,110,[0,1,2,3,4,5,0],False)
clip('annoyed',4,[160,160,190,200,400],[0,1,0,3,0],False)
clip('drag',4,155)
clip('walk',8,124)
clip('dance',8,142)
clip('eat',[0,.2,.38,.52,.72,.88,1],[320,140,120,210,220,110,410],loop=False)
clip('special',[i/10 for i in range(11)],[130,120,115,145,180,300,180,140,110,110,230],loop=False)

def request():
    return dict(id='domi-wick',name='Wick',width=160,height=160,scale=1,pixel_art=False,
        anchor={'x':80,'baseline':137.5},contentBox={'x':8,'y':12,'w':144,'h':126},
        animations=clips,roam={'anim':'walk','faces':'front'},apply=False,
        antigem=dict(emoji='🏮',tag='Lantern moth',treat='🍯',
            about='Wick carries a lantern even at noon. You never know when a tunnel will turn up.',
            special=dict(name='Lantern Trail',anim='special',emoji='🏮',line='Step where the light lands.'),
            motion=dict(bob=0,breathe=0,tilt=.17,squash=.13,spin=False,shadow=.18,size=1),
            lines=dict(hello=['Is it dark in here, or is it just me?'],name=["Wick. I scout ahead for Domi."],
                       work=["I'll light this bit.", "Pass me the little brass lamp."],waiting=['A letter from {chat}. Can you take it?'],
                       done=['Made it! You can put the lantern down.'],error=['My light went out. Let me check the wick.'],
                       wake=['I heard wings. Oh. Mine.', 'Is it dusk yet?'],nap=['Keep a light on for me?'],bye=['See you at the next bend.'],
                       eat=['A drop of honey for the road.'],dance=['I learned this step from a firefly.'])))

if __name__=='__main__':
    import sys
    json.dump(request(),sys.stdout,ensure_ascii=False)
