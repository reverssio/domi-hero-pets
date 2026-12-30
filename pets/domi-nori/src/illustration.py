"""Nori, the tide-glass otter. A shell for listening, a drop of mended glass for luck."""
from math import cos, sin, pi, atan2, degrees, hypot

# Coat, russet, glint, bib, bib shade, sea, lagoon, surf, frost, shell, shell shade.
SKINS = [
    ('Tide pool', ['#BE693E','#823D36','#F8A757','#FFF4DA','#FFCE85','#196875','#08A8B2','#58EFE0','#C4FFEF','#FF9479','#C04C61']),
    ('Wild plum', ['#9F628C','#5D3B69','#EBAACD','#FFF1E5','#F6C8A7','#4B557F','#8C90EA','#FBB9EC','#FFF5FF','#FFBB77','#DD6044']),
    ('Moonstone', ['#68759B','#414361','#ADC9DE','#F5FAFF','#BFD1F6','#7D4564','#EC7377','#FFB58A','#FFF6BD','#63E9CB','#128684']),
    ('Citron', ['#DA9141','#9E5039','#FFD766','#FFFADE','#FFDCA9','#386343','#66AB59','#C5F35F','#F7FFC0','#F48BC0','#C34A7E']),
]
FIXED = ['#30202F','#1A1725','#35565B','#4CF0D3','#FFFEF2','#FF8076','#8D434D','#FFE382','#48273C','#71C5C9']
fur, rust, sun, milk, toast, bay, pool, foam, ice, pink, plum = SKINS[0][1]
ink, pupil, iris, glint, white, cheek, berry, lemon, nose, rain = FIXED
TAU = 2*pi


def path(d, c, edge=ink, w=3.6):
    return f'<path d="{d}" fill="{c}" stroke="{edge}" stroke-width="{w}"/>'


def fill(d, c):
    return path(d, c, 'none', 0)


def line(d, c=ink, w=2.3):
    return path(d, 'none', c, w)


def oval(x, y, w, h, c, edge='none', weight=0):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{w:.2f}" ry="{h:.2f}" fill="{c}" stroke="{edge}" stroke-width="{weight}"/>'


def at(art, x=0, y=0, angle=0, size=1, sy=None, cx=0, cy=0):
    if abs(size)<.001:
        return ''
    if sy is None:
        sy = size
    return f'<g transform="translate({x:.2f} {y:.2f}) rotate({angle:.2f}) scale({size:.4f} {sy:.4f}) translate({-cx} {-cy})">{art}</g>'


def ear(x, y, side, turn):
    shape = path('M-11 14C-30 2 -17 -23 1 -19C15 -18 23 -3 15 10L12 16Z', fur, ink, 4.6)
    shape += fill('M-12 4Q-18 -9 -5 -14Q8 -18 14 -6Q4 -10 -2 -1Z', sun)
    shape += path('M-9 7C-15 -1 -8 -11 -1 -10C10 -9 14 1 9 9L4 15Z', pink, rust, 2.8)
    shape += fill('M-8 4Q-5 -7 6 -5Q0 -1 4 4L-5 10Z', plum)
    return at(shape, x, y, side*turn, side, 1)


def cockle(scale=1):
    fan = path('M-6 11C-12 9 -24 1 -21 -7Q-21 -11 -15 -11C-15 -17 -10 -20 -5 -17C-1 -23 6 -22 8 -16Q18 -17 17 -9C26 -5 21 5 7 12L8 16Q-1 20 -10 16Z', pink, ink, 3.8)
    fan += fill('M-18 -5Q-16 4 -3 6Q14 6 19 -4Q18 3 5 10L-5 10Q-15 6 -18 -5', plum)
    fan += line('M-14 -9Q-11 -3 -5 6M-5 -15L-2 4M7 -14L3 5M15 -8L7 4', milk, 2.6)
    fan += oval(0,10,5.5,5.5,ice,ink,2.4) + oval(1,8,2.3,2.1,white)
    return at(fan, size=scale)


def eye(x, side, mood, glance, blink):
    if mood == 'dizzy':
        e = oval(0,0,15,16,white,ink,3.1)
        e += line('M-1 0C-1 -4 5 -3 4 2C3 8 -7 7 -8 0C-9 -10 4 -14 10 -5Q15 3 6 11',ink,3.7)
    elif mood == 'squeeze':
        e = line('M-10 -7Q-3 -2 6 1Q-5 1 -12 8M-13 0L-8 1',ink,4.1)
    elif mood == 'laugh':
        e = line('M-12 3C-10 -7 -1 -11 8 -1M-13 -4L-9 -3',ink,4.6)
    elif mood == 'sleep' or blink > .85:
        e = line('M-12 -1C-7 7 2 7 10 -1M-12 5L-8 3',ink,3.8)
    elif mood == 'cross':
        e = fill('M-14 -6L10 -1C13 12 -7 15 -11 3Z',pupil) + line('M-12 -9L12 -1',ink,4)
        e += oval(-6,-1,3,2,white)
    else:
        e = path('M-14 -2C-14 -23 15 -22 14 0C14 21 -14 20 -14 -2Z',iris,ink,2.6)
        e += fill('M-10 7Q-3 12 9 6Q1 15 -10 7Z',glint)
        e += oval(glance,-3,10.7,12.5,pupil)+oval(glance+side*4,-7.6,5.1,5,white)
        e += oval(glance-side*5,-1.8,2,2.2,white)+oval(-7,8,1.9,1.5,ice)
        e += line('M-14 -5L-17 -7',ink,2.7)
        e = at(e, size=1, sy=1-blink)
    scale = 1.12 if mood == 'gasp' else 1
    return at(e,x,76,0,-side*scale,scale)


def face(mood='', gaze=0, blink=0, twitch=0, yaw=0):
    art = ear(48,47,-1,18+twitch) + ear(154,46,1,18-twitch)
    art += path('M40 65C46 41 63 32 78 29Q76 23 70 23Q82 17 93 24C94 17 108 10 117 17Q108 18 109 26C140 25 158 43 163 65Q165 77 170 84L165 84C175 109 140 126 105 126C69 127 34 116 35 91Q35 84 38 82L31 82Q38 76 40 65Z',fur,ink,4.6)
    art += fill('M42 68Q50 35 94 28Q63 37 56 55Q67 51 68 56Q56 60 42 76Q41 71 42 68M89 27Q93 31 101 23Q105 26 97 34Z',sun)
    art += fill('M108 28Q150 25 159 65Q139 39 112 47Q123 42 136 44Q126 34 108 28M36 91Q48 68 64 70Q57 79 60 96Q91 129 157 100Q149 123 105 124C68 125 37 114 36 91',rust)
    art += line('M52 54Q57 46 65 42M70 39L74 37',toast,3)
    mask = fill('M37 89C50 71 68 79 78 88Q84 92 89 86C98 79 108 80 115 87Q121 92 130 85C142 76 158 77 164 87C170 105 141 123 102 123C69 124 34 112 37 89Z',toast)
    mask += fill('M44 96Q52 77 69 84Q78 90 87 88C94 74 114 74 121 87Q129 91 134 84Q153 77 161 93C154 112 121 121 101 120Q58 119 44 96Z',milk)
    mask += oval(57,92,12.6,6.7,cheek) + oval(146,92,11.3,6.7,cheek)
    mask += line('M52 92L54 90M58 93L60 91M143 92L145 90M149 93L151 91',milk,2)
    if mood == 'sad':
        mask += line('M57 55Q68 59 74 49M129 50Q134 57 144 56',milk,4.5)
    elif mood == 'cross':
        mask += line('M58 54L77 62M128 62L146 54',rust,5.4)
    else:
        mask += fill('M57 56Q64 46 76 52C79 54 77 57 74 57Q67 54 61 58Q57 59 57 56M130 54Q137 47 147 56Q148 60 142 58Q137 55 132 57Q129 57 130 54',milk)
    mask += eye(71,-1,mood,gaze+1,blink)+eye(132,1,mood,-gaze+1,blink)
    # Velvety muzzle. The nose sits well above the lower jaw.
    mask += fill('M80 98C78 87 92 82 101 87Q112 81 120 91C128 105 111 111 102 105Q87 109 80 98',white)
    if mood in ('laugh','joy'):
        mask += path('M91 99Q100 103 112 98C111 118 92 115 91 99Z',berry,ink,2.8)
        mask += fill('M95 107Q101 103 108 107Q102 115 95 107',cheek)
    if mood in ('gasp','hum','dizzy','squeeze'):
        mask += oval(102,105,5.3,5.7,berry,ink,2.5)
        mask += oval(102,107,3.3,2.2,pink)
    if mood == 'sad':
        mask += line('M94 106Q101 100 109 106',ink,3.5)
        mask += path('M63 86Q55 95 64 98Q72 97 63 86',ice,bay,2)
    elif mood == 'cross':
        mask += line('M94 101Q97 98 102 100T111 99',ink,3.1)
    else:
        mask += line('M101.5 92L101.5 98M90 98Q96 103 101.5 98Q107 103 113 98',ink,3)
    mask += path('M92 88C92 83 107 83 111 86Q113 90 106 94Q100 98 94 92Q92 91 92 88Z',nose,ink,2.6)
    mask += line('M96 88Q99 86 103 87',white,2.2)
    for side in (-1,1):
        w = line('M-11 2Q-24 -3 -38 0M-9 8Q-24 9 -34 14',ink,2.7)
        mask += at(w,56 if side==-1 else 147,93,-side*twitch,-side,1)
        for x,y in [(18,0),(22,4),(16,6)]:
            mask += oval(101.5+(42-x)*side,95+y,1.35,1.35,rust)
    art += at(mask,yaw)
    art += at(cockle(.64),153,47,26+twitch)
    return art


def gem(x=101,y=144,s=1,a=0,crack=0):
    g = path('M0 -23C4 -15 21 -6 19 5Q17 18 1 21C-15 20 -22 10 -18 -2Q-14 -12 0 -23Z',pool,ink,3.6)
    g += fill('M0 -20L7 -5L4 9L-4 14L-14 6L-10 -10Z',foam)
    g += fill('M0 -20L14 -6L16 4L8 -2L5 6L7 -6ZM-15 -2L-2 13L11 12Q2 23 -12 13Z',bay)
    g += fill('M-8 -6L0 -17L-3 -6L3 -3L-3 6Z',ice)+line('M-14 2Q-12 -6 -8 -8M8 8L11 5',white,2.2)
    if crack:
        g += line('M6 -14L-1 -7L4 -2L-3 3L2 9L-2 14',ink,2.9*crack)
        g += line('M-1 -6L-6 -8M-2 3L-9 6',ink,2.1*crack)
    return at(g,x,y,a,s)


def tail(flick):
    a = path('M77 166C52 188 10 163 13 135Q15 111 26 113C35 114 29 131 41 137Q48 141 68 138Z',fur,ink,4)
    a += fill('M16 135Q25 163 56 153L73 162C51 181 16 164 16 135',rust)
    a += fill('M16 132C24 120 30 139 38 140Q31 142 26 145Q28 142 25 140Q19 139 16 144Z',bay)
    a += fill('M16 130Q21 123 26 130L32 136Q20 131 18 140Z',foam)
    a += line('M20 124Q24 115 26 118',sun,3)
    return at(a,70,152,flick,1,1,70,152)


def foot(x,y,side,a=0):
    toe = path('M-15 2C-17 -9 -12 -18 -5 -15Q0 -21 6 -14Q12 -14 13 -7C21 4 11 14 1 13Q-11 14 -15 2Z',rust,ink,3.9)
    toe += fill('M-11 -9Q-5 -17 -2 -10Q4 -15 9 -8Q4 -9 -11 -3Z',fur)
    toe += oval(-1,3,8,6,pink)
    toe += line('M-9 -5L-9 -6M-4 -8L-4 -9M3 -8L4 -7',milk,2.6)
    return at(toe,x,y,side*(23+a),side,1)


def chest():
    a = path('M71 99C51 119 46 144 54 159Q62 178 99 178C143 180 163 147 134 106Z',fur,ink,4.5)
    a += fill('M55 132Q58 165 87 169L91 174Q52 174 55 132M118 174L125 139L143 134Q147 159 118 174Z',rust)
    a += fill('M69 146C64 123 95 116 115 121C145 132 132 166 109 173Q75 176 69 146Z',toast)
    a += fill('M78 148C76 126 103 124 115 130C136 145 114 171 101 170Q80 165 78 148Z',milk)
    a += path('M58 109Q87 131 141 106L144 119Q132 129 117 130Q103 144 89 131Q71 132 57 118Z',bay,ink,3.1)
    a += line('M64 117Q71 124 84 125M132 120L138 117',foam,3.4)
    return a


def paw(side,x,y,roll=0,spread=False,ax=None,ay=131):
    x0=100+side*32 if ax is None else ax
    d=hypot(x-x0,y-ay)
    angle=degrees(atan2(y-ay,x-x0))
    arm=path('M0 -10Q'+f'{d*.54:.1f} -10 {d+3:.1f} -8L{d+2:.1f} 8Q{d*.54:.1f} 14 0 11C-11 7 -11 -7 0 -10Z',fur,ink,3.7)
    arm=at(arm,x0,ay,angle)
    hand = path('M-10 7Q-15 2 -11 -5Q-11 -13 -5 -11Q0 -16 6 -11Q14 -11 13 -3Q15 6 9 9Q0 16 -10 7Z',rust,ink,3)
    hand += fill('M-9 2Q-11 -9 -5 -8Q-1 -13 5 -8Q12 -8 11 0Q2 -4 -9 2Z',fur)
    if spread:
        hand += oval(1,4,7,5,pink)+line('M-6 -4L-6 -5M0 -6L0 -7M6 -5L6 -4',toast,3.1)
    else:
        hand += line('M-5 -9L-4 -5M3 -10L4 -6',ink,2.1)+line('M-8 -2L-6 -4',sun,2.4)
    return arm + at(hand,x,y,side*(roll+24),side,1)


def pose(rise=0,lean=0,tilt=0,turn=0,gaze=0,blink=0,mood='',wave=0,
         left=(81,143),right=(121,143),legs=(0,0),slope=0,stride=0,prop=None,early='',mid='',over=''):
    torso = tail(wave)+chest()+early
    torso += at(face(mood,gaze,blink,wave*.7,turn*.12),101+turn,83-rise*.6,tilt,1,1,101,83)
    torso += mid
    if prop is None:
        prop=gem()
    torso += prop + paw(-1,*left) + paw(1,*right) + over
    torso=at(torso,100,172-rise,lean,1,1,100,172)
    return torso+foot(69+stride,166-legs[0],-1,slope)+foot(132-stride,166-legs[1],1,-slope)



def bubble(x,y,r):
    b = oval(0,0,14,14,'none',bay,4.4)+oval(0,0,14,14,'none',foam,2.4)
    b += line('M-10 -3Q-9 -9 -2 -10M7 8L10 4',white,3.4)
    return at(b,x,y,0,r/14)


def shine(x,y,size=1,angle=0):
    b = path('M-2 -11Q0 -17 2 -10Q3 -3 10 -2Q16 0 10 2Q3 3 2 11Q0 16 -2 10Q-3 3 -10 2Q-15 0 -10 -2Q-3 -3 -2 -11Z',lemon,ink,3)
    return at(b+fill('M0 -6L2 -1L7 0L0 3L-6 0L-1 -2Z',white),x,y,angle,size)


def song(x,y,scale=1):
    b=line('M1 2L1 -15Q7 -12 13 -15L13 -4',ink,5.5)
    b+=line('M1 2L1 -15Q7 -12 13 -15L13 -4',foam,2.7)
    b+=oval(-3,3,5,4,foam,ink,2.3)+oval(10,-3,4,3,foam,ink,2.2)
    return at(b,x,y,10,scale)


def floating(a, x=100, y=181, h=1, angle=0, width=1):
    return at(a,x,y,angle,width,h,100,181)


def tucked(beat):
    # Fold the long tail over the toes like a warm quilt.
    curl = path('M58 161Q75 184 125 175C149 171 161 154 148 145C141 141 130 153 98 146Q66 138 58 161Z',fur,ink,4.1)
    curl += fill('M64 157Q86 145 114 151Q86 149 74 162Z',sun)
    curl += fill('M65 164Q98 176 132 164Q109 185 65 164Z',rust)
    curl += fill('M124 149Q131 152 145 147Q142 157 124 166Q128 162 120 159Q126 153 124 149',pool)
    curl += line('M130 154L141 151',foam,3)
    art = pose(tilt=-8,mood='sleep',wave=2*beat,left=(78,128,-8),right=(116,126,2),
               prop=gem(99,134,.8),over=curl)
    return floating(art,h=.805+beat*.018,width=1.018)


def fly(s,c):
    # Limbs trail behind, except the leading forepaw, reaching into the wind.
    tail_air = path('M88 153C63 169 17 152 13 127Q14 116 25 126Q47 141 80 118Z',fur,ink,4)
    tail_air += fill('M21 134Q37 147 60 149Q38 155 21 134',rust)+fill('M27 130Q25 137 34 144L43 147L41 136Z',pool)
    tail_air += line('M31 134L34 139',foam,3)
    back = at(tail_air,61,144,s*10,1,1,61,144)
    back += at(foot(38,145,-1,17),40,151-7*c,4,.8,.84,38,145)
    back += at(chest(),86,120,59,1,1.18,101,136)
    back += paw(1,174,122+7*s,23,True,129,117)
    head = at(face('gasp',2.6,0,6*c,2),114,77+s*3,10+s*4,.90,.91,101,76)
    a = back + head + gem(120,137,.81,29)+foot(72,152+5*c,-1,28)
    a += paw(-1,60-3*c,108-13*s,-71,True,90,121)
    lines = line('M16 55L41 52M26 44L34 43M18 62L26 61M26 162H49',bay,4)
    lines += line('M21 55L36 53M31 162H39',ice,2.1)
    return lines+at(a,100,99+s*3,2*c,1,1,100,100)


def dizzy(t):
    amp=min(1.,(1-t)*2.8)
    beat=sin(2.5*t*TAU)*amp
    step=cos(2.5*t*TAU)*amp
    eyes='dizzy' if t<.83 else ('sleep' if t<.93 else '')
    tip=9*beat+4*step
    art=pose(rise=-4*amp,lean=2*beat,tilt=tip,wave=6*step,mood=eyes,
             left=(81-41*amp,143+step*17,-68*amp),right=(121+41*amp,143-step*17,-68*amp),
             legs=(10*max(beat,0),10*max(-beat,0)),slope=17*step,prop=gem(101-step*6,144,.9+.1*(1-amp),-tip))
    front=back=''
    for j in range(3):
        angle=t*TAU*1.73 + j*TAU/3
        x=100+73*cos(angle)
        y=40+16*sin(angle)+6*cos(angle)
        obj=shine(x,y,amp*(.93+.3*sin(angle)),t*180-j*15)
        if sin(angle)<-.45:
            back+=obj
        else:
            front+=obj
    return back+art+front


def sea_stitch(i):
    # Lift the drop into a suspended bubble. A luminous stitch closes the crack
    # from the tip to the round base. The shell catches it as it floats down.
    lift=[0,0,.03,.16,.4,.65,.87,1,1,.95,.84,.6,.31,0][i]
    ring=[0,0,0,.05,.4,.68,.91,1,1,.91,.72,.48,.21,0][i]
    heal=[1,1,1,1,1,1,1,.89,.66,.34,0,0,0,0][i]
    energy=sin(pi*i/13)
    x=101+59*lift
    y=144-45*lift
    g=gem(x,y,1+.11*energy,13*lift,heal)
    if ring>.1:
        g+=bubble(x,y,29*ring)
        g+=bubble(x-16,y+28,5*ring)+bubble(x+18,y-27,4*ring)
    if 5<=i<=10:
        thread = f'M{90-10*lift:.1f} 142C112 172 119 128 {x-14:.1f} {y+17:.1f}Q{x:.1f} {y+27:.1f} {x+5:.1f} {y+12:.1f}'
        g+=line(thread,bay,4.6)+line(thread,foam,2.5)
        g+=shine(x+3,y+14-heal*27,.65+.1*(i%2),i*8)
    if i in (9,10,11):
        g+=shine(x-24,y-18,1.25)+shine(x+14,y-31,.77)
    left=(81-10*lift,143-6*lift,14*lift)
    right=(121+28*lift,143-25*lift,-10*lift)
    return pose(rise=-5*energy+lift*4,turn=-8*lift,tilt=-8*lift,lean=-1.2*lift,
                wave=8*energy,gaze=2*energy,mood='hum' if 1<=i<=8 else 'joy' if 9<=i<=11 else '',
                left=left,right=right,prop='',over=g if lift>.4 else '',mid=g if lift<=.4 else '')


def draw(state,i,t):
    p=t*TAU
    s,c=sin(p),cos(p)
    e=sin(t*pi)
    if state=='idle':
        g=[0,0,0,0,0,0,0,0,-1.6,-2.7,-2.5,-2,-1,0,.4,0][i]
        return pose(rise=1.6*s,tilt=1.6*s+g,turn=g,gaze=g,blink={4:.6,5:1,6:.34}.get(i,0),
                    wave=5*sin(p*2),left=(81,143-1.6*s),right=(121,143-1.6*s),prop=gem(101,144-s,1,-4*s))
    if state=='thinking':
        return pose(gaze=2,tilt=7+3*s,mood='hum',wave=3*c,left=(84,113+3*c),right=(121,147),
                    over=bubble(164+4*s,26-3*c,11+2*c)+bubble(171+3*c,50,5))
    if state=='working':
        x=115+13*c
        y=143+11*s
        thread=f'M89 152Q89 171 {x:.1f} {y+3:.1f}L{x+26:.1f} {y-17:.1f}'
        a=gem(100,144,1,-4*s)
        a+=line(thread,bay,5)+line(thread,ice,2.4)
        a+=song(172,118-5*c)
        return pose(tilt=4+3*s,rise=-3+c,turn=2,mood='hum',wave=4*s,gaze=1,
                    left=(79,145),right=(x+12,y-7,-42),prop=a)
    if state=='juggling':
        pearls=''
        for j,col in enumerate((pool,pink,sun)):
            f=((i+3*j)%9)/6*pi
            # Six beats over the crest, then two quick passes between paws.
            if f<=pi:
                x=100-76*cos(f)
                y=121-101*sin(f)**.7
            else:
                x=100+60*cos((f-pi)*2)
                y=133
            pearls+=oval(x,y,10,10,col,ink,3.6)+oval(x-3,y-3,3,3,white)
        return pose(rise=-8,tilt=5*s,turn=2*s,mood='gasp',wave=5*c,gaze=2*s,
                    left=(49+9*sin(3*p),126+6*cos(3*p),-44,True),right=(151+9*sin(3*p),126+6*cos(3*p),-44,True),over=pearls)
    if state=='sweeping':
        # Draw the excess foam into the shell held against the belly.
        x=101+27*s
        surf = path('M-34 14Q-18 16 -7 2C7 -13 21 -9 23 -1Q12 -3 12 5C15 9 21 10 27 9Q13 21 -8 20Z',pool,bay,3.1)
        surf += line('M-17 12Q-9 11 -1 3Q12 -8 19 -2M-7 13Q0 13 4 9',foam,3)
        surf = at(surf,x,144,7*c)+at(cockle(.78),x+11,141,31*s)
        return pose(lean=3*s,tilt=6*s,rise=-3,gaze=2*s,wave=-3*s,
                    left=(x-18,139+3*c),right=(x+20,127-3*c),prop='',over=surf)
    if state=='notification':
        shell=at(cockle(.98),157,91-4*c,-21-5*s)
        shell+=line('M174 60Q182 68 180 77M181 54Q193 65 187 81',bay,4)
        shell+=line('M174 60Q182 68 180 77M181 54Q193 65 187 81',foam,2)
        return pose(tilt=5+2*s,turn=-6,rise=1.1*s,gaze=2,wave=-4*s,mood='gasp',
                    left=(57-11*s,132-11*c,-39,True),right=(154,111-4*c,-70),mid=shell)
    if state=='attention':
        jump=[0,-4,4,10,11,7,1,-2,0][i]
        art=pose(tilt=6*s,wave=6*s,mood='laugh' if i in (2,3,4,5) else 'joy' if i in (6,7) else '',
                 left=(81-29*e,143-47*e,-32*e,True),right=(121+29*e,143-47*e,-32*e,True),
                 legs=(5*e,6*e),over=shine(30,65,1.35*e,20*s)+shine(165,116,1.1*e,-12*s))
        return floating(art,y=181-jump,h=1-.04*e)
    if state=='error':
        return pose(rise=-9*e,tilt=-8*e,wave=8*e,gaze=-1,mood='sad' if i<7 else '',
                    left=(78,149),right=(126,157-4*s),prop=gem(102,150,.94,12*e,1))
    if state=='sleeping':
        return tucked(c)
    if state=='waking':
        art=pose(tilt=-9*e,rise=e,mood='hum' if 1<=i<=5 else '',blink=1 if i<4 else 0,
                 left=(81-34*e,143-48*e,-37*e,True),right=(121+34*e,143-48*e,-37*e,True))
        return tucked(-1) if not i else floating(art,h=1-.18*max(0,1-t*2.4))
    if state in ('tapLeft','tapRight'):
        d=-1 if state=='tapLeft' else 1
        left=(81-34*e,143-34*e,-51*e,True) if d<0 else (81,143)
        right=(121+34*e,143-34*e,-51*e,True) if d>0 else (121,143)
        return pose(lean=1.4*d*e,tilt=d*8*e,gaze=d*2*e,wave=6*s,mood='joy' if i in (1,2,3) else '',
                    left=left,right=right,over=shine(100+d*70,89-30*e,1.04*e,30*s))
    if state=='tickle':
        return pose(rise=3*s,tilt=5*sin(2*p),mood='laugh' if i<6 else '',wave=5*s,
                    left=(81-10*e,143-29*e+4*s),right=(121+9*e,143-29*e-4*s),
                    legs=(7*max(0,s),7*max(0,-s)),slope=10*s,over=song(28,89-21*e,e*.91))
    if state=='annoyed':
        return pose(rise=-7*e,tilt=5*s,turn=4*s,wave=-7*s,mood='cross' if i<6 else '',
                    left=(81+27*e,143-10*e,44*e),right=(121-28*e,143-7*e,44*e),
                    prop=gem(101,144+4*e,.94),over=line('M157 42L160 35M164 46L173 42',plum,4) if i in (2,3,4) else '')
    if state=='drag':
        return pose(rise=1.5,lean=5*s,tilt=-4*s,wave=7*c,gaze=2*s,mood='gasp',
                    left=(47,147+9*c),right=(152,143-9*c),legs=(-6-3*s,-6+3*s),slope=-30-8*c)
    if state=='walk':
        return pose(rise=-2*cos(p*2),turn=6,tilt=2*c,wave=7*s,gaze=1.8,
                    legs=(11*max(0,s),11*max(0,-s)),stride=12*c,slope=20*s,
                    left=(75+11*s,139+6*c),right=(127-10*s,141-5*c))
    if state=='dance':
        return pose(lean=2*s,tilt=7*s,wave=6*c,mood='laugh',rise=1.5*abs(c),slope=18*c,
                    left=(59,113+27*s,31*s,True),right=(143,113-27*s,-31*s,True),
                    legs=(12*max(s,0),12*max(-s,0)),prop=gem(101,143,.93,78*s),over=song(175,80+14*s,.9))
    if state=='eat':
        y=144-38*e
        roll=path('M-17 -5Q-16 -17 0 -17Q17 -16 18 -6L16 8Q8 18 -11 13Q-18 11 -17 -5',bay,ink,3.5)
        roll+=oval(0,-5,15,9,milk,ink,2.3)+oval(0,-5,7,5,pink)+line('M3 -4L8 -7',pool,3)
        return pose(mood='laugh' if i in (2,3,4) else '',tilt=3*s,wave=4*c,
                    left=(82+3*e,y+4),right=(120-3*e,y+3),prop=at(roll,101,y,10*s,1-.6*max(0,2*t-1)))
    if state=='special':
        return sea_stitch(i)
    if state=='grab':
        return pose(rise=1.5*e,mood='gasp',turn=-3*e,wave=-5*e,
                    left=(81-34*e,143-31*e,-38*e,True),right=(121+34*e,143-31*e,-38*e,True))
    if state=='shake':
        return pose(tilt=10*s,turn=5*s,mood='squeeze',wave=-7*s,lean=2*s,
                    left=(52-6*c,128-22*s,-35,True),right=(150-6*c,128+22*s,-35,True),
                    legs=(6*s,-6*s),slope=14*c,prop=gem(100+s*12,144,.95,32*s))
    if state=='thrown':
        return fly(s,c)
    if state=='impact':
        art=pose(mood='squeeze',wave=-6*e,tilt=4*s,left=(77,142),right=(126,142),slope=12*e)
        h=[.91,.66,.78,1.025,.99][i]
        if i in (1,2):
            art+=line('M159 155L176 136M163 166L183 164M43 173L24 169',ink,5)+line('M159 155L176 136M163 166L183 164M43 173L24 169',lemon,2.7)
        return floating(art,h=h,width=1+(1-h)*.12)
    if state=='dizzy':
        return dizzy(t)
    if state=='doubleTap':
        art=pose(mood='joy' if i in (1,2,3,4) else '',wave=6*s,tilt=7*s,
                 left=(81-14*e,143-47*e,8*e),right=(121+14*e,143-47*e,8*e),legs=(5*e,5*e),
                 over=at(path('M0 13C-34 -4 -13 -21 0 -9C13 -21 33 -4 0 13Z',pink,ink,3)+line('M-10 -6Q-9 -8 -6 -7',white,2.9),104,58-26*e,0,e*.86))
        return floating(art,h=1-.05*e,y=181-9*e)
    if state=='look':
        return pose(tilt=9*e,gaze=2*e,wave=6*s,blink=e if i in (3,4) else 0,
                    right=(121+35*e,143-73*e,-58*e),left=(81,143))
    raise KeyError(state)
