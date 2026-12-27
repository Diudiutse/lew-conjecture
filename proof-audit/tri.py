from band import *
def run(k):
    early=k<90
    s=lambda i:i*k//100
    r=s(285 if early else 270)
    r0=s(240)+1
    a=3*k*k//8
    u=(k-1)**2//2+1
    v=(455*k+99)//100 if early else s(354)
    assert 5*a<=4*u and a>=v>=318
    for i in range(1,5):
        l=9-i if early else 2
        assert 2*i*l*(v+(4-i)*(v+4))<=(l-1)*(k-2)**2
    D,G,H=map(s,(420,260,120) if early else (320,200,90))
    assert a>=5*(D+36) and a>=4*(D+57) and v>=D+25 and 3*v>=4*(G+49) and v>=2*(H+73) and 3*v>=4*(H+82)
    X=profile(k,a+k+1,k+1,D,G,H)
    t=t0=s(150)
    assert min(gap(k,j,t-1) for j in (2,r,r+1))>=0
    if early:
        e,m0,b,cap=11,2,s(348),s(140)
        groups=[(161,270,156),(270,320,190),(320,535,200),(535,0,348)]
        ordinary=[(161,0),(167,5),(179,11),(213,23),(270,55),(320,80),(450,120),(535,140),(700,185),(720,215)]
        small=[(740,372,12),(790,392,30),(990,442,70),(1300,642,240)]
        T,j1,j2,j3,x,y=map(s,(720,465,315,210,275,130))
        assert j1-b+2<=j2 and b>j2+4
        J=[0,j1,j2,j3]
    else:
        e,m0,b,cap=8,3,s(390),s(115)
        groups=[(192,550,180),(550,0,390)]
        ordinary=[(192,0),(218,12),(300,38),(550,115),(820,160)]
        small=[(910,430,24),(1320,520,110)]
        T,j1,j2,j3,x,y=map(s,(820,380,220,140,190,80))
        assert b>j1+4
        J=[0]+[j1]*3
    assert s(groups[0][2])>cap+3 and u>2*cap+r and b>=2*k-4
    for i in range(1,4):
        q=max(J[l]+(l-i)*(b+1) for l in range(i,4))
        assert 2*i*(r+2*q)<=(k-2)**2
    m=(r0-e+1)//2-m0
    assert m>=k-2
    loss=isqrt(m*(m-1)//(m-k+3))+1
    N=lambda U:r+U+(U+t0-1)//t0 if U else 0
    ans=[]
    for end,c in ordinary:
        if c:
            lo,hi,d=next(g for g in groups if not g[1] or g[1]>=end)
            assert t>=s(lo) and t-s(c)>=s(d) and s(c)<=(cap if hi else j1)
        ans.append(compare(k,r,X,outside(k,t,s(c)),N(s(end))))
        t=s(end)
    assert t==T
    for end,c,l in small:
        assert t-b>=s(c) and t-s(l)-b>=0 and (t-s(l)-b)**2>=(b-2)**2+8*(t-1)
        ans.append(compare(k,r,X,profile(k,t,t-s(c),s(l)),N(s(end))))
        t=s(end)
    assert all(t-i*b>=z for i,z in enumerate([j1,j2,j3],1))
    assert j2>=198 and min(j2-23,T//2-14,3*j1//4-23)>=x and min(j3-47,T//4-21,j1//2-39,3*j2//4-47)>=y
    ans.append(compare(k,r,X,profile(k,T,T-j1,x,y)))
    for l,U,d in groups:ans.append(compare(k,r,None,outside(k,s(l),0),N(s(U)),k-2,s(d)-3-loss))
    return k,r,sum(z for z,w in ans),min(w for z,w in ans)
if __name__=='__main__':
    for k in range(70,125):print(run(k),flush=True)
