from signed42 import *
ends=[36,39,42,46,50,52,58,62,64,70,73,75,77]
def run(k,left,mode):
    u=(k-1)**2//2+1
    s=lambda i:k*i//100
    a=(2*k-15)**2
    v=min((k-1)**2//6-2,a//16)
    start=165
    d0=s(193);cap=s(115)
    if not mode:
        A=u//2;n=left-7
        r,B,J,U=map(s,(125 if k==24 else 135,250,412,207) if k<=25 else (145,270,440,230) if k<=28 else (165,312,525,265) if k<=32 else (180,365,525,265))
        w=min((4*u-1)//15-2,3*a//64-2,(k-12)**2//3)
        cover(k,u,2,3,v);cover(k,u,3,5,w)
        ns=[A+k+1,A,v,w]
        G=int(prefix(ns,[5,4,3],False))
        D=min(v-24,A//2-14,G+2*k)
        assert prefix(ns,[5,4],False)>=D
        X=profile(k,A+k+1,k+1,D,G)
        bands=[(880,300),(1090,410)]
        ps=[4,3]
    elif mode==1:
        A=3*u//4;n=left-5
        r=[26,29,32,35][k-22]
        U=(a//8-r)//2;B=(u-r-1)//2-U;J=B+U-2
        cover(k,u,2,3,v)
        ps=[3,2]
        D=int(prefix([A+k+1,A,v],ps,False))
        X=profile(k,A+k+1,k+1,D)
        bands=[(880,285),(1090,385),(1350,380),(1650,380),(2050,380),(2600,380)]
    else:
        n=left-12;A=2*u//3
        r=ends[k-24]
        low=k<=25
        v=min(a//12-1,(u-1)//2-2)
        w=min((2*k-24)**2//12-2,a//16-6)
        exchange(k,2,v,5,[2]);exchange(k,3,w,7,[2,2])
        ps=[[F(18,5),F(5,2)],[F(19,5),F(14,5),F(7,4)]] if low else [[5,4],[5,4,3]]
        def link(b):return profile(k,A+b,b,*[int(prefix([A+b,A,v,w],p)) for p in ps])
        X=link(k+1)
        start=200;d0=s(175);cap=d0-4
        U=min((u-r-1)//4+2,(a//8-r)//2+5)-5
        B=(u-r-1)//2-U if low else U+5
        J=B+U-2
    assert left<=r and k<=d0<=B and cap<=J and d0>cap+3 and u>r+2*cap
    cuts(k,r,u,[J,U],B,B)
    t=s(start);N=check(k,r,t)
    ans=[]
    if mode==2:
        for b in [245,285,340,420,515]:
            c=min(t-d0,cap)
            assert c>0
            ans.append(compare(k,r,X,outside(k,t,c),N(s(b))))
            t=s(b)
        for b in [570,620,670,720,780,840,910,1000,1100,1250]:
            D=t-B-isqrt((B-3)**2+8*(t-1))
            Y=profile(k,t,B-1,D) if D>0 else outside(k,t,t-B+1)
            ans.append(compare(k,r,X,Y,N(s(b))))
            t=s(b)
        assert t>=max(B+J,2*B+U)
        T,b,H=(1300,300,600) if low else (1800,400,800)
        L=int(prefix([B+J,J,U],[4,3]))
        t=B+J
        for end in ([350] if low else [])+[750,T]:
            assert t<end
            ans.append(compare(k,r,X,profile(k,t,t-J,L),N(end)))
            t=end
        assert 2*H<=2*T-2*(b+1+isqrt((b-2)**2+8*(T-1)))
        ans.append(compare(k,r,X,profile(k,T,b,H)))
        ans.append(compare(k,r,link(b),profile(k,T,T-J,L)))
    else:
        for b,c in [(205,0),(240,12),(310,43),(515,115),(690,150)]+bands:
            if c:assert t-s(c)>=(d0 if b<=515 else B) and s(c)<=(cap if b<=515 else J)
            ans.append(compare(k,r,X,outside(k,t,s(c)),N(s(b))))
            t=s(b)
        assert t>=max(B+J,2*B+U)
        L=int(prefix([t,J,U],ps,False))
        assert L>=U-(12 if mode else 18)
        ans.append(compare(k,r,X,profile(k,t,t-J,L)))
    m=(2*n+2)//3
    m1=(n+1)//2-1
    assert n-1>=m>m1>=1
    t=s(start if mode==2 else 205)
    for end,d in [(515,d0),(1500,B),(0,B)]:
        es=spectrum(m-1 if end else m,d-2)
        if not end:
            big=min(t-J,(t-U)//2)
            assert big>=B
            for i,x in enumerate(spectrum(m1,big-2)):es[i]=max(x,es[i])
        ans.append(compressed(k,r,outside(k,t,0),N(s(end)),es))
        t=s(end)
    print(k,mode,left,r,n,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
    return r+1
if __name__=='__main__':
    for k in range(22,37):
        left=max(24,pars(k)[0]+1)
        if k>=24:left=run(k,left,0)
        if k<=25:left=run(k,left,1)
        if k>=24:left=run(k,left,2)
