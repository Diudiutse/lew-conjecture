from quick import *
import brows18h
@cache
def floorA(k,h,T):
    u=1+(k-1)**2//2
    B=chain(k)
    v=(T-k+2)*(h-1)-1
    w=0
    for j in range(2,h):
        a=int(((j-1)**2*10**12)**(1/3))
        if a**3>(j-1)**2*10**12:a-=1
        assert a**3<=(j-1)**2*10**12
        w+=a
        l=isqrt(int(F(4*w**3,10**12)/(B-F(1,2*u))))-6*(j-1)+(2*j-1)*u
        v=min(v,l//(2*h) if j==h-1 else (l+(2*h-1-2*j)*(T-k+2))//(2*j+1))
    assert 9<=3*v<=4*B*u*u-u
    return v+1
@cache
def wide3(k,a,b,D,J):
    return [(x[::-1],(a+b)*W) for x in links(k,a,b,D,J)]
def run18(k,T,L):
    st=Counter()
    assert gap(k,18,T-1)>=0 and gap(k,19,L-1)>=0
    assert chain(k)*70**2<216 and chain(k)*55**2<125
    def params(t,H,d0=1):
        u=1+(k-1)**2//2
        h=11 if k<=16 and t>=90 else 16
        d=max(d0,t-H)
        a=max(t-2*H,floorA(k,h,t),min(d+level(k,h-4,t,18),2*d-H-2))
        b=max(k+1,d,1+(4*(a+t)+5*k*k)//(8*k-4))
        a=max(a,((h-2)*b+u+h-1)//h)
        z=max(min(level(k,h-2,t,18),(max(2*u,b+u-9)+2)//3),min(d-H,(a-H+1)//2),min(d,u-H,a-k+1) if d>=k else 0)
        return a,b,z,min((a+b-7)//4,(a-28)//2,z-7)
    def box(t,U,c,H,wide=False):
        N=17+U+min(H+1,U//L) if U else 0
        def solve(args,Y=None,extra=False):
            a,b,z,D=args
            X=sx(k,a,b,D)
            def fits(X):
                return bool(X) and (pay(k,18,X,red(k,t,t-c),N,16) if Y is None else angle(k,18,X,t,Y,N,16))
            if fits(X):return 'ordinary'
            if k<=16:
                j=min(D//2-3,max([-3]+[v for l,m,w,x,v in brows18h.ROWS if a>=l and t-H>=m and H<=w and z>=x]))
                if j>0 and fits(wide3(k,a,b,D,j)):return 'third'
                if t>c>=51 and a>=129 and z>=47 and (extra or t-H>=60) and t>=C(k,2)+20 and fits(wide3(k,a,b,D,18)):
                    V=[x for x,_ in sx(k,c,t-c,17)]
                    if angle(k,18,X,t,V,N,16):return 'outside'
        args=params(t,H)
        u=800 if wide else 2*t//5
        result=solve(args)
        if not result and 2*(t-1)>=k*k and c>=51 and u>=60:
            if solve(params(t,H,u),None,True) and solve(args,wide_cap(k,t,u)):result='split'
        if not result and c==H and (U==t or t>2*c):
            result=solve(args,exterior(k,18,t,t-c,U!=t))
        if result:st[result]+=1;return
        if U>t and U-t>=H-c:
            m=(t+U)//2
            box(t,m,c,min(m-1,H));box(m+1,U,c,H)
        else:
            assert H>c and not wide,(k,t,c,args)
            m=(H+c)//2
            box(t,U,c,m);box(max(t,m+2),U,m+1,H)
    P=11 if k<=16 else 0
    box(2200,0,140,2200,True)
    box(2200,0,P,139)
    for start,end,c in [(T,89,0),(90,2199,P)]:
        edge=25 if start<90 else 51
        for i in range(c,edge):box(start,end,i,i)
        c=edge
        start=max(start,c+1)
        while start<=end:
            stop=min(end,start+start//4)
            box(start,stop,c,stop-1)
            start=stop+1
    print(k,st,flush=True)
if __name__=='__main__':
    for k,t,l in zip(range(13,25),(27,31,34,37,41,45,48,52,56,60,64,68),(27,30,34,37,41,44,48,52,56,60,63,67)):
        run18(k,t,l)
        links.cache_clear()
        wide3.cache_clear()

