from partition import *
@cache
def two(k,d):
    lo=0;hi=k*k
    while hi>lo+1:
        j=(lo+hi)//2
        try:split(k,2,j,d,1,True)
        except AssertionError:hi=j
        else:lo=j
    if lo:split(k,2,lo,d,1,True)
    return lo
@cache
def improve(k,h,a,m,d,Y,b,p,R):
    G=adjust(k,h,a,m,d,Y,b,p,R)
    if a<2:return G
    if b==h:
        c=max(F(h,2),1,F(2*m,3))
        G=max(G,(p*h*Y-(R-2)*max(0,F(2*h,3)-c))/c)
    if a==h-2 and h-m in (1,2) and m>=h-m+2:
        j=h-m
        w=F(m,3);q=F(j+1,2)
        if m*q/(2*w+q)+j*w/(w+2*q)*F(d-a,d-j+1)>F(2*m*j,h):return G
        u=1+(k-1)**2//2 if j==1 else two(k,d)+1
        if u==1:return G
        ex=15 if m==5 else F(9*m,2)
        assert h-w<=2*(w+q)
        sep=(p*h*Y-w*(Y-u)-ex+2*(w*m+q*j))/(w+q)-2*h
        c,err=group((m,j))
        one=max(p*h*Y/(weight(m)+q),(p*h*Y-(R-2)*err)/c)
        G=max(G,min(sep,one))
    return G
if __name__=='__main__':
    for k in range(13,19):
        print(k,*[two(k,d) for d in range(k+1,2*k)],flush=True)
