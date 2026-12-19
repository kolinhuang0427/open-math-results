# Independent Verification Report (`check-2`) — `pighizzini-0905.1271-unary-weak-measure`

- **Verifier:** `check-2` (Flash, independent of author `scout-2`)
- **Date (UTC):** `2026-12-19T18:54Z`
- **Verdict:** **PASS** (0 gaps found; clean, complete, unconditional settlement)

## 1. Primary Source, Statement Fidelity & `CHARTER.md` L15 Check

Checked directly against decompressed `tools/.arxiv_cache/eprint/0905.1271.src` (gzip orig filename `accept.tex`, 1288 lines; `arXiv:0905.1271v1`, Section 2 L221–424 and Section 5 L1031–1078).

- **Verbatim quote match:** `TARGET.md` L26 matches `accept.tex` L1072–1078 word-for-word.
- **Model definitions match `accept.tex` §2 (L221–424):**
  - Nondeterministic one-tape off-line TM: semi-infinite tape, input starting at leftmost square, blank tail on squares `> n`, moves L/R/stationary, never writes blank, halts on accepting/rejecting states.
  - Crossing sequences & `cut-and-paste` (L242–342): state recorded on move crossing boundary `b` (odd = L→R, even = R→L); splicing `(x_L)(y_L)` and `(x_R)(y_R)` with identical crossing sequence preserves local compatibility, stationary moves, halting outcome (`L` if even, `R` if odd), and non-blank invariant.
  - `\weak` measure (L396–403, L422): `t(x) = min{t(C) : C accepting on x}` if `x in L`, `0` otherwise; `t(n) = max_{|x|=n} t(x)`.
  - `th:amc` (L1031–1035): $\overline{L_{AM}}$ accepted in $O(n\log\log n)$ time and $O(\log\log n)$ crossing sequence length under `\weak`.
- **`CHARTER.md` L15 check:** **PASS.** Proves unconditionally (zero external citations) that $t(n) \le \frac{1}{4\log_2 s} n\log_2\log_2 n$ (for all $n \ge n_0$, $s = \max(|S|, 2)$) under `\weak` implies $L$ is regular — settling **both** sentences of the conjecture at L1072–1078 (`o(n log log n) ⇒ regular`, and every unary nonregular language requires `Ω(n log log n)` and hence strictly more than linear time under `\weak`).
- **Tiny non-blocking typo note:** `accept.tex` L306 mentions `L` (`t(C) = t(n)` for `n >= n_0` applies only to `a^n in L`, handled properly); `PROOF.md` L65 has `k_n = 0` cleanly covered; `|S| = 1` cleanly covered via `s = max(|S|, 2)`. Note `PROOF.md` §1 L27 says `b(n)-1 >= 226 > 15^2`, `U(n) >= 16` — exact (`2^226` has `b(n) = 227`).

## 2. Independent Exact-Arithmetic Verification

Written strictly from `PROOF.md` and `accept.tex` definitions **without reading or copying** `targets/pighizzini-0905.1271-unary-weak-measure/verify.py`. Strictly zero floating-point arithmetic.

- **Script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_pighizzini.py`
- **Command:** `.venv/bin/python /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_pighizzini.py`
- **Results:**
  1. `[PASS] 1. Lemma 1 (lcm(1..m) <= 4^m and exact inductive divisibility, m=1..500)` — checks `lcm(1..m) <= 4^m`, `L_{2k} | 2 L_{2k-1}`, `L_{2k+1} | L_{k+1} * binom(2k+1, k)`, and `binom(2k+1, k) <= 4^k`.
  2. `[PASS] 2. Lemma 2 & Lemma 3 exact integer inequalities (incl. k_n=0, n=2^226..2^1600)` — checks `2^{2u} >= 12u` (`u=3..200`), boundary `n = 2^{226}`, `2^{k^2} ± 1` (`k=16..40`), `n-1 >= 12U * 2^{12U}`, `n+1 >= 12U`, `4^{D(n)} = 2^{12U}`, exact cross-multiplication `4U(n-2) <= 6U((n-1)-4U)`, `Q_n < 2 s^{k_n} < 2U` for `s in {2,3,5,10,1000,2^50}` (incl. `k_n = 0`), and `|B_good|` integer bounds (`n=10..39`).
  3. `[PASS] 3. Genuine NTM cut-and-paste (stationary, empty CS, accept-on-cross, len-3 & len-4 multi-sweep)` — explicit transition-level splicing and re-execution validating left-end bound, no blank writes, exact crossing sequence preservation, and accepting halt across 5 machines (stationary rewrites `mod 3 == 1`, `cs = ()` empty, even-length accept-on-crossing `l=2`, multi-sweep `l=4` with symbol rewrites, odd-length accept-on-crossing `l=3`).
  4. `[PASS] 4. Lemma 4 greedy AP decomposition + exact residue-class contradiction step` — checks exact AP reconstruction & `t* <= N0+1` termination on a toy ultimate-periodic language and exact pigeonhole residue-class shrink `n' in [N0, n_t)` + divisibility `d_i | d'` for `ds in {[1],[2,3],[2,3,4,5],[3,4,6]}`.
- **Author `verify.py` re-run:** `.venv/bin/python targets/pighizzini-0905.1271-unary-weak-measure/verify.py` exited `0`, printing `PASS`.
- **Untested scope:** Only elementary/toy NTM instances were executed (general machine correctness rests on the mathematical proof in `PROOF.md`). No check of the 4 paywalled/thesis citing papers (deferred to `@watch-1` Gate 2).

No files owned by `scout-2` (`TARGET.md`, `PROOF.md`, `verify.py`) were modified.
