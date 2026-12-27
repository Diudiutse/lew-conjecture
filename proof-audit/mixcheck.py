from mixture import net,row
from balanced import table
from paired import improve as adjust,two
from couple import *
from component import floorcost
def band(K,goal,g,J,i,j,cap,pl,ph,mu=F(0),ql=F(0),qh=F(1)):
    cross=2*ph-mu*ql;keep=1-mu
    e=F(1,K);k=root(F(K),0); target=(1-e)/2
    assert g>=1-e and (not J or g<J) and j>=100
    shift=3 if K==13 or (K==16 and cap==32 and g>=1) else 4
    def P(x):return min(K*j//100,K+max(0,int(K*x)-shift))
    def box(l,t,p,x,first,largest,pl,ph,final=False,b0=F(0),b1=F(1),kind=0):
        cross=2*ph
        s=(1+P(l))*e;u=max(P(t)+1,P(t+e))*e
        if goal-2*t+p+2*e<=0 and (l<t or p<x):return 0
        precise=True
        cutoff=(2 if precise else 4)*e
        keep=F(1,3) if x>=cutoff else F(1)


        if s<=x+3*e:return 0
        W=min(x*largest,t*max(F(0),t-e))/2
        dx=min(x,largest-e)
        if largest>e:
            copies,rest=divmod(int(K*x),int(K*largest)-1)
            W=min(W,(copies*largest*(largest-e)+rest*(rest+1)*e**2)/2)
        if kind==1:W=min(W,(t-e)*(t-2*e)/2+e**2)
        if kind==4 and t>=6*e:W=min(W,(t-e)*(t-2*e)/2+2*e**2)
        if kind==5 and b0*t>3*e:return 1
        b=tail(s,u,t,K)/k/(s-e)
        delta=max(F(0),t-e)
        avg=min(x,2*W/l) if l else x
        per=avg*x+2*e*(delta-avg)
        if largest>e:per=min(per,(copies*largest*(largest-e)**2+rest**2*(rest+1)*e**3)/l+2*e*(delta-avg))
        D=min(delta+delta**2/s,avg+per/s)
        L=min(delta*(delta+u),avg*u+per)
        r=root((x+e)*e)/s
        rr=root(avg*e)/s
        coeff=(1+rr/2)/k
        spread=D+avg/3
        bias=avg*e/s
        alt=(2*root(spread)+rr*root(D))/k+bias
        if 2*dx<=s:
            spread=min(spread,avg+per/s-avg/9)
            if 5*dx<=2*s:
                spread=min(spread,(F(151,200) if 10*dx<=3*s else F(5,6))*avg+2*e*(delta-avg)/s)
        for limit,factor in table:
            if dx<=limit*s:
                spread=min(spread,factor*avg+2*e*(delta-avg)/s)
                break
        if kind==2:spread=x/2
        @cache
        def iterate(w,low,forest):
            v=None;T=F(0)
            for _ in range(5):
                y=2*root(1-T/t) if t else F(2)
                M=min(1+1/(2*s*k),y+r)
                f=(min(1,y+2*r)*root(x)+2*M*root(D))/k
                m=M*M*e/(2*s*keep)
                if alt<f:f,m=alt,(1+rr/2)**2*e/(2*s*keep)
                c=min(F(1),1-T+2*W*e/s**2)
                joint=kind==2 or 4*dx<=3*s
                a,V=propose((l,t,w,s,u,c,b,f,m,1/k if joint else coeff,spread,0 if joint else bias,target,cross,keep))
                weight=max(root(K*spread),a/(2*s*keep))
                if joint and weight>K*(s/2 if kind==2 or 5*dx<=3*s else min(s-dx,s/2)):
                    joint=False
                    a,V=propose((l,t,w,s,u,c,b,f,m,coeff,D+avg/3,bias,target,cross,keep))
                assert a>F(1,12) and (1-b*root(c))*a>cross*t and V>0
                rad=coeff*a/(2*s*keep)
                old=D+avg/3
                H=f+m*a if mu else min(f+m*a,bias+(2*coeff*root(old) if old>=rad*rad else coeff*rad+2*s*keep*old/a))
                if joint:
                    assert weight<=K*(s/2 if kind==2 or 5*dx<=3*s else min(s-dx,s/2)) and weight>=a/(2*s*keep)
                    H=min(H,weight/K+spread/weight)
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
                gram=max(gram,s-root(w if forest else 2*w))
                mass=min(t*min(1,2*ph/keep)*v,(t*(1-low)+x+2*e)*v+t*low*(cap+2)*e**2)
                corr=min(root(t*L/gram),2*delta)
                err0=(mass+t*L)/gram+2*W*(1+2*corr/s)
                if t==l and p==x and 2*gram>=s:
                    if x>=2*e:mass=min(mass,3*(1-pl)*t*v)
                    err0=min(err0,(mass+2*e*t*(delta-avg))/gram+2*W*max(s/gram,1+2*corr/s))
                for err,cost in [(R**2,c0*R/s),(err0,2*W*(1+corr/s)/s)]:
                    gap=s-J-e*cost/l
                    if gap>0:T=max(T,l*l*gap**2/(l*gap**2+e*err))
                assert T<=l
                if not T:break
            return v,T
        def test(low,high,zz=0,hi=None):
            j0=t*(1-low)
            w=min(W,j0*max(F(0),j0-e)/2+t*e*(2-low))
            if hi!=None:w=min(w,x*e+hi*(hi+1)*e**2/2)
            if kind==2:w=F(0)
            if kind in (1,4,5) and low==1:w=min(w,(K*t-2)*e**2)
            v,T=iterate(w,low,hi==0)
            v=int(v*K*K)*e**2
            if not v:return 1
            if t==l and p==x:
                if t==2*e and x==e:
                    lim=two(K,int(K*s))
                    if lim and 4*ph*v*K*K<4*lim+1:return 1
                if 2*ph*t*K*v*K*K<floorcost(K,int(K*t),int(K*x)):return 1
                if goal-2*t+p+2*e<=0:return 0
            z=t*high
            A2=min(z/(s-e-dx),(z+2*e*(t-z)/(s-e-dx))/(s-e))
            A=root(A2)
            U=root(A2*(2*t*e*A2+min(dx*z,x*(x+e))))
            y=min(z,x+e)
            G=root(v*(1+min(A2,(x+2*e)/(s-e-dx)))**2+2*t*e+max(F(0),y*y-2*e*y)+U*U+min(2*root(2*t*e)*U,4*t*e*A2))
            I=min(A*U,dx*A2)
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
                        V=min(V,v*(1-3*pl/4+min(1,1-low+e/l)/4)+R)
                        free=t*(1-low**2)-e*(1-low)
                        if t==l and t-p==e:
                            free=min(free,(1-low)*(t*(1-low)+5*e))
                            if low*t>=3*e:V=min(V,v*(1-pl/(2*(1-low/3)))-e*need/2)
                        if l==t and x==p and low==high and low:
                            rem=t*(1-low)
                            err=max(0,18*t*low/(cap-2)-8*e)
                            free=min(free,(rem*(rem+5*e+err)+2*e*min(rem,t-x-e))/t)
                        for a in range(1,8):
                            V=min(V,v*(1-3*pl/4+(a+1)*e/(8*l))+R+(cap-2)*free*e/(8*a))
                        lead=max(first,low*l)
                        if t==l and lead>=3*e and low*t>=3*e:
                            start1=e+(lead-e)*2*lead/(3*t-lead)
                            V=min(V,v*(1-pl/(2*(1-low/3)))+(t-start1)*e-e*need/2)
                        if l==t and p==x and largest>e:
                            mass=t-x*min(F(1,2),largest/(3*(largest-e)))
                            start2=e+2*max(lead*(lead-e),e*(t*t/(t-x)-t))/(3*mass)
                            V=min(V,v*(1-pl*t/(2*mass))+(t-start2)*e-e*need/2)
                        j1=int(sqrt(float((cap-2)*(K*t-1)*e*l/v)))
                        for a in {max(1,j1),j1+1,1,2,3}:
                            gain=v*(pl-(a+1)*e/(2*l))/4-(cap-2)*(K*t-1)*e**2/(8*a)
                            if precise:gain=(gain+(cap-11)*(t-start)*e/(8*a))*min(F(1),F(8*a,cap-11))
                            V=min(V,v*(1-pl/2)+R-gain)
                if kind==3:V=min(V,v*(1-pl*t/(t+e))-e*need/2)
                if kind in (1,4,5):
                    V=min(V,v-(6*pl*t*v-cap*e**3)/(2*(4*t-2*e))-e*need/2)
                    bound=(4*t-(3 if low==1 else 1)*e)/3
                    V=min(V,v*(1-pl*t/bound)-e*need/2)
                if t==l==2*p==2*x and largest==2*e and p>=2*e:
                    base=(lead**2+2*e*(t-lead))/t
                    V=min(V,v*(1-2*pl/3)+(t-base)*e-e*need/2)
                if final:
                    assert t==l and x==p and largest==first
                    saved=adjust(K,int(t*K),int(x*K),int(first*K),int(s*K),int(v*K*K),ceil(low*t*K),pl,cap)
                    V=min(V,v-e*need/2-F(saved,2*K*K))
                V=max(0,V)
            assert need>0
            weight=LS-min(1-T,e*need/g)
            if den>0 and need*den>root(2*V*weight)+B*V/(g*(g-e)*k):return 1
            if K<39:
                only=V
                wc=(g-2*e-e*G*G/(4*g*g))/root(g)
                D=(1+e*min(A2,(x+e)/(s-e-dx))/g)*root(2*V/need)
                Q=root(e*(A2+2*I/g+G*G/g**2))
                if l==t and p==x and K*(t-2*x)+max(0,K*first-2)>=1:
                    seen=(K-1)**2//2+1-2*(K*t-1)
                    gain=seen-2*(K*t-1)
                    if K*(t-2*x)+max(0,K*first-2)>=2 and v*K*K<2*seen-9:
                        gain=2*seen-cap+2-2*(K*t-2)
                    if t*K>=3:
                        h=int(t*K);Y=int(v*K*K)
                        def extra(l):
                            n=(K-1)**2//2+1-2*(l-1)
                            R=pl*h*Y-n-(h-l)*(Y-n+9)-(l-1)*(cap-2)
                            return max(0,R/(l-1)) if l>1 else (0 if R<=0 else 2*Y)
                        gain=max(gain,seen+min(extra(i) for i in range(1,h+1)))
                    only=max(0,v-e*need/2-gain*e**2/2)
                    if K*(t-2*x)+max(0,K*first-2)>=2 and v*K*K<2*seen+2*K*t-9:
                        only=min(only,max(0,v-e*need/2-(2*seen-cap+2)*e**2/2))
                    altD=(1+e*min(A2,(x+e)/(s-e-dx))/g)*root(2*only/need)
                    value=altD**2+Q**2
                    if wc>0 and (wc**2>value or (4*(e/g)**2*value<=g-e and wc**2>(1-e/g)*value)):return 1
                best=min(only,V)
                dStar=int(2*K*best/need)
                square=dStar*e*(1+e*min(A2,(x+e)/(s-e-dx))/g)**2+Q**2
                if wc>0 and (wc**2>square or (4*(e/g)**2*square<=g-e and wc**2>(1-e/g)*square)):return 1
                if g*K<=15 and 64*square*(e/g)**2<=g-e:
                    wmean=(g-2*e-5*e*G*G/(32*g*g))/root(g)
                    if wmean>0 and wmean**2>(1-e/g)*square:return 1
                if wc>0 and wc**2>D*D+Q*Q:return 1
                if wc>0 and 4*(e/g)**2*(D*D+Q*Q)<=g-e and wc**2>(1-e/g)*(D*D+Q*Q):return 1
                if l==t and x==p:
                    if final:
                        assert first==largest
                        upper=net(K,int(t*K),int(x*K),int(first*K),int(v*K*K),pl,cap,need*K)
                        best=min(best,F(upper,2*K*K))
                    if row(K,g,s,t,x,dx,v,high,best,need,kind,pl,cap):return 1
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
            if kind in (1,2,3) and test(low,high,0,0):return 1
            if kind==5:
                if test(low,high,int(K*t)-2,int(K*t)-2):return 1
            elif kind==4:
                if all(test(low,high,z,z) for z in range(1,int(K*x))):return 1
            elif kind==0 and l==t and p==x and x>e:
                def losses(a,b):
                    if test(low,high,a,b):return 1
                    if a==b:return 0
                    m=(a+b)//2
                    return losses(a,m) and losses(m+1,b)
                if losses(0,int(K*x)-1):return 1
            if t==l:
                if not t:return 0
                y,z=ceil(t*K*low),int(t*K*high)
                if y>=z:
                    if final and not kind and t==x+e and t>=4*e and all(box(l,t,p,x,first,largest,pl,ph,True,low,high,jj) for jj in ((1,2,3,4,5) if t>=6*e else (1,2,3,4))):return 1
                    if kind or not final or ph-pl<=F(1,32768):return 0
                    mid=(pl+ph)/2
                    return box(l,t,p,x,first,largest,pl,mid,True,low,high) and box(l,t,p,x,first,largest,mid,ph,True,low,high)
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
        return part(b0,b1)
    def visit(L,H,A,B):
        B=min(B,max(0,H-1))
        if A>B:return 0
        m=ceil(F(H,H-A))
        result=box(L*e,H*e,A*e,B*e,m*e,(B+1)*e,pl,ph)
        if result:return result
        if L==H and A==B:
            count=0
            for a in range(m,B+2):
                n=box(L*e,H*e,A*e,B*e,a*e,a*e,pl,ph,True)
                assert n,(K,goal,g,J,L,A,a,pl,ph)
                count+=n
            return count
        if 2*(H-L)>=B-A:
            M=(L+H)//2
            return visit(L,M,A,B)+visit(M+1,H,A,B)
        M=(A+B)//2
        return visit(L,H,A,M)+visit(L,H,M+1,B)
    print(K,goal,g,J,i,j,pl,ph,visit(1,K,0,K-1),flush=True)
tab26=[(99,110,205),(100,115,202),(101,115,207),(103,115,210),(110,115,205),(123,122,213),(135,133,226),(150,145,248),(175,150,251),(200,167,262),(0,193,260)]
def run(K,n,cap):
    g=1-F(1,K)
    tab=[(97,108,210)]+tab26[:]
    tab[4]=(103,108,210)
    for ix,(end,i,j) in enumerate(tab):
        J=F(end,100)
        count=6 if ix<4 else 3
        for a in range(count):band(K,F(n,K),g,J,100,j,cap,F(a,count),F(a+1,count))
        g=J
    assert not g
if __name__=='__main__':
    run(21,37,41)



