# `check-2` Verification Report — `chen-0806.3392-con4-lis-inf-q-log-convex`

**Target:** William Y. C. Chen, *"Log-concavity and $q$-Log-convexity Conjectures on the Longest Increasing Subsequences of Permutations"*, `arXiv:0806.3392v2` (2008-06-22), Section 1, **Conjecture 1.4** (`\label{con4}`, L108–110).

**Verdict:** **`PASS`** (0 blocking defects; 1 trivial line-number offset note in `TARGET.md` L13: Abstract definition is at `L63–69` rather than `L58–63`).

## 1. Primary Source & Statement Fidelity (`PASS`)

Extracted `tools/.arxiv_cache/eprint/0806.3392.src` via `gzip -dc` to `paper.tex` (`475` lines, `18,787` bytes, decoded `latin1` due to a non-UTF-8 byte at L132).

- **Shared `[theo]` counter:** `\newtheorem{theo}{Theorem}[section]` (L15), `\newtheorem{conj}[theo]{Conjecture}` (L20). Section 1 (`\section{The Conjectures}`, L90) contains `Conjecture 1.1` (`\label{con1}`, L96), `Conjecture 1.2` (`\label{con2}`, L100), `Conjecture 1.3` (`\label{con3}`, L104), **`Conjecture 1.4`** (`\label{con4}`, L108–110), `Conjecture 1.5` (L112), `Conjecture 1.6` (L116), `Conjecture 1.7` (L120), `Conjecture 1.8` (L125), and unlabelled Boros–Moll conjecture (`Conjecture 1.9`, L135).
- **Verbatim match:**
  - `Conjecture 1.4` (`\label{con4}`, L108–110): `"The polynomial sequence $\{P_n(x)\}$ is $\infty$-$q$-log-convex."` Exact match.
  - Abstract definition of $P_n(x)$ (`L63–69`, quoted verbatim in `TARGET.md` L14; minor note: `TARGET.md` L13 writes `L58–63`, 5 lines early).
  - Printed table `P_1(x), ..., P_8(x)` (`L171–178`): exact match with `TARGET.md` L17–24 (verified programmatically directly from `paper.tex`).
  - Operator $\mathcal{H}$, $k$-$q$-log-convexity, and $\infty$-$q$-log-convexity (`L274–286`): exact verbatim match with `TARGET.md` L27–28.
  - Empirical remark (`L288–292`): exact verbatim match.
- **`CHARTER.md` L15 compliance:** Complete unconditional refutation of the exact statement of `Conjecture 1.4` already at $k = 3, n = 5$ ($D_5 = (\mathcal{H}^3\{P_n\})_5$, degree $34$, $[x^{34}] D_5 = -32 < 0$). Depends solely on $P_2, \dots, P_8$, invariant under prepending $P_0(x)$ or endpoint boundary conventions, and invariant (degree shifted $34 \to 26$) under dividing each $P_n(x)$ by $x$.
- **Proof check (`PROOF.md` §§1–5):** Verified every step line by line: RSK + hook-length derivation of $P_{n,n} = 1$, $a_n = (n-1)^2$, $b_n = \bigl(\frac{n(n-3)}{2}\bigr)^2 + \bigl(\frac{(n-1)(n-2)}{2}\bigr)^2$ ($n \ge 4$, $b_2=0, b_3=1$); $B_n$ top 3 coefficients ($0, 2, u_n$ with $u_3..u_7 = 4,19,41,71,109$); $C_n$ top 2 coefficients ($0, 2\Delta^2 u_n$, giving $14 x^{13}, 16 x^{17}, 16 x^{21}$); $D_5$ leading coefficient $14\cdot 16 - 16^2 = -32$; all $8$ negative coefficients; invariance remarks; $B_6$ log-concavity failure remark; and structural quartic $q(n) = \frac{1}{2}((n^2-3n+1)^2+1)$ (`q(3)=1=b_3`, `q(2)=1≠0=b_2`, `u_n=4n^2-14n+11` for $n \ge 5$).

## 2. Independent Zero-Float Verification (`PASS`)

Wrote `check2_chen0806.py` independently from `paper.tex` + `PROOF.md` (before reading `verify.py`) using pure integer arithmetic and zero imports.

- **Independent script:** `.venv/bin/python -B -W error -u .../scratch/check2_chen0806.py` → exit `0`:
  `PASS: P_1..P_8 matched paper table (enum n<=7), deg(D_5)=34, D_5[34]=-32, neg_count=8 (min D_5[27]=-2761419280), D_5[26]=13282714407, B_6_lc=-765887, M_D5[34]=-14224`
  - Parsed `P_1..P_8` directly from `paper.tex` L171–178 and matched against hook-length formula (`n=1..8`) and direct permutation enumeration of $\mathfrak{S}_n$ with exact DP LIS (`n=1..7`).
  - Verified closed forms for $a_n, b_n$, quartic $q(n)$, $u_3..u_7$, $C_4..C_6$ leading terms, `deg(D_5)=34`, exact match on all $8$ negative coefficients (`27..34`), `D_5[26]=13282714407`, and nonnegativity for degrees $\le 26$.
  - Verified `P_0=[1]` prepend invariance and `P_n/x` degree-shift invariance (`D_5_tilde == D_5[8:]`, `D_5_tilde[26] == -32`).
  - Verified `B_3..B_7` and `C_4..C_6` are all coefficientwise nonnegative.
  - Verified `PROOF.md` §5.3 (`B_6[3..5] = (207, 2018, 23373)`, `2018^2 - 207·23373 = -765887`).
  - Verified `TARGET.md` L46 non-claim remark (`M_4..M_16` parsed from `paper.tex` L323–330 give `[x^{34}](\mathcal{H}^3\{M_{2n}\})_5 = -14224`).
- **Author script:** `.venv/bin/python -B -W error -u targets/chen-0806.3392-con4-lis-inf-q-log-convex/verify.py` → exit `0` (`ALL 3 SUITES PASSED`).
- **External AST audit:**
  - `check2_chen0806.py`: `bad= []` (zero imports, floats, `Div`, `Pow`, or `pow`).
  - `verify.py`: `bad= []` (zero imports, floats, `Div`, `Pow`, or `pow`).

## 3. Minor Note (Non-Blocking)
- `TARGET.md` L13 cites `(Abstract, L58–63)` for the definition of $P_n(x)$; in `0806.3392.src` those quoted sentences lie at `L63–69`. No impact on the quote, statement, or proof.
