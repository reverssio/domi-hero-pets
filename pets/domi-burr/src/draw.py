"""Draw Burr's original SVG poses and print the Pets MCP request to stdout."""
import json
import sys
from math import pi, sin, cos
from illustration import (
    INK, MILK, berry, blossom, bramble, burr_body, burr_face, burr_gauntlet,
    burr_sprout, carrot, dot, expression, firefly, leaf, letter, line, mirror,
    oval, p, place, rake, seedling, svg
)

BOOT, BODY = burr_body()
EAR, MASK, MUZZLE = burr_face()
ARM, MOSS = burr_gauntlet()
SPROUT = burr_sprout()
RED, GOLD = 'ec5542', 'ffcb56'


def paw(tilt, shift, height, swing):
    # Shoulder pads have their own weight. The claws can swing underneath
    # without dragging the moss and berries across Burr's eyes.
    arm = place(ARM,angle=swing,pivot=(32,73))
    return place(arm+MOSS,shift,height,tilt,(32,75))


def head(look, gaze, mouth, stem, ears, headdress):
    eyes, lip = expression(look,gaze,mouth)
    left = place(EAR,-ears*.24,ears)
    right = mirror(place(EAR,-ears*.24,ears))
    return (place(SPROUT,angle=stem,pivot=(64,28))+headdress+left+right+
            MASK+eyes+MUZZLE+lip)


def pose(name, t):
    # Positive arm angles point outward on either side. Reflect the whole
    # right arm around the midline only after bending its elbow.
    a, up = sin(2*pi*t), sin(pi*t)
    turn = bow = lean = rise = shift = drop = 0
    stem = ears = gaze = 0
    look, mouth = 'guard', 'smile'
    left, right = 0, 21
    lx = rx = ly = bend_l = bend_r = 0
    ry = -5
    stride = step = 0
    prop = headdress = above = ''
    if name == 'idle':
        bow = [0,-1,-1.6,0,1][t]
        stem = [0,4,7,-4,-2][t]
        ly, ry = bow, -5+bow
        right += bow*1.6
        if t == 3:
            look = 'sleep'
    elif name == 'thinking':
        look, mouth, gaze = 'soft', 'small', 1.2
        turn, stem, bow, ears = 8+3*a, -14-6*a, 1, 3
        left, bend_l, lx, ly = -8, -69+7*a, 3, 1
        right, ry = 4, 2
        above = firefly(108+5*a,24-5*a,18*a)
        above += dot(111+3*a,39,2.8,GOLD,1.6) + dot(117,47,1.9,GOLD,1.4)
    elif name == 'working':
        drop, bow, turn, stem = 3, 2, 4*a, -9*a
        left, right = -12+7*a, -12-7*a
        ly, ry, bend_l, bend_r = 2+5*a, 2-5*a, -14, -14
        prop = p('M26 112Q37 103 46 106Q58 96 71 104Q94 101 104 112Q65 119 26 112Z','925235',2)
        prop += line('M36 110L43 108M76 108L88 107','db9054',2.2)
        above = seedling(64,109,.93-.1*a)
        above += dot(26,103-4*a,2.5,'b87546',1.6)+dot(101,103+4*a,2.5,'b87546',1.6)
    elif name == 'juggling':
        bow, drop, stem, ears, turn = 1, 4, 7*a, 4, -4*a
        look, gaze, mouth = 'soft', a, 'grin'
        lx = rx = 1
        ly, ry = 2+3*a, 2-3*a
        left, right, bend_l, bend_r = 5, 5, 135+9*a, 135-9*a
        for j, color in enumerate((RED,GOLD,'a880ef')):
            theta = 2*pi*(t+j/3)
            above += berry(64+46*cos(theta),53+37*sin(theta),240*t+120*j,color)
    elif name == 'sweeping':
        turn, lean, stem = 6+3*a, 2*a, -6*a
        left, right = -10, -4
        bend_l, bend_r = -48+6*a, -20-7*a
        ly, ry = 0, 1-3*a
        above = rake(11*a)
        above += leaf(112,114-5*a,25+25*a,.64)+leaf(115,113,-52+17*a,.78)
        above += dot(118,104-2*a,2.2,GOLD,1.4)
    elif name == 'notification':
        turn, stem, ears, bow = -7+3*a, 9+5*a, 1.7, -2
        look, mouth = 'soft', 'small'
        left, right, bend_l, bend_r = -5, -5, -24, -24
        ly = ry = -2*a
        above = place(letter(),0,1-2*a,4*a,(64,88),(.88,1))
    elif name == 'attention':
        look, mouth, ears, stem = 'laugh', 'grin', -2, 4
        left = right = 5
        lx = rx = 6*sin(pi*up)
        ly = ry = -4*up
        bend_l = bend_r = 140*up
        headdress = blossom(64,17,.34+.47*up,'fff0cc')
        if up > .2:
            above = leaf(18,41-8*up,-40,.55*up) + leaf(109,42-9*up,36,.55*up)
    elif name == 'error':
        look, mouth, bow, ears, turn = 'sad', 'pout', 5, 5, 6+3*a
        stem, drop = 42+5*a, 3
        left, right, bend_l, bend_r = 4, 3, 8, 7
        ly = ry = 2
        headdress = line('M70 24Q84 6 97 20','345732',3.2)
        headdress += blossom(97,22+a,.68,RED)
        above = place(p('M20 22L30 20L28 38H22Z',RED,2)+dot(25,45,4,GOLD,1.9),2*a,-4)
    elif name in ('sleeping','waking'):
        rest = 1 if name == 'sleeping' else 1-t
        bow, drop, turn, ears = 8*rest, 7*rest, -10*rest, 7*rest
        stem, left, right = -28*rest, -13*rest, 21-34*rest
        ly, ry = 7*rest, -5+12*rest
        bend_l = bend_r = -47*rest
        if rest > .17:
            look = 'sleep'
        if name == 'sleeping':
            bow, turn = bow+1.4*a, turn+1.5*a
            z = 'M91 42H101L91 52H101M102 22H116L102 36H116'
            above = place(line(z,INK,5)+line(z,MILK,2.5),0,2*a)
        else:
            lx = rx = 7*up
            ly, ry = ly-2*up, ry-2*up
            bend_l += 148*up
            bend_r += 148*up
            if up > .4:
                mouth = 'yawn'
    elif name in ('tapLeft','tapRight'):
        side = 1 if name == 'tapLeft' else -1
        turn, shift, ears, stem = 10*side*up, 2*side*up, 4*up, -17*side*up
        if side == 1:
            bend_l, ly, lx = -64*up, -8*up, 3*up
        else:
            bend_r, ry, rx = -80*up, -5-4*up, 3*up
        if up > .2:
            look, mouth = ('winkL' if side == 1 else 'winkR'), 'grin'
    elif name == 'tickle':
        turn, bow, shift, stem = 8*a, 1+2*a, 2*a, -15*a
        look, mouth = 'laugh', 'grin'
        left, right = -4, -4
        ly, ry, bend_l, bend_r = -4+4*a, -4-4*a, -36-16*a, -36+16*a
    elif name == 'annoyed':
        look, mouth, ears, bow, stem = 'cross', 'pout', 4, 2, -12*a
        left = right = -8
        ly, ry = 8+2*a, 7-2*a
        lx = rx = 1
        bend_l, bend_r = -67+3*a, -49-3*a
        above = place(line('M98 15Q105 15 105 8M110 8Q110 15 117 15M117 20Q110 20 110 27M105 27Q105 20 98 20',RED,3),2*a,2)
    elif name == 'drag':
        shift, bow, turn, stem = 2*a, 1, -4*a, 7*a
        left = right = 2
        lx = rx = 4
        ly, ry = 4+3*a, 4-3*a
        bend_l, bend_r, step = 13-16*a, 13+16*a, .95*a
        look, mouth = 'soft', 'yawn'
    elif name == 'walk':
        step, stride = a, cos(2*pi*t)
        turn, shift, stem, drop = 3*a, 2*a, -6*a, -1.8*abs(a)
        left, right, bend_l, bend_r = 4, 4, 12*stride, -12*stride
        ly, ry = -3*stride, 3*stride
    elif name == 'dance':
        step, rise, turn, stem = a, -2*abs(a), -6*a, 8*a
        look, mouth = 'laugh', 'grin'
        lx = rx = 4
        ly, ry = -8*max(0,a), 8*min(0,a)
        left = right = 0
        bend_l, bend_r = 150*max(0,a), -150*min(0,a)
        notes = 'M20 27V14L33 10V22'
        above = place(line(notes,INK,5)+line(notes,GOLD,2.6)
                      +oval(17,28,5,4,GOLD,1.6)+oval(30,23,5,4,GOLD,1.6),2*a,3*a)
    elif name == 'eat':
        turn, bow, stem = 3*a, 3*up, 8*a
        look = 'laugh' if t > .35 else 'soft'
        mouth = 'chew'
        left = right = -6
        ly = ry = 2-3*up
        bend_l, bend_r = -33-11*up, -31-11*up
        if t < .6:
            above = carrot(up)
        else:
            above = dot(61,83-3*a,2.3,'ef9033',1.3)+dot(68,79+3*a,1.5,GOLD,1.2)
    elif name == 'special':
        grow = min(1,t*2.5,(1-t)*3)
        bloom = max(0,min(1,(t-.3)*5,(.9-t)*5))
        # Dig the claws in first, then straighten up as the hedge closes.
        dig = max(0,1-abs(t-.2)*5)
        bow, drop, stem, ears = 5*dig-3*grow, 4*dig, 7*grow, 3*dig
        left, right = 4*grow, 21-17*grow
        ly, ry = 4*dig-6*grow, -5+9*dig-grow
        bend_l = bend_r = -20*dig-7*grow
        look = 'cross' if dig > .4 else 'guard'
        if grow > .05:
            above = bramble(grow,bloom)
    else:
        raise ValueError(name)

    # Both soles rest at y=111. A planted boot stays there while its
    # partner swings and the shoulders shift over the supporting side.
    boots = place(BOOT,-3*stride,-8*max(0,step),-9*max(0,step),(44,96))
    boots += mirror(place(BOOT,3*stride,8*min(0,step),9*min(0,step),(44,96)))
    face = place(head(look,gaze,mouth,stem,ears,headdress),0,bow,turn,(64,62))
    arms = paw(left,lx,ly,bend_l) + mirror(paw(right,rx,ry,bend_r))
    coat = place(BODY+face+prop+arms,shift,drop,lean,(64,86))
    return svg(place(boots+coat,0,rise)+above,160)


clips = {}


def clip(name, phases, ms, order=None, loop=True):
    art = [pose(name,t) for t in phases]
    clips[name] = dict(svg=art,ms=ms,loop=loop)
    if order is not None:
        clips[name]['order'] = order


def cycle(n):
    return [i/n for i in range(n)]


sway = [0,.25,.75]
back_and_forth = [0,1,0,2]
clip('idle',range(5),[1150,430,360,110,920])
clip('thinking',sway,[490,460,410,570],back_and_forth)
clip('working',sway,170,back_and_forth)
clip('juggling',cycle(9),120)
clip('sweeping',sway,200,back_and_forth)
clip('notification',sway,[360,510,320,460],back_and_forth)
clip('attention',[0,.23,.5],[110,150,740,170,330],[0,1,2,1,0],False)
clip('error',sway,[180,150,140,170,660],[0,1,2,1,0],False)
clip('sleeping',sway,[950,710,920,760],back_and_forth)
clip('waking',[0,.23,.5,.73,1],[200,190,450,180,240],loop=False)
for side in ('tapLeft','tapRight'):
    clip(side,[0,.24,.5],[90,120,200,140,190],[0,1,2,1,0],False)
clip('tickle',sway,115,[0,1,0,2,0,1,0],False)
clip('annoyed',sway,[150,140,170,220,480],[0,1,2,1,0],False)
clip('drag',sway,170,back_and_forth)
clip('walk',cycle(8),145)
clip('dance',[0,.12,.25,.62,.75],140,[0,1,2,1,0,3,4,3])
clip('eat',[0,.2,.37,.5,.65,.8,1],[320,145,120,210,170,130,300],loop=False)
clip('special',cycle(10)+[1],[120,115,170,130,150,200,380,160,135,125,280],loop=False)


def request():
    return dict(
        id='domi-burr',name='Burr',width=160,height=160,scale=1,pixel_art=False,
        anchor={'x':80,'baseline':138.75},contentBox={'x':11,'y':10,'w':138,'h':130},
        animations=clips,roam={'anim':'walk','faces':'front'},apply=False,
        antigem=dict(
            emoji='🦡',tag='Moss badger',treat='🥕',
            about="Burr tends the garden behind Domi. He'll grumble about the mud, then wipe it off your boots.",
            special=dict(name='Bramble Bank',anim='special',emoji='🌿',line='Get behind me. Mind the thorns.'),
            motion=dict(bob=0,breathe=0,tilt=.13,squash=.11,spin=False,shadow=.18,size=1),
            lines=dict(
                hello=['Wipe your boots. I just swept.'],
                name=["Burr. I keep the garden here."],
                work=["Stand back. I'm digging."],
                waiting=["There's a note from {chat}. Can you answer it?"],
                done=["Done. You can put the spade away."],
                error=['Hit a rock. Give me a hand?'],
                wake=["I wasn't snoring."],
                nap=["Keep an eye on those seedlings."],
                bye=['Take a carrot for the road.'],
                eat=['Fresh from the patch.'],
                dance=["That's how you tamp the soil."]
            )
        )
    )


if __name__ == '__main__':
    json.dump(request(),sys.stdout,ensure_ascii=False)
