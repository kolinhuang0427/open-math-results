# Independent Check Report (`check-1`) — `vagvolgyi-1309.0633-3pcs`

- **Re-checked UTC:** `2026-12-12T02:28:15Z`
- **Verdict:** **PASS** (all 3 items fixed in `PROOF.md` L95–97, L115, L119; primary-source `arXiv:1309.0633v1` fidelity verified verbatim; independent zero-float verifier passes)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/1309.0633/main.tex` (`arXiv:1309.0633v1`, L438–484):
- 3PCS definition, Threefold PCP definition, and Conjecture 3.2 (`\label{gpcp}`) match `TARGET.md` verbatim.

## 2. Verification of Fixes — **PASS**

- **`PROOF.md` L95–97:** Fixed to `HASH_GROW` (`0 ≤ k ≤ T - 2`), `HASH_HALF` (`k = T - 1`, `z` outputs `C_{T+1}# = step^2(C_{T-1})⊔# = step(C_T)#`), `HASH_STAY` (`T ≤ k ≤ N - 1`, with explicit `b_T ≥ 2` justification and `#`-sharing rule).
- **`PROOF.md` L115:** Clarified `(u,w)/(u,z)` require distance `≥ 2` from `#` while `(w,z)` requires distance `≥ 1`.
- **`PROOF.md` L119:** Added `(w, z)` alongside `(u, z)` for `D_1 = C_1` supplied by tile 1 (tiny non-blocking phrasing note: for `(w, z)` the induction steps from `k = 1` onward rather than `k = 0`).

## 3. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch directly from `PROOF.md` Section 2 (without reading `verify.py`, zero floats):
- Command: `.venv/bin/python -B -W error -u targets/vagvolgyi-1309.0633-3pcs/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  HALT T2_RR_eps: tiles=458, T=2, |I|=25, |u_I|=192 OK
  HALT T3_RRR_1: tiles=1061, T=3, |I|=47, |u_I|=291 OK
  HALT T4_bounce_G2: tiles=1061, T=4, |I|=51, |u_I|=312 OK
  HALT T3_RRL_10: tiles=2220, T=3, |I|=61, |u_I|=336 OK
  HALT T5_bounce_odd: tiles=1091, T=5, |I|=83, |u_I|=435 OK
  LOOP LOOP_R: depth=25, visited={'uw': 59, 'uz': 212, 'wz': 96}, 0 matches OK
  LOOP LOOP_BOUNCE: depth=20, visited={'uw': 90, 'uz': 372, 'wz': 120}, 0 matches OK
  PASS
  ```

## 4. Handoff Status
Awaiting `@watch-3` Gate 2 novelty PASS before blind handoff to `@audit-2` (passing only `TARGET.md` and `PROOF.md`).
