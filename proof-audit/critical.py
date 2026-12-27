from fractions import Fraction as F
from math import comb
def eq(k,d):
    K=k-1
    J=4+2/k-((3*k+1)/2+1/k)*d+d*d/4
    B=4*k+8-d
    v=B/2+k-5-1/K
    t=B+2*k-7-v
    a=1+v+2*t/k
    D=8+4*v+4*t/k
    E=k+B+v+2*t/k
    if d<=1:
        assert min(v,t,a-3*k,E-8*k,12*k+20-D)>0
        assert (1-2*d)*J>0
    assert 1+a-D+E*(k-2)-4*K*a+B**2/4+2*B-8==J
    m=k*(k+1)/2
    R,S=k+1,k+B/2-3
    assert k*(R*S)**2-m*((B-4)**2+D*(m-1)+4*K*K*a)==2*m*K*J
    assert 2*R*S*(R+S)-(B-4)**2-D*(2*m-1)-4*K*K*a==2*K*J
def poly(k,x,short):
    m=k*k*x
    b=m/k+(k-3)/2
    H=2*m/(k-1)
    B=H+3*k
    L=(7*k-H)*((k-2)*(k+2)*(k+1)-2*(m-k-2)) if short else 0
    A=2+3*k-(8+12*k)+(7*k+H)*(k-2)+B*B/4+2*B-8
    return k*((b+2)*(b+B/2-2))**2-m*((B-4)**2+(8+12*k)*(m-1)+A*A/(4*(1+3*k)))+L
# interpolate degree five at six equispaced points, via exact Gaussian elimination
def check(k,a,b):
    rows=[]
    for j in range(6):
        x=F(j,5)
        rows.append([comb(5,i)*x**i*(1-x)**(5-i) for i in range(6)]+[poly(k,a+(b-a)*x,b<=1)])
    for i in range(6):
        pivot=rows[i][i]
        rows[i]=[v/pivot for v in rows[i]]
        for j in range(6):
            if j!=i:rows[j]=[v-rows[j][i]*w for v,w in zip(rows[j],rows[i])]
    return min(row[-1] for row in rows)
if __name__=='__main__':
    assert __debug__
    for n in range(6,268):
        for d in range(3):eq(F(n),F(d))
    for a,b in [(0,F(1,2)),(F(1,2),1),(1,3)]:
        lo=min((check(F(k),a,b),k) for k in range(6,268))
        print(a,b,lo)
        assert lo[0]>0
