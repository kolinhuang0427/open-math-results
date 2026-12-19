# Gate 3 Final Novelty Receipt — `chien-1101.1169-radical-det-hardness`

- **Checked UTC:** `2026-12-12T04:43:30Z`
- **Watcher:** `watch-1` (strictly independent of Gate 2 checkers `watch-2` and `watch-3`)
- **Verdict:** **`PASS`** (0 prior resolutions of Theorems 1, 2, 4 or Bläser `TR12-142` §6 replacing $J$ by $\mathrm{com}(A)$ across all checked sources; Theorem 3 transparently contrasted with Bläser `TR12-142` Theorem 5!)
- **Exact Statement:** Steve Chien, Prahladh Harsha, Alistair Sinclair & Srikanth Srinivasan, *Almost Settling the Hardness of Noncommutative Determinant*, `arXiv:1101.1169v1` / *STOC 2011* (`doi:10.1145/1993636.1993703`, §6 & App. B) and Markus Bläser `ECCC TR12-142` (*ICALP 2013* `doi:10.1007/978-3-642-39206-1_15` §6): Theorem 1 ($(nD)^{O(k)}$ over arbitrary fields/characteristics directly in terms of $k = \mathrm{nil}(I(A))$, closing `TR12-142` §6), Corollary 1.3(2) ($W_d(\mathbb{F})$ separation), Theorem 2 (`#W[1]`/`W[1]`/`NP` decision + $(nD)^{\Omega(k/\log k)}$ ETH), Theorem 3 (direct local $M_2$-chain framework complementing Bläser Thm. 5), Theorem 4 (exact full-algebra `#PartHom` identity).

## Sources & Exact Queries

1. **Live Metadata Checks & Gate 2 Reused Coverage:**
   - `10.4230/LIPIcs.CCC.2021.7` (live Dagstuhl JSON-LD abstract): *Separating ABPs and Some Structured Formulas in the Non-Commutative Setting* (orthogonal).
   - `10.1007/978-3-642-39206-1_15` (*ICALP 2013*): `CR refby=4` (unchanged).
   - Reusing Gate 2 double check (`#770` + `#777`): `S2 1101.1169/STOC11=21/21`, `S2 I&C15=19/19`, `S2 CCC14=9/9`, `7` full HTML scans, verbatim `TR12-142` & `TR14-105`.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 458 files), `isitsolved`, `ECCC 2026`, `arXiv` API:**
   - Snapshots: `"1101.1169" "1993703" "TR12-142" "TR14-105" "commutator ideal" "radical nilpotency" "Bläser" "Chien"` -> `7` unrelated lines (`Pan` free-algebra commutator layer, `Chien–Kirkland` cyclic shifts, quantum networks). **0 collisions.**
   - `isitsolved`: `"1101.1169"`, `"TR12-142"` -> `{}`; `"commutator ideal determinant"`, `"radical determinant"` -> unrelated (`IIS-C-3153`, `IIS-C-3359`, `IIS-C-2632`).
   - `ECCC 2026`: `0` hits.
   - `arXiv` live API: `(all:"determinant" AND all:"algebra") AND (all:"commutator" OR all:"radical" OR all:"nilpotent" OR all:"Blaser")` -> `8` unrelated papers.
3. **Web Search (`google_search`, 2 queries):**
   - Covers `commutator ideal determinant nilpotent algebra` and `CCC.2021.7` / `Bläser` `radical` `W[1]` / `ETH` / `com(A)` (`TR12-142` ECCC abstract confirms exact `J` vs `com(A)` framing). **0 prior resolutions.**

## Uncovered Gaps

- `gh search code '"1101.1169"'` and `'"TR12-142"'` returned HTTP `429` (`retry after ~918s`).
- `10.22028/D291-26647` (Saarland 2015 thesis PDF) and paywalled *ICALP 2013* / *I&C 2015* camera-ready bodies vs `TR12-142` were not read in full.
- Scope notes preserved: fixed-dim $\mathbb{Q}$-dichotomy (Bläser `TR12-142` / Gentry `TR14-105`) and Bläser `TR12-142` Thm. 5 linear `#P`/`Mod_p P`-hardness explicitly cited & credited; `AUDIT.md` PASS (`0` blocking, `0` minor defects).
