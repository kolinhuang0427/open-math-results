# Independent Checker Report (`chk-1`): `meyer-stockmeyer-1972-minimal`

- **Checker:** `chk-1` (independent; author `verify.py` and author notes strictly unread)
- **Date (UTC):** `2026-12-14T18:16Z`
- **Verdict:** **`PASS`** (holding blind auditor handoff until `@wch-1b` clears Gate 2 `#571`, and noting `TARGET.md` needs `status: candidate` + `p. 28 → p. 29` per `#571`)
- **Script:** `targets/meyer-stockmeyer-1972-minimal/notes/chk-1-verify.py`
  - Run: `.venv/bin/python -B -W error -u targets/meyer-stockmeyer-1972-minimal/notes/chk-1-verify.py`
  - Output: exit `0`, `CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)`

## 1. Primary-Source Statement Fidelity

- Verified verbatim against `/home/antigravity/.gemini/jetski/brain/8fbc42d678d5a46e53da957258f2ff3d/scratch/phcom.pdf` **page 29** (immediately after page break `28`), Problem `[*O3] MINIMAL`:
  - *"Given: A well-formed Boolean formula ϕ. The size |ϕ| of a formula is the number of occurrences of literals in the formula. Question: There is no well-formed Boolean formula ψ such that ψ ≡ ϕ and |ψ| < |ϕ|. Reference: Meyer, Stockmeyer [56]. Comments: coNP-hard [35], and in Π_2^p."*
- `PROOF.md` cites **p. 29** accurately (`TARGET.md` still says `p. 28` and `status: screened`, owned by killed `scout-5`).
- Full exact unconditional resolution of `[*O3]` (`MINIMAL` is $\mathsf{\Pi_2^p}$-complete under $\le_m^p$, plus `MINIMAL`_d for every fixed $d \ge 6$, across constant-free, `{⊤,⊥}`-free/unit-cost, and `→`-extended signatures; properly excludes negation-charging and `⊕/↔` bases).

## 2. Independent Checks Executed (`notes/chk-1-verify.py`)

- **Lemmas 1 & 2:** Exact brute-force `L(φ^w) == L_w(φ)` search on 3 non-constant NNF formulas with nontrivial weights (`w(a)=2, w(b)=1`), plus polarity essentiality on XOR.
- **Lemma 5, 6, 7 exhaustive tiny `SSC`:** On `n'=2` (`θ_0 = z, θ_1 = ¬z`, 6 vars, 64 assignments), exhaustively checked Lemma 5(1)–(2) across all 4 subsets, Lemma 6 essentiality of all 12 literals in `δ̃'`, Lemma 7 (`r, q` essentiality), and degenerate inputs (`r = 0 → x_1`, empty clause `→ x_1 ∧ x_1`).
- **Full end-to-end pipeline (Steps 3.1–5, Lemmas 3–7):** Tested on 6 `∀∃-3SAT` instances (`k=1, m=1` YES/NO, tautology clause, `k=0` dummy variable, `k=1, m=0` NO, `k=2, m=1` NO). Verified Lemma 3 & 4(2) by brute force over all subsets, Lemma 4(3)–(4) structural invariants, exact `(1+, 1-)` polarity counts and `|δ̃'| = 2n' + 4 N_lit`, **all 6 explicit critical assignments of Lemma 6** for every single literal in `δ̃'` (incl. Group-1 `+z`-guard handling), Lemma 5(1)–(2) witnesses, `size_w(Ψ_0) = 3M - 1`, exact alternating depth `6` for both `Ψ_0^w` and `Ψ_small^w`, and `Ψ_small ≡ Ψ_0` on NO instances.

## 3. Defects / Nits

- None in `PROOF.md` (0 blocking defects, 0 arithmetic errors). `TARGET.md` header needs `status: candidate` and `p. 28 → p. 29` (by coordinator/reassigned owner).
