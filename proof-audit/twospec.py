from weighted5 import corners,F,cache
from math import comb as C
from pathlib import Path
import ast,zipfile
@cache
def score(l,b,w):
    t=2*w/(l+2)
    x=min(1,max(0,(b-l+t)/(2*t)))
    return l-1+(b-l+t)*x-t*x*x
@cache
def pair(v,z,w):
    if not v:return F()
    return max(score(v[-1],b,w)+pair(v[:-1],z[:i]+z[i+1:],w) for i,b in enumerate(z) if not i or b!=z[i-1])
def caps(n,U,k=5):
    return (F(U+1),)+tuple(F(n+C(i+1,2)) for i in range(2,k+1))
def data():
    with zipfile.ZipFile(Path(__file__).resolve().parent.parent/'Lew-proof-r3.zip') as archive:
        src=archive.read(next(k for k in archive.namelist() if k.endswith('/check_fifth_two_spectra.py'))).decode('utf-8-sig')
    def read(node):
        if isinstance(node,ast.Call):
            assert isinstance(node.func,ast.Name) and node.func.id=='R'
            return F(*(ast.literal_eval(i) for i in node.args))
        return F(ast.literal_eval(node))
    method=next(x for x in ast.parse(src).body if isinstance(x,ast.FunctionDef) and x.name=='rows')
    for i,block in enumerate(method.body):
        for item in block.iter.elts:
            n,a,b=map(ast.literal_eval,item.elts[:3])
            U,r=map(read,item.elts[3:])
            if not i:yield n,a,b,U/5,r,F(9)
            else:yield n,a,b,U,min(3*n,3*n-a+(4 if n==16 and a>=13 else F(20,3))),r
def one(n):
    return [(F(n+1),F(2),F(1),F(1),F(1)),(F(n),F(3),F(1),F(1),F(1))]
if __name__=='__main__':
    G=corners(caps(16,12))
    assert len(G)==28
    seen=set()
    for n,a,b,U,D,w in data():
        assert 0<w and 1<=a<=b<=n and U<=n
        for s in range(a,b+1):
            z=n-s
            seen.add((n,s))
            assert D>=min(3*n,3*n-s+(4 if s>=13 else F(20,3)))
            assert U==n or (U>=s and (U-1)*(U+1-s)>=2*(n-1)) or (s>z+2 and U>=s+F(z,s*(s-z-2)))
        if a==n:Z=[(F(n+1),)+(F(1),)*4]
        elif a==b==n-1 and n>=15:Z=one(n)
        else:Z=corners(caps(n,U))
        gap=26+n-F(D)/w-max(pair(v,z,w) for v in G for z in Z)
        assert gap>=0,(n,a,gap)
        print(n,a,b,gap)
    assert seen=={(n,s) for n in range(11,17) for s in range(1,n+1)}


