from fractions import Fraction as F
from math import isqrt,sqrt
from functools import cache
Z=10**12
def root(x,up=1):
    return F(isqrt(int(x*Z*Z))+up,Z)
common=[(170,190,230),(198,215,255),(230,252,285),(275,294,325),(0,270,280)]
typ=[(108,130,176),(115,135,180),(123,143,188),(135,157,197),(150,170,215)]
small=[(135,152,203),(150,168,217)]
tables={
70:[(100,121,182),(102,123,184),(105,126,187),(109,130,191),(115,134,192),(123,144,202)]+small,
90:[(100,116,172),(102,118,174),(105,121,177),(109,125,181),(115,130,186),(123,140,196)]+small,
125:[(100,125,177),(102,125,177),(104,127,177)]+typ,
140:[(101,125,170),(104,127,172)]+typ}
def suggest(data,local):
    a,w,l,h,s,S,c,b,B,f,m=map(float,data)
    best=(float('inf'),0)
    for i in range(4,26 if local else 50):
        t=i/4
        if t*(1-B)<=2*h:continue
        v=0
        for z in (l,h):
            r=w-a+z*(f+m*t)/2
            d=1-2*z/t
            for y in (s,S):
                q=r+y*(1-z)
                x=t+z-y
                u=(q+c*max(x,0)**2/(4*t))/(d-B)
                if local:
                    p=q+c*(1/12+max(0,x-1/6)**2/(4*t-1/3))
                    D=d*d-12*b*b*p
                    if D>0:u=min(u,2*p/(d+sqrt(D)))
                v=max(v,u)
        best=min(best,(v,i))
    return F(best[1],4),F(1+int(best[0]*10**8),10**8)
def run(K):
    e=F(1,K); eta={70:F(1,89),90:F(1,124),125:F(1,139),140:F(0)}[K]
    local=K<125
    g=1-e; goal=F(57,20) if K==70 else F(27,10)
    k=root(F(K),0); target=g/2
    for end,i,j in tables[K]+common:
        J=F(end,100)
        assert (not J or J>g) and j>=i and F(i,100)>=1+2*e
        def S(v):return (i+(j-i)*min(1,max(0,(10*v-3)/4)))*F(1,100)
        def visit(l,t,p,x,h):
            x=min(x,max(F(0),t-eta))
            if x<p:return []
            assert h<32
            s,u=S(l),S(t+e)
            assert s>x+3*e
            W=min(x*(x+e),t*max(F(0),t-eta))/2
            b=F(159,100)/k/(s-e)
            D=root(x+(x*x+4*t*e)/s)
            r=root((x+e)*e)/s
            delta=max(F(0),t-eta) if local else t
            L=min(delta*(delta+u),x*(x+u)+4*t*e)
            @cache
            def iterate(w):
                v=None; T=F(0)
                for _ in range(5):
                    y=2*root(1-T/t)
                    M=min(1+1/(2*s*k),y+r)
                    f=(min(1,y+2*r)*root(x)+2*M*D)/k
                    m=M*M*e/(2*s)
                    c=min(F(1),1-T+2*W*e/s**2)
                    B=b*root(c)
                    a,V=suggest((target,w,l,t,s,u,c,b,B,f,m),local)
                    assert a>F(1,12) and (1-B)*a>2*t and V>0
                    for z in (l,t):
                        for q in (s,u):
                            X=a+z-q
                            fee=B*V+c*max(F(0),X)**2/(4*a)
                            if local:fee=min(fee,3*(b*V)**2+c*(F(1,12)+max(F(0),X-F(1,6))**2/(4*a-F(1,3))))
                            assert fee+w+q*(1-z)+z*(f+m*a)/2-(1-2*z/a)*V<target
                    if v is not None and v<=V:break
                    v=V
                    if not J or s<=J:break
                    T=max(F(0),l-e*((root(t*(v+L)/(s-x))+root(2*W))/(s-J))**2)
                    assert T<=l
                    if not T:break
                return v,T
            def part(a,d,n):
                j0=t*(1-a)
                w=min(W,j0*max(F(0),j0-eta)/2+t*e*(3-2*a)) if local else W
                v,T=iterate(w)
                z=t*d
                A2=min(z/(s-e-x),(z+2*e*(t-z)/(s-e-x))/(s-e)) if local else t/(s-e)
                A=root(A2)
                U=root(A2*(2*t*e*A2+x*z))
                G=root(v*(1+A2)**2+min(z*z,x*(x+e)+z*e)+(root(3*t*e)+U)**2)
                B=G/2+root(g*A*(g*A+U)+G*G/4)-g*A
                den=(g-2*e)/root(g)-(A+B/(2*(g-e)))/k
                V=max(F(0),v+t*e-eta*(goal-2*t+p)/2)
                room=goal-2*t+p+(2 if l else 1)*eta
                if den>0 and room*den>root(2*V*(2-T))+B*V/(g*(g-e)*k):return [(h,n)]
                if not local or n>=11 or d-a<2*(t-l)+(x-p)/2:return None
                b0=(a+d)/2
                left=part(a,b0,n+1)
                if left:
                    right=part(b0,d,n+1)
                    if right:return left+right
            done=part(F(0),F(1),0)
            if done:return done
            if 2*(t-l)>=x-p:
                y=(t+l)/2
                return visit(l,y,p,x,h+1)+visit(y,t,p,x,h+1)
            y=(p+x)/2
            return visit(l,t,p,y,h+1)+visit(l,t,y,x,h+1)
        out=visit(F(0),F(1),F(0),F(1),0)
        print(K,g,J,i,j,len(out),max(out),flush=True)
        g=J
    assert not g
if __name__=='__main__':
    for K in [125,140,90,70]:run(K)
