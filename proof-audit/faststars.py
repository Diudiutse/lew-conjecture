from profile5 import cases,run5
from stars5 import check,C,cost,isqrt
if __name__=='__main__':
    for m in range(28,30):
        for p in range(8,m-18):
            for row in run5(m,p):
                r=check(m-p,p,p,row)
                assert r is None,(m,p,r)
            print(m,p,'ok',flush=True)
    for y in (19,20):
        for x in range(C(y,2)+2*y+1):
            w=4*(y+2*x)-(y+10)**2
            if w<=0:continue
            j=min(y+2,2+isqrt((w-1)//4))
            for row in cases(y,y+2,j,x,y-11,cost(y,x)):
                r=check(y,y+2,30-y,(j,x,2*y-9,None,row))
                assert r is None,(y,r)
        print(y,'ok',flush=True)
    for p in (8,9):
        for row in run5(30,p):
            r=check(30-p,p,p,row)
            assert r is None,(30,p,r)
        print(30,p,'ok',flush=True)
