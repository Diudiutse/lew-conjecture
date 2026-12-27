from fractions import Fraction as F
from math import comb
from itertools import product
table=[]
for i,r,b in [(2,64,660),(3,59,695),(4,55,730),(5,52,763),(6,50,800)]:
    q,r,c=F(i,10),F(r,100),F(b,1000)
    A=min((u+v)/2-r*u*v-F(1,4) for u,v in product((1-q,1+q),repeat=2))
    assert A>0
    gamma=F(1,4)+q*q/(4*A*(4+2*q)**2)
    assert max(1+q,1/(2*r)+2*gamma)<=2*c
    table.append((q,c))
grid=[F(1),F(5,4),F(7,5),F(3,2)]
for a,b in zip(grid,grid[1:]):
    assert (1+2/(15*b))/(1+b)-1/(16*a*a)>=F(2,5)
poly=[-F(8,5),0,F(1,16)+F(16,5),-F(2,15),-1+F(2,15)-F(1,16)-F(8,5),1]
def coeff(m):return sum(poly[i]*comb(i,m)*F(3,2)**(i-m) for i in range(m,6))
assert all(coeff(i)>0 for i in range(6))
if __name__=='__main__':print(table,[coeff(i) for i in range(6)])
