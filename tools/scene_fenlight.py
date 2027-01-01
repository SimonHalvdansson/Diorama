"""Fenlight • an estuary field station seen through umbrella trees."""
from tau_field import *
from arcade import deck
from hillside import Batch, color
from math import sqrt

station(996,13,3.21)
weather=Random(341)
water(-.73,near=-102,far=34,setback=-36)
for stop,shade in zip(material('Fjord').node_tree.nodes['Color Ramp'].color_ramp.elements,('0b373d','89aa47')):
    stop.color=color(shade)
ridgebelt('8dac9b','647e71')
group('20  •  Drowned forest')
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
        for i in range(32):
            b=i*2.39996
            q=sqrt(i/32)*h*.14
            t=xyz(p[0]+q*cos(b),p[1]+q*sin(b),p[2]+weather.uniform(-.11,.16))
            v=xyz(.054*h,0,0)
            w=xyz(0,.066*h,0)
            for j in range(4):
                canopy.face([t+xyz(0,0,.024*h),t+[v,w,-v,-w][j],t+[w,-v,-w,v][j]],weather.randrange(5))


for j in range(56):
    d=weather.uniform(-43,37)
    x=weather.choice([1,-1])*weather.uniform(10.6,29)
    umbrella(x,d,-.79,weather.uniform(5,13),'Carbon')
for i in range(23):
    umbrella((i-11)*2.4,weather.uniform(21,34),-1,weather.uniform(5.5,11.3),'Rail')
for x,d,h in [(-6,-17,7.69),(8,-21,9.2),(-6,7,8.5),(6,9,5.5),(3,-39,6),(-4,-51,6.5)]:
    umbrella(x,d,-.85,h,'Carbon')
canopy.flush('Marsh crowns')['breeze']=.32
group('10  •  Biology platform')
deck(.7,2,.33,10.2,9.1,'Indigo','Rail',0)
lab(-1,2,.33,5.9,6.35,2.8,'Ultramarine','Signal')
lab(1,3,3.19,5.14,4.51,1.75,'Citron','Cool')
lab(3.57,-.15,.33,2.92,3.91,1.83,'Ice','Signal',False)
for i in range(3):
    x=-2+i*2.3
    ribbon(x,-2,.33,1.6,'Signal')
for i in range(10):
    x=1.53*sin(i*1.35)
    d=-5.36-i*5.86
    block(x,d,-.03,2.5,5.78,.26,'Rail')
    for side in (-1,1):
        tube((x+side,d,-1),(x+side,d,.42),.09,'Citron')
        rail(x+side,d-2.87,.1,5.72,'Carbon',True)
    block(x,d-2.84,.08,5.56,.51,.13,'Citron')
    if i%2==0:
        for j in range(12):
            dx=weather.choice([-1,1])*weather.uniform(2.5,9)
            y=d+weather.uniform(-3,3)
            tube((dx,y,-.79),(dx,y,-.62),weather.uniform(.35,1.2),'Reeds',12)
            for k in range(8):
                a=k*2.4
                tube((dx,y,-.64),(dx+.32*cos(a),y+.32*sin(a),weather.uniform(-.32,.53)),.073,'Reeds',5,.011)
block(0,-15,-5,146,190,.3,'Carbon')
