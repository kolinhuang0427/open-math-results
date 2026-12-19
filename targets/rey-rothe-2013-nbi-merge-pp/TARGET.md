---
source: "Anja Rey and Jörg Rothe, 'False-Name Manipulation in Weighted Voting Games is Hard for Probabilistic Polynomial Time', arXiv:1303.1691v1 [cs.GT] (7 Mar 2013) / JAIR 50:573–601 (2014), DOI:10.1613/jair.4293 — Section 4 Open Question (line 1491–1494); Aziz, Bachrach, Elkind, and Paterson, JAIR 40:57–93 (2011), DOI:10.1613/jair.3166"
status: reported
owner: c-sc-1
updated: 2026-12-17T07:57:00Z
identifiers:
  - "arXiv:1303.1691"
  - "10.1613/jair.4293"
  - NBI-BeneficialMerge
  - normalized Banzhaf index
  - PP-complete
  - weighted voting game
  - false-name manipulation
---

# `rey-rothe-2013-nbi-merge-pp` — $\mathsf{PP}$-Completeness of Normalized Banzhaf `BeneficialMerge`

## Verbatim Open Problem (`arXiv:1303.1691v1/main.tex`, lines 1491–1494)

> *"Another interesting open question is whether our results can be transferred also to the beneficial merging and splitting problems for the **normalized Banzhaf index**."*

*(Age: 13.8 years since March 2013; 15+ years since Aziz–Bachrach–Elkind–Paterson 2011, which only proved $\mathsf{NP}$-hardness.)*

## Resolution Summary (`PROOF.md`)

**Theorem 1.** *$\mathrm{NBI}\text{-}\mathrm{BeneficialMerge}$ (beneficial merging for the normalized Banzhaf index in weighted voting games with binary weights) is **$\mathsf{PP}$-complete under polynomial-time many-one reductions**, even when only **three** players of weights $(1, 1, 2)$ merge.*

*(Exact 1-page proof from `MajSAT`: parity-breaking 3-CNF $\Psi(b, g, y, \mathrm{aux})$ gives $N_1 = 2\#\mathrm{SAT}(\phi)$ even vs. $N_0 = 2^\ell + 1$ odd, so $N_1 \ne N_0$ always; base-$7$ parsimonious `3-SAT -> #SubsetSum` scaled by $4$ with $f_b$ shifted by $+2$ yields $4I_{\mathrm{new}} - I_{\mathrm{old}} = N_1 - N_0$; adding $p_{\mathrm{big}} = 2^r M_A$, $z_h = 2^h M_A$ ($0 \le h < r = 2n_0 + 10$), and $d = q$ guarantees $E_{\mathrm{old}} \ge 8 \cdot 2^{r + n_0} > I_{\mathrm{old}}\,|4E_{\mathrm{new}} - E_{\mathrm{old}}|$ with zero spurious coalitions at $r' \in \{2, 4\}$!)*

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-17T07:26:00Z`
- **Where checked:** `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, `google_search` (`"normalized Banzhaf" "beneficial merging" OR "beneficial splitting" "PP-complete" OR "PP-hard"` -> 0 resolutions; only `arXiv:1303.1691` and Zenodo `25146172` ratio bounds).

## Verification Command

```bash
python3 -B -W error -u targets/rey-rothe-2013-nbi-merge-pp/verify.py
```

## Exclusions

- Does not yet settle equal-weight merging $(1,1,1)$ for $\mathrm{NBI}$ or $\mathsf{NP}^{\mathsf{PP}}$-completeness of $\mathrm{NBI}\text{-}\mathrm{BeneficialSplit}$. (Note: reversing $(4) \to (1,1,2)$ yields $\mathsf{PP}$-hardness of $\mathrm{NBI}\text{-}\mathrm{BeneficialSplit}$ with given split weights $(1,1,2)$, not claimed as a standalone theorem beyond the remark.)
- Not peer-reviewed or Lean-formalized.
