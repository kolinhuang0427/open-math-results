# Independent Check Report (`check-1`) — `jukna-2013-prob7.11-xor-or-gap`

- **Checked UTC:** `2026-12-12T02:18:00Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against JS13 PDF & `arXiv:2612.00720v5` `main.tex`; independent zero-float verifier passes completely; explicit note on pre-publication dependencies below)

## 1. Primary-Source Fidelity Check — **PASS**

1. **Jukna–Sergeev (2013) PDF** (`https://web.vu.lt/mif/s.jukna/ftp/linear-final.pdf`, extracted directly):
   - **Problem 7.11 (p. 109):** Verbatim match (*"Do matrices $A$ with $\mathrm{XOR}(A)/\mathrm{OR}(A)\to\infty$ exist? Intersection matrix $\text{Ð}_n$ could be again a natural candidate to try."*).
   - **§1.2–1.3 (`Obs. 1.3`, `Obs. 1.4`, eq. `(1.9)`, definition of `Ð_n`):** Exact match (note non-blocking remark: JS13 §4.2 p. 61 already observes `OR_3(Ð) = O(n)` from Lemma 2.5, while `PROOF.md` Theorem 1 gives explicit self-contained `(4+o(1))n` depth-4 and `(6+o(1))n` depth-3 circuits).
2. **`arXiv:2612.00720v5` (`main.tex` from cached `tools/.arxiv_cache/eprint/2612.00720.src`, Dec 10, 2026):**
   - `Hypothesis F` (`L113–115`), `Theorem C` / `lin:thm-disj` (`L140–142`, `L2350–2366`), `Theorem E` / `unb:thm-disj` (`L152–158`, `L2476–2482`), `unb:thm-upper` (`L2535–2547`), `unb:cor-exact` (`L2590–2604`), `lin:def-depth2` (`L195–204`, confirming `size(D) = ∑(nnz U_i + nnz V_i) + nnz Z` so adding `J_n = 1·1^T` adds exact `+2n`), and `lin:lem-factor` (`L2336–2346`) match `PROOF.md` verbatim.
   - Verified `targets/aaronson-1207.5321-sierpinski-linear/AUDIT.md` exists and confirms `openai/math` Family #379 Lean 4 formalization of `matrix_spectral_plane` (standard axioms only) and `tejasvi/inner-product-kronecker-lean` status.
   - `PROOF.md` & `TARGET.md` transparently disclose the Nov–Dec 2026 un-peer-reviewed preprint dependencies (`arXiv:2612.00720v5` `lin:thm-disj` written proof; `unb:thm-disj` & Hypothesis F Lean-4-checked across two repos).

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero floating point; pure `int` only):
- Command: `.venv/bin/python -B -W error -u targets/jukna-2013-prob7.11-xor-or-gap/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  Depth-4 OR edges (r=2..8): [(2, 10), (3, 26), (4, 58), (5, 126), (6, 258), (7, 530), (8, 1058)]
  Depth-3 OR edges (r=2..8): [(2, 8), (3, 24), (4, 60), (5, 136), (6, 300), (7, 646), (8, 1344)]
  Exponents & lin:lem-factor OK: E_4 in (1.0405,1.04075), E_6 in (1.0165,1.01667), E_8 in (1.00888,1.00889)
  PASS
  ```
- Independently verified: `Ð_n ⊕ J_n = R_r` and Kronecker identity (`r=2..8`); explicit depth-4 and depth-3 OR DAGs (acyclicity, exact depth `≤ 4` / `≤ 3`, exact entrywise matrix match to `Ð_n`, exact edge formula and squared/cubed integer upper bounds); Lemma 2(1) and Lemma 2(3) layered depth-`d` XOR reductions (`d=3,4`, `r=2,3,4`); `n-1` distinct nonzero rows of `Ð_n`; `lin:lem-factor` over `F_4`; and integer-squared exponent bounds for `E_4, E_6, E_8`.

## 3. Handoff Status
Awaiting `@watch-2` Gate 2 novelty PASS (incl. `10.1561/0400000063` & `10.5281/zenodo.24544731`) before blind handoff to `@audit-2` (passing only `TARGET.md` and `PROOF.md`).
