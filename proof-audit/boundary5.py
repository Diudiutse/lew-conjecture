from layers import *
@cache
def pack(b,q,p):
    dp=[0]
    for a in range(1,b+1):
        dp.append(max((dp[a-C(i,2)]+C(i+(i<p),3) for i in range(2,min(q,p)+1) if C(i,2)<=a),default=-10**7))
    return dp[-1]
@cache
def cost(y,x,S=0):
    a=y+10
    if 4*S<a:S=0
    k=3 if S else 4
    W=k*(y+2*x-S*S)-(a-S)**2
    if W<=0:return 10**7
    return (k*k*(S**3-y-6*x)+(a-S)**3-isqrt(k*W**3)-1)//(6*k*k)
def screen(y,p,j,l,e,q,need):
    if q<1:return
    for t in range((l+1)//2,y+1):
        z=y-t
        cap=min(t,q)
        bmax=groups(t,cap,0,p,2*t-l,0)
        hmax=((j-1)*t-l)//2
        for A in range(min(e,edge(z,max(j,p)))+1):
            base=max(0,low(z,A)-(p-2)*A//3)
            for D in range(max(0,e-A-bmax-hmax),min(e-A,z*min(6,2*cap,t))+1):
                n=e-A-D
                if n+2*max(0,D-3*z)>C(t,2):continue
                ub=min((p-2)*A//3+min((p-2)*D//2,D//2+2*A),(p+2)*A//3+D//2)
                before=need+max(0,D-2*z,2*D-6*z)
                if ub-base+min(p,cap+1)*min(n,bmax)//3<=before:continue
                for h in range(max(0,n-bmax),min(hmax,n)+1):
                    b=n-h
                    goal=before+label(t,l,h,j)-min(p,cap+1)*b//3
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
        for t,A,D,h in screen(y,p,j,l,e,q,need):
            b=e-A-D-h
            z=y-t
            if b+h+2*max(0,D-3*z)>C(t,2):continue
            inside=min(pack(b,q,p),p*b//3,max(0,min(q,p)-2)*b//3+min(b,(p-2)*l//2))
            neg=max(0,D-2*z,2*D-6*z)+label(t,l,h,j)
            for S,bound in options:
                if inside+farvalue(z,t,S,j,A,D,h)-neg>bound:
                    yield l,t,A,D,h,b,inside,neg,S,bound
def run5(a,b,profiles=graph):
    for j in range(2,a-b+3):
        for E,g,need in trial(a,b,j,11,profiles):
            x=E-C(b,2)
            for row in cases(a-b,b,j,x,g-b,need-C(b,3)):
                yield j,x,g,need,row
if __name__=='__main__':
    for y in range(11,19):
        for x in range(C(y,2)+2*y+1):
            need=cost(y,x)
            if need<10**7:
                r=next(cases(y,y+2,min(y+2,2+isqrt((4*(y+2*x)-(y+10)**2-1)//4)),x,y-11,need),None)
                assert r is None,(y,x,need,r)
        print(y,'ok',flush=True)
    r=next(run5(27,8),None)
    assert r is None,r
    print(27,8,'ok')

