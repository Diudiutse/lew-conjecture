from range15b import *
def outermost(k,t,c):
    a=[0]
    for j in range(1,min(k,c+1)):
        u=j*c*((j+c)*(c*c+4*c)-c*c)
        a.append((j*c*W+isqrt(W*W*u)+j+c)//(j+c))
    row=[(t-c)*W+ceil(F(2*c*W,t-2*c))]+[y-x for x,y in zip(a,a[1:])]+[0]*(k-len(a))
    assert min(row)>=0 and sorted(row,reverse=True)==row
    return row
def many(k,r,h,t,c):
    assert t>2*c+2 and t-c>=k and 2<=h<k and 2*(r+2*c)<=(k-1)**2
    for j in range(c+1):
        e=t-j-2*(h-1)
        assert e>=k-1
        Y=outermost(k,t,j)
        for w in range(1,k):
            X=[w*W]*(k-h)+[e*W]*h
            assert sum(cost(u,v,r,0)-2*u for u,v in zip(X,Y))<=2*(t+C(k,2)-k*w+max(i*w-C(i,2) for i in range(1,k+1)))*W,(k,r,h,t,c,j,w)
    print(k,r,h,t,c)
if __name__=='__main__':
    for k in range(11,19):
        if k<=12:many(k,18,6,120,15)
        if k>=13:many(k,20,6,112,10)
        if 13<=k<=16:many(k,18,6,90,10)
