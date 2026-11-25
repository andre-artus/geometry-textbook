"""Focused numerical and SVG checks for the November 25 expansions.

These support editorial review; they do not replace the written proofs.
Run with Python 3, using only its standard library.
"""
from pathlib import Path
import json
import math
import random
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
NS={'s':'http://www.w3.org/2000/svg'}
checks=0


def check(condition,message):
    global checks
    checks+=1
    assert condition,message


def close(a,b,message):
    check(math.isclose(a,b,rel_tol=1e-8,abs_tol=1e-8),message)


random.seed(1125)
for _ in range(1000):
    a,b,h=[random.uniform(.1,20) for _ in range(3)]
    shear=random.uniform(0,30)
    z=random.uniform(0,h)
    left=shear*z/h
    close(((left+a)-left)*b,a*b,'sheared section area')
    B=random.uniform(.1,100)
    close(B*(1-z/h)**2,B*((h-z)/h)**2,'base/apex profile conversion')
    r=random.uniform(.1,20)
    z=random.uniform(0,r)
    close(math.pi*(r*r-z*z),math.pi*r*r-math.pi*z*z,'disk-annulus identity')

close(4*12*.5,24,'four slab example')
close(3*4*5,60,'sheared prism example')
close(math.pi*2**2*5,20*math.pi,'disk/rectangle volume comparison')
close(2*math.pi*2*5+2*math.pi*2**2,28*math.pi,'cylinder surface')
close(2*(4*math.pi+4*5+math.pi*5),40+18*math.pi,'prism surface')
check(not math.isclose(28*math.pi,40+18*math.pi),'volume equality does not force surface equality')
close(2*2*4+1*2*.5,17,'bulged cuboid volume')
close(6*2+2*2,2*2+6*2,'reversed step volumes')
check(6!=2,'reversed step sections differ')
close(15*8,120,'constant-area volume exercise')
close((4+9+16)*2,58,'sample layer sum')
close(100*10*.2,200,'one hundred finite slabs')
for n in [1,3,10,100,1000]:
    # Midpoint layer sums for A(z)=4+z^2 on [0,1].
    total=sum(4+((i+.5)/n)**2 for i in range(n))/n
    close((4+1/3)-total,1/(12*n*n),'midpoint sum error shrinks under refinement')

for path in (ROOT/'diagrams/measurement').glob('05-cavalieri-*.svg'):
    svg=ET.parse(path).getroot()
    data=json.loads(svg.find('s:metadata',NS).text)
    if path.name.endswith('-shear.svg'):
        for prism in data['prisms']:
            ox=prism['points']['A'][0]
            s=prism['scale'];shift=prism['shear']
            for screen,(x,y) in zip(prism['section'],[(0,0),(3,0),(3,4),(0,4)]):
                close(screen[0],ox+s*(x+.45*y+shift/2),'actual projected section x')
                close(screen[1],405-s*(2.5+.22*y),'actual projected section y')
            close(prism['points']['A'][1]-prism['points']['E'][1],5*s,'actual perpendicular height')
    elif path.name.endswith('-equal-area.svg'):
        close(math.pi*(data['screen_radius']/data['scale'])**2,
              data['rectangle'][2]*data['rectangle'][3]/data['scale']**2,
              'actual planar disk/rectangle areas')
    elif path.name.endswith('-sampling.svg'):
        check(all(not data['bulge_heights'][0]<=z<=data['bulge_heights'][1]
                  for z in data['sample_heights']),'sample cuts miss actual bulge interval')
        close(math.prod(data['bulge']),1,'actual bulge volume')
    elif path.name.endswith('-layers.svg'):
        close(data['slabs']*data['area']*data['thickness'],24,'slab diagram data')

print(f'{checks} focused Cavalieri checks passed.')
