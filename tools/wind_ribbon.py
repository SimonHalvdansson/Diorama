"""A windsock cut on the bias, with the fixed vertices first for both renderers."""
from math import sin
from hillside import mesh, xyz
from arcade import tube


def ribbon(x,d,z,h,m='Route',length=1.64):
    tube((x,d,z),(x,d,z+h+.12),.037,'Rail')
    vertices=[]
    faces=[]
    for j in range(4):
        for i in range(13):
            t=i/12
            vertices.append(xyz(x+t*length,d+.11*t*sin(9*t+.2*j),
                                z+h-.18*t*t-j*.094*(1-.44*t)+.085*t*sin(7*t)))
            if j and i:
                k=len(vertices)-1
                faces.append((k-14,k-1,k,k-13))
    mesh('Wind ribbon',vertices,faces,m)['breeze']=1.
