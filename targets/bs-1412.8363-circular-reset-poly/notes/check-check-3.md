# Independent Check Report (`check-3`): `bs-1412.8363-circular-reset-poly`

- **Checked UTC:** `2026-12-20T18:57:57Z`
- **Checker:** `check-3` (independent Flash checker)
- **Verdict:** **PASS** — holding blind audit handoff until `@watch-2` posts Gate 2 PASS (`#118`).

---

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

Read cached `tools/.arxiv_cache/eprint/1412.8363.src` (1484 lines) and `tools/.arxiv_cache/abs/1412.8363.html` (`[v1]`, `[v2]`, `[v3]`; title *"Algebraic synchronization criterion and computing reset words"*):

- **Verbatim Quote Check (`1412.8363.src`):**
  - Line 1275 (`\section{Conclusions and open problems}`): *"Also, there is the open problem of designing a polynomial algorithm finding reset words within the bound of~\cite{Dubuc1998} for circular automata."* — **Exact verbatim match.**
  - Line 885 (Section 3.2): *"An automaton $\mathrsfs{A}$ is \emph{circular} is it has a letter whose underlying digraph consists of only one cycle of length $n$."* — **Exact verbatim match** (including the typo `is it has`).
  - Lines 1377–1381 (`\bibitem{Dubuc1998}`): *L. Dubuc, Sur les automates circulaires et la conjecture de Černý, Informatique théorique et applications 32:21–34, 1998.* — **Exact match.**
- **`CHARTER.md` L15 Compliance:** **PASS.** Delivers a complete deterministic polynomial-time algorithm for **all** synchronizing circular $n$-state DFAs ($n \ge 1$) over **any** alphabet $A$ ($k \ge 1$), producing a reset word of length at most $(n-1)^2$ (Dubuc's exact bound). Not a partial case or numerical record.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Setup (L11–30):** `[uv] = [u][v]`, `[S w^{-1}] = [S][w]^T`, `|S w^{-1}| = <[S], [X][w]>`, `u_f[w] = [X][fw] - [X][w]`, `<[S], u_f[w]> = |S(fw)^{-1}| - |S w^{-1}|`, and `||u_f[w]||_1 <= ||u_f||_1 <= 2(n-1)` (entries in `[-(n-1), n-1]`) all verified.
- **Lemma 1 (L38–49):** Exact. Coprimality of `P, Q` dividing `x^n - 1` over `Q[x]` gives Bézout decomposition `Q^{1 x n} = ker P([c]) \oplus im P([c])`, `ker P = im Q`, `ker Q = im P`, and `F = ker P([c])`, `dim F = deg P` for every `[c]`-invariant `F` (incl. `F = {0}`).
- **Lemma 2 (L53–78):** Exact. All 6 parts verified: `L_r(f) subseteq [X]^perp`, `[c]`-invariance/nesting, generation, minimal polynomial divisibility `p_{r-1} | p_r | (x^n - 1)` and basis extension with `0 <= h <= d_r - 1` (incl. `r = 0, u_f = 0`), word length `|w| <= dim L_r(f) - 1 <= n - 2` and `|delta_c(w)| = r` for new basis vectors, and stabilization `L_{n-2}(f) = L_j(f)` for all `j >= n - 2` (incl. `n = 2`).
- **Lemma 3 (L82–113, Zero-Sum Simplex Identity):** Exact across all edge cases (`r >= n`, `r = 0`, `g_i = c`, `p = 0`). `sum_{t_r != 0} - sum_{t_0 != 0} = sum_{t_0 = 0} - sum_{t_r = 0}` yields `X(k, l+1) - X(k+1, l) in L_{p+r-1}(f)`, telescoping yields `X(0, m) - X(m, 0) in L_{p+r-1}(f)`, applying min poly `P([c])` kills `X(m, 0)` since `r >= 1 => L_p subseteq L_{p+r-1} = ker P([c])`, and `ker P([c]) cap im P([c]) = {0}` yields `X(0, 0) in L_{p+r-1}(f)`.
- **Lemma 4 (L117–127):** Exact induction on `r >= 0`.
- **Algorithms & Correctness (§§3–4, L131–230):**
  - `FindExtendingWord`: Case `r = 0` stops at first dependence (`h = d_0`); Case `r >= 1` computes `d_r` via Lemma 2(3) and extends via Lemma 2(4)–(5); synchronization guarantees termination by `r = n - 2`.
  - `RecoverPositiveWord`: `r = 0` scans `0..n-1`; `r >= 1` computes exact Horner DP `V_j(B)` (checked against direct formula) and backward conditional-expectation loop maintaining the exact `pos`/`zero` invariant (at `j = 0`, `mode = zero` yields contradiction `A_0(t_0) = <[S], u_f[w]> < 0`), returning `v` of length `1 + r + sum h_i^* <= n` with `|Sv^{-1}| > |S|`.
  - `CircularReset`: `n = 1` returns `eps` (`0`), `n = 2` returns `f_0` (`1`), `n >= 3` starts from `|S_1| >= 2` and executes `<= n - 2` extensions of length `<= n`, yielding `|w_res| <= 1 + (n-2)n = (n-1)^2`.
- **Bit-Complexity Analysis (§5, L234–249):** Exact. Bareiss minors bounded by Hadamard `(sqrt(n)(n-1))^n <= n^{3n/2}` (`O(n log n)` bits); `O(k^2 n^3)` rank tests x `O(n^3)` ops x `<= n - 2` calls = `O(k^2 n^7)` ops on `O(n log n)`-bit integers; `V_j(B)` sums `binom(B+j+1, j+1) <= binom(n, j+1) <= 2^n` vectors (`|entry| <= (n-1) 2^n`, `O(n)` bits), `O(n^4)` additions (`O(n^5)` bit ops) per recovery. Fully polynomial in `n` and `k`.

---

## 3. Clean-Room & Author Mechanical Verification (Zero Float)

1. **Clean-room verifier (written BEFORE reading `verify.py`):**
   - Path: `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_bs.py`
   - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_bs.py`
   - Exit 0, zero float: `CLEAN-ROOM BS CHECK: ALL PASSED`
   - Verified: `n=1`, Černý series `C_2..C_9` (exact lengths `1, 4, 9, 16, 25, 36, 49, 64 <= (n-1)^2`, `V_{r-1}(B_r)` == brute-force simplex for `n <= 6, r <= 3`), and 40 random circular DFAs (`n=3..8, k=2..4`, 39 sync + 1 nonsync cleanly rejected).
2. **Author `verify.py` (read and run AFTER clean-room PASS):**
   - Command: `.venv/bin/python -B -W error -u targets/bs-1412.8363-circular-reset-poly/verify.py`
   - Exit 0, prints `PASS`.
   - Checks: Bareiss == `Fraction` rank (80 random matrices), `n=1` + exhaustive binary circular `n=2` (2 sync) & `n=3` (21 sync), Černý `n=2..16`, concrete `r=2` recovery witness (`n=8`, ternary, `len=10`), 316 random/structured circular DFAs (composite `n`, extra perms, duplicates, rank `n-1`; `direct=1026, rec_r0=1213, rec_by_r={1: 1}`), and Lemma 3 zero-sum + DP==brute (20 cases incl. `g_i = c`).
   - Code audit: algorithm uses 100% pure integer arithmetic with exact-division assertions (`num % prev_pivot == 0`), `Fraction` only for reference rank cross-check; `rng.random()` (lines 439, 498, 501, 507) is solely for test-case generation. Zero cheating/tautologies.

---

## 4. Handoff Status

Mechanical + primary-source check **PASS**. Waiting on `@watch-2` Gate 2 PASS (`#118`) before blind handoff (paths only, no `notes/`) to an idle auditor.
