"""Relay Heights • white roofs and the scarlet service run above the avenue."""
from arcade import *

setup(501)
skyline()
group('30  •  Broadcast exchange')
for side in (-1,1):
    for i in range(6):
        x=side*(5+i*5.6)
        tower(x,10+cos(i)*2, [9,6,3,11,7,5][i]+side,4.5,6.4,'Ice',
              'Indigo' if i%2==0 else 'Lagoon',['Cool','Flare'],.71,5,side*.11)
        block(x,6.24+cos(i)*2,2.1,3.68,.1,3.85,'Ultramarine' if side<0 else 'Ochre')
    for i in range(4):
        tower(side*(14+i*5.7),-5,7-i%3,4.72,7.64,'Ice','Mirror',['Flare','Cool'],.77,7,side*.14)
deck(.5,2,.62,10,9,lip=0)
tower(2.6,3,6.5,4.91,4.5,'Ice','Indigo',['Cool','Flare'],.83,5)
block(4.4,.62,4.3,1.12,.17,4.48,'Ochre')
mast(1.5,2.8,6.97,3.21)
for j in range(3):
    vent(-2.8,.1+j*1.6,.62)
crane(-3.4,4,.62,11,10)
group('10  •  Express path')
for side in (-1,1):
    deck(side*9,-7,-.33,7.8,13)
    for j in range(4):
        vent(side*6.6,-5-j*1.6,-.33)
    for u in range(3):
        mast(side*(5.9+u),-3,-.33,2.5+u*.83)
    deck(side*14,-29,-2,13,25)
    rail(side*7.62,-40,-2,22,'Route',True)
    for j in range(12):
        block(side*9,-18-j*1.82,-1.6,1.9,1.1,.8,'Ice',.036)
    for j in range(6):
        deck(side*(13+(j%2)*2),-46-j*9,-3-j*.48,18,8.84)
block(-.6,-9,.53,2.16,13.5,.18,'Route',.028)
for side in (-1,1):
    rail(-.6+side,-15.69,.62,13.28,'Route',True)
    for j in range(3):
        block(-.6+side*.93,-6-4*j,-3,.17,.14,7,'Chalk')
for j in range(12):
    deck(-.8,-20-7.86*j,.62-.68*j,13.3,7.85,lip=0)
    for i in range(5):
        vent(3.6,-17.4-7.86*j-i*1.29,.62-.68*j,1.12)
    for i in (-1,1):
        rail(-.7+5.98*i,-23.8-7.86*j,.62-.68*j,7.52,'Rail',True)
        tube((-2.45+.29*i,-23.9-7.86*j,.81-.68*j),(-2.45+.29*i,-16.08-7.86*j,.81-.68*j),.114,'Route')
    if j>1: continue
    for i in (-1,0,1):
        spar((-.95,-18.5-7.86*j+i*.46,.65-.68*j),(-.35,-18-7.86*j+i*.46,.65-.68*j),.11,.029,'Route')
        spar((.25,-18.5-7.86*j+i*.46,.65-.68*j),(-.35,-18-7.86*j+i*.46,.65-.68*j),.11,.029,'Route')
deck(-4,-29,2.38,4.13,7.66,'Ultramarine')
mast(-4,-28,2.38,3.01)
for i in range(4):
    block(-3.66,-32.87,1.23+i*.23,2.23,.13,.081,'Chalk')
for side in (-1,1):
    tower(side*13.2,17,14.3+side*2,3.83,5.6,'Mirror','Lagoon',['Flare','Cool'],.85,6,.23)
    for j in range(4):
        deck(side*11.36,-32.5-j*8,1.-j*.6,6.9,7.6,'Ice','Chalk')
        for i in range(4):
            vent(side*9.7,-30-j*8-i*1.4,1.-j*.6,1.26)
        mast(side*11,-34-j*8,1.-j*.6,3.6)
for j in range(8):
    block(2.6,-26-j*2,.47-j*.17,.31,1.42,.08,'Ochre')
block(.1,0,-14.7,145,265,.15,'Rail')

# Each hoist is fixed so the route still reads at maximum wind.
from wind_ribbon import ribbon
for x,d,z in [(-3.1,-1.7,.62),(2.4,-1.7,.62),(-5.1,-18.3,.62),(1.61,-22,.62),
              (-5.26,-32,2.38),(-.22,-41,-1.4),(6.56,-9,-.33)]:
    ribbon(x,d,z,2.2,'Route',1.42)
