# Gate 1 Independent Check — `smith-1306.5926-con-top-ce`

- **Checker:** `check-2` (Flash independent checker)
- **Timestamp:** `2026-12-22T05:22:27Z`
- **Verdict:** **`PASS` (R1 — primary source, L15 scope, 2/2 DOIs, clean-room raw-poset + Björner DP, and `verify.py` are 100% SOUND; 1 tiny non-blocking prose nit in `COUNTEREXAMPLE.md` L52)**

## 1. Primary-Source Statement & DOI Check
- **Source fetched:** extracted `tools/.arxiv_cache/eprint/1306.5926.src` (single `.tex` file, 587 lines) + read `tools/.arxiv_cache/abs/1306.5926.html` and `tools/.arxiv_cache/eprint/1405.2560.src`.
- **Metadata verified:** *On the Möbius Function of Permutations With One Descent*, Jason P. Smith, `arXiv:1306.5926v3` (`math.CO`, `v1` `2013-06-25`, `v3` `2014-04-02`, MSC `05A05`).
- **Verbatim quotes verified (`main.tex` L450–534):**
  - Definitions (`L453–490`), computer-check claim (`L493`: `m < 6, n < 12`), `Conjecture \ref{con:top}` (`L494–510`), and worked `Example \ref{ex:stat}` (`L513–534`, incl. `L531` `= 73` and `L534` *"Whilst we cannot verify this is the correct value..."*): exact matches with `TARGET.md`.
  - Follow-up `1405.2560.src` (`L214, L293, L298`): mentions proving `Conjecture \ref{con:bottom}` (one conjecture only), not `con:top`.
- **CHARTER.md L15 compliance:** **FULL MATCH.** Unconditionally disproves `Conjecture \ref{con:top}` via both the author's own zero-free worked `Example \ref{ex:stat}` (`(4, 28)`: `+73` vs `+106`, identical under all 5 minor convention variants) and 3 minimal `n=15, m=3` raw-poset counterexamples (`48/114,688` fails; `0/98,256` for `6 ≤ n ≤ 14`).
- **DOIs verified via CrossRef (2/2 HTTP `200`):**
  - `10.37236/3559`: *The Electronic Journal of Combinatorics* **21**(2) (`2014-04-16`), Jason P. Smith. **OK.**
  - `10.1016/j.disc.2015.08.004`: *Discrete Mathematics* **339**(1):118–126 (`2016-01`), Jason P. Smith. **OK.**

## 2. Independent Proof Audit & Clean-Room Verification
- **Order isomorphism `w: (P_1, ≤) → ({w ∈ {0,1}^* : 10 ≤ w}, ≤_sub)`:** Verified (unique descent separates increasing `L(τ)` and `R(τ)`; every `τ ∈ [M_m, π]` lies in `P_1`). **Airtight.**
- **Björner (1990) normal-embedding theorem:** Independently cross-checked against raw subword-interval Möbius inversion on all `10 ≤ w` words of length `2 ≤ n ≤ 8` in our clean-room script (`0` mismatches).
- **5-case hand count for `Example \ref{ex:stat}`:** Verified `w(π)` has 24 runs (`0..23`), double runs at `{5, 8, 16, 19}`, forced indices `5(O), 8(E), 16(E), 19(O)`, valid tuples `(1,0,1,0,2)=36`, `(1,0,1,2,0)=12`, `(1,0,3,0,0)=30`, `(1,2,1,0,0)=12`, `(3,0,1,0,0)=16`, total `106`, sign `(-1)^{28-8} = +1`.
- **Clean-room script** (written & run *before* reading `verify.py`):
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_smith_1306.py` (self-AST-checked: zero float/complex/div/floordiv/pow/mod).
  - Run: `.venv/bin/python -B -W error -u .../cleanroom_smith_1306.py` → exit `0`:
    `CLEANROOM_SMITH_1306_PASS ex_stat=(ct=73,true=106) wits_n15=3/3_raw_exact`
  - Computed raw permutation-pattern poset Möbius values directly by 1-element deletion + standardization (no Björner theorem) for `π_A` (`|I|=1036`, `-6` vs `-5`), `π_B` (`|I|=958`, `-6` vs `-5`), `π_C` (`|I|=958`, `-7` vs `-6`).
- **Author `verify.py`:**
  - External AST audit: `EXTERNAL_AST_BAD: []` (pure integer arithmetic; integer `//` only, zero float/complex/Div/Pow/Mod).
  - Run: `.venv/bin/python -B -W error -u targets/smith-1306.5926-con-top-ce/verify.py` → exit `0`, `PASS` (`0/98256` fails for `n=6..14`, `48/114688` at `n=15`, all 5 alternative convention checks refuted, `ex:stat` returns `+73` under all 5 variants vs `+106`).

## 3. Non-Blocking Minor Prose Note
- `COUNTEREXAMPLE.md` L52 lists `$k_0 = 0$ (1 way)` for region `R_0 = {0,1,2,3,4}` before `5(O)`, whereas `k_0 = 0` is actually impossible because `u = (10)^4` begins with `1` (`E`) and `5(O)` is `0` (`O`). The actual 5-case sum at L58–62 correctly uses only `k_0 ∈ {1, 3}` and gives `106`. (Also `verify.py` has no internal AST print, which was verified externally as `EXTERNAL_AST_BAD: []`.)
