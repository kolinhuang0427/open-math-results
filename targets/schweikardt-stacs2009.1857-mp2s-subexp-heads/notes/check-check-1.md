# Gate 1 Independent Verification — `schweikardt-stacs2009.1857-mp2s-subexp-heads`

- **Verifier:** `check-1`
- **Verdict:** **PASS**
- **Date:** 2026-12-24
- **Target files:** `TARGET.md` (23 lines), `PROOF.md` (202 lines), `verify.py` (481 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`NO_LOCAL_DEDUP_HITS` across `targets/`, `INDEX.md`, `RESULTS.md` for `stacs.2009.1857`, `0902.1605`, `mp2s`).
- **Primary source:** Downloaded `LIPIcs.STACS.2009.1857.pdf` (12 pp., 107K, CC-BY-ND 3.0) to `scratch/schw09/paper.pdf` and read all 12 pages (`page_text`). Verified verbatim §5 p. 59 open question, `mp2s`-automaton model (§3 pp. 53–54), `Disj_n` (§4 p. 54), Prop. 4.2 (p. 55), Thm. 4.3 (pp. 55–58), and Remark 4.4 (p. 58).

## Independent Proof Audit

- **Model & Scope:** Matches Schweikardt's deterministic forward-only `mp2s`-automaton `(D_n, m, k_f, 0)` with `m > 1`, `k = 2k_f`, halting when all heads reach `end`. Scope boundary is explicitly and accurately disclosed: resolves `m = 2^{o(n)}` and `m = 2^{n^{1-ε}}` for every fixed `ε ∈ (0, 1/2)` with **NO** (`k_f = o(√n)`), while leaving `m = 2^{o(√n)}` (incl. `m = 2^{n^{1/3}}` in Remark 4.4 and `m = poly(n)`) explicitly open.
- **Theorem 1(1) (Parameter bounds):** Verified `1 <= s <= q <= n`, `(k_f - 1)q <= n - 1` (cases `k_f = 1`, `q >= k_f`, `q < k_f`), and `0 <= b <= q - 1 = ⌊(n-1)/k_f⌋` for all `n >= 2, 1 <= k_f <= ⌈√n⌉`.
- **Theorem 1(2)–(3) (Automaton `A_{n, k_f}`):**
  - State space `Q = Q_1 ⊔ Q_2 ⊔ {q_rej}` has exact size `m = (k_f - 1)q + 1 + 2 ∑_{t=0}^{s-1} ∑_{j=0}^{min(k_f t, 2n)} C(2n, j) >= 3 > 1`, bounded by `n + 2s ∑_{j=0}^b C(2n, j)`; at `k_f = ⌈√n⌉`, `s = 1, b = 0, m <= n + 2` (with 1-bit parity `p ∈ {0, 1}` cleanly fixing the round-rollover boundary of Prop. 4.2).
  - Transition function `δ` is total and deterministic, always sets `stay` on `end`, and preserves `|B'| <= k_f(t + 1)`.
  - Claims 1, 2, 3 (Phase 1 exit, buffering/scanning/rollover/termination round invariant incl. `s = 1` and `r = k_f` with `u_0 = n`, and complete Euclidean coverage `⋃_r S_r = {s_1..s_n}`) verified line-by-line.
  - Step bound `(k_f - 1)q + k_f(n + s) + n` verified for both accepting and rejecting runs.
- **Lemma 2 (Binomial sum bound):** Verified `b = 0` and `b >= 1`, `f(x) = x ln(eN/x)` strictly increasing on `(0, N)`, giving `m <= 3n · (2 e k_f)^{n/k_f}` and `lg m <= lg(3n) + (n/k_f) lg(2 e k_f)`.
- **Corollary 3:** Both `(1)` (`k_f(n) = ω(1) => m = 2^{o(n)}`) and `(2)` (`k_f(n) = ⌈n^α⌉, α ∈ (0, 1/2) => m = 2^{O(n^{1-α} lg n)} = 2^{o(n^{1-ε})}` for `ε < α`) verified.
- **§4 Theorem 4.3 consistency:** `k v lg m = Θ(k_f^2 n lg k_f) >> n` for `k_f >= 2` (and `2n >> n` at `k_f = 1`), no conflict.

## Independent Clean-Room Verification

Written before reading `verify.py`: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_schw09.py` (zero-float, exit `0`):
```
PARAM_BOUNDS_AND_THM43_OK n=2..60
CLEANROOM_SIM_OK runs=1132
CLEANROOM_SCHW09_ALL_OK
```

## Finder `verify.py` Audit

- **AST audit:** `{'lines': 481, 'imports': ['itertools.product', 'math', 'random'], 'floats': [], 'float_calls': [], 'divs': [], 'fdivs': []}`.
- **Execution:** `.venv/bin/python -B -W error -u targets/schweikardt-stacs2009.1857-mp2s-subexp-heads/verify.py` exit `0`:
  `PARAM_AND_THM43_BOUNDS_OK pairs=934`, `ASYMPTOTIC_CERTIFICATES_OK lg2_points=4 alpha_third=4 lg_lg_chain=4`, `EXPLICIT_AUTOMATA_OK materialized=14 configs=41 runs=7548`, `ALL_OK`.

## Gate 2 Residuals

- Check post-2009 citations of `doi:10.4230/LIPIcs.STACS.2009.1857` / `arXiv:0902.1605` for any prior `k_f = o(√n)` forward-head `mp2s`-automaton construction for `Disj_n` with `m = 2^{o(n)}` states.
