def gap(k,r,T):
    p=r+k-2
    # j=k-i
    def val(i):
        x=2*T+i*(i-1)
        return 4*x*(x+2*(k-i-1)*T)*p*p-p*(2*(r+1)*T+x)**2-4*(T-1)*((p+1)*T)**2
    return min(val(i) for i in range(1,k+1))
if __name__=='__main__':
    for b,c,d in [(1,3,12),(2,2,6),(3,1,4)]:
        z=min((gap(k,r,c*k-d),k,r) for k in range(6,268) for r in (2,k*b))
        print(z)
        assert z[0]>0
    for k,T in enumerate((9,11,14,17),6):
        assert min(gap(k,r,T) for r in (2,3))>0
    for r,T in enumerate([9]*3+[8]*5+[7]*2+[6]*2+[5]*2+[4,3,2,1],2):
        assert gap(6,r,T)>0
        print(r,T+1,gap(6,r,T))
