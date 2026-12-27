from range117 import *
eight=[(9,44,9,17),(13,44,14,17),(17,44,32,22),(24,65,40,28),(30,80,60,34)]
def moment(k,t,c):
    if not c:return [(t*W,)+(0,)*(k-1)]
    d=t-c
    assert t>2*c and k<=13
    h=min(t*Q,d*Q+ceil(F(2*c*Q,d-c)))
    B=d*Q+(c*Q+isqrt(c*c*(c+8)*Q*Q)+2)//2
    l=min(k,c+1)
    bounds=[h]
    for u in range(1,l):
        v=u*((u+c)*(c+4)-c)
        y=ceil(F(c*u*Q+isqrt(c*c*v*Q*Q)+1,u+c))
        bounds.append(min(h+y,B,(u+1)*h))
    bounds=[z*(W//Q) for z in bounds]
    a=[(t+C(i,2))*W for i in range(1,l+1)]
    cap=min([bounds[0]]+[v//i for i,v in enumerate(a,1)]+[(v-d*W)//i for i,v in enumerate(a[1:],1)])
    knots={0,cap,*range(W,l*W,W)}
    for i,v in enumerate(a,1):
        for j,z in enumerate(bounds,1):
            if i!=j:
                assert (v-z)%(i-j)==0
                knots.add((v-z)//(i-j))
    out=set()
    for q in knots:
        if not 0<=q<=cap:continue
        g=min(v-i*q for i,v in enumerate(a,1))
        v=[0]+[min(b,i*q+g) for i,b in enumerate(bounds,1)]
        x=tuple(j-i for i,j in zip(v,v[1:]))+(0,)*(k-l)
        assert tuple(sorted(x,reverse=True))==x and x[-1]>=0
        out.add(x)
    return out
def run():
    assert gap(8,11,13)>=0 and gap(8,12,12)>=0
    prove(8,9,14,44)
    layers(8,14,17)
    grid(11,eight,120)
    estimates(11,[(D,120,D+4,D+10,D+2) for D,a,b,j in eight])
    for c in range(10):
        t=100
        while True:
            u=min(8999,t+t//4)
            N=u+11+c if t<9000 else 0
            a,b,D=t-2*c-2,t-c,t//4
            assert a>=2*D+30 and min(t-2*c,(a-c+1)//2)>=D+6
            assert compare(8,11,profile(8,a,b,D),t,moment(8,t,c),N,True)
            if t==9000:break
            t=u+1
    for b in range(9,140):assert compare(8,11,profile(8,44,b,9),350,outercap(8,11,b,350),0,True)
    assert redpair(8,11,profile(8,44,140,13),red(8,350,290),0)
    for c in range(10,60):
        a,b=348-2*c,350-c
        assert a>=150 and min(350-2*c,(a-c+1)//2)>=66
        assert compare(8,11,profile(8,a,b,60),350,exterior(8,11,350,b,True),0,True)
    finite(8,14,13,350,eight,lambda t:44,17,2,lambda t:t if t<100 else t-10)
if __name__=='__main__':run()
