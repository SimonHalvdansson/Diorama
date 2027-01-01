"""Flowering trees above the sheltered terraces of the bay."""
from glass_city import *


def blossom(x,d,z,h,seed):
    g=Random(seed)
    leaves=Batch(['fff5fe','ffc8df','ed7eaa','edb6ce','ffdfec'])
    block(x,d,z+.19,.93,.93,.38,'Ice',.063)
    block(x,d,z+.37,.79,.79,.07,'Ink')
    stem=(x+.034*h,d,z+h*.46)
    tube((x,d,z+.34),stem,h*.026,'392a48',9,.037)
    for j in range(8):
        a=j*2.4
        tip=(x+.24*h*cos(a),d+.24*h*sin(a),z+h*g.uniform(.62,.89))
        tube(stem,tip,h*.012,'392a48',7,.018)
        for i in range(6):
            top=(tip[0]+.124*h*sin(i*2.4),tip[1]+.134*h*cos(i*2.4),tip[2]+h*g.uniform(.036,.164))
            tube(tip,top,h*.006,'523247',5,.008)
            for k in range(13):
                p=xyz(*top)+xyz(g.uniform(-.12,.12)*h,g.uniform(-.12,.12)*h,g.uniform(-.08,.064)*h)
                v=xyz(.068*h,0,.04*h)
                w=xyz(0,.065*h,.02*h)
                leaves.face([p-v,p-w,p+v,p+w],g.randrange(5))
                leaves.face([p-v,p+w,p+xyz(0,0,.087*h)],g.randrange(5))
    leaves.flush('Cherry blossom')
