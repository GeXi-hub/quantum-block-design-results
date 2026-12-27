# QBD-001 — Complete four-dimensional rank-two ECTFF spectrum

An equichordal tight fusion frame ECTFF(d,N,r) consists of N Hermitian rank-r projections P_j on C^d with sum P_j=(Nr/d)I and tr(P_jP_k)=r(Nr−d)/(d(N−1)) for j≠k. For r=d/2, putting A_j=2P_j−I is equivalent to traceless Hermitian involutions with sum zero and tr(A_jA_k)=−d/(N−1).

**Theorem.** An ECTFF(4,N,2) exists exactly for 2≤N≤16. The following constructions also specify the cases N=15 and 16 by exact algebraic parameters.

The Gram of the A_j in the real inner product tr(AB)/4 on traceless Hermitian matrices is (NI−J)/(N−1). Its rank N−1 is at most 15; N=1 is impossible. Conversely construct simple bivectors B_j=u_j∧v_j in Λ²R⁶ with Gram Nδ_jk−1. For Pauli X,Y,Z set g=(X⊗I,Y⊗I,Z⊗X,Z⊗Y,Z⊗Z); H(E_i6)=g_i and H(E_ij)=i g_i g_j, j≤5, where E_ij=e_i∧e_j. These form an orthonormal basis; Clifford anticommutation and g1⋯g5=−I imply

    H(B)^2=||B||²I+2Σ_{i<j<k<l}(b_ij b_kl−b_ik b_jl+b_il b_jk)H(E_ij)H(E_kl).

Each product is a signed complementary basis matrix, hence H(B)^2=||B||²I iff B∧B=0 iff B is simple. Take P_j=(I+H(B_j)/√(N−1))/2. The Gram condition makes Σ B_j=0 and gives the required projections.

## Small cyclic constructions

For N≤6 embed √N(e_j−1/N·1) into e1⊥ and wedge with e1. For cyclic constructions use T∈O(6) of order m and B with autocorrelation <B,T^jB>=t²+ρ(mδ_j0−1). If m=N,t=0, scale by 1/√ρ. If m=N−1 and fixed component tF, F simple unit, t=−√(ρ/N), scale orbit by √(N/(mρ)) and add √m F. Direct inner products give Gram Nδ−1. Let R_m(a) be rotation angle 2πa/m and c_k=cos(2πkj/m). T=diag(R_m(a),R_m(b),R_m(c)) and the following data are used.

| N | m | a,b,c | B | ρ |
|---|---|---|---|---|
| 7 | 7 | 0,1,2 | E15+√2 E35 | 1/2 |
| 9 | 9 | 0,1,3 | E13+E15+√2 E35 | 1/2 |
| 13 | 13 | 1,3,4 | √2(E13+E15+E35) | 1/2 |
| 14 | 13 | 1,3,4 | t E12+E13+√(1−t²)E15+t E25+E35 | 1/4 |

Here t=−1/√56,F=E12 in the last row. The first three bivectors are simple as supported on 3 coordinates; the last Plücker relation is t−t=0. Dot products from orthogonal pair blocks yield respectively Σ_{k=1}³ c_k, Σ_{k=1}⁴ c_k, Σ_{k=1}⁶ c_k, t²+1/2 Σ_{k=1}⁶ c_k via 2c_a c_b=c_(a+b)+c_(a−b).

For N=8,10,12 choose m=N,T=diag(1,−1,R_m(1),R_m(2)), s=1/√2, ρ=1/2. B8=s(E12+E13+E23)+E25+E35; B10=sE12+E15+E23−√2 E35; B12=B10+E25. The only potentially nonzero Plücker relation 1235 vanishes by s−s=0 or −s√2+1=0. Autocorrelations are (c4+c1+c3)/2+c2+c1c2; c5/2+c2+c4+2c1c2; c6/2+c2+c5+c4+2c1c2 respectively. Each equals Σ_{k=1}^{m/2−1} c_k+c_(m/2)/2.

For N=11 use m=10,F=E34,ρ=1/2,t=−1/√22. Let z∈(0,1/5) solve 11z(1−z)(3+z)=1 (monotone, endpoints bracket), y=√z,h=y(1+y²)/2; h²+t²/2=y². Set

    B=sE12+hE13−stE14+E15+E23+yE25+tE34+(hy−1)E35/s−tyE45
     =(s e1−e3−ye5)∧(s e2+h e3−st e4+e5)/s.

Thus B is simple. The last pair E35/E45 squared norm is 2(hy−1)²+t²y²=2(1−y²). Autocorrelation t²+c5/2+y² c1+c2+c4+y² c3+2(1−y²)c1c2 yields the criterion, fixed component tF.

## Fifteen and sixteen points

Write basis f0,…,f4,f*; S cycles f0,…,f4, fixes f*. For indices mod5, [A,B]=Σ_i(A_i f_i∧f_(i+1)+B_i f_i∧f_(i+2)); ten orthonormal coordinates; [x,y]_c means both columns constant. Set φ=(1+√5)/2, W=√(3/(1+φ²))(−1,φ), J(x,y)=(y,−x). For N15 set X0=(0,0),U=√(5/6)W; for N16 set X0=W,U=(−W+√8 JW)/3. Write X0=(x,y),U=(u,v), ||U||²=N/2−5, and when N16 ||X0||²=3,X0·U=−1. Set a=(u+√(u²+4))/2,b=(v+√(v²+4))/2; a−1/a=u,b−1/b=v.

    V_i=f_i∧(a f_(i+1)+a⁻¹ f_(i−1)+b f_(i+2)+b⁻¹ f_(i−2)).
    B_i^±=V_i±√(N/2)f_i∧f*.

These ten are simple; pairwise Gram Nδ−1 since ||V_i||²=N/2−1 and distinct V_i share one edge contributing −1. For N16 add Q=[x,y]_c; simple since x²−xy−y²=0 (all five Plücker relations via cyclic shifts). It has norm²15 and dots −1 with ten B_i^±.

Let ζ=e^(2πi/5), L0=−X0−2U, L_m=√2(ζ^(−2m)/b−b, a−ζ^(−m)/a) for m=1,…,4. For |α|=|β|=1, let h=(1,α,β,β̄,ᾱ), and K=[A,B] where (A_i,B_i)=(1/5)Σ_m h_m L_m ζ^(mi). Real coordinates follow by conjugate symmetry. Add five S^i K. Fourier transform of V0 is D_m=(a−ζ^m/a,b−ζ^(2m)/b); D0=U. For m≠0, D_m† L_m=0, ||D_m||²=N/2, ||L_m||²=N because Re(ζ^m+ζ^(2m))=−1/2. Also L0·U=−5,||L0||²=N−5. Parseval yields <S^iK,B_j^±>=−1, <S^iK,S^jK>=Nδ_ij−1, and for N16 <S^iK,Q>=L0·X0=−1. Thus Gram holds independently of phases.

For N16, the span is all Λ²R6. For N15, its orthogonal complement is spanned by simple [v,−u]_c (orthogonal to U,L0 as these are collinear; v²+uv−u²=0). For any orthonormal basis F_l of Λ²R6, Σ F_l∧F_l=0 by invariance under orthogonal change and the standard wedge basis. Removing one simple unit complement preserves zero. The Gram implies frame operator N times projection to the span; hence Σ all B_j∧B_j=0 and Σ_{i=0}⁴ (S^iK)∧(S^iK)=0. Set p_i=A_iA_(i+2)−B_iB_(i+1)−B_(i+3)A_(i+1), the coefficient of K∧K/2 at f_i∧…∧f_(i+3); cyclic sum yields Σp_i=0.

Let L_m=(l_m,r_m),

    F(p,q)=l_p l_q ζ^(2q)−r_p r_q ζ^q−r_p l_q ζ^(3p+q).
    C=F(0,1)+F(1,0), D=F(2,4)+F(4,2), E=F(3,3),
    Δ=Im(l_0 ζ²+r_0 ζ⁴).

Substitution into p_i gives 5 p̂_1=Cα+Dβ ᾱ+E β̄² under DFT. Exact outward rational bounds on 10|C|,10|D|,10|E|,10|Δ| are (79,81),(93,95),(93,95),(34,37) for N15, and (20,22),(69,71),(74,76),(6,7) for N16. They imply strict triangle inequalities and Δ≠0. The attached program uses integer endpoints with denominator M=10²⁰, outward floor/ceil for product/reciprocal, outward integer square root, and rectangular complex intervals for powers of ζ=(√5−1+i√(10+2√5))/4. It computes φ,W,U,a,b,L,F,C,D,E,Δ directly and compares moduli to the above rational endpoints.

Set τ=(|C|²+|D|²−|E|²)/(2|C||D|), ξ=−(C/|C|)(|D|/D)(τ+i√(1−τ²)), η=−(C+Dξ)/E. Strict triangle ⇒ |τ|<1, |ξ|=|η|=1. Choose α⁵=(ηξ²)⁻¹, β=ξα², hence β/α²=ξ and β̄²/α=η, killing p̂_1 and p̂_4 by reality. Choosing a different fifth root only cycles K.

Represent K by skew matrix M with entries M_i,i+1=A_i,M_i,i+2=B_i. Hodge dual w=*(K∧K/2) has w_(i+4)=p_i and Mw=0 (orthogonal normal form K=σ f'0∧f'1+τ' f'2∧f'3). Since frequencies 0,1,4 vanish, w lies in real plane E2 spanned by cos(4πi/5),sin(4πi/5). For z=(ζ^(2i)), z†Mz=Σ_i[A_i(ζ²−ζ⁻²)+B_i(ζ⁴−ζ⁻⁴)]=2iΔ≠0. Thus compression of M to E2 is a nonzero real skew 2×2 matrix and invertible. Mw=0 ⇒ w=0 ⇒ K∧K=0 ⇒ K simple. All fifteen/sixteen bivectors are simple and their required Gram was already proved. ∎

## Evidence and coverage
Run [ECTFF_4_N_2.py](ECTFF_4_N_2.py) with --exact-only; see [replay log](ECTFF4_exact.log). The optional numerical diagnostic constructs each case but does not replace this proof. Earlier small cases and harmonic constructions are not asserted as discoveries. N=11,12,14,15,16 are construction candidates under bounded literature comparison; N=14 also follows from QBD-003, not an extra discovery. Global priority is not established.
