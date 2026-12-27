---
slug: nisan-ronen-jair2046-bounded-vcg-mir
title: "Maximal-in-Range Characterization of Truthful VCG-Based Mechanisms for Bounded Valuations"
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-26T23:55:00Z
source: "N. Nisan & A. Ronen, Computationally Feasible VCG Mechanisms, Journal of Artificial Intelligence Research 29 (2007), 19-47, Section 3.1, Open Questions (p. 32)"
doi: "10.1613/jair.2046"
vor_url: "https://www.jair.org/index.php/jair/article/view/10498"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10498/25153"
vor_pdf_sha256: "9192094d055a3fa6e1553b481d95e78372b541a343a9c235c8a0913a1725caca"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2007 AI Access Foundation. All rights reserved.; HTML DC.Rights blank)"
identifiers: ["doi:10.1613/jair.2046", "jair:10498/25153", "arXiv:1110.0025v1", "zbl:1165.91387", "doi:10.1145/352871.352898"]
tags: ["algorithmic-game-theory", "mechanism-design", "vcg", "combinatorial-auctions", "maximal-in-range", "bounded-valuations", "diamond-oa"]
---

# Target: Maximal-in-Range Characterization of Truthful VCG-Based Mechanisms for Bounded Valuations (Nisan & Ronen, *JAIR* 2007)

- **Source:** Noam Nisan and Amir Ronen, *Computationally Feasible VCG Mechanisms*, *Journal of Artificial Intelligence Research* **29** (2007), 19–47 (submitted `03/06`, published `05/07`; `arXiv:1110.0025v1` self-deposit, `Zbl 1165.91387`; preliminary version *EC '00*, pp. 242–252, `doi:10.1145/352871.352898`; age `19.5` years since *JAIR* VoR), §3.1, `Open Questions` (p. 32 / PDF p. 14).
- **PDF checked (publisher VoR):** `29` pages (exact match to printed `pp. 19–47`), `264,217` bytes, SHA-256 `9192094d055a3fa6e1553b481d95e78372b541a343a9c235c8a0913a1725caca`, license `©2007 AI Access Foundation. All rights reserved.` (PDF p. 1; HTML `DC.Rights` blank), zero errata/corrigenda/retractions on the publisher landing page.

## Verbatim Problem Statement

**§3.1 Open Questions** (p. 32 / PDF p. 14):
> "We currently do not know whether theorems similar to Theorem 3.2 hold when the valuations are bounded. Moreover, we do not know how to get rid of the usage of $\tilde{V}$. Thus, we do not preclude the possibility that Corollary 3.7 will not hold when the space of possible types is discrete."

Theorem 3.2 (p. 28 / PDF p. 10) asserts that if a VCG-based mechanism $m = (k, p)$ for combinatorial auctions (with no externalities and free disposal: $v_i(\emptyset) = 0$ and $s \subseteq t \implies v_i(s) \le v_i(t)$) is truthful on the unbounded valuation space $V$, then $k$ is maximal in its range $\mathcal{O} = k(\tilde{V})$ at $\tilde{V} = \{v \in V : \forall x \neq y,\; g(v, x) \neq g(v, y)\}$.

## Resolution Summary (`PROVED`)

**YES** — full self-contained proof in [PROOF.md](PROOF.md):

1. **Theorem 1 (Bounded-Valuation Theorem 3.2):** For every $M > 0$, $n \ge 2$, and finite item set $S$ with $|S| \ge 1$, every truthful VCG-based mechanism $m = (k, p)$ on the bounded monotone domain $V_M = \prod_{i=1}^n V_M^i$ ($v_i : 2^S \to [0, M]$, $v_i(\emptyset) = 0$, free disposal) is maximal in its range $\mathcal{O} = k(\tilde{V}_M)$ at $\tilde{V}_M$. (Also holds for open-bounded $[0, M)$ / $(0, M)$ domains and monotone bundle-/agent-dependent bounds $M_{i, s}$.)
   - *Key idea:* Replace Nisan & Ronen's unbounded $\alpha$ by two explicit measure-zero-avoiding constructions: (i) **Lemma 1** sequentially shrinks any $w \in \tilde{V}_M$ with $k(w) = y$ into the strict interior $[\mu_0, M - \epsilon_0]$ while preserving $w' \in \tilde{V}_M$ and $k(w') = y$; (ii) **Lemma 2** builds a strictly monotone forcing profile $z \in \tilde{V}_M$ taking values in $(M - \tau_r, M)$ on $s \supseteq y_r$ (when $y_r \neq \emptyset$) and $(0, \tau_r)$ otherwise, keeping all hybrid profiles $w^r, v^r \in \tilde{V}_M$, proving $k(z) = y$ via the interior margins $\epsilon_0, \mu_0, \eta_{r-1}$ (eliminating the need for $\alpha > (n - 1)M$), and preserving unique maximality of $y$ on $\mathcal{O}$ with margin $\ge \gamma/2$ for downward induction from $v^n = z$ to $v^0 = v$.
2. **Corollaries 1–2 and Remark 1:** Bounded-valuation analogues of **Corollary 3.7** (welfare-equivalent maximal-in-range $\tilde{k}$ on *all* of $V_M$, via $\ell_1$-Lipschitz continuity and density of $\tilde{V}_M$ in $V_M$), **Theorem 3.8** (every non-optimal truthful VCG-based mechanism on $V_M$ is not reasonable), and **Theorem 3.10** (for all affine-based mechanisms with $a_i > 0$ and arbitrary $a_0 : \mathcal{A} \to \mathbb{R}$).
3. **Proposition 1 (Why $\tilde{V}$ cannot be removed from $\mathcal{O} = k(\tilde{V})$):** An explicit $3$-line truthful VCG-based mechanism $k_{\mathrm{tie}}$ for $n = 2$, $S = \{a, b\}$ outputs $(\{a\}, \{b\})$ solely at $(0, 0)$ and maximizes over $\{(\{a, b\}, \emptyset), (\emptyset, \{a, b\})\}$ elsewhere. It is truthful on both unbounded $V$ and bounded $V_M$ ($M > 0$), yet is not maximal in its full range $\mathcal{O}_{\mathrm{full}} = k(V)$ even on $\tilde{V}_M$.

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/nisan-ronen-jair2046-bounded-vcg-mir/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=2195 imports=['ast', 'sys'] | LEMMA12_CONFIGS=4 | PROP1_VALS=55 PROP1_PROFILES=3025 PROP1_TRUTHFUL=True PROP1_WIT=(500>301,distinct9=True) | AFFINE_OK=True | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This target resolves the **bounded-valuation** open question of Nisan & Ronen (2007, §3.1, p. 32) for VCG-based mechanisms (Theorem 3.2, Corollary 3.7, Theorem 3.8) and affine-based mechanisms with $a_i > 0$ (Theorem 3.10), plus Proposition 1 showing $\tilde{V}$ cannot be replaced by $V$ in defining $\mathcal{O} = k(\tilde{V})$.
- It does **not** settle whether Corollary 3.7 holds on **discrete** valuation spaces (e.g., $\{0, 1, \dots, K\}^{2^S}$), nor does it address **randomized** allocation algorithms, **Bayesian** expected externality mechanisms, or affine weights with $a_i = 0$ (or $a_i < 0$).
- `verify.py` is an exact, AST-audited pure-integer verifier (only `ast` and `sys` imported; zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops) checking all algebraic bounds of Lemmas 1–2 across $4$ boundary parameter configurations, exact truthfulness of $k_{\mathrm{tie}}$ across all $3{,}025$ integer-valuation profiles on $\{0, 1, 2, 3, 4\}$, the tie-free witness ($500 > 301$, all $9$ partial-allocation welfares distinct), and affine-scaling cancellation. The full continuous proof is analytic and verified in [PROOF.md](PROOF.md).
- Nothing in this file or in [PROOF.md](PROOF.md) has been externally peer-reviewed or formalized in Lean 4.
