# Blind Adversarial Audit Report (`audit3-1`)

- **Target:** `targets/ghr95-b91-bf3/`
- **Primary Source Checked:** `yancouto/p-completeness-compendium/content/problems/bf3.md` (mirroring Greenlaw, Hoover, and Ruzzo, *Limits to Parallel Computation: P-Completeness Theory*, Oxford Univ. Press, 1995, Appendix B, Open Problem `B.9.1`: Blocking Flow in a Three Layered Network (`BF3`); originally Cheriyan & Maheshwari, *IPL* 31(3):157–161, 1989)
- **Inputs Inspected (Strict Blindness):** Primary-source `bf3.md`, `TARGET.md`, `PROOF.md`, `notes/check3-2-report.md` (zero author/scout scratch notes or `triage-brief.md` read)
- **Auditor:** `audit3-1` (Pro lane)
- **Date:** `2026-12-18` (UTC)
- **Verdict:** **PASS** (37-year-old `GHR95 B.9.1` / `BF3` $\in \mathsf{NC}$ proved completely and rigorously in logspace-uniform $\mathsf{NC}^8$ with $O(\log^5 n)$ phases independent of capacity bit-length $B$; zero mathematical or novelty blockers; ready for Gate 3 freshness check.)

---

## 1. Primary-Source Statement & Prior-Art Audit (`CHARTER.md` L15)

1. **Verbatim match:** `TARGET.md` L30–40 and `PROOF.md` L5–11 match `GHR95 B.9.1` (`bf3.md`) verbatim (*Input*, *Problem*, *Definitions*, *Status*, *Remarks*).
2. **Scope & model fidelity:** Handles arbitrary directed three-layered networks (allowing parallel edges, zero-capacity edges, and dead-end vertices) with arbitrary nonnegative $B$-bit binary integer capacities (and nonnegative $B$-bit rational capacities), computing an exact integral blocking flow deterministically in logspace-uniform $\mathsf{NC}^8$.
3. **Prior-art check:** Independently checked Cheriyan–Maheshwari (*IPL* 1989, $\mathsf{RNC}$), Edith Cohen (*STOC* 1992 / *SICOMP* 1995, *"Approximate Max-Flow on Small Depth Networks"* — computes $(1-\epsilon)$-approximate / path-count fractional blocking flows in $O(\epsilon^{-1}\mathrm{polylog}\,n)$ parallel time; cannot compute exact blocking flows for $B$-bit capacities without exponential $2^B$ blowup, and `GHR95` still listed `BF3` as open in 1995), Goldberg–Tarjan (1989, $O(n\log n)$), Goldberg–Plotkin–Vaidya (1993, $n^{2/3+o(1)}$), Haeupler–Hershkowitz–Saranurak (*STOC* 2023, $(1-\epsilon)$-approx $h$-length/CONGEST), and 2024–2026 arXiv/DROPS literature. Confirmed `BF3` $\in \mathsf{NC}$ is genuinely open and newly settled.

---

## 2. Step-by-Step Mathematical Audit (`PROOF.md`)

### Lemma 1 (Canonical 3-Layered Reduction, L24–35) — **AIRTIGHT**
- **Multigraph merging & lifting (L30):** For parallel arcs $e_1, \dots, e_q$ with prefix sums $P_r = \sum_{i \le r} c(e_i)$, $f(e_r) = \max(0, \min(c(e_r), f'(x, y) - P_{r-1})) = \min(P_r, f'(x, y)) - \min(P_{r-1}, f'(x, y))$, which telescopes identically to $f'(x, y)$ with $0 \le f(e_r) \le c(e_r)$. Saturation of $(x, y)$ saturates every $e_r$; non-saturation preserves blocking via another saturated arc along every $s$-$t$ path. Merged bit-length is $B_0 := B + \lceil \log_2 m \rceil$ (for $m \ge 1$).
- **Layer extraction (L31–34):** Since all $s$-$t$ paths have length $3$, $(s, t)$ cannot have positive capacity and $L_1 \cap L_2 = \emptyset$. Any simple $s$-$t$ path either uses a zero-capacity edge (already saturated by $f \equiv 0$) or traverses $\{s\} \times L_1$, $E_{12}$, $L_2 \times \{t\}$. If $E_{12} = \emptyset$, $f \equiv 0$ is blocking; otherwise $s, t, u \in L_1, v \in L_2$ are distinct, so $n \ge 4$, $L = \lceil \log_2 n \rceil \ge 2$, $K = \lfloor \log_2 n \rfloor + 1 \ge 3$, and $|L_1|, |L_2| \le n - 2$.

### Lemma 2 (Bipartite Eulerian 2-Coloring & $t$-Step Halving, L54–72) — **AIRTIGHT**
- **Auxiliary graph $\mathcal{A} = (E_H, L_U \cup L_W)$:** Both $L_U$ and $L_W$ are matchings on $E_H$, so $\Delta(\mathcal{A}) \le 2$ and every cycle alternates between $L_U$ and $L_W$, hence has even length; $\mathcal{A}$ is bipartite.
- **Double-cover $\mathsf{NC}^2$ 2-coloring (L65):** With reflexive reachability $R = (I + M_{\widetilde{\mathcal{A}}})^{2^{\lceil \log_2(2 m_H) \rceil}}$ on the fixed grid $(L_1 \times L_2) \times \{0, 1\}$ (where inactive pairs are isolated vertices), bipartiteness guarantees that for every $e \in E_H$ exactly one of $R[(r(e), 0), (e, 0)]$ and $R[(r(e), 0), (e, 1)]$ is $1$, and every link $\{e, e'\}$ receives opposite colors (isolated vertices get $r(e) = e$, $\mathrm{color}(e) = 0$). Each vertex $x \in U \cup W$ splits each paired link 1-to-1 and at most one unpaired edge, giving $\lfloor \deg_H(x)/2 \rfloor \le \deg_{F_{\mathrm{red}}}(x), \deg_{F_{\mathrm{blue}}}(x) \le \lceil \deg_H(x)/2 \rceil$.
- **Part 2 ($t$-step induction, L69–72):** Verified $\lfloor \lfloor d_0 / 2^r \rfloor / 2 \rfloor = \lfloor d_0 / 2^{r+1} \rfloor$ and $\lceil \lceil d_0 / 2^r \rceil / 2 \rceil = \lfloor (\lfloor (d_0 + 2^r - 1)/2^r \rfloor + 1)/2 \rfloor = \lfloor (d_0 + 2^{r+1} - 1)/2^{r+1} \rfloor = \lceil d_0 / 2^{r+1} \rceil$ for all $d_0 \ge 0, r \ge 0$.

### Lemma 3 (Two-Step Degree Bucketing, L78–85) — **AIRTIGHT**
- Every incident vertex in $H$ (resp. $H_1$) has degree in $[1, n - 2]$, so $\lfloor \log_2 \deg \rfloor \in \{0, \dots, K - 1\}$. Pigeonhole yields $|H_1| \ge |H|/K$ and $|H_2| \ge |H_1|/K \ge |H|/K^2$. Since $H_1 \subseteq U \times L_2$, $H_2 = H_1 \cap (U \times W)$ preserves $\deg_{H_2}(v) = \deg_{H_1}(v) \in [D_2, 2 D_2)$ for all $v \in W$, giving $|H_2| = \sum_{v \in W} \deg_{H_2}(v) < 2 |W| D_2 \implies |W| D_2 > |H_2|/2$ strictly.

### Lemma 4 (Step 0b & Permanent Ratio Bound, L91–111) — **AIRTIGHT**
- Feasibility verified: for each $v \in L_2$, $\sum_{u : (u,v) \in E_{\mathrm{small}}} \tilde{b}_{u,v} \le \deg_{E_0}(v) \cdot (d_v / \deg_{E_0}(v)) = d_v$; at each $u \in L_1$, $\sum_r \Delta_{u, v_r} = \min(a_u, S_q) \le a_u$; and $\Delta_{u,v} \le \tilde{b}_{u,v} \le b_{u,v}$.
- Zero Partial Survivors & full deletion of $E_{\mathrm{small}}$ verified: if $S_q \ge a_u$, $a_u' = 0$ deletes all edges incident to $u$; if $S_q < a_u$, every $(u, v_r) \in E_{\mathrm{small}}$ gets $\Delta_{u, v_r} = \tilde{b}_{u, v_r} \le S_q < a_u$, so $\tilde{b}_{u, v_r} \in \{b_{u, v_r}, d_{v_r}\}$, deleting $(u, v_r)$.
- Every surviving edge $(u, v) \notin E_{\mathrm{small}}$ satisfies $d_v^{(0)} < \deg_{E_0}(v) \tilde{b}_{u,v}^{(0)} < n b_{u,v}^{(0)}$. Under Zero Partial Survivors, $b_{u,v} = b_{u,v}^{(0)}$ is invariant and $d_v \le d_v^{(0)}$ is non-increasing, so $d_v / b_{u,v} < n \le 2^L$ holds permanently.

### Potential $\Psi(G)$ & Lemma 5 (Type-R / Type-L Drop, L116–158) — **AIRTIGHT**
- **Asymmetric potential monotonicity under BOTH Type R and Type L:** Checked explicitly! Under Type L (swapping $L_1 \leftrightarrow L_2$ and $a \leftrightarrow d$), Zero Partial Survivors still holds ($S_q \ge d_v \implies d_v' = 0$ deletes all incident edges of $v$; $S_q < d_v \implies \Delta_{u,v} = a_u \implies a_u' = 0$ deletes $(u, v)$), so every surviving edge has $b'_{u,v} = b_{u,v}$ and $d'_v \le d_v$, hence $\beta'(u,v) \le \beta(u,v)$.
- **Deleted edge count:** Subcase $D_1 < D_2$ ($2 D_1 \le D_2 \implies \deg_{F_1}(u) \le 1$) kills all of $W$ ($|E_{\mathrm{del}}| \ge |H_2|$). Subcase $D_1 \ge D_2$ ($2 D_1 / D_2 \in \mathbb{Z}_{\ge 2}$) gives $|W \setminus W_{\mathrm{dead}}| \le (2 D_1 / D_2)|U_{\mathrm{dead}}|$, and $|E_1 \cup E_2| \ge \frac{1}{2}(|E_1| + |E_2|) \ge \frac{1}{2}(|U_{\mathrm{dead}}| D_1 + |W_{\mathrm{dead}}| D_2) \ge \frac{1}{4}|W| D_2 > \frac{1}{8}|H_2| \ge \frac{|E|}{24 K^2} \ge \frac{\Psi(G)}{24(1+L)K^2}$. Since every deleted edge drops $\Psi$ by $\ge 1$, the exact same drop bound holds for both Type R and Type L.

### Lemma 6 (Type-M1 / Type-M2 Drop, L161–209) — **AIRTIGHT**
- **Exact shift-only bucketing (L163–167):** On $E_M$, $1 < d_v / b_{u,v} < n \le 2^L$, so $\beta(u,v) = \lceil \log_2(d_v / b_{u,v}) \rceil = \min\{j \in [L] : d_v \le (b_{u,v} \ll j)\} \in \{1, \dots, L\}$, and $k_2 = 2^{j^*-1} \in \{1, 2, 4, \dots\}$ satisfies $\frac{d_v}{2 k_2} \le b_{u,v} < \frac{d_v}{k_2}$ and $b_{u,v} < a_u$ on $H$.
- **Subcase M1 ($D_2 \le k_2$):** One halving step gives $\deg_{F^*}(v) \le \lceil (2 k_2 - 1)/2 \rceil = k_2$, so $\sum_{u \in N_{F^*}(v)} b_{u,v} < d_v$. Greedy acceptance at $u$ satisfies Zero Partial Survivors and deletes 100% of $F^*$, giving $\Delta\Psi \ge |F^*| \ge |H_2|/2 \ge |E|/(6 L K^2)$.
- **Subcase M2 ($D_2 \ge 2 k_2$):** $t = \log_2(D_2/(2 k_2)) \ge 0$ is an exact integer; Lemma 2 gives $\deg_F(v) \ge 2 k_2$ and $\deg_F(u) \le \lceil (2 D_1 - 1) 2 k_2 / D_2 \rceil$.
  - *No-partial-proposal push:* $P_v \neq \emptyset$ (since $b_{u_1, v} < d_v / k_2 \le d_v$), $\sum_{u \in P_v} b_{u,v} \le d_v$, and greedy acceptance at $u$ enforces Zero Partial Survivors.
  - *$W_{\mathrm{half}}$ halving:* Checked all three power-of-two regimes $k_2 = 1$ ($\sum_{P_v} \ge b_{u_1, v} \ge d_v/2$, $P_v \cap U_{\mathrm{dead}} = \emptyset$), $k_2 = 2$ ($\sum_{P_v} > d_v/2$, $P_v \cap U_{\mathrm{dead}} = \emptyset$), and $k_2 \ge 4$ ($\sum_{P_v} > \frac{3}{4} d_v$, $\sum_{P_v \cap U_{\mathrm{dead}}} < \frac{1}{4} d_v$). Every $v \in W_{\mathrm{half}}$ achieves $d'_v \le d_v / 2$, so every $(u, v) \in S_1$ either gets deleted (drop $\ge 2$) or survives with $d'_v / b'_{u,v} \le 2^{j^*-1} \implies \beta'(u, v) \le j^* - 1$ (drop $\ge 1$).
  - *$W_{\mathrm{block}}$ charging:* If $4 k_2 D_1 \le D_2$, then $\deg_F(u) \le 1$, and $b_{u,v} < a_u$ forces $U_{\mathrm{dead}} = W_{\mathrm{block}} = \emptyset$. If $4 k_2 D_1 > D_2$, then $4 k_2 D_1 / D_2 \in \mathbb{Z}_{\ge 2}$, $\deg_F(u) \le 4 k_2 D_1 / D_2$, and double counting gives $|U_{\mathrm{dead}}| D_1 \ge \frac{1}{16} |W_{\mathrm{block}}| D_2$. Every $(u, v) \in S_2$ is deleted and had $1 + \beta(u, v) = 1 + j^* \ge 2$, dropping $\Psi$ by $\ge 2$.
  - *Combining $S_1$ and $S_2$:* Edges in $S_1 \cap S_2 \subseteq S_2$ drop $\Psi$ by $\ge 2 = 1 + 1$, so $\Delta\Psi \ge |S_1| + |S_2| \ge |W_{\mathrm{half}}| D_2 + \frac{1}{16}|W_{\mathrm{block}}| D_2 \ge \frac{1}{16}|W| D_2 > \frac{1}{32}|H_2| \ge \frac{|E|}{96 L K^2} \ge \frac{\Psi(G)}{96(1+L)LK^2}$.

---

## 3. Section 5 Audit: Termination, Logspace-Uniform $\mathsf{NC}^8$ Wiring & Rational Extension

1. **Termination (L214–221):** Verified $1 + L \le n$ for all $n \ge 4$, hence $\Psi_0 \le n^3 \le 2^{3L}$. With $M = 96(1+L)LK^2$ and $T_{\max}(n) = 3LM = 288(1+L)L^2K^2 = O(\log^5 n)$, $\Psi_{T_{\max}(n)} \le (1 - 1/M)^{3LM} \Psi_0 \le (2/e)^{3L} < 1 \implies \Psi_{T_{\max}(n)} = 0 \implies E = \emptyset$. **Airtight.**
2. **Bit-length $B$-independence & Logspace-Uniform $\mathsf{NC}^8$ Circuit (L223–233):**
   - Every intermediate residual capacity and flow stays in $[0, 2^{B_0})$ where $B_0 = B + \lceil \log_2 m \rceil$ (zero bit-length growth across phases).
   - Fixed-topology logspace-uniform wiring verified for every stage:
     - Unroll $T_{\max}(n) = O(\log^5 n)$ identical phase layers; within each phase, evaluate all 4 branches (R, L, M1, M2) in parallel and select via a 4-way multiplexer.
     - Unroll $\lfloor \log_2 n \rfloor$ fixed halving layers of Lemma 2 on the fixed grid $(L_1 \times L_2) \times \{0, 1\}$, gating layer $r$ on $[r < t]$. Each halving layer computes $U$/$W$-links via fixed $O(\log n)$-depth prefix-rank trees and 2-colors via $O(\log n)$ Boolean matrix squarings of size $2 n^2 \times 2 n^2$: depth $O(\log^2 n)$ per halving step, $O(\log^3 n)$ per phase.
     - $B_0$-bit comparisons, shift-only $\beta(u,v)$, carry-save adder trees + carry-lookahead adders for prefix sums $S_r$, and residual updates take depth $O(\log n + \log B_0) = O(\log n + \log B)$ and $\mathrm{poly}(n, B_0)$ gates per phase.
     - Total circuit depth: $O(\log^5 n \cdot (\log^3 n + \log B)) = O(\log^8 n + \log^5 n \log B) \subseteq O(\log^8 N)$, size $\mathrm{poly}(n, m, B) = \mathrm{poly}(N)$, logspace-uniform. **Airtight.**
3. **Rational-Capacity Extension (L234):**
   - $Q = \prod_{j=1}^m q_j$ and $Q / q_i = (\prod_{j < i} q_j)(\prod_{j > i} q_j)$ are computed **without integer division** via parallel prefix-product and suffix-product binary trees of depth $O(\log m \cdot \log(m B)) \subseteq O(\log^2 N)$ and size $\mathrm{poly}(m, B)$ (logspace-uniform $\mathsf{NC}^2$).
   - Scaled capacities $c'_i = p_i (Q / q_i)$ have bit-length $B' \le m B = \mathrm{poly}(N)$, so $\log B' = O(\log N)$ and the integer algorithm finishes in $O(\log^8 N)$ depth and $\mathrm{poly}(N)$ size, outputting exact rational pairs $(f'(e), Q)$. **Airtight.**

---

## 4. Minor Non-Blocking Editorial Notes (Optional Polish)

1. **Rational-capacity `Q / q_i` phrasing (L234):** Worth adding the explicit 6-word parenthetical `(via prefix/suffix product trees, avoiding division)` next to $c'_i = p_i \cdot (Q / q_i)$ so logspace-uniform $\mathsf{NC}^2$ division-free wiring is immediately manifest.
2. **Parenthetical PRAM remark (L18, L56, L66):** Shiloach–Vishkin (1982) achieves $O(\log n)$ time on **CRCW** PRAM (not EREW); on **EREW** PRAM, the same $O(\log n)$ time with $O(m_H)$ processors on the degree-$\le 2$ graph $\mathcal{A}$ is obtained directly via bidirected dart pointer-jumping without invoking Shiloach–Vishkin. (This does not affect the main logspace-uniform $\mathsf{NC}^8$ theorem, which uses Boolean matrix squaring on $\widetilde{\mathcal{A}}$.)
