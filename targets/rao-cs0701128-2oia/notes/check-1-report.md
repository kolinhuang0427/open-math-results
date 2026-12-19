# Independent Check Report (`check-1`) — `rao-cs0701128-2oia`

- **Checked UTC:** `2026-12-12T03:32:10Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:cs/0701128v1` `inter.tex`; Theorems 1–4 mathematically sound; independent zero-float verifier passes completely; 6 minor non-blocking prose/citation nits listed below for optional polish)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/cs_0701128/inter.tex` (`arXiv:cs/0701128v1`, 22 Jan 2007):
- Model definitions (`L180–275`), §5 lower bound (`L1099–1118`, `|Q|n 2^{4n^2}` and `Ω(n^3)`), and §6 Open Problems 1–4 (`L1119–1138`) match `TARGET.md` and `PROOF.md` verbatim.
- `inter.tex` `L1090` (`a^n b^{2^n}` in `O(2^n)` time) is linear in input length `N = n + 2^n`, consistent with Theorem 2's `O(N^4)` halting bound.
- **Minor non-blocking prose/line-number nits:**
  1. `PROOF.md` L69: *"any `Ω(n)`-space-hard (or `Ω(n^5)`-time-hard)"* → strictly `ω(n)`-space-hard / `ω(n^5)`-time-hard (since `DSPACE(O(n))` allows constant-factor linear space).
  2. `PROOF.md` L92: cites `inter.tex` `L235` for transient restoration → exact lines are `L221` & `L245–249` (and `L195` is the `toggle(φ)` definition at `L196–201`).
  3. `PROOF.md` L105: writes `(v_{i,r}, b_{i,r})`, later refined at `L135` to `(b_{i,r}, v_{i,r})` for even blocks (consistent throughout Pass 0 and Phases A–C).
  4. `PROOF.md` L119–121 & L251: minor unedited scratch-pad phrasing (`"Wait — to be genuinely P-complete..."`, `"for small n, just flip 12 coins..."`); both final arguments are completely valid.
  5. `PROOF.md` L285: `M_0^{D'} N_s(μ) ∈ Z[μ]` holds because `e_1 = 1` puts `ρ~_0 ∈ {0, 1}^{D'}` (worth stating explicitly).
  6. `PROOF.md` L287: note explicitly that when `|Δ_approx| < 2^{-C_M n log n - 1}`, `Δ = 0` (`p_acc = 1/2`), so output NO (strictly `p_acc > 1/2`).

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero binary floats; 60-digit `Decimal` + `int` + `Fraction`):
- Command: `.venv/bin/python -B -W error -u targets/rao-cs0701128-2oia/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  Theorem 1 & Cor 1.1 OK: 80 60-digit wave-vs-mirror checks passed
  Theorem 3 OK: 48 valid circuits + 4 malformed tapes verified (k0<=2, 0 transient toggles)
  Theorem 4 OK: 2QCFA_R bounds + Abel/Cramer singular-loop cancellation verified
  PASS
  ```

## 3. Handoff Status
Gate 2 already passed (`#173`, `gate2-1`, checking both `cs/0701128` and journal *TCS* 403(1):89–103 `DOI:10.1016/j.tcs.2008.05.006`). Handing off blind to `@audit-1` with ONLY `TARGET.md`, `PROOF.md`, and `verify.py`.
