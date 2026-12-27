from floor5 import bound,F,cache
from itertools import combinations
@cache
def det(M):
    if not M:return 1
    return sum((-1)**j*x*det(tuple(row[:j]+row[j+1:] for row in M[1:])) for j,x in enumerate(M[0]) if x)
@cache
def corners(B):
    k=len(B)
    out=set()
    for h in range(k+1):
        for ids in combinations(range(1,k+1),h):
            for fixed in combinations(range(1,k+1),h):
                M=tuple(tuple(min(i,j) for j in ids) for i in fixed)
                d=det(M)
                if not d:continue
                gap=[F(det(tuple(row[:a]+(B[i-1],)+row[a+1:] for row,i in zip(M,fixed))),d) for a in range(h)]
                if any(x<=0 for x in gap):continue
                v=tuple(sum((x for j,x in zip(ids,gap) if i<=j),F()) for i in range(1,k+1))
                if all(sum(v[:i+1])<=b for i,b in enumerate(B)):out.add(v)
    return sorted(out)
def value(l,u,c,w):
    t=2*w/(l+2)
    a=u-t
    b=c+1-l+t
    v=[F(),F(1)]
    if a<0:v.append(min(1,max(0,-b/(2*a))))
    return l-1+max(x*(a*x+b) for x in v)
if __name__=='__main__':
    B=(14,23,26,30,35)
    assert all(B[i]*i<B[i-1]*(i+1) for i in range(1,5))
    rows=corners(B)
    assert len(rows)==30
    w=F(83,10)
    for kind,D in [('positive',29),('negative',33),('proper',33)]:
        wins=[0]*3
        least=41
        for v in rows:
            for i,(u,c) in enumerate([(F(14,5),F(-1,2)),(F(3),F()),(F(19,5),F(9,20))]):
                r=41-bound(11,kind,u,c)/(4*u)-D/w-sum(value(t,u,c,w) for t in v)
                if r>0:
                    least=min(least,r)
                    wins[i]+=1
                    break
            else:raise AssertionError((kind,v))
        print(kind,wins,least)
