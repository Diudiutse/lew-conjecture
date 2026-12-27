from square import F,root,ceil,tail,loTab,cache,sqrt
spec=[(99,117,203),(100,117,215),(101,120,220),(103,120,220),(110,126,230),(123,136,240),(135,152,255)]+loTab[5:]
def propose(params):
    l,t,w,s,u,c,b,f,m,d,z,h,y,cross,keep=map(float,params)
    best=(float('inf'),0)
    for i in range(4,29):
        a=i/4
        if (1-b*sqrt(c))*a<=cross*t:continue
        r=d*a/(2*s*keep)
        H=min(f+m*a,h+(2*d*sqrt(z) if z>=r*r else d*r+2*s*keep*z/a))
        v=0
        for j in [l,t]:
            for q in [s,u]:
                A=w+q*(1-j)+j*H/2-y
                D=1-cross*j/a-b*sqrt(c)
                Z=sqrt(c)*(a+j-q)
                n=max(0,A/D)
                if b*n<Z:
                    Y=A+Z**2/(4*a)
                    E=D+Z*b/(2*a)
                    n=max(0,2*Y/(E+sqrt(max(0,E**2-b*b*Y/a))))
                v=max(v,n)
        best=min(best,(v,i))
    return F(best[1],4),F(int(best[0]*10**8)+2,10**8)
def band(K,goal,g,J,i,j):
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
        def iterate(w):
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
                corr=min(root(t*L/(s-x)),2*delta)
                for err,cost in [(R**2,c0*R/s),(a0+2*W*(1+2*corr/s),2*W*(1+corr/s)/s)]:
                    gap=s-J-e*cost/l
                    if gap>0:T=max(T,l*l*gap**2/(l*gap**2+e*err))
                assert T<=l
                if not T:break
            return v,T
        def part(low,high):
            j0=t*(1-low)
            w=min(W,j0*max(F(0),j0-e)/2+t*e*(3-2*low))
            v,T=iterate(w)
            z=t*high
            A2=min(z/(s-e-x),(z+2*e*(t-z)/(s-e-x))/(s-e))
            A=root(A2)
            U=root(A2*(2*t*e*A2+min(x*z,x*(x+e))))
            G=root(v*(1+min(A2,(x+2*e)/(s-e-x)))**2+min(z*z,x*(x+e)+z*e)+(root(2*t*e)+U)**2)
            I=min(A*U,x*A2)
            B=G/2+root((g*A)**2+g*I+G*G/4)-g*A
            den=(g-2*e)/root(g)-(A+B/(2*(g-e)))/k
            need=goal-2*t+p+(2 if l else 1)*e
            V=max(F(0),v+t*e-e*need/2-e*max(first,e))
            weight=min(2-T,2-2*T+4*(t-first)*e/(s-x))-min(1-T,e*need/g)
            if den>0 and need*den>root(2*V*weight)+B*V/(g*(g-e)*k):return 1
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
limits=[74,74,75,75,76,78,79,80,82,84,85,87,89,91,92,94,96,98,100,102,104,106,108,110,109,111,113,115,117]
if __name__=='__main__':
    for K in range(41,12,-1):
        g=1-F(1,K)
        tab=spec if K>=37 else [(100,117,203)]+loTab[1:] if K>=35 else loTab
        n=116 if K==41 else limits[K-13]-(4 if K>=37 else 3)
        for end,i,j in tab:
            J=F(end,100);band(K,F(n,K),g,J,i,j);g=J
        assert not g
