---
slug: santhanam-jair3339-interval-order-weak
status: reported
outcome: disproved
owner: scout-3
updated: 2026-12-26T09:50:00Z
source: "Ganesh Ram Santhanam, Samik Basu, and Vasant Honavar, Representing and Reasoning with Qualitative Preferences for Compositional Systems, Journal of Artificial Intelligence Research 42 (2011), 211-274, Section 3.6 (p. 235, Conjecture 1)"
doi: "10.1613/jair.3339"
vor_url: "https://arxiv.org/abs/1401.3899v1"
vor_pdf_url: "https://arxiv.org/pdf/1401.3899v1"
vor_pdf_sha256: "8d3ff58d64db05dbe6cc8c1298da9aad65be1c4090c695c2f6fe79e1bf0da3cf"
license: "JAIR open-access mirror on arXiv (arXiv non-exclusive distribution license; PDF p. 1 copyright notice: 2011 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.3339", "arxiv:1401.3899"]
tags: ["jair", "order-theory", "interval-orders", "weak-orders", "qualitative-preferences", "counterexample"]
---

# Disproof of Conjecture 1 on Interval-Order Dominance Being a Weak Order

## Problem Statement

Ganesh Ram Santhanam, Samik Basu, and Vasant Honavar (*Journal of Artificial Intelligence Research* **42**, 2011, 211–274; submitted 03/11, published 10/11) define a dominance relation $\succ_d$ over complete valuations $\prod_{i=1}^m F(X_i)$ (Definition 11, p. 225) in terms of intra-attribute preferences $\{\succ_i\}$ aggregated via worst frontiers (Definition 8, p. 223) and a relative importance interval order $\triangleright$ over attributes $\mathcal{X} = \{X_1, \dots, X_m\}$ (Definition 12, p. 228):

$$\mathcal{U} \succ_d \mathcal{V} \iff \exists X_i \in \mathcal{X} : \mathcal{U}(X_i) \succ'_i \mathcal{V}(X_i) \;\land\; \forall X_k \in \mathcal{X} : (X_k \triangleright X_i \lor X_k \sim_\triangleright X_i) \implies \mathcal{U}(X_k) \succeq'_k \mathcal{V}(X_k).$$

Having proved in Theorem 3 (p. 233) that $\succ_d$ is a weak order when both $\triangleright$ and $\{\succ_i\}$ are total orders, the authors state (p. 235, verbatim; summarized in Table 5, row 2):

> **Conjecture 1.** *"If $\{\succ_i\}$ are total orders and $\triangleright$ is an arbitrary interval order, then $\succ_d$ is a weak order."*

## Summary of Disproof and Characterization

We **disprove** Conjecture 1 in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and establish the exact necessary and sufficient condition:

1. **Minimal counterexample (3 attributes, binary domains):** Take $\mathcal{X} = \{X_1, X_2, X_3\}$ with the paper's own Remark 2 interval order $\triangleright = \{(X_1, X_2)\}$ (p. 228; irreflexive, transitive, Ferrers, and not a weak order since $X_1 \sim_\triangleright X_3 \sim_\triangleright X_2$ while $X_1 \triangleright X_2$), and binary domains $D_i = \{0, 1\}$ with total order $1 \succ_i 0$ for each $i$ (realized by singleton compositions $\mathcal{U} = \{c_1\}$, $\mathcal{V} = \{c_2\}$, $\mathcal{W} = \{c_3\}$ with valuations $(1, 0, 0)$, $(0, 0, 1)$, $(0, 1, 0)$). Then $\mathcal{U} \succ_d \mathcal{W}$ (witness $X_1$, since $X_2 \notin \{X_1, X_3\}$), whereas $\mathcal{U} \not\succ_d \mathcal{V}$ (only candidate $X_1$ fails at $X_3 \sim_\triangleright X_1$) and $\mathcal{V} \not\succ_d \mathcal{W}$ (only candidate $X_3$ fails at $X_2 \sim_\triangleright X_3$). Hence negative transitivity (Table 2, row 7, p. 217) fails — as do transitivity of incomparability and even the Ferrers axiom (via $(1,1,0) \succ_d (1,0,0)$ and $(0,1,1) \succ_d (0,0,1)$), so $\succ_d$ is not even an interval order.
2. **Exact if-and-only-if characterization:** For finite $\mathcal{X}$, an interval order $\triangleright$, and non-trivial finite total orders $\{\succ'_i\}$ with $d_i = |F(X_i)| \ge 2$, $\succ_d$ is a weak order iff either (i) $\triangleright$ is a total order, or (ii) $\triangleright$ is a weak order whose sole non-singleton indifference class is its least important tier, consisting of exactly two attributes $X_a, X_b$ with $d_a = d_b = 2$.

## Verification

Exact command:
```bash
.venv/bin/python -B -W error -u targets/santhanam-jair3339-interval-order-weak/verify.py
```

Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=2240
COUNTEREXAMPLE_OK neg_trans=False incomp_trans=False ferrers=False thm3_sanity=OK
IFF_EXHAUSTIVE_OK stats(n,io,domain_tuples,wo_hits)=[(2, 3, 3, 7), (3, 19, 4, 30), (4, 207, 1, 36)]
ALL_CHECKS_PASSED
```

[verify.py](verify.py) uses strictly pure-integer `+`, `-`, `*` arithmetic (zero floats, divisions, remainders, powers, shifts, bitwise operations, or math imports, enforced by `ast_self_audit()`). It checks the counterexample directly from Definitions 8 and 11, verifies Theorem 3 on a total order with domains `(2, 3, 2)`, and exhaustively confirms the if-and-only-if theorem across all `3` interval orders on $n = 2$ (3 domain tuples), all `19` on $n = 3$ (4 domain tuples), and all `207` on $n = 4$ (binary domains).

## Scope and Non-Claims

- The disproof matches Definitions 8, 11, and 12 (with Remarks 1–2) and Table 2 of Santhanam–Basu–Honavar (2011) verbatim, and also refutes the Remark on p. 235 (since $\succ'_i$ are total orders).
- The exact if-and-only-if characterization assumes finite attributes and finite non-trivial domains ($|F(X_i)| \ge 2$); attributes with $|F(X_i)| = 1$ are ignored as constant coordinates.
- This disproof and characterization are **not externally peer-reviewed** and **not formalized in Lean 4**.
