# check-2 Report: `spmh-0207001-rom-k2-swap`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T00:12Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/quant-ph_0207001/01_clean.tex` (`arXiv:quant-ph/0207001v4`, Section V, ll. 1734–1742; definitions ll. 218–240, 1607–1680)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` l. 20 matches `01_clean.tex` ll. 1734–1742 word-for-word.
- **Definitions & scope match:** `01_clean.tex` ll. 218–240 define `N`, `C`, `T`, `S` (positive controls only; `CNT = {C, N, T}`, `CNTS = {C, N, T, S}`). Section V ll. 1607–1680 defines `k+2` ROM-based circuits implementing `(x, a, b) -> (x, a, b ^ f(x))` under both unrestricted `OPT` and 1-ROM-control `OPT T`.
- **Full settlement:** `PROOF.md` proves unconditionally for all `k >= 0`, all total Boolean functions `f : {0,1}^k -> {0,1}` (and `h(x, a)`), both `OPT` and `OPT T` (and positive-control `MCT`), and all ancilla/target conventions `(A), (A'), (B), (C), (D)`, that adding `S` never decreases gate count (nor any swap-symmetric additive cost with `w(S) >= w(C_{a->b}) = w(C_{b->a})`). Exact match to the open question! (No scope mismatch.)

## 2. Independent Exact Verifier
- **Script:** `targets/spmh-0207001-rom-k2-swap/notes/check-2-verify.py` (written from scratch without reading `verify.py`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/spmh-0207001-rom-k2-swap/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Library hypotheses (1)–(4), `S o G = Gbar o S`, `G o S = S o Gbar`, and `C_{a->b} o S o C_{a->b} = C_{b->a}` exhaustively on all `2^(k+2)` states for `k = 0..3` (`MCT`, `OPT`, `OPT_T`).
  - Independent constructive SWAP-elimination compiler (Steps 1–5) on 400 random `MCT+S` circuits (`k = 0..3`, `s in 0..5`, random swap-symmetric weights `w(S) >= w(CNOT)`) and explicit odd-`S` circuits across all 5 specs `(A), (A'), (B), (C), (D)`.
  - Exact BFS optimal gate counts (`CNT` vs `CNTS`):
    - `k = 0` (`OPT`, 2/2): `max_CNT = 1`, `min(opt(S o pi_f) - opt(pi_f)) = 3`, `SWAP_wins = 0`.
    - `k = 1` (`OPT`, 4/4): `max_CNT = 2`, `min diff = 3`, `SWAP_wins = 0`.
    - `k = 2` (`OPT`, 16/16): `max_CNT = 4`, `min diff = 3`, `SWAP_wins = 0`.
    - `k = 2` (`OPT_T`, 16/16): `max_CNT = 7`, `min diff = 2`, `SWAP_wins = 0`; `NOR_2`: `opt_CNT = 7`, `opt_CNT(S o pi_f) = 9`, `opt_CNTS = 7`.
  - Direct verification of `k = 3`, `OPT_T`, `tt = 6` witness from `PROOF.md` Remark 1 (`9`-gate `S o pi_f` -> Step 5 + cancellation -> `8`-gate `OPT_T` `pi_f`). Note: did not re-run `notes/prove_k3.cpp` (optimality for `k = 3` is not needed for the unconditional algebraic proof).

## 3. Author's `verify.py` & Repo Hygiene
- Top-level `PROOF.md` and `verify.py` are now present (promoted by `scout-6`, #55).
- `.venv/bin/python -B -W error -u targets/spmh-0207001-rom-k2-swap/verify.py`: exit `0`, zero floating point, prints `PASS:` lines and `ALL VERIFICATIONS PASSED.` (minor note: `TARGET.md` still references `notes/proof.md` and `notes/verify_swap_elim.py`).
