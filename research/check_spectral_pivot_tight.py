"""Rational checks for spectral-pivot-tight.md. Run with assertions enabled."""
from fractions import Fraction as F
from check_near import upper, root
from check_near_layers import local

def layers(L,q,F0,data):
    assert F0>=110 and q>=9 and 6<=L<=8
    assert sum(row[-1] for row in data)==10**9
    prices=[]
    for j,C,u,v,w in data:
        assert L<=j<=28 and w>=0
        prices.append((j,w,*local(j,q,F(C,100),F(u,10),F(v,1000))))
    assert any(j==L and d<=F0 for j,w,a,b,d,e in prices)
    for n in range(L-1,31):
        U=sum(w*(0 if n<j-1 else e if n<j else a if n==j else b if n==j+1 else d) for j,w,a,b,d,e in prices)
        t=sum(w for j,w,*_ in prices if j>n)
        assert U<10**9*F0
        if not t:continue
        budget=(10**9*F0-U)/t
        assert budget>n+n*n
        start=1-n*n/(budget-n)
        rem=budget-n-n*n-F(n+1,2)
        if rem>0:start=max(start,rem/(rem+F(9*n,8)))
        grid=[start]+[F(i,10) for i in range(10,int(10*q)+1) if i<10*q]+[q]
        def price(a,r):
            v=a+r
            rankprice=v*(v-1)/2+F(1,8)
            return n+n*n*q/((n-1)*r)+(rankprice+(n+1)*r)/a
        for left,right in zip(grid,grid[1:]):
            mid=float(left+right)/2
            qf=float(q)
            def score(r):
                x=mid+r
                return n*n*qf/((n-1)*r)+((x*(x-1)/2+.125)+(n+1)*r)/mid
            best=min(range(1,int(10*q)+1),key=lambda i:score(i/10))
            assert any(max(price(left,F(i,10)),price(right,F(i,10)))<=budget for i in [best]+list(range(1,int(10*q)+1))),(L,n,q,left,right,float(budget))

def verify():
    # k in the calculations is the common lower endpoint, not a loop variable.
    lo, y0, ss = 268, '1.26', '1.95'
    egap, add, shift = '0.83', '0.28', '0.06'
    numer, denom = 2, 5
    if not __debug__:
        raise RuntimeError('Enable assertions')
    def constants(k,s):
        M=1+1/(2*s*root(k))
        H=(1+2*M)/root(k)
        A=F(1)
        d=F('1.590')/((s-1/k)*root(k))
        return A,d,H
    L=6
    weights=[
        [6,614,29,192,307878927],
        [7,610,26,617,190367342],
        [8,606,24,1417,124815125],
        [9,606,23,2166,82244509],
        [10,606,22,3357,59969758],
        [11,606,22,4365,41675583],
        [12,622,21,5810,32796962],
        [13,634,21,6818,24115949],
        [14,646,21,7840,19224244],
        [15,658,21,8870,15319415],
        [16,666,21,10032,12526212],
        [17,678,21,11064,10304356],
        [18,686,21,12229,8680014],
        [19,690,21,13536,7398553],
        [20,698,21,14693,6397907],
        [21,702,21,15994,5695806],
        [22,710,21,17128,5203828],
        [23,714,21,18406,5003122],
        [24,718,21,19670,5106497],
        [25,722,21,20917,5658950],
        [26,726,21,22144,6876820],
        [27,742,21,22834,9086741],
        [28,730,21,24710,13653380]
    ]
    if not __debug__: raise RuntimeError("Enable assertions")
    F0=F(267,2)
    theta=F(39,50)
    assert (17-F(51,4))**2 >= F(536,267)*F(51,4)/F(1493,1000)
    for d in (3,4,5):
        c=min(F((d-1)**2,d-2),F(2*d,d-2))+F(d-1,2*(d-2))
        bound=c*17/theta+F(d*(d-1),4)/(1-theta)+(d-1 if d>=4 else 0)
        assert bound<F0
    k=2*F0+1
    t=1/k
    a,b=F(2),k/F0
    s,y=F(ss),F(y0)
    l=2
    q0=F("12.75")
    rho=q0/F0
    assert q0>=9 and b<=F('2.01') and rho/a<F('.14')
    assert k>=220 and s>1+2*t and y>0
    assert k==268 and L==6
    print("K F0 q0",k,F0,q0,flush=True)
    layers(L,q0,F0,weights)
    assert q0*2 < k and 6<=L<=8 and L*L>=3*(L+2)
    R0=b/F('.56')
    assert 1+10*(L+1)<F0 and F('.56')*F0>=1
    assert q0+R0<k
    for a1 in (F('.9'),q0):
        assert F('.56')*F0+1+a1/2+R0+(R0*R0/2+(L-1)*R0+F(1,8))/a1<F0
    A,d,H=constants(k,s)
    assert A==1 and d<1
    M=1+1/(2*s*root(k))
    def test_cover(left,right):
        T=(1+right)/2
        def evaluate(z,theta,uu,vv,dd,kk,bb,ss,hh,yy,tt):
            S=ss*(1-z)+z*tt
            if S<vv+2/kk or theta*(1-z-dd)<2*vv:return 100
            def endpoint(u):
                J=max(0,theta+u-S+2/kk-dd*yy)**2/(4*theta)
                w=min(F(1,2),hh/(2*J)) if J else F(1,2)
                return u*u/2+S*(1-u)+J+u*(hh*w-J*w*w)-(1-dd-2*u/theta)*yy
            return max(endpoint(uu),endpoint(vv))
        def trial(i):
            z=i/100
            dd=float(d)*(1-z)+z*float(F('1.590')/((T-1/k)*root(k)))
            if z+dd>=1:return 100,1,i
            A=float(s)*(1-z)+z*float(T)-float(right+2/k)+dd*float(y)
            theta=max((A*A+8*float(right*y))**.5+.04,2*float(right)/(1-z-dd)+.00001)
            return evaluate(z,theta,float(left),float(right),dd,float(k),float(b),float(s),float(H),float(y),float(T)),theta,i
        _,th,i=min(trial(i) for i in range(0,100,2))
        theta=F(int(th*100000)+1,100000)
        z=F(i,100)
        dd=d*(1-z)+z*F('1.590')/((T-1/k)*root(k))
        assert 0<=z<=1 and 0<T<=s and theta>0
        assert M*theta<=2*s*root(k)
        return evaluate(z,theta,left,right,dd,k,b,s,H,y,T)
    for j in range(64):
        res=test_cover(F(j,64),F(j+1,64))
        assert res<1/b,(lo,j,float(res),float(1/b))
    bot=F(1)
    ceiling=bot+1+min(F(2,j-1)+(2*j+2)/k for j in range(4,45))+F(".00001")
    assert 2<ceiling<6
    D=max(F("1.46"),1+y/2+12/k+F('.001'))
    fac=upper(1/(4*(D-2/k)))
    assert D>1+y/2+12/k and 4*(D-2/k)*fac**2>=1
    den=D+1-3*t
    e=bot+F(egap)
    threshold=max(D,e-F(shift))
    high=e+F(add)
    assert threshold<=high<=ceiling and threshold>bot and threshold>=D
    assert threshold**2>y+threshold+1/k
    assert 4*threshold*k+6<2*threshold**2*k*k
    assert threshold*k>3 and threshold>1+t
    u=q0*(1-q0/k)
    C=(1-1/(4*k*u))*root(u)/2
    assert C>0
    print('lower C',C,flush=True)
    print("D E1 E2 EH",D,threshold,high,ceiling,flush=True)

    def check_box(r,rr,w,ww,e,emax):
        incidence=min(l/k+rr**2/2,rr/k+l*upper(rr)/root(k))
        extra=F(27,512)*(rr**2+l*l+incidence)/root(k)
        h=min(1,rr+ww)
        gap0=e-bot
        zeta=y+emax*(1-r-w)
        if h<1:
            _,d0,H0=constants(k,e)
            for theta in (e,e+1,e+2):
                if 2*h>=theta*(1-d0):continue
                assert theta*(1+1/(2*e*root(k)))<=2*e*root(k)
                def local(u):
                    return (u*u/2+emax*(1-u)+u*H0/2+(theta+u-e+2/k)**2/(4*theta)-1/b)/(1-d0-2*u/theta)
                zeta=min(zeta,max(0,local(h),local(r+w)))
        A=upper(h*h+min(emax+y,h*e+zeta))
        R=min(F(5),A*h/(gap0-h)) if h<gap0 else F(5)
        assert h*(6+h+h*((A*upper(6/e)+5)/(6-bot))**2)<25
        for _ in range(5):
            op=upper(6+h+h*((A*upper(6/e)+R)/(6-bot))**2)
            R=min(R,op*upper(h))
            tail=(A*upper(6/e)+R)/(6-bot)
            if 4*h*tail**2<=6+h:
                R=min(R,upper(h*(6+h)))
            else:R=min(R,h*tail+(6+h)/(4*tail))
        pos=(1+A/(2*gap0))*rr+h*(A+R)*upper(rr)/(gap0**2*root(k))
        G=rr+t+ww+2*t
        H=emax*(emax-t-r)+D*max(0,D-2*t-w)
        c0=(emax+upper(emax*emax+16*(y+emax)))/2
        # Y rows to covered columns: sum r_S with allowance for two.
        A1=rr*(rr+2/k)
        # T0 covered-covered costs except pairs I subset R
        ih=min(rr*ww,ww/k+rr*upper(ww/k))
        B2=(zeta+A1+2*emax*ww)**2/4 +rr*zeta*upper(c0/k)/2+2*(zeta+1/k)*ih+4*emax*rr*ww/k
        B=min((y+emax*(1+ww))/2,upper(B2))+upper(rr*ww/k)
        assert H>0
        # Propose a tangent and a lower bound for its zero.
        aa=emax-t-r
        bb=max(F(0),D-2*t-w)
        p=F('0.38')*min(emax*aa/bb,D*bb/aa) if bb else F(0)
        assert aa>0 and bb>0 and p>0
        ga=p*bb/(emax*aa)
        gb=p*aa/(D*bb)
        assert 0<ga<1 and 0<gb<1
        off=zeta*(4*zeta+2*emax*ww+4*rr/k)
        err=upper(2*(off*max((1/(1-ga))**2+(p/D/(1-gb))**2,(1/(1-gb))**2+(p/emax/(1-ga))**2)+aa*bb*zeta**2/2*((p/emax/aa/(1-ga))**2+(p/D/bb/(1-gb))**2))/k)
        total=aa+bb
        taper=F('.82')
        efficiency=taper*(2-taper)
        factor=F('.765')
        loss=upper(c0*zeta*(zeta+emax*(rr+2*ww))/k)/total
        # Replace the old three-step contribution after weighting its rows and columns.
        assert 0<taper<1 and 0<factor<1
        B=min(B,factor*B+taper*loss)
        fg,fh,fb,fe,fp=map(float,(G,H,B,err,p))
        delta=float(ww/root(k))
        base,cap=2.,2.7
        for _ in range(8):
            cap-=(cap**3-fg*cap-fh*cap/(cap**2+fp)-fb-fe*base/(base**2+fp)-cap*delta-(cap-base-.001)*(float(ww)-delta))/(3*cap**2-fg+fh*(cap**2-fp)/(cap**2+fp)**2)
            base=cap-(cap**3-fg*cap-fh*cap/(cap**2+fp))/(3*cap**2-fg+fh*(cap**2-fp)/(cap**2+fp)**2)-.001
        cap=F(int(cap*100000)+4,100000)
        base=F(int(base*100000),100000)
        phi=cap**3-G*cap-H*cap/(cap**2+p)
        slope=3*cap**2-G+H*(cap**2-p)/(cap**2+p)**2
        assert base**2>=p and slope>0 and 1<base<=cap-phi/slope<cap and base**2>=max(emax,D) and 3*(base**2+p)**2>H,(lo,r,w)
        zero=cap-phi/slope
        assert slope>ww and phi>B+err*base/(base**2+p)+zero*ww/root(k)+(cap-zero)*ww,(lo,r,w)
        # Uniform scalar comparison on the low-degree branch.
        scale=total/efficiency
        if (slope**2>32*factor**2*scale*(G+scale)
            or 27*(slope*zero)**2<4*(G+(1-factor**2)*scale+slope)**3):
            return False
        cost=(base-1/base)*root(q0)/2-1
        assert cost>0
        mixed=ih+2*rr*ww/(e*k)
        def load_bound(x,c):
            d=zeta/(2*e*k)
            return mixed+d+upper(d*d+c*x*x*zeta/k)
        LA=load_bound(rr,(e+D)/(e*e))
        LB=load_bound(ww,(emax+e)/(e*e))
        v=max(0,r*(1-1/(e*k))-LA/base**2-incidence/e)
        vb=max(0,w-LB/base**2-ih/e)
        def debit(v,p):
            c=(A+R)/(gap0*root(e*k))
            assert 0<=v<=p
            val=max(0,root(v)-c*upper(p))
            if 2*c*c<=1:
                val=max(val,(1-c*c)*root(v)-c*upper((1-c*c)*(p-v)))
            return max(0,val**2-p*upper(p)/(2*e*root(k)))
        alpha=ww+incidence/l
        neg=upper(zeta+3*h/k+h*alpha)/den+upper(alpha)*(fac+upper((3*h*fac)**2+h*zeta/(e+D-h-2/k)**2)/den)
        W=pos+extra+l*neg**2/(4*cost)
        da,db=debit(v,rr),debit(vb,ww)
        def penalty(x):
            return 1-upper(max(0,1-x))
        old=penalty(da)+db/2
        x0=rho/b
        x1=rho/a
        split=max(F('.06'),x1+F('.01'))
        assert x1<split<F(1,2)
        smallB=max(old,db/(2*split),penalty(da/(1-x0)))
        smallA=max(old,db/(2*(1-x0)),penalty(da/split))
        costA=(base-1/base)*root(k*(1-split)/split)/2-1
        WA=pos+extra+l*neg**2/(4*costA)
        return cap+max(-base*old+W/root(k*split*(1-split)),-base*smallA+WA/root(q0*(1-x1)),-base*smallB+W/root(q0*(1-x1)))<C
    pivot=F(numer,denom)
    assert 0<pivot<1
    stack=[(F(0),F(0),F(1))]
    boxes=0
    while stack:
        r,w,length=stack.pop()
        if r+w>1:continue
        def verify_range(left,right,depth=0):
            if check_box(r,r+length,w,w+length,left,right):return True
            if depth>=7 or left==right:return False
            mid=(left+right)/2
            return verify_range(left,mid,depth+1) and verify_range(mid,right,depth+1)
        if length<=F(1,8) and verify_range(high if r+w>pivot else threshold,ceiling if r+w+2*length>=1 else high if r+w+2*length>=pivot-F(1,100) else threshold):
            boxes+=1
            continue
        assert length>F(1,4096),(lo,float(r),float(w))
        u=length/2
        stack.extend((r+i,w+j,u) for i in (0,u) for j in (0,u))
    print("accepted rectangles",boxes,"C",C,flush=True)


if __name__=="__main__":
    verify()
