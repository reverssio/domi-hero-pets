"""Export the SVG animation keys with librsvg. Run with Python 3 from the repository."""
from pathlib import Path
import json
import subprocess
import sys
from sequence import clips
from portrait import fills,g

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]/'tools'))
import rgba
from build import encode
from paints import PaintTable

# Fur tones only. White feet and blaze, ear linings, nose, outlines and eyes keep their colors.
COAT='817e75 595850 454641 76746b 948879 b4a38e 605e56 8b867c 615d56 474642 5e5d55 858379 888279 474540 706d62 514e49 62584a 55534d'
LOOKS=[
 ('sunbeam','Sunbeam','a27a52 6c5241 534039 885f45 b48257 c6a77d 805b43 a8835a 825d45 55473d 76553c 9d7248 a87d59 5f4838 836446 614936 784f32 6e4e39'),
 ('rain','Rain','748891 434f5c 353e4d 667b89 7b919c 9eb2b7 505c68 7d929b 455b6c 343f4d 465970 728996 71899e 394356 5b7383 3d4d60 536070 455768'),
 ('twilight','Twilight','887989 5d4d5c 453846 766575 968290 b7a1aa 625367 8f7e8a 67536a 4b3f4b 605064 87758a 90798c 483c4b 755d71 544451 665068 5e4c5a')]
FIXED='202122 303030 2c2d2c 3d3c39 383934 424548 1c1d1d 222322 1c2422 24382d 6d9260 bdcf86 fffcf4 e8e5dd bdbcb9 f3f0e7 9a805f 7f6c56 b39876 72534f 453537 be9e88 bab5a8 242425 d6968a d58483 cf6161 e9ac83 386a59 589588 c58145 f5c256 ffe0a5 429c80'
def colors(s):return ['#'+v.upper() for v in s.split()]

def render(items,size):
    # Reserve a margin around every key, including the swinging ears and the hand.
    cols=min(6,len(items))
    doc=f'<svg width="{size*cols}" height="{size*((len(items)+cols-1)//cols)}" xmlns="http://www.w3.org/2000/svg">'+fills()
    for j,art in enumerate(items):
        doc+=g(art,f'translate({size*(j%cols)} {size*(j//cols)}) scale({size/200}) translate(10 10) scale(.9)')
    data=subprocess.check_output(['rsvg-convert'],input=(doc+'</svg>').encode())
    (w,h),buf=rgba.read_bytes(data,'rsvg export')
    for j in range(len(items)):
        start=4*((j%cols)*size+(j//cols)*size*w)
        yield b''.join(buf[start+r*4*w:start+(r*w+size)*4] for r in range(size))

def export(n=128):
    ext=json.loads((HERE/'notes.json').read_bytes())
    ext['looks']=[dict(id=id,name=name,palette=dict(zip(colors(COAT),colors(swatches),strict=True))) for id,name,swatches in LOOKS]
    spec=dict(scale=1,pixel_art=False,anchor=dict(x=n//2,baseline=round(n*.905)),
              contentBox=dict(x=round(n*.15),y=round(n*.085),w=round(n*.70),h=round(n*.82)),
              roam=dict(anim='walk',faces='left'),antigem=ext,animations={})
    keys=clips()
    spec['idlePool']=dict(anims=[dict(anim=name,ms=sum(ms for ms,_ in keys[name][1]),weight=1)
        for name in ('knead','headBump','tailTalk','slowBlink','beg','groom','stretch','loaf','turnAway')])
    budget=0
    for name,(loop,beats) in keys.items():
        bank={}
        order=[bank.setdefault(a,len(bank))for _,a in beats]
        cells=list(render(bank,n))
        if name=='idle':
            paints=PaintTable(colors(FIXED),ext['looks'],b''.join(cells))
        frames=[]
        folder=HERE/'frames'/name
        folder.mkdir(exist_ok=True,parents=True)
        gap=n
        for i,cell in enumerate(cells):
            hits=[j for j,alpha in enumerate(cell[3::4]) if alpha]
            gap=min(gap,hits[0]//n,n-1-hits[-1]//n,min(min(j%n,n-1-j%n)for j in hits))
            assert gap>=1,(name,i,'clipped edge')
            path=folder/f'{i:02d}.png'
            path.write_bytes(rgba.sheet(n,n,[paints.apply(cell)],1))
            frames.append(path.relative_to(HERE).as_posix())
        cost=len(cells)*(n+2)**2*4
        assert cost<=6*1024**2
        budget+=cost
        spec['animations'][name]=dict(frames=frames,order=order,ms=[d for d,_ in beats],loop=loop)
        print(name,len(cells),'cells, minimum margin',gap,flush=True)
    assert budget<=24*1024**2
    print('Atlas upper bound',budget)
    (HERE/'build.json').write_bytes(encode(spec))

if __name__=='__main__': export()
