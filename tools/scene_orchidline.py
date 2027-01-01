"""Orchid Line • magnetic rail threading the neon atria at sunset."""
from arcade import *
from wind_ribbon import ribbon

setup(623,16,5)
skyline(False)
group('30  •  Atrium fins')
for s in (-1,1):
    for i in range(9):
        x=s*(7+i%3*7)
        d=16-i*7
        h=9+4*cos(i*.89+s)+i*.92
        tower(x,d,h,5,6,'Lilac','Indigo',['Violet','Laser','Cool'],.68,5,s*.1)
        for k in (-1,1):
            block(x+k*1.94,d-3.55,h/2-3,.16,.2,h+6,'Ice',.037)
            block(x+k*1.94,d-3.68,h/2-3,.07,.04,h+5.85,'Laser' if s==1 else 'Cool')
        for j in range(4):
            block(x,d-3.62,h-2-j*.39,3.15,.09,.22,'Rose' if s==1 else 'Ultramarine')
    tower(s*4.65,6.6,12.25-s*3.54,4.42,3.7,'Ice','Obsidian',['Violet','Laser'],.72,4,s*-.24)
    deck(s*17,-39,-1,22,112,'Indigo','Lilac')
    for i in range(9):
        d=-7-6.85*i
        block(s*5.4,d,-1,2.82,6.73,.4,'Ice',.06)
        block(s*4.02,d,-1,.14,6.25,.21,'Laser')
        ribbon(s*5.39,d,-.8,2.45,'Rose' if i%2 else 'Ice')
group('20  •  Signal halo')
for r,m,y in [(5.29,'Ice',1),(4.96,'Indigo',1),(4.79,'Laser',.64),(5.34,'Violet',.61)]:
    def pt(i):
        a=tau*i/84
        return (r*cos(a),y+.17*r*cos(a),4.95+r*sin(a))
    for i in range(84):
        if i in range(55,72): continue
        spar(pt(i),pt(i+1),.14 if m in ('Violet','Laser') else .42,.63,m)
for i in range(3):
    block(0,4,3.15+i*.55,14,1.9,.53,'Obsidian' if i==1 else 'Ice',.05)
    block(0,2.97,3.08+i*.55,12.94,.12,.084,'Laser')
group('10  •  Pearl train')
block(0,-30,-9,142,175,.1,'Indigo')
for i in range(68):
    d=22-i*1.63
    x=2.5*sin(d*.138+.34)
    a=-atan2(.345*cos(d*.138+.34),1)
    for off,w,rise,h,m in [(0,3,0,.34,'Obsidian'),(-1.47,.11,.05,.41,'Laser'),(1.47,.11,.05,.41,'Cool'),
                           (-.75,.13,.22,.19,'Rail'),(.75,.13,.22,.19,'Rail')]:
        block(x+off*cos(a),d+off*sin(a),rise,w,1.71,h,m,a=a)
    if i%3==0: block(x,d,-4,.87,.8,8,'Rail',.06)
    if 16<=i<23:
        for ht,w,h,m in [(.58,2.34,.47,'Ice'),(1.16,2.21,.69,'Obsidian'),(1.62,2.28,.25,'Ice')]:
            block(x,d,ht,w,1.62,h,m,.095,a)
        block(x,d,1.3,1.42,1.66,.17,'Cool',.03,a)
        block(x,d,1.758,.66,1.52,.036,'Rose',a=a)
for j in range(9):
    block(0,-7.5-j*9,-4.5,16,3.8,.35,'Lilac')
    rail(-8,-8.9-j*9,-4.31,16,'Cool')
