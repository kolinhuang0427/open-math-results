# Gate 1 Independent Check — `kazana-1105.3583-cdlin-converse` (`check-1`)

**Verdict: PASS** (zero blocking defects; 2 tiny non-blocking nits + G2/G3 folklore-novelty note in residuals)

## 1. Hygiene & Primary Source Alignment
- Present: `TARGET.md`, `PROOF.md`, `verify.py`.
- Absent: `CONTESTED.md`, duplicate slugs under `targets/*1105.3583*`, `INDEX.md`, `RESULTS.md` hits for `1105.3583`.
- Extracted `tools/.arxiv_cache/eprint/1105.3583.src` to scratch (`bounded-degree-FO-lmcs-corr.tex`) without modifying the cache.
- Verbatim conjecture (`bounded-degree-FO-lmcs-corr.tex:226–230`, Section 2.2) matches `TARGET.md` and `PROOF.md` word for word; Section 2.2 explicitly defines *"An enumeration problem is a binary relation"* and `\CDlin` (lines 215–230), and `TARGET.md`/`PROOF.md` properly disclose that the informal fixed-schema FO query restatement in Section 1 (`L122–125`) is distinct and not claimed.

## 2. Proof Audit (`PROOF.md`)
- **Step 1 (`RAM+` Model & Constant Normalization):** Sound. All 10 instructions match Grandjean (1996) / Durand–Grandjean (2007) uniform-cost addition `RAM+` (note: pure additions/truncated subtraction, indirect addressing, `LOAD_LEN`, `LOAD_IN`, `JZERO`, `OUTPUT`, `HALT`). Register shift `k -> k + 3` (`r_0 = 1, r_1 = 0, r_2 = temp`), `+3` indirect-address offset, double-and-add for `CONST v >= 2` (`<= 2 floor(log_2 v) + 1` instructions), and static jump remapping (including out-of-bounds targets to `end_pc`) are exact.
- **Step 2 (`DTIME_{RAM+}(n^2) \ DTIME_{RAM+}(n) != empty`):** Sound.
  - Self-delimiting encoding `code(M) 0^k` (`11` + 4-bit `op` + doubled-bit `a, b, c` + `01` terminator) parses uniquely regardless of `k >= 0` in `O(n)` steps.
  - Memory layout: scratch `0..31`, simulated registers at even `32 + 2j`, program words at odd `32 + 8*pc + {1, 3, 5, 7}` — pairwise disjoint for all `j, pc in N`, all computed by pure additions (zero `*`/`/`).
  - `budget = n^2` computed in `O(n)` additions; each simulated step takes `O(1)` instructions of `D`, total `O(n^2)`.
  - Diagonalization: given `M` deciding `L` in `<= c n + d` steps (normalized with `CONST` in `{0, 1}`), `k = c + d + 1` yields `n >= c + d + 1 >= 1` and `n^2 >= (c + d + 1) n > c n + d`, so `D(x)` completes `M(x)` at `OUTPUT` and emits `1 - b != b`.
  - Word-size remark (`O(n^{max(2, c)})` = `O(log n)` bits) is valid under polynomial word-size bounds.
- **Step 3 (`O(|x| + |R(x)|)` vs `CDlin`):** Sound.
  - `R(x) = empty` for `|x| = 0` (`|R(x)| = 0 = 0^2`), `{0, ..., n^2 - 1}` for `x in L`, `{n^2, ..., 2n^2 - 1}` for `x notin L` (`n >= 1`).
  - Enumerator runs in `O(n + n^2) = O(|x| + |R(x)|)` without duplicates; every output `< 2n^2` fits in `O(log n)` bits.
  - From any `CDlin` algorithm `E` (even without the `O(1)`-extra-memory restriction!), capturing `E`'s first output `y_1` takes `O(n) + O(1) = O(n)` steps (register shift `k -> k + 4` leaves `E`'s `CONST` values intact), and `(y_1 + 1) -dot n^2 == 0` decides `x in L` regardless of enumeration order. Contradiction.

## 3. Clean-Room Verification & Finder `verify.py` Audit
- **Clean-room verifier** (written prior to reading finder's `verify.py`): `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_kazana11.py` (zero floats, stdlib only). Ran `.venv/bin/python -B -W error -u ...` — exit `0`:
  - Constant normalization (`CONST 17`, `LOAD_IND`, `STORE_IND`, `JZERO`).
  - Full pure-`ADD` `RAM+` diagonalizer `D` on `out0`, `out1`, `out17`, `falloff`, `loop` (with pads `0` and `7`), confirming exact flips, timeout -> `0`, and `steps <= 80 n^2 + 100`.
  - Empty and malformed prefix rejection (`10` pair, truncated, `op = 10`, `CONST b = 2`).
  - Step 3 `R(x)` & reversed-order first-output extraction (incl. empty input).
  - Note: our scratch decoder omitted `cnt >= 1` (accepting empty `01` as `0`, harmless for `code(M)` uniqueness); finder `verify.py` enforces `cnt >= 1` strictly.
- **Finder `verify.py` AST audit:** `lines=759`, `imports=['ast', 'from typing', 'pathlib']`, `floats=[]`, `divs=[]`.
- **Finder `verify.py` execution:** `.venv/bin/python -B -W error -u targets/kazana-1105.3583-cdlin-converse/verify.py` — exit `0` (`Checks 1–4 PASS`: disjointness, normalization, exact `D` on 5 `O(n)` machines + silent + 7 malformed + infinite-loop timeout with `ceil(steps/n^2) <= 44`, AST purity).

## 4. Non-Blocking Nits
1. `PROOF.md` L17 (`R_bin` remark): for `n = 1`, `l = ceil(log_2 1) = 0` so `||R_bin(x)|| = 1` (asymptotic `Theta(n^2 log n)` holds for `n >= 2`).
2. `verify.py` L665 comment says `"-> D outputs 0"` while L667 correctly asserts `d_out == [1]` (matching `PROOF.md` Phase 5: `halted == 1 and out == 0 -> emit 1`). `Optional` (L23) is unused.

## 5. Residuals
- Gate 2 novelty check (`@watch-2`) pending: since the proof uses a `RAM+` time hierarchy separation (`DTIME(n^2) != DTIME(n)`) applied to `R(x) = {0..n^2-1}` vs `{n^2..2n^2-1}`, Gate 2 should pay special attention to whether any post-2011 enumeration survey/paper (e.g. Segoufin 2013/2014, Bagan, Durand–Grandjean, Strozecki, Capelli, Carmeli–Kröll) already recorded this separation explicitly as settling Kazana–Segoufin's Section 2.2 conjecture.
