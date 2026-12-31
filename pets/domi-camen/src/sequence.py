"""Time sheet for Camén. All durations in milliseconds before Domi's playback adjustment."""
from acting import *

def clips():
    seq={}
    def add(name,frames,ms,loop=False,order=None):
        if order is None:order=range(len(frames))
        if isinstance(ms,int):ms=[ms]*len(order)
        assert len(ms)==len(order)
        seq[name]=(loop,[(d,frames[i])for d,i in zip(ms,order)])
    wave=[0,.67,1,.67,0,-.67,-1,-.67]
    rise=[0,.34,.76,1,.81,.36,0]
    add('idle',[front(),cat(sit=False,y=1,tail=4,gaze=3),cat(sit=False,y=2,t=2,gaze=8,tail=10),
                cat('blink',sit=False,y=1),cat('rest',sit=False,y=1),cat(sit=False,x=-2,t=-4,gaze=-9,tail=-9)],
        [550,265,460,240,95,150,90,210,520,340],True,[0,1,2,1,3,4,3,0,5,1])
    seq['special']=(False,hunger())
    add('look',[cat(x=u*5,t=u*10,gaze=10*u) for u in wave],230,True)
    add('slowBlink',[cat(''),cat('dream'),cat('blink'),front(True,True)],[330,160,155,760,135,200,300],order=[0,1,2,3,2,1,0])
    add('knead',[knead(u) for u in wave],145,True)
    add('tailTalk',[cat(tail=24*u,t=4*u,gaze=7*u) for u in wave],160,True)
    add('headBump',[chinrub(u) for u in rise],[190,125,165,430,175,155,220])
    add('beg',[lift(u,'food') for u in rise],[180,180,230,480,200,180,220])
    add('nip',[f for _,f in seq['special'][1][22:29]],[150,150,150,115,190,185,190])
    add('groom',[lick(u) for u in rise],[190,140,130,260,140,150,160],True)
    add('stretch',[stretch(u) for u in rise],[220,190,270,460,260,170,230])
    add('loaf',[loaf(0),loaf(1),loaf(.2,'blink'),loaf(0,'')],[640,740,235,400,185],order=[0,1,2,3,2])
    add('sleeping',[loaf(v,t=3) for v in [0,.45,1]],[620,520,700,630],True,[0,1,2,1])
    add('waking',[loaf(0),loaf(.7,'blink'),stretch(1),stretch(.68),stretch(.4),cat('blink',y=6),cat()],[280,200,430,240,200,200,250])
    add('turnAway',[profile(),pose(profile(),h=.98,cy=190)],[820,850,430],order=[0,1,0])
    add('walk',[walk(i)for i in range(8)],105,True)
    for key in ('working','thinking','juggling','sweeping'):
        add(key,[study(i,key) for i in range(8)],195 if key=='thinking' else 135,True)
    add('notification',[lift(f) for f in (0,.45,.92,.75,1,.66,.3)],[340,150,190,130,200,175,180],True)
    add('attention',[pose(cat('grin' if v>.5 else '',left=18*v,right=18*v,t=v*6),y=-17*v,h=1-.10*v,cy=190)+
                     (heart(32,89-v*30,v) if v else '') for v in rise],[190,160,230,520,260,230,610])
    add('error',[cat('pout' if u>.5 else 'dream',y=u*22,t=-11*u,tail=10*u) for u in [0,.43,.78,1,.92,.74]],[200,220,210,1200,330,440])
    for sign,key in ((1,'tapLeft'),(-1,'tapRight')):
        add(key,[cat('rest' if u>.45 else '',x=-6*u*sign,t=-12*u*sign,gaze=-8*sign,tail=-10*u) for u in rise],[160,115,145,470,220,170,170])
    add('tickle',[cat('grin',x=2*u,t=11*u,left=8+7*u,right=8-7*u) for u in wave],105,False,list(range(8))*2)
    add('doubleTap',[pose(cat('grin',left=10*f,right=10*f),y=-14*f,h=1-.1*f,cy=190) for f in rise],105)
    add('annoyed',[cat('dream' if v<.6 else 'pout',gaze=9,t=13*v,tail=16*v) for v in [0,.45,.76,1,.9,.76]],[170,175,220,1000,435,400])
    add('grab',[cat('wide',y=i,left=i*2,right=i*2,sit=False)for i in [0,1,3,5]],70)
    add('drag',[pose(cat('wide',sit=False,y=6,tail=10*u,left=4+3*u,right=4-3*u),t=8*u,h=.94,cy=30) for u in wave],140,True)
    add('shake',[cat('tight',t=13*u,y=10,tail=-12*u)for u in [0,1,0,-1]],95,True)
    add('thrown',[toss(i)for i in range(8)],80,True)
    add('impact',[pose(cat('tight',y=2),h=f,cy=190) for f in (.82,.66,.76,1.00,.94)],64)
    add('dizzy',[stagger(i) for i in range(13)],175)
    add('dance',[pose(cat('grin',left=12+11*u,right=12-11*u,tail=-12*u),t=-8*u,h=.93,cy=180) for u in wave],125,True)
    add('eat',[cat('' if i<2 else 'rest' if i%2==0 else 'lick',y=d,t=3*sin(i)) for i,d in enumerate([0,-1,3,2,6,3,7,2,0])],[345,220,140,170,145,180,150,320,430])
    return seq
