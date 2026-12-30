"""Ochre, a pocket cartographer. Vector key drawings, in a 200-unit view box."""
from math import pi,cos,sin
ink='#352334'
deep='#231B2A'
cream='#FFF1C9'
light='#FFFFEE'
gold='#FFB343'
apricot='#F47B34'
red='#C14D32'
honey='#FFDA72'
scarf='#198B8B'
sea='#0C535F'
mint='#68E0C3'
rose='#F97968'
cocoa='#633A43'
def path(d,fill,stroke=ink,w=3.6):
 return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'
def flat(d,col):return path(d,col,'none',0)
def line(d,col=ink,w=2.2):return path(d,'none',col,w)
def dot(x,y,rx,ry,col,edge='none',w=0):
 return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}" stroke="{edge}" stroke-width="{w}"/>'
def shift(art,x=0,y=0,a=0,sx=1,sy=1,cx=0,cy=0):
 return f'<g transform="translate({x:.3f} {y:.3f}) translate({cx} {cy}) rotate({a:.3f}) scale({sx:.4f} {sy:.4f}) translate({-cx} {-cy})">{art}</g>'
def svg(a):
 return '<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 200 200" stroke-linecap="round" stroke-linejoin="round">'+a+'</svg>'
# Five different crest shafts and dark tips, swept back in the wind.
def crest(splay=0,wind=0):
 rear=path('M94 61Q84 46 53 45C31 45 29 61 45 67Q69 71 85 83Z',apricot)+flat('M56 47Q48 51 51 57Q44 60 48 66C26 64 31 43 56 47',ink)+flat('M57 48Q63 48 67 50Q59 56 62 66L54 66Q51 55 57 48',cream)
 low=path('M99 62Q90 39 69 28C53 19 39 22 37 34C34 50 65 51 80 70Z',apricot)+flat('M66 29Q56 28 53 39Q47 40 46 46C25 36 40 11 66 29',ink)+flat('M69 30L75 35Q64 36 62 52L53 49Q54 35 69 30',cream)+line('M68 42Q77 46 84 55',honey,2.4)
 mid=path('M107 61Q106 32 86 17C67 4 53 18 64 34Q79 49 84 66Z',gold)+flat('M88 21Q79 19 77 28Q69 25 64 31C53 12 73 6 88 21',ink)+flat('M91 24L96 31Q82 29 76 43L70 36Q75 23 91 24',light)+flat('M77 42Q86 35 93 49L95 60L84 60Z',apricot)
 front=path('M124 61C127 36 114 13 101 12C88 11 84 22 91 33Q100 48 98 64Z',gold)+flat('M117 27Q109 19 102 26Q96 23 90 29C83 7 108 7 117 27',ink)+flat('M119 30Q106 24 94 36L97 43Q108 34 121 39Z',cream)+line('M108 40L111 51',honey,3)
 last=path('M122 62C138 46 144 24 129 23C116 22 114 44 109 55Z',apricot)+flat('M118 36Q121 31 129 36L137 35C143 17 122 18 118 36',ink)+flat('M118 38L117 45Q127 41 134 47L136 41Q128 35 118 38',cream)
 return ''.join(shift(a,a=wind+f*splay,cx=106,cy=63) for a,f in [(rear,-1.3),(low,-.89),(mid,-.42),(front,.32),(last,.95)])
def eye(x,y,r,blink,dx,dy,mode):
 if mode=='laugh':
  shape=line('M-11 4Q-1 -10 11 3',ink,4.4)
 elif mode=='swirl':
  shape=dot(0,0,14,15,cream,ink,2.5)+line('M0 0C4 1 4 -5 -1 -5C-9 -5 -10 6 -2 8C8 11 13 -3 7 -10Q1 -16 -7 -11',ink,3.45)
 elif mode=='pinch':
  shape=line('M-10 -4L2 3L-10 7M-12 1L-7 2',ink,4)
  if x>110:shape=shift(shape,sx=-1)
 elif blink>=.94:
  shape=line('M-12 0Q0 10 12 -1',ink,4)
 else:
  iris=flat('M-13 -4C-12 -23 13 -22 14 -3C16 18 -12 21 -13 -4Z',ink)+flat('M-11 1Q0 7 12 -2C11 17 -11 17 -11 1',cocoa)+flat('M-9 6Q1 12 9 5Q1 18 -9 6',apricot)
  iris+=dot(dx,dy-3,9.7,11.4,deep)+dot(dx-4,dy-7,4.7,4.6,light)+dot(dx+6,dy-1,2.1,2.1,light)+line('M-6 8L-3 9',honey,1.7)
  shape=shift(iris,0,0,0,1,1-blink)
 return shift(shape,x,y,0,r,r)
def bill(gape):
 lower=path('M111 100Q119 120 141 107L124 97Z',red,ink,2.6)+flat('M117 103Q122 116 134 108L128 102Z',rose)
 return shift(lower,a=gape*15-3,cx=116,cy=100)+path('M110 99C117 91 128 92 141 99Q157 109 162 125Q139 106 118 106Q111 105 110 99Z',ink,ink,2.6)+flat('M113 100Q125 88 151 111Q132 100 115 103Z',gold)+line('M120 98Q125 96 130 99',cream,2.1)+dot(133,100,1.6,1.3,cocoa)
def head(blink=0,dx=1.3,dy=0,mode='',gape=0,splay=0,wind=0):
 a=crest(splay,wind)
 a+=path('M50 82C54 56 76 45 100 46C125 42 148 53 154 77Q155 83 161 85L155 89Q157 97 163 99Q160 103 155 103L158 107Q147 123 131 125Q104 134 73 125Q52 121 43 110Q50 111 51 107Q39 104 36 95Q43 98 46 94Q40 91 40 84Q47 87 50 82Z',gold,ink,4.6)
 a+=flat('M50 84Q57 63 74 58Q63 77 74 96L57 102Q49 103 44 98L52 95Q46 91 46 89ZM66 120Q107 131 143 117Q111 137 66 120',apricot)
 a+=flat('M56 96C64 73 89 66 106 78Q113 84 119 78C130 65 148 70 151 85L150 95L156 102C143 130 85 136 57 111L50 104Z',cream)
 a+=flat('M63 80Q64 63 80 59Q76 67 79 72Q70 74 63 80M84 56Q95 50 105 52Q101 53 99 57Q93 54 84 56',honey)
 a+=line('M57 74Q60 68 63 66M70 59L68 61',cream,3)+flat('M100 51Q115 49 119 58Q113 55 109 60Z',apricot)
 a+=flat('M56 105Q62 118 91 123L74 122Q59 117 53 109Z',honey)
 a+=dot(67,105,10.2,5.7,rose)+dot(149,100,6,4.2,rose)+line('M64 104L62 106M70 104L68 106',cream,1.6)
 a+=line('M76 71Q82 66 89 69M128 63Q134 60 139 64',cocoa,2.6)
 a+=eye(86,90,1.04,blink,dx,dy,mode)+eye(136,83,.8,blink,dx*.8,dy,mode)
 a+=shift(bill(gape),-1,3)
 return a
def compass(angle):
 a=dot(117,142,12,12,red,ink,2.8)+dot(117,140.8,9.7,9.7,gold,cream,1.4)+dot(117,141,7.35,7.35,sea,ink,1.1)
 a+=shift(flat('M117 132L120 141L117 149L114 141Z',cream)+flat('M117 132L120 141L114 141Z','#FF7042'),a=angle,cx=117,cy=141)
 return a
def boot(x,y,angle):
 a=path('M-6 -9L8 -8L9 -3Q18 -3 17 3Q15 7 1 6Q-14 7 -6 -9',apricot,ink,3.6)+line('M1 -1Q6 -4 8 -2',honey,2.2)
 return shift(a,x,y,angle)
def tail(angle=0):
 return shift(path('M81 145Q54 146 20 139C23 151 30 157 42 160L36 164Q53 170 76 158Z',ink)+flat('M32 143L39 144L44 156Q34 152 32 143Z',cream),a=angle,cx=74,cy=150)
def scarfcloth(flap):
 ribbon=path('M75 128C57 124 39 111 16 117Q24 122 27 129Q16 132 11 138C32 145 39 133 74 143Z',scarf,ink,3.7)+flat('M66 134Q46 128 36 135Q58 133 70 141Z',sea)+line('M30 120L36 134',mint,3.4)
 a=shift(ribbon,a=flap,cx=71,cy=133)
 a+=path('M54 108Q80 130 145 113L144 131Q138 137 126 139L115 150L102 146Q66 146 50 131Z',scarf,ink,3.8)+flat('M60 126Q113 137 140 124L135 132L119 136L113 145L97 137L68 134Z',sea)+line('M82 132Q93 135 101 134M106 134L110 134',mint,3)
 return a
def belly():
 return path('M61 114C34 132 48 171 83 175C109 180 142 171 146 150Q148 130 134 117Z',apricot,ink,4.4)+flat('M70 153Q94 127 136 136C153 155 124 176 95 174L84 172Z',cream)+flat('M76 157Q91 174 122 169Q102 178 80 170Z',honey)+line('M98 158L102 161L105 159M123 157L126 158L128 155',gold,2.2)
def wing(a=0):
 w=path('M76 126Q53 120 44 139Q39 152 34 153Q39 158 50 156L47 161Q60 165 68 161L67 166Q88 164 92 146C95 135 86 129 76 126Z',ink,ink,3.5)
 w+=flat('M68 129Q52 130 47 142Q60 139 65 149Q71 141 84 143Q82 129 68 129Z',gold)
 w+=flat('M58 136Q70 128 78 139Q69 138 63 143Z',honey)+flat('M46 147Q56 142 64 152Q75 143 88 148L83 155Q69 152 62 157Q57 150 41 153Z',cream)
 return shift(w,a=a,cx=78,cy=134)
def standing(rise=0,tilt=0,stretch=1,step=0,flap=0,needle=32,**kw):
 legs=boot(78,178,-6+step)+boot(121,178,6-step)
 body=tail(flap*.5)+belly()+scarfcloth(flap)+shift(head(**kw),0,-rise*.6,a=tilt,cx=100,cy=116)+shift(wing(-flap*.4),0,3,0,.96,.88,78,134)+compass(needle)
 return legs+shift(body,0,-rise,0,1,stretch,100,176)
# Asymmetric flight primaries bend back independently of the shoulder.
def flightwing(beat):
 top=path('M76 120C59 119 44 110 29 85Q23 71 14 75Q6 80 18 101C9 96 7 104 11 112Q15 123 25 126C11 122 15 141 40 145C34 150 42 158 58 155C89 152 98 130 76 120Z',ink)
 top+=flat('M16 80Q19 76 27 91Q37 109 52 114L37 121Q22 110 16 80M15 106Q26 120 33 123L29 125Q22 122 15 106',cocoa)
 top+=flat('M30 98Q37 106 47 112Q36 118 35 123L24 115Q26 105 30 98M35 124Q38 133 29 137L37 141Q42 137 43 129ZM43 143L52 145L49 151L41 149Z',cream)
 top+=flat('M77 124C67 119 55 123 47 111Q36 115 41 124L45 128Q46 137 55 141Q54 154 72 146Q86 138 77 124Z',apricot)
 top+=flat('M73 125Q62 126 47 116Q44 121 51 126Q48 130 58 133Q59 141 73 135Z',gold)+line('M53 122Q58 126 66 126',honey,2.9)
 return shift(top,a=beat,cx=75,cy=133)
def fly(beat,drift,wind,gape,blink=0):
 back=shift(flightwing(0),63,-4,72+beat*.38,.70,.74,71,133)
 back+=shift(tail(-12),-8,-7,-10,.87,.9,52,150)
 back+=shift(boot(62,164,-3)+boot(82,169,-11),-7,6,22,.98,.93,94,155)
 back+=shift(belly(),-3,-4,10,1.12,.9,92,139)
 back+=shift(scarfcloth(wind*.6-6),0,-3,4,1,1,100,136)
 front=shift(head(blink,3.5,-1.6,gape=gape+.44,splay=-9,wind=-34+wind),22,15,8,.98,.95,114,94)
 front+=shift(compass(81+beat),-1,9,0,.92,.92,117,141)
 front+=shift(flightwing(beat),6,0,0,.87,.95,75,133)
 speed=line('M8 62H30M34 62H42M14 56H27M9 166H33',sea,2.5)+line('M18 62H28M16 166H22',mint,1.65)
 return speed+shift(back+front,1,drift,0,.972,1,109,132)
def smack(t):
 h,rot,sweep=[(.87,4,-9),(.68,-6,-32),(.79,-4,-18),(1.02,3,2),(.96,0,-1)][t]
 a=standing(tilt=rot,mode='pinch',splay=5,wind=3,flap=sweep,gape=.21,needle=t*68)
 a=shift(a,0,0,0,1+.24*(1-h),h,96,185)
 if 0<t<3:
  a+=line('M155 172L171 159M159 179L181 177M30 178L15 172',ink,5)+line('M155 172L171 159M159 179L181 177M30 178L15 172',honey,2.7)
 return a
def northstar(x,y,s,turn):
 a=path('M0 -13Q2 -3 10 -2Q14 0 9 2Q2 4 1 12Q0 16 -2 11Q-4 3 -11 2Q-15 0 -10 -2Q-3 -4 -2 -11Q-1 -16 0 -13Z',honey,ink,2.9)+flat('M0 -9L2 -1L7 0L0 2L-1 5L-2 1L-6 0L-2 -1Z',light)
 return shift(a,x,y,turn,s,s)
def stumble(t):
 # The feet pivot on the floor. The compass spins in the opposite direction.
 amp=min(1,(1-t)*2.4); p=2*pi*t
 swing=sin(2.45*p)
 lurch=swing*amp
 back=front=''
 for j in range(3):
  phase=p*1.67+j*2*pi/3
  x=99+69*cos(phase)+lurch*4
  y=37+21*sin(phase)+9*cos(phase)
  a=northstar(x,y,(.89+.22*sin(phase))*amp,45*sin(p)+j*16)
  if sin(phase)<-.48:back+=a
  else:front+=a
 step=sin(2.45*p+.28)*amp
 feet=boot(78,178-6*max(-step,0),-6+step*20)+boot(121,178-7*max(step,0),6+step*22)
 h=head(mode='swirl' if t<.83 else '',gape=amp*.65,wind=10*lurch,splay=8*amp,blink=(1 if .83<=t<.91 else 0))
 h=shift(h,2*lurch,4*amp,10*lurch,1,1,100,112)
 body=tail(-8*step)+belly()+scarfcloth(12*step)+h
 body+=shift(flightwing(0),4,3,-19+24*step,.82,.74,73,133) if t<.83 else wing()
 body+=compass(32-t*1080)
 body=shift(body,0,0,4.6*lurch,1,1-amp*(.08+.028*cos(4*p)),100,176)
 return back+feet+body+front
def idle():
 return [
  standing(),
  standing(1.2,-.6,1.002,flap=2,needle=31,wind=-1),
  standing(2.3,-1,1.003,flap=4,needle=29,wind=-2),
  standing(2.8,-1.3,1.004,flap=5,needle=28,wind=-2.3),
  standing(1,blink=.55),standing(blink=1),
  standing(dx=-2.4,dy=-1.6,tilt=-4,flap=2,wind=2),
  standing(2,-7,dx=-2.6,dy=-2,flap=6,splay=3,wind=3,needle=14),
  standing(2.8,-8,dx=-2,dy=-2,flap=8,splay=8,wind=5,needle=22,gape=.46),
  standing(2,-6,dx=-1.7,dy=-1,flap=5,splay=4,wind=3,needle=47,gape=.15),
  standing(1,-2,dx=0,flap=3,splay=1)]
def pilot():
 return {
 'idle':(idle(),[0,1,2,3,2,1,4,5,4,0,6,7,8,9,7,6,10,0],[280,180,180,200,180,155,60,85,48,180,135,125,250,138,115,96,95,190],True),
 'thrown':([fly(*k) for k in [(23,-3,3,.78),(13,-1,4,.92),(-10,1,1,.89),(-30,3,-2,.76),(-34,4,-4,.70),(-25,1,-3,.73),(-4,-2,0,.82),(16,-4,2,.8)]],list(range(8)),[85,65,60,65,88,67,63,57],True),
 'impact':([smack(i) for i in range(5)],list(range(5)),[42,63,58,72,85],False),
 'dizzy':([stumble(i/20) for i in range(20)]+[standing()],list(range(21)),[108]*20+[140],False)}
roles=[gold,apricot,honey,red,scarf,sea,mint,cream]
SKINS=[
 ('Marigold',roles),
 ('Blue hour',['#8E9EE9','#6161A3','#C1CBFF','#AC5373','#DE6D50','#9D424F','#FFD17A','#FFF1DE']),
 ('Sea glass',['#6DD6BE','#319C98','#ACEEE0','#A04638','#DB5165','#922F55','#FFA38B','#FFEFCA']),
 ('Rosehip',['#FF9794','#D7566C','#FFD6B0','#A63D45','#6E67A3','#403865','#D2BFFF','#FFF3DA'])]
FIXED=[ink,deep,cocoa,light,rose,'#FF7042']
extra=pilot

def mapleaf(x,y,a=0,s=1):
 leaf=path('M-28 -14L-9 -18L9 -12L28 -17L28 14L9 19L-9 13L-28 18Z',cream,ink,3.2)
 leaf+=flat('M-9 -16L9 -10V17L-9 12Z',honey)+line('M-19 7Q-14 -6 -5 1T12 -3L17 2',scarf,2.6)
 leaf+=line('M13 -8L21 0M21 -8L13 0',red,3.5)+dot(-19,7,3,3,sea)
 return shift(leaf,x,y,a,s,s)

def blossom(x,y,s=1):
 a=path('M-3 7C-24 -7 -5 -20 0 -7C11 -22 23 -7 0 10Z',rose,ink,2.7)+line('M-8 -4Q-9 -7 -6 -7',light,2)
 return shift(a,x,y,0,s,s)

def berry(s,y):
 a=line('M-6 0Q-9 -13 8 -18',sea,3)+path('M5 -17Q-10 -31 -15 -18Q-6 -13 5 -17Z',mint,sea,2)
 a+=dot(0,3,14,13,red,ink,2.7)+dot(-1,1,11,9,rose)+dot(-6,-2,3,3,cream)
 return shift(a,156,y,-11,s,s)

def field(r=0,tilt=0,lean=0,step=0,kick=0,beat=0,fan=0,needle=36,
          fold=1,scroll=0,face='',frown=False,feet=True,**kw):
 if face=='sleep':
  kw['blink']=1
 if face=='frown':
  kw['dy']=3
  kw['blink']=.32
  frown=True
 faceArt=head(**kw)
 if frown:
  faceArt+=line('M72 72Q82 72 101 85M126 77L144 65',ink,4)
 if face=='sad':
  faceArt+=line('M76 74Q89 75 92 66M125 65Q127 71 141 68',cocoa,3.2)
  faceArt+=path('M66 96Q57 104 61 108C68 114 73 105 66 96Z',mint,sea,1.7)+dot(65,104,1.7,2.2,light)
 legs=shift(boot(78,178-abs(min(0,step))*9,-6-12*step-kick),step*6)+shift(boot(121,178-max(0,step)*9,6+14*step+kick),-step*6)
 body=tail(-beat*.26)+belly()+scarfcloth(beat*.36)
 body+=shift(faceArt,0,-r*.18,tilt,1,1,100,109)
 body+=compass(needle)
 if scroll:body+=mapleaf(143,150+scroll,-12,1.1)
 if fan:body+=shift(flightwing(beat),6,2,0,fan,fan,72,133)
 else:body+=shift(wing(beat),0,3,0,.96,.88,78,134)
 pose=shift(body,0,-r,lean,1+.2*(1-fold),fold,100,176)
 return (shift(legs,0,-max(0,r-1)) if feet else '')+pose

def chart(t):
 # The bill draws a new path from an old star. Five waypoints curl back over the crest.
 points=[(155,119),(175,99),(180,77),(164,51),(135,32),(98,30),(63,42),(40,66),(24,92)]
 a=''
 n=max(0,min(8,(t-.14)*15))
 for j in range(8):
  x,y=points[j]
  bx,by=points[j+1]
  k=min(1,n-j)
  if k<=0:break
  seg=f'M{x} {y}L{x+(bx-x)*k} {y+(by-y)*k}'
  for col,w in [(ink,7),(scarf,5),(mint,2.3)]:a+=line(seg,col,w)
 for i,(x,y) in enumerate(points):
  if i>n:break
  s=(.94 if i%2==0 else .38)*min(1,(n-i+.05)*2)
  if s>.04:a+=northstar(x,y,s,30*t+i*7)
 return shift(a,0,0,0,1,1) if t<.79 else f'<g opacity="{max(0,1-(t-.79)*5):.2f}">{a}</g>'

def draw(state,i,t):
 if state in ('idle','thrown','impact','dizzy'):
  bank,order,_,_=pilot()[state]
  return bank[order[i]]
 a=t*2*pi
 u=sin(a)
 v=cos(a)
 rise=sin(pi*t)
 hop=rise*rise
 if state=='thinking':
  view=field(1+u,tilt=-5+3*u,lean=-2,dx=-2,dy=-3,splay=3*v,beat=-18+3*v,needle=53+18*u)
  curl=path('M158 26C151 12 178 6 182 19C186 31 169 28 172 39', 'none',ink,8)+line('M158 26C151 12 178 6 182 19C186 31 169 28 172 39',honey,4)+dot(172,49,3.5,3.5,scarf,ink,2)
  return view+shift(curl,-2,4*u,-7+8*v,1,1,170,29)
 if state=='working':
  return field(tilt=6+v*4,dx=1,dy=3,fold=.94,beat=-31+5*u,needle=40*u,scroll=1+2*u,wind=-4*v)
 if state=='juggling':
  back=front=''
  for k in range(3):
   p=a+2*pi*k/3
   x,y=98+74*cos(p),59+35*sin(p)
   card=mapleaf(x,y,40*sin(p),.56)
   if sin(p)<-.4:back+=card
   else:front+=card
  # Keep the orbit just above the eyes.
  return back+field(tilt=u*5,dx=2*v,dy=-3,fold=.83,beat=7+14*v,fan=.77,needle=a*180/pi,gape=.58)+shift(front,0,-22)
 if state=='sweeping':
  # The rolled parchment closes up as the scattered trail markers disappear.
  w=45+33*v
  scroll=path(f'M{-w} -9H{w}V10H{-w}Z',cream)+line(f'M{-w+4} 2Q0 -6 {w-4} 1',scarf,2.6)
  for x in (-w,w):
   scroll+=shift(path('M-6 10V-10C-5 -19 7 -19 8 -12L9 11C8 18 -6 19 -6 10Z',gold,ink,2.9)+dot(1,-11,6,4,cream,ink,2),x,0)
  return field(tilt=6+2*u,fold=.93,dx=2*v,dy=3,beat=-28*u)+shift(scroll,102,158,2*u)
 if state=='notification':
  flag=path('M0 0Q16 -12 36 -4V21Q20 14 0 26Z',scarf,ink,3.2)+line('M17 2L17 9',cream,4)+dot(17,14,2,2,cream)
  return field(r=2+2*v,tilt=-4,fan=.86,beat=5+15*u,splay=6,dx=2,dy=-1,gape=.65+.5*u)+shift(flag,151,28+6*u,7*u)
 if state=='attention':
  return field(r=7*hop,tilt=-9*hop,step=u*.9,lean=u*3,fan=.91,beat=-23+46*hop,mode='laugh' if hop>.28 else '',gape=hop,splay=7*hop,wind=3*u)+northstar(166,42,.13+hop*1.15,100*t)
 if state=='error':
  return field(r=-5*rise,tilt=7*rise,lean=-3*hop,fold=1-.13*rise,face='sad',gape=0,wind=-15*hop,splay=-12*hop,needle=32+148*rise,beat=-8*hop,dy=2)
 if state=='sleeping':
  body=field(r=-5,tilt=11+2*u,face='sleep',fold=.72+.022*u,wind=-20+u,beat=-9,feet=False,needle=97)
  return body+dot(168,71-7*u,6+u,6+u,mint,sea,2)+dot(166,69-7*u,1.6,1.6,light)
 if state=='waking':
  return field(r=6*hop,tilt=-10*rise,fold=.73+.27*min(t*2,1),face='sleep' if t<.55 else '',fan=.88,beat=31*hop-14,gape=1.2*rise,splay=3*rise,wind=-13*(1-t))
 if state in ['tapLeft','tapRight']:
  k=1 if state=='tapLeft' else -1
  return field(tilt=9*k*rise,lean=k*rise*3,dx=-3*k,dy=-2*rise,splay=5*hop,wind=-4*k*rise,gape=.85*hop,beat=10*k*hop,step=hop*k)+blossom(25 if k>0 else 162,56-19*t,.08+.87*rise)
 if state=='tickle':
  return field(r=4*hop,tilt=u*8,lean=-u*4,mode='laugh',gape=.78+.44*v,beat=-30-7*u,step=u,splay=3*rise,fold=1-.08*abs(u))
 if state=='annoyed':
  return field(tilt=u*5,fold=1-.09*hop,wind=-8*rise,face='frown',splay=7*hop,beat=12*hop,needle=32-65*u)+line('M154 29Q161 32 158 39M166 29Q162 34 171 36M159 43Q164 37 170 44',red,3.5)
 if state=='grab':
  return shift(field(tilt=-6*rise,fan=.8,beat=-22+34*t,gape=t,splay=6*rise,dy=-3,kick=17*t),0,-2*rise)
 if state=='drag':
  return shift(field(fan=.78,beat=-55+12*u,gape=.55,fold=.96,dy=2,kick=16+7*u,wind=-5*v),3,-6,5*u,1,1,100,45)
 if state=='shake':
  return shift(field(fan=.83,beat=-23+14*u,mode='pinch',gape=.9,wind=-11*u,fold=.94,needle=32+110*u),0,-5,9*u,1,1,100,95)
 if state=='walk':
  return field(r=3*abs(u),step=v,tilt=2*u,beat=8*v,wind=-4+2*v,needle=30+8*u)
 if state=='dance':
  return field(r=4*abs(v),step=u,tilt=-8*u,lean=2.4*u,fan=.84,beat=-12+28*u,needle=360*t,mode='laugh',gape=.68+.29*v,fold=1-.045*abs(u))
 if state=='eat':
  return field(tilt=4*rise,dx=3,dy=3,beat=-38*rise,gape=1.15*hop,mode='laugh' if t>.6 else '')+(berry((1 if t<.53 else .54),154-26*hop) if t<.76 else '')
 if state=='special':
  return field(tilt=-8*rise,fold=1-.18*rise,r=-3*rise,dx=3*u,dy=-3,beat=-23+44*hop,fan=.9,gape=.6*hop,needle=32+720*t)+chart(t)
 if state=='doubleTap':
  return field(tilt=-7*hop,fan=.84,beat=18*hop,step=hop,mode='laugh',gape=hop,wind=3*hop)+blossom(166,56-25*t,1.15*rise+.05)
 if state=='look':
  return field(tilt=8*rise,dx=2,dy=3*rise,beat=-26*hop,needle=32+360*t,splay=-4*hop,wind=-8*hop)
 raise KeyError(state)
