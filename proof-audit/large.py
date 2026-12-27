from band import *
def run(k):
    sc=lambda i:k*i//100
    r0=pars(k)[0]+1
    u=(k-1)**2//2+1
    if k<=124:
        r=sc(240)
        A,v,D,G,h,ex=(k-1)**2//4,4*k,sc(350),sc(160),sc(89),4
        upper=(205,240,310,515,910)
        E,J,Z,x,y=map(sc,(185,340,159,193,360))
    else:
        r=sc(280 if k>=210 else 270)
        D,G=4*k,2*k
        if k<=134:
            A,v,h,ex=3*k*k//8,29*k//4,k-6,7
            upper=(195,230,300,500,880)
            E,J,Z,x,y=map(sc,(185,340,167,184,345))
        else:
            A,v,h,ex=k*k//5,8*k,k-2,4
            upper=(195,230,300,500,820)
            E,J,Z,x,y=map(sc,(165,310,150,184,325))
    assert A*(ex-2)<=u*(ex-3) and r0<=r
    assert A>=1190 and v>=280 and v>=2*k-4
    assert v>=max(D+23,G+47,2*(G+25)) and A>=max(G*8,ceil(F(12*D,5))) and 9*A>=34*(D+11)
    for j in range(1,4):assert 4*j*(v+(3-j)*(v+3))<=(k-2)**2
    assert J>=238 and 19*J>=36*Z and 5*E<=3*J and E-Z>=18
    assert x>sc(115)+3 and x>=k and y>J+3
    assert u>max(3*(J+y+3),r+2*J+2*y) and 4*(2*J+4*r)<(k-2)**2
    m=(2*(r0-ex)+2)//3-1
    assert m>=h
    loss=isqrt(m*(m-1)//(m-h+1))+1
    t0=t=sc(150)
    assert min(gap(k,d,t-1) for d in (2,r,r+1))>=0
    X=profile(k,A+k+1,k+1,D,G)
    ans=[]
    def N(T):return r+T+(T+t0-1)//t0
    for i,(U,l) in enumerate(zip(upper,[0,11,43,115,155])):
        c=sc(l)
        if i:assert t-c>=(x if i<4 else y)
        ans.append(compare(k,r,X,outside(k,t,c),N(sc(U))))
        t=sc(U)
    assert t-J>=y and t-E>=2*y
    ans.append(compare(k,r,X,profile(k,t,t-J,Z)))
    ans.append(compare(k,r,None,outside(k,sc(upper[0]),0),N(sc(upper[3])),h,x-2-loss))
    ans.append(compare(k,r,None,outside(k,sc(upper[3]),0),0,h,y-2-loss))
    return k,r,m,h,sum(z for z,w in ans),min(w for z,w in ans)
if __name__=='__main__':
    for k in range(70,268):print(run(k),flush=True)
