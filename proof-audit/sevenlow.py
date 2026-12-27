from seven import *
def sub(h,p,u,j,delta):
    assert 0<=u<=j<=h
    return (p*p+2*(2*u*p+(j-u)*max(p,min(4,2*p))+(h-j)*min(4,2*p)),
            p**3+6*u*C(p,2)+6*p*(h*h-delta))
def advance(b,inc):return b[0]-S*inc[0],b[1]-S*inc[1],b[2]
def gain(h,d,delta):
    g=d-2*h+1
    if not h or g<=0:return 0
    return max(0,delta-math.ceil(h*(h-1)*(F(d+h-1,(d-h+1)*g)+F(g,3*d*d))))
@lru_cache(1200000)
def edges(m,h,p,lo,hi):return tri(m,h,p,lo,hi)
def low(R,U):
    @cache
    def batch(m,h,p,c):
        if not m:return 0
        A=U+c
        B=U*A+c*c
        val=0
        def walk(i,j):
            nonlocal val
            g=edges(m,h,p,i,j)
            if g is None or 6*A*(j+g)+2*B*j<=val:return
            if i==j:
                val=6*A*(j+g)+2*B*j
                return
            t=(i+2*j)//3
            walk(t+1,j)
            walk(i,t)
        if p>=2:walk(1,C(m,2))
        u=val+m*((1+4*h)*B+(1+6*h*h)*A)
        if h>=7 or p>21:return u
        best=0
        for s in range(min(m,p),0,-1):
            x,y=sub(h,s,h,h,0)
            best=max(best,x*B+y*A+batch(m-s,h+1,s,c))
            if best>=u:return u
        return best
    @lru_cache(200000)
    def reject7(b,n,h,p,a):
        x,y,c=b
        l=R+2-2*h+a if h else R+1
        if n<l:return True
        assert l>=0
        v=n-l
        if not l:return x>=S*(n*n+4*h*n)
        if x>=S*(v*v+6*l-2+2*l*v+4*h*n):return True
        A=U+c
        B=U*A+c*c
        target=A*y+B*x
        def est(m):return batch(m,h,p,c)-6*A*(C(h,2)-C(a+1,2))*m
        if target>=S*est(n):return True
        t=(h-1)//(h-a)+1 if h else 0
        d=2*(v+h-max(t,1))
        D=min(v+2*(h-t),d,p+h-1-t)
        P=2*B+3*A*min(D+3,p+h+1)
        fixed=est(v)+l*(A+B)+d*P-v*min(P,t*(4*B+6*A))
        return 12*A*(target-S*fixed)>=S*l*(9*A+2*B)**2
    cnt=[0]*8
    def visit(f,n,H,last,a,old):
        h=len(f)
        if n<R-2*h+2+a or sum(x>n+2*(h-1) for x in f)>2*a:return
        delta=C(h,2)-C(a+1,2)
        d=22 if not old else min(22,f[-1])
        bs=[price7(f,n+gain(h,d,delta)),*old]
        for p in range(min(last,n-R+2*h-a),7 if not h else 0,-1):
            cnt[h]+=1
            if any(reject7(b,n,h,p,a) for b in bs):break
            new=f+[min(f[-1],p) if h else p]
            for w in range(a,h+1):
                if n-p<R-2*h+w or sum(x>n-p+2*h for x in new)>2*w:continue
                j=0 if w==a else w
                inc=sub(h,p,min(j,H-p),j,delta)
                kids=[advance(b,inc) for b in bs]
                if any(reject7(b,n-p,h+1,p,w) for b in kids):continue
                assert h<7,(R,n,p,f,a,w)
                visit(new,n-p,min(H,h+p),p,w,kids)
    for h in range(8):
        for a in range(max(h,1)):
            for n in range(R-2*h+2+a,limits7[h]+1):
                for d in range(22,84 if h==7 else 23):
                    H=d if h==7 else 21
                    visit([d-min(i,a) for i in range(h)],n,H,H,a,[])
    print(R,U,cnt,batch.cache_info(),flush=True)
    batch.cache_clear()
    reject7.cache_clear()
if __name__=='__main__':
    for r,u in [(14,14),(15,15),(16,16),(17,18),(19,20)]:low(r,u)
