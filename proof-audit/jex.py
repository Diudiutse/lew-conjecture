from fractions import Fraction as F
from math import isqrt, comb
from collections import Counter
W=10**12
def root(x):return F(isqrt(int(x*W**2))+1,W)
def cover(k,s,h,group=False):
    a=1/(root(F(k))-F(1,W))
    M=1+a/(2*s)
    H=a*(1+2*M*root(1+1/s))
    b=F(159,100)*a/(s-F(1,k))
    ts=[F(h,96),F(h+1,96)] if group else [F(h,k)]
    fees=[t*t/2-(0 if group else t/(2*k)) for t in ts]
    def judge(q,v,H,b,s,t,fee,goal):
        J=max(0,q+t-s-b*v)**2/(4*q)
        w=F(1,2) if J<=H else H/(2*J)
        return fee+s*(1-t)+J+t*w*(H-J*w)-(1-b-2*t/q)*v-goal
    goal=F(k-1,2*k)
    params=[tuple(map(float,(H,b,s,t,u,goal))) for t,u in zip(ts,fees)]
    best=20.
    for i in range(4,64):
        q=i/4
        if M*q>=2*s/a or (1-b)*q<=2*ts[-1]:continue
        if any(judge(q,best,*args)>=0 for args in params):continue
        lo=0.
        for _ in range(24):
            mid=(lo+best)*0.5
            if any(judge(q,mid,*args)>=0 for args in params):lo=mid
            else:best=mid
        idx=i
    q=F(idx,4)
    v=F(int(best*1000000)+2,1000000)
    assert q*k>2 and M*q<=2*s/a and (1-b)*q>2*ts[-1] and s>=1+F(2,k)
    for t,u in zip(ts,fees):assert judge(q,v,H,b,s,t,u,goal)<0
    return v
def finite(k,S,upper):
    s=F(S,10)
    r=upper+1
    st=Counter()
    for h in range(k+1):
        m=int(s*k)+1
        y=int(cover(k,s,h)*k*k)
        n=m-h+1
        l=r-2*h+2 if h else r+1
        D=2*(y+h-1)-l
        assert l>0 and n>k
        if D<l or l>y:st['count']+=1;continue
        L=y+(h-1)*(h-1+m) if h else 0
        A=root(F(h,n))
        B=root(y+3*h+h*h)+F(h,n)*root(L)
        stack=[(F(k-1),None)]
        while stack:
            g,H=stack.pop()
            T=max(0,h-F(h*L,n)/(n-H)**2) if H and H<n else 0
            a=min(F(1,g),F(k-T,l))
            assert 0<a<=F(1,k-1)
            u=l*a
            x=root(D*(2*k-T-u))
            f=l*(1-2*a)/root(a)
            if 2*f*(1-a)/(1+r*a)>=x+D/(2*(root(r)-F(1,W))):st['swap']+=1;continue
            if f>=x+l*A+B*(u/(1+(g-2)*a)+D/(g*(2*g-2))):st['block']+=1;continue
            if not H:assert g<n;mid=F(n)
            else:assert H-g>F(1,16),(k,h,y,g,H);mid=(g+H)/2
            stack.extend([(g,mid),(mid,H)])
    print(k,S,upper,st,flush=True)
def onward(k,S,U):
    s=F(S,10)
    e=F(1,k)
    low=root(k)-F(1,W)
    worst=0
    for i in range(96):
        v=cover(k,s,i,True)
        a,t=F(i,96),F(i+1,96)
        L=v+t*(s+t)
        A=root(t/(s-t))
        B=root(v+t*t+3*t*e)+t*root(L)/(s-t)
        for j in range(88):
            g=1-e+F(j,32)
            H=g+F(1,32)
            T=a*max(0,1-e*L/((s-t)*(s-t-H)**2)) if j<87 and H<s-t else 0
            w=(g-2*e)/root(g)-(A+B/(2*g-2*e))/low
            assert w>0
            val=2*t+(root(2*(v+t*e)*(2-T))+B*(v+t*e)/(g*(g-e)*low))/w
            worst=max(val,worst)
    assert worst*100<U,(k,worst)
    print(k,S,U,int(100000*worst)+1,flush=True)
if __name__=='__main__':
    for k,R in enumerate([57,65,75,84,93,104,113,118,125,129,134,138,142,144,146,149],6):
        finite(k,33 if k in (6,19,20,21) else 31 if k in (7,8,17) else 29,R)
    for k in range(22,75):
        v=next(v for end,v in [(24,32),(30,28),(39,24),(49,22),(59,20),(74,19)] if k<=end)
        finite(k,29,(v*k-1)//4)
    for args in [(75,29,460),(100,27,430),(150,27,400),(200,27,385),(300,27,370),(400,27,360)]:onward(*args)
