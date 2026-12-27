from fractions import Fraction as F
from math import isqrt,sqrt
from functools import cache
Z=10**12
def root(x,up=1):
    return F(isqrt(int(x*Z*Z))+up,Z)

from bisect import bisect_left,bisect_right
loTab=[(100,127,260),(103,130,262),(110,134,265),(123,145,270),(135,155,280),(150,165,285),(175,190,290),(200,210,300),(235,235,300),(275,267,320),(0,230,260)]
hiTab=[(100,117,205),(102,119,207),(105,121,209),(109,125,213),(115,130,214),(123,137,222),(135,149,232),(150,160,247),(170,179,260),(198,200,274),(223,227,294),(250,256,307),(276,278,322),(0,221,239)]
def suggest(data,local,cross):
    a,w,l,h,s,S,c,b,B,f,m=map(float,data)
    best=(float('inf'),0)
    for i in range(4,26 if local else 50):
        t=i/4
        if t*(1-B)<=float(cross)*h:continue
        v=0
        for z in (l,h):
            r=w-a+z*(f+m*t)/2
            d=1-float(cross)*z/t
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

from math import ceil,comb
tab=[1080, 1056, 1034, 1015, 998, 983, 969, 957, 946, 935, 926, 917, 909, 901, 894, 887, 881, 875, 869, 864, 859, 854, 850, 846, 841, 838, 834, 830, 827, 824, 820, 817, 814, 812, 809, 806, 804, 801, 799, 797, 794, 792, 790, 788, 786, 784, 783, 781, 779, 777, 776, 774, 773, 771, 770, 768, 767, 765, 764, 763, 761, 760, 759, 758, 757, 755, 754, 753, 752, 751, 750, 749, 748, 747, 746, 745, 744, 743, 742, 742, 741, 740, 739, 738, 737, 737, 736, 735, 734, 734, 733, 732, 732, 731, 730, 730, 729, 728, 728, 727, 726, 726, 725, 725, 724, 723, 723, 722, 722, 721, 721, 720, 720, 719, 719, 718, 718, 717, 717, 716, 716, 715, 715, 714, 714, 714, 713, 713, 712, 712, 711, 711, 711, 710, 710, 709, 709, 709, 708, 708, 707, 707, 707, 706, 706, 706, 705, 705, 705, 704, 704, 704, 703, 703, 703, 702, 702, 702]
def prove():
    assert len(tab)==158
    for m,v in enumerate(tab,13):
        c=F(v,10000)
        assert F(1,16)<=c<=F(11,100)
        def test(l,h,depth):
            assert depth<20
            # substitute w=(l+hX)/(1+X), certify coefficient signs
            def val(x):
                w=l+x*h
                t=1+x
                return m*m*w*w*(4*c*t*t-w*w)+(t-w)**2*(4*c*F(223,100)*t*t-64*c*c*m*m*w*w)
            p=val(0)
            q=(val(1)-val(-1))/2
            b=(val(1)+val(-1))/2-p
            d=((val(2)-val(-2))/4-q)/3
            e=((val(2)+val(-2))/2-p-4*b)/12
            if min(p,q-d,b-e,d,e)<0:
                z=(l+h)/2
                test(l,z,depth+1);test(z,h,depth+1)
        test(F(0),root(2*c),0)
    print('table',len(tab),flush=True)
def tail(s,u,t,last):
    n=ceil(last*s-1)
    assert 13<=n<=170
    c=F(tab[n-13],10000)
    D=2+6*c-(2*(1-2*c)/(last*u-1) if t<1 else 0)
    assert D-c>=F(223,100)
    return root(D/(16*c))

def run(K,last,goal,integer=False):
    e=F(1,K);eta=F(1,last)
    grid=sorted({F(i,k) for k in range(K,last+1) for i in range(k+1)})
    local=True;g=1-e
    k=root(F(K),0);target=g/2
    def block(g,J,i,j,lq,hq,mu):
        cross=2-lq*mu
        assert (not J or J>g) and j>=i and F(i,100)>=1+2*e
        def S(v):return (i+(j-i)*min(1,max(0,(10*v-1)/9)))*F(1,100)
        def visit(l,t,p,x,h):
            x=min(x,max(F(0),t-eta))
            L,R=bisect_left(grid,l),bisect_right(grid,t)-1
            A,B=bisect_left(grid,p),bisect_right(grid,x)-1
            if R<L or B<A:return []
            l,t,p,x=grid[L],grid[R],grid[A],grid[B]
            if l>t or p>x or p>max(0,t-eta):return []
            assert h<32
            s,u=S(l),S(t+e)
            if integer:
                assert last==K
                u=max((int(K*S(t))+1)*e,int(K*u)*e)
                s=(int(K*s)+1)*e
            assert s>x+3*e
            W=min(x*(x+e),t*max(F(0),t-eta))/2
            b=tail(s,u,t,last)/k/(s-e)
            D=root(x+(x*x+4*t*e)/s)
            r=root((x+e)*e)/s
            delta=max(F(0),t-eta) if local else t
            L=min(delta*(delta+u),x*(x+u)+4*t*e)
            D2=min(x+(x*x+4*t*e)/s,delta+delta**2/s)
            D=root(D2)
            rr=root(x*e)/s
            alt=(2*root(D2+x/3)+rr*D)/k+x*e/s
            @cache
            def iterate(w):
                v=None; T=F(0)
                for _ in range(5):
                    y=2*root(1-T/t) if t else F(2)
                    M=min(1+1/(2*s*k),y+r)
                    f=(min(1,y+2*r)*root(x)+2*M*D)/k
                    m=M*M*e/(2*s*(1-mu))
                    if alt<f:f,m=alt,(1+rr/2)**2*e/(2*s)
                    c=min(F(1),1-T+2*W*e/s**2)
                    B=b*root(c)
                    a,V=suggest((target,w,l,t,s,u,c,b,B,f,m),local,cross)
                    assert a>F(1,12) and (1-B)*a>cross*t and V>0
                    for z in (l,t):
                        for q in (s,u):
                            X=a+z-q
                            fee=B*V+c*max(F(0),X)**2/(4*a)
                            if local:fee=min(fee,3*(b*V)**2+c*(F(1,12)+max(F(0),X-F(1,6))**2/(4*a-F(1,3))))
                            assert fee+w+q*(1-z)+z*(f+m*a)/2-(1-cross*z/a)*V<target
                    if v is not None and v<=V:break
                    v=V
                    if not J or s<=J:break
                    T=max(F(0),l-e*((root(t*(hq*v+L)/(s-x))+root(2*W))/(s-J))**2)
                    if l:
                        b0=root(2*W)
                        a0=root(t*(v+L)/(s-x))+b0
                        change=s-J-e*b0*a0/(s*l)
                        if change>0:T=max(T,l*l*change**2/(l*change**2+e*a0*a0))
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
                G=root(v*(1+min(A2,2*(x+e)/(s-e-x)))**2+min(z*z,x*(x+e)+z*e)+(root(3*t*e)+U)**2)
                B=G/2+root(g*A*(g*A+U)+G*G/4)-g*A
                den=(g-2*e)/root(g)-(A+B/(2*(g-e)))/k
                V=max(F(0),v+t*e-eta*(goal-2*t+p)/2)
                room=goal-2*t+p+(2 if l else 1)*eta
                V=max(F(0),v+t*e-eta*room/2-eta**2)
                weight=min(2-T,2-2*T+4*t*e/(s-x))-min(1-T,eta*room/g)
                if den>0 and room*den>root(2*V*weight)+B*V/(g*(g-e)*k):return [(h,n)]
                if not local or n>=11 or d-a<2*(t-l)+(x-p)/2:return None
                b0=(a+d)/2
                left=part(a,b0,n+1)
                if left:
                    right=part(b0,d,n+1)
                    if right:return left+right
            done=part(F(0),F(1),0)
            if done:return done
            assert t>l or x>p,(K,l,t,p,x,g,J)
            if 2*(t-l)>=x-p:
                y=(t+l)/2
                return visit(l,y,p,x,h+1)+visit(grid[bisect_right(grid,y)],t,p,x,h+1)
            y=(p+x)/2
            return visit(l,t,p,y,h+1)+visit(l,t,grid[bisect_right(grid,y)],x,h+1)
        out=visit(F(0),F(1),F(0),F(1),0)
        print(K,g,J,i,j,len(out),max(out),flush=True)

    for end,i,j in ([(100,117,215),(103,120,220),(110,126,230),(123,136,240),(135,152,255)]+loTab[5:] if K>=37 else loTab):
        if K==50 and end==100:i,j=121,214
        J=F(end,100)
        if K>=50 and 0<end<=135:
            block(g,J,i,j,0,F(2,5),0)
            block(g,J,i,j,F(2,5),1,F(3,5))
        else:block(g,J,i,j,0,1,0)
        g=J
    assert not g
if __name__=='__main__':
    prove()
    for K,H,d in [(45,47,286),(48,49,280)]:run(K,H,F(d,100))
    run(44,44,F(125,44))
    for K,v in enumerate([81,81,81,81,82,83,83,85,87,88,89,91,93,94,95,97,99,101,103,104,107,108,110,113,111,113,115,117,119,121,123],13):
        run(K,K,F(v,K),True)
