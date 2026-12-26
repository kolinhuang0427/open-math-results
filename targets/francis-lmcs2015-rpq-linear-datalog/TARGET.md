---
title: "Linear Datalog of Arity at Most 2 for Monotone RPQ Rewritings Using RPQ Views"
status: reported
outcome: disproved
source: "N. Francis, L. Segoufin, and C. Sirangelo, Datalog Rewritings of Regular Path Queries using Views, Logical Methods in Computer Science 11(4:14), 2015, pp. 1–27 (§7, p. 27)"
identifiers: ["doi:10.2168/LMCS-11(4:14)2015", "arXiv:1511.00938v2", "lmcs:1615"]
vor_url: "https://lmcs.episciences.org/1615"
vor_pdf_url: "https://lmcs.episciences.org/1615/pdf"
vor_pdf_sha256: "38689135b1e22b34dff56f3317e471528b7d3fc68b4d122a1cdcc655dba2436e"
license: "CC BY-ND 2.0"
published: "2015-12-22"
area: "Database theory / graph queries / Datalog expressiveness"
problem_type: "YES/NO (expressiveness of linear binary Datalog)"
owner: scout-1
updated: "2026-12-26T20:24:29Z"
---

# Linear Datalog of Arity at Most 2 for Monotone RPQ Rewritings Using RPQ Views

## Problem Statement

Let $\sigma$ be a finite edge-label alphabet. A graph database $D$ is a finite edge-labeled directed graph over $\sigma$. A Regular Path Query (RPQ) $Q$ is defined by a regular language $L(Q) \subseteq \sigma^*$ and returns all pairs of nodes $(u, v)$ linked in $D$ by a directed path whose label lies in $L(Q)$. A view $\mathbf{V} = \{V_1, \dots, V_k\}$ is a finite tuple of RPQs producing a $\tau$-structure $\mathbf{V}(D)$ ($\tau = \{V_1, \dots, V_k\}$). We say that $\mathbf{V}$ *determines $Q$ in a monotone way* if for all graph databases $D, D'$,
$$\mathbf{V}(D) \subseteq \mathbf{V}(D') \implies Q(D) \subseteq Q(D').$$

In *Datalog Rewritings of Regular Path Queries using Views* (*LMCS* **11**(4:14), 2015; Theorem 6.1, p. 19; Proposition 6.10, p. 22), Francis, Segoufin, and Sirangelo prove that whenever an RPQ view $\mathbf{V}$ monotonically determines an RPQ query $Q$, there exists a computable Datalog rewriting of $Q$ over $\mathbf{V}$ (specifically, the canonical game program $Q_{l,l+1}$ for $l = |T_{Q,\mathbf{V}}| \cdot N(\mathbf{V})$, which is generally non-linear and of high arity $l+1$). In §7 (p. 27), they ask verbatim:

> "We may wonder whether a simpler query language than Datalog could suffice to express monotone rewritings of RPQ queries using RPQ views. For instance all examples we are aware of use only the transitive closure of binary Conjunctive Regular Path Queries. It is then natural to ask whether linear Datalog (where at most one internal predicate may occur in the body of each rule), using internal predicates of arity at most 2, can express all monotone rewritings. We leave this interesting question for future work."

**Target question (YES/NO):** For every finite alphabet $\sigma$, every RPQ query $Q$, and every finite RPQ view $\mathbf{V}$ such that $\mathbf{V}$ determines $Q$ in a monotone way, does there exist a *linear Datalog* program over $\tau$ (at most one IDB/internal predicate occurrence in each rule body) using internal predicates of arity at most $2$ that rewrites $Q$ using $\mathbf{V}$ (i.e., $P(\mathbf{V}(D)) = Q(D)$ for every graph database $D$)?

*(Note: §7 p. 27 also separately mentions the decidability of monotone determinacy for CRPQs and of unrestricted determinacy for RPQs; this target isolates solely the linear binary Datalog expressiveness question.)*

## Why This Matters

- Monotone RPQ determinacy coincides with existence of a Datalog rewriting (Corollary 6.2, p. 19, `ExpSpace`-complete), yet the constructive program $Q_{l,l+1}$ has unbounded arity $|T_{Q,\mathbf{V}}| \cdot N(\mathbf{V}) + 1$ and non-linear recursion.
- Settling whether linear binary Datalog already suffices determines the exact recursion and width complexity of view-based RPQ rewriting — linking graph database query rewriting directly to path-decomposition / bounded-adhesion obstructions in $\neg\mathrm{CSP}(T_{Q,\mathbf{V}})$ on view images of simple paths (Proposition 6.13, p. 26).

## Result Summary

**Answer: DISPROVED (NO).** Linear Datalog with internal predicates of arity at most $2$ (even with equality `=`) does **not** express all monotone rewritings of Regular Path Queries using Regular Path Query views. Full proof in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md).

1. **Counterexample $(\sigma, \mathbf{V}, Q)$:** Over the $5$-letter alphabet $\sigma = \{a, b, c, x_0, y_0\}$, take the $9$ $\varepsilon$-free RPQ views $V_{\alpha 1} = \alpha \mid \alpha\alpha$, $V_{\alpha 2} = \alpha\alpha \mid \alpha\alpha\alpha$ ($\alpha \in \{a, b, c\}$), $V_1 = (a^6)^+(b^6)^+ \mid x_0$, $V_2 = (b^6)^+(c^6)^+ \mid y_0$, $V_3 = (a^6)^+(b \mid b^5)(b^6)^*(c^6)^+$, and the $\varepsilon$-free RPQ query $Q = (a^6)^+(b^6)^+ c^+ \mid a^+(b^6)^+(c^6)^+ \mid (a^6)^+(b \mid b^5)(b^6)^*(c^6)^+ \mid x_0 c_{\not\equiv 0} \mid a_{\not\equiv 0} y_0$ (where $\alpha_{\not\equiv 0} = (\alpha \mid \alpha^2 \mid \alpha^3 \mid \alpha^4 \mid \alpha^5)(\alpha^6)^*$).
2. **Theorem 1 (Monotone determinacy):** An explicit positive (non-linear) binary Datalog program $R$ over $\mathbf{V}$ satisfies $R(\mathbf{V}(D)) = Q(D)$ on every graph database $D$, proving that $\mathbf{V}$ determines $Q$ in a monotone way.
3. **Lemma 2 & Theorem 3 (No linear binary Datalog rewriting):** Unfolding any linear binary Datalog derivation (even with equality `=`, via backward equality propagation) produces a path decomposition of bag size $\le C$ and adhesion $\le 2$ with $\{u_H, v_H\} \subseteq G_s$, which cannot contain a $K_4$-subdivision whose paths $P_a, P_b, P_c$ each have at least $C + 1$ vertices with edges $u_H w$ and $z v_H$. On $\pi_m = a^{6m} b^{6m} c^{6m}$ ($m = \max(C, 2)$, where $V_3(\pi_m) = \emptyset$), assigning $V_1 \mapsto x_0$, $V_2 \mapsto y_0$, and an explicit $U_A / U_C / B_H$ $\pm 1$-shift edge-length assignment constructs a database $D_H$ with $H \subseteq \mathbf{V}(D_H)$ and $(u_H, v_H) \notin Q(D_H)$ whenever $H$ lacks that $K_4$-subdivision, contradicting monotonicity.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/francis-lmcs2015-rpq-linear-datalog/verify.py
```

Verbatim stdout:
```text
EXAMPLE_2_OK words=21
EXAMPLE_3_T_OK total=64 has_6=60 has_5_and_7_only=4
EXAMPLE_3_CLOSURE_OK m_checked=1..20
CLAIM_4_OK ex3_max_classes=5 v1224_max_classes=6
VIEW_12_24_T6_OK states=2 m_checked=1..20
CE_THM1_OK rule4_choices=32 z6_triples=216
CE_THM3_STRATEGY_OK pi2_edges=140 tests=5
LEMMA2_INTERVALS_OK checked=72737
AST_SELF_AUDIT=PASS nodes=5696
ALL_CHECKS_PASSED
```

`verify.py` uses only pure exact-integer arithmetic and imports only `ast` and `sys` (zero floats, division, floor division, exponentiation, modulo, bitwise, or shift operations). It retains all five original checks (Examples 2–3, Claim 4, and $V_1 = \{1,2\}, V_2 = \{2,4\}$) and additionally verifies: (1) Fact B and Rule 4 across all `32` Player-2 choices and all `216` residue triples in $\mathbb{Z}_6^3$ (`CE_THM1_OK`); (2) $\mathbf{V}(\pi_2)$ ($37$ nodes, $140$ edges, $V_3(\pi_2) = \emptyset$), positive control, and the $U_A/U_C/B_H$ $\pm 1$-shift strategy across $5$ tests (`CE_THM3_STRATEGY_OK`); and (3) all `72,737` four-tuples of nonempty intervals in $\{1, \dots, 6\}$ for Lemma 2 (`LEMMA2_INTERVALS_OK`).

## Scope and Non-Claims

- **Disproved:** Exhibits a $5$-letter alphabet $\sigma$, $9$-view $\varepsilon$-free RPQ view $\mathbf{V}$, and $\varepsilon$-free RPQ query $Q$ such that $\mathbf{V}$ monotonically determines $Q$ (via positive non-linear binary Datalog), yet no linear Datalog program over $\mathbf{V}$ of internal arity at most $2$ (even with equality `=`) rewrites $Q$ using $\mathbf{V}$.
- **Not claimed:** Does **not** determine the minimal alphabet or view size for such a separation, nor whether *non-linear* binary Datalog (arity $\le 2$) or linear Datalog of arity $\ge 3$ suffices for all monotone RPQ rewritings, nor the separate §7 (p. 27) questions on decidability of monotone determinacy for CRPQs and unrestricted determinacy for RPQs.
- This counterexample, target document, and `verify.py` are **not externally peer-reviewed** and **not formalized in Lean 4**.
