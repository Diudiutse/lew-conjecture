from math import isqrt
from functools import cache
from twelveC import jobs
Q=10**6
W=10000
def up(n,d):return -(-n//d)
def rt(n,d=1):return isqrt(n*Q*Q//d)
@cache
def mass(l,b,y):
    h=int(b>0)
    D=2*(y+h-1)-l
    A=rt(1,b)+1 if b else 0
    B=rt(y+4*h)+1+(up(rt(y)+1,b) if b else 0)
    def test(z):
        return not z or (l*W-2*z)*rt(l*W,z)//W>=l*A+up(B*l*z,l*W+9*z)+rt(D*(24*W-z),W)+1+up(B*D,220)
    lo,hi=0,up(l*W,11)
    if test(hi):return None
    while hi-lo>1:
        j=(lo+hi)//2
        if test(j):lo=j
        else:hi=j
    assert test(lo)
    return lo
@cache
def exclude(l,b,y,p):
    u=mass(l,b,y)
    if u==None:return True
    H=(2*y+18*int(b>0)-1)//11
    S=y+66
    R=12*W-u
    assert R>W
    for v in [max(0,(H+p-7)//2),p,2*p,3*p,4*p,5*p]:
        B=max(0,H+v-2*p+4,2*H-4-p-v)
        den=16*(v+1)
        for c in (0,p,2*p,3*p,4*p):
            a=4*((p+B+v)*(p-2)-6-3*v+2*c)+B*B
            L=y*(a*a+4*den*(c*c+4*(2+v)*(y-1)))
            def poly(x,z):
                t=x-z
                return 2*t*t+B*t*z+2*c*z*z
            if not b:
                if u*S<=12*l*W:
                    if den*poly(S,12)**2>=12**3*L:return True
                elif den*(R**3*poly(l*W,u)**2+u**3*poly((S-l)*W,R)**2)>=W*L*(R*u)**3:return True
            else:
                j=up((S-l)*W,R-W)
                for a0 in [0,-1,-3,2,-6,4]:
                    x=j+a0
                    if x<=4:continue
                    f=poly(x,1)
                    d=2*f*(4*(x-1)+B)
                    g=x*d-f*f
                    if g<=3*d:continue
                    margin=W*((S-l)*d+min(b*d,g-3*d))-R*g
                    if (margin*den-W*L)*3*b*g>=W*den*y*d*((6*b-3)*d+g):return True
    return False
for row in jobs+[[76,113,2]]:
    r,end=row[:2]
    l=min(69,r)
    if r<51:
        for b,p in zip([0,37],row[3]):
            for y in range(l+(not b),423 if b else 435):assert exclude(l+(not b),b,y,p),(r,b,y,p)
    elif r>=66:
        for b in (0,37):
            a=min(69,r+(not b))
            for y in range(a,423 if b else 435):assert exclude(a,b,y,36),(r,b,y)
    else:
        bands=row[4]
        b=bands[0][3]
        for y in range(l+1,435):assert exclude(l+1,0,y,b-1),(r,0,y)
        for B in (b,37):
            for y in range(l,435-b if B==b else 423):
                p=max([0]+[q for q in range(1,37) if not any(i<=q<=j and y<=m for i,j,m,_ in bands)])
                if p:assert exclude(l,B,y,p),(r,B,y,p)
    print(r,end,flush=True)

