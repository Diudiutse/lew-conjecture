from couple import *
def band(K,goal,g,J,i,j,cap,pl,ph,mu=F(0),ql=F(0),qh=F(1)):
    cross=2*ph-mu*ql;keep=1-mu
    e=F(1,K);k=root(F(K),0); target=(1-e)/2
    assert g>=1-e and (J>g or not J) and 1+2*e<=F(i,100)<=F(j,100)
    def P(x):
        if g<F(11,10) and cap<48:return min(K*j//100,int(i*K/100)+max(0,int(K*x)-7))
        if g<F(11,10) and cap==48:return int(K*(i+(j-i)*min(1,max(0,(5*x-1)/4)))*F(1,100))
        return int(K*(i+(j-i)*min(1,max(0,(10*x-1)/9)))*F(1,100))
    def box(l,t,p,x,first,largest):
        s=(1+P(l))*e;u=max(P(t)+1,P(t+e))*e
        if not l and t==1 and cap<48:return 0
        if cap==46 and t==1 and not p and (l<t or x):return 0
        precise=True
        cutoff=(2 if precise else 4)*e
        keep=F(1,3) if x>=cutoff else F(1)
        if not t and i==100+200*e:s=u=1+2*e
        if not t and K==24 and cap<=48:s=u=P(e)*e
        assert s>x+3*e
        W=min(x*largest,t*max(F(0),t-e))/2
        b=tail(s,u,t,K)/k/(s-e)
        delta=max(F(0),t-e)
        avg=min(x,2*W/l) if l else x
        per=avg*x+2*e*(delta-avg)
        D=min(delta+delta**2/s,avg+per/s)
        L=min(delta*(delta+u),avg*u+per)
        r=root((x+e)*e)/s
        rr=root(avg*e)/s
        coeff=(1+rr/2)/k
        spread=D+avg/3
        bias=avg*e/s
        alt=(2*root(spread)+rr*root(D))/k+bias
        @cache
        def iterate(w,low):
            v=None;T=F(0)
            for _ in range(5):
                y=2*root(1-T/t) if t else F(2)
                M=min(1+1/(2*s*k),y+r)
                f=(min(1,y+2*r)*root(x)+2*M*root(D))/k
                m=M*M*e/(2*s*keep)
                if alt<f:f,m=alt,(1+rr/2)**2*e/(2*s*keep)
                c=min(F(1),1-T+2*W*e/s**2)
                a,V=propose((l,t,w,s,u,c,b,f,m,coeff,spread,1000 if mu else bias,target,cross,keep))
                assert a>F(1,12) and (1-b*root(c))*a>cross*t and V>0
                rad=coeff*a/(2*s*keep)
                H=f+m*a if mu else min(f+m*a,bias+(2*coeff*root(spread) if spread>=rad*rad else coeff*rad+2*s*keep*spread/a))
                for z in (l,t):
                    for q in (s,u):
                        X=a+z-q
                        fee=b*root(c)*V+max(F(0),root(c)*X-b*V)**2/(4*a)
                        assert fee+w+q*(1-z)+z*H/2-(1-cross*z/a)*V<target
                if v!=None and v<=V:break
                v=ceil(V*K*K)*e**2 if V*K*K==int(V*K*K) else int(V*K*K)*e**2+F(1,10**10)
                if not J or s<=J or not l:break
                a0=t*(v+L)/(s-x)
                c0=root(2*W)
                R=root(a0)+c0
                T=max(T,l-e*(R/(s-J))**2)
                gram=s-min(x,t*(1-low)+e)
                mass=min(t*min(1,2*ph/keep)*v,(t*(1-low)+x+2*e)*v+t*low*(cap+2)*e**2)
                corr=min(root(t*L/gram),2*delta)
                for err,cost in [(R**2,c0*R/s),((mass+t*L)/gram+2*W*(1+2*corr/s),2*W*(1+corr/s)/s)]:
                    gap=s-J-e*cost/l
                    if gap>0:T=max(T,l*l*gap**2/(l*gap**2+e*err))
                assert T<=l
                if not T:break
            return v,T
        def test(low,high,zz=0,hi=None):
            j0=t*(1-low)
            w=min(W,j0*max(F(0),j0-e)/2+t*e*(2-low))
            if hi!=None:w=min(w,x*e+hi*e*(2*x-(hi+1)*e)/2)
            v,T=iterate(w,low)
            v=int(v*K*K)*e**2
            if not v:return 1
            if K==24 and l and cap<=48:
                if 2*ph*v*K*K<(1+keep)*max(0,1-2*x/l)*(265-2*(K*t-1)):return 1
                if cap==46 and t==l==2*e and 2*ph*v*K*K<218:return 1
                if cap==46 and t==1 and not p:return 0
            z=t*high
            A2=min(z/(s-e-x),(z+2*e*(t-z)/(s-e-x))/(s-e))
            A=root(A2)
            U=root(A2*(2*t*e*A2+min(x*z,x*(x+e))))
            y=min(z,x+e)
            G=root(v*(1+min(A2,(x+2*e)/(s-e-x)))**2+2*t*e+max(F(0),y*y-2*e*y)+U*U+min(2*root(2*t*e)*U,4*t*e*A2))
            I=min(A*U,x*A2)
            B=G/2+root((g*A)**2+g*I+G*G/4)-g*A
            den=(g-2*e)/root(g)-(A+B/(2*(g-e)))/k
            need=zz*e+goal-2*t+p+(2 if l else 1)*e
            start=max(first,l*low)
            V=max(F(0),v+t*e-e*need/2-e*max(start,e))
            LS=min(2-T,2-2*T+4*(t-start)*e/(s-x))
            if pl:
                if not t:return 1
                lead=start
                start=max(e+lead*max(0,lead-e)/t,e*t/(t-p))
                assert e<=start<=t
                LS=min(2-T,2-2*T+4*(t-start)*e/(s-x))
                R=(t-start)*e-e*need/2
                V=v*(1-pl/2)+R
                if l:
                    extra=max(0,pl**2-pl*e/l-2*W/l**2)
                    V=min(V,v*(1-(pl+extra)/2)+R+(cap-2)*e**2/2)
                    for a in range(1,5):
                        err=max(cap-2,9*(K*t-1)/(2*a))*e**2
                        V=min(V,v*(1-pl+(x+(a+1)*e/2)/(2*l))+R+err/2)
                        if precise and l==t and p==x:
                            n=K*(t-x)
                            h=K*t
                            err=max(n*(cap-2)*e**2,(a+1)*v/2+max((n-1)*(cap-2),9*n*(n-1)/(2*a))*e**2)
                            V=min(V,v*(1-pl+x/(2*t))+R+err/(2*h))
                    if p>=cutoff:
                        j1=int(sqrt(float((cap-2)*(K*t-1)*e*l/v)))
                        for a in {max(1,j1),j1+1,1,2,3}:
                            gain=v*(pl-(a+1)*e/(2*l))/4-(cap-2)*(K*t-1)*e**2/(8*a)
                            if precise:gain=(gain+(cap-11)*(t-start)*e/(8*a))*min(F(1),F(8*a,cap-11))
                            V=min(V,v*(1-pl/2)+R-gain)
                V=max(0,V)
            if not t:
                V=max(0,V-(42 if cap<48 else K-1)*e**2/2)
                if cap==46 and v*K*K>=465:
                    V=max(V-5*e**2/2,442*e**2-e*need/2,0)
            assert need>0
            weight=LS-min(1-T,e*need/g)
            if den>0 and need*den>root(2*V*weight)+B*V/(g*(g-e)*k):return 1
            if K<39:
                wc=(g-2*e-e*G*G/(4*g*g))/root(g)
                D=(1+e*min(A2,(x+e)/(s-e-x))/g)*root(2*V/need)
                Q=root(e*(A2+2*I/g+G*G/g**2))
                if wc>0 and wc**2>D*D+Q*Q:return 1
                z0=LS/need-e/g
                if wc>0 and 0<z0<1-e/g:
                    p0,p1=root(z0),root(1-z0-e/g)
                    slope=(D/p0-Q/p1)/2
                    if slope>=0 and (D*p0+Q*p1+Q*(1-e/g)/p1)/2+slope*z0+max(0,D*e/(2*p0*g)-root(g,0)/4)<wc:return 1
            return 0
        def part(low,high):
            if t==l and l:
                low=ceil(t*K*low)/(t*K);high=int(t*K*high)/(t*K)
                if low>high:return 1
            if test(low,high):return 1
            if l==t and p==x and x>e:
                def losses(a,b):
                    if test(low,high,a,b):return 1
                    if a==b:return 0
                    m=(a+b)//2
                    return losses(a,m) and losses(m+1,b)
                if losses(0,int(K*x)-1):return 1
            if t==l:
                if not t:return 0
                y,z=ceil(t*K*low),int(t*K*high)
                if y>=z:return 0
                mid=(y+z)//2
                end=mid/(t*K);start=(mid+1)/(t*K)
            else:
                if high-low<=t-l:return 0
                start=end=(low+high)/2
            a=part(low,end)
            if a:
                b=part(start,high)
                if b:return a+b
            return 0
        return part(F(0),F(int(t>0)))
    def visit(L,H,A,B):
        B=min(B,max(0,H-1))
        if A>B:return 0
        m=ceil(F(H,H-A)) if L else 0
        result=box(L*e,H*e,A*e,B*e,m*e,(B+1)*e)
        if result:return result
        if L==H and A==B:
            count=0
            for a in range(m,B+2):
                n=box(L*e,H*e,A*e,B*e,a*e,a*e)
                assert n,(K,goal,g,J,L,A,a)
                count+=n
            return count
        if 2*(H-L)>=B-A:
            M=(L+H)//2
            return visit(L,M,A,B)+visit(M+1,H,A,B)
        M=(A+B)//2
        return visit(L,H,A,M)+visit(L,H,M+1,B)
    print(K,goal,g,J,i,j,visit(0,K,0,K-1),flush=True)
tab26=[(99,110,205),(100,115,202),(101,115,207),(103,115,210),(110,115,205),(123,122,213),(135,133,226),(150,145,248),(175,150,251),(200,167,262),(0,193,260)]
def run(n):
    K=25 if n==50 else 24
    g=1-F(1,K)
    tab=[(97,108,210)]+tab26[:]
    for a in range(5):tab[a]=(tab[a][0],100+F(200,K),tab[a][2])
    if n==46:tab[8]=(150,138,248)
    for ix,(end,i,j) in enumerate(tab):
        J=F(end,100)
        def test(l,h):
            try:band(K,F(n,K),g,J,i,j,n,l,h)
            except AssertionError as err:
                if not err.args or h-l<=F(1,512):raise
                test(l,(l+h)/2);test((l+h)/2,h)
        count=32 if ix<3 else 16 if ix<=4 else 12 if ix<=6 else 8
        for a in range(count):test(F(a,count),F(a+1,count))
        g=J
    assert not g
if __name__=='__main__':run(50)
