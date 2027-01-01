"""Field hardware with legible scale at phone size. All labels are mesh geometry."""
from tau_field import *
from hillside import Batch, grid_mesh, color, material
from arcade import deck


def field(seed, pitch, target):
    station(seed,pitch,target)
    surface('Shell','e2eee9',.33,.1,('adbfbd',(2,2,2),.011))
    surface('Rubber','171825',.6,.02,('050b1e',(1,2,1),.02))
    surface('Relay','04b87c',.34,.16,('00905d',(1.5,1,2),.006))
    surface('Marina','02eddb',.28,.11,('00caca',(2,1,2),.009))
    surface('Cobalt','153be7',.24,.14,('0b23ba',(1,2,1),.012))
    surface('Rescue','ff4b0a',.32,.12,('e72c11',(1.5,1.5,1.5),.009))
    surface('Acid','e0ff00',.38,.05,glow=.46)
    surface('Flash','f4ffff',.25,.2,glow=4.75)
    surface('Lilypad','44510d',.63,.04,('738524',(1,2,3),.033))
    surface('Slag','483d46',.75,.06,('1f1e30',(1.5,2,3),.036))
    surface('Moss','bea155',.71,.05,('625334',(1.2,1.4,1.4),.043))
    surface('Frost','b2dbea',.43,.15,('95adcb',(1,2,2),.007))


def number(x,d,z,h,n,m):
    # A segmented stencil with counter spaces. Keep all the digits in one mesh.
    cells=Batch([m])
    for i,c in enumerate(str(n)):
        cx=x+(i-(len(str(n))-1)/2)*h*.79
        bits=('abcdef','bc','abged','abgcd','fgbc','afgcd','afgecd','abc','abcdefg','abcdfg')[int(c)]
        for j,k in enumerate('abcdefg'):
            if k not in bits:continue
            u,v,dx,dy=[(0,.43,.32,.07),(.25,.22,.07,.14),(.25,-.22,.07,.14),(0,-.43,.32,.07),
                       (-.25,-.22,.07,.14),(-.25,.22,.07,.14),(0,0,.32,.07)][j]
            cells.face([xyz(cx+h*(u+a*dx),d,z+h*(v+b*dy)) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]],0)
    cells.flush('Sector '+str(n))


def hazard(x,d,z,w,h,m='Acid',count=7):
    marks=Batch([m])
    for i in range(count):
        marks.face([xyz(x-w*.5+w*(i+a)/count,d,z+b*h) for a,b in
                    [(0,-.5),(.52,-.5),(1,.5),(.48,.5)]],0)
    marks.flush('Clearance bands')


def cable(a,b,drop,r,m='Rubber',n=18):
    def pt(t):
        x,d,z=(u+(v-u)*t for u,v in zip(a,b))
        return x,d,z-4*t*(1-t)*drop
    for j in range(n):
        tube(pt(j/n),pt((j+1)/n),r,m,6)


def module(x,d,z,w,l,h,paint,num,trim='Acid'):
    """Stackable, vented pressure shell with a front maintenance entrance."""
    front=d-l*.5
    block(x,d,z+h/2,w,l,h,'Rubber',.084)
    block(x,d,z+h*.66,w+.17,l+.13,h*.68,paint,.084)
    block(x,d,z+h+.019,w-.13,l-.17,.12,'Shell')
    block(x,d,z+.13,w+.21,l+.26,.27,'Rail')
    for sign in (-1,1):
        u=x+sign*w*.455
        block(u,d,z+h/2,.19,l+.39,h+.14,'Carbon')
        block(u,front-.21,z+h*.67,.076,.046,h*.52,trim)
        for j in range(6):
            block(x+sign*(w*.5+.124),d-l*.35+j*l*.14,z+h*.47,.08,.13,h*.73,'Rubber')
    for j in range(14):
        block(x-.314*w+j*w*.029,front-.109,z+h*.68,.031,.06,h*.45,'Rubber')
    number(x+w*.241,front-.117,z+h*.674,min(h*.41,w*.212),num,'Rubber')
    block(x,front-.12,z+h*.2,w*.38,.27,h*.4,'Indigo')
    block(x,front-.264,z+h*.19,w*.34,.067,h*.37,'Rail')
    for i in range(6):
        block(x,front-.303,z+h*(.05+.048*i),w*.34,.038,.018,'Rubber')
    block(x,front-.29,z+h*.38,w*.26,.13,.086,'Flash')
    hazard(x-w*.318,front-.172,z+h*.22,w*.18,h*.084,trim)
    lamp('Threshold',xyz(x,front-.67,z+h*.32),21,.37,'89feff')
    for j in range(3):
        block(x-w*.28,d-l*.19+j*l*.18,z+h+.21,.29*w,.38,.25,'Rubber',.043)


def stairs(a,d,z,run,rise,w):
    n=max(5,int(rise/.15))
    for i in range(n):
        block(a+run*i/n,d,z+rise*i/n,abs(run/n)+.036,w,.09,'Rail')
    for side in (-1,1):
        y=d+side*w*.5
        for i in range(5):
            u=a+run*i/4
            v=z+rise*i/4
            block(u,y,v+.19,.046,.046,.57,'Carbon')
        for dh in (-.11,.46):
            tube((a,y,z+dh),(a+run,y,z+rise+dh),.038,'Carbon',6)


def cliffs(seed,grey='80949c',far='c3ccd3'):
    rng=Random(seed)
    group('50  •  Atmospheric ridges')
    for row in range(3):
        d=(115,72,43)[row]
        m=(far,grey,'51535d')[row]
        x=-112
        while x<116:
            w=rng.uniform(4.3,12)
            h=(34,21,11)[row]*(.96+.49*sin(x*.073+row*2.1))+rng.uniform(-5,5)
            for j in range(3):
                cairn(x+j*w*.42,d+rng.uniform(-4,4),-12,w*.66,
                      max(4,12+h+rng.uniform(-.23,.17)*h),m,None,-w*.41)
            x+=1.26*w


def transmitter(x,d,z,h,paint):
    """Lifting tower and tension stays. A 42 cm railing sets the scale."""
    block(x,d,z+h/2,2.04,2.23,h,'Rubber',.17)
    for s in (-1,1):
        u=x+s*1.37
        block(u,d,z+h*.49,.61,2.01,h*.96,'Rail',.063)
        for i in range(4):
            block(u,d-1.011,z+h*(.15+i*.21),.37,.21,h*.18,'Shell')
        spar((x+s*5.3,d+.21,z),(u,d+.23,z+h*.53),.57,.74,'Carbon')
        spar((x+s*5.3,d-.21,z),(u,d-.21,z+h*.53),.16,.12,'Shell')
        cable((u,d,z+h*.86),(x+s*14,d-1,z),1.46,.028)
    for j in range(4):
        top=z+h*(.28+j*.18)
        block(x,d-1.21,top,1.92,.29,h*.176,paint,.062)
        block(x,d-1.38,top,.89,.051,.054,'Acid')
        block(x,d-1.41,top,.067,.048,.52,'Acid')
    number(x,d-1.41,z+h*.863,1.03,'7','Shell')
    for k in (.19,.59,.95):
        block(x,d,z+h*k,4.18,3.66,.32,'Rubber')
        rail(x-2.04,d-1.77,z+h*k+.16,4.08,'Rail',h=.42)
    for s in (-1,1):
        mast(x+s*.87,d,z+h,2.1+s*.94,'Rubber','Ray')
    block(x,d,z+h+.16,2.15,2.33,.32,'Shell')
    for j in range(6):
        block(x-.67+j*.27,d-1.26,z+h+.18,.09,.1,.24,'Ray')
