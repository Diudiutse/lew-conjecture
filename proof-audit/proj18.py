from range16 import *
import brows16,brows18
M=10**5
@cache
def X(r,h,n,d):
    b=min(n,d)
    x=min(M*n,(M*b+isqrt(((b-2)**2+8*(n-1))*M*M)+2)//2)
    y=0 if h==1 else h*M
    return min((n+h)*M,(x+y+isqrt((x-y)**2+4*h*(n+(15 if r==16 else 19))*M*M)+2)//2)
def use(j,h,n,l,x,y,D):
    if l<h:return False
    A=h*((h-1)*l+(h-1)**2+n)*M
    b=l-h+1
    bound=[]
    for i in range(h+1):
        m=j-h+i
        z=min(x+(m-1)*y,(n+C(h+m,2))*M) if m else 0
        bound.append((n-C(h,2)-D+i*(l-3*h+3))*M-z)
    if min(bound)<=0:return False
    # choose g to test the end with i=0 first
    g0=(A+b*bound[0]-1)//(b*bound[0])
    for g in [max(g0,4),g0,6,8,3,12,20,30,40,5,7,9,10,15,25]:
        if g>=g0 and all((v-i*g*M)*b*g>=A for i,v in enumerate(bound[1:],1)):return True
    return False
def work(r):
    data=brows16 if r==16 else brows18
    st=Counter()
    for A,d,c,Z,D in data.ROWS+data.SPLIT+data.FOUR:
        four=(A,d,c,Z,D) in data.FOUR
        special=(A,d,c,Z,D) in data.SPLIT
        if special:c,Z=Z,c
        if r==16:assert d>=30 and (d>=110 and c<=1 and D<=18 if four else D<=min(58,(c if special else min(72-c,d))-8))
        else:assert d>=30 and (d>=100 and c==0 and D<=15 if four else D<=min(95,(c if special else min(98-c,d))-8))
        for z in range(Z,400 if r==16 else 500):
            if special:q0=max(11,z-c)
            elif r==16:q0=max(11,z-d,min(z-45+c,max(z-72+c,(z+c)//2)))
            else:q0=max(11,z-d,z-98+c)
            for q in range(1,q0+1) if four else (q0,):
                x=X(r,2,z,q)
                if four:
                    w=z-q
                    assert w>=44
                    y=X(r,3,w,min(q,max(11,w-(41 if r==16 else 51)+c)))
                    if use(4,3,w,q,y,y,D):st['h3']+=1;continue
                else:y=x
                p=max(q if four else 1,A-z)
                while not use(3+four,2,z,p,x,y,D):
                    a=z+p
                    b=max(p,d)
                    u=X(r,1,a,p)
                    other=3*u if four else u+min(u,X(r,2,z,min(q,p)))
                    assert ((a-D-1)*M-other)*(b+2)>=2*(a-1)*M,(r,A,d,c,z,q,p)
                    p+=1
                    st['head']+=1
                    assert p<2000
                st['h2']+=1
    print(r,st,flush=True)
    R,e,f=(16,13,8) if r==16 else (20,24,21)
    for a in range(60,120):
        for b in range(60,a+20):
            assert cap2(10,R+1,a,b,e)<=(a+b-f)*Q
        b=a+20
        H=up(R,a,a-e)
        y=(H+isqrt(H*H+4*(a+R)*Q**2)+2)//2
        assert ((a-f)*Q-y)*b*(2*b-a-3)>=2*a*Q
if __name__=='__main__':
    from small11 import layer
    from chain import chain
    k=12
    B=chain(k)
    layer(k,11,120,98)
    dual(k,18,7,120,26,B)
    dual(k,18,9,120,43,B)
    assert B*98**2<512 and B*51**2<216
    work(18)
