from param import *
def cube(w,v,unit=0):
    return w>0 and (v<0 or v*v<(w+unit*960**2)**3)
def far(p,s,y,q,e,G,f,d,t):
    w=(9*y-2*f+2*e+8)*960**2-d
    b=min(q,s-2)
    for c in range(min(y,4*b)+1):
        n,r=divmod(c,b) if b else (0,0)
        J=n*C(b,2)+C(r,2)
        g=G
        if q>=2:
            H=min(lh(y,e)[1],(q-2)*e//3)
            g=min(g,best(low(y,e),H,e+J,(s-2)*e))
            if c==y:g=min(g,H+2*J)
        if cube(w,t-(13*y+6*c+6+6*(e+g))*960**3):return c
@cache
def lines(g,q):
    return max((C(r,2)+rest(g,r) for r in range(1,min(g,q)+1)),default=0)
def rest(g,r):
    x=g-r
    return min(g*(r-1)-C(r,2),min(2*x,r*(r-1))+lines(x,r))
@cache
def graph(g,q,s,forced):
    if not g:return (0,0)
    A=H=0
    for r in range(q if forced else 1,min(g,q)+1):
        v=rest(g,r)
        A=max(A,C(r,2)+v)
        H=max(H,C(r,3)+C(r,2)*min(2,s-r)+v*min(r+4,g-r+5,s+2,3*(s-2))//3)
    return A,min(H,max(2*g*(C(i,3)+C(i,2)*min(2,s-i))//i for i in range(1,min(g,q)+1)))
@cache
def outside(l,q,s,forced):
    out={}
    for r in range(max(1,q-1) if forced else 1,min(l,q)+1):
        u=C(r,2)
        K=C(r,3)
        for b in range(u,min(C(l,2),u+2*(l-r)+C(l-r,2))+1):
            if b and r==1:continue
            H=min(lh(l,b)[1],(r-2)*b//3)
            if K>H:continue
            G=K+u*min(1,s-r)+best(max(0,low(l,b)-K),H-K,b-u,min(r-1,s-2)*(b-u))
            out[b]=max(out.get(b,-10**9),G)
    return out
def near(p,s,y,h,q,e,G,j,f,d,t):
    for l in range(3,y+1):
        g=y-l
        if l<q-1 and g<q:continue
        A,X=graph(g,q,s,l<q-1)
        for b,Y in outside(l,q,s,g<q).items():
            if b>e:continue
            c=max(0,e-A-b)
            if c>l*min(3,g) or (l==3 and c==9):continue
            for u in range(h*(l-(c+2)//3)+1):
                if p-s>2*(y-u):continue
                ff=max(f,l+c,2*l-u+(max(0,q*(q+2-s)) if l<q-1 else 0))
                W=960**2*(9*y-2*ff+2*e+4-2*h)-d
                if j and W<=960**2*((j-2)**2-1):continue
                M=max(0,c-2*(l-u))
                L=lambda k:max(6*l+2*u+2*k,2*(p-s+l+3*u),ff+p-s+2*l+5*u+2*k)
                Z=min(6*G-3*L(0),6*(X+Y-c)-3*L(M))
                if cube(W,t-960**3*(25*y+6*s*(1-h)+1+6*e+Z),1):return (l,b,c,u)
if __name__=='__main__':
    cnt=Counter()
    for m,p,s,y,a,h,q,e,G,j,f,d,t in candidates(5,49):
        cnt[a,h]+=1
        v=near(p,s,y,h,q,e,G,j,f,d,t) if a else far(p,s,y,q,e,G,f,d,t)
        assert v is None,(m,p,s,y,a,h,q,e,G,j,f,v)
    print(cnt)
