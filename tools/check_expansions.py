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


def point(degrees):
    a=math.radians(degrees)
    return (math.cos(a),math.sin(a))


def subtract(a,b):
    return (a[0]-b[0],a[1]-b[1])


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]


def angle(a,v,b):
    u,w=subtract(a,v),subtract(b,v)
    cosine=dot(u,w)/(math.hypot(*u)*math.hypot(*w))
    return math.degrees(math.acos(max(-1,min(1,cosine))))


def intersection(a,b,c,d):
    u,v,w=subtract(b,a),subtract(d,c),subtract(c,a)
    t=(w[0]*v[1]-w[1]*v[0])/(u[0]*v[1]-u[1]*v[0])
    return (a[0]+t*u[0],a[1]+t*u[1])


def arc_excluding(a,b,excluded):
    # Select the directed endpoint arc containing none of the excluded points.
    start=math.atan2(a[1],a[0])
    sweep=(math.atan2(b[1],b[0])-start)%(2*math.pi)
    inside=[0<(math.atan2(p[1],p[0])-start)%(2*math.pi)<sweep for p in excluded]
    check(all(inside) or not any(inside),'excluded vertices select one endpoint arc')
    return math.degrees(2*math.pi-sweep if any(inside) else sweep)


def secant(d,degrees):
    # From external (-d,0), use a ray at the given inclination.
    a=math.radians(degrees)
    root=math.sqrt(max(0,1-d*d*math.sin(a)**2))
    near=d*math.cos(a)-root;far=d*math.cos(a)+root
    return ((-d+near*math.cos(a),near*math.sin(a)),
            (-d+far*math.cos(a),far*math.sin(a)))


obtuse_inside=obtuse_outside=major_far=0
for _ in range(2000):
    values=sorted(random.sample(range(3600),4))
    a,c,b,d=[point(v/10) for v in values]
    p=intersection(a,b,c,d)
    alpha=(values[1]-values[0])/10;beta=(values[3]-values[2])/10
    theta=angle(a,p,c)
    check(math.hypot(*p)<1,'alternating chords cross inside')
    close(theta,(alpha+beta)/2,'interior opposite-arc half-sum')
    close(theta,angle(p,a,d)+angle(a,d,p),'interior auxiliary triangle proof')
    close(angle(c,p,b),180-theta,'adjacent angle consistency')
    obtuse_inside+=theta>90

    distance=1.002+12*random.random()**3
    limit=math.degrees(math.asin(1/distance))
    x,y=sorted([random.uniform(-.999*limit,.999*limit) for _ in range(2)])
    if y-x<.001:
        y=min(.9999*limit,x+.001)
    p=(-distance,0)
    a,b=secant(distance,y);c,d=secant(distance,x)
    far=arc_excluding(b,d,[a,c]);near=arc_excluding(a,c,[b,d])
    theta=angle(b,p,d)
    close(theta,(far-near)/2,'two secant exterior half-difference')
    close(angle(b,c,d),theta+angle(p,b,c),'two secant auxiliary triangle proof')
    check(far>near,'external far arc greater than near')
    obtuse_outside+=theta>90;major_far+=far>180

    t=(-1/distance,math.sqrt(1-1/distance**2))
    a,b=secant(distance,x)
    far=arc_excluding(t,b,[a]);near=arc_excluding(t,a,[b])
    close(dot(t,subtract(p,t)),0,'constructed tangent perpendicular to radius')
    theta=angle(t,p,b)
    close(theta,(far-near)/2,'tangent secant exterior half-difference')
    close(angle(t,a,b),theta+angle(p,t,a),'tangent secant auxiliary triangle proof')
    close(angle(p,t,a),angle(t,b,a),'tangent chord side-selected equality')
    obtuse_outside+=theta>90;major_far+=far>180

    u=(t[0],-t[1])
    minor=angle(t,(0,0),u);major=360-minor
    theta=angle(t,p,u)
    close(theta,180-minor,'two tangent supplementary formula')
    close(theta,(major-minor)/2,'two tangent arc-difference formula')
    obtuse_outside+=theta>90

check(obtuse_inside>100,'test family includes many obtuse interior angles')
check(obtuse_outside>100,'test family includes many obtuse exterior angles')
check(major_far>100,'test family includes major far arcs')

for path in (ROOT/'diagrams/circles').glob('*.svg'):
    if path.name not in ['02-interior-chord-angle.svg','04-two-secant-angle.svg',
                         '04-tangent-secant-angle.svg','04-two-tangent-arcs.svg']:
        continue
    svg=ET.parse(path).getroot();m=json.loads(svg.find('s:metadata',NS).text)
    actual=[(float(e.get('cx')),float(e.get('cy')))
            for e in svg.findall('.//s:circle',NS) if e.get('r')=='4']
    ps=m['unit_points'];screen=m['points'];o=m['origin'];s=m['scale']
    for k,p in ps.items():
        close(screen[k][0],o[0]+s*p[0],'drawn point horizontal calibration')
        close(screen[k][1],o[1]-s*p[1],'drawn point vertical calibration')
        check(any(math.dist(q,screen[k])<.002 for q in actual),'metadata circle point actually drawn')
        if k not in ['P','O']:
            close(math.hypot(*p),1,'specified circle point lies on circle')
    kind=m['configuration']
    if kind=='interior':
        close(angle(ps['A'],ps['P'],ps['C']),m['theta'],'actual inside diagram angle')
        expected_arcs=[m['arc_AC'],m['arc_BD']]
    else:
        expected_arcs=[m['far_arc'],m['near_arc']]
        pairs={'two_secants':('B','D'),'tangent_secant':('T','B'),'two_tangents':('T','U')}
        a,b=pairs[kind]
        close(angle(ps[a],ps['P'],ps[b]),m['theta'],'actual external diagram angle')
        for contact in ['T','U']:
            if contact in ps:
                close(dot(ps[contact],subtract(ps['P'],ps[contact])),0,'actual drawn tangency')
    # Independently measure the SVG highlight paths, not just their metadata.
    highlighted=[]
    for polyline in svg.findall('.//s:polyline',NS):
        points=[tuple(map(float,p.split(','))) for p in polyline.get('points').split()]
        if len(points)<10 or not all(abs(math.dist(p,o)-s)<.002 for p in points):
            continue
        directions=[math.atan2(o[1]-p[1],p[0]-o[0]) for p in points]
        sweep=sum((b-a+math.pi)%(2*math.pi)-math.pi for a,b in zip(directions,directions[1:]))
        highlighted.append(abs(math.degrees(sweep)))
    check(len(highlighted)==2,'two actual intercepted arc highlights')
    for actual_arc,expected in zip(sorted(highlighted),sorted(expected_arcs)):
        check(abs(actual_arc-expected)<.002,'actual SVG intercepted-arc measure')

# Delivered worked-example and exercise values, checked independently.
for measured,expected in [((90+100)/2,95),(2*112-70,154),((80+140)/2,110),
                          ((180-60)/2,60),(2*36+48,120),((250-70)/2,90),
                          ((150-50)/2,50),(2*35+50,120),(180-124,56),
                          ((218-142)/2,38),((210-70)/2,70),((232-80)/2,76)]:
    close(measured,expected,'delivered arc-angle example or answer')
print(f'{checks} total expansion checks passed; {obtuse_inside} obtuse inside cases, '
      f'{obtuse_outside} obtuse outside cases and {major_far} major far-arc cases.')
