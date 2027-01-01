"""Relay Heights • the last red jump over a street canyon."""
from glass_city import *

metropolis(501,9,2.8)
distant(42)
group('40  •  Avenues')
block(0,5,-20,220,225,.6,'Glass')
for j in range(12):
    x=(j-6)*6.7
    highrise(x,22+4*cos(j),2.5+5*sin(j*4),5.3,6.21,'Ice','Clear',.47,-.32,fins=7)
for x,y,z,w,l,turn in [(-13.1,14,27,7.3,7,.32),(-5.5,31,12,5,6,.22),
                        (6.3,23,16.5,4.4,6,-.36),(10.3,18,22,4,6,-.36),
                        (22,12,34,10,11,-.34),(-23,5,9,6,7,.29)]:
    highrise(x,y,z,w,l,'Ice','Glass',.44,turn,fins=8)
    if z>12:
        for u in (.16,.48):
            block(x+u*w,y-1,z+1.71,w*.17,l*.45,3.45,'Chalk',a=turn)
for side in (-1,1):
    for i in range(5):
        x=side*(12+i*6)
        highrise(x,-5+i%2*2,5+4*sin(i+side),5,8,'Enamel','Clear',.58,.18*side,fins=6)
    highrise(side*9,-15,1.2+side*2,5,5,'Ice','Azul',.55,-.32,fins=3)
group('30  •  Roof across the street')
highrise(2.9,1,1.26,14,10,'Enamel','Glass',.58,0,fins=12,core=False)
block(2.9,1,1.40,14.2,10.16,.28,'Enamel')
# Ribbons hanging down the high side and an open fire stair.
for x,m in [(7,'Azul'),(8.1,'Azul'),(-3.47,'Saffron')]:
    block(x,-4.18,-4,.84,.18,11.6,m)
for i in range(4):
    z=.72-i*2.05
    block(2.5,-4.48,z,3.4,.97,.084,'Ice')
    rail(.84,-4.92,z+.05,3.31,'Rail',h=.35)
    for j in range(17):
        block(1.3+j*.15,-4.6,z-j*.12,.18,.57,.056,'Chalk')
block(4.7,1.2,3.55,5.51,5.1,4,'Enamel')
block(4.7,-1.394,3.96,5.52,.14,1.86,'Azul')
block(4.7,-1.478,3.9,4.9,.052,.51,'Ink')
for i in range(4):vent(2+i*1.21,-2.7,1.54,.63)
mast(4.19,1.7,5.54,6.42)
for k in range(6):tube((2.46+k*.2,-1.7,1.54),(2.46+k*.2,-1.7,5.61),.054,'Chalk')
crane(-3.4,4,1.54,16,10,'Sunshade')
crane(15,10,3,12,9,'Sunshade',-1)
for x in (-2.45,1.45):ribbon(x,-3.84,1.54,1.69,'Scarlet',1.04)
for k in range(3):
    highrise(-6.5+k*3,9,-1+cos(k),2.9,6,'Ice','Mirror',.54,.17,core=False)
# The jump is interrupted. A sliver of the avenue is visible beneath it.
group('20  •  Launch ramp')
deck(-.84,-24,.13,11.68,14,'Enamel','Enamel',0)
for side in (-1,1):
    edge=side*1.04-.6
    spar((edge,-20,.22),(edge+1.8,-13.2,1.44),.105,.17,'Rail')
    rail(-6.54 if side<0 else 1.84,-17.1,.14,4 if side<0 else 2.54,'Scarlet',h=.63)
for j in range(25):
    t=j/25
    block(-.6+1.8*t,-20+6.8*t,.28+1.22*t,1.91,.29,.118,'Scarlet',a=-.26)
for side in (-1,1):
    for j in range(2):
        vent(side*(2.83+j*1.53),-18.54,.13,.81)
    deck(side*11,-26,.6,10,25,'Enamel','Ice')
for x in (-2.26,-1.98,1.84):
    pipe_run([(x,-30,.22),(x,-18,.22),(x,-17.8,.39),(x,-17.8,.88)],.083,'Rail')
for j in range(9):
    block(-.76,-30+j*1.02,.142,2.13,.97,.019,'Chalk')
    block(-.76,-30+j*1.02,.155,.13,.99,.014,'Saffron')
block(-4,-24,2.34,3.26,8,3.6,'Azul')
for h in (.68,1.13,2):
    pipe_run([(-2.31,-27,h),(-2.31,-21,h),(-2.56,-19.77,h),(-4.12,-19.77,h)],.108,'Enamel')
for x in (-3.1,2.37):
    mast(x,-18,.13,3.3)
    ribbon(x,-18,.14,2.1,'Scarlet',1.47)
# Nearby roof slab extends below the framing at full screen.
deck(.12,-35,-.12,25,8,'Chalk','Ice',0)

for j in range(5):
    block(-3.88,-28.06,2.41+j*.18,2.51,.16,.063,'Ice')
for x in (-2.31,2.16):
    for j in range(8):
        block(x,-29.6+j*1.21,.29,.30,.063,.21,'Ink')
for j in range(3):
    vent(3.32,-22.45-j*1.38,.13,1.37)
    vent(-1.96,-2.7+j*1.88,1.54,.78)
    block(-.49,-17.54-j*.46,.68-j*.08,.36,.12,.11,'Ice')
for s in (-1,1):
    for i in range(8):
        x=s*(7.11+i%2*1.6)
        vent(x,-17-i*1.6,.6,1.34)
        rail(s*6.13,-18.41-i*1.6,.6,1.58,'Rail',True,.56)
block(.08,-30,.35,8,.54,.44,'Chalk',.046)
for k in range(4):
    block(2.73,-30.62,.24+k*.27,2.2,1.23-k*.25,.24,'Ice')
for x in (-9,9):
    block(x,5.28,.75,1.38,2.31,15.15,'Enamel')
    block(x,5.28,9.04,.24,2.31,1.53,'Rail')
for k in range(3):
    for j in range(26):
        def span(t):
            return (-9+18*t,6-.72*k,8.5+k*.42-8.2*t*(1-t))
        tube(span(j/26),span((j+1)/26),.019,'Rail',6)
