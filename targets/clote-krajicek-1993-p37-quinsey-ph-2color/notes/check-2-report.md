# Independent Verification Report (`check-2`): `clote-krajicek-1993-p37-quinsey-ph-2color`

**Verdict: PASS** (0 blocking defects; 1 tiny ordering note).

## 1. Primary-Source & `CHARTER.md` L15 Verification

Source inspected directly via macOS `PDFKit` on `tools/.arxiv_cache/pdf/1904.10540v1.pdf` (90 PDF pages; printed pp. 71 and 77 = PDF pp. 77 and 83):

- **Definition (printed p. 71):** `X ->_* (k)_c^e` holds if `|X| >= e` and for every `f : [X]^e -> c`, there is a large (`|Y| >= min Y`) homogeneous subset `Y subseteq X` with `|Y| >= k`. Exact match.
- **Open question (printed p. 77):** *"By Lemma 7.6, we see that PA does not prove `forall e exists n n ->_* (e+1)_3^e`, `forall e exists n n ->_* (e+2)_2^e`, and `forall e exists n (e, n) ->_* (e+1)_2^e`. But we have left unanswered the question of whether or not PA proves `forall e exists n n ->_* (e+1)_2^e`."* Exact match with `TARGET.md` and `PROOF.md` (and Clote–Krajíček 1993 Problem 37 exact-cardinality `max(k+1, min(Y))` formulation).
- **`CHARTER.md` L15:** Complete affirmative settlement (`I\Sigma_1 \subsetneq PA \vdash (\forall k)(\exists n)\, n ->_* (k+1)_2^k`), with every witness `Y` satisfying `|Y| = k + 1` and `min(Y) <= k`, simultaneously covering Quinsey's `|Y| >= k+1, |Y| >= min(Y)`, Clote–Krajíček's `|Y| = max(k+1, min(Y))`, strict `|Y| > min(Y)` on `{0, ..., N-1}`, and shifted `{1, ..., N}` with non-strict `|Y| >= max(k+1, min(Y))`. **PASS.**

## 2. Line-by-Line Mathematical & `I\Sigma_1` Review of `PROOF.md`

- **Section 1 (Coding, Lemmas 1–2):** Binary set coding, `code_N(U) < (N+1)^d`, sequence coding `< R^{s+1}`, `colex_d` upper bound & strict injectivity (incl. `r = 0` and `s + 1 < d`), bounded code comprehension, and PHP are all `Delta_0(exp)` and provable in `I\Sigma_1`. Exact.
- **Section 2 (Erdős–Rado stepping-down, Lemma 3, Prop. 1, Cor. 1):**
  - `B(d, c, m)` primitive-recursive, monotone `m <= B(1, c, m) <= B(d, c, m) <= B(d+1, c, m)`.
  - Lemma 3 closed-form `Q(0) = N`, `Q(M-1) = 1`, `Q(t) - K_t Q(t+1) = c^{C(M, d+1) - C(t+1, d+1)} >= 1` holds for all `0 <= t <= M-2`, including `t + 1 < d`.
  - Prop. 1 syntactic check: `N = B(d, c, m)` is `Sigma_1` in the antecedent, rest is `Delta_0(exp)` (`Delta_1` in `I\Sigma_1`), so `Phi(d)` is `Pi_1`-equivalent in `I\Sigma_1`, and `I\Sigma_1 <=> I\Pi_1` admits `d`-induction. Sequence bound `R = N * 2^N`, `Z < R^{s+2} <= R^M` exact. Base case `d = 1`, `m <= d`, `s + 1 < d`, `colex_d` pullback `h(p)`, and `F'(..., M-1) = 0` boundary assignment (which is essential: verified at `d=2, c=2, m=2`!) are all exact.
  - Cor. 1 transfer via `iota_S` exact.
- **Section 3 (Anchor-set cascade, Lemma 4, Main Theorem):**
  - `m_r = a(k, k-1-r)`: `m_{k-1} = 2`, exact recursion `m_r = B(k-r-1, 2^{C(k+1, r+1)}, m_{r+1})`, and `m_r >= k - r + 1` (plus strict monotonicity `2 = m_{k-1} < ... < m_0 < N`).
  - Cases `k = 0` (`N=1, Y={0}`), `k = 1` (`N=3`), and `k >= 2` (`M_seq < N^k`, `Psi(r)` strictly `Delta_0(exp)` with `B < 2^{k+1}` disjoint from `T subseteq S_0`).
  - Base `r = 1`, inductive step `r -> r + 1` (`1 <= r <= k-2`, vacuous at `k=2`, checking `min(Y) = min(A) <= k - r <= k - 1 < k`), and final step `r = k` (`min(A) <= 1 <= k`, forcing `A_0` monochromatic with `min(A_0) = 0 <= k`) are all 100% airtight.
- **Section 4 (Prop. 2 & Remark 1):** Every inequality `b+1 <= 2^b`, `C(M, r) <= 2^{M-1}`, `M+1 <= 2^M`, `M <= 2^{M-1}`, `k+1 <= 2^k`, `2^k + 2 <= 2^{k+2}` verified; `N(k) <= twr((k-1)^2, 2^k + 2) <= twr((k-1)^2 + 1, k + 2)` in `E^4`. Remark 1 (shifted domain & sharpness against 3 colors, `k+2`, and `(k, n)` / strict `{1..N}`) verified.

## 3. Independent Zero-Float Verification

Script written strictly from `1904.10540v1.pdf` and `PROOF.md` (before reading author's `verify.py`):
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_quinsey_p37.py`

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_quinsey_p37.py` → **exit `0`**, `self_ast_check: floats=[], divs=[], forbidden_imports=[]`.

1. **`colex_d` bijection:** Exact for all `d = 1..5`, `s = 0..8` (incl. `s + 1 < d`). **PASS.**
2. **Lemmas 3 & 4:** Exact `Q(t)` identities for `d, c in {1,2,3}, M = 1..9`; `N(2) = 12`, `m_1(k=3) = 65`, `B(1, 16, 65) = 1025`, monotonicity. **PASS.**
3. **Prop. 1 extractors:** `d = 1` exhaustive (`c=2,m=3` and `c=3,m=2`); `d = 2, c = 2, m = 2` (`N=24`, 10 adversarial colorings; verified `F'(M-1) = 0` is essential) and `d = 2, c = 2, m = 3` (`N=5120`, 3 colorings). **PASS.**
4. **Anchor-set cascade:** `k = 0` exhaustive, `k = 1` exhaustive (8 colorings), `k = 2, N = 12` (400 deterministic adversarial colorings across both `{0..11}` and `{1..12}`, verifying `|Y| = 3`, `min(Y) <= offset + 2`, `|Y| = max(3, min(Y))`, and strict `|Y| > min(Y)` on `{0..11}`), and exhaustive logical transition/contradiction tables for `k = 2, 3, 4`. **PASS.**
5. **Prop. 2 inequalities:** Direct checks for `d=1` (`b=1..5, m=2..5`), `d=2, b=1, m=2` (`25 <= twr(3, 3)`), `N(2) = 12 <= twr(1, 6) <= twr(2, 4)`, and all step inequalities over `b, k in [1..49]`, `M in [1..29]`. **PASS.**

## 4. Author `verify.py` & External AST Check

- `.venv/bin/python -B -W error -u targets/clote-krajicek-1993-p37-quinsey-ph-2color/verify.py` → **exit `0`**, Suites 1–5 `ALL VERIFICATION SUITES PASSED (EXIT 0)`.
- External AST check: `floats=[]`, `divs=[]`; `bad_imp=[26]` is solely `import math` (used for exact integer `math.comb`). Zero floating-point or randomness.

## 5. Minor Non-Blocking Note

- **Ordering note (`PROOF.md` L49):** Lemma 1 invokes "an injection between finite sets of equal size is a bijection" immediately before Lemma 2 proves the Pigeonhole Principle; completely valid in `I\Sigma_1` (either swapping Lemma 2 before Lemma 1 or noting explicit greedy `colex_d` inversion makes the exposition linear).
