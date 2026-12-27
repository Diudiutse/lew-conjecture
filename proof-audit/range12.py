from range126 import *
from range109 import sx
from mom12 import moment,exterior
data12=list(zip([57,58,69,78,90,100,115,160,220,260,315],[21,28,23,34,28,42,38,52,75,90,110],[15,17,18,20,23,24,33,45,65,80,100]))
def inputs():
    estimates(12,[(D,u,j,D+8,j-1-F(2*(j-1),u-j+2)) for u,j,D in data12+[(69,21,17)]])
    for a in range(57,69):
        e=20-F(40,a-19)
        assert F(a+11,a-e)+F(2*a,70*(137-a))<=e-17
    layers(9,16,21,9,4)
    layers(10,19,23,9,4)
def pay(k,r,X,y,N,P):
    if N:assert N>P and P**2<=4*(N-P)*(N+2)
    for u,v,q,s in y:
        for x,z in X:
            if sum(cyc(i,j,r,N,P) for i,j in zip(x,(q,)*(k-2)+(v,u)))>2*(s+z+C(k,2)*W):return False
    return True
def run(k,A,T,L):
    assert gap(k,12,T-1)>=0 and gap(k,13,L-1)>=0
    prove(k,10,T,A)
    stats=Counter()
    def rect(t,u,c,h):
        if u:h=min(h,u-1)
        if c>h:return
        a,b=max(A,t-2*h),max(k+1,t-h)
        z=max(21 if k==9 else 23,min(t-2*h,(a-h+1)//2))
        N=11+u+min(h+1,u//L) if u else 0
        D=max(D for l,j,D in data12 if a>=l and z>=j)
        if k>=12 and coarse(k,12,a,b,t,c,N):stats['coarse']+=1;return
        X=sx(k,a,b,D)
        if pay(k,12,X,red(k,t,t-c),N,10):stats['red']+=1;return
        assert u or h<80
        if u>t:
            m=(u+t)//2
            rect(t,m,c,h);rect(m+1,u,c,h)
        elif h>c:
            m=(c+h)//2
            rect(t,u,c,m);rect(t,u,m+1,h)
        else:
            assert (u or t>=2*c+1) and k<=14
            Y=exterior(k,12,t,t-c,not u)
            if angle(k,12,X,t,Y,N,10):stats['ext']+=1;return
            assert k<=10 and c<=20 and t>=2*c+1,(k,t,c)
            Y=moment(k,t,c)
            if angle(k,12,X,t,Y,N,10):stats['moment']+=1;return
            assert c<=16 and z>=135 and min(a,b,t-c)>=300
            X=triple(k,a,b,D,min(14,(18 if k==9 else 25)-c))
            assert angle(k,12,X,t,Y,N,10),(k,t,c)
            stats['third']+=1
    if k==9:
        X=sx(9,57,10,15)
        for t in range(61,600):
            N=11+t+t//16
            if t>=145:assert angle(k,12,X,t,outercap(k,12,69,t),N,10)
            assert pay(k,12,X if t<145 else sx(9,57,70,17),red(k,t,t-60),N,10)
        assert angle(9,12,X,600,outercap(9,12,149,600),0,10)
        assert pay(9,12,sx(9,57,150,17),red(9,600,450),0,10)
        assert pay(9,12,sx(9,302,451,65),red(9,600,540),0,10)
    elif k<=11:
        assert pay(k,12,sx(k,69,60,18),red(k,250,170),0,10)
        assert angle(k,12,sx(k,69,k+1,18),250,outercap(k,12,59,250),0,10)
    else:rect(600,0,80,600)
    rect(600,0,0,59 if k==9 else 79)
    if k in (10,11):
        rect(T,249,0,248)
        rect(250,599,0,79)
    else:rect(T,599,0,59 if k==9 else 598)
    print(k,stats,flush=True)
if __name__=='__main__':
    from functools import lru_cache
    import range126
    cyc=range126.cyc=lru_cache(120000)(cyc)
    inputs()
    for data in zip(range(9,19),(57,69,69,69,69,77,90,103,117,131),(16,19,22,25,29,32,35,39,42,46),(16,19,22,25,28,32,35,39,42,46)):
        run(*data)
