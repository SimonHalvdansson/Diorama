"""Fenlight • a tidal processing station in an overgrown marsh."""
from colony import *
from math import sqrt

field(996,9,4.22)
weather=Random(341)
water(-.73,near=-31,far=32,setback=0)
for stop,shade in zip(material('Fjord').node_tree.nodes['Color Ramp'].color_ramp.elements,('072d39','35482f')):
    stop.color=color(shade)
for j in range(26):
    x=-75+j*6.3
    cairn(x,66,-5,7.1,17+4*sin(j*1.6),'acc6c0',None,1.15)
    cairn(x,52,-5,6.4,13+4.12*sin(j*2.3),'72948d',None,-.81)
for i in range(4):
    cable((-33,34,13+i*.37),(22,28,16.2+.41*i),3.91+i*.45,.05)

group('40  •  Canopy')
canopy=Batch(['27393a','4d683c','7fa546','99ab5b','36453d'])


def umbrella(x,d,z,h,far):
    tilt=weather.uniform(-.64,.64)
    top=(x+tilt,d,z+h*.82)
    tube((x,d,z),top,h*.022,far,7,.047)
    for k in range(6):
        a=k*2.4
        r=h*(.22+.1*cos(k*1.7))
        p=(top[0]+r*cos(a),d+r*sin(a),z+h*(.95+.048*sin(k*.96)))
        tube((x+tilt*.75,d,z+h*.64),p,h*.011,far,6,.025)
        for i in range(14):
            b=i*2.39996
            q=sqrt(i/14)*h*.14
            t=xyz(p[0]+q*cos(b),p[1]+q*sin(b),p[2]+weather.uniform(-.11,.16))
            v=xyz(.086*h,0,0)
            w=xyz(0,.106*h,0)
            for j in range(4):
                canopy.face([t+xyz(0,0,.024*h),t+[v,w,-v,-w][j],t+[w,-v,-w,v][j]],weather.randrange(5))



for j in range(52):
    d=weather.uniform(-28,46)
    x=weather.choice([1,-1])*weather.uniform(14.12,46)
    umbrella(x,d,-1,weather.uniform(7.7,18),'Carbon')
for i in range(28):
    umbrella((i-14)*3.3,weather.uniform(24,41),-1,weather.uniform(8,17),'Rail')
for x,d,h in [(-10.6,-13,15.5),(12.34,-12,11),(4,14,17),(9,19,19.4),(-12,11,14.34),(-7,-23,15)]:
    umbrella(x,d,-1.05,h,'Carbon')
canopy.flush('Marsh crowns')['breeze']=.32
block(0,0,-3,211,183,.12,'Rubber')

group('30  •  Intake works')
for i in range(5):
    x=-22+i*9.28
    deck(x,22,.68,8.56,11,'Carbon','Rail',0)
    module(x,21,.68,8.3,7,3.72,'Marina' if i%2 else 'Shell',31+i)
transmitter(-9,21,3.97,14,'Marina')
transmitter(22,28,1.8,16.52,'Shell')
for i in range(4):
    cable((-9,21,16.21+i*.29),(22,28,15.78+i*.32),4+i*.34,.03)
for j in range(4):
    x=6.3+j*4.14
    deck(x,3,.32,4.24,10,'Rubber','Shell',0)
    # Tall pressure vessels with cap rings and side manifolds.
    h=7.66+1.65*cos(j*1.43)
    tube((x,1.5,.31),(x,1.5,h),1.87,'Marina',36)
    tube((x,1.5,h),(x,1.5,h+.56),1.87,'Marina',32,1.37)
    tube((x,1.5,h+.57),(x,1.5,h+.68),1.32,'Rubber',32)
    tube((x,1.5,.33),(x,1.5,1.02),1.94,'Shell',32)
    for k in (1.43,h-.49):
        tube((x,1.5,k),(x,1.5,k+.16),1.91,'Rubber',32)
    for u in (-1.31,1.31):
        tube((x+u,.03,.41),(x+u,.03,h),.125,'Rail',8)
    block(x,-.35,h*.61,2.84,.32,2.1,'Marina',.13)
    number(x,-.56,h*.61,1.34,60+j,'Rubber')
    mast(x,1.5,h+.69,2.56,'Rail','Cool')
    cable((x,1.5,h+.63),(x+4,10,6),1.76,.084)
group('20  •  Quay and loading bay')
# The west spill wall continues beyond the widest landscape pan.
deck(-23.34,1.7,.58,17.6,12.24,'Carbon','Rail',0)
for k in range(3):
    x=-18.1-5.34*k
    module(x,1,.58,5.1,8.38,3.17,'Shell' if k==1 else 'Marina',41+k)
    block(x,-4.36,.55,4.62,.24,.18,'Acid')
rail(-29,-4.16,.66,13.42,'Carbon')
deck(-7.73,2,.87,13,15,'Rubber','Shell',0)
module(-7.3,1,.88,10.7,9,5.14,'Marina',18)
module(-8.4,3,6.05,7,6.3,2.68,'Carbon','3')
for s in (-1,1):
    block(s*2.9,4,2.05,.6,3.82,6.13,'Carbon')
    block(s*2.9,4,.52,1.16,4,1.18,'Shell')
module(.36,4.1,4.71,11,3.82,2.53,'Marina','05')
for j in range(5):
    x=-3+j*1.42
    cable((x,2.1,4.87),(x+1.41,2.1,4.87),.24+j*.18,.059,'Carbon')
for j in range(3):
    block(-6.23,-3.59,2.23+j*.13,3.85,.16,.054,'Flash')
stairs(-9.5,-4.62,.96,6.58,4.98,1.27)
rail(-10.62,-5.37,.91,6.4,'Carbon',h=.61)
for j in range(5):
    x=-10+2*j
    ribbon(x,-5.4,.91,1.61,'Marina',1.27)
# Diagonal jetty entering from the lower right.
group('10  •  Flooded apron')
for j in range(5):
    x=4.8+j*1.7
    d=-3-j*4.67
    block(x,d,.39,3.3,5.13,.32,'Shell',a=.35)
    block(x,d,.57,2.86,4.92,.11,'Rubber',a=.35)
    tube((x,d,-1.32),(x,d,.42),.46,'Rail',10)
    for s in (-1,1):
        block(x+s*1.31,d,.66,.063,4.62,.072,'Acid',a=.35)
    for k in range(3):
        block(x+.1*k,d-.23*k,.661,.89,.11,.04,'Shell',a=.35)
for i in range(79):
    d=weather.uniform(-28,12)
    x=weather.uniform(-26,26)
    if abs(x+.18*d+4)<3:continue
    r=weather.uniform(.61,2.84)
    tube((x,d,-1.4),(x,d,-.61),r,'Lilypad',11,r*.88)
    for j in range(7):
        a=j*2.41
        u,v=x+.51*r*cos(a),d+.51*r*sin(a)
        tube((u,v,-.63),(u+.12*cos(a),v+.13*sin(a),weather.uniform(-.36,.14)),.072,'Reeds',5,.01)
for j in range(4):
    x=-6.1-.84*j
    block(x,-17,-.3,.79,1.5,1.6,'Rubber',.07)
    block(x,-17,.36,.76,1.41,.46,'Marina',.07)
    block(x,-17.71,.42,.62,.074,.072,'Signal')

for j in range(7):
    d=-10.4-j*1.59
    x=(d+3)*(-1.7/4.67)+3.41
    tube((x,d,-.14),(x,d,.72),.12,'Rail',8)
    tube((x,d,.72),(x,d,.86),.12,'Signal',8)
for x in (-3.55,-2.7):
    tube((x,-3.14,.89),(x,-3.14,6.64),.17,'Rubber')
    tube((x,-3.14,6.61),(x,-3.14,7.27),.23,'Acid')
