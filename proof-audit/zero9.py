from omit import gap
from fractions import Fraction as F
T=[15,15,14,14,13]
for r,t in enumerate(T,16):assert gap(9,r,t-1)>=0
# minimum cost witnesses via growing tails
D={(a,a):a for a in range(1,101)}
delta=[0]
for z in range(1,21):
    delta.append([min([202]+[4*n-2*a for (n,a),v in D.items() if v>=t*z]) for t in T])
    E=D.copy()
    for (n,a),v in D.items():
        for b in range(1,101-n):
            if a==n and a+b<10:continue
            if a*b*min(a,b)>min(8,n)**2:E[n+b,b]=max(E.get((n+b,b),0),v+n+b)
    D=E
def line(end):
    return [min(delta[r+1-s][r-16] if s<=r else 0 for r in range(max(16,s-1),end+1)) for s in range(1,end+2)]
def proof(p,v,c,start,stop,end):
    D=line(end)
    print(D)
    def value(m):
        H=min(F(m,4),22) if p==14 else F(19)
        B=H+v-2*(p-2)
        K=p+B+v-2*(H-2)
        A=(p+B+v)*(p-2)-6-3*v+B*B/4+2*c
        assert K>0
        b=F(m,9)+3
        t=9*(b*b+B*b/2+c)**2/m-c*c-(8+4*v)*(m-1)
        return min(t+(1+v)*u*u-A*u+K*((s-j)*(p-2)+w*(p-3-w))+v*d
                   for s,d in enumerate(D,1) for u in range(max(9,s),min(m-1,(p-1)*s)+1)
                   for j,w in [divmod(u-s,p-2)])
    q=min((value(m),m) for m in range(max(start,10),stop+1))
    print(p,q)
    assert q[0]>=0
proof(14,72,46,9,150,20)
for i,m in enumerate([105,123,140,154]):proof(15+i,84+i*8,40 if i<2 else 60,m,253,17)
