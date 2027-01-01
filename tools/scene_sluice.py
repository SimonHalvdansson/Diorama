"""Floodgate Nine • pump galleries on a divided spillway, looking upstream."""
from arcade import *

setup(773,12,3)
skyline()
group('20  •  Control bridge')
water(-.86,near=-108,far=17,setback=-54)
deck(0,23,1,80,19,'Rail')
for i in range(11):
    top=5+3*cos(i*2.8)
    x=(i-5)*5.6
    tower(x,16,top,5.15,4,'Chalk','Indigo',['Cool','Flare'],.75,3)
    if i%3==0:
        block(x,13.83,top-1.5,3.86,.22,3,'Ochre')
for side in (-1,1):
    deck(side*18,-47,5.58,19,125,'Ice','Ice')
    for j in range(15):
        d=10-j*7.62
        x=side*6.3
        deck(x,d,.18,4.38,7.58,'Chalk','Ice',0)
        block(side*8.17,d,2.81,.37,7.18,5.85,'Chalk')
        block(side*8.12,d,3.6,.61,6.71,2.42,'Ultramarine' if side==-1 else 'Ochre')
        spar((side*5.76,d+3,-.48),(side*8.65,d+3,5.72),.62,.54,'Ice')
        for k in range(2):
            tube((side*(5.18+.65*k),d+3.84,.58),(side*(5.18+.65*k),d-3.84,.58),.28,'Route' if side<0 else 'Ochre',16)
            for off in (-2,0,2):
                tube((side*(5.18+.65*k),d+off,.58),(side*(5.18+.65*k),d+off-.13,.58),.315,'Rail',16)
        rail(side*4.21,d-3.8,.18,7.54,'Indigo',True)
        if j<8:
            vent(side*9.9,d,5.58)
            rail(side*8.64,d-3.78,5.6,7.48,'Route',True)
            if j%2:
                tower(side*14,d,11+j*.39,6,5,'Ice','Mirror',['Cool','Flare'],.68,3,.11)
    block(side*5.4,2,4,2.76,4.14,8,'Ice',.045)
    block(side*5.4,-.13,4,1.56,.22,8.16,'Ochre',.016)
    block(side*5.4,-.29,6.95,1.92,.12,.28,'Indigo')
    mast(side*5.4,2,8,2.16)
    for i in range(6):
        tube((side*5.4,-.39,1.56+i*.31),(side*5.4,-.39,1.72+i*.31),.33-.028*i,'Ice',8)
block(0,2,5.47,9.19,2.84,1.5,'Indigo',.052)
for ht in (4.62,6.34):
    block(0,2,ht,9.14,3.39,.18,'Ice',.036)
for i in range(15):
    block((i-7)*.54,.5,5.55,.44,.12,.94,'Cool' if i in (1,9,10) else 'Mirror')
rail(-4,1,6.43,8,'Route')
for j in range(3):
    d=-21-21*j
    block(0,d,1,9.1,1.66,.24,'Ochre')
    for off in (-.72,.72):
        rail(-4.48,d+off,1.12,9,'Route',h=.59)
        for i in range(12):
            spar((-4.5+.75*i,d+off,1.12),(-3.75+.75*i,d+off,1.7),.05,.04,'Ice')
    for i in range(6):
        block(-2.5+i,d,1.137,.12,1.33,.024,'Ice')
block(0,0,-6,135,260,.23,'Indigo')
