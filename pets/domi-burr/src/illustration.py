"""Burr. A sturdy little badger with a living mantle and a stubborn seedling."""
from math import cos, sin, pi, degrees, atan2, hypot

# Mantle from dark to light, guard hair, silver, cream, shade, bark, sap, fruit and berry shadow.
SKINS=[
    ('Orchard',['#245540','#478737','#8BCA41','#CEF16B','#403A50','#726883','#FFF3CB','#E8B989','#985634','#FEB849','#FC554B','#B12B43']),
    ('First frost',['#235467','#398FA2','#80D9E2','#CAFFF3','#374365','#707FA2','#FFF5E8','#C9D3F0','#89556C','#FEBD82','#F98BD2','#BB4672']),
    ('Russet',['#80384B','#D85130','#FF9431','#FFE065','#493341','#865454','#FFF8DC','#FBD6A0','#724761','#FFC67C','#ECBFFF','#9253A5']),
    ('Heather',['#453867','#815697','#BC8CCA','#FFD2F0','#39334F','#6F6A97','#F8F0F8','#D5C0E7','#995379','#FFB555','#93EEB4','#208076']),
]
FIXED=['#261D30','#15131F','#FFFEF5','#FFAE3B','#A45731','#FF817C','#823748','#453049','#94E9E0','#FFF273']
pine,moss,leaf,tip,coat,silver,cream,shad,wood,sap,berry,jam=SKINS[0][1]
ink,dark,snow,amber,iris,rose,mouth,snout,dew,gleam=FIXED
TAU=2*pi


def edge(d,c,w=3.7,stroke=ink):
    return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{w}"/>'


def fill(d,c):
    return edge(d,c,0,'none')


def line(d,c=ink,w=2.4):
    return edge(d,'none',w,c)


def oval(x,y,rx,ry,c,w=0,stroke=ink):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{c}" stroke-width="{w}" stroke="{stroke}"/>'


def place(art,x=0,y=0,angle=0,sx=1,sy=None,cx=0,cy=0):
    if abs(sx)<.001 or sy==0:
        return ''
    if sy is None:
        sy=sx
    return f'<g transform="translate({x:.3f} {y:.3f}) rotate({angle:.3f}) scale({sx:.3f} {sy:.3f}) translate({-cx} {-cy})">{art}</g>'


def sprout(angle):
    stem=line('M0 3Q-1 -6 5 -14',ink,6)+line('M0 2Q1 -7 4 -12',leaf,2.5)
    high=edge('M1 -8C0 -22 18 -32 35 -25C26 -23 29 -15 20 -10Q12 -5 1 -8Z',leaf,3.3)
    high+=fill('M4 -12Q12 -18 26 -21Q19 -8 4 -10Z',moss)
    high+=line('M8 -16Q13 -22 19 -22',tip,2.5)
    low=edge('M0 -3Q-12 0 -19 -8Q-24 -15 -30 -15C-23 -21 -2 -20 0 -3Z',leaf,3.3)
    low+=fill('M-3 -5L-19 -13Q-16 -6 -3 -5',moss)+line('M-18 -16L-13 -15',tip,2.5)
    return place(stem+place(high,1,-8,angle*.7,1,1,1,-8)+low,99,42,angle,.96,.94)


def ear(x,side,fold):
    a=edge('M-13 10C-33 -18 15 -31 17 -6Q19 7 2 15Z',coat,4.2)
    a+=fill('M-12 5C-20 -19 11 -18 14 -8Q10 -10 2 -6Z',cream)
    a+=fill('M-9 3C-8 -8 6 -10 10 -4L4 6Z',rose)
    return place(a,x,57,side*(16+fold),side,1)


def mask(side):
    # The stripe grows from a brow into two separate cheek tufts.
    a=fill('M-19 11Q-14 -27 6 -40Q11 -34 17 -32Q34 -20 32 3L34 22Q21 21 15 16Q13 23 9 25Q-2 11 -15 19Z',coat)
    a+=fill('M-9 -17Q-4 -30 5 -36Q9 -30 13 -30Q22 -24 23 -14Q19 -18 12 -17L16 -13Q2 -21 -9 -17',silver)
    a+=fill('M-15 11Q-12 4 -10 3Q-5 18 2 11Q11 8 25 14L19 9L29 12L30 17Q22 17 14 14L10 20Q1 11 -15 15Z',ink)
    return place(a,100+side*30,86,0,side,1)


def eye(side,mood,blink,focus):
    if mood=='swirl':
        e=oval(0,0,14,15,snow,2.7)
        e+=line('M-2 0C0 5 6 -1 2 -4C-3 -9 -10 -1 -6 5C2 17 17 2 7 -8Q0 -14 -7 -8',ink,3.45)
    elif mood=='squish':
        e=line('M-10 -4L5 1L-11 7M-11 1L-7 1',snow,4.3)
    elif mood=='happy':
        e=line('M-11 3Q-3 -10 8 2',snow,4.4)
    elif mood=='sleep' or blink>.85:
        e=line('M-11 -1Q-1 8 10 -2',shad,4.2)
    elif mood=='grump':
        e=edge('M-12 -4Q2 -2 10 2C11 15 -11 14 -12 -4Z',iris,2)
        e+=fill('M-10 -2L8 2Q7 8 -1 7Q-9 6 -10 -2',dark)
        e+=oval(-4,2,3,2,snow)
    else:
        e=edge('M-14 -2C-14 -23 14 -20 14 -1C14 16 -12 20 -14 -2Z',iris,2.7,dark)
        e+=fill('M-10 2Q-4 10 11 4Q6 15 -5 11Z',amber)
        e+=oval(focus,-3.8,10.8,11.4,dark)
        e+=oval(focus+side*4,-7,5.2,4.9,snow)+oval(focus-side*4,.4,1.9,2,snow)
        e+=line('M-6 7L-3 9',gleam,2)
        e=place(e,sy=1-blink)
    k=1.08 if mood=='start' else 1
    return place(e,100+side*31,86,0,-side*k,k)


def brow(side,mood):
    a=edge('M-13 -1C-8 -9 6 -7 13 -2Q15 3 7 3Q-1 1 -7 4Q-14 6 -13 -1Z',cream,1.6,ink)
    a+=line('M-8 0Q-3 -4 3 -3',snow,2.1)
    angle={'sad':-25,'start':-8,'grump':30,'swirl':-5*side,'happy':-9,'sleep':1}.get(mood,9)
    return place(a,100+32*side,69 if mood=='grump' else 66,-side*angle,-side,1)


def face(mood='',blink=0,gaze=0,wind=0,hood=0):
    art=ear(53,-1,wind*.6)+ear(147,1,-wind*.6)
    art+=edge('M37 84C39 52 69 36 90 38Q95 32 102 35L107 31L108 37Q143 37 159 67Q164 76 164 88Q165 96 172 101L165 104Q167 108 172 110Q168 114 160 114Q162 119 164 120Q154 125 145 124C125 140 78 139 55 125Q42 126 36 120L39 114Q32 114 27 108L35 103L29 99Q35 96 37 84Z',cream,4.5)
    art+=fill('M36 106Q49 119 65 112Q89 128 130 116L117 124Q142 123 164 108Q160 112 153 112L157 119Q151 121 144 119Q136 128 107 130Q75 131 55 121Q47 123 43 119L47 113Q39 111 36 106Z',shad)
    art+=fill('M71 48Q85 41 95 43Q100 50 102 54Q109 46 123 47Q110 52 106 70L101 78Q99 60 92 55Q85 48 71 48Z',snow)
    art+=line('M93 50L96 55M107 43L113 42',shad,2.5)
    art+=mask(-1)+mask(1)
    art+=eye(-1,mood,blink,1+gaze)+eye(1,mood,blink,1-gaze)
    art+=brow(-1,mood)+brow(1,mood)
    art+=oval(54,104,12,5.4,rose)+oval(146,104,12,5.4,rose)
    art+=line('M50 105L53 102M56 105L59 102M142 105L145 102M148 105L151 102',cream,1.8)
    # The long pale snout and upturned triangular nose give him his badger profile.
    muzzle=fill('M79 107Q88 99 95 90Q100 82 105 90Q113 103 121 108C117 130 84 130 79 107Z',snow)
    if mood=='happy' or mood=='joy':
        muzzle+=edge('M89 111Q100 116 112 111Q111 123 101 123C94 123 90 118 89 111Z',mouth,2.6)
        muzzle+=fill('M94 118Q100 114 107 118Q100 124 94 118',rose)
    elif mood=='grump' or mood=='sad':
        muzzle+=line('M91 117Q100 109 109 117',ink,3.1)
    elif mood in ('start','swirl','squish'):
        muzzle+=oval(100,116,5,4.7,mouth,2.8)+oval(100,117.5,2.8,1.8,rose)
    else:
        muzzle+=line('M100 106L100 111Q94 114 89 111M100 111Q106 114 111 111',ink,3)
    muzzle+=edge('M86 99C88 93 112 93 114 99C116 103 103 110 100 110C93 109 84 104 86 99Z',snout,2.6)
    muzzle+=fill('M88 101Q94 104 101 101Q108 104 112 100Q108 107 100 108Q90 105 88 101Z',dark)
    muzzle+=line('M91 99Q95 97 101 98M107 99L108 99',snow,2)
    muzzle+=line('M81 109L82 110M118 110L119 109',wood,2.3)
    art+=place(muzzle,hood)
    if mood=='sad':
        art+=edge('M60 98Q50 110 59 115Q70 114 60 98Z',dew,2)
    art+=sprout(wind)
    return art


def fruit(x,y,r=1):
    base=edge('M-7 -1Q-5 -9 0 -7Q8 -8 8 0C8 11 -9 10 -7 -1Z',jam,2.8)
    base+=oval(-1,-1.8,5.5,4.5,berry)+oval(-2.5,-3,2.2,2.2,snow)
    return place(base,x,y,0,r)


def mantle(side,bend=0):
    # Layered tufts that bend with each shoulder.
    a=edge('M-10 -12Q-8 -23 5 -20Q14 -28 24 -17Q35 -17 36 -6Q45 -4 43 8Q46 12 52 15Q47 20 38 19L40 26Q25 25 19 20L12 26Q7 18 -5 17L-14 19Q-20 8 -10 -12Z',pine,3.7)
    a+=fill('M-9 -8Q-9 -18 6 -16Q13 -25 24 -14Q35 -13 32 -5Q43 -3 40 8L33 7Q25 1 19 10Q6 3 -7 14Z',moss)
    a+=fill('M-6 -10Q-1 -18 8 -13Q13 -21 22 -12Q33 -13 30 -4Q38 -5 39 4Q33 -1 25 3Q20 -2 12 2Q1 -1 -6 4Z',leaf)
    a+=line('M13 -11Q16 -16 20 -10M25 -9Q28 -9 27 -6M33 -2L35 -1',tip,3)
    a+=fill('M24 8Q35 8 42 15Q34 13 28 16L29 13Z',leaf)
    a+=fruit(10,-2,1.06)+fruit(23,1,.75)
    a+=edge('M9 -7Q0 -20 -10 -12Q-4 -5 9 -7Z',leaf,2)
    return place(a,100+side*38,130,side*bend,side,1)


def torso():
    a=edge('M55 113Q44 135 52 157C58 180 141 181 148 157Q154 141 144 115Z',coat,4.2)
    a+=fill('M57 143Q62 157 85 161Q95 167 126 161Q117 174 92 172Q67 172 57 160Z',ink)
    a+=fill('M63 150Q73 165 93 164L89 155L74 149M133 145L110 153L107 166Q130 163 136 154',silver)
    a+=edge('M64 129Q81 136 99 142Q123 129 138 128L138 140L99 157L61 139Z',wood,3.6)
    a+=line('M72 136L88 142M113 141L127 135',sap,2.4)
    a+=edge('M89 143Q100 133 111 143Q115 153 100 162Q86 156 89 143Z',sap,2.6)
    a+=fill('M93 148Q101 144 108 148Q106 153 100 157Z',wood)
    a+=line('M93 143L101 142',cream,2.4)
    return a


def foot(side,x,y,a=0):
    shape=edge('M-13 -13Q7 -15 14 -8Q22 -5 22 1C25 9 11 10 1 9Q-18 11 -13 -13Z',coat,4.3)
    shape+=fill('M-10 0Q1 -10 16 -4Q3 -3 -6 5L-10 5Z',silver)
    shape+=fill('M-3 6Q2 -5 6 6ZM8 6Q11 -6 15 6ZM16 5Q18 -3 20 4Z',cream)
    return place(shape,x,y,a*side,side,1)


def fist(side,x,y,a=0,palm=False):
    b=edge('M-11 -8C-4 -15 10 -13 14 -4Q20 5 11 11Q3 16 -11 10Q-18 3 -11 -8Z',coat,3.6)
    b+=fill('M-12 1Q-10 -10 1 -10Q10 -9 12 -2Q3 -5 -5 -1Z',silver)
    if palm:
        b+=oval(0,4,8,6,rose)+line('M-8 -3L-7 -5M-1 -5L0 -7M7 -5L7 -3',shad,3.6)
    else:
        b+=fill('M-10 3Q-9 -1 -6 0Q-5 7 -9 11Q-9 8 -10 3M-2 3Q0 0 3 0Q5 7 -1 12Q0 9 -2 3M7 3Q8 0 11 0Q14 5 9 10Q9 6 7 3Z',cream)
    return place(b,x,y,a*side,side,1)


def arm(side,x,y,a=0,palm=False,ax=None,ay=139):
    start=100+side*37 if ax is None else ax
    d=hypot(x-start,y-ay)
    basis=f'M0 -12Q{d*.5:.2f} -14 {d:.2f} -10L{d:.2f} 10Q{d*.5:.2f} 15 0 11Q-9 -1 0 -12Z'
    return place(edge(basis,coat,3.4),start,ay,degrees(atan2(y-ay,x-start)))+fist(side,x,y,a,palm)


def pose(lean=0,tilt=0,turn=0,wind=0,mood='',blink=0,focus=0,lift=0,
         left=(60,149,-8),right=(140,149,-8),stride=0,step=0,toe=0,back='',front='',prop=''):
    legs=foot(-1,75+stride,170-max(0,step),toe)+foot(1,125-stride,170+min(0,step),-toe)
    chest=torso()+mantle(-1,2+wind*.5)+mantle(1,1-wind*.6)
    body=chest+place(face(mood,blink,focus,wind,turn*.3),100+turn,83-lift*.6,tilt,.983,.975,100,87)
    body+=prop+arm(-1,*left)+arm(1,*right)+front
    return back+legs+place(body,100,167-lift,lean,1,1,100,167)



def flare(x,y,k=1,a=0):
    shape=edge('M-3 -5L1 -14L4 -6L13 -4L7 2L10 11L1 7L-7 11L-6 3L-13 -2Z',sap,2.6)
    shape+=fill('M-2 -4L1 -8L3 -4L9 -3L5 1L6 6L1 3L-4 6L-3 0L-8 -2Z',gleam)
    return place(shape,x,y,a,k)


def acorn(x,y,k=1,angle=0):
    a=edge('M-11 -3Q-13 12 0 17Q13 9 11 -4Z',wood,3.2)
    a+=fill('M-6 0L9 -3Q11 5 4 9Q-5 7 -6 0',sap)
    a+=edge('M-14 -3Q-14 -13 -1 -13Q13 -14 15 -3L12 0L0 -1L-11 2Z',pine,3.2)
    a+=line('M-8 -6Q-4 -10 3 -9',leaf,2.71)+line('M0 -13Q-1 -16 4 -18',ink,3.6)
    return place(a,x,y,angle,k)


def blade(x,y,a=0,k=1):
    b=edge('M0 12C-17 6 -11 -6 4 -16C10 -5 16 4 0 12Z',leaf,2.9)
    b+=fill('M1 7Q7 -5 3 -12Q4 -3 1 7M-3 7Q-11 -1 -1 -8L-1 -3Q-5 0 -3 7Z',tip)
    b+=line('M-1 11L2 -7M0 3L6 -2',pine,2.3)
    return place(b,x,y,a,k)


def shield(strength,phase):
    """Moving roots find one another, then a single immense leaf fills the rim."""
    if strength<.02:
        return ''
    back=''
    branches=''
    for j,side in enumerate((-1,1)):
        limb=edge('M-8 1C-8 -21 31 -21 32 -46Q30 -55 27 -60L28 -69C58 -63 48 -32 34 -24Q23 -15 12 -5L11 -1Z',wood,3.4)
        limb+=fill('M-5 -2C3 -17 34 -19 35 -47Q37 -32 26 -24Q4 -10 3 -2Z',sap)
        limb+=edge('M39 -28Q47 -42 54 -40Q50 -32 39 -28Z',shad,2.3)
        limb+=edge('M36 -58Q46 -65 40 -72Q37 -69 36 -58Z',shad,2.4)
        limb+=line('M-27 -16Q-7 -14 3 -21Q35 -42 45 -35',ink,8)
        limb+=line('M-27 -16Q-7 -14 3 -21Q35 -42 45 -35',sap,4)
        limb+=blade(48,-58,50+7*phase,.68)+fruit(41,-46,.81)
        back+=place(limb,100,181,side*(18*(1-strength)+phase*3),side*strength,strength)
        # New shoots turn inward while the roots lengthen.
        twig=edge('M-7 -1Q0 -20 28 -16Q39 -14 44 -29Q43 -7 26 -8Q10 -9 -7 -1Z',wood,2.7)
        twig+=line('M4 -7Q14 -16 29 -12',sap,2.3)
        branches+=place(twig,100,181,side*phase*6,side*strength,strength)
    f=max(0,(strength-.16)/.84)
    field=edge('M0 -73C11 -65 24 -62 33 -60C35 -30 25 -16 0 -4Q-37 -24 -33 -59Q-9 -65 0 -73Z',pine,4.2)
    field+=fill('M0 -68Q12 -60 27 -58Q30 -26 0 -14Z',moss)
    field+=fill('M0 -67L-28 -55Q-25 -36 -20 -33Q-17 -54 0 -59Z',leaf)
    field+=line('M-25 -50Q-23 -27 0 -15Q19 -25 25 -48',leaf,3.6)
    field+=blade(0,-40,0,1.45)
    field+=line('M-6 -23L-3 -27L3 -27L6 -23',sap,2.9)
    return back+place(field,100,181,0,f,f)+branches


def bramble(i):
    k=[0,.03,.1,.22,.48,.7,.86,1,1,.98,.91,.64,.31,0][i]
    c=cos(TAU*i/13)
    brace=min(1,k*2.6)
    scatter=''
    if i in (6,7,8,9,10):
        for j in range(3):
            a=1.9*j+.45
            scatter+=blade(100+70*cos(a),120+44*sin(a)-(i-6)*8,21*(i+j),.56)
    a=pose(lift=-7*brace+6*k,tilt=4*brace*c,mood='grump' if i in (2,3,4,5) else 'joy' if i>=9 and i<12 else '',
           wind=8*c*brace,left=(60-5*k,149+12*brace-30*k,12*brace),
           right=(140+5*k,149+12*brace-30*k,12*brace),stride=-4*brace,
           front=shield(k,c)+scatter)
    return a


def plant(progress):
    soil=edge('M-22 4Q-17 -8 -10 -6C-6 -15 10 -11 13 -4Q20 -5 23 4Z',wood,3.6)
    soil+=line('M-12 -2L-9 -3M-3 -7L3 -7',shad,2.5)
    bud=line('M0 -5Q1 -15 0 -23',pine,4)
    bud+=blade(-7,-17,-49,.66)+blade(6,-24,52,.76)
    return place(soil+place(bud,0,-4,0,progress,progress,0,-4),162,176)


def watering_can(x,y,angle):
    handle=line('M-9 -11Q-32 -21 -26 1Q-23 9 -11 7',ink,9)+line('M-9 -11Q-32 -21 -26 1Q-23 9 -11 7',sap,3.8)
    spout=edge('M7 9L27 -13L24 -18L35 -9L25 -4L15 14Z',wood,3.5)
    jug=edge('M-15 -13Q1 -9 13 -14L17 9Q17 21 -15 15Z',sap,3)
    jug+=fill('M6 -9L12 -10L15 10Q9 14 -10 12Q7 12 6 -9Z',wood)
    jug+=line('M-8 -6L-8 5M-4 -7L-4 -3',cream,2.9)
    return place(handle+spout+jug,x,y,angle)


def message(k):
    a=edge('M-23 -15L24 -13L25 12L-25 15Z',cream,3.4)
    a+=fill('M-20 11L0 -3L22 10Z',shad)
    a+=line('M-21 -11L0 5L21 -10',wood,3.1)
    a+=blade(0,-1,20,.71)
    a+=line('M-14 -19L-19 -26M-4 -21L-4 -31M7 -19L13 -26',ink,5.4)
    a+=line('M-14 -19L-19 -26M-4 -21L-4 -31M7 -19L13 -26',sap,2.9)
    return place(a,100,140-9*k,4*k)


def shovel(k):
    # A small fan rake sweeps leaves around his boots.
    stem=line('M-11 14L15 -35',ink,9)+line('M-11 14L15 -35',wood,4)
    rake=edge('M-14 4L3 14L-1 22L-6 20L-4 15L-10 13L-12 18L-17 15L-15 10L-20 9L-22 13L-26 11L-21 1Z',sap,3.2)
    return place(stem+rake,105+24*k,148,5+18*k)


def sway(t):
    k=min(1,2.7*(1-t))
    lean=sin(TAU*2.5*t)*k
    rock=cos(TAU*2.5*t)*k
    front=back=''
    for j in range(3):
        p=TAU*(1.7*t+j/3)
        star=flare(100+69*cos(p),38+17*sin(p)+6*cos(p),k*(.9+.21*sin(p)),180*t)
        if sin(p)<-.35:
            back+=star
        else:
            front+=star
    return pose(lean=2*lean,tilt=10*lean,turn=2*rock,wind=10*rock,lift=-6*k,
                mood='swirl' if t<.84 else 'sleep' if t<.95 else '',
                left=(60-21*k,149-16*k+15*rock,36*lean),
                right=(140+21*k,149-16*k-15*rock,-36*lean),
                step=13*lean,toe=16*rock,front=front,back=back)


def fly(s,c):
    # A short tail, both trailing boots and the tucked forearm read as airborne.
    tail=edge('M49 125Q26 127 13 106Q7 122 23 133L17 136Q35 141 51 138Z',coat)
    tail+=fill('M15 114L27 123L23 124L31 130Q18 126 15 114',cream)
    body=place(tail,46,129,s*8,1,1,46,129)
    body+=foot(-1,47,148+7*c,26)+foot(-1,76,165-5*c,53)
    body+=place(torso(),80,125,53,1,1.24,100,137)
    body+=place(mantle(-1,0),60,113,32+8*s,1,1,62,130)
    body+=place(mantle(1,0),131,121,-12+8*s,.97,.9,138,130)
    body+=arm(1,170,130+9*c,39,True,130,128)
    head=place(face('start',0,2.3,-17+6*c,5),119,87+3*s,11+5*s,.925,.925,100,86)
    body+=head+arm(-1,75,133-5*c,37,False,59,121)
    body+=blade(27,59+8*c,72+17*s,.73)+line('M23 88L47 91M28 100L37 101',moss,3)
    return place(body,100,101+2*s,2*c,.98,.98,100,100)


def curl(c):
    # Fold the berry-covered mantle like a blanket.
    base=pose(tilt=-7,mood='sleep',wind=-3+4*c,lift=-6,
              left=(76,134,10),right=(119,136,4))
    coatfold=place(mantle(-1,0),81,154,-6,1.18,1,63,130)
    coatfold+=place(mantle(1,0),119,155,7,1.13,.96,137,130)
    return place(base+coatfold,100,182,0,1,.79+.022*c,100,182)


def draw(state,i,t):
    p=TAU*t
    s,c=sin(p),cos(p)
    e=sin(pi*t)
    if state=='idle':
        gaze=[0,0,-.1,0,0,.3,1,2,2.3,2,1.4,0,0,0,-.4,0][i]
        return pose(lift=1.1*s,wind=-3.1*s-2*sin(2*p),tilt=-1.4*s,turn=gaze,
                    blink={3:.4,4:1,5:.45}.get(i,0),focus=gaze,
                    left=(60,149-s),right=(140,149+s))
    if state=='thinking':
        bud=acorn(38,71+4*s,.86,19*c)
        return pose(lift=-2,tilt=-6+2*s,turn=-3,wind=4*c,focus=-2.4,
                    left=(61,99+4*s,11),right=(112,120,-21),prop=bud)
    if state=='working':
        rain=place(edge('M0 -8Q9 3 0 6Q-9 4 0 -8Z',dew,2.2),148,134+22*t,0,.94)
        prop=watering_can(109,134,12+8*s)
        return pose(tilt=6+2*s,turn=4,wind=4*c,lift=-3+2*c,focus=2,
                    left=(78,132+2*c,24),right=(132,150+s),prop=prop,front=rain+plant(.72+.18*s))
    if state=='juggling':
        # Toss a small harvest up the left shoulder and catch it on the right.
        basket=''
        for j in range(3):
            angle=((i+j*3)%9)*pi/6
            if angle<=pi:
                x=100-74*cos(angle)
                y=117-95*sin(angle)**.77
            else:
                x=100+57*cos((angle-pi)*2)
                y=130
            basket+=acorn(x,y,.78,angle*51) if j==0 else fruit(x,y,1.22)
        return pose(lift=-6,tilt=6*c,focus=2*s,wind=s*7,mood='start',
                    left=(42,131+6*cos(3*p),32,True),right=(158,131-6*cos(3*p),32,True),
                    front=basket)
    if state=='sweeping':
        leaves=blade(65+27*s,170-9*abs(c),42+77*c,.8)+blade(91+25*s,171-11*abs(s),-86*c,.52)
        return pose(lean=2*s,tilt=6*s,lift=-3,wind=5*c,focus=s,
                    left=(87+13*s,144-5*c,14),right=(120+13*s,127+4*c,26),
                    prop=shovel(s),front=leaves)
    if state=='notification':
        return pose(lift=1.3*c,tilt=-4*s,wind=3*c,mood='start',focus=-1,
                    left=(74,152-9*s,4),right=(126,152-9*s,5),prop=message(s))
    if state=='attention':
        jump=[0,-3,4,9,9,6,1,-1,0][i]
        garden=blade(27,83-18*e,40*s,e)+flare(173,63-22*e,1.1*e,21*s)+flare(57,31,1.14*e)
        a=pose(mood='happy' if 2<=i<=5 else 'joy' if i<7 else '',
               left=(60-16*e,149-59*e,-22,True),right=(140+16*e,149-59*e,-24,True),
               wind=-6*e,tilt=3*s,step=4*s,front=garden)
        return place(a,100,181-jump,0,1,1-.034*e,100,181)
    if state=='error':
        own=place(blade(0,0,49,.83)+line('M-5 6L-11 13',wood,3),104,143,55*e)
        return pose(lift=-7*e,mood='sad' if i<7 else '',wind=29*e,tilt=-6*e,
                    left=(81,149,21),right=(126,149,-3),prop=own)
    if state=='sleeping':
        return curl(c)
    if state=='waking':
        if i==0:
            return curl(-1)
        a=pose(tilt=-5*e,mood='start' if i<5 else '',blink=1 if i<4 else 0,
               wind=6*s,left=(60-15*e,149-52*e,4,True),right=(140+15*e,149-52*e,4,True))
        return place(a,100,181,0,1,1-.19*max(0,1-2.6*t),100,181)
    if state in ('tapLeft','tapRight'):
        side=-1 if state=='tapLeft' else 1
        paw=(100+side*(40+8*e),149-43*e,27*s,True)
        return pose(tilt=8*side*e,turn=3*side*e,wind=-7*side*s,focus=2*side*e,
                    mood='joy' if 0<i<4 else '',
                    left=paw if side<0 else (60,149),right=paw if side>0 else (140,149),
                    front=flare(100+side*68,104-30*e,e,37*s))
    if state=='tickle':
        return pose(tilt=6*sin(2*p),lift=3*s,wind=6*s,step=11*s,mood='happy' if i<6 else '',
                    left=(60+15*e,149-33*e+7*s,20*s),right=(140-15*e,149-33*e-7*s,-20*s),
                    front=blade(162,103-20*e,66*s,.8*e))
    if state=='annoyed':
        return pose(tilt=3*s,turn=4*s,wind=-8*s,mood='grump' if i<6 else '',
                    left=(60+48*e,149-11*e,30),right=(140-48*e,149+3*e,-30),
                    front=line('M155 49L158 38M162 55L174 52',berry,4) if i in (2,3,4) else '')
    if state=='drag':
        return pose(lean=5*s,tilt=-3*s,lift=1.4,wind=-6*c,mood='start',
                    left=(55,154-4*c),right=(145,154+4*c),step=9*s,toe=24*c)
    if state=='walk':
        return pose(lean=2*s,turn=5,focus=2,tilt=1.7*c,lift=1.2*sin(2*p),
                    left=(62-13*c,142-9*s),right=(138+12*c,143+8*s),
                    wind=-6*s,step=12*s,stride=9*c,toe=-16*c)
    if state=='dance':
        return pose(lean=2*s,tilt=5*s,lift=s,focus=2*s,wind=7*c,step=17*s,toe=23*c,
                    mood='happy',left=(53,115-27*s,10*c,True),right=(147,115+27*s,-10*c,True),
                    front=blade(30,74+12*s,-66*c,.88)+blade(166,70-10*s,30*c,.66))
    if state=='eat':
        snack=place(fruit(-6,4,1.28)+fruit(7,0,1.1)+blade(5,-9,65,.48),100,148-35*e,10*s,1-.8*max(0,t*2-1))
        return pose(tilt=2*s,wind=4*c,mood='happy' if i in (2,3,4) else '',
                    left=(80,150-30*e,20),right=(120,150-30*e,20),prop=snack)
    if state=='special':
        return bramble(i)
    if state=='grab':
        return pose(tilt=-3*e,turn=2*e,wind=6*e,mood='start',
                    left=(60-20*e,149-42*e,44*e,True),right=(140+20*e,149-42*e,44*e,True))
    if state=='shake':
        return pose(lean=1*s,tilt=8*s,turn=3*s,wind=9*c,mood='squish',step=7*s,
                    left=(46-7*s,132-16*s,-17,True),right=(154-7*s,132+16*s,-17,True))
    if state=='thrown':
        return fly(s,c)
    if state=='impact':
        a=pose(tilt=4*s,wind=6*c,mood='squish',left=(52,152),right=(148,152))
        h=[.94,.66,.79,1.017,1][i]
        if i in (1,2):
            a+=line('M34 179L14 162M160 183L183 176M41 166L22 138M159 163L172 141',wood,5)
            a+=line('M34 179L14 162M160 183L183 176M41 166L22 138M159 163L172 141',sap,2.4)
        return place(a,100,181,0,1+.07*(1-h),h,100,181)
    if state=='dizzy':
        return sway(t)
    if state=='doubleTap':
        token=place(edge('M0 15C-35 -2 -15 -19 0 -7C16 -19 33 -1 0 15Z',berry,2.8)+line('M-11 -5L-8 -7',snow,2),100,61-9*e,6*s,.85*e)
        return pose(mood='joy' if i<5 else '',lift=2*e,wind=5*s,tilt=3*s,
                    left=(60,149-44*e),right=(140,149-44*e),front=token)
    if state=='look':
        butterfly=edge('M0 -1Q-24 -21 -13 0Q-17 10 -1 4Q17 10 12 0Q22 -17 0 -1',sap,2.9)
        butterfly+=line('M0 -4L0 4',ink,3.8)
        guest=place(butterfly,33+88*e,31-9*e,30*s,e,.48*e+abs(s)*.59)
        return pose(tilt=4*s,wind=-6*e,lift=-2*e, focus=1.5*s,front=guest)
    raise KeyError(state)
