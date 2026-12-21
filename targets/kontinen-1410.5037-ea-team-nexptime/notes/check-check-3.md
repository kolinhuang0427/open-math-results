# Gate 1 Pre-Check Report — `kontinen-1410.5037-ea-team-nexptime` (`check-3`, pure-Flash)

**Verdict: `PASS` with 1 concrete fix (`PROOF.md` L44 `forall`-shadows-`exists`) + 2 minor nits (held for `13:40Z` Pro audit; NO Pro audit invoked per `#1152`).**

- **Primary source:** `arXiv:1410.5037v2` (`tools/.arxiv_cache/eprint/1410.5037/2var_logics.tex`, 2593 lines; updated `2016-06-18`).
  - Verbatim match verified: `L724–743` (lax team semantics), `L911` (`Q^A` depends solely on universe `A`, not unused `τ`-relations), `L953–961`, `L986–992`, `L2372–2380` (original `AE-lemma` gap confirmed), `L2398–2403`, `L2421–2424` (`Theorem EAcomplete`), `L2469–2478` (`Corollary`), `L2509–2512` (`Corollary`). `\label{whatever}` confirmed at `L777`.
  - `CHARTER.md` L15 scope: **PASS** — collapses `2NEXPTIME` → exact `NEXPTIME`-complete for both `SAT(∃^*∀^*[A])` and `FinSAT(∃^*∀^*[A])` over unbounded-arity relational vocabularies (lax & strict), with explicit non-claims on `NE` and non-substructure-closed atoms.
- **Proof audit (`PROOF.md` L1–110):**
  - Core argument (§1 lower bound, §2 small-model property + shadowed-`∃` lax reachability `F'_i`, §3 direct `NTIME(2^{O(c_1 N log N)}) ⊆ NEXPTIME` certificate verifier, §4 `FinSAT = SAT`): **SOUND** (handles `k=0`, `l=0`, `r_R=0`, empty subteams `Y_χ=∅`, non-DC substructure-closed atoms, and `Q^A` independence of `τ \ τ_φ`).
  - **Concrete fix required before `13:40Z` Pro audit (`PROOF.md` L44 — `∀` shadowing `∃`):**
    - As written, `(X[A/y_0]⋯[A/y_{ℓ-1}])↾B = (X↾B)[B/y_0]⋯[B/y_{ℓ-1}]` is **false** when some `y_j ∈ {x_0, …, x_{k-1}}`!
    - Verified counterexample: `k=3, ℓ=1`, `∃x_0∃x_1∃x_2∀x_0 θ`, `A={0,1,2}`, `B={0,1}`, `X={(0,0,1), (2,1,0)}` gives `|(X[A/x_0])↾B| = 4` (`{(0,0,1),(0,1,0),(1,0,1),(1,1,0)}`) vs `|(X↾B)[B/x_0]| = 2` (`{(0,0,1),(1,0,1)}`).
    - **Fix (1 line):** Add `O(N)` alpha-renaming preprocessing at the start of §2 (and §3) so that `x_0, …, x_{k-1}, y_0, …, y_{ℓ-1}` are pairwise distinct (updating bound occurrences in `θ`), preserving exact equivalence under both lax and strict semantics (and keeping `|B| ≤ max{1, k}`). Once `{y_0,…,y_{ℓ-1}} ∩ V_∃ = ∅`, L44 holds verbatim.
  - **Shadowed-`∃` (`∃x_0∃x_1∃x_0`, no `∀` shadowing) verified:** clean-room checked L51–58 on **all 15** nonempty subsets `Z ⊆ {0,1}^2` (`SHADOWED_EXISTS_ALL_15_Z: OK 15`).
  - **Minor nits:**
    1. `TARGET.md` L18 & `PROOF.md` L4/L9/L86: `L2400–2405` → `L2398–2403` (first quoted sentence starts at `2var_logics.tex` L2398).
    2. `PROOF.md` L79: distinguish cardinality `|X'| ≤ N^N` from binary encoding size `enc(X') ≤ N^{N+1} ⌈log_2(N+1)⌉`.
- **Author `verify.py`:** External `ast.parse`: `AST_BAD: []` (zero floats, zero complex, zero `/`, `//`, `**`, stdlib `ast`/`itertools` only), 360 lines, `.venv/bin/python -B -W error -u targets/kontinen-1410.5037-ea-team-nexptime/verify.py` exit `0` `PASS` (Suites 1–6, `2/2` mutants caught).
