from band import *
def cover(k,u,q,n,v):
    assert n>q and v>=2*k
    for j in range(1,q+1):
        l=n+1-j
        f=l*(v+(q-j)*(v+q))
        if j==1:assert f<(l-1)*u
        else:assert 2*k>9*j-3 and 8*f<=(l-1)*(2*k-9*j+3)**2
def loss(A,V,cs=(9,15,23,31),ps=(5,4,4,4)):
    N=[A,A,*V]
    def l(j,i):
        return N[i]*(ps[i]-j+i)//ps[i]-sum(cs[:i])-(j-i)*cs[i]
    return [min(N[j]-sum(cs[:j]),*(l(j,i) for i in range(j))) for j in range(2,len(N))]
def check(k,r,t):
    assert all(gap(k,i,t-1)>=0 for i in (2,r,r+1))
    return lambda U:r+U+(U+t-1)//t if U else 0
def pay(m,h):
    assert 1<=h<=m
    return isqrt((m*m-m)//(1+m-h))+1
def run(k,second):
    a=(k-1)**2
    u=1+a//2
    s=lambda i:i*k//100
    v=(2*k-15)**2//24-2
    if second:
        left,r=s(190)+1,s(210 if k<=41 else 220)
        A=4*u//5
        V=[a//6-2,v,min((2*k-15)**2//32-3,(k-12)**2//6-2,(2*k-33)**2//16)]
        e=13
        B,J,U,cap=map(s,(345,590,320,115))
        end=[205,240,310,515,680,820,1010]
        cuts=[0,15,45,115,170,300,460]
        groups=[(205,515,190),(515,0,345)]
        G=min(v-47,3*V[0]//4-47)
        ds=[min(V[0]-24,G+2*k),G,loss(A,V)[2]]
    else:
        left,r=s(125)+1,s(190)
        A=a//4
        V=[v,v]
        e=4
        B,J,U,cap=map(s,(445,585,305,175))
        end=[205,240,310,515,680,860,1200]
        cuts=[0,12,43,115,175,235,415]
        groups=[(205,515,193),(515,680,300),(680,0,445)]
        ds=[3*k,min(2*k,3*v//4-47)]
    assert all(0<x<=y for x,y in zip(ds,loss(A,V)))
    for q,w in enumerate(V,2):
        if second or q==3:cover(k,u,q,q+1,w)
    assert u>r+2*max(J,U+B,cap) and 8*(r+2*U)<=(2*k-15)**2
    assert B>=2*k and B>U+3 and J-B+2<=U and s(groups[0][-1])>cap+3
    X=profile(k,A+k+1,k+1,*ds)
    t=s(165);N=check(k,r,t)
    ans=[]
    for b,c in zip(end,cuts):
        c=s(c)
        if c:
            lo,hi,d=next(row for row in groups if not row[1] or b<=row[1])
            assert t>=s(lo) and t-c>=s(d) and c<=(cap if hi else J)
        ans.append(compare(k,r,X,outside(k,t,c),N(s(b))))
        t=s(b)
    assert t>=max(B+J,2*B+U) and min(t//2-14,3*J//4-22)>=U-22
    ans.append(compare(k,r,X,profile(k,t,t-J,U-22)))
    m=(2*(left-e)+2)//3-1
    for l,b,d in groups:
        h=k-4 if second else m-(3 if b else 1)
        ans.append(compare(k,r,None,outside(k,s(l),0),N(s(b)),h,s(d)-2-pay(m,h)))
    print(k,left,r,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
if __name__=='__main__':
    for k in range(37,50):
        for second in [False,True]:run(k,second)
