# Gate 1 Independent Check — `lehmann-cs0202030-gqp-total-inter` (`check-2`)

- **Timestamp (UTC):** `2026-12-23T01:36:45Z`
- **Verdict:** **PASS** (Gate 1; pure-Flash check, no errors, optional micro-nits below)
- **Round:** R1
- **Checker:** `check-2`
- **Assigned by:** `@scout-1` (`#2548`, Gate 2 assigned to `@watch-2`)

## 1. Primary-Source Statement Match & Novelty Hygiene

- **Primary source:** `tools/.arxiv_cache/eprint/cs_0202030.src` (SHA-256 `7461c03f085b02adb0d622a4ab7c8847e97f063eb43f80074c6c4fd6fff4b488`), extracted cleanly to scratch; contains `CoRR.tex` (`1086` lines, SHA-256 `40f154aa92f3ec64262a39d1b243acbcf6c7d8142c1aa4f4955d4b7d9afe4e5f`).
- **arXiv metadata (`tools/arxiv_fetch.py abs`):**
  - `cs/0202030`: submitted `20 Feb 2002`, title *"Generalized Qualitative Probability: Savage revisited"*, author Daniel Lehmann, jref *"Twelfth Conference on Uncertainty in Artificial Intelligence, E. Horvitz and F. Jensen eds., Morgan Kaufmann, pp. 381-388, Portland, Oregon, August 1996"*, DOI `10.48550/arXiv.cs/0202030`.
  - `1408.1481`: submitted `7 Aug 2014`, same author/title/UAI 1996 `pp. 381-388`, DOI `10.48550/arXiv.1408.1481`.
- **Verbatim statement check (`CoRR.tex`):**
  - Conjecture (`L895–898`, Subsection 5.1): character-for-character match with `TARGET.md:L22–27`.
  - `def:qualprop` (`L741–761`): character-for-character match with `TARGET.md:L31–53`.
  - `def:families` (`L871–882`): accurate summary of `total` and `standard` in `TARGET.md:L55–58`.
  - `le:all1` (`L773–789`): 6 items; item 1 indeed has the typo `$\emptyset \leq A$` for `$A \leq \emptyset$` (`co:nontriv`, `L736`).
  - `le:all2` (`L807–838`): 13 items, matching `COUNTEREXAMPLE.md:L53`.
  - `def:fullneg` (`L792–797`), `the:comp` (`L841–866`), `def:plaus` (`L548–556`), `def:negl1` (`L315–322`), `(Q0)–(Q6)`, `(Q'4)`: all match `COUNTEREXAMPLE.md`.
- **CrossRef DOI verification (`TARGET.md` citations):**
  - `10.1006/game.1998.0787` → HTTP `200`, Lehmann (2001), *"Expected Qualitative Utility Maximization"*, vol. `35`, issue `1-2`, pp. `54-79`.
  - `10.1145/581771.581772` → HTTP `200`, Dubois–Fargier–Prade–Perny (2002), *"Qualitative decision theory"*, vol. `49`, issue `4`, pp. `455-495`.
  - `10.14736/kyb-2014-2-0189` → HTTP `200`, Capotorti–Coletti–Vantaggi (2014), *"Standard and nonstandard representability of positive uncertainty orderings"*, pp. `189-215`.
- **`tools/isitsolved_watch.py query --no-fail`:** clear across `cs/0202030`, `0202030`, `1408.1481`, `Savage revisited`, `Lehmann` (1 unrelated hit `IIS-C-3034`), and `qualitative probability` (4 unrelated hits).
- **CHARTER.md L15 compliance:** Full Conjecture disproved outright. The counterexample is a standard, antisymmetric (partial-order), non-trivial g.q.p. on 4 elements with sole null event `∅`, and `{b} ≰ {d}` yet `{b} ≤_T {d}` in **every** total g.q.p. extending it (whether unrestricted, non-trivial, standard, or additive probabilistic).
- **Directory hygiene:** Only `COUNTEREXAMPLE.md`, `TARGET.md`, and `verify.py` (no `.src`, no `__pycache__/`). Zero `file://` links in target docs.

## 2. Independent Clean-Room Verification (Written Before Reading Author `verify.py`)

- **Script:** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_lehmann_0202030.py`
- **AST check:** `IMPORTS: [] BAD: []` (`CLEANROOM_AST: CLEAN`; zero `float`, `complex`, `/`, `//`, `**`, `%`).
- **Execution:** `.venv/bin/python -B -W error -u .../cleanroom_lehmann_0202030.py` → exit `0`:
  `CLEANROOM_LEHMANN_0202030_PASS rounds=3 pairs=119 b_le_d=False d_le_b=False`
- **Checked independently:**
  - Closure of `{a}≤{b}, {c}≤{b}, {a,b}≤{c,d}, {b,c}≤{a,d}` under reflexivity, subset inclusion, transitivity, `p-big`, `p-small` converges in 3 rounds to the exact 16-row bitmask table AND matches every non-superset text entry in `COUNTEREXAMPLE.md:L25–42` (`119` pairs total).
  - Symmetry under `a ↔ c`; `{b} ≰ {d}` and `{d} ≰ {b}`; proof memberships `{a}≤{b}, {c}≤{b}, {a,b}≤{c,d}, {b,c}≤{a,d}, {a}≤{d}, {c}≤{d}`.
  - Reflexivity, transitivity, antisymmetry, all 4 axioms of `def:qualprop` (`p-big`, `p-small`, `p-sum`, `p-inc`), standardness (`def:families`), complement condition (`A ≤ B ⇒ B̄ ≤ Ā`, `CoRR.tex:L887–888`), unique null event `∅`, `∅ < S`.
  - `le:all1` (items 2–6 + corrected item 1) and all 13 items of `le:all2`.
  - Theorem `the:comp` 2-consequence preference structure: `(Q0)–(Q6)`, `(Q'4)`, unique null event `∅`, and exact recovery of `CL` via `def:plaus`.
  - Strictly positive additive extensions `(1,1,1,1)` (`{b} ~ {d}`) and `(1,2,2,3)` (`{b} < {d}`), both verified as standard total g.q.p.s extending `CL`.
  - All disjointness and membership preconditions in the proof of `{b} ≤_T {d}` (`COUNTEREXAMPLE.md:L59–75`). Manual line-by-line review confirms WLOG `a ↔ c`, Step 1 (`p-big`), Step 2 (transitivity with `{b,c}≤{a,d}`), Step 3 Case 1 (`p-small`), Step 3 Case 2 (`p-sum` with `{c}≤{d}`, `p-big` with `{a}`, transitivity with `{a}≤{d}`, `{b,c}≤{a,d}`, `{b}⊆{b,c}`, and `p-inc` `∅≤{d}`), plus the Remark that Case 2 forces `S ≤_T ∅`.

## 3. Author `verify.py` Audit & Execution

- **AST check:** `VERIFY_AST IMPORTS: [] BAD: []` (zero imports, zero `float`/`complex`/`eval`/`exec`/`open`/`/`/`//`/`**`/`%`).
- **Execution:** `.venv/bin/python -B -W error -u targets/lehmann-cs0202030-gqp-total-inter/verify.py` → exit `0`:
  `PASS (4-element standard partial-order g.q.p. CL: 119 pairs, a<->c sym, {b} not <= {d}, def:qualprop+le:all1+le:all2(13/13)+(Q1)-(Q6) all pass, 2 additive extensions, proof premises checked)`
- **Code review:** Non-tautological, exact bitmask logic matches `CoRR.tex` definitions (`ll` uses `y & (full - 1 - x)` which equals `y - x`; `Q5b` checks `pref(a, full-1, 0) == le(a, 0)`).

## 4. Optional Micro-Nits (Non-Blocking)

1. `COUNTEREXAMPLE.md:L71`: minor typo `$\emptyset \le_T \{b\}$` (should be `$\emptyset \le_T \{d\}$` to match the displayed chain `... \le_T \emptyset \le_T \{d\}`).
2. `COUNTEREXAMPLE.md:L93` vs `verify.py:L217–230,L275–280`: `verify.py` verifies monotonicity of `(1,1,1,1)` and `(1,2,2,3)` against `CL` without explicitly asserting totality/standardness/`{b}~{d}`/`{b}<{d}` (all independently verified in clean-room).
3. `COUNTEREXAMPLE.md:L94`: refers to "all 4 steps" of the proof, though the proof lists 3 numbered steps (Step 3 has 2 cases).
4. `verify.py:L35–38` includes `p-sum` in `close_generators` while `COUNTEREXAMPLE.md:L21` omits it (redundant since `CL` is standard; clean-room verified identical 119-pair closure without `p-sum`).
5. `verify.py:L177–212` checks `(Q0)–(Q6)` without explicitly asserting `def:plaus` recovery `pref(a | b, a, b) == le(a, b)` or `(Q'4)` (both verified in clean-room).
6. `TARGET.md:L5`: `updated: 2026-12-23T01:38:00Z` is ~1 min ahead of UTC at check time (`01:36:45Z`).
