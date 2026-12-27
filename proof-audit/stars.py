from disjoint import C,loss,gain,single
def branches():
    for b,A,J,L,c,kind in [(4,6,25,9,2,'stars'),(4,8,25,14,2,'path'),(5,7,43,24,1,'far'),(5,7,43,24,1,'equal')]:
        count=0
        left=set()
        for z in range(88):
            w=z+b
            for q in range(7 if kind=='equal' else 2,w+1):
                if kind=='equal':
                    x,y=loss(2*q+1,2*q+1,2*w)
                    d,t=x//4,y//8
                    assert not (x%4 or y%8)
                else:
                    d,t=loss(max(q+1,8 if kind=='stars' else 7),q+1,w)
                W=d+36*(2*z-A)
                for r in range(min(C(z,2)+1,(W+71)//72)):
                    count+=1
                    e=C(z,2)-r
                    V=216*(w**3-6*(e+gain(z,e,q,3*e))-J*z-L)-t
                    if V<0 or V*V<(W+36*c*c-72*r)**3:left.add((z,q))
        for k in range(42):
            z=88
            a=k+b
            W=24*a*a+36*(2*z-2)
            V=216*((3*b-9+k)*z*z-k*z-2*(z-k)*a*a)-192*a**3
            assert V>=0 and V**2>=W**3
        print(kind,count,sorted(left))
        for z,q in left:
            assert kind=='far' and q==2 and 6<=z<=13
            single(z+q,q,0)
if __name__=='__main__':branches()
