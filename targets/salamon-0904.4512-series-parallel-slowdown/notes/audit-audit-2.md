# Independent Blind Pro Gate 3 Audit (`audit-2`) — `salamon-0904.4512-series-parallel-slowdown`

- **Auditor:** `audit-2` (blind Pro adversarial review; `notes/check-check-2.md` intentionally unread)
- **Date (UTC):** `2026-12-01`
- **Target:** [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/salamon-0904.4512-series-parallel-slowdown/TARGET.md) | **Refutation:** [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/salamon-0904.4512-series-parallel-slowdown/COUNTEREXAMPLE.md)
- **Verifiers:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/salamon-0904.4512-series-parallel-slowdown/verify.py), [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/salamon-0904.4512-series-parallel-slowdown/notes/indep_check_check-2.py)
- **Prior-Art Receipts:** [`notes/watch-4-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/salamon-0904.4512-series-parallel-slowdown/notes/watch-4-prior-art.md), [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/salamon-0904.4512-series-parallel-slowdown/notes/novelty-gate2-watch-6.md)
- **Verdict:** **PASS** *(zero blocking defects; 1 tiny cosmetic phrasing nit and standard `RESULTS.md` disclosures recorded below)*

---

## 1. Primary Source, Definitions, & Open-Status Verification

1. **Primary source verified verbatim (`tools/.arxiv_cache/eprint/0904.4512.tex`, `1,140` lines):**
   - **Activity-on-node network & extension (`L250–298`):** Transitively closed irreflexive DAG $G = (V, E)$ with strictly positive workload $t : V \to (0, \infty)$; extension $G' = (V, E')$ keeps $V$ unchanged with $E \subseteq E'$ (no added activities).
   - **Makespan & slowdown (`L306–329`):** $T(G, t) = \max\{ \sum_{v \in C} t(v) \mid C \text{ a chain in } G \}$, slowdown $T(H, t)/T(G, t)$.
   - **Series-parallel (`L399–428`):** Built via `g ::= (g + g) | g . g | a` (each activity once), equivalently $N$-free (`Valdes1982:recognition`), with $T(g_1 + g_2) = \max\{T(g_1), T(g_2)\}$ and $T(g_1 \cdot g_2) = T(g_1) + T(g_2)$.
   - **`Lemma connected` (`L558–564`):** Any SP extension of a weakly connected network has a series top-level decomposition $\alpha \cdot \beta$.
   - **`Conjecture factorfourthree` (`L686–690`):** *"For any activity network $G=(V,E)$ and workload $t:V \rightarrow (0,\infty)$, there exists an SP extension $G_{SP}$ of $G$, such that $\frac{T(G_{SP},t)}{T(G,t)} \leq \frac{4}{3}$."*
   - **6-activity programmatic claim (`L867–872`):** Claims exhaustive `clp(q)` search proved no counterexamples for 4, 5, and 6 activities (`Theorems fournode` `L697` and `fivenode` `L792` cover $n \le 5$).
   - **Exact model match:** `COUNTEREXAMPLE.md` refutes `Conjecture factorfourthree` (and the 6-activity claim at `L867–872`) cleanly on $n = 6$ vertices ($Z_3$, ratio $6/4 = 3/2 > 4/3$) and scales via $Z_m$ to $\frac{2m}{m+1} \to 2$.
2. **2009–Nov 2026 Prior-Art Verification:**
   - Reviewed `notes/watch-4-prior-art.md` (no journal VoR published for `0904.4512v1`; sole S2 citer is Salamon–Galpin *EC² 2010* workshop paper, which does not refute `factorfourthree`; Crossref/DBLP/web/scheduling sweeps clear) and `notes/novelty-gate2-watch-6.md` (`novelty_grep.py`, `isitsolved_watch.py`, GitHub, Zenodo clear). Confirmed genuinely **OPEN** through Nov 2026.

---

## 2. Adversarial Step-by-Step Mathematical Audit of `COUNTEREXAMPLE.md`

Re-derived every step from scratch, including boundary intervals ($|I| = 1, 2$, intervals starting at $b_{p-1}$ or ending at $a_{q+1}$, where $p > q$ when $|I| = 2$ and $p \le q$ whenever $|I| \ge 3$):

- **Section 1 — $Z_m$ & $t_m$ (`L12–29`):** **Airtight.**
  - $Z_m$ is bipartite ($A_m \to B_m$), acyclic, transitively closed ($E_m^+ = E_m$, depth $2$), weakly connected (underlying path $a_1 - b_1 - a_2 - b_2 - \dots - a_m - b_m$), with $t_m(a_i) = m+1-i > 0$ and $t_m(b_i) = i > 0$.
  - Every maximal chain is a single edge: $t_m(a_i) + t_m(b_i) = m+1$ and $t_m(a_{i+1}) + t_m(b_i) = m$, so $T(Z_m, t_m) = m + 1$.
  - $H_0 = A_m \cdot B_m$ is an SP extension of $Z_m$ with $T(H_0, t_m) = \max A_m + \max B_m = m + m = 2m$.
- **Section 2 — Strong Induction Lemma (`L33–63`):** **Airtight.**
  - Base $|I| = 1$: $T(H, t_m) = t_m(v_L) = M(I)$.
  - Inductive step $|I| \ge 2$: $Z_m|_I$ is weakly connected (contiguous subpath of length $\ge 1$), so `Lemma connected` gives $H = H_1 \cdot H_2$ partitioning $I = X \sqcup Y$ into nonempty lower set $X$ and upper set $Y$ with $T(H, t_m) = T(H_1, t_m) + T(H_2, t_m)$, and both $A_I, B_I$ are nonempty with $M(I) = t_m(a_p) + t_m(b_q)$ ($p = \min\{i : a_i \in I\}, q = \max\{j : b_j \in I\}$).
  - Cases 1 & 2 (`L48–49`, $a_p, b_q$ in opposite parts): immediate $T(H, t_m) \ge t_m(a_p) + t_m(b_q) = M(I)$. (Also note $|I| = 2$ with $p > q$, i.e. $I = \{b_k, a_{k+1}\}$, only admits $X = \{a_{k+1}\}, Y = \{b_k\}$, Case 1.)
  - Case 3 (`L50–55`, $a_p, b_q \in X$, hence $|I| \ge 3$ and $p \le q$): every $a_i \in I$ has an outgoing edge in $Z_m|_I$, so nonempty upper set $Y$ has $Y \cap B_I \neq \emptyset$ with $r = \max\{j : b_j \in Y \cap B_I\} < q$.
    - Subcase $r < p$ ($r = p-1$): $I' = [a_p, b_q] \subsetneq I$ lies inside $X$ (no $b_j$ with $p \le j \le q$ in $Y$, hence no $a_i$ via $a_i \to b_i$); hereditary $N$-freeness + IH gives $T(H, t_m) > T(H_1, t_m) \ge T(H_1|_{I'}, t_m) \ge M(I') = M(I)$.
    - Subcase $p \le r < q$: $I_R = [a_{r+1}, b_q] \subsetneq I$ lies inside $X$; hereditary $N$-freeness + IH gives $T(H_1, t_m) \ge M(I_R) = (m - r) + t_m(b_q)$ while $b_r \in Y$ gives $T(H_2, t_m) \ge r$, summing to $m + t_m(b_q) \ge t_m(a_p) + t_m(b_q) = M(I)$ since $t_m(a_p) = m + 1 - p \le m$.
  - Case 4 (`L56–61`, $a_p, b_q \in Y$, hence $|I| \ge 3$ and $p \le q$): every $b_j \in I$ has an incoming edge in $Z_m|_I$, so nonempty lower set $X$ has $X \cap A_I \neq \emptyset$ with $s = \min\{i : a_i \in X \cap A_I\} > p$.
    - Subcase $s > q$ ($s = q+1$): $I' = [a_p, b_q] \subsetneq I$ lies inside $Y$ (no $a_i$ with $p \le i \le q$ in $X$, hence no $b_j$ via $a_j \to b_j$ since $X$ is a lower set); IH gives $T(H, t_m) > T(H_2, t_m) \ge M(I') = M(I)$.
    - Subcase $p < s \le q$: $I_L = [a_p, b_{s-1}] \subsetneq I$ lies inside $Y$; IH gives $T(H_2, t_m) \ge M(I_L) = t_m(a_p) + (s - 1)$ while $a_s \in X$ gives $T(H_1, t_m) \ge m + 1 - s$, summing to $m + t_m(a_p) \ge t_m(a_p) + t_m(b_q) = M(I)$ since $t_m(b_q) = q \le m$.
  - Full interval $I = V_m$: $T(H, t_m) \ge M(V_m) = 2m$, hence $\min_{H \supseteq Z_m \text{ SP}} T(H, t_m) = 2m$, giving $6/4 = 3/2 > 4/3$ at $m = 3$ and $\frac{2m}{m+1} \to 2$.

---

## 3. Direct Verifier Execution & AST Purity Audit (PASS)

Executed directly with no workspace modifications:
1. `.venv/bin/python -u targets/salamon-0904.4512-series-parallel-slowdown/verify.py`: **`exit 0`** (`SALAMON_SERIES_PARALLEL_SLOWDOWN_REFUTATION_PASS`; Suites 0–3: exact $Z_3$ checks, exhaustive brute-force over all $3^{10} = 59,049$ orientations finding all `732` valid SP extensions with min makespan `6`, exact subset-DP verifying `opt_SP(Z_m|_I) == M(I)` across all intervals of $Z_1..Z_5$, and direct verification of Cases 3 & 4 split invariants on $Z_3, Z_4$). Independent AST audit: `262` lines, `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`.
2. `.venv/bin/python -u targets/salamon-0904.4512-series-parallel-slowdown/notes/indep_check_check-2.py`: **`exit 0`** (`ALL INDEPENDENT CHECKS PASSED`; `[1/3]` independent brute-force over all $3^{10}$ orientations confirming `732` SP extensions and min makespan `6`, `[2/3]` independent subset-DP over all intervals of $Z_1..Z_5$, `[3/3]` infinite family invariants for $Z_3..Z_{25}$). Independent AST audit: `230` lines, `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`.

---

## 4. Non-Blocking Nit & Publication Disclosures

- **Cosmetic Nit (`COUNTEREXAMPLE.md L24`):** States *"Its maximal chains are single vertices and single edges"*; since every vertex of $Z_m$ ($m \ge 1$) is incident to at least one edge $a_i \to b_i$, all maximal chains are single edges (harmless; every single-vertex weight is $\le m < m + 1$).
- **Standard `RESULTS.md` Disclosures:** (i) Label honestly `counterexample + written proof, internally audited` (not peer-reviewed, not yet Lean-checked); (ii) `arXiv:0904.4512v1` remained an unpublished arXiv preprint (no separate journal VoR; `bosp.tex` audited verbatim).
