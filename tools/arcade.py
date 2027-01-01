"""Modular kit for fresh skylines, service decks and distant outposts.

All lengths are in local metres. The air between the three belts of towers
is intentional. The roof details nearer the lens are fully modelled.
"""
from math import cos, sin, pi, radians, tau, atan2, hypot
from random import Random
from hillside import (aim_camera, sc, xyz, yaw, group, surface, mesh, box, rod,
                      ball, material, focus, Batch, color)


def setup(seed, angle=14, target=4):
    a = radians(angle)
    aim_camera(xyz(0, -focus*cos(a), target + focus*sin(a)), angle, 490)
    sc['orbit_target'] = tuple(xyz(0, 0, target))
    global rng
    rng = Random(seed)
    for key, tint, gloss, metal in [
        ('Ice','f8fdff',.33,.07), ('Chalk','cadbed',.44,.08), ('Indigo','172b50',.31,.5),
        ('Lagoon','187aab',.17,.53), ('Mirror','7cb2e6',.22,.64), ('Rail','5f7495',.26,.72),
        ('Route','ff1525',.25,.15), ('Ochre','ffac0b',.43,.16), ('Ultramarine','093fee',.34,.22),
        ('Rose','ff3080',.26,.13), ('Obsidian','111323',.24,.47), ('Lilac','8687bd',.26,.37)]:
        surface(key, tint, gloss, metal)
    for key, tint, emission in [('Cool','92eaff',2.1),('Ray','ff362d',3.5),('Flare','ffd389',2.3),
                                ('Laser','ff178b',3.2),('Signal','c7ff18',2.1),('Violet','764aff',2.9)]:
        surface(key,tint,.25,.08,glow=emission)


def block(x,d,z,w,l,h,m,b=0,a=0):
    return box(xyz(x,d,z),(w,l,h),m,b,a-yaw)


def tube(start,end,r,m,n=10,r2=None):
    return rod(xyz(*start),xyz(*end),r,m,tip=r2,n=n)


def spar(start,end,w,h,m):
    a,b = xyz(*start),xyz(*end)
    v = b-a
    ob = box((a+b)*.5,(w,h,v.length),m,0)
    ob.rotation_euler = v.to_track_quat('Z','Y').to_euler()
    return ob


def deck(x,d,z,w,l,wall='Chalk',floor='Ice',lip=.16):
    block(x,d,z-12,w,l,23.91,wall)
    block(x,d,z-.055,w+.05,l+.05,.11,floor,.016)
    if lip:
        for side in (-1,1):
            block(x+side*(w/2-.05),d,z+lip/2,.1,l-.2,lip,wall)
            block(x,d+side*(l/2-.05),z+lip/2,w,.1,lip,wall)


def rail(x,d,z,length,m='Rail',axis=False,h=.45):
    n = max(1,round(length/1.28))
    def p(i,level):
        return (x if axis else x+i,d+i if axis else d,z+level)
    for i in range(n+1):
        tube(p(i*length/n,0),p(i*length/n,h),.026,m,6)
    for ht in (h*.43,h):
        tube(p(0,ht),p(length,ht),.031,m,8)


def mast(x,d,z,h,paint='Ice',signal='Ray'):
    tube((x,d,z),(x,d,z+h),.061,paint,10,.032)
    for j in range(3):
        top=z+h*(.63+j*.15)
        for side in (-1,1):
            k=x+side*.17
            block(k,d,top,.084,.16,h*.112,paint,.011)
            block((k+x)/2,d,top,.16,.04,.05,'Rail')
    ball(xyz(x,d,z+h),(.069,)*3,signal)


def vent(x,d,z,s=1):
    block(x,d,z+.23*s,1.7*s,.91*s,.46*s,'Chalk',.023)
    for side in (-1,1):
        a=x+side*.4*s
        tube((a,d,z+.46*s),(a,d,z+.50*s),.319*s,'Indigo',20)
        for i in range(7):
            block(a,d+(i-3)*.077*s,z+.517*s,(.60-.025*(i-3)**2)*s,.023*s,.019*s,'Rail')
    for i in range(5):
        block(x,d-.464*s,z+(.12+i*.056)*s,1.48*s,.018*s,.026*s,'Rail')


def tower(x,d,top,w,depth,panel,glass,lights,step=.78,fins=0,angle=0,base=-12):
    """Continuous curtain wall plus individual lit bays, sills and service crowns."""
    c,s=cos(angle),sin(angle)
    def part(u,v,z,b,l,h,m):
        block(x+c*u-s*v,d+s*u+c*v,z,b,l,h,m,a=angle)
    height=top-base
    part(0,0,top-height/2,w,depth,height,glass)
    levels=max(1,int(height/step))
    for i in range(levels):
        z=top-(i+.29)*step
        part(0,0,z,w+.084,depth+.082,step*.32,panel)
        if i%5==0:
            part(0,0,z+.23*step,w+.16,depth+.16,.046,panel)
        if rng.random()<.61:
            size=w/rng.randint(3,7)
            part(rng.uniform(-w*.5+size*.55,w*.5-size*.55),-depth/2-.012,
                 z-step*.455,size,.023,step*.42,rng.choice(lights))
    for i in range(fins+1):
        u=(i/max(1,fins)-.5)*w
        part(u,-depth/2-.07,top-height/2,.075,.18,height+.04,panel)
    part(0,0,top+.028,w+.14,depth+.14,.069,panel)
    part(-w*.133,.22,top+.21,w*.51,depth*.45,.37,panel)
    if rng.random()<.32:
        mast(x,d,top+.39,rng.uniform(.68,2.2),'Rail')


def skyline(blue=True):
    group('40  •  Reflected city')
    # Each receding band has a different module spacing and contrast.
    for row,d in enumerate((55,38,24)):
        x=-42
        while x<44:
            w=rng.uniform(2.2,6.7)
            y=d+rng.uniform(-3,3)
            z=rng.uniform(9,16)+abs(x)*.12-y*.245+row*.25
            paint=rng.choice([['b9d6ef','9fc7ea'],['a5bfdf','dbe9fe'],['Ice','Chalk']][row])
            tint=rng.choice([['8cb6d9','9bb4db'],['6f99c9','81a8db'],['Mirror','Lagoon','Rail']][row])
            tower(x+w/2,y,z,w,rng.uniform(3.3,6.7),paint if blue else tint,tint if blue else 'Indigo',
                  ['Cool','Flare','Mirror'] if blue else ['Laser','Cool','Violet'],step=.86+row*.08,
                  fins=3 if row==2 else 0,angle=rng.uniform(-.32,.25))
            x+=w+rng.uniform(.8,3.4)


def crane(x,d,z,h,span,paint='Ochre',direction=1):
    group('20  •  Lattice and counterweight')
    for a in (-.3,.3):
        for b in (-.3,.3):
            block(x+a,d+b,z+h/2,.066,.066,h,paint)
    for j in range(int(h)):
        for b in (-.3,.3):
            sign=(-1)**j
            spar((x+sign*.3,d+b,z+j),(x-sign*.3,d+b,z+j+1),.045,.042,paint)
            spar((x+b,d+sign*.3,z+j),(x+b,d-sign*.3,z+j+1),.045,.042,paint)
        block(x,d,z+j,.68,.68,.05,paint)
    z+=h
    block(x,d,z,1.32,1,.24,paint)
    block(x+direction*.64,d-.15,z+.5,.52,.77,.65,'Indigo',.035)
    block(x+direction*.64,d-.15,z+.87,.58,.83,.11,'Ice')
    pivot=(x,d,z+2.8)
    for a in (-.46,.46):
        spar((x+a,d,z),pivot,.088,.11,paint)
    for i in (-3,span*.44,span*.86):
        tube(pivot,(x+i*direction,d,z+.52),.028,'Rail')
    for b in (-.18,.18):
        for v in (z+.17,z+.58):
            block(x+(span-3)*.5*direction,d+b,v,span+3,.051,.062,paint)
        for i in range(-6,2*span):
            a=x+i*.5*direction
            spar((a,d+b,z+.17+.41*(i%2)),(a+.5*direction,d+b,z+.17+.41*((i+1)%2)),.036,.036,paint)
    for i in range(5):
        block(x-(2+.21*i)*direction,d,z-.09,.18,.68,.88,'Chalk')
    a=x+span*.74*direction
    for b in (-.08,.08):
        tube((a+b,d,z+.22),(a+b,d,z-3.15),.018,'Indigo')
    block(a,d,z-3.16,.36,.29,.45,paint,.035)
    ball(xyz(*pivot),(.074,)*3,'Ray')
