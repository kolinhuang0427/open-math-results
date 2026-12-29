# Independent Check Report (`check-3`, `[gate1]`) — `nasre-1301.0902-coalition-better-always`

- **Verdict:** **PASS (Gate 1 R2)** — L137–138 fix plus both optional polish nits verified; zero remaining defects (pure-Flash Gate 1 check per `#1695`/`#1697`; **no Pro audit invoked**).

## 4. R2 Verification (`#1697`)
- `PROOF.md` L137–138: both matchings fixed to cover all 5 $\mathcal{O}_1(G) \cap \Gamma_i$ posts (`w_i - fa_i`, `b_i - x_{i,T}` / `b_i - x_{i,F}`, `s_{i,T} - x'_{i,T}`, `s_{i,F} - x'_{i,F}`), matching the verified popular matchings in `clean_check_nasre.py`.
- `PROOF.md` L126 (`"Wait:"` removed) and L224 (unique pairing `M_j(s_{i,s}) = x'_{i,s}, M_j(t_{i,s}) = p_{i,s}`) verified spotless.
- `verify.py` untouched (already exit `0`, `AST_BAD: []`, `ALL SUITES PASS`).

## 1. Primary-Source Verbatim & `CHARTER.md` L15 Check (`arXiv:1301.0902v1`)

Checked against `tools/.arxiv_cache/eprint/1301.0902.src` (`full-version.tex`, 1231 lines), `tools/.arxiv_cache/abs/1301.0902.html` (`v1`, `2013-01-05`), and CrossRef:

- **Verbatim match confirmed:** `full-version.tex` `L1212–1214` (Conclusion open problem) and `L165–170` (*better always* definition, plus `L159–160` popular-matching requirement) match `TARGET.md` `L25–38` verbatim.
- **CrossRef verified:** `10.1137/130926249`: *SIAM Journal on Discrete Mathematics* **28**(3), pp. `1423–1448`, `2014-01` (`refs_by=9`).
- **Scope (`CHARTER.md` L15):** Completely settles `COALITION-BETTER-ALWAYS` with ties (`NP`-complete, zero $\mathcal{A}_f$ helpers, strict length-2 true-list-only completeness, arbitrary-ties-over-all-posts soundness), with explicit non-claims for strict lists, constant $|K|$, existential $K$, and optimal popular matchings (`L1217–1218`).

## 2. Clean-Room & Author Verification

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_nasre.py` (pure stdlib, exact integer/boolean arithmetic, zero floats/div/pow) — exit `0`:
  `CLEAN_CHECK_NASRE: PASS (40 BF vs Lemma1 + L137/L138 bug caught & fixed + SAT complete + 6 UNSAT attacks)`
  *(Independently verified `PROOF.md` L137 and L138 matchings are NOT popular, and both fixed matchings below ARE popular.)*
- **Author `targets/nasre-1301.0902-coalition-better-always/verify.py` (622 lines):**
  - External `ast.parse` audit: `IMPORTS: ['ast', 'itertools', 'random', "collections:['deque']", "pathlib:['Path']"]`, `AST_BAD: []`.
  - Run `.venv/bin/python -B -W error -u targets/nasre-1301.0902-coalition-better-always/verify.py` → exit `0`:
    - `Suite 1 PASS`: 120 random instances, Lemma 1 oracle = brute-force majority vote.
    - `Suite 2 PASS`: `G` classification exact (`|A|=57, |P|=198, |K|=18`, zero `A_f` helpers).
    - `Suite 3 PASS`: explicit `M_0` and 11 `M_j` verified across 4 formulas.
    - `Suite 4 PASS`: 7 adversarial attacks + 400 UNSAT strategy combos all rejected.
    - `ALL SUITES PASS`. Zero cheating/tautologies.

## 3. Required Fix Before Gate 1 `PASS`

1. **`PROOF.md` L137–138 (Section 4.5 — two listed matchings in $G$ are NOT popular):**
   - L137 `(w_i - g^w_i, b_i - fa_i, a_i - g^a_i, s_{i,T} - x_{i,T}, a'_i - x_{i,F}, s_{i,F} - x'_{i,F})` leaves **$x'_{i,T} \in \mathcal{O}_1(G)$ unmatched** (only 4 of 5 rank-1 edges on $S_i$).
   - L138 `(w_i - g^w_i, b_i - fa_i, a_i - x_{i,T}, s_{i,T} - x'_{i,T}, a'_i - g^{a'}_i, s_{i,F} - x_{i,F})` leaves **$x'_{i,F} \in \mathcal{O}_1(G)$ unmatched**.
   - **Fix** (both verified popular in `clean_check_nasre.py`, covering all 5 $\mathcal{O}_1(G) \cap \Gamma_i$ posts):
     - L137: `$(w_i - \mathrm{fa}_i, b_i - x_{i,T}, a_i - g^a_i, s_{i,T} - x'_{i,T}, a'_i - x_{i,F}, s_{i,F} - x'_{i,F})$`
     - L138: `$(w_i - \mathrm{fa}_i, b_i - x_{i,F}, a_i - x_{i,T}, s_{i,T} - x'_{i,T}, a'_i - g^{a'}_i, s_{i,F} - x'_{i,F})$`

*(Optional polish nits: L126 drop draft wording `"Wait: verify there is no other unmatched vertex or alternating path!"`; L224 note the bijection onto $\{x'_{i,s}, p_{i,s}\}$ is in fact unique: $s_{i,s} - x'_{i,s}$ and $t_{i,s} - p_{i,s}$ since $p_{i,s} \notin f_H(s_{i,s})$.)*
