"""Exact finite identity checks supplementing QBD-006 and QBD-013."""
from fractions import Fraction as F
from math import isqrt, gcd

def h2(a,b):
    """Hilbert symbol over Q_2 for nonzero signed integers."""
    e = f = 0
    while a % 2 == 0:
        a //= 2
        e += 1
    while b % 2 == 0:
        b //= 2
        f += 1
    exp = ((a-1)//2)*((b-1)//2) + e*((b*b-1)//8) + f*((a*a-1)//8)
    return (-1)**(exp % 2)

for m in range(1,2000,2):
    d = 2*m; D = d*d-1; M = d*(d-1)//2; c = d*D
    lhs = h2(d,c)**D * h2(c,c)**(D*(D-1)//2)
    rhs = h2(2,2*D)**M * h2(D,D)**(M*(M-1)//2)
    assert lhs == (-1)**((m-1)//2)
    assert rhs == -lhs
    assert isqrt(D)**2 != D and gcd(d,D)==1
print("QBD-006: 1000 odd-m binary Hilbert-symbol checks passed.")

# Gaussian integer calculations; Python complex is exact for the integer
# range used here (magnitudes below 16). No calls to trigonometric numerics.
def zeros(): return [[0 for i in range(4)] for j in range(4)]
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
def tr(A): return [list(row) for row in zip(*A)]
X=zeros(); Z=zeros()
for j in range(4):
    X[(j+1)%4][j]=1
    Z[j][j]=1j**j
H=[[1,0,1,0],[0,1,0,1],[1,0,-1,0],[0,1,0,-1]]
assert mul(tr(H),H)==[[2*(i==j) for j in range(4)] for i in range(4)]
def move(W): return [[v/2 for v in row] for row in mul(mul(tr(H),W),H)]
def matrix_on_edges(e,f,a,b,c,d):
    A=zeros()
    A[e[0]][e[1]]=a; A[e[1]][e[0]]=b
    A[f[0]][f[1]]=c; A[f[1]][f[0]]=d
    return A
assert move(X)==matrix_on_edges((0,1),(2,3),1,1,-1,1)
assert move(Z)==matrix_on_edges((0,2),(1,3),1,1,1j,1j)
assert move(mul(X,Z))==matrix_on_edges((0,3),(1,2),1j,1,1,-1j)
assert all((2**(2*r)//4-1)%2==1 for r in range(2,50))
# Upper bound on the last Taylor estimate using rational square-root bounds.
sqrt5upper=F(2237,1000); sqrt3lower=F(1732,1000); piupper=F(22,7)
assert sqrt5upper**2>5 and sqrt3lower**2<3
assert 3*(sqrt5upper/2-sqrt3lower)+F(9,2)*(2*piupper/15)**2<-1
assert 4*piupper/15<1
# F(2π/5)=(5-√5)/4-√(10+2√5)/2 < -1:
from fractions import Fraction
q=F(2236,1000); r=F(3804,1000)
assert q*q<5 and r*r<10+2*q
assert (5-q)/4-r/2<-1
print("QBD-013: 3 Weyl basis matrices and parity/rational strict bounds passed.")
