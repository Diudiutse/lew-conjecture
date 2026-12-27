from mixed5 import F,C,gains
def check(z,a,b,i,q,m):
    t=z+F(35-4*(i==2),4)
    d2,d3=gains(a+b+t,F(a),F(b))
    r=3+[0,16,47][i]+z*(1+[8,12,16][i])-2*m-d2
    v=d3-3-[0,36,96][i]-z*[25,43,73][i]+18*m-(6*C(z-21,2) if not i else 0)
    k=[20,26,min(2*q+24,2*z+26)][i]
    j=22 if i<2 else 4*q+12
    def ok(lo,hi):
        R=r+2*hi
        if R<=0:return True
        e=max(lo,min(hi,F(j*z,8)))
        H=min(k*hi,int(j*e+8*C(z,2)-4*F(e*e,z))) if z else 0
        V=v-H
        if V>=0 and V*V>=(1+R)**3:return True
        if hi==lo:return False
        mid=(lo+hi)//2
        return ok(mid+1,hi) and ok(lo,mid)
    assert ok(0,C(z,2)),(z,a,b,i,q,m)
if __name__=='__main__':
    for z in range(311):
        if z>=21:check(z,0,0,0,0,21)
        for p in range(7,11):
            m=21-p if p<10 else 0
            if z<m:continue
            check(z,p,0,1,0,m)
        for q in range(4,73):
            if 2*q+z>310:break
            for p in range(max(7,q),max(10,q)+1):
                m=21-p-q if p<10 else 0
                if z<m:continue
                h=F(1,2) if p==q else F()
                check(z,p+h,q+1-h,2,q,m)
            if q>=10:check(z,q+1,q+1,2,q,0)
    print('all bounded cases ok')
