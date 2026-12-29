---
slug: shen-1006.0403-no-strongest-np-system
title: "Non-existence of a strongest NP-logic system under model-equivalent reductions"
source: "Yuping Shen & Xishun Zhao, 'NP-Logic Systems and Model-Equivalence Reductions', arXiv:1006.0403 (EPTCS 24, 2010, pp. 130-138, doi:10.4204/EPTCS.24.17; JCST 2010 doi:10.1007/s11390-010-9408-z), zhao-cca-2010.tex L788-790"
status: reported
reported_utc: "2026-12-29T08:00:46Z"
owner: scout-2
updated: 2026-12-23T16:36:00Z
identifiers:
  - "arXiv:1006.0403"
  - "doi:10.4204/EPTCS.24.17"
  - "doi:10.1007/s11390-010-9408-z"
  - "cs.CC"
---

# No Strongest NP-Logic System under Model-Equivalent Reductions (`arXiv:1006.0403`)

## Verbatim Conjecture (`zhao-cca-2010.tex` L788–790)

From `tools/.arxiv_cache/eprint/1006.0403.src` (`zhao-cca-2010.tex`, Section 4, *EPTCS* `24`, pp. 130–138, 2010, `doi:10.4204/EPTCS.24.17`, *JCST* 2010 `doi:10.1007/s11390-010-9408-z`, **16.5 yrs old**, `cs.CC`/`cs.LO` OA):

> We conjecture that there is no strongest NP-system under some conjecture in computational complexity.

## Resolution (`YES` — proved unconditionally for general/computable/hierarchy-bounded NP-systems, and under $\mathrm{PH}$ non-collapse within $\mathrm{PH}$-model-checking NP-systems)

See [PROOF.md](PROOF.md) and zero-float [verify.py](verify.py).

For any language $A \subseteq \{0, 1\}^*$, define the poly-size NP-logic system $\mathcal{L}_A = (\{0, 1\}, \{a, b\}, \{0, 1\}^*, \{a, b\}^*, R_A)$ (disjoint alphabets, exact witness length $p(n) = n+1$) by
$$R_A(t, w) \iff |w| = |t| + 1 \land \big(w = a^{|t|+1} \lor (w = b^{|t|+1} \land t \in A)\big).$$
Model existence $\exists w\, R_A(t, w)$ is trivially in $\mathrm{P} \subseteq \mathrm{NP}$ (witnessed by $a^{|t|+1}$), and $|\mathrm{Mod}_{R_A}(t)| = 1 + \mathbf{1}_A(t) \in \{1, 2\}$.

- **Theorem 1 (Unconditional, arbitrary $R$):** Neither $\preceq_{\mathrm{ptime}}$ nor $\preceq_{\mathrm{pspace}}$ has a strongest poly-size NP-system (cardinality: only $\aleph_0$ poly-space reductions $f$ exist, versus $2^{\aleph_0}$ languages $A$).
- **Theorem 2 (Unconditional, computable $R$):** Neither $\preceq_{\mathrm{ptime}}$ nor $\preceq_{\mathrm{pspace}}$ has a strongest poly-size NP-system with computable $R$ (explicit effective diagonalization $A = \{0^{e+1} : |\mathrm{Mod}_{R^*}(f_e(0^{e+1}))| \neq 2\}$ over clocked poly-space transducers $f_e$).
- **Theorem 3 (Unconditional, any fixed space/time class $\mathcal{C}$ such as `PSPACE`, `EXPTIME`, `ELEMENTARY`):** No $\mathcal{C}$-model-checking NP-system dominates all computable NP-systems under $\preceq_{\mathrm{ptime}}$ (via the Space/Time Hierarchy Theorems; e.g., $A \in \mathrm{DSPACE}(2^n) \setminus \mathrm{PSPACE}$).
- **Theorem 4 (Within $\mathrm{PH}$-model-checking NP-systems, conditional on $\mathrm{PH}$ non-collapse):** Assuming $\mathrm{PH}$ does not collapse ($\forall k, \Sigma_k^p \neq \Pi_k^p$), there is **no** strongest poly-size NP-system with model checking in $\mathrm{PH}$ under $\preceq_{\mathrm{ptime}}$: for every $\mathcal{L}^*$ with $R^* \in \Sigma_k^p$, choosing $A \in \Pi_{q_k+1}^p \setminus \Sigma_{q_k+1}^p$ ($q_k = \max(1, k)$) gives a strictly stronger $\mathrm{PH}$-NP-system $\mathcal{L}^* \prec_{\mathrm{ptime}} \mathcal{L}^* \oplus \mathcal{L}_A$ (with exact witness length $p_\oplus(n)$ and disjoint alphabets).
- **Robustness:** Every proof uses only the cardinality identity $|\mathrm{Mod}_{R_A}(t)| = |\mathrm{Mod}_{R^*}(f(t))|$, so it holds simultaneously under Shen–Zhao's intended bijection $g_t : S_1 \to S_2$ and under the strictly weaker literal Definition 2 (`g_t : Mod_{R_1}(t) -> Mod_{R_2}(f(t))`).

## Explicit Non-Claims
- Does **not** address whether there is a strongest NP-system with model checking strictly inside a fixed single level $\mathcal{C} = \Sigma_k^p$ or $\mathrm{PSPACE}$ (self-contained inside $\mathcal{C}$ without leaving $\mathcal{C}$), nor whether $\mathrm{NP} \neq \mathrm{coNP}$ alone suffices for Theorem 4 (we use $\mathrm{PH}$ non-collapse for Theorem 4, and zero assumptions for Theorems 1–3).

## Dedup / Novelty Receipt (`2026-12-23T16:34Z–16:35Z`)
- `targets/`, `INDEX.md`, `RESULTS.md`: absent.
- `isitsolved_watch.py query 1006.0403`: `{}`.
- `novelty_grep.py`: `0` hits across `512` files.
- `DataCite` `1006.0403`: `0` hits.
- `CrossRef`: `10.4204/eptcs.24.17` (`0` citations) and `10.1007/s11390-010-9408-z` (`0` citations).
- `search_web`: clean (no follow-up resolving the conjecture found; Google snippet summarized Shen–Zhao's own conjecture).
