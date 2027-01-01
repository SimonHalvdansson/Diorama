"""Prism Bay • pairs of folded-glass sails above a floating interchange."""
from arcade import *

setup(231,15,4)
skyline()
water(-1.23,near=-91,far=25,setback=-28)
nt=material('Fjord').node_tree
for stop,shade in zip(nt.nodes['Color Ramp'].color_ramp.elements,('00638e','32c7ce')):
    stop.color=color(shade)
group('20  •  Split prisms')


def prism(x,d,z,w,r,h,lean,m):
    # The roof facets share their edges with the diagonal glazing bars.
    def ring(i):
        return [(x+lean*i+a*w*(1-.38*i),d+b*r*(1-.28*i),z+h*i+i*a*w*.74)
                for a,b in [(-.5,-.25),(.22,-.6),(.5,-.24),(.39,.41),(-.27,.49),(-.5,.25)]]
    low,high=ring(0),ring(1)
    faces=[(j,(j+1)%6,(j+1)%6+6,j+6) for j in range(6)]
    mesh('Faceted curtain wall',[xyz(*p) for p in low+high],faces+[tuple(range(6,12))],
         [m,'Mirror','Indigo','Ice'],False,[0,1,2,0,1,2,3])
    for j,(a,b) in enumerate(zip(low,high)):
        spar(a,b,.122 if j!=1 else .26,.18,'Ice')
        if j==1:
            tube((a[0],a[1]-.1,a[2]),(b[0],b[1]-.1,b[2]),.04,'Cool',6)
    for k in range(1,int(h*1.75)+1):
        ring_pts=ring(k/int(h*1.75))
        for j in (0,1,2,5):
            spar(ring_pts[j],ring_pts[(j+1)%6],.071,.065,
                 'Ice' if k%6==0 else ('Flare' if rng.random()<.1 else 'Mirror'))
    for j in (0,1,2):
        spar(high[j],high[j+1],.18,.18,'Ice')


for sign in (-1,1):
    for i in range(5):
        x=sign*(9+i*5)
        prism(x,12+3*cos(i*5),-2,4.1,5,10+4*sin(i+sign),1.3*sign,'Lagoon')
    for i in range(4):
        prism(sign*(14+i*4),-11,-2,4.6,5,12+i*1.5,-sign,'Indigo')
prism(-2.3,3,-1.6,5.6,6.8,16.54,-1.9,'Indigo')
prism(2.2,5,-1.6,4.3,5.2,11.94,1.6,'Lagoon')
for j in range(3):
    block(0,3.5,4.3+j*.51,7.1,1.52,.47,'Indigo' if j==1 else 'Ice',.08)
deck(0,4,-.72,14.15,14,'Indigo','Ice',0)
for sign in (-1,1):
    deck(sign*19,7,-.43,15,38,'Indigo','Ice',0)
    deck(sign*18,-35,-.28,15,34,'Chalk','Ice')
    for i in range(6):
        deck(sign*(9+i*.7),-31+i*2.5,.34-i*.116,7,2.3,'Indigo','Ice',0)
    mast(sign*6,-1,-.72,2.3,'Rail','Cool')
group('10  •  Sea loop')
for i in range(81):
    a=tau*i/81
    x,d=9*sin(a),-13+cos(a)*9
    for offset,breadth,ht,tint in [(0,2.12,.15,'Ice'),(-.98,.12,.28,'Ochre'),(.9,.07,.33,'Cool')]:
        block(x+offset*sin(a),d+offset*cos(a),ht,.87,breadth,.155,tint,a=-a)
    if i%4==0:
        tube((x,d,-1.5),(x,d,.11),.14,'Chalk')
for i in range(7):
    x=2.6*sin(i*2)
    d=-28-i*8
    deck(x,d,.24-i*.085,4.64,7.68,'Indigo','Ice')
    for s in (-1,1):
        rail(x+2*s,d-3.79,.24-i*.085,7.52,'Ochre',True)
        for j in range(3):
            block(x+1.45*s,d-2+j*2,.48-i*.085,.38,1.63,.54,'Chalk',.045)
    mast(x+.44,d+2,.24-i*.085,2.46,'Ice','Cool')
for j in range(31):
    x=(j-15)*3.4
    tower(x,56+j%3*6,6+sin(j*4)*2.1,3.43,3.6,'b9d5f8','86b6e3',['Cool'],.99,2)
for s in (-1,1):
    for i in range(5):
        x=s*(11.3+i*.72)
        d=-33.5+i*2.5
        for j in range(4):
            block(x+s*(j*.72-1.35),d,.54-i*.116,.54,1.6,.27,'Ochre' if j==0 else 'Chalk',.048)
        mast(s*(7.3+i*.67),d,.4-i*.116,1.46,'Ice','Cool')
    for i in range(4):
        prism(s*(17+i%2*4),-36-i*6,-1,4.1,4.3,7+i%3*5,-s*2,'Lagoon')
block(0,-19,-7,139,175,.2,'Indigo')
