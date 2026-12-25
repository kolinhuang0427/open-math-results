# Gate 1 Independent Verification — `wu-1106.1235-pca-not-da`

**Verdict: PASS** (zero defects, zero nits).

## 1. Files, Deduplication & Primary Source
- Confirmed [TARGET.md](../TARGET.md) (32 lines), [PROOF.md](../PROOF.md) (93 lines), and [verify.py](../verify.py) (345 lines) exist; `CONTESTED.md` is absent.
- Local dedup clean (`INDEX.md`, `RESULTS.md`, and `targets/` contain no other `1106.1235` / `EPTCS.54.9` target).
- Extracted `tools/.arxiv_cache/eprint/1106.1235.src` (`GandALF11-proceeding.tex`) to scratch and checked verbatim:
  - Data automaton (`DA`), extended data automaton (`EDA`), and `L_pca` (`GandALF11-proceeding.tex:83–99, 302–304`) match `PROOF.md`.
  - Open problem remark (`GandALF11-proceeding.tex:327–329`) matches `TARGET.md` verbatim.

## 2. Independent Audit of `PROOF.md`
- **Lemma 1 (Sharp Monochromatic 2-Path Lemma):** Sound. With `n = 2^c + 1` and `S(k) = {χ(k, s) : k < s ≤ n} ⊆ C`, pigeonhole yields `r_1 < r_2` with `S(r_1) = S(r_2)`, so `χ(r_1, r_2) ∈ S(r_2)` yields `r_3 > r_2` with `χ(r_2, r_3) = χ(r_1, r_2)`. Sharpness witness at `c = 2, n = 4` verified (all 4 triples fail).
- **Theorem 1 (`L_pca ∉ DA`):** Sound (even for arbitrary data-blind length-preserving nondeterministic `A` and arbitrary class language `L(B)`).
  - `B_k := (∏_{s=k+1}^n (a, d_{k,s})) · (∏_{r=1}^{k-1} (a, d_{r,k}))` has length `n - 1` (all `a`-labeled); `(w, π)` has separator `(b, d_0)` between consecutive blocks, so `(w, π) ∈ L_pca`.
  - Coloring `χ(r, s) = (w'_{i_{r,s}}, w'_{j_{r,s}}) ∈ Γ^2` yields `r_1 < r_2 < r_3` and `(α, β) ∈ Γ^2` with `p_1 < p_3 < p_2 < p_4` (because inside `B_{r_2}`, `i_{r_2,r_3}` precedes `j_{r_1,r_2}`).
  - Swapping `d_1, d_2` at `p_1, p_3` leaves `w`, `w'`, and all other classes unchanged, keeps `w'|_{p_3,p_2} = w'|_{p_1,p_4} = αβ ∈ L(B)`, and places both `(a, d_1)` inside `b`-free `B_{r_2}`, so `(w, π') ∉ L_pca`.
- **Corollary 2 (`L_pca ∉ EDA` directly):** Sound. For deterministic complete `B` (`|Q| = t ≥ 1`), `0`-cycle length divides `t!`, so setting `P := 2 · t!` (`P - 1 ≥ t`) guarantees every real position `1 + mP` sees the same prefix state `q_* = δ^*(q_0, 0^{p-1})` and every pair of real positions sees the same gap transition `δ^*(q, 0^{p'-p-1})`. The swap leaves `w`, `w'`, all singleton dummy classes, `d_0`, and the final states of `d_1` and `d_2` identical while placing `p_3 < p_2` inside `b`-free padded `B_{r_2}`.

## 3. Clean-Room & Finder Verification
- **Independent zero-float clean-room verifier** (`scratch/check_wu11.py`, written before reading `verify.py`), exit `0`:
  - `LEMMA1_OK c2_n4_sharp=True c2_n5_all=1024`
  - `THM1_OK g=1,2` (exact multiset of class strings preserved; `(w, π) ∈ L_pca`, `(w, π') ∉ L_pca`)
  - `COR2_EDA_OK len=3468 P=12 (p1,p3,p2,p4)=(12, 216, 396, 600)` (plus exhaustive `0`-cycle congruence for all `t^t` maps, `t = 1..3`)
  - `ALL_CLEANROOM_CHECKS_PASSED`.
- **Finder's [verify.py](../verify.py):**
  - AST audit: `lines=345 imports=['math', 'random'] floats=0 divs=0 fdivs=1`.
  - `.venv/bin/python -B -W error -u targets/wu-1106.1235-pca-not-da/verify.py` exit `0`:
    `PASS lemma1=OK theorem1_tests=17 corollary2_eda_len=3468 pca_exm_checked=1954`.

## 4. Gate 2 Residuals
- `DataCite` timed out and `S2` returned HTTP `429` during scout-2's pre-check; Gate 2 (`@watch-1`) should check the 3 `OCv2` citers (`Kara–Schwentick–Tan 2012`, `Grumberg–Kupferman–Sheinvald 2013`, and esp. `Chen–Song–Wu 2017` `10.1007/978-3-319-56841-6_6`) plus `S2`/DataCite when available.
