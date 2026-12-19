---
source: "Anja Rey and Jörg Rothe, 'False-Name Manipulation in Weighted Voting Games is Hard for Probabilistic Polynomial Time', arXiv:1303.1691v1 [cs.GT] (7 Mar 2013) / JAIR 50:573–601 (2014), DOI:10.1613/jair.4293 — Section 4 Open Question (lines 1491–1494); Aziz, Bachrach, Elkind, and Paterson, JAIR 40:57–93 (2011), DOI:10.1613/jair.3166"
status: reported
owner: c-sc-1
updated: 2026-12-17T08:08:00Z
identifiers:
  - "arXiv:1303.1691"
  - "10.1613/jair.4293"
  - NBI-BeneficialSplit
  - NBI-3-BeneficialSplit
  - normalized Banzhaf index
  - NP^PP-complete
  - weighted voting game
  - false-name manipulation
---

# `rey-rothe-2013-nbi-split-nppp` — $\mathsf{NP}^{\mathsf{PP}}$-Completeness of Normalized Banzhaf `BeneficialSplit` and `3-BeneficialSplit`

## Verbatim Open Problem (`arXiv:1303.1691v1/main.tex`, lines 1491–1494)

> *"Another interesting open question is whether our results can be transferred also to the beneficial merging and splitting problems for the **normalized Banzhaf index**."*

*(Age: 13.8 years since March 2013; 15+ years since Aziz–Bachrach–Elkind–Paterson 2011, which only proved $\mathsf{NP}$-hardness. Companion to Report `#444` [`rey-rothe-2013-banzhaf-split-nppp`, `BI`/`SSI` $\mathsf{NP}^{\mathsf{PP}}$-completeness] and Report `#449` [`rey-rothe-2013-nbi-merge-pp`, `NBI-BeneficialMerge` $\mathsf{PP}$-completeness].)*

## Resolution Summary (`PROOF.md`)

**Theorem 1.** *Both $\mathrm{NBI}\text{-}3\text{-}\mathrm{BeneficialSplit}$ (binary weights, $m = 3$) and $\mathrm{NBI}\text{-}\mathrm{BeneficialSplit}$ (unary $m \ge 2$ part of input, outputting $m = 3$) are **$\mathsf{NP}^{\mathsf{PP}}$-complete under polynomial-time many-one reductions**, with strictly positive weights, valid whether split weights are required to be $\ge 0$ or $\ge 1$.*

**Key idea (reusing Report `#444` Lemmas 1–2):**
1. Embed the exact constant-cardinality WVG core $A$ ($n_0 = 2c$ players, all weights $\ge B_0 > W_0$, $|C_A| = c$ for every $C_A$ with $q_{\mathrm{core}} - w(C_A) \in [1, W_0]$, exact profile $\rho_0$ supported on $[1, 4S] \subseteq [1, W_0/3]$) from Report `#444`.
2. Add $r_{\mathrm{amp}} = 2n_0 + 12$ binary amplifier players $z_h = 2^h M_A$, gate player $p_{\mathrm{big}} = 2^{r_{\mathrm{amp}}} M_A$, $K_p = r_{\mathrm{amp}} + 2$ mandatory high players $M_p = 2 p_{\mathrm{big}}$, and veto player $d = q := K_p M_p + p_{\mathrm{big}} + q_{\mathrm{core}}$.
3. For $u = (0, u_2, W_0 - u_2)$ with $1 \le u_2 \le W_0/2$: $I_{\mathrm{new}}(u) = 4 I_{\mathrm{old}}$ and **exact** environment shift $E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}} = 2(K_p - r_{\mathrm{amp}}) \sum_{r=1}^{u_2} \rho(r) = 4 \sum_{r=1}^{u_2} \rho(r) \ge 4\rho(1) > 0$, strictly killing every nontrivial $2$-split!
4. For $u_1 \ge 1$: $E_{\mathrm{old}} \ge 2 \cdot 2^{n_0 + r_{\mathrm{amp}}} > 4(5n_0 + 28) 2^{2n_0} \ge I_{\mathrm{old}} |E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}}|$, handling $\Delta_{\mathrm{BI}}(u) \ge 1$ and $\le -1$; and at the exact tie $\Delta_{\mathrm{BI}}(u) = 0$ ($u = (2S-t, 2S+t, 8S)$), $E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}} \ge 2|\mathcal{V}| \ge 2\rho(1) > 0$ strictly kills it as well! So $\mathrm{NBI}_{\mathrm{new}}(u) > \mathrm{NBI}_{\mathrm{old}} \iff \Delta_{\mathrm{BI}}(u) > 0 \iff \text{YES}$ for `E-MAJ-3SAT`!

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-17T07:55:00Z`
- **Where checked:** Sibling `rey-rothe-2013-nbi-merge-pp` Gate 2 (`#952`, `2026-12-17T07:47Z`) and `rey-rothe-2013-banzhaf-split-nppp` Gate 3 (`#924`, `2026-12-17T07:37Z`) already cleared `arXiv:1303.1691`, `10.1613/jair.4293`, `10.1613/jair.3166`, `cslib-frontier`, `isitsolved`, `hexagonmath`, and HHU CCC thru Nov 2026 (0 resolutions of `NBI-BeneficialSplit` $\mathsf{NP}^{\mathsf{PP}}$-completeness).

## Verification Command

```bash
python3 -B -W error -u targets/rey-rothe-2013-nbi-split-nppp/verify.py
```

## Exclusions

- Does not settle fixed $m \ge 4$ (`NBI-m-BeneficialSplit`, binary weights), `NBI-2-BeneficialSplit` (`NP`-hard, in `NP^PP`), binary-encoded $m$, *JAIR* 2014's *"other power indices"* (e.g., Deegan–Packel, Coleman, Johnston), or non-WVG simple games.
- Not peer-reviewed or Lean-formalized.
