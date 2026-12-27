from range13 import *
import math
def exterior(k,r,n,d,infinite=False):
    c=n-d
    if not c:return [(n*unit,)+(0,)*(k-1)]
    l=min(k,c+1)
    factor=math.lcm(*range(1,l+1))
    W=factor*unit
    top=min(n*Q,d*Q+ceil(F(2*c*Q,d-c))) if infinite else head(r,n,d)
    H=top*(W//Q)
    B=(d*Q+(c*Q+isqrt(c*c*(c+8)*Q*Q)+2)//2)*(W//Q)
    a=[(n+C(i,2))*W for i in range(1,l+1)]
    cap=min([H]+[v//i for i,v in enumerate(a,1)]+[(v-d*W)//i for i,v in enumerate(a[1:],1)])
    knots={0,cap,*range(W,l*W,W)}
    for i,v in enumerate(a,1):
        for j in range(1,l+1):
            if i!=j:
                for line in (B,j*H):
                    assert (line-v)%(j-i)==0
                    knots.add((line-v)//(j-i))
    best=[]
    for q in sorted(knots):
        if not 0<=q<=cap:continue
        shift=min(v-i*q for i,v in enumerate(a,1))
        v=[0]+[min(i*H,i*q+shift,B) for i in range(1,l+1)]
        if any(all(i<=j for i,j in zip(v,u)) for u in best):continue
        best=[u for u in best if any(i>j for i,j in zip(u,v))]+[v]
    assert best
    return [tuple((j-i+factor-1)//factor for i,j in zip(v,v[1:]))+(0,)*(k-l) for v in best]

unit=W
def layer_bound(k,r,T,a):
    m=r-2
    q=[1+(k-1)**2//2]
    for i in range(2,m):
        u=(i-1)*(a-1)-sum((i-j-1)*x for j,x in enumerate(q,1))
        g=min(k-1,T-u//(m+1-i))
        if g<=0:break
        q.append(1+isqrt(g*g//(i*(i+1))))
    assert sum((m-j)*x for j,x in enumerate(q,1))>m*(a-1)
def high14(k,T,L,A):
    assert gap(k,14,T-1)>=0 and gap(k,15,L-1)>=0
    layer_bound(k,14,T,A)
    st=Counter()
    def left(t,h):
        b=max(k+1,t-h)
        a=max(A,t-2*h,(10*b+12+(k-1)**2//2)//12)
        D=min((a+b-7)//4,max(22,(t-3*h)//2-6))
        return sx(k,a,b,D)
    def rect(t,u,c,h):
        N=13+u+min(u//L,h+1) if u else 0
        X=left(t,h)
        if pay(k,14,X,red(k,t,t-c),N,12):st['red']+=1;return
        if c==h and (u==t or 2*c<t) and angle(k,14,X,t,exterior(k,14,t,t-c,t!=u),N,12):
            st['ext']+=1;return
        if u>t and u-t>=h-c:
            m=(u+t)//2
            rect(t,m,c,min(m-1,h))
            rect(m+1,u,c,h)
        else:
            assert h>c,(k,t,c)
            m=(c+h)//2
            rect(t,u,c,m);rect(max(t,m+2),u,m+1,h)
    X=sx(k,A,k+1,22)
    if k==13:
        assert angle(k,14,X,700,outercap(k,14,250,700),0,12)
        X=left(700,450)
    assert pay(k,14,X,red(k,700,620),0,12)
    rect(700,0,0,79)
    for c in range(25):rect(T,699,c,c)
    start=T
    while start<700:
        stop=min(699,2*start-1)
        rect(start,stop,25,stop-1)
        start=stop+1
    print(k,st,flush=True)
if __name__=='__main__':
    layers(10,19,26,11,4)
    estimates(14,[(22,82,26,30,25-F(50,58))])
    for args in zip(range(13,21),(28,32,35,38,42,46,49,53),(28,31,35,38,42,45,49,53),(82,94,108,122,137,153,171,188)):high14(*args)
