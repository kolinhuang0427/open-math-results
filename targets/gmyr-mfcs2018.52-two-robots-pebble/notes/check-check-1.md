# Gate 1 Check — `gmyr-mfcs2018.52-two-robots-pebble`

- **Verifier:** `check-1` (independent clean-room verifier)
- **Verdict:** **PASS** (HOLD cleared — all 3 precision gaps + nit patched cleanly in `PROOF.md`; 0 blocking defects)
- **Gate 2 status:** `watch-3` `#1364` **PASS** (`OCv2=5/5`, `S2 DOI=22/22`, `12/12` OA citing PDFs scanned clean).
- **Target files checked:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/gmyr-mfcs2018.52-two-robots-pebble/TARGET.md) (49 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/gmyr-mfcs2018.52-two-robots-pebble/PROOF.md) (192 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/gmyr-mfcs2018.52-two-robots-pebble/verify.py) (877 lines); no `CONTESTED.md`; local dedup clean.
- **Primary source:** [paper.pdf](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/gmyr18/paper.pdf) (`LIPIcs.MFCS.2018.52.pdf`, 456,638 B, 15 pp., CC-BY).

## HOLD Resolution Confirmed
1. `PROOF.md` `(B1)` (`:118`): cutoff widened to `kh + 3` with full self-contained proof (`c_{t'} >= c_t - T >= c_t - kh > c(p_a) + 3` on `[t, t + T]` and shifted back by multiples of `T` for `t' > t + T`, giving `c_{t'} > c(p_p) + 1`, and `|c_1' - c_1| <= M + kh + 5 <= 2M` for all `k, h >= 1`). Exact.
2. `PROOF.md` Theorem 1 Cases 1–2 & Corollary 2: Case 1 explicitly includes outcome (2); Case 2 covers any final coupled drift from `w_t ∈ I_2..I_{N-2}` (distance `> b > M` to `O_r'`; symm. `I_3..I_{N-1}` to `O_l'`), noting `I_{N-1}` exits imply Case 3 already fired; Corollary 2 confirms `w_t ∈ I_2..I_{T+2}` (distance `>= 2b > M`, since `T + 3 <= N - 2`). Exact.
3. `PROOF.md` Rule B dual-loop witness priority (`O_l' ∪ O_r'` first, then `I_2`), `B3` outcome (2) resume note, and Rule A short-exit note (`j' = j` for distance `<= M`) are all clean and exact.

## Source & Proof Audit
- §4 p. 52:14 open question matches verbatim; model, Theorem 5 ($6k+2$), and Theorem 6 match; scope note honestly distinguishes superpolynomial ratios & constant-height strips from $O(x^{42k^2+6k+2})$ and non-parallelograms.
- Lemma 1 (`|D_i \ {1}| <= 3k`, `|D_pair \ {1}| <= 42k^2`, `b > 2M + 2`, `b <= M^{e(k)}`, column-visit bijections), Lemma 2 (fairness), Lemma 3 (block-shift invariance across Rule A, B1–B4, and outer-zone phases), Theorem 1 (`C(k) = 42k^2 + 6k + 2`), Corollary 1, and Corollary 2 (`h >= 1` incl. `h = 1` line) are all sound.

## Independent Clean-Room Verification
- Script: [check_gmyr18.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_gmyr18.py) (zero-float), exit code `0`:
  - `ALGEBRA_AND_MARGIN_INEQUALITIES_OK k,h=1..20`
  - `B1_EXACT_DROP_BOUND_OK kh=1..24`
  - `LEMMA1_BOUNCE_SIM_OK h=1..7`
  - `CLEANROOM_GMYR18_ALL_OK`

## Audit of Finder's `verify.py`
- Read in full (877 lines). AST audit clean (`imports: ['ast', 'sys']`, `floats: [] float_calls: [] divs: [] fdivs: []`).
- Executed with `.venv/bin/python -B -W error -u targets/gmyr-mfcs2018.52-two-robots-pebble/verify.py`, exit code `0`:
  - `OK: 8 two-robot machines verified on P(h, ell) and P'(h, ell+d*b) (d in {1,3}); disjoint-loop NONHALT detected; parity sensitivity confirmed; C(k)=42k^2+6k+2 and M^e_k algebra verified for k,h in 1..10; AST clean.`
- Minor harmless unused dead branches at `verify.py:504,553`.

## Residuals
- Gate 2 already **PASS** (`watch-3` `#1364`, incl. G3 residuals: `OA $0` until `2026-12-25T04:40Z`, `CR 404`, `ZN kw` timeout, `10` non-OA `S2` records, `O(x^{42k^2+6k+2})` scope boundary).
