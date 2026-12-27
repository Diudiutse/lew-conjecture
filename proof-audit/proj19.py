from range16 import *
import brows16,brows19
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
    data=brows16 if r==16 else brows19
    st=Counter()
    for A,d,c,Z,D in data.ROWS+data.SPLIT+data.FOUR:
        four=(A,d,c,Z,D) in data.FOUR
        special=(A,d,c,Z,D) in data.SPLIT
        if special:c,Z=Z,c
        if r==16:assert d>=30 and (d>=110 and c<=1 and D<=18 if four else D<=min(58,(c if special else min(72-c,d))-8))
        else:assert d>=30 and (d>=200 and c<=25 and D<=16 if four else D<=min(95,(c if special else min(108-c,d))-8))
        for z in range(Z,400 if r==16 else 500):
            if special:q0=max(11,z-c)
            elif r==16:q0=max(11,z-d,min(z-45+c,max(z-72+c,(z+c)//2)))
            else:q0=max(11,z-d,z-108+c)
            for q in range(1,q0+1) if four else (q0,):
                x=X(r,2,z,q)
                if four:
                    w=z-q
                    assert w>=44
                    y=X(r,3,w,min(q,max(11,w-(41 if r==16 else 61)+c)))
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

    for l,e,f in [(60,29,25),(80,29,27),(80,44,39)]:
        for a in range(l,250):
            for b in range(l,a+20):
                assert cap2(10,21,a,b,e)<=(a+b-f)*Q
            b=a+20
            H=up(20,a,a-e)
            y=(H+isqrt(H*H+4*(a+20)*Q**2)+2)//2
            assert ((a-f)*Q-y)*b*(2*b-a-3)>=2*a*Q
if __name__=='__main__':
    from small11 import layer
    from chain import chain
    from many import outermost
    B=chain(12)
    for c in range(21):
        t=59 if c<=2 else 90
        Y=outermost(12,t,c)
        for w in range(1,12):
            assert sum(cost(u,v,20,0)-2*u for u,v in zip([w*W]*4+[43*W]*8,Y))<=2*(t+66-12*w+C(w+1,2))*W
    for h,T,a,J in [(17,20,75,27),(17,40,124,51),(17,50,136,51),(12,59,110,37),(12,70,121,37),(12,90,125,37),(10,59,75,20),(10,90,102,20)]:
        layer(12,h,T,a-1)
        dual(12,20,h-4,T,J,B)
    for h,T,Z in [(15,20,41),(10,59,41),(10,90,57),(8,90,37)]:dual(12,20,h,T,Z,B)
    assert B*112**2<729 and B*53**2<125 and B*61**2<216
    work(20)
