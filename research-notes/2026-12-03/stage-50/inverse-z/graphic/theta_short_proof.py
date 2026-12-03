from sympy import symbols, cancel, Poly, fraction
k,r,u,v=symbols('k r u v')
def H(k,r):
    return (k*k-k*(r+1))/r+2*r+1-2*(r+1)/(k+1)
def check(name,expr,subs):
    num,den=fraction(cancel(expr.subs(subs,simultaneous=True)))
    sets=[Poly(p,u,v).coeffs() for p in (num,den)]
    assert all(min(a)>0 for a in sets) and num.subs({u:0,v:0})>0 and den.subs({u:0,v:0})>0
    print(name,[(len(a),min(a)) for a in sets])
def det(B):
    return (k+1)*(r-k+1)*H(k,r)**2-k*(r-k)*B*H(k+1,r)
# k at least one step above the center, at least one step below endpoint.
# u=2k-r-1, v=r-k-1. Exceptions touching the center are checked separately.
check('upper interior',det(H(k-1,r)),{k:u+v+2,r:u+2*v+3})
check('even neighbor',det(H(k-1,r)+1/k),{k:u+3,r:2*u+4})
check('even center',(k+1)*(H(k,r)+1/(k+1))-(r-k)*H(k+1,r),{k:u+1,r:2*u+2})
check('odd center',(k+1)*H(k,r)-(r-k)*H(k+1,r),{k:u+2,r:2*u+3})
