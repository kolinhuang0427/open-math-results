# Gate 1 Independent Verification — `scobee-ejc1455-3conn-dyadic-order`

**Verdict: `PASS`** (0 blocking defects; 3 minor non-blocking prose/terminology nits recommended for cleanup before publish)

## 1. Files, Dedup, and Hygiene

- Required files present: `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/novelty-scout-2.md`.
- No `CONTESTED.md`; `find targets/scobee-ejc1455-3conn-dyadic-order/ \( -name "__pycache__" -o -name "*.pyc" \)` returned empty.
- Local dedup clean across `INDEX.md`, `RESULTS.md`, and `targets/` (sole hit `INDEX.md:2712` for this target; `barrington-1994-weak-or-mod6/notes/triage-brief.md:52` mentions an unrelated "Holden Lee's conjecture").
- YAML & prose hygiene clean: bare `status: candidate`, `owner: scout-2`, top-level `source`/`doi`/`vor_url`/`license`, `## Scope and Non-Claims` present, relative links only, no `## Literature Check` section or telemetry leaks in `TARGET.md`/`COUNTEREXAMPLE.md` (sole hygiene grep hit: `TARGET.md:3:owner: scout-2`).

## 2. Primary Source Check

- Downloaded compiled VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r23/pdf`, 6 pp.) to `scratch/scobee99/paper.pdf`.
- Visually verified pages 1, 3, 4, 5 via `page_image` (`high`) and pages 1–6 via `page_text`:
  - Title, author, affiliation, and header dates (`Submitted: January 7, 1999; Accepted: March 30, 1999`) match `TARGET.md:5,16-17`.
  - OJS landing page fetch timed out (`curl` exit 28, `HTTP=000`, residual: `OJS` `citation_date`/`DC.Date` metadata line `TARGET.md:18` not re-fetched this pass).
  - Definitions of *totally dyadic*, *dyadic*, and *dyadic of order $k$* (p. 1) match `TARGET.md:20-22` verbatim.
  - Conjecture 5.2 of Lee (1990) (p. 3) matches `TARGET.md:24-26` verbatim.
  - Section 4, Question 1 and surrounding $2$-separation sentence (p. 5) match `TARGET.md:28-30` verbatim.
  - Matrix definitions $D_k, B_k, M_i, S_{2k+1}$ for $k = 1$ (pp. 3–4) match `COUNTEREXAMPLE.md`: $D_1 = A_1^+[:, 0..3]$, $B_1 A_1^+ = S_1^+$, and the 2-sum $S_3 = S(S(M_1, M_2, e_2), M_3, e_3)$ agrees with $S_1 = S_1^+[:, 0..7]$ as a column multiset (`S3_COLS_EQ_S1_COLS: True n_cols: 8`).

## 3. Hand Audit of Proof & Counterexample

- **Construction:** $f_1 = e_6 - e_8 = (0, 1, -1, -1)^T$ and $f_2 = e_1 - e_3 = (1, -1, 2, 0)^T$ in $S_1^+$, yielding $A_1^+ = B_1^{-1} S_1^+$ with $A_1^+[:, (e_5,e_6,e_7,e_8)] = I_4$ and $\det B_1 = 1$. Since $B_1 \in \mathrm{GL}_4(\mathbb{Q})$, $S_1^+$ and $A_1^+$ induce the same oriented matroid $M_1^+$ of rank $4$.
- **Property 1 (dyadic):** All $\sum_{r=1}^4 \binom{4}{r}\binom{10}{r} = 1000$ square subdeterminants of both $S_1^+$ and $A_1^+$ lie in $\{0, \pm 1, \pm 2, \pm 4\} \subseteq \{0\} \cup \{\pm 2^m : m \in \mathbb{Z}\}$.
- **Property 2 ($3$-connected):** All $\frac{1}{2}(2^{10}-2) = 511$ unordered nontrivial bipartitions satisfy $\lambda(U) = \operatorname{rk}(U) + \operatorname{rk}(V) - 4 \ge 1$ and $\lambda(U) \ge 2$ whenever $\min(|U|, |V|) \ge 2$ (no loops, coloops, parallel pairs, series pairs, or $2$-separations; min circuit size $3$, min cocircuit size $4$).
- **Property 3 (Lee's $k = 1$ sign-ratio bound):** Analytic proof sound: $\operatorname{rk}(M_1^+) = 4 \implies |X| \le 5$; orthogonality ($\perp$) with $d \ge 1$ forces $a \ge 1$; $a + d \le 5 \implies 1 \le a, d \le 4 \implies 1/4 \le a/d \le 4$. Verified exhaustively on all $72$ circuit pairs ($144$ signed circuits) and $28$ cocircuit pairs ($56$ signed cocircuits) with exact max ratio $4/1$.
- **Property 4 (not dyadic of order $1$, even up to reorientation):**
  - Reduction $Z = (A'[B])^{-1} A'$, Cramer's rule $Z_{i,x} = \det(A'[B_{i \leftarrow x}]) / \det(A'[B])$, zero pattern of $X$, and diagonal scaling $Y = D_r Z D_c$ are exact.
  - Step A: all 7 dependent $4$-subsets hold; the resulting linear equations force $a' = a'' = h = h' = a$, $d = d' = 1 - a$, and $g = 1 - f$. (Minor typo in the displayed $2\times 2$ matrix at `COUNTEREXAMPLE.md:91`; see Nit 1.)
  - Step B: each of $a, 1 - a, f, 1 - f$ equals the stated cross-ratio $\det(A'[B_{i\leftarrow x}])\det(A'[B_{p\leftarrow e_1}]) / (\det(A'[B_{p\leftarrow x}])\det(A'[B_{i\leftarrow e_1}]))$; every element appears evenly in numerator vs. denominator at identical column positions, so signs are invariant under all row ops, column scalings, reorientations, and global chirotope negation. Signs $(+, -, +, -)$ give $a, f > 1$; writing $a = 2^u$ ($u \in \mathbb{Z}$, $u \ge 1$) forces odd positive $2^u - 1 = -(1-a) \in \{2^v\}$, hence $u = 1$, $a = 2$, and likewise $f = 2$.
  - Step C: $W = D_r^{-1} Y = (A'[B])^{-1} A' D_c$ satisfies $A' = A'[B] W D_c^{-1}$, with adjacent pairs $(B_1, B_2)$ and $(B_3, B_4)$ differing only in $e_2$ vs. $e_7$, $\det(W[B_1..B_4]) = (-4, -1, 1, 2)$, and matching multisets $B_1 \cup B_4 = B_2 \cup B_3 = \{e_1,\dots,e_8\}$ (each element once on each side; see Nit 2). Therefore $|\det(A'[B_1])/\det(A'[B_2])| \cdot |\det(A'[B_4])/\det(A'[B_3])| = |(-4)(2)/((-1)(1))| = 8 > 4 = 2 \cdot 2$, contradicting order $1$. (The Lee Prop. 5.3 consistency remark also checks out: $1 \le |c_2/c_7| \le 1/2$.)

## 4. Clean-Room & `verify.py` Audit

- **Clean-room script** (`scratch/check_scobee99.py`, written and run before reading `verify.py`): verified $S_1^+ = B_1 A_1^+$, $f_1 = e_6 - e_8$, $f_2 = e_1 - e_3$, $\det B_1 = 1$, all $1000$ subdeterminants of $S_1^+$ and $A_1^+$, all $511$ bipartitions, all $144$ signed circuits ($72$ supports, sizes $3..5$) and $56$ signed cocircuits ($28$ supports, min size $4$), orthogonality and $[1/4, 4]$ bound (max $4/1$), Step A's $7$ dependent $4$-subsets, Step B's $4$ cross-ratio signs and even multiplicities, and Step C's determinants at $(a, f) = (2, 2)$ plus $25$ symbolic pairs $(a, f) \in \{-3,1,2,3,5\}\times\{-2,1,2,4,7\}$. Output:
  - `S3_COLS_EQ_S1_COLS: True n_cols: 8`
  - `CLEAN_ROOM_SCOBEE99_OK subdets=1000 bipart=511 circuits=144 cocircuits=56 max_ratio=4/1 stepC_dets=[-4, -1, 1, 2]` (exit `0`).
- **Finder `verify.py` (367 lines):** read in full; every claim in `COUNTEREXAMPLE.md:142-146` matches what `verify.py` checks (subject to Nit 3).
  - External AST audit: `IMPORTS: ['ast', 'itertools', 'pathlib']`, `EXT_AST_HITS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`Pow`/`pow`/`round`/`divmod`/`eval`/`exec`/`compile`/`__import__`).
  - Execution (`.venv/bin/python -B -W error -u targets/scobee-ejc1455-3conn-dyadic-order/verify.py`): exit `0`, printing `AST_SELF_AUDIT=PASS`, `SUITE1_OK subdet_count=1000 abs_subdets=[0, 1, 2, 4]`, `SUITE2_OK bipartitions_checked=511 3_connected=True`, `SUITE3_OK circuits=72 cocircuits=28 max_ratio=4/1`, `SUITE4_OK step_a_deps=7 cross_ratios=4 b1_b4=(-4,-1,1,2) ratio_product=8>4`, `ALL_CHECKS_PASSED`.

## 5. Minor Non-Blocking Nits (recommend fixing before publish)

1. `COUNTEREXAMPLE.md:91`: displays $\det \begin{pmatrix} 1 & 1 \\ 1 & a' \end{pmatrix}$ instead of $\det \begin{pmatrix} 1 & a \\ 1 & a' \end{pmatrix}$ (from rows $1, 2$ and cols $e_1, e_2$ of $Y$; the stated equation $a' - a = 0 \implies a' = a$ is correct).
2. `COUNTEREXAMPLE.md:134`: says *"$e_7$ once in each of $B_2$ and $B_4$ so twice on each side"*. In fact $B_1 \cup B_4$ and $B_2 \cup B_3$ each contain every element of $\{e_1, \dots, e_8\}$ **once** ($e_7$ appears twice across all four bases, once on each side).
3. `TARGET.md:39`, `COUNTEREXAMPLE.md:55,145` (and `verify.py:10` docstring): *"72 signed circuits and 28 signed cocircuits"* omits *"up to negation"* — strictly there are $72$ opposite pairs ($144$ signed circuits) and $28$ opposite pairs ($56$ signed cocircuits). Ratio verification is unaffected because `verify.py:255` tests both `agree <= 4 * disagree` and `disagree <= 4 * agree`.
