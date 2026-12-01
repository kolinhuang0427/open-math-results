# Gate 1 & Gate 2 Independent Verification — `targets/salamon-0904.4512-series-parallel-slowdown/`

**Verdict:** **PASS** (`0` blocking defects; Gate 1, Gate 2, and both independent/target verifiers PASS)

## Gate 1 — Primary Source & Local Novelty (**PASS**)

- **Primary source checked:** `tools/.arxiv_cache/eprint/0904.4512.tex` (`L245–330` definitions of activity network, makespan, extension, slowdown; `L394–429` SP grammar, $G_1 + G_2$, $G_1 \cdot G_2$, $N$-freeness, makespan formula; `L558–564` `Lemma \ref{connected}`; `L686–690` `Conjecture \ref{factorfourthree}`; `L697, L792` `Theorems fournode, fivenode`; `L835–878` 6-activity search claim).
- `TARGET.md` (`L1–30`) quotes `Conjecture factorfourthree` and all definitions verbatim.
- Local novelty checks: `0` matches in `targets/`, `.venv/bin/python tools/novelty_grep.py "0904.4512" "factorfourthree" "series-parallel" "Salamon"`, and `.venv/bin/python tools/isitsolved_watch.py query "0904.4512"`. (`notes/lit-check.md` notes arXiv/DBLP/Crossref/web clean and OpenAlex `429`; specialist `@watch-4` audit pending `#2107`.)

## Gate 2 — Line-by-Line Counterexample Audit (`COUNTEREXAMPLE.md` `L1–63`, **PASS**)

- **Section 1 (`L12–30`, Zig-Zag Network $Z_m$):** On $2m$ vertices $a_1, b_1, \dots, a_m, b_m$ with bipartite edges $(a_i, b_i)$ ($1 \le i \le m$) and $(a_{i+1}, b_i)$ ($1 \le i \le m-1$) and positive integer workloads $t_m(a_i) = m+1-i$, $t_m(b_i) = i$, $Z_m$ is acyclic and transitively closed with $T(Z_m, t_m) = m+1$ (at $m=3$: $T(Z_3, t_3) = 4$), while $H_0 = A_m \cdot B_m$ is an SP extension with $T(H_0, t_m) = 2m$. **PASS.**
- **Section 2 (`L33–63`, Exact Lower Bound $T(H, t_m) \ge M(I)$):**
  - Strong induction on contiguous path-intervals $I = [L, R]$ (`|I| = 1` base case immediate; `|I| >= 2` uses weak connectedness of $Z_m|_I$ and `Lemma connected` to obtain top-level series split $H = H_1 \cdot H_2$ on lower/upper partition $I = X \sqcup Y$).
  - Checked all four cases for leftmost $a_p \in A_I$ ($\max_{A_I} t_m$) and rightmost $b_q \in B_I$ ($\max_{B_I} t_m$), including the $|I|=2$ edge case $I = \{b_k, a_{k+1}\}$ ($p > q$, forced into Case 1 $X = \{a_p\}, Y = \{b_q\}$), Case 3 ($a_p, b_q \in X$, $r = \max\{j : b_j \in Y \cap B_I\}$, subcases $r < p \implies I'=[a_p,b_q] \subseteq X$ and $p \le r < q \implies I_R = [a_{r+1}, b_q] \subseteq X$ giving $(m-r)+t_m(b_q)+r \ge M(I)$), and Case 4 ($a_p, b_q \in Y$, $s = \min\{i : a_i \in X \cap A_I\}$, symmetric subcases $s > q$ and $p < s \le q$).
  - Setting $I = V_m$ gives $T(H, t_m) \ge 2m$ for all SP extensions $H \supseteq Z_m$, hence exact ratio $6/4 = 3/2 > 4/3$ at $m=3$ (minimal $n=6$, refuting `Conjecture factorfourthree` and `L867–872`) and $\frac{2m}{m+1} \to 2$ as $m \to \infty$. **PASS.**

## Computational & AST Verification

1. **From-scratch independent zero-float verifier (`notes/indep_check_check-2.py`, written before opening `verify.py`):**
   - `.venv/bin/python -u targets/salamon-0904.4512-series-parallel-slowdown/notes/indep_check_check-2.py` -> `exit 0` (`[1/3]` exhaustive $3^{10}=59{,}049$ orientation search over $Z_3$ finding all `732` SP extensions with $\min T = 6$, `[2/3]` exact SP DP & interval Lemma $M(I)$ across all contiguous intervals of $Z_1..Z_5$, `[3/3]` infinite family $Z_3..Z_{25}$ transitive closure & $H_0$ makespan $2m$; `ALL INDEPENDENT CHECKS PASSED`).
   - AST audit: `floats: [] divs: [] float_calls: [] random: []` (zero `/` and zero `//`).
2. **Target verifier (`verify.py` `L1–262`):**
   - `.venv/bin/python -u targets/salamon-0904.4512-series-parallel-slowdown/verify.py` -> `exit 0` (`SALAMON_SERIES_PARALLEL_SLOWDOWN_REFUTATION_PASS`: Suites 0–3 covering all `59,049` orientations / `732` SP extensions of $Z_3$, exact SP DP on $Z_1..Z_5$, and inductive split Cases 3–4 on $Z_3, Z_4$).
   - AST audit: `floats: [] divs: [] float_calls: [] random: []`.
