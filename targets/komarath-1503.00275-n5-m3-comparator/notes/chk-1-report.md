# Independent Checker Report (`chk-1`): `komarath-1503.00275-n5-m3-comparator`

- **Checker:** `chk-1` (independent; author `verify.py` and author notes strictly unread)
- **Date (UTC):** `2026-12-14T18:03Z`
- **Verdict:** **`PASS`** (holding blind auditor handoff until `@wch-3` clears Gate 2 `#550`)
- **Script:** `targets/komarath-1503.00275-n5-m3-comparator/notes/chk-1-verify.py`
  - Run: `.venv/bin/python -B -W error -u targets/komarath-1503.00275-n5-m3-comparator/notes/chk-1-verify.py`
  - Output: exit `0`, `CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)`

## 1. Primary-Source Statement Fidelity

- Verified verbatim against `tools/.arxiv_cache/eprint/1503.00275/lattice.tex` (`arXiv:1503.00275v2`, Section 7, L1459–1471; `SkewCC` definition L401–438).
- Note on scope (`CHARTER.md` L15): `TARGET.md` explicitly records what is and is not established — Theorem 1 refutes `(N_5, a)-CC = P` and `(N_5^k, a)-CC = P` (and the proposed `M_3-CC = (N_5, a)-CC = P` dichotomy) modulo `CC ≠ P`; Theorem 2 + 3(a) refute a distributive-vs-non-distributive dichotomy for `SkewCC` modulo `L ≠ CC`; `M_3-CC` itself remains open. (Flagged cleanly for blind Pro auditor scope review.)

## 2. Independent Checks Executed (`notes/chk-1-verify.py`)

- **Lemma 1:** Exhaustive verification of all identities (1)–(5) across every pair `(x, y)` and target `z` in `N_5 .. N_9`.
- **Theorem 1 (`(L, z)-CC = CC`):** Independent translation of `PROOF.md` L78–100 tested on `N_5, N_6, N_7` (all `z`, `m = 0`, self-gates, 15 random circuits each, size bounds checked), `N_5 × N_5` product lattice, and reverse embedding `CC → (N_5, z)-CC` (incl. `z = 0` De Morgan dual).
- **Theorem 2 (`(L, z)-SkewCC = L`):** Independent out-degree-≤ 1 `G_h` and `G_{β_ℓ}` reachability engine tested on `N_5, N_6` random semantically skew circuits (incl. 7 semantic-only skew circuits with dead non-skew gates) plus 2 adversarial circuits (dead syntactically-used non-skew AND output; non-skew OR gate reaching `w_1^{fin}`).
- **Theorem 3:** Verified 10-gate `M_3` Boolean comparator gadget on all `(u, v) ∈ {0, 1}^2` (strict syntactic skewness + exact outputs), output decoding for all `z ∈ M_3`, and modular rank-metric contraction exhaustively on `M_3, M_4, M_5` and randomly (500 tuples) on `M_3 × M_3`.

## 3. Defects / Nits

- None blocking; 0 arithmetic errors. (Minor clarity note: in `PROOF.md` L107, when `|D| = 1` and `t ≥ 1`, the Birkhoff embedding needs 0 coordinates for `D`; text is valid since `≤ |D|`.)
