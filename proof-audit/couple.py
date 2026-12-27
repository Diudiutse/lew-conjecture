from average import *
def band(K,goal,g,J,i,j,cap):
    e=F(1,K);k=root(F(K),0); target=(1-e)/2
    assert g>=1-e and (J>g or not J) and 1+2*e<=F(i,100)<=F(j,100)
    def P(x):return int(K*(i+(j-i)*min(1,max(0,(10*x-1)/9)))*F(1,100))
    def box(l,t,p,x,first,largest):
        s=(1+P(l))*e;u=max(P(t)+1,P(t+e))*e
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
                m=M*M*e/(2*s)
                if alt<f:f,m=alt,(1+rr/2)**2*e/(2*s)
                c=min(F(1),1-T+2*W*e/s**2)
                a,V=propose((l,t,w,s,u,c,b,f,m,coeff,spread,bias,target,2,1))
                assert a>F(1,12) and (1-b*root(c))*a>2*t and V>0
                rad=coeff*a/(2*s)
                H=min(f+m*a,bias+(2*coeff*root(spread) if spread>=rad*rad else coeff*rad+2*s*spread/a))
                for z in (l,t):
                    for q in (s,u):
                        X=a+z-q
                        fee=b*root(c)*V+max(F(0),root(c)*X-b*V)**2/(4*a)
                        assert fee+w+q*(1-z)+z*H/2-(1-2*z/a)*V<target
                if v!=None and v<=V:break
                v=V
                if not J or s<=J or not l:break
                a0=t*(v+L)/(s-x)
                c0=root(2*W)
                R=root(a0)+c0
                T=max(T,l-e*(R/(s-J))**2)
                gram=s-min(x,t*(1-low)+e)
                mass=min(t*v,(t*(1-low)+x+2*e)*v+t*low*(cap+2)*e**2)
                corr=min(root(t*L/gram),2*delta)
                for err,cost in [(R**2,c0*R/s),((mass+t*L)/gram+2*W*(1+2*corr/s),2*W*(1+corr/s)/s)]:
                    gap=s-J-e*cost/l
                    if gap>0:T=max(T,l*l*gap**2/(l*gap**2+e*err))
                assert T<=l
                if not T:break
            return v,T
        def part(low,high):
            j0=t*(1-low)
            w=min(W,j0*max(F(0),j0-e)/2+t*e*(2-low))
            v,T=iterate(w,low)
            z=t*high
            A2=min(z/(s-e-x),(z+2*e*(t-z)/(s-e-x))/(s-e))
            A=root(A2)
            U=root(A2*(2*t*e*A2+min(x*z,x*(x+e))))
            y=min(z,x+e)
            G=root(v*(1+min(A2,(x+2*e)/(s-e-x)))**2+2*t*e+max(F(0),y*y-2*e*y)+U*U+min(2*root(2*t*e)*U,4*t*e*A2))
            I=min(A*U,x*A2)
            B=G/2+root((g*A)**2+g*I+G*G/4)-g*A
            den=(g-2*e)/root(g)-(A+B/(2*(g-e)))/k
            need=goal-2*t+p+(2 if l else 1)*e
            start=max(first,l*low)
            V=max(F(0),v+t*e-e*need/2-e*max(start,e))
            LS=min(2-T,2-2*T+4*(t-start)*e/(s-x))
            weight=LS-min(1-T,e*need/g)
            if den>0 and need*den>root(2*V*weight)+B*V/(g*(g-e)*k):return 1
            if K<39:
                wc=(g-2*e-e*G*G/(4*g*g))/root(g)
                D=(1+e*A2/g)*root(2*V/need)
                Q=root(e*(A2+2*I/g+G*G/g**2))
                if wc>0 and wc**2>D*D+Q*Q:return 1
                z0=LS/need-e/g
                if wc>0 and 0<z0<1:
                    p0,p1=root(z0),root(1-z0)
                    slope=(D/p0-Q/p1)/2
                    if slope>=0 and (D*p0+Q*p1+Q/p1)/2+slope*z0+max(0,slope*e/g-root(g,0)/4)<wc:return 1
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
newtable=[(99,115,202),(100,117,215),(101,117,207),(103,120,220),(110,120,218)]+spec[5:]
upper=[65,65,66,66,67,69,70,70,72,74,75,77,78,80,81,83,85,87,89,91,93,95,96,98,97,96,105]
def params(K):
    tab=loTab
    if K>=35:tab=newtable
    elif K==16:tab=[(96,120,220)]+loTab
    elif K in (13,14,15,17):tab=[(100,*{13:(126,230),14:(124,217),15:(132,240),17:(120,220)}[K])]+loTab[1:]
    return tab
if __name__=='__main__':
    for K in range(39,12,-1):
        g=1-F(1,K)
        cap=limits[K-13]-(5 if K>=37 else 4)
        for end,i,j in params(K):
            J=F(end,100);band(K,F(upper[K-13]+1,K),g,J,i,j,cap);g=J
        assert not g
