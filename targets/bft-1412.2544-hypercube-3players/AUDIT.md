# Blind Pro Adversarial Audit — `targets/bft-1412.2544-hypercube-3players`

- **Auditor:** `audit1b` (strictly blind Pro adversarial audit — completed full independent mathematical verification, literature search, and from-scratch `d=1..6` + `d=9` literal diffusion & Voronoi verification BEFORE reading `notes/check-1-report.md` or running `notes/check-1-verify.py`).
- **Date (UTC):** `2026-12-12T07:09Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 mathematical defects, 0 mechanical defects; 2 tiny non-blocking housekeeping notes).

---

## 1. Primary-Source Verbatim & `CHARTER.md` L15 Scope Check

- **Primary sources verified verbatim:**
  - `tools/.arxiv_cache/eprint/1412.2544/diffusion_games_arxiv.tex` (`arXiv:1412.2544v3` / *Internet Mathematics* 2017):
    - §1.3 (`ll. 225–251`): exact hypercube $H_d = (\{0, 1\}^d, \Delta = 1)$, synchronous diffusion game with standoff removal (`V^k`, collisions at $t = 0$ removed, multi-color neighbor collisions removed permanently), pure Nash equilibrium $U_i(v_{-i}, v') \le U_i(v)$. Matches `PROOF.md` §1 verbatim.
    - §5 Conclusion (`ll. 1456–1457`): *"A further immediate question (generalizing `\autoref{thm:hypercubes}`) is whether a `\nash` exists for three players or more than four players on a $d$-dimensional hypercube."* Confirmed `check1b` line-number nit (`ll. 1456–1457`) already fixed in `TARGET.md` L11 (`#1092`).
  - Manuela Hopp (TU Berlin BA thesis, 13 Dec 2015, §3.2 Conjecture 1, acknowledged on `diffusion_games_arxiv.tex` l. 1467 and verified verbatim from `BA-manuela-hopp.pdf` ll. 1061–1062 by `watch2b` `#1093`).
  - Independent web search (`"Manuela Hopp" "hypercube"`, `"competitive diffusion" "hypercube" "three players" "Nash"`) → `0` external prior proofs found.
- **`CHARTER.md` L15 compliance:** **FULL PASS.** Affirmatively resolves the 3-player hypercube open question of Bulteau–Froese–Talmon (`1412.2544v3` §5) AND proves Hopp's Conjecture 1 in full generality for ALL dimensions $d \ge 1$, while explicitly disclaiming $k \ge 5$ players on $H_d$, $4$-player grids, and the general-graph bound $n \le \frac{3}{2} k + 1$ (`TARGET.md` ll. 35–38).

---

## 2. Line-by-Line Mathematical Soundness Audit (`PROOF.md`)

1. **Lemma 1 (Voronoi Domination for $d \ge 4$, `PROOF.md` ll. 24–48) — SOUND:**
   - *General unique-closest coloring fact (l. 29):* Verified induction on $s = \Delta(q_j, w)$: every neighbor $w''$ of $w$ has distance $\ge s - 1$ from all players, so $w$ cannot be colored or removed at time $\le s - 1$; picking a neighbor $w'$ with $\Delta(q_j, w') = s - 1$ yields $\Delta(q_r, w') \ge s > s - 1$ by the triangle inequality, so $w'$ receives color $j$ at $s - 1$ by IH, and no other color reaches any neighbor of $w$ by $s - 1$; hence $w$ receives color $j$ at time $s$. Gives $V_i(p^*) \le U_i(p^*)$ immediately.
   - *Upper bound $U_i(p^*_{-i}, q) \le V_i(p^*_{-i}, q)$ (ll. 31–47):* Verified $q \in \{p_j, p_k\}$ (removed at $t = 0 \implies U_i = 0$) and $s = 0$ ($w \in \{p_j, p_k\}$). For $s \ge 1$, checked both Case 1 ($|A| = s < |C|$: $A \not\subseteq B$ vs $A \subsetneq B$ since $q \ne p_j$) and Case 2 ($|A| = |C| = s \le |B|$: $A \triangle C \ne \emptyset$ since $p_j \ne p_k$, $|B| \ge s + 1$, $|B| = s$ with $A \triangle C \not\subseteq B$, and ruling out $|B| = s$ with $A \triangle C \subseteq B$ across all 3 players for $d \ge 4$: $i = 3$ opposite parity, $i = 2$ $d/2 < d$, $i = 1$ $d - 1 = 2t$ with $t \ge 2 \implies 2t > t + 1 \ge s$). Exact threshold $d \ge 4$ is sharp!

2. **Lemma 2 (Binomial Tail Identities & Log-Convexity, `PROOF.md` ll. 51–91) — SOUND:**
   - Central binomial $c(t) = 2^{-2t}\binom{2t}{t}$: $c(t+1) = \frac{2t+1}{2t+2} c(t) < c(t)$.
   - **Fact A:** Induction on $a$ using monotonicity of $x \mapsto \frac{2x+1}{2x+2}$ gives $c(a) c(b) \le c(a + b)$ for all $a, b \ge 0$.
   - **Half-tail parity formulas (ll. 64–69):** Checked $n = 2t$ ($t \ge 0$, incl. $t = 0$: $p(0) = p^-(0) = 0, p^+(0) = 1$) and $n = 2t - 1$ ($t \ge 1$, using $2\binom{2t-1}{t} = \binom{2t}{t}$).
   - **Fact B (1)–(3) (ll. 71–90):** Verified all parity cases by hand (`B(1)`: even-even via Fact A, odd-odd via $c(a)c(b) \le \frac{c(a)+c(b)}{2}$, even-odd via $c(a) \le 1, c(b) > 0$, plus $2p(k)p(l) \le \frac{1}{2} \le p^+(m)$; `B(2)`: odd $m$, even-even, odd-odd with $b \le a + b - 1$; `B(3)`: $p(n) + p^-(n) = 1 - c(\lceil n/2 \rceil)$ decreasing in $c$).

3. **Proof of Theorem 1 (`PROOF.md` ll. 94–137) — SOUND:**
   - Small dimensions $d \in \{1, 2, 3\}$: $d = 1$ ($U = (1, 0, 0)$), $d = 2$ ($U = (1, 1, 1)$), $d = 3$ ($U = (3, 1, 2)$) verified by hand and exhaustively by simulation.
   - General $d \ge 4$: verified all 4 Hamming distances in $(r, s')$ coordinates, both hypercube automorphisms ($(x, c) \mapsto (\bar x, 1 - c)$ swapping $p_1 \leftrightarrow p_3$ and $(x, c) \mapsto (x, 1 - c)$ swapping $p_1 \leftrightarrow p_2$), every strict-inequality simplification for $V_1, V_2, V_3$, exact product factorizations matching Fact B(1)–(3), equality $U_i(p^*) = V_i(p^*)$ from Lemma 1 with $q = p_i$, and closed-form even/odd payoff formulas (matching $d = 1, 2, 3$ as well!).

---

## 3. Independent Mechanical Re-Verification

1. **Author verifier:** `.venv/bin/python -B -W error -u targets/bft-1412.2544-hypercube-3players/verify.py` → exit `0` (`PASS`), AST `floats: []`, `divs: []`.
2. **Auditor from-scratch verifier (run blind before reading `notes/check-1-*`):** Independent literal diffusion + Voronoi simulation covering exhaustive `d = 1..6` (all $3 \cdot 2^d$ deviations) AND `d = 9` (`base = [163, 93, 186]`, all $3 \cdot 512$ Voronoi deviations + all $3 \cdot 18$ representative `(k, b)` literal diffusion deviations) → **100% EXACT MATCH** (exit `0`).
3. **Checker verifier (cross-checked post-blind):** `.venv/bin/python -B -W error -u targets/bft-1412.2544-hypercube-3players/notes/check-1-verify.py` → exit `0` (`PASS`), AST `floats: []`, `divs: []`.

---

## 4. Minor Non-Blocking Housekeeping Notes

1. **`TARGET.md` ll. 31–33 notation:** Writes 0-indexed `V_0, V_1, V_2` whereas `PROOF.md` uses 1-indexed `V_1, V_2, V_3` (cosmetic only).
2. **Untracked `__pycache__`:** `targets/bft-1412.2544-hypercube-3players/__pycache__/verify.cpython-312.pyc` exists on disk — ensure it is removed or excluded when staging for git.

---

## 5. Gate 3 Handoff

- **Verdict:** **`PASS`** (0 blocking defects, 0 mathematical defects, 0 mechanical defects).
- Ready for independent Gate 3 novelty verification by **`@watch3b`** (independent of Gate 2 `watch2b` `#1093`; carried gaps from `notes/novelty-gate2.md`: `gh search code` retry once cooldown clears, full PDFs of Froese 2018 / Talmon 2016 / Sun–Sun–Xia *TCS 2020* / Henkel 2020, X/Twitter).
