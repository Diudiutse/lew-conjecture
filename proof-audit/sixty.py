from band import *
def run(k,mode,interval=None):
    low=mode<2
    tight=mode==3
    s=lambda t:t*k//(50 if tight else 100)
    u=(k-1)**2//2+1
    t=t0=s(86 if tight else 150)
    a=(k-1)**2//4
    h=k-2
    early=False
    if low:
        left,r=(s(135)+1,s(190)) if mode==0 else (s(190)+1,s(240))
        if not mode:
            covers=[(3,4,s(375))]
            D,G=s(320),s(180)
            B,h=s(355),s(80)
            ordinary=[(1000,155)]
        else:
            a=42*k*k//100
            covers=[(3,5,s(420)),(4,8,3*k)]
            D,G,H=map(s,(360,230,90))
            B=s(320)
            ordinary=[(690,175),(915,355)]
        ordinary=[(205,0),(240,12),(310,43),(515,115)]+ordinary
        J=[0,s(515),s(275)]
        groups=[(205,515,193),(515,0,355 if not mode else 320)]
        v=covers[0][2]
        assert D<=min(3*a//5-18,3*a//4-25,v-25)
        assert G<=min(2*a//5-27,a//2-41,5*v//6-60,v-60)
        if mode:assert H<=min(a//5-36,a//4-57,2*v//3-95,3*v//4-91,3*k-91)
        cap=s(115)
    elif tight:
        left,r=interval or (s(120)+1,s(140))
        early=(k,left) in [(47,104),(47,108),(48,106),(49,108)]
        h=k-(6 if early else 4)
        a=38*k*k//100
        covers=[(i,i+1,s(v)) for i,v in enumerate([368,266 if k==47 else 265,196],2)]
        top={47:175,48:180,49:186}.get(k,193)
        ordinary=[(90,9),(95,11),(104,15),(120,21),(155,32),(200,48),(235,65)]
        J=[0,s(340),s(240),s(144)]
        B=s(152)
        L,M=map(s,(210,94)) if k>=49 else (J[2]-23,J[3]-47)
        groups=[(86,104,77),(104,120,83),(120,155,88),(155,200,107),(200,235,135),(235,740,152),(740,0,top)]
        assert all(s(740)>=i*s(top)+J[i] for i in range(1,4))
        cap=s(65)
    else:
        left,r=s(240)+1,s(272)
        covers=[(2,3,s(625)),(3,5,s(460)),(4,6,s(305))]
        ordinary=[(161,0),(167,5),(179,11),(213,23),(270,55),(320,80),(450,120),(535,140),(660,185),(703,230),(719,230)]
        J=[0,s(530),s(365),s(235)]
        B=s(348)
        L,M=s(320),s(145)
        groups=[(161,213,156),(213,270,158),(270,320,190),(320,535,200),(535,0,348)]
        cap=s(140)
    q=len(J)-1
    e=[1,7,1,4][mode]
    assert (e+1)*a<=e*u and left<=r and u>2*cap+r and k<=s(groups[0][2])>cap+3
    def enough(j,x,y):
        if j==1:return x<u*y
        if tight:return 8*x<=y*(2*k-9*j+3)**2 and 2*k>9*j-3
        return x*2*j<=y*(k-2)**2
    for w,n,v in covers:
        assert v>=2*k-4+4*tight
        e+=n-1
        for j in range(1,w+1):
            l=n-j+1
            assert l>=2 and enough(j,l*(v+(w-j)*(v+w)),l-1)
    assert B>=2*k and B>J[q]+q+1 and cap<=J[q]
    for j in range(1,q+1):
        z=B+1 if low else s(top) if tight else B if j==1 else J[3]+5
        if not low:assert 2*j<z<=B or tight and z>=B
        if j<q:assert J[j]-min(B,z)+j+1<=J[j+1]
        x=max(J[i]+(i-j)*z for i in range(j,q+1))
        assert enough(j,2*x+r,1)
    m=(2*(left-e)+2)//3-1 if low else (left-e+1)//2-2
    if not low:
        v,w,z=[x[-1] for x in covers]
        assert a>=v>=w>=250 and w>=z
        best=[min(v-25,3*a//5-18,3*a//4-25),min(w-49,2*a//5-27,a//2-41,3*v//4-49),min(z-82,a//5-36,a//4-57,v//2-73,3*w//4-82)]
        D,G,H=best if k<=48 else map(s,(322,210,108) if tight else (530,330,145))
        assert all(x<=y for x,y in zip([D,G,H],best))
    X=profile(k,a+k+1,k+1,D,G,*([H] if mode else []))
    assert min(gap(k,i,t0-1) for i in (2,r,r+1))>=0
    N=lambda end:r+end+(end+t0-1)//t0 if end else 0
    ans=[]
    for end,c in ordinary:
        if c:
            l,w,d=next(row for row in groups if not row[1] or row[1]>=end)
            assert t>=s(l) and t-s(c)>=s(d) and s(c)<=(cap if end<=(515 if low else 235 if tight else 535) else J[1])
        ans.append(compare(k,r,X,outside(k,t,s(c)),N(s(end))))
        t=s(end)
    if low:
        L=s(235)
        assert min(J[1]-238,19*J[1]-36*L,3*J[1]-5*J[2],J[2]-L-18)>=0
        ans.append(compare(k,r,X,profile(k,t,t-J[1],L)))
    else:
        for end,c,z in ([(u,None,None) for u in (280,310,322,330,360,420,610)] if tight else [(730,371,9),(750,382,20),(767,402,37),(832,419,50),(990,484,115),(1300,642,240)]):
            c=t-B if c is None else s(c)
            l=t-B-isqrt((B-2)**2+8*(t-1))-1 if z is None else s(z)
            assert t-B>=c and (l<=0 or (t-l>=B and (t-l-B)**2>=(B-2)**2+8*(t-1)))
            Y=profile(k,t,t-c,l) if l>0 else outside(k,t,c)
            ans.append(compare(k,r,X,Y,N(s(end))))
            t=s(end)
        T=J[1]+B
        assert J[2]>=198 and min(J[2]-23,T//2-14,3*J[1]//4-23)>=L
        assert min(J[3]-47,T//4-21,J[1]//2-39,3*J[2]//4-47)>=M
        ans.append(compare(k,r,X,profile(k,T,B,L,M)))
    assert all(t>=J[i]+i*B for i in range(1,q+1))
    for lo,end,d in groups:
        if k<=49 and lo==740 and not early:h=46 if k==49 else k-2
        assert 2<=h<=min(m,k-2)
        E=s(d)-q-1-isqrt(m*(m-1)//(m-h+1))
        ans.append(compare(k,r,None,outside(k,s(lo),0),N(s(end)),h,E))
    print(k,mode,left,r,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
if __name__=='__main__':
    for mode in range(4):
        for k in range(55 if mode==2 else 50,55 if mode==3 else 70):run(k,mode)
    for k,ends in [(47,[103,107,111,120,125]),(48,[105,114,125,134]),(49,[107,120,137])]:
        for i,j in zip(ends,ends[1:]):run(k,3,(i+1,j))
