"""Remote observatories. Each structure has a weather shell, service spine
and luminous pressure seals. Dimensions are independent of the camera."""
from math import pi, cos, sin, tau
from random import Random
from hillside import surface, mesh, xyz, lamp, group, ball
from arcade import setup, spar, tube, block, mast, rail
from wind_ribbon import ribbon


def station(seed,pitch=14,focus=4):
    setup(seed,pitch,focus)
    global rand
    rand=Random(seed)
    for key,hi,lo in [('Carbon','2e2b42','110e1e'),('Resin','c9d4ce','82848e'),
                      ('Lichen red','eb2456','671536'),('Mars','a45036','47262a'),
                      ('Citron','daff17','7bb92b'),('Reeds','80983b','21454c'),
                      ('Marl','554452','221e30'),('Mist','9ca4c5','706680')]:
        surface(key,hi,.6,.04,(lo,(2,1,3),.031))


def cairn(x,d,z,r,h,m,cap=None,lean=0):
    n=rand.randint(6,10)
    points=[]
    v=[(tau*i/n+rand.uniform(-.12,.12),rand.uniform(.78,1.1)) for i in range(n)]
    slope=rand.uniform(-.26,.26)
    for f,k in [(0,.93),(.32,1.07),(.89,.89),(1,.72)]:
        for a,s in v:
            width=s*k*r*rand.uniform(.92,1.06)
            points.append(xyz(x+width*cos(a)+lean*f,d+width*sin(a),
                              z+h*f+f*r*(slope*cos(a)+.12*sin(a))))
    faces=[(j,j-i+(i+1)%n,j-i+(i+1)%n+n,j+n) for j in range(3*n) for i in [j%n]]
    faces.append(tuple(range(3*n,4*n)))
    mesh('Eroded pillar',points,faces,[m,cap or m],False,[0]*(2*n)+[1]*(n+1))


def ridgebelt(base='Mist',front='Marl',cap=None):
    group('40  •  Rim of the caldera')
    for j in range(3):
        for i in range(29):
            x=(i-14)*3.7
            h=18.4+3.6*cos(i*1.15+j*.33)+rand.uniform(-2.55,2.65)
            d=71-j*15+rand.uniform(-3,3)
            cairn(x,d,-15,rand.uniform(2.7,5.23),h+1.2*j,base if j<2 else front,cap if j==2 else None,1.1)


def lab(x,d,z,w,l,h,paint='Resin',trim='Signal',aerial=True):
    """Gasketed lab module, with inset porch and vented metal cooling fins."""
    block(x,d,z+h*.49,w-.14,l-.15,h,'Carbon',.08)
    for side in (-1,1):
        block(x+side*(w/2-.22),d,z+h*.5,.44,l+.08,h*.95,paint,.076)
        block(x+side*(w/2-.22),d-l/2-.075,z+h*.6,.16,.07,h*.55,trim)
        for i in range(4):
            block(x+side*(w/2+.035),d+(i-1.5)*l*.22,z+h*.58,.08,.135,h*.63,'Indigo')
    for level in (.11,.81):
        block(x,d,z+h*level,w+.11,l+.28,h*.21,paint,.05)
    block(x,d-l/2,z+h*.621,w-.93,.084,h*.104,trim)
    for j in range(8):
        block(x-w*.24+j*w*.067,d-l/2-.069,z+h*.48,.055,.132,h*.54,'Rail')
    block(x,d,z+h,w-.84,l-.67,.22,'Indigo',.037)
    for j in range(7):
        block(x,d+(j-3)*(l-.93)/7,z+h+.14,w*.57,.084,.12,'Rail')
    if aerial:
        mast(x-w*.3,d+.54,z+h+.23,h*.82,'Rail',trim)
    lamp('Porch',xyz(x,d-l*.5-.37,z+h*.42),36,.48,'6af9ff')


def halo(x,d,z,r,m,trim,n=48):
    for k in range(n):
        a=tau*k/n
        b=tau*(k+1)/n
        def pt(t,r,y): return (x+r*cos(t),y,z+r*sin(t))
        spar(pt(a,r,d),pt(b,r,d),.48,1.04,m)
        if k%5!=0:
            tube(pt(a,r-.06,d-.54),pt(b,r-.06,d-.54),.08,trim,8)
        if k%4==0:
            spar(pt(a,r-.44,d),pt(a,r+.56,d),.26,1.29,'Rail')
