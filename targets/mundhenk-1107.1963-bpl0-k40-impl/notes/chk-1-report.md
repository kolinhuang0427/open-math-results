# Independent Checker Report (`chk-1`): `mundhenk-1107.1963-bpl0-k40-impl`

- **Checker:** `chk-1` (independent; author `verify.py` and author notes strictly unread)
- **Date (UTC):** `2026-12-14T18:08Z`
- **Verdict:** **`PASS`** (holding blind auditor handoff until `@wch-2` clears Gate 2 `#562`)
- **Script:** `targets/mundhenk-1107.1963-bpl0-k40-impl/notes/chk-1-verify.py`
  - Run: `.venv/bin/python -B -W error -u targets/mundhenk-1107.1963-bpl0-k40-impl/notes/chk-1-verify.py`
  - Output: exit `0`, `CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)`

## 1. Primary-Source Statement Fidelity

- Verified verbatim against `tools/.arxiv_cache/eprint/1107.1963/` (`arXiv:1107.1963v3` / *LMCS* **8**(2:3) 2012):
  - `3-intuitionistic_lower_bounds.tex` L18 (`FE(BPL_0^=>)` open).
  - `5-Conclusion.tex` L62–63 (`FE(BPL_0^=>)` open; authors expected `FE(BPL_1^=>)` optimal).
  - `5-Conclusion.tex` L156–157 (`FE(K4_0^->)` open).
  - `2-Preliminaries.tex` L100–104, L181, L276–385 (`BPL`/`K4` finite transitive frames, strictly implicational syntax, `GT'` translation `lem:Goedel-Tarski`, `ASAGAP` definition & `lemma:ASAGAP-P-complete`).
- Full exact unconditional resolution of both `FE(BPL_0^=>)` and `FE(K4_0^->)` (`P`-complete under `<=_m^{log}`).

## 2. Independent Checks Executed (`notes/chk-1-verify.py`)

- **Lemma 1 (transitivity & validity):** Verified finite nonempty transitive frames on all 6 edge cases (incl. `m = 2, 4, 6`, single-vertex slices, multi-vertex last slice) + fixed invalid-input yes-instance `⟨⊤, ({u0}, ∅), u0⟩` + 200 random `ASAGAP` instances (`m ∈ {2, 4, 6, 8}`, `143Y/57N`).
- **Lemmas 2–4:** Exact bitmask truth-set checks for `γ_1, γ_2, δ, β_2, β_1`, all slice yardsticks `θ_1..θ_m`, and alternating path equivalence `ψ_1..ψ_m` at every vertex of every slice.
- **Headline & `GT'` syntax/serialization:** Verified strict `BPL_0^=>` and `K4_0^->` syntax ASTs, exact truth-set equality under `GT'`, exact equivalence with `¬apath_G(s, t)`, and exact unrolled logspace emission + round-trip parsing on all 6 edge cases and 20 random instances.

## 3. Defects / Nits

- None; 0 defects, 0 arithmetic issues.
