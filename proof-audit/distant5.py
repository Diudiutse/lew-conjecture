from mixed5 import gains,F,C
def bound(m,q,k,c,base,cube,one):
    a=C(q,2) if one else 0
    b=C(m,2)
    if one:b=min(b,a+2*(m-q)+C(m-q,2))
    if q==1:b=0
    D=base.denominator
    T=cube.denominator
    def rec(x,y):
        w=base.numerator+2*y*D
        if w<=0:return True
        r=C(m,2)-x
        h=l=0
        if y:
            l=max(0,C(m,3)-r*(m-2),-((m*m*x-4*x*x)//(3*m)),-(((2*x+8*r)*m-4*x*x)//(6*m)))
            h=min(C(m,3),(q-2)*y//3)
            if one:h=min(h,C(q,3)+(q+1)*min(y-a,C(m-q,2))//3)
        v=cube.numerator+T*(c**3-6*((1+k)*y+2*h-max(h,l)))
        if v>=0 and v*v*D**3>=(w+c*c*D)**3*T*T:return True
        if x==y:return False
        cut=(2*x+y)//3
        return rec(x,cut) and rec(cut+1,y)
    return rec(a,b)
def single(n,q,i):
    a=F(q+i)
    g,h=gains(n+q+F(39,4),a,F(0))
    return bound(n,q,2 if i==2 else 3,i,13*n+(24,18,4)[i]-g,h-(24,20,6)[i]-(37 if i==2 else 49)*n,True)
def double(z,q,h):
    a=F(q-2)
    v,w=gains(2*a+z+F(9,4)+h,a,a)
    return bound(z,q,h,6,(2*h+9)*z+h*h-v,w-h**3-79*z,False)
if __name__=='__main__':
    count=[0,0]
    for q in range(1,73):
        if q>=23:
            B=F(6*q+18,q-1)
            assert B<=9 and F(4,q*q-1)+B/(q-8)<F(1,2)
        for n in range(q,311-q):
            z=n-q
            if q>=23 and z<=q+6:
                for h in (3,4):
                    assert double(z,q,h),(z,q,h)
                    count[1]+=1
            elif q>=23 or n>=49 or q==1:
                for i in range(3):
                    assert single(n,q,i),(n,q,i)
                    count[0]+=1
    print(count)
