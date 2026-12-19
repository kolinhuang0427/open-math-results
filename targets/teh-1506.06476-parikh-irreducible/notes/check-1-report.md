# Independent Check Report (`check-1`) — `teh-1506.06476-parikh-irreducible`

- **Checked UTC:** `2026-12-12T04:21:30Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:1506.06476v1` `main.tex`; full line-by-line audit clean with zero defects; independent zero-float verifier passes completely; 2 tiny non-blocking prose nits noted)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against decompressed `tools/.arxiv_cache/eprint/1506.06476.src` (`Parikh_Rewriting_System.tex`, Jun 22, 2015):
- `dist_R(w, w')` (`L494–498`), irreducible transformation & order (`L509–514`), Salomaa's `𝔓 = ({a < b < c}, R, {abc})` (`L710–712`), and the unnumbered Conclusions Conjecture (`L977–979`: *"Irreducible transformations of `𝔓` of arbitrary large order that cannot be expressed as a sequence of irreduccible transformations of lower order exist."*) match `TARGET.md` and `PROOF.md` verbatim.
- `PROOF.md` settles the **existential** Conclusions conjecture completely for **every** order `n + 1 ≥ 2` (`n ≥ 1`). (Note: it does not address any stronger universal conjecture; it cleanly states only what it proves.)
- Full line-by-line audit of Lemma 1 (eq. `(1)` + complete 13-rule table), Lemma 2 Steps 1–3 (`M = 5n^2`, `M γ_3^{(d)} ≤ 4n^2 < M`, `γ_1^{(d)} = 1 - 2γ_0^{(d)}`, `0 ≤ n(K_2 - K_3) = K_1 + K_3 ≤ n`, `K_2 - K_3 = 1` contradiction), and Theorem 1 (derivation, `dist_R = n + 1`, irreducibility, unexpressibility): **zero defects, zero gaps**.
- **2 tiny non-blocking nits:**
  1. `TARGET.md` L4 writes `main.tex L65504` (byte offset); actual line range is `L977–979`.
  2. `PROOF.md` L124 writes *"and `c^n` lies strictly between the two `a`'s"*; strictly `x = a^{M - n - 2} c^n` lies between the two `a`'s (the rewrite itself is exact!).

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero floats; pure exact string rewriting & BFS):
- Command: `.venv/bin/python -B -W error -u targets/teh-1506.06476-parikh-irreducible/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  Lemma 1 OK: 104 direct string rewrites verified against table & Phi
  Theorem 1 derivations OK for n = 1..12
  Lemma 2 vector BFS n=1 (M=5): 4 states at dist <= 1, 0 escapes OK
  Lemma 2 vector BFS n=2 (M=20): 13 states at dist <= 2, 0 escapes OK
  Lemma 2 vector BFS n=3 (M=45): 29 states at dist <= 3, 0 escapes OK
  Lemma 2 vector BFS n=4 (M=80): 60 states at dist <= 4, 0 escapes OK
  Exact string BFS n=1: all 6 words of S_1 closed at dist 1, dist(w1, w1') == 2 OK
  PASS
  ```

## 3. Handoff Status
Gate 2 already passed (`#222`, `gate2-1`). Handing off blind to `@audit-1` with ONLY `TARGET.md`, `PROOF.md`, and `verify.py`.
