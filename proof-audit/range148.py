from range136 import *
from pathlib import Path
import ast, functools
def rows(file):
    return {i.targets[0].id:ast.literal_eval(i.value) for i in ast.parse((Path('../research')/file).read_text('utf-8-sig')).body if isinstance(i,ast.Assign) and isinstance(i.targets[0],ast.Name) and i.targets[0].id in ('GAPS','WINDOW')}
data=rows('link_eighth_low.py')
gaps,windows=data['GAPS'],data['WINDOW']
def check():
    assert gap(8,14,12)>=0 and gap(8,15,12)>=0
    for h,t,u in [(7,13,14),(9,13,18),(9,15,19),(10,20,22)]:layers(8,t,u,h,15-h)
    for A,z,b,D in gaps:
        if D<=35:
            e=z-1-F(2*(z-1),122-z)
            assert 135/(120-e)+F(240,76*29)<=e-D
        else:assert z>=D+7 and A>=2*D+30
        for a in range(A,120):assert deficit(14,a,z,b)>=D
    st=Counter()
    for A,d,c,j in windows:
        y=min(28-c,d)
        assert j<=17 and y>=j+5 and d>=8
        def second(z,q,g):
            H=up(13,z,q)
            assert g>=3*Q and (g-H)*(g-2*Q)>=(3*z+2)*Q**2-H*Q,(A,z,q,j)
        for z in range(max(18,min(d-c,(301-c)//2)),100):
            second(z,max(7,z-y),(z-j-(2 if z<=50 else 4))*Q)
            st[0]+=1
        for a in range(A,300):
            l=d
            while 3*inv(a+l,l)<=(a+l-j)*W:l+=1
            for z in range(max(18,min(d-c,(a-c+1)//2),min(d,25-c,a-7)),a):
                p=a-z
                b=max(l,p)
                q=min(p,max(7,z-y))
                x=head(13,a,p)
                v=max(x,min(2*x,cap2(8,14,z,p,z-q)))
                m=(a-j)*Q-rho(x,a+13)
                if 3*b>a+6 and (m-rho(v-x,a+13))*b*(3*b-a-6)>=3*a*Q:
                    st[1]+=1;continue
                second(z,q,m-(ceil(F(2*a*Q,b*(2*b-a-3))) if 2*b>a+3 else Q+ceil(F(2*a*Q,b+2))))
                st[2]+=1
    print(st,flush=True)
@cache
def links(A,B,D,J):
    n=A+B
    if J>=7 and D>=14:
        h=max(n*W//2,inv(n,B))
        X=[]
        for i in range(1,8):
            x=[i*W]*4+[(4*i-C(i+1,2)+J)*W,(D-J)*W,(n-D)*W-h,h]
            if min(x)<i*W:return []
            X.append(tuple(sorted(x)))
        return X
    for d in range(D,8,-1):
        try:return [x[::-1] for x,s in triple(8,A,B,d,J)]
        except AssertionError:continue
    return []
def pick(a,b,t,d,c):
    z=max(18,min(d-c,(a-c+1)//2),min(d,25-c,a-7) if d>=8 else 0,min(19,(b+27)//3) if t>=15 else 0,min(22,(b+18)//3) if t>=20 else 0)
    D=max(j for x,y,w,j in gaps if a>=x and z>=y and b>=w)
    J=max([j for x,y,w,j in windows if a>=x and d>=y and c<=w]+[-3])
    if a>=180 and z>=100 and d>=50 and c<=24:J=max(J,min(17,23-c))
    if a>=440 and z>=200 and d>=150 and c<=24:J=max(J,23-c)
    return links(a,b,D,J)
@functools.lru_cache(120000)
def params(N,Y,j):
    delta=13+j
    for i in range(min(8*delta,4*N-4),-1,-1):
        s=4*N-i
        t=s+4*delta
        if t*W<4*Y or (8*N-i)**2>16*N*t*(1+delta):continue
        if N*s*t*((t+4)*W-4*Y)>=Y*(8*N-i)**2:return i
    raise AssertionError
@functools.lru_cache(250000)
def ang(u,v,N,i):
    if not N:return cost(u,v,14,0)
    rad=(u-v)**2+(v+14*W)*W**2*(8*N-i)**2//(4*N*((4*N-i+52)*W+4*u))
    return u+v+isqrt(rad)+1
def test(n,X,T,Y,N=0,extra=0):
    if not X:return False
    top=max(y[0] for y in Y)+(14+extra)*W
    if N:assert top<=N*W
    ps=[params(N,top,j) if N else 0 for j in range(1,7)]
    assert ps==sorted(ps)
    for x in X:
        assert W<=x[0]<=7*W
        i=ps[max(0,x[0]//W-2)]
        if any(sum(ang(u,v,N,i) for u,v in zip(x,y))>2*(n+T+28)*W for y in Y):return False
    return True
def outside(t,c):
    Y=[]
    for u,v,q,s in red(8,t,max(1,t-c)):
        assert s==t*W
        Y.append((u,v)+(q,)*6)
    return Y
def comp(T,U,A,B,X,m):
    def one(x,g):
        value=sum(x,F(14,21))+F(4*m+U+8,84*g)
        for j,u in enumerate(x):
            h=max(g,u)
            v=T if not j else 0
            value+=F(49,21*h)+phi(1+h-u+2*v,h+v)
        return value<=T+A+B+28
    return X and all(any(one([F(i,W) for i in x],F(q,2)) for q in range(6,19)) for x in X)
def main():
    check()
    assert test(61,links(52,9,12,-3),1300,outercap(8,14,500,1300))
    assert test(916,links(416,500,19,-3),1300,outside(1300,400))
    counts=Counter()
    def rectangle(T,U,c,h,tail=False):
        d=max(1,T-h)
        a,b=max(46 if T<19 else 52,min(d+14,2*d-h),(10*d+36)//12),max(9,d)
        if c==h and (T==U or T>=2*c+1):Y=exterior(8,14,T,T-c,T!=U)
        elif T>=50 and 2*(U-c)<=T:Y=outercap(8,14,U-c,T)
        else:
            assert T>=28
            Y=outside(T,c)
        N=0 if tail else 14+U+min(h,U//13-1)
        X=pick(a,b,T,d,h)
        def ok(m,x):return test(m+b,x,T,Y,N,U-T)
        if ok(a,X):counts['tail' if tail else 'angle']+=1;return
        assert not tail
        if not h:
            for m in (55,65,75,90,120,160,210,330):
                if m>a and ok(m,pick(m,b,T,d,h)) and comp(T,U,a,b,X,m-1):
                    counts['clique']+=1;return
        if c<h and (h-c>=U-T or c<=25):
            m=(h+c)//2
            rectangle(T,U,c,m)
            rectangle(T,U,m+1,h)
        else:
            assert U>T,(T,c,a,b)
            m=(T+U)//2
            if c<m:rectangle(T,m,c,min(h,m-1))
            rectangle(m+1,U,c,h)
    for c in range(400):rectangle(1300,1301,c,c,True)
    for t in range(13,40):
        for c in range(t):rectangle(t,t,c,c)
    t=40
    while t<1300:
        u=min(1299,t+t//9)
        rectangle(t,u,0,u-1)
        t=u+1
    print(counts)
if __name__=='__main__':main()
