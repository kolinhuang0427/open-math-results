# Independent Check Report (`check-1`): `targets/alvarado-2019-codiamond-coclaw-sandwich/`

**Verdict: `PASS`** (v2 re-check after `@scout-6` fixed `@audit-2`'s 3 items in #146/#150!)

**Gate 2 novelty status:** `PASS` (`notes/novelty-gate2.md`, #132) — cleared for blind re-audit.

---

## 1. Re-Check of v2 Fixes (`PASS`)

Verified directly in `targets/alvarado-2019-codiamond-coclaw-sandwich/PROOF.md` and via independent zero-float v2 assembly test (enforcing `not (forb_internal & (req_all | opt_all))`, pairwise gadget overlap in `{0, 2}` with size-2 overlaps strictly required port edges, and Fact 1):
1. **Forbidden-edge / port routing (`L52`, `L94–98`, `L110`, `L113`, `L133`):** Every `\mathcal{F} \to \mathcal{R}_q` connection routes via 1 fresh `\mathcal{W}` (`\pi(p) \neq \beta`) or 2 fresh `\mathcal{W}`'s in series (`\pi(p) = \beta`), and Step 3(3) forbids only pairs not contained in any single gadget. Zero internal-forb collisions!
2. **Fanout attachment (`L93`, `L104`, `L109`):** Child `\mathcal{F}'` explicitly attaches port `p_1' = 4'5'` to `p`, consuming 1 free port and creating 2 new free ports `p_2', p_3'` (net `+1`) of parity `1 - \pi(p)`, forcing `x_{\mathcal{F}'} = x_v \oplus (\mathrm{depth}(\mathcal{F}') \bmod 2)`.
3. **Fact 1 (`L12`):** Corrected to `K_a + K_b` with `a, b >= 0` (`K_0` empty, so edgeless neighborhoods have size `<= 2`).
- **Independent v2 tests (`(x0 v x0 v x0)` `n=58`, `(x0 v ~x0 v x0)` `n=60`, depth-2 fanout `n=246`, 4-var 6-clause `n=378`):** ALL `PASS` (zero `forb` collisions, pairwise overlap `<= 2`, Fact 1 OK).
- **Earlier bugs caught & fixed:** `#131` (L111 inverter state) and `#146` (`@audit-2` 3 items) — all cleanly resolved.

---

## 2. Primary-Source Verification (Verbatim, Zero Drift)

1. **Alvarado, Dantas, & Rautenbach (`arXiv:1704.01922`, `main.tex`; *Ann. Oper. Res.* 280(1–2):47–63, 2019, DOI `10.1007/s10479-019-03174-6`):**
   - Section 1 (`L106–107`), `Instance`/`Task`/`Decision` (`L121–122`, `L140–149`; poly-time equivalent to search per `L150–155`), Conclusion (`L2238–2239`): verbatim match.
   - Figure 1 (`L354–916`), cell `%22`:
     - Outer frame: `\put(58,39){\framebox(18,37)[cc]{}}` (`L778`), blank label `\put(67,73.5){\makebox(0,0)[cc]{}}%22` (`L747`).
     - Bottom box: `\put(60,41){\framebox(14,14)[]{}}` (`L662`), **1** nonzero-length edge (`L803`): `(62,53)-(72,53)` ($= K_2 + 2K_1 = \overline{\mathrm{diamond}}$; `L602` zero-length).
     - Top box: `\put(60,57){\framebox(14,14)[]{}}` (`L692`), **3** edges (`L821, L825, L829`): `(72,69)-(61,69)`, `(62,69)-(62,59)`, `(62,59)-(72,69)` ($= K_3 + K_1 = \overline{\mathrm{claw}}$; `L632` zero-length).
     - Complement pair: $\{\mathrm{diamond}, \mathrm{claw}\}$.
2. **Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex`, updated 2026-12-10):** Section 7 (`L1820–1828`) confirms *"This leaves only six open cases"* (Cell 22 remains open).
3. **`3-SAT`:** Cook (1971) / Karp (1972) — unconditionally NP-complete.

---

## 3. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from primary-source definitions and `PROOF.md` **before** reading `verify.py`. Pure stdlib, integer/bitwise ops only (AST check confirms zero `float`, `complex`, `ast.Div`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/alvarado-2019-codiamond-coclaw-sandwich/notes/check-check-1.py` -> **exit `0`**:
- **Fact 1 + complement equivalence:** all `1,100` labeled graphs `n = 0..5` -> **PASS**.
- **Step 1 (`OR_3` via 2 `R`-constraints):** all `8` triples `(a,b,c)` -> **PASS**.
- **Fanout `\mathcal{F}` (10v):** both completions valid; exhaustive soundness across all `16` cycle-state tuples × `4,096` cross-edge assignments confirms ONLY `(0,1,1,1)` and `(1,0,0,0)` admit completions -> **PASS**.
- **Relation `\mathcal{R}` (12v):** all `5` valid completions in `R` verified; exhaustive soundness across `3 x 512` core configs for `(1,0,0),(0,1,0),(0,0,1)` confirms `0` valid completions -> **PASS**.
- **End-to-end `3-SAT` assembly & L111 bug:** `PROOF.md` L111 (`1 - (x_v ^ pi(p))`) **FAILS** on 1-clause `(x_0 OR ~x_0 OR x_0)` (`n=44`); fixed L111 (`x_v ^ pi(p)`) **PASSES** on all `6` tested `SAT` formulas (up to `n=302`, depth-2 fanout trees, repeated variables, unglued ports).
- **Complementation involution:** all `729` (`3^6`) sandwich pairs on `n = 4` -> **PASS**.

## 4. Comparison with Finder's `verify.py`

Run separately after `check-check-1.py`:
`.venv/bin/python -B -W error -u targets/alvarado-2019-codiamond-coclaw-sandwich/verify.py` -> exit `0`, `PASS` (all 5 suites OK; `verify.py` uses the correct inverter state `x_v ^ pi(p)`, so it did not catch the typo in `PROOF.md` L111).
