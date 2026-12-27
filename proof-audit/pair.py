from math import comb as C
from fractions import Fraction as F
from disjoint import gain,lh
def small(y,p,near,N):
    s=80*(y+6-near)-80//N
    for e in range(C(y,2)+1):
        L=lh(y,e)[0]
        if not near:
            W=6400*(9*y+2*e+8)-s*s//2
            V=s**3//4-80**3*(13*y+12*e+72-6*L)
            assert W<=0 or V>=0 and V*V>=W**3
            continue
        for l in range(max(2,p-1),y+1):
            c=y-l
            u=min(C(c,2),c*(p-2))
            if e>u+C(l,2)+l*min(3,c):continue
            cap=2*u+min(C(l,2),2*l*(p-2))
            g=max(j-max(0,L-j)+min(cap,(p-1)*e-3*j) for j in range((p-2)*e//3+1))
            W=6400*(2+9*y-2*l+2*e)-s*s//2
            V=s**3//4-80**3*(1+25*y-18*l+6*e+6*g)
            assert W<=0 or V>=0 and V*V>=(W+6400)**3
def check(p,z,near,i,N,units=None):
    # exact two-term minimum, with the target reduced before averaging
    a=80*(p+i)
    b=80*(z+6-near-i)-(80//N if units is None else 2*units)
    x=max(a,(a+b)//2)
    t=a+b-x
    W=a*a-x*x-t*t+6400*(z*z+[(24+12*z,17+12*z,2+12*z),(18+10*z+2*min(z,2*(p-3)),8+10*z,4+12*z)][near][i])
    V=x**3+t**3-a**3
    count=0
    for l in (range(2,z+1) if near and i==2 else [0]):
        c=z-l
        r0=max(0,C(c,2)-c*(p-1))+l*max(0,c-3) if l else 0
        for r in range(r0,min(C(z,2)+1,(W+12799)//12800)):
            e=C(z,2)-r
            w=W-12800*r
            if l:
                w-=12800*(3*l+max(0,l*c-r)+max(0,2*c-p*(p-1)))
                if w<=0:continue
                u=min(e,C(c,2))
                cap=3*u+min(e-u,C(l,2))
                B=8+55*c+13*l
                base=1
            elif near:
                cap=(3-i)*e
                B=24+43*z if i==0 else 31*z-(6*max(0,z-2) if p==2 and r<=2 else 0)
                base=4
            else:
                cap=(2 if i==2 else 3)*e
                B=(24,18,-5)[i]+(37 if i==2 else 49)*z
                base=2*i
            v=V-80**3*(B+6*e+6*gain(z,e,p,cap))
            if units is not None and (v<0 or v*v<(w+6400*base)**3):return -1
            assert v>=0 and v*v>=(w+6400*base)**3,(p,z,near,i,N,r,l,w,v)
            count+=1
    return count
def run():
    for near in (0,1):
        counts=[0]*3
        for z in range(104):
            for p in range(max(2,z-26),max(z+6,22-z)+1):
                y=p+z
                N=40 if y<=15 or p>77 else 5 if y<=21 else 2
                if p==2 and not near:small(y,p,near,N)
                if near and p<=3:small(y,p,near,N)
                for i in range(3):
                    if not near and p==2 or near and i==0 and p<=3:continue
                    counts[i]+=check(p,z,near,i,N)
        print(near,counts)
    for near in (0,1):
        z=104
        for j in range(27):
            lhs=(max(j*z*(z-1),4*(z-5)*(z-2))-18*z if near else 6*z*z+j*z*(z-1))-F(3,4)*(2*z+12)*(j+6)**2-F(3,40)*(z+6)**2
            rhs=6*z+4+F((j+6)**2,2)+F(z+6,20)
            assert lhs>0 and lhs**2>=rhs**3,(near,j)
    assert 2*F(409,219*177)+F(177,2*220**2)<F(1,40)
if __name__=='__main__':run()
