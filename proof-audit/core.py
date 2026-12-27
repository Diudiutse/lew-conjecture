from math import comb as C,sqrt,isqrt
from fractions import Fraction as F
from functools import cache
import numpy as np
from deficit import edge
from disjoint import lh
from small3 import low
limits=[(5,8,19),(6,11,25),(7,16,31),(8,21,38),(9,27,46),(10,33,53),(11,40,62),(12,49,73)]
U,B=(a.ravel() for a in np.meshgrid(np.arange(1,81,dtype='int64'),np.arange(-32,9,2,dtype='int64')))
def costs(n):
    def val(x):
        z=np.maximum(0,4*x-B)
        return np.where(z<=2*U,z*z,4*U*(z-U))
    A=[[None]*(n+1) for _ in range(n+1)]
    for t in range(n+1):
        A[t][1]=t*val(1)
        for s in range(2,n+1):
            if t<s:A[t][s]=A[t][s-1];continue
            z=t-s
            e=min(C(s,2)+2*z+edge(z,s),edge(t,s))
            cap=32*e+t*(4-B)**2
            plus=np.minimum(cap-np.maximum(0,4*s-B-2*U)**2,val(s)+(s-1)*val(0)+A[z][s]+64*z)
            minus=np.minimum(cap-np.maximum(0,B+4*s-8)**2,val(2-s)+(s-1)*val(2)+A[z][s]+64*z)
            A[t][s]=np.maximum(A[t][s-1],np.maximum(plus,minus))
    return A[n][n]
def cover(k,n,P):
    d=min(k,n)
    count=0
    st=[(F(i),F(i+1)) for i in range(d)]
    while st:
        a,b=st.pop()
        m=(a+b)/2
        x=float(m)
        v=np.maximum(np.maximum(U,8),round(4*(sqrt(3*n/(x*(1-x/d)))-(k+1-x)/2)))
        i=int(np.argmin((B+v)*x/4+(U-v)*x*x/(4*d)+P/(16*U)+3*n/(v/4+(k+1-x)/2)))
        u,c,g=[F(int(z[i]),4) for z in (U,B,v)]
        assert g>=max(u,2) and u>0
        def valid(f):
            j=int(k-f)
            H=C(k,2)-C(j,2)-(k-f-j)*j
            return (c+g)*f+(u-g)*(2*f*m-m*m)/d+int(P[i])/(64*u)-n+3*n/(g+(k+1-f)/2)<=H
        if valid(a) and valid(b):count+=1;continue
        assert b-a>F(1,16384),(k,n,a,b)
        st.extend([(a,m),(m,b)])
    return count
def near(y,p,j,l,e,need):
    for t in range((l+1)//2,y+1):
        q=min(t,y-need)
        if t and not q:continue
        z=y-t
        same=t//q*C(q,2)+C(t%q,2) if q else 0
        cross=((j-1)*t-l)//2
        for a in range(min(edge(z,max(p,j)),e)+1):
            for d in range(max(0,e-a-cross-same),min(e-a,z*min(6,t,2*q))+1):
                b=min(same,e-a-d)
                h=e-a-d-b
                pos=(p-2)*a//3+max(0,min(q,p)-2)*b//3+min(b,(p-2)*l//2)+min((p-2)*d//2,d//2+2*a)
                neg=max(0,l-t)+max(0,d-2*z,2*d-6*z)+max(0,2*h-(j-1)*(2*t-l))+max(0,low(z,a)-(p-2)*a//3)
                yield pos-neg
def trial(k,need,m):
    c=C(k,2)
    S=m+c
    if k*m*m<=S*S:return 0
    assert (k-1)*(m-1)<=(m-k+1)*(k+1)**2
    n=m-k
    count=0
    for p in range(2,m-need+1):
        y=m-p
        x=max(F(S,k),p)
        a=(S-x)/(k-1) if isinstance(x,F) else F(S-x,k-1)
        A=x*x+(k-1)*a*a
        B=x**3+(k-1)*a**3
        u=C(p,2)
        for j in range(2,min(m,m+3-p)):
            v=C(j,2)
            L=max(p,j)
            Emax=min(edge(m,L),u+2*y+edge(y,L),v+2*(m-j)+edge(m-j,L))
            for E in range(max(u,v,int((A+max((j-2)**2,F(c*c,n))-m)/2)+1),Emax+1):
                if 4*E*E>m*(2*E*(p+j-7)+4*m*(m-1)):continue
                W=m+2*E-A
                H=min((p-2)*E//3,((p-2)*(E-v)+m-j)//3)
                def fails(tri):
                    V=B-m-6*(E+tri)
                    if W>=c*c:return V<0 or V*V<W**3
                    t=n*V-c*W
                    return t<0 or t*t<(n-1)*(n*W-c*c)*W*W
                if not fails(H-max(C(j,3),low(m,E)-H)):continue
                for l in range(max(0,E-u-edge(y,L)),min(2*y,E-u)+1):
                    e=E-u-l
                    if not fails(C(p,3)+((p-2)*e+2*min(e,(p-2)*l//2))//3):continue
                    count+=1
                    score=max(near(y,p,j,l,e,need),default=-1000000)
                    assert not fails(C(p,3)+score),(k,m,p,j,E,l)
    return count
if __name__=='__main__':
    T=max(x for k,x,m in limits)-1
    total={k:0 for k,x,m in limits}
    for n in range(1,T+1):
        P=costs(n)
        for k,x,m in limits:
            if n<x:total[k]+=cover(k,n,P)
    for k,x,m in limits:
        print(k,total[k],sum(trial(k,x,i) for i in range(k+1,m+1)),flush=True)
