from range136 import *
def verify(g,y,q,h,f):
    u,v,w=6*q+12,3*y,6*y
    A=g-4*Q
    B=g-h
    K=A*B-w*Q**2
    J=((y-3-f)*q*q-30)*(q-2)*K-q*q*Q*(B*u+A*v)
    return A>0 and K>0 and J>=0 and J**2>=4*w*u*v*(q*Q)**4
def analytic(z):return z-(2 if z<=26 else 3 if z<=50 else 5 if z<=70 else 15)
def test(amin,zmin,bmin,ymin,F0):
    for tail in (False,True):
        stats=Counter()
        for a in ([0] if tail else range(amin,180)):
            for z in range(zmin,100 if tail else a):
                if tail:delta=Q*analytic(z)
                else:
                    b=a+20
                    v=rho(up(13,a,a-z),a+13)
                    delta=a*Q-v-ceil(F(2*a*Q,b*(2*b-a-3)))
                    for d in range(max(bmin,a-z),b):
                        x=head(13,a+d,d)
                        cap=min((a+d+1)*Q,x+min(x,v))
                        if 2*d>a+3:cap=min(cap,d*Q+v+(2*a*Q-1)//(d*(2*d-a-3))+1)
                        delta=min(delta,(a+d)*Q-cap)
                for q in range(1,1+(z if tail else min(z,a-z))):
                    y=z-q
                    if y<ymin:stats[0]+=1;continue
                    H=head(13,z,q)
                    used=False
                    for f in ([F0] if F0 else range(min(17,y-8),4,-1)):
                        g=delta-f*Q
                        assert g>=3*Q
                        if (g-H)*(g-2*Q)>=(3*z+2)*Q**2-H*Q:break
                        used=True
                        h=min(q,y,max(11,y-f)) if not F0 else min(q,y)
                        assert q>2 and verify(g,y,q,up(13,y,h),f),(a,z,q,f)
                    stats[2 if used else 1]+=1
        print(amin,tail,stats,flush=True)
if __name__=='__main__':
    for z,b in [(26,2),(50,3)]:
        assert F(2*z,180-2*z)+F(193,180-z)+F(360,(180-z)*(177-2*z))<b
    assert 1+F(138,112)+F(193,110)+F(360,110*37)<5
    for row in [(100,45,80,13,0),(78,39,78,28,8),(60,22,52,14,4)]:test(*row)
