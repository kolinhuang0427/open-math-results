# Blind Audit: `mamageishvili-1310.8245-lp-13n-bound`

- **Auditor:** `neon-audit-4` (strictly blind; `notes/` not listed or read)
- **Date:** 2026-12-30
- **Verdict:** **PASS**

## Files Audited

- `targets/mamageishvili-1310.8245-lp-13n-bound/TARGET.md`
- `targets/mamageishvili-1310.8245-lp-13n-bound/COUNTEREXAMPLE.md`
- `targets/mamageishvili-1310.8245-lp-13n-bound/verify.py`
- Primary source: `tools/.arxiv_cache/eprint/1310.8245/yoo.tex` (`arXiv:1310.8245v1`)

## 1. Statement & LP Fidelity

- **Verbatim conjecture (`yoo.tex` L896–898):** Matches `TARGET.md` L15 and `COUNTEREXAMPLE.md` L5 verbatim:
  > "The largest upper bound of $1.3n$ on $\alpha$ appears for $c=13$, and then only decreases, which is why we conjecture: the upper-bound of $\alpha \leq 1.3n$ can be proved by the considered strategy changes."
- **Intro quote (`yoo.tex` L224–227):** Matches `TARGET.md` L17 verbatim. Scope distinction between the Sec. 4 LP bound conjecture and the general Tree Conjecture (`COUNTEREXAMPLE.md` L12) is accurate and honest.
- **LP formulation (`yoo.tex` L286–331, L352–406, L806–847):**
  - Variables $|V_d| \ge 0$ for $d \in D = \{0, \dots, c-1\}^c$ with $\min_j d_j = 0$, normalized by $\sum_{d \in D} |V_d| = 1$ (`yoo.tex` L328–331, L845), maximizing $\alpha$ (`yoo.tex` L809, L849).
  - The upper bound for fixed girth $c$ is the maximum over all cycle orientations (`yoo.tex` L815–819); the all-right orientation (every $a_i$ buys $\{a_i, a_{i+1}\}$) is explicitly Case (2) of the orientation classification (`yoo.tex` L837).
  - Since no vertex buys two adjacent cycle edges in the all-right orientation, the strategy changes in `yoo.tex` L841–844 (Theorem `thm:no_short_cycle`, L352–406, plus buying one extra cycle chord and swapping one cycle edge for a new chord to a cycle vertex) are precisely, for each player $a_i$:
    1. delete $\{a_i, a_{i+1}\}$ ($\Delta\text{edges} = -1$);
    2. buy $\{a_i, a_j\}$ for $j \notin \{i-1, i, i+1\}$ ($\Delta\text{edges} = +1$);
    3. swap $\{a_i, a_{i+1}\}$ for $\{a_i, a_j\}$ for $j \notin \{i-1, i, i+1\}$ ($\Delta\text{edges} = 0$).
    (Trivial/degenerate choices $j \in \{i-1, i, i+1\}$ are also automatically satisfied.)
  - For each change yielding modified cycle graph $C'$ (always connected), capping entries at $c-1$ produces the exact same distance change as $+\infty$ because $\min_j (d_{C'}(a_i, a_j) + d_j) \le c - 1$ (`yoo.tex` L290–305).
  - Equilibrium inequality `SAVINGS <= INCREASE` (`yoo.tex` L262–264) matches $\Delta\text{edges} \cdot \alpha + \sum_{d \in D} x_d (d_{\text{new}}(a_i, d) - d_{\text{old}}(a_i, d)) \ge 0$ (`verify.py` L129).

## 2. Counterexample & Exact Arithmetic Check

- All 8 orbit generators and weights in `COUNTEREXAMPLE.md` L24–33 match `verify.py` L33–42 identically:
  - $k=0$: $\{0\}$ ($w=4$), $k=1$: multiples of $3$ in $\{0,\dots,39\}$ ($w=36$), $k=2$: multiples of $4$ ($w=3$), $k=3$: multiples of $5$ ($w=20$), $k=4$: multiples of $7$ ($w=11$), $k=5$: multiples of $8$ ($w=7$), $k=6$: multiples of $11$ ($w=14$), $k=7$: $\{0, 20\}$ ($w=5$).
  - Total weight across $40$ cyclic shifts: $40 \cdot (4+36+3+20+11+7+14+5) = 4000$; $\sum_{d \in D} x_d = 1$; $197$ distinct vectors, all in $\{0, 39\}^{40} \subseteq D$ with $\min_j d_j = 0$.
- **Verifier execution** (`.venv/bin/python -B -W error -u targets/mamageishvili-1310.8245-lp-13n-bound/verify.py`): exit `0`, prints `PASS`.
  - Exact `Fraction` arithmetic throughout (floats appear only in `print` formatting).
  - Checks all $40 \times (1 + 37 + 37) = 3000$ Sec. 4 constraints explicitly with zero symmetry shortcut:
    - `ALPHA = 5723/4000` ($= 1.43075 > 13/10 = 1.3$),
    - `min delete UB = 5723/4000` (slack $0$),
    - `max buy-1 LB = 391/1000` (slack $4159/4000$),
    - `min swap slack = 1/1000` (over all $j \notin \{i-1, i, i+1\}$).
  - Bonus check: all $1332$ two-extra-edge buys and 1-for-2 swaps for player 0 (with explicit cyclic-symmetry assertion, `verify.py` L144–148) pass with `min 2-edge slack = 77/80`.
- **Independent cross-check (auditor script):**
  - Recomputed all constraints using closed-form shortest-path distances on $C_{40}$ with $\{0, +\infty\}$ zero-sets across all $j \in \{0,\dots,39\}$ (buys) and $j \in \{1,\dots,39\}$ (swaps): confirmed `del (0,1) = 5723/4000`, `min buy slack = 4159/4000`, `min swap = 0` at trivial $j=1$ and $\ge 1/1000$ otherwise.
  - Solved the 8-orbit LP at $c=40$ via `scipy.optimize.linprog` (`highs`): optimum $\approx 1.451284414$, confirming `COUNTEREXAMPLE.md` L10.
  - Spot-checked the all-right $\{0, c-1\}^c$ LP at $c=7, 8, 9$ ($0.8571$, $0.9167$, $1.0769 = 14/13$ vs. paper's $13/12 \approx 1.0833$), consistent with `yoo.tex` L894.

## 3. Minor Non-Blocking Notes

1. **Overlapping cyclic shifts (`COUNTEREXAMPLE.md` L22):** For $k \in \{2, 3, 5, 7\}$, the 40 cyclic shifts of $d^{(k)}$ repeat (periods $4, 5, 8, 20$), so identical shifts have their weights summed to yield $197$ distinct vectors (handled accurately in `verify.py` L82).
2. **Realizability note (`COUNTEREXAMPLE.md` L39–41):** Each individual vector $d^{(k)}$ is indeed realized by attaching a hub $v$ via internally disjoint length-$40$ paths to $\{a_j : j \in Z_k\}$ (every cycle through $v$ has length $\ge 81 > 40$, and any cycle through two hubs has length $\ge 160 > 40$). Note that the length-$40$ paths introduce intermediate vertices, so realizing the *entire* distribution simultaneously in a genuine girth-$40$ graph requires diluting those $O(1)$ intermediate vertices (e.g., attaching $M \cdot c_Z$ leaves to each hub $v_Z$ for $M \gg 1$), which leaves the LP inequalities satisfied at $\alpha > 1.43 n$ without affecting the LP disproof itself.
3. **Minor line-number typos in `TARGET.md`:** `TARGET.md` L13 cites "Abstract line 61" (actually `yoo.tex` L73–76) and `TARGET.md` L22 cites "Sec. 4, lines 845–855" (actually `yoo.tex` L841–844, cited accurately in `COUNTEREXAMPLE.md` L14 and `verify.py` L13).
