# QBD-002 — Maximal half-rank ECTFFs for 1≤m≤36

**Statement.** ECTFF(2m,4m²,m) exists for every integer 1≤m≤36. This is a finite certified range, not an infinite existence theorem. For m=1 the Pauli tetrahedron is classical; m=2 is QBD-001. For m=3,…,36 the following exact certificate method applies.

## Weyl orbit and phase parametrization

Write d=2m≥6, N=d², W_(a,b)=X^aZ^b with primitive dth root ω, Xe_j=e_(j+1),Ze_j=ω^j e_j. H1=Z^m,H2=X^m,H3=i^m X^mZ^m. Let J0 consist of the lexicographically smaller representatives of nonzero pairs z,−z excluding elements of order two, p=N/2−2. Define

    A(θ)=Σ_{j=1}³ s_jH_j/√(N−1)+Σ_{z∈J0}(e^(iθ_z)c_zW_z+e^(−iθ_z)c̄_zW_z†),
    s_j∈{−1,1}, |c_z|=1/√(N−1).

Orthogonality of the Weyl basis gives constant nonzero Fourier coefficient magnitudes, hence trace Gram of WH conjugates is d on diagonal and −d/(N−1) off-diagonal (conjugation characters of Z_d²). Their sum is zero. If A²=I, the traceless Hermitian A yields P_g=(I+W_gAW_g†)/2, an ECTFF(d,d²,d/2). The criterion is iff for the standard Weyl orbit since Fourier inversion forces equal magnitudes and Hermitian symmetry yields the displayed parametrization. The public prior art on Weyl-covariant criteria is credited, not claimed original.

## Rigorous a posteriori certificate

Set α=√(2d/(d²−1)), F=A²−I, f=||F||_F,J=DF. Suppose 0<σ≤α, f(0)<σ²/(24α), s_min(J(0))≥σ. For unit directions ||DA||_F,||D²A||_F≤α by Weyl orthogonality and Σ u_z²v_z²≤1. In a ball of radius σ/(10α), ||A||op≤√(1+f(0))+σ/10<1.1, hence ||D²F||≤2α(α+1.1)<3.5α and s_min(J)>0.65σ.

On f≤f(0), B=sgn(A) satisfies ||B−A||_F≤f and |tr B|≤√d f<√d α/24<1, hence tr B=0. Let L_B={Y Hermitian: [B,Y]=0,trY=tr(BY)=0}, dim p, and Π be its orthogonal projection. F commutes with B and is traceless (||A||_F²=d). For each eigenvalue t with sign b, t³−3t+2b=(t−b)²(t+2b), and |t+2b|/(|t|+1)²≤2. Since tr A=tr B=0, |tr(AF)|≤2f². Thus ||(1−Π)F||_F=|tr(BF)|/√d≤3f²/√d≤2f².

For Jv={A,DA[v]}, replacing A with B changes Frobenius norm by ≤2αf||v||; the new anticommutator commutes with B and is orthogonal to B (tr DA=0); its traceless projection does not increase discrepancy (Jv is traceless). Therefore ||(1−Π)J||≤2αf<0.05σ. ΠJ is square onto L_B with s_min>0.60σ. Since f<0.025,

    ||J*F||≥0.60σ(f−2f²)−4αf³≥0.5σ f.

If f>0 follow unit-speed negative gradient −∇f/||∇f||, dropping f by ≥0.5σ per unit length. Length ≤2f(0)/σ<σ/(12α), so the path never reaches the ball boundary. The limit exists; if f there is positive, continue, a contradiction. Thus an exact zero exists in the ball. J remains injective there and the inverse function theorem on independent components gives local isolation in this fixed phase parametrization.

## Fixed rational input certificate

The 34 fixed JSON inputs d=6,8,…,72 are included with executable integer tests. T0=10²⁴, S0=10¹⁶. Each input coefficient ĉ_z=(x+iy)/T0 satisfies |(N−1)|ĉ|²−1|<10⁻²⁰ by integer tests; normalize along the same direction to obtain c_z. The program proposes rational ζ and checks |ζ^d−1|<10⁻²¹ and |ζ^j−1|>1/100 (1≤j<d) via integer powers; ω=ζ exp(−log(ζ^d)/d) is primitive and |ω^j−ζ^j|<3·10⁻²¹ for 0≤j≤d by the log series near 1. Rounded ζ^j and coefficients give each nonzero matrix coefficient of Û_z=c_zW_z within 10⁻²⁰; special terms use downward-rounded modulus. Triangle inequalities imply ||Â−A||F<2·10⁻¹⁵, and direct-sum derivative errors for V_z=i(U_z−U_z†) likewise <2·10⁻¹⁵. Integer residual ||Â²−I||F<10⁻¹² yields f(0)<2·10⁻¹².

Form row L_z from diagonal and strictly-upper real/imaginary coordinates of {V̂_z,Â}, rounded at S0. Coordinate extraction is a contraction. The error of L/S0 versus compressed J transpose is <10⁻¹¹ using ||Â||op<1.001, Σ||V_z||²=2dp/(N−1), and rounding error √(pN)/(2S0). The program generates integer lower-triangular C by floating Cholesky as a proposed candidate only; C++ exactly checks

    |(LL^T−CC^T−δI)_ij| < δ/(2p),  δ=(S0/10⁵)².

Hence LL^T ≥ δI/2 by the row-sum norm and s_min(J)≥10⁻⁵/√2−10⁻¹¹. Integer entries are capped at 4·10¹⁶ and the cumulative bound (8192+4096)(4·10¹⁶)²+δ<2¹²⁷ guarantees integer arithmetic does not overflow. Taking σ=7·10⁻⁶ satisfies the hypotheses: 2·10⁻¹²<σ²/(24α), α<0.59, σ≤α. Therefore the fixed certificates prove 34 existence cases for even d6…72, plus d2 Pauli tetrahedron and d4 from QBD-001. Floating arithmetic proposes candidates, but the final residual, primitivity, normalization and Gram inequalities are exact integer tests, connected to existence by the analytic certificate argument above.

See [certificate archive](WH_certificate_data.zip) for fixed inputs, executable programs, SHA-256 and logs. All 34 fixed input certificates were independently rerun on 27 December 2026; every check passed, and the combined replay log is byte-identical to the two original reference logs. Certificate replay is reproducible from these inputs. This module retains the fixed research scope; finite points are not separate proof methods or worldwide novelty claims.

Prior background: CKM, Geom. Topol. 20 (2016), effective implicit functions; [AFF/AFK arXiv:2501.03970](https://arxiv.org/abs/2501.03970), Weyl-covariant criterion. The certificate construction and fixed range are distinguished from the established general tools.
