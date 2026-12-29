"""Draw Rivet's original SVG poses and print the Pets MCP request to stdout."""
import json
import sys
from math import pi, sin, cos
from illustration import (
    INK, MILK, bell, broom, dot, expression, face, foreleg, gear, line, oval, p,
    place, raindrop, rivet_legs, shell, strawberry, svg
)

KEY, DOME, CLOCK = shell()
BODY, LEG, FAR = rivet_legs()
HEAD, COLLAR = face()
GOLD, RED, MINT = 'ffd264', 'ff6457', '84e6bd'


def pose(name, t):
    # The shell rolls about the shoulder. Feet stay planted independently of
    # the clock, whose hands and winding key have their own timing.
    a = sin(2*pi*t)
    up = sin(pi*t)
    turn = dip = reach = roll = lean = drop = bounce = 0
    lift = push = back = step = stride = 0
    minute = key = sink = 0
    width = 1
    eyes, mouth, gaze = 'bright', 'smile', 1
    on_dial = tool = in_mouth = above = ''
    if name == 'idle':
        dip = [0,-1.5,-2,-1,0][t]
        drop, minute, key = dip*.52, t*4, 2*dip
        if t == 3:
            eyes = 'shut'
    elif name == 'thinking':
        turn, reach, dip = -19+6*a, -4, -1
        key, minute, gaze, mouth = 11*a, -28-22*a, -1.1, 'small'
        lift, push = 93+7*a, -4
        above = dot(103,29,2.7,GOLD,1.6) + dot(110,23,3.5,GOLD,1.6)
        above += gear(111,12,60*a,GOLD,.68)
    elif name == 'working':
        turn, reach, gaze = 6+4*a, -4, 1.3
        lift, push, minute, width = 84+11*a, 1+4*a, 360*t, 1-.6*abs(a)
        roll, drop, mouth = 2*a, 2, 'small'
        # The spanner and gear share the same axle.
        tool = gear(107,99,29*a,GOLD,1.17)
        spanner = p('M86 80L102 92Q110 88 115 96L108 96L105 101L110 107Q99 109 99 99L81 86Q80 80 86 80Z','91c8c9',2)
        spanner += line('M86 83L102 96M106 94L111 94',MILK,1.8)
        tool += place(spanner,0,0,20*a,(107,99))
    elif name == 'juggling':
        # A clockwork orrery turns just above the winding key.
        sink, roll, drop = 13, 3*a, 4
        dip, turn, reach, gaze, mouth = 5, -9-5*a, -2, -a, 'grin'
        lift, push, minute = 60-23*a, 2, 360*t
        for j, tint in enumerate((GOLD, MINT, RED)):
            angle = 2*pi*(t+j/3)
            above += gear(64+45*cos(angle),26+13*sin(angle),720*t+j*90,tint,.77)
    elif name == 'sweeping':
        turn, dip, reach, mouth = 7+3*a, -1, -5+3*a, 'small'
        lift, push, roll, minute = 66-14*a, 1-3*a, 2+a, 27*a
        tool = broom(-15*a)
        above = dot(115+4*a,109-3*a,2.8,GOLD,1.4) + dot(121,104-2*a,1.8,GOLD,1.2)
    elif name == 'notification':
        turn, dip, reach = -12+3*a, -4, -1
        lift, key, roll, minute = 25+9*a, 14*a, -2, 20*a
        if t == .5:
            eyes = 'wink'
        in_mouth = bell(21*a)
    elif name == 'attention':
        turn, dip, lift, push = -15*up, -2*up, 96*up, 4*up
        roll, key, sink = -4*up, 18*up, up
        eyes, mouth = 'laugh', 'grin'
        on_dial = dot(43,60,15,'158b76',1.8) + line('M34 60L40 66L52 53',MILK,4)
        above = place(line('M98 15L99 9M107 19L112 12M114 26L121 23',GOLD,3.8),0,5*(1-up))
    elif name == 'error':
        gaze, eyes, mouth = -1, 'worry', 'frown'
        turn, dip, reach = 12+4*a, 4, -8
        drop, roll, key, lift = 4, 2*a, -26+11*a, 23
        on_dial = line('M36 53L50 67M36 67L50 53',RED,4.7)
        above = place(p('M64 10L72 12L67 26H63Z',RED,2)+dot(64,31,3,RED,1.5),4*a)
    elif name in ('sleeping','waking'):
        asleep = 1 if name == 'sleeping' else 1-t
        turn, dip, reach = 17*asleep, 7*asleep, -17*asleep
        key, sink, drop, minute = -16*asleep, 4*asleep, 9*asleep, 130*asleep
        if asleep > .18:
            eyes = 'shut'
        if name == 'sleeping':
            dip, drop, mouth = dip+1.7*a, drop+a, 'small'
            z = 'M86 49H96L86 59H96M99 32H113L99 45H113'
            above = place(line(z,INK,5)+line(z,GOLD,2.4),0,-2*a)
        else:
            lift, back, turn, dip = 79*up, -35*up, turn-24*up, dip-5*up
            if up > .5:
                mouth = 'yawn'
    elif name in ('tapLeft','tapRight'):
        if name == 'tapLeft':
            back, key, minute, roll = -36*up, 27*up, 36*up, 5*up
            reach, gaze, turn = -2*up, -1.3, -7*up
        else:
            reach, turn, lift, roll, key = -17*up, 4*up, 28*up, -4*up, -14*up
        if up > .2:
            eyes, mouth = ('wink' if name == 'tapLeft' else 'shut'), 'grin'
    elif name == 'tickle':
        roll, turn, dip, reach = -4*a, -11+9*a, 2*a, -4
        eyes, mouth = 'laugh', 'grin'
        lift, back, minute, key = 57-26*a, -18+18*a, a*60, 18*a
        above = place(line('M102 18Q110 16 113 22M113 11Q120 13 121 19',GOLD,3),0,3*a)
    elif name == 'annoyed':
        reach, dip, turn, eyes, mouth = -8, 3, 2*a, 'cross', 'frown'
        sink, key, minute, drop = 6, 15*a, -45+5*a, 5
        above = place(line('M93 19Q100 20 100 12M105 12Q105 19 113 19M113 24Q105 24 105 31M100 31Q100 24 93 24',RED,3),2*a,-1)
    elif name == 'drag':
        lean, lift, back = 2.5*a, 33+19*a, -23+10*a
        mouth, eyes, turn, reach = 'yawn', 'worry', -6, -3
        dip, key, minute = -2, -lean, 35*a
    elif name == 'walk':
        stride, step = cos(2*pi*t), a
        turn, dip, drop, minute = 3*a, -1.8*abs(a), -1.6*abs(a), 360*t
        key = 9*a
    elif name == 'dance':
        turn, roll, key, minute = -8+8*a, 4*a, 14*a, 45*a
        eyes, mouth = 'laugh', 'grin'
        bounce, lift, back = -2*abs(a), 74*max(0,a), 43*min(0,a)
        reach = -2
        notes = 'M86 20V9L100 6V17'
        above = place(line(notes,INK,5)+line(notes,GOLD,2.6)+oval(82,21,5,4,GOLD,1.6)
                      +oval(96,18,5,4,GOLD,1.6),4*a,4+2*a)
    elif name == 'eat':
        lift, push, turn, reach = 61+39*up, 3, 7*up, -2
        mouth = 'yawn' if .3 < t < .6 else 'chew'
        if .35 < t < .9:
            eyes = 'laugh'
        if t < .6:
            above = strawberry(up)
        else:
            lift, push, turn, dip = 41*up, 0, -5*up, 2*a
            above = dot(105,83-6*up,2,RED,1.2) + dot(111,86-5*up,1.5,GOLD,1)
    elif name == 'special':
        # Stop only the rain and clock for a full second. The wink takes
        # place inside the pause, then gravity takes over again.
        frozen = .3 <= t <= .6
        fall = min(t,.3) + max(0,t-.6)
        lift, dip, turn, reach = 94*up, 4*up, -14*up, -9*up
        minute, key, sink = 450*fall, -20*up, 9*up
        if frozen:
            eyes = 'wink' if t == .5 else 'bright'
            on_dial = dot(43,60,16,'206972',2.5,GOLD)
            on_dial += line('M38 53V67M48 53V67',GOLD,5.5)
            on_dial += line('M23 36Q9 48 14 71M64 40Q55 31 42 31',GOLD,2.8)
        for x, offset, scale in ((14,7,.75),(112,2,.72)):
            y = 14+offset+140*fall**2+18*fall
            if t < 1:
                above += raindrop(x,y,scale,frozen)
            else:
                above += place(line('M-6 0L-8 -5M0 -2L1 -10M5 0L8 -4','4abbd4',2.5),x,108)
        if t < .7:
            above += raindrop(76,12+30*fall,.58,frozen)
        elif t <= .8:
            above += place(line('M-3 0L-7 -4M1 -2L2 -9M5 0L9 -3','4abbd4',2.3),76,25+30*(t-.7))
    else:
        raise ValueError(name)

    # Raising a foot must not drag its partner off the ground.
    far = place(FAR, 5*stride, -5*max(0,step))
    far += place(FAR, 41-5*stride, -1+5*min(0,step))
    rear = place(LEG, -5*stride, 5*min(0,step)-.15*abs(back), back, (31,88))
    front = place(LEG, 45+5*stride, -1-6*max(0,step), -7, (31,88))
    motor = place(KEY,0,sink,key,(53,25),(width,1))
    hands = line('M37 55L43 60','fff1c1',2.5)
    hands += place(line('M43 60L50 52','fff1c1',2.5),angle=minute,pivot=(43,60))
    hands += dot(43,60,3,'ea8443',1)
    shell_art = motor + DOME + CLOCK + (on_dial or hands)
    head = HEAD + expression(eyes,mouth,gaze) + in_mouth + COLLAR
    head = place(head,reach,dip,turn,(78,79))
    body = place(BODY + shell_art + head,0,drop,roll,(54,81))
    # When the arm rises over the collar, bring it and its tool in front.
    limbs = far + rear
    core = limbs + (body+foreleg(lift,push)+tool if lift > 10 else front+body+tool)
    core = place(core,0,bounce,lean,(53,16))
    return svg(core + above,160)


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
clip('idle',range(5),[1340,530,460,110,950])
clip('thinking',sway,[530,410,310,680],back_and_forth)
clip('working',cycle(6),150)
clip('juggling',cycle(9),115)
clip('sweeping',sway,190,back_and_forth)
clip('notification',cycle(4),[300,460,240,460])
clip('attention',[0,.23,.5],[120,170,710,210,300],[0,1,2,1,0],False)
clip('error',sway,[170,150,160,200,660],[0,1,2,1,0],False)
clip('sleeping',sway,[790,930,810,950],back_and_forth)
clip('waking',[0,.15,.44,.7,1],[140,160,420,240,280],loop=False)
for side in ('tapLeft','tapRight'):
    clip(side,[0,.21,.5],[80,100,210,140,210],[0,1,2,1,0],False)
clip('tickle',sway,120,[0,1,0,2,0,1,0],False)
clip('annoyed',sway,[140,160,170,190,500],[0,1,2,1,0],False)
clip('drag',sway,165,back_and_forth)
clip('walk',cycle(8),156)
clip('dance',sway,195,back_and_forth)
clip('eat',[0,.23,.37,.5,.62,.8,1],[330,150,140,170,200,150,300],loop=False)
clip('special',cycle(10)+[1],[100,120,140,250,260,120,370,130,110,105,240],loop=False)


def request():
    return dict(
        id='domi-rivet',name='Rivet',width=160,height=160,scale=1,pixel_art=False,
        anchor={'x':80,'baseline':137.5},contentBox={'x':8,'y':10,'w':144,'h':129},
        animations=clips,roam={'anim':'walk','faces':'right'},apply=False,
        antigem=dict(
            emoji='🐢',tag='Clockwork tortoise',treat='🍓',
            about="Rivet takes the late watch at Domi. He's got a spare second if you need one.",
            special=dict(name='Borrowed Second',anim='special',emoji='⏱️',line='Mind if I stop the rain?'),
            motion=dict(bob=0,breathe=0,tilt=.14,squash=.11,spin=False,shadow=.18,size=1),
            lines=dict(
                hello=["Got a minute? I've got plenty."],
                name=["Rivet. That's my shell you hear ticking."],
                work=["I'll give it another turn."],
                waiting=["{chat} needs your answer. I'll keep watch."],
                done=["All done. Right on time, too."],
                error=["Something's stuck. I can hear it."],
                wake=['What time is it? Oh, right.'],
                nap=['Wake me at the next chime.'],
                bye=['See you on the next shift.'],
                eat=['Strawberries! Save me the tops.'],
                dance=['Try a step on every tick.']
            )
        )
    )


if __name__ == '__main__':
    json.dump(request(),sys.stdout,ensure_ascii=False)
