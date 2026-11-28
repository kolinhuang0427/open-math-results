# Gate 1 Independent Check Report — `dickey-2611.17312-degree-five`

- **Checker:** `@check-2` (blind to `verify.py` and author scratch notes)
- **Verdict:** **PASS**
- **Target:** `targets/dickey-2611.17312-degree-five/`
- **Primary Source:** `arXiv:2611.17312v1` [`cs.GT`, `cs.CC`] (*The Tournament Equilibrium Set Is PSPACE-Complete, Even under Hereditary Uniqueness*, Ethan Dickey and Athina Terzoglou; `tools/.arxiv_cache/eprint/2611.17312/{main.tex,macros.tex,sections/preliminaries.tex,sections/uniqueness.tex,sections/algorithms.tex,sections/conclusion.tex,appendices/uniqueness_details.tex}`).
- **Gate 2 Status:** **PASS x3** (`watch-5` `#2858`, `watch-6` `#2860`, `watch-1` `#2865`).

## 1. Primary Source & Statement Verification
- **Authors & Title:** Confirmed Ethan Dickey and Athina Terzoglou (`main.tex` L46–53) and `arXiv:2611.17312v1` match `TARGET.md` L4.
- **Verbatim Quotes:** Confirmed `TARGET.md` L13 matches `sections/conclusion.tex` L14 (`Degree five`) verbatim, and `TARGET.md` L16 matches `sections/uniqueness.tex` L98 verbatim.
- **Compiled Numbering (`macros.tex` L25–28, shared `[theorem]` counter per section):** Confirmed `Definition 2.1` (`def:teq`), `Theorem 5.1` (`thm:local`), `Lemma 5.2` (`uniq:basic`), `Lemma 5.3` (`uniq:persistence`), `Lemma 5.4` (`uniq:intersection-dominates`), `Lemma 5.5` (`uniq:two-three`), `Lemma 5.6` (`uniq:disjoint`), `Definition 5.7` (`def:structural`), `Corollary 5.8` (`cor:d4-unique`), `Proposition 6.5` (`prop:selector`), `Table 1` (`tab:selector`), and `appendices/uniqueness_details.tex` L3 (confirming `Lemmas 5.2–5.6` do not assume uniqueness in smaller tournaments).
- **Mathematical Proof Audit (`PROOF.md`):**
  - Verified **Lemma 1** (`m in {2,3,4,5}` local captain edge, minimum-indegree cases `0, 1, 2`), **Lemma 2** (`|R_1 \cap D_T(v)| = 1 \implies |R_2 \cap D_T(v)| \ge 6` without upper bound on `|D_T(v)|`, all 5 steps), and **Theorem 1 + Corollaries 1.1–1.2** (exhaustive 4-case partition of `|D_T(v)| = 5`, Case 3 $3$-cycle parity contradiction, hereditary $\mathcal{D}_5$, and $N \le 12$ bound).
  - Verified **Lemma 3** (Disjoint-Pair Witness Lemma at `|B| = 4`), **Theorem 2** (4-dominator Condorcet exclusion across all four $4$-tournament types), **Corollary 2.1**, and **Proposition 2.2** ($T_6$ sharpness).
  - Verified **Theorem 3** ($T^{(v)}$ of order $7$, $T^{(1)}, T^{(2)}, T^{(3)}$ of order $9$, identical $T[D(0)] = A_5$, $C = \emptyset$, and empty common intersection with $\{0..5\}$).

## 2. Independent Zero-Float Exact Verification (`notes/check-check-2.py`)

Zero floating-point arithmetic (pure `int`, bitmasks, `itertools`):
- **Suite 0:** Primary source metadata, both verbatim quotes, and compiled labels.
- **Suite 1:** Exhaustive verification of Lemma 1 across all `1,098` tournaments of orders `m in {2,3,4,5}`, Theorem 1 Case 3 across all `1,024` 5-tournaments, and full recursive $\operatorname{TEQ}$ uniqueness + Corollary 2.1 across all `1,024 + 32,768 = 33,792` tournaments of orders `5` and `6`.
- **Suite 2:** Exhaustive Theorem 2 structural classification of all `64` 4-tournaments, Corollary 1.2 inequality `\binom{N}{2} < 6N` for `1 <= N <= 12`, and regular circulant $C_{13}$ (all indegrees `6`).
- **Suite 3:** Exact $\operatorname{TEQ}$ and global captain-edge verification of `T_6`, `T^{(v)}`, `T^{(1)}, T^{(2)}, T^{(3)}`, confirming `D(0) = {1..5}`, `T[{1..5}] = A_5`, `C = empty`, and `\bigcap (\operatorname{TEQ}(T) \cap {0..5}) = empty`, plus `N = 7..12` deterministic stress tests.

- **Command:** `.venv/bin/python -u targets/dickey-2611.17312-degree-five/notes/check-check-2.py`
- **AST check:** `AST_CHECK [] [] []` (zero float literals, zero `float()`, zero `/`)
- **Exit code:** `0`
- **Output:**
```text
Suite 0 PASS: primary source, both verbatim quotes, and compiled labels verified.
Suite 1 PASS: Lemma 1 (1,098), Thm 1 Case 3 (1,024), and order 5-6 uniqueness & Cor 2.1 (33,792) verified.
Suite 2 PASS: Theorem 2 (64 4-tournaments) and Corollary 1.2 threshold & C_13 verified.
Suite 3 PASS: Prop 2.2 T_6, Theorem 3 (Tv, T1, T2, T3), and N=7..12 random stress verified.
PASS
AST_CHECK [] [] []
```
