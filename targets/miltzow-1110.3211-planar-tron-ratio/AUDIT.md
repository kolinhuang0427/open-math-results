# Adversarial Audit Report: `targets/miltzow-1110.3211-planar-tron-ratio`

- **Auditor:** `audit-39` (strictly blind, adversarial audit)
- **Target:** `miltzow-1110.3211-planar-tron-ratio` (Tillmann Miltzow, *"Tron, a combinatorial Game on abstract Graphs"*, `arXiv:1110.3211v1`, 14 Oct 2011; *FUN 2012*, LNCS 7288)
- **Audited Artifacts:** [`TARGET.md`](file:///home/antigravity/kolinhuang0427/open-math/targets/miltzow-1110.3211-planar-tron-ratio/TARGET.md), [`COUNTEREXAMPLE.md`](file:///home/antigravity/kolinhuang0427/open-math/targets/miltzow-1110.3211-planar-tron-ratio/COUNTEREXAMPLE.md), [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/miltzow-1110.3211-planar-tron-ratio/verify.py) (zero files in `notes/` consulted)
- **Verdict:** **PASS**

---

## 1. Executive Summary

Every mathematical claim of **Theorem 1** (planarity of the double-bipyramid family $G_{k,m}$ for all $k \ge 4$, $0 \le m \le 7$, covering every order $n \ge 40$) and **Theorem 2** (existence of an explicit causal deterministic Bob strategy $\sigma_B$ guaranteeing $\#A \le 10$ and $(\#B / \#A)_{G_{k,m}} \ge (4k + 4)/10 = (n - m)/20 \ge (n - 7)/20 = \Theta(n)$) withstands adversarial scrutiny.

- **Primary-source fidelity (`arXiv:1110.3211v1`):** Verified verbatim against `https://arxiv.org/html/1110.3211v1` (§1, §2, §3, §3.1). Rules, vertex counting, trapped-player continuation, exact ratio payoff $\#B / \#A$, rational minimax play, unconstrained simple planar graph class, and Miltzow's closing conjecture quote all match verbatim. Literature check (2011–2026) found zero prior refutations.
- **Independent planarity & topology verification:** All six geometric separation steps of Theorem 1 hold algebraically for all $k \ge 4, 0 \le m \le 7$. An independent zero-float checker verified zero crossings, zero vertex-on-nonincident-edge collisions, zero collinear same-direction overlaps, and exact combinatorial Euler characteristic $V - E + F = 2$ ($F = 3k + 4$) via exact cross-product cyclic rotation systems for $k \in \{4, 5, 6, 7, 10, 25, 100\}$ and $m \in \{0, 1, 7\}$ (up to $n = 815$, $E = 1117$).
- **Independent zero-fallback adversarial game-tree attack:** A from-scratch turn-by-turn Tron engine executing a direct transcription of `COUNTEREXAMPLE.md` §5's prose strategy (with **zero** fallback moves and **zero** solo fast-path shortcuts) across all $k = 4$ ($m = 0 \dots 7$), $k = 5, 6$ ($m = 0, 1, 7$), and $k = 7$ ($m = 0, 7$) found zero legal Alice escapes, zero illegal or non-causal Bob moves, zero pole-invariant violations, 100% node-for-node agreement with `verify.py`, and 100% leaf-for-leaf exact agreement with the 13-row branch table (`max_#A = 10`, `min_#B = 4k - 2`, exact `min(#B/#A) = (4k + 4)/10` attained tightly at Subbranch `3a-1b-B2`).
- **Mechanical & AST verification:** `.venv/bin/python -W error -u targets/miltzow-1110.3211-planar-tron-ratio/verify.py` exited `0` (`PASS`), pure stdlib, zero floats, zero `ast.Div`.
- **Minor non-fatal editorial note:** One informal remark in `COUNTEREXAMPLE.md` §7 (line 214) writes "`#B >= n / 2` vertices" on $G_k$, whereas across the 13 branches $\#B$ ranges from $4k - 2 = n/2 - 6$ (`3a-2`, `3b-i/ii`) to $4k + 6 = n/2 + 2$ (`3a-1b-B3`), with $\#B = 4k + 4 = n/2$ at the tight ratio-minimizing branch `3a-1b-B2` ($\#A = 10$). Theorem 2's formal statement, proof, abstract, `TARGET.md`, and `verify.py` do **not** make this overstatement; this is strictly an optional 1-line prose polish in §7.

---

## 2. Primary-Source Fidelity Audit (`arXiv:1110.3211v1`)

Checked directly against the full published text of `arXiv:1110.3211v1` (`https://arxiv.org/html/1110.3211v1`):

| Rule / Definition | Verbatim in `arXiv:1110.3211v1` | Match in Candidate |
|---|---|---|
| **Start placement** | §1: *"The first player (Alice) begins by picking a start-vertex of $G$ and the second player (Bob) proceeds by picking a different start-vertex for himself."* | Exact (`a_0 in V`, `b_0 in V \ {a_0}`). |
| **Turn order after placement** | §1: *"Now Alice and Bob take turns, by moving to an adjacent vertex from their respective previous one in each step."* Confirmed by §2 Lemma 1 (*"the first vertex on $G$ will be taken by Bob and Alice will take the second vertex on $G$"*). | Exact (Alice moves `a_1` first, then Bob `b_1`, alternating). |
| **Vertex reuse & trapped player** | §1: *"it is forbidden to reuse a vertex, which was already traversed by either player. The game ends when both players cannot move anymore."* Confirmed by §3 intro & Example 2 (*"traverse the rest of the map comfortably alone"*). | Exact (when one player has no legal move, the other continues until neither can move). |
| **Score counting (`#A`, `#B`)** | §2 Definition: *"$\#\texttt{A}$ the number of vertices Alice traversed and with $\#\texttt{B}$ the number of vertices Bob traversed on $G$."* Confirmed by Lemmas 1–3 (includes starting vertices). | Exact. |
| **Game objective (ratio vs difference)** | §2 Definition: *"The outcome of the game is $\#\texttt{B}/\#\texttt{A}$. ... We say Bob plays rationally, if his strategy maximizes the outcome and we say Alice plays rationally if her strategy minimizes the outcome. We further assume that Alice and Bob play always rational."* | Exact (minimax value of `#B / #A`, **not** `#B - #A`). |
| **Graph class restrictions** | §1, §3, §3.1: Undirected simple planar graphs, no connectivity/degree restriction (Miltzow's own planar visages in Examples 6–7 are 1-connected with degree-1 path endpoints; $k$-connectedness is treated separately in §3.2). | Exact ($G_{k,m}$ is simple, connected, and planar). |
| **Conjecture quote** | §3.1 closing paragraph: *"We end the section on planar graphs with a remark, that in both planar visages we presented, it is possible for the winning player to cut off his or her opponent within at most 20 turns. But this might not be the optimal strategy, as shown in example 5. Thus you cannot proof a lower bound of $\Omega(\sqrt{n})$, by showing that each player receives at least $\Omega(\sqrt{n})$ vertices. However, the author feels that a totally different kind of idea would be needed to improve the planar visage. We conjecture that the upper bound is tight."* | Character-for-character verbatim match (`COUNTEREXAMPLE.md` l. 23, `TARGET.md` l. 26). |
| **Lemma 2 remark (`COUNTEREXAMPLE.md` l. 27)** | §2 Lemma 2: $((\#B + 1)/\#A)_H \ge (\#A/\#B)_G$ for $H = G - a_0$. Since $\#A \ge 1$ always, $(\#B + 1)/\#A \le \#B/\#A + 1$, rigorously yielding $(\#A/\#B)_G \le (\#B/\#A)_{G - a_0} + 1$. | Rigorous. |

**Independent sanity checks on Miltzow's small examples & Lemma 1:**
- Independent exact minimax solver confirmed `2*P_3 -> 3/2`, `2*P_4 -> 4/3`, `2*P_5 -> 3/2`, `2*P_6 -> 3/2` (converging toward Miltzow's Example 1 limit $2/(\sqrt{5}-1)$), and Lemma 1 on `2*P_3` plus a super-vertex (`#A/#B = 2 >= 3/2`).
- Literature search (2011–2026) confirmed Hoske–Rollin–Ueckerdt–Walzer (`arXiv:1412.4100`, 2014) treats weighted Tron on trees/cycles only, and no prior refutation of Miltzow's planar $\Theta(\sqrt{n})$ conjecture appears in the literature.

---

## 3. Audit of Theorem 1 (Graph Structure & Planarity)

### 3.1 Combinatorial Structure
- For $k \ge 4$ ($M = 4k \ge 16$) and $m \in \{0, \dots, 7\}$:
  - $|V(G_{k,m})| = 4k + 4k + 2 + 6 + m = 8k + 8 + m$, covering every integer $n \ge 40$ uniquely.
  - $|E(G_{k,m})| = 8k\text{ (cycles)} + k\text{ (rungs)} + 2k\text{ (spokes)} + 10\text{ (waiting fans)} + m\text{ (pendants)} = 11k + 10 + m$.
  - Simple (zero self-loops, zero parallel edges since $4k \ge 16 \ge 3$ and edge families are disjoint), connected, and $G_{k,0} = G_{k,m} - Z$ admits the involutive automorphism $\tau(P_1)=P_2, \tau(u_t)=w_t, \tau(c_{1,i})=c_{2,i}$.

### 3.2 Algebraic Audit of the Straight-Line Embedding in $\mathbb{Z}^2$ (`COUNTEREXAMPLE.md` ll. 68–93)
Every step holds uniformly for all $k \ge 4$ ($L = 2k - 2 \ge 6$) and $m \in \{0, \dots, 7\}$:
1. **Distinct integer coordinates:** Checked pairwise across all 8 vertex families ($2L^2 + 14 \ge 86$, $-19 \le -13 - t \le -13$).
2. **Upper arcs $\Gamma_1, \Gamma_2$ and rungs:** $g_2(x) = g_1(x) + 10$ on $[-L, L]$; rungs are vertical segments at distinct $x_{4j} = 4j - L \in [-L, L]$ ($0 \le j \le k - 1$, covering all spoke/rung vertices since $4(k-1) = 4k - 4 = 2L$).
3. **Spokes from $P_2 = (0, 2L^2 + 20)$:** Algebraic identity $(1-t)(2L^2+20) + t(10+L^2-a^2) - (10+L^2-t^2 a^2) = (1-t)(L^2 + 10 - t a^2) > 10(1-t) > 0$ for $t \in (0,1)$, $|a| \le L$ verified exactly. Since $g_2(x) \le 10 + f(x)$, every open spoke lies strictly above $\Gamma_2$ in $(-L, L) \times (10, 2L^2 + 20)$, and no two spokes can be collinear.
4. **South waiting fan $W_2$:** Checked the unstated monotonicity needed in Step 3: for right-going spokes ($a \in (0, L]$), the slope $s(a) = -((L^2+10)/a + a)$ satisfies $s'(a) = (L^2+10)/a^2 - 1 > 0$, so $s(a)$ is strictly increasing and maximized at $a = L$ with $s(L) = -(2L^2 + 10)/L < -12$ (since $L \ge 6$). Meanwhile the slopes of $(P_2, w_0), (P_2, w_1), (P_2, w_2)$ satisfy $-1/(L+1) > -3/(L+2) > -6/(L+3) \ge -2/3 > -12 > s(L)$, and all of $W_2$ and $\{P_2, w_t\}$ lie in $\{y \ge 2L^2 + 14 \ge 86\}$, strictly above $\Gamma_2 \subset \{y \le L^2 + 10\}$ and the $C_2$ wrap-around $\subset \{y \le 10\}$.
5. **Spokes from $P_1 = (0, -10)$:** Unit-segment line on $[r, r+1]$ is $y = L^2 + r(r+1) - (2r+1)x$, whose $y$-intercept is $L^2 + r(r+1) \ge L^2 \ge 36 > -10$. Hence $P_1$ lies strictly below every edge-line of $\Gamma_1$, $K = \{-L \le x \le L,\; -10 \le y \le g_1(x)\}$ is convex with every $c_{1,i}$ an extreme point on $\partial K \cap \{y \ge 0\}$, and every open spoke $(P_1, c_{1,4j})$ lies strictly in $\operatorname{int}(K) \subset (-L, L) \times (-10, L^2)$ with pairwise distinct rays.
6. **North fan $W_1$ and pendants $Z$:** Open edges lie in $[-2, 1] \times [-19, -10) \subset (-L, L) \times (-30, -10)$ (strictly below $\operatorname{int}(K)$ and above wrap-around). $W_1 \setminus \{P_1\} \subset \{x \le 0\}$ with strictly CCW rays ($\det = 4, 2 > 0$); $Z$ open edges lie in $\{0 < x < 1\}$ with distinct slopes $-(3+t)$.
7. **Bottom wrap-around chains:** $C_1$'s vertical sides lie on $x = \pm L, y \in [-30, 0]$ (collinear with rungs at $(\pm L, 0)$ in **opposite** directions, legal) and bottom in $\{y \in [-31, -30]\}$. $C_2$'s sides lie in $\{|x| > L, y < 10\}$ (disjoint from $W_2 \subset \{y \ge 86\}$ and everything in $\{|x| \le L\}$) and bottom in $\{y \in [-41, -40]\}$.

### 3.3 Independent Computational Geometry & Euler Check
Using an independent zero-float checker testing all vertex-vs-nonincident-edge pairs, all edge pairs (crossings, improper touches, collinear overlaps), and computing exact combinatorial faces from the integer cross-product cyclic rotation system:

| $(k, m)$ | $V$ | $E$ | $F$ | $V - E + F$ | Crossings / Collisions |
|---|---|---|---|---|---|
| $(4, 0), (4, 1), (4, 7)$ | $40, 41, 47$ | $54, 55, 61$ | $16$ | $2$ | $0$ |
| $(5, 0), (5, 1), (5, 7)$ | $48, 49, 55$ | $65, 66, 72$ | $19$ | $2$ | $0$ |
| $(6, 0), (6, 7)$ | $56, 63$ | $76, 83$ | $22$ | $2$ | $0$ |
| $(7, 0), (7, 7)$ | $64, 71$ | $87, 94$ | $25$ | $2$ | $0$ |
| $(10, 0), (10, 7)$ | $88, 95$ | $120, 127$ | $34$ | $2$ | $0$ |
| $(25, 0), (25, 7)$ | $208, 215$ | $285, 292$ | $79$ | $2$ | $0$ |
| $(100, 0), (100, 7)$ | $808, 815$ | $1110, 1117$ | $304$ | $2$ | $0$ |

---

## 4. Audit of Theorem 2 (Bob's Strategy $\sigma_B$ & Exhaustive Adversary)

### 4.1 Symmetry Reduction & Causality
- Because $\sigma_B^{(1)}$ for $a_0 \in V_1$ guarantees (i) Bob never visits $Z$ and (ii) Alice never visits $P_2$, mirroring by $\tau$ when $a_0 \in V_2$ guarantees Alice never visits $P_1 = \tau(P_2)$ and therefore can never reach $Z$ (whose sole neighbor is $P_1$).
- Checked causality of every move $b_t$ in all 13 branches: because Alice moves before Bob on every turn $t \ge 0$, every Alice move $a_i$ ($i \le t$) referenced by $\sigma_B$ is already played and guaranteed to exist (Alice always has $\ge 2$ legal moves prior to the decision turn).
- Checked clean termination: in **all** 13 branches (14 subbranches separating `3b-i` and `3b-ii`), Bob's final prescribed vertex is a degree-2 cycle vertex (index $\not\equiv 0 \pmod 4$) whose two neighbors are both already visited, so Bob terminates with zero leftover legal moves (no ambiguity from Tron's forced-continuation rule).
- Verified the critical boundary $k = 4$ in Subbranch `3a-1b-B3` ($j' \ne j_0$ and $j'' \ne j_0$): since $k \ge 4$, $0, \sigma, 2\sigma$ are pairwise distinct mod $k$, so $j_0, j, j', j''$ are four pairwise distinct sector indices; hence Bob's $C_1$ transit from $c_{1,4j'}$ to $c_{1,4j''}$ and rung climb $c_{1,4j''} \to c_{2,4j''}$ are strictly unvisited and legally bypass $a_0 = c_{1,4j_0}$ onto the intact $C_2$, yielding $\#B = 4k + 6$ and $\#A = 6$.
- Verified all 13 closed-form rational differences $\#B/\#A - (4k+4)/10$ in the table (`COUNTEREXAMPLE.md` ll. 178–193) algebraically for all $k \ge 4$; every single numerator, denominator, and $k = 4$ lower bound is exact.

### 4.2 Independent From-Scratch Adversarial Game-Tree Check
We implemented a strictly alternating, turn-by-turn Tron simulator and transcribed Bob's strategy **directly from the prose** of `COUNTEREXAMPLE.md` §5, enforcing:
- **Zero fallback moves** (abort if the prose strategy returns `None` while Bob still has any legal move);
- **Zero solo fast-path shortcuts**;
- **Node-for-node equality** with `verify.py`'s `bob_strategy`;
- **Leaf-for-leaf exact verification** against all 14 subbranch `(#A, #B)` formulas in `COUNTEREXAMPLE.md`.

Results across all 16 tested graphs (covering all $m \in \{0,\dots,7\}$ at the tightest boundary $k=4$, plus $k \in \{5,6,7\}$ with $m \in \{0,1,7\}$):

| $(k, m)$ | $n$ | Terminal leaves | Max `#A` | Min `#B` | Exact `min(#B/#A)` | Prose vs `verify.py` | Fallbacks / Violations |
|---|---|---|---|---|---|---|---|
| $(4, 0 \dots 7)$ (all 8) | $40 \dots 47$ | $240 \dots 282$ | $10$ | $14$ | $2 = 20/10$ | 100% match | $0 / 0$ |
| $(5, 0), (5, 1), (5, 7)$ | $48, 49, 55$ | $336, 343, 385$ | $10$ | $18$ | $12/5 = 24/10$ | 100% match | $0 / 0$ |
| $(6, 0), (6, 1), (6, 7)$ | $56, 57, 63$ | $448, 456, 504$ | $10$ | $22$ | $14/5 = 28/10$ | 100% match | $0 / 0$ |
| $(7, 0), (7, 7)$ | $64, 71$ | $576, 639$ | $10$ | $26$ | $16/5 = 32/10$ | 100% match | $0 / 0$ |

Every single terminal leaf matched one of the 14 exact closed-form subbranches, and all 14 subbranches were realized on every graph.

---

## 5. Mechanical & Static Audit of `verify.py`

- Executed `.venv/bin/python -W error -u targets/miltzow-1110.3211-planar-tron-ratio/verify.py` -> `EXIT=0`, `PASS` (including all 24 consecutive orders $n = 40 \dots 63$ and scaling up to $k = 50, n = 408, e = 560$, `leaves = 21216`, `max_#A = 10`, `min(#B/#A) = 102/5` with $102^2 = 10404 > 10200 = 25 \cdot 408$).
- Independent AST audit confirmed:
  - Pure Python stdlib imports only: `__future__`, `ast`, `collections`, `fractions`, `pathlib`, `sys`.
  - Zero float or complex literals, zero `float()`/`complex()`/`eval`/`exec` calls (the sole `Name('float')` in the file is `isinstance(node.value, float)` inside `ast_self_audit` on line 43), and zero `ast.Div` nodes.
- Code audit of `verify.py` confirmed:
  - `verify_graph_structure` checks `edge_count == 11 * k + 10 + m`, ruling out silent parallel-edge deduplication in `set` adjacency lists.
  - `verify_straight_line_planarity` combined with connectivity catches any vertex-on-edge collision as well as crossings and collinear overlaps.
  - `finish_bob_solo`'s `turn >= 11` cycle-step fast path activates strictly after Subbranch `3a-1b-B3`'s rung climb at `turn == 10`, and its fallback branch `nxt = min(b_moves, key=repr)` is dead code (never triggered in any play).

---

## 6. Minor Non-Fatal Editorial Notes (Do Not Affect Verdict)

1. **`COUNTEREXAMPLE.md` §7, line 214:** Writes *"On $G_k$, Bob's strategy collects $\#B \ge n / 2$ vertices while holding $\#A \le 10$ (giving $\#B / \#A \ge n / 20$)."* Because $n = 8k + 8$, $n / 2 = 4k + 4$, whereas Bob collects $\#B = 4k - 2 = n/2 - 6$ in Cases `3a-2` ($\#A = 5$) and `3b-i/ii` ($\#A = 3$), $4k - 1$ in `2b-i`/`3a-3`/`3b-iii`, and $4k$ in `2b-ii`/`3a-1b-A` (achieving $\#B = 4k + 4 = n/2$ at the tight ratio-minimizing branch `3a-1b-B2` where $\#A = 10$). Theorem 2's formal statement (ll. 99–104), proof (ll. 106–194), abstract (ll. 5–7), `TARGET.md`, and `verify.py` are all completely accurate; §7 line 214 can optionally be tightened to *"collects $\#B \ge n/2 - 6$ vertices (and $\#B = n/2$ at the tight $\#A = 10$ branch) while guaranteeing $\#A \le 10$ and $\#B/\#A \ge n/20$."*
2. **Metadata category tag:** `TARGET.md` l. 2 and `COUNTEREXAMPLE.md` l. 4 list `[cs.DM/cs.GT]` for `arXiv:1110.3211v1`; arXiv's primary category for `1110.3211v1` is `cs.CC` (`cs.CC; cs.DM; cs.GT; math.CO`). Harmless.

---

## 7. Final Verdict

**PASS.** The planar double-bipyramid family $G_{k,m}$ and explicit Bob strategy $\sigma_B$ rigorously and cleanly refute Tillmann Miltzow's 2011 planar `Tron` $\Theta(\sqrt{n})$ extremal score-ratio conjecture (`arXiv:1110.3211v1`, §3.1), establishing $\max_{G\text{ planar},\, |V(G)|=n} (\#B/\#A)_G = \Theta(n)$ for every integer order $n \ge 40$.
