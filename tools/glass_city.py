"""Curtain walls at street, middle and horizon distances.

Draw floor bands in batches. A face is cut into actual bays only close to the camera.
"""
from arcade import *
from wind_ribbon import ribbon


def metropolis(seed, pitch, target):
    setup(seed, pitch, target)
    surface('Enamel','f7ffff',.28,.02,('e6eef8',(1.3,1.3,1.3),.002))
    surface('Clear','74c8f4',.17,.23)
    surface('Ink','0e2c58',.23,.24)
    surface('Saffron','ffc400',.38)
    surface('Pool','08c9da',.2)
    surface('Scarlet','ff080a',.26)
    surface('Screen','fff6ec',.23,glow=2.2)
    surface('Azul','0054ca',.35)
    surface('Glass','2e77ae',.18,.23)
    surface('Fuchsia','ff157c',.35)
    surface('Sunshade','ff4800',.3)
    surface('Cement','d2d8dc',.67,texture=('98a8b3',(1.2,1.2,1.2),.032))


def highrise(x,d,z,w,l,frame,glass,step=.54,turn=.28,base=-22,fins=0,lit='Screen',core=True):
    c,s=cos(turn),sin(turn)
    def p(u,v,h):
        return xyz(x+u*c-v*s,d+v*c+u*s,h)
    block(x,d,(base+z)/2,w,l,z-base,glass,a=turn)
    batch=Batch([frame,lit,glass])
    g=Random(round(d*67+x*31))
    for side in range(3):
        if side and ((side==1) != (turn>0)):continue
        span=w if side==0 else l
        def row(left,right,low,high,idx=0,offset=.014):
            def at(u,h):
                if not side:return p(u,-l/2-offset,h)
                return p((-1 if side==1 else 1)*(w/2+offset),u,h)
            pts=[at(left,low),at(right,low),at(right,high),at(left,high)]
            batch.face(pts[::-1] if side==1 else pts,idx)
        for i in range(int((z-base)/step)):
            high=z-i*step
            row(-span/2,span/2, high-step*(.47 if i%13==0 else .21),high)
            if d<51 and g.random()<.29:
                a=g.uniform(-span*.5,span*.29)
                row(a,a+span*g.uniform(.044,.18),high-step*.89,high-step*.48,1)
        for j in range(fins+1):
            u=(j/max(1,fins)-.5)*span
            row(u-.024,u+.024,base,z,0,.031)
    batch.flush('Floor edges')
    block(x,d,z+.03,w+.16,l+.13,.094,frame,a=turn)
    if core:
        block(x,d,z+.15*w,w*.58,l*.71,.29*w,frame,a=turn)
        if d<35:mast(x,d,z+.29*w,2.26,frame)


def distant(seed,colour='sky'):
    group('60  •  Horizon')
    g=Random(seed)
    palettes={'sky':[('e2f6ff','b6d8f1'),('def4ff','81bce9'),('Ice','459ada')],
              'bay':[('fff8ff','b6cbea'),('e7faff','7dadde'),('Ice','5196c9')],
              'pink':[('dbd8ff','948dcf'),('c0b6ea','716ba8'),('d4d1f4','4a4787')]}
    for row,y in enumerate((123,78,42)):
        x=-1.02*(y+45)
        while x<y+45:
            w=g.uniform(4,12)
            top=g.uniform(16,40) if not row else g.uniform(3,22)
            if row==2:top=g.uniform(0,11)
            h,lite=palettes[colour][row]
            highrise(x,y+g.uniform(-5,5),top,w,g.uniform(4,11),h,lite,
                     g.uniform(.56,.84),g.uniform(-.4,.48),-15,0,core=False)
            x+=w+g.uniform(.6,4)


def pipe_run(points,r,m):
    for a,b in zip(points,points[1:]):
        tube(a,b,r,m,12)
        ball(xyz(*b),(r,)*3,m)


def stripes(x,d,z,width,height,tint,n=5):
    for j in range(n):
        u=x+width*((j+.5)/n-.5)
        spar((u-width/n*.29,d,z-height/2),(u+width/n*.29,d,z+height/2),
             width/n*.32,.032,tint)
