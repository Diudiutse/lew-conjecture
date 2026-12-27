from fastpeel import *
@cache
def sizes(t,q,h,slots,i=0,left=2):
    if slots>min(t,3*left):return -10**6
    if t==0:return 0 if h<=0 else -10**6
    best=-10**6
    for n in range(1,min(q,t)+1):
        for k in range(min(n,slots,3)+1):
            if k and not left:continue
            best=max(best,C(n,2)-(n-3)*(k==3)+sizes(t-n,n,max(0,h-i*n),slots-k,i+1,left-(k>0)))
    return best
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
                    if b>sizes(t,cap,h,(D+z-1)//z if z else 0):continue
                    if farvalue(z,t,p,j,A,D,h)>goal:yield t,A,D,h

def cases(y,p,j,x,q,need,minimum):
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
            if bound>=10**7 or S==p and l>2*n+max(4,S):continue
            mixed=xcost(l,y,min(q,p-1,S))
            if S>q or S==p:mixed=min(mixed,e-C(S,2))
            if peel(y,S,j,p+y-minimum,e)+mixed-max(0,l-y)>bound:options.append((S,bound))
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
def verify(m,p,minimum=20):
    y=m-p
    count=0
    for j in range(2,y+3):
        print(p,j,count,flush=True)
        for E,g,need in trial(m,p,j,minimum,combine):
            x=E-C(p,2)
            big=min(E,m//p*C(p,2)+C(m%p,2))
            if ((p-2)*big+(min(p,(g+1)//2)-2)*(E-big))//3-C(j,3)<=need:continue
            for row in cases(y,p,j,x,g-p,need-C(p,3),minimum):
                if not permit(y,p,j,g,m-minimum,x,need,row):continue
                count+=1
                res=test(y,p,p,(j,x,g,need,row))
                assert res is None,(m,p,res)
    print(m,p,count,'ok',flush=True)
@cache
def tight(z,t,L,j,A,D,h,c2,c3,full,actual,g):
    if not A:return min(D//2,(L-2)*h)
    reserve=C(j,3)-1-3*(j-3) if actual and j>=5 and h<C(j-2,2) else 0
    ans=-10**7
    for s,u,n,w,neg in far(z,L,j,A):
        if full and n==0:continue
        for v in range(min(2,t,L-s)+1):
            top=min(s*c2,max(v*s+t-v,2*c3 if v==0 else 0))
            if D>n*c2+top or (not v and cut(s)>2*n+min(top,D)):continue
            d=D-s*v
            H=h-C(v,2)
            a=A-u
            if min(d,H)<0:continue
            pos=fill(a,min(a,edge(n,max(s,j))),d,H,min(w,max(n,g+1-s-v)),L)
            ans=max(ans,C(s+v,3)+pos-max(reserve,neg+max(0,d-c2*n-t+v)))
    return ans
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
    if inside+outer(z,t,hi,j,A,D,h,6,9,False)-neg<=need:return
    if inside+tight(z,t,hi,j,A,D,h,6,9,False,True,g)-neg<=need:return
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
            if tight(z,t,L,j,A,D,h,c2,c3,full,p==base,g)>goal:
                return data,I,J,u,c2,c3,F0,goal

if __name__=='__main__':
    contacts()
    for p in (10,11,13,14,15,12):verify(40,p,21)

