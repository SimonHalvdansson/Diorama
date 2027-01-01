"""Cold Vault • suspended glass cryostats in a vertical coolant shaft."""
from tau_field import *
from arcade import deck
from hillside import color, material

station(391,14,4.9)
group('30  •  Pressure hull')
# Coolant pools beneath the bridge. The tank wall is high enough to
# intercept even the highest rays on a portrait screen.
water(-4.81,near=-92,far=15,setback=-43)
for stop,shade in zip(material('Fjord').node_tree.nodes['Color Ramp'].color_ramp.elements,('062050','363efa')):
    stop.color=color(shade)
block(0,27,14,96,8,66,'Carbon')
for s in (-1,1):
    block(s*25,-32,13,8,126,54,'Obsidian')
    for k in range(9):
        x=s*(1.3+k*2.61)
        block(x,22,12,2.48,3,49,'Indigo')
        block(x,20.22,12,.16,.64,49,'Violet' if k%3==0 else 'Lagoon')
        for j in range(15):
            block(x,20,2.46*j-1.9,2.41,1,.22,'Rail')
    for j in range(11):
        d=13.5-j*7.76
        x=s*(10.1+1.65*cos(j))
        block(x,d,4,3.3,4.42,21,'Indigo',.26)
        for k in range(7):
            h=k*2.9-3
            block(x,d,h,4,4.8,.75,'Carbon',.08)
            block(x,d-.3,h+.39,3.6,4.31,.17,'Cool' if (j+k)%3 else 'Laser')
        tower_x=x+s*4.35
        lab(tower_x,d,-.91,4.75,5.91,6.46,'Indigo','Violet',False)
        for k in range(4):
            tube((x,d+.3*k,10),(s*22,d+.3*k,16+k),.16,'Rail')
for j in range(5):
    z=1.1+5.42*j
    block(0,16,z,40,2.2,.63,'Obsidian',.08)
    rail(-18,15.12,z+.32,36,'Rail',h=.94)
    for x in range(-17,18,3):
        block(x,14.88,z-.066,2.77,.12,.156,'Cool')
group('20  •  Suspension coils')
for x,d,h,r in [(0,0,11.6,2.01),(-5.3,6,9,1.42),(5.3,6,9,1.42)]:
    tube((x,d,-5),(x,d,30),.62,'Obsidian',16)
    tube((x,d,.1),(x,d,h),r,'Lagoon',24)
    for i in range(16):
        a=tau*i/16
        u,v=x+r*cos(a),d+r*sin(a)
        tube((u,v,1),(u,v,h-.83),.083,'Cool' if i%2==0 else 'Indigo',8)
    for z in [0,.76,h-.78,h]:
        tube((x,d,z-.27),(x,d,z+.27),r*1.28,'Rail',20)
        tube((x,d,z+.27),(x,d,z+.4),r*1.19,'Laser',20)
    for i in range(7):
        z=h+1+i*.62
        tube((x,d,z),(x,d,z+.19),r*(.53-.045*i),'Indigo',16)
    lamp('Coolant',xyz(x,d-r-.63,h*.5),192,1.34,'44d8ff')
    for s in (-1,1):
        spar((x,d,h+.41),(x+s*7,d+4,26),.176,.21,'Rail')
halo(0,1.84,5.51,5.24,'Lilac','Laser')
group('10  •  Observation bridge')
for j in range(13):
    d=-4-j*5.52
    block(0,d,-.22,4.16,5.44,.44,'Indigo',.05)
    for s in (-1,1):
        rail(1.92*s,d-2.72,0,5.44,'Rail',True,.81)
        block(2.04*s,d,.86,.094,5.47,.13,'Cool')
        if j%2:
            block(s*4.76,d,-.2,5.34,1.18,.32,'Obsidian')
            tube((s*4.66,d,-5),(s*4.66,d,1.75),.89,'Carbon',12)
            tube((s*4.66,d,1.75),(s*4.66,d,1.97),.81,'Violet',12)
        lamp('Guide',xyz(s*1.42,d,1.25),28,.42,'ff22b4')
    for k in range(7):
        block(0,d-2.23+.74*k,.02,3.16,.42,.066,'Rail' if k%3 else 'Lilac')
block(0,0,-8,113,200,.32,'Carbon')
