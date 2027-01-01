"""Ember Port • freight lift in the lee of an orbital launch complex."""
from colony import *

field(752,12,6.14)
rng=Random(212)
surface('Wet basalt','253145',.22,.43,('202334',(3,4,2),.004))
surface('Ash','535468',.58,.2,('303343',(1,1.2,1.6),.013))
surface('Ochre stripe','fcaf09',.37,.12)
group('60  •  Freight terminal')
block(0,5,-6,160,152,1,'Slag')
for i in range(24):
    x=(i-12)*7.1
    cairn(x,67,-8,9.6,rng.uniform(16,32),'637180',None,2.4)
    block(x,42,1.5,7,7,12+6*cos(i),'Ash')
    if i%2:
        mast(x,42,7,12,'Rubber','Ray')
for x,d,w,h in [(-33,36,10,33),(-12,31,13,34),(-3,56,9,41),(30,22,11,39)]:
    block(x,d,h*.5-4,w,10,h+8,'Shell',.37)
    block(x,d-5.01,h*.41,w*.51,.18,h*.86,'Rubber')
    for z in (.12,.18,.79,.9):
        block(x,d,h*z,w+.33,10.35,.63,'Ash')
    for j in range(3):
        block(x-1.61+j*1.4,d-5.16,h*.7,.39,.17,h*.28,'Rail')
        mast(x+j*1.32,d,h,4+j*2,'Ash')
    block(x,d,h,w+.31,10.31,1.26,'Rubber')
    block(x,d-5.17,h+.25,w-.35,.063,.087,'Ray')
    for i in range(2):
        cable((x,d,h-1.3-i*.24),(7,16,21),5.04+i,.036)
group('40  •  Cooled exhaust')
for i,(x,d,r,h) in enumerate([(7,16,7.3,24),(19,13,5.15,18),(-20,9,6.1,29)]):
    tube((x,d,-4),(x,d,h),r,'Ash',48)
    for j in range(7):
        z=h-j*1.47
        tube((x,d,z-1.39),(x,d,z),r+.23,'Shell' if j not in (2,3) else 'Rescue',48)
    for j in range(22):
        a=j*tau/22
        u,v=x+(r+.23)*cos(a),d+(r+.23)*sin(a)
        block(u,v,h*.55,.24,.26,h*.89,'Rubber')
        if j%2==1:
            tube((u,v,h),(u,v,h+1.26),.083,'Rubber')
            tube((u,v,h+1.26),(u,v,h+1.49),.086,'Ray')
    tube((x,d,h),(x,d,h+1.08),r+.71,'Rubber',48)
    tube((x,d,h+1.08),(x,d,h+1.32),r+.37,'Rail',48)
    block(x,d-r-.42,h-5,6.93,.42,5.37,'Rubber')
    number(x,d-r-.65,h-5.33,3.46,24+i,'Shell')
    hazard(x,d-r-.68,h-2.81,6.9,.4,'Ochre stripe',13)
group('30  •  Loader')
for x in (-10,11.2):
    block(x,1,3.77,2.31,4.14,18.61,'Wet basalt')
    spar((x,1,3),(x*.64,.5,13.93),1.21,3.57,'Ash')
    block(x,1,9.34,2.56,4.29,4.45,'Rescue')
    block(x,-1.24,9.44,1.32,.039,3.16,'Rubber')
block(0,1,13.67,33,4.31,2.18,'Rubber',.18)
block(0,1,12.39,33,4.43,.29,'Rescue')
for i in range(21):
    x=i*1.52-15.2
    block(x,-1.19,13.67,1.46,.15,1.73,'Ash')
    if i%2==0:
        block(x,-1.31,13.12,.97,.075,.11,'Flash')
for x in (-6,-1,5):
    hazard(x,-1.35,13.85,4.73,.86,'Ochre stripe',6)
rail(-16,-1.23,14.79,32,'Rail',h=.51)
for j in range(7):
    x=-9+j*2.54
    ribbon(x,-1.21,14.8,1.41,'Rescue',.91)
for x in (-4.82,-1.79):
    tube((x,0,8.64),(x,0,12.52),.069,'Rail',8)
block(-3.31,0,9.01,4.12,2.79,.55,'Rail')
module(-3.31,0,6.31,4.04,2.58,2.44,'Rescue',57)
group('20  •  Processing')
for s in (-1,1):
    deck(s*14,-3,1.42,12.51,59,'Carbon','Wet basalt',0)
    for j in range(5):
        d=-23+j*9.57
        x=s*(12.12+j%2)
        module(x,d,1.42,8.13,8.36,4.31,'Shell' if (j%2 and s<0) or (j%3 and s>0) else 'Rescue',13+j)
        if (j+int(s>0))%2:
            module(x,d,5.81,7.63,5.87,3.44,'Ash',27+j)
        rail(s*7.94,d-4.21,1.51,8.27,'Rail',True)
        if j%2==0:
            stairs(s*4,d,-1.19,s*4.31,2.81,1.01)
    for j in range(6):
        d=-11+j*5.6
        block(s*6.45,d,-.6,1.21,5.51,1.45,'Ash')
        block(s*5.81,d,-.4,.11,4.48,.24,'Ray')
    mast(s*8,-10,1.41,6.4,'Shell')
    for k in range(3):
        block(s*8,-10,6+k*.38,1.44,.48,.31,'Flash')
    lamp('Service pole',xyz(s*8,-10,7),520,1.4,'bbdeff',xyz(s*4,-9,-1))
# Rain-blackened apron and freight markings.
group('10  •  Handoff lane')
deck(0,-2,-1.24,19,69,'Rubber','Wet basalt',0)
for j in range(29):
    d=-32+j*2
    for s in (-1,1):
        x=s*3.17
        block(x,d,-1.21,.091,1.96,.041,'Shell')
        block(x+s*.39,d,-1.2,.56,.22,.04,'Ochre stripe',a=.42)
    if j%2:
        block(0,d,-1.19,.08,.97,.037,'Ochre stripe')
for i in range(5):
    x,d=[(-2.36,-11),(3.9,6),(-3.9,10),(4.2,-19),(-4.8,-4)][i]
    block(x,d,-.51,2.17,3.9,1.44,'Rescue' if i%2 else 'Ash',.081)
    for j in range(6):
        block(x,d-1.63+.61*j,.21,2.21,.11,.15,'Rubber')
    number(x,d-1.98,-.54,.81,40+i,'Shell')
    block(x,d-2,-1.02,2.13,.067,.11,'Ray')
module(0,26,-1.26,23,7.2,9.69,'Shell',91)
block(0,22.23,2.56,10,.55,6.62,'Rubber')
hazard(0,21.93,5.13,9.21,1.21,'Rescue')

for j in range(4):
    u=-7.1+.21*j
    cable((u,-10,6.31),(u*.91,0,12.31),1.51+.21*j,.071)
    tube((u,-10,6.31),(u,-10,1.1),.11,'Ash',8)
    block(u,-10,6.29,.21,.22,.34,'Rescue')
for j in range(3):
    cable((-10,-1,13.16),(11,-1,13.16),1.72+j*.26,.035)
for j in range(8):
    d=-25+j*1.1
    x=-5.91
    block(x,d,-.18,.71,1.06,2.32,'Ash')
    block(x,d,.51,.73,1.07,.34,'Rescue')
    if j%2: block(x+.16,d,.84,.17,.97,.082,'Flash')
hazard(-8.21,-17.64,4.91,2.51,.32,'Acid',6)
