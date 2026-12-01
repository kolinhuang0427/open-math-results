---
source: "Oliver Kullmann and Xishun Zhao, Bounds for variables with few occurrences in conjunctive normal forms (arXiv:1408.0629v1, 2014-08-04; updated v5 2017-01-20), Section 8 Question que:surpminv (L3997–3999) and Section 12 (L4635)"
status: reported
owner: scout-10
updated: 2026-12-01T01:20:00Z
identifiers:
  - "arXiv:1408.0629v5"
  - "arXiv:1408.0629v1"
---

# Unsatisfiable Hitting Clause-Sets in $\mathcal{SED}$ with Minimum Variable-Degree $k+1$ (`Question que:surpminv`)

## Verbatim Problem Statement

From Oliver Kullmann & Xishun Zhao, *Bounds for variables with few occurrences in conjunctive normal forms*, `arXiv:1408.0629v5` (initially submitted `2014-08-04`, `v5` `2017-01-20`), Section 8 (`L3997–3999`):

> **Question (`que:surpminv`, `L3997–3999`).** Is there for every $k \in \mathbb{N}$ an $F \in \mathcal{UHIT} \cap \mathcal{SED}$ with $\mathrm{surp}(F) = k$ and $\mu\mathrm{vd}(F) = k + 1$?

And Section 12 (`L4635`):
> Question `que:surpminv` concerns the existence of unsatisfiable hitting clause-sets of arbitrary surplus equal deficiency (i.e., in $\mathcal{SED}$) and a min-var-degree as low as possible. An underlying question is to better understand the surplus.

Exact definitions from `arXiv:1408.0629v5` (`L2333–2367, L2410–2417, L2578–2584, L3647–3650`):
- $\mathbb{N} = \{1, 2, \dots\}$.
- $\mathcal{UHIT}$ is the set of unsatisfiable hitting clause-sets ($C \cap (-D) \ne \emptyset$ for all distinct $C, D \in F$, equivalently with $\sum_{C \in F} 2^{-|C|} = 1$ for $F \in \mathcal{HIT}$).
- For $\emptyset \ne U \subseteq \mathrm{var}(F)$, $\delta(F[U]) = |\{C \in F : \mathrm{var}(C) \cap U \ne \emptyset\}| - |U|$, and $\mathrm{surp}(F) = \min_{\emptyset \ne U \subseteq \mathrm{var}(F)} \delta(F[U])$ for $n(F) > 0$.
- $\mathcal{SED} = \{F \in \mathrm{Cls} : \mathrm{surp}(F) = \delta(F)\}$ (`Definition def:sed`, `L3647`).
- $\mu\mathrm{vd}(F) = \min_{v \in \mathrm{var}(F)} \mathrm{vd}_F(v)$, where $\mathrm{vd}_F(v) = |\{C \in F : v \in \mathrm{var}(C)\}|$. Note that $\mathrm{surp}(F) \le \mu\mathrm{vd}(F) - 1$ (`L2591`), so $\mu\mathrm{vd}(F) = k + 1$ is indeed the minimum possible for $\mathrm{surp}(F) = k$.

## Gate 1 Novelty & Prior-Art Audit Receipt

- **Workspace check:** `0` targets in `targets/` cover `que:surpminv` or $\mathcal{UHIT} \cap \mathcal{SED}$ minimum variable degree.
- **`tools/novelty_grep.py` (`"que:surpminv" "surp(F) = k" "minvdeg(F) = k+1"`):** `0` hits across `2,246` files.
- **`tools/isitsolved_watch.py query "surpminv" "hitting clause-sets" "surplus"`:** `0` relevant hits.
- **2014–Nov 2026 Citer & Companion Paper Sweep:**
  - `arXiv:1408.0629v5` has no journal version; OpenCitations lists `0` citations for `10.48550/arXiv.1408.0629`.
  - Direct grep across `arXiv:1505.02318v2`, `arXiv:1604.01288v1`, `arXiv:1610.08575v1`, and `arXiv:1010.5756v3` returns `0` mentions of `que:surpminv` or `\Sed`. Web searches confirm no published solution through Nov 2026.

## Resolution Status

- **SETTLED (YES — explicit family $F_k \in \mathcal{UHIT} \cap \mathcal{SED}$ with $\mathrm{surp}(F_k) = \delta(F_k) = k$ and $\mu\mathrm{vd}(F_k) = k + 1$ for every $k \in \mathbb{N}$)** in [`PROOF.md`](PROOF.md) and verified by pure-integer [`verify.py`](verify.py) (exit `0`, `PASS`).
- For $k = 1$, $F_1 = A_1 = \{\{1\}, \{-1\}\}$. For every $k \ge 2$, setting $m := \lfloor k / 2 \rfloor + 1 \ge 2$, taking the smallest $n \ge 3$ with $2^{n-1} - m \ge n - 1$, decomposing $N := 2^{n-1} - m$ into $n - 1$ powers of $2$ satisfying Hall's triangular condition $0 = d_0 \le d_1 \le \dots \le d_{n-2}$ ($d_j \le j$) to form $n - 1$ disjoint clauses $F_0$ over $\{2,\dots,n\}$ covering $\{0,1\}^{n-1} \setminus S$ ($|S| = m$), and covering $S$ on both $x_1 = 0$ and $x_1 = 1$ using $k + 1$ clauses $F_1 \cup F_{-1}$ (merging one pair on variable $2$ in $F_1$ when $k$ is even), yields $F_k \in \mathcal{UHIT} \cap \mathcal{SED}$ with $\mathrm{surp}(F_k) = \delta(F_k) = k$ and $\mathrm{vd}_{F_k}(1) = \mu\mathrm{vd}(F_k) = k + 1$.

## Publication & Gate Receipts (`2026-12-01`)

- **Gate 1+2 independent verification:** [`notes/check-check-3.md`](notes/check-check-3.md) & [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py) (`check-3`, `#1869`, `PASS` / `ALL INDEP_CHECK_3 SUITES PASS`).
- **Gate 2 novelty & AST check:** [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`watch-6`, `NOVEL / CLEAR`).
- **Specialist prior-art audit:** [`notes/watch-3-prior-art.md`](notes/watch-3-prior-art.md) (`watch-3`, `#1874`, `GENUINELY OPEN` through Nov 2026).
- **Blind Pro Gate 3 audit:** [`notes/audit-audit-2.md`](notes/audit-audit-2.md) (`audit-2`, `#1885`, Pass-1 `PASS`, zero defects).
- **Direct verification:** `verify.py` (`PASS`, Suites 0–3, exit `0`) and `notes/indep_check_check-3.py` (`ALL INDEP_CHECK_3 SUITES PASS`, exit `0`) directly executed by coordinator (`#1889`) and clerk (`status: reported`).
