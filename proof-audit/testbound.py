from boundary5 import *
def free(y):
    for x in range(C(y,2)+2*y+1):
        w=4*(y+2*x)-(y+10)**2
        if w<=0:continue
        j=min(y+2,2+isqrt((w-1)//4))
        for row in cases(y,y+2,j,x,y-11,cost(y,x)):
            yield j,x,2*y-9,C(y+2,3)+cost(y,x),row
if __name__=='__main__':
    for m in range(28,31):
        for p in range(8,m-18):
            rows=list(run5(m,p))
            print(m,p,len(rows),rows[:1],flush=True)
    for y in (19,20):
        rows=list(free(y))
        print(y,len(rows),rows[:1],flush=True)
