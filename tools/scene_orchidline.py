"""Orchid Line • express trains above a nocturnal advertising district."""
from bay_gardens import *

metropolis(623,13,5.8)
distant(530,'pink')
surface('Amethyst','6149a1',.2,.11)
surface('Haze','b9aeee',.2,.19)
surface('Neon','ff228b',.23,.12,glow=1.45)
surface('Berry','c30054',.19,.13)
group('40  •  Light wells')
block(0,0,-23,225,206,.18,'Indigo')
rng=Random(394)
for j,d in enumerate([28,13,-2,-14]):
    for i in range(-5,6):
        x=i*7.34+j*.85
        if (abs(x)<(4+j*2.5) and j>0) or (j==3 and 0<x<18):continue
        h=rng.uniform(-4,16)
        if j==0:h+=6
        highrise(x,d,h,6.1,7.14,'Haze' if not j else 'Indigo','Amethyst' if not j else 'Obsidian',
                 .43,(-1)**i*.17,fins=4,lit=rng.choice(['Laser','Violet','Cool']))
        if j>1:
            block(x,d-4.21,h-5,4.86,.09,9.71,'Berry' if i%2 else 'Glass')
            for u in range(3):
                block(x-1.91+u*.27,d-4.29,h-4,.13,.047,7.73,'Laser' if i%2 else 'Cool')
            mast(x,d,h+1.8,3.24,'Ice')
for s in (-1,1):
    for j in range(7):
        h=-13+sin(j*4.23)*2
        x=s*(4+cos(j*2))
        d=20-6*j
        highrise(x,d,h,5,5,'Lilac','Ink',.46,0,lit='Laser')
        vent(x,d,h+1.45)
    block(s*1.22,0,-22.62,.19,92,.23,'Laser')

def lightbox(x,d,z,w,h,m,ink):
    block(x,d,z,w+.18,.27,h+.18,'Ink')
    block(x,d-.16,z,w,.14,h,m)
    for i in range(11):
        block(x+w*(.074*i-.36),d-.24,z+h*.39,.031,.024,h*.092,ink)
    for i in range(4):
        length=w*(.5 if i==0 else .22)
        block(x-w*.39+length/2,d-.24,z-h*(.33+i*.026),length,.018,h*.012,ink)
    for i in range(3):
        spar((x-w*.48+i*w*.22,d-.27,z-h*.11),(x-w*.04+i*w*.22,d-.27,z+h*.09),.084,.048,ink)

# A few very tall glazed cores instead of a continuous checkerboard.
for x,d,z,w in [(6.4,10,34,6.6),(-9.3,4,32,7.2),(-2.54,54,54,6.8),(16,4,46,8.79)]:
    highrise(x,d,z,w,6.74,'Indigo','Ink',.44,-.14,lit='Violet',fins=9)
    for i in (-1,1):
        block(x+i*w*.44,d-4.01,z*.5-8,.32,.49,z+16,'Lilac')
        block(x+i*w*.44,d-4.27,z*.5-8,.062,.047,z+16,'Laser' if x<0 else 'Cool')
    mast(x,d,z+2,4.93,'Ice')
lightbox(6.5,5.72,11.18,5.54,12.28,'Neon','Screen')
lightbox(-9.3,-.2,18.6,6.6,8,'Screen','Fuchsia')
lightbox(1.14,23.65,8.35,3.84,7.1,'Violet','Ice')
for x,d,h in [(0,9,13.7),(0,20,1.36)]:
    block(x,d,h,17,2,.83,'Indigo')
    for a in (-1,1):
        block(x,d,h+a*.51,16.9,2.35,.19,'Enamel')
        block(x,d-1.21,h+a*.51,16.9,.061,.087,'Laser')

group('20  •  Sky train')
def track(j,offset=0,lift=0):
    t=j/95
    a=t*4.86-1.47
    return (-24+52*t,1.31-14.75*cos(a)+offset,1.78+lift+2.31*t)
for i in range(95):
    for k,z,w,h,m in [(0,0,2.42,.42,'Ink'),(0,.28,2.76,.19,'Enamel'),(-1.31,.56,.15,.24,'Laser'),
                      (1.31,.56,.15,.24,'Cool'),(-.64,.42,.12,.11,'Indigo'),(.64,.42,.12,.11,'Indigo')]:
        spar(track(i,k,z),track(i+1,k,z),w,h,m)
    if i%10==0:
        x,d,z=track(i)
        tube((x,d,-23),(x,d,z),.42,'Rail',12)
        tube((x,d,z-1),(x,d,z),.41,'Ice',12,.92)
for i in range(34,56):
    for h,w,l,m in [(.71,1.51,.32,'Ice'),(1.11,1.53,.56,'Ink'),(1.54,1.58,.28,'Enamel')]:
        spar(track(i,0,h),track(i+1,0,h),w,l,m)
    if i%7==0:continue
    spar(track(i,-.8,1.15),track(i+1,-.8,1.15),.075,.21,'Cool')
    spar(track(i,0,1.68),track(i+1,0,1.68),.32,.069,'Rose')

group('10  •  Blossom terrace')
deck(-3,-34,3,24,18,'Ice','Enamel',0)
# A lower service roof fills the slot below the blossom terrace at full tilt.
deck(0,-20.75,.55,15.7,9.5,'Indigo','Ink',0)
for j in range(12):
    block(-6.6+j*1.2,-20.73,.57,1.18,9.38,.025,'Indigo')
block(0,-16.16,.69,15.68,.26,.32,'Ink')
block(0,-16.16,.87,15.71,.076,.046,'Violet')
for j in range(4):
    block(-1.6,-27.3-j,3.04,11,.93,.018,'Amethyst',a=-.17)
    block(-1.6,-27.35-j,3.06,10.94,.041,.02,'Laser',a=-.17)
for j in range(4):
    block(-7.12,-26.8+1.66*j,6.7,2.82,1.57,7.4,'Fuchsia',.08)
    block(-5.68,-26.8+1.66*j,8.7,.087,1.38,2.7,'Neon')
block(-7.21,-24,10.56,6.43,11,.48,'Enamel')
for i in range(6):
    block(-6.01,-19.87-i*1.33,10.31,3.51,.093,.07,'Screen')
for j in range(5):
    x=1.71+j*1.36
    blossom(x,-25.84,3,3.42+.82*cos(j),j+17)
block(.2,-25.56,3.18,1.62,.69,.36,'Fuchsia',.05)
rail(-6,-25.14,3,14,'Ice',h=.77)
for x in (-4.28,-3.76,6.7):
    ribbon(x,-25.32,3.1,2.34,'Fuchsia',1.31)

# The open station box conceals the line as it enters the office block.
for j in range(5):
    x=7.38+.85*j
    d=track((x+24)/52*95)[1]
    block(x,d,2.92,1.35,4.34,.34,'Indigo',a=.78)
    block(x,d,5.46,1.35,4.14,.31,'Ice',a=.78)
    block(x+1.21,d-1.28,4.16,.094,.094,2.58,'Cool')
    block(x,d,5.63,1.22,3.54,.098,'Neon',a=.78)
    if j%2==0:block(x,d,-8.63,.57,1.12,22.86,'Indigo')
for i in range(7):
    block(-5.56,-24.36+i*.42,10.84,2.62,.14,.33,'Lilac')
for j in range(3):
    block(-6.28,-27.63,7.74+j*.59,1.32,.068,.15,'Screen')
for i in range(8):
    block(-3.3+i*.68,-25.65,3.06,.14,.89,.12,'Neon',a=-.42)
