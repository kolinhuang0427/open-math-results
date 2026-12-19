# Independent Checker Report (`chk-1`): `komarath-1503.00275-skew-poset-np`

- **Checker:** `chk-1` (independent; author `verify.py` and author notes strictly unread)
- **Date (UTC):** `2026-12-14T18:03Z`
- **Verdict:** **`PASS`** (holding blind auditor handoff until `@wch-3` clears Gate 2 `#550`)
- **Script:** `targets/komarath-1503.00275-skew-poset-np/notes/chk-1-verify.py`
  - Run: `.venv/bin/python -B -W error -u targets/komarath-1503.00275-skew-poset-np/notes/chk-1-verify.py`
  - Output: exit `0`, `CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)`

## 1. Primary-Source Statement Fidelity

- Verified verbatim against `tools/.arxiv_cache/eprint/1503.00275/lattice.tex` (`arXiv:1503.00275v2`, Section 7, L1471–1475; `SkewCC` definition L401–438; `fig:P-skew-poset` L1350–1351 and L1381/1383).
- Confirmed both cited bugs in `lattice.tex` `fig:P-skew-poset` (`t ∨ 0^s = 1^t, t ∨ 1^s = 0^t` non-monotone; `1+ ≤ (0,1)+` and `1 ≤ (1,0)+` swapped).
- Full exact resolution of the second `SkewCC` question in §7 (`(P*, a)-SkewCC = NP` for `a ∈ {BOT, F0, T1, TOP}`, proving finite bounded poset `SkewCC` is not contained in `P` unless `P = NP`).

## 2. Independent Checks Executed (`notes/chk-1-verify.py`)

- **Poset `P*`:** Constructed directly from the 5 disjoint sets and generating relations in `PROOF.md` L25–67 (70 distinct elements); verified reflexivity, antisymmetry (no cycles), transitivity, unique least `BOT`, and unique greatest `TOP`.
- **Lemma 1:** Verified all 63 distinct meet/join identities (plus commutativity, including both `T1 ∨ F0` and `T1 ∧ F0` = 65 listed expressions) directly via maximal lower bounds / minimal upper bounds.
- **Step 4–5 compiler & strict skewness:** Independently implemented `Nondet`, `Copy`, `Or`, `SkewAnd`, and Step 5 routing for all 4 accepting targets `a ∈ {BOT, F0, T1, TOP}`. Tested 7 diverse circuits (constants, `x`-literal-only, `y`-literal-only, XOR witness, fanout-2 witness literal + fanout-2 internal AND, always-UNSAT 2-var) × 4 targets = 40 full nondeterministic executions (verifying every gate yields singletons except `n_Var ∨ n_n = {n_0, n_1}`, `i != j`, exact acceptance iff `∃y D_n(x,y) = 1`, and every syntactically and semantically used AND gate has an unmodified **constant** line as one input).

## 3. Defects / Nits

- None blocking; 0 arithmetic errors. (Minor note: `PROOF.md` L104 says "65 meet/join identities" counting the 2 commutative core listings `T1 ∨ F0` and `T1 ∧ F0` separately alongside 63 unordered pairs.)
