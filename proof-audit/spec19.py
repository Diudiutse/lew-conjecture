from twospec import *
from layers import edge
def tables(n):
    with zipfile.ZipFile(Path(__file__).resolve().parent.parent/'Lew-proof-r3.zip') as archive:
        src=archive.read(next(k for k in archive.namelist() if k.endswith('/check_fifth_'+('17_18' if n<19 else '19')+'.py'))).decode('utf-8-sig')
    def read(node):
        if isinstance(node,ast.Call):
            assert node.func.id=='R'
            return F(*(ast.literal_eval(i) for i in node.args))
        return ast.literal_eval(node)
    for v in ast.walk(ast.parse(src)):
        if isinstance(v,ast.List) and len(v.elts)==[13,14,17][n-17]:
            for r in v.elts:
                yield tuple(map(read,r.elts))+((0,) if n<19 else ())
            return
@cache
def match(v,z,w,r):
    if not v:return F()
    l=v[-1]
    t=w/(1+r*l)
    gain=[]
    for i,b in enumerate(z):
        if i and b==z[i-1]:continue
        x=min(1,max(0,(b-l+t)/(2*t)))
        gain.append(l-1+(b-l+t)*x-t*x*x+match(v[:-1],z[:i]+z[i+1:],w,r))
    return max(gain)
@cache
def saving(s,r):
    if s<=5:return F()
    if r==F(1,2):loss={6:F(29,20),7:F(5,2)}.get(s,F(s-4))
    else:loss=(2-2*r)*(s-5+int(s>=14))
    goal=3*s-loss
    assert max(6,10+2*r*s)<=goal
    for v in range(s+1):
        for u in range(v+1):
            a=s-v
            tr=(1+2*r)*a+(2+2*r)*u+3*(v-u)
            ds=[1+r]*u+[F(2)]*(v-u)
            rho=tr-goal-sum(ds[:max(0,v-5)])
            if rho<=0:continue
            assert a>0 and v>=5 and rho<min(ds)
            # functional (0,1,0) on the three common rows
            if 2*r*a>=rho*(1+sum((r/2)/(d-rho) for d in ds[:u])):continue
            assert r==F(1,2) and 9*a>=rho*(17+sum(1/(d-rho) for d in ds)),(s,r,v,u,rho)
    return loss
def bound2(n,s,t,q):
    z=n-s
    for j in range(2,n+1):
        m=edge(z,max(t,j))
        E=C(s,2)+2*z+m
        tail=n+2*E-q*q/2
        if tail<=(j-2)**2:continue
        diff=q**3/4-n-6*E-6*C(s,3)-2*(t+1)*m+6*C(j,3)
        assert diff>=0 and diff*diff>=tail**3
def exterior(n,s,U,q):
    if s==n:return [(F(n+1),)+(F(1),)*4]
    if s==n-1:return one(n)
    B=list(caps(n,U))
    B[1]=q+2
    if s==n-2:B[2:]=[s+F(13,3)+i for i in range(3,6)]
    assert sorted(B)==B
    return corners(tuple(B))
if __name__=='__main__':
    for n in range(17,20):
        g=35-n
        L=13 if n==19 else 14
        assert (L-2)*(L-10)>=2*(g-1) and L-10>2
        B=caps(g,L-1)
        assert all(B[i]*i<B[i-1]*(i+1) for i in range(1,5))
        G=corners(B)
        gaps=[]
        seen=set()
        for a,b,U,w,alt in tables(n):
            assert w>0
            for s in range(a,b+1):
                seen.add((s,alt))
                z=n-s
                assert U==n or U>=s and (U-1)*(U+1-s)>=2*(n-1) or U>=max(s,z+2) and (U-s)*(U-z-2)>=F(z,s)
                r=F(3,10) if n==18 and s in (14,15) or n==19 and 13<=s<=18 else F(1,2)
                D=3*n-saving(s,r)
                if n==18 and s in (14,15):D=3*n-(2-2*r)*(s-5)
                q=F(n+1)
                if alt:D-=saving(7,r)
                elif n==18 and s==7:
                    q=F(187,10)
                    bound2(n,s,s,q)
                elif n==19 and 6<=s<=10:
                    q=F([183,184,187,187,189][s-6],10)
                    bound2(n,s,s if s<=8 else 6,q)
                Z=exterior(n,s,U,q)
                gap=45-D/w-max(match(v,z,w,r) for v in G for z in Z)
                assert gap>0,(n,s,gap)
                gaps.append(gap)
        assert seen=={(s,0) for s in range(1,n+1)}|({(9,1),(10,1)} if n==19 else set())
        print(n,len(gaps),min(gaps),flush=True)
