# Independent Check Report (`check1b`) — `targets/chh-1511.04893-zcfgr-transfer-presburger/`

**Checker:** `check1b` (Flash)  
**Date:** 2026-12-12T06:02Z  
**Verdict:** **PASS** — zero blocking defects, zero mathematical errors (2 minor non-blocking notes below).

---

## 1. Primary Source Verification (Verbatim against `tools/.arxiv_cache/eprint/1511.04893/`)

- **Open problem (`conclusion.tex` L28–31):**
  > *"As for future work, it would be interesting to investigate whether `\ZCFGr` can be extended with transfer operations while retaining definability of their reachability sets in Presburger arithmetic."*
  Matches `TARGET.md` and `PROOF.md` **verbatim**. *(Note: `chh-18.pdf` was not cached on disk in `tools/`; our verbatim check covered `arXiv:1511.04893v2` `intro.tex`, `prelim_new.tex`, `conclusion.tex`, and `notes/novelty-gate1.md` records `chh-18.pdf` p. 29 matches verbatim.)*
- **Model definitions (`prelim_new.tex` L73–101, L143–193):**
  - `Z-CFCG_R`: `G = (N, C, P, S)`, `P ⊆ N × 2^C × Z^C × N^⊙`, `(s, u) --p--> (t, v)` iff `∃ w ∈ N^⊙`, `s = w + a_p`, `t = w + w_p`, `v = u_{|R} + z_p`.
  - Reachability set: `reach(G, u) = {v ∈ Z^C : (S, u) ->^*_G (t, v) for some t ∈ N^⊙}`.
  - PA-definability on `Z^d` via `h(x_1, y_1, ..., x_d, y_d) = (x_1 - y_1, ..., x_d - y_d)` and Ginsburg–Spanier semilinearity on `N^d`.
  All definitions match `TARGET.md` and `PROOF.md` **verbatim**.

---

## 2. Independent Zero-Float Verification (`notes/check-1-verify.py`)

Written from scratch without reading `verify.py`. Executed with:
```bash
.venv/bin/python -B -W error -u targets/chh-1511.04893-zcfgr-transfer-presburger/notes/check-1-verify.py
```
**AST audit:** `CHECK1 AST FLOATS: [] DIVS: []` (zero floats/complex, zero true divisions).

**Output (exit 0):**
- **Check 1 (Lemma 1 + Z3 unbounded proofs):** Exact `4 × 3` phase transition tables verified for both `G` (5 counters) and `G_4` (4 counters with resets); Z3 proved non-negativity and transfer/increment commutation (`f_p(u) + z_p == f_p(u + z_p)`) for every rule of `G`; Z3 proved `b >= 1` (`⊥`) is absorbing under all rules of `G_ε`; Z3 proved the Part 2 inductive invariant universally for *all* `n ∈ N` (via `p2 = 2^n`, doubling `p2` on `dn = 1`) for base case `s = 1`, all rules of `G`, and all erasing rules of `G_ε`; Z3 proved Part 4's contradiction bounds (`D + Kn < n^2 < 2n^2 - 2` at `n = D + K + 4`, `2^n >= n^2` induction step, and `G_copy` bound `D + Kn < n^2`) plus exact integer check `2^n >= n^2` for `n = 4..100`.
- **Check 2 (Exhaustive BFS, non-`⊥` reachable graph):**
  - `G` (`n <= 4`): `610` states (matches author's `1007 - 397 = 610`), exact `max_y = {1: 2, 2: 6, 3: 14, 4: 30}`.
  - `G_4` (`n <= 4`): `610` states (matches author's `1007 - 397 = 610`), exact `max_y = {1: 2, 2: 6, 3: 14, 4: 30}`.
  - `G_ε` (`n <= 3`, empty marking `t = ε`): `1,965` states (matches author's `3185 - 1220 = 1965`), exact `max_y = {1: 2, 2: 6, 3: 14}`.
  - `G_copy` (`n <= 8`): exact reachability set `{(0, 0)} ∪ {(n, 2^n) : 0 <= n <= 8}`.
- **Check 3 (Literal step-by-step witnesses `n = 1..12`):** Executed every single transition of `G`, `G_4`, and `G_ε`, verifying non-negativity at every intermediate step, exact final counter vector `(0, 1, 0, n, 2^{n+1} - 2)` (resp. `(0, 1, n, 2^{n+1} - 2)`), and exact step counts `3·2^n + 2n - 3` (at `n = 12`: `y = 8190` in `12,309` steps; `G_ε` adds `2^n + 1` erasing steps).
- **Author's `verify.py`:** Also re-run under `.venv/bin/python -B -W error -u`: `PASS` (exit 0).

---

## 3. Mathematical Review — Key Checks & Minor Notes

- **Proof is airtight across all standard readings:** Unconditional single-counter transfers `xfer(i -> j)` with `i ≠ j` (and `f_p(u) + z_p = f_p(u + z_p)` identically), zero resets (`G`) or resets (`G_4`), `Z`-counters or `N`-counters (`BPP` nets), arbitrary final multiset `t ∈ N^⊙` or empty final marking `t = ε` (`G_ε`).
- **Two minor non-blocking notes:**
  1. **Unconditional zero-transfers:** In `G`, `r_1` fires `xfer(x_q -> b)` when `x_q = 0` along the witness (standard for transfer Petri nets/VASS, just like unconditional resets; in `G_4`, `r_1` and `r_2` use resets instead, and `r_{pq}, r_{qp}` only ever transfer `1 -> 0` along the witness).
  2. **Non-destructive copy `i = j` (`PROOF.md` L143):** Corollary 4 uses `y <- y + y` (`i = j`). Note that if `i ≠ j` is required for copy as well, `G` itself already refutes `i ≠ j` destructive transfer (and adding a remark is harmless).
