from fractions import Fraction as F
C=F(19,11)
assert (F(3,4)+(F(9,16)+6)/12)/(1-F(3,48))<F(7,5)
for c,d,x in [(C,6,1),(C,4,F(28,100)),(C,F(25,9),F(1,5)),(F(7,5),F(25,9)-F(3,4),F(13,100))]:
    assert ((9-d)*x)**2>c*(F(1,144)+4*x)
assert C/5+F(5,576)<F(36,100)
assert 12*13*100<126**2
assert F(1,20)<F(9,40)**2
assert F(3,512)<F(8,100)**2 and F(108,100)**2<F(117,100)
for b,A,e,c,bounds in [(5,1,-F(5,8),1,[2,15]),(4,F(3,4),0,F(117,100),[60,40]),(4,F(3,2),F(3,16),F(117,100),[50,6])]:
    for a,L in zip([0,12],bounds):
        z=7-F(a,b)
        g=F(3742 if not a else 724 if b==5 else 634,1000)
        assert g*(g+a)>2*z and z+e>A
        margin=z+e-g-2*c*z/(z+e-A)
        print(b,A,a,margin)
        assert margin>F(L,100)
for a,x,L in [(F(1,3),F(2,3),F(9,2)),(1,1,6),(1,F(4,3),F(27,4))]:
    # Recover quadratic from values at -1,0,1.
    def poly(z):
        return 3+F(a,2)+2*a*(1-z)+(x-2)*z+z*(2*x*z+F(8,3)*(1+x)*(1-z))
    c=poly(0)
    b=(poly(1)-poly(-1))/2
    d=c-(poly(1)+poly(-1))/2
    print(c,b,d,c+b*b/(4*d))
    assert d>0 and c+b*b/(4*d)<=L
for k,S in enumerate([78,125,180,252],4):
    h=k-1
    V=F(h*((h-1)*S+(h-1)**2+7*k*k),S-h+1)
    A=F(h*(h-1),S*S)
    D=S-3*(h-1)-9*h
    # positivity of the entire quadratic after squaring
    print(k,V/D+D*A/4)
    assert D>0 and (F(D,2)-4*V)**2<4*D*D*(F(1,16)-V*A)
assert F(44,35*24)+F(6,1296)<F(58,1000)
assert F(24,100)**2>F(44,35)*(F(1,1296)+F(4,100))
assert 4*3*23*101*100<(2300-1414)**2*8
