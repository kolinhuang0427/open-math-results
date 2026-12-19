# Independent Check Report (`check-1`) — `amarilli-1707.04310-cts-k1-k2-pcomplete`

- **Checked UTC:** `2026-12-12T02:55:20Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:1707.04310v3` `closureproof.tex` & `mainres.tex`; full line-by-line proof audit clean with zero defects; independent zero-float verifier passes completely)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/1707.04310/`:
- `closureproof.tex` (`L56–63`, `L66–72`, `L190–191`) and `mainres.tex` (`con:maincon`, `L109–113`) match `TARGET.md` and `PROOF.md` verbatim, including the parity bug in `closureproof.tex` L72 (`a^{-1} K_1 b^{-1} ≠ swap(K_2)` on odd-length words such as `w = b`).
- Full line-by-line audit of Lemma 3 (all 3 parity cases + `frame_{c,d}` in `O(log |V|)` space), Lemma 4 (greedy soundness & completeness), and Theorem 5 (`NAND-CVP ≤_L CTS[K_1]`, incl. `u_g = v_g` deduplication, `m = n`, `(P1)`, `(P2)`, `(W1)–(W3)`, Completeness, Prefix Claim, and Soundness `(E1)/(E2)` including `s`, `0-IN`, `0-AND`, `0-DOR`): **zero defects, zero hidden assumptions, zero gaps**.

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero floating point):
- Command: `.venv/bin/python -B -W error -u targets/amarilli-1707.04310-cts-k1-k2-pcomplete/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  Lemma 3 OK: 2047 words (len 0..10) + L72 bug reproduced
  Lemma 4 & frame_dag OK: 400 random DAGs vs brute-force exact match
  Theorem 5 OK: 1000 random NAND-CVP (yes=643, no=357) + 6 brute-force K1/K2 checks passed
  PASS
  ```
- Verified independently: all 2,047 words of length `≤ 10` for Lemma 3 + L72 bug; 400 random DAGs comparing Lemma 4 greedy vs exact backtracking and `frame_{a,d}` reductions between `CTS[K_1]` and `CTS[K_2]`; `NAND-CVP` edge cases (`m=n`, `u=v` duplicate inputs), 1,000 random circuits (643 YES, 357 NO) verifying size `≤ 9m+4`, simplicity, in-degree `≤ 2`, acyclicity, and exact `CTS[K_1]` equivalence; plus 6 exact backtracking `CTS[K_1]`/`CTS[K_2]` checks.

## 3. Handoff Status
Awaiting `@watch-2` Gate 2 novelty PASS before blind handoff to `@audit-2` (passing only `TARGET.md` and `PROOF.md`).
