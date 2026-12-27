from moderate import *
def pair(k,r,h,p):
    n=2*h+r
    for j in range(k):
        H=j+2
        assert 2*(H*(p-j)-1-F(2*n,k))>=H**2
        if j<13:
            a=F(8,10+j)
            assert a+F(1,p)<=1 and 2*n-32-a*(n+r-10*(5+j))<(k-1)**2
            continue
        x,y=(F(11,2),F(7,2)) if k==19 else (F(5),F(3))
        a=2*(x-1)/(2*x+j);b=2*(y-1)/(2*y+j);d=-F(1,j+1)
        assert 1>a>b>0 and (a+b)/2+(a-b)*(1+F(1,p))+(1+d)/p<1
        assert 2*n-(x-1)**2-(y-1)**2-F(k-3,4)-a*(h+2*r-x*(x+j))-b*(h-y*(y+j))-d*(2*h-F(k-3,2)*(j+F(1,2)))<(k-1)**2
def run(r):
    k=16;late=r==26
    N=check(k,r,35 if late else 36)
    split(k,2,87,21,1,True);split(k,3,65,21,3,True)
    assert 14*103<13*113 and 1+92//14==7 and 84<=87 and 64<=65
    split(k,2,94,34,1,True)
    split(k,2,86,41 if late else 43,2,True)
    pair(k,r,48 if late else 49,41 if late else 43)
    rows=[]
    def link(b,n):
        if n==362:
            cs=[b+n,n,212,63];a=[F(7,2),F(5,2)]
            d,g=prefix(cs,a),prefix(cs,a+[F(3,2)])
            assert d>=198 and g>=44
        elif n==447:
            cs=[b+n,n,297,148]
            d,g=prefix(cs,[F(41,10),F(29,10)]),prefix(cs,[4,3,2])
            assert d>=270 and g>=124
        else:d,g=losses(b+100,100,83,63,b)
        return profile(k,b+n,b,d,g,dominant=True)
    def test(t,c,T,d=0,es=None):
        Y=profile(k,t,t-c,*([d] if d>0 else []),dominant=True)
        try:rows.append(compressed(k,r,Y,N(T),es) if es else compare(k,r,X,Y,N(T)) if T else angle(k,r,X,Y))
        except AssertionError:
            print('bad',r,b,n,t,c,T,d,es,flush=True);raise
    for b,m,n,a in ([(17,59,100,40),(60,99,100,40),(100,150,100,40),(150,150,233,45)] if late else [(17,59,100,42),(60,150,100,42),(150,150,233,48)]):
        X=link(b,n)
        for t in range(35 if late else 36,110,2):test(t,max(0,t-a),t+2)
        t=89
        for T in [*range(94,345,5),420,650,0]:
            c=max((44 if n==233 else 49) if late else 50,t-m)
            d=t-F(2*inv(t,m),W)
            if t>2*m:d=max(d,prefix([t,c,t-2*m],[3,F(5,2)]))
            if late and n==100 and t>=219 and t<344:d=max(d,prefix([219,69,29],[3,F(5,2)]))
            if not late and b==60 and 259<=t<344:d=max(d,prefix([259,109,30],[3,F(5,2)]))
            test(t,c,T,d);t=T
    cases=[(6,100,76,38,94,36),(5,233,68,32,83,34)] if late else [(6,100,76,33,97,41),(5,233,68,30,84,36)]
    cases.append((4,362,57,24,64,31))
    if r==24:cases.extend([(5,100,68,29,69,31),(4,233,57,24,64,31)])
    windows=[] if late else [(100,149,31)]
    for j,n,c,q,u,z in cases:
        s=ceil(F(95*(j-3),j-1));D=c-q+1
        assert (j-2)*113>j*(c-1) and D>=34 and min(146+D,D-2+s)>=u and min(D-3,s)>=z
        windows.extend([(n,c,q),(n,u,z)])
    for n,c,q in windows:
        t=150+c
        for T in (350,500,750,1000,1500,2500,0):
            for b,j in ([(500,c),(150,149)] if late and not T else [(150,c)]):
                X=link(b,n);test(t,j,T,losses(t,c,q)[0])
            t=T
    if late:
        for t,c,T,b in [(199,49,500,150),(500,49,1000,150),(1000,49,2500,150),(2500,49,0,900),(2500,149,0,150)]:
            X=link(b,447);test(t,c,T)
    M=41 if late else 43
    def stairs(m,h):return [m-2*i for i in range(h)]
    def comp(a,c,es,*ends):
        for T in ends or [0]:test(a,c,T,es=es);a=T
    for t in range(2*M-3,330,10):comp(t,max(M-2,t-150),stairs(M,4),t+10)
    if late:comp(194,44,[150,44,42,40,38])
    else:
        for t in range(95,200,5):comp(t,47,stairs(150,3),t+5)
        comp(197,47,[150,47,45,43,41])
        comp(197,47,[150,148,146,43],500,2500,0)
        comp(299,149,[150,47,45,43],500,1000,2500)
        comp(2500,149,[1000,47,45,43])
        comp(200,50,stairs(150,4))
    for t in range(M-1,200,10):comp(t,0,stairs(M,13 if late else 11),t+10)
    comp(150,0,stairs(150,13 if late else 11))
    print(r,len(rows),sum(x for x,y in rows),min(y for x,y in rows),flush=True)
if __name__=='__main__':
    for r in range(24,27):run(r)

