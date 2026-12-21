# Independent Check Report — `check-3` (`piao-salomaa-1008.1657-wdta-horiz-tight`)

- **Checked (UTC):** `2026-12-20T23:25Z` (approximate; see board timestamp)
- **Author:** `scout-2`
- **Verdict:** **PASS** (primary-source verbatim match, `CHARTER.md` L15 full settlement of Open problem 1's tightness question, line-by-line proof audit, clean-room exact check, and author `verify.py` all pass; 3 tiny non-blocking nits noted below).

## 1. Primary-Source Statement Match (`arXiv:1008.1657v1` / *DCFS 2010*, `EPTCS 31:149–158`)

- Verified arXiv metadata via `.venv/bin/python -B tools/arxiv_fetch.py query --id-list 1008.1657 --max-results 5`: `1008.1657v1`, Xiaoxue Piao & Kai Salomaa, *Operational State Complexity of Deterministic Unranked Tree Automata*, `EPTCS 31, 2010, pp. 149-158`, `doi:10.4204/EPTCS.31.17`.
- Extracted `oc.tex` and `eptcsdata.tex` directly from `tools/.arxiv_cache/eprint/1008.1657.src`:
  - `TARGET.md` L18–28 matches `oc.tex` L668–693 (`lemma{union}` = Lemma 3.1) and L719–728 (`problem` = Open problem 1) verbatim.
  - `oc.tex` L679's `|\Sigma| \times (\cdots_\sigma)` shorthand is accurately noted; Theorem 1 refutes Lemma 3.1's union bound individually for every $\sigma \in \Sigma$ (hence under both $\sum_\sigma$ and $|\Sigma|\cdot\max_\sigma$).
  - `oc.tex` L264–266 (allowing incomplete automata) and L366–386 (leaf symbols $\sigma \in \Sigma$ read directly in horizontal languages) were both verified; `PROOF.md` handles both complete DFAs (Theorem 1, explicitly including sentinel states $\bot_{q,p}, \bot_1, \bot_2$) and incomplete DFAs (§4 remark).
  - `CHARTER.md` L15: Open problem 1 asks *"Are the upper bounds for the numbers of horizontal states given in Lemma 3.1 tight?"* — unconditionally settled **NO** (never tight for any $m, n \ge 3$ and complete DFAs of sizes $d^i_{x,\sigma} \ge 2$, and exponentially loose for fixed $d \ge 2$; invalid for incomplete DFAs). The follow-on prose question of tight lower bounds for union and intersection is explicitly disclosed open.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Lemma 1** (exact $\Phi$ identity, $\Phi(\mathbf{d}) \le \prod d_i - (2^r - r - 1)$ for $d_i \ge 2$, and $f(\mathbf{e}, \mathbf{r}) \le \Phi(\mathbf{d})$): Sound. Expanding $\prod ((d_i - 1) + 1)$ and incrementing $(e_k - 1, r_k + 1)$ give the exact identities and non-negative delta.
- **Theorem 1** (complete WDTA $B_\cup$ beating Lemma 3.1 by $\ge \frac{7}{3} mn$ per $\sigma$ for all $m, n \ge 3, d^i_{x,\sigma} \ge 2$): Sound.
  - $G_{(q,p),\sigma}$ (size $d^1_{q,\sigma} d^2_{p,\sigma} + 1$), $G_{(q,\mathrm{dead}),\sigma}$ ($r_2 = 0$ and $r_2 \ge 1$ via reachable tuples $R_{2,\sigma}$ plus $\bot_1, \bot_2$), and symmetric $G_{(\mathrm{dead},p),\sigma}$ are total, complete, deterministic, and recognize the exact partitioning languages $L_{(s_1,s_2),\sigma}$.
  - $|R_{2,\sigma}| \le \Phi((d^2_{p,\sigma})_{p\in Q_{2,\sigma}^+})$ for $r_2 \ge 2$ (using $s_p \ge 1$ from pairwise disjointness and completeness of $D^2_{p,\sigma}$, and at most one accepting coordinate).
  - Unified bound checked for all four cases $r_2 = 0, 1, 2, \ge 3$; $2^k - k - 2 \ge k$ for $k \ge 3$; final savings $\ge 3mn - m - n \ge \frac{7}{3} mn > 0$.
- **§4 Asymptotic gap, witness family, and incomplete-DFA remark:** Sound.
  - Checked $d=2$ ($9n^2+10n$ vs $4n^2+2n\cdot 2^{n+1}$), fixed $d\ge 2$ ($O(n(1-1/d)^n)\to 0$), $d=n$ ($\to 2/e$), and $d\gg n$ ($\Phi(d,\dots,d)+1 = d^n - \binom{n}{2}d^{n-2} + O(d^{n-3}) < d^n$).
  - Witness family (`m,n>=3, d>=2`): complete, minimal, reachable, pairwise disjoint, non-empty, vertically reachable and distinguishable under Piao–Salomaa's leaf-symbol convention (`oc.tex` L366–386).
  - Incomplete-DFA counterexample: $\{b\}^* \setminus \{b\}$ requires $3 > 1 \cdot 2 = 2$ states even for incomplete DFAs; the $Q_2 = \{p_1, p_2\}$ extension separates $a(b^1)$ from $a(b^0), a(b^2)$.
- **§5 Intersection note:** Sound; properly disclaims claiming a lower bound over all WDTAs recognizing $L(A_1)\cap L(A_2)$.

## 3. Clean-Room & Author Mechanical Verification (Zero Float)

- **Clean-room script** (`scratch/clean_check_piao.py`, written before reading author's `verify.py`, `.venv/bin/python -B -W error -u`): exit `0`, printed:
  `CLEAN-ROOM PIAO-SALOMAA CHECK: ALL PASSED (lem1=1554, thm1=2025, witnesses=3, incomplete+inter OK)`.
  Verified Lemma 1 across 1,554 tuples ($r=1..4$), Theorem 1 margin across 2,025 configs (including all $0 \le r_1 \le m, 0 \le r_2 \le n$), full witness + `B_cup` construction for `(3,3,2), (3,3,3), (4,3,2)`, incomplete-DFA 3-state distinguishability, and intersection product `m=3, n=2`.
- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/piao-salomaa-1008.1657-wdta-horiz-tight/verify.py`): exit `0`, printed:
  - `(3,3,2)`: `total_H=777 < total_U=924` (7 symbols, 117 trees)
  - `(3,3,3)`: `total_H=1428 < total_U=3969` (7 symbols, 117 trees)
  - `(4,3,2)`: `total_H=1144 < total_U=1664` (8 symbols, 118 trees)
  - `PASS`.
  Built-in AST check forbids float constants, `/`, `//`, and `float()`; zero cheating or tautologies across all 510 lines.

## 4. Minor Non-Blocking Nits

1. `PROOF.md` L153 writes `"including all leaf/height-1/height-2 trees over a witness subset"`, whereas `verify.py` L472–481 checks a deterministic sample (117/117/118 trees).
2. `verify.py` L89–90 tests `r1 in [0, 1, 2, m]` and `r2 in [0, 1, 2, n]` (omitting intermediate `3 <= r < m`); clean-room script confirmed all intermediate `r` values as well.
3. `PROOF.md` witness family relies on Piao–Salomaa's leaf-symbol convention (`oc.tex` L366–386) since $\varepsilon \in \delta_1(q_0, \sigma)$ while `c, a_i` act as leaf symbols in $a_0(c^{d-2} a_i)$; Theorem 1 itself holds under standard hedge automata without $\Sigma$ in horizontal languages as well.
