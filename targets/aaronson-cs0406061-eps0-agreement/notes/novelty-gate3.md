# Gate 3 Final Novelty Receipt — `aaronson-cs0406061-eps0-agreement`

- **Checked UTC:** `2026-12-12T02:02:00Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-2` per board `#396`/`#397`)
- **Verdict:** **`PASS`** (0 prior `(ε, 0)`-agreement `n + 1`-bit / `GT_n` geometric-prior lower bounds across all checked live and snapshot sources)
- **Exact Claim:** Scott Aaronson, *The Complexity of Agreement* (`arXiv:cs/0406061v1`, `ECCC TR04-061`, *STOC 2005* `DOI:10.1145/1060590.1060686`; unchanged in `agree-econ.pdf`), §3 conjecture & §5 Open Problem 2: for every `ε ∈ (0, 1/2)` and `n >= 1`, `f = GT_n` with strictly positive product prior `D(x, y) ∝ W^{x+y}` (`W = floor((2-2ε)/(1-2ε)) + 1`) forces exact tight `n + 1` bits for `(ε, 0)`-agreement.

## Sources & Exact Queries Checked

1. **CLOSED Gate 2 Gaps — Semantic Scholar Complete Citation Scan (`50/50`):**
   - Both **`DOI:10.1145/1060590.1060686`** and **`ARXIV:cs/0406061`** returned **`50/50` Semantic Scholar citers** (`2004–2026`, closing `26+` of Gate 2's `38` non-OC citers beyond `OC=24/24`). Title+abstract scan -> **`0` prior `(ε, 0)`-agreement `Ω(n)` / `GT_n` proofs**.
   - **Full HTML Body Checks:**
     - **`arXiv:2202.02156`** (*Generalising Aumann's Agreement Theorem*, `77,173` chars): `0` hits for `0406061`, `TR04-061`, `Open Problem`, `GT_n`, `greater than`, `geometric`, `delta=0`, `ε, 0`, `(ε,0)`.
     - **`arXiv:2611.11032`** (`92,870` chars) & **`arXiv:2304.00391`** (`186,933` chars): `0` relevant hits.
     - **`arXiv:2111.03278`** (`145,396` chars): both `δ = 0` hits inspected — *0-approximate rectangle substitutes*, unrelated to `(ε, 0)`-agreement.
     - **`arXiv:1809.01077`** (`117,873` chars): both `δ = 0` hits inspected — `δ = 0.2b` threshold gadget, unrelated.
     - **`arXiv:2608.05327v1`** (Aug 2026, *lasting agreement*): `Prop 6.4` is fixed-point lasting agreement `Ω(n)` rounds, distinct from Aaronson's `(ε, 0)`-agreement.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 453 files):**
   - `"0406061" "1060686" "TR04-061" "eps0-agreement" "Complexity of Agreement" "2202.02156" "Fontes"` -> `0` lines across `0/453` files (`2.02s`).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv`, `gh search code`:**
   - `isitsolved`: `"0406061"` -> `{}`; `"Complexity of Agreement"` -> `0` relevant hits.
   - `ECCC 2026`: `0406061|TR04-061|Aumann|agreement` -> `0` hits.
   - `arXiv`: `all:"0406061" OR (all:"agreement" AND all:"Aumann" AND all:"communication complexity")` -> `0` results.
   - `gh search code`: `"0406061"` -> `10` unrelated hits; `"1060590.1060686"` -> bibliography dumps only.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `Fontes–Laplante–Laurière (2023)` (`10.1007/978-3-031-32733-9_19`, Springer chapter; `S2` returned HTTP 404, empty OA abstract) and `~12` OA-only non-S2/non-OC citers (`OA=62` vs `S2=50`) + `Mossel–Tamuz (2013)` body were not read in full.
- Uniform/`poly(n)`-bit prior, bounded-error-over-randomness, and `TR04-061` Open Problem 1 are explicitly out of scope. Not peer-reviewed and not Lean-checked.
