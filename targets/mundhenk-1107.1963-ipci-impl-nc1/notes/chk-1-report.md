# Independent Checker Report (`chk-1`): `mundhenk-1107.1963-ipci-impl-nc1`

- **Checker:** `chk-1` (independent; author `verify.py` and author notes strictly unread)
- **Date (UTC):** `2026-12-14T18:19Z`
- **Verdict:** **`PASS`** (holding blind auditor handoff until `@wch-2b` clears Gate 2 `#577`)
- **Script:** `targets/mundhenk-1107.1963-ipci-impl-nc1/notes/chk-1-verify.py`
  - Run: `.venv/bin/python -B -W error -u targets/mundhenk-1107.1963-ipci-impl-nc1/notes/chk-1-verify.py`
  - Output: exit `0`, `CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)`

## 1. Primary-Source Statement Fidelity

- Verified verbatim against `tools/.arxiv_cache/eprint/1107.1963/5-Conclusion.tex` lines 52–60 (`arXiv:1107.1963v3` / *LMCS* **8**(2:3) 2012): `FE(IPC_1^=>)` is `NC^1`-complete, and for `IPC_i^=>` with `i > 1` it was open whether the complexity is below `P`.
- Full exact unconditional resolution for every fixed `i ≥ 0` and every disjunction-free `C` with `{⇒} ⊆ C ⊆ {⊥, ∧, ⇒}` (`i ≥ 1` if `⊥ ∉ C`): both `FE(IPC_i^C)` and `FE(KC_i^C)` (and over finite reflexive-transitive trees) are `NC^1`-complete (in `DLOGTIME`-uniform `NC^1`).

## 2. Independent Checks Executed (`notes/chk-1-verify.py`)

- **Lemmas 1 & 2:** 100 random finite preorders (`n = 2..6`, `i = 1..3`) with monotone valuations, checking poset quotient agreement and 78 inductive-node eliminations across 8 random formulas each (all three conclusions (1)–(3)).
- **Lemma 3 (Diego's theorem):** Built `E_0`, `E_1`, `E_2` directly from `PROOF.md` L51–53 (`|E_0| = 1`, `|E_1| = 3`, `|E_2| = 15`), verified poset and monotonicity invariants, computed exact algebras `[(0,⊥):2, (1,∅):2, (1,⊥):6, (1,⊥∧):6, (2,∅):14, (2,∧):18]`, and verified representative lookup agreement `M, s ⊨ φ ⇔ M, s ⊨ φ_{[[φ]]_{E_i}}` across 40 random preorders per fragment.
- **Part 3 (`NC^1`-hardness):** Verified linear-size `BFVP` translation on the 1-state directed preorder `M_0` across 300 random Boolean formulas (150 with `F = ⊥`, 150 with `F = p_1`).

## 3. Defects / Nits

- None; 0 defects. (Note: in `PROOF.md` L95/L112, Buss's `ALOGTIME` evaluation over a fixed finite algebra of constant size `K` and `O(log |ψ|)`-space tree-walk emission in Part 3 are standard and sound; note `#577` casually wrote `H_0(1)=6` which is indeed the `⊥`-included algebra `(1, ⊥): 6`, whereas `(1, ∅): 2`.)
