"""Unbounded Presburger certificate for products of three B-polynomials."""
from z3 import And, If, Ints, SolverFor, get_version_string, unsat

a,b,c,k,h=Ints("a b c k h")
def positive(x):
    return If(x>0,x,0)
def indicator(p):
    return If(p,1,0)
def two(j):
    triangle = (positive(j+1)-positive(j-a)-positive(j-b)
                +positive(j-a-b-1))
    return (triangle + indicator(And(j>=1,j<=a+1))
            + indicator(And(j>=1,j<=b+1))+indicator(j==2))
def delta(j):
    return two(j)+two(j-1)-two(j-2)-two(j-c-1)

s=SolverFor("QF_LIA")
s.add(a>=3,b>=a,c>=b,k>=0,h>k,h<=a+b+c,delta(k)<0,delta(h)>0)
print('Z3',get_version_string(),flush=True)
result=s.check()
print(result,flush=True)
if result!=unsat: print(s.model())
