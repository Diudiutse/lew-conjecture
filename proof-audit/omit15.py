from omit import gap
from pivcover import up,F,C
def small(t,j,h):
    x=1+F(C(6-j,2),t)
    a=F(h*(31-h),289)
    b=F(h*((14-h)**2-1)+100,289)
    return 4*x*(x+j-1-a)-(a-F(16,25))**2-4*b-(t-1)*F(324,289)**2
def big(t,j,g,typ):
    p=19
    gam=[g]*4+[g+32]*2
    z=[g/a for a in gam]
    d=sum(z)
    a=g+1-j+F(8,p)
    T=t+C(6-j,2)
    if typ==0:
        e=t*(t-1)-2*(t-3)
        v=(sum(i*i for i in z)-d*d/t)*(63*e+t*(t-1))
        K=64*d+up(v)+(t-1)*(t-d)/2
        return T-K/(p*g)-(t*a*a+e*F(20,19)**2)/(4*g*F(37,38))
    K=64*t if typ==2 else 48*d+16*t
    lam=sorted(([t-1]+[-1]*(t-1)) if typ==1 else ([1-t]+[1]*(t-1)),reverse=True)
    total=K/(p*g)
    for l,h in zip(lam,gam):
        u=a+l+F(t-1,p)
        b=h*F(75,76)
        w=max(0,min(1,u/(2*b)))
        total+=w*(u-w*b)
    return T-total
if __name__=='__main__':
    assert gap(6,15,5)>0
    z=min(small(t,j,h) for t in range(6,9) for j in range(6) for h in range(17))
    assert z>0
    print(z)
    for typ,params in enumerate([[16,16,17,19,21],[18,18,20,21,22],[18]*5]):
        z=min(big(t,j,F(g,4),typ) for t in range(6,9) for j,g in enumerate(params,1))
        assert z>0
        print(typ,z)
