from core import C,F,cache,edge,low,isqrt
from disjoint import lh
@cache
def cut(p):
    p=min(8,p)
    v=min(max(32*i*(j+C(5-j,2))-max(0,i-8*(p-j))**2-min(p-1,4)*max(0,i-8*j)**2 for i in range(1,101)) for j in range(5))
    return v//256+1
@cache
def label(t,l,h,j):
    if l<0 or l>2*t or 2*h+l>(j-1)*t:return 10**7
    if t==0:return 0
    return min(C(w+v,3)+label(t-w,l-v*w,max(0,h-C(w,2)),j) for w in range(1,min(t,j)+1) for v in range(min(2,j-w)+1))
@cache
def groups(t,q,h,p,miss,slots,i=0,left=2):
    if slots>3*left or slots>t:return -10**7
    if not t:return -10**7 if h else 0
    ans=-10**7
    for x in range(1,min(q,t)+1):
        for r in range(1,min(x,p)+1):
            cost=r*(r==p)
            if cost>miss:continue
            b=min(x*(r-1),C(x,2),C(r,2)+min(2*(x-r),r*(r-1))+edge(x-r,max(3,r)))
            for use in range(1+int(slots>0 and left>0)):
                nxt=groups(t-x,x,max(0,h-i*x),p,miss-cost,max(0,slots-use*min(x,3,2+x-r)),i+1,left-use)
                ans=max(ans,b+nxt)
    return ans
@cache
def far(z,p,j,A):
    if A==0:return [(1,0,0,0,0)]
    out=[]
    for s in range(2,min(p,z)+1):
        u=C(s,2)
        n=z-s
        f=min(A-u,edge(n,max(j,s)))
        if u>A or A>u+f+2*n or A>edge(z,max(s,j)):continue
        neg=max(0,A-u-f-n,low(z,A)-C(s,3)-s*f//3)
        out.append((s,u,n,min(s,n+1),neg))
    return out
@cache
def farvalue(z,t,p,j,A,D,h):
    if not A:return min(D//2,(p-2)*h)
    if not any(A<=min(edge(z,i),C(i,2)+2*(z-i)+edge(z-i,i)) and D<=2*t+min(t,3)*(i-2)+6*(z-i) for i in range(2,min(z,max(p,j))+1)):return -10**7
    ans=-10**7
    for s,u,n,w,neg in far(z,p,j,A):
        for v in range(min(2,p-s,t)+1):
            a=A-u
            d=D-v*s
            H=h-C(v,2)
            if min(H,d)<0 or d>6*n+max(t-v,min(2*t,18) if not v else 0):continue
            g=min((w+4)*a//3+d//2,(w-2)*a//3+min(2*a,(w-1)*d//2)+min(d//2,w*H),(w+1)*a//3+C(w+1,2)*H)
            ans=max(ans,C(s+v,3)+g-neg-max(0,d-6*n-t+v))
    return ans
def layer(y,p,j,l,e,g,need):
    for t in range((l+1)//2,y+1):
        z=y-t
        q=min(t,g-p)
        if t and not q:continue
        top=((j-1)*t-l)//2
        bmax=groups(t,q,0,p,2*t-l,0)
        for A in range(min(e,edge(z,max(j,p)))+1):
            for D in range(max(0,e-A-bmax-top),min(e-A,z*min(6,2*q,t))+1):
                for h in range(max(0,e-A-D-bmax),min(e-A-D,top)+1):
                    b=e-A-D-h
                    inside=min(p*b//3,max(0,min(q,p)-2)*b//3+min(b,(p-2)*l//2))
                    neg=max(0,D-2*z,2*D-6*z)+label(t,l,h,j)
                    floor=need+neg-inside
                    P=min((p-2)*A//3+min((p-2)*D//2,D//2+2*A),(p+2)*A//3+min(D//2,(p-2)*h),(p*A+2*C(p-2,2)*h)//3+(p-2)*h)
                    if P-max(0,low(z,A)-(p-2)*A//3)<=floor:continue
                    if b>groups(t,q,h,p,2*t-l,(D+z-1)//z if z else 0):continue
                    if farvalue(z,t,p,j,A,D,h)>floor:yield (t,A,D,h)
@cache
def graph(g,p):
    if not g:return ((0,0),)
    vals=[]
    for r in range(1,min(p,g)+1):
        t=min(2*(g-r),r*(r-1))
        for e,b in graph(g-r,r):
            vals.append((e+C(r,2)+t,b+C(r,3)+min(e,t*(r-2)//2)))
    keep=[]
    for v in sorted(vals,reverse=True):
        if not keep or v[1]>keep[-1][1]:keep.append(v)
    return tuple(keep)
@cache
def external(n,p,j,e):
    if not e:return 0
    return max((C(s,3)+(s<p)*u+min(p,s+1)*(e-u)//3-neg for s,u,r,w,neg in far(n,p,j,e)),default=-10**7)
def exterior(g,m,p,j,E,need,profiles=graph):
    n=m-g
    for x,a in profiles(g,p):
        for e in range(max(0,E-x-3*n),min(E,edge(n,max(p,j)))+1):
            l=max(0,E-e-x)
            t=min(3*n,E-e)
            u=(p-2)*e//3
            v=a-max(0,l-n,2*l-3*n)
            if v+min(p*e//3,u+(p-2)*t//2)-max(0,low(n,e)-u)<=need:continue
            if v+external(n,p,j,e)>need:return True
    return False
def trial(m,p,j,minout,profiles=graph):
    y=m-p
    u=C(p,2)
    v=C(j,2)
    n=m-5
    S=m+10
    x=max(5*p,S)
    # first at x/5 and others at (5S-x)/20
    A=(4*x)**2+4*(5*S-x)**2
    B=(4*x)**3+4*(5*S-x)**3
    L=max(p,j)
    for E in range(max(u,v),min(edge(m,L),u+2*y+edge(y,L),v+2*(m-j)+edge(m-j,L))+1):
        W=400*(m+2*E)-A
        if n*W<=40000 or W<=400*(j-2)**2 or 4*E*E>m*(2*E*(p+j-7)+4*m*(m-1)):continue
        if (j-2)*n>=10 and (W-400*(j-2)**2)*(n-1)<=400*max(0,12-j)**2:continue
        # floor of strong strict threshold via directed irrational rounding
        R=10**8
        M=isqrt(W*R*R)+1 if W>=40000 else (200*R+isqrt((n-1)*(n*W-40000)*R*R))//n+1
        need=((B-8000*(m+6*E))*R-W*M)//(48000*R)
        pos=min((p-2)*E//3,((p-2)*(E-v)+m-j)//3)
        neg=max(C(j,3),low(m,E)-pos)
        if pos-neg<=need:continue
        for g in range(m-minout,p-1,-1):
            big=min(E,m*(p-1)//2)
            if g<2*p-1 and ((p-2)*big+((g+1)//2-2)*(E-big))//3-neg<=need:continue
            if profiles is None or exterior(g,m,p,j,E,need,profiles):
                yield E,g,need
                break
def run(start=20,end=65,need0=8):
    print([cut(i) for i in range(2,9)],flush=True)
    for m in range(start,end+1):
        for p in range(2,(m-need0 if m<=22 or start==23 else 7)+1):
            y=m-p
            for j in range(2,m-p+3):
                for E,g,need in trial(m,p,j,need0):
                    u=C(p,2)
                    for l in range(max(cut(p),E-u-edge(y,max(p,j))),min(2*y,E-u)+1):
                        e=E-u-l
                        if e and not any(C(s,2)<=e<=min(edge(y,max(s,j)),C(s,2)+2*(y-s)+edge(y-s,max(s,j))) and (p+s<=g or l<=4+2*(y-s)) and (5*(p+s)<=2*(m+10) or 6*(m-5)*(m+2*E)> (m-5)*(3*(p+s)**2+2*(m+10-p-s)**2)+600) for s in range(2,min(p,y)+1)):continue
                        fail=next(layer(y,p,j,l,e,g,need-C(p,3)),None)
                        assert fail is None,(m,p,j,E,g,need,l,e,fail)
if __name__=='__main__':run()
