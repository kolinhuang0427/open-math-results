# Blind Audit Report: `fmnv-1405.2424-split-interval-ld-id-md`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1405.2424v3` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1405.2424v3` (`Idperfectgraph-algo.tex`, Florent Foucaud, George B. Mertzios, Reza Naserasr, Aline Parreau, and Petru Valicov, *"Identification, location-domination and metric dimension on interval and permutation graphs. II. Algorithms and complexity"*, *WG 2015* / *Algorithmica* **78**(3):914–944, 2017):

1. **Exact Definitions (`Idperfectgraph-algo.tex` L87–125):**
   - `Locating-Dominating Set` (`LD`), `Open Locating-Dominating Set` (`OLD`), and `Metric Dimension` (`MD`) match `PROOF.md` L10–14 verbatim.
2. **Exact Open Question (`Idperfectgraph-algo.tex` §Conclusion L1407–1409):**
   - *"Similarly, it could be interesting to determine their complexity for graphs that are both split graphs and interval graphs, or split graphs and permutation graphs."*
3. **Exact Settlement & Honest Scope Exclusions:**
   - Theorem 1 proves $\mathsf{NP}$-completeness of **`LD`**, **`OLD`**, and **`MD`** simultaneously on **diameter-$2$ graphs that are both split graphs and interval graphs** (with an explicit pairwise-distinct-endpoint closed integer interval representation), via a single self-contained reduction from `Minimum Vertex Cover` (Karp 1972) through $\Phi_H$.
   - `TARGET.md` L39–44 and `PROOF.md` L266–269 honestly exclude `Identifying Code` (`ID`, forbidden by true twins), `split ∩ permutation`, `interval ∩ permutation` (retracted in `1405.2424v3` L1406–1407), unit interval, and bipartite permutation graphs.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1 Lemma 1 (`L32–56`) | Point-and-cut system $G(\mathcal{S})$ is split, interval with pairwise-distinct integer endpoints, and diameter $2$ when $u_0 \in K$ satisfies $x_{u_0} \le \min X, y_{u_0} \le \min Y$ | **PASS.** Verified exact interval coordinates `I(u)`, `I(\ell_c)`, `I(r_d)`: all `I(u)` contain $0$, all `I(\ell_c) \subseteq (-\infty, -18]` are pairwise $\ge 9$ apart, all `I(r_d) \subseteq [18, +\infty)` are pairwise $\ge 9$ apart, and $I(u) \cap I(\ell_c) \neq \emptyset \iff x_u \le c$ (symmetrically $I(r_d)$). Verified lexicographic endpoint perturbation $(l(v), 0, v) < (r(w), 1, w)$ preserves all closed-interval intersections while yielding $2|V|$ strictly distinct endpoints. Verified universal $u_0 = (8, 8)$ + independent $L \cup R$ gives exact diameter $2$. |
| §2 Construction (`L59–115`) | Construction of $G(\Phi_H)$: $Q_1$ (variable & clause gadgets), $Q_2, Q_4$ (gap twins), boundary twins $T_X^{\mathrm{last}}, T_Y^{\mathrm{last}}$, locked staircase $\mathrm{ST}_{\mathrm{raw}}$ | **PASS.** Verified every forced-cut cell $(i_x, i_y)$: all gadget pairs in $Q_1$ lie in pairwise distinct forced cells with $i_y - i_x \ge 3$; all $\mathrm{TX}_k$ have $i_y - i_x \ge 8$; all $\mathrm{TY}_r$ have $i_x - i_y \ge 3$; $T_X^{\mathrm{last}}, T_Y^{\mathrm{last}}$ have $|i_y - i_x| = F \ge 5$; and $\mathrm{ST}_{\mathrm{raw}}$ has $|i_y - i_x| \le 1$. Verified $O(n + m)$ vertex count and exact separation properties of every pair $a_{i,s}, b_{i,s}$, $P_{j,r}$, and $Q_{j,s}$. |
| §3 Lemma 2 (`L120–145`) | Locked Staircase Forcing: $|S_L \cap F_x| + |S_R \cap F_y| + |D| \ge 2F$, strictly $\ge 2F + 1$ when $r + s \ge 1$ | **PASS.** Verified maximal inactive runs $[a, b]$ are disjoint and contain zero cuts of $X_{\mathrm{nf}} \cup Y_{\mathrm{nf}}$ inside $(x_t, x_{t+1})$. Verified row/column lower bounds $\sum_j |D_C \cap \mathrm{row}_j| \ge 2 r_C$, $\sum_j |D_C \cap \mathrm{col}_j| \ge 2 s_C \implies |D_C| \ge r_C + s_C$, and verified all three contradiction cases at $p = \min(M_x \cup M_y)$ (Cases 1–2 overflow col/row $p + 1$; Case 3 forces $(x_{p+2}, y_{p+1})$ and $(x_{p+1}, y_{p+2})$ to both survive inside the same merged cell at $p + 1 \in M_x \cap M_y$). |
| §3 Lemma 3 (`L149–190`) | Soundness & double-buy immunity: every `LD`, `OLD`, or `MD` set $S$ of $G(\Phi_H)$ has $|S| \ge \mathrm{BASE}(\Phi_H) + 4n_H + m_H + \tau(H)$ | **PASS.** Step 1: every true-twin pair in $\mathcal{T}$ must hit $S_K$ under `LD`, `OLD`, and `MD` (using $\mathrm{diam}(G) = 2$). Step 2: every pair in $K \setminus S_K$ must be separated by $S_L \cup S_R$. Step 3: verified pairwise disjointness of $S_{\mathrm{st}}$, $S_v^{\mathrm{blk}}$ ($v \in V_H$), and $S_{C_e}^{\mathrm{cl}}$ ($e \in E_H$); verified $|S_w^{\mathrm{var}}| \ge 2$ when $|S_R \cap \{F_w, T_w\}| \in \{0, 2\}$ and $|S_C^{\mathrm{cl}}| \ge 2$ when $h(\ell_0), h(\ell_1) \notin S_R$; verified every subcase of $|S_v^{\mathrm{blk}}| \ge 4 + \mathbf{1}_{v \in C_0}$ (including arbitrary double-buying on $x_v$ or $z_v$!) and $|S_{C_e}^{\mathrm{cl}}| \ge 1 + \mathbf{1}_{e \cap C_0 = \emptyset}$, giving $|C_0| + |U| \ge \tau(H)$ and the exact lower bound. |
| §4 Lemma 4 & §5 Theorem 1 (`L195–249`) | Completeness: $S(\sigma)$ is simultaneously a valid `OLD` (hence `LD` and `MD`) set of size $\mathrm{BASE}(\Phi_H) + 4n_H + m_H + \tau(H)$ | **PASS.** Verified $\mathrm{diam} = 2 \implies \mathrm{OLD} \subseteq \mathrm{LD} \subseteq \mathrm{MD}$, exact count $|S(\sigma)| = \mathrm{BASE}(\Phi_H) + 4n_H + m_H + \tau(H)$, and all 5 open-neighborhood separation checks (`L207–240`). *(Two tiny non-blocking exposition nits at `L226–228`: (i) the case split `c in X_{Q_1}` vs `t >= q_x` omits the boundary $c = \max X_{Q_1} = f_{q_x - 1}^x$ when $c' \ge f_{q_x}^x$, where the diagonal twin $(\ell_{q_x}, \ell_{q_x}) \in S_K$ separates $\ell_c$ from $\ell_{c'}$ cleanly — write $c < \max X_{Q_1}$ vs $t \ge q_x - 1$, and symmetrically $d < \max Y_{Q_1}$ vs $s \ge q_y - 1$ at `L228`; (ii) the parenthetical at `L227` says "$t + 1 \ge q_x + 1$ is inactive, $\ell_{t+1} = 10t + 10$", whereas $t + 1 \in \{M_0, \dots, M_0 + n - 1\}$ is active in $A$ with $\ell_{t+1} = 10(t+1) + 8$, which still satisfies $f_t^x < \ell_{t+1} \le f_{t+1}^x \le c'$ identically.)* |

---

## 3. Independent Exact Zero-Float & SAT Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_fmnv1405.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int` + `pysat.solvers.Cadical195` + Totalizer cardinality encoding):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT & SAT CHECKS PASSED.`).
- **Lemma 2 (Locked Staircase):** Exhaustive `Cadical195` SAT over all `15/15` configurations for $F \in \{1, 2, 3, 4\}$ and all active subsets $A \subseteq \{1, \dots, F - 1\}$ (giving all non-forced cuts for free!): `UNSAT(<= 2F - 1)` AND strict `UNSAT(<= 2F with r + s >= 1)`.
- **Full End-to-End $G(\Phi_H)$ + Exact Double-Buy-Free Soundness across `K2, P3, C3, P4, K13, C4`** (up to $|V(G)| = 1{,}087$, $F = 115$, $\mathrm{BASE} = 449$):
  - Verified exact split partition, exact pairwise-distinct-endpoint closed integer interval model against all $\binom{|V|}{2}$ pairs, and exact diameter $2$.
  - Verified raw `OLD`, raw `LD`, and raw `MD` completeness witnesses directly on all $|V|$ vertices.
  - Verified zero-assumption `Cadical195` SAT soundness on $Q_1$ (all forced cuts free, all non-forced cuts and point deletions completely free including arbitrary double-buying): exact `UNSAT(4n_H + m_H + tau(H) - 1)` and `SAT(4n_H + m_H + tau(H))` across all `6/6` graphs!

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected `targets/fmnv-1405.2424-split-interval-ld-id-md/verify.py` (AST-verified `0` floats, `0` `ast.Div`) and ran all 5 stages under `.venv/bin/python -B -W error -u`:
- **Stages 1–3 (`task-1087`):** `PASS` (30 Lemma-2 configs, 8 Stage-2 instances up to $N = 548$, 3 Stage-3 zero-prefix UNSAT cores).
- **Stage 4 (`task-1095` & `task-1104`):** Under heavy VM contention (`loadavg ~45`), Stage 4's multi-threaded CP-SAT (`verify.py` L529) timed out after 10 minutes (`LD` alone finished in `213s` single-threaded). Running the exact same Stage 4 clauses on $t_N = 36$ via `pysat.Cadical195` (`task-1104`) finished in `27s` total and certified exact optima `LD = 17`, `OLD = 18`, `MD = 17` (`verify_graph_sol == True` for all 3).
- **Stage 5 (`task-1110`, verbatim lines 538–633 of `verify.py`):** Exit code `0`, `ALL CHECKS PASSED` (`3^{2n_H}` exhaustive double-buy immunity across `K2, P3, C3, C4, K13, K4`, full $G(\Phi_H)$ witnesses on `K2, P3, C3`, and explicit double-buy `{F_1, T_1}` regression on $G(\Phi_{P_3})$ at $N = 777$, size `338 == OPT`).

---

## 5. Verdict

**Verdict: PASS.** Completely self-contained, mathematically airtight, and thoroughly verified (zero math flaws; 2 tiny harmless case-boundary wording nits at `PROOF.md` L226–228 noted above), unconditionally proving $\mathsf{NP}$-completeness of `Locating-Dominating Set`, `Open Locating-Dominating Set`, and `Metric Dimension` on diameter-$2$ split $\cap$ interval graphs and resolving the split $\cap$ interval open question of Foucaud, Mertzios, Naserasr, Parreau, and Valicov (`arXiv:1405.2424v3` / *Algorithmica* 2017, §Conclusion L1407–1409).
