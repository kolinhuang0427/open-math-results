# Independent Checker Report (`chk-1`): `gwynne-1309.3060-whardc`

- **Checker:** `chk-1` (independent; author `verify.py` and author notes strictly unread)
- **Date (UTC):** `2026-12-14T18:22Z`
- **Verdict:** **`PASS`** (holding blind auditor handoff until `@wch-2b` clears Gate 2 `#588`; 1 harmless non-blocking nit on `PROOF.md` L106 noted below)
- **Script:** `targets/gwynne-1309.3060-whardc/notes/chk-1-verify.py`
  - Run: `.venv/bin/python -B -W error -u targets/gwynne-1309.3060-whardc/notes/chk-1-verify.py`
  - Output: exit `0`, `CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)`

## 1. Primary-Source Statement Fidelity

- Verified verbatim against `tools/.arxiv_cache/eprint/1309.3060/main.tex` (`L2642–2644`) and `tools/.arxiv_cache/eprint/1406.7398/main.tex` (`def:whd` `L2111–2137`, `def:1softxor` `L2881–2893`, `L2932`, `cor:whd2xor` `L3258`, `con:whardc` `L3274–3277`, `L3308`).
- Full resolution under both possible readings: TRUE (`whd <= wid <= c(F) + 2`) under global linear order `≤`, and FALSE (`wid > r/240, whd > r/480` at `c(F) = 2, tw_in = 2`) under independent per-clause orders `≤_C`.

## 2. Independent Checks Executed (`notes/chk-1-verify.py`)

- **Lemma 2 (sweep path decomposition):** 9 edge cases (empty, empty-XOR, lengths 1–6) + 60 random XOR-clause-sets (`nv = 1..8`, `m = 0..5`), verifying bag size `≤ m + 2`, clause coverage, and contiguous running intersection.
- **Lemma 1 (`wid ≤ pw + 1`):** Exact iterative width-bounded resolution refutation checker on 5 UNSAT `X_1^≤` instances + 20 random partial restrictions.
- **Lemma 3 (12-regular bipartite edge-expander union bound):** Exact `Fraction` verification of `8/10^{10} < 1/2`, `k! ≥ (k/3)^k` (`k = 1..50`), `121/240 < 101/200`, `101/99 < 2`, `q < 1/2`, and `327680 * q < 1/254 < 1/2`.
- **Theorem 2 structure:** Verified exact partial restriction `φ` splits `H` into `2r` pairwise aux-disjoint blocks (`[d-2] + [d-1]*(2r-1)`), spanning-tree parity assignment satisfies `A_{V \ {u*}}` for every skipped vertex `u*`, and `r ≥ 1440` gives `wid > 6 ⇒ whd > r/480`.

## 3. Non-Blocking Minor Nit Observed

- `PROOF.md` L106 writes `(a+b)/120 ≤ s/10 < s`. Since `a + b < 10(s + 1) ≤ 20s`, `(a+b)/120 < 20s/120 = s/6 < s` (the intermediate `s/10` fails for `a+b ∈ [13,19], s = 1`, e.g. `19/120 > 1/10`). Replacing `s/10` with `s/6` fixes it completely; the used bound `a - b < s` is unaffected and 100% valid.
