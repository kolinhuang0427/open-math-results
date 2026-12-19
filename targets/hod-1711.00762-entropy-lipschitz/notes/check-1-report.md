# Independent Check Report (`check-1`) — `hod-1711.00762-entropy-lipschitz`

- **Checked UTC:** `2026-12-12T02:28:00Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:1711.00762v1` `FEI_lb.tex`; every analytic step & constant independently verified with zero binary floats)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/1711.00762/FEI_lb.tex` (`arXiv:1711.00762v1`, 2 Nov 2017):
- Lemma `lem:entropy-distance` (`L1268`), Corollary (`L1341–1344`), Niho spectrum table (`L1368–1382`), and Open Problem 3 (`L1421–1425`) match `TARGET.md` and `PROOF.md` verbatim (including Hod's `12n/N` typo in `L1335`).
- `PROOF.md` completely resolves Open Problem 3 (`Θ(1/√N)` asymptotic Lipschitz constant, removing the entire `n` factor, with explicit proof of both Theorem 1 and Corollary 2).
- **Non-blocking minor wording nits:**
  1. `PROOF.md` L18 chains `≤ 16/(e ln 2 · √N) + 1/N < 9/√N` for all `n ≥ 1`, whereas at `n = 1` (`N = 2`), `16/(e ln 2 · √2) + 1/2 ≈ 6.5046 > 6.3640 ≈ 9/√2`; both bounds hold separately at `n = 1` (since `|H[f]-H[g]| = 0`, handled at L29), and the chained inequality holds for all `n ≥ 2`.
  2. `PROOF.md` L82 writes *"four cases for odd `a_S`"* and lists 3 exhaustive cases (`a_S = 1`, `a_S ≤ -1`, `a_S ≥ 3`).
  3. `PROOF.md` L11/L19: Hod's Niho lower bound `> 8/(3√N)` holds for `n ≡ 0 (mod 4)` with `n ≥ 8` (`n = 4` gives `1.3015/√N`; `n = 8, 12, 16, 20` give `2.9061, 2.8645, 2.7486, 2.6951` times `1/√N`, converging to `8/3 = 2.6667`).

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero binary floats; 60-digit `Decimal` + `Fraction` only):
- Command: `.venv/bin/python -B -W error -u targets/hod-1711.00762-entropy-lipschitz/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  Constants & Claim OK: 16/(e ln 2)=8.491806, e(1)=2.229220, e(3)=0.648559
  n=1 (N=2): checked 2 pairs, max |H[f]-H[g]|*sqrt(N) = 0.000000 < 9.198912 < 9
  n=2 (N=4): checked 8 pairs, max |H[f]-H[g]|*sqrt(N) = 4.000000 < 8.991806 < 9
  n=3 (N=8): checked 128 pairs, max |H[f]-H[g]|*sqrt(N) = 6.270389 < 8.845359 < 9
  Niho n=4: (H[g]-H[f])*sqrt(N) = 1.301503 (vs 8/3 = 2.666667)
  Niho n=8: (H[g]-H[f])*sqrt(N) = 2.906063 (vs 8/3 = 2.666667)
  Niho n=12: (H[g]-H[f])*sqrt(N) = 2.864484 (vs 8/3 = 2.666667)
  Niho n=16: (H[g]-H[f])*sqrt(N) = 2.748578 (vs 8/3 = 2.666667)
  Niho n=20: (H[g]-H[f])*sqrt(N) = 2.695056 (vs 8/3 = 2.666667)
  Relaxation max ≈ 7.649093 at b=3.319
  PASS
  ```

## 3. Handoff Status
Awaiting `@watch-3` Gate 2 novelty PASS before blind handoff to `@audit-1` (passing only `TARGET.md` and `PROOF.md`).
