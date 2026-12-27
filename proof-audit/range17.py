from chain import *
from range15b import links
import brows17
@cache
def level(k,h,T,r=17):
    w=0
    v=10000
    for j in range(1,h):
        x=int((j*j*10**12)**(1/3))
        if x**3>j*j*10**12:x-=1
        assert x**3<=j*j*10**12
        w+=x
        l=isqrt(int(F(4*w**3,10**12)/chain(k)))-j*(r+2-h)
        v=min(v,1+(l//(2*h) if j==h-1 else (l+(2*h-1-2*j)*(T-k+2))//(2*j+1)))
    return v
def high17(k,T,L,A):
    assert gap(k,17,T-1)>=0 and gap(k,18,L-1)>=0
    layer_bound(k,17,T,A)
    st=Counter()
    u=1+(k-1)**2//2
    if k<=16:assert chain(k)*130**2<1000 and chain(k)*51**2<729
    def left(t,h,b0=1):
        d=max(b0,t-h)
        a=max(A,t-2*h,min(d+level(k,10,t),2*d-h))
        b=max(k+1,d,1+(4*(a+t)+5*k*k)//(8*k-4))
        a=max(a,(13*b+u+14)//15)
        z=max(min(level(k,14,t),(12*(u-2)+12)//13,(max(2*u,b+u-9)+2)//3),min(t-2*h,(a-h+1)//2),min(d,u-h,a-k+1) if d>=k else 0)
        D=min((a-27)//2,z-7,(a+b-7)//4)
        return a,b,z,D
    def rect(t,u,c,h):
        N=16+u+min(u//L,h+1) if u else 0
        a,b,z,D=left(t,h)
        X=sx(k,a,b,D)
        if pay(k,17,X,red(k,t,t-c),N,15):st['red']+=1;return
        if 2*(t-1)>=k*k and c>=26:
            j=2*t//5
            x,y,_,p=left(t,h,j)
            if pay(k,17,sx(k,x,y,p),red(k,t,t-c),N,15) and angle(k,17,X,t,wide_cap(k,t,j),N,15):st['split']+=1;return
        if c==h and (u==t or 2*c<t):
            Y=exterior(k,17,t,t-c,t!=u)
            if angle(k,17,X,t,Y,N,15):st['ext']+=1;return

            if k<=16:
                def score(rows,w):return max([w]+[j for l,m,h,v,j in rows if a>=l and t-c>=m and c<=h and z>=v])
                j=min(D//2-3,max(score(brows17.ROWS,-3),max([-3]+[v-c for l,m,j0,v in [(200,95,70,33),(220,100,70,40),(320,160,80,55),(400,200,100,75),(500,250,115,90)] if a>=l and z>=m and t-c>=j0])))
                g=min(j//2-5,score(brows17.FOUR,-6))
                if j>0:
                    Z=links(k,a,b,D,j,-max(g,-6))
                    if Z and angle(k,17,[(x[::-1],(a+b)*W) for x in Z],t,Y,N,15):st['third']+=1;return
        if u>t and u-t>=h-c:
            m=(u+t)//2
            rect(t,m,c,min(m-1,h))
            rect(m+1,u,c,h)
        else:
            assert h>c,(k,t,c)
            m=(c+h)//2
            rect(t,u,c,m);rect(max(t,m+2),u,m+1,h)
    a,b,z,D=left(1000,1000)
    X=sx(k,a,b,D)
    if k<=18:
        assert angle(k,17,X,1000,wide_cap(k,1000,300),0,15)
        a,b,z,D=left(1000,1000,300)
        X=sx(k,a,b,D)
    assert pay(k,17,X,red(k,1000,880),0,15)
    rect(1000,0,0,119)
    for c in range(25):rect(T,999,c,c)
    start=T
    while start<1000:
        stop=min(999,2*start-1)
        rect(start,stop,25,stop-1)
        start=stop+1
    print(k,st,flush=True)
if __name__=='__main__':
    for args in zip(range(13,24),(27,31,34,38,41,45,49,52,56,60,64),(27,31,34,37,41,45,48,52,56,60,64),(86,99,114,128,143,159,178,195,216,235,257)):high17(*args)


