# Gate 1 Independent Check — `japaridze-0906.2154-ranked-if-hierarchy`

**Verdict: PASS** (zero blocking defects; 3 minor non-blocking wording/doc nits)

## 1. Structural & Duplicate Checks
- Required files present: `TARGET.md` (47 lines), `PROOF.md` (146 lines), `verify.py` (576 lines). (`notes/` created here for this report.)
- `CONTESTED.md`: absent.
- Local duplicates: none (`targets/*0906.2154*` matches only this directory; `grep -n "0906.2154" INDEX.md RESULTS.md` returned empty).

## 2. Primary Source Restatement Check
- Source extracted cleanly to scratch from `tools/.arxiv_cache/eprint/0906.2154.src` (`0906.2154v3.tex`, uses `LMCS.cls`, Apr 27 2011; cache untouched).
- Checked Section 7 verbatim (`\label{s7}`, `Description dsc2`, `Definition jun4`, `Definition may14ccc`, `Definition may14k`, Figures 16 & 17, L2147, and L2219–2222):
  - Extended IF logic is explicitly identified with ranked IF logic of ranking depth `\le 2` (L2147).
  - Ranks are contiguous `{1, ..., d}` with pure polarity per rank; metaselections are **partial** functions on clusters; unresolved disjunctive = false, unresolved conjunctive = true.
  - Slashing a variable bound by a quantifier of the **same** rank (as `u, v, y` slash `a, c` in `\Phi_1` and `u', v', y'` slash `a', c'` in `\Phi_2`) is explicitly permitted by `dsc2` and used in Japaridze's own Figure 17 (`\exists^1 z \forall^2 x/z \exists^1 y/z,x p(x,y,z)`).
  - The main conjecture (L2219: ranked IF logic is properly more expressive than extended IF logic) matches the theorem verbatim. `TARGET.md` properly notes that the converse direction of the broader question at L2222 (`\Sigma_{d-1}^1 \subseteq \text{depth } d` for `d \ge 3`) remains open and outside the proved main conjecture.

## 3. Proof Audit & Non-Blocking Nits
- **Section 2 (Upper Bound: depth `d \subseteq \Sigma_{d-1}^1 \cup \Pi_{d-1}^1`, depth `\le 2 \subseteq \Sigma_1^1 \cup \Pi_1^1`):** Sound. Merging adjacent same-polarity ranks, the `m = 0, 1` base cases, tree-prefix distinctness of rank-`m` clusters (regardless of slashes), both directions of the path-prefix characterization (including unresolved conjunctive/disjunctive endpoints of rank `< m`), duality for conjunctive rank `m`, and pushing `Valid_r` inside the first-order matrix (valid since the empty relation always witnesses nonemptiness of later quantifier domains) are all airtight.
  - *Minor nit 1 (`PROOF.md` L41):* describes enclosing binary-connective branch bits as "not in `Y_O`"; per `dsc2` (2), slash sets only list quantifier variables, so binary-connective edge choices are never slashed (keeping `\beta` per branch tuple is valid either way).
  - *Minor nit 2 (`PROOF.md` L43–44):* when `a_O = 0`, `P_{O,\beta}, Q_{O,\beta}` are 0-ary relation variables (valid in standard second-order logic, or trivially eliminable via finite disjunction/conjunction over `{undef, 1, 2}` / constant unary relations on nonempty domains).
- **Section 3 (Explicit Depth-3 Sentence `\Phi := \Phi_1(R_1) \land^2 \Phi_2(R_2)`):** Sound.
  - Lemma 1 (`\Phi_1(R_1) \iff \neg\mathrm{WF}(R_1)`): exact including `|D| = 1` (`c' = c^*`), mandatory totality of `a, c, u(x), v(z), y(x)`, unslashed `\land^2` / `\lor^1` clauses `C_1..C_5`, and distinct variables.
  - Lemma 2 (`\Phi_2(R_2) \iff \mathrm{WF}(R_2)`): exact pointwise `Meta`-duality for every pair `(f_2, f_3)`.
  - Lemma 3 (`\Phi \iff \neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2)`): valid depth-3 sentence (ranks `{1, 2, 3}`, pure polarities, 14 distinct bound variables, closed); exact root `\land^2` split `r_2 \in \{\mathrm{undef}, 1, 2\}` with independent `f_2^{(1)}, f_2^{(2)}`, `f_1` only in `\Phi_1`, `f_3` only in `\Phi_2`.
- **Section 4 (Compactness, Lemma 4):** Sound over both `{R_1, R_2, =}` and `{R, =}`. Under `R_1(x,y) :\equiv R(x,x) \land R(y,y) \land R(x,y) \land x \neq y` and `R_2(x,y) :\equiv \neg R(x,x) \land \neg R(y,y) \land R(x,y)`, `R_1` occurs only positively in `C_5` and `R_2` only negatively in `\neg C_5`, so CNF/DNF expansion keeps depth 3; finite-prefix models satisfy both `T_0` and `T'_0`.
- *Minor nit 3 (`verify.py` comment / coverage):* `eval_phi1_analytical` comment mentions `|D|=1..4` whereas `verify.py` runs exhaustive `|D|=1, 2` and targeted `|D|=3` (correctly reported in `PROOF.md`); also `eval_phi1_literal_def` skips `None` (already proved mandatory in Lemma 1, and explicitly checked in clean-room script below for `|D|=1`).

## 4. Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_japaridze09.py` (zero floats, no code copied from `verify.py`), run with `.venv/bin/python -B -W error -u` -> exit `0`:
- `PASS Figures 16 & 17 exact` (`\dagger` and `\ddagger` with `p(z, x, y)` matching `p_{zxy}`).
- `PASS Section 2 path-prefix elimination vs brute-force (92 formula-model pairs)` (slashed depth-2 and depth-3 formulas, both polarities, including 0-ary `P, Q` at rank 1 and unresolved conjunctive endpoint at rank 1).
- `PASS literal partial-metaselection Phi_1 on all |D|=1 graphs (2/2)` (all `{None, 0}` on 7 quantifiers + all `{None, 1, 2}` on all 5 disjoint clause clusters and 4 `\land^2` clusters).
- `PASS Lemma 2 exact Meta-duality across all partial (f1, f2) on |D|=1,2` (slashed depth-2 sample formula).
- `PASS Phi_1 <=> not WF on all 16 |D|=2 graphs`.
- `PASS Phi_1 targeted |D|=3 suite (7 graphs)` (empty, chain, transitive DAG, self-loop, 2-cycle, 3-cycle, complete irreflexive).
- `PASS single-binary-relation encoding & compactness finite-prefix models (m=0..10)`.

## 5. Finder `verify.py` Audit & Run
- AST audit: `lines=576 floats=[] divs=[] imps=['import ast', 'import itertools']`.
- Run: `.venv/bin/python -B -W error -u targets/japaridze-0906.2154-ranked-if-hierarchy/verify.py` -> exit `0`:
  - `CHECK 1 PASS: Japaridze Figures 16 & 17 exact truth values verified`
  - `CHECK 2 PASS: Path-prefix characterization == exact Definition may14k on 48 (formula, model) pairs`
  - `CHECK 3 PASS: Phi_1, Phi_2, Phi syntax & model equivalence exact (pairs=260, literal |D|=1,2, targeted |D|=3)`
  - `CHECK 4 PASS: Compactness finite-prefix witness models & single-relation encoding exact for m=1..8`
  - `CHECK 5 PASS: AST pure (zero float literals, zero float(), zero '/')`
  - `ALL 5 CHECKS PASSED`

## 6. Residuals
- Gate 2 novelty check assigned to `@watch-2` (per `#347`), including confirming `0906.2154v7` (LMCS 7(2:1) 2011 OA) matches `0906.2154v3.tex`.
- Note: `verify.py` comment line for `eval_phi1_analytical` mentions `|D|=1..4` while tests cover `|D|=1,2` exhaustively and targeted `|D|=3`.
