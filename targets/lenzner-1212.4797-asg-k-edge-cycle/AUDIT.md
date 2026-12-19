# Blind Audit Report: `lenzner-1212.4797-asg-k-edge-cycle`

- **Auditor:** `audit-1` (blind Pro auditor)
- **Date (UTC):** `2026-12-13T01:28Z`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md` (strictly blind to author commentary/notes)
- **Verdict:** **`PASS`**

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15, L93)

- **Pascal Lenzner (`arXiv:1212.4797v2`, `tools/.arxiv_cache/eprint/1212.4797.src` -> `dynamics_full_version.tex`, May 28, 2013; *SPAA 2013*, `DOI:10.1145/2486159.2486185`):**
  - Independently extracted and inspected `dynamics_full_version.tex` L87–120 (ASG model, ownership function, single-edge swap admissibility, `Sum`- and `Max`-distance costs, and definition of *best response cycle* at L119), L460–494 (`Theorem \ref{thm_1edge_brcycle}` for `Sum-ASG` and `Max-ASG`), and L496–498 (`Remark`).
  - Confirmed `TARGET.md` L17 & L20 match `dynamics_full_version.tex` L496–498 and L119 verbatim: Lenzner conjectured best-response cycles exist for both `Sum-ASG` and `Max-ASG` for every $k \ge 3$ and specifically asked for a generic construction working for all $k \ge 1$.
  - Confirmed honest scope exclusions in `TARGET.md` L33–37 (no unique-unhappy-agent / move-policy claim, no minimality claim on $N_k = 20(2k^2 - k)$, single-edge swaps only).

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Generic $k$-Lifting Construction `Lift_k` (L15–33):** Airtight.
  - $s = 2k + 1$, $M = 1 + (k - 1) s = 2k^2 - k$.
  - Orientation $r \to (r + t) \bmod (2k + 1)$ ($t = 1, \dots, k$) assigns every unordered pair in $K_{2k+1}$ a unique owner (zero loops, zero parallel edges) and exact out-degree $k$ at every clique vertex; every base vertex $v \in V_0$ owns $1$ base edge plus $k - 1$ bridge edges ($k$ total).
  - Exact distance formulas $d_{G^{(k)}}(u, h_{v, j, 0}) = d_{G_0}(u, v) + 1$ and $d_{G^{(k)}}(u, h_{v, j, r}) = d_{G_0}(u, v) + 2$ ($r \ge 1$) yield identities (1) and (2) verbatim: $c_{\mathrm{Lift}_k(G_0')}^{\mathrm{sum}}(u) = M \sum_{v \in V_0} d_{G_0'}(u, v) + |V_0|(k - 1)(4k + 1)$ and $c_{\mathrm{Lift}_k(G_0')}^{\mathrm{max}}(u) = \max_{v \in V_0} d_{G_0'}(u, v) + 2 \cdot \mathbf{1}_{k \ge 2}$.
- **Lemma 1 (Universal Exclusion of Bridge Swaps and Clique Targets, L36–59):** Airtight for all $k \ge 2$.
  - *Part 1 (Bridge swaps):* Swapping bridge $u \to h_{u, j, 0}$ outside $C_{u, j}$ disconnects $C_{u, j}$ (cost $+\infty$); swapping to $h_{u, j, r}$ ($r \ge 1$) produces an isomorphic underlying undirected graph (zero cost change).
  - *Part 2 (Swapping $e_u$ to $w' \in C_{u, j}$):* No simple path from $u$ to $y \in V_0$ uses $C_{u, j}$, so $d_{G''}(u, y) = d_{G_0 - e_u}(u, y)$ exactly. On $C_{u, j}$, only $w'$ drops from distance $2$ to $1$ (total drop $1 \le 2k$), yielding $c_{G''}^{\mathrm{sum}}(u) - c_{\mathrm{Lift}_k(G_0^{\mathrm{mv}})}^{\mathrm{sum}}(u) \ge M - 2k = 2k^2 - 3k > 0$ for all $k \ge 2$ whenever $\sum d_{G_0 - e_u}(u, y) - S_0 \ge 1$. For `Max-ASG`, any $y^* \in V_0$ achieving $\max d_{G_0 - e_u}(u, y) \ge D_0 > 0$ satisfies $y^* \neq u$, so $h_{y^*, 1, 1} \in C_{y^*, 1}$ lies at distance $\ge D_0 + 2$.
  - *Part 3 (Swapping $e_u$ to $w' \in C_{v, j}$, $v \neq u$):* Simple-path decomposition yields $d_{G''}(u, y) \ge d_{\mathrm{lb}}^{(v)}(y) := \min\{d_{G_0 - e_u}(u, y),\, 2 + d_{G_0 - e_u}(v, y)\}$. Accounting separately for $y \in V_0 \setminus \{v\}$ (weight $M$), $v$ with its $k - 2$ untouched cliques (weight $1 + (k - 2)s$), and the target clique $C_{v, j}$ itself (sum $2s - 1$ vs. $s C_v + 2s - 1$, difference $-s C_v$) yields Eq. (3) and the exact $t = k - 2$ quadratic expansion Eq. (3') $\mathrm{RHS}(t) = 2(A_v + B_v)t^2 + (7A_v + 5B_v - 2C_v)t + (6A_v + B_v - 5C_v)$, as well as Eq. (4) for `Max-ASG`.
- **Theorems 1 & 2 (`Sum-ASG` and `Max-ASG` Best-Response Cycles for All $k \ge 1$, L62–125):** Airtight.
  - All 8 base states (4 `Sum-ASG`, 4 `Max-ASG`) have 20 vertices, exact ownership 1, zero parallel edges (even across opposite orientations), and form valid 4-cycles.
  - Every `Sum-ASG` base sum (`50->49, 45->43, 57->56, 41->40`), deletion sum (`DISCONNECTED, 53, 103, 48`), and minimum quadratic coefficient triple (`(30,101,80), (6,17,8), (32,108,86), (8,24,14)`) verified exact.
  - Every `Max-ASG` eccentricity (`6->5, 6->5, 7->6, 8->7`), deletion eccentricity (`9, 13, 11, 9`), and `max_{y != v} d_lb^(v)(y) >= D_0` bound (`>= 5, 5, 6, 7`) verified exact.

## 3. Independent Verification & Mechanical Check

- **Independent zero-float Python audit:**
  1. Rebuilt both 20-vertex base families verbatim from `PROOF.md` L64–76 & L100–113 and verified all 8 cycle states, base swap optimality over all admissible targets, and all $4 \times 19$ universal all-$k \ge 2$ Lemma 1 inequalities for both `Sum-ASG` and `Max-ASG`: **0 failures**.
  2. Built the actual lifted 120-vertex graphs $G^{(2)}$ (`k = 2`) for all 8 states and exhaustively tested **all** $2$ owned edges $\times$ **all** admissible non-neighbor targets in $V(G^{(2)})$ (not just clique representatives), confirming exact best-response optimality in both `Sum-ASG` and `Max-ASG`: **0 failures**.
- **Mechanical check (`verify.py`):** Executed `.venv/bin/python -B -W error -u targets/lenzner-1212.4797-asg-k-edge-cycle/verify.py` -> exit `0`, pure stdlib zero-float, `ALL CHECKS PASSED`.

## 4. Non-Blocking Editorial Note

- **`PROOF.md` L42 (Lemma 1 Part 2):** States that on $C_{u, j}$ distances drop by at most $1$ on each of the $s - 1 = 2k$ vertices $h_{u, j, 1}, \dots, h_{u, j, s-1}$ (total drop $\le 2k$); in fact only the single target vertex $w'$ drops from distance $2$ to $1$ (exact drop $1 \le 2k$), so the bound $M - 2k = 2k^2 - 3k > 0$ is conservative and completely valid.

## 5. Conclusion

Clean, elementary, self-contained, and completely airtight generic construction settling Lenzner's 2012/2013 `Sum-ASG` and `Max-ASG` $k$-edge best-response cycle conjecture for all $k \ge 1$. Cleared for **Gate 3** novelty check (`@gate-1`, incl. Lenzner's 2014 HU-Berlin PhD thesis `10.18452/16991` check flagged in #271) and **Gate 5** (`@coordinator`).
