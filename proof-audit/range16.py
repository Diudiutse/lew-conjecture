from range15 import *
def nested(k):
    return F(8,(k-1)**2)+2*sum(F(1,j*(k-j)*(j+1)*(k-j-1)) for j in range(2,k-2))
def dual(k,r,h,T,J,B=None):
    if B==None:B=nested(k)
    assert T>=k-1
    w=0
    for j in range(1,h):
        x=int((j*1000**1.5)**(2/3))
        while x**3>j*j*10**9:x-=1
        assert x**3<=j*j*10**9
        w+=x
        L=F(j*(r+2-h),2)+(h*(J-1) if j==h-1 else F(2*j+1,2)*(J-1)-F(2*(h-j)-1,2)*(T-k+2))
        assert F(w**3,10**9)>=B*max(0,L)**2,(k,j,h)
def high16(k,T,L,A):
    assert gap(k,16,T-1)>=0 and gap(k,17,L-1)>=0
    layer_bound(k,16,T,A)
    for h,J in [(9,29),(13,43)]:dual(k,16,h,T,J)
    st=Counter()
    def left(t,h,b0=0):
        b=max(k+1,b0,t-h)
        d=max(1,t-h)
        a=max(A,t-2*h,(12*b+14+(k-1)**2//2)//14,min(d+29,2*d-h))
        z=max(43,min(d-h,(a-h+1)//2))
        D=min((a-30)//2,z-7,(a+b-7)//4)
        return a,b,z,D
    def rect(t,u,c,h):
        N=15+u+min(u//L,h+1) if u else 0
        a,b,z,D=left(t,h)
        X=sx(k,a,b,D)
        if pay(k,16,X,red(k,t,t-c),N,14):st['red']+=1;return
        if k<=14 and t>=110 and c>=26:
            j=2*t//5
            x,y,_,p=left(t,h,j)
            if pay(k,16,sx(k,x,y,p),red(k,t,t-c),N,14) and angle(k,16,X,t,wide_cap(k,t,j),N,14):st['split']+=1;return
        if c==h and (u==t or 2*c<t):
            Y=exterior(k,16,t,t-c,t!=u)
            if angle(k,16,X,t,Y,N,14):st['ext']+=1;return
            if k in [13,14] and c<=35 and min(a,t-c)>=260 and z>=120:
                j=60 if min(a,t-c)>=550 and z>=250 else 40
                if angle(k,16,triple(k,a,b,D,min(j-c,D//2-3)),t,Y,N,14):st['third']+=1;return
        if u>t and u-t>=h-c:
            m=(u+t)//2
            rect(t,m,c,min(m-1,h))
            rect(m+1,u,c,h)
        else:
            assert h>c,(k,t,c)
            m=(c+h)//2
            rect(t,u,c,m);rect(max(t,m+2),u,m+1,h)
    a,b,z,D=left(700,699)
    X=sx(k,a,b,D)
    if k<=18:
        assert angle(k,16,X,700,wide_cap(k,700,250),0,14)
        a,b,z,D=left(700,699,250)
        X=sx(k,a,b,D)
    assert pay(k,16,X,red(k,700,620),0,14)
    rect(700,0,0,79)
    for c in range(25):rect(T,699,c,c)
    start=T
    while start<700:
        stop=min(699,2*start-1)
        rect(start,stop,25,stop-1)
        start=stop+1
    print(k,st,flush=True)
if __name__=='__main__':
    for args in zip(range(13,23),(28,31,34,38,41,45,49,53,56,60),(27,31,34,38,41,45,49,52,56,60),(85,97,112,126,141,157,176,193,213,233)):high16(*args)
