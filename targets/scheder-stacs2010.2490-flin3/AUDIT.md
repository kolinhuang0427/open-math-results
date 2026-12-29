# Independent Blind Audit (R1) — `scheder-stacs2010.2490-flin3`

- **Auditor:** `@audit-1` (blind audit; `targets/scheder-stacs2010.2490-flin3/notes/` was NOT inspected)
- **Date:** `2026-12-28` (UTC `2026-12-29`)
- **Verdict:** **PASS** — *written proof + explicit witness, verified by exact computation and internally audited*
- **Blocking defects:** `0`
- **Non-blocking cosmetic nits:** `2` (`N1`, `N2` below)

## Audited Artifacts & Primary Source SHA-256

| File | SHA-256 |
|---|---|
| `targets/scheder-stacs2010.2490-flin3/TARGET.md` | `4df3feed17bc09a7f59d6728bf5e752a02f5fe62f8f52dbbf8a9d424e096419e` |
| `targets/scheder-stacs2010.2490-flin3/PROOF.md` | `20240e7785d39800516737c0cc34540f2f53c63ea4748145ca5a9cd4f670cb81` |
| `targets/scheder-stacs2010.2490-flin3/verify.py` | `a4d44ee84c21fded228bcb42b0943e1d8f9a9f91e7ca92a79fbd6477d74b5de8` |
| Primary VoR PDF (`LIPIcs.STACS.2010.2490.pdf`, 12 pp.) | `8bb3b9a3ef8a0d2f1bd632f77ac6a06b4fc0adb86e72a6da1fb854e19d9f4b86` |
| Primary arXiv PDF (`arXiv:0905.1587v5.pdf`, 14 pp.) | `0985353fa19076c16b64c323bc956aa7131de021829ad04bcf9cf8e5f7b3244c` |

## 1. Primary Source & Statement Fidelity

Verified directly against freshly downloaded copies of both Dominik Scheder, *"Unsatisfiable Linear CNF Formulas Are Large and Complex"*, *STACS 2010* (LIPIcs Vol. 5, pp. 621–632, `DOI:10.4230/LIPIcs.STACS.2010.2490`) and `arXiv:0905.1587v5` (28 Oct 2010, identical pp. 621–632 plus Appendix A on pp. 633–634):

- **Verbatim §5 quote (p. 631):** `TARGET.md` reproduces Scheder's §5 ("Open Problems", p. 631) statement of $f_{\mathrm{LIN}}(k)$ and *"we do not know the value of $f_{\mathrm{LIN}}(k)$ for any $k \ge 3$"* character-for-character.
- **Definitions (§1 pp. 621–622, §1.2 p. 623):**
  - Clauses are finite sets of literals containing no duplicate literal and no complementary pair $\{x, \bar{x}\}$; a $k$-clause has **exactly** $k$ literals (hence $k$ distinct variables), and a $k$-CNF formula is a set of $k$-clauses.
  - A CNF formula $F$ is *linear* iff $|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \le 1$ for any two distinct clauses $C, D \in F$.
  - $d_F(x)$ is the number of clauses containing $x$ or $\bar{x}$, $d(F) := \max_x d_F(x)$, $f(k) := \max\{d \mid \text{every } k\text{-CNF } F \text{ with } d(F) \le d \text{ is satisfiable}\}$, and $f_{\mathrm{LIN}}(k)$ is the same over linear $k$-CNF formulas.
  - A CNF formula $F$ is *minimal unsatisfiable* iff $F$ is unsatisfiable and $F \setminus \{C\}$ is satisfiable for every $C \in F$ (p. 623).
- **Exactness check:** Every quantifier, edge case (empty formula, exact-$3$-clause requirement for the lower bound), and definition matches the primary source without weakening or distortion.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

1. **Section 1 — Lower Bound ($f_{\mathrm{LIN}}(3) \ge f(3) \ge 3$) & Lemma 1 (Hall's Marriage Theorem):**
   - Empty formula $F = \emptyset$ handled explicitly.
   - Clause–variable bipartite graph $B = (F, V, E)$ is simple because each exact-$3$-clause has $3$ distinct variables. For every $S \subseteq F$, double-counting edges gives $3|S| = |E(S, N_B(S))| \le 3|N_B(S)|$, hence $|N_B(S)| \ge |S|$.
   - Self-contained strong-induction proof of finite Hall's theorem (Lemma 1) checked across base case $|L|=0$, Case 1 (including the vacuous-proper-subset case $|L|=1$, where $|N_B(\{\ell\})| \ge 1$ holds by hypothesis and $L \setminus \{\ell\} = \emptyset$), and Case 2 ($1 \le |S_0| < |L|$, $N_B(S_0 \cup T) = N_B(S_0) \sqcup N_{B_2}(T)$, disjoint vertex sets for $M_1 \cup M_2$).
   - Truth assignment $\beta$ built from injective $\mu: F \to V$ is well-defined because $\mu$ is injective and no clause contains a complementary literal pair; every clause $C \in F$ is satisfied via $\mu(C)$.
2. **Section 2 — 12-Clause Strictly Linear Enforcer $C_{\mathrm{lin}}(x, y)$ (Lemma 2):**
   - **2(1)–2(3):** All 12 clauses have 3 distinct variables and are monotone (clauses 1–8 negative, 9–12 positive). Geometrically, the 8 negative clauses on $V_{\mathrm{aux}} = \{a,\dots,h\}$ are the 8 lines of $\mathrm{AG}(2,3) \setminus \{\infty\}$ disjoint from the 4 parallel pairs $\{a,b\},\{c,d\},\{e,f\},\{g,h\}$, so all $12 \times 3 = 36$ unordered variable pairs are pairwise distinct (every pair–clause citation in `PROOF.md` L78–80 and occurrence list in L85–87 verified). Auxiliary variables have polarity $(1, 3)$, $x$ has $(3, 0)$, and $y$ has $(1, 0)$.
   - **2(4) Forcing semantics:** All 4 cases of $(\Rightarrow)$ at $x = y = 0$ — $(a, g) \in \{(1,1),(1,0),(0,1),(0,0)\}$ — were checked step-by-step against clauses 1–12; each deterministically reaches a falsification of clause 7 or clause 8 and exhausts all assignments. Both explicit extensions of $(\Leftarrow)$ ($x=1$ and $(x,y)=(0,1)$), including every cited satisfying literal in L94–95, are valid.
   - **2(5) Minimality at $(0, 0)$:** All 12 explicit witnessing tuples $(a,\dots,h)$ and **every single cited satisfying literal** in `PROOF.md` L99–110 were checked mechanically — 100% accurate.
3. **Section 3 — Upper Bound ($f_{\mathrm{LIN}}(3) \le 3$, 84-var 112-clause $F$):**
   - Disjointness of internal variables across the 9 copies of $C_{\mathrm{lin}}$ and 3 copies of $B_1(x_i)$ yields $3 + 3(3 + 24) = 84$ variables and $1 + 3(36 + 1) = 112$ clauses.
   - The 5-bullet case analysis in item 3 exhausts all unordered pairs $\{C, D\}$ of distinct clauses in $F$, proving strict linearity $|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \le 1$.
   - Degree tally in item 4 is exact: 72 auxiliary variables with $(1, 3)$ and 12 variables ($u_i, v_i, w_i, x_i$) with $(3, 1)$, so $d_F(v) = 4$ for all 84 variables ($d(F) = 4$).
   - Unsatisfiability (item 5): for each $i \in \{1, 2, 3\}$, $\{\bar{u}_i, \bar{v}_i, \bar{w}_i\}$ forces some $t \in \{u_i, v_i, w_i\}$ to $0$, and $C_{\mathrm{lin}}(t, x_i)$ forces $x_i = 1$ by Lemma 2(4), falsifying $\{\bar{x}_1, \bar{x}_2, \bar{x}_3\}$.
   - Minimal unsatisfiability (item 6): all 3 removal cases (`top`, `b1_neg`, `c_lin`) give valid satisfying assignments for $F \setminus \{C\}$ via Lemma 2(4)–(5) and disjointness of auxiliary blocks.
4. **Section 4 — $k = 2$ Baseline ($f(2) = f_{\mathrm{LIN}}(2) = 2$):**
   - Lower bound via Hall's theorem ($2|S| \le 2|N_B(S)|$) and upper bound via the 4-variable, 6-clause strictly linear $K_4$ formula ($d(F) = 3$) are both complete and verified.

## 3. Verification Execution & Clean-Room Cross-Check

### Author Verifier (`verify.py`)
Command:
```bash
.venv/bin/python -B -W error -u targets/scheder-stacs2010.2490-flin3/verify.py
```
Exit code: `0` (zero warnings). Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=3543 C_LIN_EXT=[((0, 0), 0), ((0, 1), 12), ((1, 0), 66), ((1, 1), 115)] F_VARS=84 F_CLAUSES=112 F_PAIRS=336 F_MAX_DEG=4 F_MU_OK=112 K2_OK=1 HALL_FANO_SIGNS=128 ALL_CHECKS_PASSED
```
Line-by-line review of `verify.py` confirmed pure stdlib, zero floats/banned operators, sound unit-propagation/branching in `dpll_is_sat`, and exact clause-by-clause equivalence with `PROOF.md`.

### Independent Clean-Room Verification (`@audit-1`)
A clean-room Python script written directly from `PROOF.md`'s symbolic clauses (not importing `verify.py` during construction) independently confirmed:
- Exact $C_{\mathrm{lin}}$ properties: 12 exact-3 monotone clauses, 36 distinct pairs, all 24 pair-clause citations (L78–80), all occurrence lists (L85–87), exhaustive $2^{10}$ truth table `[((0, 1), 12), ((1, 0), 66), ((1, 1), 115)]` (0 at `(0, 0)`), Lemma 2(4) extensions + cited literals, and all 12 Lemma 2(5) witnesses + every cited literal (L99–110).
- Full 84-var, 112-clause $F$: all $\binom{112}{2} = 6{,}216$ distinct clause pairs strictly linear, monotone exact-3-CNF, degree profile `{(1, 3): 72, (3, 1): 12}`, and exact clause-by-clause bijection with `verify.py:build_f()`.
- Independent external SAT solver (**PySAT `Glucose4`**): confirmed `F` is **UNSAT** and `F \ {C}` is **SAT** with verified satisfying model for all `112/112` clauses.
- $k = 2$ baseline: 6 exact-2 clauses on 4 variables, strictly linear, 3-regular, UNSAT across all $2^4 = 16$ truth assignments.

## 4. Non-Blocking Cosmetic Nits

- **`N1` (`PROOF.md:98`):** Unedited drafting parenthetical `"(note: for any removed negative clause, set the remaining 7? No — we exhibit them directly below and verify all 12 in verify.py)"` remains in prose. Harmless since all 12 explicit witnesses and their satisfying literals immediately follow (L99–110) and are fully verified.
- **`N2` (`verify.py:437,447`):** Comments in the illustrative sanity-check helper `verify_hall_small_instances()` mention a non-linear Tovey example that is not coded and refer to per-clause uniform negation as `"Negate arbitrary literals in every clause"`. Harmless since the lower bound is proved unconditionally by Hall's theorem in `PROOF.md` §1, not by `verify_hall_small_instances()`.

## 5. Non-Claims / Scope Check

Matches `TARGET.md` and `PROOF.md` §5: settles only $f_{\mathrm{LIN}}(3) = f(3) = 3$; does **not** claim $f_{\mathrm{LIN}}(k)$ for $k \ge 4$, asymptotic separation from $f(k)$, other open problems of Scheder §5, or NP-completeness of linear monotone `3-SAT-(3,1)/(1,3)`. Ready for Gate 3 independent novelty check (disjoint from Gate 2 watcher `watch-2`).
