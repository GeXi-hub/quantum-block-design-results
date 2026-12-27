"""Exact rational identities supplementing the analytic QBD-014 proof."""
from fractions import Fraction as F
from itertools import product
t=F(5,3)
assert (F(29,45)-F(1,3))**2 > F(4,27)*(1-F(29,75))
# Bilinear corner expressions via polynomial-valued coefficients in A,B.
def add(p,q):
    r=p.copy()
    for k,v in q.items(): r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v}
def mul(p,q):
    r={}
    for (a,b),v in p.items():
        for (c,d),w in q.items():
            k=(a+c,b+d); r[k]=r.get(k,0)+v*w
    return {k:v for k,v in r.items() if v}
A={(1,0):F(1)}; B={(0,1):F(1)}
negA={(1,0):F(-1)}; negB={(0,1):F(-1)}
coeffs={
 (F(1),F(1)):{(0,0):F(4,9),(1,0):F(1,3),(0,1):F(1,3),(1,1):F(1)},
 (F(1),F(2,3)):{(0,0):F(2,3),(1,0):F(-1,3),(0,1):F(1,3),(1,1):F(1)},
 (F(2,3),F(1)):{(0,0):F(2,3),(1,0):F(1,3),(0,1):F(-1,3),(1,1):F(1)},
 (F(2,3),F(2,3)):{(0,0):F(1),(1,0):F(-1,3),(0,1):F(-1,3),(1,1):F(1)}
}
for (a,b),target in coeffs.items():
    got=add(add(mul({(0,0):a}, B),mul({(0,0):b},A)),mul(add({(0,0):t-a},negA),add({(0,0):t-b},negB)))
    assert got==target
print("QBD-014: rational Kraus spectral bound and all four bilinear corner polynomials passed.")
# T_c = u T_0 + (1-u) D. Represent image matrices on each matrix unit Eij
# as (constant, u-linear) pairs. Gram coefficients are rational exactly.
def image(i,j):
    D=[[F(int(i==j and k==l),3) for l in range(5)] for k in range(5)]
    T0=[[F(int(k==i and l==j)) if k<3 and l<3 else F(int(i==j and k==l),3) for l in range(5)] for k in range(5)]
    H=[[T0[k][l]-D[k][l] for l in range(5)] for k in range(5)]
    return D,H
def inner(A,B): return sum(A[k][l]*B[k][l] for k in range(5) for l in range(5))
for i,j,k,l in product(range(3),repeat=4):
    D,H=image(i,j); E,J=image(k,l)
    gram=(inner(D,E),inner(D,J)+inner(H,E),inner(H,J))
    assert gram==(t*int(i==j and k==l)/3,0,F(int(i==k and j==l))-F(int(i==j and k==l),3))
for k,l in product(range(5),repeat=2):
    assert sum(image(i,i)[0][k][l] for i in range(3))==int(k==l)
    assert sum(image(i,i)[1][k][l] for i in range(3))==0
for i,j in product(range(3),repeat=2):
    D,H=image(i,j)
    assert sum(D[k][k] for k in range(5))==t*int(i==j)
    assert sum(H[k][k] for k in range(5))==0
print("QBD-014: 81 symbolic Gram coefficients and unital/trace-balance identities passed.")
