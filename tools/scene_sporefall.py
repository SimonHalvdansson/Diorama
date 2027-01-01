"""Sporefall • a long-range repeater above a windswept colony."""
from colony import *

field(222,5,5)
weather=Random(224)
cliffs(487)
group('40  •  Windward shelf')


def ground(x,d):
    u=x-.21*d
    return (-1.1+min(.013*u*u,5)+.64*sin(x*.4+d*.64)+.33*sin(x*.74-d*.29)
            +.19*cos(x*3.1+d*.37)+.035*d)


grid_mesh('Heath',174,160,lambda i,j: xyz(i*.55-47,j*.58-36,ground(i*.55-47,j*.58-36)),'Moss')
for i in range(95):
    x=weather.choice([-1,1])*weather.uniform(9,40)
    d=weather.uniform(-29,32)
    cairn(x,d,ground(x,d)-3,weather.uniform(1.3,3.61),weather.uniform(2.1,8),'Slag',None,.65)
group('30  •  Auxiliary station')
for j in range(5):
    module(-20+j*8.2,24,-.36,7.7,8,5.61,'Shell' if j%2 else 'Cobalt',j+11)
for x,d in [(-23,31),(17,43)]:
    transmitter(x,d,-1,14 if x>0 else 24,'Shell')
for x in (-14,-12,9,12,13.34):
    mast(x,13,2.11,12,'Carbon','Ray')
transmitter(-2.24,8,2.54,22.17,'Relay')
for i in range(5):
    cable((-3.61,8,21.6+i*.21),(-23,31,20.1+i*.27),3.9+.36*i,.034)
    cable((-.87,8,21.8+i*.19),(17,43,12+i*.19),3.7+i*.29,.036)
group('20  •  Receiver platform')
deck(-1,7,.81,27,13,'Rubber','Carbon',0)
module(-1,8,.81,13,6.35,3.72,'Relay','07')
module(-7.3,2.6,.81,6.66,5.4,3.81,'Shell',23)
module(6.37,4,.81,7.81,6.22,5.24,'Relay','04')
module(7.46,3.92,6.09,5.47,5,2.9,'Rubber','8')
block(-1,1.42,5.29,13,2.7,.81,'Carbon')
hazard(.16,.044,5.37,3.11,.37)
rail(-7.5,.11,5.72,13,'Rubber')
for i in range(5):
    x=-4+i*1.5
    cable((x,1,5.09),(x+1.45,1,5.09),1.52+.41*sin(i),.068,'Acid' if i!=1 else 'Rubber')
    ribbon(x,.39,5.7,1.47,'Relay',1)
stairs(3.5,-.56,1,6,4.96,1.1)
for k in range(4):
    block(6+k*1.6,-.66,1.48,1.12,1.4,1.24,'Cobalt',.12)
    block(6+k*1.6,-1.38,1.47,.85,.068,.21,'Shell')
group('10  •  Marker road')
for i in range(28):
    d=-1.32*i
    x=d*.15
    block(x,d,-2.3,5.56,1.345,6.11,'Rubber',a=-.15)
    for s in (-1,1):
        block(x+s*2.61,d,.771,.062,1.53,.026,'Shell',a=-.15)
        if i%7==1:
            block(x+3*s,d,.18,.31,.46,1.96,'Relay',.055)
            block(x+3*s,d,1.04,.33,.48,.067,'Acid')
    if i%3:
        block(x,d,.784,.076,.85,.026,'Acid',a=-.15)
    if i%9==1:
        for j in range(4):block(x+1.08,d+j*.22,.781,.82,.12,.023,'Shell',a=-.15)
plants=Batch(['ba392a','c99025','9d2725','f64122','bb6b29','a39142'])
for j in range(1590):
    d=weather.uniform(-31,13)
    x=weather.uniform(-18,18)
    if abs(x-.15*d)<2.83:continue
    z=ground(x,d)
    size=weather.uniform(.16,.4)
    for k in range(5):
        a=k*2.41
        p=xyz(x+.39*size*cos(a),d+.37*size*sin(a),z+size*(1.17-k*.06))
        v=xyz(.093*sin(a),-.093*cos(a),.06)
        plants.face([xyz(x,d,z-.11),p+v,p+xyz(.13*cos(a),.13*sin(a),.16),p-v],weather.randrange(6))
for j in range(8):
    d=-8-j*1.26
    x=d*.15+3.16
    tube((x,d-1,.37),(x+.23,d+.26,.37),.14,'Cobalt',10)
for x,d in [(6.4,-9),(5.73,-9.83),(6.38,-10.51),(-6.63,-4)]:
    for z in (.12,.55):
        block(x,d,z,1.16,.93,.54,'Rubber',.082)
        block(x,d,z+.23,1.18,.78,.093,'Cobalt')
        number(x,d-.482,z,.19,14,'Acid')
for i in range(3):
    block(3.51,-6.42+i*.42,1.16,.66,.33,1.87,'Relay')
    block(3.51,-6.42+i*.42,1.9,.71,.38,.17,'Shell')
hazard(3.51,-6.6,1.51,.56,.13)
plants.flush('Copper heath')['breeze']=.34
