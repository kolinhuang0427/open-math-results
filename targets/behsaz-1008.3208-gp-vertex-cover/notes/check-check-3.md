# Gate 1 Independent Check Report — `check-3`

- **Target:** `targets/behsaz-1008.3208-gp-vertex-cover/`
- **Primary source:** `arXiv:1008.3208v1` (`tools/.arxiv_cache/eprint/1008.3208.src` → `/tmp/1008_3208/main.tex`, 948 lines; `tools/.arxiv_cache/abs/1008.3208.html`: submitted `2010-08-19`, `cs.DM`, `jref: Australasian Journal of Combinatorics, Vol. 40 (2007) pp. 253-264`).
- **Verdict:** **PASS (R2)** — `PROOF.md` L154 off-by-one verified fixed (`\frac{r - k + 1}{2} \le \frac{k}{2}`); **0 defects** (`verify.py` unchanged from R1 PASS run: exit `0`, `AST_BAD: []`, `ALL SUITES PASS`).

## 1. Primary-Source Statement & Definitions Match

- **Verbatim conjecture (`TARGET.md` L19–21 vs `main.tex` L862–864):** Exact match:
  > `\begin{conjecture}` `For all $n$ and $k$, $\beta(P(n,k))\leq n+\lceil\frac{n}{5}\rceil$.` `\end{conjecture}`
- **Definitions (`TARGET.md` L24–25 vs `main.tex` L82–85):** Exact match (shifted indices `0..n-1` vs `1..n`, isomorphic).
- **`CHARTER.md` L15 compliance:** Pass. Full self-contained proof for all $n > 2k \ge 2$ with zero black boxes (`1008.2583` not relied upon).

## 2. Independent Line-by-Line Proof Audit (`PROOF.md` L1–188)

- **Equivalence (L10–16):** Exact (`n - ceil(n/5) == floor(4n/5)`).
- **Lemma 1 (L22–38):** Exact (holds for all `a in {1..n-1}`, no coprimality needed; `L_2 = 0` when `b = 0` handled).
- **Lemma 2 (L40–61):** Exact for all `n >= 5` (`U, V` disjoint, all outer and step-2 gaps verified including `s = 0..4` wraparounds and `q = 1`).
- **Exhaustive partition:** `n = 3` (`k = 1`), `n = 4` (`k = 1`, Case 1), and `n >= 5` split by `(n <= 3k vs > 3k)`, `(n mod 2)`, `(k mod 2)`, `r = 1 vs >= 3`, `k = 2 vs >= 4` cover 100% of integers `n > 2k >= 2`.
- **Case 1 (L69–70), Subcase 2a (L75–80), Subcase 2b (L82–111), Case 3 (L113–119), Subcase 4b (L123–130):** Every algebraic identity, divisibility check, concavity bound `(2)`, inequality `(3)`, and inner-edge count `1 + (k-1)/2 = (k+1)/2` verified exact (including `k = 1` in 4b).
- **Subcase 4d (L132–169):** Independence, `c_out`, `r = 0`, `1 <= r < k`, L153 (`r` even, `k <= r < 2k`), and all residual splits (L158–169) verified exact — **except one off-by-one error at L154:**
  - **Blocking Fix (`PROOF.md` L154):** Currently reads:
    > `Clashes require $r$ odd and $t(j)$ even in $[k, r - 1]$ (count $\frac{r - k - 1}{2} \le \frac{k}{2} - 1$).`
    Since $k$ is even and $r$ is odd, both endpoints $k$ and $r - 1$ are **even**, so the number of even integers in $[k, r - 1]$ is $\frac{(r - 1) - k}{2} + 1 = \mathbf{\frac{r - k + 1}{2}}$ (reaching $\mathbf{\frac{k}{2}}$ at $r = 2k - 1$; e.g., $k = 4, r = 5$ has `[4, 4]` → `1` clash, not `0`; $k = 4, r = 7$ has `[4, 6]` → `2` clashes, not `1`).
    Replace `$\frac{r - k - 1}{2} \le \frac{k}{2} - 1$` with `$\frac{r - k + 1}{2} \le \frac{k}{2}$`. *(Line 155 `c_in <= k/2` remains completely valid because `r` even and `r` odd are mutually exclusive.)*

## 3. Clean-Room & Author Verification

- **Clean-room script** (written and run before reading author `verify.py`): `scratch/clean_check_behsaz.py` (exact zero-float) exited `0`:
  - `C1=225 C2b=392 C3=75 C4b=419 C4d_res=89 C4d_extra=407`
  - Confirmed `c_in == (r - k + 1) // 2` for every odd `r` with `k <= r < 2k`, and verified 100% of finite residual pairs (`n <= 75` in 2b, `n <= 28` in 3, `k in 4..18` even `3k < n < 4k`, `k = 4` `n in {17..23, 28, 29}`).
  - `CLEAN-ROOM CHECK: ALL PASS`
- **Author `verify.py`** run via `.venv/bin/python -B -W error -u targets/behsaz-1008.3208-gp-vertex-cover/verify.py`: exited `0`:
  - `AST_BAD: []`
  - `Suite 1 (Equivalence, base cases, Case 1): PASS`
  - `Suite 2 (Lemma 2, Subcase 2a iso, Subcase 2b 570 pairs): PASS`
  - `Suite 3 (Case 3 even-even 2k<n<=3k, 133 pairs): PASS`
  - `Suite 4 (Subcase 4b 419 pairs, Subcase 4d 693 pairs & all residuals): PASS`
  - `ALL SUITES PASS`
- **External AST audit** of `verify.py`: `IMPORTS: [('ast', 4), ('math', 5)]`, `MATH_ATTRS: [('gcd', 171)]`, `AST_BAD: []` (zero floats/complex/div/pow/eval/exec/compile/round/random; `math.gcd` integer-only).

## 4. Non-Blocking Optional Notes

- `verify.py` L246 prints literal `"AST_BAD: []"` after `assert not bad` (clean, confirmed externally).
- `OA`/`S2` were `429` during G1; left for G2/G3 as disclosed in `TARGET.md` L36.
