# Structural invariants and restricted construction obstructions

From the R3 local-symmetry manuscript (Proposition 2.8, Theorems 7.2 and 4.2, respectively). These are analytic results; the impossibility of one specific symmetry or block model does not change unrestricted ECTFF existence.

## QBD-011 — Real triple traces and infinitesimal unitary separation

For two maximal ECTFF(d,d²,r) frames with the same parameters and labels, the equality of all $\operatorname{Re}\operatorname{tr}(P_iP_jP_k)$ is equivalent to simultaneous unitary or antiunitary equivalence. At every frame, the differential of these invariants is injective on the linearized labelled quotient by simultaneous unitary conjugation.

**Proof.** Each projection family is a real basis for Hermitian matrices, and both have the same positive definite trace Gram matrix and tight sum. The unique real-linear map O on Hermitian matrices sending one basis to the other is an isometry of the trace pairing and unital. The Jordan product $X\circ Y=(XY+YX)/2$ satisfies
$$\operatorname{tr}((P_i\circ P_j)P_k)=\operatorname{Re}\operatorname{tr}(P_iP_jP_k).$$
Nondegeneracy and basis expansion show that equality of all these invariants is equivalent to O preserving the Jordan product. Its inverse also preserves the product; both preserve Hermitian idempotents, traces and transition probabilities. In particular the induced bijection on rank-one projections preserves all transition probabilities, so Wigner's theorem supplies a unitary or antiunitary on the underlying complex space. Since rank-one projections span the Hermitian space, its conjugation equals O everywhere, proving the claim. The converse follows by cyclicity and conjugation of trace.

For a first-order deformation, the Gram conditions give $\dot P_i=LP_i$ for a unique real-linear skew-adjoint map L on the Hermitian space; the tight-sum derivative gives $LI=0$. If the real triple traces have zero first-order change, polarization over the basis gives for all Hermitian $X,Y,Z$
$$0=\operatorname{tr}((LX\circ Y+X\circ LY)Z)+\operatorname{tr}((X\circ Y)LZ).$$
Skew-adjointness and nondegeneracy make L a Jordan derivation. Thus its exponential is a continuous one-parameter group of real-linear, unital trace isometries and Jordan automorphisms. The established classification identifies every element with unitary or antiunitary conjugation; for d≥2 those two sets of maps are disjoint compact subsets, because an antiunitary cannot induce the identity on all Hermitian matrices (it would fix two noncommuting matrices but negate their Hermitian i times commutator). Starting at identity, the group lies in the unitary component. L belongs to its Lie algebra and hence is a simultaneous unitary conjugation tangent direction. Modding out by that direction proves differential injectivity; it does not assert that the quotient itself is smooth.

Wigner's theorem in the form used here is V. Bargmann, *Note on Wigner’s theorem on symmetry operations*, J. Math. Phys. **5** (1964), 862–868. Prior rank-one complex triple-product unitary invariance is treated by Appleby, Flammia and Fuchs (2011), cited in [the field module](realization-fields.md). Do not treat that rank-one result or the Jordan/Wigner machinery as new.

## QBD-012 — Tensor-block obstruction for maximal half-rank ECTFFs

Let d=ab be even, a,b>1, $N=d^2$, and fix *any* tensor decomposition $\mathbb C^d=\mathbb C^a\otimes\mathbb C^b$. Write $A_g=2P_g-I$ for the centered involutions of a maximal half-rank frame. Then, for the ordinary, unnormalized partial trace over the second factor,
$$\sum_g\operatorname{tr}((\operatorname{tr}_b A_g)^2)
 =\frac{bdN(a^2-1)}{N-1}\notin\mathbb Z.$$
Consequently it is impossible for **all** g to have representations
$$A_g=\sum_{j=1}^a |e_{gj}\rangle\langle e_{gj}|\otimes B_{gj},$$
where each $\{e_{gj}\}_j$ is an orthonormal basis of the first factor (each g may choose a different basis), and each $B_{gj}$ is a Hermitian involution. If a transitive symmetry group acts by local unitaries for the fixed decomposition, then not even a single $A_g$ has this form.

**Proof.** The $A_g$ form a regular simplex in V, so $\sum_g|A_g\rangle\langle A_g|=dN/(N-1) I_V$. Orthogonal projection onto $V_a\otimes I_b$ maps X to $(\operatorname{tr}_bX)\otimes I_b/b$ and has rank $a^2-1$. The squared norm of the projection is $\operatorname{tr}((\operatorname{tr}_bX)^2)/b$. Taking the operator trace on this projected subspace proves the formula. As b divides d, $N-1=d^2-1$ is coprime to bdN, and $0<a^2-1<N-1$; the result is nonintegral. Under the specified block representation the eigenvalues of the partial trace are the integer traces of the involutions $B_{gj}$, so each summand is integral, a contradiction. Under transitive local-unitary symmetry the summands are equal; each equals $bd(a^2-1)/(N-1)$, again nonintegral, prohibiting any single block representation.

For coprime a,b the Chinese remainder permutation of the standard Weyl coordinate basis splits translations and characters into the two local factors. Accordingly the local-transitivity consequence applies to a standard cyclic Weyl–Heisenberg orbit under this specific partition. This obstructs that restricted tensor-block ansatz only.

## QBD-013 — Four-dimensional regular abelian covariance exclusion

No ECTFF(4,16,2) admits a projective unitary abelian subgroup regular on the labels. In particular it cannot be standard cyclic Weyl–Heisenberg covariant. More generally, a maximal half-rank ECTFF in dimension $d=2^r$, r≥2, admits no regular elementary abelian projective unitary group. The dimension-four ordinary existence result [QBD-001](four-dimensional-spectrum.md) remains valid.

**Proof.** For a regular abelian group of order N, choose unitary lifts $W_v$. Since the projections form a matrix basis, the trace of conjugation gives $|\operatorname{tr}W_v|^2=0$ for each $v\ne0$, so the lifts are an orthogonal matrix basis. Their commutator phases form a nondegenerate alternating bicharacter: its radical would consist of lifts commuting with all matrices and hence scalar. Fourier-transforming the autocorrelation of a fiducial traceless involution A under this action gives modulus $1/\sqrt{N-1}$ for all its coefficients in the normalized Weyl operator basis $W_v$ ($\operatorname{tr}(W_v^*W_v)=d$). Indeed the diagram of inner products $\operatorname{tr}(A W_v A W_v^*)$ equals d at zero and $-d/(N-1)$ elsewhere, and conjugation on each basis vector multiplies by its commutator character.

For an elementary abelian 2-group all lifts can be normalized to Hermitian involutions. The coefficients of $\sqrt{N-1}A$ at nonzero labels are then ±1. In the square at any nonzero label a, the contributions from anticommuting pairs cancel; the commuting pairs are $\{x,x+a\}$ with x in the perpendicular hyperplane to a, excluding 0 and a. There are $N/4-1$ such pairs and each contributes ±2 (the commuting product of normalized involutions is again a Hermitian involution proportional to $W_a$). If $d=2^r$, r≥2, this number of pairs is odd, so that coefficient cannot vanish, contradicting $A^2=I$.

For d=4 any regular abelian group with a nondegenerate alternating pairing has exponent 2 or 4. In fact if a has maximal order n, nondegeneracy gives b whose pairing with a is a primitive n-th root, whence they generate a subgroup $\mathbb Z_n^2$ by pairing a putative relation with each generator; n≤4 (and n is a power of two). When n=2 the previous argument applies. When n=4 they give the whole group; choose fourth-power-normalized unitary lifts. A cyclic shift of one generator's eigenspaces by the other puts these lifts into the usual shift and modulation representation after a possible inverse convention. Write $Xe_j=e_{j+1}$, $Ze_j=i^je_j$, with indices modulo 4.

Let $B=\sqrt{15}A$. Then $B^2=15I$ and every nonidentity coefficient in the Weyl basis has modulus one. Use the ordered simultaneous eigenbasis of $X^2,Z^2$ consisting of $(e_0+e_2,e_1+e_3,e_0-e_2,e_1-e_3)/\sqrt2$. The diagonal terms come from the three Hermitian involutions $X^2,Z^2,X^2Z^2$ with signs ±1. A Weyl conjugation and, if needed, replacing A by -A reduce the diagonal to $(3,-1,-1,-1)$ (conjugation changes the first two signs independently, while replacing A by -A changes the product of the three signs). The remaining twelve basis matrices split into three groups, each supporting a distinct perfect matching of two undirected edges. Each group contains four orthogonal basis operators of squared norm 4, so the squared magnitudes on the two edges of each matching sum to 8. Let $a_j=|B_{0j}|^2$ for j=1,2,3. The first-row squared norm gives $\sum_j a_j=6$. For any bottom row j the squared norm is
$$1+a_j+16-(6-a_j)=15,$$
thus $a_j=2$ and the three bottom-to-bottom edges have squared magnitude 6.

Normalize the first-row edge phases by diagonal conjugation, writing $B=D^*B_0D$ with $D=\operatorname{diag}(1,e^{ip_1},e^{ip_2},e^{ip_3})$ and $(B_0)_{0j}=\sqrt2$. The vanishing off-diagonal entries of the first row of $B_0^2$ force the other two bottom-block entries in each bottom row to sum to -2. They have magnitude $\sqrt6$ and are conjugate. Hermiticity then forces $(B_0)_{12}=(B_0)_{23}=(B_0)_{31}=t=-1+\epsilon i\sqrt5$ with one global $\epsilon\in\{\pm1\}$.

Three Weyl operators $W=X,Z,e^{-i\pi/4}XZ$ in the simultaneous eigenbasis act on matchings $(01,23),(02,13),(03,12)$, respectively. Their forward coefficients on these two edges are
| operator | first edge | second edge |
|---|---|---|
| X | 1 | -1 |
| Z | 1 | i |
| $e^{-i\pi/4}XZ$ | $e^{i\pi/4}$ | $e^{-i\pi/4}$ |

The reverse entry on the first edge is the conjugate of the forward, and on the second edge it is minus that conjugate. These six entries follow by applying X, Z to the displayed eigenvectors. For edges $(0j,rs)$ put $a=B_{0j}\overline{W_{0j}}$ and $b=B_{rs}\overline{W_{rs}}$ (now a,b denote complex numbers just in this paragraph). The coefficient condition is $|\operatorname{tr}(W^*B)|^2=16$, which becomes $4((\operatorname{Re}a)^2+(\operatorname{Im}b)^2)=16$. Since $|a|^2=2$, $|b|^2=6$, it is equivalent to $\operatorname{Re}(a^2-b^2)=0$. Using $t^2=-4-2\epsilon i\sqrt5$ and letting $(x,y,z)=(2p_1,2p_2,2p_3-\pi/2)$ gives the equations
$$\cos x=F(y-z),\quad\cos y=F(z-x),\quad\cos z=F(x-y),\qquad F(u)=\epsilon\sqrt5\cos u-2\sin u.$$
For negative epsilon replace all three angles by pi minus the angle, obtaining the case epsilon positive.

Write the three cyclic differences as $v_j+k_j\pi$ with $0\le v_j<\pi$ and integers $k_j$. The requirement $|F(v_j)|\le1$ forces $0<v_j<2\pi/5$: after $2\pi/5$ the function decreases to its minimum then increases to $-\sqrt5$, and $F(2\pi/5)<-1$ by the exact sine and cosine values. Their sum is a multiple of π (the original differences sum to zero); it is positive and less than $6\pi/5$, so it equals π. Consequently $\pi/5<v_j<2\pi/5$.

Set $s_j=(-1)^{k_j}$, so $s_1s_2s_3=-1$. Multiplying the equations by these signs and adding yields
$$\sum_j F(v_j)=s_3[\cos z-\cos(z+v_1)+\cos(z+\pi-v_2)].$$
This follows from $y=z+v_1+k_1\pi$ and $x=z-v_2-k_2\pi$. For $v_1=v_2=\pi/3$ the bracket is identically zero; its absolute value for the allowed $v_1,v_2$ is bounded by $4\pi/15<1$ by Lipschitz continuity of cosine. On the other hand Taylor's formula at $\pi/3$, using $\sum(v_j-\pi/3)=0$, $|F''|\le3$, $|v_j-\pi/3|<2\pi/15$, gives
$$\sum_jF(v_j)\le 3(\sqrt5/2-\sqrt3)+(9/2)(2\pi/15)^2<-1,$$
a contradiction. The final inequality follows already from $\sqrt5<2237/1000$, $\sqrt3>1732/1000$ and $\pi<22/7$. This excludes the remaining exponent-four case, completing the proof.

**Scope.** Existing Weyl-covariant frame Fourier character methods (Appleby–Bengtsson–Flammia–Goyeneche, J. Phys. A **52** (2019), 295301; Appleby–Flammia–Kopp, [arXiv:2501.03970](https://arxiv.org/abs/2501.03970)) are attributed. The above parity and phase contradiction concern the stated regular covariance restrictions; no unrestricted nonexistence claim is made.
