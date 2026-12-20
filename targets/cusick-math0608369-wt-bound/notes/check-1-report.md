# check-1 Report: `cusick-math0608369-wt-bound`

**Verdict: `PASS`**

## 1. Primary Source & Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/math_0608369.src` (single gzipped file `BalSymm.tex`, `v1`, 2006-08-15):

- **Exact conjecture** (`BalSymm.tex` §6 *"The Case $wt(d) \ge 3$"*, **L1435–1436**, `{\bf Conjecture 2.}` — note `BalSymm.tex` uses plain bold labels for Conjecture 1 at L608 and Conjecture 2 at L1436):
  > If $n \geq 2(d - 1)$, $d$ is fixed and $wt(d) \geq 6$, then $wt(X(d, n)) - 2^{n-2} <~0$.
  Matches `TARGET.md` L21 and `PROOF.md` L7 verbatim.
- **Definitions & context verified verbatim:**
  - $X(d, n) = \sum_{1 \le i_1 < \dots < i_d \le n} x_{i_1} \cdots x_{i_d}$ over $\mathrm{GF}(2)$ (`L75, L107`).
  - `(\ref{eq10})` (`L884–887`): $\mathrm{wt}(X(d, n)) = \sum_{d \preceq i,\, i \le n} C(n, i)$, where $d \preceq i$ is bitwise domination (confirmed by `L1317`).
  - Surrounding paragraph (`L1420–1433`): explicitly contrasts the asymptotic statement (*"for all sufficiently large $n$"*) with the universal conjecture for all $n \ge 2(d - 1)$ whenever $\mathrm{wt}(d) \ge 6$.
- **`CHARTER.md` L15:** Complete unconditional disproof (`FALSE`) covering both even $d$ (at boundary $n = 2(d-1)$) and odd $d$ (at $n > 2(d-1)$), plus elementary Chebyshev infinite families for every binary weight $w \ge 6$ (both even and odd $d$). Explicitly does not refute Conjecture 1 or eq. `(\ref{eq26})` (`PROOF.md` L13).

## 2. Independent Zero-Float Verification (Written Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_cusick.py`
Command: `.venv/bin/python -B -W error -u .../check1_cusick.py`
AST check: `lines=130`, `floats=[]`, `divs_pows=[]`, `imports=[(2,['comb'])]`. Exit status: `0` (18s).

Checks passed:
- `LEMMA 1`: exact weight formula agrees with direct $\mathrm{GF}(2)^n$ truth-table evaluation across all `55` pairs $1 \le d \le n \le 10$.
- `THEOREM 1`:
  - Even `d=1008 = 63 * 2^4` ($\mathrm{wt}=6$), `n=2014 = 2(d-1)`: dominating indices in `[0,2014]` are `{1008..1023}`; exact $\mathrm{wt}(X(1008,2014)) > 2^{2012}$ with scaled ratio in `[1.040155, 1.040157]`.
  - Odd `d=993 = 31 * 2^5 + 1` ($\mathrm{wt}=6$), `n=2015 > 1984 = 2(d-1)`: dominating indices are `{993, 995, ..., 1023}`; exact $\mathrm{wt}(X(993,2015)) > 2^{2013}$ with scaled ratio in `[1.048133, 1.048135]`, and exact identity $\mathrm{wt}(X(993,2015)) = \mathrm{wt}(X(1008,2015))$.
- `THEOREM 2`: exact integer verification of all binary-weight, size, and Chebyshev inequalities for Parts A (even) and B (odd) across all `105` pairs $6 \le w \le 20$, $w+4 \le k \le w+10$. Plus direct exact weight checks at $w=6$: even exceeds $2^{n-2}$ at $k=4..8$; odd exceeds $2^{n-2}$ at $k=5..8$ and at the exact Theorem 2B threshold $k=10$ ($d=31\cdot 2^{10}+1, n=64002$).

Hand-checked every line of Lemma 1 (Frobenius in $\mathrm{GF}(2)[t]$), Theorem 1 (incl. reflection remark), and Theorem 2 Parts A & B (no-carry disjoint bit supports, Chebyshev variance $n/4$, $4n/2^{2k}$ bounds, `1536 > 2` in Part B); zero gaps.

## 3. Author `verify.py` Audit & Run

Command: `.venv/bin/python -B -W error -u targets/cusick-math0608369-wt-bound/verify.py`
AST audit: `lines=182`, `floats=[]`, `divs=[]`, `imports=[]`, `bad_names=[]`. Exit status: `0`.

Output: literal ANF monomial evaluation (`21` pairs $1\le d\le n\le 6$), Lemma 1 brute-force (`55` pairs $1\le d\le n\le 10$), even `(1008, 2014)` ratio in `[10401, 10402]/10000`, odd `(993, 2015)` ratio in `[10481, 10482]/10000` & `== wt(X(1008,2015))`, Theorem 2 inequalities (`6<=w<=12, w+4<=k<=w+8`), `ALL CHECKS PASSED`.

## 4. Minor Non-Blocking Notes

None. (Zero discrepancies in primary statement, numbering, proof, or verifier.)
