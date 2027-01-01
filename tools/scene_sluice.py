"""Floodgate Nine • stacked spillways from the lower inspection path."""
from glass_city import *

metropolis(773,2,5.1)
distant(388)
group('40  •  Upper basin')
for x,d,h,w in [(-18,38,36,11),(5,59,34,8),(13,58,42,9),(29,45,28,7),
                (-29,18,26,9),(39,36,33,9),(18,13,26,6)]:
    highrise(x,d,h,w,w*.74,'Enamel','Clear',step=.61,turn=.23,fins=4)
water(-.9,near=-29,far=46,setback=-17)
for stop,shade in zip(material('Fjord').node_tree.nodes['Color Ramp'].color_ramp.elements,('065689','40bbc9')):
    stop.color=color(shade)

group('30  •  Vaulted outlet')
# Segmental concrete lining and the actual recess behind the opening.
block(0,45,4,122,3,28,'Ink')
for side in (-1,1):
    block(3+side*24,31,5.8,29,9.75,21,'Cement')
block(3,31,14,19,9.75,4.6,'Cement')
for k in range(36):
    a,b=k*pi/36,(k+1)*pi/36
    def arch(t,r,d=26):
        return (3+r*cos(t),d,.1+r*sin(t))
    def edge(t):
        return arch(t,min(9.5/max(.01,abs(cos(t))),12.3/max(.01,sin(t))),26.12)
    mesh('Cast concrete',[xyz(*p) for p in (arch(a,8,26.12),edge(a),edge(b),arch(b,8,26.12))],
         [(0,1,2,3)],'Cement')
    spar(arch(a,8.7),arch(b,8.7),1.7,1,'Enamel' if k%3 else 'Chalk')
    spar(arch(a,7.72,25.76),arch(b,7.72,25.76),.28,.42,'Sunshade')
    for d in (27,31,35,39,43):
        spar(arch(a,8.26,d),arch(b,8.26,d),.88,4.06,'Ink')
        if k%4:
            spar(arch(a,7.78,d),arch(b,7.78,d),.14,.18,'Flare')
for i in range(3):
    block(0,25.28,11.4+i*1.32,55,.62,.71,'Enamel')
for x in (-10,14):
    block(x,25.58,7,4.35,1.25,17,'Enamel')
    block(x,24.92,9,3.92,.28,12.6,'Azul')
    stripes(x,24.63,5.3,3.31,1,'Enamel')
    mast(x,26,16.3,3.86)
# A crane and two low service sheds establish the roof line.
crane(-7,28,16.37,7,13,'Saffron')
for x in (4,9):
    block(x,29,17.5,4.6,4,2.3,'Enamel')
    block(x,26.9,17.75,4.5,.12,.78,'Ink')
rail(-22,26,16.33,44,'Saffron',h=.62)
group('20  •  Channel')
for s in (-1,1):
    block(24*s,-1,5.61,22,57,15,'Cement')
    for j in range(16):
        d=24.14-j*3.41
        # A continuous battered wall narrowing into the trench.
        a,b=(3.45*s,d,-1.3),(13.3*s,d,9.8)
        mesh('Cast slope',[xyz(x,d+t,z) for x,z,t in [
            (3.45*s,-1.3,-1.71),(3.45*s,-1.3,1.71),(13.3*s,9.8,1.71),(13.3*s,9.8,-1.71)]],
            [(0,1,2,3) if s<0 else (3,2,1,0)],'Cement')
        spar(a,b,1.1,3.39,'Chalk' if j%4 else 'Enamel')
        block(14*s,d,11.56,2.5,3.37,3.21,'Enamel')
        block(12.68*s,d,11.31,.24,3.26,1.75,'Saffron' if s==1 else 'Azul')
        if j%3==0:
            mast(s*13.8,d,13.14,2.57)
            tube((13*s,d,13.4),(11*s,d,14.5),.078,'Rail')
            block(11*s,d,14.48,1.07,.53,.16,'Screen')
        for i in (0,1):
            x=s*(6+i*.83)
            tube((x,d-1.72,.8),(x,d+1.72,.8),.39,'Azul' if s<0 else 'Sunshade',16)
            tube((x,d,.8),(x,d+.16,.8),.45,'Rail',16)
    for j in range(8):
        d=23.5-j*6.76
        if s>0:
            block(7,d,1,7.1,6.7,3.7,'Cement')
            rail(3.53,d-3.31,2.85,6.66,'Saffron',True,.48)
        else:
            block(-5.73,d,-.56,6.9,6.73,1.48,'Enamel')
            rail(-2.34,d-3.31,.18,6.66,'Scarlet',True,.55)
            block(-2.97,d,.202,.11,6.72,.031,'Saffron')
            block(-5.01,d,2.53,2.58,6.68,.35,'Enamel')
            spar((-5.8,d,.19),(-4.25,d,2.47),.36,.25,'Enamel')
            rail(-3.74,d-3.33,2.74,6.65,'Rail',True,.69)
            ribbon(-3.83,d,2.73,1.33,'Scarlet',.86)
group('10  •  Crossing gantries')
for j,(d,h,m) in enumerate([(-11,10.02,'Azul'),(16,10.32,'Enamel')]):
    block(0,d,h,28,1.93,.54,m)
    for off in (-.86,.86):
        rail(-13,d+off,h+.29,26,'Scarlet',h=.59)
        for u in range(30):
            spar((-13+u*.9,d+off,h-.24),(-12.1+u*.9,d+off,h-1.23),.11,.11,m)
        block(0,d+off,h-1.27,27,.19,.21,m)
    for x in (-8,8):
        block(x,d,h/2-1,1.27,1.62,h,'Enamel')
        block(x,d-1.16,h-1,1.34,.3,1.18,'Saffron')
    for i in (-.4,.4):
        tube((-14,d+i,h-.59),(14,d+i,h-.59),.23,'Sunshade',14)
    for x in range(-9,11,4):
        block(x,d,h-1.11,1.63,1.65,.09,'Screen')
block(-2.26,-22,.05,3.12,11,.42,'Enamel')
for u in (-1.21,-.82):
    pipe_run([(u,-27,.41),(u,-17,.41),(u,-16.37,.13),(u,-16,-1)],.149,'Scarlet')
block(0,0,-5,130,120,.22,'Ink')

for i in range(35):
    d=12-i*1.04
    block(-3.48,d,.194,.45 if i%5==0 else .17,.076,.022,'Ink')
for j in range(5):
    d=-17.5-j*2
    for x in (-1.21,-.82):
        tube((x,d,.41),(x,d+.107,.41),.168,'Rail',12)
    block(-1.01,d,.26,1.22,.18,.104,'Rail')
for i in range(14):
    for s in (-1,1):
        x=s*8
        z=2.37+i*.42
        block(x,-11.89,z,1.21,.22,.153,'Azul')
for x in (7,-7):
    ribbon(x,-11,10.38,1.37,'Scarlet',1.32)
