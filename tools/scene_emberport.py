"""Ember Port • a heavily shielded freight exchange above a smoking gorge."""
from tau_field import *
from arcade import deck, crane
from hillside import grid_mesh

station(752,14,4.5)
weather=Random(212)
ridgebelt('ad766a','743738')
group('20  •  Incinerator trench')
grid_mesh('Plain',112,175,lambda i,j: xyz(i*.64-36,j*.88-112,-5+.72*sin(.7*i)+.42*sin(i*j*.27)),'Mars')
for s in (-1,1):
    for i in range(32):
        d=19-i*3.26
        x=s*(10.1+2*sin(i*1.81))
        cairn(x,d,-8,weather.uniform(2.33,5.32),weather.uniform(6,12),'Carbon','Mars')
        cairn(s*19,d,-8,7.5,weather.uniform(10,16),'Marl','Mars')
        if i%3==0 and i<9:
            lab(s*12,d,4.21,7.9,6,2.64,'Indigo','Ray')
    for k in range(4):
        x=s*(3.67+k*.68)
        tube((x,-88,-1.22),(x,10,-1.22),.27,'Obsidian' if k%2 else 'Ochre',14)
        for i in range(18):
            tube((x,-5*i,-1.22),(x,-5*i-.18,-1.22),.33,'Rail',14)
    for k in range(3):
        x=s*(6+k*2)
        d=13+2*k
        h=8.6+4*sin(k+1.75*s)
        tube((x,d,-4),(x,d,h),.94,'Indigo',20,.65)
        for i in range(3):
            tube((x,d,h-i*.76),(x,d,h+.24-i*.76),.68+i*.03,'Ray' if i==0 else 'Ochre',20)
        tube((x,d,h+.24),(x,d,h+.31),.55,'Obsidian',20)
group('10  •  Cargo lock')
deck(0,3,.5,12.6,11.5,'Obsidian','Rail',0)
lab(0,4,.5,12,6.65,4.34,'Carbon','Flare')
lab(-2.5,4,4.95,6.59,5.12,3.6,'Indigo','Ray')
lab(3.23,4,4.95,4.51,4.6,3.18,'Ochre','Flare')
halo(.1,.1,4.69,3.51,'Obsidian','Ray')
tube((.1,-.17,4.69),(.1,-.36,4.69),2.96,'Indigo',32)
for i in range(12):
    a=tau*i/12
    spar((.1+1.14*cos(a),-.42,4.69+1.14*sin(a)),
         (.1+2.9*cos(a+.32),-.43,4.69+2.9*sin(a+.32)),.44,.16,'Rail')
tube((.1,-.4,4.69),(.1,-.68,4.69),1.07,'Carbon',12)
tube((.1,-.69,4.69),(.1,-.71,4.69),.55,'Flare',12)
for s in (-1,1):
    ribbon(s*4.6,-2,.5,3.93,'Ochre')
    mast(s*5,2,5.36,6.92,'Obsidian','Ray')
    for j in range(8):
        d=-5-j*6
        if (j+s)%3==0:
            lab(s*7.53,d,.34,4.16,4.87,2.94,'Resin' if j%3==0 else 'Indigo','Ray',False)
        else:
            for q in (-1,0,1):
                tube((s*6.68,d+q*1.66,.32),(s*6.68,d+q*1.66,2.63),.78,'Indigo',16)
                tube((s*6.68,d+q*1.66,2.63),(s*6.68,d+q*1.66,2.84),.77,'Ochre' if j%2 else 'Rail',16,.42)
        if j in (1,5):
            mast(s*5.26,d+1,.36,6.96,'Rail','Ray')
            lamp('Beacons',xyz(s*4.9,d+1,4.9),70,.25,'ff2103')
        block(s*8,d,-1.88,6,5.97,4.15,'Carbon')
crane(-9.2,-13,3.17,6,8,'Ochre')
crane(11.4,-30,3.17,7,8,'Rail',-1)
for j in range(9):
    d=-5-j*6
    block(0,d,.22,4.64,5.94,.39,'Carbon')
    for s in (-1,1):
        block(1.81*s,d,.43,.16,5.8,.035,'Ray')
        rail(s*2.27,d-2.85,.41,5.72,'Ochre',True)
    for i in range(10):
        block(0,d+2.64-i*.58,.435,3.2,.023,.05,'Rail')
    if j%2:
        block(0,d,1.05,1.92,3.49,1.25,'Ochre',.05)
        for i in range(5):
            block(0,d+1.56-i*.78,1.08,2,.055,1.33,'Carbon')
    lamp('Caution',xyz(1.33,d,.9),24,.54,'ff3720')
