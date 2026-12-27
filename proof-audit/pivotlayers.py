import ast,zipfile
from pathlib import Path
from fractions import Fraction as F
def frozen(name):
    with zipfile.ZipFile(Path(__file__).resolve().parent.parent/'Lew-proof-r3.zip') as z:
        return z.read(next(k for k in z.namelist() if k.endswith('/'+name))).decode('utf-8-sig')
def weights():
    tree=ast.parse(frozen('check_spectral_pivot_tight.py'))
    return ast.literal_eval(next(x.value for x in ast.walk(tree) if isinstance(x,ast.Assign) and getattr(x.targets[0],'id','')=='weights'))
q=F(51,4)
F0=F(267,2)
def local(j,C,u,v):
    assert 6<=j<=28 and C>6 and u>=2 and v>=0
    M=j*q/(j-2)
    D=j*j/M
    c=2*C-4
    A=c+u*D
    def H(t,x):
        a=F(j-2-t,j-2)
        return 4*min(1-a*x,(1-x)/a)
    def costs(x):
        h=H(1,x)
        g=H(2,x)
        R=c-h
        B=A-D-h
        assert B>=R>0
        return c/R,A/B,min(C,R),B,2*max(c/(c-g),A/(A-D-g))
    def rec(x,y,left,right):
        r,s,b,B,z=left
        Q=z*y
        s_hi=right[0]
        if max(r,s)/2+Q/min(B,b+v)<=1 and r/2+Q/b+(j+1)/(M*B)*max(0,1-s_hi/s)<=1:
            return 1
        assert y-x>F(1,10**13),(j,x,y)
        m=(x+y)/2
        mid=costs(m)
        return rec(x,m,left,mid)+rec(m,y,mid,right)
    assert 1+(A-C)*M>2*j
    print(j,rec(F(0),F(1),costs(F(0)),costs(F(1))))
    return [4*j*j*(j-1)*q/((j-2)*(1+(A-C)*M-2*j)),1+A*M,1+(C+v)*M,1+C*M]
def shallow(n,B):
    assert B>n+n*n
    r=max(0,B-n-n*n-F(n+1,2))
    a=max(1-F(n*n,B-n),F(r,r+F(9*n,8)))
    assert 0<a<1
    knots=[a]+[F(i,10) for i in range(10,128)]+[q]
    def cost(t,z):
        return n+n*n*q/((n-1)*z)+((t+z-F(1,2))**2/2+(n+1)*z)/t
    sol=[]
    for x,y in zip(knots,knots[1:]):
        for i in range(127,0,-1):
            z=F(i,10)
            if max(cost(x,z),cost(y,z))<=B:break
        else:raise AssertionError((n,x,y))
        sol.append(i)
    print('grid',n,a,sol)
if __name__=='__main__':
    beta=268/F0
    assert (17-q)**2>=beta*q/F('1.493')
    for d in (3,4,5):
        a=F(d-1,d-2)
        val=(min((d-1)*a,F(2*d,d-2))+a/2)*17/F('.78')+F(d*(d-1),4)/F('.22')+(d-1 if d>3 else 0)
        assert val<F0
        print(d,val)
    R=beta/F('.56')
    assert q+R<268 and 2*q<268
    for a in [F('.9'),q]:
        assert F('.56')*F0+1+a/2+R+(R**2/2+5*R+F(1,8))/a<F0
    tasks=[(j,F(w,10**9),local(j,F(c,100),F(u,10),F(v,1000))) for j,c,u,v,w in weights()]
    assert sum(w for _,w,_ in tasks)==1 and all(w>=0 for _,w,_ in tasks)
    assert any(j==6 and t[3]<=F0 for j,_,t in tasks)
    for n in range(5,31):
        left=F0
        frac=F(0)
        for j,w,t in tasks:
            if n<j:frac+=w
            if n>=j-1:left-=w*t[min(3,n-j+1)]
        assert left>0
        if frac:shallow(n,left/frac)
