from range15 import *
from range148 import rows,deficit,rho
import ast
from pathlib import Path
src=Path('../research/link_range_fifteen_bounds.py')
raw={i.targets[0].id:ast.literal_eval(i.value) for i in ast.parse(src.read_text('utf-8-sig')).body if isinstance(i,ast.Assign) and isinstance(i.targets[0],ast.Name) and i.targets[0].id in ('ROWS','SPLIT','FOUR')}
table,split,four=map(raw.get,('ROWS','SPLIT','FOUR'))
gaps15=rows('link_eighth_fifteen.py')['GAPS']
def coeff(values):
    out=[F(0)]*len(values)
    for i,x in enumerate(values):
        p=[x]
        for j in range(len(values)):
            if j==i:continue
            p=[(b-j*a)/(i-j) for a,b in zip(p+[F(0)],[F(0)]+p)]
        out=[a+b for a,b in zip(p,out)]
    return out
def size():
    for K,e in [(9,F(5,8)),(15,F(16,25)),(40,F(2,3))]:
        for ray in (False,True):
            def value(k,u):
                D=1 if ray else 1+u
                m=F(k*k*(u+1 if ray else u),D)
                p=m/(2*k)+e*k
                b=m/k+F(k-3,2)
                v=2*p
                B=2*m/(k-1)+v
                c=F(5*k,2)
                A=(p-2)*(p+B+v)-6-3*v+B**2/4+2*c
                q=k*(b*b+B*b/2+c)**2-m*c*c-(8+4*v)*m*(m-1)-m*A*A/(4+4*v)
                return 4*D**5*(1+v)*(k-1)**4*q
            a=[coeff([value(k,u) for u in range(6)]) for k in range(K,K+11)]
            low=min(min(coeff(row)) for row in zip(*a))
            assert low>0
            print(K,ray,low,flush=True)
def run():
    size()
    for k,t,l in zip(range(9,13),(16,18,22,25),(15,18,21,24)):
        assert gap(k,15,t-1)>=0 and gap(k,16,l-1)>=0
    fast(10,12,18,70)
    layers(8,13,14,7,9)
    w=[479,448,416,383,348,311,272,230,184,131]
    assert all(4*v**3<=10**6*(23-2*i)**2 for i,v in enumerate(w,1))
    for T,Z,j in [(100,32,8),(200,42,10)]:
        assert (12-j)*(T+Z-14)>=11*(Z-1)
        assert 4*64*sum(w[:j])**3>10**6*9*(22*(Z-1)+63)**2
    for A,J in four:
        m=(J+23)//2
        assert A>=max(4*J+70,3*(25+J))
        assert 6*(A-1)<=min(18,2*m-J-3)*(A//2-m+2)
    for A,z,b,D in gaps15:
        if D<=35:
            e=z-1-F(2*(z-1),122-z)
            assert 135/(120-e)+F(240,76*29)<=e-D
        else:assert z>=D+7 and A>=2*D+30
        for a in range(A,120):
            if deficit(15,a,z,b)>=D:continue
            assert (a,z,b,D)==(34,13,8,9)
            assert deficit(15,a,z,18)>=D
            for i in range(b,18):
                assert (i-2)**2+8*(a+i-1)<=(a-D)**2
    for c in range(20,120):assert deficit(16,c,7,30)>=4
    st=Counter()
    for A,d,c,j in table+split:
        y=min(d,37-c) if c>=0 else 27 if c==-1 else 21
        assert j<=17 and y>=j+5 and d>=30
        def second(z,q,g):
            H=up(14,z,q)
            assert g>=3*Q and (g-H)*(g-2*Q)>=(3*z+2)*Q**2-H*Q,(A,z,q,j)
        def start(a):return max(22,min(d-c,(a-c+1)//2),min(d,33-c,a-11)) if c>=0 else 31 if c==-1 else 43
        for z in range(start(300),100):
            second(z,max(11,z-y),(z-j-(2 if z<=50 else 4))*Q)
            st[0]+=1
        for a in range(A,300):
            l=d
            while 3*inv(a+l,l)<=(a+l-j)*W:l+=1
            for z in range(start(a),a):
                p=a-z
                b=max(l,p)
                q=min(p,max(11,z-y))
                x=head(14,a,p)
                v=max(x,min(2*x,cap2(9,15,z,p,z-q)))
                m=(a-j)*Q-rho(x,a+14)
                if 3*b>a+6 and (m-rho(v-x,a+14))*b*(3*b-a-6)>=3*a*Q:
                    st[1]+=1;continue
                second(z,q,m-(ceil(F(2*a*Q,b*(2*b-a-3))) if 2*b>a+3 else Q+ceil(F(2*a*Q,b+2))))
                st[2]+=1
    print(st,flush=True)
if __name__=='__main__':run()

