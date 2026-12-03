"""Exact polynomial certificate for the large-hyperplane case."""
from sympy import Poly, symbols, together
x,y,z=symbols("x y z")
m=x+2
d=y+1
b=d+2*m-2+z
n=b+d
k=2*m-1
a=d/(b-m+1)
c=(d+z)/(d+m-1)
lower=((d+z)*a+k*d*c)/(d+z+k*d)
target=(m-1)*(n-2*m+1)/(m*(n+m))
den=(d+z+k*d)*(b-m+1)*(d+m-1)*m*(n+m)
poly=Poly(together((lower-target)*den).cancel(),x,y,z)
assert all(coefficient>0 for coefficient in poly.coeffs())
assert poly.coeff_monomial(1)>0
print("Monomials:",len(poly.terms()),"minimum coefficient:",min(poly.coeffs()),
      "constant:",poly.coeff_monomial(1))
for exponent in range(poly.degree(z)+1):
    print("coefficient of z^%d:"%exponent,poly.as_expr().expand().coeff(z,exponent))
