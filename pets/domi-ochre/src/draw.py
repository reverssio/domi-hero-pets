"""Print the 19 Ochre animations as a Pets MCP request. Requires Python 3.10+."""
from dataclasses import dataclass
import json
from math import pi, cos, sin
import sys

import illustration as art
from illustration import INK, MILK, dot, line, move, oval, p, place, rotate_point, star


GOLD, SEA, RED = 'ffc854', '69dcca', 'f56354'
NECK, SHOULDER = (60,68), (49,81)


@dataclass
class Bird:
    # The feet stay on y=111. Lean, crouch and nod from the ankle and neck.
    lean: float = 0
    crouch: float = 0
    nod: float = 0
    reach: float = 0
    dip: float = 0
    sweep: float = 0
    fan: float = 1
    tail: float = 0
    wing: float = 0
    wing_dx: float = 0
    wing_dy: float = 0
    far: float | None = None
    near: float | None = None
    bearing: float = 0
    swing: float = 0
    step: float = 0
    kick: float = 0
    gape: float = 0
    gaze: float = 1
    look: str = 'open'
    broken: bool = False
    tuck: bool = False
    airborne: bool = False
    over: str = ''
    carried: str = ''
    under_bill: str = ''

    def on_head(self, x, y):
        x,y = rotate_point(x,y,self.nod,*NECK)
        return x+self.reach+self.lean, y+self.dip+self.crouch

    def tip(self):
        return self.on_head(*rotate_point(117,82,-self.gape,72,60))

    def render(self):
        body = place(art.tail,angle=self.tail,pivot=(37,85))
        if self.far is not None:
            far = place(art.flight,0,4,self.far,SHOULDER,.85)
            body += move(far,'translate(128 0) scale(-1 1)')
        toes = ''
        for side in (-1,1):
            foot = art.foot if side < 0 else move(art.foot,'translate(128 0) scale(-1 1)')
            height = max(0,self.kick*side)
            pivot = (64+13*side,97)
            if self.airborne:
                toes += place(foot,self.step*side,5-height*.4,side*(23-height),pivot)
            else:
                toes += place(foot,side*(self.step+height*.55),-height*.84,-side*height*2,pivot)
        body += art.torso
        head = art.crest(self.sweep,self.fan)+art.face(self.look,self.gaze,self.gape)
        head = place(head,self.reach,self.dip,self.nod,NECK)
        compass = place(art.compass(self.bearing,self.broken),angle=self.swing,pivot=(71,70))
        wing = place(art.wing,self.wing_dx,self.wing_dy,self.wing,SHOULDER)
        if self.near is not None:
            wing = place(art.flight,angle=self.near,pivot=SHOULDER,scale=.93)
        if self.tuck:
            body += art.scarf + compass + wing + self.under_bill + head
        else:
            body += head + art.scarf + wing + compass
        return art.svg(toes + place(body,self.lean,self.crouch)
                       + self.carried + self.over)


def idle(t):
    bird = Bird(nod=2*t, sweep=-6*t, fan=1-.1*t, tail=6*t, wing=3*t, bearing=10*t)
    if t < 0:
        bird = Bird(look='shut',nod=1,dip=1,sweep=-4,fan=.95,tail=3,wing=2,bearing=4)
    return bird


def thinking(t):
    bird = Bird(nod=-15+4*t, reach=-2, sweep=18+7*t, fan=.77, tail=-9+5*t,
                wing=30+6*t, wing_dy=-2, wing_dx=-5, swing=-18, bearing=-48+30*t,
                look='peek', gaze=-1.15)
    for x,y,r in [(93,29,2.6),(101,20,3.6),(114,13,6+t)]:
        bird.over += dot(x,y,r,GOLD,1.9)+dot(x-1,y-1,r*.48,MILK)
    return bird


def peck(t):
    nod = [7,14,10,17,12,20][t]
    return Bird(nod=nod, crouch=2, reach=1-t-max(0,t-1), sweep=-28-nod, fan=.68,
                tail=nod,wing=11+nod/3,wing_dy=-5,gaze=1.4,tuck=True)


def working(t):
    # Each downstroke leaves another ink dot on the unfolded chart.
    bird = peck(t)
    chart = art.chart
    for beat in range(1,t+1,2):
        x,y = peck(beat).tip()
        chart += dot(round(x,2),round(y,2),2.1,'344761')
    bird.under_bill = place(chart,0,-bird.crouch)
    return bird


def juggling(t):
    a = sin(2*pi*t)
    bird = Bird(crouch=4,nod=-8+7*a,sweep=-28,fan=.55,near=11+13*a,far=6-15*a,
                gaze=1.25*a, bearing=360*t, tail=9-8*a)
    for i,color in enumerate((GOLD,SEA,RED)):
        phase = 2*pi*(t+i/3)
        x = 64-49*cos(phase)
        y = 54-41*max(0,sin(phase))+35*max(0,-sin(phase))
        # Toss over the folded crest, then catch at the scarf.
        bird.over += star(x,y,.99,color)
    return bird


def sweeping(t):
    bird = Bird(nod=2*t, dip=-2*t, lean=2*t, reach=-6+3*t, tail=18*t,
                sweep=-21+6*t,fan=.74,wing=19*t,wing_dx=-3, bearing=15*t)
    x,_ = bird.tip()
    bird.carried = place(art.broom,x,81)
    bird.over = dot(117+2*t,106-2*t,2.3,GOLD,1.5) + dot(119,101-3*t,1.7,SEA,1.2)
    return bird


def notification(t):
    bird = Bird(nod=-6+t*3,reach=-5,dip=-1,lean=-2,wing=-30,tail=18-6*t,
                sweep=8+6*t,fan=1.15,swing=11,bearing=24*t,gaze=0)
    x,y = bird.tip()
    bird.carried = place(art.letter,x,y-1,8*t)
    bird.over = place(line('M102 39L108 33M105 46L115 43',INK,5)
                      + line('M102 39L108 33M105 46L115 43',GOLD,2.6),0,-3*t)
    return bird


def attention(t):
    bird = Bird(nod=-20*t,reach=-2*t,sweep=21*t,fan=1+.28*t,tail=-8*t,
                near=42*t,far=74*t,gape=14*t,look='laugh',swing=-12*t,bearing=48*t)
    for x,y,size in [(11,32,.71),(30,18,.45),(112,14,.9),(99,26,.54)]:
        bird.over += star(x,y+6*(1-t),size*(.5+.5*t),GOLD)
    return bird


def error(t):
    bird = Bird(look='worried',nod=14+4*t,dip=3,reach=-3,tail=-13,wing=-29,
                sweep=-60+6*t,fan=.44,broken=True,swing=10*t,crouch=3,gaze=-1)
    mark = p('M-5 -12H5L3 4H-3Z',RED,2.3) + dot(0,11,3.8,RED,2)
    bird.over = place(mark,109,36+4*t,10*t)
    return bird


def sleeping(t):
    bird = Bird(nod=10+t,dip=9+1.25*t,reach=-5,sweep=-54,fan=.38,tail=5-t,
                wing=8+4*t,crouch=5,tuck=True,look='shut',wing_dx=5)
    snooze = 'M88 44h9l-9 9h10M102 25h12l-12 12h13'
    bird.over = place(line(snooze,INK,5.3)+line(snooze,MILK,2.6),0,3*t)
    return bird


def waking(t):
    if t == 0:
        return sleeping(0)
    if t == 1:
        return idle(0)
    v = sin(pi*t)
    return Bird(nod=10*(1-t)-25*v,dip=9*(1-t),reach=-5*(1-t),sweep=-54*(1-t)+13*v,
                fan=.38+.62*t,tail=5-14*v,near=39*v,far=65*v,crouch=5*(1-t),
                look='shut' if t < .6 else 'peek',gape=19*v,bearing=-48*v)


def tap(t):
    if t == 0:
        return idle(0)
    v = abs(t)
    bird = Bird(lean=2*t,nod=12*t,dip=4*v,reach=4*t,sweep=-20*v,fan=1+.2*v,
                tail=19*t,wing=22*t,kick=-7*t,step=3*v,swing=-18*t,
                gaze=-1.45 if t>0 else 1.65,look='winkL' if t>0 else 'winkR')
    if t > 0:
        bird.near = 23*v
        bird.over = star(15,54-9*v,v*.92,SEA)
    else:
        bird.far = 27*v
        bird.over = star(114,51-9*v,v,GOLD)
    return bird


def tickle(t):
    bird = Bird(look='laugh',gape=16,nod=-14+7*t,tail=9-13*t,sweep=15*t,fan=1.12,
                wing=13+24*t,wing_dx=-4,wing_dy=-5,far=-7-9*t,swing=-13*t,kick=5*t)
    shakes = 'M9 52q-4 6 0 10M15 55q-2 4 0 8M105 29q6 3 6 10M110 24q8 4 9 12'
    bird.over = place(line(shakes,INK,4)+line(shakes,GOLD,2.2),0,3*t)
    return bird


def annoyed(t):
    bird = Bird(look='angry',gaze=-1.3,nod=-5,reach=-5,wing=-18,wing_dx=9,
                sweep=-47,fan=.31,tail=31+12*t,crouch=4,swing=-8,bearing=-35+12*t)
    bolt = p('M3 -14L-10 2H-2L-6 13L10 -4H1Z',RED,2)
    bird.over = place(bolt,105,30+3*t,9*t)
    return bird


def drag(t):
    return Bird(near=28+29*t,far=33+36*t,tail=15-15*t,nod=-4+6*t,gape=14,airborne=True,
                sweep=23,fan=1+.17*t,kick=9*t,step=4,swing=17*t,bearing=-32*t)


def walk(t):
    stride, lift = cos(2*pi*t),sin(2*pi*t)
    return Bird(nod=4+3*lift,reach=2*stride,crouch=-1.4*abs(lift),
                sweep=-13-5*lift,fan=.88,tail=-12*stride,wing=16*stride,
                kick=8*lift,step=6*stride,swing=11*stride,bearing=-11*stride)


def dance(t):
    bird = Bird(look='laugh',nod=-5+9*t,lean=2*t,reach=-2,sweep=-13*t,fan=.96,
                tail=10*t,near=11+30*t,far=11-30*t,step=6*abs(t),kick=11*t,
                swing=21*t,bearing=60*t,gape=8)
    note = p('M-1 4V-10L8 -6V-1L2 -4V5Z',GOLD,1.6)+oval(-4,5,5,3.5,GOLD,1.6)
    bird.over = place(note,109,23-4*t,14*t) + place(note,13,18+5*t,-12*t,scale=.75)
    return bird


def eat(t):
    nod = [7,18,22,15,-4,-18,-12,0][t]
    bird = Bird(nod=nod,reach=-2,dip=1,tail=nod*.74,sweep=-nod-13,fan=.83,wing=nod*.72,
                look='laugh' if 5 <= t <= 6 else 'open',gape=14 if t==5 else 0)
    if t < 2:
        bird.over = place(art.berry,103,103)
    elif t < 6:
        x,y = bird.tip()
        if t == 4:
            x,y = x-7,y-3
        elif t == 5:
            x,y = bird.on_head(92,65)
        bird.over = place(art.berry,x,y,10*t,scale=.93 if t < 5 else .68)
    return bird


def special(t):
    # Fold back, flick the crest forward, draw the detour, then let the ink lift away.
    if t==0:
        return idle(0)
    if t==1:
        return Bird(nod=8,sweep=-37,fan=.57,tail=17,wing=-8,crouch=4)
    strength = min(1,(12-t)/3)
    bird = Bird(nod=-19*strength,reach=-3*strength,wing=(26+5*sin(pi*t/3))*strength,wing_dx=-4*strength,
                sweep=24*strength,fan=1-.17*strength,tail=13*strength,gape=7*strength,
                swing=9*strength,bearing=36*t)
    # Chart the route from the white band at the tip of the forward crest feather.
    tip = rotate_point(59,13,-15+bird.sweep+44*bird.fan,62,49)
    start = bird.on_head(*tip)
    path = [start,(72,11),(83,16),(90,28),(104,29),(114,18)]
    pts = path[:max(1,t-1)] if t<=8 else path[t-8:]
    d = 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
    if len(pts)>1:
        bird.over = line(d,INK,5)+line(d,SEA,2.6)
    for x,y in pts[:-1]:
        bird.over += dot(x,y,3.6,GOLD,1.7)+dot(x,y,1.6,MILK)
    bird.over += star(*pts[-1],1.04 if t in (7,8) else .66,GOLD)
    if t in (7,8,9):
        bird.over += star(105,10,.37,RED)+star(119,33,.42,SEA)
    return bird


def clip(fn, steps, ms, order=None, loop=True):
    frames = [fn(t).render() for t in steps]
    data = dict(svg=frames,ms=ms,loop=loop)
    if order is not None:
        data['order']=order
    return data


def animations():
    rock = [0,1,0,2]
    cycle = [-1,0,1]
    return dict(
        idle=clip(idle,[0,.5,1,-1],[1240,410,460,325,105,480],[0,1,2,1,3,0]),
        thinking=clip(thinking,cycle,[520,240,640,310],[0,1,2,1]),
        working=clip(working,range(6),175),
        juggling=clip(juggling,[i/9 for i in range(9)],120),
        sweeping=clip(sweeping,cycle,195,[0,1,2,1]),
        notification=clip(notification,[0,1,-1],[640,410,600,410],rock),
        attention=clip(attention,[0,.5,1],[130,145,720,180,210],[0,1,2,1,0],False),
        error=clip(error,[0,1,-1],[200,160,150,150,620],[0,1,2,1,0],False),
        sleeping=clip(sleeping,[0,1,-1],[850,760,900,730],rock),
        waking=clip(waking,[0,.2,.5,.73,1],[180,190,450,210,330],loop=False),
        tapLeft=clip(tap,[0,.55,1],[95,115,180,115,120],[0,1,2,1,0],False),
        tapRight=clip(tap,[0,-.55,-1],[95,115,180,115,120],[0,1,2,1,0],False),
        tickle=clip(tickle,[0,1,-1],107,rock+rock+[0],False),
        annoyed=clip(annoyed,[0,1,-1],[140,110,150,110,450],[0,1,2,1,0],False),
        drag=clip(drag,[0,1,-1],130,rock),
        walk=clip(walk,[i/8 for i in range(8)],108),
        dance=clip(dance,[0,.65,1,-.65,-1],140,[0,1,2,1,0,3,4,3]),
        eat=clip(eat,range(8),[330,135,190,115,115,170,285,400],loop=False),
        special=clip(special,range(12),[120,190,125,120,120,120,120,240,385,120,125,125,200],
                     [*range(12),0],False))


def request():
    lines = dict(
        hello=['Ever been down that little path by the creek?'],
        name=["I'm Ochre. I draw the maps for Domi."],
        work=['Let me pencil this in.'],
        waiting=['Which way from here? {chat} needs your answer.'],
        done=['Found it! I marked the spot.'],
        error=['My compass cracked. Where did we last turn?'],
        wake=['Did we pass the old bridge?'],
        nap=["I'll sleep under the map."],
        bye=['Meet you at the bend.'],
        eat=['I marked this berry bush last spring.'],
        dance=['Two hops east, one hop west.'])
    return dict(
        id='domi-ochre',name='Ochre',width=160,height=160,scale=1,pixel_art=False,
        anchor={'x':80,'baseline':138.75},contentBox={'x':8,'y':7,'w':141,'h':134},
        animations=animations(),roam={'anim':'walk','faces':'right'},apply=False,
        antigem=dict(emoji='🧭',tag='Compass hoopoe',treat='🍒',
                     about='Ochre hates shortcuts. How else will we find out where that creek goes?',
                     special=dict(name='Sky Atlas',anim='special',emoji='🧭',line='The long way goes past the falls.'),
                     motion=dict(bob=0,breathe=0,tilt=.17,squash=.13,spin=False,shadow=.18,size=1),
                     lines=lines))


if __name__=='__main__':
    json.dump(request(),sys.stdout,ensure_ascii=False)
