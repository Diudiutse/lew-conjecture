from range16 import *
import brows16,brows23
M=10**5
@cache
def X(r,h,n,d):
    b=min(n,d)
    x=min(M*n,(M*b+isqrt(((b-2)**2+8*(n-1))*M*M)+2)//2)
    y=0 if h==1 else h*M
    return min((n+h)*M,(x+y+isqrt((x-y)**2+4*h*(n+(15 if r==16 else 23))*M*M)+2)//2)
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
    data=brows16 if r==16 else brows23
    st=Counter()
    for A,d,c,Z,D in data.ROWS+data.HIGHER+data.SPLIT+data.FOUR+data.EXTRA:
        four=(A,d,c,Z,D) in data.FOUR+data.EXTRA
        special=(A,d,c,Z,D) in data.SPLIT+data.EXTRA
        if special:c,Z=Z,c
        if four:
            m=88 if special else min(d,170-c)
            j=73 if special else min(m-15,d,125-c)
            assert d>=50 and c<=98 and D<=80 and m>D+10
            assert j-1-F(2*j-2,m-j+2)-D-7>=F(3*(m+23),m-D-10)
        else:assert d>=30 and D<=min(95,(c if special else min(170-c,d))-8)
        for z in range(Z,400 if r==16 else 500):
            if special:q0=max(15,z-c)
            elif r==16:q0=max(17,z-d,min(z-45+c,max(z-72+c,(z+c)//2)))
            else:q0=max(18 if (A,d,c,Z,D) in data.HIGHER else 15,z-d,z-170+c)
            for q in range(1,q0+1) if four else (q0,):
                x=X(r,2,z,q)
                if four:
                    w=z-q
                    assert w>=20
                    y=X(r,3,w,min(q,max(15,w-73) if special else max(15,w-d,w-125+c)))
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

def second(A,B,Z,D):
    assert A>Z>=D+7 and B>=12
    count=0
    for a in range(A,2*D+30):
        for b in range(B,max(B,a)+1):
            v=X(23,1,a,min(b,a-Z))
            H=(b*M+isqrt(M*M*((b-2)**2+8*(a+b-1)))+2)//2
            ok=2*b>a+3 and ((a-D)*M-v)*b*(2*b-a-3)>=2*a*M
            assert ok or (b<a and H+v<=(a+b-D)*M),(a,b,Z,D)
            count+=1
    print(A,B,Z,D,count,flush=True)
if __name__=='__main__':
    second(140,60,113,92)
    second(99,60,84,50)
    work(23)
