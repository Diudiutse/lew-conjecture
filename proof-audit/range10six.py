from range9 import *
rows=[(26,7,4),(28,7,5),(32,12,8),(36,14,9),(40,16,12),(60,20,16),(100,40,30)]
layers=[(9,26),(10,27),(11,28),(12,29),(16,32)]
def checkrows(r,rows,E):
    pts=rays=0
    for (A,j,D),e in zip(rows,E,strict=True):
        for a in range(A,100):
            for b in range(7,a+20):
                pts+=1
                assert cap2(6,r,a,b,j)<=(a+b-D)*Q
            h=up(r-1,a,a-j)
            z=(h+isqrt(h*h+4*(a+r-1)*Q*Q)+2)//2
            b=a+20
            rays+=1
            assert z+F(2*a*Q,b*(2*b-a-3))<=(a-D)*Q
        if j in (7,9):
            assert j-F(2*j,100-2*j)>=e
            j+=1
        assert j-1-F(2*(j-1),102-j)>=e
        assert e-F(99+r,100-e)-F(200,61*19)>=D
    print(r,pts,rays,flush=True)
def run():
    for t,a in layers:prove(6,9,t,a)
    checkrows(10,rows,[F(33,5)]*2+[10,12,14,18,37])
    for b in range(7,80):assert compare(6,10,profile(6,32,b,5),200,outercap(6,10,b,200),0,True)
    assert redpair(6,10,profile(6,32,80,5),red(6,200,170),0)
    for c in range(30):
        a,b=198-2*c,200-c
        assert a>=100 and min(200-2*c,(a-c+1)//2)>=40
        assert compare(6,10,profile(6,a,b,30),200,exterior(6,10,200,b,True),0,True)
    stats=Counter()
    for t in range(9,200):
        for d in range(1,t+1):
            c=t-d
            N=t+10+min(c,t//9-1)
            A,B=max(d-c-2,max(a for u,a in layers if t>=u)),max(7,d)
            Y=exterior(6,10,t,d)
            def z(a):return max(7,min(d-c,(a-c+1)//2))
            def test(a):
                loss=max(D for l,j,D in rows if a>=l and z(a)>=j)
                return compare(6,10,profile(6,a,B,loss),t,Y,N)
            q=test(A)
            stats[q]+=1
            if q:continue
            assert A<45 and test(45)
            for a in range(A,45):
                for b in range(B,a+t):
                    assert both(6,10,a+b,t,two(6,10,a,b,z(a)),Y,N,stats)
    print(stats)
if __name__=='__main__':run()
