import ast,zipfile
from pathlib import Path
from layers import *
def rows(file,method='check'):
    with zipfile.ZipFile(Path(__file__).resolve().parent.parent/'Lew-proof-r3.zip') as archive:
        source=archive.read(next(k for k in archive.namelist() if k.endswith('/'+file+'.py'))).decode('utf8-sig' if False else 'utf-8-sig')
    for n in ast.walk(ast.parse(source)):
        if isinstance(n,ast.Call) and getattr(n.func,'id',None)==method:
            yield tuple(ast.literal_eval(arg) for arg in n.args)
@cache
def bound(n,kind,u,c):
    def phi(x):
        y=max(0,x-c)
        return y*y if y<=2*u else 4*u*(y-u)
    def signed(s):
        return phi(s)+(s-1)*phi(0),phi(2-s)+(s-1)*phi(2)
    @cache
    def calc(t,m):
        if t<2 or m<2:return t*phi(1)
        z=t-m
        cap=2*min(edge(t,m),C(m,2)+2*z+edge(z,m))+t*(1-c)**2
        rest=calc(z,min(z,m))+4*z
        a,b=signed(m)
        return max(calc(t,m-1),min(a+rest,cap-max(0,m-c-2*u)**2),min(b+rest,cap-max(0,m+c-2)**2))
    if kind=='positive':return signed(n)[0]
    if kind=='negative':return signed(n)[1]
    return calc(n,n-(kind=='proper'))
def beta(x):
    return C(int(x),2)+(x-int(x))*int(x)
def runfloor(big):
    out=[]
    for args in rows('check_fifth_amplified' if big else 'check_fifth_core_floor'):
        if big:
            flag,data=args
            n,kind=10,'positive' if flag else 'other'
        else:n,kind,data=args
        a=F(0)
        for row in data:
            b=F(row[0],512 if big else 4)
            u,c,v=[F(x,4) for x in row[1:4]]
            r=F(row[4],20) if big else F(1)
            assert 0<=a<b<=int(a)+1 and u>0 and v>=max(u,2*r) and r>=1
            t=4 if big else 5
            eta=min([F(8 if big else 4)]+[1+(beta(5-x)+(F(9,10) if big else F(14,5)))/(t-x) for x in (a,b) if x<t])
            assert (v-u)*b/2+eta*(r-1)**2/4<=4
            for x in (a,b):
                assert (eta-1)*(5-x)<=beta(5-x)+(10 if big else F(14,5))
                if big:assert (eta-1)*(4-x)<=beta(5-x)+F(9,10)
            cost=max(bound(n,k,u,c) for k in (('negative','proper') if kind=='other' else (kind,)))
            D=3*n
            if kind=='positive':
                D-=3
                if not big:assert n==9 and 19+16/v<=24
            def margin(x):
                return 10-beta(5-x)-(c+v)*x+(v-u)*x*x/4-cost/(4*u)+n-D/(v+r*eta)-eta*(r-1)**2/r
            pts=[a,b]
            if v>u:
                vertex=2*(c+v-int(5-b))/(v-u)
                pts.append(max(a,min(b,vertex)))
            out.append(min(map(margin,pts)))
            a=b
        assert a==5
    assert min(out)>0
    print(len(out),min(out))
if __name__=='__main__':
    runfloor(False)
    run(23,23,10)
    runfloor(True)
