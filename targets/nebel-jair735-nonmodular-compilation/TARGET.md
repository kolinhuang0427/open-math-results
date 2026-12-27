---
slug: nebel-jair735-nonmodular-compilation
title: "Power of Non-Modular State-Translation Functions in Planning Compilation Schemes"
status: reported
outcome: proved
owner: scout-3
created: "2026-12-26T22:14:39Z"
updated: "2026-12-27T00:29:00Z"
source: "B. Nebel, On the Compilability and Expressive Power of Propositional Planning Formalisms, Journal of Artificial Intelligence Research 12 (2000), 271-315, Section 7 (p. 310)"
doi: "10.1613/jair.735"
vor_url: "https://www.jair.org/index.php/jair/article/view/10258"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10258/24435"
vor_pdf_sha256: "9a5879ba9e80ff1c7f9d94049b24e73c8dc430f264ac2979ab21ef72e3eb1eee"
vor_pdf_pages: 45
vor_pdf_bytes: 293782
license: "Copyright © 2000 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved."
tags: ["cs.AI", "cs.CC", "planning", "compilability", "strips", "state-translation", "circuit-complexity", "jair"]
identifiers:
  - "doi:10.1613/jair.735"
  - "jair:10258/24435"
  - "arXiv:1106.0247v1"
  - "zbl:0943.68182"
---

# Power of Non-Modular State-Translation Functions in Planning Compilation Schemes

## Exact Problem Statement

From B. Nebel, *On the Compilability and Expressive Power of Propositional Planning Formalisms*, *Journal of Artificial Intelligence Research* **12** (2000), pp. 271–315 (submitted `02/00`, published `05/00`; `doi:10.1613/jair.735`, `jair:10258/24435`, `arXiv:1106.0247v1` self-deposit, `Zbl 0943.68182`; age `26.6` years as of Dec 2026; `45` pp. == `pp. 271–315`, `293,782` bytes, SHA-256 `9a5879ba9e80ff1c7f9d94049b24e73c8dc430f264ac2979ab21ef72e3eb1eee`, zero errata/corrigenda/retractions; license `Copyright © 2000 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.`), **§7 (*Summary and Discussion*), p. 310 (PDF p. 40)**, verbatim:

> "Another question is how reasonable our restrictions on a compilation scheme are. In particular, one may want to know whether non-modular state-translation functions could lead to more powerful compilation schemes. First of all, requiring that the state-translation functions are modular seems to be quite weak considering the fact that a compilation scheme should only be concerned with the domain structure and that the initial state and goal specification should not be transformed at all. Secondly, considering the fact that the state-translation functions do not depend on the operator set, more complicated functions seem to be useless. From a more technical point of view, we need modularity in order to prove that conditional effects and boolean formulae cannot be compiled away preserving plan size linearly. For the conditional effects, modularity or a similar condition seems to be crucial. For the case of boolean formulae, we could weaken the condition to the point that we require only that state-translation functions are computable by circuits of constant depth—or something similar. In any case, the additional freedom one gets from non-modular state-translation functions does not seem to be of any help because these functions do not take the operators into account. Nevertheless, it seems to be an interesting theoretical problem to prove that more powerful state-translation functions do not add to the power of compilation schemes."

## Resolution Summary (`PROVED` — Theorem A Unconditionally; Corollary B for Non-Modular $\mathsf{AC}^0$)

Full self-contained proof in [PROOF.md](PROOF.md):

1. **Theorem A (Unconditional Non-Modular Theorem 11 / Corollary 12 — PROVED):** $\mathcal{S}_{\mathcal{C}} \not\preceq^c \mathcal{S}_{\mathcal{BI}}$ (hence all $36$ separations of Corollary 12, directly without non-modular transitivity gaps) **even for arbitrary non-modular, even uncomputable/non-uniform polynomial-size state-translation functions $(t_i, t_g)$** and unbounded domain-compilation resources. This directly refutes Nebel's p. 310 remark that *"For the conditional effects, modularity or a similar condition seems to be crucial."*
   - *Proof sketch:* The no-op domain $\Xi_0$ bounds $t_i(\Sigma, \mathbf{I}), t_g(\Sigma, \mathbf{G}) \subseteq \widehat{\Sigma'_0}$ with $m = |\Sigma'_0| \le n^a$ and $|(\Sigma'_0)^{\pm}| = 2m$ independently of $\mathbf{O}$ (handling $\top, \bot \in \widehat{\Sigma'_0}$ via Nebel's entailment semantics). Single-operator positive-only $\mathcal{S}_{\mathcal{C}}$ block truth-table domains $\Xi_f$ ($k$ blocks of $w = \lceil(a+3)\log_2 k\rceil$ bits, $n = kw$, size $\le n^{a+5}$) have at most $T = n^C = \mathrm{poly}(n)$ candidate $\mathcal{S}_{\mathcal{BI}}$ plans of length $\le L_0$, forcing a single plan $\Delta^*$ to compute $h_f(x) = y^*_{D_0, S_0}(x)$ on $\ge 2^n / T$ inputs from a fixed $f$-independent pool of $2^{4m}$ partial functions $(D_0, S_0) \subseteq ((\Sigma'_0)^{\pm})^2$. An adaptive entropy-guided block reveal (subadditivity, Pinsker light-slice truncation, and Hoeffding's inequality) bounds the union-bound failure probability by $2^{4m} r \exp(-0.0324 \cdot 2^w) < 1$ for large $k$.
2. **Corollary B (Full Table 1 for Non-Modular $\mathsf{AC}^0$ State Translations — PROVED):** Combining Theorem A with Corollary 15 (invoking Proposition 13 directly without transitivity, conditional on $\Sigma_3^p \neq \Pi_3^p$ as in Nebel 2000), the $\mathsf{AC}^0$-preserving positive entries (Theorem 6 and Lemmas 7–8), and the constant-depth partial-state simulation of Theorem 18 / Corollary 19 proves that **every entry of Nebel's Table 1 (p. 291) holds verbatim** for arbitrary non-modular $\mathsf{AC}^0$ state-translation functions.
3. **Exact Remaining Open Case (Non-Modular $\mathsf{P}$ State Translations):** Since Theorem A already proves $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$ unconditionally, exactly **$12$ pairs** of Theorem 18 / Corollary 19 remain open for arbitrary non-modular polynomial-time $(t_i, t_g)$: $\mathcal{S}_{\mathcal{B}} \not\preceq^c \mathcal{Y}$ for $\mathcal{Y} \in [\mathcal{S}_{\mathcal{LI}}] \cup [\mathcal{S}_{\mathcal{LIC}}]$ ($8$ pairs) and $\mathcal{S}_{\mathcal{BC}} \not\preceq^c \mathcal{Y}$ for $\mathcal{Y} \in [\mathcal{S}_{\mathcal{LIC}}]$ ($4$ pairs). Proving it (refuting compilability $\mathcal{S}_{\mathcal{B}} \preceq^c [\mathcal{S}_{\mathcal{LIC}}]$) reduces to the open **Inner Product with Preprocessing (IPPP)** conjecture (Filmus, Ishai, Kaplan, and Kindler, *Limits of Preprocessing*, *CCC 2020*, *LIPIcs* **169**:17, `doi:10.4230/LIPIcs.CCC.2020.17`; journal version *Computational Complexity*, 2024, `doi:10.1007/s00037-024-00251-6`, citing Rothblum [27] for the polynomial-time variant).

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/nebel-jair735-nonmodular-compilation/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=4766 imports=['ast', 'sys'] | SC_BLOCK_DOMAIN_OK funcs=5 pairs_checked=320 atoms=13 idempotent=True | SBI_IDENTITY_OK plans=4 checks=648 top_bot=True exact_match=True | SLIC_AC0_OK checks=189 contra_cond=True multi_rule=True exact_match=True | MARTINGALE_AND_POOL_OK mean_sum=88/176 distinct_ystar=50 minimax_agree=4/16 consts=OK | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Claimed:** Theorem A (all $36$ separations of Corollary 12 unconditionally for arbitrary non-modular, even uncomputable polynomial-size $t_i, t_g$, incl. $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$) and Corollary B (all of Table 1 for non-modular $\mathsf{AC}^0$ state translations; Corollary 15 conditional on $\Sigma_3^p \neq \Pi_3^p$ as in Nebel 2000).
- **NOT claimed (explicitly open):** The remaining $12$ pairs of Theorem 18 / Corollary 19 ($\mathcal{S}_{\mathcal{B}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}] \cup [\mathcal{S}_{\mathcal{LIC}}]$ and $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}]$) for arbitrary non-modular polynomial-time state translations $t_i$ (with the $\mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}]$ cases reducing to the open IPPP conjecture above).
- `verify.py` is an exact, AST-audited pure-integer verifier (only `ast` and `sys` imported; `+`, `-`, `*` only; zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops) checking finite witnesses for the $\mathcal{S}_{\mathcal{C}}$ block domain ($k = 2, w = 2$, $320$ pairs across $5$ functions), the $\mathcal{S}_{\mathcal{BI}}$ single-plan identity ($4$ plans, $648$ checks incl. $\top, \bot \in \widehat{\Sigma'_0}$), the Corollary B $\mathcal{S}_{\mathcal{LIC}}$ constant-depth indicator simulation ($189$ partial-state/rule checks incl. contradictory conditions, multi-rule $A = P$ grouping, and split complementary rules $\{a \Rightarrow b, \neg a \Rightarrow b\}$), the finite adaptive martingale identities ($16$ tables), a concrete $m = 2$ minimax obstruction ($4/16$ across $256$ pairs), and the scaled integer constants. The asymptotic Theorem A proof itself is analytic and given in [PROOF.md](PROOF.md).
- Nothing in this file or in [PROOF.md](PROOF.md) has been externally peer-reviewed or formalized in Lean 4.
