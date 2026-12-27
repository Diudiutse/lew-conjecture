from math import comb as C
from functools import cache
def loss(a,b,w):
    # integers, or half integers if doubled first
    if w<=b:return (0,0)
    v=[6*a,3*(w+b),3*(w+b)] if 2*a>=w+b else [2*(w+a+b)]*3
    return tuple(sum((6*i)**j-h**j for i,h in zip((a,b,w),v)) for j in (2,3))
@cache
def lh(z,e):
    if z<2:return 0,0
    r=C(z,2)-e
    c=C(z,3)-r*(z-2)
    return max(0,c,-((z*z*e-4*e*e)//(3*z))),min(C(z,3),c+C(r,2))
def gain(z,e,q,cap):
    L,H=lh(z,e)
    H=min(H,(min(z,q)-2)*e//3)
    j=max(0,min(H,(q*e-cap)//3))
    def f(i):return i-max(0,L-i)+min(cap,q*e-3*i)
    return max(f(j),f(j+1)) if j<H else f(j)
def single(n,q,h):
    d,t=loss(7+h,0,n+6-h)
    for l in range(q-1 if h else n,n+1):
        c=n-l
        rmin=max(0,C(c,2)-c*(q-1))+l*max(0,c-3)
        for r in range(rmin,C(n,2)+1):
            e=C(n,2)-r
            m=max(0,l*c-r)
            u=min(e,C(c,2),c*(q-1),e-m)
            g=gain(n,e,q,2*u+min(e-u,C(l,2)) if h else 2*e)
            W=d+36*(n*n-2*r+8*n+(2 if h else 8)-2*h*(l+m)-(n+6-h)**2)
            V=216*((n+6-h)**3-6*(e+g)-(1+25*c+7*l if h else 6+19*n))-t
            assert W<=0 or V>=0 and V*V>=(W+36*h)**3,(n,q,h,r,l)
def run():
    for h in (0,1):
        for n in range(88):
            assert loss(7+h,0,n+6-h)[0]+36*((2 if h else 8)+9*n-(n+6-h)**2)<=0
        for d in range(42):
            z=88
            b=d+6-h
            W=24*b*b+72*h*z
            V=216*((9-3*h+d)*z*z-d*z-2*(z-d)*b*b)-192*b**3
            assert V>=0 and V*V>=W**3
        count=0
        left=set()
        for z in range(88):
            for q in range(2,z+7):
                w=z+6-h
                d,t=loss(max(7,q+h),q,w)
                offset=18+10*z+2*min(z,max(3,2*q-4)) if h else 24+12*z
                limit=d+36*(z*z+offset-w*w)
                for r in range(min(C(z,2)+1,(limit+71)//72)):
                    count+=1
                    e=C(z,2)-r
                    V=216*(w**3-6*(e+gain(z,e,q,3*e))-(25+43*z if h else 42+37*z))-t
                    if V<0 or V*V<(limit-72*r+36*h)**3:left.add((z,q))
        print(h,count,len(left))
        for z,q in left:
            assert h==1 and q<=3
            for near in (0,1):single(z+q,q,near)
if __name__=='__main__':run()
