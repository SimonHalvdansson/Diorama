"""Cold Vault • refrigerated archive below the cold-room light well."""
from colony import *
from hillside import moments, key

field(391,-5.2,8.74)
rng=Random(55)
water(-.93,near=-29,far=25,setback=-9)
for stop,shade in zip(material('Fjord').node_tree.nodes['Color Ramp'].color_ramp.elements,('031748','165383')):
    stop.color=color(shade)
surface('Cold glass','234dc1',.14,.24,('021460',(1,2,.16),.002))
surface('Ice core','6592ff',.23,.06,glow=1.74)
surface('Alabaster','e5f9fc',.42,.19,('b6d0e4',(1.1,2.1,.11),.006))
# Cool light from the ceiling follows outside conditions. Only safety strips
# and a small amount of blue spill stay on during the night shift.
def panel(x,d,z,target,strength,size):
    light=lamp('Ceiling bounce',xyz(x,d,z),strength,size,'ccedff',xyz(*target))
    for f,m in moments:
        power={'day':1,'night':.068,'dawn':.52,'evening':.77,'dusk':.23}[m]
        key(light.data,'energy',power*strength,f)


group('50  •  Well')
block(0,0,-4,170,144,.3,'Rubber')
block(0,26,17,63,6,60,'Indigo')
for j in range(12):
    x=-26.4+j*4.8
    # Close the panel joints in the mobile mesh. The actual joints are
    # narrow raised strips so that the sky never leaks through them.
    block(x,22.31,17,4.8,1.42,52,'Alabaster')
    block(x-2.4,21.57,17,.048,.043,52,'Rail')
    for k in range(7):
        block(x,21.55,k*5.2-2,4.79,.087,.038,'Rail')
        block(x-1.96,21.54,k*5.2-1.73,.063,.11,.22,'Carbon')
for sign in (-1,1):
    u=sign*12.72
    block(u,0,15,3.23,57,45,'Rubber')
    for j in range(13):
        d=20.5-j*3.94
        block(u-sign*1.72,d,14,.63,3.91,43,'Shell')
        for k in range(5):
            z=7.14*k+1
            block(u-sign*2.06,d,z,.043,3.85,.055,'Rail')
            block(u-sign*2.13,d-1.71,z+.51,.054,.086,.8,'Rubber')
        if j%4==1:
            block(u-sign*2.17,d,14,.44,2.63,39,'Rail')
            block(u-sign*2.46,d,14,.22,1.11,41,'Indigo')
            block(u-sign*2.61,d,15,.039,.12,29,'Cool')
    block(sign*9.33,-1,23,3.43,54,1.17,'Rubber')
    block(sign*8.16,-1,22.33,.42,54,.22,'Flash')
    for j in range(9):
        d=-25+j*5.7
        block(sign*8.29,d,25,5.23,.37,1.22,'Shell')
        for i in range(4):
            tube((sign*(7.4+i*.3),d,22.47),(sign*(7.4+i*.3),d,28),.099,'Rail',8)
block(0,2,33,48,86,5,'Frost')
for i in range(14):
    block(0,19-i*3.2,29.92,17,1.52,1.1,'Alabaster')
    block(0,19-i*3.2,29.34,16,.46,.101,'Flash')
panel(0,2,27,(0,5,4),12600,10)
panel(0,-18,20,(-1,10,11),11800,13)
panel(5,18,18,(-6,6,5),8300,11)
group('40  •  Sector doors')
block(3.22,20.85,13.53,13,1.82,8.22,'Rubber')
number(5.11,19.89,13.78,4.71,'04','Shell')
for j in range(5):
    block(-1.3,19.88,16.7-j*.42,2.53 if j<2 else 1.4,.041,.18,'Shell')
hazard(3.27,19.89,10.33,12.61,.73,'Frost',23)
block(2.47,20.2,3.66,11.15,3.1,8.91,'Indigo',.31)
for i in (-1,1):
    x=2.47+i*2.52
    block(x,18.62,3.74,4.92,.57,7.57,'Citron',.14)
    block(x,18.23,3.81,4.97,.28,2.83,'Carbon',.035)
    block(x,18,6.01,1.92,.11,.092,'Flash')
    number(x,18,3.74,1.17,'04','Acid')
panel(3,12,10,(3,20,4),3250,4)
group('30  •  Cryostats')


def cryostat(x,d,h,r,serial):
    tube((x,d,h+4.33*r),(x,d,30),r*.23,'Rail',16)
    for i in (-1,1):
        tube((x+i*.52*r,d,h+4.8*r),(x+i*.52*r,d,29.15),r*.046,'Rubber',6)
    tube((x,d,h+.52*r),(x,d,h+4.65*r),r,'Cold glass',28)
    tube((x,d,h+.05*r),(x,d,h+.52*r),r*.72,'Cold glass',28,r)
    for z,rad,thick,m in [(.12,.78,.27,'Carbon'),(.43,1.02,.12,'Ice core'),(3.81,1.04,.067,'Cobalt'),
                           (4.46,1.13,.63,'Shell'),(4.91,1.16,.44,'Rubber'),(5.18,.91,.24,'Rail')]:
        tube((x,d,h+(z-thick/2)*r),(x,d,h+(z+thick/2)*r),r*rad,m,28)
    for j in range(9):
        a=j*tau/9
        u,v=x+r*cos(a),d+r*sin(a)
        tube((u,v,h+.54*r),(u,v,h+4.4*r),.034*r,'Ice core' if j%3==0 else 'Cobalt',7)
    block(x,d-r*1.12,h+4.43*r,r*1.21,r*.12,r*.57,'Shell')
    number(x,d-r*1.21,h+4.43*r,.41*r,serial,'Rubber')


for j in range(6):
    for i in range(3):
        cryostat(-8.2+i*3.16,15-4.1*j,8.71+j*.69+2.89*cos(.88*i+j),1.22,34+i+j*3)
    cryostat(7.61,17-j*4.71,10.8+3.16*cos(j),1.36,61+j)
cryostat(-3.66,-10.6,4.21,1.62,85)
cryostat(3.11,-4.3,11.6,1.51,91)
lamp('Blue spill',xyz(-4,-13,9),404,3,'397dff')
group('10  •  Inspection walk')
for x,d,w,l in [(4.72,-16.5,3.61,27),(1.32,-4,9.55,2.67),(-2.62,4,3.18,16),(1.7,14,12.42,5.11)]:
    block(x,d,.64,w,l,.76,'Rubber',.073)
    block(x,d,1.07,w,l,.11,'Shell')
    block(x,d,1.14,w*.85,l*.92,.052,'Indigo')
    if l>w:
        for sign in (-1,1):
            rail(x+sign*(w*.5-.1),d-l*.46,1.18,l*.92,'Rail',True,.79)
            block(x+sign*w*.47,d,1.77,.053,l*.917,.059,'Cool')
            for i in range(4):
                tube((x+sign*w*.4,d-l*.36+i*l*.24,-1.14),(x+sign*w*.4,d-l*.36+i*l*.24,.51),.14,'Rail',8)
    else:
        rail(x-w*.46,d-l*.46,1.18,w*.65,'Rail',False,.77)
        block(x,d-l*.5,1.1,w*.93,.038,.057,'Cool')
for k in range(8):
    block(4.76,-22+2.04*k,1.178,.82,.086,.041,'Acid')
for s in (-1,1):
    for i in range(4):
        x=s*9.12
        d=15-8.36*i
        module(x,d,-.31,3.72,5.16,4.14,'Shell',i+21)
        lamp('Flood level',xyz(x-s*2.1,d,.72),102,.78,'389cff')

# Stiffeners, position beacons and ballast on the east crossing.
for j in range(4):
    x=-9.5+j*2.24
    block(x,2.2,18.89,1.82,1,2.31,'Indigo')
    block(x,1.67,18.74,1.66,.063,.21,'Flash')
for d in (-16,-9,-6):
    u=3.1
    block(u,d,1.73,.39,.33,1.32,'Carbon',.06)
    block(u,d,2.36,.32,.28,.23,'Acid')
    block(u,d-.172,1.92,.22,.054,.08,'Cool')
for i in range(7):
    x=-10.48
    d=-17.34+i*3.47
    block(x,d,6.62,.62,3.38,.52,'Rail')
    block(x+.35,d,6.72,.14,3.26,.17,'Acid')
    if i%2:
        tube((x,d,6.5),(x,d,4.19),.12,'Carbon')
for j in range(3):
    cable((-9.01,-10.3,20.8+j*.35),(-4.41,-10.6,13.84),1.9+j*.16,.053,'Rail')
    cable((9,1,21.8+j*.35),(3.11,-4.3,20.08),2.3+j*.34,.043,'Rubber')
block(4.66,-6.84,1.17,2.87,1.56,.041,'Acid')
for j in range(7):
    block(3.51+j*.38,-6.84,1.22,.18,1.29,.08,'Carbon',a=.27)
