# Gate 1 Independent Check — `torfah-1408.5752-ltl-tree-count-expspace`

- **Checker:** `check-2`
- **Verdict:** **PASS** (R1; 3 minor optional nits, non-blocking)
- **Checked at:** `2026-12-23T00:24:52Z`

## 1. Primary-Source Statement & Metadata Match
- **Primary source:** `tools/.arxiv_cache/eprint/1408.5752.src` (`arXiv:1408.5752v2`, SHA-256 `948475b996cb0f8d410e934c6907245069c365c75f53499167ff1b3bdf614bcc` — exact match to `TARGET.md` L15; extracted to scratch).
- **Verbatim open problem & definitions (`arxiv.tex`):**
  - `L431–434` (Theorem `\ref{binaryHardnessTree}`): exact verbatim match to `TARGET.md` L20–22.
  - `L519–521` (Section 5, *Discussion*): exact verbatim match to `TARGET.md` L25–27.
  - `L109–114`, `L140–142`, `L146`, `L151` (transition systems, LTL satisfaction `o(s, e) = o(s) ∪ e`, `k`-tree-model with leaf back-edges as in `fig:instances`, terminating NTMs, `\sharpexpspaceprime`): exact verbatim match to `TARGET.md` L30–33.
- **CrossRef:** `10.1007/s00236-016-0284-z` — *Acta Informatica* `55(3):191-212`, online `2016-11-17`, authors `['Torfah', 'Zimmermann']`, `cites=4` — match.
- **`isitsolved_watch.py query --no-fail`:** `1408.5752` (`0`), `Torfah` (`0`), `Zimmermann` (`1` unrelated person), `model counting` (`0` relevant), `LTL` (`0` relevant).
- **`CHARTER.md` L15/L48 compliance:** Full statement settled: proves binary-bound LTL `k`-tree-model counting is in `#EXPSPACE` (`\sharpexpspaceprime`), hence `#EXPSPACE`-complete (matching Theorem `\ref{binaryHardnessTree}`, for both exact height `k` and `≤ k`, fixed or input `AP = I ∪ O`, full LTL; honest non-claim on `arxiv.tex:L524`).

## 2. Proof Audit (`PROOF.md`)
- **Lemma 1 (Rigidity):** Airtight. Deterministic `2^I`-labeled tree edges + leaf-only ancestor back-edges ensure any pointed-TS isomorphism maps tree-path `w ∈ (2^I)^d` identically (internal nodes have `2^{|I|}` fresh children distinct from depth `≤ d`, unlike leaves), giving an exact bijection between isomorphism classes and DFS preorder choice streams.
- **Lemma 2 (Vardi–Wolper GBA → NBA):** Airtight. Covers `⊤, ⊥, p, ¬, ∧, ∨, →, ↔, X, U, V, F, G`, `r = 0` and `r ≥ 1` (incl. `r = 1`), dual `α V β` semantics `¬((¬α) U (¬β))`, `|Q| ≤ (|φ|+1)·2^{|φ|+1}`, and `O(|φ| + |AP|)` on-the-fly transition check.
- **Lemma 3 (3-segment Büchi Floyd–Warshall):** Airtight. First/last strictly internal occurrence of `v = q_t` splits `W = P · M · S`; covers `x = v`, `y = v`, self-loops, and accepting middle excursions `M` in `4|Q|^2 + O(log |Q|)` bits.
- **Lemma 4 (Exact bottom-up subtree summaries):** Airtight. Edge color `1` iff source `q ∈ F` avoids double-counting across concatenations; `R_0 ∩ R_1 ≠ ∅` handled cleanly (`R_u^{(0)} = R_0 ∪ R_1`, `R_u^{(1)} = R_1`); leaf (`w = d` self-loop) and internal `E_0, E_1, can_acc` exact; Cases A (infinitely many visits to `u`) and B (last visit `t^*`, trapped in `T_{c_e}`) airtight.
- **§5 (`#EXPSPACE` NTM):** Airtight. Return buffer and FW buffer reuse has zero aliasing/clobbering (`o(u_d), e, E_0, E_1, can_acc` reside in stack frame); terminating on every branch; exact stack sum `(k+1)(b+|O|+1+|I|+|Q|) + (k+1)(k+2)|Q|^2` plus shared buffers gives `O(k^2 |Q|^2 + k(n+|Q|)) = 2^{O(n)}` bits (`EXPSPACE`, even for input `I, O` since `|I|, |O|` enter linearly in space and doubly-exponential time is permitted in `EXPSPACE`); parsimonious acceptance matches exact isomorphism count.

## 3. Clean-Room & Author Verification
- **Clean-room script (written & run before reading author `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_torfah_1408.py`
  - AST check: `CLEANROOM_AST: CLEAN` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
  - Run (`.venv/bin/python -B -W error -u`): exit `0`, printed `CLEANROOM_TORFAH_1408_PASS lassos=228 formulas=10 trees=130`.
  - Independently verified: GBA→NBA vs direct lasso LTL evaluator (`228` lassos × `10` formulas incl. `T, F, U, V, F, G, GF, G(i→Xo), ¬(i V o)`), Lemma 3 3-segment FW, bottom-up summary vs independent iterative Tarjan SCC product checker on all `130` trees (`|I|=|O|=1, k≤1`, `128` exact height `1`) across `5` formulas, plus a height-2 cross-branch oscillation / depth-1 back-edge tree on `3` formulas (incl. `GF o ∧ GF ¬o`).
- **Author `verify.py` (read all `1,202` lines & run only after clean-room PASS):**
  - External AST check: `IMPORTS: ['import ast', 'import itertools', 'import pathlib', 'import random']`, `BAD: [('binop', 389, 'Mod')]` (exact integer `(j + 1) % r` at L389; zero `float`, `complex`, `eval`, `exec`, `open`, `Div`, `Pow`, `FloorDiv`).
  - Run (`.venv/bin/python -B -W error -u targets/torfah-1408.5752-ltl-tree-count-expspace/verify.py`): exit `0`, printed `ALL SUITES PASS` (Suites 1–4: `18` formulas × `228` lassos, `11` formulas × `130` trees + `dfs_exact_count` + `|I|=0` + `|I|=1,|O|=0,k=2` + unused props, FW nested cycle / cross-branch / depth 2–3 / `100` rand + `45` 4-ary checks, exact space bound `m, b ∈ [1..20]`).
  - No `__pycache__/` or stray `.src` files in `targets/torfah-1408.5752-ltl-tree-count-expspace/`.

## 4. Optional Minor Nits (Non-Blocking)
1. `PROOF.md` L165: per-node deterministic work is `O(2^{|I|} · |Q|^3 · (k+1))` (Step 3 loops over `(q, q_1, w, q')`), not `O(2^{|I|} · |Q|^2 · (k+1) + |Q|^3)`; termination and `EXPSPACE` unaffected.
2. `verify.py` L389: uses integer `% r` (`Mod` AST node, exact int, harmless).
3. `verify.py` L1178–1179: tests `I_sz = O_sz = m` (note arbitrary input `|I|, |O|` still gives `total ≤ 2^{O(n)}` since `|I|, |O|` enter linearly).
