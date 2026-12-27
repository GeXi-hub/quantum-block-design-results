# Quantum Block Design Results

**ECTFF existence, constructions and structured obstructions** · curated by Xi Ge · [ORCID](https://orcid.org/0009-0009-3316-5622) · [Research portal](https://gexi-hub.github.io/)

This independent research register records equichordal tight fusion frames (ECTFFs) as quantum projective block designs, with precise scopes, reproducible certificates and full mathematical proof modules. In this initial release, ECTFF(d,N,r) denotes N rank-r Hermitian projections in dimension d, with tight sum and constant pairwise trace overlap. This is not an exhaustive survey or a claim that alternative quantum block design definitions are equivalent.

## Representative results

| Record | Result | Evidence |
|---|---|---|
| QBD-001 | ECTFF(4,N,2) exists iff 2 ≤ N ≤ 16 | [Complete construction proof](four-dimensional-spectrum.md), [exact interval verifier](ECTFF_4_N_2.py) |
| QBD-002 | ECTFF(2m,4m²,m) for every integer 1 ≤ m ≤ 36 | [A posteriori certificate proof](maximal-half-rank.md), [fixed integer data and programs](WH_certificate_data.zip) |
| QBD-003 | ECTFF(q+1,q²+q+2,(q+1)/2) for prime powers q ≡ 3 mod 4 | [Singer–Paley construction](singer-paley-family.md) |
| QBD-004 | Sharp N ≤ d²−d+2 in the one-nontrivial-orbit commuting-unitary model | [Scoped bound](singer-paley-family.md#qbd-004--sharp-commuting-unitary-one-orbit-bound) |
| QBD-005 | The given sixteen-point ECTFF is not transitive under simultaneous unitaries | [Proof](nontransitivity.md) |

[Machine-readable result register](results.csv) · [Finite parameter index](parameters.csv) · [Source and coverage audit](COVERAGE.md) · [SHA-256 manifest](SHA256SUMS.txt)

The two finite existence groups give **50 distinct positive parameter records** after removing their common (4,16,2) point; one infinite family is indexed separately. Its q=3 point is already in the four-dimensional spectrum. These are parameter instances and grouped proof records, not 50 independent theorems or globally confirmed first discoveries. The final two entries are structural statements.

## Reproducibility

The algebraic construction, exact rational interval argument and Weyl-orbit a posteriori existence theorem are included as proof notes. Run **python ECTFF_4_N_2.py --exact-only** for the critical rational interval checks; optional NumPy construction diagnostics are not a substitute for the proof. For the Weyl–Heisenberg fixed parameters, extract the certificate archive and follow its README instructions. All 34 fixed-input Weyl certificates were freshly replayed and matched the original logs byte for byte. Numerical certificate inequalities use exact integer comparisons; floating arithmetic only proposes a factorization candidate.

This repository excludes unpublished full manuscripts and results without complete independently reviewable proof modules. Broader local-geometry, realization-field and exploratory channel-design results are held for later audit, not counted as solved here.

## Citation and license

Cite the result ID and immutable commit; there is no Zenodo DOI for this independent register yet. Code MIT; original proof notes and data CC BY 4.0; third-party rights retained. [License scope](LICENSE-RESULTS.md) · [Citation](CITATION.cff) · [Research assistance](AI_ASSISTANCE.md).
