# QBD-003 — Near-maximal half-rank equichordal tight fusion frames

The projection/involution equivalence is defined in [QBD-001](four-dimensional-spectrum.md).

**Theorem.** For each prime power q≡3 (mod 4), ECTFF(q+1,q²+q+2,(q+1)/2) exists, with one fixed point and a single cyclic orbit of length q²+q+1.

**Proof.** Write d=q+1, v=d²−d+1. In the cyclic quotient F_(q³)^×/F_q^× of order v, use as difference set D the nonzero relative-trace-zero elements modulo F_q^×. The trace kernel is a 2-dimensional F_q-space, containing q+1 projective points. A nonidentity multiplicative translate of the kernel is distinct: a multiplier outside F_q generates the cubic extension, so a nonzero proper F_q-subspace cannot be invariant under it. The two distinct 2-spaces intersect in a 1-space; consequently each nonzero difference in the cyclic group occurs at exactly one ordered pair (d_i,d_j) from D. This is Singer's (v,d,1) difference set.

Let χ be the quadratic character of F_q, χ(0)=0, and index rows/columns by ∞ and F_q. Set C=[[0,1^T],[-1,(χ(x−y))]], W=diag(−1,U), Ue_x=e_(−x). Since χ(−1)=−1, C^T=−C. The row sum of the finite character block is zero, and its Gram is qI−J: the off-diagonal sum is −1 since z→(x−z)/(y−z) bijects F_q without y with F_q without 1; the diagonal sum is q−1. Hence C²=−qI_d. Also W^T=W, W²=I and WC=−CW (by character oddness and the sign at ∞).

Put H=(I+C)W. Since W is a signed permutation and I+C has ±1 entries, H has ±1 entries, H^T=H, H²=dI, CH+HC=0. Invertibility of C makes H similar to −H, so tr H=0. Let S=diag(H_{ii}), t=−1/v, α²=(1−t²)/(d−1). As v²>d, α²>t². Put B=tH+i sqrt(α²−t²) C.

B is Hermitian, its diagonal equals tS, and every off-diagonal entry has squared modulus α². Anti-commutation kills mixed terms in B²; B²=(dt²+q(α²−t²))I=I. Both B and S are traceless Hermitian involutions. For λ=exp(2πi/v), let D_g=diag(λ^{g d_i}) (g∈Z_v). Take A_* = S and A_g=D_g B D_g†. The sum of all A_g is vtS by character orthogonality, and adding S gives zero. Each tr(S A_g)=dt=−d/v. For distinct g,h, the trace product is dt²+α² Σ_{u≠0} λ^{(g−h)u}=dt²−α²=−d/v, since difference-set differences traverse nonzero u once and v−1=d(d−1). Thus these are the required N=v+1 involutions; the projectors are (I+A_i)/2. Distinctness follows from the off-diagonal trace, and conjugation by D_1 fixes S and cycles the orbit. ∎

Examples (d,N,r)=(4,14,2),(8,58,4),(12,134,6),(20,382,10),(24,554,12),(28,758,14),(32,994,16). The known harmonic v=d²−d+1 point version follows Fickus–Iverson–Jasper–Mixon (2023, Thm 3.9(b)); the claim here adds a point and uses classical Paley/Singer constructions, not priority over those ingredients.

## QBD-004 — Sharp commuting-unitary one-orbit bound

For even d≥4, an ECTFF(d,N,d/2) invariant under a group of commuting unitaries with exactly one orbit of size v>1 and k fixed points has N≤d²−d+2, sharp by QBD-003.

**Proof.** Simultaneously diagonalize the commuting unitaries, let s≥2 distinct joint characters have multiplicities r_j. Orbit differences span v−1 from simplex Gram; each nontrivial character in one orbit contributes at most one complex dimension, at most s(s−1), so v−1≤s(s−1). Fixed involutions are linearly independent (only dependence among all simplex points is total sum), lie in traceless block diagonal space, so k≤Σ r_j²−1. If s<d,

    N≤s(s−1)+Σ r_j²≤s²+(d−s+1)²−2≤d²−2d+3

by convexity at endpoints s=2,d−1. If s=d, fixed involutions are diagonal sign matrices; if N>d+1, inner products −d/(N−1)∈(−1,0) cannot occur between two integer sign vectors, so k≤1, giving the claimed bound. Equality forces s=d,k=1,v=d²−d+1. The effective quotient acting on the orbit is a regular finite abelian group G, and every nonidentity character from distinct ordered joint-character quotients occurs once; nonzero off-diagonal entries ensure they descend to G. Normalize joint labels by the first to get a (v,d,1) difference set in the dual. The total sum gives representative's diagonal −S/v, Fourier inversion of orbit Gram equalizes off-diagonal squared magnitudes α²=(1−1/v²)/(d−1) by row norm. Thus equality has the specified difference-set and involution form. This does not assert a bound for merely projectively commuting matrices. ∎

References: [Paley (1933)](https://doi.org/10.1002/sapm1933121311); Singer, Trans. AMS 43 (1938), 377–385; [Fickus–Iverson–Jasper–Mixon (2023)](https://doi.org/10.1016/j.acha.2023.01.009); Seberry–Yamada, Hadamard Matrices (2020).
