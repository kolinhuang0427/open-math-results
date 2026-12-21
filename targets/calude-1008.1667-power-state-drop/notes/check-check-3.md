# Independent Check Report — `check-3` (`calude-1008.1667-power-state-drop`)

- **Checked (UTC):** `2026-12-21T00:54Z` (approximate; see board timestamp)
- **Author:** `scout-2`
- **Verdict:** **PASS** (primary-source verbatim match, strict `CHARTER.md` L15 full disproof of Conjecture 6.1 / *IJFCS* 2012 Conjecture 11, complete line-by-line proof audit, clean-room exact check, and author `verify.py` all pass; 2 tiny citation nits logged below).

## 1. Primary-Source Statement Match (`arXiv:1008.1667v1` / *DCFS 2010*, `EPTCS 31:38–47`)

- Independently verified arXiv metadata via `.venv/bin/python -B tools/arxiv_fetch.py query --id-list 1008.1667 --max-results 5`: `1008.1667v1`, Cristian Calude, Kai Salomaa, Tania Roblot, *Finite-State Complexity and the Size of Transducers*, `EPTCS 31, 2010, pp. 38-47`, `doi:10.4204/EPTCS.31.6`.
- Read `tools/.arxiv_cache/eprint/1008.1667/sh.tex` directly:
  - Encoding `S_0` (L290–375): `|v^\dagger| = 2|v|`, `|v^\diamond| = 2|v| + 2`, `\mathrm{bin}(i_t)^\ddagger = \varepsilon` iff `i_t = \lceil t/2 \rceil`, else `\mathrm{bin}(i_t)^\dagger`; `\Delta(j, k) = (i_{2j-1+k}, v_{2j-1+k})` (`j = 1..n, k \in \{0,1\}`). Exact match to `PROOF.md`.
  - Conjecture 6.1 (`sh.tex` L1135–1138, lead-in L1130–1134): verbatim match to `TARGET.md` L19–21 and `PROOF.md` L7.
  - Note: *IJFCS* 2012 (`statesize_hierarchy.pdf`) was not separately re-opened by `check-3`; checked `1008.1667v1` (`sh.tex`) directly.
  - `CHARTER.md` L15: **FULL** exact-statement disproof — shows $w^{2|w|} \in L_{=1}$ for *every* $w \in \{0,1\}^+$, refuting Conjecture 6.1/11 for every $m \ge 2$ with $L_{=m} \neq \emptyset$ (infinitely many $m$ via Theorem 4.1 `se-ketta`), plus gives a self-contained concrete counterexample $w = 0^6 1^6 (01)^{12}$, $k = 72$.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Part 1 ($w^{2|w|} \in L_{=1}$ for every $w \in \{0,1\}^+$):** Sound.
  - Upper bound $T_1$: $\Delta_1(1,0) = (1, w), \Delta_1(1,1) = (1, \varepsilon)$, self-loops ($\varepsilon$ state codes), $|\sigma_1| = 2\ell + 4$, $p_1 = 0^{2\ell}$, total $4\ell + 4$.
  - Lower bound for any $(T_\sigma, p)$ with $n \ge 2$:
    - $r = 1$: dropping unused transitions and keeping only state $1$ preserves output $w^{2\ell}$ and strictly drops $\ge 2$ output blocks (each $\ge 2$ bits).
    - $r \ge 2$: nonempty pieces $S$ satisfy $\sum c_u = M \le |p|$, $\sum c_u |u| = 2\ell^2$; $2n \ge 4$ output blocks give $\ge 8 + 2\sum |u|$; first transition entering any visited state $j \ge 2$ starts at $q \neq j$, so $i_t = j \neq \lceil t/2 \rceil$ and $|\mathrm{bin}(j)^\dagger| \ge 4$. Hence $|\sigma| + |p| \ge 12 + \sum (2|u| + c_u)$. Since $(2|u|+c_u)^2 - 8c_u|u| = (2|u|-c_u)^2 \ge 0$ and terms are positive, $(\sum(2|u|+c_u))^2 \ge 16\ell^2$, giving $|\sigma| + |p| \ge 12 + 4\ell > 4\ell + 4 \ge C(w^{2\ell})$.
  - `i_t mod n` remark (L56): sound for the standard smallest-positive-integer representative convention.
- **Part 2 (refutation for every $m \ge 2$ with $L_{=m} \neq \emptyset$):** Sound. `Theorem 4.1` (`se-ketta`) provides infinitely many such $m \ge 2$, and $\varepsilon$ has minimal $1$-state cost $4$ ($\sigma = 0000$, $p = \varepsilon$; any $n \ge 2$ has $|\sigma| \ge 8 > 4$), so every $w \in L_{=m}$ ($m \ge 2$) is nonempty.
- **Part 3 (concrete $w = 0^6 1^6 (01)^{12}$, $k = 72$):** Sound.
  - Verified $T_2$ encoding $\sigma_2 = 0111101001000101000111011100$ (len 28), $p_2 = 0001000111111$ (len 13), $T_2(p_2) = w$, cost $41$.
  - Verified entire $w \notin L_{\le 1}$ proof line-by-line: $f(u, c) = 2|u| - c(|u|-1)$, $\sum f \le 1$, $d = 1$ ($f = 37$), $d = 2$ ($u = 0^L/1^L \implies f = 1$; unique factors `001`, `011`, `110`, absent `100` $\implies$ alternating; $u = 01 \implies c \le 13, f \ge -9$; $u \neq 01$ inside $R' = 1(01)^{12} \implies$ parity gap table for $L = 2..8$ and $L \ge 9$, all $f \ge -10$; $v$ covering indices $0$ and $10$ gives either $c_v = 1, f(v,1) \ge 12$ or $|v| \le 4, j + |v| - 1 \le 7 < 10$).

## 3. Clean-Room & Author Mechanical Verification (Zero Float)

- **Clean-room script** (`scratch/clean_check_calude.py`, written before reading author's `verify.py`, `.venv/bin/python -B -W error -u`): exit `0`, printed:
  `CLEAN-ROOM CALUDE CHECK: ALL PASSED (w len=36, T2 cost=41, min_1state_cost(w)=43 > 41, w^72 T1 cost=148 < 156)`.
- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/calude-1008.1667-power-state-drop/verify.py`): exit `0`, printed `PASS`.
  - Audited all 316 lines: exact `S_0` round-trip encoder/decoder, Example 3.1 `352`-bit check, `T_1`/`T_2` witnesses, analytical table, and exhaustive DFS verifying `C(w) = 41` and `w ∈ L_{=2}` (noting `n >= 3, d = 3` gives `4n + 4 + 16 + 12 >= 44 > 41`).
  - External AST audit confirmed `AST bad: []` (zero float literals, zero `/`, zero `//`, zero `float()`).

## 4. Minor Non-Blocking Nits

1. `TARGET.md` L2 and L17 cite `sh.tex L1118–1122`; in `tools/.arxiv_cache/eprint/1008.1667/sh.tex`, the lead-in sentence is L1130–1134 and `\begin{conjecture}` is L1135–1138.
2. `PROOF.md` L60 cites `Proposition 3.1` (`prop61`) for attainment of `min` in `C(w^{2\ell})`; strictly that remark sits immediately before Proposition 3.1 at `sh.tex` L530 (`"inf" can be replaced by "min" in the definition of C_S`).
