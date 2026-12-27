from range117 import *
from range109 import sx
def small16(d):
    k,r,n,infinite=9,11,16,False
    c=n-d
    if not c:return [(n*W,)+(0,)*(k-1)]
    l=min(k,c+1)
    assert k<=13
    top=min(n*Q,d*Q+ceil(F(2*c*Q,d-c))) if infinite else head(r,n,d)
    H=top*(W//Q)
    B=(d*Q+(c*Q+isqrt(c*c*(c+8)*Q*Q)+2)//2)*(W//Q)
    B=min(B,71*W//2)
    a=[(n+C(i,2))*W for i in range(1,l+1)]
    cap=min([H]+[v//i for i,v in enumerate(a,1)]+[(v-d*W)//i for i,v in enumerate(a[1:],1)])
    knots={0,cap,*range(W,l*W,W)}
    for i,v in enumerate(a,1):
        for j in range(1,l+1):
            if i!=j:
                for line in (B,j*H):
                    assert (line-v)%(j-i)==0
                    knots.add((line-v)//(j-i))
    best=[]
    for q in sorted(knots):
        if not 0<=q<=cap:continue
        shift=min(v-i*q for i,v in enumerate(a,1))
        v=[0]+[min(i*H,i*q+shift,B) for i in range(1,l+1)]
        if any(all(i<=j for i,j in zip(v,u)) for u in best):continue
        best=[u for u in best if any(i>j for i,j in zip(u,v))]+[v]
    assert best
    return [tuple(j-i for i,j in zip(v,v[1:]))+(0,)*(k-l) for v in best]
rows11=list(zip([57,69,90,115,160,220,315],[17,21,28,38,52,75,110],[13,17,23,33,45,65,100]))
def run(k,A,T,L):
    assert gap(k,11,T-1)>=0 and gap(k,12,L-1)>=0
    prove(k,10,T,A)
    stats=Counter()
    def rect(t,u,c,h):
        if u:h=min(h,u-1)
        if c>h:return
        a,b=max(A,t-2*h-2),max(k+1,t-h)
        z=max(17 if k==9 else 21,min(t-2*h,(a-h+1)//2))
        N=10+u+min(h+1,u//L) if u else 0
        D=max(D for l,j,D in rows11 if a>=l and z>=j)
        if k>=10 and coarse(k,11,a,b,t,c,N):stats['coarse']+=1;return
        X=sx(k,a,b,D)
        if redpair(k,11,X,red(k,t,t-c),N):stats['red']+=1;return
        assert u or h<60
        if u>t:
            m=(u+t)//2
            rect(t,m,c,h);rect(m+1,u,c,h)
        elif h>c:
            m=(c+h)//2
            rect(t,u,c,m);rect(t,u,m+1,h)
        else:
            assert u or t>=2*c+1
            Y=small16(t-c) if k==9 and t==16 and t-c<=4 else exterior(k,11,t,t-c,not u)
            if compare(k,11,X,t,Y,N,True):stats['ext']+=1;return
            assert k==9 and not u and c in (9,10) and z>=135 and a>=300 and b>=300 and D==100,(k,t,c)
            assert compare(k,11,triple(k,a,b,D,5),t,Y,N,True)
            stats['third']+=1
    if k==9:
        X=sx(9,57,10,13)
        for t in range(61,250):assert redpair(9,11,X,red(9,t,t-60),10+t+t//16)
        assert redpair(9,11,sx(9,57,90,13),red(9,250,190),0)
        assert compare(9,11,X,250,outercap(9,11,89,250),0,True)
    else:rect(600,0,60,600)
    rect(600,0,0,59)
    rect(T,599,0,59 if k==9 else 598)
    print(k,stats,flush=True)
if __name__=='__main__':
    estimates(11,[(D,u,j,D+8,j-1-F(2*(j-1),u-j+2)) for u,j,D in rows11])
    layers(9,16,17,9,3)
    layers(10,19,21,9,3)
    for data in zip(range(9,18),(57,69,69,69,69,77,90,102,117),(16,19,22,26,29,32,36,39,43),(16,19,22,25,29,32,35,39,42)):
        run(*data)
