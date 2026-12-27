#!/usr/bin/env python3
"""ECTFF_C(4,N,2), N=2,...,16. Run with Python >=3.9.
--exact-only : integer interval certificate for the two phase triangles and
               the nonzero Fourier compression; standard library only.
Default      : also build every projector using NumPy and check it numerically.
--csv FILE   : export approximations (one-based indices). No search or fitting.
Exact identities and the proof of the remaining zero equalities are in the note.
"""
import argparse
from math import isqrt, sqrt, pi
from itertools import combinations

# Fixed denominator interval arithmetic. Endpoints below are integers / S.
S = 10**20
def ceildiv(a,b):
    return -((-a)//b)
def real(x):
    if isinstance(x, I): return x
    if not isinstance(x,int): raise TypeError('integer constants only')
    return I(S*x,S*x)
class I:
    def __init__(self,l,h):
        if l>h: raise ArithmeticError("unordered interval")
        self.l,self.h=l,h
    def __add__(self,y):
        y=real(y)
        return I(self.l+y.l,self.h+y.h)
    __radd__=__add__
    def __neg__(self): return I(-self.h,-self.l)
    def __sub__(self,y): return self+(-y)
    def __rsub__(self,y): return (-self)+y
    def __mul__(self,y):
        y=real(y)
        w=[a*b for a in (self.l,self.h) for b in (y.l,y.h)]
        return I(min(w)//S,ceildiv(max(w),S))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=real(y)
        if y.l<=0: raise ArithmeticError("positive divisor required")
        return self*I(S*S//y.h,ceildiv(S*S,y.l))
    def root(self):
        if self.l<0: raise ArithmeticError("negative radicand")
        return I(isqrt(S*self.l),isqrt(S*self.h)+1)
    def check(self,low,high):
        if not low*S < 10*self.l <= 10*self.h < high*S:
            raise ArithmeticError("enclosure failed")
        return f"({low}/10,{high}/10)"
class Z:
    def __init__(self,x,y=0): self.x,self.y=real(x),real(y)
    def __add__(self,b): return Z(self.x+b.x,self.y+b.y)
    def __sub__(self,b): return Z(self.x-b.x,self.y-b.y)
    def __mul__(self,b):
        return Z(self.x*b.x-self.y*b.y,self.x*b.y+self.y*b.x)
    def norm(self): return (self.x*self.x+self.y*self.y).root()
    def conj(self): return Z(self.x,-self.y)

def coefficients(L,z):
    def F(p,q):
        a,b=L[p]
        c,d=L[q]
        return a*c*z[2*q%5]-b*d*z[q%5]-b*c*z[(3*p+q)%5]
    return F(0,1)+F(1,0), F(2,4)+F(4,2), F(3,3)

def interval_certificate(n):
    rt=lambda x: real(x).root()
    phi=(1+rt(5))/2
    r=rt((real(5)/2 if n==15 else real(3))/(1+phi*phi))
    x,y=-r,phi*r
    if n==15:
        u,v=x,y
        x,y=real(0),real(0)
        boxes=[(79,81),(93,95),(93,95),(34,37)]
    else:
        u,v=(-x+rt(8)*y)/3,(-y-rt(8)*x)/3
        boxes=[(20,22),(69,71),(74,76),(6,7)]
    a,b=(u+rt(u*u+4))/2,(v+rt(v*v+4))/2
    z=[Z(1),Z((rt(5)-1)/4,rt(10+2*rt(5))/4)]
    for j in range(2,5): z.append(z[-1]*z[1])
    L=[(Z(-x-2*u),Z(-y-2*v))]
    for m in range(1,5):
        L.append((Z(rt(2))*(z[-2*m%5]*Z(real(1)/b)-Z(b)),
                  Z(rt(2))*(Z(a)-z[-m%5]*Z(real(1)/a))))
    vals=[c.norm() for c in coefficients(L,z)]
    t=(L[0][0]*z[2]+L[0][1]*z[4]).y
    vals.append(t if t.l>0 else -t)
    print('N =',n,'outward enclosures for |C|, |D|, |E|, |Delta|:',
          *(v.check(*p) for v,p in zip(vals,boxes)))
    for j in range(3):
        if vals[j].h >= sum(vals[k].l for k in range(3) if k!=j):
            raise ArithmeticError("triangle inequality not certified")
    if vals[3].l<=0: raise ArithmeticError("singular compression")

# Numerical evaluation below, independent of the integer certificate.
def e(i,j):
    M=np.zeros((6,6))
    M[i-1,j-1]=1
    return M-M.T
def plane_rotation(m,k):
    t=2*pi*k/m
    return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
def blocks(*B):
    L=np.zeros((6,6)); k=0
    for M in B:
        r=len(M); L[k:k+r,k:k+r]=M; k+=r
    return L
def small(n):
    if n<=6:
        # Householder maps (1,...,1)/sqrt(n) to the last unit vector.
        v=np.ones(n)/sqrt(n); v[-1]-=1
        H=np.eye(n)-2*np.outer(v,v)/(v@v)
        return [sum(sqrt(n)*r[j]*e(1,j+2) for j in range(n-1)) for r in H]
    m=n-1 if n in (11,14) else n
    s=1/sqrt(2)
    if n in (7,9,13,14):
        h={7:(0,1,2),9:(0,1,3),13:(1,3,4),14:(1,3,4)}[n]
        T=blocks(*(plane_rotation(m,k) for k in h))
        if n==7: B=e(1,5)+sqrt(2)*e(3,5)
        if n==9: B=e(1,3)+e(1,5)+sqrt(2)*e(3,5)
        if n==13: B=sqrt(2)*(e(1,3)+e(1,5)+e(3,5))
        if n==14:
            t=-1/sqrt(56)
            B=t*e(1,2)+e(1,3)+sqrt(1-t*t)*e(1,5)+t*e(2,5)+e(3,5)
            H=e(1,2)
    else:
        T=blocks(np.diag([1.,-1.]),plane_rotation(m,1),plane_rotation(m,2))
        if n==8: B=s*(e(1,2)+e(1,3)+e(2,3))+e(2,5)+e(3,5)
        if n in (10,12):
            B=s*e(1,2)+e(1,5)+e(2,3)-sqrt(2)*e(3,5)
            if n==12: B+=e(2,5)
        if n==11:
            lo,hi=0.,0.2
            for _ in range(64):
                z=(lo+hi)/2
                if 11*z*(1-z)*(3+z)<1: lo=z
                else: hi=z
            t=-1/sqrt(22); y=sqrt((lo+hi)/2); h=y*(1+y*y)/2
            B=(s*e(1,2)+h*e(1,3)-s*t*e(1,4)+e(1,5)+e(2,3)
               +y*e(2,5)+t*e(3,4)+(h*y-1)/s*e(3,5)-t*y*e(4,5))
            H=e(3,4)
    out=[]
    B=B*sqrt(2*(n-1))/np.linalg.norm(B)
    for _ in range(m):
        out.append(B); B=T@B@T.T
    if n!=m: out.append(sqrt(n-1)*H)
    return out

def large(n):
    phi=(1+sqrt(5))/2
    X=np.array([-1.,phi])*sqrt(3/(1+phi*phi))
    if n==15: U=X*sqrt(5/6); X=np.zeros(2)
    else: U=(-X+sqrt(8)*np.array([X[1],-X[0]]))/3
    a,b=(U+np.sqrt(U**2+4))/2
    z=np.exp(2j*pi*np.arange(5)/5)
    L=[-X-2*U]+[sqrt(2)*np.array([z[-2*m%5]/b-b,a-z[-m%5]/a]) for m in range(1,5)]
    C,D,E=coefficients(L,z)
    t=(abs(C)**2+abs(D)**2-abs(E)**2)/(2*abs(C)*abs(D))
    u=-C/abs(C)*abs(D)/D*(t+1j*sqrt(1-t*t))
    v=(-C-D*u)/E
    alpha=(1/(u*u*v))**0.2; beta=u*alpha**2
    h=np.array([1,alpha,beta,beta.conjugate(),alpha.conjugate()])
    K=np.fft.ifft(np.asarray(L)*h[:,None],axis=0)
    if np.max(abs(K.imag))>1e-12: raise ArithmeticError('nonreal K')
    def edges(Y):
        return sum(Y[i,j]*e(i+1,1+(i+j+1)%5) for i in range(5) for j in range(2))
    V=np.zeros((5,2)); V[0]=[a,b]; V[4,0]=-1/a; V[3,1]=-1/b
    out=[]
    for i in range(5):
        W=edges(np.roll(V,i,axis=0))
        for sign in [1,-1]: out.append(W+sign*sqrt(n/2)*e(i+1,6))
    for i in range(5): out.append(edges(np.roll(K.real,i,axis=0)))
    if n==16: out.append(edges(np.tile(X,(5,1))))
    return out

def projectors(n):
    L=np.array(small(n) if n<=14 else large(n))
    pairs=list(combinations(range(6),2))
    b=np.stack([L[:,i,j] for i,j in pairs],axis=1)
    X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1,-1]); J=np.eye(2)
    g=[np.kron(X,J),np.kron(Y,J),np.kron(Z,X),np.kron(Z,Y),np.kron(Z,Z)]
    G=np.stack([1j*g[i]@g[j] if j<5 else g[i] for i,j in pairs])
    A=np.einsum('ni,ijk->njk',b,G)/sqrt(n-1)
    P=(np.eye(4)+A)/2
    residuals=[
        b@b.T-n*np.eye(n)+1, np.linalg.svd(L,compute_uv=False)[:,2:],
        P-P.conj().transpose(0,2,1), P@P-P, np.trace(P,axis1=1,axis2=2)-2,
        P.sum(axis=0)-n*np.eye(4)/2,
        np.einsum('ijk,lkj->il',P,P)-(n*np.eye(n)+n-2)/(n-1)]
    err=max(float(np.max(abs(d))) for d in residuals)
    if not np.isfinite(err) or err>1e-11: raise ArithmeticError((n,err))
    print('N = %2d   max numerical residual %.3e'%(n,err))
    return P

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--exact-only',action='store_true')
    ap.add_argument('--csv',metavar='FILE')
    args=ap.parse_args()
    if args.exact_only and args.csv: ap.error('CSV export requires the numerical check')
    for n in [15,16]: interval_certificate(n)
    print('Integer interval certificates passed.')
    if not args.exact_only:
        import numpy as np
        data={n:projectors(n) for n in range(2,17)}
        if args.csv:
            import csv
            with open(args.csv,'w',encoding='utf-8',newline='') as f:
                wr=csv.writer(f); wr.writerow(['N','projector','row','col','real','imag'])
                for n,M in data.items():
                    for (k,i,j),v in np.ndenumerate(M):
                        wr.writerow([n,k+1,i+1,j+1,format(v.real,'.17g'),format(v.imag,'.17g')])
