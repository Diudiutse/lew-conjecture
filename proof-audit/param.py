from deficit import *
from itertools import accumulate
@cache
def gap(y,q,a,eps):
    if q>=4:
        lo=int(40*eps)
        hi=41
        while hi>lo+1:
            mid=(hi+lo)//2
            if all(check(q,y-q,a,i,None,mid)>=0 for i in range(3)):lo=mid
            else:hi=mid
        return F(lo,40)
    return eps
def allowed(m,j):
    D=2*(m-j)
    return (j+1)**2<4*(1+D) or (j+2)**2<4*(4+D)
@cache
def full(m,p):
    for j in range(2,negmax(m)+1):
        if not allowed(m,j):continue
        n=m-j
        u=C(j,2)
        k=C(j,3)
        L=max(j,p)
        for e in range(min(edge(m,L),u+2*n+edge(n,L),C(p,2)+2*(m-p)+edge(m-p,L)),max(u,C(p,2))-1,-1):
            w=4*(m+2*e)-(m+6)**2
            if w<=4*(j-2)**2:break
            if 4*e*e>m*(2*e*(p+j-7)+4*m*(m-1)):continue
            H=min(((p-2)*(e-u)+n)//3,(p-2)*e//3,lh(m,e)[1]-k)
            v=(m+6)**3-16*(m+6*e+6*(H-max(k,low(m,e)-H)))
            if v<0 or v*v<4*w**3:return True
    return False
@cache
def second(z,q,s):
    out={}
    if not z:return {0:0}
    for b in range(1,min(q,z)+1):
        u=C(b,2)
        k=C(b,3)
        for e in range(u,min(C(z,2),u+2*(z-b)+C(z-b,2))+1):
            if b==1 and e:continue
            H=min(lh(z,e)[1],(b-2)*e//3)
            if H<k:continue
            G=k+u*min(3,s-b,2+q-b)+best(max(0,low(z,e)-k),H-k,3*(e-u),min(b+1,s-2)*(e-u))
            for x in range(2*z-(b if b==q else 0)+1):
                out[e+x]=max(out.get(e+x,-10**9),G+2*x-max(0,x-z))
    return out
@cache
def groups(y,q,s):
    if q==1:return [(0,0,0)]
    z=y-q
    u=C(q,2)
    K=C(q,3)
    L=max(q,min(y,negmax(79)))
    rows=[]
    for e in range(min(edge(y,L),u+2*z+edge(z,L)),u-1,-1):
        l=low(y,e)
        H=min(lh(y,e)[1],(q-2)*e//3)
        j=0
        if e>edge(y,q):
            j=next(i for i in range(q+1,L+1) if e<=edge(y,i))
            H=min(H,((q-2)*(e-C(j,2))+y-j)//3)
        if H<K:continue
        J=C(j,3)
        base=K+u*min(2,s-q)
        G=base-J+best(max(0,l-K-J),H-K,2*(e-u),min(q,s-2)*(e-u))
        if q>=4 and z<=18:
            v=second(z,q,s).get(e-u)
            if v is None:continue
            G=min(G,base+v)
        rows.append((e,G,j))
    return rows
def candidates(start,end):
    count=Counter()
    for m,p,s,y,a,h,eps in params(start,end):
        if p>y+(s if a else 2) or not full(m,p):continue
        L=min(2,F(4,s)) if not a else 1 if not h or p==s else min(1,F((p-1)**2,p*(p-s)*(s-1)))
        f=projection(p,s,y,a,h,eps,L)
        if f is None:continue
        for q in range(1,min(s,y)+1):
            z=y-q
            top=C(q,2)+C(z,2)+z+min(z,y+(s if a else 2)-p)
            rows=groups(y,q,s)
            if not rows:continue
            E=min(rows[0][0],top)
            if 4*(p*p+s*s+9*y-2*f+2*E+(4-h if a else 8))<=(m+6)**2:continue
            g=gap(y,q,a,eps)
            ff=projection(p,s,y,a,h,g,L,max(f,q*(2+q-s) if q>=4 else 0))
            if ff is None:continue
            d,t=powers(p,s,m,g+a-h,q,h)
            for e,G,j in rows:
                if e>top or j and not allowed(m,j):continue
                W=960**2*(9*y-2*ff+2*e+(4-h if a else 8))-d
                if W<=0:break
                if j and W<=960**2*((j-2)**2-a):continue
                V=t-960**3*(6*(e+G)+(25*y+6*s*(1-h)+1-3*max(12,2*(p-s)+4,ff+p-s) if a else 19*y+6))
                if V>=0 and V*V>=(W+960**2*a)**3:continue
                yield m,p,s,y,a,h,q,e,G,j,ff,d,t
if __name__=='__main__':
    rows=list(candidates(50,79))
    print('upper',len(rows),rows[:2])
    assert not rows
