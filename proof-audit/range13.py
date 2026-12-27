from range12 import *
from functools import lru_cache
data13=list(zip([60,73,90,115,160,220,260,315],[22,26,32,38,52,75,90,110],[19,22,27,33,45,65,80,100]))
def inputs13():
    grid(13,[(D,a,10,j) for a,j,D in data13],120)
    estimates(13,[(D,u,j,D+8,j-1-F(2*(j-1),u-j+2)) for a,j,D in data13 for u in [max(120,a)]])
    layers(9,16,22,10,4)
    layers(10,19,26,10,4)
def params(k,A,t,h):
    a,b=max(A,t-2*h),max(k+1,t-h)
    z=max(22 if k==9 else 26,min(t-2*h,(a-h+1)//2))
    D=max(D for l,j,D in data13 if a>=l and z>=j)
    if t-3*h>=48 and h<=20:D=max(D,(t-3*h)//2-6)
    return a,b,z,min(D,(a+b-7)//4)
def run13(k,A,T,L):
    assert gap(k,13,T-1)>=0 and gap(k,14,L-1)>=0
    prove(k,11,T,A)
    stats=Counter()
    def rect(t,u,c,h):
        if u:h=min(h,u-1)
        if c>h:return
        a,b,z,D=params(k,A,t,h)
        N=12+u+min(h+1,u//L) if u else 0
        if k>=12 and coarse(k,13,a,b,t,c,N):stats['coarse']+=1;return
        X=sx(k,a,b,D)
        if pay(k,13,X,red(k,t,t-c),N,11):stats['red']+=1;return
        assert u or h<80
        if u>t:
            m=(u+t)//2
            rect(t,m,c,h);rect(m+1,u,c,h)
        elif h>c:
            m=(c+h)//2
            rect(t,u,c,m);rect(t,u,m+1,h)
        else:
            assert (u or t>=2*c+1) and k<=14
            Y=exterior(k,13,t,t-c,not u)
            if angle(k,13,X,t,Y,N,11):stats['ext']+=1;return
            assert k<=11
            if c<=22 and t>=2*c+1:
                Y=moment(k,t,c)
                if angle(k,13,X,t,Y,N,11):stats['moment']+=1;return
            if a>=100 and z>=45 and t-c>=80 and c<=20:j=min(17,25-c)
            elif a>=78 and z>=39 and t-c>=78 and c<=5:j=8
            else:
                assert k==9 and a>=60 and z>=22 and t-c>=52 and c<=19
                j=4
            X=triple(k,a,b,D,min(j,D//2-3))
            assert angle(k,13,X,t,Y,N,11),(k,t,c)
            stats['third']+=1
    if k<=14:
        c,e=(60,19) if k==9 else (80,22)
        for t in range(61 if k==9 else 250,701):
            N=12+t+t//L if t<700 else 0
            d=2*t//5
            def wide(a,b,h,D=e):
                return pay(k,13,sx(k,a,b,min(D,(a+b-7)//4)),red(k,t,t-h),N,11)
            if wide(A,k+1,c):continue
            assert k<=12
            assert angle(k,13,sx(k,A,k+1,min(e,(A+k-6)//4)),t,outercap(k,13,d,t),N,11)
            if wide(A,d,c):continue
            assert k==9 and t>=300
            if t<700:assert wide(100,d,c) and wide(A,d,(t-100)//2)
            else:
                assert wide(150,d,200)
                assert angle(k,13,sx(k,60,d,19),t,shifted(k,700,500,12),N,11)
                a,b,z,D=params(k,A,700,199)
                assert wide(a,b,c,D)
    else:rect(700,0,80,700)
    rect(700,0,0,59 if k==9 else 79)
    if 10<=k<=14:
        rect(T,249,0,248)
        rect(250,699,0,79)
    else:rect(T,699,0,59 if k==9 else 698)
    print(k,stats,flush=True)
if __name__=='__main__':
    import range126,range12
    range126.cyc=range12.cyc=lru_cache(120000)(cyc)
    inputs13()
    for data in zip(range(9,20),(60,73,73,73,73,78,90,103,118,132,149),(16,19,22,25,28,32,35,38,42,46,49),(16,18,22,25,28,31,35,38,42,45,49)):
        run13(*data)
        red.cache_clear()
        shifted.cache_clear()
