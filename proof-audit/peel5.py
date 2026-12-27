from fastcross import *
@cache
def concentrate(t,q):
    if q<1:return 0
    a,b=divmod(t,q)
    return a*C(q,2)+C(b,2)
@cache
def xcost(l,t,c):
    return max([0]+[C(r,2)+concentrate(l-r,min(r,t-r+1)) for r in range(1,min(l,t,c)+1)])
@cache
def charge(l,t,h,j):
    return max(0,l-t+(2*h+j-2)//(j-1),l-t+2*h-((j-2)*(2*t-l))//2)
@cache
def shell(z,q,j,v,e,l):
    val=-10**6
    for r in range(z-l//2+1):
        t=z-r
        if 2*t<l:continue
        rest=edge(r,max(j,v))+r*min(6,2*q,t)
        b=min(e,concentrate(t,q))
        h=max(0,e-rest-b)
        if 2*h+l>(j-1)*t or e>rest+C(t,2):continue
        val=max(val,b-charge(l,t,h,j))
    return val
@cache
def peel(n,s,j,g,E):
    if s==1:return 0 if not E else -10**7
    z=n-s
    q=g-s
    left=E-C(s,2)
    if left<0 or E>edge(n,max(j,s)) or 4*E**2>n*(2*E*(s+j-7)+4*n*(n-1)):return -10**7
    pos=(s-2)*E//3
    limit=min(pos,2*pos-low(n,E))
    best=-10**7
    for v in range(max(1,min(z,s)),0,-1):
        top=min(2*z,(j-1)*z,left-C(v,2)) if q else min(0,left-C(v,2))
        forbidden=v==s or v>q
        if forbidden:top=min(top,2*(z-v)+(4 if v>q else max(4,v)))
        for l in range(top,max(-1,left-edge(z,max(j,v))-1),-1):
            e=left-l
            if not v>1 and e:continue
            gain=min(e-C(v,2)*forbidden,concentrate(l,min(q,v,s-1)))-max(0,l-z)
            if C(s,3)+gain+max(0,v-2)*e//3<=best:continue
            child=peel(z,v,j,g,e)
            if child< -C(z,3):continue
            if s>=4 and e>concentrate(z,q):gain=min(gain,shell(z,q,j,v,e,l))
            best=max(best,C(s,3)+gain+child)
            if best>=limit:return limit
    return best
def permit(y,p,j,g,G,x,need,row):
    l,t,A,D,h,b,inside,neg,S,bound=row
    z=y-t
    q=g-p
    if S>max(q,z+2) or S==p and l>2*(y-S)+max(4,S):return False
    e=x-l
    add=min(b,xcost(l,t,min(q,p-1,S)))
    if S==p or S>q:add=min(add,e-C(S,2))
    return peel(y,S,j,G,e)+add-charge(l,t,h,j)>bound
def verify(m,p,minimum=20):
    y=m-p
    count=0
    for j in range(2,y+3):
        for E,g,need in trial(m,p,j,minimum,combine):
            x=E-C(p,2)
            big=min(E,m//p*C(p,2)+C(m%p,2))
            if ((p-2)*big+(min(p,(g+1)//2)-2)*(E-big))//3-C(j,3)<=need:continue
            for row in cases(y,p,j,x,g-p,need-C(p,3)):
                if not permit(y,p,j,g,m-minimum,x,need,row):continue
                count+=1
                res=test(y,p,p,(j,x,g,need,row))
                assert res is None,(m,p,res)
    print(m,p,count,'ok',flush=True)
if __name__=='__main__':
    contacts()
    for m in range(35,39):
        for p in range(10,m-24):verify(m,p)
