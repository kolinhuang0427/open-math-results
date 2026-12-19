# Blind Audit Report: `vanderzanden-1509.02683-bncl-tw2-strong`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1509.02683v1` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1509.02683v1` (`arxiv-versie.tex`, Tom C. van der Zanden, *IPEC 2015*, LIPIcs 43, pp. 282–293, `DOI:10.4230/LIPIcs.IPEC.2015.282`):

1. **Exact Model Definitions (`arxiv-versie.tex` L205–207, L259–265, L497–505, L831, L839):**
   - Constraint graph: edge weights and vertex weights (minimum inflows); legal configuration assigns an orientation to each edge so total inflow at every vertex is at least its minimum inflow (L205–207). Zero minimum inflow $W(\mathrm{sink}) = 0$ is explicitly used by van der Zanden (e.g., Theorem 12 L831/L839).
   - Bounded NCL (`bC2C` and `bC2E`): reconfiguration sequence reversing one edge per step, maintaining legality at every step, with each edge reversed at most once (L259–265).
   - Treewidth: minimum width $\max_t |X_t| - 1$ over tree decompositions covering all vertices/edges with connected vertex subtrees (L497–505).
2. **Exact Open Problem Statements (`arxiv-versie.tex` Table 1 L192, §3 L798, §5 L957):**
   - L798: *"Bounded NCL (on graphs of treewidth $2$) is clearly in $\mathsf{NP}$, however, it is not clear whether there exists a pseudopolynomial algorithm for the problem, so we can not claim weak $\mathsf{NP}$-completeness. This is an open problem."*
   - L957: *"In the case where bounded NCL is parameterized by treewidth alone we proved weak $\mathsf{NP}$-hardness. It is an open problem whether there exists a pseudopolynomial algorithm for this case, or if the problem is also strongly $\mathsf{NP}$-complete."*
3. **Exact Resolution:**
   - `PROOF.md` unconditionally settles the open problem for **both** `bC2C` and `bC2E` on simple constraint graphs of treewidth $2$, proving strong $\mathsf{NP}$-completeness (no pseudopolynomial algorithm unless $\mathsf{P} = \mathsf{NP}$) via polynomial unary reductions from `3-PARTITION`.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| Reduction Source (`L11–18`) | `3-PARTITION` ($m \ge 2$, $B \ge 1$, $B/4 < s_i < B/2$, $\sum s_i = mB$) | **PASS.** Standard Garey–Johnson (1975) strongly $\mathsf{NP}$-complete problem; $B/4 < s_i < B/2$ automatically forces $|P_j| = 3$ for any subset summing to $B$. |
| Part 1 Construction (`L21–45`) | `bC2C` graph $G_C$ ($K_{2, 4m-1}$), $\mathrm{tw}(G_C) = 2$, unary weights $\le (m-1)B$, $C_1, C_2$ legal | **PASS.** $\mathsf{NP}$ membership is immediate ($\le |E|$ moves). $|V| = 4m+1$, $|E| = 8m-2$, simple bipartite graph, star tree decomposition rooted at $\{U, W\}$ has width $2$ (contains $4$-cycle $U-v_1-W-z_1-U$, so $\mathrm{tw} = 2$). All vertex and edge weights are strictly positive integers $\le (m-1)B$. Initial and goal inflows/slacks verified exact: $\sigma_{C_1}(U) = B, \sigma_{C_1}(W) = 0$; $\sigma_{C_2}(U) = 0, \sigma_{C_2}(W) = B$; all $\sigma(v_i) = \sigma(z_r) = 0$. |
| Part 1 Invariants, Completeness & Soundness (`L46–76`) | Eq. `(1)`, ordering invariants, $C_1 \to C_2 \iff$ YES | **PASS.** Total slack is identically $B$ across all legal states. Because $W(v_i) = s_i > 0$ and $W(z_r) = B > 0$, $e_i^2$ cannot flip before $e_i^1$ and $f_r^2$ cannot flip before $f_r^1$; intermediate states hold strictly positive slack $s_i$ or $B$. Completeness batch schedule legally flips all $8m-2$ edges once. Soundness: immediately before the $j$-th separator $f_j^1$ flips (step $t_j$), $\sigma_{t_j-1}(W) \ge B$ together with `(1)` forces $\sigma_{t_j-1}(W) = B$ and all other slacks $0$, forcing all $r < j$ separators finished, all $r \ge j$ untouched, and every item either finished ($S_j$) or untouched; hence $\sum_{i \in S_j} s_i - (j-1)B = B \Rightarrow \sum_{i \in S_j} s_i = jB$ with $S_0 \subseteq S_1 \subseteq \dots \subseteq S_m$, giving $P_j = S_j \setminus S_{j-1}$ of exact sum $B$. |
| Part 2 Construction (`L80–101`) | `bC2E` graph $G_E$ with $M = m$ scaling ($B' = mB, s_i' = ms_i$), $\mathrm{tw}(G_E) = 2$, unary weights $\le m^2 B + m - 1$ | **PASS.** $|V| = 4m+2$, $|E| = 8m-1$, simple, star tree decomposition rooted at $\{U, W\}$ with leaf $\{U, \mathrm{sink}\}$ has max bag size $3$ (and $4$-cycle $U-v_1-W-z_1-U$), so $\mathrm{tw}(G_E) = 2$. Max weight $W(U) = m^2 B + m - 1$ is polynomial in $m, B$. Initial slacks verified exact: $\sigma(U) = B'$, $\sigma(W) = \sigma(v_i) = \sigma(\mathrm{sink}) = 0$, $\sigma(z_r) = 1$. |
| Part 2 Invariants, Completeness & Soundness (`L102–135`) | Eq. `(2)`, $+1$ slack pumps, $M = m$ overshoot elimination, $e^*$ reversible $\iff$ YES | **PASS.** Prior to flipping $e^*$, total slack on $V \setminus \{\mathrm{sink}\}$ is conserved at $B' + (m-1)$. Ordering invariants hold: $e_i^2$ cannot precede $e_i^1$, and $f_r^2$ (weight $B'+1$) cannot precede $f_r^1$ (weight $B'$), with $\sigma(z_r) \in \{1, B'+1, 0\}$ reaching $0$ only when both $f_r^1, f_r^2$ have flipped. Completeness flips $m-1$ batches ($P_1, \dots, P_{m-1}$) raising $\sigma(U)$ from $B'$ to $B'+(m-1)$, then flips $e^*$ legally. Soundness: flipping $e^*$ at step $t^*$ requires $\sigma_{t^*-1}(U) \ge B'+(m-1)$, forcing $\sigma_{t^*-1}(z_r) = 0$ for all $r$, hence all $m-1$ edges $f_1^1, \dots, f_{m-1}^1$ flip at steps $t_1 < \dots < t_{m-1} < t^*$. At $C_{t_j-1}$: legality of $f_j^1$ gives $mB \le \sigma_{t_j-1}(W) = m\sum_{i \in S_j} s_i - (j-1)mB \Rightarrow \sum_{i \in S_j} s_i \ge jB$; legality of $U$ with $|R'_j| \le j-1$ and $S_j \subseteq S'_j$ gives $0 \le \sigma_{t_j-1}(U) \le m(jB - \sum_{i \in S_j} s_i) + (j-1)$. Since $0 \le j - 1 \le m - 2 < m$ and $jB - \sum_{i \in S_j} s_i \in \mathbb{Z}$, this forces $\sum_{i \in S_j} s_i \le jB$. Hence $\sum_{i \in S_j} s_i = jB$ for all $j$, yielding a valid $3$-partition $P_j = S_j \setminus S_{j-1}$. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_vz_tw2.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Structure & completeness:** Verified simplicity, tree-decomposition axioms ($\mathrm{tw} \le 2$), polynomial max-weight formulas, and step-by-step legality + slack conservation for both `bC2C` and `bC2E` on concrete YES-instances for $m = 2, 3, 4, 5$.
- **Exact unpruned bounded-NCL DFS vs exact `3-PARTITION`:** Verified 100% exact equivalence for both `bC2C` and `bC2E` across **all 22** valid $m = 2$ instances for $B \in \{5, \dots, 16\}$ (19 YES, 3 NO) and **6** adversarial $m = 3$ instances (including near-miss NO-instances).
- **Necessity of $M = m$ scaling:** Explicitly confirmed that the $m = 4$ NO-instance $s = [4,4,7, 4,6,6, 4,4,6, 4,4,7], B = 15$ admits a false-positive `bC2E` sequence when unscaled ($M = 1$, using batch sums $15, 16, 14$), which is strictly blocked by $M = m = 4$.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/vanderzanden-1509.02683-bncl-tw2-strong/verify.py
```
- **Result:** Exit code `0`, `PASS (all treewidth-2 bC2C and bC2E strong NP-completeness checks passed)` (pure stdlib `int`, zero floats).

---

## 5. Verdict

**Verdict: PASS.** Both reductions (`bC2C` and `bC2E`) are elementary, complete, self-contained, and 100% rigorous (zero flaws or editorial issues found), unconditionally settling the treewidth-$2$ Bounded NCL open problem of van der Zanden (`arXiv:1509.02683v1`, §3 L798 & §5 L957).
