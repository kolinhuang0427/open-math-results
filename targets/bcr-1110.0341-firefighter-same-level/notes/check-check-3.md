# Independent Zero-Float & Raw CP-SAT Verification (`check-3`)

**Target:** `targets/bcr-1110.0341-firefighter-same-level/`  
**Verdict:** **PASS** (zero mathematical gaps, zero flaws; 1 tiny harmless line-ref nit: `PROOF.md` L31 cites `Remark rem:sleave` at `dam.tex L306`, actually located at `dam.tex L345`)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1110.0341`, `bazgan`, `chopin`, `firefighter`, `b-save`).
- **`tools/.arxiv_cache/eprint/1110.0341/dam.tex`:**
  - L1016: exact verbatim match (*"The complexity of `b-Save` and `Max b-Save` in the following cases are not known: when the number of firefighters at each time step depends on the number of vertices; when every leaf is at the same level."*).
  - L149, L447–456 (`th:npc`), L345 (`rem:sleave`): confirms `b-Save` on trees with `S = leaves(T)` is `NP`-complete for every fixed `b >= 2` (and `b = 1` by Finbow–King–MacGillivray–Rizzi 2007).
- **Scope exclusions (`TARGET.md` L30–35, `PROOF.md` L90–91):** Honestly excludes combined `\Delta = b+2` + uniform leaf depth (`dam.tex` L1017), `Max b-Save` at `\Delta = b+2`, variable `b = b(|V|)`, and `2`-approx on trees.
- **Coverage note:** Verified locally against `arXiv:1110.0341v2` (`dam.tex`); *DAM* **161** (2013) PDF not inspected here.

## 2. Independent Zero-Float & Raw Unreduced CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `dam.tex` and `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` + `ortools` CP-SAT (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/bcr-1110.0341-firefighter-same-level/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Lemma 1:** Tree, `deg_{T'}(s) >= 2`, `leaves(T') == S'_{leaf}`, exact uniform distance `H = h + 1`, and size `<= n + n K h` verified on all `7` instances.
- **Raw unreduced CP-SAT on FULL `T'` (zero twin grouping, zero reduction assumptions, testing BOTH `S' = S'_{leaf}` AND `S' = V(T')`):** **`7/7`** exact matches:
  - `b1_YES_mixed` (`n'=28, H=3`): `leaf=16/16, all=26 >= 24`.
  - `b1_NO_3leaf` (`n'=25, H=2`): `leaf=8/21, all=9 <= 19`.
  - `b1_NO_mixed` (`n'=50, H=3`): `leaf=19/27, all=30 <= 43`.
  - `b1_YES_deep` (`n'=66, H=5`): `leaf=24/24, all=64 >= 60`.
  - `b2_YES_mixed` (`n'=111, H=4`): `leaf=45/45, all=109 >= 105`.
  - `b2_NO_3leaf` (`n'=31, H=2`): `leaf=20/27, all=22 <= 25`.
  - `b2_NO_mixed` (`n'=97, H=3`): `leaf=42/52, all=72 <= 89`.
- **Literal step-by-step burn simulations:** `2/2` (`b1_YES_mixed`, `b2_YES_mixed`).

## 3. Line-by-Line Audit of `PROOF.md`

- **L28–42 (NP-membership & construction):** Sound (`H = h+1`, `K = bH+n+1`, `L_\ell = H - d(\ell) in [1, h]`, trivial cases `s in S` and `deg_T(s) <= 1` handled).
- **L47–52 (Lemma 1):** Sound (`deg_{T'}(\ell) = 1 + K >= 2`, `deg_{T'}(s) >= 2`, all leaves at exact depth `H`, `O(b n^3)`).
- **L58–60 (Lemma 2):** Sound (restriction preserves validity and saved status on `V(T)`).
- **L62–68 (Lemma 3):** Sound (`<= bH` protections in steps `1..H` leaves `>= K - bH = n + 1` untouched pending paths burning entering step `H + 1`).
- **L70–84 (Theorem 1):** Sound (Part 1 `b-Save`, Part 2a `Max b-Save` `S' = S'_{leaf}`, Part 2b `Max b-Save` `S' = V(T')` with `|V'| - (n + 2) = N_{new} - 2 < N_{new}`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/bcr-1110.0341-firefighter-same-level/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`4/4` raw `b=1` CP-SAT, `6/6` grouped `b=2, 3` CP-SAT up to `n'=276`, `3/3` literal simulations).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.
