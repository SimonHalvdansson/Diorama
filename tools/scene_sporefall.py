"""Sporefall • an orange listening post in a red fungal valley."""
from tau_field import *
from hillside import grid_mesh, Batch
from arcade import deck

station(222,13,3.4)
weather=Random(224)
ridgebelt('Mist','Marl','Lichen red')
group('20  •  Bloom')

def ground(x,d):
    a=abs(x+.6*sin(d*.35))
    return -.9 + .007*a*a + .38*cos(x*1.24+d*.65) + .45*sin(d*.49+.3*x) + .17*sin(x*3+d*.68)

grid_mesh('Plain',190,340,lambda i,j: xyz(i*.42-40,j*.49-108,ground(i*.42-40,j*.49-108)),'Lichen red')
for i in range(98):
    x=weather.choice([-1,1])*weather.uniform(8,38)
    d=weather.uniform(-39,34)
    cairn(x,d,ground(x,d)-2,weather.uniform(1.3,4.1),weather.uniform(3,11),'Marl','Lichen red',-.72)
for x,d,h in [(-6,9,9),(-9,-6,12),(7,3,8),(12,-10,9),(-5,-19,4),(7,-25,6)]:
    for j in range(5):
        cairn(x+weather.uniform(-1,1),d+weather.uniform(-2,2),-3,weather.uniform(.93,2.4),
              h*weather.uniform(.76,1.16),'Marl','Lichen red',.5)
fans=Batch(['ff517b','9c144f','c93142','5b1c47','ffac72'])
for i in range(1550):
    x,d=weather.uniform(-18,18),weather.uniform(-56,19)
    z=ground(x,d)-.085
    size=weather.uniform(.24,.78)
    for k in range(9):
        a=k*2.41
        r=size*(.13+k*.068)
        p=xyz(x+r*cos(a),d+r*sin(a),z+size*(1.17-k*.06))
        v=xyz(.095*sin(a),-.095*cos(a),.06)
        fans.face([xyz(x,d,z),p+v,p+xyz(.12*cos(a),.12*sin(a),.14),p-v],weather.randrange(5))
fans.flush('Vermilion rosettes')['breeze']=.25
group('10  •  Listening post')
deck(0,1,.63,10,7,'Carbon','Rail',0)
lab(-1.39,.92,.63,6.67,5.4,3.1,'Ochre','Cool')
lab(3.04,1,.63,2.22,4.35,1.78,'Carbon','Ray')
tube((-1,1,3.8),(-1,1,6.1),.41,'Carbon')
for i in range(5):
    radius=.63+.46*i
    tube((-1,1,5.69+i*.35),(-1,1,6.06+i*.35),radius,'Ice' if i%2==0 else 'Rail',32,radius+.54)
mast(-1,1,7.47,2.1,'Rail','Cool')
for s in (-1,1):
    ribbon(4.48*s,-2,.63,3.34,'Signal')
    for i in range(8):
        d=-4-i*4
        if s>0: block(.17,d,.37,2.6,3.88,.28,'Carbon',.035)
        block(1.17*s+.17,d,.53,.092,3.55,.07,'Signal')
        block(1.08*s+.17,d,-.52,.17,.16,1.91,'Indigo')
        if i%2==0:
            tube((1.14*s+.17,d,.5),(1.14*s+.17,d,1.3),.05,'Cool')
