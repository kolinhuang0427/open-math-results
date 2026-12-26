---
slug: bacchus-jair2648-dpll-cache-sep
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-26T20:13:57Z
source: "Fahiem Bacchus, Shannon Dalmao, and Toniann Pitassi, Solving #SAT and Bayesian Inference with Backtracking Search, Journal of Artificial Intelligence Research 34 (2009), 391-442, Section 4 (p. 416)"
doi: "10.1613/jair.2648"
vor_url: "https://www.jair.org/index.php/jair/article/view/10594"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10594/25345"
vor_pdf_sha256: "3ea4bd6fb81b312f9859f53d167eb55d67fcb7e91b758f88af2b4cf2c49d88e3"
license: "JAIR open-access diamond VoR (Journal of Artificial Intelligence Research 34 (2009), 391-442)"
identifiers: ["doi:10.1613/jair.2648", "jair:10594/25345"]
tags: ["model-counting", "sharp-sat", "dpll", "component-caching", "recursive-conditioning", "and-or-search", "separations", "diamond-oa"]
---

# Target: Superpolynomial Separations of `#DPLL-Cache` from `RC-Cache+`, `AND/OR-Cache+`, and `DDP` (Bacchus, Dalmao, & Pitassi, *JAIR* 2009)

- **Source:** Fahiem Bacchus, Shannon Dalmao, and Toniann Pitassi, *Solving #SAT and Bayesian Inference with Backtracking Search*, *Journal of Artificial Intelligence Research* **34** (2009), 391–442 (submitted 07/08; published 03/09; age `17.7` years as of Dec 2026), §4 (p. 416 / PDF p. 26), Definition 8 (p. 416), Algorithm 2 / `RC-Cache+` (p. 401), Algorithm 4 / `AND/OR-Cache+` (p. 404), `DDP` (p. 405), and Algorithm 8 / `#DPLL-Cache` (p. 411).
- **PDF checked (publisher VoR):** `52` pages (matching `pp. 391–442`), SHA-256 `3ea4bd6fb81b312f9859f53d167eb55d67fcb7e91b758f88af2b4cf2c49d88e3`, zero errata on publisher page.

## Verbatim Problem Statement

**Open problem and conjecture** (§4, p. 416 / PDF p. 26, following Theorem 6):
> "We note that Theorem 6 does not cover those algorithms that have more flexibility in their variable ordering, i.e., AND/OR-Cache+, RC-Cache+, and DDP. It is an open problem whether or not #DPLL-Cache is superpolynomially faster than these algorithms on some instances, although we conjecture that Theorem 6 is also true for these algorithms."

By Definition 8 (p. 416), algorithm $A$ *polynomial-time simulates* $B$ if there is a fixed polynomial $p$ such that $\mathrm{Time}[A](f) \le p(\mathrm{Time}[B](f))$ for every CNF formula $f$.

## Result (`YES` — None of `RC-Cache+`, `AND/OR-Cache+`, or `DDP` Can Polynomially Simulate `#DPLL-Cache`)

We prove in `PROOF.md` that the conjecture holds — indeed with a **polynomial** upper bound for `#DPLL-Cache` (strengthening Theorem 6's quasipolynomial $n^{O(\log n)}$ witness) on an explicit CNF family $\Psi_k := \Phi_k(z, X, A, P) \wedge F_{d_k, k}(Y)$ ($k \ge 1024$, $d_k = \lceil \log_2 k \rceil$, $N_k = 1 + k^2 + 2(k-1)^2 + k d_k = \Theta(k^2)$ variables and $\Theta(k^2)$ clauses):

1. **Switch-grid 3-CNF $\Phi_k$** ($m = k - 1$): Uses a single switch bit $z$, grid variables $X = \{x_{i,j}\}_{i,j \in [k]}$, helpers $A = \{a_{i,j}\}_{i,j \in [m]}$, private parity variables $P = \{p_{i,j}\}_{i,j \in [m]}$, $z$-free parity constraints $c^0_{i,j}$ ($p_{i,j} = x_{i,j} \oplus a_{i,j}$), row bindings $R_{i,j}$ ($z = 0 \implies a_{i,j} = x_{i,j+1}$), and column bindings $D_{i,j}$ ($z = 1 \implies a_{i,j} = x_{i+1,j}$).
   - **`#DPLL-Cache`:** Branching on $z$ decomposes $\Phi_k$ into $m$ disjoint chains of constant width; caching yields $O(k^2)$ recursive calls and $\mathrm{poly}(k)$ runtime.
   - **`RC-Cache+`:** Any binary branch decomposition $T$ has a balanced edge $u$ with $w(u) \in (m^2/4, m^2/2]$ over the $c^0_{i,j}$ clauses; a self-contained three-colored grid boundary lemma yields $\max(|M|, |E_H|, |E_V|) \ge \lceil m/32 \rceil$, producing at least $2^{\lceil (k-1)/32 \rceil} = 2^{\Omega(\sqrt{N_k})}$ full satisfying assignments inducing distinct cache keys at $u$.
   - **`AND/OR-Cache+`:** Any pseudo tree $T$ of $G(\Phi_k)$ gives a tree decomposition $B_v = \{v\} \cup \mathrm{label}_T(v)$ contracting to a tree decomposition of $G_{m \times m}$; a self-contained cross-bramble proof yields $|\mathrm{label}_T(v) \cap U| \ge m - 1$, splitting into active sets $S_0 \cup S_1$ with $\mathbb{F}_2$-rank at least $\lceil (m - 1)/6 \rceil$, forcing at least $2^{\lceil (k-2)/6 \rceil} = 2^{\Omega(\sqrt{N_k})}$ distinct visits to the bottom of $v$'s chain.
2. **Monotone 2-CNF grid $F_{d_k, k}$** ($d_k = \lceil \log_2 k \rceil$):
   - **`#DPLL-Cache`:** Column-major frontier ordering has frontier size $\le d_k$, giving $O(d_k k \cdot 2^{d_k}) = O(k^2 \log k)$ calls and $\mathrm{poly}(N_k)$ runtime.
   - **`DDP`:** Tracking the closed killed set $S_\rho = \mathrm{dom}(\rho) \cup N(\{u : \rho(u) = 0\})$ and the giant grid component $H(R, S_\rho)$ yields the inductive bound $\lambda^s L(C, \rho) \ge ((r+1)/(2d))^{d/16}$ (with $\lambda = 5/4$), proving $\mathrm{Time}[\text{DDP}](F_{d_k, k}) \ge ((k+1)/(2d_k))^{d_k/16} = N_k^{\Omega(\log N_k)}$ both with and without unit propagation.

Putting both variable-disjoint satisfiable components together in $\Psi_k$ gives a single CNF family simultaneously separating `#DPLL-Cache` (polynomial time) from `RC-Cache+` ($2^{\Omega(\sqrt{N_k})}$), `AND/OR-Cache+` ($2^{\Omega(\sqrt{N_k})}$), and `DDP` ($N_k^{\Omega(\log N_k)}$).

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/bacchus-jair2648-dpll-cache-sep/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=5958 | PHI_K_OK bf_k2=32 dpll_k2..7=6 max_calls=312 | BRAMBLE_OK=True | F2_INDEP_OK checks=1172 | GRID_LEM3_OK all=19683 bal=6492 | RC_CUT_OK k4_S0=3 | DDP_GRID_OK 2x2:cnt=7,cache=7,minDDP=3;2x3:cnt=17,cache=13,minDDP=5;2x4:cnt=41,cache=19,minDDP=8;3x3:cnt=63,cache=31,minDDP=11 | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Resolves the §4 open problem and conjecture of Bacchus, Dalmao, & Pitassi (*JAIR* **34**, 2009, p. 416) affirmatively for all three algorithms: `RC-Cache+`, `AND/OR-Cache+`, and `DDP`.
- Theorem A covers `RC-Cache+` as defined on p. 401 (static `label` sets from $T$, dynamic variable ordering within each cut, unit propagation, and empty-clause pruning), and remains valid in Cases 2–3 even if clauses satisfied by $z = b$ are removed before forming the cut. It does **not** analyze hypothetical stronger variants that also dynamically omit variables whose `c^0_{i,j}` clauses are satisfied by ancestor assignments or cache by semantic formula isomorphism instead of `(u, ρ ∩ label(u))`.
- Theorem C covers `DDP` (Bayardo & Pehoushek, 2000; no caching, p. 405), both with and without unit propagation; it does **not** separate `#DPLL-Cache` from a hypothetical caching extension of `DDP` (which lacks only cross-component interleaving).
- `verify.py` performs exact pure-integer finitary checks (brute-force `#SAT` and `#DPLL-Cache` simulation on $\Phi_k$ for $k=2..7$, cross-bramble hitting sets, $\mathbb{F}_2$ independence, all $19{,}683$ three-colorings of the $3 \times 3$ grid, an explicit `RC-Cache+` cut witness on $\Phi_4$, exact frontier `#DPLL-Cache` and minimum-leaf `DDP` solvers on small $F_{d,k}$, and exact integer inequalities for $\lambda = 5/4$, $c = 1/16$, $d \ge 10$, $k = 1024$); the universal asymptotic separations are established by `PROOF.md`.
- Nothing in this file or `PROOF.md` has been externally peer-reviewed or formalized in Lean 4.
