# Quantum Block Design Results

**ECTFF existence, constructions and structured obstructions** · curated by Xi Ge · [ORCID](https://orcid.org/0009-0009-3316-5622) · [Research portal](https://gexi-hub.github.io/)

This independent research register records equichordal tight fusion frames (ECTFFs) as quantum projective block designs, with precise scopes, reproducible certificates and full mathematical proof modules. In this initial release, ECTFF(d,N,r) denotes N rank-r Hermitian projections in dimension d, with tight sum and constant pairwise trace overlap. This is not an exhaustive survey or a claim that alternative quantum block design definitions are equivalent. A separate, explicitly defined completely positive map model is recorded below and never mixed into ECTFF counts.

## 30 December — related verified supplementary results

[Completely positive combinatorial superoperators](https://github.com/GeXi-hub/quantum-combinatorial-results/blob/main/CP_COMBINATORIAL_SUPEROPERATORS.md): explicit cyclic witnesses and scoped integer/rectangular restrictions and Weyl exclusions. This is a separate model, not an ECTFF existence parameter. No unrestricted dimension-ten exclusion is claimed. The [fixed dated supplementary archive](https://doi.org/10.5281/zenodo.25791844) includes proof notes, exact programs and checksums. See the [central result register](https://github.com/GeXi-hub/quantum-combinatorial-results/blob/main/HISTORICAL_RESULTS_2026-12-30.md). Prior release counts and DOIs remain unchanged.

## Representative results

| Record | Result | Evidence |
|---|---|---|
| QBD-001 | ECTFF(4,N,2) exists iff 2 ≤ N ≤ 16 | [Complete construction proof](four-dimensional-spectrum.md), [exact interval verifier](ECTFF_4_N_2.py) |
| QBD-002 | ECTFF(2m,4m²,m) for every integer 1 ≤ m ≤ 36 | [A posteriori certificate proof](maximal-half-rank.md), [fixed integer data and programs](WH_certificate_data.zip) |
| QBD-003 | ECTFF(q+1,q²+q+2,(q+1)/2) for prime powers q ≡ 3 mod 4 | [Singer–Paley construction](singer-paley-family.md) |
| QBD-004 | Sharp N ≤ d²−d+2 in the one-nontrivial-orbit commuting-unitary model | [Scoped bound](singer-paley-family.md#qbd-004--sharp-commuting-unitary-one-orbit-bound) |
| QBD-005 | The given sixteen-point ECTFF is not transitive under simultaneous unitaries | [Proof](nontransitivity.md) |

## Arithmetic, local geometry and structural restrictions

The 28 December audit adds eight analytic proof groups. These are not new ordinary ECTFF existence parameter points.

| Record | Result | Evidence |
|---|---|---|
| QBD-006 | Triple-trace algebra, realization-field degree constraints and trace quadratic forms | [Proof](realization-fields.md#qbd-006--triple-trace-algebra-and-degree-restrictions) |
| QBD-007 | Exact minimum extension degree lcm(index, η), conditional on a number-field triple-trace field | [Proof](realization-fields.md#qbd-007--exact-minimal-realization-field-degree-under-the-number-field-hypothesis) |
| QBD-008 | Local analytic reduction and smoothness criterion | [Proof](local-geometry.md#qbd-008--exact-local-reduction-and-smoothness-criterion) |
| QBD-009 | Conditional fixed-subgroup dimension and generic stabilizers | [Proof](local-geometry.md#qbd-009--fixed-subgroup-dimensions-for-the-single-fixed-point-group-action) |
| QBD-010 | Linearized Jacobian defect forced by regular symmetry | [Proof](local-geometry.md#qbd-010--regular-symmetry-forces-a-nonzero-jacobian-defect) |
| QBD-011 | Real triple-trace equivalence and infinitesimal separation | [Proof](structural-obstructions.md#qbd-011--real-triple-traces-and-infinitesimal-unitary-separation) |
| QBD-012 | Obstruction to the tensor-block ansatz | [Proof](structural-obstructions.md#qbd-012--tensor-block-obstruction-for-maximal-half-rank-ectffs) |
| QBD-013 | Nonexistence of regular abelian covariance at ECTFF(4,16,2), not of the frame itself | [Proof](structural-obstructions.md#qbd-013--four-dimensional-regular-abelian-covariance-exclusion) |

## Separate completely positive map model

| Record | Result | Evidence |
|---|---|---|
| QBD-014 | Balanced CP maps from M₃ to M₅ with isotropic Hilbert–Schmidt adjoint composition: feasible c exactly [0,1] | [Complete proof](cp-map-53.md), [exact rational checks](verify_cp53.py) |

This is the exact spectrum for that pair in a distinct model, not an ECTFF parameter.

### 28 December CP-map R8 recovery

[Five more grouped records QBD-015–019](CP_R8_RECOVERY.md) include the general bounds, range-complement construction, layered existence theorem, Kraus rank obstructions and **the complete input-dimension-three spectrum**. If b=3m+s, the maximum is m+1/3 when s=2 and m≥2, and m otherwise. Earlier complementary-channel results are credited, and QBD-014 is not counted twice. [Four fixed witness parameters](CP_R8_POINTS.csv) · [Two exact verifiers](CP_R8_VERIFICATION.zip) · [Fresh replay](CP_R8_RECHECK.log). No new ECTFF points or DOI. The remaining five-dimensional and six-dimensional cases are not claimed resolved.

[Machine-readable result register](results.csv) · [Finite parameter index](parameters.csv) · [Source and coverage audit](COVERAGE.md) · [SHA-256 manifest](SHA256SUMS.txt)

The two finite existence groups give **50 distinct positive parameter records** after removing their common (4,16,2) point; one infinite family is indexed separately. Its q=3 point is already in the four-dimensional spectrum. These are parameter instances and grouped proof records, not 50 independent theorems or globally confirmed first discoveries. The ten ECTFF groups QBD-004–013 are structural, arithmetic or restricted-model results, not ordinary parameter status changes. QBD-014 and QBD-015–019 belong to the separate CP-map model.

## Reproducibility

The algebraic construction, exact rational interval argument and Weyl-orbit a posteriori existence theorem are included as proof notes. Run **python ECTFF_4_N_2.py --exact-only** for the critical rational interval checks; optional NumPy construction diagnostics are not a substitute for the proof. For the Weyl–Heisenberg fixed parameters, extract the certificate archive and follow its README instructions. All 34 fixed-input Weyl certificates were freshly replayed and matched the original logs byte for byte. Numerical certificate inequalities use exact integer comparisons; floating arithmetic only proposes a factorization candidate.

This repository excludes unpublished full manuscripts and results without complete independently reviewable proof modules. The newly added general analytic proofs retain their assumptions; fixed-point computational local classifications and the remaining exploratory channel-design results are held apart, not counted as solved here. Reproduce finite arithmetic and matrix-identity checks for QBD-006 and QBD-013 using [verify_structural.py](verify_structural.py) (see [log](structural-verification.log)); these support the analytic proofs, not a substitute for them. For QBD-014, [verify_cp53.py](verify_cp53.py) checks rational spectral bounds, four bilinear corner polynomials, 81 symbolic Gram coefficients and balance conditions ([log](cp53-verification.log)). The Chern-class proof is analytic.

## Citation and license

Cite the result ID and immutable commit; there is no Zenodo DOI for this independent register yet. Code MIT; original proof notes and data CC BY 4.0; third-party rights retained. [License scope](LICENSE-RESULTS.md) · [Citation](CITATION.cff) · [Research assistance](RESEARCH_ASSISTANCE.md).
