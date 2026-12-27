"""Exact scalar certificate for fifth-amplified.md."""
from fractions import Fraction as R
from check_fifth_core_floor import bound, target


def check(positive, rows):
    D=27 if positive else 30
    left=R(0)
    margins=[]
    for endpoint,U,C,V,alpha in rows:
        right=R(endpoint,512)
        u,c,v,a=R(U,4),R(C,4),R(V,4),R(alpha,20)
        assert left<right<=5 and not any(left<i<right for i in range(1,5))
        mid=(left+right)/2
        eta=min([R(8)]+[1+(10-target(x)+R(9,10))/(4-x)
                        for x in (left,right) if x<4])
        assert 1<=eta<=8 and a>=1 and u>0 and v>=max(u,2*a)
        assert (v-u)*right/2+eta*(a-1)**2/4<=4
        if positive:
            F=bound(10,"positive",u,c)
        else:
            F=max(bound(10,kind,u,c) for kind in ("proper","negative"))
        for x in (left,right):
            assert (eta-1)*(4-x)<=10-target(x)+R(9,10)
            assert (eta-1)*(5-x)<=10-target(x)+10
            val=((c+v)*x+(u-v)*mid*(2*x-mid)/4+F/(4*u)-10
                 +D/(v+a*eta)+eta*(a-1)**2/a)
            assert val<target(x),(positive,x,val,target(x))
            margins.append(target(x)-val)
        left=right
    assert left==5
    print("positive" if positive else "other",len(rows),min(margins))


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    check(False,[
        (512,30,6,30,23),
        (768,21,-2,21,25),
        (1024,13,-2,13,29),
        (1280,11,-2,11,27),
        (1536,12,-4,12,30),
        (1568,12,-4,12,30),
        (1600,12,-4,12,30),
        (1616,12,-4,12,29),
        (1632,12,-4,12,29),
        (1648,12,-4,12,29),
        (1664,12,-4,12,29),
        (1680,12,-4,12,29),
        (1696,12,-4,12,29),
        (1712,12,-4,12,28),
        (1728,12,-4,12,28),
        (1744,12,-4,12,28),
        (1760,12,-4,12,28),
        (1792,12,-4,13,27),
        (2048,11,-4,18,25),
        (2560,11,-6,17,22),
    ])
    check(True,[
        (256,45,8,45,21),
        (512,28,0,28,23),
        (640,23,-2,23,24),
        (704,21,-2,21,24),
        (768,16,-2,16,26),
        (896,12,-2,12,28),
        (1024,11,-2,11,27),
        (1536,11,-4,11,27),
        (1792,11,-4,12,29),
        (2048,11,-4,18,24),
        (2560,11,-6,17,22),
    ])
