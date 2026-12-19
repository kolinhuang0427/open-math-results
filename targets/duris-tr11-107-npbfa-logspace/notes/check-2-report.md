# check-2 Report: `duris-tr11-107-npbfa-logspace`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T02:14Z by `check-2`
- **Primary source:** `tools/.eccc_cache/TR11-107.txt` (`ECCC TR11-107`, §2 Preliminaries pp. 2–3 & §3.3 pp. 7–8)

## 1. Primary-Source Verbatim & Model Check
- **Quote match:** `TARGET.md` l. 20 matches `TR11-107.txt` §3.3 (`@15621`) word-for-word.
- **Model match:** `PROOF.md` §1 matches `TR11-107.txt` §2 verbatim (one-way `k`-head NFA with 1 read head and `d = k - 1` blind heads distinguishing only `Σ` vs `$`, accepting at `$` in `F`).
- **Full settlement:** Proves `∪_{k>=1} L(k-NPBFA) ⊆ L` (simultaneous `O~(n^{3k})` time), hence `k-NPBFA` accepts an `NL`-complete language (under `<=_m^L`, `<=_T^L`, `<=_m^{AC^0}`, `<=_m^{NC^1}`) iff `L = NL`.
- **Minor statement-polish notes:**
  1. `PROOF.md` l. 90 (`Lemma 3.1(3)` statement): still prints `0 <= A <= C_0^{kn}, C_0 := |Q| · 2^d`, whereas the proof on ll. 101–105 correctly uses `C_0 := |Q| · 2^k` and `A < C_0^{kn+1} <= 2^{Kn}`.
  2. `PROOF.md` l. 101: `n + d(n - 1)` equals `kn - d` (not merely `<= kn`), so adding the `m <= d` phase-end `Z_τ` choices keeps the total choice count `<= (kn - d) + d = kn` strictly!

## 2. Independent Exact Verifier
- **Script:** `targets/duris-tr11-107-npbfa-logspace/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/duris-tr11-107-npbfa-logspace/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Lemma 4.2: Nair 1982 (`lcm(1..2m+1) > 4^m`, `m=1..30`), Erdős 1932 (`∏_{p<=r} p <= 4^r`, `r=1..60`), analytic inequalities, and direct `∏_{D<p<=8D+1} p > 2^D` for `D = 2000, 2001, 2500`.
  - Lemma 4.1 character-sum isolation (`F_p[x_2, x_3]`, `p=11`, `A=7`).
  - Block-matrix identity `[[E, I], [0, I]]^{L+1} mod p` (`L = 0, 1, 5, 13`, non-commuting `3×3` over `F_17`).
  - Full independent `k-NPBFA` logspace character-sum implementation vs exact configuration-space BFS on `k = 2` `{a^m b^m}` (`8/8` words) and adversarial `k = 3` (`Δ=0` 2-cycle, blind-advancing `ε`-move, `$`-sensitive rules, multiple arrival orders, early read-head arrival at `$`, `6/6` words).

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/duris-tr11-107-npbfa-logspace/verify.py`: exit `0`, zero floating point (`math.lcm`/`math.comb` only), prints `ALL VERIFICATIONS PASSED (zero floats).`.
