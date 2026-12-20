# `check-1` Verification Report — `targets/sun-0805.1277-sdr-minor/`

**Verdict:** **`PASS`** (statement match, `CHARTER.md` L15 complete exact-statement settlement, independent zero-float verification, author `verify.py` AST audit & execution, and line-by-line proof check all clean).

---

## 1. Primary Source & Statement Verification

- **Source checked:** `tools/.arxiv_cache/eprint/0805.1277.src` (gzipped single file `Star2.tex`, 672 lines; sole arXiv version `0805.1277v1`, 2008-05-09; *Linear Algebra Appl.* **429**(8–9):1954–1961, 2008, `doi:10.1016/j.laa.2008.05.027`).
- **Shared counter verified (`\newtheorem{theorem}{Theorem}[section]` L13, L14–25):** Counting active environments in Section 2 (excluding commented-out L240): `Lemma 2.1` (L233), `Lemma 2.2` (L247), `Lemma 2.3` (L253), `Example 2.4` (L260), `Theorem 2.5` (L278), `Conjecture 2.6` (L320), `Theorem 2.7` (L325), `Corollary 2.8` (L363), `Remark 2.9` (L370), `Theorem 2.10` (L389), `Remark 2.11` (L432), `Definition 2.12` (L463), `Theorem 2.13` (L477, `\label{theo 3}`), `Corollary 2.14` (L516), **`Conjecture 2.15` (L523–526)**, `Remark 2.16` (L529–557).
- **Exact text match:**
  - `Definition 1.1` (`\label{defi 1.1}`, L100–111) and $SDR_\infty$ (L159–161) match `TARGET.md` and `PROOF.md` §1 verbatim.
  - `Definition 2.12` (`\label{defi 2.1}`, L463–475) defines $A_{n,k}^{[j]}$ as the $j\times j$ determinantal minor verbatim.
  - `Conjecture 2.15` (L523–526): *"If $\mathscr{A}\in SDR_{\infty}$, then $\mathscr{A}_{[j]}\in SDR_{\infty}$ for any integer $j\geq 1$."*
  - **Zero entries in scope:** Neither `Definition 1.1` nor `Conjecture 2.15` requires $A_{n,k} \neq 0$ (contrast `Theorem 2.10` L389–393, which explicitly states $A_{n,k} \neq 0$). `Remark 2.16` (L529–557) immediately follows `Conjecture 2.15` and explicitly tests $\mathscr{A}_{[2]}$ and $\mathscr{A}_{[3]}$ on $\bigl(\binom{(n+k)/2}{(n-k)/2}\bigr)_{n\ge k\ge 0}$, which has zero entries whenever $n-k$ is odd.
  - **Complete exact-statement settlement (`CHARTER.md` L15):** Disproving $\mathscr{A}_{[2]} \notin SDR_3$ (hence $\notin SDR_\infty$) refutes the universal quantifier "for any integer $j \ge 1$" unconditionally.

## 2. Independent Zero-Float Verification

- **Script:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_sun_minor.py` (written and executed **before** reading author `verify.py`).
- **Command:** `.venv/bin/python -B -W error -u .../scratch/check1_sun_minor.py` → **exit `0`**.
- **AST audit:** `lines=351, floats=[], divs=[], pows=[]` (pure stdlib `ast`, `math`, `fractions.Fraction`).
- **Checks passed:**
  - `Remark 2.16` convention check: $R \in SDR_3$ verified on $0 \le k \le n \le 14$; $R_{[2]}$ leading $5\times 5$ matches `Star2.tex` L536–544 verbatim with failure `(2,0,2,0) -> 54 != 48`; $R_{[3]}$ leading $5\times 5$ matches L545–554 except for an unrelated source typo (`2` printed at L549 for $A_{2,0}^{[3]} = \det\bigl(\begin{smallmatrix}1&0&1\\0&2&0\\1&0&3\end{smallmatrix}\bigr) = 4$).
  - `M` and `A = M_5 \oplus P`: leading $5\times 5$ matches `M_5`; `7,667` `Definition 1.1` checks each over $2 \le p \le 12, 0 \le r \le p-1, 0 \le n, k \le 17 - p$ (including out-of-lower-triangle boundary cases and disjointness/ordering of $G_1, G_2, H_1, H_2$): all `M` checks yield `0 = 0`, all `A` checks hold (strictly positive only when $n, k \ge 5$, with explicit $(5+p, 5)$ positive witnesses for every $(p, r)$, $2 \le p \le 12$).
  - `M` and `A` AP expressions in `PROOF.md` §3 Part (a) verified identically ($G_2, G_1, H_1$, and $H_2$ under $r=0$).
  - `M_[2]` and `A_[2]`: lower-triangularity verified for $u < v$ ($u < 10, v < 14$); all 6 minors in `PROOF.md` §4 L58–63 verified exactly; `(p,r,n,k) = (2,0,1,0)` yields `0 != -1` and `(2,1,1,0)` yields `-1 != 0`, all 6 indices in $0 \le v \le u \le 3$.
  - `PROOF.md` §5 Proposition & `Theorem 2.13` (`\label{theo 3}`): verified over exact `Fraction` on a generic signed nowhere-zero $SDR_3$ matrix ($11\times 11$, including $j=2,3$ determinant factorization $B_{n-k}\prod_{i=0}^{j-1} a_{k+i}c_{n+i}$, `b_0 = b_1 = 1`, ratio identity at `(2,1,n,k)`, and $SDR_m$ closure for $2 \le p \le 4$), plus a case with $b_2 = 0$ (still covered by `Theorem 2.13`).

## 3. Author `verify.py` Audit & Run

- **AST audit:** `lines=195, floats=[], divs=[], pows=[], bad_names=[]`, imports `['import ast', 'import math', 'from fractions import Fraction']` (includes internal AST self-audit).
- **Command:** `.venv/bin/python -B -W error -u targets/sun-0805.1277-sdr-minor/verify.py` → **exit `0`**.
- **Output:**
  - `Suite 1 PASS: M (6270 checks, all 0=0), A (6270 checks, 77 positive (p,r) witnesses)`
  - `Suite 2 PASS: all 6 minors match PROOF.md; M_[2] and A_[2] fail SDR_3 (0 != -1 at (2,0,1,0), -1 != 0 at (2,1,1,0))`
  - `Suite 3 PASS: Section 5 factorization and X_[2] in SDR_5 verified on Narayana & Generic (9x9)`
  - `ALL 3 SUITES PASSED`

## 4. Manual Proof Check & Minor Notes

- Line-by-line audit of `PROOF.md` §§1–6 passed with no errors:
  - §3 Part (a) AP analysis and forced $(n,k)=(2,0)$, $M_{4,2}=0$ contradiction are exact (note L39's $u-v = (n-k-p+1)+2i$ uses $r=0$ already established in the preceding sentence).
  - §3 Part (b) boundary case analysis (`min(n,k) <= 4`, $G_1/G_2$ and $H_2/H_1$ splits, $r \le p-2$ vs $r = p-1$ and $r \ge 1$ vs $r = 0$) is airtight, and $n \ge k+p, k \ge 5$ keeps every index in $5 \le v \le u$.
  - §4 six minors, index sets, and `(2,0,1,0)` / `(2,1,1,0)` evaluations are exact.
  - §5 telescoping ($b_m = \prod_{j=1}^{m-1} \alpha_j^{m-j}$) and appeal to `Theorem 2.13` are exact.
- Author files were **not** edited.
- None (no failures or discrepancies in `TARGET.md`, `PROOF.md`, or `verify.py`).
