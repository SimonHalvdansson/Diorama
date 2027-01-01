"""Prism Bay • terraced sail towers above a lagoon and a swept causeway."""
from glass_city import *

metropolis(231,5,7.3)
distant(244,'bay')
rng=Random(231)
water(-1.23,near=-33,far=37,setback=-1)
for stop,shade in zip(material('Fjord').node_tree.nodes['Color Ramp'].color_ramp.elements,('007a9d','18daca')):
    stop.color=color(shade)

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
    for k in range(1,int(h*1.85)+1):
        ring_pts=ring(k/int(h*1.85))
        for j in (0,1,2,5):
            spar(ring_pts[j],ring_pts[(j+1)%6],.031,.056,
                 'Ice' if k%14==0 else ('Flare' if rng.random()<.1 else 'Mirror'))
    for j in (0,1,2):
        spar(high[j],high[j+1],.18,.18,'Ice')



    # The white diagonal spandrels reveal how tall the flanks are.
    for k in range(4):
        a,b=ring(k/4),ring((k+1)/4)
        for i in (0,1):
            spar(a[i+k%2],b[i+1-k%2],.17,.22,'Enamel')
        if k==3:
            for side in (0,1):
                for p in range(1,5):
                    t=p/5
                    def ft(v):
                        return tuple(u+(w-u)*t for u,w in zip(v[side],v[side+1]))
                    spar(ft(a),ft(b),.06,.11,'Enamel')

group('40  •  The financial district')
for j in range(9):
    x=(j-4)*8.2
    highrise(x,34,7+5*sin(j*1.61),6.4,6,'Ice','Glass',.44,.36)
    if j in (0,2,6,7):
        prism(x,51,-2,7,9,48+6*cos(j),3.6,'Clear')
for s in (-1,1):
    deck(s*33,8,-.6,30,58,'Enamel','Enamel')
    for j in range(5):
        prism(s*(26+2*cos(j)),27-j*10,-1,8.74,7.1,28+11*sin(j*4),-3.1*s,'Glass')
deck(0,44,-.42,160,37,'Enamel','Ice')
group('30  •  Twin sails')
for x,d,w,h,lean in [(-5.2,24,10.7,32.2,-5.2),(5.12,26,7.4,23.8,5.9),
                     (-14,7,8.6,27,-4.5),(18,10,9.6,34,3.3)]:
    prism(x,d,-1.3,w,10,h,lean,'Ink')
    for z in [1,2.14,3.28]:
        block(x,d,z,w+1.6,12,.42,'Enamel',.18,-.24)
        block(x,d,z-.51,w+.9,11.36,.64,'Glass',.12,-.24)
    for i in range(3):
        mast(x+i-1,d-6.2,3.48,1.86,'Ice')
for z in (10.7,11.62,12):
    spar((-7,23,z),(8.17,25,z),2.64,.28,'Enamel')
spar((-7,23,11.14),(8.17,25,11.14),2.29,1.19,'Glass')
# A low crescent hotel follows the lagoon. The floors step back.
group('20  •  Crescent')
for i in range(22):
    a=i*.083-.94
    x=-20+11*cos(a)
    d=-7+11*sin(a)
    h=6.82+2.32*cos(3*a)
    block(x-.91*cos(a),d-.91*sin(a),h/2-1,4.4,1.12,h+2,'Ink',a=a)
    for j in range(12):
        if j*.72>h:break
        block(x,d,j*.72,3.66,1.13,.19,'Enamel',.03,a)
    if i%3==0:
        block(x+1.52*cos(a),d+1.52*sin(a),h*.51,.21,.09,h+.41,'Pool',a=a)
group('10  •  Causeway')
# Continuous bands around a long curve, including the road underside.
def curve(i,offset=0,rise=0):
    a=i/111*4.49-2.32
    r=10.85+offset
    return (3.49+r*cos(a),-5+r*sin(a),2.14+rise+.62*cos(2*a))
for j in range(111):
    for k,z,w,h,m in [(0,0,.55,2.24,'Chalk'),(0,.36,.27,2.61,'Enamel'),
                      (0,.51,.08,1.21,'Glass'),(-1.19,.65,.31,.14,'Enamel'),(1.19,.65,.31,.14,'Enamel')]:
        spar(curve(j,k,z),curve(j+1,k,z),h,w,m)
    if j%9==0:
        x,d,z=curve(j)
        tube((x+.7,d,-1.62),(x,d,z),.47,'Ice',10,.27)
    if j%18==0:
        x,d,z=curve(j,.83,.55)
        ribbon(x,d,z,1.01,'Saffron',.74)
# Extend the causeway to a foreground terrace.
x,d,z=curve(0)
for k in (-.97,.97):
    spar((x+k,d,z+.45),(-4+k,-23,3),.34,.32,'Ice')
spar((x,d,z),(-4,-23,2.42),2.4,.74,'Ice')
deck(0,-31,2.51,27,17,'Chalk','Enamel',0)
for j in range(3):
    block(3.16,-27,2.65+j*.32,13-j,8-j,.32,'Enamel')
    block(3.16,-23.01-j*.5,2.59+j*.32,12.9-j,.071,.09,'Pool')
rail(-10,-22.76,2.54,7.6,'Ice',h=.62)
for i in range(4):
    x=-6.57+.53*i
    ribbon(x,-23.07,2.51,2.13+i*.3,'Saffron',.85)
for j in range(5):
    block(11.8,-20,2.87+2.42*j,8.4,7,.25,'Ice',.07,-.42)
    block(12.56,-19,3.99+2.42*j,7.31,7,2.36,'Ink',.08,-.42)
    block(11.71,-20,3.28+2.42*j,8.24,6.87,.59,'Clear',.065,-.42)
for dx in (7.7,8.25):
    tube((dx,-21,1.4),(dx+1.42,-21,12.6),.138,'Ice')
crane(16,12,2.98,16,11,'Saffron',-1)
for j in range(5):
    x=-5.4+j*.56
    block(x,-26,2.57,.32,7.15,.14,'Pool')
for s in (-1,1):
    x=1.54*s
    for k in range(6):
        block(x+k*.34,-25.5,3.51,.172,3.61,.06,'Saffron' if s==1 else 'Enamel',a=-.18)
for j in range(3):
    ribbon(-6.4+j*.57,-25,2.51,2.4+j*.48,'Ice',1.2)
block(0,0,-3,232,158,.14,'Pool')

from bay_gardens import blossom
for i in range(4):
    blossom(4.45+i*1.71,-24.5,3.47,3.21+1.02*sin(i),i+7)
    blossom(-7.95-i*1.9,-24,2.51,4.45+cos(i),i+16)
for i in range(4):
    blossom(-5.86+i*2.3,18,3.5,2.38,i+81)
x,d,z=curve(111)
spar((x,d,z),(x+1,19,2.82),2.43,.42,'Enamel')
