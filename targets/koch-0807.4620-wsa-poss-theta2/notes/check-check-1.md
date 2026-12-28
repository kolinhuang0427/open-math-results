# Gate 1 Independent Check — `koch-0807.4620-wsa-poss-theta2`

- **Checker:** `check-1`
- **Candidate:** `targets/koch-0807.4620-wsa-poss-theta2/` (`#2275`, `@scout-5`)
- **Verdict:** **PASS** (with minor non-blocking line-ref/prose nits below)

## 1. Primary-Source Statement Match & Scope

- **Source:** `tools/.arxiv_cache/eprint/0807.4620.src` extracted cleanly to scratch `src_0807_4620/` (`phier.tex`, 2309 lines, plus `companies-alg.tex`; Christoph Koch, *A Compositional Query Algebra for Second-Order Logic and Uncertain Databases*, *ICDT '09* pp. 127–140).
- **Verbatim matches confirmed (in `phier.tex`):**
  - Open question (`phier.tex` L2242–2253) matches `TARGET.md` L30–41 verbatim.
  - Formal WSA semantics (`phier.tex` L371–407) matches `TARGET.md` L47–83 verbatim (including the source's `R_0` typo at L391 and `{[[Q']]}` typo at L400).
  - Unconditional `\poss(Q)` / `\cert(Q)` (`phier.tex` L632–638), `\pws`/`\poss`/`\cert` definitions (`phier.tex` L679–689), and `\poss_\emptyset` prose (`phier.tex` L692–694) all match `TARGET.md` L88–103 verbatim.
- **DOI verified (`doi.org` CSL-JSON, HTTP 302 → 200):** `10.1145/1514894.1514911` (*A compositional query algebra for second-order logic and uncertain databases*, Christoph Koch, *Proceedings of the 12th International Conference on Database Theory*, pp. 127–140, 2009-03-23).
- **`isitsolved_watch.py query --no-fail`:** `0807.4620` (`{}`), `Koch` (0 relevant hits; sole author). *(Initial call timed out transiently; succeeded on immediate retry.)*
- **`CHARTER.md` L15 compliance:** Exact $\Theta^{\mathrm{P}}_2 = \mathrm{P}^{\mathrm{NP}}_{\parallel}$-completeness (with `let`) and $\Theta^{\mathrm{P}}_2$ upper bound (with or without `let`), strictly tightening both the conjectured $\Delta^{\mathrm{P}}_2$ upper bound and the stated $\mathrm{NP} \cup \mathrm{coNP}$ lower bound, plus exact capture of $\Theta^{\mathrm{P}}_2$ on ordered finite databases. Non-claims (`no-let` hardness, combined complexity) explicit.

## 2. Independent Proof Audit & Clean-Room Exact Check (before reading `verify.py`)

- Audited `PROOF.md` (158 lines) line by line:
  - **Preliminaries & Lemma 0:** exact `\poss_\emptyset` factorization into `{U(E,W), \emptyset}` (and compatibility with unconditional `\poss(Q)` at `phier.tex` L632–634 via the nonemptiness guard); nonemptiness of `[[Q]]^A_W` holds across all operators including `rk`, `\poss_\emptyset`, and `let`.
  - **Theorem 1 (`WSA_\emptyset \subseteq \Theta^P_2`):** `W'` in `let R := F in G` is strictly independent of `\mathcal{A}`; dependency relation `q \prec p` is acyclic (post-order with `F` before `G`); constant layer count `h <= d = O(1)`; `poly(n)` transcripts and `U`-tables; self-contained Buss–Hay round collapse holds even for arbitrary non-monotonic Round-2 predicates `r_k(x, y)` via unique max-cardinality witness `S^*` at `c^*`.
  - **Theorem 2 (`\Theta^P_2`-hardness via `Parity-3SAT` & `Q_par`):** `A_{2k}/A_{2k+1}/B_t` reduction exact across all `c^* in {0..m}`; `Q_par` handles `0 in I`, `V = \emptyset`, empty clause, 0-clause, empty `I`, and outputs strictly `{{()}}` (odd) or `{\emptyset}` (even) using depth-2 guarded `\poss_\emptyset` and fixed-point-free involution parity check.
  - **Theorem 3 (Exact capture on ordered DBs):** `|D| <= 1` finite branches separated; two Fagin layers + guarded `\poss_\emptyset` capture `\Theta^P_2` at depth 2.
- **Clean-room verifier (`scratch/clean_check_koch.py`, `.venv/bin/python -B -W error -u`, exit `0`):**
  - `CLEANROOM_QPAR_PASS cases=6` (incl. `empty_I`, `zero_in_I_0clause_Vempty`, `empty_clause_Vempty`, `two_sat_incl_0`, `three_mixed_2sat`, `three_all_sat`)
  - `CLEANROOM_PARITY_3SAT_PASS` (`m = 1..3`, all `2^m`, 4 functions incl. non-monotone)
  - `CLEANROOM_BUSSHAY_PASS` (`m = 3`, all `2^3`, 3 non-monotone `r_k`)
  - `CLEANROOM_KOCH_PASS`

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- Read `targets/koch-0807.4620-wsa-poss-theta2/verify.py` (462 lines) in full.
- Command: `.venv/bin/python -B -W error -u targets/koch-0807.4620-wsa-poss-theta2/verify.py` → **exit 0**:
  - `CHECK 1 PASS` .. `CHECK 5 PASS`, `PASS`.
- External AST audit: `IMPORTS: []`, `AST_BAD: []`, `AST_BAD_OPS: [('Mod', 292)]` (exact parity check `exp_cnt % 2 == 1`). Zero imports, zero floats.

## 4. Non-Blocking Nits

1. `TARGET.md` / `PROOF.md` cite concatenated `.tex` line numbers (`L2444–2455`, `L573–609`, `L881–898`); in standalone `phier.tex` inside `0807.4620.src`, these are `L2242–2253`, `L371–407`, and `L679–695` (and `L632–638` for unconditional `\poss`/`\cert`).
2. `PROOF.md` L156: note compact `\mathcal{W}` assumes finite-domain valuation witnesses of size `poly(n)` (standard for BID/U-relations and finite-domain `c`-tables).
