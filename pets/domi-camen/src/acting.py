"""Camén's animation keys. Original artwork and performances © reverssio, CC BY-NC 4.0."""
from portrait import *
from math import sin, cos, pi

def pose(a,x=0,y=0,t=0,w=1,h=1,cx=100,cy=96):
    if not any((x,y,t,w!=1,h!=1)):return a
    return g(a,f'translate({x+cx:.3f} {y+cy:.3f}) rotate({t:.3f}) scale({w:.4f} {h:.4f}) translate({-cx} {-cy})')

def mouth(kind):
    if kind=='nip':
        return (p('M367 458Q386 455 411 448L448 450Q439 484 410 483Q379 483 367 458Z','#643e40',ink,5)+
                p('M382 458L394 457L391 467Q386 465 382 458ZM425 455L436 454L431 464Z',chin))
    if kind=='lick':
        return p('M384 458Q408 443 430 454C460 454 478 429 468 414C485 413 500 460 453 473Q408 486 384 458Z','#d58483','#834f54',4)+pen('M421 465Q455 470 468 447','#f4bfaf',5)
    if kind=='wash':
        return p('M379 458L415 449L441 453C448 498 430 518 403 508Q384 504 379 458Z','#da9492','#784647',5)+pen('M410 458L410 484','#b95761',3)
    if kind=='call':
        return p('M373 458L410 449L449 449C435 497 389 499 373 458Z','#523737',ink,5)+p('M388 473Q409 458 432 470Q408 493 388 473Z','#ec9892')
    if kind=='pout':
        return pen('M366 468Q390 447 411 450L453 463','#403c36',7)
    return ''

def face(mood='',gaze=0):
    closed=mood in ('rest','lick','wash','nip','pout','grin','tight')
    lid={'blink':.36,'wide':1.36,'dream':.6}.get(mood,1)
    art=head(closed,gaze,mouth('call' if mood=='grin' else mood),lid)
    if mood=='dizzy':
        sw='M-8 3C-5 10 8 7 6 -2C3 -14 -14 -12 -14 0C-14 18 13 18 14 1C15 -8 9 -15 2 -16'
        a=e(0,0,14,15,'#efdfbe')+pose(pen(sw,ink,4),w=.83,h=.83,cx=0,cy=0)
        art+=g(a,'translate(82 71)')+g(a,'translate(125 66) scale(.89 .89)')
    return art

def cat(m='',x=0,y=0,t=0,*,sit=True,left=0,right=0,tail=0,gaze=0,w=1,h=1,tilt=0):
    def play(part,art):
        if part=='head':return pose(face(m,gaze),x+(0 if sit else -3),y+(3 if sit else 0),t+(0 if sit else 1),w,h)
        if part=='tail':
            return pose(art,t=tail,cx=151 if sit else 122,cy=147 if sit else 130)
        a,b=(left,1) if part=='left' else (right,-1)
        return pose(art,y=-a,t=b*a*.57,cx=100-b*19,cy=124)
    return pose(front(sit,actor=play),t=tilt,cy=180)

def heart(x,y,r):
    a=p('M0 9C-3 5 -13 -1 -9 -7Q-5 -12 0 -6Q6 -12 9 -6C12 -1 5 5 0 9Z','#cf6161','#833e46',1.3)+pen('M-7 -4Q-6 -7 -4 -6','#ffc9ac',1.7)
    return g(a,f'translate({x} {y}) scale({r})')

def hand(x,y,angle=0):
    # Fingertip against his cheek, then his chin. The sleeve stays clear of the face.
    a=p('M8 -7C2 -7 -3 -1 2 5Q6 9 22 8L28 17Q32 21 36 20Q38 26 46 25Q51 30 56 27L68 22L70 -1Q55 -14 41 -11L26 -7Z','#e9ac83','#543932',2.2)
    a+=p('M4 -3Q4 -7 14 -5L17 0L7 2Q3 2 4 -3Z','#f4d1b3')
    a+=p('M6 5L28 4L35 14L52 21L62 15L57 26L50 26L40 23L33 18L24 7Z','#c88666')
    a+=pen('M23 8L39 7M36 20L32 13M46 25L42 18M49 -6L57 -3','#865540',1.8)
    a+=p('M59 -12L78 -13L80 27L60 31Q51 10 59 -12Z','#386a59',ink,2.3)+pen('M63 -7L64 24M69 -6L71 23','#9ac4a4',2)
    # Foreshorten the sleeve as it enters from the edge.
    reach=min(.84,(195-x)/86)
    return g(a,f'translate({x} {y}) rotate({angle}) scale({reach} {min(.82,reach+.16)})')

def dish(servings):
    a=e(102,167,41,9,'#134338')+e(102,166,37,6,'#382f27')
    for x,y in [(78,164),(125,164),(104,164),(90,160),(115,160),(103,157),(89,154),(118,154),(101,151)][:servings]:
        a+=p(f'M{x-6} {y}q2 -8 10 -4q6 5 0 9q-12 3 -10 -5Z','#c58145','#73442c',1.4)+e(x-2,y-2,2,1,'#ffe0a5')
    a+=p('M61 166Q100 180 143 166L136 188Q110 198 68 188Z','#589588',ink,2.7)
    a+=p('M68 172Q99 181 137 173L134 179Q100 186 71 177Z','#abe4cc')+pen('M76 181L79 185','#edfbdf',3)
    a+=e(103,186,4,3,chin)+e(98,182,1.6,2,chin)+e(103,180,1.6,2,chin)+e(108,182,1.6,2,chin)
    return a

def loaf(v=0,m='rest',t=0):
    body=pose(bob(),-12,30,t=-4+v*7,cx=160,cy=110)
    body+=p('M42 145Q57 96 123 100C170 99 189 177 149 188Q118 193 64 188C42 185 34 164 42 145Z','url(#coat)',ink,3)
    body+=both(p('M41 158L60 144L50 156L63 152L42 168ZM46 172L72 160L56 178Z',dark))
    body+=p('M51 170Q100 178 151 164L140 184Q74 197 55 182Z',milk)+both(e(79,184,16,6,chin))
    return body+pose(face(m),0,62+v*1.6,t,.96,.90+v*.02)

def chow(depth,n):
    a=cat('rest' if depth>0 else 'lick',y=24+depth*22,t=-3+4*depth,tail=-15+depth*10)
    return a+dish(n)

def nuzzle(sink):
    a=cat('nip',8,6+sink,-4,right=6-sink)+hand(112,116+sink,3)
    # One rounded milk tooth. The muzzle overlaps the end of the finger.
    lip=p('M107 112Q112 113 119 110Q125 113 130 111L129 114Q124 117 119 114Q112 117 107 112Z',chin)
    lip+=p('M121 114Q125 116 128 114Q126 124 121 114Z',chin,'#4b3731',1.1)
    lip+=pen('M109 114Q113 116 119 113Q124 116 130 113','#423836',1.6)
    return a+g(lip,f'translate(0 {sink})')

def hunger():
    # Each pair is a hold in ms and a complete drawing. Anchor the approach at the paws.
    keys=[]
    def hold(ms,a):keys.append((ms,a))
    for i in range(8):
        q=i/7
        hold(140,pose(cat(gaze=7,left=[0,8,12,4,0,0,0,0][i],right=[0,0,0,0,7,12,5,0][i],sit=False,
                          t=3*sin(q*2*pi),y=2*cos(q*4*pi),tail=12*sin(q*2*pi)),x=-13*(1-q),y=-11*(1-q),w=.8+.2*q,h=.8+.2*q,cy=190))
    # Ask for the hand and put his cheek right into it.
    hold(360,cat('call',5,3,6,right=11,gaze=9)+hand(164,99,-24))
    for i in range(6):
        q=i/5
        hold([160,180,210,240,240,340][i],cat(['','blink','rest','rest','rest','rest'][i],6+7*q,3+5*q,7+10*q,
            right=11-10*q,gaze=9,tail=-12*q)+hand(153-4*q,96+5*q,-19+7*q))
    for i,(x,y,a) in enumerate([(151,96,-10),(155,86,-15),(156,76,-25),(155,69,-31),(157,77,-26),(157,87,-14),(149,94,-10),(141,102,0)]):
        hold(200,cat('rest',9,5-4*sin(pi*i/7),14-8*sin(pi*i/7),tail=-14+12*sin(i*1.2))+hand(x,y,a)+
             (heart(35-i*2,77-6*i,[.3,.6,1,1.1,.95,.6,.3][i]) if i<7 else ''))
    hold(190,cat('blink',6,4,6)+hand(131,111,1))
    hold(140,cat('wide',7,3,0,gaze=9)+hand(119,118,0))
    hold(115,nuzzle(0))
    hold(190,nuzzle(2)+heart(174,40,.82))
    hold(150,cat('rest',6,3,0)+hand(136,114,3)+heart(172,29,1.03))
    hold(240,cat('wide',4,4,6,gaze=10)+hand(167,109,5))
    hold(400,cat('',-5,6,-9,gaze=-9,tail=7))
    hold(380,cat('',4,10,8,gaze=10,tail=-10))
    hold(360,cat('call',2,2,-3,right=16,tail=-17))
    hold(190,cat(y=8,gaze=6)+pose(dish(9),15,0,w=.65,h=.65,cy=190))
    hold(180,cat(y=16)+dish(9))
    for i in range(3):
        for d,ms in ((.45,140),(1,210),(.84,125),(.18,140),(0,210)):
            hold(ms,chow(d,9-i*3-(2 if d<.4 else 0)))
    hold(290,cat('lick',y=13,t=4)+dish(0))
    hold(200,cat('rest',y=18,t=5)+pose(dish(0),x=12,w=.6,h=.6,cy=190))
    hold(210,cat('rest',y=32,t=5))
    hold(240,loaf(0,'blink',4))
    hold(680,loaf(1,'rest',1))
    hold(430,loaf(0))
    return keys

def knead(f):
    # Weight rocks away from the paw that lifts.
    return cat('rest',2*f,10-abs(2*f),5*f,left=max(f*13,0),right=max(-f*13,0),tail=-6*f)

def chinrub(f):
    return cat('rest' if f>.33 else 'blink',x=9*f,y=-2*f,t=15*f,left=4*f,tail=-11*f)

def lick(f):
    a=cat('wash' if f>.65 else 'rest',-6*f,7*f,-12*f,tail=-12*f,left=12+6*f)
    b=p('M68 158Q42 145 51 123Q53 115 60 119Q64 110 70 116Q79 113 81 127Q83 145 96 145L81 159Z','url(#cheek)',ink,2.2)
    b+=pen('M60 119L61 125M70 116L70 123M54 138L69 143','#b7ab9b',1.8)
    return a+pose(b,x=13*f,y=19*(1-f),t=8*f,cx=78,cy=149)

def stretch(f):
    # Head dips while white paws reach ahead of the sternum.
    rest=pose(cat('rest',y=f*22,tail=-22*f),h=1-.13*f,cy=186)
    reach=p('M63 139Q62 152 45 169Q30 172 32 185Q36 194 57 191L86 162Z','url(#coat)',ink,2.6)
    reach+=p('M58 150L77 158L73 163L55 154M51 159L68 166L61 170L49 164Z',dark)
    reach+=p('M46 170Q33 174 33 184Q34 192 56 190L66 178L57 170L56 174Z',chin)+pen('M41 190Q38 184 42 181M49 190Q47 185 50 182',shadow,1.7)
    return rest+both(pose(reach,x=20*(1-f),w=.59+.41*f,h=.44+.56*f,cx=68,cy=189))

def lift(f,style='wave'):
    base=cat('grin' if style=='wave' else 'call',-3*f,4,-6*f,right=12+8*f,tail=-10*f)
    a=p('M113 163Q133 156 135 127Q134 114 146 101L167 102Q171 160 139 171Q125 176 113 163Z','url(#coat)',ink,2.8)
    a+=p('M136 126L150 132L166 130L165 136L138 133M135 139L161 144L159 151L133 144Z',dark)
    a+=p('M135 119Q126 112 130 104Q127 95 137 94Q141 85 148 90Q156 83 160 94C174 89 181 125 151 126L148 120L142 125Z',chin,ink,2.5)
    a+=p('M143 110Q146 103 153 108Q163 120 150 117Q133 120 143 110Z','#b87875')
    for x,y in [(137,103),(146,98),(155,98),(164,103)]: a+=e(x,y,3,4,'#d6968a')
    return base+pose(a,x=-5*(1-f),y=13*(1-f),t=45*(1-f),h=.55+.45*f,cx=130,cy=155)

def walk(i,air=False):
    # Two pairs of independently planted legs, in diagonal opposition.
    z=2*pi*i/8
    def limb(x,z,back=False):
        step=cos(z); lift=max(0,sin(z))
        a=p('M-10 -9Q-15 4 -8 18L-7 35Q-20 38 -18 45Q-18 54 7 49L12 17Q15 -1 11 -11Q-1 -24 -10 -9Z','#504d4a' if back else 'url(#coat)',ink,2.5)
        a+=p('M-10 7L11 11L11 16L-9 12M-8 19L10 24L9 28L-8 24Z',dark)
        a+=p('M-6 33L1 36L7 33L8 36L6 48Q-24 53 -14 40L-6 36Z',shadow if back else chin)
        a+=pen('M-11 48L-10 44M-5 49L-5 44','#aa9f94',1.4)
        angle=(56 if x<95 else -52)+step*8 if air else 23*step
        return g(a,f'translate({x} {140-lift*11}) rotate({angle})')
    a=limb(83,z+pi,True)+limb(148,z,True)
    a+=pose(bob(),-5,1,-34+12*cos(z),cx=156,cy=114)
    a+=p('M50 107Q57 78 96 86Q155 72 174 108Q190 151 150 149L131 144Q82 162 59 143Z','url(#coat)',ink,3)
    a+=p('M53 119L87 94L103 93L92 108L99 105L90 139L129 136L150 129L143 144Q75 167 57 135Z',milk)
    a+=p('M106 87L118 87L124 108L113 99L114 110ZM127 84L150 90L145 99L141 94L138 114ZM148 98L166 98L161 122Z',dark)
    a+=limb(67,z)+limb(144,z+pi)
    a+=p('M129 131Q121 102 143 103Q169 100 159 135L148 143L138 143Z','url(#coat)')+pen('M134 115L148 111M149 116L158 121M138 127L154 124',dark,3)
    a+=pose(face('wide' if air else '',-10),-36,-3+3*cos(2*z),-6+.8*sin(z),.72,.84)
    return pose(a,y=-9 if air else -2,t=3*sin(z) if air else 0,h=.97,cy=190)

def toss(i):
    return pose(walk(i,True),y=-4,t=6*sin(pi*i/4),w=.91,h=.95)

def stagger(i):
    f=i/12
    a=cat('dizzy' if i<9 else ('blink' if i<11 else ''),x=6*sin(f*4*pi),y=14-8*f,t=15*sin(f*4*pi)*(1-f),left=5*max(0,sin(f*4*pi)))
    if i<10:
        for j in range(3):
            z=2*pi*(f*2+j/3)
            pt='M0 -8L2 -3L9 -2L4 2L5 8L0 5L-6 8L-5 2L-9 -3L-3 -3Z'
            a+=g(p(pt,'#f5c256','#825c35',1.4),f'translate({100+52*cos(z)} {23+10*sin(z)}) rotate({i*26})')
    return a

def study(i,activity):
    z=pi*i/4
    base=cat('blink' if i==5 else '',x=4*sin(z),y=2+4*cos(z),t=7*sin(z),gaze=10*cos(z),left=20 if activity in ('thinking','sweeping') else 0)
    def typing(x,y,angle):
        a=p('M-13 0Q-15 -26 0 -30Q16 -31 13 2Q19 13 11 17L-11 17Q-20 11 -13 0Z','url(#coat)',ink,2.4)
        a+=p('M-12 -17L8 -13L12 -15L12 -9L3 -6L5 -9L-12 -12Z',dark)
        a+=p('M-13 0L-8 -5L-5 -2L1 -6L3 -3L11 -6L12 3Q18 9 10 15H-10Q-17 10 -13 0Z',chin)
        a+=pen('M-5 15L-4 9M4 15L5 9',shadow,1.6)
        return pose(a,x,y,angle,cx=0,cy=0)
    if activity=='thinking':
        return base+typing(86+3*sin(z),125,196+sin(z)*9)
    if activity=='working':
        a=p('M42 153L147 153L166 184L48 184Z','#56817c',ink,2.7)
        a+=pen('M51 160L145 160M53 167L149 167M57 174L155 174M67 156L72 181M86 157L91 181M105 156L110 181M124 156L129 181M140 157L146 180','#d2e5d4',1.55)
        return cat(gaze=6*sin(z),y=12+sin(z)*2,t=5*cos(z),left=9+9*sin(z),right=9-9*sin(z))+a+typing(77,163-8*sin(z),6)+typing(122,163+8*sin(z),-6)
    if activity=='juggling':
        a=cat('wide',gaze=10*cos(z),left=10+9*sin(z),right=10-9*sin(z))
        for j,c in enumerate(('#d27a52','#429c80','#dbac51')):
            angle=z+2*pi*j/3
            yarn=e(0,0,11,11,c)+pen('M-7 -7Q-4 3 6 7M-10 -2Q-6 8 1 10M-4 -9Q-1 0 9 3M-4 1L5 -7','#feedd3',1.6)
            a+=g(yarn,f'translate({100+78*cos(angle)} {125+50*sin(angle)}) rotate({angle*55})')
        return a
    # A sweeping paw rolls three stray skeins into a basket.
    basket=p('M102 152L169 152L162 185L110 185Z','#b97e4c',ink,2.8)+pen('M109 158H165M111 166H163M113 174H161M119 154L124 184M135 154L136 184M151 154L148 184','#efc78c',2.2)
    a=base
    for j,c in enumerate(('#ce7856','#86aea1','#e2b865')):
        u=min(1,max(0,(i-j)/4))
        a+=e(36+26*j+(86-11*j)*u,172-32*sin(pi*u)-23*u,11,11,c)
    return a+basket+typing(53+55*min(i/5,1),161,38-11*i)
