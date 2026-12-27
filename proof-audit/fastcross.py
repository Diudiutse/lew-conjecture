from cross5 import *
def quick(y,p,j,l,e,q,need):
    if q<1:return
    for t in range((l+1)//2,y+1):
        z=y-t
        cap=min(t,q)
        bmax=C(cap,2)*(t//cap)+C(t%cap,2)
        hmax=((j-1)*t-l)//2
        deg=min(2*t-13,cap,p)
        bmax=min(bmax,t*(deg-1))
        if hmax<0:continue
        Emax=min(e,edge(z,max(j,p)))
        coeff=min(p,deg+1)
        # coarse budget on positive terms after A, D
        pen=max(0,l-t)
        a0=max(0,e-bmax-hmax-6*z,(3*(need+pen)-coeff*e)//(p+2-coeff)+1)
        for A in range(a0,Emax+1):
            base=max(0,low(z,A)-(p-2)*A//3)
            if coeff<2:continue
            dmax=(2*(p+2)*A+2*coeff*(e-A)-6*(need+base+pen)-1)//(2*coeff-3)
            for D in range(max(0,e-A-bmax-hmax),min(e-A,z*min(6,2*cap,t),dmax)+1):
                n=e-A-D
                if n+2*max(0,D-3*z)>C(t,2):continue
                ub=min((p-2)*A//3+min((p-2)*D//2,D//2+2*A),(p+2)*A//3+D//2)
                before=need+max(0,D-2*z,2*D-6*z)
                if ub-base+coeff*min(n,bmax)//3<=before:continue
                for h in range(max(0,n-bmax),min(hmax,n)+1):
                    b=n-h
                    goal=before+label(t,l,h,j)-coeff*b//3
                    if ub-base<=goal:break
                    if b>groups(t,cap,h,p,2*t-l,(D+z-1)//z if z else 0):continue
                    if farvalue(z,t,p,j,A,D,h)>goal:yield t,A,D,h

def cases(y,p,j,x,q,need):
    for l in range(17,min(x,2*y)+1):
        e=x-l
        if not e:continue
        options=[]
        for S in range(2,min(p,y)+1):
            n=y-S
            L=max(S,j)
            if not C(S,2)<=e<=min(edge(y,L),C(S,2)+2*n+edge(n,L)):continue
            if S>q and l>4+2*n:continue
            bound=max(need,cost(y,x,S) if 4*p>=y+10 else need)
            if bound<10**7:options.append((S,bound))
        if not options:continue
        for t,A,D,h in quick(y,p,j,l,e,q,need):
            b=e-A-D-h
            z=y-t
            if b+h+2*max(0,D-3*z)>C(t,2):continue
            inside=min(pack(b,q,p),p*b//3,max(0,min(q,p)-2)*b//3+min(b,(p-2)*l//2))
            neg=max(0,D-2*z,2*D-6*z)+label(t,l,h,j)
            for S,bound in options:
                if min(inside,(S+1)*b//3)+(S-2)*(A+D+h)//3-neg<=bound:continue
                if inside+farvalue(z,t,S,j,A,D,h)-neg>bound:
                    yield l,t,A,D,h,b,inside,neg,S,bound
def test(y,p,base,data):
    j,x,g,_,row=data
    l,t,A,D,h,b,inside,neg,S,need=row
    z=y-t
    delta=D-2*z-C(t,2)+b+h
    single=max(0,delta)
    both=max(single,D-3*z-C(h,2)+delta)
    neg+=max(0,D-2*z+single+both-max(0,D-2*z,2*D-6*z))
    a=min(2*t-13,S,g-p)
    if b>t*(a-1) or D>3*z+h*(t-1):return
    inside=min(inside,pack(b,a,p))
    hi=min(S,z+2)
    if inside+farvalue(z,t,hi,j,A,D,h)-neg<=need:return
    if p==base:
        m=y+p
        E=x+C(p,2)
        big=min(E,m//p*C(p,2)+C(m%p,2))
        cap=((p-2)*big+(min(p,(g+1)//2)-2)*(E-big))//3-C(p,3)
        if cap-max(neg,C(j,3))<=need:return
    for (I,J,u,c2,c3),val in choices(t,g-p,b,h,p,l,z,D,g if p==base else 3*(y+p),A,S).items():
        i=I[0]
        if i>a or i+J[0]>y-2 or D-3*z>min(C(t-i,2),h*(t-i-1)):continue
        w=t-i-J[0]
        if both>max(0,j-3)*(w+C(w,3)):continue
        if p!=base:
            rest=t-i-J[0]
            same=h-2*rest-C(rest,2)
            if same>=2:
                if I[1]!=J[1] or J[0]<same:continue
                u=min(u,(u+i-same)//2)
        for F0 in range(2,hi+1) if A and S==i else [S]:
            f=S if S>i else F0 if A else 0
            if i+f>y-2:continue
            full=i+J[0]==t and D>0
            L=min(F0,hi)
            goal=need+neg-min(val,inside)
            if outer(z,t,L,j,A,D,h,c2,c3,full)<=goal:continue
            goal=max(goal,price(y,p,x,I,J,u,S,f,base)+neg-min(val,inside))
            if tight(z,t,L,j,A,D,h,c2,c3,full,p==base)>goal:
                return data,I,J,u,c2,c3,F0,goal
def actual(m,p,minimum=12):
    for j in range(2,m-p+3):
        for E,g,need in trial(m,p,j,minimum,combine):
            x=E-C(p,2)
            big=min(E,m//p*C(p,2)+C(m%p,2))
            if ((p-2)*big+(min(p,(g+1)//2)-2)*(E-big))//3-C(j,3)<=need:continue
            for row in cases(m-p,p,j,x,g-p,need-C(p,3)):
                r=test(m-p,p,p,(j,x,g,need,row))
                assert r is None,(m,p,r)
    print(m,p,'ok',flush=True)
def unbounded(y,base,minimum=12):
    count=0
    for x in range(C(y,2)+2*y+1):
        w=4*(y+2*x)-(y+10)**2
        if w<=0:continue
        count+=1
        j=min(y+2,2+isqrt((w-1)//4))
        for row in cases(y,y+2,j,x,y-minimum,cost(y,x)):
            r=test(y,y+2,base,(j,x,2*y+2-minimum,None,row))
            assert r is None,(y,r)
    print(y,base,count,'ok',flush=True)

def contacts():
    for x in range(4):
        for y in range(x+1):
            for c in range(max(0,x+y-3),y+1):
                a=int((x,y)==(3,0))
                b=int((x,y)==(3,1))
                assert x+y-2-x*y+c<=a
                assert 2*(x+y)-5-x*y+c-C(c,2)<=a+b
                assert C(x,2)+C(y,2)>=x+y-2+2*a+b
if __name__=='__main__':
    contacts()
    for y in (21,22,23,24):unbounded(y,10,12 if y==21 else 17)
