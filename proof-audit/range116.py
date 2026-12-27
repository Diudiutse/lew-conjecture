from range10six import *
grid11=[(26,9,5),(28,9,6),(32,9,7),(35,12,8),(40,16,12),(50,20,16),(60,25,20),(100,40,30),(320,100,85)]
def phi(h,l):
    assert l>0
    return 0 if h<=0 else h-l if h>=2*l else h*h/(4*l)
def clique(a,b,t,X):
    for x in X:
        v=[F(i,W) for i in x[::-1]]
        def test(g,m):
            l=sum(v)+F(11,16)/m+(a+F(t,4)+2)/(16*g)
            for i,z in enumerate(v):
                q=max(g,z-1)
                u=t if i==0 else 0
                l+=F(30,16)/q+phi(1+q-z+(1+m)*u,q+m*u)
            return l<=a+b+t+15
        if not any(test(F(j,2),F(i,4)) for i in (2,3,4) for j in range(8,13)):return False
    return True
def quad(s,t,X,Y):
    m,u=F(9,20),F(13,100)
    B=t*max(F(h*(9-h)**2+s-h,144)+((F(h*(21-h),144)-m)**2+(t-1)*F(max(h,21-h),144)**2)/(4*u) for h in range(13))
    for x in X:
        left=s+t+15-F(sum(x),W)
        for y in Y:
            v=[F(j-i,W)+m for i,j in zip(x[::-1],y)]
            if not any(B/g+sum(phi(h+g,g*(1-u)) for h in v)<=left for g in map(lambda j:F(j,2),range(8,16))):return False
    return True
def run():
    layers11=layers+[(15,31),(20,33)]
    for t,a in layers11:prove(6,9,t,a)
    checkrows(11,grid11[:-1],[F(35,4)]*3+[10,14,18,23,37])
    assert 1+F(198,222)<2 and F(330,222)+F(640,221*119)<2
    for b in range(7,60):assert compare(6,11,profile(6,32,b,7),150,outercap(6,11,b,150),0,True)
    assert redpair(6,11,profile(6,32,60,7),red(6,150,110),0)
    for c in range(40):
        a,b=398-2*c,400-c
        assert a>=320 and min(400-2*c,(a-c+1)//2)>=100
        assert compare(6,11,profile(6,a,b,85),400,exterior(6,11,400,b,True),0,True)
    stats=Counter()
    for t in range(9,400):
        for d in range(1 if t<150 else t-39,t+1):
            c=t-d
            N=t+11+min(c,t//9-1)
            A,B=max(d-c-2,max(a for u,a in layers11 if t>=u)),max(7,d)
            Y=exterior(6,11,t,d)
            def z(a):return max(9,min(d-c,(a-c+1)//2))
            def test(a):
                loss=max(D for l,j,D in grid11 if a>=l and z(a)>=j)
                return compare(6,11,profile(6,a,B,loss),t,Y,N)
            q=test(A)
            stats[q]+=1
            if q:continue
            limit=next(l for l in [32,35,40,45,50,60,75] if l>A and test(l))
            stats[limit]+=1
            for a in range(A,limit):
                for b in range(B,a+t):
                    X=two(6,11,a,b,z(a))
                    q=compare(6,11,[(x,(a+b)*W) for x in X],t,Y,N)
                    if not q and not c and clique(a,b,t,X):q=3
                    if not q and quad(a+b,t,X,Y):q=4
                    assert q,(t,d,a,b)
                    stats['fixed',q]+=1
    print(stats)
if __name__=='__main__':run()
