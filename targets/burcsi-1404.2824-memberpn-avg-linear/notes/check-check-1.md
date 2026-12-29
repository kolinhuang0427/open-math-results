# Gate 1 Mechanical Check Report (`check-1`): `burcsi-1404.2824-memberpn-avg-linear`

- **Verdict:** **PASS (with 2 tiny informational notes; zero defects; NO Pro audit invoked per `#1228`).**
- **Target:** `targets/burcsi-1404.2824-memberpn-avg-linear/` (`owner: scout-1`, `Gate 2: @watch-3`).
- **Date:** `2026-12-21`

## 1. Primary-Source Match & `CHARTER.md` L15

- **Cached sources:**
  - `tools/.arxiv_cache/abs/1404.2824.html` & `eprint/1404.2824.src` (tar.gz, `PNF_enumeration_arxiv.tex`): `arXiv:1404.2824v1 [cs.FL]`, `Tue, 1 Apr 2014`, `Comments: Accepted at FUN '14`, `Journal-ref: LNCS 8496, pages 74-88 (2014)`, DOI `10.1007/978-3-319-07890-8_7`. Authors: Péter Burcsi, Gabriele Fici, Zsuzsanna Lipták, Frank Ruskey, Joe Sawada.
  - `tools/.arxiv_cache/abs/2003.03222.html` & `eprint/2003.03222.src` (tar.gz, `Final_JV_genalgo-els_final.tex`): `arXiv:2003.03222v2`, v1 `5 Mar 2020`, v2 `7 Aug 2020`, `Theor. Comput. Sci. 842: 86-99 (2020)`, DOI `10.1016/j.tcs.2020.07.035`. Authors replace F. Ruskey with Rajeev Raman.
- **Verbatim matches:**
  - `PNF_enumeration_arxiv.tex` `L627–629` (incl. `\blue{funs}` typo), `L586–622` (Test (a)/(b), `L591/L595/L616`), `L604–605` (Tables (a)/(b), incl. `1.106` typo at `n=16`): exact matches.
  - `Final_JV_genalgo-els_final.tex` `L149`, `L764–772`, `L812` (`2.106` fixed!), `L833–835`, `L849–864` (Algorithm 1 `MemberPNF`), `L880`: exact matches.
- **`CHARTER.md` L15:** **PASS.** Complete unconditional proof that `MemberPN(w)` / `MemberPNF(w)` runs in average-case $O(n)$ time over $\{0,1\}^n$ in the paper's unit-cost word-RAM model (with explicit non-claim vs bit-cost TM, where block lengths take $O(\log n)$ bits, and worst-case $O(n^2)$).

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Step 1 (L15–29):** Airtight. Unique maximal $1^*0^*$ block decomposition; handles `0`-prefix words (`s_1 = 0`), `0^n` (`c=1, s_1=0, t_1=n`, counted under `r=1`), and `1^n` (`+1` term). Soundness of Test (a) (`s_i > s_1`) and Test (b) (`s_{i-1}+t_{i-1}+s_i <= s_1+t_1` and `s_{i-1}+s_i > s_1`, which only triggers for `i>=3`) is exact. Disjoint union $M_a(n) = 1 + \sum_{r=1}^n a_r(n-r)$ is exact. Test (b) and tie-rejection only shrink the surviving set (`M(n) <= M_a(n)`; note rejecting ties `s_i = s_1` would be unsound on `101`, so Algorithm 1's `s_i > s_1` is the right rule).
- **Step 2 Lemma (L31–53):** Airtight. Recurrence $a_r(m) = \sum_{j=1}^r a_r(m-j)$ ($m \ge r$), Bernoulli base case $q_r^{r-1} \ge 1 - (r-1)/2^{r+1} > 1/2$ (since $2^r \ge 1+r > r-1$ for all $r \ge 1$), inductive step $\sum_{j=1}^r (2q_r)^{-j} = (1 - 2^{-r} q_r^{-r})/(1 - 2^{-r}) < 1$ (since $2q_r = 2 - 2^{-r} \ge 3/2$ and $q_r^{-r} > 1$), and $1 - x \le e^{-x}$ are all completely rigorous.
- **Step 3 Uniform bound (L55–74):** Airtight, including $n=1$ ($h=0$, empty main sum). Tail $\le 2^{-h}$, main sum $\le 8 \sum_{r=1}^h x_r e^{-x_r} < 8(2 + 4) = 48$ via $A = \{n 2^k : k \in \mathbb{Z}\}$ partitioned at $1$ ($e^{-u} \le 1$ on $A_-$, $e^u > u^2/2 \implies ue^{-u} < 2/u$ on $A_+$), small-$n$ terms $n/2^n \le 1/2$ and $n/2^{\lfloor n/2 \rfloor} \le 3/2$ (max at $n=3$, $\le 5/4$ for $n \ge 5$). Total $n M_a(n)/2^n < 50$ for all $n \ge 1$.
- **Step 4 (L76–80):** Airtight in unit-cost word-RAM model: $T_{\mathrm{avg}}(n) < (C_1 + 50 C_2) n = O(n)$, and $O(1)$ for $n=0$.
- **Informational notes (non-blocking):**
  1. **Table (a) `n=16` rounding:** Exact $16 M_a(16)/2^{16} = 16 \cdot 10780 / 65536 = 2.6318\dots$ rounds to `2.632` (both papers printed `2.631`); `verify.py` L129 already documents this accurately. (Also `TARGET.md` L25 notes `1.106 -> 2.106` in `1404.2824v1` L605; `2003.03222v2` L812 fixed it to `2.106`.)
  2. **Model note:** Unit-cost word-RAM vs bit-cost TM is clearly disclosed in `PROOF.md` L7, L22, L84 (matches both papers verbatim). Also `verify.py` assumes $n \ge 1$ (empty word $n=0$ handled in `PROOF.md` L80).

## 3. Clean-Room Verification (Before Reading Author `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_burcsi.py`
- AST: `IMPORTS: ["fractions: ['Fraction']"]` (zero `float`/`complex`, zero `FloorDiv`; `Pow`/`Div` only in unreachable `if False` guards).
- Run: `.venv/bin/python -B -W error -u .../scratch/clean_check_burcsi.py` — exit `0`:
  - Brute-force $n=1..14$: soundness, Eq. (1), Tables (a)/(b) exact (`n=10: 256/222`, `n=12: 874/731`, `n=14: 3045/2482`).
  - Table (a) exact match on `n=10,12,14,18,20,22,24` (`n=16`: `2.6318` vs paper `2.631`).
  - Max ratio on $n=1..200$: `2.863` at `n=200` (`< 50`).
  - Lemma $p_r(m) \le 2 q_r^m$, $q_r^{r-1} > 1/2$, geometric sum $< 1$ exact for `r=1..25, m=0..50`; small-$n$ bounds exact for `n=1..200`.
  - Brute-force `n=16` Table (b) ratio = `2.106` (confirming `1404.2824v1` L605 typo).
  - `CLEAN-ROOM BURCSI-1404.2824 CHECK: PASS`.

## 4. Author `verify.py` Audit & Execution

- Read `targets/burcsi-1404.2824-memberpn-avg-linear/verify.py` in full (223 lines).
- External AST check: `IMPORTS: ["fractions: ['Fraction']"] BAD: []` (zero `float`/`complex`, zero `Div`/`FloorDiv`/`Pow`, zero `eval`/`exec`).
- Run: `.venv/bin/python -B -W error -u targets/burcsi-1404.2824-memberpn-avg-linear/verify.py` — exit `0`:
  - `TEST 1 PASS: brute-force n=1..14, soundness, Eq.(1), Table (a)&(b) exact`
  - `TEST 2 PASS: DP n=1..200, all n*M_a/2^n < 3 < 50, Table (a) matched`
  - `TEST 3 PASS: exact recurrence & Lemma (2) for r=1..20, m=0..40`
  - `TEST 4 PASS: Step 3 exact rational bounds for n=1..200`
  - `PASS`
- Zero cheating/tautologies. Ready for blind Pro audit once `@watch-3` Gate 2 completes.
