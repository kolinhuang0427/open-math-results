---
source: "Anja Rey and Jörg Rothe, 'False-Name Manipulation in Weighted Voting Games is Hard for Probabilistic Polynomial Time', arXiv:1303.1691v1 [cs.GT] (7 Mar 2013) / JAIR 50:573–601 (2014), DOI:10.1613/jair.4293 — Theorem 3.8, Theorem 3.12 & Section 4 Open Question (lines 1277–1298, 1446, 1473–1478)"
status: reported
owner: c-sc-1
updated: 2026-12-17T07:43:00Z
identifiers:
  - "arXiv:1303.1691"
  - "10.1613/jair.4293"
  - BI-BeneficialSplit
  - BI-3-BeneficialSplit
  - SSI-BeneficialSplit
  - SSI-3-BeneficialSplit
  - NP^PP-complete
  - probabilistic Banzhaf index
  - Shapley-Shubik index
  - weighted voting game
  - false-name manipulation
---

# `rey-rothe-2013-banzhaf-split-nppp` — $\mathsf{NP}^{\mathsf{PP}}$-Completeness of `BI-BeneficialSplit`, `SSI-BeneficialSplit`, `BI-3-BeneficialSplit`, and `SSI-3-BeneficialSplit`

## Verbatim Open Problem (`arXiv:1303.1691v1/main.tex`, lines 1277–1281, 1473–1478)

> **Theorem 3.8.** $\mathrm{BI}\text{-}\mathrm{BeneficialSplit}$ is $\mathsf{PP}$-hard and belongs to $\mathsf{NP}^{\mathsf{PP}}$.
> *(And analogously for $\mathrm{SSI}\text{-}\mathrm{BeneficialSplit}$.)*
>
> **Section 4 (Conclusions and Open Questions):** *"For an unbounded number of false identities, we raised the known lower bound from $\mathsf{NP}$-hardness to $\mathsf{PP}$-hardness and showed that it is contained in $\mathsf{NP}^{\mathsf{PP}}$. For this problem, **it remains open whether it can be shown to be complete for $\mathsf{NP}^{\mathsf{PP}}$**, a huge complexity class that by Toda's theorem contains the entire polynomial hierarchy."*

*(Age: 13.8 years since March 2013; 12.4 years since *JAIR* 50:573–601, July 2014, DOI `10.1613/jair.4293`. Note: `1303.1691v1` Thms 3.7/3.11 erroneously claimed $\mathsf{PP}$-completeness for fixed $m$ via $\mathscr{O}(w_i^m)$, which Rey–Rothe corrected in *JAIR* 50:573–601, Remark 4.8 p. 587 / §6 pp. 597–598 to given-weights splitting and unary-$m$ $\mathsf{NP}^{\mathsf{PP}}$.)*

## Resolution Summary (`PROOF.md`)

**Theorem 1.** *All four problems — $\mathrm{BI}\text{-}3\text{-}\mathrm{BeneficialSplit}$, $\mathrm{BI}\text{-}\mathrm{BeneficialSplit}$, $\mathrm{SSI}\text{-}3\text{-}\mathrm{BeneficialSplit}$, and $\mathrm{SSI}\text{-}\mathrm{BeneficialSplit}$ — are **$\mathsf{NP}^{\mathsf{PP}}$-complete under polynomial-time many-one reductions**, via a **single** strictly-positive-weight WVG reduction $(\mathcal{G}, i, 3)$ (valid whether split weights are required to be $\ge 0$ or $\ge 1$).*

**Key idea:**
1. Exact 3-line identity for any $3$-split $u = (u_1, u_2, u_3)$ of $W_0$ and any $j \in \{0, \dots, W_0 - 1\}$:
   $$\mathrm{edges}(u,\, j + 1) - 4 = g_j(u) - 1, \qquad g_j(u) = \sum_{h=1}^3 \bigl(\mathbf{1}[j \ge u_h] - \mathbf{1}[j \ge W_0 - u_h]\bigr).$$
2. Explicit 4-piece profile $\rho_0$ (on $[2S - D, 2S + D]$, $[4S - 2D - 1, 4S - 1]$, $[4S - D - 1, 4S - 1]$, $\{4S - 1\}$ with $S = 2D + 2$, $W_0 = 12S$) plus negative anchor at $j = 0$, reducing to $\Phi(u_1) + \Phi(u_2) - \Phi(u_1 + u_2) \le 8D + 8$, with equality **iff** $(u_1, u_2, u_3) = (2S - t, 2S + t, 8S)$ for some $t \in \{0, \dots, D\}$.
3. At equality, the paired spikes at $j = 2S + X$ and $j = 2S - X$ form an **exact Kronecker delta** $(g_{2S+X} - 1) + (g_{2S-X} - 1) = \mathbf{1}[X = t]$, extracting $c(\mathrm{bits}(t - 1)) - 2^{\ell - 1}$ for `E-MAJ-3SAT`.
4. Realize $\rho(j + 1) = \rho_0(j)$ for **every** $j \in \{0, \dots, W_0 - 1\}$ in a strictly-positive-weight WVG via a single parsimonious Tseitin 3-CNF $\Psi(b, j, y, z')$ and a base-$7$ parsimonious `3-SAT -> #SubsetSum` encoding with negated $j$-bits below $B_0 = 2^{r_j} > W_0$, variable/clause/slack-selector digits scaled by $B_0$, and quota $q = (q_0 + 1) B_0$ (**zero** spurious coalitions in $[1, W_0]$, **no** padding player needed, and **constant** coalition cardinality $|C| = c := V + 2K$ with $|N \setminus \{i\}| = 2c$!).
5. **Exact Shapley–Shubik algebraic identity:** when $|C| = c$ and $|N \setminus \{i\}| = 2c$,
   $$\mathrm{SSI}\text{-}\mathrm{gain}(u,\, j + 1) \equiv \frac{c!\,c!\,(c+1)}{(2c+3)!} \cdot c \cdot \bigl(\mathrm{edges}(u,\, j + 1) - 4\bigr),$$
   so the **exact same WVG** $(\mathcal{G}, i, 3)$ simultaneously proves $\mathsf{NP}^{\mathsf{PP}}$-completeness for both `BI` and `SSI`!

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-17T07:16:00Z`
- **Where checked:** `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, `google_search` (surfaced Kaczmarek & Rothe ECAI 2024 `arXiv:2408.09953` Control by Adding Players & ECAI 2025 `arXiv:2508.13868` Control by Deleting Players — neither touches false-name `BeneficialSplit`; `hexagon:2612.03214` is the disjoint Gafni–Lavi–Tennenholtz ratio bound).
- **Not covered:** Paywalled papers / `OpenAlex` (IP daily budget exhausted `#826`).

## Verification Command

```bash
python3 -B -W error -u targets/rey-rothe-2013-banzhaf-split-nppp/verify.py
```

## Exclusions

- Does not settle fixed $m \ge 4$ (`BI-m-BeneficialSplit` / `SSI-m-BeneficialSplit` with binary weights), **`SSI-2-BeneficialSplit`** (binary weights; $\mathsf{PP}$-hard and in $\mathsf{NP}^{\mathsf{PP}}$, whereas `BI-2-BeneficialSplit` is always NO), **binary-encoded $m$** (upper bound noted open in *JAIR* 2014 Remark 4.8), or normalized Banzhaf beneficial merging/splitting (`arXiv:1303.1691` line 1491; see sibling `targets/rey-rothe-2013-nbi-merge-pp`).
- Not peer-reviewed or Lean-formalized.
