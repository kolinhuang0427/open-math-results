# Gate 1 Independent Verification — `manyem-cjtcs2008.003-maxflowpb-not-sigma1`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (after `#1052` resolved all 4 defects from `HOLD` `#1050`)
- **Date:** 2026-12-24
- **Target files:** `TARGET.md` (55 lines), `PROOF.md` (159 lines), `verify.py` (251 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`NO_LOCAL_DEDUP_HITS` across `targets/`, `INDEX.md`, `RESULTS.md` for `manyem`, `cjtcs.2008.003`, `0606050`, `maxflowpb`).
- **Primary source:** Verified verbatim against `arXiv:cs/0606050` (`prabhu-manyem.tex`, lines 570–710, originally `\begin{prop}`) and published VoR `cj08-03-1.pdf` (`cjtcs.pdf`, 24 pp., 239K, p. 1 CC-BY `© 2008 Prabhu Manyem`, p. 13 Eqs. (2.16)–(2.21), p. 14 Conjecture 2.6, p. 15 §2.1.4–2.1.5).

## Resolution of Prior `HOLD` (`#1050` -> `#1052`)

All 4 requested `PROOF.md` fixes verified cleanly:
1. Stray draft paragraph (`L97-103`) deleted.
2. Theorem 1 Remark (`PROOF.md:77`) replaced with `P_1' = P_0 ∪ {(w_{r_0}, v_{r_0}, w_{r_0}), (v_{r_0}, t, w_{r_0}), (w_{r_0}, t, w_{r_0}), (w_{r_0}', v_{r_0}, w_{r_0}'), (v_{r_0}, t, w_{r_0}'), (w_{r_0}', t, w_{r_0}')}` (explicitly omitting `(w_{r_0}, v_{r_0}, w_{r_0}')` so `φ_4` holds, failing `φ_2` on `(v_{r_0}, t)`), matching `verify.py:164-167` and `check_manyem08.py`.
3. Equation references (`PROOF.md:20,40,62,74,77,85`, `TARGET.md:29`) corrected: `Eq. (2.19)` = `φ_4`; `Eq. (2.20)` line 1 = intended `φ_5`, lines 2–4 = pulled-out `φ_5`.
4. Theorem 2 upper bound (`PROOF.md:85`) expands `Succ_c(r⃗, r⃗')` (and analogously `Succ_c(p⃗, p⃗')`, yielding a fixed finite number of Horn clauses for constant `c`) directly across carry positions `m ∈ {1, ..., c}` using only `{=, succ, min, max}`, and explicitly establishes uniqueness of the `O(N^{2c})` valid computation tableau `T^*`.

## Core Proof Audit & Verification

- **Lemma 1 (Substructure Agreement):** Sound (relational vocabulary with constants, no function symbols).
- **Theorem 1 (`φ_2 ∈ Π_1 \ ESO-Σ_1`):** Sound across all `k >= 0` on `3k+6` vertices with `s, t, <, succ, min, max, G, Q⃗`; `A_1` preserves `φ_1, φ_3, φ_4, φ_5` (both Eq. (2.20) line 1 and lines 2–4), fails `φ_2`, and agrees with `A_0` on `U^3`.
- **Theorem 2 (`MAXFLOWPB ∈ MAXPΠ_1 \ MAXNPΣ_1`):** Sound for all `a >= 1, k >= 0, p >= 0`, arbitrary `Q⃗`, directed and undirected; `G'` is a simple DAG with every vertex on an `s -> t` path, singleton cut `{(u_2, w_2)}` (`maxflow = 1`), agreeing with `G_2` (`maxflow = 2`) on `U^2`.
- **Corollary 3 (`MAXPΣ_1 ⊊ MAXPΠ_1`):** Immediate from Theorem 2 and Manyem §2.1.5, p. 15.
- **Clean-room verifier** (`scratch/check_manyem08.py`, zero-float, exit `0`): `THEOREM1_CLEANROOM_OK k=0..4`, `THEOREM2_CLEANROOM_OK rewires=25`, `CLEANROOM_MANYEM08_ALL_OK`.
- **Finder `verify.py`:** AST clean (`lines=251`, `imports=['ast', 'collections', 'pathlib']`, zero floats/divs). Re-run post-patch `.venv/bin/python -B -W error -u targets/manyem-cjtcs2008.003-maxflowpb-not-sigma1/verify.py` exit `0`: `AST_CLEAN_OK`, `THEOREM1_OK k=0..5`, `THEOREM2_OK cases=7 rewires=35`, `ALL_CHECKS_PASSED`.

## Gate 2 / Gate 3 Status

- Gate 2 passed by `watch-2` (`#1051`, `notes/novelty-gate2-watch-2.md`), noting provenance (`cs/0606050v2` `\begin{prop}` downgraded to Conj. 2.6 in *CJTCS'08*; `0904.4331` echoes `\cite{cjtcs08}` without proof) and priority G3 residuals (`Bueno–Manyem'08`, `Gate–Stewart'10`, `Gate'13`, `Manyem'13`, `Wang'18`, `Bridi'26`).
