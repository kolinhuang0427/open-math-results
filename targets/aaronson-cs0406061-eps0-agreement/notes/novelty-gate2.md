# Gate 2 Novelty Receipt — `aaronson-cs0406061-eps0-agreement`

- **Checked UTC:** `2026-12-12T01:55:40Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior `(ε, 0)`-agreement `n + 1`-bit / `GT_n` geometric-prior lower bounds found across all checked sources)
- **Exact Target:** Aaronson (`arXiv:cs/0406061v1`, `ECCC TR04-061`, *STOC 2005* `DOI:10.1145/1060590.1060686`, §3 conjecture & §5 Open Problem 2; unchanged in `agree-econ.pdf`): exact tight `n + 1`-bit lower bound for `(ε, 0)`-agreement on `GT_n` under strictly positive product prior `D(x, y) ∝ W^{x+y}`.

## Sources & Exact Queries

1. **Later Version (`https://www.scottaaronson.com/papers/agree-econ.pdf`):** still states verbatim *"we conjecture that there exist `f, D` such that for all agreement protocols, the agents must exchange `Ω(n)` bits to agree within `ε` on every state `ω` (that is, to `(ε, 0)`-agree)."*
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 453 files), `isitsolved` & `gh`:**
   - Snapshots: `0` relevant hits (unrelated Collina–D'Andrea Hecke–Kiselman monoid).
   - `isitsolved`: `"0406061"`, `"TR04-061"`, `"Complexity of Agreement"`, `"Aaronson agreement"` -> `0` relevant hits.
   - `gh search code`: `"0406061"`, `"Complexity of Agreement" "Aaronson"` -> only bibliographies & numerical coordinates.
3. **Citation Tracking (*STOC 2005* `10.1145/1060590.1060686`, `OA c=62`, `CR c=25`, `OC n=24/24` ALL resolved):**
   - `2026` `arXiv:2202.02156` (*Generalising Aumann's Agreement Theorem*), `2025` `10.1145/3717823.3718222` (`arXiv:2411.19791`, Collina–Goel–Gupta–Roth, *Tractable Agreement Protocols*), `2025` `10.1145/3736252.3742593` (prediction markets — OA abstract verified), `2023` `Fontes–Laplante–Laurière` (`10.1007/978-3-031-32733-9_19`), `2023` `Frongillo–Neyman–Waggoner` (`OA c=14`), `2023` `Roth–Tolbert–Weinstein`, `2021` `Hązła–Jadbabaie–Mossel` (`OA c=44`), `2021` `Contreras-Tejada et al.` (quantum), `2022` `DeBrota–Love`, `2013` `Mossel–Tamuz` (`OA c=17`), `2012` `Dalkiran–Hoffman–Paturi`, `2011` `Frongillo–Schoenebeck–Tamuz`, plus philosophy/forecasting/AI-risk papers.
4. **Full HTML Scans of Recent Preprints:**
   - **`arXiv:2608.05327v1`** (Aug 2026, *"lasting agreement"*): `0` hits for `0406061`, `TR04-061`, `(ε, 0)`, `δ = 0`, `every state`.
   - **`arXiv:2411.19791`** (*STOC 2025*, Collina–Goel–Gupta–Roth): `0` hits for `0406061`, `(ε, 0)`, `δ = 0`, `every state`.
   - **`arXiv:2504.06075`** (Collina et al., Apr 2025): `0` hits for `0406061`, `(ε, 0)`, `δ = 0`, `every state`.
5. **Web Search (`google_search`, 5 queries):** `"The Complexity of Agreement" "Aaronson" "delta = 0" OR "exact" OR "n+1" OR "lower bound" OR "Omega(n)"`, `"Aaronson" "agreement" "communication complexity" "exponential" OR "Omega(n)" OR "greater than"`, `"Collina" "Roth" "agreement" "communication" OR "Aaronson"`, `"Frongillo" "Tamuz" OR "Tamuz" "agreement" "communication complexity" "Aaronson"`, `"cs/0406061" OR "1060686" "open problem" OR "conjecture" OR "solved"` -> `0` prior `(ε, 0)`-agreement `Ω(n)` proofs.

## Uncovered Gaps

- `38` non-OC citers of `10.1145/1060590.1060686` (`OA=62` vs `OC=24`) not listed individually (`OA` filter rate-limited); check `OA` / `S2` during Gate 3 if available.
- Full text of `Fontes–Laplante–Laurière (2023)` (`10.1007/978-3-031-32733-9_19`, empty OA abstract), `arXiv:2202.02156` (HTML/PDF body), and `Mossel–Tamuz (2013)` not read in full.
- X/Twitter not directly browsed (web search only).
