# Blind Audit Report: `gjw-1410.5191-mcpp-odd`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1410.5191v3` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1410.5191v3` (`main.tex`, Gregory Gutin, Mark Jones, Magnus Wahlström, *"Structural Parameterizations of the Mixed Chinese Postman Problem"*, *SIAM J. Discrete Math.* 30(4):2177–2205, 2016):

1. **Exact Definitions (`main.tex` L94–106):**
   - **Simple mixed graph (`L94` footnote):** no self-loops and at most one arc or edge between any unordered pair of vertices.
   - **Strongly connected (`L94`):** directed walk between every ordered pair traversing arcs forward and edges in either direction.
   - **Unweighted `MCPP` (`L101–106`, `L125`):** minimum-length closed walk traversing every edge and arc at least once ($w \equiv 1$).
   - **Even / non-even vertices (`L1041–1043`):** a vertex $v$ is *even* if $\deg_E(v) + \deg_A^+(v) + \deg_A^-(v)$ is even.
2. **Exact Open Problem (`main.tex` §6 Discussion L1041–1043):**
   - *"We call a vertex $v$ of $G$ even if the total number of arcs and edges incident to $v$ is even. Another parameterization of MCPP in [van Bevern et al.] is motivated by the fact that if each vertex of $G$ is even, then MCPP is polynomial-time solvable [Edmonds & Johnson 1973]. van Bevern et al. ask whether MCPP parameterized by the number of non-even vertices is FPT."* (Originally posed by van Bevern–Niedermeier–Sorge–Weller 2014/2015, reaffirmed open at *Rolf Fest* July 21, 2026, Open Question 6 asking whether `MCPP` is in $\mathsf{XP}$ or $\mathsf{FPT}$ w.r.t. the number of odd-degree vertices.)
3. **Exact Settlement & Scope Honesty:**
   - Theorem 1 & Corollary 2 prove unweighted (and hence weighted) `MCPP` is $\mathsf{NP}$-complete on simple, strongly connected mixed graphs of maximum total degree $8$ with **exactly $k$ non-even vertices**, for every fixed even $k \ge 2$ — proving $\mathsf{para\text{-}NP}$-completeness and ruling out both $\mathsf{FPT}$ and $\mathsf{XP}$ unless $\mathsf{P} = \mathsf{NP}$, yielding a sharp dichotomy ($k = 0 \in \mathsf{P}$ vs. every fixed even $k \ge 2$ $\mathsf{NP}$-complete).
   - `PROOF.md` §4 honestly notes that planar `MCPP` and max-degree-$3$ `MCPP` parameterized by $k$ remain open.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1 Lemma 1 (`L36–52`) | Circulation equivalence and $\mathsf{NP}$ membership ($f_e + g_e, z_a \le |E| + |A| + 1$) + exact extra-cost formula $\phi(y_e)$ | **PASS.** Directed Eulerian circuit equivalence via weak connectivity (from strong connectivity + coverage) and zero divergence is exact. DAG path decomposition of excess multigraph $H_{\mathrm{ex}}$ into at most $|E| + |A|$ simple paths yields polynomial certificate bit-length. Exact lower bound $f_e + g_e - 1 \ge \phi(y_e)$ is sharp for every $y_e \in \mathbb{Z}$. |
| §1 Lemma 2 (`L54–63`) | Subdivision equivalence: replacing weight-$w$ arcs/edges by length-$w$ paths preserves strong connectivity, $S(\widetilde{G}) = S(G)$, $W_{\mathrm{base}}$, and $\Delta_{\min}$ | **PASS.** Every fresh internal vertex has total degree $2$; flow conservation along subdivided arcs/edges forces constant $z_a$ / constant net flow $y_e$, giving exact equality $\Delta_{\min}(\widetilde{G}) = \Delta_{\min}(G)$. |
| §2–3 Construction & Lemma 3 (`L69–140`) | $\widetilde{G}_{\varphi, k}$ is simple, strongly connected, $|S(\widetilde{G}_{\varphi, k})| = k$, $\Delta = 8$, exact size counts & polynomial size | **PASS.** Verified simplicity: every heavy arc/edge is subdivided with $M_k - 1 = B_k \ge 3$ fresh internal vertices (avoiding any collision with light arcs $(b_{j,r}, a_{j,r})$), every slot light arc has a unique fresh endpoint and distinct unordered endpoints (even for $q_i = 1$ since $v_{i-1} \neq v_i$), and each light leaf edge has a fresh degree-$1$ endpoint $u_2^{(r)}$. Checked strong connectivity, all 13 rows of the degree/parity table (`L121–137`), and all closed-form vertex/arc/edge counts (`L109–111`). |
| §3 Lemma 4 (Completeness, `L143–172`) | $\varphi$ satisfiable $\implies$ valid closed walk on $\widetilde{G}_{\varphi, k}$ of exact weight $W_{\varphi, k} = |\widetilde{E}| + |\widetilde{A}| + B_k$ | **PASS.** Checked flow conservation at every single vertex type ($s, t, v_i, w_s, u_1, u_2, c_j, c'_j, a_{j,r}, b_{j,r}, u_1^{(r)}, u_2^{(r)}$) across all 3 literal cases ($r = r^*(j)$, other true literal, false literal) and checked exact extra cost $3Q + p = B_k$. |
| §3 Lemma 5 (Soundness, `L176–210`) | Closed walk of weight $\le W_{\varphi, k}$ $\implies$ $\varphi$ satisfiable | **PASS.** Step 1: $M_k = B_k + 1 > B_k$ forces $z_a = 1$ on $A_{\mathrm{heavy}}$ and $y_e \in \{-1, +1\}$ on $E_{\mathrm{heavy}}$, hence net flow $1 + y_e \in \{0, 2\}$ on every $\mathrm{DA}(u, v)$. Step 2: degree-$1$ leaves $u_2^{(r)}$ force $y_{e_r} = 0$ and extra cost $\ge 1$ each, leaving $\sum_{a \in A_{\mathrm{light}}}(z_a - 1) \le B_0 = 3Q$. Step 3: reducing flow conservation mod $2$ forces $J = \{a \in A_{\mathrm{light}} : z_a \text{ even}\}$ to satisfy $\deg_J(v) \equiv \deg_G(v) - \deg_{E_{\mathrm{light}}}(v) \pmod 2$, i.e., $J$ is an $\{s, t\}$-join in $H_{\mathrm{light}}$; every $\{s, t\}$-path in the diamond chain has length $3Q = B_0$, forcing $J = P$ (exactly one branch $P_i^* \in \{P_i^T, P_i^F\}$ per variable with $z_a = 2$ on $P$ and $z_a = 1$ outside $P$). Step 4: at $c_j$, inflow $2$ forces $d_1 + d_2 + d_3 = 1$, picking unique $r^*$ with $d_{r^*} = 1$; at $b_{j, r^*}$, heavy net inflow $2 + 2 f_{r^*} + 2 \ge 4$ forces both outgoing light arcs to carry flow $2$, hence $\ell_{j, r^*}$ is true under $\tau$ (handles repeated literals cleanly via dedicated slots). |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_gjw1410.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Lemma 3 & Lemma 4 (across 5 SAT/UNSAT formulas $\times$ $k \in \{2, 4, 6\}$ = 15 literal subdivided graphs $\widetilde{G}_{\varphi, k}$):** Independently verified strict simplicity, strong connectivity, exact odd-vertex set $|S| = k$, exact $\Delta = 8$, exact closed-form size counts, and extracted **explicit single Eulerian closed walks** on $\widetilde{G}_{\varphi, k}$ via Hierholzer's algorithm of exact length $W_{\varphi, k}$ covering every edge and arc.
- **Lemma 5 (Zero-Assumption Exact Soundness):** On $m = 2$ SAT & UNSAT formulas for $k \in \{2, 4\}$, exhaustively enumerated **all $5{,}184$ balanced heavy-edge orientations** and ran exact pure-integer shortest-augmenting-path min-cost flow on $A_{\mathrm{light}}$ (making zero assumptions about Steps 3–4), confirming exact $\Delta_{\min} = B_k + 1 > B_k$ on UNSAT (`10 > 9` at $k=2$, `11 > 10` at $k=4$) and exact $\Delta_{\min} = B_k$ on SAT (`15 = 15`, `16 = 16`, `12 = 12`, `13 = 13`).

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/gjw-1410.5191-mcpp-odd/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats and zero `ast.Div`; checks 12 adversarial + 20 random 3-SAT instances across $k \in \{2, 4, 6\}$, explicit Hierholzer Eulerian walks on $\widetilde{G}_{\varphi, k}$, zero-assumption exact pure-integer backtracking on $G_{\varphi, k}$, and direct soundness on the literal 517-vertex unweighted simple graph $\widetilde{G}_{\varphi, 2}$).

---

## 5. Verdict

**Verdict: PASS.** The proof is completely rigorous, self-contained, and elementary (zero flaws and zero typos), unconditionally establishing $\mathsf{NP}$-completeness of unweighted simple `MCPP` for every fixed even $k \ge 2$ non-even vertices and completing the parameterized complexity dichotomy ($k = 0 \in \mathsf{P}$ vs. $k \ge 2$ $\mathsf{para\text{-}NP}$-complete) for the open problem of van Bevern et al. (2015) / Gutin–Jones–Wahlström (`arXiv:1410.5191v3` §6 L1043) / *Rolf Fest* (July 2026, Open Question 6).
