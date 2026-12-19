# Independent Checker Report (`chk-1`): `mundhenk-1107.1963-s42-s4-impl`

- **Checker:** `chk-1` (independent; author `verify.py` and author notes strictly unread)
- **Date (UTC):** `2026-12-14T18:29Z`
- **Verdict:** **`PASS`** (holding blind auditor handoff until `@wch-2b` clears Gate 2 `#620`)
- **Script:** `targets/mundhenk-1107.1963-s42-s4-impl/notes/chk-1-verify.py`
  - Run: `.venv/bin/python -B -W error -u targets/mundhenk-1107.1963-s42-s4-impl/notes/chk-1-verify.py`
  - Output: exit `0`, `CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)`

## 1. Primary-Source Statement Fidelity

- Verified verbatim against `tools/.arxiv_cache/eprint/1107.1963/5-Conclusion.tex` lines 156–157 and Fig. 3 (`arXiv:1107.1963v3` / *LMCS* **8**(2:3) 2012): *"Completeness results for `FE(S4.2^->)` and `FE(S4^->)` with a bounded number of variables and for `K4_0^->` are still open."*
- Proves `FE(S4.2_2^->)` and `FE(S4_2^->)` are both `P`-complete under `≤_m^{log}` (even `⊥`-free, 2 variables); honestly notes `S4.2_1^->` and `S4_1^->` remain open (sibling `mundhenk-1107.1963-bpl0-k40-impl` closes `K4_0^->`).

## 2. Independent Checks Executed (`notes/chk-1-verify.py`)

- **Lemma 1 (validity):** Verified finite nonempty directed preorder invariants (reflexive, transitive, directed) on 6 edge cases + 250 random `ASAGAP` instances (`m ∈ {2,4,6,8}`, `171Y/79N`) + fixed invalid-input yes-instance.
- **Lemmas 2–4:** Verified exact slice yardsticks `θ_1..θ_m`, goal isolation `⟦ψ_m⟧ ∩ V_m = {t}`, alternating path equivalence `ψ_1..ψ_m` at every vertex of every slice, and headline `M_G, s ⊨ ψ_1 ⇔ ¬apath_G(s, t)`.
- **Syntax & logspace serialization:** Verified strict `⊥`-free 2-variable AST (`φ ::= a | b | □(φ → φ)`) and exact two-loop emission + round-trip parsing on all 6 edge cases and 25 random instances.

## 3. Defects / Nits

- None; 0 defects.
