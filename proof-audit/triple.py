from giants import *
def concentration(l,c):
    z=1+F(1,l)+F(2,121);N=F(l*(c-1),l-2)
    for j in range(16):
        H=j+2
        A=F(1000,isqrt(int((j*j+8*N/(l-1))*10**6)))
        B=A*min(1+2/z/(l-2),1+(1-(2/(A*H)-1)/121)/z)
        if j:B=min(B,F(1,j))
        a=(1/A-j)/2;b=(1/B-j)/2
        assert 0<=b<=a and A<=F(2,H)
        assert 2*A>=(B-A)*z*(l-2) and (B-A)*z+(F(2,H)-A)/121<=A
        assert (l-1)*A*a*a+(16-l)*B*b*b+2*N*A<j+C(16-j,2)
        assert H*(121-j)-1-N/8>=F(H*H,2)
def run(r):
    k=16;N=check(k,r,35 if r==27 else 34)
    M,L={27:(39,45),28:(33,45),29:(30,40)}[r]
    pair(k,r,47,M);split(k,2,86,M,2,True)
    f={27:30,28:39,29:35}[r]
    split(k,2,94,f,1,True);split(k,3,70,max(32,f),3,True)
    rows=[]
    def test(t,c,T=0,ds=(),es=None):
        Y=profile(k,t,t-c,*ds,dominant=True)
        try:rows.append(compressed(k,r,Y,N(T),es) if es else compare(k,r,X,Y,N(T)) if T else angle(k,r,X,Y))
        except AssertionError:
            print('bad',r,b,n,t,c,T,ds,es,flush=True);raise
    def link(b,n):
        if n==357:
            cs=[b+n,n,237,118]
            d,g=prefix(cs,[4,3]),prefix(cs,[4,3,2])
            assert d>=190 and g>=93
        elif n==301:
            cs=[b+n,n,182,63]
            ps=[F(i,100) for i in ([350,259,159] if b==120 else [326,255,153])]
            d,g=prefix(cs,[F(7,2),F(5,2)]),prefix(cs,ps)
            assert d>=160 and g>=(42 if b==120 else 44)
        else:d,g=losses(b+100,100,83,63,b)
        return profile(k,n+b,b,d,g,dominant=True)
    assert (1200+120-8*44)**2>64*(42**2+8*1199) and 2*(1200+120-8*44)>512
    for b,m in [(17,44),(45,60),(60,70),(70,90),(90,120),(120,120)]:
        n=100 if b<120 else 203
        X=link(b,n)
        a=(M if n==100 else L)-1
        for t in (range(35,111,2) if r==27 else range(34,90)):test(t,max(0,t-a),t+(2 if r==27 else 1))
        t=85 if r==27 else 76
        for T in [*range(t+(1 if r==29 else 3),281,1 if r==29 else 3),350,420,500,600,800,1200,0]:
            if b==17 and not T:break
            c=max(48 if n==100 or r==29 else 43,t-m)
            H=F(inv(t,m),W)
            d=t-2*H
            if r==27 and (181 if n==100 else 220)<=t<280:
                d=max(d,prefix([181,61,23] if t<190 else [190,70,28],[3,F(5,2)]))
            if r>=28 and (151 if r==28 else 130)<=t<280:
                def piece(x):return min(r,x-a)
                v=max(c,t//3+1)
                if piece(c)>0:
                    d=max(d,min(F(t,5)-8,v-F(U(1,v,piece(v)),Z)-4,c-F(U(1,c,piece(c)),Z)-F(1,10)))
                if r==29 and n==100 and t<240:
                    c2=max(55,t-m)
                    test(t,c2,T,[max(t-2*H,losses(t,c2,27)[0])])
            test(t,c,T,[d,t-3*H] if t>=420 and b<=45 and t>3*H else [d] if d>0 else [])
            t=T
        if r==29 and b==90:test(240,120,269,[F(51,2)])
    cases={27:[(100,81,45,99,43),(203,68,37,78,36),(301,57,28,60,27)],28:[(100,89,49,103,47),(203,80,42,85,41),(301,72,32,71,32)],29:[(100,89,51,101,51),(203,80,46,81,46),(357,72,32,71,32)]}[r]
    windows={27:[(100,85,42)],28:[(100,125,65)],29:[(100,111,73),(301,156,37)]}[r]
    for j,(n,c,q,u,v) in zip([7,5,4],cases):
        if r==27:assert 113*(j-2)>j*(c-1)
        else:concentration(j,c)
        D=c-q+1;s=ceil(F(95*(j-3),j-1))
        assert D>=f and min(116+D,D-2+s)>=u and s>=v
        if D-3<v:
            z=s+D-2-v
            assert j>=5 and 120>=z>=D>=max(f,32)
            y=ceil(F(71*(j-4),j-2))
            assert min(D+z-5+y,111+D+z)>=u and min(D-3+y,D+z-7)>=v
        if r==29 and j==7:windows.extend([(100,122,51),(105,106,51),(120,89,51)])
        else:windows.extend([(n,c,q),(n,u,v)])
    for n,c,q in windows:
        t=120+c
        for T in (350,500,750,1000,1500,2500,5000,0):
            for b,j in ([(500,c),(120,350)] if t>=1000 else [(120,c)]):
                X=link(b,n)
                test(t,j,T,[losses(t,c,q)[0]])
            t=T
    def comp(es,c,*ends,d=0):
        for t,T in zip(ends,ends[1:]):test(t,c,T,[d] if d else [],es)
    def series(es,a,b,step,c,m):
        for t in range(a,b,step):comp(es,max(c,t-m),t,t+step)
    def seq(m,h,g=2):return [m-i*g for i in range(h)]
    series(seq(120,5),168,169,332,48,200)
    comp(seq(120,5),48,168,500,2500,0)
    if r==27:
        series(seq(39,4),75,270,10,37,120)
        comp([120,43,41,39,37,35],43,163,500,0)
        comp([120,43,41,39,37],119,239,500,0)
        comp([120,118,116,114,37],43,163,0)
        series(seq(39,12),38,140,10,0,200)
        comp(seq(90,12),0,138,170)
        comp(seq(120,12),0,120,0)
    if r==28:
        series(seq(33,5),63,270,5,31,120)
        series([120,43,41,39],87,270,5,43,120)
        comp([120,43,41,39,37,35],43,163,500,2500,0)
        comp([120,43,41,39,37],85,205,0,d=prefix([205,85,42],[3,F(5,2)]))
        series(seq(32,12,1),32,108,5,0,200)
        comp(seq(60,12,1),0,108,170)
        comp(seq(120,12,1),0,120,0)
    if r==29:
        series(seq(30,6),57,270,3,28,120)
        series([120,38,36,34,32],77,270,5,38,120)
        comp([120,38,36,34,32],75,195,500,2500,0,d=prefix([195,75,37],[3,F(5,2)]))
        for es in [[120,38,36,34,32,30,28],[120,118,116,34,32,30]]:comp(es,38,158,500,2500,0)
        for es in [[120,118,36,34,32,30],[120,118,116,53,51]]:comp(es,119,239,500,2500,0)
        series([120,118,116,114,112,30],39,171,2,0,58)
        series(seq(29,13,1),29,99,5,0,200)
        comp(seq(51,13,1),0,99,170)
        comp(seq(120,13,1),0,120,0)
    print(r,len(rows),sum(x for x,y in rows),min(y for x,y in rows),flush=True)
if __name__=='__main__':
    for r in (27,28,29):run(r)
