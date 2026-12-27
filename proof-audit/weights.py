from fractions import Fraction as F
vals=[]
for k in range(13,20):
    for b in (1,2):
        for m in range(b+2,k+1-b):
            if k>=17 and b==1 and m!=5:continue
            h=m+b
            for d in range(h-1,k+2+max(0,h-3)):
                w=F(m,3);q=F(b+1,2)
                v=F(2*m*b,h)-m*q/(2*w+q)-b*w/(w+2*q)*F(d-h+2,d-b+1)
                assert v>=0
                vals.append((v,k,b,m,d))
print(len(vals),min(vals))
