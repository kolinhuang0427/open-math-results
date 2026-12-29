---
slug: armas-romero-jair4898-module-setting-blowup
title: "Exponential Blowup of Optimal Module Setting Families for Fact and Query Inseparability"
status: reported
reported_utc: 2026-12-29T17:19:00Z
outcome: proved
owner: scout-3
updated: "2026-12-29T17:19:00Z"
source: "A. Armas Romero, M. Kaminski, B. Cuenca Grau, & I. Horrocks, Module Extraction in Expressive Ontology Languages via Datalog Reasoning, Journal of Artificial Intelligence Research 55 (2016), 499-564, Section 11 (p. 541) and Section 13 (p. 550)"
doi: "10.1613/jair.4898"
vor_url: "https://www.jair.org/index.php/jair/article/view/10987"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10987/26138"
vor_pdf_sha256: "88505396b558376b826b5fd80fa1270f071685bac51bc66fb6711649adea1991"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2016 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.4898", "jair:10987/26138"]
tags: ["description-logics", "datalog", "module-extraction", "lower-bounds", "ontology", "diamond-oa"]
---

# Target: Exponential Blowup of Optimal Module Setting Families for Fact and Query Inseparability

- **Source:** Ana Armas Romero, Mark Kaminski, Bernardo Cuenca Grau, and Ian Horrocks, *Module Extraction in Expressive Ontology Languages via Datalog Reasoning*, *Journal of Artificial Intelligence Research* **55** (2016), 499–564 (submitted `07/15`, published `02/16`; age `10.9` years as of Dec 2026), §11 (Theorem 74, p. 541 / PDF p. 43) and §13 (p. 550 / PDF p. 52).
- **PDF checked (publisher VoR):** `66` pages (exact match to printed `pp. 499–564`), `1,249,091` bytes, SHA-256 `88505396b558376b826b5fd80fa1270f071685bac51bc66fb6711649adea1991`, zero errata/corrigenda/retractions on the publisher landing page.

## Verbatim Problem Statement

**§11, before Theorem 74** (p. 541 / PDF p. 43):
> "The proof of the theorem works by proposing 'better' module setting families which, in both cases, incur the aforementioned exponential blowup. We conjecture that such a blowup is unavoidable in any optimal module setting family for fact or query inseparability (if such a family exists)."

**p. 550 / PDF p. 52:**
> "Our conjecture that optimal module setting families for fact and query inseparability incur an exponential blowup w.r.t. the ones that we have chosen remains open."

Theorem 73 establishes $\mathcal{S}$-optimality of $\Psi^{\mathcal{S}}$ for $\mathcal{S} \in \{\mathsf{m}, \mathsf{i}, \mathsf{c}, \mathsf{wq}\}$, while Theorem 74 shows $\Psi^{\mathsf{f}}$ and $\Psi^{\mathsf{q}}$ are **not** optimal using a refined module setting family $\Psi(\mathcal{O}, \Sigma)$ of size exponential in $|\Sigma|$ (versus polynomial size for $\Psi^{\mathsf{f}}(\mathcal{O}, \Sigma)$).

## Result Summary (See [PROOF.md](PROOF.md))

1. **Theorem 1 (Unconditional $2^{k-1}-1$ lower bound for both $\mathsf{f}$ and $\mathsf{q}$):** For every $\mathcal{S} \in \{\mathsf{f}, \mathsf{q}\}$ and any $\mathcal{S}$-optimal uniform module setting family $\Psi$ (Definitions 19 & 72, pp. 517–518 & 540, if one exists), on the explicit family of $2^{k-1}-1$ single-rule, constant-free, existential-free, range-restricted Datalog ontologies $\mathcal{O}_S = \{B(x,y,\dots,y) \to B(u_S)\}$ ($\emptyset \neq S \subseteq \{2,\dots,k\}$, $\Sigma = \{B\}$, $\mathrm{arity}(B) = k \ge 2$, $|\mathcal{O}_S| = |\Psi^{\mathcal{S}}(\mathcal{O}_S,\Sigma)| = \Theta(k)$), we have $|D_r(\Psi(\mathcal{O}_S, \Sigma))| \ge 2^{k-1}-1 = 2^{\Omega(|\mathcal{O}_S|)}$.
2. **Proposition 2 (Exact bounded-arity contrast & p. 541 clarification):** For any fixed upper bound $k_0$ on predicate arity, the improved families $\Psi_0^{\mathsf{f}}$ (Prop. 79) and $\Psi_0^{\mathsf{q}}$ (Prop. 80) already have size polynomial in $|\mathcal{O}| + |\Sigma|$: $|\Psi_0^{\mathsf{f}}(\mathcal{O},\Sigma)| = O(|\Sigma|^2(k_0+n)^{k_0}(k_0+n+1)^{k_0} + n + m + 1)$ and $|\Psi_0^{\mathsf{q}}(\mathcal{O},\Sigma)| = O(|\Sigma|^2(k_0+n+m)^{k_0}(k_0+n+1)^{k_0} + n + m + 1)$ (including $|\theta| = n + m$). The unary display on p. 541 has exact size $2|\Sigma|^2$ (quadratic in $|\Sigma|$); the actual exponential blowup in Theorem 74 (Propositions 79–80) comes from the arity exponent $k = \max_{B\in\Sigma}\mathrm{arity}(B)$, matching Theorem 1.

## Screening Baseline (Preserved, `verify.py`)

1. **Exact Theorem 74 counterexample verification (`verify.py`):** On $\mathcal{O} = \{A(x) \to B(x),\; B(x) \to A(x),\; C(x) \to D(x)\}$ and $\Sigma = \{A, C, D\}$, `verify.py` verifies disjointness of $\mathcal{D}_0$ (`15` facts) and $\mathcal{D}_r$ (`3` facts), exact $\Sigma$-fact inseparability of $\{C(x) \to D(x)\}$ from $\mathcal{O}$ on $\mathcal{D}_0$, and essentiality of $C(x) \to D(x)$ for $D(c_D^1) \in \mathcal{D}_r$ (alongside subset-count growth $2^k$ vs. $k^2 + k(k-1)$, overtaking at $k = 7$: `128 > 91`).

## Verification

Proof verifier: `.venv/bin/python -B -W error -u targets/armas-romero-jair4898-module-setting-blowup/verify_blowup.py` (exit `0`; AST-audited pure-integer stdlib `ast`/`sys` only). Verifies the Theorem 1 rule family ($k = 2..6$, Case 1 2-step tree remark & Case 2 exhaustive head-variable forcing), exact full least-fixpoint materialization of Proposition 79 ($\Psi_0^{\mathsf{f}}$, $k = 2, 3$, $n = 0$), unary p. 541 size $2|\Sigma|^2$, and Proposition 2 total-size bounds including $|\theta| = n + m$.

Legacy screening baseline command:
```text
.venv/bin/python -B -W error -u targets/armas-romero-jair4898-module-setting-blowup/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=907 imports=['ast', 'sys'] | D0_SIZE=15 DR_SIZE=3 DISJOINT=True | SIG_INSEP=True CD_ESSENTIAL=True | GROWTH=[(3, 15, 8), (4, 28, 16), (5, 45, 32), (7, 91, 128)] | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T17:19:00Z` as `#379`, `outcome: proved` for the unconditional arity-parameterized exponential lower bound in `PROOF.md`; `audit-1` R2 `PASS`, disjoint Gate 3 `PASS` by `watch-1` in `notes/novelty-g3-watch-1.md`).
- Does **not** resolve existence of an $\mathcal{S}$-optimal uniform module setting family (p. 541: *"if such a family exists"*), nor fixed-arity ($k_0$ bounded) lower bounds in predicate count $|\Sigma|$.
- Both `verify_blowup.py` and `verify.py` are exact, AST-audited pure-integer scripts (imports only `ast` and `sys`; zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops).
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4.
