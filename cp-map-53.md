# QBD-014 — Exact parameter spectrum in a completely positive map model

This record treats a separate, explicitly defined CP-map model of quantum block designs; it is **not** a further parameter of an ECTFF or a claim of equivalence between definitions. Let $T:M_v(\mathbb C)\to M_b(\mathbb C)$ be completely positive (CP), where $T^*$ is the Hilbert–Schmidt adjoint for unnormalized matrix traces. A feasible real c is required to satisfy
$$T(I_v)=I_b,\quad T^*(I_b)=(b/v)I_v,\quad
T^*T(X)=cX+\frac{b/v-c}{v}\operatorname{tr}(X)I_v.$$
For b=5 and v=3 the spectrum of feasible c is exactly $[0,1]$. In particular its maximum $C(5,3)=1$. No statements about other pairs or unresolved five-dimensional cases are included here.

## Proof of the upper bound

Set $t=5/3$, $h=(t-c)/3$. Positivity of $T^*T$ as a Hilbert–Schmidt operator implies $c\ge0$ on traceless matrices. Since $T^*T$ is also completely positive, its Choi matrix $c|I\rangle\langle I|+hI_9$ implies $h\ge0$. Suppose for contradiction that $c>1$, hence $0\le h<2/9$.

### 1. The high spectral subbundle

For any unit $p\in\mathbb C^3$, let $P_p=pp^*$ and $Y_p=T(P_p)$. Then
$$0\le Y_p\le I_5,\qquad\operatorname{tr}Y_p=t,\qquad
\operatorname{tr}Y_p^2=c+h>11/9.$$
Write the eigenvalues in decreasing order $\lambda_1,\ldots,\lambda_5$. If $\lambda_2\le1/3$ or $\lambda_3\ge1/3$, the eigenvalues are majorized by $(1,1/3,1/3,0,0)$: the first partial sum is at most one, the second at most $4/3$, and any further sum at most t. The convex square function would give $\operatorname{tr}Y_p^2\le11/9$, impossible. Thus
$$\lambda_2>1/3>\lambda_3,\qquad
\lambda_1\ge\frac{\operatorname{tr}Y_p^2}{\operatorname{tr}Y_p}>11/15>2/3.$$
The spectral projectors onto eigenvalues greater than $1/3$ depend continuously on $[p]\in\mathbb CP^2$ because of the strict gap, defining a complex rank-two bundle E.

### 2. A tautological line in E

Choose a Hilbert–Schmidt orthogonal Kraus decomposition $T(X)=\sum_i A_i X A_i^*$, obtainable by spectral decomposition of the positive Choi matrix. Set $a_i=\operatorname{tr}(A_i^*A_i)/3$, decreasingly ordered, and $F_{ij}=A_i^*A_j-\delta_{ij}a_i I_3$. The matrices $F_{ij}$ are traceless by orthogonality. Since $\sum_i A_i^*A_i=tI_3$, we have $\sum_i a_i=t$. The Kraus operators of $T^*T$ are $A_i^*A_j$. Comparing the blocks of its Choi matrix on the identity line (unit vector $|I\rangle/\sqrt3$) and its traceless orthogonal complement gives
$$p_0=\sum_i a_i^2=c+h/3,\qquad
\sum_{i,j}|F_{ij}\rangle\langle F_{ij}|=h\Pi_0,\qquad
\sum_i a_i F_{ii}=0.$$
Here $\Pi_0$ is the orthogonal projection onto traceless matrices; matrix vectorization uses the Hilbert–Schmidt pairing. In particular $a=a_1\ge p_0/t>29/45$ and $a^2/p_0\ge p_0/t^2>29/75$. Let V send the pair-index coordinate vector $e_{ij}$ to $F_{ij}$. Then $VV^*=h\Pi_0$ and the vector w supported on diagonal slots with entries $a_i$ is in $\ker V$. Projecting $e_{11}$ perpendicular to w, using $\|V\|=\sqrt h$, gives
$$\|F_{11}\|_2^2\le h(1-a^2/p_0).$$
A traceless Hermitian 3×3 matrix has least eigenvalue at least $-\sqrt{2/3}$ times its Frobenius norm, by applying Cauchy–Schwarz to the other two eigenvalues. Therefore
$$\lambda_{\min}(A_1^*A_1)\ge a-\sqrt{(2h/3)(1-a^2/p_0)}
>29/45-\sqrt{(4/27)(1-29/75)}>1/3.$$
The last strict bound is equivalent to $(14/45)^2>(4/27)(46/75)$, a rational inequality. Because $Y_p\ge A_1 P_p A_1^*$, the orthogonal projection of $A_1p$ onto $E_p$ cannot vanish: if it vanished, the Rayleigh quotient of $Y_p$ on the normalized vector $A_1p$ would be strictly below $1/3$ but at least $\|A_1p\|^2>1/3$.

Consequently the tautological line bundle L on $\mathbb CP^2$ embeds by projecting $A_1p$ into E. Taking its orthogonal complement and using classification of complex line bundles on $\mathbb CP^2$ gives $E\simeq L\oplus L^k$ for some integer k (negative powers mean duals).

### 3. A line kernel on the ordered flag manifold

Let $\mathcal F=SU(3)/\mathbb T^2$ be the ordered orthogonal flag manifold parametrizing three mutually orthogonal lines $(p,q,r)$ spanning $\mathbb C^3$. Write x,y,z for the first Chern classes of their tautological lines, respectively, so $x+y+z=0$. Pull back E along each projection and denote the bundles by $E_p,E_q,E_r$. Unitality gives $Y_p+Y_q+Y_r=I_5$, and $E_p+E_q+E_r=\mathbb C^5$ at every flag: otherwise a unit vector orthogonal to all three would have Rayleigh quotient strictly below $1/3$ for each, contradicting unitality. Thus summation gives a surjective bundle map and exact sequence
$$0\longrightarrow K\longrightarrow E_p\oplus E_q\oplus E_r\longrightarrow\underline{\mathbb C}^5\longrightarrow 0$$
with K a line bundle. The first Chern class of K is $(1+k)(x+y+z)=0$, hence K is trivial.

Let S be the closed subset of $\mathcal F$ where $E_p\cap E_q\ne0$. It is exactly the zero set of the projection of K into $E_r$ (a nonzero vector in the intersection yields a kernel vector with its third coordinate zero, and the kernel is one-dimensional). Off S the projection of a nowhere-zero section of K gives a nowhere-zero section of $E_r$, so
$$kz^2=c_2(E_r)=0\quad\text{on }\mathcal F\setminus S.$$

### 4. On S, the highest spectral lines are simple

For a flag in S set $A=\lambda_2(Y_p)$, $B=\lambda_2(Y_q)$. Orthogonality of p and q gives $\operatorname{tr}(Y_pY_q)=h$ by the design identity. Since $Y_p\ge A\Pi_{E_p}$ and $Y_q\ge B\Pi_{E_q}$, their nonzero intersection yields $AB\le h<2/9$. Thus $1/3<A,B<2/3$ and the highest eigenvalues $a=\lambda_1(Y_p)$ and $b=\lambda_1(Y_q)$ are simple, both exceeding $2/3$. Let $U_p,U_q$ be the associated highest spectral lines. Neither $U_p\subset E_q$ nor $U_q\subset E_p$: for instance the first containment would imply $h\ge aB>2/9$. The nonzero projections of K into $E_p$ and $E_q$ are the intersection line, disjoint from the respective highest lines. On S, and by continuity on some open neighbourhood of S, the projections of the trivial line K are line subbundles complementary to the highest lines. Accordingly
$$c_1(U_p)=(1+k)x,\qquad c_1(U_q)=(1+k)y$$
on that neighbourhood.

### 5. Orthogonal right singular lines are impossible

Define $M_p=[A_1p,\ldots,A_Lp]$, a 5×L matrix for any unit representative p of its line, and $H_p=M_p^*M_p$ (independent of the phase choice). The nonzero eigenvalues of $H_p$ equal those of $Y_p=M_pM_p^*$. The Hilbert–Schmidt identity on $pq^*$ gives
$$\operatorname{tr}(H_pH_q)=\|M_pM_q^*\|_2^2=\|T(pq^*)\|_2^2=c>1.$$
Write $V_p,V_q$ for the highest eigenlines of $H_p,H_q$ on S. Suppose they were orthogonal at some flag in S. In ordered orthonormal eigenbases of $H_p,H_q$ the matrix of squared absolute overlaps of basis vectors is doubly stochastic and has zero first entry $(1,1)$. By the Birkhoff–von Neumann theorem it is a convex combination of permutation matrices, all with first entry zero (any term with positive weight and a one there would violate zero). Among such permutations the scalar product of the two decreasing lists of eigenvalues is at most that achieved by pairing the top two in swapped order and all remaining entries in decreasing order. To see this, first swap the assignment of the first row with the row receiving column two, which cannot decrease the sum; next swap row two with the row receiving column one, also nondecreasing, and then sort the remaining assignments by the rearrangement inequality. If the Kraus rank is less than five the lists can be padded with zero eigenvalues; alternatively append zero Kraus operators. Thus
$$\operatorname{tr}(H_pH_q)\le aB+bA+(t-a-A)(t-b-B).$$
The final product bounds the sum of paired nonnegative remaining eigenvalues by the product of their sums. This bound is bilinear in a,b, and therefore attains its maximum on the rectangle $[2/3,1]^2$ at one of the four vertices. These four evaluations are
$$
\begin{array}{c|c}
(a,b)&aB+bA+(t-a-A)(t-b-B)\\
(1,1)&4/9+(A+B)/3+AB\\
(1,2/3)&2/3+(B-A)/3+AB\\
(2/3,1)&2/3+(A-B)/3+AB\\
(2/3,2/3)&1-(A+B)/3+AB
\end{array}
$$
and all are strictly less than one. For the first, $A+B<1$: with $1/3<A<2/3$, $B<2/(9A)$ and the convex function $A+2/(9A)$ has maximum one at the endpoints. For the middle two, $|A-B|<1/3$ and $AB<2/9$. For the last, $A+B>2/3$ and $AB<2/9$. This contradicts $c>1$. Hence $V_p,V_q$ are nonorthogonal at all flags in S. Their eigenvalues are simple there, so on an open neighbourhood of S their nonorthogonality persists and projection identifies the line bundles $V_p\simeq V_q$.

The map $M_p$ depends complex-linearly on p and identifies $L_p\otimes V_p\simeq U_p$; its restriction is nonzero since the eigenvalue is positive. Thus $c_1(V_p)=kx$ and $c_1(V_q)=ky$ on the neighbourhood. Their line-bundle isomorphism implies $k(x-y)=0$ on an open neighbourhood $\mathcal U$ of S, chosen small enough that the earlier line identifications also apply.

### 6. Relative cup products force k=0

The classes $kz^2$ and $k(x-y)$ vanish on $\mathcal F\setminus S$ and $\mathcal U$, respectively. These two open sets cover $\mathcal F$. The long exact sequence of relative cohomology lifts the classes to the corresponding relative groups; the relative cup product lies in the group relative to the entire union and is zero. Hence
$$k^2(x-y)z^2=0\quad\text{in }H^6(\mathcal F;\mathbb Z).$$
Projection of a flag to r has base $\mathbb CP^2$ and fiber $\mathbb CP^1$, on which x and y are the first Chern classes of the two orthogonal complementary lines. Their difference integrates to ±2 on the fiber while $z^2$ integrates to 1 on the base. Fiber integration gives $|\int_{\mathcal F}(x-y)z^2|=2$. Therefore $k=0$. No smoothness assumption on S is used.

### 7. Cyclic flag quotient gives a torsion obstruction

We now have $E\simeq L\oplus\underline{\mathbb C}$. Cyclic permutation of the ordered three mutually orthogonal lines is a free action of $C_3$ on $\mathcal F$. Its quotient is $\mathcal B=SU(3)/(\mathbb T^2\rtimes C_3)$. The line-kernel exact sequence descends under this equivariant action (the summation map is permutation-invariant),
$$0\to K'\to\mathcal E\to\underline{\mathbb C}^5\to0,$$
so $c_2(\mathcal E)=0$. But choose once an isomorphism $E\simeq L\oplus\underline{\mathbb C}$ on the projective plane and pull back the same isomorphism on each flag coordinate. These three isomorphisms are equivariant under cyclic permutation; the sum of the tautological components descends to the trivial three-dimensional bundle (identified by summation with $\mathbb C^3$), while the other three components descend as the regular permutation representation of $C_3$. If $\xi$ is the associated line bundle for a primitive character and $u=c_1(\xi)$, then
$$\mathcal E\simeq\underline{\mathbb C}^3\oplus\underline{\mathbb C}\oplus\xi\oplus\xi^*,\qquad
c_2(\mathcal E)=-u^2.$$

To prove $u^2\ne0$, let $H=\mathbb T^2\rtimes C_3$ embedded in SU(3) by diagonal torus and the cyclic permutation matrix of determinant one. The projection $H\to C_3$ splits, so its induced pullback $H^4(BC_3;\mathbb Z)\to H^4(BH;\mathbb Z)$ is injective. The cohomology ring $H^*(BC_3;\mathbb Z)=\mathbb Z[u_0]/(3u_0)$ with $|u_0|=2$ implies that the square of the pullback character class is a nonzero element of order 3. Use the homogeneous-space fibration
$$\mathcal B\longrightarrow BH\longrightarrow BSU(3).$$
The degree-four restriction edge map in its integral Serre cohomology spectral sequence has kernel the image of $H^4(BSU(3);\mathbb Z)$, because the base is 3-connected: all intermediate filtration terms in degrees 1,2,3 vanish, even with the fiber coefficient groups. The image is generated by the pullback of the standard rank-three bundle's second Chern class. This class has infinite order, as its restriction to $B\mathbb T^2$ is $-X^2-XY-Y^2\ne0$ in the integral polynomial cohomology ring of the two-torus. Thus the restriction kernel has no nonzero torsion. The nonzero order-three character square survives on $\mathcal B$, where the character bundle is exactly $\xi$. Therefore $u^2\ne0$. This contradicts $c_2(\mathcal E)=0$, excluding all $c>1$.

## All lower parameters exist

The CP map $T_0(X)=X\oplus(\operatorname{tr}X/3) I_2$ is unital, has $T_0^*(I_5)=tI_3$, and $T_0^*T_0(X)=X+(2/9)\operatorname{tr}(X)I_3$. To attain any $0\le c\le1$, set
$$T_c(X)=\sqrt c\,T_0(X)+(1-\sqrt c)(\operatorname{tr}X/3)I_5.$$
This is a convex combination of CP maps with the same unit and trace conditions; on traceless X it equals $\sqrt c T_0(X)$ and has squared Hilbert–Schmidt norm multiplier c. It maps the scalar line to the scalar line, and trace balance maps traceless inputs to traceless outputs. Hence its adjoint composition is c times identity on the traceless input space and t times identity on the scalar space, exactly the required formula. This proves the full feasible interval.

## Scope and sources

The proof is the independently reviewed version of the $(5,3)$ result in the separate CP-map research notes (R1). Its singular-value comparison uses the justified doubly stochastic estimate in Section 5 above. Choi/Kraus representation and the Birkhoff–von Neumann theorem are classical; see M.-D. Choi, *Completely positive linear maps on complex matrices*, Linear Algebra Appl. **10** (1975), 285–290, and R. Bhatia, *Matrix Analysis*, Springer (1997). Chern classes, line-bundle classification and relative cup products are standard tools in A. Hatcher, [*Vector Bundles and K-Theory*](https://pi.math.cornell.edu/~hatcher/VBKT/VBKT-tc.html) and [*Algebraic Topology*](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html); the standard integral Serre spectral sequence gives the degree-four restriction argument. This is a separate CP-map spectrum, not a count of projection arrangements. A bounded search on balanced completely positive maps and the specified parameter conditions did not retrieve a direct earlier theorem for this exact model and pair; no global priority claim is made. The other CP-map manuscript claims, including remaining small five-dimensional improving cases, are not asserted by this proof.
