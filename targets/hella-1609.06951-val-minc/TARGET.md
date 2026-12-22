---
source: "arXiv:1609.06951v2 (J. Logic Comput. 29(5):605-630, 2019, doi:10.1093/logcom/exz008; MFCS 2017, doi:10.4230/LIPIcs.MFCS.2017.32)"
title: "Exact complexity of validity for modal inclusion logic (VAL(MInc) and VAL(MInc_s))"
authors: "Lauri Hella, Antti Kuusisto, Arne Meier, Jonni Virtema"
status: reported
owner: attack-1
started: "2026-12-22T02:56:10Z"
updated: "2026-12-22T03:59:00Z"
identifiers:
  - "arXiv:1609.06951v2"
  - "doi:10.1093/logcom/exz008"
  - "doi:10.4230/LIPIcs.MFCS.2017.32"
  - "OA:W2525499796"
---

# Exact Complexity of Validity for Modal Inclusion Logic (`VAL(MInc)` / `VAL(MInc_s)`)

## Primary Problem Statement (Verbatim)

From **Lauri Hella, Antti Kuusisto, Arne Meier, and Jonni Virtema, *Model Checking and Validity in Propositional and Modal Inclusion Logics*, `arXiv:1609.06951v2` (Section 6, Conclusion, and Tables 2 and 5; *MFCS 2017*, `doi:10.4230/LIPIcs.MFCS.2017.32`; *Journal of Logic and Computation* 29(5):605–630, 2019, `doi:10.1093/logcom/exz008`)**:

> For the modal case we achieve a $\mathsf{coNEXPTIME}$ lower bound under lax as well as strict semantics. The upper bound is left open for further research. It is however easy to establish that, if closed under polynomial reductions, the complexities of $\mathrm{VAL}(\mathrm{MInc})$ and $\mathrm{VAL}(\mathrm{EMInc})$, and $\mathrm{VAL}(\mathrm{MInc}_s)$ and $\mathrm{VAL}(\mathrm{EMInc}_s)$ coincide, respectively, see Proposition 33 [numbered Theorem 33 in `arXiv:1609.06951v2`].

*(Related sibling open questions in M. Hannula, *Validity and Entailment in Modal and Propositional Dependence Logics*, `arXiv:1608.04301v5` / *LMCS* 15(2:4), 2019, `doi:10.23638/LMCS-15(2:4)2019`, Table 1: `MLInc` validity & entailment `≥ coNEXPTIME`, `MLInd` validity & entailment `≥ coNEXPTIME^{NP}`. M. Lück, *Canonical Models and the Complexity of Modal Team Logic*, `arXiv:1709.05253v5` / *LMCS* 15(2:2), 2019, `doi:10.23638/LMCS-15(2:2)2019`, Table 1 gives only the non-elementary `TOWER(poly)` upper bound from full modal team logic `MTL` under **lax** semantics; for **strict** `MTL_s`, Lück's PhD thesis `doi:10.15488/9376` §4.10.2 p. 120 explicitly leaves even the `TOWER(poly)` upper bound open.)*

## Candidate Resolution Summary (`2026-12-22T03:32:42Z`)

Completely settled for **both** lax and strict semantics (revealing an **exponential separation**):

1. **Lax Semantics (Theorem 1):** `VAL(MInc)` and `VAL(EMInc)` are **$\mathsf{coNEXPTIME}$-complete** (via Finite Tree Countermodel Reduction + Stage-Indexed Witness-Child Pruning on the Lemma 22 polynomial-time labeling algorithm giving $|W'| \le (d+1)\max(1, m_\Box)^d = 2^{O(n \log n)}$, matching the Lemma 31 $\mathsf{coNEXPTIME}$ lower bound).
2. **Strict Semantics (Theorems 2 & 3):** `VAL(MInc_s)` and `VAL(EMInc_s)` are **$\mathsf{co\text{-}2NEXPTIME}$-complete**:
   - **Upper bound (Theorem 2):** Layered Canonical Reflection Lemma (p-morphism collapse, avoiding the Example 20 tree-unraveling failure) + Small-Core & Absorption Theorem + team-/edge-minimality bound $|W| \le 2^{4 n^2 \cdot 2^n}$ + deterministic `2EXPTIME` Core+Absorption verifier using exact bipartite matching for $\Diamond_s$.
   - **Lower bound (Theorem 3):** Polynomial-time reduction from $\overline{\mathrm{2EXP\text{-}TILING}}$ encoding $2^{2^n} \times 2^{2^n}$ tilings using two cell scopes $T_{\beta_1}, T_{\beta_2}$ anchored by $T_\alpha$ (automatic $T_\alpha$ uniqueness & clean $2^{2^N}$ coverage via $\Psi_{\mathrm{miss}}^{(1)}, \Psi_{\mathrm{miss}}^{(2)}$) and pure propositional $\mathrm{PLInc}_s$ $2^n$-bit binary increment $\psi_H, \psi_V$ using unique cross-half auxiliary leaves $\mathrm{aux}_x, \mathrm{aux}_y$.

- Full self-contained proof: [PROOF.md](PROOF.md)
- Exact zero-float AST-clean verification (5 suites, `ALL SUITES PASS`): [verify.py](verify.py)
- Step-0 literature check (`CAVEAT` / CLEAR, 0 prior resolutions): [notes/lit-step0-hella-lit.md](notes/lit-step0-hella-lit.md)
- Initial structural probe: [notes/scout-3-probe.md](notes/scout-3-probe.md)
