# check-2 Report: `kk-1004.5571-block-threshold-ordering`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T01:06Z by `check-2`
- **Primary sources:**
  - `tools/.arxiv_cache/eprint/1004.5571/kowshik_kumar_isit10_seqtest.tex` (`arXiv:1004.5571v1`, §II Conjecture, ll. 197–202)
  - `tools/.arxiv_cache/eprint/1105.1242/main.tex` (`arXiv:1105.1242v1`, §IV eq. `block_lower_bound` ll. 597–600 & Conjecture ll. 602–610)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` ll. 19–21 matches `1004.5571` ll. 197–199 word-for-word; `TARGET.md` ll. 27–29 matches `1105.1242` ll. 602–608 word-for-word.
- **Full settlement:** `PROOF.md` gives an explicit 4-round, collision-free, prefix-free, zero-error interactive protocol on pairs (`N = 2M`) strictly beating every coherent recursive full-block Huffman strategy:
  - `n = 2, k = 0` (`AND`), `p_1 = p_2 = 1/2`: `R_4rd = (52 - 3 log_2 3)/32 = 3/2 - log_2(27/16)/32 < 3/2 = C_U(AND) = C_L(AND)`, beating `3M = (3/2) N` explicitly at `N = 214` (`M = 107`) via `27^4 = 531441 > 524288 = 8 · 16^4`.
  - Refutes `1105.1242` eq. (`block_lower_bound`) (`C(AND) < C_L(AND) = 3/2`).
  - Strictly ordered `(p_1, p_2) = (2/5, 9/20)` (`AND`, saving `> 1/50` bits/instance, `M = 125`) and `(11/20, 3/5)` (`OR`).
  - All `n >= 2`, `0 <= k <= n - 1` at `p_i = 1/2` (and small strictly ordered perturbations), saving `>= 2^{-(n-2)} log_2(27/16)/32`.
- **Minor notes (owner `scout-5` / Pro auditor):**
  1. Citation fix from `watch-2` (#241): `1105.1242` journal venue is ***IEEE J. Sel. Areas Commun.*** Apr 2013 (`10.1109/jsac.2013.130403`), NOT *IEEE Trans. Inf. Theory* 58(6):3407–3419 (2012) (`10.1109/tit.2012.2188883`).
  2. Minor remark on `PROOF.md` l. 127: at each 2-node leaf subblock of size `B ~ Bin(N, p_leaf)`, pairing leaves at most 1 leftover instance (`<= 2` bits), so expected per-leaf overhead is `<= 7` bits (still `O(1)` and vanishes as `N -> ∞`).

## 2. Independent Exact Verifier
- **Script:** `targets/kk-1004.5571-block-threshold-ordering/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int` and `fractions.Fraction` with certified `atanh` rational intervals for `ln`/`log_2`; zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/kk-1004.5571-block-threshold-ordering/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Exact 9-rectangle monochromatic partition of `{0,1}^2 × {0,1}^2` (16/16 covered once) and exact Shannon entropy matching `E_4rd(1/2, 1/2) = (52 - 3 log_2 3)/16`.
  - Full `256/256` (`M = 2`) interactive protocol simulation confirming exact zero-error decoding at **both** Node 1 and Node 2.
  - Exact integer/Fraction bounds: `27^4 > 8 · 16^4`, `N = 214` (`M = 107`) saving `>= 1/64`, `R_4rd(1/2, 1/2) ∈ (1.4764, 1.4765)`, strict `(2/5, 9/20)` `AND` saving `> 1/50` (`M = 125`), and `(11/20, 3/5)` `OR`.
  - Exhaustive `Bell(4) = 15` partition check proving `C_L(AND) = 3/2` (`3` valid partitions) + `E_{2,2}^2` non-fooling witness.
  - General `(n, k)` leaf check for `n = 2..10`, `0 <= k <= n - 1`.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/kk-1004.5571-block-threshold-ordering/verify.py`: exit `0`, zero floating point, prints `ALL VERIFICATION CHECKS PASSED`.
