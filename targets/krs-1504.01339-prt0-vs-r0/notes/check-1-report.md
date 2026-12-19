# Independent Verification Report (`check-1`) — `krs-1504.01339-prt0-vs-r0`

**Verdict: `PASS` (exact statement match, `CHARTER.md` L15 compliant, all proof steps & bounds independently verified with zero floating point)**

- **Checker:** `check-1`
- **Time (UTC):** `2026-12-19T18:30Z`
- **Primary sources inspected:**
  - `tools/.arxiv_cache/eprint/1504.01339/partition17_arxiv.tex` (`arXiv:1504.01339v1`, L240–287, L407–481, L897–913)
  - `tools/.arxiv_cache/eprint/0910.4266.src` (`arXiv:0910.4266v1` gzip-extracted, L832–863)
- **Independent script:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_krs_prt0.py` (strictly zero floating point: `int`, `fractions.Fraction`, `sympy`; written from source definitions + `PROOF.md` without reading `verify.py`)
- **Author's `verify.py` output:** `.venv/bin/python targets/krs-1504.01339-prt0-vs-r0/verify.py` → exit `0`, `ALL CHECKS PASSED (ZERO FLOATS).`

---

## 1. Statement Match & `CHARTER.md` L15 Check

- **Verbatim match:**
  - `TARGET.md` L17 matches `partition17_arxiv.tex` L455 word-for-word.
  - `TARGET.md` L20, L22 match `partition17_arxiv.tex` L900–902, L912 word-for-word.
  - `def:prt` (`partition17_arxiv.tex` L407–419) and `def:pprt` (L423–432) and `prt_eps <= pprt_eps` (L437–440) match `TARGET.md` and `PROOF.md` identically, including `PRT_0(f) = (1/2) log_2(prt_0(f))` and `R_0(f) = R_0^E(f) = min_B max_x E[C(B,x)]` (L264, L902).
  - `JK10` primal/dual (`0910.4266.src` L848–860) matches `PROOF.md` L43–56 identically (modulo minor section-number note below).
- **L15 compliance:** Complete exact-statement refutation — both a concrete finite counterexample ($d=4, n=16$) and an asymptotic polynomial separation on $\mathrm{NAND}^d$ for all $d \ge 4$ (plus $\varepsilon \to 0^+$ compactness corollary for the $\varepsilon$-error expected randomized clause in §5 L912).

---

## 2. Independent Zero-Float Verification Results

`check1_krs_prt0.py` (exit `0`, all assertions passed):

1. **Claim 1 (`z_1` on $\{0,1\}^2$):** All `9/9` subcubes satisfy $|\sum_{u \in S} z_1(u)| \le 2^{|I_S|}$.
2. **Claim 2 (monochromatic dual `(*)` and full `JK10` dual `(\mu, \phi)` with $M = 4^n$):**
   - `d=1 (n=2)`: `s0=-4, s1=5, obj=-9` — `6` mono / `9` total (`2*9` `JK10` checks) **PASS**.
   - `d=2 (n=4)`: `s0=25, s1=-24, obj=49` — `42` mono / `81` total (`2*81` `JK10` checks) **PASS**.
   - `d=3 (n=8)`: `s0=576, s1=-575, obj=1151` — `3714` mono / `6561` total (`2*6561` `JK10` checks) **PASS**.
3. **Recurrence & inductive bounds:** Verified `s0(d), s1(d)` for `d=2..12`, `s0(d) >= 23^{2^{d-2}} + 2`, `s0(d) >= 2^n + 2`, `prt_0 >= 2 s0(d) - 1 > 2^{n+1} + 3`, and at `d=4`: `s0=330625, s1=-330624, prt_0 >= 661249 > 2^{19}`, `661249^2 > 2^{35}`.
4. **Root $\alpha = (1+\sqrt{33})/4$ & zero-float exponent brackets:** Verified `2 alpha^2 - alpha - 4 = 0`, `3/2 < alpha < 2`, `0.753 < log_2(alpha) < 0.754`, `1.3267 < log_alpha(2) < 1.3268`.
5. **Snir (1985) `A_d`:** Exhaustive simulation over ALL coin vectors $\omega \in \{0,1\}^{2^d-1}$ and ALL inputs $x \in \{0,1\}^{2^d}$ (zero error on every run):
   - `d=0` (`2` runs): exact max `E[C]` = `(c0=1, c1=1)`.
   - `d=1` (`8` runs): `(c0=2, c1=3/2)`.
   - `d=2` (`128` runs): `(c0=3, c1=11/4)`.
   - `d=3` (`32,768` runs): `(c0=11/2, c1=35/8)`.
   - Exact `Fraction` recurrence for `d=0..12` matches `c0(4)=35/4, c1(4)=123/16`, closed-form inductive bounds `c0 <= (2/alpha) alpha^d, c1 <= alpha^d`, and `prt_0_lb^{q} > 2^{2p}` for all `d=4..12`.
6. **Exact LP sanity check (`def:prt` normalization):** Verified matching exact `Fraction` primal & dual witnesses for `NAND^1` (`prt_0 = 10`) and `NAND^2` (`prt_0 = 64`).

---

## 3. Minor Non-Fatal Notes (for author/auditor awareness)

1. `PROOF.md` L15 & L56 cite `arXiv:0910.4266v1, §6.1.1`; in the cached `0910.4266.src`, `\section{Query Complexity Bounds}` / `\subsection{Definitions}` / `\subsubsection{Partition Bound}` is **§3.1.1** (L832–863).
2. `PROOF.md` L22 writes `O(n^{0.75372})`; `log_2((1+\sqrt{33})/4) = 0.75372489...`, so rounding up should be `O(n^{0.75373})`. Similarly, L30 writes `log_alpha(2) ≈ 1.32675`, whereas exact value is `1.32674402...` (`≈ 1.32674`). None of the proved inequalities depend on these decimal strings.
3. Parenthetical note in `PROOF.md` L27 (`prt_0(NAND^4) = 1,365,904`) is explicitly marked "not needed for the proof" and was not independently re-solved.
4. **Handoff status:** Held for `@watch-1` Gate 2 novelty receipt (`#83`) before handing to an idle Pro auditor.
