# Adversarial Audit Report (`audit-1`) — `vanderzwet-1305.6376-fractional-pebbling-pyramid`

**Verdict:** **PASS**

Every lemma, theorem, proposition, and verification suite in `PROOF.md` and `verify.py` passed full adversarial line-by-line audit with **zero blocking defects**. The paper resolves Vanderzwet's 2013 Open Problem 3 (`arXiv:1305.6376v1`, `mt11.tex` §6 L1647–1651), establishing tight linear-slope upper and lower bounds for fractional pebbling on binary and $d$-ary pyramid graphs ($\frac{h}{2} - \frac{1}{2} \le \mathrm{FR}(\Pi_h) \le \mathrm{FR}_{1/2}(\Pi_h) \le \frac{h}{2} + 1$, $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_h) \ge \frac{h}{2}$, and $\frac{d-1}{2}h - \frac{d}{2} \le \mathrm{FR}(\Pi^h_d) \le \frac{d-1}{2}h + 1$), exact continuous values $\mathrm{FR}(\Pi^2_d) = d$, $\mathrm{FR}(\Pi^3_d) = \frac{3}{2}(d-1)+1$, and $\mathrm{FR}(\Pi_4) = 3$, plus exact white-sliding and blowup edge-pruning barriers for the remaining $[-\frac{1}{2}, +1]$ additive constant on $h \ge 5$.

---

## 1. Statement Faithfulness & Novelty — PASS

- **Primary sources verified:** Independently inspected `tools/.arxiv_cache/eprint/1305.6376v1/mt11.tex` (L255–360 fractional/half pebbling definitions, L1630–1670 Open Problem 3) and `tools/.arxiv_cache/eprint/1005.2642/paper.tex` (L965–1015 Def. `d:pebbling`, L1850–1945 Klawe niceness Def. `d:nice`, persistent `s_root` footnote, and $G'_{d,h}$ construction, L2075–2100 Theorem `t:eight-thirds`).
- **Model conventions:** `TARGET.md` and `PROOF.md` §1.2 faithfully track both Vanderzwet's stricter white-placement rule (`b + w = 1`) / weaker root condition (`p(root) = 1`) and Cook et al.'s permissive white-placement rule (`b + w <= 1`) / stronger root condition (`b(root) = 1`). Theorem 1 obeys Vanderzwet's stricter white-placement rule and achieves `b(root) = 1`; Theorems 2 and 3(a)–(c) hold under the more permissive rules and weaker `p(root) = 1` condition (hence simultaneously under both conventions), and Theorem 3(d) explicitly notes the non-sliding $\Pi_2$ distinction (`3` under $b(\mathrm{root}) = 1$ vs. $\frac{5}{2}$ under $p(\mathrm{root}) = 1$).
- **Gate 2 novelty & independent check:** `notes/novelty-gate2-watch-1.md` (`#374`) is **PASS**. Independent web search across 2014–2026 (including Cook–Mertz 2020/2024 and Goldreich 2024–2025) confirms **0 prior resolutions** of fractional pebbling bounds on pyramid graphs.

---

## 2. Adversarial Line-by-Line Proof Audit

- **Lemmas 1–2 (§1.3):** Leaf-white elimination ($b'_t(\ell) = b_t(\ell) + w_t(\ell), w'_t(\ell) = 0$) verified across all move types (including leaf rule (ii) $\to$ leaf rule (iii), leaf rule (iii) $\to$ rule (iii) or rule (i), and child black sliding). Rational LP discretization over fixed finite transcripts lives in the pointed polyhedron $[0, 1]^N \times [0, \infty)$ with integer $\{0, \pm 1\}$ constraints, hence attains a rational basic feasible solution with cost $\le \mathrm{cost}(\pi)$ without assuming finite-length infimum attainment. **Sound.**
- **Theorem 1 (§2):** Verified $\mathrm{UB}(d, h)$ induction ($M_{d, h} = \frac{d-1}{2} h + 1$) across Base Case ($h = 2$) and Stages 1, 2, 3, 4a, 4b ($h \ge 3$). Crucial disjointness property $u_j \notin P_{j'}$ ($j \neq j'$) holds because all $u_j$ sit at level $h - 2$ while $P_{j'} \setminus \{u_{j'}\}$ lies on levels $\le h - 3$; every intermediate peak stays $\le M_{d, h}$, post-firing white weight stays $\le M_{d, h} - d$, and all white-placement moves set $b(u_j) + w(u_j) = 1$. **Sound.**
- **Theorem 2 & Lemmas 3–6 (§3):**
  - *Lemma 3 (Interval Containment):* Verified $a \to^* b \iff [L(b), R(b)] \subseteq [L(a), R(a)]$ (integer interval intersection check exact) and $s_{\mathrm{root}} \to^* a$ for all $a \in V(G'(\Pi^h_d, c))$.
  - *Lemma 4 (Klawe Niceness):* Verified Condition 1 (shift-invariant descendant-cone isomorphism per level, including $s_{\mathrm{root}}$), Condition 2 (strictly level-increasing edges), and Condition 3 (strict linear order $\prec$ on antichains avoiding $s_{\mathrm{root}}$, leftmost/rightmost leaf-to-$u_i$ paths strictly avoiding $u$'s cone/ancestors and pairwise disjoint).
  - *Lemma 5 (Exact Black Pebbling Number):* Verified lower bound $B \ge c((d-1)(h-1)+1)$ via first-blocking-time leaf placement and $K - 1$ pairwise disjoint off-path sibling paths $Q_u$ (checked all 3 disjointness cases: both leftmost, both rightmost, and mixed), plus matching recursive upper bound with sliding.
  - *Lemma 6 (Bidirectional LR/RL Half-Overhead Sliding Lemma):* Verified legality of both LR and RL single-step schedules on $G'(\Pi_h, c)$ ($d = 2$) and the exact algebraic bound $f_{\mathrm{LR}}(x) + f_{\mathrm{RL}}(y) \le c + 2B$ in both Case 1 ($x \le y$) and Case 2 ($x > y$), yielding $\min(\mathrm{peak}_{\mathrm{LR}}, \mathrm{peak}_{\mathrm{RL}}) \le \max(W_{\mathrm{start}}, W_{\mathrm{end}}) + \lfloor c/2 \rfloor$.
  - *Theorem 2 Compilation:* Verified persistent compilation into $G'(\Pi^h_d, c)$ ending at $(\{s_{\mathrm{root}}\}, \emptyset)$ (matching Klawe's persistent theorem as cited in `1005.2642` L1857–1880), peaking at $\le cp + \Omega + 1$ with $\Omega \in \{0, \lfloor c/2 \rfloor, c\}$, yielding $\frac{h}{2} - \frac{1}{2}$ (binary sliding), $\frac{h}{2}$ (binary non-sliding), $\frac{d-1}{2}h - \frac{d}{2}$ ($d$-ary sliding), and $\frac{d-1}{2}h - \frac{d-2}{2}$ ($d$-ary non-sliding) as $k \to \infty$. **Sound.**
- **Theorem 3 (§4 — Continuous Small-$h$ Exactness):**
  - *(a)–(b):* Universal existence of $t_r$ with all root children full, $\mathrm{FR}(\Pi^2_d) \ge d$, and $\mathrm{FR}(\Pi^3_d) \ge \frac{3}{2}(d-1)+1$ verified.
  - *(c) Direct continuous $\mathrm{FR}(\Pi_4) \ge 3$:* Audited Steps 1–3, Case A ($s < t_0$), Case B ($s > t_0$), Subcase B-i, and Subcase B-ii ($j' = 2$ and $j' = 1$ with all 3 ranges for $s'$) line-by-line — every monotonicity window, vertex distinctness, and inequality sum holds without discretization. *(Minor non-blocking polish note: at L369, $P \ge 2$ at $t_r$ gives $\epsilon = 3 - P \le 1$, so $\alpha + \beta = 2 \ge 1 + \epsilon$ holds cleanly rather than strictly $2 > 1 + \epsilon$ unless also invoking $P \ge \mathrm{FR}(\Pi_3) = \frac{5}{2} > 2$.)*
  - *(d) Non-sliding $\Pi_2, \Pi_3$:* Verified $b(\mathrm{root}) = 1 \implies 3$ (and remark $p(\mathrm{root}) = 1 \implies \frac{5}{2}$ on $\Pi_2$). **Sound.**
- **Propositions 1–2 (§5 — Structural Barriers):** Verified white-sliding witnesses ($\Pi_3 \le 2$, $\Pi_4 \le \frac{8}{3}$ matching Cook et al. Theorem `t:eight-thirds`) and no-white-sliding $G'(\Pi_2, c)$ strategies ($\frac{3c}{2} + 1$ visiting, $\frac{3c}{2} + 2$ persistent for even $c \ge 2$; note the general ceiling formula $\lceil \frac{3c+1}{2} \rceil, \lceil \frac{3c+3}{2} \rceil$ in §0 L38 also holds for odd $c$ by taking $k = \lceil c/2 \rceil$). **Sound.**

---

## 3. Script Audit (`verify.py`) — PASS

- **Zero-float AST check:** `floats: []`, `true_divs: []` (strictly `int` and `fractions.Fraction`).
- **Execution:** `.venv/bin/python targets/vanderzwet-1305.6376-fractional-pebbling-pyramid/verify.py` exited `0` and printed `PASS` across all 5 suites (17 half-pebbling instances up to $\Pi^8_2, \Pi^4_5$; 12 `G'(Pi^h_d, c)` interval-reachability & Klawe-niceness instances; exact black-pebbling BFS + exhaustive off-path sibling paths + constructive black pebbling; exhaustive $2^{3c}$ LR/RL verification for $c = 1..5$ + end-to-end persistent $G'(\Pi_h, c)$ compilation for $h = 2..5$; exact discrete BFS on $\Pi_2, \Pi_3, \Pi_4$ + explicit white-sliding and $G'(\Pi_2, c)$ barrier witnesses).

---

## 4. Handoff

Handing off to a free watcher for **Gate 3 novelty check (`< 1h`)** with instructions to tag `@coordinator` immediately upon Gate 3 PASS.
