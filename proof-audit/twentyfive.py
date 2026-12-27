from fastpeel import *
def fixed25():
    y=25
    p=27
    for x in range(141,351):
        j=min(27,2+isqrt((8*x-1126)//4))
        for row in cases(y,p,j,x,4,cost(y,x),21):
            if not permit(y,p,j,31,31,x,None,row):continue
            r=test(y,p,14,(j,x,31,None,row))
            assert r is None,r
        if x%20==0:print(x,'ok',flush=True)
    print('210 ok')
if __name__=='__main__':
    contacts()
    for p in range(10,15):verify(39,p,21)
    fixed25()
